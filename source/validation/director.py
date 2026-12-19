"""Test the same wide-shot selector used by the viewer.
Generate a small 15-second local film by passing --reel <file.mp4>.
The reel contains only renderings of the empty venue.
"""
from pathlib import Path
import argparse,json,subprocess
from PIL import Image
import numpy as np
home=Path(__file__).resolve().parents[2]
cases=[('Standby',1),('Stage',-1),('Moon',1),('Opening',-1),('Wisteria',1),('Radio',1),('Auditorium',-1),('Seat',-1)]
def classify(frames):
 payload=np.ascontiguousarray(frames[:,:144,:],np.uint8)
 assert payload.shape[1:]==(144,426)
 js="""const {measure,decide}=require('./tour/director.js');
 const raw=require('fs').readFileSync(0);
 const n=426*144;
 const rows=[];
 for(let i=0;i<raw.length;i+=n){
   const s=measure(raw.subarray(i,i+n));
   rows.push({...s,gate:decide(s)});
 }
 process.stdout.write(JSON.stringify(rows));"""
 r=subprocess.run(['node','-e',js],input=payload.tobytes(),capture_output=True,cwd=home,check=True)
 return json.loads(r.stdout)
def image(k):
 with Image.open(home/'views'/(k+'.jpg')) as pic:
  pic.draft('RGB',(852,480))
  return pic.convert('RGB').resize((852,480),Image.Resampling.LANCZOS)
def check(reel):
 shots=[image(k) for k,_ in cases]
 frames=np.array([np.asarray(pic.resize((426,240),Image.Resampling.BOX)).max(2) for pic in shots])
 for (key,goal),r in zip(cases,classify(frames)):
  print(key,r['gate'],goal)
  assert r['gate']==goal,(key,r)
 if not reel:return
 import imageio_ffmpeg
 p=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-y',
    '-f','rawvideo','-pix_fmt','rgb24','-s','852x480','-r','24','-i','-','-an','-vcodec','libx264',
    '-threads','2','-g','24','-crf','11','-pix_fmt','yuv420p','-movflags','+faststart',str(reel)],stdin=subprocess.PIPE)
 for pic in shots[:5]:
  payload=pic.tobytes()
  for i in range(72):p.stdin.write(payload)
 p.stdin.close()
 if p.wait()!=0:raise RuntimeError('encode failed')
 print('15s with four changes of viewpoint',reel)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--reel',type=Path)
 check(p.parse_args().reel)

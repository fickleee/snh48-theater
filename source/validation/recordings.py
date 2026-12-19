"""Local checks of the frontal crop and optional cut selector, without distributing footage.

Supply the five reference MP4s named in FILES and a working directory. Keep
the small gray arrays outside the distribution. Checks discernible shots
every 60 s twice (30 s for the short separate part); no frame-rate or
timeline accuracy claim is made. Requires numpy, OpenCV, and Node.js.
"""
from pathlib import Path
from collections import Counter
import json,subprocess,sys,argparse
import numpy as np
import cv2
from director import classify,home
FILES={'N05':'BV1Cq4h6aETf','N14':'BV1oMsj6MEtV','N05p5':'BV1Cq4h6aETfp5','S29':'BV1xg1LzDEuG','H22':'BV1nayLzkEhA'}
# Manually reviewed reference frames, identified by index in a sparse sample,
# not frame number in the source. First pass used to refine the posts test.
# W fixed wide, C other framing including overlays, D dark or unclear, X dissolve.
samples={6:{"N05":"W W D C W C C C C W W C D W C C C C C W","N14":"W W C D C W C C W C C D W X C C C C W C","N05p5":"C C C C C W W W W W W W C C C C C C","S29":"W W D W D W C C W C W C W C D C C C C C","H22":"D W D W C C W C C C"},
         13:{"N05":"W D C D C C W C W W C W W W W C W W C W","N14":"W D D W C C C W C W W W W W C W W C W W","N05p5":"C C C C C W W W W W C C C C W C W","S29":"W D D C D C C C C C C C C D C C C C C W","H22":"D C C C C C W C W C"}}
def extract(directory,cache,k):
 out=cache/(k+'.npz')
 if out.exists():return
 cap=cv2.VideoCapture(str(directory/(FILES[k]+'.mp4')),cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,1])
 if not cap.isOpened():raise FileNotFoundError(FILES[k]+'.mp4')
 rate=cap.get(cv2.CAP_PROP_FPS)
 secs=min(1199,cap.get(cv2.CAP_PROP_FRAME_COUNT)/rate-.1)
 count=0;data=[];frames=[]
 for t in np.arange(0,secs,2. if k=='N05p5' else 4.):
  frame=round((t+.086)*rate)
  while count<frame:
   if not cap.grab():break
   count+=1
  ok,img=cap.read();count+=1
  if not ok:break
  small=cv2.resize(img,(426,240),interpolation=cv2.INTER_AREA)
  data.append(np.max(small,axis=2));frames.append(round(frame/rate,3))
  if len(data)%50==0:print(k,len(data),'frames',file=sys.stderr)
 cap.release()
 np.savez(out,gray=np.stack(data),times=frames)
def corners(images):
 js="""const {align}=require('./tour/align.js');
 const bytes=require('fs').readFileSync(0),n=852*480;
 for(let i=0;i<bytes.length;i+=n) console.log(JSON.stringify(align(bytes.subarray(i,i+n))));"""
 r=subprocess.run(['node','-e',js],input=np.ascontiguousarray(images,dtype=np.uint8).tobytes(),capture_output=True,cwd=home,check=True)
 return [json.loads(row) for row in r.stdout.splitlines()]
def check(sources,cache,output):
 cache.mkdir(parents=True,exist_ok=True)
 report={'reference':FILES,'grid':'426 x 240, max RGB, AREA',
         'scope':'Single-frame suggestion only, omits tracking, CORS, codecs and browser timing. D/X not scored. Offset 6 used in development. Same shows for both passes.',
         'key':'W fixed wide, C other camera or overlay, D too dark or unclear, X dissolve, - hold last mode',
         'samples':{},'details':{}}
 totals={p:Counter() for p in samples}
 for k in FILES:
  extract(sources,cache,k)
  with np.load(cache/(k+'.npz')) as f:images,times=f['gray'],f['times']
  measured=None
  if k=='S29':
   measured=corners([cv2.resize(images[0],(852,480),interpolation=cv2.INTER_LINEAR)])[0]
   assert measured and abs(measured[1][0][1]-172)<3
  q=measured[1] if measured else [[279,161],[593,161],[591,262],[281,261]]
  a,b,c,d=np.asarray(q)
  x,y=np.mean(q,axis=0)
  sx=(b[0]-a[0]+c[0]-d[0])*.5/312;sy=(d[1]-a[1]+c[1]-b[1])*.5/100.5
  if abs(sx/sy-1)<.055:sy=sx
  # Approximate the crop on the cached grid. Browser reads the full video.
  mat=np.array([[sx,0,(x-436*sx)*.5+.5*(sx-1)],[0,sy,(y-211.25*sy)*.5+.5*(sy-1)]])
  flat=np.stack([cv2.warpAffine(im,mat,(426,144),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP) for im in images])
  picks=[{1:'W',-1:'C',0:'-'}[s['gate']] for s in classify(flat)]
  rows=report['details'][k]={'count':len(picks),'center':q,'decisions':dict(Counter(picks))}
  for offset,idx in samples.items():
   vals=[]
   for i,expected in zip(range(offset,len(picks),15),idx[k].split(),strict=True):
    vals.append([float(times[i]),expected,picks[i]])
    totals[offset][expected+' to '+picks[i]]+=1
   rows['offset_'+str(offset)]=vals
  print(k,len(picks),file=sys.stderr)
 for i,r in totals.items():
  report['samples'][str(i)]={'counts':dict(r),'evaluated':sum(n for key,n in r.items() if key[0] in 'CW'),
   'match':r['W to W']+r['C to C'],'unclear_or_transition':sum(n for key,n in r.items() if key[0] in 'DX')}
 print(report['samples'])
 output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('videos',type=Path)
 q.add_argument('cache',type=Path)
 q.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
 a=q.parse_args();check(a.videos,a.cache,a.output)

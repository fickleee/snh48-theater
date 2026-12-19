"""A moving highlight test for the floor, wings and three-channel playback.
First create reference renders with 'python chase.py <cache> --render StarDream.blend'.
No recordings are needed. The inputs are a moving sphere on a dark background,
an alternating light on each side, and moving streaks on the two wings.
"""
from pathlib import Path
import argparse,sys,math,subprocess,time,os
import imageio_ffmpeg as ff
import numpy as np
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent))
frames=[4,22,43,65,86]
def source(folder):
 folder.mkdir(exist_ok=True,parents=True)
 for k in 'LCR':
  w,h=(864,288) if k=='C' else (320,300)
  y,x=np.mgrid[:h,:w].astype('f4')
  x=(x+.5)/w;y=(y+.5)/h
  out=folder/('move'+k+'.mp4')
  command=[ff.get_ffmpeg_exe(),'-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-an','-c:v','libx264','-threads','1','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
  p=subprocess.Popen(command,stdin=subprocess.PIPE)
  for i in range(96):
   a=i/95
   if k=='C':
    radius=np.hypot(3*(x-(.111+.778*a)),y-(.58-.22*np.sin(math.pi*a)))
    hot=1-np.tanh(np.maximum(0,radius-.237)*21)
    haze=np.exp(-radius*4.2)
    s=.48+.41*np.sin(5*a+y*1.3+x*4)
    channels=[(hot*.82+.29*haze)*(.902+.21*s)+.092*s,
              hot*(.8-.11*a)+.23*haze+.064*s,
              .38*haze+hot*(.34+.34*a)+.16*s]
   else:
    v=1 if k=='L' else -1
    stripe=np.exp(-((x-(.12+.731*a)-.17*np.sin(y*6-a*12))/.108)**2)
    power=.5+.5*math.cos(math.pi*(a*2.4+(k=='R')))
    q=power*(.21+stripe*.67+(1-y)*.28)
    channels=[.021+q*.12,.02+q*.84,.044+q] if k=='L' else [.037+q,.012+q*.11,.051+q*.567]
   frame=np.stack(channels,axis=-1)
   p.stdin.write(np.clip(np.rint(frame*255),0,255).astype('u1').tobytes())
  p.stdin.close()
  if p.wait()!=0:raise RuntimeError(out)
  print('Test input',out,file=sys.stderr,flush=True)
def render(folder,blend,threads):
 from pano import bpy,configure,layer_set,output
 import player
 bpy.ops.wm.open_mainfile(filepath=str(blend.resolve()))
 s=bpy.context.scene
 configure(s,16);layer_set('upper')
 args=[str(folder/('move'+k+'.mp4')) for k in 'CLR']
 player.apply(*args,mode='STRETCH',gain=2.7,view='front')
 if threads:
  s.render.threads_mode='FIXED';s.render.threads=threads
  s.cycles.device='CPU'
  s.cycles.denoising_use_gpu=False
 s.render.image_settings.quality=98
 for j,n in enumerate(frames,1):
  out=folder/f'path_{n:02d}.jpg'
  if out.is_file():continue
  print(f'[{j}/{len(frames)}] t={n}/24 → {out}',flush=True)
  s.frame_set(2161+n)
  tmp=folder/'chase.tmp.jpg'
  output(s,tmp,1392,783)
  tmp.replace(out)
 player.restore()
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('cache',type=Path);p.add_argument('--render',type=Path)
 p.add_argument('--cpu',type=int,default=0)
 a=p.parse_args();source(a.cache.resolve())
 if a.render:render(a.cache.resolve(),a.render,a.cpu)

"""Private live-action match cut using the solved 11/28 camera.

The matching live frame is always at the same instant as its Cycles partner.
A central gate leaves the spectators below the frame and avoids over-enlarging
the small source. The case opens from the moving door stile. Once only CG is
visible the gate expands to full aperture, then cuts to the ticket screen.
"""
from pathlib import Path
import argparse, json, sys
import cv2 as cv
import numpy as np
from master import options
from encode import command,frames,sha
from opening import read,ease
src=Path(__file__).parent
track=json.loads((src/'validation'/'doortrack.json').read_text(encoding='utf8'))
def progress(*x):print(*x,file=sys.stderr,flush=True)
def live(video):
 cap=cv.VideoCapture(str(video),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,2])
 assert cap.isOpened()
 fps=cap.get(cv.CAP_PROP_FPS)
 assert abs(fps-30)<.001
 first=round(track['time'][0]*fps)
 cap.set(cv.CAP_PROP_POS_FRAMES,first)
 pos=first
 try:
  for i in range(48):
   idx=first+round(i*fps/24)
   while pos<idx:
    assert cap.grab();pos+=1
   ok,im=cap.read();pos+=1
   if not ok or im.shape!=(480,852,3):raise ValueError(f'Check source at {idx}')
   yield i,im
 finally:cap.release()
def mapping(x,y):
 # The solve uses sensor-width pixel units in the undistorted plane.
 focal=track['focal']*852/track['sensor']
 scale=1+track['k']*((x-426)**2+(y-240)**2)/focal**2
 return (x-426)*scale+426,(y-240)*scale+240
def stile(im):
 # Locate the near edge directly. Its parallax is larger than that of
 # the cabinet corners used for the metric camera track.
 xs=[];ys=[]
 for row in range(22,357,12):
  y=np.full((652,),row,np.float32);x=np.arange(100,752,dtype='f4')
  u,v=mapping(x,y)
  m=cv.remap(im,u.reshape(1,-1),v.reshape(1,-1),cv.INTER_LINEAR)[0].mean(axis=-1)
  dark=(m<57).astype('u1')
  dark=cv.morphologyEx(dark[None,:],cv.MORPH_CLOSE,np.ones((1,16),dtype='u1'))[0]
  groups=np.where(np.diff(np.r_[0,dark,0])!=0)[0].reshape(-1,2)
  possible=[(b-a,(b+a)/2+100) for a,b in groups if 66<b-a<174 and 278<(a+b)/2+100<568]
  if possible:
   c=max(possible)[1]
   xs.append(c);ys.append(row)
 if len(xs)<12:raise ValueError(('No door stile',ys,xs))
 # The LED cabinet and the TV can darken one or two scanlines.
 x=np.array(xs);y=np.array(ys)
 a,b=np.polyfit(y,x,1)
 keep=abs(a*y+b-x)<16
 if keep.sum()<10:raise ValueError('Verify glass edge')
 return np.polyfit(y[keep],x[keep],1)

def composite(frame,raw,cg,coeff,w,edges=None):
 h=round(w*9/16)
 # Start on a 640 × 360 source rectangle, high enough to keep the people
 # in the foreground out even at the end of the short movement.
 t=ease(23,46,frame)
 width=640+192*t;cx=430-4*t;cy=192+48*t
 # Allow the small 480p study to sit inside the sharp viewport until the
 # Cycles take has replaced the plate. Only the render fills a UHD frame.
 opening=.532 if w>=3840 else .637
 scale=(opening+(1.-opening)*ease(19,46,frame))*w/width
 u,v=np.meshgrid((np.arange(w,dtype='f4')+.5-w*.5)/scale+cx,(np.arange(h,dtype='f4')+.5-h*.5)/scale+cy)
 u=u.astype('f4');v=v.astype('f4')
 if frame<31:
  a,b=mapping(u,v)
  source=cv.remap(raw,a,b,cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE)
  center=coeff[0]*v+coeff[1]
  # Reveal one side, pause for three frames on the match, then the other.
  l=center-(center-62)*ease(9,18,frame)
  r=center+(808-center)*ease(21,30,frame)
  mask=ease(l-4,l+4,u)*ease(r+4,r-4,u)
  if frame<=9:mask[:]=0
 else:mask=1.
 if frame>9:
  cw=cg.shape[1]/852
  image=cv.remap(cg,(u*cw-.5).astype('f4'),((v-240.)*cw+cg.shape[0]/2-.5).astype('f4'),cv.INTER_LANCZOS4,borderMode=cv.BORDER_REPLICATE)
  if frame<31:
   mix=mask.astype('f4')[:,:,None]
   image=np.clip(source*(1-mix)+image*mix+.5,0,255).astype('u1')
 else:image=source
 if frame<46:
  dist=np.minimum(width*.5-abs(u-cx),width*9/32-abs(v-cy))*scale
  if edges:
   plate,meta=edges
   x,y=np.min(meta['gate'],axis=0)
   dx,dy=np.max(meta['gate'],axis=0)-np.array([x,y])
   assert meta['frame']==frame+2070 and meta['camera']=='followDoor'
   wire=cv.remap(plate,(x+dx*u/852-.5).astype('f4'),(y+dy*(.5+(v-240)*16/9/852)-.5).astype('f4'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
   # Native moving topology, slightly darker than the live opening.
   wire=cv.convertScaleAbs(wire,alpha=.68,beta=7)
   weight=ease(-.25,1.1,dist).astype('f4')
   image=cv.blendLinear(image,wire,weight,1-weight)
  else:image[dist<0]=0
 return image

def combine(video,render,folder,overlay=None,w=3840):
 cv.setNumThreads(2)
 cm=json.loads((render/'settings.json').read_text(encoding='utf8'))
 if cm['camera']!='followDoor' or cm['resolution']<w:raise ValueError('Render the followDoor take at full size first.')
 folder.mkdir(parents=True,exist_ok=True)
 logs={}
 path=folder/'track.json'
 for i,real in live(video):
  ref=render/f'{i+2070:04d}.jpg'
  cg=read(ref)
  assert cg.shape==(round(cm['resolution']*.5625),cm['resolution'],3)
  coeff=stile(real)
  edges=None
  if overlay and i<46:
   plate=overlay/f'{2070+i:04d}.png'
   edges=(read(plate),json.loads(plate.with_suffix('.json').read_text(encoding='utf8')))
  image=composite(i,real,cg,coeff,w,edges)
  file=folder/f'{553+i:04d}.png'
  cv.imencode('.png',image,[cv.IMWRITE_PNG_COMPRESSION,2])[1].tofile(file)
  logs[i]={'cg':sha(ref),'stile':list(coeff),'frame':sha(file),'gui':sha(plate) if edges else None}
  if (i+1)%8==0:progress(f'[{i+1}/48] {file}')
 path.write_text(json.dumps(dict(video=sha(video),source=track['source'],settings=cm,frames=logs),indent=1))
def cut(folder,cuts,audio,dst):
 h,w=read(folder/'0553.png').shape[:2]
 if (w,h) not in [(1920,1080),(3840,2160)]:raise ValueError((w,h))
 clips=[cuts/f'cut{j:02d}.mp4' for j in range(5,10)]
 out=dst.with_suffix('.part.mp4')
 # Use the source time of the last two seconds of the entrance shot.
 args=['-xerror','-filter_complex_threads','2','-threads','2','-framerate',24,'-start_number',553,'-i',folder/'%04d.png']
 nodes=[f'[0:v]trim=end_frame=48,setpts=PTS-STARTPTS,scale={w}:{h}:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1[v0]']
 for i,clip in enumerate(clips,1):
  meta=json.loads(clip.with_suffix('.json').read_text(encoding='utf8'))
  assert sha(clip)==meta['sha256'] and meta['id']==i+4
  args+=['-threads','2','-i',clip]
  nodes.append(f'[{i}:v]setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos+accurate_rnd,format=yuv420p,setsar=1[v{i}]')
 args+=['-ss','23','-t','16','-i',audio]
 nodes.append(''.join(f'[v{i}]' for i in range(6))+'concat=n=6:v=1:a=0,settb=expr=1/24,setpts=N,fade=in:s=0:n=5,fade=out:s=369:n=14[v]')
 nodes.append('[6:a]afade=in:st=0:d=0.26,afade=out:st=15.26:d=0.74[a]')
 command([*args,'-filter_complex',';'.join(nodes),'-map','[v]','-map','[a]','-r',24,'-t',16,*options(),'-c:a','aac','-b:a','256k',out])
 frames(out,384);out.replace(dst)
 progress('Verified 16 s · 384 frames',dst)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('folder',type=Path);p.add_argument('--video',type=Path)
 p.add_argument('--render',type=Path);p.add_argument('--cuts',type=Path)
 p.add_argument('--overlay',type=Path)
 p.add_argument('--width',type=int,default=3840,choices=[1920,3840])
 p.add_argument('--audio',type=Path);p.add_argument('--out',type=Path)
 a=p.parse_args()
 if a.video:combine(a.video,a.render,a.folder,a.overlay,a.width)
 if a.out:cut(a.folder,a.cuts,a.audio,a.out)


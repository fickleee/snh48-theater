"""Register the four small stage prints visible near the counter on 28 Nov.

Source https://www.bilibili.com/video/BV1mU1Lz9ES8/?t=408
Rectify only the printed areas on the stand. The wall, paper, lettering,
rounded edges, side returns, footplate and metal fasteners are modelled.
Each small picture spans ~67–80 source pixels. Subpixel registration helps
with compression, but cannot recover faces absent from the recorded data.
"""
from pathlib import Path
import sys
import cv2 as cv
import numpy as np

# Top left first, clockwise, at 408.5 s. Corner radii are in standee.py.
boxes=np.float32([[(255,196),(322,191),(323,214),(256,221)],
                  [(264,231),(331,224),(332,247),(265,255)],
                  [(259,266),(326,258),(326,281),(260,291)],
                  [(269,300),(335,289),(336,313),(269,325)]])
def frames(video):
 cap=cv.VideoCapture(str(video),cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,2])
 if not cap.isOpened() or abs(cap.get(cv.CAP_PROP_FPS)-30)>.001:
  raise ValueError('Use the original 852 × 480, 30 fps source')
 cap.set(cv.CAP_PROP_POS_FRAMES,12122)
 try:
  for i in range(12122,12266):
   ok,img=cap.read()
   if not ok or img.shape!=(480,852,3):raise ValueError('Missing frame %s'%i)
   yield i,img
 finally:cap.release()
def measure(all_frames):
 ref=all_frames[12255];G=cv.cvtColor(ref,cv.COLOR_BGR2GRAY)
 masks=[]
 for q in boxes:
  mask=cv.fillConvexPoly(np.zeros_like(G),np.int32(q),255)
  masks.append(cv.dilate(mask,np.ones((5,5),'uint8')))
 region=np.maximum.reduce(masks)
 pts=cv.goodFeaturesToTrack(G,350,.008,3,blockSize=3,mask=region)
 x,y=pts.reshape(-1,2).T
 lk=dict(winSize=(21,21),maxLevel=2,criteria=(3,35,.001))
 # First and second strips stay in view as the camera approaches.
 # An onlooker blocks the lower ones until approximately 408.3 s.
 for i,img in all_frames.items():
  dst=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
  width=1.198 if i<12237 else 1.081 if i<12246 else 1.
  tile=cv.resize(G[189:256,249:336],None,fx=width,fy=width)
  _,cc,_,(xx,yy)=cv.minMaxLoc(cv.matchTemplate(dst[110:366,128:457],tile,cv.TM_CCOEFF_NORMED))
  if cc<.44:continue
  initial=(pts-[249.,189.])*width+[xx+128.,yy+110.]
  p,good,err=cv.calcOpticalFlowPyrLK(G,dst,pts,np.float32(initial),flags=cv.OPTFLOW_USE_INITIAL_FLOW,**lk)
  back,ok,_=cv.calcOpticalFlowPyrLK(dst,G,p,pts.copy(),flags=cv.OPTFLOW_USE_INITIAL_FLOW,**lk)
  keep=(good*ok).ravel().astype(bool)&(np.linalg.norm(pts-back,axis=2).ravel()<.72)&(err.ravel()<27.)
  for j,q in enumerate(boxes):
   if j>1 and i<12249:continue
   local=keep&(abs(y-q[:,1].mean())<37)
   if local.sum()<11:continue
   T,flags=cv.estimateAffine2D(pts[local],p[local],ransacReprojThreshold=.83,refineIters=25)
   if T is None or flags.sum()<10:continue
   corners=cv.transform(q[None,:,:],T)[0]
   n=cv.getPerspectiveTransform(corners,np.float32([[-.5,-.5],[203.5,-.5],[203.5,65.5],[-.5,65.5]]))
   chip=cv.warpPerspective(img,n,(204,66),flags=cv.INTER_LANCZOS4)
   yield i,j,chip
def register(video,dest):
 cv.setNumThreads(1)
 images={i:f for i,f in frames(video)}
 patches=[{} for _ in boxes]
 for i,j,chip in measure(images):patches[j][i]=chip
 dst=Path(dest);dst.mkdir(parents=True,exist_ok=True)
 for j,views in enumerate(patches):
  imgs=np.asarray(list(views.values()),dtype='f4')
  ref=views[12255].astype('f4')
  quality=np.mean(np.abs(imgs-ref),axis=(1,2,3))
  selected=imgs[quality<23]
  assert len(selected)>=6,(j,len(selected))
  median=np.median(selected,axis=0)
  weights=1./(1.+np.square((selected-median)/19.))
  result=np.sum(selected*weights,axis=0)/weights.sum(axis=0)
  # Only a modest correction of the camera's low pass. No synthesis.
  result+=.446*(result-cv.GaussianBlur(result,(0,0),1.661))
  target=dst/f'strip{j}.png'
  cv.imencode('.png',np.clip(result+.5,0,255).astype('uint8'))[1].tofile(target)
  print(f'[{j+1}/4] {len(selected)} views → {target}',file=sys.stderr,flush=True)
if __name__=='__main__':register(*sys.argv[1:])

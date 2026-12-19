"""Estimate the downlight reflected in the ticket machine at 329–331 s."""
import cv2,json,sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from terminalplan import K,A,toe
def measure(movie):
 cfg=json.loads(Path(__file__).with_name('doortrack.json').read_text(encoding='utf8'))
 cam=cv2.VideoCapture(movie)
 cam.set(cv2.CAP_PROP_POS_FRAMES,9870)
 slope=K['slope']
 N=np.array([np.cos(A),np.sin(A),0.])
 U=np.array([0,0,1])*np.cos(slope)+N*np.sin(slope)
 N=np.cross(np.array([np.sin(A),-np.cos(A),0.]),U)
 base=np.array(toe(0,(K['sill']-K['start'])*np.tan(slope),K['sill']))+N*.002
 pts=[]
 for f in range(61):
  ok,img=cam.read()
  assert ok
  if f%5:continue
  i=min(47,int(np.rint(f*24/30)))
  ctr,quat=cfg['samples'][i]
  r=Rotation.from_quat(np.roll(quat,-1)).as_matrix()
  focus=cfg['focal']*852/36
  ctr=np.array(ctr)
  def screen(p):
   q=r.T@(p-ctr)
   q=q[:2]*[1,-1]/-q[2]
   return q*focus*(1+cfg['k']*(q@q))+[426,240]
  quad=np.array([screen(base+U*u+[np.sin(A)*v,-np.cos(A)*v,0]) for u,v in [(.021,-.165),(.021,.165),(.125,.165),(.125,-.165)]])
  gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
  mask=np.zeros_like(gray)
  cv2.fillConvexPoly(mask,np.int32(quad),255)
  g=np.float64(cv2.GaussianBlur(gray,(7,7),1.35))*(mask>0)
  if g.max()<156:continue
  x,y=cv2.minMaxLoc(g)[-1]
  cy,cx=np.mgrid[:480,:852]
  w=np.where((cx-x)**2+(cy-y)**2<75,np.maximum(g-136,0),0)
  p=np.array([np.sum(cx*w),np.sum(cy*w)])/w.sum()
  point=(p-[426,240])/[focus,-focus]
  a=point.copy()
  for k in range(5):a=point/(1+cfg['k']*(a@a))
  ray=r@np.r_[a,-1.]
  hit=ctr+ray*(N@(base-ctr)/(N@ray))
  bounce=ray-2*N*(ray@N)
  lit=hit+bounce*((3.105-hit[2])/bounce[2])
  pts.append(lit)
  print(f,p.round(1),lit.round(3))
 print('Median',np.median(pts,axis=0).round(3),'Range 25-75',np.percentile(pts,[25,75],axis=0).round(3))
if __name__=='__main__':measure(sys.argv[1])


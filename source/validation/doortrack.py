"""Entrance, 28 November. Track the undistorted principal ray looking
through the front door at the TV, right kiosk, poster, plinth and counter.
Coordinates in the public metadata describe the camera only.
"""
import numpy as np
from pathlib import Path
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from scipy.ndimage import gaussian_filter1d
import cv2,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import terminal_solve as ts
from terminalplan import fit,K,toe,A
height=480;width=852
K0=fit['cameras'][0]['camera']
X=ts.form([K[k] for k,v,s in ts.dims])
points={
 'tvlt':(551,121),'tvrt':(757,98),'tvrb':(761,260),'tvlb':(563,251),
 'alarm':(535,212),'bell':(533,71),
 'topL':(572,256),'peak':(622,256),'topR':(681,266),
 's0':(580,278),'s1':(669,284),'s2':(654,371),'s3':(566,358),
 'a1':(558,275),'a2':(543,352),
 'lipL':(550,428),'lipR':(651,448),'bayL':(556,375),'bayR':(656,390),
 'e':(592,427),'p':(635,438),'port':(605,407),
 'btl':(197,188),'btr':(276,182),'bbr':(285,363),'bbl':(216,377),
 'joint':(108,341),'jointLow':(118,433),'counter':(174,308)
}
def fitcam(target,p0,tracks,predict):
 keys=list(target);xx=np.array([X[k] for k in keys])
 yy=np.array([target[k] for k in keys])
 denom=np.array([2.11 if j<22 else 5.31 if j<26 else 9.85 for j in range(len(keys))])[:,None]
 def error(v,raw=False):
  par=[*v,*K0[6:]]
  pred=ts.project(par,xx)
  if raw:return pred-yy
  order=(pred-yy)/denom
  penalties=(np.array(v)-p0[:6])/[35,23,.036,.076,.032,.031]
  relative=(ts.project(par,tracks)-predict)/1.41 if len(tracks) else np.array([])
  return np.r_[order.ravel(),penalties,relative.ravel()]
 r=least_squares(error,p0[:6],loss='soft_l1',x_scale='jac',f_scale=1.8,max_nfev=33)
 return [*r.x,*K0[6:]],np.median(np.linalg.norm(error(r.x,True),axis=1))
def motion(video,out):
 cv2.setNumThreads(1)
 cap=cv2.VideoCapture(str(video))
 assert cap.isOpened() and round(cap.get(cv2.CAP_PROP_FPS))==30
 cap.set(cv2.CAP_PROP_POS_FRAMES,9870)
 seq={}
 for f in range(-30,32):
  ok,a=cap.read();assert ok and a.shape[:2]==(480,852)
  seq[f]=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
 cap.release()
 px=np.array(list(points.values()),np.float32)
 p0,s=fitcam(points,K0,[],[])
 baseproj=ts.project(p0,[X[k] for k in points])
 allcam=[]
 for i in range(-30,32):
  # Pre-align with a projective fit to the interior. Exclude the close
  # frame and spectators before refining each surveyed corner locally.
  mask=np.zeros_like(seq[0]);mask[21:385,20:352]=255;mask[37:424,533:781]=255
  anchors=cv2.goodFeaturesToTrack(seq[0],350,.004,9,mask=mask)
  tr,st,er=cv2.calcOpticalFlowPyrLK(seq[0],seq[i],anchors,None,winSize=(23,23),maxLevel=4)
  ins=(st.ravel()>0)&(er.ravel()<21.)
  H,good=cv2.findHomography(anchors[ins],tr[ins],cv2.RANSAC,2.45)
  prior=cv2.perspectiveTransform(px.reshape(-1,1,2),H).reshape(-1,2)
  q,o,e=cv2.calcOpticalFlowPyrLK(seq[0],seq[i],px,prior.copy(),flags=cv2.OPTFLOW_USE_INITIAL_FLOW,winSize=(33,33),maxLevel=1)
  p2,o2,e2=cv2.calcOpticalFlowPyrLK(seq[i],seq[0],q,px.copy(),flags=cv2.OPTFLOW_USE_INITIAL_FLOW,winSize=(33,33),maxLevel=1)
  keep=(o.flatten()>0)&(o2.flatten()>0)&(np.linalg.norm(p2-px,axis=1)<1.61)&(e.flatten()<21.)&(np.linalg.norm(q-prior,axis=1)<7.9)
  if keep.sum()<14:print('low support',i,int(keep.sum()),int(good.sum()))
  called={key:q[h] for h,key in enumerate(points) if keep[h]}
  args=[X[k] for k in called]
  pred=baseproj[keep]+q[keep]-px[keep]
  c,r=fitcam(called,p0,args,pred)
  allcam.append([i,c,int(keep.sum()),r,float(np.median(np.linalg.norm(ts.project(c,args)-pred,axis=1)))])
 print('Frames, minimum feature count',len(seq),min(k[2] for k in allcam))
 print('Median absolute and relative projection residuals in px',np.median([k[3:5] for k in allcam],axis=0))
 tsamples=np.arange(-30,32)
 grid=np.arange(-24,24)*30/24
 P=np.array([k[1] for k in allcam])
 P=gaussian_filter1d(P,.724,axis=0)
 P=np.array([np.interp(grid,tsamples,a) for a in P.T]).T
 rows=[]
 for row in P:
  v,rr=ts.orient(row)
  yaw=Rotation.from_euler('z',A-np.pi/2).as_matrix()
  camera=yaw@rr.T@np.diag([1,-1,-1])
  quat=np.roll(Rotation.from_matrix(camera).as_quat(),1)
  if rows and np.dot(quat,rows[-1][1])<0:quat=-quat
  rows.append((list(toe(*v)),list(quat)))
 print('Midpoint pose',rows[24])
 result=dict(source='https://www.bilibili.com/video/BV1mU1Lz9ES8/?t=329',time=[329,331],fps=24,
  sensor=36,focal=K0[6]*36/852,k=K0[7],samples=rows,count=int(min(k[2] for k in allcam)),
  median=np.median([k[3:5] for k in allcam],axis=0).tolist())
 out.write_text(json.dumps(result,separators=(',',':')),encoding='utf8')
if __name__=='__main__':motion(Path(sys.argv[1]),Path(sys.argv[2]))


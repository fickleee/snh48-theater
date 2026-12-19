"""Photo-fit of the centre aisle. Units inferred from the existing foyer doors.
Local x toward camera right (looking away from stage), y toward stage, z upward.
The stair and doorway edges constrain the fit. Input is 852x480 pixels.
https://www.bilibili.com/video/BV1nayLzkEhA/?p=15&t=1828 (2026-11-22)
Frame keys in seconds. Unknown focal length, shared width and height.
The passage dimensions, riser index and camera positions are estimates.
Absolute scale comes from the assumed row pitch and doorway size.
Five frames in one continuous pan share errors, so residuals measure
agreement with these annotations only. Use Python + scipy outside Blender.
"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
# Frame label -> left stair corners, right stair corners,
# outer lintel left+right at brick line, inner jamb upper left,
# upper right, lower right. Measurements are approximate.
refs={
 '1826.8':([(85,408),(139,318),(220,245),(253,187),(304,151),(323,111),(356,90),(372,61),(394,46),(406,26),(422,14)],
  [(789,451),(768,349),(742,266),(733,204),(713,159),(708,117),(697,90),(691,61),(685,44),(683,23),(678,13)],
  [None,(665,96),None,(655,125),(646,367)]),
 '1827.4':([None,(118,310),(204,239),(235,179),(287,142),(307,104),(343,81),(356,53),(383,38),(392,17),(408,7)],
  [None,(758,346),(731,265),(718,199),(698,156),(693,115),(682,88),(679,60),(672,43),(669,20),(666,7)],
  [(437,89),(652,92),None,(641,120),(630,364)]),
 '1828.0':([None,(38,332),(139,244),(176,176),(240,131),(262,85),(300,58),(316,25),(344,7)],
  [None,(787,364),(755,270),(743,201),(721,147),(713,94),(702,63),(697,30),(691,9)],
  [(414,67),(664,70),None,(652,103),(640,388)]),
 '1828.3':([None,(2,341),(127,249),(164,174),(230,129),(254,81),(294,54),(311,20),(340,1)],
  [None,(802,375),(770,277),(755,195),(729,144),(717,91),(710,55),(705,21),(699,1)],
  [(414,62),(676,65),(429,94),(662,100),(652,398)]),
 '1828.6':([None,None,(108,261),(149,186),(218,136),(246,85),(287,56),(305,19)],
  [None,(824,400),(785,294),(774,213),(751,154),(743,98),(728,65),(722,25)],
  [(414,66),(688,69),(429,99),(675,106),(663,421)])}
def cam(xyz,params):
 x,y,h,a,b,c,l=params
 rot=Rotation.from_rotvec([a,b,c]).as_matrix()
 p=(np.array(xyz)[:,[0,2,1]]*[1,-1,-1]+[-x,h,y])@rot.T
 return (l*p[:,:2]/p[:,2:])+[426,240]
def project(p,i,run=.445):
 w,h,depth,rise,lag,jamb,overhead,offset,dy=p[:9]
 model=[]
 for side in [-1,1]:
  for j in range(11):
   model.append([side*(.5*w+offset),depth+(10-j)*run+lag*(j%2),rise*(j+i)])
 model.extend([[-w/2,0,h+overhead],[w/2,0,h+overhead],
   [-w/2+jamb,-dy,h],[w/2-jamb,-dy,h],[w/2-jamb,-dy,0]])
 return np.array(model)
def obs(tup):
 return np.array([v if v is not None else [np.nan,np.nan] for row in tup[:2] for v in (row+[None]*(11-len(row)))]+[x if x is not None else [np.nan,np.nan] for x in tup[2]])
def fit(data,ix=7,run=.445,height=2.22,W=1.84,sw=1.8):
 observations=[obs(row) for row in data.values()]
 def err(p):
  w,h,depth,rise,lag,jamb,overhead,offset,dy=p[:9]
  scene=project(p,ix,run)
  res=[]
  for j,(key,tup) in enumerate(data.items()):
   x=p[9+7*j:16+7*j]
   pred=cam(scene,x)
   d=pred-observations[j]
   res.extend(d[np.isfinite(d)]/2.55)
   res.extend((x-[0,9.,1.57,0,0,0,760])/[.5,3,.27,.21,.33,.045,430])
   if j:res.append((x[-1]-p[15])/58)
  res.extend((p[:9]-[W,height,2,.152,0,.078,.222,.004,.038])/[sw,.05,1.,.016,.107,.041,.065,.009,.016])
  res.extend([(w-2*jamb-1.69)/.05])
  return np.array(res)
 p=[W,height,1.9,.154,.05,.087,.219,0.,0.]
 for j,key in enumerate(data):
  p+=[0.,9.46-.25*j,1.57,.05,.127,.03,917]
 r=least_squares(err,p,loss='soft_l1',max_nfev=88,ftol=1.e-7,x_scale='jac')
 return r

def measure(ix=7,pitch=.89,lock=None):
 pitch*=.5
 r=fit(refs,ix,run=pitch,W=1.80 if lock is None else lock,sw=10 if lock is None else .0001)
 assert r.success,r.message
 p=r.x
 diffs=[cam(project(p,ix,pitch),p[9+7*j:16+7*j])-obs(row) for j,row in enumerate(refs.values())]
 dist=np.linalg.norm(diffs,axis=2)
 return dict(width=p[0],jamb=p[0]-2*p[5],step=pitch-p[4],points=np.isfinite(dist).sum(),
   median=np.nanmedian(dist),p90=np.nanpercentile(dist,90))
if __name__=='__main__':
 import sys
 from pathlib import Path
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
 from datum import MIDDLE
 for j,p in [(6,.89),(7,.852),(7,.89),(7,.93),(8,.89)]:
  d=measure(j,p)
  print('riser',j,'pitch',p,'width %.3f m   door %.3f m   median %.2f px'%(d['width'],d['jamb'],d['median']))
 for w in [1.328,MIDDLE]:
  d=measure(lock=w)
  print('fixed %.3f m: %d landmarks, %.2f / %.2f px (median / P90)'%(w,d['points'],d['median'],d['p90']))

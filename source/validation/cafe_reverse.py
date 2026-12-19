"""Cross-check the two columns and light bar from the Mini Live platform.
Observations in public 690 x 518 album reproductions. No measurements
are asserted. Focal length and lens distortion have broad priors.
"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cafeplan import STAGE,CENTRES,FLOOR,BACK
marks=[
 # centre of fresnels L+R and box, heads and apparent diameters of columns,
 # top corner at x=-2.34, wall reveal and the stage front lip.
 ('SNH48-李佳恩- 06/09 · 1',[(319,89),(405,90),(364,92),(438,98,41),(406,126,21),(254,109),421]),
 ('SNH48-宁轲 05/05 · 4',[(300,25),(394,26),(349,27),(437,34,40),(400,76,23),(230,56),342]),
 ('SNH48-宁轲 05/05 · 6',[(291,14),(413,14),(356,13),(478,13,57),(437,58,32),(193,43),424])]
def project(p,xyz):
 x,y,z,a,b,c,f,k=p
 q=(np.atleast_2d(xyz)-[x,y,z])[:,[1,2,0]]*[-1,-1,1]
 q=q@Rotation.from_rotvec([a,b,c]).as_matrix().T
 t=q[:,:2]/q[:,2:]
 return t*(1+k*np.sum(t*t,axis=-1,keepdims=True))*f+[345,259]
# The two fixtures share a rail. The wall return and both columns are held
# fixed against the independent multi-view solution in cafe_fit.py.
def fit():
 base=np.array([-7.817,10.977,2.223,.342,.063,0.,253.,0])
 sd=np.array([.511,.338,.37,.182,.125,.019,47,.016])
 rig=np.array([-4.414,10.966,.624,3.273,10.837,3.24,-2.34,13.649])
 sig=np.array([.133,.105,.048,.083,.093,.084,.284,.175])
 start=np.r_[np.tile(base,3),rig];prior=np.r_[np.tile(sd,3),sig]
 def errors(p,r,obs):
  x,y,s,z,l,h,A,B=r
  fix=[(x,y+s,z),(x,y-s,z),(x-.166,l,h)]
  columns=[(u,v,3.611) for u,v in CENTRES[::-1]]
  pts=project(p,fix+columns+[(A,B,3.604)])
  uv=np.array([o[:2] for o in obs[:6]])
  delta=pts-uv
  widths=[project(p,[(x,y-.3,z),(x,y+.3,z)]).ravel()[[0,2]] for x,y,z in columns]
  errs=[l-r-m[2] for (l,r),m in zip(widths,obs[3:5])]
  lip=project(p,(BACK+2.813,STAGE,FLOOR+.167))[0,1]-obs[-1]
  return delta,np.array(errs),lip
 def data(v):
  return [errors(p,v[-8:],obs) for p,(_,obs) in zip(v[:24].reshape(-1,8),marks)]
 def fun(v):
  residual=[(v-start)/prior]
  for d,w,h in data(v):
   residual.extend([(d/np.array([[3,4],[3,4],[4,4],[5,13],[6,8],[7,7]])).ravel(),w/4.8,[h/9]])
  return np.concatenate(residual)
 a=least_squares(fun,start,x_scale=prior,loss="soft_l1")
 return a.x[:24].reshape(-1,8),a.x[-8:],data(a.x)
if __name__=='__main__':
 cams,rig,errors=fit()
 print("Estimated rail, box and return",rig.round(3))
 for p,(name,obs),(d,w,h) in zip(cams,marks,errors):
  print(name,p.round(3))
  print('px median',np.median(np.linalg.norm(d,axis=1)).round(2),'widths',w.round(1),'lip',round(h,2))
  print('left side',project(p,[(-2.34,17.92,3.604),(-2.34,13.649,3.604),(-2.34,14.047,3.471),(-3.64,17.92,2.317),(-2.34,17.92,2.317)]).round(1).tolist())

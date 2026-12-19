"""Compare a straight front bank with the shallow, splayed ends in the model.
All observations in 852 × 480 images. We fit lens, pose and weak distortion
separately to each view. The intended use is a shape test. It does not by
itself measure a physical radius. See stage_solve.seat for rows 2–4.
"""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from stage_solve import projection,seat
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from stageplan import seat_arc
# BV1GN9TBrEg9 02:41.87 and BV1nayLzkEhA P15 29:42.20. Leading
# high points of the beech arms in order from wall towards aisle.
A=np.array([(488.6,274),(497,281),(506,289),(514,300),(521,313),(532,327),(543,347.5),(556,376.5),(574,417),(598,474)])
N=np.array([(502,272.5),(516.5,283.5),(529,298),(544,314),(555,332.5),(570.5,352.5),(586.5,379.5),(602,411),(623,454)])

def offsets(x,row,curve):
 if not curve:return np.zeros_like(x),np.zeros_like(x)
 return np.array([seat_arc(i-1,xi) for xi,i in zip(x,row)]).T
def fit(uv,curve,k0=0):
 start=np.array([.595,14.848,7.468,-1.518,-.117,0,927.,k0])
 sd=np.array([1.401,.764,.396,.328,.268,.035,363.,.049])
 x=1.649+11.5*.537-np.arange(len(uv))*.537
 dy,yaw=offsets(x,np.ones_like(x),curve)
 xyz=np.c_[x-.195*np.sin(yaw),14.003+dy+.195*np.cos(yaw),x*0+5.935+.645]
 def err(p):return projection(p,xyz)-uv
 def cost(p):
  return np.r_[(p-start)/sd,(err(p)/np.linspace(1.53,2.7,len(uv))[:,None]).ravel()]
 sol=least_squares(cost,start,x_scale=sd,loss='soft_l1',max_nfev=350)
 return sol.x,err(sol.x),float(np.sqrt(np.mean(np.linalg.norm(err(sol.x),axis=1)**2)))
def tags(curve):
 j=json.loads(Path(__file__).with_name('stage_landmarks.json').read_text(encoding='utf8'))
 errors=[]
 for k in ('n22','n5r'):
  uv=np.array(seat[k])
  row,num,u,v=uv.T
  x=1.649+.537*(num//2)
  dy,yaw=offsets(x,row,curve)
  xyz=np.c_[x+.3274*np.sin(yaw),14.003-.89*(row-1)+dy-.3274*np.cos(yaw),5.935+1.111+.301*(row-1)]
  p=j['pose'][k]['params']
  errors.append(projection(p,xyz)-uv[:,2:])
 e=np.vstack(errors)
 return np.sqrt((e**2).sum(axis=1).mean()),e
if __name__=='__main__':
 for key,uv in [('April',A),('November',N)]:
  a=fit(uv,False);b=fit(uv,True)
  print(key,len(uv),'points, straight / model RMS px:',round(a[-1],2),round(b[-1],2))
  for k in (-.09,0,.09):
   assert fit(uv,True,k)[-1]<fit(uv,False,k)[-1]*.52
  print('camera',b[0].round(4))
 a=tags(False)[0];b=tags(True)[0]
 print('Rows 2–4, 8 tags, fixed cameras, straight / model RMS px:',round(a,2),round(b,2))
 assert b<=a
 for j in (0,1,7):
  dy,yaw=seat_arc(j,1.649+.537*11)
  print(j+1,'outer chair advance, yaw',round(dy,4),round(np.degrees(yaw),3))
 assert seat_arc(7,3.797)==(0.,0.)

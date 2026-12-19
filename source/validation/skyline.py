"""Reproduce the angular fit to the July walk. A small pixel residual
does not imply a survey-grade distance for these remote silhouettes.
"""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from skyline import DRUM,SLAB,WEST,NORTH_Y
meta=json.loads(Path(__file__).with_suffix('.json').read_text(encoding='utf8'))
views=meta['views']
f,cx,cy,k=meta['intrinsics']
theta=np.arange(128)*np.pi/64
circle=np.column_stack([np.cos(theta),np.sin(theta),np.zeros_like(theta)])
def project(view,points):
 xyz=(np.asarray(points)-view['c'])@np.array(view['R']).T
 xy=xyz[...,:2]/xyz[...,2:]
 return (cx,cy)+xy*f*(1+k*np.sum(xy**2,axis=-1,keepdims=True))
def ray(view,p):
 xy=(np.array(p)-[cx,cy])/f
 q=xy
 for _ in range(5):q=xy/(1+k*q@q)
 return np.r_[q,1.]@np.array(view['R'])
def cylinder(x):
 X,Y,r,h=x
 residuals=[]
 for data in views.values():
  if not data['sides']:continue
  for s,group in zip([-1,1],data['sides']):
   for p in group:
    d=ray(data,p)
    v=np.array([X,Y])-data['c'][:2]
    normal=np.array([d[1],-d[0]])
    residuals.append((v@normal/np.linalg.norm(normal)+s*r)/np.linalg.norm(v)*f)
  if data['roof']!=None:
   edge=project(data,circle*r+[X,Y,h])
   residuals.append((edge[:,1].min()-data['roof'])*.6)
 return np.asarray(residuals)
def uprights(x):
 u,v,a,b,h=x
 res=[]
 for data in views.values():
  if not data['uprights']:continue
  p,q=data['uprights']
  if p:res.extend(project(data,[u,v,h])-p)
  if q:res.extend((project(data,[a,b,h-.5])-q)*(1. if p else .791))
 return np.r_[res,(u-a)*.15]
def houses():
 # July. A roof step, a rooftop frame, a sand-coloured head and two
 # right-hand steps. A few pixels of parallax cannot fix the distance.
 checks={'30133':[(301,303),(352,298),(417,295),(442,301),(463,301)],
         '34000':[(110,273),(176,270),(253,270),(281,281),(302,279)],
         '76067':[(36,273),(111,270),(199,269),(228,276),(254,277)]}
 roof=np.array([b[:3] for b in WEST])
 for label,ref in checks.items():
  v=views[label]
  old=project(v,[[-87.,39.,36.1],[-69.,46.,33.]])
  err=np.linalg.norm(project(v,roof)-ref,axis=1)
  print('Western roofs at',label,'ms / pixels',err.round(2),
        'previous roof heights at',old[:,1].round(1))
  assert err.max()<5.
 # Independent solve from the star tips and poster jambs on Harbin Road.
 # Only a bearing at one depth is constrained. Roof detail is approximate.
 yaw,el,roll=np.radians([-39.842,10.855,3.943])
 n=np.array([np.sin(yaw)*np.cos(el),np.cos(yaw)*np.cos(el),np.sin(el)])
 r=np.array([np.cos(yaw),-np.sin(yaw),0.]);b=np.cross(n,r)
 v={'c':[17.303,-4.376,1.512],
    'R':[r*np.cos(roll)-b*np.sin(roll),b*np.cos(roll)+r*np.sin(roll),n]}
 pred=project(v,[[-7.8,NORTH_Y-4.,24.5],[5.1,NORTH_Y,26.68],[15.5,NORTH_Y,26.68],[17.14,NORTH_Y,24.18]])
 print('North return at 143933 ms / pixels',pred.round(1))
 assert np.linalg.norm(pred-[(679,249),(746,237),(806,232),(818,244)],axis=1).max()<8.
if __name__=='__main__':
 houses()
 for fn,start,init in [(cylinder,[-91.,125.,22.,105.],DRUM),(uprights,[-232,46,-222,77,146],(*SLAB[0],*SLAB[1],SLAB[2]))]:
  result=least_squares(fn,start,loss='soft_l1')
  print(fn.__name__,result.x.round(3),'residuals / nominal pixels',np.percentile(abs(fn(init)),[50,95,100]).round(3))
  assert abs(fn(init)).max()<4
  assert np.allclose(result.x,init,atol=.026)


"""Perspective cross-check at the shop, 2026-11-28.
Uses the already fitted cabinet cameras and a third time with tracked motion.
The terminal bundle has stronger constraints in the foreground. The room
behind it has systematic errors, so report the independent vanishing lines.
"""
from pathlib import Path
import json,sys
from math import atan2,pi,degrees,cos,sin
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
folder=Path(__file__).resolve().parent
sys.path[:0]=[str(folder.parent),str(folder)]
from terminalplan import fit,K,A,toe
from terminal_solve import orient
source='https://www.bilibili.com/video/BV1mU1Lz9ES8/'
def lenses():
 out={}
 for i,t in [(1,389.967),(2,269.51),(3,236.)]:
  par=fit['cameras'][i]['camera']
  v,R=orient(par)
  out[t]=(np.array(toe(*v)),Rotation.from_euler('z',A-np.pi/2).as_matrix()@R.T,*par[6:])
 d=json.loads((folder/'doortrack.json').read_text())
 p,q=d['samples'][24]
 out[330.]=(np.array(p),Rotation.from_quat(np.roll(q,-1)).as_matrix()@np.diag([1,-1,-1]),d['focal']*852/36,d['k'])
 return out
cams=lenses()
def ray(i,u,v):
 p,R,f,k=cams[i]
 a=(np.array([u,v])-[426,240])/f;b=a
 for _ in range(10):b=a/(1+k*(b@b))
 return R@np.r_[b,1]
def at(i,u,v,z=.404,a=2):
 p=cams[i][0];t=ray(i,u,v)
 return p+t*((z-p[a])/t[a])
def project(i,w):
 p,R,f,k=cams[i]
 q=R.T@(np.array(w)-p);a=q[:2]/q[2]
 return a*f*(1+k*(a@a))+[426,240]
def tri(pts):
 def res(v):return np.concatenate([project(i,v)-q for i,q in pts.items()])
 r=least_squares(res,[3,6,1.5],loss='soft_l1',f_scale=4)
 return r.x,round(float(np.sqrt((r.fun**2).mean())),1)
T={
'arch':{330:(176,64),389.967:(152,14),236:(243,32)},
'track':{330:(227,65),389.967:(206,20),236:(291,37)},
'recess':{330:(60,169),389.967:(30,117),236:(129,151)},
'shoulder':{330:(75,197),389.967:(48,145),236:(151,179)},
'plate':{389.967:(365,264),236:(442,294)},
'bin':{389.967:(351,209),236:(420,231)},
'stand':{330:(196,188),389.967:(169,143),236:(281,166)},
'notice':{330:(361,157),389.967:(336,123),236:(409,138)},
'notetop':{330:(31,288),236:(161,273)},
}
rails={330:[(227,66,369,27),(217,64,368,22),(186,55,350,0),(179,62,362,1)],
389.967:[(206,22,307,-1),(197,19,283,0)],
269.51:[(202,17,255,0),(193,15,242,0),(146,16,192,1)],
236:[(293,36,462,0),(282,34,438,0),(244,32,343,8)]}
soffits={330:(233,98,373,99),389.967:(210,56,366,67),269.51:(265,50,393,39),236:(334,74,387,74)}
def bearing(i,line):
 x,y,u,v=line;dx,dy=(at(i,u,v,3.25)-at(i,x,y,3.25))[:2]
 return degrees(atan2(dy,dx))
def solve():
 diag={}
 for k,lines in rails.items():
  a=[bearing(k,s) for s in lines]
  diag[k]=(round(float(np.median(a)),2),round(bearing(k,soffits[k]),2))
 # Each camera has a vote. Multiple edges in a single view are correlated.
 yaw=np.median([d[0] for d in diag.values()])
 print('Ceiling track, oak return / degree',diag)
 print('Median track angle',round(yaw,2),'spread',np.round(np.ptp([d[0] for d in diag.values()]),2))
 print('Feature, location / m, reprojection RMS / px')
 for k,v in T.items():
  w,e=tri(v);print(k,np.round(w,3),e)
 print('Glass stiles at Y = -0.053 / m')
 for u in (392,508,787,816):
  print(u,round(float(at(330,u,239,-.053,1)[0]),4))
 angle=degrees(atan2(*(at(330,318,450)-at(330,191,411))[:2][::-1]))
 print('Inlay bearing',round(angle,2))
 return yaw
if __name__=='__main__':solve()

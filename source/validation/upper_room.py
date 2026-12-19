"""Cross-check of the south window, queue floor and the end of the SII wall.
Direct 360 x 640 camera frames from BV1K4b86MEti, August 2026, 03:03–03:05.
All X are relative to the formula wall and negative in the upper lobby.
The 254 mm frame is a scale assumption inherited from wallfit.py.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from scipy.optimize import least_squares
from math import sin,cos
from datum import TEAM_Y,TEAM_PITCH,TEAM_Z
SOURCE='https://www.bilibili.com/video/BV1K4b86MEti/?t=183'
# Frame time [ms], then TL TR BR BL, seen on the outside rails.
controls={
 183400:{2:[None,(0,173),(54,296),None],3:[(24,170),None,None,(71,289)]},
 183467:{2:[None,(35,185),(81,307),None],3:[(58,181),None,None,(98,298)]},
 183600:{2:[(10,209),(107,206),(138,319),(52,350)],3:[(128,204),None,None,(156,314)]},
 183733:{1:[None,(65,228),(94,365),None],2:[(92,227),(180,225),(202,337),(119,359)],3:[(200,224),(260,223),(276,316),(219,332)]},
 183867:{1:[(31,241),(151,241),(170,378),(48,396)],2:[(176,240),(260,239),(275,354),(191,369)]},
 184000:{0:[None,(93,245),(101,399),None],1:[(125,246),(235,247),(246,385),(133,395)],2:[(263,247),(353,249),None,(273,380)]},
 184133:{0:[(50,246),(179,245),(183,398),(49,402)],1:[(209,246),(328,246),(336,392),(212,397)]},
 184333:{0:[(157,239),(287,234),(290,396),(156,393)],1:[(322,233),None,None,(324,397)]},
 184600:{0:[(238,238),None,None,(238,405)]}}
# Hand-labelled bands and skirting; these points are withheld from camera fit.
floor={
 183400:[(109,368),(123,370),(322,285),(343,281),(306,352),(277,355)],
 183467:[(134,378),(148,378),(304,372),(334,372)],
 183600:[(22,501),(186,399),(201,401),(36,509),(86,541),(111,555)],
 183733:[(86,501),(247,420),(263,424),(101,511),(149,551),(170,568)],
 183867:[(159,507),(320,448),(340,453),(172,519)],
 184000:[(238,519),(250,533)],
 184133:[(56,558),(54,579),(328,536),(338,553)],
 184333:[(43,536),(172,548),(166,569),(24,555),(119,477)],
 184600:[(122,563),(269,595),(263,622),(102,586),(198,494),(135,464)]}
def matrix(yaw,pitch,roll):
 d=np.array([cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)])
 r=np.array([sin(yaw),-cos(yaw),0])
 b=np.cross(r,d)*-1
 return np.array([r*cos(roll)+b*sin(roll),b*cos(roll)-r*sin(roll),d])
def shoot(params,uv=None,points=None,f=406.85,k=.01344):
 c=np.array(params[:3]);M=matrix(*params[3:])
 if uv is None:
  v=(np.array(points)-c)@M.T
  q=v[:,:2]/v[:,2,None]
  return [180,320]+f*q*(1+k*(q*q).sum(axis=1,keepdims=True))
 v=(np.array(uv)-[180,320])/f;q=v.copy()
 for i in range(6):q=v/(1+k*(q*q).sum(axis=1,keepdims=True))
 return np.c_[q,np.ones(len(q))]@M
def fit(j,f=406.85,k=.01344):
 raw=[];pix=[]
 for team,pts in controls[j].items():
  for (u,v),uv in zip([(1,1),(-1,1),(-1,-1),(1,-1)],pts):
   if uv:
    raw.append([-.038,TEAM_Y-TEAM_PITCH*team+.673*u,TEAM_Z+.807*v])
    pix.append(uv)
 if j in (183400,183467,183600):
  points=[(216,172),(243,261),(201,136)] if j==183400 else [(244,186),(269,275),(228,150)] if j==183467 else [None,(328,303),None]
  for X,Z,uv in zip([-2.012,-2.012,-1.782],[1.611,.332,2.137],points):
   if uv:
    raw.append([X,.412,Z]);pix.append(uv)
 seed=[-4.,4.7,1.58,(j-184133)*.001,-.042,0.]
 if j<183733:seed=[-4.38,5.39,1.29,-1.037,-.246,.27]
 if j==184600:seed=[-3.5,5.45,1.54,.37,-.06,-.02]
 def err(p):
  e=(shoot(p,points=raw,f=f,k=k)-pix).ravel()
  return np.r_[e,(p[2]-1.54)/.163,(p[4]+.066)/.103,(p[3]-seed[3])/.37]
 r=least_squares(err,seed,loss='soft_l1')
 return r.x,np.linalg.norm(r.fun[:-3].reshape(-1,2),axis=1)
def plane(p,uv,d=0,i=2,f=406.85,k=.01344):
 rays=shoot(p,uv=uv,f=f,k=k)
 return p[:3]+rays*((d-p[i])/rays[:,i,None])
if __name__=='__main__':
 for j,marks in floor.items():
  p,r=fit(j)
  print(j,p.round(3),'residual px',r.round(1))
  print(plane(p,marks)[:,:2].round(3))

"""Projection of the front bank, the cue screens and the central sphere.
Landmarks in the 690 px public album reproductions; display width from
validation/prompters.py. The depth of the upper lighting line has no survey.
"""
from prompters import project
import sys
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
X=(2.766,1.023,-.719,-2.462)
Y=(18.8065,20.151,21.496)
anchors=[(x,y,5.371) for y in Y for x in X]+[(x,15.426,6.302) for x in (.761,-.761)]+[(1.19,17.292,5.551),(-1.19,17.292,5.551)]
OBS=[
('SNH48-宁轲 2026.05.05 album 1',[
 (134,306),(263,306),(390,305),(518,304),(43,355),(226,353),(408,351),(589,349),None,None,None,None,
 (307,215),(364,215),(247,278),(409,278)]),
('SNH48-宁轲 2026.05.05 album 3',[
 (169,320),None,None,(506,321),(107,350),(264,349),(412,349),(562,351),None,None,None,None,
 (320,246),(376,246),None,None]),
('SNH48-李佳恩- 2026.06.09 album 3',[
 None,None,None,None,(86,325),(257,325),(427,325),(600,325),None,None,None,None,
 (313,201),(372,201),None,None])]
spots=[[120,177,197,220,243,253,299,312,358,373,417,429,451,471,492,531,548,569],
[142,194,215,235,258,269,312,325,369,384,429,441,459,482,503,543,559,579],
[124,181,202,224,248,259,307,321,368,383,429,442,461,485,506,544,560,581]]
fills=[[154,223,276,395,448,519],[173,239,289,407,461,529],[157,225,284,406,460,529]]
def camera(obs):
 p=np.array([.0,24.38,7.097,.01,0,0,402])
 sd=np.array([.83,.989,.375,.164,.109,.044,100])
 ok=np.array([i for i,x in enumerate(obs) if x is not None])
 x=np.array(anchors)[ok]
 q=np.array([obs[i] for i in ok])
 def err(c):return project(c,x)-[334,188]-q
 def fit(c):return np.r_[(err(c)/3.1).ravel(),(c-p)/sd]
 a=least_squares(fit,p,x_scale=sd,loss='soft_l1')
 return a.x,err(a.x)
def at(p,u,v,y):
 r=Rotation.from_rotvec(p[3:6]).as_matrix().T@np.array([(u-345)/p[-1],(v-194)/p[-1],1.])
 d=-r[[0,2,1]]
 return p[:3]+d*((y-p[1])/d[1])
if __name__=='__main__':
 for i,(_,obs) in enumerate(OBS):
  p,e=camera(obs)
  print(i,p.round(3),'fit med px',np.median(np.linalg.norm(e,axis=1)).round(2))
  for arr,yy,y in [(spots[i],[94,128,76][i],13.4),(fills[i],[113,146,94][i],11.6)]:
   rec=np.array([at(p,x,yy,y) for x in arr])
   print('x',rec[:,0].round(2),'z',round(rec[:,2].mean(),2))
  print('mirror',at(p,[327,339,338][i],[73,109,56][i],14.874).round(2))
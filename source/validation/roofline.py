"""Check the massing of the high west return, not an as-built survey.

2023-12-20 publication by 上海楼市行情, cover aerial (building shape only):
https://www.bilibili.com/video/BV1DK411b7k7/
Coordinates below use a crop of the 2160 x 3840 cover, origin (1242,1990)
magnified by 1.22. The image is cropped relative to the original photograph.
Its original intrinsic matrix is unknown: fitted camera and uncertain Z are
both approximations. Only use the solution for broad ranges. Service plant
and weathering are modelled independently, not fitted from the old picture.

July 11 street control: westline.json, matching elevation.json axes. All five
samples share very similar camera centres. They check the projected skyline
only, and should not be counted as five independent measurements of depth.
"""
from pathlib import Path
import sys,json
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent))
from roofdata import OUTSIDE,INSIDE,HIGH,START,END,LIP,OLD
from math import *
import numpy as np
from scipy.optimize import least_squares
# pixel coordinates in (x-1242,y-1990)*1.22
# silhouette point constraints in original visible street proportions
ctrl=[
 (-9.39,-.27,15.77,54,309,6),
 (9.39,-.27,15.77,566,605,7),
 (-4.84,-.3,16.83,171,350,10),
 (4.84,-.3,16.83,445,510,9),
 (-2.22,-.49,15.62,234,432,5),
 (2.22,-.49,15.62,353,499,5),
 (-2.149,-.04,13.85,219,469,5),
 (-2.149,-.04,12.284,215,490,5),
 (2.149,-.04,13.85,340,536,5),
 (2.149,-.04,12.284,336,557,5),
 (-2.149,-.04,10.32,211,534,5),
 (-2.149,-.04,8.83,208,553,5),
 (2.149,-.04,10.32,324,598,5),
 (2.149,-.04,8.83,318,618,5),
 (-2.149,-.04,6.94,202,593,5),
 (-2.149,-.04,5.47,199,612,5),
 (2.149,-.04,6.94,309,651,6),
 (-7.99,-.104,10.32,79,443,5),
 (-6.264,-.104,10.32,116,467,5),
 (-6.264,-.104,8.83,115,489,5),
 (-7.99,-.104,6.94,70,500,5),
 (-6.264,-.104,5.475,104,544,6)]
# Uncertain extremes; constraints for solving sightline, NOT feature set.
vsides=[
 ((57,309),(304,55),(0,1,0),4),
 ((254,263),(387,105),(0,1,0),3),
 ((572,601),(793,128),(0,1,0),5),
 ((118,226),(235,270),(1,0,0),9),
 ((86,454),(76,506),(0,0,1),3),
 ((373,326),(626,466),(1,0,0),13),
 ((57,306),(18,555),(0,0,1),7),
 ((439,513),(401,645),(0,0,1),4),
 ((192,411),(162,606),(0,0,1),5),
 ((163,351),(125,580),(0,0,1),6)]
def camera(v):
 a,ang,r,d,ex,ey,f,cx,cy=v[:9]
 F=np.array([-sin(a)*cos(ang),cos(a)*cos(ang),-sin(ang)])
 R=np.array([cos(a),sin(a),0]);D=np.cross(F,R)
 M=np.stack((R*cos(r)+D*sin(r),D*cos(r)-R*sin(r),F))
 K=np.array([[f,0.,cx],[0.,f,cy],[0.,0.,1]])
 A=K@M
 origin=np.array([0,0,15.7])-np.linalg.inv(A)@np.array([ex,ey,1.])*d
 return A,origin
def pr(v,p):
 A,c=camera(v)
 p=(np.asarray(p)-c)@A.T
 return p[...,:2]/p[...,2,None]
def plane(v,p,h=15.7,axis=2):
 A,c=camera(v)
 l=np.linalg.solve(A,(*p,1))
 return c+l*(h-c[axis])/l[axis]
initial=[.51,.83,0.,80,298,450,2460,-190,-55]
def error(v,report=False):
 a,b,r,d,ex,ey,f,cx,cy=v[:9];A,c=camera(v)
 C=np.array(ctrl);p=pr(v,C[:,:3])
 E=(p-C[:,3:5])/C[:,5:]
 ortho=[]
 for l,j,ax,w in vsides:
  ln=np.cross([*l,1],[*j,1]);pt=A@np.array(ax)
  z=(ln@pt)/(np.linalg.norm([pt[0]-cx*pt[2],pt[1]-cy*pt[2],pt[2]]))
  ortho.append(z/w)
 if report:print('Street facade median in aerial crop %.1f px' % np.median(np.linalg.norm(p-C[:,3:5],axis=1)))
 return np.r_[E.ravel(),ortho,(cx+196)/50,(cy+101)/169,(f-2360)/475,r/.06,(d-80)/22,(a-.51)/.19,(b-.83)/.13]
def walk():
 data=json.loads((base/'westline.json').read_text(encoding='utf8'))
 def projected(mark,c):
  q=np.array(c['rotation'])@(np.asarray(mark)-c['center'])
  uv=q[:2]/q[2]
  return uv*data['focal_px']*(1+data['k']*(uv@uv))+data['center_px']
 def deviation(mark):
  return np.array([np.linalg.norm(projected(mark,c)-c['lip']) for c in data['poses'].values()])
 for name,mark in [('Front block only',OLD),('West return',LIP)]:
  r=deviation(mark)
  print('%s / %.1f px median, %.1f px max' % (name,np.median(r),max(r)))
 assert max(deviation(LIP))<10
def aerial():
 v=least_squares(error,initial,loss='soft_l1').x
 error(v,True)
 for z in [HIGH-.32,HIGH+.23,HIGH+.76]:
  west,inside,bend=[plane(v,p,z)[:2] for p in [(304,61),(383,104),(151,220)]]
  print('If cap is %.1f m high, end Y ~ %.1f m, turn Y ~ %.1f m, width ~ %.1f m' % (z,(west[1]+inside[1])/2,bend[1],inside[0]-west[0]))
  assert max(abs(west[1]-END),abs(inside[1]-END))<1.9
  assert abs(bend[1]-START)<1.2 and abs(inside[0]-west[0]-(INSIDE-OUTSIDE))<.76
if __name__=='__main__':
 aerial()
 walk()


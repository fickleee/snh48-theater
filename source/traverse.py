"""Two uncut take options. Position, eye height, bearing, pitch and lens.

Positive angles turn to the left. The centreline avoids the handrails and
the knots on the stairs follow the landing elevations in route.py. Smooth
the ground track more finely than the gaze. No runtime script dependency.
"""
from math import *
import numpy as np
from route import level,total
F=level(0)
G=level(total)
L=level
# No roll: these are deliberate stabilised architectural walk-throughs.
# Frame, x, y, footing, camera height, bearing, pitch, lens.
# Stair lengths reserve just under half a second per riser. The gallery
# follows the third flight and the last frame precedes the blackout.
WALK=[
 (469,.05,-3.424,-.03,1.621,0,18,19.5),
 (508,.063,-1.372,.106,1.556,-.25,4,19.5),
 (526,.045,-.394,.34,1.588,1,2,19.42),
 (548,-.03,.806,F,1.59,5,-3,19.24),
 (563,-.339,1.652,F,1.574,22,-3,19.16),
 (589,-1.735,2.004,F,1.545,61,-2,17.55),
 (618,-3.13,1.976,F,1.548,35,-3,17.4),
 (640,-3.896,2.215,F,1.544,8,-4,17.3),
 (661,-3.98,2.89,F,1.535,2,-4,19.65),
 (688,-3.982,3.51,L(2.87),1.537,-7,2.3,20.06),
 (704,-3.982,3.961,L(4.37),1.53,-8.,1.6,20.28),
 (722,-3.972,4.40,L(5.83),1.523,3,1.7,20.63),
 (739,-3.99,4.99,L(6),1.532,36,1.9,20.82),
 (763,-4.438,5.427,L(6),1.528,84,6.5,20.95),
 (782,-4.769,5.458,L(6.36),1.515,94,10.6,21.8),
 (813,-5.427,5.453,L(9.68),1.531,97,11.8,22.52),
 (862,-6.49,5.382,L(14.64),1.531,98,10.9,22.81),
 (889,-7.03,5.291,L(16.94),1.52,98,9.2,22.45),
 (906,-7.36,5.176,L(18.6),1.526,98,7.72,21.78),
 (921,-7.55,5.283,L(19),1.526,98,7.35,21.34),
 (938,-7.719,5.275,L(19),1.524,116,0.84,21.5),
 (960,-7.911,5.185,L(19),1.516,169,-27.7,21.5),
 (986,-7.997,4.524,L(19),1.524,235,-15.7,21.5),
 (1012,-7.716,3.61,L(19),1.527,264,4.,21.5),
 (1026,-7.387,3.413,L(20.12),1.526,269,7,21.22),
 (1068,-6.303,3.382,L(24.34),1.529,270,5,20.28),
 (1107,-5.064,3.385,G,1.528,270,-2,19.92),
 (1128,-4.273,3.387,G,1.53,270,-3,19.83),
 (1154,-2.698,3.383,G,1.509,267,-1.5,19.759),
 (1189,-1.159,3.408,G,1.517,277,-1.8,20.216),
 (1211,-.357,3.629,G,1.501,309,-4,19.284),
 (1236,.005,4.365,G,1.534,355,-6,18.835),
 (1284,.001,6.869,G,1.565,360,-5,18.624),
 (1347,.045,10.363,G,1.58,360,-3.1,18.721),
 (1407,-.012,13.821,G,1.61,359.7,-2.3,19.2),
 (1458,-.054,16.563,G,1.568,359.88,-1.14,20.51),
 (1495,.012,17.657,G,1.49,360,.535,21.58),
 (1512,.024,17.768,G,1.488,360,.603,21.68)]
SHOP=[
 (493,.036,-2.432,-.028,1.609,-4.262,6,21.676),
 (531,.019,-.34,.386,1.573,-5,1,21.017),
 (567,.026,1.499,F,1.59,-47,-5,20.813),
 (600,1.381,1.582,F,1.552,-97,-12.8,23.02),
 (614,1.973,1.587,F,1.535,-102,-17.5,23.578),
 (638,2.646,1.624,F,1.487,-122,-26.95,23.661),
 (665,3.041,2.369,F,1.498,-69,-9.8,21.757),
 (701,3.356,3.616,F,1.486,-2,1,21.557),
 (731,3.642,4.681,F,1.439,8,-1.94,23.165),
 (764,4.219,4.804,F,1.405,-25,-3,21.37),
 (800,5.759,4.861,F,1.388,-111,.69,20.67),
 (809,6.144,4.864,F,1.383,-121,1,20.78),
 (832,6.986,4.694,F,1.386,-112,2,20.61),
 (856,6.961,4.706,F,1.481,-79,1,20.612),
 (883,6.441,4.747,F,1.513,-23,-3,20.234),
 (921,5.007,4.737,F,1.484,50,-8,19.74),
 (944,4.127,5.192,F,1.497,31,-2,19.33),
 (985,4.02,6.768,F,1.487,-2,-5,20.16),
 (1012,3.952,7.996,F,1.482,-1,-8,20.773),
 (1022,3.951,8.33,F+.066,1.51,-6,-7.53,20.811),
 (1047,4.05,9.314,F+.066,1.517,-17,.5,21.309),
 (1080,4.096,10.391,F+.066,1.516,-4,1.4,21.861),
 (1101,3.952,10.673,F+.066,1.497,7,-1,22.118),
 (1140,3.009,10.74,F+.066,1.479,78,-2.7,21.416),
 (1181,1.467,10.847,F+.066,1.469,97,-2,21.733),
 (1209,.583,11.15,F+.066,1.471,88,-1,21.112),
 (1240,-.741,11.279,F+.066,1.483,83,-3,21.531),
 (1270,-1.715,11.349,F+.066,1.508,86,-.69,22.113),
 (1294,-1.914,11.313,F+.066,1.571,91,1.6,24.031),
 (1308,-1.918,11.304,F+.066,1.58,93,1.41,24.545)]
def track(keys):
 raw=np.array(keys,dtype=float)
 f=np.arange(keys[0][0],keys[-1][0]+1)
 def channel(v,k):
  x=np.interp(f,raw[:,0],v)
  kernel=np.exp(-.5*(np.arange(-4*k,4*k+1)/k)**2)
  return np.convolve(np.pad(x,4*k,mode='edge'),kernel/kernel.sum(),mode='valid')
 positions=np.array([channel(raw[:,i],8) for i in (1,2)] + [channel(raw[:,3]+raw[:,4],7)]).T
 yaw=np.deg2rad(channel(raw[:,5],11))
 pitch=np.deg2rad(channel(raw[:,6],10))
 direction=np.array([-np.sin(yaw)*np.cos(pitch),np.cos(yaw)*np.cos(pitch),np.sin(pitch)]).T
 return zip(f,positions,direction,channel(raw[:,7],9))
def install(cam):
 import bpy
 from mathutils import Vector
 for n,keys,info in [
  ('upstairs',WALK,'门廊、前台左转、三段楼梯、四队成员墙、检票口及中路。首处左转 90°，年度 MVP 前在平地掉头 180°。级数与层高为估测。'),
  ('coffee',SHOP,'门廊、取票机、周边处、木地板高差、唱片墙、咖啡厅小舞台。营业状态综合复原。')]:
  c=cam(n)
  c['Take range']=[keys[0][0],keys[-1][0]];c['Path']=info
  c['Units']='Frame at 24 fps, metres'
  c.data.clip_start=.027
  prev=None
  for f,p,d,lens in track(keys):
   q=Vector(d).to_track_quat('-Z','Y')
   if prev and prev.dot(q)<0:q.negate()
   c.location=p;c.rotation_quaternion=q;prev=q.copy();c.data.lens=lens
   for ob,key in [(c,'location'),(c,'rotation_quaternion'),(c.data,'lens')]:
    ob.keyframe_insert(data_path=key,frame=int(f))
if __name__=='__main__':
 for keys in (WALK,SHOP):
  f,p,d,l=map(np.array,zip(*track(keys)))
  v=np.linalg.norm(np.diff(p,axis=0),axis=1)
  r=np.rad2deg(np.arccos(np.clip((d[:-1]*d[1:]).sum(axis=1),-1,1)))
  print(len(p),'frames, distance',round(v.sum(),3),'peak speed',round(v.max()*24,3),'peak turn',round(r.max()*24,2))
  assert v.max()*24<1.59 and r.max()*24<64

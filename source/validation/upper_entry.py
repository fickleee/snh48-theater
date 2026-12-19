"""Check the last landing to the four-team wall using the two August views.
The six-DoF poses retain the arbitrary scale of the sparse reconstruction.
Pixels use u right, v down. Entries denote milliseconds on the original Vlog.
Manhattan axes align the dominant line normals of the stair doors and tiles.
Measurements are estimates. The plane height, 884 mm pitch and identification
of the inlays between events are the principal sources of systematic error.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from datum import PHOTO_X,STAIR_X
import numpy as np
url='https://www.bilibili.com/video/BV1QXtH6WEMJ/?t=0'
# 124 360 x 640 frames with shared simple radial intrinsics.
# Seven poses retained, in the frame of 00:00.200. Coordinates R, down, depth.
camera={0: [[-0.136195, 0.137956, -0.478155], [[0.9787116, -0.0368707, -0.2019016], [0.040946, 0.9990325, 0.0160443], [0.2011147, -0.0239699, 0.9792744]]], 200: [[0.0, 0.0, 0.0], [[0.9795765, -0.0338142, -0.1982084], [0.0374692, 0.9991894, 0.0147177], [0.1975501, -0.0218438, 0.9800494]]], 533: [[0.093278, -0.26997, 0.745204], [[0.9809162, -0.0270056, -0.1925464], [0.0301087, 0.9994594, 0.013208], [0.1920856, -0.0187533, 0.981199]]], 1000: [[0.098024, -0.217783, 1.998003], [[0.9830818, -0.0273877, -0.1811081], [0.0301716, 0.9994649, 0.0126337], [0.1806652, -0.0178843, 0.983382]]], 1567: [[0.140522, -0.098857, 3.722973], [[0.9863344, -0.0291242, -0.162161], [0.029952, 0.9995478, 0.0026622], [0.1620102, -0.0074828, 0.9867607]]], 2333: [[0.202207, 0.060737, 6.082386], [[0.9795406, -0.0284105, -0.1992313], [0.0260594, 0.9995565, -0.0144138], [0.1995525, 0.0089271, 0.9798465]]], 3500: [[0.250003, 0.200182, 9.833967], [[0.9572246, -0.0252712, -0.2882402], [0.0167765, 0.9993502, -0.0319034], [0.2888591, 0.025703, 0.9570265]]]}
pick={'jamb': {0: (222, 534), 200: (225, 563), 533: (239, 615)}, 'top': {0: (230, 172), 200: (231, 165), 533: (244, 157), 1000: (292, 98)}, 'lintel': {0: (205, 170), 200: (208, 162), 533: (210, 153), 1000: (246, 86)}, 'black1': {0: (135, 442), 200: (135, 451), 533: (135, 467), 1000: (144, 485), 1567: (154, 516), 2333: (157, 606)}, 'black2': {0: (221, 410), 200: (224, 414), 533: (231, 421), 1000: (246, 430), 1567: (268, 439), 2333: (285, 450)}, 'black2l': {0: (131, 412), 200: (132, 417), 533: (129, 423), 1000: (134, 432), 1567: (143, 441), 2333: (133, 458)}, 'sill': {0: (297, 97), 200: (309, 77), 533: (348, 35)}}
def line(t,xy):
 origin,mat=camera[t]
 p=(np.array(xy)-[180,320])/328.827
 q=p
 for i in range(6):q=p/(1-.006126*(q@q))
 return np.asarray(origin),np.r_[q,1]@mat
def estimate(marks):
 # Linear intersection of calibrated rays. Do not infer the long baseline
 # from ray intersections at grazing incidence. Use coplanarity there.
 lhs=np.zeros((3,3));rhs=np.zeros(3)
 for t,xy in marks.items():
  origin,ray=line(t,xy)
  Q=np.eye(3)-np.outer(ray,ray)/(ray@ray)
  lhs+=Q
  rhs+=Q@origin
 return np.linalg.solve(lhs,rhs)
def floor(t,xy,h):
 c,d=line(t,xy)
 return c+d*((h-c[1])/d[1])
def avg(name,h):
 return np.median([floor(t,xy,h) for t,xy in pick[name].items()],axis=0)
def survey(h,off,pitch):
 s=estimate(pick["jamb"])
 b1=avg('black1',h)
 b2=avg('black2',h)
 b3=avg('black2l',h)
 grout0=floor(533,(24,537),h)
 grout1=floor(2333,(300,571),h)
 pitch_est=np.array([(b2[0]-b3[0])/2,(b2[2]-b1[2])/2,(b3[2]-b1[2])/2,b1[0]-grout0[0],grout1[0]-b1[0]])
 k=pitch/np.mean(pitch_est)
 jamb_y=2.984-((s[0]-b3[0])*k)
 width=off+((b2[2]+b3[2])*.5-s[2])*k
 return width,jamb_y,k
if __name__=='__main__':
 # Test sensitivity to the room calibration. This is an envelope across
 # hypotheses and not a confidence interval. The old 9.54 m lies outside.
 s=estimate(pick['jamb'])
 print('Unscaled jamb',s.round(3),'top',estimate(pick['top']).round(3))
 print('Upper floor intersections',*[avg(key,3.94).round(2) for key in ('black1','black2l','black2')])
 w,y,k=survey(3.94,3.32,.884)
 print('Gallery to team wall, right jamb Y, scale per arbitrary unit',np.round([w,y,k],3))
 values=[survey(a,b,c)[0] for a in [3.82,4.08] for b in [3.14,3.5] for c in [.84,.92]]
 print('Assumption range',round(min(values),2),round(max(values),2),'model',PHOTO_X-STAIR_X)
 assert min(values)<PHOTO_X-STAIR_X<max(values)<9.54


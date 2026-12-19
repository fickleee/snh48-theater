"""Recheck the permanent geometry of the coffee room in the continuous pan.
python source/validation/cafe_fit.py
BV15Z421e7La at 02:39.0 and 02:41.4. Timestamps from video start, image 852×480.
Only the geometry is compared. The 2024 display, furniture arrangement, curtain
and lettering are not dating evidence for the November 2026 reconstruction.

Camera poses below are the aligned output of a local SfM solve on the 2024 clip
(155.1 to 163.4 s). SIMPLE_RADIAL, f fixed at 504 px, centred, k1=0. Manhattan
axes from image lines longer than 36 px above the caption strip, aligned to
the optical frame at 159 s. M=(image-right, vertical-down, depth); the world
scale comes from an estimated clear door height and is NOT measured.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cafeplan import FLOOR,CENTRES,FIRST,SECOND,HATCH
source='https://www.bilibili.com/video/BV15Z421e7La/?t=155'
E=np.array([[0.,0.,0.],[7.77469065,.4482149,.97009401]])
R=np.array([[[.96215436,-.02203891,-.27161237],[.01229529,.99922011,-.03752317],[.27222751,.03276353,.96167496]],
 [[.965810745,.00045777,.259247748],[.00798081,.999471989,-.03149684],[-.25912528,.03248899,.96529713]]])
principal=np.array([426.,240.])
marks={
 'column 1 / skirt':[[388,442],[420,439]],
 'column 2 / skirt':[[328,327],[487,320]],
 'lower plate on wall':[[158,295],[235,276]],
 'jamb / left top':[[475,201],[715,190]],
 'jamb / right top':[[502,201],[759,189]],
}
def solve(uv):
 v=np.c_[(np.array(uv)-principal)/504.,np.ones(2)]
 ray=np.einsum('ni,nij->nj',v,R)
 ray/=np.linalg.norm(ray,axis=1,keepdims=True)
 axes=np.eye(3)[None]-ray[:,:,None]*ray[:,None,:]
 return np.linalg.solve(axes.sum(axis=0),np.einsum('nij,nj->i',axes,E))
def project(local):
 q=np.einsum('nij,nj->ni',R,local-E)
 return principal+504*q[:,:2]/q[:,2:3]
def world(p,s=.198):
 x,h,d=p
 return np.array([3.25-s*d,8.971+s*x,FLOOR+s*(7.27-h)])
def fit(report=True):
 raw=np.array([solve(v) for v in marks.values()])
 survey=np.array([world(p) for p in raw])
 model=np.array([(*col,FLOOR) for col in CENTRES]+[(HATCH,8.267,FLOOR+.975),(FIRST[0],FIRST[1],FLOOR+2.125),(FIRST[0],FIRST[2],FLOOR+2.125)])
 px=np.array([project([(y-8.971)/.198,7.27-(z-FLOOR)/.198,(3.25-x)/.198]) for x,y,z in model])
 residual=px-np.array(list(marks.values()))
 # The visible lower rim of a cylinder is in front of the cylinder's axis.
 # Treat 2-D base picks as constraints on spacing, not literal survey centres.
 gap=np.linalg.norm(raw[1,[0,2]]-raw[0,[0,2]])
 scale=2.06/(raw[:2,1].mean()-raw[3:,1].mean())
 # Sensitivity only. Repeat with two-pixel manual pick scatter and a range
 # of door heights. Does not include stabilisation, calibration or optical bias.
 rnd=np.random.default_rng(267);samples=[]
 for _ in range(600):
  pts=np.array([solve(np.array(v)+rnd.normal(0,2,(2,2))) for v in marks.values()])
  s=rnd.uniform(1.96,2.22)/(pts[:2,1].mean()-pts[3:,1].mean())
  samples.append([s*np.linalg.norm(pts[1,[0,2]]-pts[0,[0,2]]),s*np.ptp(pts[3:,0]),s*(pts[3:,2].mean()-pts[0,2])])
 if report:
  for name,m,r in zip(marks,survey,residual):
   print(name,'triangulated',m.round(2),'model minus picks px',r.round().astype(int).tolist())
  print('Door-derived scale',round(scale,4),'pitch',round(gap*scale,3),'model',round(np.linalg.norm(model[0]-model[1]),3))
  print('Sensitivity p10/50/90 (pitch, door width, column to back wall) in m',np.percentile(samples,[10,50,90],axis=0).round(2))
  print('Camera 159 and 161.4',np.array([world(p) for p in E]).round(3))
 # The second opening at the right edge is seen in the first view only.
 edge=[project([(y-8.971)/.198,7.27-2.125/.198,(3.25-SECOND[0])/.198])[0] for y in SECOND[1:]]
 if report:print('Second opening projected in the 159 s view',np.round(edge,1))
 assert np.max(np.abs(np.array(edge)-[[600,200],[631,201]]))<10
 assert 3<gap*scale<4.25
 assert np.all(np.linalg.norm(residual[:2],axis=2)<19)
 return survey,residual
if __name__=='__main__':fit()

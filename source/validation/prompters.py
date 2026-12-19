"""Reference fit for the pocket seen in SNH48-柏欣妤's stage clip.
https://video.weibo.com/show?fid=1034:5351764896186410  at 7.40 s
3840x2160 video, reduced to 1358x764 for the annotations. A perspective
fit with weak priors from the rail, the NII high camera and three chairs.
Absolute widths and hidden mounting details are inferred. Metres, +Y upstage.
"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
def project(cam,xyz):
 x,y,z,a,b,c,f=cam
 p=(np.array(xyz)[:,[0,2,1]]*[-1,-1,-1]+[x,z,y])@Rotation.from_rotvec([a,b,c]).as_matrix().T
 return (p[:,:2]/p[:,2:])*f+[679,382]
def points():
 return dict(
  bar1=(149,413,8),bar2=(1218,407,8),
  live1=(225,417,8),live2=(1074,391,8),center=(656,368,5),
  upright1=(354,646,8),upright2=(956,639,8),
  edge1=(297,677,9),edge2=(1010,673,10),
  chair1=(461,672,12),chair2=(859,660,12),
  # rear crossbar of the VIP enclosure
  top1=(368,533,4),top2=(934,527,4),lo1=(368,644,8),lo2=(936,639,8),
  l1=(369,437,3),r1=(575,437,5),b1=(373,532,3),
  l2=(737,435,8),r2=(933,431,4),b2=(934,526,3))
def predict(p):
 x,y,z,d,s,w,m,h,g,v,C,K,q,back,rise=p[7:]
 tags={}
 for j,k in enumerate((1,-1)):
  n=str(j+1)
  tags['bar'+n]=(2.145*k,15.062,6.699)
  tags['live'+n]=(x*k,y+.315,z+k*d/2)
  tags['upright'+n]=(1.19*k,15.822,5.601)
  tags['edge'+n]=(1.19*k,17.292,5.551)
  tags['chair'+n]=(.718*k,16.38,4.48+rise)
  tags['top'+n]=(v*k,back,g)
  tags['lo'+n]=(v*k,back,q)
  tags['l'+n]=(s*k+w/2,back-.06,m+h/2)
  tags['r'+n]=(s*k-w/2,back-.06,m+h/2)
  tags['b'+n]=((s+w/2)*k,back,m-h/2)
 tags['center']=(0,K,C)
 return tags
def solve():
 start=np.array([0,24.05,6.92,.035,0,-.01,1883,1.645,16.038,6.817,.016,.747,.814,6.407,.404,6.19,1.19,6.908,15.01,5.524,15.416,1.031])
 scale=np.array([.64,1.37,.214,.059,.08,.017,426,.087,.137,.121,.065,.132,.111,.143,.083,.137,.041,.142,.147,.079,.226,.052])
 obs=points();data=np.array(list(obs.values()))
 def delta(p):
  pt=predict(p)
  d=project(p[:7],[pt[k] for k in obs])-data[:,:2]
  d[:2,0]=0 # Points on a long rail only constrain the vertical coordinate
  return d
 def objective(p):
  x,y,z,d,s,w,m,h,g,v,C,K,q,back,rise=p[7:]
  return np.r_[((delta(p)/data[:,2:]).ravel()),(p-start)/scale,(g+h/2-m)/.006,(s+w/2-v)/.018,(w-1.98*h)/.027]
 out=least_squares(objective,start,x_scale=scale,loss='soft_l1',f_scale=1.7)
 return out.x,delta(out.x)
if __name__=='__main__':
 p,err=solve()
 print('camera',p[:7].round(4))
 print('rig',p[7:].round(4))
 print('median landmark residual px',round(np.median(np.linalg.norm(err,axis=1)),3))
 for k,e in zip(points(),err):print(k,*e.round(1))

"""Cross-check rear wall proportions against the empty-house image on the theatre page.
Older composition only. Seat spacing, stripes and bed heights stay at their
November estimates. Derived corners are not construction measurements.
"""
import numpy as np
from scipy.optimize import least_squares
from math import sin,cos,pi
def basis(p):
 a,b,t=p[3:6]
 X=np.array([cos(a),sin(a),0.])
 Y=np.array([-sin(a)*cos(b),cos(a)*cos(b),sin(b)])
 Z=np.cross(X,Y)
 return np.array([X*cos(t)+Z*sin(t),X*sin(t)-Z*cos(t),Y])
def project(p,pts):
 arr=(np.array(pts)-p[:3])@basis(p).T
 flat=arr[:,:2]/arr[:,2:]
 return flat*(p[6]*(1+p[7]*(flat**2).sum(-1,keepdims=True)))+[205.5,115.0]
def lift(p,pts,y):
 u=(np.array(pts)-[205.5,115.])/p[6]
 xy=u.copy()
 for j in range(11):xy=u/(1+p[7]*(xy*xy).sum(-1,keepdims=True))
 v=np.column_stack((xy,np.ones(len(u))))@basis(p)
 return p[:3]+v*((y-p[1])/v[:,1:2])
def point(j,i):return [1.649+(11-i)*.537,13.736-.89*j,7.106+.301*j]
def solve():
 # The low-res photograph has oblique end chairs cut by the frame.
 # Only follow the red band where each head cushion is unambiguous.
 planes=[(1,1,93,125.5),(2,2,105.5,104),(3,3,112.5,92.5),(4,4,114,84),
  (2,1,73,103),(3,0,39,80),(4,0,34,71.5),(5,0,27.7,64),(6,0,23,58),(7,0,18.7,53),(8,0,17,49),(9,0,13,44)]
 for i,pt in enumerate([(127,158),(165,150),(191,145),(213,141),(231,138),(246,136),(259,134),(271,133),(281,132),(290,131),(298,130)]):planes.append((0,i+1,*pt))
 prior=np.array([8.36,16.9,7.47,2.41,-.008,-.02,236.,-.05])
 spread=np.array([.57,1.19,.68,.229,.098,.071,84.,.094])
 yx=np.array([q[2:] for q in planes]);xyz=[point(*q[:2]) for q in planes]
 def error(p):
  xy=project(p,xyz)
  # Weak centre prior. The glass and camera bay cluster above the aisle.
  slot=lift(p,[(126,48),(189,61),(189,72),(126,61)],3.8)
  return np.r_[((xy-yx)/[2.25,2.08]).ravel(),(p-prior)/spread,slot[:,0].mean()/.195, (slot[1,2]-slot[0,2])/.093]
 sol=least_squares(error,prior,loss='soft_l1',f_scale=1.38,x_scale='jac',max_nfev=180)
 return sol.x,project(sol.x,xyz)-yx
if __name__=='__main__':
 cam,residual=solve()
 print('Camera',cam.round(4))
 print('Median residual',np.round(np.median(np.linalg.norm(residual,axis=1)),2))
 print('Rows',residual.round(1).T)
 for label,uv in [('Window',[(126,48),(189,61),(189,72),(126,61)]),('Portal',[(31,20),(85,34),(85,63),(31,50)])]:
  print(label,'at 3.8',lift(cam,uv,3.8).round(3))


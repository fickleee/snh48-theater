"""Rectify planar prints on a small UV grid with the measured four corners.

Only skewed reference rectangles need tessellation. No resampling or
baking of the original texture, including when its resolution changes.
"""
import numpy as np
def patch(w,h,uv):
 v=np.array(uv,dtype=np.float64)
 # The four-point projective transform is affine for a parallelogram.
 a,b,c,d=v
 shift=a-b+c-d
 if np.abs(shift).max()<1e-6:
  return [(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],v.tolist()
 tx,ty=np.linalg.solve(np.array([b-c,d-c]).T,shift)
 if min(1+tx,1+ty,1+tx+ty)<=0:raise ValueError('Crossed UV quadrilateral')
 n=int(np.clip(np.ceil(64*np.sqrt(abs(tx)+abs(ty))),6,56))
 j,i=np.mgrid[0:n+1,0:n+1].reshape(2,-1)/n
 points=np.column_stack(((i-.5)*w,i*0,(j-.5)*h))
 s=(a+np.outer(i,(1+tx)*b-a)+np.outer(j,(1+ty)*d-a))/(1+tx*i+ty*j)[:,None]
 faces=[(t,t+1,t+n+2,t+n+1) for t in range((n+1)*n) if t%(n+1)!=n]
 values=s[np.asarray(faces).ravel()]
 return points.tolist(),faces,values.tolist()


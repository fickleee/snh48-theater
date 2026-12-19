"""Small fabrication helpers. Geometry in metres, no change to the parent scene."""
from core import *
def round_path(points,r,m,n=10,closed=False,caps=True,radii=None):
 # Sweep a ring with parallel transport so that a bent pipe has no butt joints.
 pts=[V(p) for p in points]
 if len(pts)<2:return
 if closed and (pts[0]-pts[-1]).length<1.e-7:pts.pop()
 count=len(pts)
 tangents=[]
 for i,k in enumerate(pts):
  prev=k-pts[i-1] if closed or i else pts[1]-pts[0]
  nxt=pts[(i+1)%count]-k if closed or i<count-1 else prev
  tangents.append((prev.normalized()+nxt.normalized()).normalized())
 along=tangents[0].orthogonal().normalized()
 rings=[];faces=[]
 for i,(k,d) in enumerate(zip(pts,tangents)):
  if i:along=tangents[i-1].rotation_difference(d)@along
  v=d.cross(along).normalized();along=v.cross(d).normalized()
  rings.append([k+(along*cos(a*tau/n)+v*sin(a*tau/n))*(radii[i] if radii is not None else r) for a in range(n)])
 if closed:
  # Match the last profile to the closest index on the first ring.
  spin=min(range(n),key=lambda j:(rings[-1][0]-rings[0][j]).length)
 for i in range(count if closed else count-1):
  j=(i+1)%count
  offset=spin if not j else 0
  for k in range(n):faces.append((i*n+k,i*n+(k+1)%n,j*n+(k+1+offset)%n,j*n+(k+offset)%n))
 verts=[tuple(p) for ring in rings for p in ring]
 part(verts,faces,m,True)
 if caps and not closed:
  part(verts[:n],[tuple(reversed(range(n)))],m)
  part(verts[-n:],[tuple(range(n))],m)
def axis_profile(p,d,profile,m,n=32,cap=True,phase=0):
 # Turned metal with a separate normal for the end discs.
 d=V(d).normalized();u=d.orthogonal().normalized();v=d.cross(u)
 base=V(p)
 unit=[u*cos(tau*i/n+phase)+v*sin(tau*i/n+phase) for i in range(n)]
 pts=[base+d*z+q*r for z,r in profile for q in unit]
 faces=[]
 for k in range(len(profile)-1):
  for a in range(n):
   i=k*n+a;j=k*n+(a+1)%n
   faces.append((i,j,j+n,i+n))
 part(pts,faces,m,True)
 if cap:
  part(pts[:n],[tuple(reversed(range(n)))],m)
  part(pts[-n:],[tuple(range(n))],m)
def screw(p,d,r,m,recess,phase=.193,cross=True):
 normal=V(d).normalized()
 axis_profile(p,d,[(0,.9*r),(.063*r,r),(.251*r,.91*r),(.396*r,.62*r),(.41*r,.424*r)],m,16)
 u=normal.orthogonal().normalized();v=normal.cross(u)
 for q in range(2 if cross else 1):
  a=phase+q*pi*.5
  D=(u*cos(a)+v*sin(a))*(r*.557)
  E=normal.cross(D)*.194
  C=V(p)+normal*.418*r
  part([C-D-E,C+D-E,C+D+E,C-D+E],[(0,1,2,3)],recess)
def loft(samples,n,m,skin,flip=False,closed=False,dished=False):
 points=[];faces=[]
 for j,row in enumerate(samples):
  for k in range(n):
   points.append(skin(row,k*tau/n))
   if j:
    i=(j-1)*n+k;t=(j-1)*n+(k+1)%n
    faces.append((i,t,t+n,i+n))
 if closed and dished:
  # Pair points of equal x across the concave crest. A flat end n-gon
  # would bridge the centre and protrude through the laminated edge.
  assert n%2==0
  for j in range(n//2):
   loop=tuple(dict.fromkeys((j,j+1,n-j-1,(-j)%n)))
   faces.extend((loop[::-1],tuple(len(points)-n+i for i in loop)))
 elif closed:faces.extend([tuple(reversed(range(n))),tuple(range(len(points)-n,len(points)))])
 if flip:faces=[t[::-1] for t in faces]
 part(points,faces,m,True)
def soft_sections(data,subdiv=3):
 # Shape-preserving cubic Hermite. Interpolate the profile, including the
 # crown of the seat, but never overshoot the end of a mounting tab.
 a=np.asarray(data,dtype='float64')
 x=a[:,0];y=a[:,1:]
 h=np.diff(x)
 assert np.min(h)>0
 v=np.diff(y,axis=0)/h[:,None]
 der=np.zeros_like(y)
 der[0]=v[0];der[-1]=v[-1]
 k=v[1:]*v[:-1]>0
 wa=(h[:-1]+2*h[1:])[:,None]
 wb=(2*h[:-1]+h[1:])[:,None]
 den=(wa*v[1:]+wb*v[:-1])
 der[1:-1]=np.where(k,(wa+wb)*v[:-1]*v[1:]/np.where(k,den,1),0)
 for i in range(len(a)-1):
  for j in range(subdiv):
   t=j/subdiv
   v=t*t*(3.-2.*t)
   yield (float(x[i]+h[i]*t),*(y[i]*(1-v)+y[i+1]*v+h[i]*((1-t)**2*t*der[i]-(1-t)*t*t*der[i+1])).tolist())
 yield tuple(a[-1])
def replace(instances,prototype,reset=True):
 # Point existing named, individually movable objects to a single prototype.
 mesh=prototype.data
 D.objects.remove(prototype,do_unlink=True)
 for o in instances:
  o.data=mesh
  if reset:o.modifiers.clear()
 return mesh
def smooth_box(p,d,r,m,n=4):
 # Rounded edges and planar middle, built using shared cube-face directions.
 dims=[v/2 for v in d]
 r=min(r,*[v*.996 for v in dims])
 positions=[];ids={};polys=[]

 # Two endpoints on either side of each broad flat. Offset numeric indices
 # reserve one slot for each side of the central flat.
 def point(a,b,c):
  key=(a,b,c)
  if key in ids:return ids[key]
  direction=V([(1 if i>0 else -1)*(abs(i)-1)/n for i in key])
  foot=V([t+(1 if i>0 else -1)*(d-r) for t,i,d in zip(p,key,dims)])
  ids[key]=len(positions)
  positions.append(tuple(foot+direction.normalized()*r))
  return ids[key]
 seq=list(range(-n-1,0))+list(range(1,n+2))
 for axis in range(3):
  for sign in sides:
   def corner(i,j):
    k=[0,0,0];k[axis]=sign*(n+1)
    k[(axis+1)%3]=seq[i];k[(axis+2)%3]=seq[j]
    return point(*k)
   for i in range(len(seq)-1):
    for j in range(len(seq)-1):
     p0=(corner(i,j),corner(i+1,j),corner(i+1,j+1),corner(i,j+1))
     polys.append(p0 if sign>0 else p0[::-1])
 part(positions,polys,m,True)


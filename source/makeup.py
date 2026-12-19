"""Permanent furniture in the dressing room, behind the sliding divider.
Reverse angles in the Jul 20 Team NII recap (439, 447, 471 s) and the
December first-show diary (100, 110.5, 127 s). Dimensions estimated.
"""
from joinery import *
from shapely import Polygon, constrained_delaunay_triangles, get_parts, orient_polygons

positions=12
pitch=.708
def station(j):return 4.615+pitch*(j+.5-positions/2)
def signed(x,a):return copysign(abs(x)**a,x)
def back(p,offset=0.):
 x,z=p
 return x,-.251-.183*(z-.706)+.813*x*x+offset,z
def pierced_back(m):
 # The openings have a small radius on both faces. All rings, hole walls
 # and the front/back skins share vertices. The shell is not a dotted card.
 def shape(i):
  a=tau*i/144;v=signed(sin(a),.789)
  return (.206+.022*v)*signed(cos(a),.795),.708+.148*v
 edge=[shape(k) for k in range(144)]
 region=Polygon(edge).buffer(-.0135)
 rings=[];centres=[]
 for j in range(15):
  for i in range(21):
   x=(i-10+.5*(j%2))*.0184
   z=.708+(j-7)*.0175
   opening=[(x+.00487*signed(cos(k*tau/12),.745),z+.0048*signed(sin(k*tau/12),.745)) for k in range(12)]
   if region.contains(Polygon(opening)):
    rings.append(opening);centres.append((x,z))
 poly=orient_polygons(Polygon(edge,rings))
 assert poly.is_valid
 verts=[];faces=[];ids={}
 def index(p,d):
  v=back(p,d)
  if v not in ids:ids[v]=len(verts);verts.append(v)
  return ids[v]
 cap=orient_polygons(constrained_delaunay_triangles(poly))
 for tri in get_parts(cap):
  a=list(tri.exterior.coords)[:3]
  faces.append(tuple(index(p,-.0044) for p in a))
  faces.append(tuple(index(p,.0044) for p in a[::-1]))
 def join(line,c,sequence):
  for d,r in sequence:
   loop=[index(p if r==1 else (c[0]+r*(p[0]-c[0]),c[1]+r*(p[1]-c[1])),d) for p in line]
   if d>-.0044:
    faces.extend((a,b,k,j) for a,b,j,k in zip(prev,loop,prev[1:],loop[1:]))
   prev=loop
 join(poly.exterior.coords,(0.,.708),[(-.0044,1),(-.0031,1.009),(.0031,1.009),(.0044,1)])
 for rim,c in zip(poly.interiors,centres):
  join(rim.coords,c,[(-.0044,1),(-.00384,.885),(-.00322,.831),(.00322,.831),(.00384,.885),(.0044,1)])
 assert len(verts)-len({tuple(sorted(e)) for f in faces for e in zip(f,(*f[1:],f[0]))})+len(faces)==2-2*len(centres)
 part(verts,faces,m,True)
 round_path([back(p) for p in edge],.007,m,14,closed=True)
 return len(centres)

def chair(m,enamel,padded):
 # The raised frame follows the back, with two side pivots and arm rails.
 peach=mat('Apricot chair · moulded rim','df956f',.335,noise=185,coat=.135)
 padding=mat('Apricot chair · biscuit vinyl','e5bc7a',.478,noise=247,coat=.094)
 tread=mat('Apricot chair · edge cord','ac793e',.564,noise=246)
 count=pierced_back(m)
 def along(a):return back((.215*signed(cos(a),.769),.698+.173*signed(sin(a),.721)),-.003)
 round_path([along(tau*(j/160)) for j in range(161)],.0128,enamel,18,closed=True)
 for s in sides:
  for t in sides:
   foot=(s*.241,t*.231,.003);high=(s*.218,t*.16,.434)
   d=(V(high)-V(foot)).normalized()
   axis_profile(foot,d,[(0,.013),(.004,.015),(.022,.015),(.028,.0138)],rubber,16)
   axis_profile(foot,d,[(.023,.0134),(.037,.0134),(.391,.0148),(.453,.0145)],enamel,16)
  a=s*.224
  rail=[(a,.166,.414),(a,.167,.593)]
  rail.extend((a,.128+.039*cos(t),.593+.039*sin(t)) for t in [j*pi/20 for j in range(1,11)])
  rail.append((a,-.141,.632))
  rail.extend((a,-.141-.039*sin(t),.593+.039*cos(t)) for t in [j*pi/20 for j in range(1,11)])
  rail.append((a,-.165,.415))
  round_path(rail,.012,enamel,16)
  round_path([(s*.219,-.131,.161),(s*.217,-.187,.422),(s*.214,-.211,.598),(s*.212,-.224,.743)],.0128,enamel,14)
  for z in (.626,.723):
   t=back((s*.201,z))
   tube((s*.197,t[1],z),(s*.231,t[1],z),.0121,enamel,12)
   screw((s*.23,t[1],z),(s,0,0),.0067,silver,ink)
  tube((s*.205,-.167,.406),(s*.205,.166,.406),.012,enamel,14)
  tube((-.215,s*.165,.401),(.215,s*.165,.401),.011,enamel,14)
 def pad(profile,material):
  def skin(row,a):
   z,w,d=row
   x=w*signed(cos(a),.47)
   y=d*signed(sin(a),.47)
   return x,.006+y,z+.035*y+.111*x*x
  loft(profile,72,material,skin,closed=True)
 pad([(.402,.148,.142),(.406,.193,.182),(.411,.209,.202),(.425,.213,.208),(.434,.209,.204),(.439,.185,.181),(.442,.01,.01)],peach)
 if padded:
  pad([(.437,.147,.145),(.443,.19,.186),(.448,.202,.20),(.463,.206,.202),(.484,.201,.197),(.494,.186,.186),(.5,.141,.16),(.503,.026,.03)],padding)
  round_path([(.205*signed(cos(a),.47),.006+.202*signed(sin(a),.47),.456+.007*sin(a)+.005*cos(a)**2) for a in (i*tau/80 for i in range(80))],.00145,tread,9,closed=True)
 item=finish('Cane · peach chair'+(' / padded' if padded else ' / plain'))
 item['Back openings']=count
 return item

def mirror(x,y,z,w,h,d,frame,glass,side=False,mark=False):
 # Round only the top two corners. Flipping the assembly puts the same
 # moulding on the freestanding looking-glass beside the double doors.
 def p(a,b,c):return (x-a,y+b,z+c) if side else (x+b,y-a,z+c)
 radius=w*.094
 yz=[(-.5*w,0),(.5*w,0)]
 for s in (1,-1):
  for i in range(15):
   a=(i/14+(0 if s>0 else 1))*pi*.5
   yz.append((s*(w*.5-radius)+radius*cos(a),h-radius+radius*sin(a)))
 n=len(yz)
 verts=[p(a,b,c) for a in (-d,0) for b,c in yz]
 faces=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
 for i in range(n):
  j=(i+1)%n
  faces.append((j,i,n+i,n+j))
 if not side:faces=[t[::-1] for t in faces]
 part(verts,faces,frame)
 # Glass has a narrow ground edge inside the larger black-coated panel.
 a,b,c=p(.006,0,(h-.191)*.5)
 size=(w-.055,.011,h-.269)
 if side:size=(size[1],size[0],size[2])
 smooth_box((a,b,c),size,.0031,glass,2)
 if side and mark:
  for q in range(4):
   a=tau*q/4+.7854
   orb(p(.0013,.254+.012*cos(a),h-.16+.012*sin(a)),(.0014,.0109,.0109),silver,10,6)
  slab(*p(.0012,.255,h-.196),.0013,.046,.004,silver)

def supply_end(frame,glass,chip,plaster,wood,steel,lemon):
 # At the far end: two doors, a looking glass, steel cabinets, shelves and a flight case.
 blue=mat('Blue locker','338fab',.321,.26,coat=.298)
 enamel=mat('Grey locker','c2c9cb',.431,.213,coat=.119)
 grey=mat('Utility door','485066',.478,noise=84)
 redbar=mat('Fire door rail','9c1527',.32,.243)
 dark=mat('Case · hexaboard','25232e',.62,.123,noise=222)
 for i,x in enumerate((.146,1.247)):
  slab(x,11.738,1.117,.897,.134,2.246,ink)
  slab(x,11.646,1.086,.795,.075,2.145,plaster if i else grey)
  if i:
   slab(x,11.579,1.097,.773,.064,.051,redbar)
   tube((x,11.612,1.699),(x,11.603,1.699),.02,steel,18)
  q=x+(-1 if i else 1)*.302
  slab(q,11.588,1.023,.053,.049,.209,steel)
  slab(q+(1 if i else -1)*.056,11.535,1.062,.155,.072,.024,silver)
  slab(x-.038,11.614,2.182,.244,.096,.068,steel)
 mirror(-.961,11.611,.041,.751,2.428,.087,frame,glass)
 slab(-1.735,11.511,.999,.739,.577,1.968,steel)
 for i in range(2):
  x=-1.917+i*.364
  slab(x,11.214,1.019,.356,.035,1.883,enamel)
  for z in (.208,1.786):
   for j in range(5):
    slab(x,11.195,z+j*.018,.231,.004,.004,grey)
  slab(x+.114,11.178,.948,.021,.029,.157,grey)
 for i in range(2):
  x=-1.737+i*.251
  axis_profile((x,11.302,1.989),(0,0,1),[(0,.064),(.102,.058),(.117,.052)],blue)
  axis_profile((x,11.302,2.106),(0,0,1),[(0,.061),(.012,.064),(.033,.019),(.097,.014),(.152,.067),(.24,.095),(.25,.097)],brass,24)
 # Changing cubbies, then the light blue lockers at the end.
 for i in range(3):
  y=9.214+.563*i
  slab(-1.876,y,1.293,.669,.557,2.586,wood)
  if not i:
   for j in range(6):
    z=.339+.411*j
    slab(-1.535,y,z,.014,.529,.389,chip)
    slab(-1.448,y,z-.197,.193,.531,.022,wood)
    for k in range(3):
     post(-1.419,y+(k-1)*.129,z-.182,z+.012+.091*sin(j-k),.039,(lemon,enamel,plaster)[(j+k)%3],15)
  else:
   slab(-1.517,y,1.283,.036,.553,2.544,plaster)
   slab(-1.481,y+.147,1.318,.021,.038,.224,steel)
 for i in range(4):
  y=9.423+.426*i
  slab(2.036,y,.981,.446,.421,1.954,steel)
  for j in range(3):
   z=.359+j*.636
   slab(1.79,y,z,.034,.409,.623,blue if i%2 else enamel)
   for k in range(4):
    slab(1.772,y,z+.21-.018*k,.005,.272,.003,grey)
   slab(1.757,y-.157,z,.032,.051,.117,grey)
   tube((1.756,y-.156,z+.024),(1.723,y-.156,z+.024),.0142,silver,14)
 # Rubber wheels, routed corners, sprung locks and aluminium extrusions.
 x=.068;y=10.422
 for q in sides:
  for k in sides:
   a=x+q*.307;b=y+k*.222
   tube((a-.028,b,.063),(a+.028,b,.063),.059,rubber,18)
   tube((a-.031,b,.063),(a+.031,b,.063),.026,steel,18)
   slab(a,b,.122,.043,.051,.081,steel)
   slab(x+q*.357,y+k*.276,.613,.034,.034,.937,steel)
 slab(x,y,.607,.716,.554,.934,dark)
 for h in (.159,.308,.587,1.037,1.063):
  slab(x,y,h,.741,.581,.024,silver)
  for k in sides:
   for i in range(7):screw((x+(i-3)*.101,y+k*.291,h),(0,k,0),.0044,steel,ink)
 for q in sides:
  for h in (.242,.539,.931):
   slab(x+q*.26,y-.281,h,.087,.015,.107,steel)
   slab(x+q*.26,y-.294,h,.061,.014,.063,grey)
   slab(x+q*.26,y-.311,h,.042,.02,.022,silver)
  z=1.137+q*.052
  orb((x+.175*q,y,z),(.146,.18,.118),plaster,16,9)


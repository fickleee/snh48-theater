"""花: pierced rolling screens with inset mirrors, rims, bolts and swivels.
Each screen and its undercarriage remain one independently movable assembly.
"""
from joinery import *
from shapely import Polygon,constrained_delaunay_triangles,get_parts,orient_polygons
from patterns import geometry
from stageplan import PANELS
silvermirror=mat('花 · mirror inlay','d0d1d2',.052,.941,noise=168,coat=.567)
lacquer=mat('花 · crimson mirror','c00d24',.134,.633,noise=43,coat=.678)
front=mat('花 · gunmetal paint','6b6766',.384,.392,noise=113,coat=.22)
oak=mat('花 · cut edges','4b4141',.516,.216,noise=99)
steel=mat('花 · folded hardware','3a3434',.33,.641,noise=83)
black=mat('花 · chassis','1a1719',.453,.564,noise=166)
molding=mat('花 · panel trim','6b6361',.291,.585,noise=204,coat=.259)
alum=mat('花 · caster swivel','8a837e',.372,.764,noise=219)
grip=mat('花 · handle','30272a',.341,.284,noise=97)
def pierced(cell,face,side,lo,hi,eps=.000001):
 # Continuous, welded front/rear caps with inset cheeks around the holes.
 for poly in get_parts(cell):
  if poly.geom_type!='Polygon' or poly.area<eps:continue
  poly=orient_polygons(poly)
  ids={};points=[];cap=[];rims=[]
  def at(p,y):
   v=((p[0]-50)*.006923,y,1.932-p[1]*.006828)
   if v not in ids:ids[v]=len(ids);points.append(v)
   return ids[v]
  for tri in get_parts(orient_polygons(constrained_delaunay_triangles(poly))):
   tri0=list(tri.exterior.coords)[:3]
   cap.append(tuple(at(p,lo) for p in tri0[::-1]))
   cap.append(tuple(at(p,hi) for p in tri0))
  for edge in (poly.exterior,*poly.interiors):
   line=list(edge.coords)
   for a,b in zip(line,line[1:]):
    rims.append((at(a,lo),at(b,lo),at(b,hi),at(a,hi)))
  # Welding is retained within each plate. Assign edge finish independently.
  start=len(verts)
  part(points,cap,face)
  if side not in ml:ml[side]=len(ml)
  faces.extend(tuple(start+i for i in q) for q in rims)
  mi.extend([ml[side]]*len(rims));sm.extend([False]*len(rims))
def wheel(x,y,a):
 # Four small swivel castors. The axle is offset from its kingpin.
 p=V((x,y,0));d=V((cos(a),sin(a),0));n=V((-sin(a),cos(a),0));z=V((0,0,1))
 axis_profile(p,z,[(.048,.011),(.05,.015),(.057,.015),(.058,.018),(.061,.018),(.063,.017),(.071,.016)],steel,20)
 c=p+z*.028-d*.02
 for s in sides:
  t=c+n*.012*s
  beam(t,p+z*.052+n*.012*s,.003,.012,alum)
  tube(t,t+n*.0047*s,.0052,steel,6)
 a0=c-n*.01
 axis_profile(a0,n,[(0,.018),(.0006,.024),(.002,.027),(.006,.028),(.014,.028),(.018,.027),(.02,.023),(.02,.016)],rubber,28)
 tube(c-n*.011,c+n*.011,.0142,black,22)
 tube(c-n*.013,c+n*.013,.007,alum,16)
 if y<0:
  q=p+z*.049+d*.019
  box(q,(.027,.026,.005),black,(0,.287,a))
  for i in (-1,0,1):box(q+d*.006*i+z*(.0033-i*.00169),(.002,.022,.0014),alum,(0,.287,a))
def undercarriage(index):
 for s in sides:
  # Hairline front trim and back stiffeners. Roll handles are on the reverse.
  slab(s*.3445,0,1.011,.0062,.033,1.843,steel)
  slab(s*.34,-.0149,1.011,.0027,.0016,1.84,molding)
  slab(s*.338,.023,1.009,.019,.028,1.841,steel)
  slab(0,.001,1.012+s*.921,.696,.036,.008,steel)
  for z in (.143,.395,1.006,1.614,1.894):
   screw((s*.335,-.014,z),(0,-1,0),.00383,alum,ink,.088*index+z)
  pts=[(s*.338,.034,.776),(s*.338,.063,.776)]
  pts.extend([(s*.338,.063+.029*sin(j*pi/24),.805-.029*cos(j*pi/24)) for j in range(1,13)])
  pts.extend([(s*.338,.063+.029*cos(j*pi/24),1.222+.029*sin(j*pi/24)) for j in range(13)])
  pts.append((s*.338,.034,1.251))
  round_path(pts,.0096,grip,14)
  for z in (.776,1.251):
   tube((s*.338,.03,z),(s*.338,.042,z),.017,steel,22)
  x=s*.338
  # A small cantilevered foot can be seen on both sides of each stage flat.
  smooth_box((x,.0,.0805),(.031,.459,.023),.0034,black,3)
  slab(x,0,.097,.034,.079,.009,steel)
  for k in sides:
   # Mitered gusset at the heel.
   extrude([(x-.004,k*.015,.09),(x-.004,k*.072,.09),(x-.004,k*.015,.151)],(.008,0,0),steel)
   y=.204*k
   wheel(x,y,(index*2.761+.834*k+s*.527)%tau)
   for j in sides:
    post(x,y+j*.013,.091,.094,.0041,alum,6)
    screw((x,y+j*.013,.094),(0,0,1),.0028,steel,jet,s)
 slab(0,0,.089,.695,.039,.027,black)
def filigree(index):
 plate,ruby,mirror=geometry(index)
 pierced(plate,front,oak,-.014,.014)
 for cell,m in ((ruby,lacquer),(mirror,silvermirror)):
  pierced(cell,m,m,.004,.007,.237)
 undercarriage(index)
 o=finish('花 · 镂空木屏')
 o['Openwork area']=round(1-plate.area/27000,4)
 o['Clear gaps']=round(1-(plate.area+ruby.area+mirror.area)/27000,4)
 o['Stencil']=index+1
 o['Ref']='NII · 2026-11-05 (335–349 s) / 11-14 (250–252 s)'
 return o
def move(z,range_on):
 from sijixu import keyed
 for k in sides:
  for j,(id,u,v,x0,y0,x1,y1,angle) in enumerate(PANELS[k]):
   screen=filigree(id)
   screen.name='花 · 屏风 '+('右' if k>0 else '左')+str(j+1)
   delay=3-j+int(k>0)
   start=(k*u,v,z)
   a=(k*x0,y0,z);b=(k*x1,y1,z)
   # The 90 s film looks out past the panels. Roll the front pair clear of
   # the gate on real paths before retiring the cue, leaving the main
   # NII choreography unchanged. The outer carriage leads on stage right.
   out=(k*(2.84 if k<0 else 2.96),y1,z) if j==1 else (-3.891,y1,z) if k<0 and j==3 else b
   keyed(screen,'location',[(1,start),(1669,start),(1732+delay,a),(1771+delay,a),(1821+delay,b),
                            (1896 if j==3 else 1898,b),(1928 if j==3 else 1933,out)])
   keyed(screen,'rotation_euler',[(1,(0,0,.06*k)),(1669,(0,0,.06*k)),(1732+delay,(0,0,.116*k)),(1772+delay,(0,0,.116*k)),(1804,(0,0,-.145*k if j%2 else .123*k)),(1822,(0,0,angle))])
   range_on(screen,914,1933)
 log('花 · 8 pierced panels')


"""Milled lobby plaques. x is measured across the display, d out from the wall."""
from core import *
import json
import shapely as sh
paths=json.loads(Path(__file__).with_name('crests.json').read_text(encoding='ascii'))
edge=mat('Team badge · fine rolled rim','cf9d51',.202,.842,noise=274,coat=.215)
acrylic=mat('Team badge · milky acrylic','ece2d4',.303,.118,coat=.261)
nickel=mat('Team badge · spacers','967342',.276,.776,noise=239)
def medal(shape,a,b,face):
 # One edge loop around the outside and one around each pierced letter.
 # Coordinates in mm. Constrained triangles retain the counters of tiny letters.
 shape=sh.orient_polygons(shape)
 polys=sh.get_parts(shape)
 verts=[];faces=[];idx={}
 def v(t,d):
  key=(t[0],d,t[1])
  if key not in idx:
   idx[key]=len(verts);verts.append((.001*t[0],-.001*d,.001*t[1]))
  return idx[key]
 triangles=sh.get_parts(sh.orient_polygons(sh.constrained_delaunay_triangles(shape)))
 if not len(triangles):return
 for q in sh.get_coordinates(triangles).reshape(-1,4,2):
  f=q[:3]
  faces.append(tuple(v(t,b) for t in f))
  faces.append(tuple(v(t,a) for t in reversed(f)))
 for p in polys:
  for ring in (p.exterior,*p.interiors):
   coords=ring.coords[:]
   for i,j in zip(coords,coords[1:]):
    faces.append((v(i,a),v(j,a),v(j,b),v(i,b)))
 part(verts,faces,face)
def crest(x,y,z,k,name):
 enamel=mat('Gloss enamel · '+name,('85d6f5','9444bd','e77e19','a7c936')[k],.265,.083,.061,coat=.376)
 backing=mat('Tinted glass on gold · '+name,('5c483e','ded3c6','d6c7b6','c5bfa2')[k],.29,.438,coat=.414)
 shape=[]
 for paths0 in paths['snhx'[k]]:
  shell,*holes=[np.asarray(q).reshape(-1,2)*.01 for q in paths0]
  shape.append(sh.Polygon(shell,holes))
 mark=sh.union_all(shape)
 outline=mark.buffer(12.26).buffer(-8.48).simplify(.092)
 assert outline.geom_type=='Polygon',name
 plate=sh.Polygon(outline.exterior)
 for i in sides:
  tube((i*.056,.001,0),(i*.056,-.03,0),.0088,nickel,24)
  tube((i*.056,.001,0),(i*.056,-.006,0),.0122,edge,24)
  tube((i*.056,-.026,0),(i*.056,-.031,0),.0109,edge,24)
 medal(plate,28,39.2,acrylic)
 medal(plate.buffer(.184).simplify(.064),39.2,40.58,edge)
 medal(plate.buffer(-1.079).simplify(.062),40.58,41.7,backing)
 medal(mark.buffer(.346,quad_segs=3).simplify(.064),41.7,42.27,edge)
 medal(mark,42.27,43.87,enamel)
 plaque=finish('队徽 · Team '+name+' / Enamel, brass & acrylic')
 plaque.location=(x,y,z);plaque.rotation_euler[2]=-pi/2
 plaque['Template']='SNH48 Team '+name+'  •  Sail Your Dream'
 plaque['Reference']='BV1gvs36LEFj 2026-11-14  00:28–00:45'
 return plaque

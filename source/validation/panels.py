"""Validate real wheel contact, footprint and clearance along the whole carriage move."""
from pathlib import Path
import sys,bpy
import math
from mathutils import Vector
from itertools import combinations
from shapely import Polygon
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from stageplan import roofpoints
from datum import DY,UPSTAGE
from sequence import camera,span,INDEX
def check(file):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 s=bpy.context.scene
 with bpy.data.libraries.load(str(file.resolve()),link=False) as (d,selected):
  selected.objects=[name for name in d.objects if name.startswith('花 · 屏风 ')]
 props=selected.objects
 assert len(props)==8 and len(set(o['Stencil'] for o in props))==8
 bounds={}
 for o in props:
  s.collection.objects.link(o)
  bounds[o]=[Vector((x,y,0)) for x,y in [(-.37,-.25),(.37,-.25),(.37,.25),(-.37,.25)]]
  contact=[v.co for v in o.data.vertices if v.co.z<.00031]
  assert len({(p.x>0,p.y>0) for p in contact})==4
  assert abs(min(v.co.z for v in o.data.vertices))<.00031
  assert all(o.scale[i]==1 for i in range(3))
  assert .14<o['Openwork area']<.43
  assert .025<o['Clear gaps']<o['Openwork area']

 deck=Polygon(roofpoints()+[(6.221,23.613),(-6.221,23.613)])
 # Clearance for the angled outer pair is checked conservatively against
 # the full equipment box and the projected rectangle of its support.
 for k in (-1,1):
  a=.795*k
  x=k*4.928+.113;y=20.202
  deck=deck.difference(Polygon([(x+u*math.cos(a)-v*math.sin(a),y+v*math.cos(a)+u*math.sin(a)) for u,v in [(-.486,-.423),(.486,-.423),(.486,.244),(-.486,.244)]]))
 failures={}
 md=(1,None)
 lim=(1,None)
 for f in [913,*range(914,1934),1934]:
  s.frame_set(f)
  assert all(o.hide_render==(f<914 or f>1933) for o in props)
  if f in (913,1934):continue
  shapes={}
  if f>=1932:
   view=INDEX['回望']
   lo,hi=span(view)
   assert lo<=f<=hi
   p,t,lens,_=camera(view,(f-lo)/(hi-lo))
   forward=(Vector(t)-Vector(p)).normalized()
   right=forward.cross(Vector((0,0,1))).normalized()
  for o in props:
   mat=o.matrix_world
   assert abs(mat.translation.z-UPSTAGE)<.00011
   assert abs(mat[2][2]-1)<.00001
   def xy(p):
    x,y,z=mat@p
    return (x,y-DY)
   shape=Polygon([xy(v) for v in bounds[o]])
   if not deck.contains(shape):
    area=round(shape.difference(deck).area,5)
    if o.name not in failures or failures[o.name][0]<area:failures[o.name]=(area,f,shape.bounds)
   distance=shape.distance(deck.boundary)
   if distance<lim[0]:lim=(distance,(o.name,f))
   if f>=1932:
    # Even the swept wheelbase must be outside the recorded image
    # before the cue is retired on 1934. Test all eight box corners.
    for v in o.bound_box:
     ray=mat@Vector(v)-Vector(p)
     along=ray.dot(forward)
     assert along<=0 or abs(lens*ray.dot(right))>18.1*along,(o.name,f,v[:])
   shapes[o]=shape
  for a,b in combinations(props,2):
   d=shapes[a].distance(shapes[b])
   if d<md[0]:md=(d,(a.name,b.name,f))
   if d<.009:failures.setdefault((a.name,b.name),(f,d))
 print('1020 show frames · 8 stencils, 32 wheels, closest inter-panel',md,'edge/equipment',lim)
 assert not failures,failures
if __name__=='__main__':check(Path(sys.argv[1]))


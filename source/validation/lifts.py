"""Geometric clearance test and optional render in a temporary scene copy.
The test heights are deliberately uneven. Do not keyframe the master."""
import sys,argparse,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from stageplan import GRID_X as X,GRID_Y as Y
from datum import UPSTAGE as Z,DY
from math import isclose
def check(file,folder=None,samples=16,width=1600,views=None):
 import bpy
 if folder:from refine import proof
 bpy.ops.wm.open_mainfile(filepath=str(Path(file).resolve()))
 c=bpy.context;s=c.scene
 s.frame_set(1)
 # Optical volumes have no physical surfaces.
 for o in s.objects:
  if o.name.startswith("Haze"):o.hide_set(True)
 assembly={o['Deck index']:o for o in s.objects if 'Deck index' in o}
 assert set(assembly)==set(range(6))
 def hit(x,y):
  ok,v,_,_,o,_=s.ray_cast(c.evaluated_depsgraph_get(),(x,y+DY,Z+.611),(0,0,-1),distance=.956)
  assert ok,(x,y)
  return v.z,o
 for heights in ([0]*6,[.313,.111,.313,.116,.433,.209],[.0,.0,.32,.19,.0,.24],[.087,.4,.093,.211,.4,.286]):
  for k,o in assembly.items():o.location.z=o['Rest height / house']+heights[k]
  c.view_layer.update()
  checks=0
  for k,o in assembly.items():
   i=k%3;j=k//3
   assert abs(o.matrix_world.translation.z-Z-heights[k])<.001
   for u in (.013,.111,.247,.386,.5,.614,.765,.94,.987):
    for v in (.016,.174,.389,.5,.678,.849,.984):
     h,face=hit(X[i]*(1-u)+X[i+1]*u,Y[j]*(1-v)+Y[j+1]*v)
     assert abs(h-Z-heights[k])<.003 and face.parent==o,(k,face.name,h-Z)
     checks+=1
   # A ray from just under the moving unit's perimeter must not hit
   # a coplanar fixed surface at the original work-light height.
   if heights[k]>.101:
    for dx in (.16,.268,.445):
     x=X[i]+dx;y=Y[j]+.257
     _,pt,_,_,obj,_=s.ray_cast(c.evaluated_depsgraph_get(),(x,y+DY,Z+.02),(0,0,-1),distance=.2)
     assert not obj or obj.parent==o,(x,y,obj.name)
   assert len(o.children)>=3
  for y in [Y[0]-.032,Y[2]+.032]:
   for x in (-1.281,.059,1.424):
    h,face=hit(x,y)
    assert abs(h-Z)<.002 and face.parent is None,(x,y,h-Z,face.name)
  print('lifts',heights,checks,'co-moving probes, rim stationary',flush=True)
 if folder:
  proof(s,views or ['desk28','broadcast','opposite'],folder,width,samples,0)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('file',type=Path)
 p.add_argument('--out',type=Path)
 p.add_argument('--samples',type=int,default=16)
 p.add_argument('--width',type=int,default=1600)
 p.add_argument('--views',nargs='+')
 a=p.parse_args()
 check(a.file,a.out,a.samples,a.width,a.views)


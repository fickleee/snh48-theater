"""Trace eye-to-stage rays in the assembled, empty theatre.
A ray reaching a screen has no opaque blocker along that line, regardless
of lens framing. Report obstructions rather than hiding the cameras or gear.
Usage: python source/validation/sightlines.py MODEL JSON
"""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bpy,math
from mathutils import Vector as V
from collections import Counter
from datum import house
from stageplan import MAIN,MID_Y,SIDES,WING_Y
from seating import locations
from statistics import median
def measure(path,out):
 bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()),use_scripts=False)
 ctx=bpy.context;s=ctx.scene
 s.frame_set(1488)
 for o in s.objects:
  if o.hide_render or o.name.startswith(('Haze ·','Rain ·','Steam ·')):o.hide_viewport=True
 ctx.view_layer.update()
 dg=ctx.evaluated_depsgraph_get()
 seats={k:v for k,v in locations().items() if v['zone']=='r'}
 actual={f"r{o['Row']:02d}{o['Number']:02d}":o for o in s.objects if 'Row' in o and 'Number' in o and o.type=='MESH'}
 assert len(actual)==len(seats)==240
 def XYZ(i,j):return actual[f'r{i:02d}{j:02d}'].matrix_world.translation
 widths=[abs(XYZ(i,j).x-XYZ(i,j+2).x) for i in range(1,11) for j in range(1,23)]
 pitches=[XYZ(i,j).y-XYZ(i+1,j).y for i in range(1,10) for j in range(1,25)]
 rises=[XYZ(i+1,j).z-XYZ(i,j).z for i in range(1,10) for j in range(1,25)]
 spans=[max(XYZ(i,j).y for j in range(1,25))-min(XYZ(i,j).y for j in range(1,25)) for i in range(1,11)]
 info={'width':median(widths),'run':median(pitches),'rise':median(rises),'row_depths':spans}
 print(info,flush=True)
 target={}
 for key,(x,z,w,h),y in zip(['L','C','R'],(SIDES[0],MAIN,SIDES[1]),(WING_Y,MID_Y,WING_Y)):
  for ab,u,v in [('c',0,0),('ul',-.46,.445),('ur',.46,.445),('ll',-.46,-.445),('lr',.46,-.445)]:
   target[key+'_'+ab]=V(house((x+w*u,y,z+h*v)))
 target['letters']=V(house((0,23.66,8.53)))
 target['performer']=V(house((0,20.718,6.898)))
 target['floor']=V(house((0,20.718,5.406)))
 blockers=Counter();targets=Counter();hits={}
 for i,(k,v) in enumerate(seats.items()):
  p=V(v['pos']);hits[k]={}
  assert (p-actual[k].matrix_world.translation-V((0,.037,1.21))).length<.003,k
  for name,to in target.items():
   ray=to-p
   ok,hit,_,_,ob,_=s.ray_cast(dg,p,ray.normalized(),distance=ray.length-.095)
   if ok:
    hits[k][name]=[ob.name,round((p-hit).length,4)]
    targets[name]+=1;blockers[ob.name.split('.')[0]]+=1
  if i%60==59:print('tested',i+1,'/',len(seats),flush=True)
 print('r0809',hits['r0809'],'r0822',hits['r0822'])
 print('Obstructed:',targets,blockers.most_common(10))
 info['rays']=len(seats)*len(target)
 info['hits']=hits;info['blocked']=dict(targets);info['blockers']=dict(blockers)
 info['endpoints']={k:list(p) for k,p in target.items()}
 info['poses']={k:v['pos'] for k,v in seats.items()}
 Path(out).write_text(json.dumps(info,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':measure(*sys.argv[1:])

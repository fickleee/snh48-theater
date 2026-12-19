"""Sweep the lens along the edited cameras through evaluated mesh geometry.
A compact list of near misses makes it possible to spot check at speed.
"""
import sys, json, math, os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bpy
import numpy as np
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
from sequence import CUTS,span
def inspect(project,out,ids):
 bpy.ops.wm.open_mainfile(filepath=str(project.resolve()))
 s=bpy.context.scene
 ctx=bpy.context
 dg=ctx.evaluated_depsgraph_get()
 s.frame_set(692)
 ctx.view_layer.update()
 # Per-mesh BVH instance sharing. Keep the paper fully extended for a
 # conservative clearance envelope in the payout shot.
 entries=[]
 print('Bounding evaluated geometry',flush=True)
 for ob in s.objects:
  if ob.type not in {'MESH','CURVE','FONT'}:continue
  if ob.name.startswith(('Haze ·','Rain ·','Steam ·')):continue
  o=ob.evaluated_get(dg)
  if o.hide_render or o.hide_viewport:continue
  mat=o.matrix_world.copy()
  v=np.asarray([mat@V(a) for a in o.bound_box])
  if v.size:
   sig=(ob.data.as_pointer(),ob.as_pointer() if ob.modifiers else 0)
   entries.append((v.min(0),v.max(0),ob,sig,mat.inverted_safe(),mat))
 # Closest point on each moving entrance leaf must be measured at
 # that frame rather than at the fully open pose used for the BVH.
 from bpy_extras.anim_utils import action_get_channelbag_for_slot
 moving={}
 for j,(_,_,ob,sig,inv,mat) in enumerate(entries):
  if 'Hinge' not in ob or not ob.animation_data:continue
  an=ob.animation_data
  b=action_get_channelbag_for_slot(an.action,an.action_slot)
  fc=next((q for q in b.fcurves if q.data_path=='rotation_euler' and q.array_index==2),None)
  if fc:moving[j]=fc
 lower=np.array([e[0] for e in entries])
 upper=np.array([e[1] for e in entries])
 print('Bounds',len(entries),flush=True)
 cache={};report=[]
 for i in ids:
  if isinstance(i,str):
   c=s.objects[i]
   a,b=c['Take range']
  else:
   a,b=span(i-1)
   c=next(t.camera for t in s.timeline_markers if t.frame==a)
  # Read baked lens curves for a full 24 Hz track; no changes to the master.
  anim=c.animation_data
  curves=action_get_channelbag_for_slot(anim.action,anim.action_slot).fcurves
  where=sorted((q for q in curves if q.data_path=='location'),key=lambda q:q.array_index)
  assert len(where)==3,c.name
  near=.026 if isinstance(i,int) and CUTS[i-1][1] in ('票根','票上的九') else .124 if i in ('coffee','upstairs') else .049
  dists=[];errors=[];path=[]
  for f in range(a,b+1):
   p=V(tuple(v.evaluate(f) for v in where))
   path.append(tuple(p))
   xy=np.array(p)
   close=np.flatnonzero(((upper>=xy-.179)&(lower<=xy+.179)).all(1))
   hit=(.179,'none')
   if -2<p.y<1.3 and abs(p.x)<1.75:close=set(close).union(moving)
   for k in close:
    _,_,ob,sig,inv,mat=entries[k]
    if k in moving:
     mat=Matrix.Translation(mat.translation)@Matrix.Rotation(moving[k].evaluate(f),4,'Z')
     inv=mat.inverted_safe()
    if sig not in cache:cache[sig]=BVHTree.FromObject(ob,dg)
    pos,normal,idx,_=cache[sig].find_nearest(inv@p)
    if pos is None:continue
    dist=(mat@pos-p).length
    if dist<hit[0]:hit=dist,ob.name
   dists.append((round(hit[0],5),f,hit[1]))
   if hit[0]<near:errors.append(dists[-1])
  row=dict(shot=c.name,frames=[a,b],closest=min(dists),violations=errors,max_step=round(float(np.linalg.norm(np.diff(path,axis=0),axis=1).max()),5))
  print(c.name,'closest',min(dists),'warnings',len(errors),'peak displacement',row['max_step'],flush=True)
  report.append(row)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=1),encoding='utf8')
 if any(r['violations'] for r in report):raise RuntimeError('Verify close approaches')
if __name__=='__main__':
 p,out,*ids=sys.argv[1:]
 inspect(Path(p),Path(out),[int(i) if i.isnumeric() else i for i in ids] or [*range(1,len(CUTS)+1),'upstairs','coffee','followDoor','walkUp','crossing'])


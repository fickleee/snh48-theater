"""Check clearance, projection of the moon, camera motion and the continuity of the house cue."""
import bpy,json,sys,math
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from endcam import *
def verify(file,dest):
 bpy.ops.wm.open_mainfile(filepath=str(Path(file).resolve()),use_scripts=False)
 ctx=bpy.context;s=ctx.scene
 assert (s.frame_start,s.frame_end,s.frame_current)==(1,END,LIVE_END+1)
 assert s.camera.name.startswith('02') and s.render.fps==24 and s.render.fps_base==1
 textures=[im for im in bpy.data.images if im.source=='FILE']
 assert textures and all(im.packed_file for im in textures),[im.name for im in textures if not im.packed_file]
 print('Ready',s.frame_current,s.camera.name,'packed',len(textures),flush=True)
 s.frame_set(LIVE_END+1)
 dg=ctx.evaluated_depsgraph_get()
 # Admit the entire moving flats and mirrorball into the closest-surface check.
 boxes=[];moving=[]
 for ob in ctx.view_layer.objects:
  if ob.type not in {'MESH','CURVE','FONT'} or ob.hide_render:continue
  if ob.name.startswith(('Haze','Steam','Rain')):continue
  if ob.name.startswith(('花 · 屏风','18.79  ·  镜球')):moving.append(len(boxes))
  o=ob.evaluated_get(dg)
  v=np.array([o.matrix_world@V(a) for a in o.bound_box])
  boxes.append((ob,v.min(0),v.max(0)))
 lower,upper=[np.array([b[j] for b in boxes]) for j in (1,2)]
 bvh={}
 rows=[]
 for j in range(REVEAL[0],END):
  if RETURN_LIVE[1]<=j<LIVE_END:continue
  s.frame_set(j+1)
  c=s.camera
  p=c.matrix_world.translation
  r=c.matrix_world.to_quaternion()
  P,Q,mm,_,roll,_=pose(j)
  assert (p-V(P)).length<1.e-4 and abs(c.data.lens-mm)<1.e-4,(j,p,P)
  vec=r@V((0,0,-1))
  assert (vec-(V(Q)-V(P)).normalized()).length<.0001
  xy=np.asarray(p);cut=.89
  close=set(np.flatnonzero(((upper>=xy-cut)&(lower<=xy+cut)).all(1))).union(moving)
  hit=(cut,'none')
  for idx in close:
   ob=boxes[idx][0]
   mat=ob.evaluated_get(dg).matrix_world.copy()
   if idx not in bvh:bvh[idx]=BVHTree.FromObject(ob,dg)
   nearest=bvh[idx].find_nearest(mat.inverted_safe()@p)[0]
   if nearest is None:continue
   gap=(mat@nearest-p).length
   if gap<hit[0]:hit=gap,ob.name
  v=world_to_camera_view(s,c,V(house((MAIN[0]+.055,MID_Y,MAIN[1]))))
  rows.append(dict(frame=j,pos=list(p),rotation=list(r),lens=mm,light=s.objects['Face light · warm'].data.energy,
                   clearance=hit[0],object=hit[1],moon=[round(v.x*852,3),round((1-v.y)*480,3)]))
  if j%24==0:print(j,rows[-1]['moon'],hit,flush=True)
 report={}
 for k,group in [('pull',rows[:RETURN_LIVE[1]-REVEAL[0]]),('fly',rows[RETURN_LIVE[1]-REVEAL[0]:])]:
  xyz=np.array([v['pos'] for v in group]);r=np.array([v['rotation'] for v in group]);r/=np.linalg.norm(r,axis=1)[:,None]
  v=np.linalg.norm(np.diff(xyz,axis=0),axis=1)
  dy=np.rad2deg(2*np.arccos(np.clip(abs(np.sum(r[1:]*r[:-1],axis=1)),0,1)))
  near=min(group,key=lambda a:a['clearance'])
  assert max(np.abs(np.diff(v)))*24<.18,(k,'jump in camera speed')
  assert max(np.abs(np.diff(dy)))*24<4,(k,'jump in turn speed')
  if k=='fly':
   assert min(row['light'] for row in group)>0
   assert abs(180.-dy.sum())<22.,('incomplete turn',dy.sum())
  else:
   # Continuous retreat. Detect a shifted centre even if the camera still clears the house.
   assert max(np.linalg.norm(np.diff([row['moon'] for row in group],axis=0),axis=1))<1.25
  report[k]=dict(frames=len(group),length=float(v.sum()),speed=float(max(v)*24),turn=float(max(dy)*24),closest=near)
  print(k,report[k],flush=True)
 Path(dest).write_text(json.dumps({'motion':report,'samples':rows},ensure_ascii=False,indent=1),encoding='utf8')
 assert min(row['clearance'] for row in rows)>.114
 assert report['fly']['turn']<58.
 print('Verified',len(rows))
if __name__=='__main__':verify(*sys.argv[1:])

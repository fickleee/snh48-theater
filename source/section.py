"""Architectural cutaway photographs of the actual theatre meshes.

Each plate is made in memory. The master and its animation data are never
written back. The plinth, studio and warm section caps belong to the diagram.
python source/section.py StarDream.blend WORK auditorium
"""
import sys,math,argparse,time,os
from pathlib import Path
import bpy,bmesh
import numpy as np
from mathutils import Vector as V
from render import configure,unlock_stills,aim,output
from PIL import Image
# Plans are both shot looking straight down. The street is at the left
# edge of the 16:9 plate. Turn the page a quarter turn to put it at the foot.
# Maintain an identical orthographic gate for registration and tracing.
PLAN_GATE=36.56
PLAN_Y=14.6
PLANES=('lowerplan','upperplan')
plates={
 'lowerplan':('LowerPlan',598,(0,0,1)),
 'upperplan':('UpperPlan',1320,(0,0,1)),
 'auditorium':('HouseModel',1865,(-.731,-1.246,.783)),
 'streetlevel':('LobbyModel',598,(-.772,-1.297,1.618)),
 'entry':('EntryModel',552,(.001,-.505,1.36)),
 'stair':('StairsModel',944,(1.061,-1.213,.974)),
 'section':('Section',181,(1.403,-.459,.693))}
def note(*args):print(*args,file=sys.stderr,flush=True)
def paint(name,c,metal=0,rough=.51):
 m=bpy.data.materials.new(name);m.use_nodes=True
 q=m.node_tree.nodes.get('Principled BSDF').inputs
 q['Base Color'].default_value=(*c,1.)
 q['Metallic'].default_value=metal;q['Roughness'].default_value=rough
 m.diffuse_color=(*c,1.)
 return m
def studio(s,plate):
 # Large neutral card under a dark plinth. The warm cap and foil along
 # the cut read even when zoomed out. No overlay, text or projected image.
 w=bpy.data.worlds.new('Studio');s.world=w;w.use_nodes=True
 q=w.node_tree.nodes['Background'].inputs
 q[0].default_value=(.392,.469,.628,1);q[1].default_value=.382
 ground=paint('Studio • dark linen',(.009,.014,.027),0,.823)
 base=paint('Plinth • blue black',(.034,.043,.061),.27,.369)
 bronze=paint('Plinth • bronze reveal',(.725,.35,.129),.719,.263)
 def cube(lo,hi,material,bevel=0):
  p=.5*(V(lo)+V(hi))
  bpy.ops.mesh.primitive_cube_add(size=1,location=p)
  o=bpy.context.object;o.name=material.name
  o.dimensions=V(hi)-V(lo);o.data.materials.append(material)
  for v in o.data.vertices:v.co=[x*k for x,k in zip(v.co,o.scale)]
  o.scale=(1,1,1)
  if bevel:
   b=o.modifiers.new('Chamfer','BEVEL');b.width=bevel;b.segments=5
   o.modifiers.new('Normals','WEIGHTED_NORMAL')
  return o
 def pad(x0,x1,y0,y1,z):
  cube((x0+.28,y0+.28,z-.586),(x1-.28,y1-.28,z-.162),base,.045)
  cube((x0+.078,y0+.078,z-.301),(x1-.078,y1-.078,z-.246),bronze,.016)
  cube((x0,y0,z-.217),(x1,y1,z-.002),base,.045)
 z=(1.872 if plate=='upperplan' else 3.263) if plate in ('auditorium','upperplan') else .001
 cube((-215,-190,z-.84),(210,244,z-.577),ground)
 if plate in PLANES:
  # Both plans use the same plinth. Its unoccupied dark area stands
  # for areas outside the reconstruction, not additional open floor.
  pad(-9.538,9.538,-.352,31.19,z)
 elif plate=='auditorium':
  pad(-9.65,9.65,-.101,31.19,z)
  cube((-9.017,7.02,3.26),(9.024,18.082,4.365),base,.022)
  cube((-2.695,.203,3.261),(4.458,7.055,4.548),base,.036)
 elif plate=='streetlevel':pad(-9.76,9.76,-2.062,18.179,z)
 elif plate=='entry':pad(-5.711,9.67,-1.284,12.754,z)
 elif plate=='stair':pad(-9.15,-1.281,-.231,8.247,z)
 else:
  pad(-9.679,9.355,-2.113,31.167,z)
  # The plinth supports the model of the stage over the unsurveyed void.
  cube((-9.134,17.978,.001),(8.692,30.87,3.267),base,.038)
 end=7.75 if plate=='stair' else 17. if plate=='streetlevel' else 30.2
 cx=-3.5 if plate=='stair' else 0
 def panel(name,p,q,watts,size,c):
  d=bpy.data.lights.new(name,'AREA')
  o=bpy.data.objects.new(name,d);s.collection.objects.link(o)
  o.location=p;o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
  d.shape='DISK';d.size=size;d.energy=watts;d.color=c
  o.visible_glossy=False
 house=plate in ('auditorium','section','upperplan')
 gain=1. if house else .559
 panel('Key',(cx+7,2,19),(cx,end*.45,z+2),6620*gain,8.43,(1.,.839,.714))
 panel('Edge',(cx-14,end,16.5),(cx,end*.63,z+4),7580*gain,8.35,(.541,.733,1.))
 panel('Practical',(cx-9,-1,10.5),(cx,4,1.8+z),1130*gain,6.15,(1.,.692,.438))
 if house:panel('Footlights',(-7,32,15),(0,23,5),2720,6.405,(.754,.636,1.))

def section_mesh(o,lo,hi,cap,dg):
 # Transform each plane into local coordinates. Re-use every untouched
 # instance, and localise a copy only when it actually crosses the section.
 mat=o.matrix_world.copy()
 bounds=[mat@V(v) for v in o.bound_box]
 rules=[]
 for i in range(3):
  a=min(v[i] for v in bounds);b=max(v[i] for v in bounds)
  if a>=hi[i] or b<=lo[i]:o.hide_render=True;return
  if a<lo[i]-.00001:rules.append((i,lo[i],-1))
  if b>hi[i]+.00001:rules.append((i,hi[i],1))
 if not rules:return
 if o.type!='MESH':o.hide_render=True;return
 mesh=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg)
 o.modifiers.clear();o.data=mesh
 mesh.materials.append(cap)
 idx=len(mesh.materials)-1
 bm=bmesh.new()
 bm.from_mesh(mesh)
 try:
  inv=mat.inverted_safe()
  for i,q,d in rules:
   if not bm.faces:break
   pos=V((0,0,0));pos[i]=q
   vec=V((0,0,0));vec[i]=d
   normal=(mat.to_3x3().transposed()@vec).normalized()
   cut=bmesh.ops.bisect_plane(bm,geom=[*bm.verts,*bm.edges,*bm.faces],dist=.00001,
                     plane_co=inv@pos,plane_no=normal,clear_outer=True)
   border=[e for e in cut['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid and e.is_boundary]
   if not border:continue
   for f in bmesh.ops.holes_fill(bm,edges=border,sides=0)['faces']:
    f.material_index=idx;f.smooth=False
  if not bm.faces:o.hide_render=True;return
  bm.normal_update();bm.to_mesh(mesh);mesh.update()
 finally:bm.free()

def plate_region(plate,coll,name):
 level=int(coll[:2]) if coll[:2].isdigit() else 0
 low=(-9.542,-1.863,-.025)
 high=(9.542,18.102,2.887)
 stair=level==9 and 'Public stair' in coll
 public=level in (8,10) or stair or name=='Lobby slab' or level==2 and name.startswith(('02.1','02.5','02.6','02.7','02.8'))
 gallery=level==9 and not stair
 if plate=='lowerplan':
  if not public:return
  if stair:
   # The turn is at z=3.36. Cutting all of B at the lobby height
   # removes its last steps. Hide the crossing return one floor up.
   if name.startswith(('09.2  ·  C','09.5')):return
   return low,(9.514,18.102,3.673)
  return low,(9.514,18.102,2.453)
 if plate=='upperplan':
  if stair:
   if name.startswith(('09.5','09.1c')):return
   return (-8.982,2.296,1.991),(-2.665,8.181,5.993)
  if gallery:return (-3.685,.041,4.373),(4.711,8.898,6.391)
  if 11<=level<=16:
   # Show all ten rows above the brick entry, even where the real
   # floor rises higher than the straight section through the portal.
   roof=8.927 if level==12 or name.startswith('Stepped rake') else 6.425
   return (-9.164,7.035,3.146),(9.163,30.89,roof)
  return
 if plate=='entry':
  if not public:return
  # Cropped high oblique section through the actual lobby and archive wall.
  # Cut the glass lower so it does not conceal the entry path.
  return (-5.472,-1.061,-.025),(9.415,12.63,1.267 if level==2 else 2.786)
 if plate=='streetlevel':
  if not public:return
  return low,high
 if plate=='stair':
  if stair:
   if name.startswith(('09.5','09.1c')):return
   if name.startswith('09.1'):
    # Follow the wall behind B, clear the lintel over the third run.
    return (-8.873,2.31,.39),(-2.512,8.11,1.289)
   return (-8.923,2.31,.161),(-2.52,8.11,6.183)
  if gallery and name.startswith('09.6'):
   return (-2.69,2.42,4.46),(-2.582,4.38,5.062)
  if name.startswith(('08  ·  前厅','Lobby slab')):
   return (-8.975,.169,-.025),(-1.466,8.15,.409)
  if name.startswith(('Counter signs','Corian reception','08.2')):
   return (-3.005,.179,.37),(-1.482,7.476,2.159)
  return
 if public:
  if plate!='section':return
  return low,(8.893,18.108,4.517 if not stair else 6.461)
 if gallery:
  return (-3.685,.043,4.373),(4.711,8.898,7.309)
 if not (11<=level<=16):return
 # Cut the nearest lining and its fixtures together. The two views
 # look from opposite sides of the auditorium.
 left,right=(-8.435,9.283) if plate=='auditorium' else (-9.283,8.435)
 if level==12 or name.startswith('Stepped rake'):
  return (left,7.04,3.145),(right,30.792,8.927)
 if level==11:return (left,7.056,3.197),(right,30.792,7.918)
 return (left,7.022,3.145),(right,30.792,7.911)

def make_plate(a,plate):
 name,frame,direction=plates[plate]
 bpy.ops.wm.open_mainfile(filepath=str(a.file.resolve()),use_scripts=False)
 s=bpy.context.scene
 configure(s,a.samples,a.device);unlock_stills(s)
 assert s.cycles.device=='GPU'
 s.frame_set(frame)
 s.render.image_settings.quality=99
 s.cycles.adaptive_threshold=.018;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3
 s.render.use_motion_blur=False
 for lc in s.view_layers[0].layer_collection.children:
  n=lc.collection.name
  if not n[:2].isdigit():continue
  level=int(n[:2]);exclude=level in (1,4,5,6,7,17,18,20)
  lc.collection.hide_render=exclude;lc.exclude=exclude
 bpy.context.view_layer.update()
 cap=paint('Section • pale walnut',(.521,.267,.132),.232,.318)
 dg=bpy.context.evaluated_depsgraph_get()
 all_objects=list(bpy.context.view_layer.objects)
 keep=[]
 for o in all_objects:
  if o.hide_render or o.type in ('CAMERA','EMPTY'):continue
  group=o.users_collection[0].name
  if o.type=='LIGHT':
   # Keep low-powered fixtures in the cut rooms. The studio relights the rest.
   if plate in PLANES:
    o.hide_render=True
    continue
   o.hide_render=not (group[:2] in ('08','09','10') and plate!='auditorium' or group[:2] in ('11','12','13','14','15','16') and plate in ('section','auditorium') and o.data.energy<151)
   continue
  area=plate_region(plate,group,o.name)
  if area is None:o.hide_render=True
  else:
   keep.append((o,area))
   if plate=='stair' and o.name.startswith('09.1  ·'):
    # Retain the high walls behind the team panels and the four MVPs.
    # Work on local clipping copies, never edit the master geometry.
    for lo,hi in [
     ((-8.954,2.40,1.289),(-8.852,6.451,6.11)),
     ((-8.945,6.454,1.289),(-3.13,6.543,4.102))]:
     wall=o.copy();s.collection.objects.link(wall);keep.append((wall,(lo,hi)))
 note('Clipping',len(keep),'objects for',plate)
 bpy.context.view_layer.update()
 for i,(o,(lo,hi)) in enumerate(keep):
  section_mesh(o,lo,hi,cap,dg)
  if i%500==499:note(f'[{i+1}/{len(keep)}] {plate}')
 studio(s,plate)
 # Fit to the plinth and the roofless mass, leaving the dark contact
 # shadow visible. Reverse the direction for the exposed stair return.
 c=bpy.data.objects.new('Cutaway · '+plate,bpy.data.cameras.new('Cutaway'))
 s.collection.objects.link(c);s.camera=c
 c.data.type='ORTHO'
 sizes={'stair':((-9.15,-.231,-.586),(-1.281,8.247,6.1)),
   'lowerplan':((-9.538,-1.99,-.6),(9.538,31.19,2.47)),
   'upperplan':((-9.538,-1.99,1.8),(9.538,31.19,6.425)),
   'auditorium':((-9.65,-.101,2.677),(9.65,31.19,9.38)),
   'streetlevel':((-9.76,-2.062,-.586),(9.76,18.179,2.91)),
   'entry':((-5.711,-1.284,-.586),(9.67,12.754,2.786)),
   'section':((-9.679,-2.113,-.586),(9.355,31.167,9.39))}
 lo,hi=map(V,sizes[plate])
 ctr=(lo+hi)*.5
 aim(c,ctr+V(direction).normalized()*71,ctr,58)
 q=c.rotation_euler.to_matrix().transposed()
 bounds=[q@(V((x,y,z))-ctr) for x in (lo.x,hi.x) for y in (lo.y,hi.y) for z in (lo.z,hi.z)]
 c.data.ortho_scale=2.117*max(max(abs(v.x),abs(v.y)*16/9) for v in bounds)
 if plate in PLANES:
  c.rotation_euler=(0,0,math.pi/2)
  c.location=(0,PLAN_Y,65.)
  c.data.ortho_scale=PLAN_GATE
 dst=a.folder/(name+'.jpg')
 tmp=dst.with_suffix('.part.jpg')
 bpy.context.view_layer.update()
 note(plate,'film width',c.data.ortho_scale)
 output(s,tmp,a.width,a.width*9//16)
 with Image.open(tmp) as im:im.load();assert im.size==(a.width,a.width*9//16)
 tmp.replace(dst)
 note('Verified',dst)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('file',type=Path)
 p.add_argument('folder',type=Path)
 p.add_argument('plates',nargs='*')
 p.add_argument('--width',type=int,default=5120)
 p.add_argument('--samples',type=int,default=64)
 p.add_argument('--device',choices=['OPTIX','CUDA'],default='OPTIX')
 a=p.parse_args()
 a.folder.mkdir(exist_ok=True,parents=True)
 selected=a.plates or [k for k in plates if k!='entry']
 for j,k in enumerate(selected,1):
  note(f'[{j}/{len(selected)}] {k}')
  make_plate(a,k)

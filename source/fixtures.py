"""Visibility of actual channel letters and PAR lenses for interactive show lighting.

The three channels separate the marquee, overhead row and side fixtures. This
is an in-memory pass at frame 2161. The packed Blender project is never saved.
"""
from pathlib import Path
import argparse,hashlib,json,os,sys,time,math,base64
from PIL import Image
import seating
from shots import places
home=Path(__file__).resolve().parents[1]
keys='front row01 stage rail house booth aisle stalls side wide return row06 pitcam broadcast'.split()
def setup(s,width,samples,cpu):
 from pano import bpy,configure,unlock_stills,layer_set
 from lightmap import material_replacement
 if not cpu:configure(s,samples)
 unlock_stills(s)
 layer_set('upper')
 s.frame_set(2161)
 s.render.use_persistent_data=True
 s.render.engine='CYCLES';s.cycles.samples=samples
 s.render.use_compositing=False;s.render.film_transparent=False
 s.render.dither_intensity=0;s.render.resolution_percentage=100
 s.view_settings.look='None';s.view_settings.view_transform='Raw'
 s.view_settings.exposure=0;s.view_settings.gamma=1
 s.render.image_settings.file_format='PNG'
 s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
 s.cycles.use_denoising=False
 s.cycles.max_bounces=1;s.cycles.diffuse_bounces=0;s.cycles.glossy_bounces=1
 s.world=bpy.data.worlds.new('No ambient');s.world.color=(0,0,0)
 for o in s.objects:
  if o.type=='LIGHT' or o.name.startswith('Haze'):
   o.animation_data_clear();o.hide_render=True
 d=bpy.data.cameras.new('Marquee visibility')
 d.type='PANO';d.panorama_type='EQUIRECTANGULAR';d.clip_start=.033
 cam=bpy.data.objects.new('Marquee visibility',d)
 s.collection.objects.link(cam)
 s.camera=cam
 # A mask sees the luminous glass of each unit and its angular silhouette.
 # The lights themselves remain off, so this cannot brighten the house.
 for m in bpy.data.materials:
  if m.node_tree:m.node_tree.animation_data_clear()
  material_replacement(m,'mask',floor=m.name=='Oiled stage floor')
  t=m.node_tree
  em=next((n for n in t.nodes if n.type=='EMISSION'),None)
  if em is None:continue
  red=1. if m.name.startswith('Marquee · RGB ') else 0.
  green=1. if m.name=='Header PARs' else 0.
  blue={'Side ladder':1.,'Iris LED':.20,'InGaN LED':.15,'Rig white':.19}.get(m.name,0.)
  if em.inputs[0].is_linked:t.links.remove(em.inputs[0].links[0])
  em.inputs[0].default_value=(red,green,blue,1)
  if m.name=='Oiled stage floor':
   spec=next(n for n in t.nodes if n.bl_idname=='ShaderNodeBsdfAnisotropic')
   spec.inputs['Color'].default_value=(.38,.38,.38,1)
 if cpu:
  s.cycles.device='CPU'
  s.render.threads_mode='FIXED';s.render.threads=cpu
  s.cycles.denoising_use_gpu=False
 else:assert s.cycles.device=='GPU'
 s.cycles.use_adaptive_sampling=False
 s.render.image_settings.compression=58
 return cam
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run(file,directory,mode,width,samples,names,cpu):
 import bpy
 from seatrender import remove_tripods
 directory.mkdir(exist_ok=True,parents=True)
 file=file.resolve()
 pano=mode=='pano'
 cameras=seating.locations()
 names=names or (keys if pano else list(cameras))
 height=width//2 if pano else width*9//16
 src=Path(__file__)
 config=dict(scene=digest(file),scripts={q:digest(src.with_name(q+'.py')) for q in ('seating','seatrender','fixtures','lightmap','render','pano')},width=width,height=height,samples=samples,cpu=bool(cpu))
 key=directory/('fixtures_'+mode+'.json')
 if key.is_file():assert json.loads(key.read_text())==config,'Choose another output folder when changing settings'
 else:key.write_text(json.dumps(config,indent=2))
 bpy.ops.wm.open_mainfile(filepath=str(file))
 s=bpy.context.scene;cam=setup(s,width,samples,cpu)
 if not pano:remove_tripods(s)
 s.render.resolution_x=width;s.render.resolution_y=height
 t0=time.time()
 for i,k in enumerate(names,1):
  assert k in (keys if pano else cameras),k
  out=directory/(k+'_rig.png')
  if out.is_file():
   try:
    with Image.open(out) as img:
     img.load()
     if img.size==(width,height):continue
   except OSError:pass
  if pano:
   cam.location=places[k][0]
   cam.rotation_mode='XYZ'
   cam.rotation_euler=(math.pi/2,0.,0.)
  else:seating.camera(cam,cameras[k],wide=True)
  tmp=out.with_name('draft_'+out.name)
  s.render.filepath=str(tmp)
  print(f'[{i}/{len(names)}] {s.cycles.device} → {out}',file=sys.stderr,flush=True)
  t=time.time()
  bpy.ops.render.render(write_still=True)
  with Image.open(tmp) as img:
   img.load();rgb=img.getextrema()
   assert img.size==(width,height) and (rgb[0][1]>115 or k=='stage'),(k,rgb)
  tmp.replace(out)
  print(k,rgb,f'{time.time()-t:.2f}s, elapsed {time.time()-t0:.1f}s',flush=True)
def pack(src,names,dest=home/'tour'):
 todo=names or keys+list(seating.locations())
 n=errors=0
 for k in todo:
  base=dest/('panos' if k in keys else 'seating')
  base.mkdir(exist_ok=True,parents=True)
  name=k+'_rig'
  p=src/(name+'.png');q=base/(name+'.js')
  n+=1
  try:
   with Image.open(p) as im:
    assert im.width>=(4096 if k in keys else 2048)
    assert im.height==(im.width//2 if k in keys else im.width*9//16)
    assert im.mode=='RGB'
    im.load()
    rr,gg,bb=im.getextrema()
    assert rr[1]>115 or k=='stage'
   if not q.is_file() or q.stat().st_mtime<p.stat().st_mtime:
    data=base64.b64encode(p.read_bytes()).decode('ascii')
    temp=q.with_suffix('.tmp')
    temp.write_text(f'window.SDasset("{name}","data:image/png;base64,{data}");\n',encoding='ascii')
    temp.replace(q)
  except Exception as e:
   errors+=1;print(k,repr(e),file=sys.stderr)
  if n%12==0 or n==len(todo):print(f'[{n}/{len(todo)}] {errors} failed → {base}',file=sys.stderr,flush=True)
 if errors:raise RuntimeError(errors)
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('cache',type=Path)
 a.add_argument('mode',choices=['pano','seats','pack'])
 a.add_argument('views',nargs='*')
 a.add_argument('--blend',type=Path,default=home/'StarDream.blend')
 a.add_argument('--width',type=int)
 a.add_argument('--samples',type=int,default=8)
 a.add_argument('--cpu',type=int,default=0)
 c=a.parse_args()
 if c.mode=='pack':pack(c.cache,c.views)
 else:run(c.blend,c.cache.resolve(),c.mode,c.width or (8192 if c.mode=='pano' else 2880),c.samples,c.views,c.cpu)

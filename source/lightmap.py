"""Offline per-station light transport for interactive replacement movies.
Render in a separate process. These materials live in memory only.
Red/green/blue in the transfer pass isolate photons emitted on the left,
centre and right panels. Mask red = screen visibility, green = reflected
screen visibility, blue = stage floor visibility.
"""
from pano import *
from PIL import Image
import json

def material_replacement(m,mode,key=None,floor=False):
 m.use_nodes=True
 nt=m.node_tree
 def node(n):return nt.nodes.new('ShaderNode'+n)
 def link(a,b):nt.links.new(a,b)
 if key is not None or mode=='mask':
  nt.nodes.clear()
  em=node('Emission')
  em.inputs[0].default_value=(0,0,0,1)
  out=node('OutputMaterial')
  result=em.outputs[0]
  if mode=='mask':
   if key:
    ray=node('LightPath')
    mix=node('MixRGB')
    mix.inputs[1].default_value=(0,1,0,1)
    mix.inputs[2].default_value=(1,0,0,1)
    link(ray.outputs['Is Camera Ray'],mix.inputs[0])
    link(mix.outputs[0],em.inputs[0])
   elif floor:
    # A perfect first reflection determines which parts of the real panels
    # can be seen across the sprung floor. The blur is evaluated at playback.
    em.inputs[0].default_value=(0,0,1,1)
    spec=node('BsdfAnisotropic')
    spec.inputs['Roughness'].default_value=0
    spec.inputs['Color'].default_value=(1,1,1,1)
    add=node('AddShader')
    link(spec.outputs[0],add.inputs[0]);link(result,add.inputs[1])
    result=add.outputs[0]
   m.cycles.emission_sampling='NONE'
  else:
   col=[0.,0.,0.,1.]
   col['LCR'.index(key)]=1.
   em.inputs[0].default_value=col
   em.inputs[1].default_value=3.
   m.cycles.emission_sampling='FRONT'
  link(result,out.inputs[0])
  return
 # Convert the object's reflectance to luminance while preserving its
 # roughness, normal, clear coat and metallic maps. Channels stay independent.
 for n in list(nt.nodes):
  if n.type=='BSDF_PRINCIPLED':
   for label in ['Base Color','Sheen Tint','Coat Tint','Specular Tint']:
    a=n.inputs.get(label)
    if a is None or a.type!='RGBA':continue
    if a.is_linked:
     src=a.links[0].from_socket
     gray=node('RGBToBW')
     link(src,gray.inputs[0]);link(gray.outputs[0],a)
    else:
     r,g,b,_=a.default_value;y=r*.252+g*.618+b*.13
     a.default_value=(y,y,y,1)
   a=n.inputs['Emission Strength']
   if a.is_linked:nt.links.remove(a.links[0])
   a.default_value=0
  elif n.type=='EMISSION':
   a=n.inputs['Strength']
   if a.is_linked:nt.links.remove(a.links[0])
   a.default_value=0
  elif n.type in ('BSDF_TRANSLUCENT','BSDF_GLASS','BSDF_ANISOTROPIC','BSDF_DIFFUSE'):
   a=n.inputs.get('Color')
   if a is not None and not a.is_linked:
    y=sum(a.default_value[:3])/3;a.default_value=(y,y,y,1)
 m.cycles.emission_sampling='NONE'

def reset_scene(s,mode,w,ns):
 configure(s,ns);unlock_stills(s)
 if s.cycles.device!='GPU':raise RuntimeError('No Cycles GPU')
 layer_set('upper')
 s.frame_set(2161)
 s.render.use_compositing=False
 s.render.film_transparent=False
 s.render.dither_intensity=0
 s.view_settings.look='None'
 s.view_settings.view_transform='Raw'
 s.view_settings.exposure=0
 s.view_settings.gamma=1 if mode=='mask' else 2.2
 s.render.image_settings.file_format='PNG'
 s.render.image_settings.color_mode='RGB'
 s.render.image_settings.color_depth='8'
 s.render.image_settings.compression=27
 s.render.resolution_x=w;s.render.resolution_y=w//2
 s.cycles.preview_samples=ns
 s.cycles.samples=ns
 s.cycles.use_denoising=mode!='mask'
 s.cycles.adaptive_threshold=.028
 s.cycles.adaptive_min_samples=min(ns,16)
 s.cycles.max_bounces=1 if mode=='mask' else 4
 s.cycles.glossy_bounces=1 if mode=='mask' else 2
 s.cycles.diffuse_bounces=0 if mode=='mask' else 2
 s.cycles.sample_clamp_indirect=0
 s.world=bpy.data.worlds.new('Black vacuum')
 s.world.color=(0,0,0)
 for o in s.objects:
  if o.type=='LIGHT' or o.name.startswith('Haze'):
   o.animation_data_clear()
   o.hide_render=True
 zones={}
 for key in 'LCR':
  o=s.objects['Video | '+key]
  assert not o.hide_render
  zones[key]={'center':list(o['Centre']),'size':list(o['Size'])}
 for m in list(bpy.data.materials):
  name=m.name
  key=name[-1] if name.startswith('Video | ') and name[-1] in 'LCR' else None
  if m.node_tree:
   # Luminance animation would reintroduce a colour component on frame changes.
   m.node_tree.animation_data_clear()
  material_replacement(m,mode,key,name=='Oiled stage floor')
 d=bpy.data.cameras.new('Light transport');d.type='PANO'
 d.panorama_type='EQUIRECTANGULAR';d.clip_start=.033
 cam=bpy.data.objects.new('Bake camera',d);s.collection.objects.link(cam)
 cam.rotation_euler=(math.pi/2,0,0)
 s.camera=cam
 return cam,zones

def bake(blend,folder,mode,w,ns,views):
 assert mode in ['mask','flux']
 folder=Path(folder)
 folder.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.open_mainfile(filepath=str(Path(blend).resolve()))
 s=bpy.context.scene
 cam,zones=reset_scene(s,mode,w,ns)
 (folder/'panels.json').write_text(json.dumps(zones,indent=2))
 for index,key in enumerate(views):
  target=folder/(key+'_'+mode+'.png')
  if target.is_file():
   try:
    with Image.open(target) as photo:
     photo.load()
     if photo.size==(w,w//2):continue
   except OSError:pass
  start=time.time()
  print(f'{mode} {index+1}/{len(views)}  {target}',file=sys.stderr,flush=True)
  cam.location=bpy.data.objects[key].location
  name=target.with_name('tmp_'+target.name)
  s.render.filepath=str(name.resolve())
  bpy.ops.render.render(write_still=True)
  with Image.open(name) as im:
   im.load()
   assert im.size==(w,w//2)
   print('Channels',im.getextrema(),flush=True)
  name.replace(target)
  print(f'Baked {key} in {time.time()-start:.2f}s',file=sys.stderr,flush=True)
if __name__=='__main__':
 fn,dest,m,w,n,*views=sys.argv[1:]
 bake(fn,dest,m,int(w),int(n),views)


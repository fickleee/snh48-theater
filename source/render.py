"""Batch render stills, 360 panoramas, or camera sequences in a single Cycles session."""
import os,sys,time,math
from pathlib import Path
import bpy
from mathutils import Vector as V
base=Path(__file__).resolve().parents[1]
cache=Path(os.getenv('THEATER_CACHE',base/'cache'))
def configure(s,samples=8,device='OPTIX'):
 prefs=bpy.context.preferences.addons['cycles'].preferences
 try:
  prefs.compute_device_type=device;prefs.get_devices()
  for d in prefs.devices:d.use=(d.type==device)
  s.cycles.device='GPU' if any(d.use for d in prefs.devices) else 'CPU'
 except Exception as e:print('CPU fallback',e);s.cycles.device='CPU'
 s.cycles.samples=samples
 s.cycles.volume_step_rate=3
 s.cycles.volume_max_steps=96
 s.cycles.use_denoising=True
 s.cycles.denoiser='OPENIMAGEDENOISE'
 s.cycles.denoising_use_gpu=True
 s.cycles.use_adaptive_sampling=samples>=16
 s.cycles.adaptive_threshold=.049
 s.render.use_persistent_data=not bool(os.getenv('THEATER_FRESH'))
 s.render.compositor_device='CPU'
 s.render.resolution_percentage=100
 s.render.image_settings.color_mode='RGB'
 s.render.image_settings.file_format='JPEG'
 s.render.image_settings.quality=96
 s.render.engine='CYCLES'
def cinema(s,dev):
 # 2160p deliverable. Leave camera geometry, packed originals and UVs untouched.
 s.render.threads_mode='AUTO'
 s.render.image_settings.quality=100
 s.cycles.max_bounces=5
 s.cycles.diffuse_bounces=2
 s.cycles.glossy_bounces=3
 s.cycles.volume_bounces=0
 s.cycles.use_animated_seed=False
 s.cycles.use_adaptive_sampling=True
 s.cycles.adaptive_min_samples=2 if s.cycles.samples<=12 else 4
 s.cycles.adaptive_threshold=.105 if s.cycles.samples<=12 else .068
 s.render.use_simplify=True
 s.render.simplify_subdivision_render=6
 s.cycles.texture_limit_render='4096'
 if dev=='OPTIX' and (os.name=='nt' or Path('/usr/share/nvidia/nvoptix.bin').is_file()):
  s.cycles.denoiser='OPTIX'
def unlock_stills(s):
 # Camera markers override s.camera during render evaluation. Only clear the in-memory copy.
 for m in list(s.timeline_markers):s.timeline_markers.remove(m)
def aim(cam,loc,tgt,lens):
 cam.location=loc;cam.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=lens
def grade(s):
 # Highly saturated stage LEDs in the November camera cuts. All other shots
 # use the file's architectural AgX look, including the last exterior shot.
 f=s.frame_current
 from pano import upper
 cam=s.camera.name
 # Use the chapter title so additional corridor cuts don't cause a grade
 # change over the gallery. Earlier scenes retain their chapter numbering.
 chapter=cam.split('   ',1)[-1] if cam[:2].isdigit() and '   ' in cam else ''
 action=chapter in ('检票口','入场','红砖通道','寻找八排','九号椅','八排九座','肆时墟 · 序曲','十六杆 · 花','回望')
 stage=(action and chapter!='回望') or (f>=1033 and (cam in upper or cam.startswith(('r0','r1','Standing ','厅内','View from '))))
 s.view_settings.look='None'
 s.view_settings.view_transform='Khronos PBR Neutral' if stage else 'AgX'
 if not stage:s.view_settings.look='AgX - Medium High Contrast'
 s.view_settings.exposure=-.261 if stage else 0
 if cam=='upstairs':
  t=min(1,max(0,(f-1258)/96))
  s.view_settings.exposure=.38*t*t*(3.-2*t)
def output(s,path,w,h):
 if s.cycles.device!='GPU':raise RuntimeError('GPU rendering required. Check Cycles GPU settings.')
 grade(s)
 t=time.time()
 s.render.filepath=str(Path(path).resolve())
 s.render.resolution_x=w;s.render.resolution_y=h
 bpy.ops.render.render(write_still=True)
 print('Rendered',Path(path).name,'%.2fs'%(time.time()-t),flush=True)
if __name__=='__main__':
 fn,width,samples,*names=sys.argv[1:]
 bpy.ops.wm.open_mainfile(filepath=str(Path(fn).resolve()))
 scene=bpy.context.scene
 configure(scene,int(samples))
 unlock_stills(scene)
 for key in names:
  from pano import layer_set,location_layer,decode_view
  basekey,frame=decode_view(key)
  layer_set(location_layer(basekey))
  scene.frame_set(frame)
  cam=bpy.data.objects[basekey];scene.camera=cam
  output(scene,cache/(key+'.jpg'),int(width),round(int(width)*9/16))

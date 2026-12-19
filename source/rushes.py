"""Render contiguous takes or insert frames in native Cycles.
A run is tied to the digest of the packed project and the renderer.
One directory per take configuration. Frames are fully decoded before reuse.
"""
from pathlib import Path
from argparse import ArgumentParser
import json,os,sys,time,hashlib
from PIL import Image
from render import bpy,configure,output,unlock_stills
from sequence import span,layer_of,CUTS
from pano import layer_set

# The first opaque turn separates the street-facing set from the hall.
# Keep the same bounce limit on both sides of the stairwell.
WALL_SWITCH=763
def stage_for_walk(f):
 return 'walls' if f>=WALL_SWITCH else 'lower'
def checksum(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def parse(src):
 order=[]
 for a in src:
  if a.startswith('@'):
   i=int(a[1:])-1;start,end=span(i)
   order.extend(range(start,end+1))
  elif ':' in a:
   order.extend(range(*map(int,a.split(':'))))
  else:order.append(int(a))
 return list(dict.fromkeys(order))
def launch(a):
 order=parse(a.frame)
 path=Path(a.file).resolve();root=Path(a.dest).resolve()
 root.mkdir(exist_ok=True,parents=True)
 cfg=dict(project=checksum(path),resolution=a.width,samples=a.samples,shutter=a.shutter,
          sets=a.layer,codec=a.format,engine=bpy.app.version_string,device=a.device,
          camera=a.camera,weather=a.weather,denoiser=a.denoiser,
          renderer={s:checksum(Path(__file__).with_name(s+'.py')) for s in ('render','sequence','pano','rushes','matchcut','datum','stageplan','terminalplan')})
 info=root/'settings.json'
 if info.exists():
  if json.loads(info.read_text())!=cfg:raise ValueError('This directory contains a different scene or different settings')
 else:info.write_text(json.dumps(cfg,indent=2),encoding='utf-8')
 w=a.width;h=round(a.width*9/16)
 ext='jpg' if a.format=='JPEG' else 'png'
 def target(f):return root/f'{f:04d}.{ext}'
 def exists(f):
  try:
   with Image.open(target(f)) as im:
    if im.size!=(w,h):return False
    im.load()
    return True
  except (OSError,ValueError):return False
 def progress(line):print(line,file=sys.stderr,flush=True)
 todo=[f for f in order if not exists(f)]
 progress(f'[{len(order)-len(todo)}/{len(order)}] validated. Out: {root}')
 if not todo:return
 bpy.ops.wm.open_mainfile(filepath=str(path))
 s=bpy.context.scene;configure(s,a.samples,a.device)
 if a.camera:
  unlock_stills(s);s.camera=s.objects[a.camera]
  if a.camera=='upstairs':
   # Local fill added only for the seat macro. Do not fire it during the walk.
   for ob in s.objects:
    if ob.type=='LIGHT' and ob.name.startswith(('Seat spill','Seat insert ·')):ob.hide_render=True
   # The pickup of the paper is film-only and has its own visibility keys.
   for ob in s.objects:
    if ob.get('Print geometry'):
     ob.animation_data_clear();ob.hide_render=True
  if 'Take range' in s.camera:
   i,j=s.camera['Take range']
   if min(order)<i or max(order)>j:raise ValueError('Outside take range: %d to %d'%(i,j))
 if a.weather is not None:
  if not -1<=a.weather<=4:raise ValueError('Weather should be -1 or a level from 0 to 4')
  ctrl=next(o for o in s.objects if 'Override' in o and 'Clock' in o)
  ctrl['Override']=float(a.weather)
  ctrl.update_tag(refresh={'OBJECT'})
 if a.denoiser=='optix':s.cycles.denoiser='OPTIX'
 elif a.denoiser=='cpu':s.cycles.denoising_use_gpu=False
 if s.cycles.device!='GPU':raise RuntimeError('GPU required')
 s.render.image_settings.quality=99
 s.render.image_settings.file_format=a.format
 if a.format=='PNG':s.render.image_settings.color_depth='16';s.render.image_settings.compression=12
 s.render.use_motion_blur=a.shutter>0
 if a.shutter:s.render.motion_blur_shutter=a.shutter
 s.cycles.use_animated_seed=False
 s.cycles.adaptive_min_samples=max(4,min(11,a.samples//3))
 s.cycles.adaptive_threshold=.038
 if a.width>=3840 and a.samples<=12:
  from render import cinema
  cinema(s,a.device)
 t0=time.time()
 layer=''
 errs=[]
 for j,f in enumerate(todo):
  try:
   i=next(k for k in range(len(CUTS)) if span(k)[0]<=f<=span(k)[1])
   requested=a.layer or (stage_for_walk(f) if a.camera=='upstairs' else 'lower' if a.camera else layer_of(i))
   if layer!=requested:
    layer_set(requested);layer=requested
    if a.camera=='upstairs':s.cycles.diffuse_bounces=3
   s.frame_set(f)
   cam=s.objects[a.camera] if a.camera else next(t.camera for t in s.timeline_markers if t.frame==span(i)[0])
   assert s.camera==cam,(s.camera.name,cam.name)
   dst=target(f)
   progress(f'[{len(order)-len(todo)+j+1}/{len(order)}] {cam.name} → {dst}')
   tmp=dst.with_name('in-progress-'+dst.name)
   output(s,tmp,w,h);tmp.replace(dst)
   if not exists(f):raise IOError('image decode failed')
   dt=time.time()-t0
   progress(f'{dt:.1f}s total, {dt/(j+1):.2f}s per frame, {len(errs)} failures')
  except Exception as err:
   errs.append(f);progress(f'Failed frame {f}: {err!r}')
   if len(errs)>=2:raise
 if errs:raise RuntimeError(errs)
 progress(f'Finished {len(order)} frames → {root}')
if __name__=='__main__':
 p=ArgumentParser()
 p.add_argument('file',type=Path);p.add_argument('dest',type=Path)
 p.add_argument('frame',nargs='+',help='frame numbers, start:stop[:step], or @shot')
 p.add_argument('--width',type=int,default=3840);p.add_argument('--samples',type=int,default=24)
 p.add_argument('--shutter',type=float,default=0);p.add_argument('--layer',default='')
 p.add_argument('--format',choices=['PNG','JPEG'],default='JPEG')
 p.add_argument('--camera',default='',help='Alternate camera name. Defaults to the film edit.')
 p.add_argument('--weather',type=float,help='Use the native weather dial for a new take.')
 p.add_argument('--device',choices=['OPTIX','CUDA'],default='OPTIX')
 p.add_argument('--denoiser',choices=['oidn','optix','cpu'],default='oidn')
 launch(p.parse_args())


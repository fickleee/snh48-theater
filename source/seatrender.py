"""Render the matching theatre view and video-light layers from a ticket number.
Run in a separate blender Python process. Intermediate output stays in a cache.
"""
from pathlib import Path
import os,sys,time,json,hashlib,argparse,math
from PIL import Image
import seating
from pano import bpy,configure,unlock_stills,layer_set,grade
from lightmap import reset_scene
FRAMES={'video':2161,'hua':1865,'dim':1320,'garden':2064}
def validate(s,view):
 if view['zone']=='r':
  p=s.objects['Row %02d · Seat %02d'%(view['row'],view['number'])]
  assert p['Row']==view['row'] and p['Number']==view['number']
  assert all(abs(a-b-c)<.002 for a,b,c in zip(view['pos'],p.matrix_world.translation,[0,.037,1.21]))
from seating import remove_tripods
def check_config(folder,blend,kind,width,ns,cpu):
 keys=[Path(__file__),Path(seating.__file__),Path(__file__).with_name('lightmap.py'),Path(__file__).with_name('pano.py'),Path(__file__).with_name('render.py'),blend]
 def digest(p):
  with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
 opts=dict(files={p.name:digest(p) for p in keys},kind=kind,width=width,samples=ns,engine='CPU' if cpu else 'GPU')
 file=folder/(kind+'.json')
 if file.is_file():
  if json.loads(file.read_text())!=opts:raise ValueError('Changed seat settings or sources, use a different cache')
 else:file.write_text(json.dumps(opts,indent=2))
def run(blend,folder,kind,w,ns,keys,cpu=0):
 folder=Path(folder).resolve();folder.mkdir(parents=True,exist_ok=True)
 blend=Path(blend).resolve()
 check_config(folder,blend,kind,w,ns,cpu)
 h=w*9//16
 assert w%32==0
 seats=seating.locations()
 keys=keys or list(seats)
 ext='.png' if kind in ('mask','flux') else '.jpg'
 def filename(key):return folder/(key+'_'+kind+ext)
 pending=[]
 for i,k in enumerate(keys,1):
  if k not in seats:raise KeyError(k)
  out=filename(k)
  if out.is_file():
   try:
    with Image.open(out) as img:
     if img.size==(w,h):img.load();continue
   except OSError:pass
  pending.append((i,k))
 if not pending:print('Already verified',len(keys),kind);return
 bpy.ops.wm.open_mainfile(filepath=str(blend))
 s=bpy.context.scene
 if kind in ('mask','flux'):
  cam,zones=reset_scene(s,kind,w,ns)
 else:
  configure(s,ns)
  unlock_stills(s);layer_set('upper')
  d=bpy.data.cameras.new('Seated field')
  cam=bpy.data.objects.new('Seated field',d)
  s.collection.objects.link(cam);s.camera=cam
  s.frame_set(FRAMES[kind]);grade(s)
  s.render.image_settings.quality=96
  if kind=='video':s.render.use_compositing=False
 remove_tripods(s)
 if cpu:
  s.cycles.device='CPU'
  s.cycles.denoising_use_gpu=False
  s.render.threads_mode='FIXED';s.render.threads=cpu
 else:assert s.cycles.device=='GPU'
 s.render.resolution_x=w;s.render.resolution_y=h
 print(s.cycles.device,kind,w,h,'samples',ns,'remaining',len(pending),file=sys.stderr,flush=True)
 t0=time.time()
 for ix,(i,key) in enumerate(pending,1):
  view=seats[key]
  validate(s,view)
  seating.camera(cam,view,wide=True)
  out=filename(key);tmp=out.with_name('temp_'+out.name)
  print(f'[{i}/{len(keys)}] {key} → {out}',file=sys.stderr,flush=True)
  s.render.filepath=str(tmp)
  t=time.time()
  bpy.ops.render.render(write_still=True)
  with Image.open(tmp) as img:
   img.load()
   assert img.size==(w,h)
   if kind=='mask':
    red,green,blue=img.getextrema()
    assert red[1]>240,(key,red,green,blue)
  tmp.replace(out)
  print(f'{kind} {key} {time.time()-t:.2f}s ; avg {(time.time()-t0)/ix:.2f}s',file=sys.stderr,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('blend',type=Path)
 p.add_argument('cache',type=Path)
 p.add_argument('mode',choices=[*FRAMES,'mask','flux'])
 p.add_argument('width',type=int)
 p.add_argument('samples',type=int)
 p.add_argument('seats',nargs='*')
 p.add_argument('--cpu',type=int,default=0)
 opt=p.parse_args()
 run(opt.blend,opt.cache,opt.mode,opt.width,opt.samples,opt.seats,opt.cpu)

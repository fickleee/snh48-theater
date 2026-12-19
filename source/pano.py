"""Render the walk viewpoints at a common north angle, plus stills for the station strip."""
from render import *
def layer_set(name):
 s=bpy.context.scene
 for lc in s.view_layers[0].layer_collection.children:
  c=lc.collection
  if not c.name[:2].isdigit():continue
  i=int(c.name[:2])
  keep=True
  if i in {0,19}:keep=True
  elif name=='backstage':keep=i==20
  elif i==20:keep=False
  elif name=='upper':keep=i in {1,2,9,11,12,13,14,15,16,17,18}
  elif name=='walls':keep=i in {1,2,8,9,11,12,13,14,15,16,17,18}
  elif name=='lower':keep=i<=10
  elif name=='shop':keep=i in {1,2,3,4,5,7,8,9,10} 
  if c.hide_render==keep:c.hide_render=not keep
  if lc.exclude==keep:lc.exclude=not keep
 s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3 if name in {'lower','shop'} else 2
 s.cycles.glossy_bounces=2
backstage={'greenroom','mirror','vanity','chair','vanityBack'}
upper={'aisle','row01','row08','row06','side','house','rail','stage','booth','wide','upholstery','broadcast','desk22','desk05','desk28','return','pitcam','front','stalls','window','oblique','prompters'}
def location_layer(key):
 if key in backstage:return 'backstage'
 if key in upper:return 'upper'
 if key in ('gallery','grad','landing','louvre','mullion','entry','niiwall','stairs','firstbend','teamboard','mvp','stairwell','stairhead','cornerwall','recess','backdoor','glass','threshold'):return 'walls'
 if key in ('shop','discs','cafe','kiosk','pass','goodsdesk','thresholdcd','study159','study161','locker','lockers','lockercontrol','viewstage','cafeentry'):return 'shop'
 return 'lower'
def decode_view(key):
 for postfix,frame in [('_feed',672),('_policy',621),('_scan',638),('_quiet',2112),('_dim',1320),('_bow',1615),('_ice',1585),('_hua',1865),('_gate',1715),('_lily',1775),('_garden',2064),('_radio',2110),('_ready',1675),('_mono',1131),('_dark',1544),('_red',1593),('_video',2161)]:
  if key.endswith(postfix):return key.removesuffix(postfix),frame
 return key,1
def panoramas(fn,folder,w,samples,views):
 bpy.ops.wm.open_mainfile(filepath=str(Path(fn).resolve()))
 s=bpy.context.scene
 configure(s,samples);unlock_stills(s)
 folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
 d=bpy.data.cameras.new('Equirectangular');d.type='PANO';d.panorama_type='EQUIRECTANGULAR';d.clip_start=.033
 cam=bpy.data.objects.new('Panorama',d);s.collection.objects.link(cam)
 cam.rotation_euler=(math.pi/2,0,0)
 for num,key in enumerate(views,1):
  path=folder/(key+'.jpg')
  if path.exists() and path.stat().st_size>20000:
   from PIL import Image
   try:
    with Image.open(path) as img:
     if img.size==(w,w//2):
      img.load()
      continue
   except OSError:pass
  print(f'[{num}/{len(views)}] {key} → {path}',file=sys.stderr,flush=True)
  basekey,frame=decode_view(key)
  layer_set(location_layer(basekey))
  s.frame_set(frame)
  cam.location=bpy.data.objects[basekey].location
  s.camera=cam
  output(s,folder/('temp'+key+'.jpg'),w,w//2)
  (folder/('temp'+key+'.jpg')).replace(path)
if __name__=='__main__':
 fn,folder,w,ns,*views=sys.argv[1:]
 panoramas(fn,folder,int(w),int(ns),views)


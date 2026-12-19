"""Render an album at a common quality. Resume only when both the scene
and renderer match. Keys are camera names, optionally with a light cue.
"""
from pathlib import Path
import sys,json,hashlib,time,argparse,os
from PIL import Image
from pano import bpy,configure,unlock_stills,layer_set,location_layer,decode_view,output,aim
from validation.inspection import closeups
from rushes import checksum

views={
 "broadcast_dim": "Standby",
 "broadcast_dark": "Blackout",
 "broadcast_hua": "Moon",
 "broadcast_lily": "Lily",
 "broadcast_garden": "Wisteria",
 "front_hua": "Flower",
 "row08_hua": "Opening",
 "rail_hua": "Stage",
 "stalls_garden": "NII",
 "row01_dim": "FirstRow",
 "row08_dim": "Row08",
 "broadcast_bow": "Overture",
 "broadcast_gate": "Ring",
 "broadcast_radio": "Radio",
 "stage_dim": "DarkHouse",
 "stage": "FromStage",
 "wide": "Auditorium",
 "upholstery": "Seat",
 "house": "CurtainCall",
 "niiwall": "TeamNII",
 "grad": "Graduates",
 "entry": "Entry",
 "gallery": "Gallery",
 "cornerwall": "Corner",
 "recess": "Recess",
 "plaque": "Plaque",
 "foyer": "Lobby",
 "shop": "Shop",
 "cafe": "Cafe",
 "vanity": "Backstage",
 "vanityBack": "Lockers",
 "chair": "Chair",
 "west": "West",
 "corner": "Jiaxing",
 "stars": "Harbin",
 "door": "Entrance",
 "marquee": "Marquee",
 "balcony": "Balcony",
 "side_hua": "Rear",
 "front_garden": "Lattice",
 "menu": "TicketScreen",
 "reader": "TicketReader",
 "stub_feed": "TicketStub",
 "thermal_feed": "TicketPaper",
 "louvre": "Landing",
 "brickreturn": "Passage",
 "brickdetail": "Brick",
 "sleeves": "Archive",
 "album": "Disc",
 "turnright": "Reception",
 "greenroom": "Costumes",
 "cafechair": "CafeStage",
 "pass": "Approach",
 "goodsdesk": "GoodsDesk",
 "thresholdcd": "CafeThreshold",
 "study159": "CafeTurn",
 "study161": "CafeColumns",
 "portico": "Portico",
 "local": "SideGlass",
 "locker": "LockerHall",
 "lockers": "LockerBank",
 "lockerleaf": "SideDoor",
 "lockercontrol": "LockerControl",
 "viewstage": "CafeReverse",
 "cafeentry": "CafeEntry",
 "stairs": "StairFoot",
 "firstbend": "FirstTurn",
 "teamboard": "TeamBoard",
 "mvp": "MVP",
 "stairwell": "MiddleFlight",
 "landing": "GalleryDoor",
 "backdoor": "DoorReturn",
 "threshold": "Sill",
 "stairhead": "Stairhead",
 "mullion": "Windows",
 "discs": "Records",
 "oblique": "SideAisle",
 "window": "Console",
 "throughglass_quiet": "BoxOffice",
 "niibadge": "Crest",
 "board": "DoorPlate",
 "latch": "Latch",
 "seam": "Stitch",
 "crossStreet": "Across",
 "tablet": "Tablet",
 "roofAir": "Roof",
 "roofReturn": "WestRoof",
 "kiosk_policy": "Ticket"
}
views.update({'day':'Day','cloud':'Cloud','storm':'Rain','night':'Night'})
weather={'day':0,'cloud':1,'storm':2,'night':4}
def params(key):
 if key in weather:return 'lower',109,'corner',None
 if key in closeups:
  layer,f,p,q,lens=closeups[key]
  return layer,f,None,(p,q,lens)
 camera,frame=decode_view(key)
 if camera in ('roofAir','roofReturn','tablet','crossStreet'):frame=5 if camera=='roofAir' else 60
 if camera in ('corner','stars','door','marquee','balcony','latch','throughglass') and frame==1:frame=181
 return location_layer(camera),frame,camera,None
def main(a):
 project=a.blend.resolve();dest=a.dest.resolve()
 dest.mkdir(exist_ok=True,parents=True)
 keys=a.keys or sorted(views,key=lambda v:params(v)[0])
 for k in keys:assert k in views,k
 here=Path(__file__).parent
 cfg={'project':checksum(project),'width':a.width,'samples':a.samples,'device':a.device,'version':bpy.app.version_string,
  'code':[checksum(here/(f+'.py')) for f in ('render','pano','stills','validation/inspection','stageplan','datum','terminalplan')]}
 p=dest/'album.json'
 if p.exists():
  state=json.loads(p.read_text(encoding='utf8'))
  assert state['run']==cfg,'Choose a different workspace for altered settings'
 else:state={'run':cfg,'images':{}}
 def save():
  t=dest/'album.tmp.json'
  t.write_text(json.dumps(state,indent=1),encoding='utf8')
  t.replace(p)
 save()
 bpy.ops.wm.open_mainfile(filepath=str(project))
 s=bpy.context.scene
 configure(s,a.samples,a.device);unlock_stills(s)
 if s.cycles.device!='GPU':raise RuntimeError('GPU rendering required')
 s.cycles.adaptive_threshold=.021
 s.cycles.adaptive_min_samples=min(19,a.samples)
 s.cycles.use_animated_seed=False
 s.render.image_settings.quality=99
 s.render.use_motion_blur=False
 cam=bpy.data.objects.new('Proof',bpy.data.cameras.new('Proof'))
 s.collection.objects.link(cam)
 dial=next(o for o in s.objects if 'Override' in o and 'Clock' in o)
 layer=None;size=(a.width,a.width*9//16)
 for j,key in enumerate(keys,1):
  name=views[key]
  dst=dest/(name+'.jpg')
  print(f'[{j}/{len(keys)}] {key} → {dst}',file=sys.stderr,flush=True)
  if name in state['images'] and dst.exists() and checksum(dst)==state['images'][name]['sha256']:continue
  lev,f,camera,pose=params(key)
  if layer!=lev:layer_set(lev);layer=lev
  dial['Override']=float(weather.get(key,-1))
  dial.update_tag(refresh={'OBJECT'})
  # Only the 2025 reverse reference has the drape drawn back. The current
  # model and every other photograph match the Nov 7 and Nov 29 views.
  for part in s.objects:
   if part.name.startswith('10.20 · 玻璃门内侧竖帘'):
    part.data.shape_keys.key_blocks['合帘'].value=0 if key=='local' else 1
  s.frame_set(f)
  if pose:aim(cam,*pose)
  s.camera=s.objects[camera] if camera else cam
  bpy.context.view_layer.update()
  tick=time.monotonic()
  tmp=dst.with_suffix('.part.jpg')
  output(s,tmp,*size)
  with Image.open(tmp) as im:
   im.load()
   assert im.size==size and im.mode=='RGB'
   assert max(h-l for l,h in im.getextrema())>26,(name,im.getextrema())
  tmp.replace(dst)
  state['images'][name]={'key':key,'seconds':round(time.monotonic()-tick,3),'frame':f,'sha256':checksum(dst)}
  save()
 print('Completed',len(keys),'stills with 0 failures',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('blend',type=Path);parser.add_argument('dest',type=Path)
 parser.add_argument('keys',nargs='*')
 parser.add_argument('--width',type=int,default=5120)
 parser.add_argument('--samples',type=int,default=64)
 parser.add_argument('--device',choices=['OPTIX','CUDA'],default='OPTIX')
 main(parser.parse_args())


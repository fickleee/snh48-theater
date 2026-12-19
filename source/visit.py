"""Render a personal viewpoint from the packed scene without modifying it.
Examples:
  python source/visit.py StarDream.blend --view r0809 --cue hua --out Seat.jpg
  python source/visit.py StarDream.blend --view p016 --center show.mp4 --mode QUAD --start 10 --seconds 3 --out Cue.mp4
"""
from pathlib import Path
import argparse, json, hashlib, sys, time, os, math, subprocess
import imageio_ffmpeg
from PIL import Image
from pano import bpy,configure,unlock_stills,layer_set,location_layer,decode_view,output,upper
import seating
import player
import rectify
import livelights
def digest(path):
 with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def offset_track(scene,key,seconds,start):
 if not seconds:return
 node=scene.objects['Video | '+key].active_material.node_tree.nodes['Movie']
 info=player.source(node.image.filepath)
 skip=round((seconds+start)*info[1])%info[2]
 ui=node.image_user
 if abs(info[1]-24)<.00001:ui.frame_offset=skip
 else:
  ui.driver_remove('frame_offset')
  driver=ui.driver_add('frame_offset').driver
  driver.type='SCRIPTED'
  driver.expression=f'floor((frame-{player.BEGIN})*{info[1]/24:.12f}+0.00001)+{skip}-(frame-{player.BEGIN})'
def encoder(folder,count,source,start,destination):
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 tmp=folder/'film.tmp.mp4'
 args=[ff,'-nostdin','-hide_banner','-loglevel','error','-y','-framerate','24','-start_number','0',
       '-i',str(folder/'%06d.jpg'),'-ss',str(start),'-i',str(source),'-map','0:v:0','-map','1:a:0?',
       '-t',f'{count/24:.9f}','-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p',
       '-c:v','libx264','-crf','15','-preset','fast','-threads','6','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
       '-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1',
       '-c:a','aac','-ar','48000','-b:a','224k','-movflags','+faststart',str(tmp)]
 subprocess.run(args,check=True)
 actual=imageio_ffmpeg.count_frames_and_secs(str(tmp))[0]
 assert actual==count,(count,actual)
 tmp.replace(destination)
def main(a):
 seats=seating.locations()
 seat=seats.get(a.view)
 loc='row08' if seat else a.view
 video=a.center is not None
 out=a.out.resolve()
 clip=a.seconds>0
 if (a.width<256 or a.width%32 or a.samples<1 or a.seconds<0 or a.start<0 or a.gain<0):
  raise ValueError('Use a positive width divisible by 32, e.g. 1920, 2560 or 3840, and valid render settings')
 if not video and (clip or a.left or a.right or a.corners):raise ValueError('Select the centre video')
 if video and loc not in upper:raise ValueError('Choose a theatre camera or a seat')
 if not video and loc not in upper and a.cue!='on':raise ValueError('Outside the theatre use --cue on')
 if video and a.mode=='QUAD' and (a.left or a.right or a.delay_left or a.delay_right):
  raise ValueError('QUAD uses only the centre video, without separate offsets')
 if a.corners and a.mode!='QUAD':raise ValueError('Corner data requires --mode QUAD')
 if a.rig=='METER' and a.mode!='QUAD':raise ValueError('Measure from the full frontal recording in QUAD mode')
 if not video and (a.rig!='AUTO' or a.scenery!='EMPTY'):raise ValueError('Use the built-in cue selection without a video')
 rig=('METER' if a.mode=='QUAD' else 'SCREEN') if a.rig=='AUTO' else a.rig
 playback=None;q=None
 if out.suffix.lower()!=('.mp4' if clip else '.jpg'):raise ValueError('Use .mp4 for a video and .jpg for a still')
 if out in [f.resolve() for f in [a.center,a.left,a.right] if f]:raise ValueError('Choose an output path separate from the inputs')
 out.parent.mkdir(parents=True,exist_ok=True)
 bpy.ops.wm.open_mainfile(filepath=str(a.blend.resolve()))
 s=bpy.context.scene
 if loc not in s.objects or s.objects[loc].type!='CAMERA':raise KeyError(a.view)
 configure(s,a.samples,a.device);unlock_stills(s)
 layer_set(location_layer(loc))
 if s.cycles.device!='GPU':raise RuntimeError('No Cycles '+a.device+' GPU found.')
 print('Device',s.cycles.device,a.device,'Blender',bpy.app.version,'camera',a.view,flush=True)
 if video:
  args=[str(f.resolve()) if f else '' for f in (a.center,a.left,a.right)]
  player.apply(*args,mode=a.mode,gain=a.gain,view=loc,start=a.start)
  if a.mode=='QUAD':
   q=json.loads(a.corners.read_text(encoding='utf8'))['channels'] if a.corners else rectify.normalized()
   rectify.install(s,q)
  offset_track(s,'L',a.delay_left,a.start);offset_track(s,'R',a.delay_right,a.start)
  if a.scenery!='EMPTY':livelights.scenery(s,flank=a.scenery=='HUA_OPEN',recording=a.mode=='QUAD')
  if rig!='SCREEN':
   playback=livelights.Playback(s,rig,q,a.gain,a.start,(a.delay_left,0,a.delay_right))
  print('Stage',a.scenery,'lighting',rig,flush=True)
  unlock_stills(s)
  frame=player.BEGIN
 else:
  frame=1 if a.cue=='on' else decode_view(loc+'_'+a.cue)[1]
 cam=s.objects[loc]
 if seat:
  data=bpy.data.cameras.new('Seat lens')
  cam=bpy.data.objects.new('View from '+a.view,data)
  s.collection.objects.link(cam)
  seating.camera(cam,seat)
  seating.remove_tripods(s)
 if a.lens is not None:
  if not 10<=a.lens<=100:raise ValueError('Use a focal length between 10 and 100 mm')
  cam.data.lens=a.lens
 count=min(s.frame_end-frame+1,max(1,round(24*a.seconds))) if clip else 1
 if count<1:raise ValueError('Check video duration')
 if clip:
  files=[a.blend,a.center,a.left,a.right,a.corners,Path(__file__),Path(player.__file__),Path(rectify.__file__),Path(seating.__file__),Path(livelights.__file__),Path(__file__).with_name('pano.py'),Path(__file__).with_name('render.py')]
  files.extend(Path(__file__).with_name(n+'.py') for n in ('stageplan','rigplan','datum'))
  if rig=='METER':files.append(Path(livelights.__file__).with_name('probes.json'))
  info={k:str(v) for k,v in vars(a).items() if k!='out'}
  info.update(checks=[digest(f) for f in files if f],count=count)
  token=hashlib.sha256(json.dumps(info,sort_keys=True).encode()).hexdigest()[:16]
  folder=out.parent/('.frames-'+out.stem+'-'+token)
  folder.mkdir(parents=True,exist_ok=True)
 height=a.width*9//16
 for i in range(count):
  target=folder/(f'{i:06d}.jpg') if clip else out
  if clip and target.is_file():
   try:
    with Image.open(target) as img:
     img.load()
     if img.size==(a.width,height):continue
   except OSError:pass
  print(f'[{i+1}/{count}] {a.view} → {target}',file=sys.stderr,flush=True)
  s.frame_set(frame+i);s.camera=cam
  if playback is not None:playback.frame(i)
  tmp=target.with_name('.'+target.stem+'.render.jpg')
  output(s,tmp,a.width,height)
  with Image.open(tmp) as im:
   im.load()
   if im.size!=(a.width,height):raise ValueError(im.size)
  tmp.replace(target)
 if playback is not None:playback.close()
 if clip:encoder(folder,count,a.center,a.start,out)
 print('Verified',out,'frames',count,'size',a.width,height,flush=True)
def arguments():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('blend',type=Path)
 p.add_argument('--view',default='r0809')
 p.add_argument('--cue',choices=['on','dim','ice','bow','ready','gate','lily','hua','garden','radio','dark'],default='hua')
 p.add_argument('--center',type=Path)
 p.add_argument('--left',type=Path);p.add_argument('--right',type=Path)
 p.add_argument('--mode',choices=['FIT','FILL','STRETCH','STRIP','QUAD'],default='FIT')
 p.add_argument('--corners',type=Path)
 p.add_argument('--rig',choices=['AUTO','SCREEN','COLOUR','METER'],default='AUTO',help='AUTO measures QUAD and uses screen emission for other layouts')
 p.add_argument('--scenery',choices=['EMPTY','HUA_OPEN','HUA'],default='EMPTY')
 p.add_argument('--gain',type=float,default=2.7)
 p.add_argument('--start',type=float,default=0)
 p.add_argument('--seconds',type=float,default=0)
 p.add_argument('--delay-left',type=float,default=0)
 p.add_argument('--delay-right',type=float,default=0)
 p.add_argument('--lens',type=float)
 p.add_argument('--device',choices=['OPTIX','CUDA'],default='OPTIX')
 p.add_argument('--samples',type=int,default=48)
 p.add_argument('--width',type=int,default=3840)
 p.add_argument('--out',type=Path,default=Path('Seat.jpg'))
 return p.parse_args()
if __name__=='__main__':main(arguments())

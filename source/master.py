"""Assemble the film from individually rendered Cycles takes.

Use a single work directory for the encoded shots. A shot can come from
a different packed project (a tighter set, or a retake). Each shot keeps
its source settings and exact frame checksums. Only the final stream
format must match. Frames 19–84 can instead use the real viewport insert.

python source/master.py CUTS 6 7 --takes 6=TICKET 7=CHAIR
python source/master.py CUTS 1 --takes 1=STREET --insert OPENING
python source/master.py CUTS --sound Score.wav --out Jiaxing267.mp4
"""
from pathlib import Path
import json,sys,argparse,subprocess,os,hashlib,wave
from PIL import Image
from encode import command,frames,sha,finish
from sequence import span,CUTS,FPS

def log(*args):print(*args,file=sys.stderr,flush=True)
def options():
 return ['-c:v','libx264','-crf','14','-preset','medium','-threads','5','-tag:v','avc1',
         '-g','48','-keyint_min','24','-sc_threshold','0','-pix_fmt','yuv420p',
         '-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-color_range','tv',
         '-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv',
         '-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1',
         '-video_track_timescale',24000,'-movflags','+faststart']
def scale(codec):
 matrix=':in_color_matrix=bt601' if codec=='jpg' else ''
 return 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709'+matrix+':flags=lanczos+accurate_rnd,format=yuv420p,setsar=1'
def resolve(first,last,src,codec,insert):
 if insert and first==1:
  meta=json.loads((insert/'insert.json').read_text(encoding='utf8'))
  if set(meta)!={f'{f:04d}' for f in range(19,85)}:raise ValueError('Incomplete viewport insert')
  for f in range(19,85):
   inputs=meta[f'{f:04d}']['inputs']
   if f<32 or f>62:
    if len(inputs)!=2 or sha(src/f'{f:04d}.jpg')!=inputs[-1]:raise ValueError(f'Stale opening plate {f}')
  return [(1,18,src,codec),(19,84,insert,'png'),(85,last,src,codec)]
 return [(first,last,src,codec)]
def inspect(parts,width):
 checks={};last_key=None;dupes=[]
 for first,last,folder,codec in parts:
  for f in range(first,last+1):
   path=folder/f'{f:04d}.{codec}'
   with Image.open(path) as pic:
    if pic.size!=(width,round(width*9/16)) or pic.mode!='RGB':raise ValueError(f'{path}: {pic.size} {pic.mode}')
    pic.load()
   key=sha(path)
   if key==last_key:dupes.append(f)
   checks[str(f)]=key
   last_key=key
  log(f'Checked {first}–{last} · {last-first+1} {codec} → {folder}')
 if dupes:log('Exact repetitions, check for intended blackout:',dupes)
 return checks
def join_graph(parts,shot):
 inputs=['-xerror','-filter_complex_threads','2']
 nodes=[];streams=''
 for i,(first,last,folder,codec) in enumerate(parts):
  n=last-first+1
  inputs.extend(['-threads','2','-framerate',FPS,'-start_number',first,'-t',f'{n/FPS:.9f}','-i',folder/('%04d.'+codec)])
  nodes.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,'+scale(codec)+f'[v{i}]')
  streams+=f'[v{i}]'
 stage=(f'concat=n={len(parts)}:v=1:a=0' if len(parts)>1 else 'null')+',settb=expr=1/24,setpts=N'
 if shot==1:stage+=',fade=t=in:start_frame=0:nb_frames=12'
 if shot==len(CUTS):stage+=',fade=t=out:start_frame=84:nb_frames=34'
 nodes.append(streams+stage+'[out]')
 return [*inputs,'-filter_complex',';'.join(nodes),'-map','[out]','-an','-fps_mode','cfr','-r',FPS]

def conform(root,i,src,insert=None,dry=False):
 if not 1<=i<=len(CUTS):raise ValueError('No such shot')
 root.mkdir(exist_ok=True,parents=True)
 first,last=span(i-1);count=last-first+1
 src=src.resolve()
 profile={'fps':FPS,'width':3840,'height':2160,'codec':options(),'build':sha(Path(__file__))}
 cfg=json.loads((src/'settings.json').read_text(encoding='utf8'))
 if cfg.get('resolution',cfg.get('width'))!=profile['width']:raise ValueError('Expected original UHD frames')
 if cfg.get('camera') or cfg.get('weather') is not None:raise ValueError('Unexpected camera or weather override')
 codec='png' if cfg.get('codec')=='PNG' else 'jpg'
 parts=resolve(first,last,src,codec,insert)
 provenance={'source':cfg,'frames':inspect(parts,profile['width'])}
 if dry:return
 dest=root/f'cut{i:02d}.mp4';info=dest.with_suffix('.json')
 if dest.is_file() and info.is_file():
  old=json.loads(info.read_text(encoding='utf8'))
  if old.get('settings')==profile and old.get('inputs')==provenance and sha(dest)==old.get('sha256'):
   frames(dest,count);log('Verified',dest);return
 temp=dest.with_suffix('.tmp.mp4')
 command([*join_graph(parts,i),'-frames:v',count,*options(),temp])
 frames(temp,count)
 temp.replace(dest)
 data=dict(settings=profile,inputs=provenance,id=i,sha256=sha(dest),bytes=dest.stat().st_size,first=first,last=last,frames=count,cut=CUTS[i-1][1])
 tmp=info.with_suffix('.tmp.json')
 tmp.write_text(json.dumps(data,indent=1,ensure_ascii=True),encoding='utf8')
 tmp.replace(info)
 log(f'{i:02d} · {count} frames → {dest}')
def run(a):
 take={int(k):Path(v) for k,v in (spec.split('=',1) for spec in a.takes)}
 if not a.shots and not a.out:raise ValueError('Specify shots to encode or a destination')
 for j,i in enumerate(a.shots):
  log(f'[{j+1}/{len(a.shots)}] {CUTS[i-1][1]}')
  conform(a.root,i,take.get(i,a.source or a.root),a.insert,a.check)
 if a.out:
  if not a.sound or a.check:raise ValueError('Specify a WAV for the final film')
  with wave.open(str(a.sound)) as wav:
   if (wav.getframerate(),wav.getnchannels(),wav.getnframes())!=(48000,2,4320000):raise ValueError('Expected 90 seconds at 48 kHz, stereo')
  for i in range(1,len(CUTS)+1):
   meta=json.loads((a.root/f'cut{i:02d}.json').read_text(encoding='utf8'))
   if meta['settings'].get('build')!=sha(Path(__file__)) or (meta['first'],meta['last'])!=span(i-1):raise ValueError(f'Reencode shot {i}')
  finish(a.root,a.sound,a.out)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('root',type=Path)
 p.add_argument('shots',nargs='*',type=int)
 p.add_argument('--source',type=Path)
 p.add_argument('--takes',nargs='+',default=[])
 p.add_argument('--insert',type=Path)
 p.add_argument('--check',action='store_true')
 p.add_argument('--sound',type=Path)
 p.add_argument('--out',type=Path)
 run(p.parse_args())


"""Stitch the rendered camera shots without a second video transcode.
Inputs are Cycles' 24 fps 3840 × 2160 JPEG sequence and a 48 kHz stereo mix.
"""
import hashlib, os, subprocess, sys, json, re, time
from pathlib import Path
from sequence import span,CUTS,FPS
from PIL import Image
import imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
def sha(p):
 with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def command(args):
 subprocess.run([ff,'-nostdin','-y','-hide_banner','-v','error',*map(str,args)],check=True)
def frames(path,expected):
 n,d=imageio_ffmpeg.count_frames_and_secs(str(path))
 if n!=expected or abs(d-expected/FPS)>.1:raise ValueError((str(path),n,d,expected))
def encode(directory,i):
 root=Path(directory)
 fps=FPS
 first,last=span(i-1);count=last+1-first
 target=root/f'cut{i:02d}.mp4'
 info=root/f'cut{i:02d}.json'
 config=json.loads((root/'settings.json').read_text())
 if target.is_file() and info.is_file():
  old=json.loads(info.read_text())
  if old.get('sha256')==sha(target) and old['settings']==config:
   frames(target,count)
   print('Verified',target,flush=True);return
 for k in range(first,last+1):
  p=root/f'{k:04d}.jpg'
  with Image.open(p) as im:
   if im.size!=(config['width'],round(config['width']*9/16)):raise ValueError((str(p),im.size))
   im.verify()
 temp=target.with_suffix('.tmp.mp4')
 filters=['scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd','format=yuv420p']
 if i==1:filters+=['fade=t=in:st=0:d=0.82']
 if i==len(CUTS):filters+=['fade=t=out:st=3.55:d=1.4']
 command(['-framerate',fps,'-start_number',first,'-i',root/'%04d.jpg','-frames:v',count,'-an','-vf',','.join(filters),
          '-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
          '-threads','6','-g',48,'-keyint_min',24,'-sc_threshold',0,'-movflags','+faststart',temp])
 frames(temp,count)
 temp.replace(target)
 meta=dict(settings=config,id=i,sha256=sha(target),bytes=target.stat().st_size,first=first,last=last,frames=count,cut=CUTS[i-1][1])
 info.write_text(json.dumps(meta,ensure_ascii=True,indent=2))
 print('Encoded',target,count,'frames',target.stat().st_size,'bytes',flush=True)
def finish(directory,music,dest):
 root=Path(directory).resolve()
 target=Path(dest).resolve()
 parts=[];first=None
 for i in range(1,len(CUTS)+1):
  clip=root/f'cut{i:02d}.mp4'
  meta=json.loads(clip.with_suffix('.json').read_text())
  if first==None:first=meta['settings']
  if first!=meta['settings'] or sha(clip)!=meta['sha256'] or meta['id']!=i:raise ValueError(str(clip))
  frames(clip,meta['frames'])
  parts.append("file '"+clip.name+"'")
 (root/'concat.txt').write_text("\n".join(parts)+"\n",encoding='utf8')
 data=[';FFMETADATA1','title=星梦剧院 · 嘉兴路 267 号','comment=SNH48 星梦剧院，2026 年 11 月影像考据与三维复原。配乐《沿街的星》。钢琴采样 Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0, https://creativecommons.org/licenses/by/3.0/), mapped by kinwie, https://github.com/sfzinstruments/SalamanderGrandPiano . VSCO 2 CE by Versilian Studios (CC0)。']
 for i,cut in enumerate(CUTS):
  start,end=span(i)
  data+=['[CHAPTER]','TIMEBASE=1/24','START='+str(start-1),'END='+str(end),'title='+cut[1]]
 (root/'film.meta').write_text("\n".join(data)+"\n",encoding='utf8')
 tmp=target.with_suffix('.tmp.mp4')
 command(['-f','concat','-safe','0','-i',root/'concat.txt','-i',Path(music).resolve(),'-f','ffmetadata','-i',root/'film.meta',
          '-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',tmp])
 frames(tmp,2160)
 command(['-xerror','-i',tmp,'-map','0:v:0','-map','0:a:0','-f','null','-'])
 tmp.replace(target)
 print('Verified',target,2160,'frames',flush=True)
if __name__=='__main__':
 if sys.argv[1]=='join':finish(*sys.argv[2:5])
 else:
  for i in sys.argv[2:]:encode(Path(sys.argv[1]),int(i))

"""Matched-frame light continuity check for the uninterrupted visit.
Use independent full Cycles renders, no fading between the two sets.
"""
from pathlib import Path
import sys,os,json
import numpy as np
from PIL import Image
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rushes import bpy,configure,unlock_stills,output,layer_set,WALL_SWITCH

def compare(src,out,w=1152,spp=18):
 out=Path(out);out.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.open_mainfile(filepath=str(Path(src).resolve()))
 scene=bpy.context.scene;configure(scene,spp);unlock_stills(scene)
 scene.camera=scene.objects['upstairs']
 for ob in scene.objects:
  if ob.type=='LIGHT' and ob.name.split('.')[0]=='Seat spill':ob.hide_render=True
 frames=sorted(set((726,763,808,1100,WALL_SWITCH)))
 pairs={}
 for g in ('lower','walls'):
  layer_set(g);scene.cycles.diffuse_bounces=3
  for f in frames:
   scene.frame_set(f)
   img=out/f'{g}{f}.jpg'
   output(scene,img,w,w*9//16)
   with Image.open(img) as im:
    small=im.convert('L').resize((128,72),Image.Resampling.BOX)
    pairs[g,f]=np.asarray(small,dtype=np.float32)
 score={}
 for f in frames:
  a=abs(pairs['lower',f]-pairs['walls',f])
  score[f]={'mean':round(float(a.mean()),3),'p99':float(np.percentile(a,99)),
            'block_max':round(float(a.reshape(9,8,16,8).mean((1,3)).max()),2)}
  print('matched',f,score[f],flush=True)
 (out/'check.json').write_text(json.dumps(score,indent=1))
 d=score[WALL_SWITCH]
 assert d['mean']<2.7 and d['p99']<=10 and d['block_max']<6.5,'Review visibility change'
if __name__=='__main__':compare(*sys.argv[1:])

"""Exercise actual video textures and local lighting in a disposable full scene.
Render the same camera with mixed-rate clips before and after the change.
A diffuse patch in front of each screen should change along with it.
Optional --recording is the Nov 5 full-stage camera and is never bundled.
"""
import argparse,sys,json
from pathlib import Path
import numpy as np
from PIL import Image
from projection import make,src
import player,rectify,livelights as ll
from pano import bpy,configure,unlock_stills,layer_set,output

def run(a):
 cache=a.cache.resolve();cache.mkdir(parents=True,exist_ok=True)
 make(cache)
 bpy.ops.wm.open_mainfile(filepath=str(a.blend.resolve()))
 s=bpy.context.scene;configure(s,a.samples)
 if s.cycles.device!='GPU':raise RuntimeError('Only GPU rendering is allowed')
 layer_set('upper');s.render.image_settings.quality=99
 def still(name,frame,camera='front'):
  unlock_stills(s);s.frame_set(frame);s.camera=s.objects[camera]
  file=cache/(name+'.jpg')
  output(s,file,a.width,round(a.width*9/16))
  with Image.open(file) as im:
   return np.asarray(im.resize((1392,783),Image.Resampling.BOX),np.float32)
 def inspect(im,channels):
  stats=[]
  for x,k in zip([155,696,1220],channels):
   for box in [(x-72,365,x+72,458),(x-74,548,x+74,590)]:
    l,t,r,b=box;rgb=im[t:b,l:r].mean((0,1))
    assert np.argmax(rgb)==k and rgb[k]-np.delete(rgb,k).max()>32,(box,k,rgb)
    stats.append(rgb.round(2).tolist())
  return stats
 paths=[str(cache/('p'+k+'.mp4')) for k in 'CLR']
 player.apply(*paths,mode='STRETCH',view='front',gain=3.28)
 report={}
 for f,hues in [(2163,[0,1,2]),(2188,[2,0,1])]:
  im=still('player'+str(f),f)
  report[f]=inspect(im,hues)
  print('Colours L,C,R at the deck',f,np.round(np.array(report[f])[1::2,:]).astype(int).tolist(),flush=True)
 if a.media:
  paths=[str(a.media.resolve()/(n+'.mp4')) for n in ['Center','Left','Right']]
  player.apply(*paths,mode='STRETCH',view='front')
  light=ll.Playback(s,'COLOUR',None,2.7,0,(0,0,0))
  try:
   for t in (21,157,308):
    s.frame_set(2161+t)
    ctrl,power=light.frame(t)
    assert np.isfinite(ctrl).all() and power.max()>0 and power.min()>=0
    im=still('demo'+str(t),2161+t)
    print('Colour follow',t,power.max().round(4),flush=True)
  finally:
   light.close()
 if a.recording:
  if a.media:
   # Fresh render, with no lights left over from the previous inputs.
   bpy.ops.wm.open_mainfile(filepath=str(a.blend.resolve()))
   s=bpy.context.scene;configure(s,a.samples)
   layer_set('upper');s.render.image_settings.quality=99
  t0=270.5
  player.apply(str(a.recording.resolve()),mode='QUAD',view='broadcast',start=t0)
  channels=rectify.normalized();rectify.install(s,channels)
  ll.scenery(s,flank=True,recording=True)
  light=ll.Playback(s,'METER',channels,2.7,t0,(0,0,0))
  assert light.meter.mask_wings
  try:
   for t in (0,42,247):
    s.frame_set(2161+t)
    ctrl,power=light.frame(t)
    assert np.isfinite(ctrl).all() and power.max()>0 and power.min()>=0
    im=still('meter'+str(t),2161+t,'broadcast')
    print('Meter',t,power.max().round(4),im[523:571,204:326].mean((0,1)).round(1).tolist(),flush=True)
    if t==0:still('meter_side',2161+t,'rail')
  finally:
   light.close()
 (cache/'response.json').write_text(json.dumps(report,indent=1))
 print('PASS • Three independent movies at their native rates; the corresponding floor patches changed in Cycles.',flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('blend',type=Path)
 p.add_argument('cache',type=Path)
 p.add_argument('--media',type=Path)
 p.add_argument('--recording',type=Path)
 p.add_argument('--samples',type=int,default=24)
 p.add_argument('--width',type=int,default=1856)
 run(p.parse_args())


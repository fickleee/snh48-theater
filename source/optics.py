"""Additional cameras. The source videos aren't part of the Blender file."""
from core import *
import json
from matchcut import mix,smooth
def cam(n):
 d=D.cameras.new(n);d.clip_start=.006;d.clip_end=500
 c=obj(n,d);c.rotation_mode='QUATERNION';d.display_size=.087
 return c
def sync(name,f0,k):
 c=cam(name);d=c.data
 c['Camera basis']=k['source'];c['Screen distortion k']=k['k']
 c['Take range']=[f0,f0+len(k['samples'])-1]
 c['Source at / seconds']=float(k.get('starts',k.get('time',[0])[0]))
 c['Lens model']='Perspective fit after radial undistortion'
 d.lens=k['focal']
 for f,(p,q) in enumerate(k['samples'],f0):
  c.location=p;c.rotation_quaternion=q
  for attr in ('location','rotation_quaternion'):c.keyframe_insert(data_path=attr,frame=f)
 return c
from sequence import reflection
def setup():
 coll('00.1  ·  实拍机位与雨景  /  Alternate cameras')
 folder=root/'source'/'validation'
 a,b=json.loads((folder/'streettrack.json').read_text(encoding='utf-8'))
 sync('walkUp',1,a);sync('crossing',1,b)
 sync('followDoor',2070,json.loads((folder/'doortrack.json').read_text(encoding='utf-8')))
 tilt(cam('rainLift'))
 import traverse
 traverse.install(cam)
def tilt(c):
 d=c.data;c.rotation_mode='QUATERNION'
 d.dof.use_dof=True;d.dof.aperture_fstop=4.5
 d.dof.aperture_blades=9;c['Take range']=[313,432]
 for f in range(313,433):
  p,ray,mm,focus=reflection((f-313)/119)
  c.location=p;c.rotation_quaternion=V(ray).to_track_quat('-Z','Y')
  d.lens=mm;d.dof.focus_distance=focus
  d.dof.aperture_fstop=mix(10.8,4.5,smooth(0,.84,(f-313)/119))
  for o,k in ((c,'location'),(c,'rotation_quaternion'),(d,'lens'),(d.dof,'focus_distance'),(d.dof,'aperture_fstop')):
   o.keyframe_insert(data_path=k,frame=f)
 scene.frame_set(1)


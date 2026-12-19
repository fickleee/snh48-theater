"""Project surveyed landmarks into four other shots from the same walk.
Poses are from the full SfM solution. Structural image points in the four
extra views were hand marked after choosing the model's dimensions. They
are not new footage. Bulb centres use a longer section of the same video,
so the optional S/8 centres are *excluded* from structural test scores.
"""
import json,sys,argparse
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
data=json.loads(Path(__file__).with_name('elevation.json').read_text(encoding='utf8'))
def pose(j):
 q=data['poses'][str(j)]
 return np.array(q['center']),np.array(q['rotation'])
def projection(j,P):
 eye,R=pose(j)
 pt=(np.asarray(P)-eye)@R.T
 assert np.all(pt[...,2]>0)
 a=pt[...,:2]/pt[...,2:]
 return a*data['focal_px']*(1+data['k']*(a*a).sum(axis=-1,keepdims=True))+data['center_px']
def check():
 checks={}
 for version in ['draft','model']:
  errors=[]
  for j in data['check_ms']:
   pts={k:v for k,v in data['labels'][str(j)].items() if k not in {'8','S'}}
   old=projection(j,[data[version][k] for k in pts])
   residual=np.linalg.norm(old-np.asarray(list(pts.values())),axis=-1)
   errors.extend(residual)
   print(j,version,len(pts),'mean',round(np.mean(residual),2),'max',round(max(residual),2))
  checks[version]=dict(samples=len(errors),mean_px=round(float(np.mean(errors)),2),median_px=round(float(np.median(errors)),2),max_px=round(float(max(errors)),2))
 print(json.dumps(checks,indent=1))
 return checks
def view(j,c):
 from mathutils import Matrix,Vector
 P,R=pose(j)
 c.data.lens=36*data['focal_px']/data['image'][0];c.data.sensor_width=36
 c.matrix_world=Matrix.Translation(Vector(P))@(Matrix((R.T@np.diag([1,-1,-1])).tolist()).to_4x4())
def render(project,out,times,width=1704,level=1.12):
 # Camera match with unwarped rectilinear glass. Radial distortion is used
 # in the numeric check only. Never composite the source onto the building.
 from render import bpy,configure,unlock_stills,output
 from pano import layer_set
 bpy.ops.wm.open_mainfile(filepath=str(Path(project).resolve()))
 scene=bpy.context.scene
 configure(scene,18);unlock_stills(scene);scene.frame_set(1);layer_set('lower')
 if scene.cycles.device!='GPU':raise RuntimeError('OptiX required')
 for ob in scene.objects:
  if 'Override' in ob and 'Clock' in ob:
   ob['Override']=float(level)
   ob.update_tag(refresh={'OBJECT'})
 bpy.context.view_layer.update()
 out.mkdir(exist_ok=True,parents=True)
 camera=scene.objects['corner']
 for j in times:
  view(j,camera)
  scene.camera=camera
  output(scene,out/('%06d.jpg'%j),width,round(width*480/852))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--project',type=Path)
 p.add_argument('--out',type=Path,default=Path('reprojection'))
 p.add_argument('--ms',nargs='+',type=int,default=data['check_ms'])
 p.add_argument('--width',type=int,default=1704)
 p.add_argument('--level',type=float,default=1.12)
 a=p.parse_args()
 check()
 if a.project:render(a.project,a.out,a.ms,a.width,a.level)

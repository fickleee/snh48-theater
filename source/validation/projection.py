"""Exercise projection with an original calibration reel. Use the local render device.
Run: python source/validation/projection.py <scratch folder>
"""
from pathlib import Path
import sys,json,subprocess,math
import numpy as np
import imageio_ffmpeg
from PIL import Image
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src))
import rectify
def make(path):
 ff=imageio_ffmpeg.get_ffmpeg_exe()
 for mode,fps,colors in [('L',24,['0xFF050A','0x0410FB']),('C',30,['0x00c962','0xf02439']),('R',25,['0x0411FC','0x0DCE4B'])]:
  args=[ff,'-nostdin','-loglevel','error','-y']
  for color in colors:args+=['-f','lavfi','-i',f'color=c={color}:s=640x360:r={fps}:d=1']
  args+=['-filter_complex','[0:v][1:v]concat=n=2:v=1:a=0,drawgrid=w=135:h=90:t=3:c=black@0.365[v]','-map','[v]','-pix_fmt','yuv420p',str(path/('p'+mode+'.mp4'))]
  subprocess.run(args,check=True)
 args=[ff,'-nostdin','-hide_banner','-loglevel','error','-y','-f','lavfi','-i','color=c=black:s=852x480:r=24:d=3',
   '-vf','drawbox=x=0:y=88:w=138:h=196:c=0xff050a:t=fill,drawbox=x=276:y=157:w=322:h=111:c=0x00c962:t=fill,drawbox=x=706:y=88:w=146:h=196:c=0x0411fc:t=fill,drawgrid=w=61:h=52:t=1:c=black@0.37,drawbox=x=0:y=0:w=852:h=66:c=yellow:t=fill',
   '-pix_fmt','yuv420p',str(path/'triptych.mp4')]
 subprocess.run(args,check=True)
def check(path,project):
 import bpy,player
 from mathutils import Vector as V
 bpy.ops.wm.read_factory_settings(use_empty=True)
 scene=bpy.context.scene
 with bpy.data.libraries.load(str(project.resolve()),link=False) as (old,new):
  new.objects=['Video | '+id for id in 'LCR']+['front']
 for obj in new.objects:
  scene.collection.objects.link(obj)
 from render import configure
 configure(scene,2)
 if scene.cycles.device!='GPU':raise RuntimeError('GPU required')
 scene.render.fps=24
 scene.cycles.use_denoising=False
 scene.render.threads_mode='FIXED';scene.render.threads=3
 scene.view_settings.view_transform='Standard'
 scene.render.resolution_x=852;scene.render.resolution_y=480
 scene.render.resolution_percentage=100
 scene.render.image_settings.file_format='PNG'
 scene.render.image_settings.color_mode='RGB'
 player.register()
 rectify.register()
 player.apply(str(path/'triptych.mp4'),mode='STRETCH',gain=1,view='front')
 q=rectify.normalized()
 for key,corners in q.items():
  h=np.array(rectify.transform(corners))
  for p,(x,y) in zip([(0,0),(1,0),(1,1),(0,1)],reversed(corners)):
   v=h@np.array([*p,1])
   np.testing.assert_allclose(v[:2]/v[2],[x,1-y],atol=1e-7)
 rectify.install(scene,q)
 scene.frame_set(2169)
 output=path/'triptych-test.png'
 scene.render.filepath=str(output)
 bpy.ops.render.render(write_still=True)
 im=np.array(Image.open(output))
 for i,x in enumerate((102,429,754)):
  p=im[211:262,x-39:x+39].mean((0,1))
  print('LCR'[i],p)
  assert np.argmax(p)==i and p[i]>125 and np.max(np.delete(p,i))<130
 rectify.install(scene)
 for k in 'LCR':
  nt=scene.objects['Video | '+k].active_material.node_tree
  assert nt.nodes['Movie'].inputs[0].links[0].from_node.name=='Crop'
 player.restore()
 print('PASS: three source rectangles, coverage, projection and reset')
if __name__=='__main__':
 path=Path(sys.argv[1]).resolve()
 path.mkdir(parents=True,exist_ok=True)
 make(path)
 check(path,Path(sys.argv[2]) if len(sys.argv)>2 else src.parent/'StarDream.blend')


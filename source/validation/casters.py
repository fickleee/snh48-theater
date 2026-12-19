"""Check the openwork mesh and live lighting against the viewer's stock reel.
Outputs test frames only to the requested working directory.
"""
from pathlib import Path
import argparse,base64,json
import numpy as np
from PIL import Image
from shading import setup,tex,frame,send,gl,tour,W,H,glsl,load_image
def jsdata(name):
 return json.loads((tour/name).read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
def run(folder,location):
 folder.mkdir(exist_ok=True,parents=True)
 path=folder/'nii.mp4'
 path.write_bytes(base64.b64decode((tour/'program'/'nii.js').read_text().split('"')[-2]))
 src=(tour/'space.js').read_text(encoding='utf8')
 world=jsdata('stations.js'); scenery=jsdata('scenery.js')
 ctx,p,vao,dst,maps,meter,mvao,grid,heat=setup(src,world,location,2.7)
 rig=tex(ctx,load_image(location+'_rig'),8,True)
 send(p,'luminaire',8);send(p,'rigEnabled',1)
 ds=(tour/'dressing.js').read_text('utf8')
 dress=ctx.program(vertex_shader=glsl(ds,'dressingVS'),fragment_shader=glsl(ds,'dressingFS'))
 def mesh(key):
  vert,ids=[base64.b64decode(o) for o in scenery[key]]
  verts=np.frombuffer(vert,dtype='<i2')
  if key!='leaf':
   pts=verts.reshape(-1,3)
   verts=np.column_stack((pts,np.ones(len(pts))))
  idx=np.frombuffer(ids,dtype='<u2')
  return ctx.vertex_array(dress,[(ctx.buffer(verts.astype('f4').tobytes()),'4f','coord')],index_buffer=ctx.buffer(idx.tobytes()),index_element_size=2)
 leaf,blockers,cameras=map(mesh,['leaf','fixed','cameras'])
 for key in ['eye','axes','frustum']:dress[key].write(p[key].read())
 dirs=[]
 for sc in (1.48,.4):
  size=tuple(round(n*sc) for n in (W,H))
  color=ctx.texture(size,4);color.repeat_x=color.repeat_y=False
  color.filter=(gl.LINEAR,gl.LINEAR)
  dirs.append((color,ctx.framebuffer(color_attachments=[color],depth_attachment=ctx.depth_renderbuffer(size))))
 send(p,'setFront',9);send(p,'setMirror',10);send(p,'setOpacity',1.)
 send(dress,'gain',2.7);send(dress,'powerGrid',7);send(dress,'transition',1.)
 for pr in [p,meter]:
  send(pr,'fit',[(.25,1,.75,0),(.75,1,0,0),(.25,1,.75,0)])
  send(pr,'rangeUV',[(.75,0,1,1),(0,0,.75,1),(.75,0,1,1)])
 poses=scenery['poses']
 for idx,t in enumerate([2.37,7.90,9.2,9.91,10.67,13.50]):
  sample=tex(ctx,frame(path,t),3);sample.use(4);sample.use(5)
  send(meter,'cueClock',t);send(meter,'rigCue',3)
  heat.use(); mvao.render(mode=gl.TRIANGLES,vertices=3)
  grid.build_mipmaps(max_level=6);grid.use(7)
  pose=poses[min(max(0,round(1561+t*24)-1770),len(poses)-1)]
  send(p,'casters',pose);send(dress,'poses',pose)
  ramp=lambda a,b:min(1,max(0,(t-a)/(b-a)))
  for pr in (p,dress):send(pr,'flood',ramp(7.15,7.8)*(1-ramp(14.66,14.986))*(1-.646*ramp(9.35,10.07)*(1-ramp(10.48,11.34))))
  ctx.enable(gl.DEPTH_TEST)
  area=[]
  for i,(col,fbo) in enumerate(dirs):
   send(dress,'reflectSet',i)
   fbo.use();fbo.clear(0,0,0,0,depth=1.)
   if not i:
    send(dress,'solid',1);fbo.color_mask=(False,)*4;fbo.use()
    blockers.render(mode=gl.TRIANGLES);cameras.render(mode=gl.TRIANGLES)
    fbo.color_mask=(True,)*4;fbo.use()
   send(dress,'solid',0);leaf.render(mode=gl.TRIANGLES,instances=8)
   area.append(int(np.sum(np.frombuffer(fbo.read(components=4),dtype='u1')[3::4]>5)))
   if not i and idx==5:
    cut=Image.frombytes('RGBA',col.size,fbo.read(components=4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    cut.resize((W,H),Image.Resampling.BOX).save(folder/'panels.png')
   if i:col.build_mipmaps(max_level=3)
   col.use(i+9)
  ctx.disable(gl.DEPTH_TEST)
  assert min(area)>0,area
  assert ctx.error=='GL_NO_ERROR'
  dst.use()
  for enable in [0,1]:
   send(p,'hasSet',enable);vao.render(mode=gl.TRIANGLES,vertices=3)
   img=Image.frombytes('RGB',(W,H),dst.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   if enable:
    png=folder/f'cast{idx}.png';img.save(png)
    diff=np.abs(np.asarray(img).astype(float)-base).mean(2)
    count=int((diff>6).sum())
    if location=='broadcast' and idx in (4,5):assert count>12500,count
    print(t,area,'visible change (px)',count,png,flush=True)
   else:base=np.array(img).astype(float)
  assert ctx.error=='GL_NO_ERROR'
  sample.release()
 rig.release()
 for m in maps:m.release()
 ctx.release()
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('folder',type=Path)
 q.add_argument('--camera',default='broadcast')
 a=q.parse_args()
 run(a.folder,a.camera)


"""Exercise marquee pickup and the built-in NII cue on the production GLSL.
Optional stills are used to measure light colors only. No recording is bundled.
"""
from pathlib import Path
import argparse,base64,json
import numpy as np
from PIL import Image
from shading import setup,load_image,tex,frame,send,gl,tour,W,H
import rectify
def warp(q):
 # Convert the lower-left Blender convention to browser coordinates.
 flip=np.array([[1,0,0],[0,-1,1],[0,0,1]])
 h=flip@np.asarray(rectify.transform(q))@flip
 return h.T/h[2,2]
def run(folder,stills):
 folder.mkdir(exist_ok=True,parents=True)
 path=folder/'nii.mp4'
 data=(tour/'program'/'nii.js').read_text().split('"')[-2]
 path.write_bytes(base64.b64decode(data))
 src=(tour/'space.js').read_text(encoding='utf8')
 world=json.loads((tour/'stations.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
 ctx,p,vao,dst,maps,meter,mvao,grid,heat=setup(src,world,'broadcast',2.7)
 mark=tex(ctx,load_image('broadcast_rig'),8,True)
 send(p,'luminaire',8)
 def meterpass(img,hour,quad,mode):
  tx=tex(ctx,img.convert('RGB'),3)
  tx.use(4);tx.use(5)
  for pr in [p,meter]:
   send(pr,'rectify',int(quad))
   send(pr,'fit',[(1,1,0,0)]*3 if quad else [(.25,1,.75,0),(.75,1,0,0),(.25,1,.75,0)])
   send(pr,'rangeUV',[(0,0,1,1)]*3 if quad else [(.75,0,1,1),(0,0,.75,1),(.75,0,1,1)])
   if quad:
    q=list(rectify.normalized().values())
    send(pr,'samplePlane',[warp(v) for v in q])
    send(pr,'fraction',[[np.linalg.norm(np.subtract(v[0],v[1])),np.linalg.norm(np.subtract(v[0],v[3]))] for v in q])
  send(meter,'cueClock',hour);send(meter,'rigCue',mode)
  heat.use()
  mvao.render(mode=gl.TRIANGLES,vertices=3)
  grid.build_mipmaps(max_level=6);grid.use(7)
  lamp=np.frombuffer(grid.read(),dtype='u1').reshape(256,128,4)[192:195,:12,:3].copy()
  return lamp,tx
 def estimate(lamp):
  letters,crown,sides=lamp.mean(axis=1).round().astype(int)
  return dict(letters=letters.tolist(),top=crown.tolist(),side=sides.tolist())
 measured=[]
 for file in stills:
  with Image.open(file) as img:
   lights,t=meterpass(img,0.,True,2)
   e=estimate(lights);print(file.name,e)
   measured.append(e)
   t.release()
 if len(stills)==2:
  assert measured[0]['letters'][2]>measured[0]['letters'][0]*1.15
  assert measured[1]['letters'][0]>measured[1]['letters'][2]*1.5
  assert measured[1]['top'][0]>measured[0]['top'][0]+60
  (folder/'lamp_readings.json').write_text(json.dumps(measured,indent=2))
 img=Image.new('RGB',(852,480))
 pixels=np.array(img);pixels[80:104,225:430,1]=242;pixels[80:104,430:625,0]=242
 pixels[41:61,160:690,2]=236
 lights,t=meterpass(Image.fromarray(pixels),0,True,2)
 print('Synthetic',estimate(lights))
 assert np.all(lights[0,:5,1]>190) and np.all(lights[0,7:,0]>190)
 assert np.all(lights[1,:,2]>190) and np.all(lights[2]==0)
 t.release()
 for k,tm in enumerate([1.3,9.66,13.2]):
  img=frame(path,tm)
  lights,tx=meterpass(img,tm,False,3)
  print('NII',tm,estimate(lights))
  if k==2:assert lights[0,:,0].min()>220 and lights[0,:,1:].max()<82
  else:assert lights[0].max()<27
  for state in (0,1):
   send(p,'rigEnabled',state);dst.use();vao.render(mode=gl.TRIANGLES,vertices=3)
   out=Image.frombytes('RGB',(W,H),dst.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   out.save(folder/f'opening{k}-{state}.png')
   if k==2:
    part=np.array(out)[115:178,382:986,0]
    if state==0:unlit=part.astype(float)
    else:
     assert np.sum(part-unlit>74)>1250
     print('Illuminated letter pixels:',np.sum(part-unlit>74))
  tx.release()
  assert ctx.error=='GL_NO_ERROR'
 mark.release()
 for t in maps:t.release()
 ctx.release()
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('folder',type=Path)
 q.add_argument('from_camera',type=Path,nargs='*')
 a=q.parse_args()
 run(a.folder,a.from_camera)

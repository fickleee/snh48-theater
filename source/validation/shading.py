"""Compare the interactive LED lighting against the stored Cycles renders.
The GLSL comes directly from the viewer. Run with a scratch directory. The
test uses the same generated movie files as projection.py. Requires OpenGL.
"""
from pathlib import Path
from math import sin,cos,tan
import sys,io,re,json,base64,subprocess,argparse
import imageio_ffmpeg
import moderngl as gl
import numpy as np
from PIL import Image
import projection,chase
here=Path(__file__).resolve().parent
tour=here.parents[1]/'tour'
W,H=1392,783
zones={
 'sign':(.33,.299,.67,.375),
 'L':(.037,.356,.206,.641),'C':(.379,.48,.633,.61),'R':(.781,.356,.945,.641),
 'floor-L':(.037,.702,.181,.779),'floor-C':(.396,.697,.577,.812),'floor-R':(.817,.702,.943,.779),
 'apron':(.33,.862,.67,.918),'wing':(.231,.427,.351,.638),'lintel':(.357,.404,.649,.43),
}
def area(im,q):
 a,b,c,d=zones[q]
 return im[round(b*H):round(d*H),round(a*W):round(c*W)]
def tex(ctx,img,n,repeat=False):
 w,h=img.size
 t=ctx.texture((w,h),3,img.tobytes())
 t.repeat_x=repeat;t.repeat_y=False
 t.build_mipmaps();t.use(n)
 return t
def load_image(k):
 p=tour/'panos'/(k+'.js')
 with Image.open(io.BytesIO(base64.b64decode(p.read_text().split(';base64,')[1].split('"')[0]))) as im:
  im.draft('RGB',(4032,2016))
  if im.width>4096:return im.resize((4096,2048),Image.Resampling.BOX).convert('RGB')
  return im.convert('RGB')
def frame(p,tm=0.0):
 data=subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-nostdin','-loglevel','error','-ss',str(tm),'-i',str(p),'-vframes','1','-f','image2pipe','-c:v','png','-'])
 return Image.open(io.BytesIO(data)).convert('RGB')
def glsl(content,k):
 s=re.search(r'const '+k+r'\s*=\s*`([^`]+)`;',content)[1]
 return s.replace('#version 300 es','#version 330').replace('precision highp float;','').replace('precision highp sampler2D;','')
def send(p,name,v):
 if name not in p:return
 if isinstance(v,(list,tuple)):p[name].write(np.array(v,dtype='f4').tobytes())
 else:p[name].value=v
def setup(src,world,location,gain):
 ctx=gl.create_standalone_context()
 vs=glsl(src,'vs');fs=glsl(src,'fs')
 p=ctx.program(vertex_shader=vs,fragment_shader=fs)
 vao=ctx.vertex_array(p,[])
 dst=ctx.simple_framebuffer((W,H),components=3)
 station=world['stations'][location]
 maps=[]
 if "varnish" in p:
  tile=tex(ctx,load_image("varnish"),11,True);tile.repeat_y=True
  maps.append(tile);send(p,"varnish",11)
 for i,kind in enumerate(['video','mask','flux']):
  maps.append(tex(ctx,load_image(location+'_'+kind),i,repeat=True))
 for i,name in enumerate(['panorama','visibility','transfer','leftScreen','mainScreen','rightScreen','detail']):
  send(p,name,i)
 a,b=station['yaw'],station['pitch']
 s,c,v,u=sin(a),cos(a),sin(b),cos(b)
 send(p,'axes',[c,-s,0,-s*v,-c*v,u,s*u,c*u,v])
 send(p,'eye',station['pos'])
 half=tan(station['fov']*.5);send(p,'frustum',[half*16/9,half])
 send(p,'activeMovie',1);send(p,'gain',gain)
 for key,n in [('center','center'),('physical','size')]:send(p,key,[a[n] for a in world['panels'].values()])
 send(p,'fit',[(1.,1.,0.,0.)]*3);send(p,'rangeUV',[(0.,0.,1.,1.)]*3)
 meter=mvao=grid=heat=None
 if 'powerGrid' in p:
  meter=ctx.program(vertex_shader=vs,fragment_shader=glsl(src,'meter'))
  mvao=ctx.vertex_array(meter,[])
  grid=ctx.texture((128,256),4)
  grid.repeat_x=False;grid.repeat_y=False
  heat=ctx.framebuffer(color_attachments=[grid])
  for i,name in enumerate(['leftScreen','mainScreen','rightScreen']):send(meter,name,i+3)
  send(meter,'fit',[(1.,1.,0.,0.)]*3);send(meter,'rangeUV',[(0.,0.,1.,1.)]*3)
  send(p,'powerGrid',7)
 return ctx,p,vao,dst,maps,meter,mvao,grid,heat
def sample(path,shader,report,motion):
 path.mkdir(exist_ok=True,parents=True)
 if not motion:projection.make(path)
 gain=2.7 if motion else 3.28
 src=shader.read_text(encoding='utf8')
 world=json.loads((tour/'stations.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
 ctx,p,vao,dst,maps,meter,mvao,grid,heat=setup(src,world,'front',gain)
 if 'powerGrid' in p:
  # Three nearly touching saturated strips. An unrelated channel must
  # remain dark after downsampling to two incident-light samples per panel.
  bands=np.zeros((360,1920,3),dtype='u1')
  for i in range(3):bands[:,640*i:640*(i+1),i]=255
  z=tex(ctx,Image.fromarray(bands),3);z.use(4);z.use(5)
  send(meter,'fit',[(1/3,1.,i/3,0.) for i in range(3)])
  send(meter,'rangeUV',[(i/3,0.,(i+1)/3,1.) for i in range(3)])
  heat.use()
  mvao.render(mode=gl.TRIANGLES,vertices=3)
  grid.build_mipmaps(max_level=6)
  result=np.frombuffer(grid.read(level=6),dtype='u1').reshape(4,2,4)[:3,:,:3].mean(axis=1)
  assert np.max(np.abs(result-255*np.eye(3)))<=2.,result
  print('STRIP radiance check',result.tolist())
  z.release()
  send(meter,'fit',[(1.,1.,0.,0.)]*3);send(meter,'rangeUV',[(0.,0.,1.,1.)]*3)
 table={}
 positions=[(n,n/24) for n in chase.frames] if motion else [(2163,2/24),(2188,27/24)]
 for f,t in positions:
  player=lambda k:motion/('move'+k+'.mp4') if motion else path/('p'+k+'.mp4')
  screens=[tex(ctx,frame(player(k),t),i+3) for i,k in enumerate('LCR')]
  if 'powerGrid' in p:
   heat.use()
   mvao.render(mode=gl.TRIANGLES,vertices=3)
   grid.build_mipmaps(max_level=6)
   grid.use(7)
  dst.use()
  vao.render(mode=gl.TRIANGLES,vertices=3)
  pic=Image.frombytes('RGB',(W,H),dst.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
  pic.save(path/('web'+str(f)+'.png'))
  arr=np.asarray(pic)
  ref=np.asarray(Image.open(motion/f'path_{f:02d}.jpg' if motion else here/f'player{f}.jpg'))
  assert ref.shape==arr.shape,(ref.shape,arr.shape)
  assert ctx.error=='GL_NO_ERROR'
  table[f]={}
  for name in zones:
   x=area(arr,name).astype(float);y=area(ref,name).astype(float)
   diff=np.abs(x-y)
   avg=lambda z:np.round(z.mean(axis=(0,1)),1).tolist()
   table[f][name]={'web':avg(x),'cycles':avg(y),'mae':round(float(diff.mean()),2)}
   if not motion and name in ('L','C','R','floor-L','floor-C','floor-R'):
    assert int(np.argmax(avg(x)))==int(np.argmax(avg(y))), (f,name,avg(x),avg(y))
  if motion:
   for src,label in [(arr,'web'),(ref,'cycles')]:
    patch=src[round(H*.69):round(H*.819),round(W*.37):round(W*.636)]
    lum=patch.astype(float).mean(2)**2
    yy,xx=np.indices(lum.shape)
    result=float(np.sum(lum*xx)/np.sum(lum))/lum.shape[1]
    table[f]['floor-C'][label+'_spot']=round(result,4)
  print(f,[(k,table[f][k]['mae']) for k in zones],flush=True)
  for s in screens:s.release()
 for m in maps:m.release()
 ctx.release()
 if motion:
  centers=[[d['floor-C'][nb+'_spot'] for d in table.values()] for nb in ['web','cycles']]
  print('Centroid of central floor highlight, fractional coordinates',centers)
  assert all(points[-1]-points[0]>.2 for points in centers)
  assert np.max(np.abs(np.subtract(*centers)))<.15,centers
 error=np.mean([m['mae'] for t in table.values() for m in t.values()])
 print('Region-weighted mean absolute error',round(float(error),3))
 report.write_text(json.dumps(dict(camera='front',width=W,height=H,panel_gain=gain,regions=zones,measurements=table,mean_region_mae=round(float(error),3)),indent=2)+'\n')
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('scratch',type=Path)
 q.add_argument('--shader',type=Path,default=tour/'space.js')
 q.add_argument('--report',type=Path)
 q.add_argument('--motion',type=Path,help='Directory with chase.py test videos and Cycles frames')
 args=q.parse_args()
 sample(args.scratch,args.shader,args.report or args.scratch/'measure.json',args.motion)

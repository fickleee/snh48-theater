"""Composite Cycles into the camera gate of a native moving Blender capture.

There is one actual camera pose per frame in both inputs. The UI pulls
back from the image and pushes through it again. The mask is evaluated
in screen space, so rendered pixels are sampled only once.
"""
import cv2,numpy as np,json,hashlib,sys
from pathlib import Path
def ease(a,b,x):
 u=np.clip((x-a)/(b-a),0.,1.)
 return u*u*(3-2*u)
def read(p):
 data=cv2.imdecode(np.fromfile(p,dtype=np.uint8),cv2.IMREAD_COLOR)
 if data is None:raise ValueError(p)
 return data
def layout(meta,f,w):
 h=round(w*.5625)
 p=np.array(meta['gate']);x,y=p.min(axis=0);gx,gy=p.max(axis=0)-p.min(axis=0)
 assert abs((gx/gy)*9/16-1)<.001
 # Smooth change of magnification, borders glide in without over-shoot.
 t=ease(19,39,f)*ease(84,60,f)
 cover=w/gx
 scale=cover*(.989*w/meta['width']/cover)**t
 shift=np.array([(w-gx*scale)/2-x*scale,(h-gy*scale)/2-y*scale])*(1-t)
 shift+=t*np.array([(w-meta['width']*scale)/2,(h-meta['height']*scale)/2])
 offset=shift+np.array([x,y])*scale
 return scale,shift,offset,gx*scale,gy*scale
def composite(ui,meta,film,f,w):
 assert abs(meta['frame']-f)<=.501 and list(ui.shape[1::-1])==[meta['width'],meta['height']]
 h=round(w*.5625)
 s,xy,o,dx,dy=layout(meta,f,w)
 def paint(im,scale,shift,extend=False):
  transform=np.array([[scale,0,shift[0]+.5*(scale-1)],[0,scale,shift[1]+.5*(scale-1)]],np.float64)
  edge=cv2.BORDER_REPLICATE if extend else cv2.BORDER_CONSTANT
  return cv2.warpAffine(im,transform,(w,h),flags=cv2.INTER_LANCZOS4,borderMode=edge,borderValue=(8,7,7))
 screen=paint(ui,s,xy)
 if film is None:return screen
 assert film.shape[0]*16==film.shape[1]*9,film.shape
 v=dx/film.shape[1]
 if v<.84:
  # Downsample the raster before subpixel placement to avoid fine line twitter.
  size=round(dx*1.15)
  film=cv2.resize(film,(size,round(size*.5625)),interpolation=cv2.INTER_AREA)
  v=dx/size
 plate=paint(film,v,o,True)
 x=(np.arange(w,dtype='f')[None,:]+.5-o[0])/dx
 y=(np.arange(h,dtype='f')[:,None]+.5-o[1])/dy
 inside=ease(-.35,1.1,np.minimum(x,1-x)*dx)*ease(-.35,1.1,np.minimum(y,1-y)*dy)
 if f<36:
  t=ease(24,32,f)
  if t==0:m=inside
  else:m=inside*ease(-.153,.117,.85*x+.15*y+.131-1.315*t)
 else:
  t=ease(62,75,f)
  if t==1:m=inside
  else:m=inside*ease(-.121,.114,1.24*t-.121-.855*x-.145*y)
 return cv2.blendLinear(plate,screen,m.astype('f'),(1-m).astype('f'))
def run(base,ui,out,width=3840,lo=19,hi=84):
 cv2.setNumThreads(3)
 root=Path(out);root.mkdir(parents=True,exist_ok=True)
 stim=Path(ui);im=Path(base)
 index={}
 prev=None
 for f in range(int(lo),int(hi)+1):
  tag=f'{f:04d}';meta=json.loads((stim/(tag+'.json')).read_text())
  pair=stim/(tag+'.png'),im/(tag+'.jpg') if f<32 or f>62 else None
  raw=read(pair[0]);proof=cv2.resize(raw,(427,240),interpolation=cv2.INTER_AREA)
  if prev is not None and np.array_equal(proof,prev):raise ValueError('Duplicate viewport frame '+tag)
  prev=proof
  plate=read(pair[1]) if pair[1] else None
  data=composite(raw,meta,plate,f,int(width))
  target=root/(tag+'.png');tmp=target.with_suffix('.tmp.png')
  cv2.imencode('.png',data,[cv2.IMWRITE_PNG_COMPRESSION,1])[1].tofile(tmp)
  tmp.replace(target)
  index[tag]=dict(mode=meta['mode'],inputs=[hashlib.sha256(p.read_bytes()).hexdigest() for p in pair if p])
  print(f'[{f-int(lo)+1}/{int(hi)-int(lo)+1}] {meta["mode"]} → {target}',file=sys.stderr,flush=True)
 (root/'insert.json').write_text(json.dumps(index,indent=1))
if __name__=='__main__':run(*sys.argv[1:])

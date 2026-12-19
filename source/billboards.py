"""Diffuse samples for two street light boxes, occluded in both street walks.
The survey pictures are read-only. Two projective UV sets, full-resolution
primary textures and a vertex colour field are embedded in the scene.
"""
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter, maximum_filter
from PIL import Image
MAIN='BV156kYzVEhj-5.3.jpg'
AUX=('BV1xBkCzsEx1-5.25.jpg','BV1xBkCzsEx1-0.jpg')
CORNERS=[
 [[85,165],[383,197],[367,426],[55,419]],
 [[522,214],[747,236],[747,436],[508,431]]]
SIDE=[
 [[206,210],[316,194],[312,311],[206,303]],
 [[220,336],[310,331],[310,438],[214,422]]]
def coordinates(corners,U,V):
 a,b,c,d=np.float64(corners)
 i,j=np.linalg.solve(np.array([b-c,d-c]).T,a-b+c-d)
 return (a+U[...,None]*((1+i)*b-a)+V[...,None]*((1+j)*d-a))/(1+i*U+j*V)[...,None]
def samples(path,xy):
 with Image.open(path) as im:
  linear=np.asarray(im,dtype=np.float32)/255.
  uv=(xy+.5)/im.size;uv[:,:,1]=1.-uv[:,:,1]
 return np.stack([map_coordinates(layer,xy[:,:,::-1].transpose(2,0,1),order=1) for layer in linear.transpose(2,0,1)],-1),uv
def consensus(cache,index):
 # Read the physical surface on a metric grid. The artwork covers the
 # entire window; the street railing, 1.25 m nearer, must not follow it.
 W,H=((313,253),(250,217))[index]
 U,V=np.meshgrid(np.linspace(0,1,W+1),np.linspace(0,1,H+1))
 a=coordinates(CORNERS[index],U,V)
 b=coordinates(SIDE[index],U,V)
 source,uv=samples(cache/MAIN,a)
 side,alt=samples(cache/AUX[index],b)
 x,y=a.transpose(2,0,1);u,v=b.transpose(2,0,1)
 # Depth discontinuities traced in camera space: separate heads, curved
 # uprights and top bar. Exclude the areas of the secondary view which
 # are themselves obstructed or in a cool specular hotspot.
 bar=336.1+.0531*x if not index else 335.5+.0572*x
 column=174-.104*(y-347) if not index else 657+.024*(y-369)
 floor=bar-(5 if not index else 3)
 bad=(abs(y-bar)<(3.0 if not index else 3.6))|((abs(x-column)<8.2)&(y>=floor-3.5))
 if index==0:
  bad|=(x>=355-.073*(y-367))&(y>366)
  bad|=(x>=363)&(y>351)
  blocked=(abs(v-(274+.014*u))<3.5)|(((abs(u-218)<4)|(abs(u-291)<6))&(v>271))
 else:
  blocked=(abs(v-(371+.108*u))<3.8)|(((abs(u-227)<3)|(abs(u-291)<3))&(v>389))
 # Estimate visibility of thin wires from contrast along the mesh rows.
 r=source[:,:,0]
 peaks=maximum_filter(r,size=(1,9))
 dip=r/(peaks+.0001)
 spokes=(y>bar-3)&(dip<.812)&(r<.5)
 bad|=spokes
 w=(~bad).astype(np.float64)
 e=np.clip((side[:,:,0]-.146)/.526,0,1)
 e=np.where(blocked,0,e)
 # Keep well-supported samples. Fill short gaps from the same lit plane
 # with a preference for projective observations over extrapolation.
 def filtered(A,sigma):
  return gaussian_filter(A,(sigma,sigma,0),mode='nearest')
 z=source*w[...,None]
 total=w[...,None]
 # Calibrate the second angle against the local red and neutral points.
 # Its lower sampling density contributes primarily to broad gradients.
 rsig=filtered(z,10.)/(filtered(total,10.)+1e-7)
 d=filtered(side*e[...,None],10.)/(filtered(e[...,None],10.)+1.e-7)
 altshade=np.clip(rsig+(side-d)*(.65 if index else .48),0,1)
 projected=e[...,None]*.155*(1-total)
 z+=projected*altshade
 total+=projected
 for blur in (1.8,3.6,8.,14.):
  weight=filtered(total,blur)
  value=filtered(z,blur)/(1e-7+weight)
  extra=(1.-total)*np.minimum(1.,weight*2.2)
  z+=value*extra;total+=extra
 primary=z/np.maximum(total,.00001)
 amount=np.minimum(1.,gaussian_filter(maximum_filter(bad.astype(float),size=3),.73)*1.36)
 assert np.isfinite(primary).all() and np.min(total)>.95
 return U,V,uv,alt,primary,amount,source

def lightbox(p,w,h,rot,index):
 from core import bpy,D,obj,mat,node,link,tex,cache
 U,V,primary,second,R,amount,_=consensus(cache,index)
 rows,cols=U.shape
 coord=np.stack([(U-.5)*w,0*U,(.5-V)*h],axis=-1).reshape(-1,3)
 a=np.arange(rows*cols).reshape(rows,cols)[:-1,:-1].ravel()
 faces=np.stack([a+cols,a+cols+1,a+1,a],axis=-1)
 label='Harbin Rd · '+('TOP 1' if not index else 'TOP 2 · 3')
 mesh=D.meshes.new(label)
 mesh.from_pydata(coord.tolist(),[],faces.tolist())
 for name,data in [('Paper',primary),('Second angle',second)]:
  layer=mesh.uv_layers.new(name=name)
  layer.data.foreach_set('uv',np.ascontiguousarray(data.reshape(-1,2)[faces.ravel()].ravel(),dtype=np.float32))
  layer.active_render=name=='Paper'
 mesh.uv_layers.active_index=0
 # Store an independent surface attribute, leaving both photographs intact.
 attr=mesh.color_attributes.new(name='Diffuse samples',type='FLOAT_COLOR',domain='POINT')
 albedo=np.where(R<.04045,R/12.92,((R+.055)/1.055)**2.4)
 data=np.concatenate((albedo,amount[...,None]),axis=2).astype(np.float32)
 attr.data.foreach_set('color',data.ravel())
 m=mat('Lightbox · '+label,'fff8ef',.384,coat=.106)
 tex0=tex(m,MAIN,-690,487);tex0.extension='EXTEND'
 attrs=node(m,'ShaderNodeVertexColor',-614,211);attrs.layer_name=attr.name
 m0=node(m,'ShaderNodeMixRGB',-311,411)
 for inp,out in zip(m0.inputs,[attrs.outputs[1],tex0.outputs[0],attrs.outputs[0]]):link(m,out,inp)
 a=m.node_tree.nodes.get('Principled BSDF').inputs
 for key in ('Base Color','Emission Color'):link(m,m0.outputs[0],a[key])
 a['Emission Strength'].default_value=.585
 m.cycles.emission_sampling='NONE'
 # The other photograph is accessible along with its own registration.
 alt=tex(m,AUX[index],-649,-208);alt.label='Second angle · source for attributes'
 other=node(m,'ShaderNodeUVMap',-860,-208);other.uv_map='Second angle'
 link(m,other.outputs[0],alt.inputs[0])
 m.node_tree.nodes.active=tex0
 mesh.materials.append(m);mesh.update()
 ob=obj(label,mesh,p);ob.rotation_euler.z=rot
 ob['Main exposure']=MAIN;ob['Alternate exposure']=AUX[index]
 ob['Occlusion']='Obstructed samples inferred from neighbouring surface and second viewpoint'
 return ob

"""Measured in metres. X goes right from the audience, Y towards the stage, Z up."""
from pathlib import Path
from math import *
import os, sys, time, random
import bpy
import numpy as np
from mathutils import Vector as V, Matrix, Euler
root=Path(__file__).resolve().parents[1]
cache=Path(os.getenv('THEATER_CACHE',root/'cache'))
D=bpy.data
C=bpy.context
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=C.scene
scene.unit_settings.system='METRIC'
scene.render.engine='CYCLES'
scene.render.resolution_percentage=100
scene.render.fps=24
scene.cycles.samples=32
scene.cycles.max_bounces=6
scene.cycles.diffuse_bounces=3
scene.cycles.glossy_bounces=3
scene.cycles.transparent_max_bounces=8
scene.cycles.use_denoising=True
scene.cycles.sample_clamp_indirect=5
scene.cycles.blur_glossy=0.4
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.render.resolution_x=3840
scene.render.resolution_y=2160
T=time.time()
rng=random.Random(267)
def log(*a):print('%6.2fs'%(time.time()-T),*a,flush=True)
def coll(s):
 global layer
 layer=D.collections.get(s)
 if not layer:
  layer=D.collections.new(s);scene.collection.children.link(layer)
coll('00  ·  Cameras')
def obj(n,d,p=(0,0,0)):
 o=D.objects.new(n,d);layer.objects.link(o);o.location=p;return o
anchor=obj('Material coordinates',None)
def rgb(c):
 if type(c)!=str:return tuple(c)
 return tuple(((int(c[i:i+2],16)/255+0.055)/1.055)**2.4 for i in (0,2,4))
def rgba(c):return (*rgb(c),1.)
def node(m,typ,x=0,y=0):
 n=m.node_tree.nodes.new(typ);n.location=(x,y);return n
def link(m,a,b):m.node_tree.links.new(a,b)
def replace(m,inp,out):link(m,out,inp)
def tex(m,filename,x=-700,y=0,data=False):
 im=D.images.load(str(cache/filename),check_existing=True)
 if data:im.colorspace_settings.name='Non-Color'
 n=node(m,'ShaderNodeTexImage',x,y);n.image=im
 return n
def mat(name,c,rough=.52,metal=0,emit=0,noise=0,coat=0,glass=0,fabric=0):
 m=D.materials.new(name);m.use_nodes=True;m.diffuse_color=rgba(c)
 p=m.node_tree.nodes.get('Principled BSDF');p.location=(0,150)
 a=p.inputs
 a['Base Color'].default_value=rgba(c)
 a['Metallic'].default_value=metal
 a['Roughness'].default_value=rough
 a['Coat Weight'].default_value=coat
 a['Transmission Weight'].default_value=glass
 a['Sheen Weight'].default_value=fabric
 if emit:
  a['Emission Color'].default_value=rgba(c)
  a['Emission Strength'].default_value=emit
  m.cycles.emission_sampling='NONE'
 if noise:
  tc=node(m,'ShaderNodeTexCoord',-1050,-50);tc.object=anchor
  q=node(m,'ShaderNodeTexNoise',-840,-50)
  q.inputs['Scale'].default_value=abs(noise);q.inputs['Detail'].default_value=4
  link(m,tc.outputs['Object'],q.inputs[0])
  bump=node(m,'ShaderNodeBump',-330,-240)
  bump.inputs['Strength'].default_value=.135;bump.inputs['Distance'].default_value=min(.003,.036/abs(noise))
  link(m,q.outputs[0],bump.inputs['Height']);link(m,bump.outputs[0],a['Normal'])
  ramp=node(m,'ShaderNodeValToRGB',-520,270)
  for e,f,t in zip(ramp.color_ramp.elements,[.83,1.135],[.21,.81]):
   e.position=t;e.color=(*[v*f for v in rgb(c)],1)
  link(m,q.outputs[0],ramp.inputs[0]);link(m,ramp.outputs[0],a['Base Color'])
 if glass:
  a['IOR'].default_value=1.47
 return m
def pbr(name,k,scale,colour=(1,1,1),rough=.5,strength=.6,metal=0,coat=0,rot=0):
 m=mat(name,colour,rough,metal,coat=coat)
 p=m.node_tree.nodes.get('Principled BSDF').inputs
 tc=node(m,'ShaderNodeTexCoord',-1650,120);tc.object=anchor
 mp=node(m,'ShaderNodeMapping',-1450,120)
 mp.inputs['Rotation'].default_value[2]=rot
 mp.inputs['Scale'].default_value=(1/scale,)*3
 link(m,tc.outputs['Object'],mp.inputs[0])
 for i,attr in enumerate(('Diffuse','Rough','Height')):
  im=tex(m,k+'_'+attr+'.jpg',-1180,630-i*400,i!=0)
  im.projection='BOX';im.projection_blend=.08
  link(m,mp.outputs[0],im.inputs[0])
  if i==0:
   mix=node(m,'ShaderNodeMixRGB',-480,550);mix.blend_type='MULTIPLY'
   mix.inputs[0].default_value=1;mix.inputs[2].default_value=rgba(colour)
   link(m,im.outputs[0],mix.inputs[1]);link(m,mix.outputs[0],p['Base Color'])
  elif i==1:
   v=node(m,'ShaderNodeMapRange',-450,130);a=v.inputs
   a['To Min'].default_value=rough*.38;a['To Max'].default_value=rough*1.32
   link(m,im.outputs[0],a[0]);link(m,v.outputs[0],p['Roughness'])
  else:
   # A restrained relief signal, blended across box-projected seams.
   b=node(m,'ShaderNodeBump',-280,-180)
   b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=.009 if k.startswith(('asphalt','concrete','brick')) else .004
   link(m,im.outputs[0],b.inputs['Height']);link(m,b.outputs[0],p['Normal'])
 return m
def lit(n,c,s):return mat(n,c,.3,0,s)
def alpha(n,c,strength=0,amount=.15,gloss=.12):
 m=mat(n,c,gloss,.32,strength)
 a=m.node_tree.nodes.get('Principled BSDF');out=m.node_tree.nodes.get('Material Output');out.location=(620,80)
 mix=node(m,'ShaderNodeMixShader',350,100);mix.inputs[0].default_value=amount
 t=node(m,'ShaderNodeBsdfTransparent',0,380)
 link(m,t.outputs[0],mix.inputs[1]);link(m,a.outputs[0],mix.inputs[2]);link(m,mix.outputs[0],out.inputs[0])
 return m

# Accumulate a construction element as a multi-material mesh. Retain instances for repeated parts.
verts=[];faces=[];mi=[];sm=[];ml={}
def part(points,inds,m,s=False):
 start=len(verts);verts.extend(points)
 faces.extend(tuple(start+i for i in f) for f in inds)
 if m not in ml:ml[m]=len(ml)
 mi.extend([ml[m]]*len(inds));sm.extend([s]*len(inds))
def finish(n,bev=0,seg=2):
 if not verts:return
 d=D.meshes.new(n)
 d.from_pydata(verts,[],faces)
 for m in ml:d.materials.append(m)
 d.polygons.foreach_set('material_index',np.asarray(mi,dtype=np.int32))
 d.polygons.foreach_set('use_smooth',np.asarray(sm,dtype=np.bool_))
 d.update()
 o=obj(n,d)
 verts.clear();faces.clear();ml.clear();mi.clear();sm.clear()
 if bev:
  b=o.modifiers.new('Edge highlights','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.6;b.harden_normals=True
  b.use_clamp_overlap=False
  q=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');q.keep_sharp=True
 return o
def copy(o,p,rot=(0,0,0),name=None):
 k=o.copy();layer.objects.link(k);k.location=p;k.rotation_euler=rot
 if name:k.name=name
 return k
cube_faces=((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def box(p,d,m,r=None):
 x,y,z=p;a,b,c=[v*.5 for v in d]
 co=[(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)]
 if r:
  R=r if isinstance(r,Matrix) else Euler(r).to_matrix()
  ps=[R@V(t)+V(p) for t in co]
 else:ps=[(x+u,y+v,z+w) for u,v,w in co]
 part(ps,cube_faces,m)
def slab(x,y,z,w,l,h,m,r=None):box((x,y,z),(w,l,h),m,r)
def beam(a,b,w,h,m):
 v=V(b)-V(a)
 box((V(a)+V(b))*.5,(w,h,v.length),m,v.to_track_quat('Z','Y').to_matrix())
def tube(a,b,r,m,n=10,r2=None,caps=True):
 a,b=V(a),V(b);d=b-a
 if d.length<.00001:return
 u=d.orthogonal().normalized();v=d.normalized().cross(u)
 dirs=[u*cos(i*tau/n)+v*sin(i*tau/n) for i in range(n)]
 ps=[a+q*r for q in dirs]+[b+q*(r if r2 is None else r2) for q in dirs]
 fs=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
 if caps:fs.extend([tuple(reversed(range(n))),tuple(range(n,2*n))])
 part(ps,fs,m,True)
def pipe(pts,r,m,n=8):
 for a,b in zip(pts,pts[1:]):tube(a,b,r,m,n,caps=False)
def post(x,y,a,b,r,m,n=12,r2=None):tube((x,y,a),(x,y,b),r,m,n,r2)
def orb(p,d,m,n=12,L=8):
 x,y,z=p
 a,b,c=d if type(d) in [tuple,list] else (d,d,d)
 ps=[(x+a*cos(tau*i/n)*sin(pi*j/L),y+b*sin(tau*i/n)*sin(pi*j/L),z+c*cos(pi*j/L)) for j in range(1,L) for i in range(n)]
 ps.extend([(x,y,z+c),(x,y,z-c)])
 fs=[]
 for i in range(n):
  k=(i+1)%n;fs.append((len(ps)-2,i,k));fs.append((len(ps)-1,(L-2)*n+k,(L-2)*n+i))
  for j in range(L-2):fs.append((n*j+i,n*(j+1)+i,n*(j+1)+k,n*j+k))
 part(ps,fs,m,True)
def tor(p,r,w,m,n=32,axis=2):
 ps=[];fs=[];K=7
 for i in range(n):
  a=tau*i/n
  for j in range(K):
   b=tau*j/K;R=r+w*cos(b);q=[R*cos(a),R*sin(a),w*sin(b)]
   if axis==0:q=q[2:]+q[:2]
   if axis==1:q=[q[0],-q[2],q[1]]
   ps.append(tuple(p[l]+q[l] for l in range(3)))
   I=i*K;J=(i+1)%n*K;k=(j+1)%K
   fs.append((I+j,J+j,J+k,I+k))
 part(ps,fs,m,True)
def extrude(points,delta,m):
 n=len(points);pts=list(points)+[V(p)+V(delta) for p in points]
 face=tuple(range(n))
 if (V(pts[1])-V(pts[0])).cross(V(pts[2])-V(pts[1])).dot(V(delta))>0:face=face[::-1]
 fs=[face,tuple(x+n for x in reversed(face))]
 for i,a in enumerate(face):
  b=face[(i+1)%n];fs.append((b,a,a+n,b+n))
 part(pts,fs,m)
fonts={}
def text(s,p,w,h,m,angle=0,font='arialbd.ttf',depth=.01,edge=.002,spacing=1):
 if font not in fonts:fonts[font]=D.fonts.load(str(Path('C:/Windows/Fonts')/font))
 d=D.curves.new(s[:24],'FONT');d.body=s;d.font=fonts[font];d.align_x='CENTER';d.align_y='CENTER';d.space_character=spacing;d.resolution_u=9
 o=obj(s,d);d.materials.append(m)
 C.view_layer.update()
 if not o.dimensions.x or not o.dimensions.y:return o
 sx=w/o.dimensions.x;sy=h/o.dimensions.y
 cx=(o.bound_box[0][0]+o.bound_box[6][0])*.5;cy=(o.bound_box[0][1]+o.bound_box[6][1])*.5
 d.extrude=depth*.5;d.bevel_depth=edge/max(.001,sx,sy);d.bevel_resolution=2
 o.scale=(sx,sy,1)
 o.rotation_euler=(pi/2,0,angle)
 o.location=V(p)-V((cos(angle)*sx*cx,sin(angle)*sx*cx,sy*cy))
 return o
def light(n,p,c,power,size,target=None,shape='AREA',cone=45,blend=.5):
 l=D.lights.new(n,shape);l.color=rgb(c);l.energy=power
 o=obj(n,l,p)
 if shape=='AREA':
  if isinstance(size,tuple):l.shape='RECTANGLE';l.size,l.size_y=size
  else:l.shape='DISK';l.size=size
 else:l.shadow_soft_size=size
 if n in {'Audience wash','Passage wash','House entry','Tunnel downlight','Aisle guide','Seat spill','Side fill','Wing','Booth practical','Door spill','Fascia light','Porcelain arc','Gallery downlight','Ceiling bounce','Team portrait wash','Alumni fill','Landing fill','Ticket counter bounce','Lobby bounce','Portal','Retail bounce','Wardrobe fill','Makeup room diffuse'}:
  o.visible_glossy=False
 if shape=='SPOT':l.spot_size=radians(cone);l.spot_blend=blend
 if target:o.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
 return o
def spot(n,p,t,c,power,cone=42,blend=.56):
 return light(n,p,c,power,.09,t,'SPOT',cone,blend)
def point(n,p,c,power,r=.12):return light(n,p,c,power,r,shape='POINT')
ink=mat('Black steel','181820',.32,.55,noise=55)
jet=mat('Stage masks','0a0a0e',.83)
rubber=mat('Rubber','19171a',.69,noise=95)
silver=mat('Brushed aluminum','9a9691',.29,.8,noise=115)
brass=mat('Patina brass','b97a3a',.28,.72,noise=82)
white=mat('Warm ivory','f7efe4',.49,noise=65)
glass=alpha('Reflective glazing','6889a0',0,.22,.08)
bulb=lit('Tungsten filament','ffce7a',10)
pearl=lit('Frosted light','fff0d6',5)
red=lit('Rouge','ff3b68',3)
cyan=lit('Ice blue','69c9ff',4)
teal=lit('Exit lamp','27faa1',2)
sides=(-1,1)


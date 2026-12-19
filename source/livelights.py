"""Estimate stage lighting from a frontal feed or an independent set of LED movies.

Dimmers are an interpretation of camera RGB, never console data. Estimate and
subtract reflected LED light before solving for the lights above the apron.
The actual display material still lights the room and casts glossy rays in Cycles.
"""
from pathlib import Path
import math, sys, os, json
import numpy as np
from rigplan import CROWN,BARS,cue_points,END_U

# Position, aim, beam angle, edge, power, aperture. Scene space, metres.
# Each spot is attached to a stage bar. The first four pairs converge on
# separate parts of the deck; the fifth lights the cut-work instead of the floor.
def fixtures():
 for side in (-1,1):
  def side_light(name,pos,at,angle,blur,power,radius):
   return (name+(' L' if side<0 else ' R'),(side*pos[0],*pos[1:]),(side*at[0],*at[1:]),angle,blur,power,radius)
  yield side_light('Return',(6.22,23.18,9.13),(4.78,22.79,5.317),41,.79,470,.087)
  yield side_light('Apron',(4.42,21.56,10.15),(3.063,21.46,5.32),31,.7,640,.064)
  yield side_light('Pool',(2.89,23.12,8.99),(1.35,22.151,5.32),38,.875,490,.082)
  yield side_light('Foot',(4.84,18.643,10.32),(2.21,19.837,5.32),39,.85,731,.113)
  yield side_light('Back',(1.07,21.54,10.149),(2.484,23.76,5.32),44,.806,472,.083)
  yield side_light('Pier',(6.091,21.418,9.74),(4.098,23.982,6.781),37,.809,158,.23)
  yield side_light('Cove',(3.673,21.526,10.125),(2.075,24.018,8.613),61,.766,101,.164)
 yield 'Downstage',(0,18.647,10.379),(0,20.131,5.32),36,.87,580,.151
 yield 'Upstage',(0,23.104,9.125),(0,23.257,5.32),39,.89,410,.151
 yield 'Lintel',(0,21.541,10.186),(0,24.024,8.772),54,.78,93,.161
def rig(scene):
 import bpy
 from mathutils import Vector
 lights=[]
 for name,p,t,ang,fade,energy,r in fixtures():
  data=bpy.data.lights.new('Live · '+name,'SPOT')
  data.spot_size=math.radians(ang);data.spot_blend=fade
  data.energy=0;data.shadow_soft_size=r;data.color=(1,1,1)
  o=bpy.data.objects.new('Live · '+name,data)
  scene.collection.objects.link(o)
  o.location=(p[0],p[1]+scene.get("Hall Y",0),p[2]+scene.get("Hall Z",0))
  o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
  o.visible_glossy=False
  lights.append((data,energy))
 return lights

# Patches in a normalized 852 x 480 reference. Avoid the lift joints and the
# central path where performers tend to occlude the reflected screen.
def observations():
 a=[]
 for k,y in enumerate([312,328,346,365,387,410,430]):
  for i in range(16):
   x=51+i*50
   if k==6 and (i<3 or i>=13):continue
   a.append((x,y,17,5.2))
 for x in [181,673]:
  for y in [147,173,204,230,255,275]:
   a.append((x,y,6,8))
 for x in range(213,660,35):
  for y in [71,109]:
   a.append((x,y,13,3.4))
 return np.array(a,dtype=float)

def patch_grid(boxes,nx=7,ny=5):
 box=np.asarray(boxes)
 grid=np.stack(np.meshgrid(np.linspace(-1,1,nx),np.linspace(-1,1,ny)),axis=-1).reshape(1,-1,2)
 return (box[:,None,:2]+box[:,None,2:]*grid)/[852,480]
def sample(img,xy):
 h,w=img.shape[:2]
 loc=xy*[w,h]-.5
 lo=np.floor(loc).astype(np.int32)
 t=loc-lo
 x,y=lo[...,0].clip(0,w-2),lo[...,1].clip(0,h-2)
 fx,fy=t[...,0,None].astype('f4'),t[...,1,None].astype('f4')
 col=(img[y,x]*(1-fx)+img[y,x+1]*fx)*(1-fy)+(img[y+1,x]*(1-fx)+img[y+1,x+1]*fx)*fy
 return np.where(((xy<0)|(xy>1)).any(axis=-1)[...,None],0,col)
def ordered_mean(values):
 # Robustness against a small number of bright fixtures or stage decorations.
 n=values.shape[-2]
 k=n//6
 return np.sort(values,axis=-2)[...,k:n-k,:].mean(axis=-2)
def profile(img):
 return ordered_mean(sample(img,patch_grid(observations())))
def iso():
 return list(p[0] for p in fixtures())+['LED '+key for key in 'LCR']

def to_linear(c):
 return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def smooth(x,lo,hi):
 u=np.clip((x-lo)/(hi-lo),0.,1.)
 return u*u*(3.-2.*u)
def ungrade(c):
 # Approximate inverse of the projection look at the metered patches only.
 # Clipped highlights carry no reliable information about absolute flux.
 linear=to_linear(c)
 peak=linear.max(axis=-1,keepdims=True)
 linear*=np.where(peak>.76,(.52+.0576/np.maximum(.075,1.-peak))/np.maximum(peak,.04),1.)
 valley=linear.min(axis=-1,keepdims=True)
 return (linear+np.where(valley<.04,np.sqrt(valley*.16)-valley,.04))*2**.261
def world_to_video(q):
 import rectify
 flip=np.array([[1.,0,0],[0,-1.,1],[0,0,1.]])
 return flip@np.array(rectify.transform(q))@flip
def warp(t,xy):
 a=xy@t[:,:2].T+t[:,2]
 return a[...,:2]/a[...,2:3]
def nominal(q):
 # Calibrate using the central panel. Outside that plane extend the local
 # horizontal and vertical axes; projective extrapolation is unstable for
 # nearly edge-on frames. The center UV corners remain fully projective.
 import rectify
 def axes(quad):
  a,b,c,d=np.asarray(quad)
  dx=(b+c-a-d)*.5
  dy=(d+c-a-b)*.5
  # The measured central screen has a small slope. It is already
  # present in the reference probe coordinates.
  return np.vstack([np.array([dx,dy,(a+b+c+d)*.25]).T,[0.,0.,1.]])
 return axes(q)@np.linalg.inv(axes(rectify.normalized()['C']))
def control_points():
 points=[]
 for j in range(12):points.append((254.5+30.78*j,91,9,10.7))
 points.extend(cue_points())
 points.extend((x,54,10.3,10.) for x in END_U)
 return patch_grid(points,12,9)
def pickup(values):
 v=values.max(axis=-1,keepdims=True)
 w=v**3
 mean=(values*w).sum(-2)/np.maximum(w.sum(-2),.00001)
 # Brightest decile of the fixture, trimmed for isolated compression noise.
 hi=np.sort(values,axis=-2)[...,-9:-2,:].mean(axis=-2)
 shade=.48*mean+.52*hi
 return np.minimum(shade*1.18,1)*smooth(shade.max(axis=-1,keepdims=True),.081,.47)
def pigment(panels):
 # L/C/R : 20x48 linear patches. Automatic colour follow when no full
 # proscenium is visible, with less influence from black letterboxing.
 c=panels.mean(axis=1).reshape(3,12,-1,3).mean(axis=2)
 side=np.vstack((c[0,:6],c[2,6:]))
 def beam(x,level):
  v=np.sqrt(np.maximum(0,x))
  return np.minimum(1,v*1.41)*smooth(v.max(axis=-1,keepdims=True),.014,.246)*level
 headers=(.43*c[1]+.57*side)[np.rint(np.linspace(0,11,len(CROWN))).astype(int)]
 left_right=side[[0,2,3,5,6,8,9,11]]
 controls=np.vstack((beam(.9*c[1]+.1*side,.93),beam(headers,.74),beam(left_right,.49),beam(side[[0,1,2,8,9,10,11]],.655)))
 lamps=[]
 for i in range(2):
  w=c[2*i].mean(axis=0)
  local=np.mean(np.split(c[1],2)[i],axis=0)
  m=.72*w+.28*local
  lamps.extend([w*.37,m*.32,local*.21,m*.17,m*.21,w*.18,m*.24])
 local=c[1].mean(axis=0)
 lamps.extend([local*.11,local*.097,local*.17])
 return controls,np.clip(np.array(lamps),0,1)
class Meter:
 def __init__(self,channels,gain=2.7,mask_wings=False):
  self.gain=gain
  self.mask_wings=mask_wings
  rows,cols=np.meshgrid((np.arange(20)+.5)/20,(np.arange(48)+.5)/48,indexing='ij')
  self.patch=np.stack((cols,rows),axis=-1)
  if channels:
   xfm=nominal(channels['C'])
   self.frames=np.stack([warp(world_to_video(channels[ch]),self.patch) for ch in 'LCR'])
   self.control=warp(xfm,control_points())
   self.deck=warp(xfm,patch_grid(observations()))
   q=json.loads(Path(__file__).with_name('probes.json').read_text(encoding='utf8'))
   if q['channels']!=iso():raise ValueError('Probe layout incompatible')
   coeff=np.asarray(q['basis'])
   self.basis=coeff[:-3].transpose(1,0,2)
   self.base=np.asarray(q['base'])
   self.led=coeff[-3:].transpose(1,0,2)
   self.inside=np.mean(((self.deck>=0)&(self.deck<=1)).all(axis=-1),axis=1)[:,None]
   self.inside*=np.where(abs(observations()[:,0]-426)<47,.27,1.)[:,None]
   # The curtain and the front lip often obscure the very last strips.
   self.inside*=np.where(observations()[:,1]>423,.55,1.)[:,None]
 def estimate(self,img):
  # Robust nonnegative RGB solve. Huber reweighting limits the contribution
  # of e.g. an audience light, a piece of scenery or a moving silhouette.
  panels=to_linear(sample(img,self.frames))
  if self.mask_wings:panels[[0,2]]=0.
  led=(self.led*panels.mean(axis=(1,2))[None,:,:]).sum(axis=1)*(self.gain/2.7)
  target=ungrade(ordered_mean(sample(img,self.deck)))
  target=np.maximum(target-self.base-led,0.)
  control=pickup(sample(img,self.control))
  x=np.zeros((self.basis.shape[1],3))
  A=self.basis
  weight=self.inside.copy()
  for iteration in range(3):
   AA=np.einsum('nmc,nkc,nc->mkc',A,A,weight+np.zeros_like(target))
   b=np.einsum('nmc,nc->mc',A,target*weight)
   diag=AA[np.arange(len(x)),np.arange(len(x))]+.00125
   for _ in range(7):
    for k in range(len(x)):
     x[k]=np.maximum(0.,np.minimum(2.7,(b[k]-(AA[k]*x).sum(axis=0)+AA[k,k]*x[k])/diag[k]))
   error=np.abs((A*x[None,:,:]).sum(1)-target)
   weight=self.inside/np.maximum(1,error/(.023+target*.29))
  return control,x

class Feed:
 """Read exactly the same source frame as the Blender driver at output time t."""
 size=(896,504)
 def __init__(self,movie,start):
  import player,bpy
  img=movie.image
  _,self.fps,self.frames,_=player.source(bpy.path.abspath(img.filepath))
  self.path=bpy.path.abspath(img.filepath)
  self.start=round(start*self.fps)%self.frames
  self.at=None
  self.proc=None
 def close(self):
  if self.proc is not None:
   if self.proc.poll() is None:self.proc.terminate()
   self.proc.stdout.close()
   self.proc.wait()
   self.proc=None
 def open_at(self,index):
  import subprocess,imageio_ffmpeg
  self.close()
  self.at=index-1
  w,h=self.size
  cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-nostdin','-loglevel','error','-threads','2',
       '-ss',f'{index/self.fps:.9f}','-i',self.path,'-map','0:v:0','-vf',f'scale={w}:{h}:flags=area',
       '-fps_mode','passthrough','-pix_fmt','rgb24','-threads','1','-f','rawvideo','-']
  self.proc=subprocess.Popen(cmd,stdout=subprocess.PIPE)
 def read(self,t):
  idx=(math.floor(t*self.fps/24+.00001)+self.start)%self.frames
  if self.at is None or idx<self.at or idx>self.at+7:self.open_at(idx)
  w,h=self.size;n=w*h*3
  while self.at<idx:
   buf=self.proc.stdout.read(n)
   if len(buf)!=n:raise ValueError(f'Cannot decode {Path(self.path).name} at frame {idx}')
   self.at+=1
   self.pic=np.frombuffer(buf,'u1').reshape(h,w,3).astype('f4')/255.
  return self.pic
def lenses(scene):
 """Dim the physical fixtures individually, including the rotating side bars."""
 import bpy
 out=[bpy.data.materials[f'Marquee · RGB {i:02d}'] for i in range(12)]
 # Only the material slots get local copies. Neither the geometry nor
 # the pivot animation changes when a movie is loaded.
 lamps={o['Lamp address']:o for o in scene.objects if 'Lamp address' in o}
 count=len(CROWN)+2*len(BARS)
 if sorted(lamps) not in (list(range(count)),list(range(count+len(END_U)))):raise ValueError('Rig layout incompatible')
 for i in sorted(lamps):
  o=lamps[i]
  name='Header PARs' if i<len(CROWN) else 'Side ladder' if i<count else 'Rig white'
  slot=next(s for s in o.material_slots if s.material.name.startswith(name))
  mat=slot.material.copy()
  mat.name=f'Live · {name} {i+1:02d}'
  slot.link='OBJECT'
  slot.material=mat
  out.append(mat)
 result=[]
 for m in out:
  m.node_tree.animation_data_clear()
  m.cycles.emission_sampling='NONE'
  result.append(m.node_tree.nodes['Principled BSDF'].inputs)
 return result

def scenery(scene,flank=False,recording=False):
 # A frontal camera records the practical flats on top of the unlit side
 # displays at 04:30 in the Nov 5 recording. Project only the clean centre
 # while keeping the real occluders in 3D, including in oblique views.
 if recording:
  for key in 'LR':
   scene.objects['Video | '+key].active_material.node_tree.nodes['LED'].inputs[1].default_value=0.
 for obj in scene.objects:
  if obj.name.startswith('花 · 屏风 '):
   # Same local coordinates and lateral arrangement as the animated flats.
   obj.animation_data_clear()
   j=int(obj.name[-1])-1
   k=1 if '右' in obj.name else -1
   from stageplan import Z,PANELS
   if flank:x,y=PANELS[k][j][3:5];angle=.116*k
   else:x,y,angle=PANELS[k][j][-3:]
   obj.location=(k*x,y,Z)
   obj.rotation_euler=(0,0,angle)
   obj.hide_render=obj.hide_viewport=False
  elif flank and recording and obj.type=='LIGHT':
   # Narrow beams cannot be estimated reliably from our sampling patches.
   # Keep the fixed cue in stage coordinates, outside the replacement videos.
   value=obj.get('Opening W')
   if value==None and obj.name.startswith('花 · reflected red'):value=2.61
   if value!=None:
    obj.data.animation_data_clear()
    obj.data.energy=value
 if flank and recording:
  import bpy
  ins=bpy.data.materials['Bridge · frosted globes'].node_tree
  ins.animation_data_clear()
  b=ins.nodes['Principled BSDF'].inputs
  b['Emission Color'].default_value=(.534,.087,.343,1.)
  b['Emission Strength'].default_value=.337

class Playback:
 """One independent in-memory rig per render session, repeatable at any frame."""
 def __init__(self,s,mode,channels,gain,start,offsets):
  mute=bool(channels) and all(s.objects['Video | '+k].active_material.node_tree.nodes['LED'].inputs[1].default_value==0 for k in 'LR')
  self.s=s;self.meter=Meter(channels,gain,mute)
  self.opening=mute and any("Opening W" in o and o.data.energy>0 for o in s.objects if o.type=="LIGHT")
  self.lights=rig(s)
  self.controls=lenses(s)
  self.channels=channels
  self.feeds={}
  self.patches=[]
  self.balance=None
  for key,t in zip('LCR',offsets):
   if channels and key!='C':continue
   nodes=s.objects['Video | '+key].active_material.node_tree.nodes
   m=nodes['Movie']
   ident=(m.image.name,t)
   if ident not in self.feeds:self.feeds[ident]=Feed(m,start+t)
   if channels:continue
   u=nodes['Crop'].inputs
   points=self.meter.patch.copy()
   points[...,1]=1.-points[...,1]
   points=points*np.array(u[1].default_value[:2])+np.array(u[2].default_value[:2])
   points[...,1]=1.-points[...,1]
   self.patches.append((ident,points))
  self.measure=mode=='METER'
 def close(self):
  for src in self.feeds.values():src.close()
 def meter_at(self,t):
  frames={key:f.read(t) for key,f in self.feeds.items()}
  if self.measure:return self.meter.estimate(next(iter(frames.values())))
  if self.channels:
   panels=sample(next(iter(frames.values())),self.meter.frames)
   if self.meter.mask_wings:panels[[0,2]]=0.
  else:panels=np.stack([sample(frames[key],p) for key,p in self.patches])
  return pigment(to_linear(panels))
 def frame(self,t):
  # A two-frame blend limits compression noise. A resumed checkpoint gives
  # the same coefficients as rendering the whole sequence in order.
  prev=None
  if t and self.balance is not None and self.balance[0]==t-1:
   prev=self.balance[1]
  elif t:prev=self.meter_at(t-1)
  ctrl,lights=self.meter_at(t)
  self.balance=(t,(ctrl,lights))
  if prev is None:prev=(ctrl,lights)
  ctrl=.89*ctrl+.11*prev[0];lights=.84*lights+.16*prev[1]
  for j,(inputs,rgb) in enumerate(zip(self.controls,ctrl)):
   strength=2.46 if j<12 else 3.21
   c=to_linear(rgb)
   inputs['Base Color'].default_value=(*c,1)
   inputs['Emission Color'].default_value=(*c,1)
   inputs['Emission Strength'].default_value=strength
  if self.opening:
   # Avoid double-counting light from fixed specials on the platform.
   lights=lights.copy()
   lights[:14]*=np.tile([[.39,.126,.232],[.364,.077,.261],[.326,.114,.252],[.64,.145,.338],[.337,.193,.268],[.71,.457,.762],[.458,.342,.644]],(2,1))
   lights[14:]*=[[.831,.472,.684],[.571,.336,.612],[.659,.454,.687]]
  for (l,power),rgb in zip(self.lights,lights):
   peak=float(rgb.max())
   l.color=tuple(rgb/max(peak,.0001))
   l.energy=peak*power
  return ctrl,lights


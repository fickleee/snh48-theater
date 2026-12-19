"""Developed paper coordinates, in metres, and the short, intermittent feed.
Lengths are survey estimates, not stationery specifications. The outer face is
the original UV sheet. The reverse and cut edge have their own material indices.
"""
from math import pi,ceil
from functools import lru_cache
import numpy as np
from terminalplan import K
WIDTH=.075
LENGTH=.185
GAUGE=.000114
# Unrotated artwork coordinates in mm. The overprint is a true local UV crop.
INKBOX=(54.0,35.6,83.6,44.2)
NINE=(69.65,39.02)
INK_HEIGHT=3.62
NIP=K['portZ']+.001
SLOT=K['reach']+.00144
X=K['portX']
HELD=.1562
# After the photographed 145 mm pause a final feed reveals the 267, then
# leaves 8 mm in the mouth of the slot. That last short motion is staged.
FEED=((646,-.014),(651,.002),(655,.0355),(657,.049),(658,.04955),
      (661,.077),(665,.11085),(666,.11122),(669,.1328),(672,.148),
      (674,.15645),(675,.15590),(683,HELD),(692,HELD),(694,.162),(697,.177),(698,.17725),(701,.177),(712,.177))
# Use most of the vertices at the cut, the long edges and the exit curve.
# Spacing at a short edge is tens of microns. No decorative dotted seam is
# cut through the actual face: the 2026 public photographs do not show one.
def axis(length,n):
 end=np.array([0.,.000051,.000127,.000265,.00047])
 return np.r_[end,np.linspace(.00075,length-.00075,n),length-end[::-1]]
U=axis(WIDTH,143)
V=axis(LENGTH,147)
NX,NY=len(U),len(V)
@lru_cache(None)
def grid():
 uv=np.stack(np.meshgrid(U/WIDTH,V/LENGTH),axis=-1)
 start=np.arange(NY*NX).reshape(NY,NX)[:-1,:-1].reshape(-1,1)
 faces=(start+np.array([0,1,NX+1,NX])).astype('i')
 return uv.reshape(-1,2),faces
@lru_cache(None)
def profile(advance):
 # Integrate the sheet tangent along the arc, not the horizontal projection.
 # Reduce curvature continuously once gravity has brought the tip to the tray.
 s=np.linspace(0,.19,3801)
 t=np.clip(s/.156,0,1)
 pitch=.020*t+.391*(1-np.exp(-7*t))+.077*t*t
 pitch+=.034*np.exp(-((t-.31)/.24)**2)
 pitch[0]=0.
 def path(r):
  a=r*(pitch[:-1]+pitch[1:])*.5
  return np.r_[0.,np.cumsum(np.cos(a))*.00005],np.r_[0.,np.cumsum(np.sin(a))*.00005]
 low,high=0.,1.
 for _ in range(22):
  r=(low+high)/2
  y,z=path(r)
  if np.interp(advance,s,z)>NIP-.00252:high=r
  else:low=r
 y,z=path(low)
 return s,y,z,pitch*low
def surface(advance,u,v,fray=True):
 # u across stock and v from its leading edge in metres. At the nip the
 # path is exactly flat, midway between the two rows of rubber wheels.
 t=advance-v
 x=u-WIDTH*.5
 s,yy,zz,pitch=profile(advance)
 angle=np.interp(t,s,pitch)
 z=NIP-np.interp(t,s,zz)
 y=SLOT-np.interp(t,s,yy)-np.minimum(t,0.)
 damp=np.clip(t/.156,0,1)
 r=x/(WIDTH*.5)
 bow=(.00074*r*r+.00084*r)*damp**1.88
 x=x*(1-.00053*damp**2)+.00059*damp**2
 z=z+bow*np.cos(angle)
 y=y-bow*np.sin(angle)
 if fray:
  # Thermal roll cutter. A shallow scallop catches the rim light on turns.
  # The irregularity is fixed to the sheet rather than to world space.
  pr=2*pi*(u+.000021)/.00191
  t1=np.exp(-v/.00021)
  t2=np.exp((v-LENGTH)/.00021)
  ridge=(.000021*np.cos(pr)+.000016*np.sin(2.361*pr)+.000012*np.sin(3.41*pr))
  y=y+(t1-t2)*ridge+.000004*np.cos(pr+v*3500.)*np.exp(-np.minimum(u,WIDTH-u)/.00014)
  z=z+.000018*np.sin(.73*pr+.4)*(t1+t2)
  x=x+np.sin(v*6134.)*.000009*np.exp(-np.minimum(u,WIDTH-u)/.00018)
  x=x-np.sign(r)*.000083*np.exp(-np.minimum(u,WIDTH-u)/.000099)*(t1+t2)
 return np.stack(np.broadcast_arrays(X+x,y,z),axis=-1)
def shape(advance):
 return surface(advance,U[None,:],V[:,None]).reshape(-1,3).astype('f')
def print_axes(centre):
 """Position, outward normal, direction of text of a point in flat artwork."""
 v,u=centre
 d=.000025
 def p(x,y):return surface(HELD,y,x)
 a=p(v,u)
 w=p(v,u+d)-p(v,u-d)
 h=p(v+d,u)-p(v-d,u)
 n=np.cross(w,h)
 n/=np.linalg.norm(n);h/=np.linalg.norm(h)
 return [tuple(float(x)for x in v)for v in (a+n*GAUGE/2,n,h)]
def stages():
 # The nip is only 8 mm upstream of the free bend. Interpolating 35 mm
 # in one go would visibly pull the strip away from a guide mid-step.
 steps=[FEED[0]]
 for (a,x),(b,y) in zip(FEED,FEED[1:]):
  n=max(1,ceil(abs(y-x)/.0031))
  steps.extend((a+(b-a)*j/n,x+(y-x)*j/n)for j in range(1,n+1))
 return steps
def build_mesh(obj,materials):
 import bpy
 from bpy_extras.anim_utils import action_get_channelbag_for_slot
 uv,poly=grid()
 mesh=bpy.data.meshes.new('票纸 · 185 × 75 mm')
 mesh.from_pydata(shape(FEED[0][1]).tolist(),[],poly.tolist())
 mesh.update()
 for mat in materials:mesh.materials.append(mat)
 lyr=mesh.uv_layers.new(name='UVMap')
 lyr.data.foreach_set('uv',uv[poly.ravel()].astype('f').ravel())
 mesh.polygons.foreach_set('use_smooth',np.ones(len(poly),dtype=np.bool_))
 mesh.update()
 obj.data=mesh
 obj['Facsimile']='Decorative replica, no personal data or usable barcodes'
 obj['Material size']=[WIDTH,LENGTH,GAUGE]
 obj['Scale evidence']='Estimated from the feed on BV1C6J96VEDF and five held tickets. Gauge inferred.'
 obj['Grid']=[NY,NX]
 obj['Reference']='BV1C6J96VEDF / 07:55.828, 07:56.3, 08:32.8  ·  2026-10-03'
 obj['Performance']='NII / 肆时墟 / 2026-11-05 19:30 / 普通座票 118 / 8排9座'
 obj['Ticket stock']='B / 嘉兴路 267'
 obj.shape_key_add(name='Inside printer')
 stages0=stages()
 for j,(frame,advance) in enumerate(stages0[1:],1):
  key=obj.shape_key_add(name='Feed %06.2f mm'%(advance*1e3),from_mix=False)
  key.data.foreach_set('co',shape(advance).ravel())
  for t,val in [(stages0[j-1][0],0),(frame,1)]+([(stages0[j+1][0],0)]if j<len(stages0)-1 else []):
   key.value=val;key.keyframe_insert(data_path='value',frame=t)
 animation=mesh.shape_keys.animation_data
 for curve in action_get_channelbag_for_slot(animation.action,animation.action_slot).fcurves:
  for key in curve.keyframe_points:key.interpolation='LINEAR'
 for mod in list(obj.modifiers):
  if mod.type=='SOLIDIFY':obj.modifiers.remove(mod)
 thick=obj.modifiers.new('Paper stock 114 µm  /  estimated','SOLIDIFY')
 thick.thickness=GAUGE;thick.offset=0
 thick.material_offset=1;thick.material_offset_rim=2
 return obj


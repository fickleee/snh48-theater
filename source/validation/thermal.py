"""Check the evaluated paper on every frame, including the thickness, roll path
and hand-off to the second appearance. Blender standalone / bpy 5.2.
"""
from pathlib import Path
import sys,bpy,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from terminalplan import K
from ticket_stock import LENGTH,WIDTH,GAUGE,NIP,NY,NX,NINE,U,V,FEED
from bpy_extras.object_utils import world_to_camera_view as project
from mathutils import Vector
def positions(mesh):
 a=np.empty((len(mesh.vertices),3),dtype='f')
 mesh.vertices.foreach_get('co',a.ravel())
 return a.astype(float)
def check(file):
 bpy.ops.wm.open_mainfile(filepath=str(Path(file).resolve()),use_scripts=False)
 s=bpy.context.scene;views=bpy.context.view_layer
 ticket=next(o for o in s.objects if o.name.startswith('热敏票'))
 assert ticket.parent and ticket.parent.name.startswith('08.4')
 stub=s.objects['八排九座 · 票面回看']
 assert 'Ticket stock' in ticket and ticket['Ticket stock']==stub['Ticket stock']=='B / 嘉兴路 267'
 assert len(stub.data.materials)==3 and list(ticket.data.materials)==list(stub.data.materials)
 assert tuple(bpy.data.images['thermal.png'].size)==(3000,7400)
 assert tuple(bpy.data.images['seatline.png'].size)==(1978,6808)
 reach,ex,ey,portX,portZ=[K[k] for k in ('reach','eyeX','eyeY','portX','portZ')]
 d=bpy.context.evaluated_depsgraph_get()
 drums=[s.objects['送纸 · '+i+'胶辊']for i in ('上','下')]
 radius=drums[0]['Contact radius']
 guide=s.objects['观演护照 · Team NII 纪念章']
 data=[]
 for i in np.arange(646,701.01,.5):
  s.frame_set(int(i),subframe=i-int(i));views.update();t=ticket.evaluated_get(d)
  travel=np.interp(i,*zip(*FEED))-FEED[0][1]
  for sign,drum in zip((-1,1),drums):
   assert abs(travel-drum.rotation_euler.x*sign*radius)<.000002,(travel,drum.rotation_euler.x)
  p=positions(t.data)
  assert len(p)==2*NX*NY
  upper,lower=p.reshape(2,NY,NX,3)
  thick=np.linalg.norm(upper-lower,axis=-1)
  assert np.max(abs(thick-GAUGE))<.000001,(i,thick.min(),thick.max())
  mid=(upper+lower)*.5
  dy=np.linalg.norm(np.diff(mid,axis=0),axis=-1).sum(0)
  dx=np.linalg.norm(np.diff(mid,axis=1),axis=-1).sum(1)
  assert max(abs(dy-LENGTH))<.00068 and max(abs(dx-WIDTH))<.00036,(i,min(dy),max(dy),min(dx),max(dx))
  x,y,z=(p+np.array(t.location)).T
  aperture=(abs(x-ex)<.02666)&(abs(y-ey)<.028)
  slot=abs(y-reach)<.0045
  roll=(abs(y-reach-.0095)<.002)
  assert z.min()>.0019,(i,z.min())
  if aperture.any():assert z[aperture].min()>.00301,(i,z[aperture].min())
  if slot.any():
   assert np.max(np.abs(x[slot]-portX))<.0604
   assert np.max(np.abs(z[slot]-portZ))<.00771
  if roll.any():assert np.max(abs(z[roll]-NIP))<.00439-radius+.000001,(i,np.max(abs(z[roll]-NIP)))
  inner=(y>reach+.0181)&(y<reach+.212)
  assert not inner.any() or np.max(abs(z[inner]-NIP))<.0012
  if i%1==0:data.append([i,reach-y.min(),z.min(),dy.mean(),thick.mean()])
  if i==692:
   assert np.max(abs(positions(stub.data)-p))<1e-7
   matids=np.empty(len(t.data.polygons),'i')
   t.data.polygons.foreach_get('material_index',matids)
   assert np.array_equal(np.bincount(matids),[(NY-1)*(NX-1)]*2+[2*(NY+NX-2)]),np.bincount(matids)
   x9,y9=np.array(NINE)*.001
   a,b=np.searchsorted(V,x9)-1,np.searchsorted(U,y9)-1
   u,v=(y9-U[b])/(U[b+1]-U[b]),(x9-V[a])/(V[a+1]-V[a])
   pt=(upper[a,b]*(1-u)+upper[a,b+1]*u)*(1-v)+(upper[a+1,b]*(1-u)+upper[a+1,b+1]*u)*v
   normal=upper[a,b]-lower[a,b]
   assert normal[2]>.000085
 result=np.asarray(data)
 print('feed samples, max advance, min z, length, thickness',len(data),result[:,1].max(),result[:,2].min(),*result[:,3:].mean(0))
 assert result[0,1]<-.01 and .141<result[692-646,1]<.150
 assert .164<result[-1,1]<.172 and result[-1,1]<K['reach']
 for f,show in ((1388,False),(1389,True),(1416,True),(1417,False)):
  s.frame_set(f);views.update()
  assert guide.parent==stub and stub.hide_render==guide.hide_render==(not show)
 s.frame_set(1416);views.update()
 uv=project(s,s.camera,stub.matrix_world@Vector(pt))
 assert max(abs(uv.x-.5),abs(uv.y-.5))<.001 and abs(uv.z-s.camera.data.dof.focus_distance)<.00006,(uv,s.camera.data.dof.focus_distance)
 print('Digit centre on last frame',tuple(uv))
 print('PASS • printed sheet, reverse, rim, deck & reader clearance, nip, reprise')
if __name__=='__main__':check(sys.argv[1])


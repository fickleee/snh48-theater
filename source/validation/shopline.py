"""South-west-facing sign opposite the theatre, July 11 2026.
Use lower ends of the white fascia. Left endpoint is hidden in two frames.
This measures reprojection into the source shots, not an independent survey.
"""
import json,sys
from pathlib import Path
import numpy as np
from registration import data
from streetplan import EAST,SOUTH,W_X,W_CUT,S_Y,W_Y,sign_edges
from footprint import metres
REF=json.loads(Path(__file__).with_suffix('.json').read_text())
def project(mark,points):
 a=(np.asarray(points)-mark['center'])@np.array(mark['rotation']).T
 q=a[:,:2]/a[:,2:]
 return q*(1+data['k']*(q*q).sum(axis=1)[:,None])*data['focal_px']+data['center_px']
def err(edge):
 errors=[]
 for j,mark in REF.items():
  p=project(mark,edge)
  errors.extend([np.linalg.norm(p[i]-b) for i,b in enumerate(mark['landmarks']) if b])
 return np.array(errors)
def check():
 c=3.52
 before=[(22.092-.258/2**.5+s*.155/2**.5+(c if s>0 else 0),
    .766-.258/2**.5-s*.155/2**.5+(c if s<0 else 0),2.42) for s in [-1,1]]
 old,new=err(before),err(sign_edges())
 print('Fascia lower edge, n =',len(new))
 print('Median old / new and current max (px)',np.round([np.median(old),np.median(new),new.max()],2))
 assert np.median(new)<5 and new.max()<9
 # Graphic reading of the adjoining streets from the same rectified plan
 # as footprint.py. Indicator lines, not adjusted cadastral boundaries.
 for name,m,observed,original in [('north-east',EAST,metres(289,150)[0],22.092),
     ('south-east',SOUTH,metres(287,-167)[0],24.342),('south-west',W_X,metres(196,-184)[0],2.618)]:
  print(f'{name} wall x, map ~{observed:.1f}, before {original:.1f}, model {m:.1f} m')
  assert abs(m-observed)<.7
 assert abs(W_Y-S_Y)<.3
def mesh(project):
 import bpy
 bpy.ops.wm.open_mainfile(filepath=str(project.resolve()))
 s=bpy.context.scene
 def points(name):
  o=next(o for o in s.objects if o.name.startswith(name))
  res=np.empty(len(o.data.vertices)*3,dtype=np.float32)
  o.data.vertices.foreach_get('co',res)
  mat=np.array(o.matrix_world)
  return res.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
 p=points('东嘉兴饮食店')
 d=[np.min(np.linalg.norm(p-q,axis=1)) for q in sign_edges()]
 print('Sign to actual mesh, mm',np.round(np.array(d)*1000,4))
 assert max(d)<1.e-4,d
 q=points('嘉兴路南侧  ·  斜角')
 # Check the two ends of the actual corner. The rear parapet and
 # projecting window sills further down the lane cross this wall plane.
 for p0 in [(W_X,W_Y-W_CUT,.067),(W_X-W_CUT,W_Y,.067)]:
  assert np.min(np.linalg.norm(q-p0,axis=1))<1e-4,p0
 assert 'crossStreet' in s.objects and 'tablet' in s.objects
 # An inspection camera must not look through the trees or through a
 # temporary stack on the adjoining lot. Use the full candidate stair.
 from mathutils import Vector
 from mathutils.bvhtree import BVHTree
 q=points('西侧外梯  /  标高')
 lo,hi=q.min(0),q.max(0)
 scale=np.array([.035,.045,0.])
 for kind in ('覆布','临时堆料'):
  vertices=points('瑞康里  ·  '+kind)
  intrude=np.all((vertices>=lo-scale)&(vertices<=hi+scale),axis=1)
  assert not intrude.any(),(kind,int(intrude.sum()))
 o=s.objects['westAngle'];eye=o.matrix_world.translation
 focus=[Vector((lo[0],(hi[1]-lo[1])*t+lo[1],hi[2]+.32-t*(hi[2]-lo[2]))) for t in np.linspace(.06,.95,12)]
 trees={}
 for tree in s.objects:
  if tree.type!='MESH' or not tree.name.startswith('Plane tree') or (tree.matrix_world.translation-eye).length>26:continue
  k=tree.data.as_pointer()
  if k not in trees:trees[k]=BVHTree.FromPolygons([v.co for v in tree.data.vertices],[tuple(p.vertices) for p in tree.data.polygons])
  inverse=tree.matrix_world.inverted()
  for x in focus:
   v=inverse@eye
   delta=inverse@x-v
   assert not trees[k].ray_cast(v,delta.normalized(),delta.length)[0],tree.name
 print('West study: adjacent lot clear and reference view unobstructed by foliage')
if __name__=='__main__':
 check()
 if len(sys.argv)>1:mesh(Path(sys.argv[1]))


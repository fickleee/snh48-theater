"""Rebuild the physical ticket inside a packed StarDream master.
Input, output and texture directory are explicit so that editing a .blend
open in the UI is never necessary. The two sides are kept fully editable.
"""
from pathlib import Path
import os,sys,bpy,numpy as np
from mathutils import Vector
from ticket_stock import build_mesh,K,WIDTH,LENGTH,GAUGE
from ticket_material import papers,channel,spill,rollers
import matchcut
def clear_passage(ob,guide):
 # Recreate only the interior box, leaving every other face and its material.
 old=ob.data
 verts=np.array([v.co[:] for v in old.vertices])
 cuboids=channel(guide)
 x,y,_,w,l,_=cuboids[0]
 centre=K['portZ'] if guide else .082
 height=K['portH'] if guide else .211
 ids=np.where((np.abs(abs(verts-[x,y,centre])-[w/2,l/2,height/2])<2e-6).all(axis=1))[0]
 if len(ids)==0:
  assert ob.get('Passage'),ob.name
  return
 assert len(ids)==8,(ob.name,len(ids))
 keep=set(ids.tolist());new=[tuple(q)for i,q in enumerate(verts)if i not in keep]
 numbering={u:i for i,u in enumerate(j for j in range(len(verts))if j not in keep)}
 faces=[];indices=[];smooth=[];parts=[]
 for poly in old.polygons:
  vi=list(poly.vertices)
  if keep.intersection(vi):
   assert set(vi)<=keep
   parts.append(poly.material_index)
  else:
   faces.append(tuple(numbering[i]for i in vi))
   indices.append(poly.material_index);smooth.append(poly.use_smooth)
 assert len(parts)==6 and len(set(parts))==1
 for x,y,z,w,l,h in cuboids:
  n=len(new)
  new.extend((x+a*w/2,y+b*l/2,z+d*h/2)for d in (-1,1)for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)))
  for face in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
   faces.append(tuple(n+i for i in face));indices.append(parts[0]);smooth.append(False)
 name=old.name
 out=bpy.data.meshes.new(name+' • feed')
 out.from_pydata(new,[],faces)
 for m in old.materials:out.materials.append(m)
 out.polygons.foreach_set('material_index',np.array(indices,dtype='i'))
 out.polygons.foreach_set('use_smooth',np.array(smooth,dtype=np.bool_))
 out.update()
 ob.data=out;ob['Passage']=True
 if not old.users:bpy.data.meshes.remove(old)
 out.name=name
def apply(folder):
 sc=bpy.context.scene;db=bpy.data
 sc.frame_set(1)
 piece=next(o for o in sc.objects if o.name.startswith('热敏票'))
 stub=sc.objects['八排九座 · 票面回看']
 old=(piece.data,stub.data)
 oldmat=set(old[0].materials);oldimages={n.image for m in oldmat for n in m.node_tree.nodes if n.type=='TEX_IMAGE'}
 assert piece.parent and 'Right' in piece.parent.name
 for key,guide in [('柜体 · 喉部',False),('打印机  /  Feed',True)]:
  items=[o for o in sc.objects if o.name.startswith(key)]
  assert len(items)==2,(key,len(items))
  for ob in items:clear_passage(ob,guide)
 rollers(next(o for o in piece.parent.children if o.name.startswith('打印机  /  Feed')))
 mats=papers(folder)
 build_mesh(piece,mats)
 if not any(o.name.startswith('出票口 · 反射光')for o in sc.objects):spill(piece)
 sc.frame_set(692)
 bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
 stub.data=bpy.data.meshes.new_from_object(piece.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
 stub.matrix_world=piece.matrix_world.copy()
 stub.location+=Vector(matchcut.DRIFT)
 stub['Print geometry']=piece.name;stub['Ticket stock']=piece['Ticket stock']
 for mesh in old:
  assert not mesh.users,mesh.name
  db.meshes.remove(mesh)
 stub.data.name=stub.name
 for m in oldmat:
  if not m.users:db.materials.remove(m)
 for img in oldimages:
  if not img.users:db.images.remove(img)
 for node in mats[0].node_tree.nodes:
  if node.type=='TEX_IMAGE':
   image=node.image;name=Path(image.filepath).name
   image.name=name;image.pack();assert image.packed_file
   image.filepath='//textures/boxoffice/'+name
   for part in image.packed_files:part.filepath=image.filepath
 from ticket_album import add
 book=add(stub,folder)
 book.pack()
 book.filepath='//textures/boxoffice/impression.png'
 for part in book.packed_files:part.filepath=book.filepath
 for a,b,title in ((637,714,'票根'),(1389,1416,'票上的九')):
  camera=next(m.camera for m in sc.timeline_markers if m.frame==a)
  assert camera.name.endswith(title)
  matchcut.key(camera,title,a,b)
 # The doorway move begins on the final ray and lens of the ticket camera.
 # Re-key its dependency too, preserving the original sampling cadence.
 from sequence import camera as at,span
 a,b=span(6)
 c=next(m.camera for m in sc.timeline_markers if m.frame==a)
 prev=None
 for frame in [*range(a,b,5),b]:
  p,q,lens,_=at(6,(frame-a)/(b-a),bulbs=True)
  quat=(Vector(q)-Vector(p)).to_track_quat('-Z','Y')
  rot=quat.to_euler('XYZ',prev) if prev else quat.to_euler()
  c.location=p;c.rotation_euler=rot;prev=rot
  c.keyframe_insert(data_path='location',frame=frame)
  c.keyframe_insert(data_path='rotation_euler',frame=frame)
  c.data.lens=lens;c.data.keyframe_insert(data_path='lens',frame=frame)
 sc.frame_set(1);bpy.context.view_layer.update()
 assert db.images.get('seatline.png') and db.images.get('thermal.png')
 print('Paper',len(piece.data.vertices),len(stub.data.vertices),WIDTH,LENGTH,GAUGE,flush=True)
 print('Reprise',tuple(stub.location),matchcut.REPRISE,flush=True)
 return sc
def save(src,target,folder):
 src,target=Path(src).resolve(),Path(target).resolve()
 assert src!=target
 bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False)
 sc=apply(Path(folder))
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(target),relative_remap=False,compress=True)
 assert target.stat().st_size>1e8
 print('Saved',target,flush=True)
if __name__=='__main__':save(*sys.argv[1:])


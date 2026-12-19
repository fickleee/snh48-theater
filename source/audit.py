"""Headless delivery checks. With --extract, restore original texture files from the .blend."""
from pathlib import Path
import sys, os, argparse, json, hashlib, math
import bpy
from shots import places
from sequence import span,CUTS,camera
from stageplan import seat_arc
from mathutils import Vector
def check(path,folder=None,detail=False):
 path=Path(path).resolve()
 bpy.ops.wm.open_mainfile(filepath=str(path))
 s=bpy.context.scene
 data=bpy.data
 props=[o for o in s.objects if 'Row' in o and 'Number' in o]
 seats={(int(o['Row']),int(o['Number'])) for o in props}
 assert len(seats)==len(props)==240
 assert seats=={(r,n) for r in range(1,11) for n in range(1,25)}
 for o in props:
  n=int(o['Number']);r=int(o['Row'])
  assert (o.location.x>0)==bool(n%2)
  x=(1.649+((n-1)//2)*.537)*(1 if n%2 else -1)
  dy,yaw=seat_arc(r-1,x)
  assert abs(o.location.x-x)<.001
  assert abs(o.location.y-(14.003-.89*(r-1)+dy))<.003
  assert abs(o.rotation_euler.z-yaw)<.0001
 roster=json.loads(Path(__file__).with_name('roster.json').read_text(encoding='utf8'))
 names=[n for rows in roster.values() for n,_ in rows]
 panels=[o['Display'] for o in s.objects if 'Display' in o]
 assert sorted(names)==sorted(panels)
 assert len(roster['graduates'])==26 and len(panels)==94
 faces={o['Display']:o for o in s.objects if 'Display' in o}
 for group,entries in roster.items():
  for member,sid in entries:
   o=faces[member]
   prints={n.image.name for m in o.data.materials if m and m.node_tree
           for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image}
   assert 'zp_'+sid+'.jpg' in prints,(group,member,prints)
 left,right=[faces[n].matrix_world.translation for n in ('姜杉','沈小爱')]
 assert abs(left.z-right.z)<.005 and abs(left.x-right.x-1.620)<.005,(left,right)
 assert s.frame_start==1 and s.frame_end==2160 and s.render.fps==24
 assert len(s.timeline_markers)==len(CUTS)
 for i,shot in enumerate(CUTS):
  a,b=span(i)
  marker=next(m for m in s.timeline_markers if m.frame==a)
  for f in (a,(a+b)//2,b):
   s.frame_set(f)
   assert s.camera==marker.camera,(f,marker.name,s.camera)
   p,q,mm,_=camera(i,(f-a)/(b-a))
   assert (Vector(p)-s.camera.location).length<.033,(f,p,s.camera.location)
   assert abs(s.camera.data.lens-mm)<.079,(f,s.camera.name,s.camera.data.lens,mm)
 # Two adjacent chapter markers share one moving camera. There must be no
 # visible discontinuity, including the shutter interval across the join.
 if detail:
  from validation.wallfit import check_scene
  check_scene(s,roster)
  # A web ticket was once mounted in the unlit street bay.
  assert 'Performance calendar' not in s.objects
  assert 'snNov5.jpg' not in data.images
  assert data.materials.get('Harbin · night reflection') is not None
  souvenir=s.objects['12.2 · Team HII · Another Season']
  assert souvenir.get('Artwork')=='https://m.48.cn/tickets/item/8594'
  assert souvenir.users_collection[0].name.startswith('04b')
  images=[node.image for m in souvenir.data.materials for node in m.node_tree.nodes if node.type=='TEX_IMAGE']
  ticket_image,=images
  assert ticket_image.name==souvenir['Print source']
  assert hashlib.sha256(ticket_image.packed_file.data).hexdigest()=='e3f31c9d2d357b6d47f91738bda632078c898c3e6d891294050d4a1532db62e1'
  assert tuple(ticket_image.size)==(1000,1000) and ticket_image.packed_file
  assert abs(souvenir.dimensions[0]-souvenir.dimensions[2])<.0001
  for name in ('Harbin Rd · TOP 1','Harbin Rd · TOP 2 · 3'):
   mesh=s.objects[name].data
   assert 0<mesh.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value<.75
   assert mesh.uv_layers.active.name=='Paper' and mesh.uv_layers['Paper'].active_render
   assert len(mesh.color_attributes['Diffuse samples'].data)==len(mesh.vertices)
  # Check both sides of the 9 cut. The row is fixed by physical seat
  # positions rather than a relabelled number plate.
  import matchcut
  from seating import locations
  from datum import house
  from bpy_extras.object_utils import world_to_camera_view
  ninth=Vector(house(matchcut.PLATE))
  assert matchcut.ROW==8 and matchcut.SEAT==9
  assert any('八排九座' in o.name and '热敏票' in o.name for o in s.objects)
  for f,visible in [(714,False),(1388,False),(1389,True),(1416,True),(1417,False)]:
   s.frame_set(f)
   assert s.objects['八排九座 · 票面回看'].hide_render!=visible
  s.frame_set(1417)
  cam=s.camera
  uv=world_to_camera_view(s,cam,ninth)
  assert abs(uv.x-.5)+abs(uv.y-.5)<.002 and abs(uv.z-cam.data.dof.focus_distance)<.002,uv
  seat=locations()['r0809']
  for f in (1514,1542,1584):
   s.frame_set(f)
   q=s.camera.matrix_world.to_quaternion()@Vector((0,0,-1))
   assert (Vector(seat['pos'])-s.camera.location).length<.0005
   assert abs(math.atan2(q.x,q.y)-seat['yaw'])<.001 and abs(math.asin(q.z)-seat['pitch'])<.001
  print('Row 8 seat 9, macro, eye point and stage axis verified')
  track=[]
  for f in range(1263,1269):
   s.frame_set(f)
   c=s.camera
   track.append((c.matrix_world.translation.copy(),c.matrix_world.to_quaternion(),float(c.data.lens)))
  travel=[(b[0]-a[0]).length for a,b in zip(track,track[1:])]
  assert max(travel)<.102 and min(travel)>.057 and max(travel)-min(travel)<.001,travel
  for a,b in zip(track,track[1:]):
   assert a[1].rotation_difference(b[1]).angle<.004
   assert 0<b[2]-a[2]<.043
  print('Continuous auditorium approach, mm/frame',[round(d*1e3,3) for d in travel])
 for n,(p,q,mm) in places.items():
  assert n in s.objects and (Vector(p)-s.objects[n].location).length<.004,n
 # The main hall leaves open outwards. The printed sheets move with the right leaf.
 from datum import RETURN_JAMB,LEAF_DEGREES,STAIR_X,UPPER
 left,right=sorted([o for o in s.objects if 'Additional opening degrees' in o],key=lambda o:o.location.x)
 for f in [1,1268,1395,1520,1897,2040,2159]:
  s.frame_set(f)
  for k,leaf in [(-1,left),(1,right)]:
   target=-90*k if 1520<=f<=2040 else LEAF_DEGREES[k]
   assert abs(math.degrees(leaf.rotation_euler.z)-target)<.01,(leaf.name,f)
 s.frame_set(1268)
 for k,leaf in [(-1,left),(1,right)]:
  assert abs(math.degrees(leaf.rotation_euler.z)-LEAF_DEGREES[k])<.01
  assert k*(leaf.matrix_world@Vector((0,-.82,1))).x>1.44
 papers=[o for o in s.objects if o.name.startswith('右门公示牌')]
 assert len(papers)==2 and all(o.parent==right for o in papers)
 # Cast through the auxiliary opening and on either side. A second coincident
 # wall used to close it even after the visible facing had been cut.
 y0,y1,h=RETURN_JAMB
 dg=bpy.context.evaluated_depsgraph_get()
 for y,z,opening in [((y0+y1)/2,.7,True),(y1-.11,h-.09,True),(y0-.07,.83,False),(y1+.08,.8,False),((y0+y1)/2,h+.11,False)]:
  hit,pt,_,_,body,_=s.ray_cast(dg,(STAIR_X+.22,y,UPPER+z),(-1,0,0),distance=1.4)
  assert hit and ((STAIR_X-pt.x>.42)==opening),(y,z,body,pt)
 print('Return aperture, door angles and noticeboard hierarchy verified')
 # Visibility boundaries for programme cues at the exact page joins.
 active=[o for o in s.objects if 'Frame start' in o]
 assert len(active)==10
 for f in (1,919,1079,1080,1239,1240,1514,1515,1560,1561,1632,1633,1704,1705,1776,1777,1848,1849,1920,1921,2043,2064,2091,2110,2140,2160):
  s.frame_set(f)
  vis=[o for o in active if not o.hide_render]
  assert len(vis)==(2 if 1561<=f<=1920 else 0),f
  assert all(int(o['Frame start'])<=f<=int(o['Frame end']) for o in vis)
  assert (not s.objects['待场  /  MC'].hide_render)==(918<=f<=1514 or 2091<=f<=2140)
  screens=[o for o in s.objects if o.name.startswith('花 · 屏风') and not o.hide_render]
  assert len(screens)==(8 if 914<=f<=1933 else 0)
  if screens:assert all(.08<o['Openwork area']<.77 for o in screens)
  assert (not s.objects['肆时墟 · 中屏'].hide_render)==(2044<=f<=2080)
  assert (not s.objects['48Hz  ·  School radio'].hide_render)==(2091<=f<=2140)
 for k in 'LCR':
  o=data.objects['Video | '+k]
  assert o.hide_render and o.active_material.node_tree.nodes.get('Movie')
 s.frame_set(2161)
 assert all(not data.objects['Video | '+k].hide_render for k in 'LCR')
 assert not data.objects['放映 · 中屏箱体'].hide_render
 assert data.texts.get('三屏放映.py')
 s.frame_set(1)
 textures={};total=0
 for im in data.images:
  if im.source=='FILE':
   name=im.filepath.replace(chr(92),'/').removeprefix('//textures/')
   assert name and ':' not in name and not Path(name).is_absolute() and '..' not in Path(name).parts,name
   assert im.packed_file and im.filepath.replace(chr(92),'/')=='//textures/'+name,im.filepath
   assert all(q.filepath.replace(chr(92),'/')=='//textures/'+name for q in im.packed_files)
   raw=im.packed_file.data
   assert len(raw)>100,(name,len(raw))
   sha=hashlib.sha256(raw).hexdigest()
   if name in textures:assert textures[name]==sha,name
   textures[name]=sha;total+=len(raw)
   if folder:
    out=folder/name
    assert out.resolve().is_relative_to(folder.resolve())
    out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists():
     assert hashlib.sha256(out.read_bytes()).hexdigest()==sha,'Destination has different content: '+str(out)
    else:out.write_bytes(raw)
 assert len(textures)>125
 if detail:
  assert {x for x in textures if x.startswith('boxoffice/')}=={'boxoffice/'+t+'.png' for t in ('thermal','seatline','impression','notice','touch0','touch1','touch2','touch3')}
  for x in ['walkUp','crossing','followDoor','bulbOrbit']:
   assert s.objects[x].type=='CAMERA'
  assert len([o for o in s.objects if 'Sighting' in o])==8
  for j in range(4):
   key=f'foyer/strip{j}.png'
   assert key in textures and s.objects[f'Foyer • strip {j}']['Print source']==key
  # The former pedestal occupied the corrected path through to the cafe.
  for key in ('10.21 · 门槛旁伞袋机','10.22 · 寄存间','10.12 · 咖啡台与显示器','08.6  ·  唱片档案'):
   assert len([o for o in s.objects if o.name.startswith(key)])==1,key
  assert len([o for o in s.objects if o.name.startswith('10.23 · 寄存柜')])>=2
  sign=s.objects['LOCKER ROOM']
  assert sign.type=='MESH' and 'BV1xptg6LE5x' in sign['Reference']
  assert sign.location.x>6.12 and 13.3<sign.location.y<15.9
  assert not any(o.name.partition('.')[0]=='安全出口' and o.location.x>6.1
                 and 13.3<o.location.y<15.9 and o.location.z<3.5 for o in s.objects)
  marker=next(o for o in s.objects if o.name.startswith('10.22 · 柜顶吊牌'))
  assert max(v.co.x for v in marker.data.vertices)<5.3
  drapes=[o for o in s.objects if o.name.startswith('10.20 · 玻璃门内侧竖帘')]
  assert len(drapes)==2 and all(o.data.shape_keys.key_blocks['合帘'].value==1 for o in drapes)
  assert all(s.objects[key].type=='CAMERA' for key in ('sleeves','album'))
  assert len([o for o in s.objects if o.name.startswith('超级 VIP  ·')])==3
  assert len([o for o in s.objects if 'Public angle' in o])==8
  book=json.loads(Path(__file__).with_name('releases.json').read_text(encoding='utf8'))['cases']
  labels={o.get('Disc'):o for o in s.objects if 'Disc' in o}
  assert len(book)==45 and set(labels)==set(book)
  assert len([o for o in s.objects if o.name.startswith('唱片封套 ')])==len(book)
  for key,item in book.items():
   o=labels[key]
   assert o['Recording']==item['title'] and o['Print source']==item['disc']
   assert o.data.uv_layers.get('Pressing') and len(o.data.polygons)==80
   assert item['disc'] in textures and item['sleeve'] in textures
  # This orthographic view starts behind the jamb. Check the full outline of each jacket.
  archive_camera=s.objects['sleeves']
  assert archive_camera.data.type=='ORTHO'
  from bpy_extras.object_utils import world_to_camera_view
  for jacket in (o for o in s.objects if o.name.startswith('唱片封套 ')):
   for co in jacket.bound_box:
    pos=world_to_camera_view(s,archive_camera,jacket.matrix_world@Vector(co))
    assert .012<pos.x<.988 and .012<pos.y<.988 and .36<pos.z<.54,(jacket.name,pos)
  print('Verified framing, sleeves, printed semicircles and sources',len(book))
  from fired import uv
  import numpy as np
  entry=next(o for o in s.objects if o.name.startswith('Level entrance |'))
  assert entry['Clay faces']==66 and entry['Entry bricks']>2000
  d=entry.data
  layer=d.uv_layers[uv]
  uvdata=np.empty((len(d.loops),2),np.float32)
  layer.data.foreach_get('uv',uvdata.ravel())
  assert np.isfinite(uvdata).all()
  clay=np.array([m.name.startswith('Clay ') for m in d.materials])
  mats=np.empty(len(d.polygons),np.int32);idx=mats.copy()
  d.polygons.foreach_get('material_index',mats);d.polygons.foreach_get('loop_start',idx)
  assert clay.sum()==13
  assert np.all(np.abs(uvdata[idx[clay[mats]]]).sum(1)>0)
  print('UV checked',entry['Entry bricks'],'individual bricks')
  from traverse import WALK,SHOP
  for cam,knots in [('upstairs',WALK),('coffee',SHOP)]:
   assert tuple(s.objects[cam]['Take range'])==(knots[0][0],knots[-1][0])
  configs=json.loads(Path(__file__).with_name('surfaces.json').read_text(encoding='utf8'))
  scans={n.split('/')[-1]:im for im in data.images if (n:=im.filepath.replace(chr(92),'/')).split('/')[-1] in configs}
  for n,im in scans.items():
   assert im.packed_file.size==configs[n]['size'],n
   assert hashlib.md5(im.packed_file.data).hexdigest()==configs[n]['md5'],n
  assert len(scans)>=30,len(scans)
  print('Verified high-resolution maps',len(scans),'of',len(configs))
 assert not [o.name for o in s.objects if o.type=='FONT'],'unconverted font objects'
 assert not [l for l in data.libraries if l.filepath]
 print(json.dumps(dict(objects=len(s.objects),meshes=len(data.meshes),vertices=sum(len(d.vertices) for d in data.meshes),
       polygons=sum(len(d.polygons) for d in data.meshes),materials=len(data.materials),textures=len(textures),packed_bytes=total,
       seats=len(seats),labels=len(panels),cameras=len(data.cameras),frames=s.frame_end,shots=len(CUTS)),indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('file',type=Path,nargs='?',default=Path(__file__).resolve().parents[1]/'StarDream.blend')
 p.add_argument('--extract',type=Path)
 p.add_argument('--detail',action='store_true')
 a=p.parse_args()
 check(a.file,a.extract,a.detail)

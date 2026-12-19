"""Paper, reverse, cut edge and the interior path of the theatre ticket.
Applies equally to a fresh Blender build and an in-place mesh replacement.
"""
import bpy
from ticket_stock import K,WIDTH,LENGTH,INKBOX,NIP
def colour(c):
 return (*[((int(c[a:a+2],16)/255+.055)/1.055)**2.4 for a in (0,2,4)],1.)
def papers(folder):
 front,seat=(bpy.data.images.load(str(folder/name),check_existing=False)for name in ('thermal.png','seatline.png'))
 def paper(title,side):
  m=bpy.data.materials.new(title)
  m.use_nodes=True;m.diffuse_color=colour('f5e3e1' if side==0 else 'f2dedd')
  nt=m.node_tree
  wire=nt.links.new
  def node(typ,x,y,label=None):
   n=nt.nodes.new('ShaderNode'+typ);n.location=(x,y)
   if label:n.label=label
   return n
  out=nt.nodes.get('Material Output');out.location=(1230,180)
  ps=nt.nodes.get('Principled BSDF');ps.location=(715,180)
  ps.inputs['Specular IOR Level'].default_value=.31
  ps.inputs['Sheen Weight'].default_value=.026
  ps.inputs['Sheen Roughness'].default_value=.718
  ps.inputs['Base Color'].default_value=colour('f9edef')
  uv=node('TexCoord',-1720,10)
  def scale(x,y,label,values):
   s=node('VectorMath',x,y,label);s.operation='MULTIPLY'
   s.inputs[1].default_value=values;wire(uv.outputs['UV'],s.inputs[0]);return s
  def field(x,y,value,label):
   mult=scale(x-224,y,label,value)
   n=node('TexNoise',x,y)
   n.inputs['Scale'].default_value=1.;n.inputs['Detail'].default_value=2.2
   n.inputs['Roughness'].default_value=.581;wire(mult.outputs[0],n.inputs[0])
   return n.outputs[0]
  # Real-world scales of 0.05 to 0.33 mm. Coordinates follow the rolled sheet.
  fiber=field(-1110,-333,(75*21.3,185*3.23,1),'Long fibres')
  tooth=field(-1110,-690,(75*12.7,185*12.7,1),'Pressed stock')
  grain=node('MixRGB',-793,-432);grain.inputs[0].default_value=.664
  wire(fiber,grain.inputs[1]);wire(tooth,grain.inputs[2])
  emboss=node('Bump',317,-373,'Fibre relief  /  µm')
  emboss.inputs['Strength'].default_value=.304 if side<2 else .443
  emboss.inputs['Distance'].default_value=.0000105 if side<2 else .000018
  wire(grain.outputs[0],emboss.inputs['Height']);wire(emboss.outputs[0],ps.inputs['Normal'])
  if side==2:
   ps.inputs['Roughness'].default_value=.749
   return m
  photo=node('TexImage',-1080,815,'嘉兴路 267  /  7400 × 3000')
  photo.image=front;photo.extension='EXTEND';photo.interpolation='Cubic'
  wire(uv.outputs['UV'],photo.inputs[0])
  dx,dy,X,Y=INKBOX
  win=scale(-1401,388,'Seat overprint  /  millimetres',(1000*WIDTH/(Y-dy),1000*LENGTH/(X-dx),1))
  win.operation='MULTIPLY_ADD'
  win.inputs[2].default_value=(-dy/(Y-dy),-dx/(X-dx),0)
  ink=node('TexImage',-1060,411,'8 排 9 座  /  6808 × 1978')
  ink.image=seat;ink.extension='CLIP';ink.interpolation='Cubic';wire(win.outputs[0],ink.inputs[0])
  composite=node('MixRGB',-608,542,'Overprint')
  wire(ink.outputs[1],composite.inputs[0]);wire(photo.outputs[0],composite.inputs[1])
  composite.inputs[2].default_value=colour('211b21')
  tone=composite.outputs[0]
  if side==1:
   # Subtle show-through, no invented design on the unphotographed reverse.
   tint=node('MixRGB',-288,632,'Show-through')
   tint.inputs[0].default_value=.048;tint.inputs[1].default_value=colour('eddbd9')
   wire(tone,tint.inputs[2]);tone=tint.outputs[0]
  dye=node('MapRange',-215,79,'Fine mottling')
  dye.inputs['To Min'].default_value=.914;dye.inputs['To Max'].default_value=1.065
  wire(grain.outputs[0],dye.inputs[0])
  mul=node('MixRGB',81,489);mul.blend_type='MULTIPLY';mul.inputs[0].default_value=1.
  wire(tone,mul.inputs[1]);wire(dye.outputs[0],mul.inputs[2])
  wire(mul.outputs[0],ps.inputs['Base Color'])
  gloss=node('MapRange',109,193,'Paper matte, dense type slightly smoother')
  gloss.inputs['To Min'].default_value=.402;gloss.inputs['To Max'].default_value=.653
  wire(mul.outputs[0],gloss.inputs[0]);wire(gloss.outputs[0],ps.inputs['Roughness'])
  trans=node('BsdfTranslucent',726,476)
  wire(mul.outputs[0],trans.inputs['Color'])
  combo=node('MixShader',994,232,'Light through paper')
  combo.inputs[0].default_value=.189
  wire(ps.outputs[0],combo.inputs[1]);wire(trans.outputs[0],combo.inputs[2])
  wire(combo.outputs[0],out.inputs[0])
  return m
 return [paper(n,i)for i,n in enumerate(('B · 热敏正面  /  嘉兴路 267','B · 浅粉纸背  /  Show-through','B · 纸芯  /  Cut edge'))]
def channel(guide):
 # Split the two original solid volumes at the paper plane, retaining their
 # outside silhouettes. The side walls of the casing stay clear of the roll.
 if guide:
  x=K['portX'];y=K['reach']+.0187;w=K['portW'];l=.0012
  u=K['portZ']-K['portH']/2;v=u+K['portH']
  e=.00123
 else:
  x=0;y=.2894;w=K['width']-2*K['shell'];l=.190
  u=.082-.211/2;v=.082+.211/2;e=.0044
 return [(x,y,(a+b)*.5,w,l,b-a)for a,b in ((u,NIP-e),(NIP+e,v))]
def spill(ticket):
 # Blush reflected by the white tray in the shadow of the outlet.
 # The warm optical indicators remain independent.
 l=bpy.data.lights.new('Reader return  /  Pink bounce','POINT')
 l.energy=0.;l.color=colour('ff5469')[:3];l.shadow_soft_size=.016
 for t,en in [(1,0),(648,0),(656,.0043),(669,.0084),(701,.0084),(707,.002),(712,0)]:
  l.energy=en;l.keyframe_insert(data_path='energy',frame=t)
 o=bpy.data.objects.new('出票口 · 反射光',l)
 ticket.users_collection[0].objects.link(o)
 o.location=(K['portX']+.016,K['reach']-.023,.021)
 o.parent=ticket.parent
 return o


def rollers(housing):
 """Separate the four rubber pairs from their stationary steel spindles.
 Key the contact speed (r*angle) to the actual advected stock length.
 """
 import bmesh
 from ticket_stock import FEED,GAUGE
 from bpy_extras.anim_utils import action_get_channelbag_for_slot
 mesh=housing.data
 id_rubber=next(i for i,m in enumerate(mesh.materials)if m.name=='Rubber')
 rubber=bpy.data.materials.new('走纸胶辊 · 磨纹  /  Nitrile')
 rubber.use_nodes=True
 nt=rubber.node_tree;bs=nt.nodes['Principled BSDF']
 bs.inputs['Specular IOR Level'].default_value=.315
 bs.inputs['Roughness'].default_value=.624
 def create(kind,x,y):
  node=nt.nodes.new('ShaderNode'+kind);node.location=(x,y);return node
 coord=create('TexCoord',-1162,294)
 deco=create('VectorMath',-949,337);deco.operation='MULTIPLY';deco.inputs[1].default_value=(490.,254.,254.)
 nt.links.new(coord.outputs['Object'],deco.inputs[0])
 wear=create('TexNoise',-714,389)
 wear.inputs['Scale'].default_value=1.;wear.inputs['Detail'].default_value=3.15
 nt.links.new(deco.outputs[0],wear.inputs[0])
 shade=create('ValToRGB',-431,383)
 shade.color_ramp.elements[0].color=colour('100f14');shade.color_ramp.elements[0].position=.252
 shade.color_ramp.elements[1].color=colour('494647');shade.color_ramp.elements[1].position=.748
 nt.links.new(wear.outputs[0],shade.inputs[0]);nt.links.new(shade.outputs[0],bs.inputs['Base Color'])
 tooth=create('TexNoise',-665,30);tooth.inputs['Scale'].default_value=9200;tooth.inputs['Detail'].default_value=2.
 nt.links.new(coord.outputs['Object'],tooth.inputs[0])
 depth=create('Bump',-348,37);depth.inputs['Distance'].default_value=.000022;depth.inputs['Strength'].default_value=.43
 nt.links.new(tooth.outputs[0],depth.inputs['Height']);nt.links.new(depth.outputs[0],bs.inputs['Normal'])
 radius=.00439-GAUGE/2-.000022
 for k in (-1,1):
  y=K['reach']+.0095;z=NIP+k*.00439
  faces=[f for f in mesh.polygons if f.material_index==id_rubber and (f.center.z-NIP)*k>0]
  keys=sorted({i for f in faces for i in f.vertices})
  lookup={i:j for j,i in enumerate(keys)}
  assert keys
  vert=[]
  for i in keys:
   a,b,c=mesh.vertices[i].co
   vert.append((a,(b-y)*radius/.00425,(c-z)*radius/.00425))
  data=bpy.data.meshes.new('橡胶辊 · 4')
  data.from_pydata(vert,[],[tuple(lookup[i]for i in f.vertices)for f in faces])
  data.materials.append(rubber)
  for f,src in zip(data.polygons,faces):f.use_smooth=src.use_smooth
  data.update()
  ob=bpy.data.objects.new('送纸 · '+('上' if k>0 else '下')+'胶辊',data)
  housing.users_collection[0].objects.link(ob);ob.parent=housing
  ob.location=(0.,y,z);ob['Contact radius']=radius
  for t,feed in FEED:
   ob.rotation_euler.x=-k*(feed-FEED[0][1])/radius
   ob.keyframe_insert(data_path='rotation_euler',index=0,frame=t)
  anim=ob.animation_data
  for f in action_get_channelbag_for_slot(anim.action,anim.action_slot).fcurves:
   for v in f.keyframe_points:v.interpolation='LINEAR'
 bm=bmesh.new();bm.from_mesh(mesh)
 vv={v for face in bm.faces if face.material_index==id_rubber for v in face.verts}
 assert all(f.material_index==id_rubber for v in vv for f in v.link_faces)
 bmesh.ops.delete(bm,geom=list(vv),context='VERTS')
 bm.to_mesh(mesh);bm.free();mesh.update()


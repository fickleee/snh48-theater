"""Year cases on the timber wall beyond the front desk.

The three sizes of black frame and printed matter are recorded from
the 2026-01 shop photographs. Each jewel case and the disc behind it
are separate solids. The lower left section behind the display and
unreadable sleeves remain approximate.
"""
from joinery import *
from cafeplan import RETURN,BAY,FLOOR,LOBBY
from prints import print_panel
from lobby import wood as arch_floor,steel,acrylic,stoneWhite,ash,glass,brushedGold,pale,Cove
from retail import foil,mirror,clearcase,tape,rim,beige
import json
# 1080px reference plane. 46px across the recorded diameter of most discs.
scale=.00258
U=lambda x: 4.015+(x-1076)*scale
Z=lambda y: 2.962-y*scale
wall=8.034

glass_edge=mat('Box edge • cut glass','a6bebc',.137,.243,coat=.425)
def cover(name,rough=.054):
 # Freestanding thin sheet. Fresnel reflection to avoid an opaque veil on
 # the contact prints in this strongly lit room.
 m=mat(name,'fdfefe',rough,metal=1.)
 p=m.node_tree.nodes['Principled BSDF']
 a=node(m,'ShaderNodeBsdfTransparent',0,367)
 # This is a thin pane. A second entry into air would spuriously blacken
 # the reverse at oblique angles. Use the two-sided Schlick approximation.
 edge=node(m,'ShaderNodeLayerWeight',-568,760)
 edge.inputs['Blend'].default_value=.5
 pw=node(m,'ShaderNodeMath',-320,730);pw.operation='POWER';pw.inputs[1].default_value=5
 link(m,edge.outputs['Facing'],pw.inputs[0])
 fr=node(m,'ShaderNodeMath',-93,717);fr.operation='MULTIPLY_ADD';fr.inputs[1].default_value=.913;fr.inputs[2].default_value=.024
 link(m,pw.outputs[0],fr.inputs[0])
 mix=node(m,'ShaderNodeMixShader',351,219);link(m,fr.outputs[0],mix.inputs[0])
 link(m,a.outputs[0],mix.inputs[1]);link(m,p.outputs[0],mix.inputs[2])
 out=m.node_tree.nodes['Material Output'];out.location=(618,231)
 link(m,mix.outputs[0],out.inputs[0])
 return m
poly=cover('Cover • acrylic',.109)
frontPane=cover('Cases • float glass',.046)
matboard=mat('Conservation board','c9c1b2',.518,.041,noise=481)
caption=mat('Case labels • black','131213',.49)
dark=mat('Inside the frame','393838',.534)
oak=pbr('Archive • white oak','wood_floor',2.79,(1.109,1.352,1.663),.407,.22)
coord=next(n for n in oak.node_tree.nodes if n.type=='MAPPING')
coord.inputs['Rotation'].default_value[1]=0
tint=next(n for n in oak.node_tree.nodes if n.type=='MIX_RGB')
bleach=node(oak,'ShaderNodeMixRGB',-241,588)
bleach.inputs[0].default_value=.401
bleach.inputs[2].default_value=rgba('e3d3bd')
link(oak,tint.outputs[0],bleach.inputs[1])
link(oak,bleach.outputs[0],oak.node_tree.nodes['Principled BSDF'].inputs['Base Color'])

brassYear=mat('2025 • cut brass','d2ae46',.315,.699,coat=.25)
# The cabinet order follows the January shop photograph. Pressings
# behind the sign are catalog-based estimates, recorded in releases.json.
cases=json.loads(Path(__file__).with_name('releases.json').read_text(encoding='utf8'))['cases']
def jacket(key,p,w,h,angle=0,tilt=0,glow=.04,name='唱片封套'):
 row=cases[key]
 item=print_panel(name+' '+key,p,w,h,row['sleeve'],angle,glow,row.get('uv'),tilt)
 item['Recording']=row['title'];item['Case evidence']=row['evidence']
 m=item.active_material
 if not m.get('printstock'):
  m['printstock']=True
  bs=m.node_tree.nodes['Principled BSDF']
  bs.inputs['Coat Weight'].default_value=.034
  bs.inputs['Specular IOR Level'].default_value=.147
 return item

def disc_label(key,px,pz):
 row=cases[key]
 m=mat('唱片油墨  /  '+row['title'],row['tint'],.294,.163,coat=.386)
 bs=m.node_tree.nodes['Principled BSDF'].inputs
 bs['Coat Roughness'].default_value=.109
 if 'Thin Film Thickness' in bs:
  bs['Thin Film Thickness'].default_value=374
  bs['Thin Film IOR'].default_value=1.468
 img=tex(m,row['disc'],-1128,268,'paper' in row)
 img.extension='EXTEND'
 c=img.outputs[0]
 if 'paper' in row:
  # Official half-disc pictures are published under a white scrim.
  # Re-estimate the ink in the source colour space before adding real glass.
  a=row['paper']
  q=node(m,'ShaderNodeVectorMath',-851,250);q.operation='MULTIPLY_ADD'
  q.inputs[1].default_value=(1/(1-a),)*3;q.inputs[2].default_value=(-a/(1-a),)*3
  link(m,c,q.inputs[0])
  low=node(m,'ShaderNodeVectorMath',-649,239);low.operation='MAXIMUM'
  low.inputs[1].default_value=(.014,)*3
  link(m,q.outputs[0],low.inputs[0])
  lin=node(m,'ShaderNodeGamma',-445,242);lin.inputs[1].default_value=2.118
  link(m,low.outputs[0],lin.inputs[0])
  coat=node(m,'ShaderNodeMixRGB',-223,189)
  coat.inputs[0].default_value=.227
  coat.inputs[2].default_value=rgba(row['tint'])
  link(m,lin.outputs[0],coat.inputs[1]);c=coat.outputs[0]
 link(m,c,bs['Base Color'])
 m.node_tree.nodes.active=img
 # The other half sits inside the jewel case. Turn the published
 # semicircle through 180 degrees so none of the type is mirrored.
 u,v,du,dv=row.get('printUV',(1.,.5,-.968,-.484))
 label='唱片盘面  /  '+key
 mesh=D.meshes.new(label)
 verts=[];faces=[];uvs=[]
 for j in range(81):
  t=-pi/2+pi*j/80
  for r in (.0118,.05753):
   x=r*cos(t);z=r*sin(t)
   verts.append((x,0,z));uvs.append((u+du*x/.05753,v+dv*z/.05753))
  if j:
   i=(j-1)*2
   faces.append((i,i+1,i+3,i+2))
 mesh.from_pydata(verts,[],faces);mesh.materials.append(m)
 layer=mesh.uv_layers.new(name='Pressing')
 for ix,loop in enumerate(mesh.loops):layer.data[ix].uv=uvs[loop.vertex_index]
 mesh.update()
 item=obj(label,mesh,(px,wall-.01382,pz))
 item['Disc']=key;item['Recording']=row['title'];item['Print source']=row['disc']

def jewel(u,v,key):
 px=U(u);pz=Z(v)
 pxD=px+.0651
 axis_profile((pxD,wall-.0123,pz),(0,-1,0),
  [(0,.00746),(0,.05921),(.00023,.05998),(.00111,.05998),
   (.00133,.05929),(.00133,.00746),(0,.00746)],mirror,112,False)
 axis_profile((pxD,wall-.01367,pz),(0,-1,0),
  [(0,.00748),(.00015,.00762),(.00015,.01162),(0,.01176)],clearcase,72,False)
 for r in (.01186,.05766,.05888):tor((pxD,wall-.01385,pz),r,.000093,mirror,112,1)
 disc_label(key,pxD,pz)
 # Mounting foot, right and left hinge rail, paper, clear lid and mould parting lines.
 slab(px,wall-.0092,pz,.109,.018,.089,matboard)
 slab(px,wall-.0206,pz,.141,.0044,.124,clearcase)
 slab(px,wall-.02295,pz,.134,.00068,.118,matboard)
 jacket(key,(px+.0059,wall-.02366,pz),.1195,.118,glow=.055)
 slab(px+.0009,wall-.02538,pz,.1407,.0016,.123,poly)
 slab(px-.0638,wall-.02408,pz,.0109,.002,.118,glass_edge)
 for s in sides:
  slab(px+s*.0703,wall-.0226,pz,.0015,.0085,.1243,glass_edge)
  slab(px,wall-.0226,pz+s*.06153,.14,.0085,.00117,glass_edge)
  slab(px-.064,wall-.02563,pz+s*.057,.009,.0012,.0069,clearcase)
  tube((px-.064,wall-.0257,pz+s*.057),(px-.064,wall-.02658,pz+s*.057),.00174,tape,14)
 for i in range(8):
  slab(px-.068+.001235*i,wall-.02558,pz,.00047,.00156,.1005,clearcase)
def case(year,x0,x1,y0,y1,label,items):
 p=U((x0+x1)/2);z=Z((y0+y1)/2);w=(x1-x0)*scale;h=(y1-y0)*scale
 slab(p,wall-.003,z,w,.006,h,dark)
 slab(p,wall-.007,z,w-.014,.003,h-.014,matboard)
 for k in sides:
  slab(p+k*(w-.011)/2,wall-.042,z,.011,.084,h,rim)
  slab(p,wall-.042,z+k*(h-.011)/2,w-.022,.084,.011,rim)
  for q in sides:screw((p+k*(w-.0123)*.5,wall-.0842,z+q*(h-.024)*.5),(0,-1,0),.00158,ink,slot,phase=z+q)
  slab(p+k*(w-.024)/2,wall-.063,z,.003,.014,h-.026,slot)
  slab(p,wall-.063,z+k*(h-.024)/2,w-.023,.014,.003,slot)
 slab(p,wall-.074,z,w-.022,.00079,h-.022,frontPane)
 for k in sides:
  slab(p+(w/2-.0126)*k,wall-.0765,z,.0012,.0016,h-.023,glass_edge)
 finish('唱片墙 · %d  /  Frame'%year,.000365,3)
 if label:
  u=U(label[0]);v=Z(label[1])
  if year==2025:
   text('2025',(u,wall-.027,v),.208,.061,brassYear,0,'arialbd.ttf',.012,.00058,1.034)
  else:
   slab(u,wall-.014,v,.081,.011,.026,acrylic)
   text(str(year),(u,wall-.01995,v),.055,.0152,caption,0,'arialbd.ttf',.00029,.000014,1.13)
 for key,x,y in items:jewel(x,y,key)
 finish('唱片墙 · %d  /  Disc trays'%year)
slot=mat('Box spacers','212121',.47)
def construct():
 coll('08b  ·  周边处  /  Display wall')
 pivot=(4.015,wall,0)
 turn=0.0
 mounting=obj('咖啡入口 · 唱片墙  /  EP archive',None,pivot)
 mounting.empty_display_size=.102;mounting['Placement']='Recess opposite shop threshold. See validation/cafe_fit.py. No replication of the 2024 anniversary panel.'
 before={o.as_pointer() for o in scene.objects}
 # The red return of the stand and the doorway conceal the left half
 # from the front steps. The right-hand timber reveal is visible from 236 s.
 slab(2.681,wall+.116,2.199,2.716,.196,3.599,stoneWhite)
 slab(2.669,wall+.0133,1.742,2.695,.026,2.694,oak)
 slab(2.669,wall-.012,.446,2.696,.04,.089,steel)
 for i in range(4):slab(1.324+.896*i,wall-.0004,1.745,.0014,.0015,2.654,ash)
 text('SNH48',(U(846),wall-.012,Z(48)),.831,.208,caption,0,'calibril.ttf',.022,.00086,.982)
 text('since 2013',(U(850),wall-.012,Z(153)),.847,.132,caption,0,'calibril.ttf',.022,.00086,1.012)
 finish('08.6  ·  唱片档案  /  Oak return',.00053,2)
 case(2025,54,247,54,244,(191,218),[('25a',104,102),('25b',188,102),('25c',104,166)])
 case(2023,722,861,234,459,(830,445),[('23a',779,276),('23b',779,345),('23c',779,414)])
 case(2024,881,1022,234,459,(982,445),[('24a',941,276),('24b',941,345),('24c',941,414)])
 case(2015,50,359,294,441,(329,426),[('15a',103,336),('15b',199,336),('15c',295,336),('15d',103,401),('15e',199,401)])
 case(2016,388,695,294,441,(664,426),[('16a',439,336),('16b',534,336),('16c',630,336),('16d',439,401),('16e',534,401)])
 for j,(yr,k1,k2,k3) in enumerate([(2013,'13a','13b','13c'),(2014,'14a','14b','14c'),(2022,'22a','22b','22c')]):
  y0=494+115*j
  case(yr,49,357,y0,y0+94,(84,y0+78),[(k1,97,y0+44),(k2,190,y0+44),(k3,282,y0+44)])
 for yr,x0 in [(2018,385),(2019,545)]:
  case(yr,x0,x0+137,494,814,(x0+101,802),[(str(yr%100)+chr(97+i),x0+54,544+75*i) for i in range(4)])
 case(2020,709,1025,494,590,(852,574),[('20a',761,535),('20b',859,535),('20c',955,535)])
 case(2017,710,899,629,821,(856,805),[('17a',756,683),('17b',845,683),('17c',756,758),('17d',845,758)])
 case(2021,907,1025,629,821,(981,805),[('21a',961,684),('21b',961,757)])
 # The beige stripes to the right are the pleats behind the street doors,
 # as seen above the umbrella-sleeve station. They are a separate object.
 for X in (1.31,4.031):
  slab(X,wall-.012,1.757,.033,.059,2.731,brushedGold)
 slab(2.672,wall-.012,3.114,2.754,.059,.033,brushedGold)
 slab(2.669,wall+.012,3.571,2.72,.021,.897,oak)
 for X in (1.813,2.683,3.542):
  post(X,7.277,3.363,3.414,.071,steel,24)
  post(X,7.277,3.348,3.363,.062,Cove,24)
  l=light('Archive spots',(X,7.277,3.328),'fff6ee',11.25,(.379,.22),(X,7.991,1.745))
  l.visible_glossy=False
 finish('唱片墙 · 筒灯与收边  /  Archive lights',.0008,3)
 for ob in list(scene.objects):
  if ob.as_pointer() in before or ob.parent is not None:continue
  ob.location-=V(pivot);ob.parent=mounting
 mounting.location=(RETURN,BAY,FLOOR-LOBBY)
 mounting.rotation_euler[2]=turn
 coll('08  ·  入口大厅  /  Lobby')

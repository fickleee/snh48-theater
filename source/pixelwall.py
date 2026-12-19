"""November stage: open LED gauze with three pairs of 25-light cells.
The spacing of the fine horizontal lines is approximate. Black in the
central movie leaves the wall visible through the openings in the grille.
"""
from joinery import *
from stageplan import Z,MID_Y as Y,WING_Y,MAIN,SIDES
from functools import lru_cache
X,H,W,T=MAIN
ROWS=192
PITCH=T/ROWS
Y0=H-T/2
@lru_cache(None)
def pixelShader():
 # The emitted image is additive. A slim luminous line sits directly in
 # front of each slat. Average sub-pixel emitters at long shooting distances
 # instead of producing bright aliasing on a panning shot.
 g=D.node_groups.new('灯点阵列 · 近拍 / LED + clear gaps','ShaderNodeTree')
 for name,kind in [('Color','NodeSocketColor'),('Strength','NodeSocketFloat')]:
  g.interface.new_socket(name=name,in_out='INPUT',socket_type=kind)
 g.interface.new_socket(name='Shader',in_out='OUTPUT',socket_type='NodeSocketShader')
 def n(t,x,y):
  o=g.nodes.new(t);o.location=(x,y);return o
 connect=g.links.new
 def calc(op,a,b,x,y):
  v=n('ShaderNodeMath',x,y);v.operation=op
  for i,k in enumerate((a,b)):
   if isinstance(k,(float,int)):v.inputs[i].default_value=k
   elif k is not None:connect(k,v.inputs[i])
  return v.outputs[0]
 inp=n('NodeGroupInput',-157,718)
 tc=n('ShaderNodeTexCoord',-1942,221)
 sep=n('ShaderNodeSeparateXYZ',-1741,152)
 connect(tc.outputs['Object'],sep.inputs[0])
 x,y,z=sep.outputs
 center=calc('GREATER_THAN',y,24.6,-1538,-236)
 camera=n('ShaderNodeCameraData',-1589,-542)
 def attenuation(b,hi,tx,ty):
  r=n('ShaderNodeMapRange',tx,ty)
  r.interpolation_type='SMOOTHERSTEP';r.clamp=True
  r.inputs['From Min'].default_value=b;r.inputs['From Max'].default_value=hi
  r.inputs['To Min'].default_value=.939;r.inputs['To Max'].default_value=0
  connect(camera.outputs['View Distance'],r.inputs[0])
  return r.outputs[0]
 h=attenuation(.53,3.79,-1331,-382)
 v=attenuation(.92,6.494,-1095,-445)
 offset=calc('SUBTRACT',z,Y0,-1520,28)
 # The coated sides are solid, with a finer pixel pitch.
 row=calc('MULTIPLY',offset,tau/PITCH,-1320,43)
 width=calc('MULTIPLY',x,tau*2/PITCH,-1307,396)
 p=calc('MULTIPLY',center,-1,-1149,-191)
 ypix=calc('MULTIPLY',row,calc('ADD',2,p,-904,-215),-707,52)
 xg=calc('SUBTRACT',1,calc('MULTIPLY',calc('COSINE',width,None,-1027,438),h,-801,438),-559,438)
 yg=calc('SUBTRACT',1,calc('MULTIPLY',calc('COSINE',ypix,None,-432,45),v,-144,48),65,37)
 area=calc('MULTIPLY',xg,yg,251,132)
 intensity=calc('MULTIPLY',area,inp.outputs[1],469,309)
 led=n('ShaderNodeEmission',697,601)
 connect(inp.outputs[0],led.inputs[0]);connect(intensity,led.inputs[1])
 tr=n('ShaderNodeBsdfTransparent',666,34)
 ad=n('ShaderNodeAddShader',939,254)
 connect(led.outputs[0],ad.inputs[0]);connect(tr.outputs[0],ad.inputs[1])
 out=n('NodeGroupOutput',1151,248)
 connect(ad.outputs[0],out.inputs[0])
 return g
def emitter(m,x,y):
 led=node(m,'ShaderNodeGroup',x,y);led.node_tree=pixelShader()
 led.inputs[1].default_value=1.
 led.label='LED → Cycles'
 return led
def pixel_face(material,pitch=.00395):
 # A dark pixel lattice in the black lintel and side screens. Lenticular
 # nodes are blended out at a distance; this is entirely on the cabinet.
 m=material
 tc=node(m,'ShaderNodeTexCoord',-1911,170)
 sep=node(m,'ShaderNodeSeparateXYZ',-1691,217);link(m,tc.outputs['Object'],sep.inputs[0])
 def mathnode(op,a,b,x,y):
  p=node(m,'ShaderNodeMath',x,y);p.operation=op
  for i,v in enumerate((a,b)):
   if v is None:continue
   if isinstance(v,(float,int)):p.inputs[i].default_value=v
   else:link(m,v,p.inputs[i])
  return p.outputs[0]
 f=[]
 for j,i in enumerate((0,2)):
  q=mathnode('MULTIPLY',sep.outputs[i],tau/pitch,-1477,634-228*j)
  f.append(mathnode('COSINE',q,None,-1273,656-223*j))
 pixels=mathnode('ADD',*f,-1078,489)
 z=node(m,'ShaderNodeMapRange',-886,544)
 z.interpolation_type='SMOOTHERSTEP';z.inputs['From Min'].default_value=-.416;z.inputs['From Max'].default_value=1.67
 link(m,pixels,z.inputs[0])
 cam=node(m,'ShaderNodeCameraData',-1447,-469)
 blur=node(m,'ShaderNodeMapRange',-1129,-472);blur.interpolation_type='SMOOTHERSTEP'
 link(m,cam.outputs['View Distance'],blur.inputs[0])
 for i,k in enumerate((.741,4.021,1.,0.)):blur.inputs[1+i].default_value=k
 t=mathnode('MULTIPLY',z.outputs[0],blur.outputs[0],-638,543)
 col=node(m,'ShaderNodeMixRGB',-367,603);col.inputs[1].default_value=rgba('131418');col.inputs[2].default_value=rgba('504e4e')
 link(m,t,col.inputs[0])
 b=node(m,'ShaderNodeBump',-284,-625);b.inputs['Distance'].default_value=.00036;b.inputs['Strength'].default_value=.872
 link(m,t,b.inputs['Height'])
 bs=m.node_tree.nodes['Principled BSDF'].inputs
 link(m,b.outputs[0],bs['Normal']);link(m,col.outputs[0],bs['Base Color'])
def bank(bulbs):
 # Each reflector has a stepped lip, a recessed lens with vertical
 # fresnel ridges, gasket and captive retainer screws.
 body=mat('Matrix · black chrome','31323b',.382,.552,noise=143)
 bowl=mat('Matrix · spun reflector','a09e98',.262,.574,noise=248)
 frosted=mat('Matrix · milky glass','dad8d1',.396,.28,coat=.478)
 p=V((0,0,0));d=V((0,-1,0))
 axis_profile(p,d,[(-.162,.018),(-.145,.031),(-.076,.047),(-.062,.056),(-.011,.056),(-.004,.055),(.001,.056),(.006,.055),(.006,.05),(.0,.049)],body,36,False)
 axis_profile(p,d,[(-.013,.049),(-.003,.049),(.002,.048),(.001,.04),(-.003,.018),(-.002,.005)],bowl,40)
 axis_profile(p,d,[(.002,.045),(.004,.046),(.006,.0445),(.007,.041),(.008,.029),(.009,.002)],bulbs,36)
 for j in range(-5,6):
  x=.0078*j;h=sqrt(.0431**2-x*x)
  tube((x,-.008,-h),(x,-.008,h),.00075,frosted,6)
 for j in (0,1,2):
  a=j*tau/3
  screw((.051*cos(a),-.006,.051*sin(a)),d,.0019,bowl,jet,a,False)
 element=finish('Matrix · pressed lens and spun cup')
 for x in (X-2.032,X,X+2.032):
  for h in (6.09,7.041):
   y=26.231
   slab(x,y+.143,h,.643,.215,.642,ink)
   for t in sides:
    slab(x+t*.327,y+.076,h,.016,.189,.641,body)
    slab(x,y+.076,h+t*.327,.661,.189,.018,body)
    slab(x+t*.221,y+.297,h,.026,.155,.407,body)
    tube((x+t*.318,y+.138,h),(x+t*.373,y+.138,h),.041,body,20)
    tube((x+t*.366,y+.138,h),(x+t*.382,y+.138,h),.015,bowl,6)
   for i in range(5):
    for j in range(5):
     o=copy(element,(x+.12*(i-2),y,h+.12*(j-2)))
     o['Bank']=int(round((x-X)/2.032))+1+(3 if h>6.57 else 0)
   light('Blinder array',(x,y-.062,h),'ffc892',1.83,.627,(x,21,5.39))
 D.objects.remove(element,do_unlink=True)
 slab(X,26.771,6.589,7.764,.246,2.911,jet)
 for x in [X+v for v in (-3.328,-2.03,-1.016,0,1.016,2.032,3.33)]:
  slab(x,26.611,6.553,.034,.112,2.543,body)
 for h in [5.631,6.264,7.151,7.66]:
  slab(X,26.48,h,7.246,.159,.049,body)
 finish('六组 5×5 灯阵 · uprights and cradles',.0013,2)
def rails(steel):
 graphite=mat('Gauze · silver battens','86868b',.492,.412,noise=125)
 soft=mat('Gauze · black LED ribbon','34343b',.517,.24,noise=248)
 veil=mat('Gauze · edge rails','9f9d98',.345,.612)
 wire=mat('Gauze · demountable joint','464446',.316,.615,noise=183)
 # Slats at the physical emitter height. Three columns of lamps remain
 # visible through the black level of the movie in glancing shots.
 for i in range(ROWS):
  z=Y0+(i+.5)*PITCH
  slab(X,Y+.0042,z,W,.0037,.0045,soft)
  slab(X,Y+.002,z+.00191,W,.0017,.00069,wire)
 # 38 internal narrow stiles and six visible section breaks.
 for i in range(39):
  x=X-W/2+W*i/38
  w=.037 if i%6==1 else .0127
  slab(x,Y+.028,H,w,.037,T+.051,graphite)
  for h in (H-T*.5+.061,H,H+T*.5-.049):
   tube((x,Y+.013,h),(x,Y+.006,h),.0048,wire,10)
  if w>.03:
   for k in sides:slab(x+k*.017,Y+.012,H,.005,.018,T+.05,veil)
 for h in (H-T/2,H,H+T/2):
  slab(X,Y+.023,h,W+.064,.024,.0197,graphite)
 # Two articulated mask tracks and a dark segmented return below.
 for k in range(6):
  x=X-W/2+(k+.5)*W/6
  slab(x,Y+.059,5.572,W/6-.009,.134,.282,soft)
  for h in (5.442,5.69):slab(x,Y+.012,h,W/6-.005,.087,.021,ink)
  slab(x,Y+.093,7.661,W/6-.021,.171,.184,ink)
  for s in sides:
   for h in (5.518,5.65):
    screw((x+s*(W/12-.023),Y-.009,h),(0,-1,0),.0041,steel,jet)
   slab(x+(W/12-.017)*s,Y+.057,H,.031,.102,T+.019,steel)
 slab(X,Y+.092,5.419,W+.133,.275,.056,steel)
 slab(X,Y+.075,7.754,W+.159,.173,.043,steel)
 wall=finish('中屏  /  192 open LED rows and rails')
 wall['Rows']=ROWS;wall['Pitch / estimated']=PITCH
 return wall
def sidewalls(steel):
 edge=mat('Side LED · perimeter','17181e',.384,.529,noise=117)
 off=mat('Side LED · blank','0a0a11',.416,.387)
 pixel_face(off)
 for x,z,w,h in SIDES:
  y=WING_Y
  slab(x,y+.207,z,w+.103,.228,h+.078,edge)
  slab(x,y+.251,Z+.167,w+.101,.421,.343,jet)
  for t in sides:
   slab(x+t*(w/2+.023),y+.081,z,.045,.169,h+.092,edge)
   slab(x,y+.081,z+t*(h/2+.026),w+.082,.166,.052,edge)
   slab(x+t*(w/2+.049),y+.053,z,.012,.126,h+.038,ink)
  for i in range(6):
   u=x-w/2+(i+.5)*w/6
   for j in range(6):
    v=z-h/2+(j+.5)*h/6
    slab(u,y+.04,v,w/6-.00091,.077,h/6-.00093,off)
    slab(u,y+.342,v,w/6-.014,.067,h/6-.011,steel)
    slab(u,y+.389,v,.163,.058,.129,rubber)
    for s in sides:
     slab(u+.151*s,y+.377,v,.025,.046,.316,ink)
     for r in sides:
      tube((u+.151*s,y+.388,v+.113*r),(u+.151*s,y+.404,v+.113*r),.012,edge,6)
   slab(u,y+.434,z,.034,.053,h+.084,jet)
  for t in (0,1,2):
   slab(x,y+.431,z+(t-1)*1.046,w+.06,.029,.041,edge)
  for j in range(12):
   for s in sides:
    screw((x+s*(w/2+.022),y-.004,z+(j-5.5)*h/12),(0,-1,0),.0035,steel,jet,j/4)
  finish('侧屏  /  '+('L' if x<0 else 'R')+' · 6×6 cabinet backs',.00068)


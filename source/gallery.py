"""November 2026 second floor. Movable frames, name plates and their physical surroundings."""
from core import *
from prints import print_panel,pixels
import json
log('Gallery / 2026')
coll('09  ·  二楼荣誉墙  /  Photo gallery')
from datum import UPPER as G,PHOTO_X,TEAM_Y,TEAM_PITCH,TEAM_Z
roster=json.loads((Path(__file__).parent/'roster.json').read_text(encoding='utf8'))
generations=json.loads(Path(__file__).with_name('generations.json').read_text(encoding='utf8'))
linen=mat('Gallery wall • linen','e2ddd4',.632,noise=96)
pale=mat('Gallery marble','dfd7ca',.26,noise=23,coat=.34)
banding=mat('Dark marble edging','463930',.32,noise=16,coat=.35)
displaygold=mat('Brushed brass frames','d5a347',.268,.779,noise=110,coat=.24)
shiny=mat('Gilt edges','efc674',.2,.62,.065,coat=.3)
deep=mat('Cobalt frame trim','142c5d',.326,.3)
silk=mat('Pale backing','efe7d9',.56)
black=mat('Name plates','201a16',.42)
smoke=mat('Laminated glass','928875',.137,.509,coat=.56)
az=mat('Sky logo','7197bf',.53,.06)
rail=mat('Velvet rope','aa2033',.5,fabric=.48)
frame_dark=mat('Graphite brass','443c28',.28,.66)
woodwork=mat('Oak doors','703f2d',.36,noise=81,coat=.25)
sunny=lit('Inlaid lighting','ffdfa1',3.27)
spotWhite=lit('Strip diffuser','fff9e4',2.93)
import landing
# The five-by-five fields include the central team crests and printed SNH48 blanks.
def loc(p,a,x,d,z):return (p[0]+x*cos(a)+d*sin(a),p[1]+x*sin(a)-d*cos(a),p[2]+z)
def plaque(p,a,title,width):
 # Lobed metal plate and dark inlaid flowers traced from BV1gvs36LEFj @ 51s.
 from crests import medal
 from shapely import Point, LineString, Polygon,box as rect,union_all
 b=width*500
 shape=[rect(-b,-72,b,72)]
 pattern=[]
 for k in sides:
  for t in sides:
   x=k*(b+9);z=t*54
   shape.append(Point(x,z).buffer(22))
   shape.append(Point(x+k*23,z*.651).buffer(19))
   for flip in sides:
    def petal(start,end,thick):
     centre=V(start);v=V(end)-centre
     s=V((-v[1],v[0])).normalized()*thick
     upper=[];lower=[]
     for i in range(19):
      r=i/18
      w=s*sin(pi*r)**.84*(.39+.98*r)
      upper.append(centre+v*r+w);lower.append(centre+v*r-w)
     return Polygon([(u,v) for u,v in upper+lower[::-1]])
    pattern.append(petal((x,t*21),(x+flip*17,t*44),4.2))
   pattern.append(petal((x,t*24),(x,t*62),4.7))
   pattern.append(petal((x+4*k,t*3),(x+25*k,t*21),5.7))
   pattern.append(Point(x+28*k,t*27).buffer(3.35))
  shape.append(Point(k*(b+41),0).buffer(23))
  pattern.append(Point(x,0).buffer(4.4))
  u=x+32*k
  pattern.append(Polygon([(u-k*17,0),(u-k*2,10),(u+5*k,8),(u+k*10,0),(u+5*k,-8),(u-2*k,-10)]))
  pattern.append(Point(u,0).buffer(7.53))
  t=k
  line=[(-b+20,57),(b-20,57)]
  for h,x in [(0,-b+20),(1,b-20)]:
   d=h*2-1
   line2=[(x+d*5.37*cos(i*tau/48),t*(51.63+5.37*sin(i*tau/48))) for i in range(-16,13)]
   pattern.append(LineString(line2).buffer(1.311))
   pattern.append(Point(line2[0]).buffer(2.79))
  pattern.append(LineString([(x,t*y) for x,y in line]).buffer(1.311))
 # The upper board has a separate silhouette, with a small crown, four
 # climbing volutes and three pierced hearts. Units here are millimetres.
 if '殿堂' in title:
  shape.append(rect(-112,61,112,84))
  shape.append(rect(-76,75,76,99))
  shape.append(rect(-43,78,43,112))
  shape.append(Point(0,98).buffer(29))
  # Small tapering finials and roundels, as on the gilded physical crest.
  def heart(x,z,R):
   return Polygon([(x+R*sin(u)**3,z+R*(13*cos(u)-5*cos(2*u)-2*cos(3*u)-cos(4*u))*.068) for u in np.arange(0,tau,tau/64)])
  crown=[(-30,99),(-26,74),(26,74),(30,99),(18,90),(15,106),(8,91),(0,115),(-8,91),(-15,106),(-18,90)]
  pattern.append(Polygon(crown))
  pattern.append(rect(-23,68,23,72))
  pattern.append(Point(0,113).buffer(3.05))
  for side in sides:
   shape.append(Point(side*56,88).buffer(23.9))
   shape.append(Point(side*87,84).buffer(24.7))
   shape.append(Point(side*106,75).buffer(17))
   pattern.append(Point(side*30,99).buffer(2.81))
   pattern.append(Point(side*15,106).buffer(2.76))
   pattern.append(Point(side*11,81).buffer(1.8))
   for centre,rad,sgn in [(47.5,14.,1),(84,16.1,-1)]:
    spiral=[]
    for j in range(72):
     t=j/71;theta=-1.18+tau*1.41*t
     r0=rad*(1-.852*t)
     spiral.append((side*(centre+sgn*r0*cos(theta)),87+r0*sin(theta)))
    pattern.append(LineString(spiral).buffer(2.482))
    pattern.append(Point(spiral[-1]).buffer(3.75))
   pattern.append(Polygon([(side*30,79),(side*53,72),(side*86,75),(side*99,86),(side*87,72),(side*58,65),(side*41,66)]))
   pattern.append(LineString([(side*x,z) for x,z in [(95,77),(109,79),(116,70),(114,62),(107,62)]]).buffer(2.51))
  # Interrupt the rules at the central ornament.
  artwork=union_all(pattern)
  artwork=artwork.difference(rect(-32,-61,32,-52)).difference(rect(-101,50,101,61))
  pattern=[artwork,heart(0,-54,7.4),heart(-17,-55,5.4),heart(17,-55,5.4)]
 from shapely.affinity import scale
 substrate=union_all(shape).buffer(5.1).buffer(-5.1)
 substrate=scale(Polygon(substrate.exterior),yfact=.837,origin=(0,0))
 pattern=[scale(union_all(pattern),yfact=.837,origin=(0,0))]
 # A relieved edge, narrow polished return, and a brushed centre. Break
 # the uniform specular on the lacquer without touching the wall exposure.
 field=substrate.buffer(-1.61)
 ink=union_all(pattern).intersection(field)
 medal(substrate,0,14.2,antique)
 medal(substrate.buffer(-.21),14.2,15.43,displaygold)
 medal(substrate.buffer(-.58),15.43,16.04,satin)
 medal(substrate.buffer(-1.14),16.04,16.37,antique)
 medal(field,16.37,16.91,brush)
 medal(ink.buffer(.26),16.91,17.08,groove)
 medal(ink,17.08,17.55,enamel)
 holder=finish(title+' · 珐琅铜匾')
 holder.location=p;holder.rotation_euler[2]=a
 face=text(title,(0,-.01749,0),width*.918,.0535,enamel,0,'msyhbd.ttc',.0014,.00023,1.15)
 face.parent=holder
# Portrait rails use the same cut mitres and two different recesses in the video.
# A very slightly rough glass layer reflects the window as the viewer moves.
from crests import crest
from functools import lru_cache
antique=mat('Mitres · antique brass','956337',.253,.847,noise=227)
satin=mat('Mitres · satin edge','f9d37b',.219,.709,noise=216,coat=.266)
indigo=mat('Mitres · blue infill','244d96',.322,.182,coat=.31)
darkband=mat('Mitres · olive band','23372b',.28,.484,coat=.24)
gesso=mat('Display mounts · embossed ivory','fcf9f1',.498,noise=156)
mount=mat('Display mounts · powder blue','8da7cb',.402,noise=73)
brush=mat('铭牌 · 横纹香槟铜','e6ac44',.341,.67,coat=.152)
groove=mat('铭牌 · 压印边','734625',.295,.636)
enamel=mat('铭牌 · 深褐珐琅','1a1113',.286,.167,coat=.174)
def brushed_plate(m):
 coord=node(m,'ShaderNodeTexCoord',-1100,240)
 mul=node(m,'ShaderNodeVectorMath',-917,205);mul.operation='MULTIPLY'
 mul.inputs[1].default_value=(9.2,19.,1015.)
 link(m,coord.outputs['Object'],mul.inputs[0])
 grit=node(m,'ShaderNodeTexNoise',-721,210)
 grit.inputs['Scale'].default_value=1.35;grit.inputs['Detail'].default_value=2.5
 link(m,mul.outputs[0],grit.inputs['Vector'])
 grain=node(m,'ShaderNodeValToRGB',-489,244)
 for e,pos,tone in zip(grain.color_ramp.elements,(.206,.823),('d9a145','f2c666')):
  e.position=pos;e.color=rgba(tone)
 link(m,grit.outputs[0],grain.inputs[0])
 p=m.node_tree.nodes['Principled BSDF']
 link(m,grain.outputs[0],p.inputs['Base Color'])
 bump=node(m,'ShaderNodeBump',-284,-81)
 bump.inputs['Strength'].default_value=.145;bump.inputs['Distance'].default_value=.000034
 link(m,grit.outputs[0],bump.inputs['Height']);link(m,bump.outputs[0],p.inputs['Normal'])
brushed_plate(brush)
def museum_glazing():
 m=D.materials.new('Portrait cover · clear sheet');m.use_nodes=True
 m.diffuse_color=(.98,.99,1,.083)
 m.node_tree.nodes.clear()
 t=node(m,'ShaderNodeBsdfTransparent',-340,35)
 g=node(m,'ShaderNodeBsdfAnisotropic',-340,-127);g.inputs['Roughness'].default_value=.114
 f=node(m,'ShaderNodeFresnel',-380,245);f.inputs['IOR'].default_value=1.398
 k=node(m,'ShaderNodeMath',-147,240);k.operation='MULTIPLY';k.inputs[1].default_value=.734
 b=node(m,'ShaderNodeMixShader',88,13);o=node(m,'ShaderNodeOutputMaterial',354,18)
 for i,a in enumerate([k,t,g]):link(m,a.outputs[0],b.inputs[i])
 link(m,f.outputs[0],k.inputs[0]);link(m,b.outputs[0],o.inputs['Surface'])
 return m
cover=museum_glazing()
@lru_cache(None)
def profile(w,h,alumni):
 # Four rails with mitre gaps. The bead, inclined gilding, blue cove and
 # inner lip are all cross sections in metres, from outside to inside.
 walnut=indigo if alumni else satin if w==.251 else darkband
 sections=[(.00092,.006,frame_dark),(0,.007,antique),(0,.037,frame_dark),(.00021,.0382,antique),(.00083,.0398,shiny),(.00155,.0405,satin),(.00236,.0402,shiny),(.0031,.0391,antique),(.0031,.03865,walnut),(.00789,.03887,walnut),(.0082,.0391,antique),(.00824,.0398,displaygold),(.00862,.0407,satin),(.00942,.04134,shiny),(.0106,.04183,satin),(.01178,.04171,shiny),(.01228,.04136,displaygold),(.01412,.03938,shiny),(.0146,.0387,displaygold),(.01474,.0371,antique),(.01474,.007,frame_dark),(.01386,.006,frame_dark),(.00092,.006,frame_dark)]
 corners=[(-1,-1),(1,-1),(1,1),(-1,1)]
 for side in range(4):
  a=corners[side];b=corners[(side+1)%4]
  def point(c,d,z):
   return (c[0]*(w/2-d-(.000089 if side%2==0 else 0)),-z,c[1]*(h/2-d-(.000089 if side%2 else 0)))
  for (d0,h0,m0),(d1,h1,m) in zip(sections,sections[1:]):
   part([point(a,d0,h0),point(b,d0,h0),point(b,d1,h1),point(a,d1,h1)],[(0,1,2,3)],m)
  for c in [a,b]:
   part([point(c,d,z) for d,z,m in sections[:-1]],[tuple(range(len(sections)-1))],frame_dark)
 # Back, stand-off, paper mount and a glass cover flush against the lip.
 for u in (-1,1):
  for v in (-1,1):tube((u*w*.392,0,v*h*.398),(u*w*.392,-.008,v*h*.398),.0093,black,16)
 slab(0,-.0196,0,w-.023,.027,h-.024,frame_dark)
 slab(0,-.0336,0,w-.028,.002,h-.028,gesso)
 frame=finish(('毕业纪念' if alumni else '公式照')+' · 斜接内框 / Gilt rails')
 # Keep the physical reflective layer in Cycles. Workbench otherwise draws
 # even a transparent sheet as a white card over the photo behind it.
 part([(a*(w/2-.01464),-.03708,b*(h/2-.01464)) for a,b in corners],[(0,1,2,3)],cover)
 clear=finish('相框玻璃 | Museum glazing')
 clear.display_type='WIRE'
 return frame,clear
@lru_cache(None)
def blank():
 # Contours of the hairline SNH / 48 on the powder-blue stationery.
 # See 30 Oct, right column of Team X. Shared mesh for each vacant hook.
 from shapely import LineString,union_all
 from crests import medal
 slab(0,-.03541,0,.1096,.0011,.146,mount)
 lines=[]
 def path(coords):
  lines.append(LineString([((x-.5)*107,(1-y)*72) for x,y in coords]).buffer(.728,quad_segs=5))
 def loop(cx,cy,rx,ry,lo=0,hi=tau):
  path([(cx+rx*cos(z),cy+ry*sin(z)) for z in np.linspace(lo,hi,48)])
 loop(.154,.226,.128,.207,0,-pi*1.49)
 loop(.15,.662,.148,.228,-pi*.5,pi*.97)
 path([(.37,.89),(.37,.02),(.635,.89),(.635,.02)])
 path([(.714,.02),(.714,.89)])
 path([(.985,.02),(.985,.89)])
 path([(.714,.439),(.985,.439)])
 path([(.299,1.83),(.299,.936),(.008,1.656),(.357,1.656)])
 loop(.534,1.132,.122,.19)
 loop(.534,1.578,.153,.25)
 medal(union_all(lines),35.96,36.04,gesso)
 return finish('SNH48 · 空位纸卡')
# The public 3:4 portraits sit inside a broader print area. Align the
# centre to the actual stationery, preserving the full image at its four
# margins. The UVs live in the model, and the source files are untouched.
def matting(face,w,h,alumni):
 sx,sy,oy=(.937,.947,.0067) if alumni else (.826,.921,.0334)
 points=[];uv=[];faces=[]
 n=24
 for j in range(n+1):
  v=j/n;V0=2*v-1
  z=oy+.5*sy*V0+(.5*(1-sy)-oy*(1 if V0>=0 else -1))*V0**5
  for i in range(n+1):
   u=i/n;U0=2*u-1
   x=.5*(sx*U0+(1-sx)*U0**5)
   points.append((x*w,0,z*h));uv.append((u,v))
   if i and j:
    t=j*(n+1)+i
    faces.append((t-n-2,t-n-1,t,t-1))
 mesh=face.data
 mesh.clear_geometry();mesh.from_pydata(points,[],faces)
 layer=mesh.uv_layers.active or mesh.uv_layers.new(name='UVMap')
 for loop in mesh.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
 mesh.update()
 assert len(mesh.materials)==1 and mesh.uv_layers.active
@lru_cache(None)
def diadem():
 # Only the paper prints with an unambiguous gold pin in gallery1030_2.
 from shapely import Point,Polygon,box as rect,union_all
 from crests import medal
 body=Polygon([(-17,-11),(-22,12),(-11,3),(-9,13),(-4,7),(0,18),(5,7),(10,13),(11,3),(22,12),(17,-11)])
 rim=rect(-19,-17,19,-11).buffer(2.2)
 tips=[(-22,12),(-9,13),(0,18),(10,13),(22,12)]
 outline=union_all([rim,body]+[Point(x,z).buffer(2.75) for x,z in tips]).buffer(.8)
 medal(outline,0,.763,antique)
 medal(outline.buffer(-.793),.763,.994,shiny)
 medal(outline.buffer(-2.2).simplify(.056),.994,1.121,displaygold)
 medal(rim.buffer(-2.017),1.121,1.24,satin)
 for x,z in tips:orb((x*.001,-.00111,z*.001),(.00186,.00091,.00186),satin,16,9)
 for i in range(-2,3):orb((i*.006,-.00113,-.005+(.0033 if i==0 else 0.)),(.00179,.00078,.00284),satin,16,9)
 return finish('公式照 · 小金冠')
def corner_pin(f,w,h):
 item=diadem()
 if item.parent:item=copy(item,(0,0,0))
 item.parent=f
 item.matrix_parent_inverse=Matrix.Identity(4)
 item.location=(-w*.5+.0476,-.03722,h*.5-.0477)
 item.rotation_euler=(0,-.713,0)
def frame(p,a,w,h,entry,alumni=False,art=None):
 def L(x=0,d=0,z=0):return loc(p,a,x,d,z)
 def B(x,d,z,W,D,H,m):box(L(x,d,z),(W,D,H),m,(0,0,a))
 # Keep frame, print and name plate in a single movable hierarchy.
 label=('毕业纪念  ·  ' if alumni else '公式照  ·  ')+(entry[0] if entry else ('殿堂' if art else 'SNH48'))
 f,pane=profile(w,h,alumni)
 if f.get('Mounted'):f=copy(f,p,(0,0,a),name=label+'  |  边框')
 else:f.location=p;f.rotation_euler.z=a;f['Mounted']=True;f.name=label+'  |  边框'
 def attach(child):
  child.parent=f
  child.matrix_parent_inverse=(Matrix.Translation(p)@Matrix.Rotation(a,4,'Z')).inverted()
 if pane.parent:pane=copy(pane,p,(0,0,a))
 else:pane.location=p;pane.rotation_euler.z=a
 pane.name=label+'  |  玻璃'
 attach(pane)
 if art is not None:
  attach(print_panel('Portrait | Hall of fame',L(d=.0358),w-.028,h-.028,'gallery1030_3.jpg',a,.023,art))
 elif not entry:
  item=blank()
  if item.parent:item=copy(item,p,(0,0,a))
  else:item.location=p;item.rotation_euler.z=a
  attach(item)
 else:
  name,sid=entry
  face=print_panel(label,L(d=.0353),w-.028,h-.028,'zp_'+sid+'.jpg',a,.033)
  matting(face,w-.028,h-.028,alumni)
  face['Attribution']='SNH48.com • member_list.html';face['Display']=name
  attach(face)
  # The second line records original intake, including transfers. Seen on
  # the name cards in BV1C6J96VEDF @ 498.6 and BV1gvs36LEFj @ 64 seconds.
  gen=generations[sid];face['Intake']=gen
  x=w*.5-.01432-.163*w;z=-h*.5+.01433+h*.0456
  B(x,.03827,z,w*.326,.00233,h*.0912,displaygold)
  B(x,.03958,z,w*.315,.00046,h*.0818,black)
  attach(text(name,L(x,.03989,z+.0112*h),min(w*.253,len(name)*.042*w),.034*h,silk,a,'msyh.ttc',.000137,0,1.112))
  attach(text(gen,L(x,.03989,z-.02357*h),w*(.137+.0169*(len(gen)-8)),.0147*h,silk,a,'msyhbd.ttc',.000115,0,1.043))
  attach(finish('姓名牌 · '+name))
  if sid in {'10234','10118','10178','10120','10087','10093'}:corner_pin(f,w,h)
for k,name in enumerate(['SII','NII','HII','X']):
 yc=TEAM_Y-TEAM_PITCH*k
 entries=iter(roster[name])
 for j in range(5):
  for i in range(5):
   p=(PHOTO_X-.001,yc-(i-2)*.273,G+TEAM_Z+(.326*(2-j)))
   if j==i==2:
    x,y,z=p
    crest(x,y,z,k,name)
   else:frame(p,-pi/2,.254,.298,next(entries,None))
 finish(name+' · nameplates, gilt mouldings and crest',.0016,2)
# 7 columns. Positions solved from gallery1030_3.jpg plus the frontal
# gallery1030_2.jpg. Actual names and 4th row come from 14 Nov.
a=pi
for i,e in enumerate(roster['graduates']):
 p=(PHOTO_X-.2646-.270*(i%7),.374,G+1.461-.327*(i//7))
 frame(p,a,.247,.297,e,True)
plaque((PHOTO_X-1.053,.374,G+1.734),a,'SNH48 荣誉毕业生',.532)
plaque((PHOTO_X-1.065,.374,G+2.263),a,'SNH48 明星殿堂',.494)
finish('二层金字楣牌 · Picture rail',.0013,2)
for u,quad in zip([.571,.936,1.275,1.655],[
 [(493,262),(567,259),(570,138),(494,146)],
 [(630,258),(714,255),(719,127),(633,135)],
 [(773,251),(871,246),(878,111),(779,119)],
 [(953,244),(1066,239),(1074,91),(959,102)]]):
 uv=pixels(1440,1080,*quad)
 frame((PHOTO_X-u,.374,G+1.986),a,.251,.302,None,False,uv)
finish('荣誉毕业生 · 7 + 7 + 7 + 5  /  November 2026',.0015,2)
log('Wall prints mounted')


# Seasonal support stands near the return glazing. The exact cards on them
# changed with every performance, so the fabric and flowers remain unlettered.
def stand(x,y,mix):
 rr=random.Random(20261114+int(x*1000))
 stem=mat('Bluebell stems '+str(mix),'426c48',.541)
 ribbon=mat('Taffeta ties '+str(mix),'90cbe1' if mix else '9370aa',.413,fabric=.643)
 chiffon=mat('Flower basket '+str(mix),'e5f5f9' if mix else 'e6dae9',.862,fabric=.4)
 buds=[mat('Ruffled petals '+str(mix)+str(j),h,.687,fabric=.368) for j,h in enumerate(['3c52bc','618be0','9ac0e5','fae074','f9f4fa'] if mix else ['8460aa','be9dd3','7c4e94','a598cd','fcf3ea'])]
 for k in sides:
  tube((x+k*.193,y+.131,G+.003),(x+k*.095,y,G+1.143),.014,displaygold,8)
  tube((x+k*.193,y-.131,G+.003),(x+k*.095,y,G+1.143),.014,displaygold,8)
  tube((x-.181,y+.105*k,G+.303),(x+.181,y+.105*k,G+.303),.009,displaygold,8)
 for j in range(17):
  a=j*tau/17
  r=.26+.068*rr.random()
  P=(x+.117*cos(a),y+.083*sin(a),G+.756)
  B=(x+r*cos(a-.321),y+r*.619*sin(a-.321),G+1.201+.159*rr.random())
  C=(x+(r+.041)*cos(a+.067),y+(r+.037)*.614*sin(a+.067),G+1.183+.156*rr.random())
  D=(x+.127*cos(a+.452),y+.091*sin(a+.452),G+.739)
  part((P,B,C,D),[(0,1,2),(0,2,3)],chiffon if j%4 else ribbon)
 post(x,y,G+.811,G+1.103,.102,stem,18,.182)
 for k in sides:
  beam((x,y+.134,G+.989),(x+.261*k,y+.193,G+.357),.064,.006,ribbon)
  pipe([(x+.274*k*sin(pi*j/23),y+.169+.038*cos(j*pi/23),G+.975+.075*sin(j*tau/23)) for j in range(24)],.022,ribbon,8)
 for j in range(59):
  a=rr.random()*tau;r=rr.random()**.63
  direction=V((.69*cos(a)*r,.701*sin(a)*r,1.-.591*r)).normalized()
  u=V((sin(a),-cos(a),0));v=u.cross(direction)
  end=V((x+.276*r*cos(a),y+.178*r*sin(a),G+1.596-.254*r+.069*rr.random()))
  start=(x,y,G+.982)
  tube(start,end,.003,stem,5)
  for b in (.243,.091):
   t=end-direction*b
   part((t,t+u*.019+v*.081,t+direction*.081+v*.146,t-u*.015+v*.069),[(0,1,2),(0,2,3)],stem)
  r0=rr.uniform(.034,.072)
  col0=rr.choice(buds)
  orb(end,r0*.55,col0,8,5)
  for k in range(11):
   q=tau*k/7;w=r0*(1 if k<7 else .64)
   A=u*cos(q)+v*sin(q);B=v*cos(q)-u*sin(q)
   tip=end+w*A+direction*w*(.44 if k<7 else 1.08)
   pts=(end,end+.51*w*(A+B),tip+.366*w*B,tip+.04*w*direction,tip-.367*w*B,end+.53*w*(A-B))
   part(pts,[(0,1,3),(3,1,2),(3,4,5),(3,5,0)],col0,True)
 flowers=finish('Seasonal support display · flowers')
 flowers.hide_render=flowers.hide_viewport=True
stand(1.081,3.286,False)
stand(1.121,2.035,True)

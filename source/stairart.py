"""Public staircase fittings. Reference frames and exact poster UVs below."""
from joinery import *
from prints import print_panel,pixels
from route import flights,level,UPPER as G,LOBBY as F,WEST,REAR,START,END,FRONT,JAMB,STAIR_X as L,LAND,EAST,POST,FIRST,YM
from staircase import between,steel,ferrule,mop,diode,lip,brite,well,rail,lino,stucco,acrylic,wood,H
# Painted cast balusters with fluted bosses, S scrolls, a closed centre
# medallion and turned collars. See May 17, 36.57 and 37.71 seconds.
enamel=mat('Rail • baked ivory','f2f1ed',.249,.106,noise=197,coat=.312)
relief=mat('Rail • pewter shadows','c7c6c0',.314,.162,noise=159,coat=.15)
emblem=mat('Rail • porcelain moulding','eeeae3',.238,.09,coat=.27)
up=V((0,0,1))
def spindle(p,h,along,ornate):
 tangent=V(along).normalized()
 normal=tangent.cross(up)
 p=V(p)
 def loc(u,z,d=0):return p+u*tangent+z*up+d*normal
 a=atan2(tangent.y,tangent.x)
 for size,depth,base,m in [(.091,.009,.001,relief),(.088,.017,.009,enamel),(.069,.011,.025,emblem),(.052,.018,.036,enamel)]:
  box(loc(0,base+depth/2),(size,size,depth),m,(0,0,a))
 for s in (-1,1):screw(loc(.03*s,.026,-.03*s),up,.0033,relief,lino,a+s)
 # Shaft and the miniature hexagonal nuts under each boss.
 for sign,z in [(1,.052),(-1,h-.018)]:
  seat=loc(0,z)
  axis_profile(seat,sign*up,[(0,.024),(.008,.023),(.018,.018),(.024,.012),(.124,.012),(.139,.015),(.157,.027),(.169,.025),(.176,.017),(.188,.015)],enamel,20)
  for offset in (.134,.16,.17):
   axis_profile(seat+up*(sign*offset),sign*up,[(0,.027),(.002,.031),(.007,.031),(.009,.025)],emblem,20)
  axis_profile(seat+.025*sign*up,sign*up,[(0,.016),(.024,.016)],relief,8)
 tube(loc(0,.226),loc(0,h-.194),.0114,enamel,12)
 if not ornate:return
 mid=(h+.034)*.5
 for s in (-1,1):
  def rosette(u,v,d=0):return loc(s*u,mid+v,d)
  # Circles, double reverse curves and small cast collars.
  curve=[rosette(.045*(1-cos(t)),.107*sin(t)) for t in [tau*i/52 for i in range(52)]]
  round_path(curve,.0067,emblem,9,True)
  for k in (-1,1):
   knots=[(0,.225),(.036,.223),(.074,.189),(.076,.146),(.062,.124),(.042,.116),(.026,.127),(.024,.15),(.038,.16),(.053,.152),(.047,.14)]
   pts=np.array([rosette(u,k*v) for u,v in knots])
   padded=np.vstack([pts[0],pts,pts[-1]])
   path=[]
   for j in range(len(pts)-1):
    u,v,w,q=padded[j:j+4]
    for t in (0,.25,.5,.75):
     path.append(v+.5*t*((w-u)+t*((2*u-5*v+4*w-q)+t*(3*v-u-3*w+q))))
   round_path(path,.0073,enamel,9)
   orb(rosette(.046,.14*k),.0113,enamel,14,8)
   tube(rosette(.009,.114*k),rosette(.031,.094*k),.0067,emblem,11)
  for j in range(6):
   t=j*tau/6
   base=rosette(.03+.018*cos(t),.033*sin(t),.002)
   tip=rosette(.03+.031*cos(t),.057*sin(t),.001)
   tube(base,tip,.009,enamel,10,.002)
  axis_profile(rosette(.03,0,-.015),normal,[(0,.003),(.008,.025),(.014,.026),(.021,.024),(.031,.003)],enamel,18)
 # End leaves flare out over the square collars.
 for sign in (-1,1):
  axis_profile(loc(0,mid+sign*.187),sign*up,[(0,.009),(.01,.015),(.024,.02),(.04,.014),(.044,.01)],emblem,18)
def hand(points):
 round_path(points,.0265,enamel,22)
 round_path([p-.028*up for p in points],.015,relief,13)
 round_path([p+.008*up for p in points],.0247,emblem,21)
def stairs(f):
 k=-.5*f.width+.072
 along=V((f.dx,f.dy,0))
 def pos(t):
  return V(f.xyz(t,k,level(f.start+.58+t/f.run)+.895))
 for j in range(f.count-1):
  t=(j+.443)*f.run
  p=V(f.xyz(t,k,level(f.start+j+1)))
  spindle(p,pos(t).z-p.z,along,j%2==0)
  # Small, plain intermediate posts between the scrolls.
  if j%2 and j+1<f.count-1:
   t=(j+.878)*f.run
   base=V(f.xyz(t,k,level(f.start+j+1)))
   axis_profile(base,up,[(0,.03),(.018,.03),(.026,.014),(.041,.011),(pos(t).z-base.z,.011)],enamel,14)
 return pos(-.035),pos(f.length-.024),along
# Closed return between B and C on the shared MVP landing.
a,b,d=flights
m0,m1,um=stairs(b)
u0,u1,uu=stairs(d)
def elbow(fir,sec,seg=32):
 a0=V(fir);a1=V(sec);hh=H+.921
 c0=V((LAND-.042,(a0.y+a1.y)/2,hh));rr=(a0.y-a1.y)*.5
 return [c0+V((-rr*sin(t),rr*cos(t),0)) for t in np.linspace(0,pi,seg+1)]
curve=elbow(m1,u0)
spindle((curve[16].x,curve[16].y,H),.912,(0,-1,0),False)
hand([m0-.047*um-.142*up,m0-.041*um-.033*up,m0,m1,*curve,u0,u1])
for i in range(11):
 xx=u1.x+.098+.198*i
 if xx>POST-.059:break
 spindle((xx,u1.y,G),.923,uu,i%3==0)
hand([u1,V((u1.x+.075,u1.y,G+.923)),V((POST+.008,u1.y,G+.923))])
between(LAND+d.length-.015,POST+.02,END-.022,END+.04,G-.8,G-.008,mop)
finish('09.4  ·  白漆卷草扶栏 / Common return',.00034,2)
timber=wood
panel=alpha('A  ·  清玻璃护板','92bfd0',0,.085,.085)
edge=mat('A  ·  青边','71afb2',.162,.169)
# Ascending outer balustrade with wood cap, glass grooves, steel base and
# buffer seals. Cap returns on the first landing, as in the July view.
p0=V((EAST-.048,FIRST-.012,F+.922))
p1=V((EAST-.048,START+.095,level(6)+.916))
p2=V((EAST-.048,START+.268,level(6)+.916))
def span(u):return p0.lerp(p1,u)
for u,v in ((0,.488),(.493,1)):
 ax,bx=span(u),span(v)
 lowa=V((ax.x,ax.y,F-.009));lowb=V((bx.x,bx.y,F-.009))
 extrude([lowa,lowb,bx,ax],(.013,0,0),panel)
 for start,end in ((lowa,ax),(lowb,bx)):tube(start,end,.0028,edge,12)
 for offset,alum in ((.01,ferrule),(.067,rail)):
  for a0,a1,m in ((lowa,lowb,alum),):
   beam(a0+offset*up,a1+offset*up,.042,.046,m)
extrude([V((p1.x,p1.y,F)),V((p2.x,p2.y,F)),p2,p1],(.013,0,0),panel)
for ax,bx in [(p0,p1),(p1,p2)]:
 beam(ax,bx,.064,.076,timber)
 beam(ax-.026*up,bx-.026*up,.038,.018,lino)
 beam(ax+.031*up,bx+.031*up,.069,.014,timber)
for ax in (p0,p2):box(ax,(.061,.012,.077),timber)
for yy in (FIRST+.093,FIRST+.355,FIRST+.799,START-.165):
 for zz in (.492,.561):
  axis_profile((EAST-.013,yy,zz),(1,0,0),[(-.036,.019),(-.001,.019),(.019,.024),(.026,.024),(.027,.016)],ferrule,20)
finish('09.4  ·  入口木扶手和玻璃 / Lower balustrade',.0018,3)
# From the first landing, the tall black TEAM panel faces the arriving
# visitor. The illuminated live poster is on the right, against the same
# pier whose other end terminates at the glazed balustrade. Both appear
# together in BV1QGMC6aE7c 03:49.12 and BV1RSLp6wEnm 00:36.17.
blackprint=mat('Lightbox • ink black','101015',.431,noise=168,coat=.143)
straw=lit('Lightbox • opal edge','ffedbc',3.27)
rose=mat('Lightbox • crimson','aa2639',.414,emit=.159)
silverprint=mat('Lightbox • face type','e4e6e3',.492,emit=.123)
lineink=mat('Lightbox • colophon','aeafb1',.524,emit=.087)
z=level(a.stop)
base=z+.303
cx=-3.976
h=base+.961
yy=REAR-.056
slab(cx,REAR-.013,h,1.158,.026,1.94,ferrule)
slab(cx,REAR-.034,h,1.147,.021,1.923,straw)
slab(cx,REAR-.049,h,1.033,.011,1.797,blackprint)
def label(word,u,v,w,t,m,font='arialbd.ttf',tracking=.988):
 return text(word,(cx+u,yy,base+v),w,t,m,0,font,.00033,.00004,tracking)
label('星梦剧院',-.306,1.739,.347,.061,silverprint,'msyhbd.ttc',1.41)
# Actual small-print columns on the backlit board. Keep the minute lettering
# from the observed sign rather than manufacturing illegible substitute text.
file='BV1RSLp6wEnm-36.30.png'
for j,(team,sx,sw,tx,column,corners) in enumerate([
 ('SII',.149,.226,-.238,.391,[(280,266),(309,261),(301,201),(274,206)]),
 ('NII',-.378,.212,.253,-.151,[(197,340),(225,335),(219,281),(190,285)]),
 ('HII',.159,.231,-.235,.406,[(301,397),(332,394),(324,332),(294,336)]),
 ('X',-.433,.12,.253,-.264,[(196,469),(225,466),(218,413),(189,415)])]):
 v=1.439-.384*j
 label('TEAM',tx,v,.493,.352,silverprint)
 label(team,sx,v,sw,.352,rose)
 # Source microprint occupies narrow rectangles at the right of each red word.
 micro=[.171,.175,.17,.175][j]
 print_panel('四队灯箱 · 细字 '+team,(cx+column,yy-.00064,base+v),micro,.321,file,0,.021,pixels(360,640,*corners))
slab(cx-.306,yy-.00024,base+1.689,.35,.00058,.0024,lineink)
light('Lightbox spill',(cx,REAR-.092,h),'ffdda6',4.4,(1.017,1.808),(cx,REAR-1.915,h-.135))
finish('09.7  ·  首个平台四队灯箱  /  Team lightbox',.00024,2)

# The July recording shows a single portrait display with five rows.
# Reproject its four measured corners without touching the original frame.
pp=5.542;cp=base+.96
slab(EAST-.014,pp,cp,.028,1.289,1.981,ferrule)
slab(EAST-.032,pp,cp,.015,1.275,1.966,blackprint)
jp='BV1QGMC6aE7c-229.12.png'
poster=print_panel('首个平台 · 五排演出海报',(EAST-.042,pp,cp),1.249,1.916,jp,-pi/2,.498,
                   pixels(852,480,(373,369),(589,401),(643,25),(356,25)))
poster['Fidelity']='July 19, 2026 · clock 03:49.12 · 852×480 source, four measured corners'
# Slim glass above the image, discreet perimeter gasket.
laminate=alpha('Landing poster • glass','f7f8fb',0,.027,.115)
slab(EAST-.044,pp,cp,.002,1.251,1.917,laminate)
for k in sides:
 slab(EAST-.0445,pp+.628*k,cp,.006,.005,1.928,lino)
 slab(EAST-.0445,pp,cp+.962*k,.006,1.258,.005,lino)
light('Poster bounce',(EAST-.082,pp,cp),'c2c7ff',3.36,(1.165,1.83),(EAST-1.655,pp,cp-.16))
finish('09.7  ·  海报灯框  /  Recessed poster',.0008,2)

# Annual, not monthly. The caption under the crown reads “2025年度”.
# The portraits are seen head-on at the top of B.
mvp=[
 ('SII','田姝丽','BV1K4b86MEti-75.8.jpg',[(48,296),(157,351),(255,177),(143,153)]),
 ('NII','韩家乐','BV1K4b86MEti-75.2.jpg',[(43,316),(191,389),(291,198),(156,149)]),
 ('HII','蒋舒婷','BV1RSLp6wEnm-37.22.jpg',[(86,308),(194,295),(175,119),(72,151)]),
 ('X','杨冰怡','BV1RSLp6wEnm-37.17.jpg',[(213,256),(321,236),(300,84),(193,112)])]
# Camera-left to camera-right with the viewer facing the west wall.
z=H
glint=mat('MVP • gold fascia','ffd339',.253,.672,.41,noise=135,coat=.31)
cham=mat('MVP • gilt edge','ba8c34',.214,.783,.043,noise=194)
film=mat('MVP • clear acrylic','faf9ff',.208,1)
# A thin cover with a Fresnel reflection. No refraction behind a second plane.
reflect=film.node_tree.nodes.get('Principled BSDF')
mix=node(film,'ShaderNodeMixShader',440,84)
fr=node(film,'ShaderNodeFresnel',10,352)
# The reference already contains the photographed specular. Keep an
# angle-dependent second glint, with a low on-axis reflection.
fr.inputs['IOR'].default_value=1.238
link(film,fr.outputs[0],mix.inputs[0])
link(film,node(film,'ShaderNodeBsdfTransparent',33,-201).outputs[0],mix.inputs[1])
link(film,reflect.outputs[0],mix.inputs[2])
link(film,mix.outputs[0],film.node_tree.nodes['Material Output'].inputs['Surface'])
plaquetype=mat('MVP • raised letters','231a1b',.37)
rivet=mat('MVP • fastener','cab5a8',.264,.745)
for i,(team,name,file,quad) in enumerate(mvp):
 y=YM+.538*(i-1.5)
 slab(WEST+.017,y,z+1.551,.034,.353,.521,relief)
 slab(WEST+.035,y,z+1.551,.017,.375,.546,acrylic)
 for side in sides:
  slab(WEST+.044,y,z+1.551+side*.272,.012,.378,.007,steel)
  slab(WEST+.044,y+side*.186,z+1.551,.01,.005,.541,steel)
  axis_profile((WEST,y+.124*side,z+1.18),(1,0,0),[(.001,.014),(.022,.013),(.027,.017),(.031,.017)],rivet,18)
  for k in sides:screw((WEST+.042,y+.146*side,z+1.18+k*.029),(1,0,0),.0048,rivet,lino,i*.712+k)
 slab(WEST+.035,y,z+1.18,.012,.313,.088,acrylic)
 plaque=print_panel('2025 年度 MVP · '+name,(WEST+.044,y,z+1.551),.369,.541,file,pi/2,.141,pixels(360,640,*quad))
 plaque['Exhibit']='TEAM '+team+' · '+name
 # Two phones, each with a different cool/magenta cast on the white
 # nameplate. Correct the print separately from the warm landing light.
 m=plaque.data.materials[0]
 glossy=m.node_tree.nodes['Principled BSDF'].inputs
 raw=glossy['Base Color'].links[0].from_socket
 gain=node(m,'ShaderNodeVectorMath',-250,401)
 gain.operation='MULTIPLY'
 gain.inputs[1].default_value=((1.59,1.996,1.476) if i<2 else (1.43,1.728,1.355))
 link(m,raw,gain.inputs[0])
 link(m,gain.outputs[0],glossy['Base Color'])
 link(m,gain.outputs[0],glossy['Emission Color'])
 glossy['Emission Strength'].default_value=.246
 plaque['Reference']='On-site video, perspective-corrected UV. Original file: '+file
 glossy['Roughness'].default_value=.59
 glossy['Coat Weight'].default_value=.015
 glossy['Specular IOR Level'].default_value=.142
 slab(WEST+.0455,y,z+1.551,.0025,.369,.539,film)
 text('TEAM '+team,(WEST+.042,y-.064,z+1.18),.113,.0215,plaquetype,pi/2,'timesbd.ttf',.00086,.000083)
 text(name,(WEST+.042,y+.079,z+1.18),.086,.0246,plaquetype,pi/2,'msyhbd.ttc',.00086,.000085)
 tube((WEST+.041,y+.011,z+1.181),(WEST+.043,y+.011,z+1.181),.0061,rose,16)
finish('09.7  ·  2025 年度 MVP  /  Acrylic sleeves and raised nameplates',.00048,2)
for word,h,w,t,font in [('MVP',2.236,.893,.297,'arialbi.ttf'),('SNH48 星梦剧院2025年度',2.026,.925,.057,'msyhbd.ttc')]:
 for u,depth,m in [(.021,.039,cham),(.041,.0067,glint)]:
  text(word,(WEST+u,YM,z+h),w,t,m,pi/2,font,depth,.00079,1.019)
extrude([(WEST+.01,YM-.349-u,z+2.386+h) for u,h in [(-.074,0),(.066,0),(.091,.082),(.042,.046),(0,.099),(-.043,.046),(-.087,.082)]],(.032,0,0),glint)
for u in (-.088,0,.088):
 orb((WEST+.025,YM-.349-u,z+(2.487 if u==0 else 2.47)),.0094,glint,16)
finish('09.7  ·  冠饰  /  Gilt crown',.001,3)
# Two green low-mounted direction plaques with exposed screw caps.
emerald=lit('Stair sign • green light','56ff9b',1.942)
graphite=mat('Stair sign • background','121515',.256)
def direction(x,y,z,a,s):
 def loc(u,d,v):return V((x+u*cos(a)+d*sin(a),y+u*sin(a)-d*cos(a),z+v))
 def block(u,d,v,w,t,h,m):box(loc(u,d,v),(w,t,h),m,(0,0,a))
 block(0,.012,0,.261,.026,.125,ferrule)
 block(0,.025,0,.244,.004,.102,graphite)
 for k in sides:
  for j in sides:screw(loc(.114*k,.028,.044*j),(sin(a),-cos(a),0),.0027,ferrule,graphite)
 def draw(path):
  for p,q in zip(path,path[1:]):tube(loc(p[0]*s,.028,p[1]),loc(q[0]*s,.028,q[1]),.0028,emerald,10)
 draw([(-.088,-.031),(-.088,.033),(-.024,.033),(-.024,-.031)])
 draw([(-.085,-.032),(-.064,-.008),(-.059,.009),(-.041,-.003),(-.033,.007)])
 draw([(-.081,-.004),(-.075,.009),(-.059,.009)])
 draw([(-.064,-.008),(-.047,-.015),(-.037,-.033)])
 orb(loc(-.055*s,.028,.02),.0076,emerald,14,8)
 draw([(.012,0),(.074,0)]);draw([(.047,.023),(.074,0),(.047,-.023)])
 for i in range(2):block((.09+i*.009)*s,.028,0,.003,.002,.032,emerald)
direction(WEST,YM-.012,H+.237,pi/2,1)
direction(POST-.641,REAR,level(10)+.361,0,-1)
finish('09.7  ·  低位灯牌  /  Direction lights')
# Timber double doors on the upper landing swing towards the descending stairs.
door=pbr('Landing • stained walnut','wood_table',3.61,(.238,.141,.153),.335,.101,coat=.226)
beading=mat('Landing • edge band','512e2b',.38,noise=111,coat=.326)
felt=mat('Landing • seals','1d1214',.516)
satin=mat('Landing • closer','b8b0a7',.266,.78,noise=118)
warning=mat('Landing • brass panel','e7be68',.35,.32)
ruby=mat('Landing • red ink','98242d',.379)
wis=mat('Landing • label stock','f4ece2',.399)
y0,y1=JAMB
for y in (y0,y1):
 between(L-.154,L+.036,y-.042,y+.042,G,G+2.389,door)
 between(L-.165,L+.039,y-.053,y+.053,G+.012,G+2.382,beading)
between(L-.174,L+.039,y0-.051,y1+.051,G+2.289,G+2.395,beading)
between(L-.148,L+.018,y0-.047,y1+.046,G+2.284,G+2.359,door)
between(L-.155,L-.138,y0+.041,y1-.041,G+2.279,G+2.293,felt)
for sign,y in ((1,y0+.051),(-1,y1-.051)):
 # Angles measured from the positive x axis, close to parallel to the stair.
 a=pi+sign*(.011 if sign==1 else .023)
 O=V((L-.152,y,G))
 U=V((cos(a),sin(a),0));N=V((sin(a),-cos(a),0))*sign
 def pt(u,d,h):return O+u*U+d*N+up*h
 def leaf(u,d,h,w,t,b,m):box(pt(u,d,h),(w,t,b),m,(0,0,a))
 leaf(.385,0,1.149,.777,.049,2.266,door)
 for k in (-1,1):
  leaf(.386,k*.0246,1.149,.761,.0019,2.25,door)
  leaf(.384,k*.0261,1.147,.003,.002,2.235,beading)
 leaf(.772,0,1.15,.013,.052,2.262,beading)
 leaf(.779,0,1.024,.002,.034,.159,satin)
 leaf(.781,0,1.019,.003,.014,.046,felt)
 for h in (.958,1.089):screw(pt(.781,0,h),U,.0037,satin,lino)
 for h in (.223,1.165,2.016):
  axis_profile(pt(.004,.024,h),up,[(-.071,.011),(-.063,.014),(-.052,.011),(.053,.011),(.056,.014),(.067,.013),(.073,.007)],satin,20)
  leaf(.027,.026,h,.052,.004,.119,satin)
  for k in sides:screw(pt(.038,.029,h+.041*k),N,.0037,satin,lino)
 # Overhead closer and jointed arm. The inside bracket is visible from B.
 leaf(.253,-.046,2.242,.259,.059,.061,satin)
 axle=pt(.218,-.054,2.297)
 elbow=pt(.253,.194,2.336)
 header=V((L-.191,y+.324*sign,G+2.349))
 axis_profile(axle,up,[(-.038,.013),(.02,.013),(.031,.019)],ferrule,16)
 for p,q in [(axle+.022*up,elbow),(elbow,header)]:beam(p,q,.023,.009,satin)
 for p in [elbow,header]:axis_profile(p,up,[(-.012,.009),(.008,.009),(.011,.011)],satin,18)
 between(L-.186,L-.162,y+.322*sign-.051,y+.322*sign+.051,G+2.329,G+2.37,satin)
 leaf(.69,0,.021,.058,.028,.034,steel)
 # Two small plaques. The wording is reconstructed where it cannot be read.
 front=a if sign==1 else a+pi
 loc=lambda offset,h:pt(.429+sign*offset,.0298,h)
 leaf(.429,.028,1.772,.333,.0026,.123,wis)
 for k in sides:
  pos=loc(.125*k,1.774)
  circ=[pos+.027*cos(t*tau/32)*U+.027*sin(t*tau/32)*up for t in range(32)]
  round_path(circ,.0034,ruby,9,True)
  tube(pos-.02*U+.02*up,pos+.02*U-.02*up,.0034,ruby,9)
  tube(pos-.019*U,pos+.016*U,.0023,graphite,9)
 text('禁止吸烟',loc(0,1.792),.161,.031,ruby,front,'msyhbd.ttc',.0003,0)
 text('NO SMOKING',loc(0,1.749),.164,.014,graphite,front,'arialbd.ttf',.0003,0,1.051)
 leaf(.429,.028,1.587,.349,.0031,.139,warning if sign<0 else graphite)
 detail=graphite if sign<0 else warning
 text('小心台阶',loc(.028,1.606),.197,.042,detail,front,'msyhbd.ttc',.00037,0)
 text('WATCH YOUR STEP',loc(.028,1.56),.193,.016,detail,front,'arialbd.ttf',.00028,0)
 tip=[(-.154,1.546),(-.115,1.624),(-.077,1.546),(-.154,1.546)]
 for p,q in zip(tip,tip[1:]):tube(loc(*p),loc(*q),.0024,detail,10)
# Speckled stone sill with a thin brass transition from timber to porcelain.
between(L-.227,L+.054,y0+.023,y1-.024,G+.0006,G+.0047,pbr('D threshold • flecked granite','granite_tile',1.62,(.382,.329,.308),.287,.213))
between(L-.242,L-.224,y0+.026,y1-.024,G+.0001,G+.0053,lip)
finish('09.7  ·  二层楼梯口  /  Door pair, threshold, articulated closers',.00064,3)

# Small white housing above the right-hand door frame (29 August, 00:00).
p=V((L-.152,y0+.007,G+2.485));d=V((-.93,.139,-.382)).normalized()
box(p,(.042,.106,.144),mop)
beam(p,p+V((-.063,0,.036)),.035,.035,mop)
o=p+V((-.071,.004,.081))
axis_profile(o,d,[(-.066,.037),(-.059,.052),(.065,.052),(.069,.047),(.071,.04)],acrylic,32)
axis_profile(o,d,[(.072,.042),(.077,.039),(.078,.032),(.079,.022)],graphite,32)
orb(o+d*.079,.011,graphite,18,10)
finish('09.7  ·  门楣上方  /  White housing')
for x,y,h,power in [(-3.856,4.791,4.13,9),(-3.831,5.991,4.13,10),(-5.593,5.489,7.741,34),(-6.962,5.476,7.741,29),(-7.928,3.193,7.741,21),(-6.282,3.357,7.741,23),(-4.59,3.42,7.741,14),(-3.517,3.466,7.741,13)]:
 axis_profile((x,y,h),(0,0,-1),[(0,.076),(.008,.082),(.016,.082),(.019,.063)],acrylic,32)
 post(x,y,h-.022,h-.019,.059,diode,30)
 light('Stair recessed',(x,y,h-.035),'fff6eb',power,.246)
for j in range(4):
 y=YM-.805+j*.538
 post(WEST+.662,y,7.677,7.741,.058,steel,27)
 post(WEST+.662,y,7.673,7.682,.047,diode,26)
 spot('MVP spot',(WEST+.662,y,7.66),(WEST+.005,y,H+1.636),'fff3e2',17.63,46,.82)
for j in range(3):
 x=-7.368+j*.84
 post(x,REAR-.342,7.703,7.745,.059,acrylic,28)
 post(x,REAR-.342,7.698,7.704,.044,diode,24)
 spot('Stair wall scallop',(x,REAR-.342,7.68),(x,REAR-.027,6.253),'ffeddb',13.6,39,.682)
for x,y,h,w,sz,target in [
 (-4.137,4.488,4.013,19,(1.396,1.08),(-3.953,6.184,1.978)),
 (-5.452,5.486,5.977,41,(1.476,1.209),(-6.741,6.079,2.82)),
 (-7.181,5.145,6.843,29,(1.472,1.176),(-8.76,4.91,4.943)),
 (-7.67,3.88,6.791,24,(1.32,.738),(-7.24,2.76,4.47)),
 (-5.98,3.529,7.556,26,(1.354,.992),(-4.711,3.378,4.09)),
 (-4.301,3.584,7.541,22,(1.039,1.659),(-2.727,3.426,6.234))]:
 ll=light('Bounced wall spill',(x,y,h),'ffeff1',w,sz,target);ll.visible_glossy=False
finish('09.5  ·  梯间灯具 / Downlights',.00084,2)

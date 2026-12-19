"""Inland Mini Live room. Width is set by the door, the paired columns and
the gilded backdrop. The chamber on the right ends at the visible reveals.
2024-04 tutorial 02:35–02:48 and 2026-05/06 reverse angles from the stage.
"""
from joinery import *
from cafeplan import *
from lobby import pale,steel,stoneWhite,acrylic,glass,stucco,litwhite,softInk,Cove,cream
from cafe import matte,wire,paint,soft,lightash,brass,grey,velour,beech,surface
from displaycase import cover
from math import pi
F=FLOOR
random_floor=random.Random(4801)
# Finish swatches are stable across versions, independent of prop counts.
porcelain=mat('Coffee • warm skirting','dfd9ce',.293,.038,coat=.162)
shade=mat('Coffee • champagne plaster','cec7bf',.62,noise=109)
metal=mat('Coffee • satin nickel','9a9691',.247,.79,noise=241)
shadow=mat('Closed returns • velvet','26222b',.76,fabric=.22)
tea=mat('Coffee • stone worktop','d4ae81',.341,noise=196,coat=.244)
chalk=mat('Folding frame • porcelain','cac7c6',.219,.61,coat=.372)
orange=mat('Folding frame • persimmon','bc4031',.281,.287,coat=.337)
led=lit('Perimeter wall wash','fffaf0',4.47)
tealexit=lit('Coffee • exit lettering','4dfe8b',1.882)
def floor():
 # A single uninterrupted joint changes the grain direction at the threshold.
 # Long edges carry a fine shadowed bevel. Keep a real step below the doors.
 warm=[]
 for i,c in enumerate([(.349,.512,.705),(.568,.795,1.121),(.484,.63,.894),(.392,.562,.779)]):
  m=pbr('Ash floor • leaf %d'%i,'wood_floor',1.,c,.548,.274,rot=0,coat=.055)
  # Bleached grey-brown ash boards. The slim gaps carry the board shadows.
  mp=next(n for n in m.node_tree.nodes if n.type=='MAPPING')
  tc=next(n for n in m.node_tree.nodes if n.type=='TEX_COORD')
  link(m,tc.outputs['UV'],mp.inputs[0])
  for n in m.node_tree.nodes:
   if n.type=='TEX_IMAGE':n.projection='FLAT'
  src=next(n for n in m.node_tree.nodes if n.type=='MIX_RGB')
  v=node(m,'ShaderNodeHueSaturation',-240,493)
  v.inputs['Saturation'].default_value=.417
  link(m,src.outputs[0],v.inputs['Color'])
  link(m,v.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
  warm.append(m)
 # Each physical slat samples a separate length of one of the nine strips
 # in the 4K texture. Carry a single grain direction through the long room.
 uv=[]
 strip=random.Random(179)
 # The lockers and the street recess have a different finish.
 for a,b,p,q in [(-8.904,6.133,8.132,12.419),(-8.941,2.044,12.419,16.939),(-7.695,-2.26,16.939,18.073)]:
  slab((a+b)/2,(p+q)/2,.408,b-a,q-p,.081,metal)
  n=round((q-p)/.154)
  for j in range(n):
   w=(q-p)/n
   x=a
   while x<b-.002:
    d=min(random_floor.uniform(1.222,2.471) if x>a+.01 else random_floor.uniform(.3,2.131),b-x)
    if b-x-d<.171:d=b-x
    slab(x+d/2,p+(j+.5)*w,F-.011,d-.00155,w-.00126,.022,random_floor.choice(warm))
    k=len(verts)-8
    u=strip.randrange(9)/9+.009
    v=strip.uniform(.005,.942-d*.36)
    place=[(u,v),(u,v+d*.36),(u+.092,v+d*.36),(u+.092,v)]
    uv.extend((k+j,p) for j,p in enumerate(place*2))
    x+=d
 for y,z,d,t in [(8.129,F-.006,.027,.012),(8.102,F-.037,.033,.058),(8.098,F-.003,.009,.008)]:
  slab(4.064,y,z,2.832,d,t,steel)
 slab(4.069,8.147,F+.001,.244,.037,.0018,tea)
 for j in range(7):slab(3.953+.036*j,8.147,F+.002,.009,.031,.0012,ink,(0,0,.388))
 o=finish('10.10 · 咖啡厅木纹地板与高差  /  Café boards and threshold',.00071,2)
 layer=o.data.uv_layers.new(name='Planks')
 vmap=dict(uv)
 for i,loop in enumerate(o.data.loops):
  layer.data[i].uv=vmap.get(loop.vertex_index,(0.,0.))
def blank_return(x,a,b,target,sign=1,name='Reveal'):
 # Only the jamb and what reads as darkness beyond are visible in the film.
 # Cap the model here, without inventing another room.
 for y in [a,b]:
  slab(x,y,F+1.061,.168,.058,2.126,acrylic)
  slab(x+sign*.089,y,F+1.057,.022,.032,2.125,porcelain)
  slab((x+target)/2,y,F+1.061,abs(x-target),.032,2.126,shade)
 slab(x,(a+b)/2,F+2.181,.151,b-a+.072,.087,acrylic)
 slab((x+target)/2,(a+b)/2,F+2.134,abs(x-target),b-a,.032,shade)
 slab((x+target)/2,(a+b)/2,F-.008,abs(x-target),b-a,.014,metal)
 slab(target,(a+b)/2,F+1.07,.026,b-a,2.173,shadow)
 objpart=finish(name,.00135,2)
 objpart['Extent']='Visible depth only. No connection behind this opening is known.'
def stage_leaf():
 # Closed cream panel seen beside the buffet stage in BV1RN4y1R7Ne
 # (03:06). BV15Z421e7La has a dark reveal at 02:45. Retain the leaf
 # open in the illustrative setup. Its pivot side comes from the handle.
 x,a,b=FIRST
 width=b-a-.073
 def box0(u,d,z,W,D,H,m):slab(d,u,z,D,W,H,m)
 box0(width/2,0,1.055,width,.049,2.096,porcelain)
 # Flat upper panel and the two shallow rails visible below the handle.
 for z in (.525,.67):
  box0(width/2,.025,z,width-.052,.003,.014,shade)
  box0(width/2,.027,z-.006,width-.051,.002,.003,acrylic)
 for u in (.021,width-.021):
  box0(u,.025,1.05,.012,.004,2.03,acrylic)
 for z in (.194,1.017,1.925):
  axis_profile((-.021,.004,z),(0,0,1),[(-.056,.009),(-.053,.012),(.051,.012),(.057,.009)],metal,20)
  box0(.031,.025,z,.049,.004,.086,metal)
  for d in (-.031,.031):screw((.027,.041,z+d),(1,0,0),.0031,steel,wire)
 u=width-.072
 for z in (.881,1.012):
  axis_profile((.024,u,z),(1,0,0),[(0,.031),(.006,.033),(.011,.029),(.014,.02)],metal,32)
 tube((.037,u,1.012),(.083,u,1.012),.016,steel,22)
 round_path([(.076,u,1.012),(.086,u-.003,1.012),(.09,u-.012,1.012),(.09,u-.118,1.012)],.011,steel,20)
 box0(u,.039,.882,.0035,.004,.016,matte)
 door=finish('10.11a · 舞台侧门扇  /  Stage-side door leaf',.00071,3)
 door.location=(x+.081,a+.036,F)
 door.rotation_euler.z=radians(87.5)
 door['Closed Z (degrees)']=0.
 door['Reference']='BV1RN4y1R7Ne 3:06. Swing and exact size inferred.'
def casing(p,a,width,height,caption):
 # Flush wall service hatches with inset frames, small catches and labelled plates.
 M=Euler((0,0,a)).to_matrix()
 def P(u,v,z):return V(p)+M@V((u,-v,z))
 def B(u,v,z,w,t,h,m):box(P(u,v,z),(w,t,h),m,M)
 B(0,.001,0,width+.009,.007,height+.01,metal)
 B(0,.006,0,width,.01,height,porcelain if height<1.45 else shade)
 for s in sides:
  for z in (-height*.381,height*.39):B(s*width*.48,.011,z,.007,.006,.036,steel)
 z=height/2-.17
 B(0,.013,z,.274,.005,.091,acrylic)
 B(-.096,.016,z,.058,.003,.057,softInk)
 B(-.096,.018,z,.012,.001,.035,acrylic)
 B(.009,.018,z-.024,.164,.002,.007,softInk)
 text(caption,P(.014,.019,z+.009),.142,.031,ink,a,'msyhbd.ttc',.00075,.00005)
def shell():
 # The long wall behind reception has a satin wainscot and a thin round rail.
 L=LEFT
 for a,b in [(-8.885,2.752)]:
  d=b-a;x=(a+b)/2
  slab(x,L-.077,2.249,d,.147,3.804,shade)
  slab(x,L+.011,F+.575,d,.036,1.161,porcelain)
  slab(x,L+.021,F+.033,d,.044,.066,metal)
  slab(x,L+.024,F+1.155,d,.065,.024,acrylic)
  tube((a,L+.052,F+1.16),(b,L+.052,F+1.16),.009,acrylic,12)
 casing((HATCH,L+.005,F+1.75),pi,.696,.993,'消火栓')
 casing((HATCH,L+.026,F+.595),pi,.693,1.075,'灭火器')
 # Board and plaster stop against the fold, leaving a discreet dark opening.
 for a,b in [(13.143,FIRST[1]-.024),(FIRST[2]+.021,15.183)]:
  slab(BACK,(a+b)/2,2.267,.173,b-a,3.895,shade)
  slab(BACK+.065,(a+b)/2,1.018,.069,b-a,1.171,porcelain)
  slab(BACK+.094,(a+b)/2,1.635,.063,b-a,.033,pale)
 slab(BACK,14.044,3.307,.177,1.024,1.381,shade)
 # Wide stepped corner and inset door further along the side wall.
 slab(-8.132,15.101,2.255,1.176,.176,3.789,shade)
 slab(SECOND[0],15.779,2.25,.147,1.42,3.807,shade)
 casing((SECOND[0]+.072,15.741,F+1.127),pi/2,.688,2.106,'消火栓')
 slab(SECOND[0],16.951,3.342,.172,1.024,1.439,shade)
 slab(SECOND[0],17.719,2.21,.174,.638,3.647,shade)
 slab(-4.949,18.012,2.227,5.291,.159,3.761,shade)
 slab(-4.964,17.921,F+.04,5.223,.019,.081,metal)
 # Edge of the dining room. Full-depth service area deliberately unmodelled.
 slab(-2.265,15.556,2.21,.148,4.932,3.74,shade)
 slab(-.113,13.137,2.208,4.389,.168,3.806,shade)
 slab(-2.355,15.546,F+.04,.031,4.802,.08,porcelain)
 slab(-.124,13.046,F+.04,4.287,.036,.08,porcelain)
 slab(2.053,12.673,2.218,.159,.876,3.762,shade)
 slab(2.26,12.367,2.227,.56,.184,3.761,shade)
 slab(5.698,12.391,2.239,.955,.245,3.794,shade)
 slab(5.736,12.244,F+.052,.864,.021,.078,metal)
 # Cover the exposed floor of the short return.
 slab(-4.788,17.498,3.934,5.152,1.27,.208,pale)
 slab(-2.34,14.432,.764,.023,.076,.092,acrylic)
 for z in [.765,.786]:
  for y in [14.421,14.445]:slab(-2.354,y,z,.003,.005,.012,wire)
 finish('10.11 · 柱后侧墙及凹进  /  Long wall and stepped service return',.00114,3)
 stage_leaf()
 blank_return(*FIRST,-9.038,1,'10.11a · 小舞台右侧门洞  /  Dark reveal')
 blank_return(*SECOND,-8.052,1,'10.11b · 侧墙凹门  /  Secondary reveal')
 for j,(x,y) in enumerate(CENTRES):
  post(x,y,F,3.685,.298,acrylic,88)
  post(x,y,F,F+1.13,.301,porcelain,88)
  post(x,y,F,F+.053,.305,metal,80)
  for i,r in enumerate([.303,.314,.317,.314,.304]):
   post(x,y,F+1.121+.006*i,F+1.127+.006*i,r,acrylic,72)
  finish('10.11 · 圆柱 %d  /  Column'%(j+1),.001,2)
def counter():
 # Low blond worktop and staff monitor, just left of the framed disc archive.
 x=.879;y=12.322
 slab(x,12.489,2.231,2.882,.213,3.786,shade)
 slab(x,y-.162,F+.47,2.628,.631,.929,acrylic)
 slab(x,y-.165,F+.056,2.667,.657,.064,porcelain)
 slab(x,y-.182,F+.019,2.631,.649,.018,metal)
 slab(x-.014,y-.187,F+.923,2.724,.713,.163,tea)
 slab(x-.014,y-.188,F+.862,2.699,.708,.006,brass)
 sc=(1.267,12.099,F+1.245)
 slab(sc[0],12.087,F+1.01,.293,.182,.014,matte)
 post(sc[0],12.116,F+1.02,F+1.224,.024,matte)
 smooth_box(sc,(.426,.044,.256),.009,matte)
 slab(sc[0],12.122,sc[2],.393,.006,.214,shadow)
 slab(sc[0],12.076,sc[2],.081,.005,.019,ink)
 for i in range(18):slab(1.119+i*.018,12.076,sc[2]+.095,.006,.005,.023,wire)
 round_path([(1.23,12.087,1.649),(1.142,12.09,1.521),(1.279,12.012,1.483),(1.47,12.14,1.476),(1.518,12.259,1.475)],.006,wire)
 slab(.968,12.174,F+1.017,.136,.188,.013,matte,(0,0,.19))
 finish('10.12 · 咖啡台与显示器  /  Café counter',.0011,2)
def ceiling():
 # Continuous cove on both sides of the island. Tangent-controlled curves
 # come from the two nearest columns; the strip rebounds off the soffit.
 slab(-1.592,12.246,4.069,14.992,8.278,.131,acrylic)
 slab(-5.73,16.645,3.876,6.926,2.486,.182,acrylic)
 for side in [-1,1]:
  def edge(t):
   x=-5.534+11.665*t
   w=.96+.82*(2*t-1)**2+.18*sin(pi*t*2.01+.85)
   return x,10.857+side*w
  rows=[]
  for z,d in [(3.602,-.005),(3.609,.021),(3.633,.039),(3.688,.046),(3.779,.023),(3.846,.006),(3.858,-.016)]:
   rows.append([(x,y-side*d,z) for x,y in (edge(j/88) for j in range(89))])
  surface(rows if side>0 else rows[::-1],acrylic)
  ps=[(*edge(i/88),3.609) for i in range(89)]
  f=8.17 if side<0 else 13.14
  extrude(ps+[(ps[-1][0],f,3.609),(ps[0][0],f,3.609)],(0,0,.092),acrylic)
  round_path([(x,y+.029*side,3.779) for x,y,h in ps],.022,led,10)
  if side<0:slab(.251,10.81,3.987,11.789,4.664,.087,acrylic)
  for j in range(7):
   x,y=edge(.066+.143*j)
   light('Cove',(x,y-.04*side,3.835),'fff7ec',7.5,(1.498,.118),(x,y-.35*side,4.15))
 slab(-2.584,15.626,3.699,11.855,4.972,.18,acrylic)
 slab(-7.181,12.851,3.699,3.294,.578,.18,acrylic)
 # Inset ventilation grilles with returns and recessed black slots.
 for x,y,a in [(4.428,10.779,0),(1.44,10.839,0),(-2.094,10.848,0),(-4.021,10.842,0),(-2.528,13.282,0),(3.951,9.236,0)]:
  z=3.599 if y<10 or y>12.5 else 3.94
  slab(x,y,z,.618,.372,.032,porcelain)
  slab(x,y,z-.013,.58,.338,.018,matte)
  for i in range(19):slab(x,y-.158+.0175*i,z-.023,.58,.008,.009,steel,(.276,0,0))
 for j in range(6):
  x=4.899-j*1.836
  for y,z in [(8.72,3.604),(11.269,3.925),(10.383,3.925),(12.665,3.602)]:
   if y>12.55 and x>-.68:continue
   post(x,y,z-.004,z+.035,.077,porcelain,28)
   post(x,y,z-.011,z+.003,.061,led,30)
   target=(x,(8.246 if y<9 else 13.42 if y>12 else y),2.311 if y<9 else 1.16)
   light('Mini Live room',(x,y,z-.027),'fcfbf8',8.16 if y>9 else 13.6,.177,target)
 for j in range(3):
  for i in range(2):
   x=-6.051+1.684*j;y=14.16+1.931*i
   post(x,y,3.593,3.62,.069,acrylic,24)
   post(x,y,3.581,3.598,.055,led,24)
   light('Return light',(x,y,3.563),'fff2de',15,.149,(x,y+.233,1.288))
 for x in [-4.903,-3.811,-3.04,-2.29]:
  post(x,8.528,3.589,3.615,.065,porcelain,28)
  post(x,8.528,3.578,3.591,.048,led,30)
  spot('Café plaster wash',(x,8.528,3.56),(x,8.217,2.874),'fff9ed',112,27,.83).data.shadow_soft_size=.036
 for y in (15.585,16.134):
  spot('Café plaster wash',(-7.128,y,3.548),(SECOND[0],y,2.217),'fffbed',95,34,.79).data.shadow_soft_size=.034
 light('Dining bounce',(-2.111,10.822,3.443),'f9f7f5',69.8,(5.411,2.416))
 light('Threshold bounce',(3.718,10.391,3.258),'f9f6f2',51,(3.101,2.812))
 finish('10.13 · 弧形灯槽、下照灯与百叶  /  Curved cove',.0012,2)
def return_gallery():
 # The two shelves, a narrow dark reveal and the four grazing pools are
 # legible in SNH48-李佳恩-'s 2026-06-09 album (1), SNH48-宁轲 (4).
 # The merchandise titles are illegible. The removable inserts below
 # reuse existing print artwork to stand in for the small coloured cards.
 from displaycase import jacket
 tint=mat('Mini Live · black reveal','192436',.292,.438,coat=.128)
 flash=mat('Mini Live · clip light','dadce0',.22,.427,coat=.18)
 lens=lit('Mini Live · gallery lamps','fffcf5',5.293)
 for z in (2.238,2.761):
  slab(-4.716,17.886,z,4.278,.142,.016,porcelain)
  slab(-4.716,17.821,z+.018,4.278,.008,.044,acrylic)
  slab(-4.716,17.823,z-.008,4.278,.009,.006,metal)
  for x in (-6.612,-5.364,-4.075,-2.833):
   slab(x,17.909,z-.031,.024,.105,.026,flash)
   screw((x,17.881,z-.046),(0,0,-1),.003,steel,matte)
  tube((-6.803,17.837,z+.072),(-2.622,17.837,z+.072),.003,flash,10)
 # Portrait wall and the bi-colour shadow gap at its inner arris.
 smooth_box((-2.368,13.392,2.432),(.039,.391,2.16),.0096,matte,3)
 slab(-2.389,13.394,2.441,.009,.367,2.102,tint)
 for z in (1.452,3.414):
  for y in (13.235,13.557):screw((-2.397,y,z),(-1,0,0),.005,metal,matte)
 # Slim track follows the return and turns above the small wall rack.
 slab(-3.101,15.715,3.584,.063,4.324,.054,porcelain)
 slab(-3.101,15.715,3.554,.017,4.324,.004,metal)
 slab(-4.999,17.184,3.586,3.863,.054,.047,porcelain)
 slab(-4.999,17.184,3.559,3.863,.012,.002,metal)
 for i,y in enumerate((14.075,14.942,15.875,16.978)):
  src=V((-3.101,y,3.463));aim=V((-2.343,y-.071,2.759 if i%2 else 2.975))
  d=(aim-src).normalized()
  slab(src.x,src.y,3.533,.079,.124,.043,flash)
  tube((src.x,y,3.548),src,.016,flash,16)
  axis_profile(src,d,[(-.085,.057),(-.082,.062),(.099,.062),(.104,.058),(.104,.053),(.097,.053)],porcelain,28)
  axis_profile(src,d,[(.098,.046),(.105,.046)],lens,22)
  spot('Coffee gallery · rail',src+.139*d,aim,'fffbea',28,39,.94).data.shadow_soft_size=.041
 for x in (-6.37,-5.352,-4.226,-3.366):
  o=light('Coffee gallery · shelf',(x,17.173,3.403),'f3faff',7.81,.357,(x,17.84,2.48))
  o.data.spread=1.718
 finish('10.15 · 侧墙陈列、窄槽及导轨灯  /  Return gallery',.00072,2)
 keys=('19b','19c','19d','20a','20b','20c','21a','21b','22a','22b','22c','23a','23b','23c','24a','24b','24c','25a','25b','25c')
 for j,z in enumerate((2.238,2.761)):
  for i in range(11):
   x=-2.786-i*.384
   a=.163+.028*sin(7*i+j)
   p=V((x,17.899,z+.154))
   box(p,(.268,.022,.296),acrylic,Euler((a,0,0)).to_matrix())
   ob=jacket(keys[(i+8*j)%len(keys)],p+V((0,-.0125,.012)),.245,.245,0,a,.027,'咖啡侧墙 · 陈列示意')
   ob['Placement']='Illustrative, not an identification of a title.'
 finish('10.15 · 陈列卡托  /  Tilted card stock',.00125,2)
def fixtures():
 # Short lighting bar, black barn doors, clamps and slack leads above
 # the folding seats. The small moving heads are parked in the capture pose.
 slab(-4.413,10.868,3.643,.069,1.932,.082,acrylic)
 tube((-4.413,9.914,3.589),(-4.413,11.817,3.589),.024,metal,24)
 for y in [10.02,11.71]:post(-4.413,y,3.61,4.013,.021,steel,20)
 for x,y in [(-4.413,10.314),(-4.413,11.432),(-6.72,12.928),(-6.72,8.856)]:
  for s in sides:
   slab(x,y+s*.118,3.362,.05,.028,.356,matte)
   tube((x,y+s*.117,3.259),(x,y+s*.146,3.259),.041,metal,21)
   screw((x,y+s*.146,3.259),(0,s,0),.007,steel,matte)
  slab(x,y,3.538,.121,.256,.048,matte)
  post(x,y,3.557,3.678,.024,metal,20)
  d=V((-.707,0,-.707))
  P=V((x,y,3.283))
  axis_profile(P,d,[(-.135,.066),(-.113,.094),(.019,.115),(.096,.093),(.103,.101),(.129,.099)],matte,36)
  axis_profile(P+d*.131,d,[(0,.079),(.012,.073),(.028,.052),(.031,.009)],glass,32)
  for j in range(8):
   a=j*pi/4;delta=V((.034*cos(a),.051*sin(a),-.034*cos(a)))
   tube(P+d*.122+delta,P+d*.142+delta,.012,steel,16)
  round_path([(x-.028,y,3.598),(x-.169,y+.075,3.53),(x-.172,y+.151,3.374),(x-.109,y+.124,3.29),(x-.021,y+.072,3.27)],.0051,wire,9)
 x=-4.414;y=10.862
 for s in sides:
  post(x,y+.194*s,3.426,3.61,.018,matte,14)
  slab(x,y+.271*s,3.297,.363,.026,.191,ink)
 slab(x,y,3.286,.213,.549,.212,matte)
 slab(x-.118,y,3.284,.048,.476,.176,grey)
 diffuser=lit('Mini Live · front softbox','dfeaff',2.536)
 slab(x-.144,y,3.284,.004,.427,.166,diffuser)
 light('Mini Live · fill',(x-.196,y,3.264),'e3ebff',28.7,(.421,.15),(-7.128,y,1.75))
 for s in sides:
  for y1 in (y-.2,y+.2):screw((x-.145,y1,3.284+s*.086),(-1,0,0),.003,steel,matte)
 slab(x-.208,y,3.417,.217,.536,.009,ink,(0,-.255,0))
 slab(x-.224,y,3.173,.219,.508,.013,matte,(0,.147,0))
 for j in range(18):slab(x+.111,y+(j-8.5)*.025,3.301,.013,.009,.143,ink)
 finish('10.14 · 灯杆和遮扉  /  Auxiliary rig',.001,2)
def chairs():
 # The red/white tube and clear plastic back are modelled as a set of
 # linked meshes. Local X points forward into the audience (+X in building).
 polar=cover('PETG · transparent chairs',.127)
 def prototype(m,n):
  for s in sides:
   t=s*.216
   # Continuous folding frame with rolled corners; X brace pivots.
   p=[(-.206,t,.022),(-.206,t,.064),(.132,t,.452),(.169,t,.546),(.176,t,.721)]
   for j in range(11):
    h=j*pi/20
    p.append((.172+.01*sin(h),s*(.164+.052*cos(h)),.739+.052*sin(h)))
   p.extend([(.182,s*.093,.791),(.182,0,.791)])
   round_path(p,.0125,m,12)
   pts=[(.215,t,.019),(.215,t,.064),(-.177,t,.459)]
   for j in range(9):
    h=j*pi/16;pts.append((-.188-.044*sin(h),s*(.171+.045*cos(h)),.461))
   pts.append((-.232,0,.461))
   round_path(pts,.0116,m,12)
   for x in (-.206,.215):
    tube((x,t,.016),(x,t,.049),.0148,wire,15)
    orb((x,t,.015),(.0148,.0148,.009),wire,16,8)
   for x,z in [(-.014,.281),(.134,.46),(.176,.655)]:
    tube((x,t,z),(x,t+.016*s,z),.0161,metal,16)
    screw((x,t+.016*s,z),(0,s,0),.006,steel,ink)
  for x,z in [(-.181,.099),(.184,.094),(.142,.455),(.151,.515)]:
   tube((x,-.216,z),(x,.216,z),.0095,m,16)
  # Rounded caps and shallow concave acrylic seat, with moulded lip.
  for part_id in (0,1):
   grid=[]
   for i in range(17):
    u=(i-8)/8
    row=[]
    for j in range(19):
     v=(j-9)/9
     r=1-.072*abs(u)**8*abs(v)**8
     if part_id:row.append((.179-.021*v*v+.009*u,.205*v*r,.661+.103*u*r))
     else:row.append((.19*u*r-.018,.203*v*r,.451+.014*u*u+.013*v*v))
    grid.append(row)
   surface(grid,polar)
   loop=grid[0]+[r[-1] for r in grid[1:]]+grid[-1][-2::-1]+[r[0] for r in grid[-2:0:-1]]
   round_path(loop,.0052,polar,9,True)
  return finish(n)
 proto=[prototype(m,'透明折叠椅  /  '+n) for n,m in [('porcelain',chalk),('red',orange)]]
 # No numbered seat assignment is implied. Two access gaps respect the
 # columns. Keep the perspective along the main entrance open.
 made=[0,0]
 for j,x in enumerate([-4.861,-4.182,-3.483,-2.786,-2.095,-1.371]):
  for k,y in enumerate([8.602,9.103,9.626,10.117,10.625,11.136,11.653,12.149,12.653,13.169,13.674]):
   if (j>3 and k>8) or (j>0 and k==10) or (j==5 and k in (0,1,2,5,6)):continue
   if k in (5,6) and j>=3:continue
   if any(hypot(x-u,y-v)<.687 for u,v in CENTRES):continue
   if j in (0,1) and k in (3,7):continue
   idx=int((k*7+j*3)%11<4)
   ob=proto[idx]
   if made[idx]:ob=copy(ob,(0,0,0))
   made[idx]+=1
   ob.location=(x+random_floor.uniform(-.012,.012),y+random_floor.uniform(-.009,.009),F)
   ob.rotation_euler[2]=random_floor.uniform(-.033,.033)
   ob['Mini Live seating']='Approximate set-out based on BV15Z421e7La at 165 s.'
 # Freestanding dishes and a low separation rail, deliberately left bare.
 for y in [9.919,11.999]:
  x=-5.488
  axis_profile((x,y,F),(0,0,1),[(0,.211),(.014,.218),(.027,.162),(.039,.055),(.073,.032),(.733,.032),(.739,.097)],chalk,28)
  axis_profile((x,y,F+.736),(0,0,1),[(0,.281),(.008,.285),(.028,.284),(.032,.278)],acrylic,48)
 finish('10.15 · 圆桌  /  White tables',.0011,2)
def construct():
 floor()
 shell()
 counter()
 ceiling()
 fixtures()
 return_gallery()
 chairs()

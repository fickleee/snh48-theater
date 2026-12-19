"""The second-floor house. Seat model coordinates increase towards the stage."""
from core import *
from stageplan import AUX_SEATS,edge,seat_arc
log('Auditorium')
coll('11  ·  二层剧场  /  Surround')
panel=pbr('Walnut veneer','wood_table',4.3,(.79,.54,.45),.62,.15,rot=pi/2)
oak=pbr('Lacquered beech','wood_floor',3.62,(1.24,.92,.64),.4,.14,coat=.23)
wine=mat('Merlot aisle carpet','521a23',.85,noise=146,fabric=.17)
def pile():
 # Velour nap, across-roll variation and microfibres. Object colour varies with small wear differences.
 m=pbr('Crimson velour','velour_velvet',.818,(1.01,.245,.361),.872,.36)
 a=m.node_tree.nodes['Principled BSDF'].inputs
 a['Sheen Weight'].default_value=.173;a['Sheen Roughness'].default_value=.691
 a['Sheen Tint'].default_value=rgba('f88b93')
 a['Specular IOR Level'].default_value=.274
 n=node(m,'ShaderNodeObjectInfo',-929,898)
 shade=node(m,'ShaderNodeMapRange',-720,915)
 shade.inputs['To Min'].default_value=.763;shade.inputs['To Max'].default_value=1.142
 link(m,n.outputs['Random'],shade.inputs[0])
 mix=node(m,'ShaderNodeMixRGB',-241,845);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
 link(m,a['Base Color'].links[0].from_socket,mix.inputs[1]);link(m,shade.outputs[0],mix.inputs[2]);link(m,mix.outputs[0],a['Base Color'])
 return m
cloth=pile()
pewter=mat('Warm grey moquette','a59d90',.78,noise=171,fabric=.32)
warmwood=pbr('Honey coloured edging','wood_floor',2.261,(2.131,1.692,1.073),.414,.197,coat=.311,rot=pi/2)
trim=mat('Dark maple trim','502513',.39,noise=28,coat=.26)
bronzewood=pbr('Beech shell','wood_table',3.755,(.923,.694,.479),.493,.154,coat=.229)
sidewall=mat('Acoustic mahogany','703a30',.56,noise=24)

nosing=mat('Stair nosing','ecd19c',.49,.08,.33)
grip=mat('Railings','162127',.34,.69)
port=mat('Fire door','382a29',.54,.06)
hgreen=mat('Painted rail','065444',.35,.49)
exitgreen=lit('Escape sign','14c779',1.66)
ivory=lit('Wayfinding','fff9eb',.84)
rearlit=lit('Control booth','4e9adc',1.4)
stepglow=lit('Step lamp','ffd692',2.3)
def exitSign(x,y,z,angle=0):
 slab(x,y,z,.571,.091,.187,ink,(0,0,angle))
 slab(x+.048*sin(angle),y-.048*cos(angle),z,.533,.01,.156,exitgreen,(0,0,angle))
 text('安全出口',(x+.056*sin(angle),y-.056*cos(angle),z),.409,.089,ivory,angle,'simhei.ttf',.002,.0002)
F=4.48
# Shell, stepped ceiling, black service loft
slab(0,20.914,F-.097,18.37,12.85,.194,jet)
slab(0,5.95,12.685,18.37,4.67,.199,jet)
slab(0,8.198,12.489,18.37,.138,.268,jet)
slab(0,17.725,12.345,18.44,19.17,.224,jet)
# The pit does not continue behind the first row. Close the tier void with
# a soffit below the seating and an exterior face along the short staircase.
slab(0,10.354,5.419,17.713,8.654,.068,jet)
for s in sides:
 slab(s*8.303,14.06,5.303,.94,.862,.128,wine)
 slab(s*8.262,13.49,5.539,.94,.35,.164,wine)
for s in sides:
 slab(9.048*s,15.171,8.427,.285,24.212,8.114,sidewall)

 for y in (6.81,23.13):
  slab(s*8.827,y,8.449,.18,.271,7.851,sidewall)

finish('Structural lining · side doors and lintels',.0025)
import acoustics
acoustics.install()
import passages
passages.install()
# Rear elevation. Cut an actual aperture through the panelling for the booth.
# The headroom estimate is from the seated part of the old empty-house view.
# Cladding, equipment returns and glazing are installed by theatretech.py.
def cover_rear(a,b,lo,hi):
 slab((a+b)*.5,3.697,(lo+hi)*.5,b-a,.175,hi-lo,panel)
for a,b in ((-9.023,-2.594),(2.594,5.389),(7.493,9.053)):cover_rear(a,b,8.386,12.558)
cover_rear(-2.594,2.594,8.386,10.012)
cover_rear(-2.594,2.594,10.898,12.558)
cover_rear(5.389,7.493,11.099,12.558)
slab(0,4.488,8.502,18.29,2.495,.284,wine)
for s in sides:
 x=s*6.452
 if s<0:slab(x,3.852,9.866,1.9,.216,2.372,jet)
 else:
  for t in sides:slab(x+t*.963,3.819,9.839,.165,.313,2.392,ink)
  slab(x,3.82,11.039,2.12,.316,.15,ink)
 for k in sides:
  slab(x+k*.445,3.966,9.844,.876,.063,2.218,port)
  slab(x+k*.445,4.027,9.67,.716,.058,.065,silver)
 exitSign(x,4.041,11.237,pi)
finish('Rear mixing booth | work lights',.006)
# Treads and central corridor meet the seat banks without moving seat 9.
# The shared width is an image-based estimate. See validation/centre_aisle.py.
from datum import MIDDLE
W=MIDDLE/2
hand_x=W+.044
# A wider upper tread is followed by a short intermediate tread. The cadence
# is visible on both sides of the November 22 walk (P15, 30:26–30:30).
split=.145
def treads():
 return ((split,.445,.1505),(-.445,split,0.))
riser=mat('Glossy burgundy steps','492632',.449,noise=83,coat=.23)
reflector=mat('Aluminium nosing','bca996',.349,.486,noise=67)
def rowY(r):return 14.04-.89*r
def rowZ(r):return 5.935+.301*r
inner=W+.012
outer=1.378
tread_width=outer-inner
tread_mid=(outer+inner)/2
for j in range(10):
 y=rowY(j);z=rowZ(j)
 for s in sides:slab(s*4.601,y,z-.249,6.472,.89,.498,wine)
 for lo,hi,drop in treads():
  span=hi-lo
  for t in sides:
   X=t*tread_mid
   zt=z if j==0 else z-drop
   slab(X,y+(lo+hi)*.5,zt-.173,tread_width,span,.345,riser)
   if j>0:
    slab(X,y+hi-.0285,zt+.003,tread_width-.012,.048,.009,reflector)
    for k in [.0485,.0235]:slab(X,y+hi-k,zt+.009,tread_width-.024,.008,.003,grip)
    for d in sides:
     post(X+d*(tread_width*.5-.06),y+hi-.0325,zt+.006,zt+.01,.005,grip,10)
    if drop:
     slab(X,y+hi,zt-.068,.243,.009,.047,grip)
     slab(X,y+hi+.006,zt-.068,.133,.006,.011,stepglow)
   slab(t*1.394,y+(lo+hi)*.5,zt-.041,.041,span,.087,trim)
 for k in (0,1):
  Y=y+.2225-k*.445;Z=z-.1505*(1-k)
  for x,w in ((-8.305,.921),(8.305,.921)):
   slab(x,Y,Z-.214,w,.445,.428,wine)
   slab(x,Y+.186,Z+.005,w-.026,.059,.016,nosing)
   slab(x,Y+.151,Z+.012,w-.042,.015,.007,ink)
   for s in sides:slab(x+s*(w*.5-.077),Y+.224,Z-.078,.057,.013,.021,stepglow)

import fired
brick_spans=[]
def ceramic(code,n):
 m=mat('Clay '+str(n),code,.741)
 a=m.node_tree.nodes['Principled BSDF'].inputs
 tc=node(m,'ShaderNodeTexCoord',-1740,-29);tc.object=anchor
 cl=node(m,'ShaderNodeTexNoise',-1420,312)
 cl.inputs['Scale'].default_value=19.64
 cl.inputs['Roughness'].default_value=.689
 cl.inputs['Detail'].default_value=6
 link(m,tc.outputs['Object'],cl.inputs[0])
 ramp=node(m,'ShaderNodeValToRGB',-1151,339)
 c=rgb(code)
 for e,D,sat in zip(ramp.color_ramp.elements,[.259,.72],[.46,1.479]):
  e.position=D;e.color=(*[v*sat for v in c],1)
 ramp.color_ramp.elements.new(.639).color=(*[v*1.18 for v in c],1)
 ramp.color_ramp.elements.new(.758).color=rgba('b6a397')
 link(m,cl.outputs[0],ramp.inputs[0])
 fleck=node(m,'ShaderNodeTexNoise',-1417,-293)
 fleck.inputs['Scale'].default_value=171.11;fleck.inputs['Roughness'].default_value=.678
 fleck.inputs['Detail'].default_value=3
 link(m,tc.outputs['Object'],fleck.inputs[0])
 p=node(m,'ShaderNodeValToRGB',-1157,-168)
 p.color_ramp.elements[0].position=.198;p.color_ramp.elements[0].color=(.11,.082,.079,1)
 p.color_ramp.elements[1].position=.411;p.color_ramp.elements[1].color=(1,1,1,1)
 link(m,fleck.outputs[0],p.inputs[0])
 mx=node(m,'ShaderNodeMixRGB',-659,334);mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.688
 link(m,ramp.outputs[0],mx.inputs[1]);link(m,p.outputs[0],mx.inputs[2])
 n1=node(m,'ShaderNodeBump',-676,-58)
 n1.inputs['Distance'].default_value=.0124;n1.inputs['Strength'].default_value=.524
 link(m,cl.outputs[0],n1.inputs['Height'])
 n2=node(m,'ShaderNodeBump',-359,-274)
 n2.inputs['Distance'].default_value=.0028;n2.inputs['Strength'].default_value=.471
 link(m,n1.outputs[0],n2.inputs['Normal'])
 link(m,fleck.outputs[0],n2.inputs['Height'])
 fired.shade(m,mx.outputs[0],n2.outputs[0])
 return m
brickmix=[ceramic(c,i) for i,c in enumerate(
 ('6b5c56','986652','8c665e','8c7566','956d5f','7d645c','b68269','836d60','605856','856961','876259','634f46','ab8572'))]
lime=mat('Lime joints','928a83',.874,noise=76)
lime.node_tree.nodes['Bump'].inputs['Strength'].default_value=.46
lime.node_tree.nodes['Bump'].inputs['Distance'].default_value=.0061
redfloor=pbr('Aisle patina','grey_plaster',1.86,(.386,.237,.293),.188,.192,coat=.674)
redfloor.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.126
cr=random.Random(913)
def brick(side,x,Y,z,W,m):
 # Cross sections around an uneven, chamfered fired face. The wall normal points into the corridor.
 hw=W*.5;hh=cr.uniform(.033,.03496)
 outline=[]
 corners=[(-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)]
 for n,(a,b) in enumerate(corners):
  A,B=corners[(n+1)%4]
  for f in ((.026,.143,.367,.617,.817,.957) if n%2==0 else (.089,.477,.91)):
   v=cr.uniform(-.0016,.0016)
   outline.append((a+(A-a)*f+v,b+(B-b)*f+cr.uniform(-.0018,.0018)))
 N=len(outline);pts=[];inds=[];a=cr.uniform(-.017,.016)
 for j in range(3):
  for u,v in outline:
   r=0 if j==0 else cr.uniform(.0004,.0018) if j==1 else cr.uniform(.0018,.0041)
   h=u*(1-r/hw);k=v*(1-r/hh)
   X=side*(x+[.032,.0036,0][j]+cr.uniform(-.00052,.00052))
   pts.append((X,Y+h-a*k,z+k+a*h))
  if j:
   for i in range(N):
    q=(j-1)*N+i;t=(j-1)*N+(i+1)%N
    inds.append((q,t,t+N,q+N))
 # Even triangulation across the front helps prevent shimmering along thin edges.
 pts.append((x*side,Y,z))
 for i in range(N):inds.append((N*2+i,N*2+(i+1)%N,3*N))
 if side>0:inds=[tuple(reversed(f)) for f in inds]
 first=len(verts)
 part(pts,inds[:N*2],m,True)
 part(pts,inds[N*2:],m,False)
 brick_spans.append((first,len(verts),1))
slab(0,9.042,5.741,MIDDLE+.427,10.915,.356,jet)
slab(0,9.03,5.926,MIDDLE+.396,10.891,.018,redfloor)
slab(0,14.468,5.935,MIDDLE+.396,.038,.005,reflector)
for j in range(10):post((j-4.5)*.226,14.468,5.937,5.9385,.004,grip,12)
slab(0,3.721,5.751,MIDDLE+.02,.367,.362,redfloor)
for k in sides:
 slab(k*1.979,3.707,6.981,2.163,.153,2.872,panel)
 for ix in range(1,10):
  y=rowY(ix);z=rowZ(ix)
  for ya,yb,drop in treads():
   H=z-drop-5.935
   mid=y+(ya+yb)*.5
   slab(k*(W+.102),mid,5.935+H*.5,.185,yb-ya,H,lime)
   slab(k*(W+.088),mid,z-drop-.002,.171,yb-ya-.003,.015,trim)
   slab(k*(W+.085),y+yb-.0215,z-drop+.004,.166,.023,.006,reflector)
   for r in (0,1):
    first=len(verts)
    slab(k*(W+.087),y+yb-.0005,z-drop-.0365-.075*r,.171,.011,.067,cr.choice(brickmix))
    brick_spans.append((first,len(verts),0))
  # Butt the last two rows of bricks against the actual edge of the half-step.
  for b in range(4*ix):
   limit=split if b>=4*ix-2 else .445
   joints=[-.445,-.335,-.113,.109,.331,.445] if b%2 else [-.445,-.2225,0,.2225,.445]
   for p0,p1 in zip(joints,joints[1:]):
    p1=min(p1,limit)
    if p1-p0<=.009:continue
    z0=5.935+(b+.5)*.07525
    brick(k,W+cr.uniform(-.003,.003),y+(p0+p1)/2,z0,p1-p0-.005,cr.choice(brickmix))
  if ix in (3,6,8):
   green=mat('Caution plate %s %i'%(k,ix),'395330',.47)
   slab(tread_mid*k,y+.451,z-.231,.304,.011,.124,green)
   text('小心台阶',(tread_mid*k,y+.46,z-.226),.217,.047,lime,pi,'msyhbd.ttc',.0016,.00007)
   for t in sides:slab(tread_mid*k,y+.459,z-.231+t*.051,.284,.001,.002,lime)
 # Side returns under the booth meet the back of the two gallery leaves.
 slab(k*(W+.116),4.634,7.134,.212,1.934,2.398,lime)
 for b in range(32):
  for j in range(10):
   ya=max(3.649,3.649+(j-.5*(b%2))*.224);yb=min(5.585,3.649+(j+1-.5*(b%2))*.224)
   if yb>ya+.01:brick(k,W+cr.uniform(-.003,.003),(ya+yb)/2,5.936+(b+.5)*.075,yb-ya-.005,cr.choice(brickmix))
for y in (4.026,4.955):
 post(0,y,8.344,8.382,.081,ivory,16)
 light('Tunnel downlight',(0,y,8.324),'fff7ee',13.7,.197).visible_glossy=True
# BV1y54E6fEU9 00:21 and BV1Cq4h6aETf P9 27:11 show hinges at the
# brickwork, with the seven inlays just outside. There is only one jamb.
header_y=3.676
for b in range(4):
 for j in range(9):
  a=max(-W,-W+(j-(b%2)*.5)*MIDDLE/8);B=min(W,-W+(j+1-(b%2)*.5)*MIDDLE/8)
  if B>a+.01:
   first=len(verts)
   slab((a+B)/2,5.748,8.396+.075*b,B-a-.006,.035,.068,cr.choice(brickmix))
   brick_spans.append((first,len(verts),0))
slab(0,header_y,8.216,MIDDLE+.017,.125,.224,grip)
slab(0,header_y,8.345,MIDDLE+.022,.143,.044,panel)
slab(0,header_y+.066,8.213,.409,.022,.147,jet)
text('安全出口',(0,header_y+.079,8.245),.227,.047,exitgreen,pi,'simhei.ttf',.0016,0)
text('E X I T',(0,header_y+.079,8.185),.146,.036,exitgreen,pi,'arialbd.ttf',.0015,0)
for k in sides:
 slab(.169*k,header_y+.079,8.206,.019,.004,.036,exitgreen)
 slab((W-.029)*k,header_y,7.019,.065,.138,2.168,bronzewood)
 slab((W-.053)*k,header_y+.069,7.019,.026,.008,2.168,grip)
 for z in (6.248,7.027,7.953):
  slab(k*(W-.036),header_y+.077,z,.036,.014,.089,reflector)
  for j in sides:tube((k*(W-.036),header_y+.086,z+.027*j),(k*(W-.036),header_y+.09,z+.027*j),.003,ink,8)
light('Passage wash',(0,10.442,9.28),'ffe7d5',66,1.774,(0,6.035,7.193))
light('House entry',(0,3.782,7.779),'fffbf3',35,1.131,(0,8.531,6.604))
entrance=finish('Level entrance | exposed brickwork and step returns')
fired.bind(entrance,brick_spans)
entrance['Brick-to-brick / m']=MIDDLE
entrance['Scale']='Estimated from November 22 P15, 30:26–30:30 and the existing gallery doorway.'
del brick_spans
# Along the LEFT wall when walking towards the stage. The same plaque
# appears at screen right in the November reverse. No matching plaque on
# the other wall in BV1Wihy6LE9E 01:56 or BV15Z421e7La 01:11.
def guide():
 y,z=6.757,5.935+.648
 x=-W+.015
 rim=mat('Brushed guide edge','bfc1bd',.25,.46,noise=122)
 glass=mat('Smoked edge · aisle','091713',.18,.12,coat=.31)
 phosphor=lit('Aisle pictogram','03d58a',3.892)
 slab(x-.007,y,z,.019,.344,.163,grip)
 slab(x+.004,y,z,.006,.338,.157,rim)
 slab(x+.008,y,z,.003,.32,.14,glass)
 def panel(d,h,w,k,m=phosphor):
  slab(x+.0102,y+d,z+h,.00083,w,k,m)
 def stroke(a,b,w):
  u,v=a;g,j=b
  slab(x+.0109,y+(u+g)/2,z+(v+j)/2,.00077,hypot(g-u,j-v),w,phosphor,(atan2(j-v,g-u),0,0))
 # A fine aluminium rim and two countersunk fixings catch the light.
 for s in (-1,1):
  tube((x+.0071,y+.1645*s,z),(x+.0077,y+.1645*s,z),.0026,grip,12)
 panel(-.091,.003,.06,.011)
 for s in (-1,1):stroke((-.123,.003),(-.101,.003+.021*s),.0092)
 panel(.000,.057,.094,.0085)
 panel(-.043,.003,.0085,.106);panel(.043,.003,.0085,.106)
 tube((x+.01075,y-.013,z+.032),(x+.0115,y-.013,z+.032),.0091,phosphor,18)
 for a,b,w in [
  ((-.005,.022),(.008,-.006),.016),((-.004,.015),(-.021,.016),.009),((-.021,.016),(-.03,.001),.008),
  ((.002,.016),(.018,.026),.008),((.018,.026),(.031,.009),.008),
  ((.006,-.005),(-.013,-.019),.012),((-.013,-.019),(-.029,-.049),.011),
  ((.003,-.005),(.019,-.03),.011),((.019,-.03),(.034,-.03),.011)]:
  stroke(a,b,w)
 # The tiny two-line label is inferred from the existing header sign.
 text('安全出口',(x+.0106,y+.102,z+.010),.089,.0208,phosphor,pi/2,'simhei.ttf',.00032,0)
 text('E X I T',(x+.0106,y+.102,z-.011),.051,.0123,phosphor,pi/2,'arialbd.ttf',.00032,0)
 finish('红砖通道  /  左墙低位灯牌',.00033,2)
guide()
# The red retractable lane appears for the farewell. In the October 1–4
# vlog at 08:20 the floor between the bricks is clear. Keep the permanent
# black handrails separate so this switch cannot affect them.
from joinery import axis_profile
cord=mat('Exit lane strap','ad1f37',.569,fabric=.27)
belt_case=mat('Stanchion housing','18181a',.348,.318,noise=155)
belt_foot=mat('Stanchion rubber','202024',.62,.07)
def farewell():
 posts=[(.382,4.896),(.418,7.273),(.422,9.661),(.421,12.061)]
 for x,y in posts:
  axis_profile((x,y,5.935),(0,0,1),[(.002,.149),(.006,.152),(.012,.15),(.015,.145)],belt_foot,52)
  axis_profile((x,y,5.935),(0,0,1),[(.014,.146),(.018,.146),(.022,.129),(.031,.069),(.037,.036),(.046,.032),(.051,.026),(.797,.026),(.801,.031),(.81,.031),(.812,.044),(.919,.044),(.923,.045),(.927,.043)],belt_case,40)
  for u in sides:
   slab(x,y+.047*u,6.805,.017,.012,.081,grip)
   slab(x,y+.054*u,6.807,.01,.003,.066,belt_foot)
  post(x,y,6.862,6.863,.039,grip,40)
 for i,((x0,y0),(x1,y1)) in enumerate(zip(posts,posts[1:])):
  # A small sag, visible stitch and rounded black lock shoe at the post.
  for j in range(24):
   def pt(v):return V((x0+(x1-x0)*v,y0+.052+(y1-y0-.104)*v,6.804-(.019+i*.003)*sin(pi*v)))
   p,q=pt(j/24),pt((j+1)/24)
   part([p-V((0,0,.028)),q-V((0,0,.028)),q+V((0,0,.028)),p+V((0,0,.028))],[(0,1,2,3)],cord,False)
   for d in sides:tube(p+V((0,0,d*.0278)),q+V((0,0,d*.0278)),.00067,cord,6)
 return finish('击掌时的移动隔离柱 · 红色伸缩带 / Farewell lane')
queue=farewell()
ctrl=obj('红砖通道  /  入场与击掌',None,(.381,4.899,6.887))
ctrl.empty_display_size=.105
ctrl['击掌围栏']=False
ctrl.id_properties_ui('击掌围栏').update(description='进场时关闭。打开可显示散场用的活动柱和红色伸缩带。')
for attr in ('hide_render','hide_viewport'):
 dr=queue.driver_add(attr).driver
 v=dr.variables.new();v.name='farewell';v.type='SINGLE_PROP'
 v.targets[0].id=ctrl;v.targets[0].data_path='["击掌围栏"]'
 dr.expression='1 - farewell'
import terrace
terrace.install()
for s in sides:
 for i in range(10):slab(s*7.824,14.052-i*.89,rowZ(i)-.227,.078,.89,.454,wine)
 # Brass hardware, rounded rail returns, lower kick plates at the first row.
 for zh in [.612,.902]:
  pts=[]
  for j in range(14):
   a=j*pi/26
   pts.append((s*hand_x,14.214+.13*sin(a),5.835+zh-.135*(1-cos(a))))
  pipe(pts,.032,grip,12)
 post(s*hand_x,14.343,5.932,6.608,.033,grip)
 post(s*hand_x,14.343,5.932,5.968,.062,grip,16)
 # Handrail along the centre steps, plus top mid-height crossbars
 for z in (.61,.899):
  tube((s*hand_x,14.214,5.836+z),(s*hand_x,5.69,8.795+z),.032,grip)
 for i in range(11):
  y=14.141-.846*i;z=5.762+.292*i
  post(s*hand_x,y,z,z+1.009,.022,grip)
 for y in (7.44,11.09):
  light('Aisle guide',(s*(hand_x-.032),y,6.83+(14-y)*.335),'ffd197',5,.36,(0,y,4))
finish('Stepped rake · ten rows and centre rail',.005)

# Cushions are lofted as rounded profiles, with the back curving gently around the shoulders.
coll('12  ·  观众席  /  10 × 24')
def upholster(profiles,m,axis='Z',bow=.026):
 pts=[];fs=[];N=24
 for z,w,d,ofs,corner in profiles:
  for i in range(N):
   a=(i//6+i%6/5)*pi/2
   x=cos(a)*corner+(w-corner)*(1 if i//6 in (0,3) else -1)
   y=sin(a)*corner+(d-corner)*(1 if i//6 in (0,1) else -1)
   if axis=='Z':pts.append((x,y+ofs+bow*(x/.211)**2,z))
   else:pts.append((x,z,ofs-y-.009*(1-(x/.22)**2)))
 for j in range(len(profiles)-1):
  for i in range(N):
   a=j*N+i;b=j*N+(i+1)%N
   fs.append((a,b,b+N,a+N))
 fs.append(tuple(range(N-1,-1,-1)));fs.append(tuple(range(len(pts)-N,len(pts))))
 part(pts,fs,m,True)
def chair(m):
 # press-moulded wood shell and underseat pan
 upholster([(.27,.171,.014,-.152,.011),(.309,.207,.017,-.179,.012),(.454,.227,.019,-.191,.013),(.87,.23,.018,-.268,.015),(.928,.224,.015,-.273,.01),(.962,.202,.012,-.271,.01),(.974,.18,.007,-.268,.005)],bronzewood)
 upholster([(-.13,.201,.023,.354,.012),(.128,.208,.026,.36,.018),(.197,.18,.018,.36,.011)],trim,'Y')
 # headrest, bolsters, foam seat
 upholster([(.39,.165,.039,-.104,.03),(.437,.202,.056,-.119,.043),(.56,.216,.066,-.133,.05),(.82,.214,.063,-.182,.049),(.924,.214,.052,-.205,.046),(.961,.195,.045,-.216,.04),(.977,.172,.032,-.226,.028),(.981,.15,.017,-.229,.014)],m)
 upholster([(-.117,.165,.037,.414,.027),(-.062,.209,.054,.418,.049),(.097,.222,.059,.425,.05),(.222,.213,.056,.429,.042),(.256,.196,.048,.426,.032),(.278,.177,.023,.427,.018)],m,'Y')
 # Separate velour headrest, top lip of plywood, two small mounting legs.
 for k in sides:
  post(.113*k,-.243,.948,1.038,.013,brass,8)
 upholster([(.971,.126,.033,-.251,.024),(.986,.142,.043,-.253,.027),(1.065,.158,.044,-.27,.034),(1.139,.157,.041,-.284,.033),(1.161,.148,.036,-.286,.031),(1.169,.134,.02,-.287,.014)],bronzewood,bow=.018)
 upholster([(.975,.121,.036,-.213,.024),(.981,.138,.049,-.216,.037),(1.003,.15,.056,-.221,.041),(1.064,.159,.059,-.232,.044),(1.126,.159,.053,-.246,.041),(1.154,.154,.044,-.249,.032),(1.163,.142,.036,-.253,.027),(1.169,.129,.014,-.258,.012)],m,bow=.022)
 for k in sides:
  pipe([(.141*k,-.168,.993),(.153*k,-.184,1.033),(.156*k,-.193,1.083),(.153*k,-.204,1.137),(.142*k,-.221,1.157)],.0024,m,6)
 # Welts follow the bow of the upholstered back, with a second seam on the cushion.
 for side in sides:
  edgepath=[(.163,-.088,.431),(.193,-.064,.493),(.201,-.065,.56),(.202,-.097,.718),(.201,-.119,.823),(.198,-.143,.912),(.185,-.166,.953),(.166,-.19,.969)]
  pipe([(side*x,y,z) for x,y,z in edgepath],.0027,m,6)
  pipe([(side*x,y,z) for x,y,z in [(.178,-.068,.461),(.201,.074,.473),(.193,.204,.471),(.184,.241,.463),(.177,.269,.45)]],.0024,m,7)
  X=side*.207
  beam((X,-.084,.063),(X,-.096,.396),.037,.046,ink)
  tube((X,-.076,.318),(side*.243,-.076,.318),.039,brass,12)
  slab(X,-.069,.025,.066,.319,.05,grip)
  for k in [-.164,.038]:
   post(X,k,.038,.053,.021,ink,14)
   post(X,k,.053,.064,.013,edgeMetal,6)
   tor((X,k,.054),.014,.002,edgeMetal,10)
  for k in range(3):slab(side*.207,-.164+.083*k,.281,.017,.035,.023,silver)
  # White fabric identification tab.
  slab(side*.195,-.079,.672,.011,.013,.03,white,(.185,0,0))
 # The back bears a small rounded number sticker below the top edge.
 orb((0,-.3231,1.111),(.044,.0039,.0187),reflector,28,10)
 # Moulded plywood reveals on the backs.
 pipe([(x*.0184,-.276+.023*(x/10)**2,.959-.027*(x/10)**6) for x in range(-10,11)],.005,warmwood,7)
 for j in range(4):
  z=.487+j*.029
  pipe([(x*.026,-.216-.005*j+.016*(x/6)**2,z) for x in range(-6,7)],.003,trim,6)
 return finish('Seat | '+m.name)
edgeMetal=mat('Mount bolt alloy','a49e92',.298,.716)
medal=mat('Brass inlay','cfb073',.38,.685)
enameled=mat('Seat medallion enamel','576348',.337,.37,coat=.389)
def armrest(m):
 pts=[(-.024,y,z) for y,z in [(-.227,.066),(.11,.066),(.151,.206),(.199,.556),(.188,.616),(-.184,.652),(-.201,.453)]]
 extrude(pts,(.048,0,0),m)
 # A bent, rounded beech cap instead of a square block.
 sections=[(-.202,.672,.017,.011),(-.192,.672,.026,.021),(-.154,.669,.032,.025),(-.046,.663,.031,.026),(.064,.654,.031,.027),(.168,.642,.033,.025),(.204,.636,.032,.024),(.219,.631,.026,.019),(.225,.63,.018,.011)]
 upholster([(y,w,d,z,min(.012,d*.83)) for y,z,w,d in sections],warmwood,'Y')
 tube((-.036,-.027,.334),(.036,-.027,.334),.037,brass,12)
 slab(0,.203,.562,.049,.015,.043,medal)
 slab(0,.212,.562,.045,.008,.038,enameled)
 return finish('Shared beech cap · '+m.name,.0034,3)
ra=armrest(cloth);ga=armrest(pewter)
redSeat=chair(cloth);greySeat=chair(pewter)
def plaque(side,num):
 # The end plaque gives the row number. Individual seat numbers remain on the frame.
 x=side*.0271
 tube((x-.004*side,.023,.528),(x+.004*side,.023,.528),.042,medal,28)
 tube((x+.004*side,.023,.528),(x+.005*side,.023,.528),.033,enameled,28)
 tor((x+.004*side,.023,.528),.038,.002,edgeMetal,24,0)
 for k in sides:
  tube((x+.004*side,.023,.528+k*.036),(x+.006*side,.023,.528+k*.036),.003,bronzeFixture,8)
 return finish('Row marker')
bronzeFixture=mat('Seat hardware','635539',.372,.735)
numbers={};rearNumbers={};rearOffsets={}
rowmarks={};rowchars={}
bank=ra.users_collection[0]
prototypes=set(bank.objects)
for row in range(10):
 for side in sides:
  for i in range(12):
   num=2*(i+1)-(1 if side>0 else 0)
   # Seat number increases outwards on each side of the centre aisle.
   x=side*(1.649+i*.537);y=rowY(row)-.037;z=rowZ(row)
   isRed=row==0 or (row==1 and i<11) or (row<5 and i<10)
   o=copy(redSeat if isRed else greySeat,(x,y,z),name=f'Row {row+1:02d} · Seat {num:02d}')
   o['Row']=row+1;o['Number']=num
   rear=V((x,y-.3274,z+1.111))
   if num not in rearNumbers:
    rearNumbers[num]=text(str(num),rear,.0294 if num>9 else .01297,.019,jet,0,'arialbd.ttf',.00039,.000006)
    rearOffsets[num]=rearNumbers[num].location-rear
   else:copy(rearNumbers[num],rear+rearOffsets[num],(pi/2,0,0))
   xo=x+side*.2685
   endStyle=ra if isRed else ga
   copy(endStyle,(xo,y,z))
   if i in (0,11):
    sign=-side if i==0 else side
    xx=x+sign*.2685
    if i==0:copy(endStyle,(xx,y,z))
    if sign not in rowmarks:
     marker=plaque(sign,row+1);rowmarks[sign]=marker;marker.location=(xx,y,z)
    else:copy(rowmarks[sign],(xx,y,z))
    markpos=(xx+sign*.034,y+.023,z+.529)
    if (row,sign) in rowchars:copy(rowchars[row,sign],markpos,(pi/2,0,sign*pi/2))
    else:rowchars[row,sign]=text(str(row+1),markpos,.019 if row<9 else .033,.029,medal,sign*pi/2,'arialbd.ttf',.001,0)
   if num not in numbers:
    numbers[num]=text('%02d'%num,(xo,y+.21639,z+.562),.033,.0207,medal,pi,'ARIALNB.TTF',.00084,.000012)
   else:copy(numbers[num],(xo,y+.21639,z+.562),(pi/2,0,pi))
# Move each seat, its back number, the shared arms, side plaques and
# engraved numerals about their own stations on the same continuous arc.
# Transform only after all linked copies have been made.
for o in bank.objects:
 if o in prototypes:continue
 row=round((14.003-o.location.y)/.89)
 x=round((abs(o.location.x)-1.649)/.2685)*.2685+1.649
 x=copysign(x,o.location.x)
 dy,angle=seat_arc(row,x)
 if not dy:continue
 origin=V((x,rowY(row)-.037,0.))
 o.location=origin+Euler((0,0,angle)).to_matrix()@(o.location-origin)+V((0,dy,0))
 o.rotation_euler.z+=angle
for o in [ra,ga,redSeat,greySeat]:D.objects.remove(o,do_unlink=True)
# Rail position and three special seats in the standing pit
coll('13  ·  站区与杆位  /  Pit')
import pen
pen.install()
import pitchairs
pitchairs.install()
log('House seated')

coll('14  ·  舞台  /  Sprung floor')
floor=pbr('Oiled stage floor','wooden_floor_01',4.29,(.726,.529,.387),.332,.063,coat=.293,rot=pi/2)
floor_bsdf=floor.node_tree.nodes['Principled BSDF'].inputs
floor_bsdf['Coat Roughness'].default_value=.205
floor_bsdf['Specular IOR Level'].default_value=.467
floor_bsdf['Anisotropic'].default_value=.229
arch=mat('Warm porcelain','efe4d0',.34,.12,noise=42,coat=.16)
lip=mat('Satin champagne','c19761',.28,.66)
stainless=mat('Gunmetal baffle','2d3037',.39,.64,noise=74)
lilac=lit('Letter faces','94d0ff',2.93)
pipewhite=lit('Cove','ffe8c9',2.4)
pinwhite=lit('Rig white','ffeddd',3.75)
ceiling=lit('Rig downlight','ffefe6',2.15)
bluebeam=lit('InGaN LED','409cff',8)
purplebeam=lit('Iris LED','aa57ff',6)
lightgold=lit('Matrix bulb','ffe1aa',8.7)
from stageplan import Z,apron
import deck
deck.install()
import monitors
monitors.install()
# Fluted side piers, inset double header with radiused outer corners.
coll('15  ·  镜框  /  Proscenium')
import proscenium
prism=proscenium.install()
# LED scenery. A narrow strip of warm blinders is visible behind the opening.
coll('16  ·  LED 与灯阵  /  Light wall')
# The movable centre display is above the performance line before the standby cue.
# Behind it sit the steel louvres and paired 25-cell incandescent matrices.
from lightingwall import install
install(Z,lightgold,stainless,jet,ink)
log('Stage')

coll('17  ·  灯光桥与音响  /  Rig')
import fixedrig
fixedrig.install()

import houseaudio
houseaudio.install()

# Ordinary working light from the high side rails. The house fades on
# approach. At overture the screen wall and practical cues set the floor.
for s in sides:
 for y,z,watts,tint in [(10.32,10.879,78,'f8efe5'),(15.346,9.978,87,'fff0de'),
                         (18.443,9.193,82,'fff1e7'),(21.818,8.496,77,'fff2e3')]:
  o=light('Aisle practical',(6.785*s,y,z),tint,watts,(2.451,1.698),(8.415*s,y+.325,z-3.616))
  o.visible_glossy=False
 for y,z in [(17.479,10.451),(20.486,9.684)]:
  o=light('Bridge practical',(s*3.342,y,z),'fff5f1',124,(3.327,1.923),(s*3.313,21.868,5.275))
  o.visible_glossy=False
for s in sides:
 light('Porcelain arc',(s*4.085,22.576,7.109),'ffd69e',59,(1.26,3.64),(4.085*s,24.2,7))
 light('LED return',(s*6.468,23.581,7.15),'5042ff',170,(2.884,3.889),(s*5,19,5.19))
 light('Side fill',(s*6.174,16.307,9.419),'ffc084',138,3.89,(s*2,9,7.51))
 light('Wing',(s*8.264,21.4,8.91),'7887ff',215,2.16,(1.3*s,20,5.318))
 light('Booth practical',(s*1.37,4.366,10.238),'4b9bff',13,(2,.78),(s*1.5,7,9.351))
# Soft violet spill, balanced for the close view on the first row.
light('Seat spill',(3.356,15.262,7.963),'ffdbc6',31,1.76,(2.947,14.113,6.443))
light('Seat spill',(1.262,13.202,7.486),'739eff',25,1.331,(3.145,14.083,6.628))
light('Audience wash',(0,16.73,9.84),'ffe8d6',224,(8.8,2.7),(0,9.179,7.694))
light('Blue floor',(0,25.388,6.023),'2117ff',68,(4.437,.423),(0,21.604,5.32))
light('Centre lintel',(0,23.885,7.932),'352ff3',4.67,(6.769,.037),(0,24.176,7.914))
light('Screen reflection',(0,25.478,6.94),'4360ff',225,(4.29,2.5),(0,21.97,5.31))
log('Rigged')


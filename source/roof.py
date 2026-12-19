"""Theatre roof. Compare validation/roofline.py for the west return.
The roof is not a structural drawing. Service fittings are representative.
"""
from joinery import *
from street import stone,cream,zinc,concrete,frame,grout
from roofdata import HIGH,LOW,OUTSIDE as W,INSIDE as E,START,END,LIP
from random import Random
rng_roof=Random(30711)
membrane=[mat('Mineral felt · '+str(i),c,.767,noise=73) for i,c in enumerate(('565350','5b5956','5a5856','5f5d5a'))]
cooling=mat('Galvanised steel • service deck','97968c',.507,.486,noise=135)
fins=mat('Fine louvres','383435',.434,.621,noise=103)
gasket=mat('Sealed flashing','383331',.734,noise=71)
chalk=mat('Zinc • chalked sheet','bbb9b1',.53,.284,noise=39)
ridge=mat('Zinc • standing seam','777871',.55,.49,noise=124)
alloy=mat('Outdoor cabinets • enamel','d1cfc7',.481,.187,noise=45)
saddle=mat('Pipe wrap','c2bcb4',.638,.045,noise=82)
lime=pbr('West return • lime render','concrete_wall_003',5.626,(.91,.898,.859),.634,.53)
tan=mat('Repaired edges','9d917c',.691,noise=36)

def name(n,bev=0,info=''):
 o=finish('06  ·  '+n,bev,2)
 o['Basis']=info or 'Service detail estimated from the broad roof arrangement. No roof survey.'
 return o

def felt(x0,x1,y0,y1,h):
 # Overlaid runs with narrow sealed laps and an occasional short patch.
 # The exposed strip stops against the return, rather than disappearing under it.
 count=max(1,round((y1-y0)/.925));pitch=(y1-y0)/count
 for j in range(count):
  y=y0+(j+.5)*pitch
  z=h+.009+rng_roof.uniform(-.001,.001)
  x=(x0+x1)*.5
  slab(x,y,z,x1-x0,pitch-.003,.031,rng_roof.choice(membrane))
  slab(x,y-.5*pitch,h+.023,x1-x0,.026,.023,gasket)
  if x1-x0>7:
   seam=x+rng_roof.uniform(-2.84,2.84)
   slab(seam,y,h+.029,.017,pitch-.022,.012,membrane[0])
   if j%3==2:slab(seam-.143,y+.104,h+.031,.211,.16,.009,ridge)
def coping(x0,x1,y0,y1,h):
 width=x1-x0;dep=y1-y0
 x=(x0+x1)*.5;y=(y0+y1)*.5
 slab(x,y,h+.135,width,dep,.312,stone)
 slab(x,y,h+.293,width+.052,dep+.052,.031,zinc)
 if width>dep:
  for s in sides:slab(x,y+s*(.5*dep+.021),h+.263,width,.013,.073,ridge)
 else:
  for s in sides:slab(x+s*(.5*width+.021),y,h+.263,.013,dep,.073,ridge)
 n=max(1,round(max(width,dep)/1.49))
 for j in range(1,n):
  t=j/n
  if width>dep:slab(x0+t*width,y,h+.316,.033,dep+.057,.016,ridge)
  else:slab(x,y0+t*dep,h+.316,width+.057,.033,.016,ridge)
def drain(x,y,h):
 post(x,y,h+.023,h+.037,.128,fins,32)
 tor((x,y,h+.04),.133,.016,cooling,36)
 for i in range(9):
  q=(i-4)*.023
  l=sqrt(.121*.121-q*q)
  slab(x+q,y,h+.046,.012,2*l,.012,silver)
def base():
 # Cover the street slab plus the flat auditorium. The L-shaped western wing is separate.
 felt(-9.163,9.161,.281,START,HIGH)
 felt(E,9.161,START,END,LOW)
 felt(-9.163,9.161,END,31.026,LOW)
 for x in [-9.182,9.139]:
  coping(x-.119,x+.119,.29,START,HIGH)
  coping(x-.119,x+.119,END if x<0 else START,30.992 if x<0 else 27.173,LOW)
 coping(-9.197,9.185,.28,.477,HIGH)
 coping(-9.185,W,START-.176,START,HIGH)
 coping(E,9.186,START-.176,START,HIGH)
 coping(-9.184,7.024,30.803,31.003,LOW)
 for x in (-8.767,8.777):
  drain(x,.78,HIGH);drain(x,6.624,HIGH)
 for x,y in [(-8.76,21.981),(-8.76,30.412),(8.747,7.641),(8.749,26.172),(4.163,30.29),(E+.445,7.643)]:
  drain(x,y,LOW)
 # Folded aprons over the change in levels.
 slab((E+9.04)/2,7.249,12.208,9.04-E,.041,.246,zinc)
 slab((E+9.04)/2,7.313,12.133,9.04-E,.175,.034,zinc)
 slab(6.487,7.24,13.823,.136,.262,3.478,zinc)
 name('卷材与压顶  /  Flat roofs')
def west():
 x=(W+E)*.5; d=END-START; y=(START+END)*.5
 top=HIGH-.176
 # Outboard service wall, inward return and solid northern end.
 # No speculative occupied storey or connecting doorway underneath.
 slab(W+.117,y,(top+12.036)*.5,.234,d,top-12.036,lime)
 slab(E-.117,y,(top+12.036)*.5,.234,d,top-12.036,stone)
 slab(x,END-.112,(top+12.036)*.5,E-W-.462,.224,top-12.036,lime)
 slab(x,y,HIGH-.103,E-W,d,.193,stone)
 # A narrow setback over the side wall and its rolled weather strip.
 slab((-9.369+W)*.5,y,12.032,W+9.369,d,.247,lime)
 slab((-9.411+W)*.5,y,12.174,W+9.411,d,.039,ridge)
 slab(-9.394,y,12.133,.027,d,.088,zinc)
 slab(E+.012,y,12.216,.037,d,.237,zinc)
 slab(E+.089,y,12.153,.194,d,.031,zinc)
 slab(x,END+.009,12.214,E-W,.041,.249,zinc)
 slab(x,END+.089,12.151,E-W,.193,.036,zinc)
 # Return edge visible at 01:16–01:24 in the July walk.
 slab(W-.032,y,HIGH-.126,.1199,d,.220,zinc)
 slab(W-.087,y,HIGH-.13,.011,d,.19,ridge)
 for i in range(12):
  q=START+(i+.5)*d/12
  slab(W-.098,q,HIGH-.099,.021,.047,.226,cooling)
  slab(W-.088,q,HIGH-.011,.175,.048,.023,cooling)
 o=name('西侧高屋面  /  West return',.0052,'West mass checked against a 2023 aerial and the July 2026 skyline. Depth and level approximate.')
 o['Lip / m']=list(LIP)
 felt(W+.028,E-.028,START,END,HIGH)
 for cx in [W+.079,E-.079]:coping(cx-.09,cx+.09,START,END,HIGH)
 coping(W+.161,E-.161,END-.16,END,HIGH)
 for t in (7.43,11.896,15.425,18.852):
  slab(x,t,HIGH+.091,E-W-.332,.124,.147,concrete)
  slab(x,t,HIGH+.177,E-W-.297,.14,.029,zinc)
  for side in sides:slab(x+side*((E-W)*.5-.23),t,HIGH+.229,.132,.157,.109,ridge)
 drain(W+.394,END-.408,HIGH);drain(E-.433,START+.756,HIGH)
 name('西侧折边与分仓  /  Raised bays',.0026)
 # Vertical frames face the centre of the roof. Only broad tonal divisions
 # are legible from above; do not cut rooms into the auditorium.
 for j,(a,b) in enumerate([(7.44,11.75),(12.04,15.27),(15.53,18.714),(18.997,21.204)]):
  a+=.204;b-=.188;cy=(a+b)*.5
  slab(E+.006,cy,13.848,.033,b-a,1.941,chalk)
  slab(E+.043,cy,12.893,.211,b-a+.075,.067,concrete)
  for t in [a,b]:slab(E+.034,t,13.83,.068,.067,1.949,grout)
  slab(E+.027,cy,14.75,.089,b-a,.047,zinc)
  if j in (0,2):
   t=a+.474
   slab(E+.035,t,14.183,.053,.767,.548,gasket)
   for i in range(7):slab(E+.081,t,13.971+.071*i,.142,.73,.043,ridge,(0,.196,0))
  top=HIGH-.044
  post(E+.079,a-.146,12.119,top,.041,ridge,14)
  for h in [12.413,13.568,14.781,15.076]:
   tor((E+.079,a-.146,h),.042,.0095,cooling,16)
   slab(E+.051,a-.146,h,.093,.081,.038,zinc)
 name('内折墙面与水落管  /  West upstand',.002)


def service_edge():
 # The July view of the west wall shows white render, a capped return, a
 # caged ladder top and a downpipe. The lower wall is behind the hoarding.
 x=-9.398
 slab(x+.015,3.589,7.729,.031,7.112,15.431,lime)
 slab(x+.015,14.153,5.96,.031,14.015,11.877,lime)
 slab(x+.015,26.086,5.96,.031,9.841,11.877,tan)
 for t,height in [(.313,15.421),(7.161,11.93),(21.23,11.878),(30.871,11.87)]:
  post(x-.095,t,.213,height,.058,concrete,18)
  for i in range(11):
   h=.453+1.873*i
   if h>height-.18:break
   post(x-.095,t,h,h+.073,.067,zinc,16)
   slab(x-.037,t,h+.021,.087,.092,.043,ridge)
   for s in sides:slab(x-.022,t+s*.07,h+.021,.039,.071,.043,zinc)
 for y in [7.115,21.175]:
  slab(x-.013,y,6.03,.047,.125,11.74,tan)
  slab(x-.037,y+.049,6.024,.019,.022,11.749,zinc)
 for y,h in [(7.012,15.392),(21.41,12.281),(30.866,12.281)]:
  slab(x-.049,y,11.796,.12,.323,.103,concrete)
  slab(x+.01,y,(11.754+h)*.5,.16,.188,h-11.754,ridge)
 # The front stack ends earlier than the return, with its own drip.
 slab(-9.413,3.584,HIGH-.173,.145,7.124,.14,zinc)
 slab(-9.372,3.584,HIGH-.084,.245,7.124,.044,ridge)
 name('西墙粉刷及雨落管  /  West render',.0027)
 y=5.846
 ext=-9.628
 for s in sides:
  yy=y+s*.237
  post(ext,yy,11.044,16.736,.0202,ridge,13)
  for j in range(5):
   h=11.193+1.061*j
   tube((ext,yy,h),(x,yy,h),.0214,ridge,10)
   slab(x-.016,yy,h,.026,.116,.169,zinc)
   for k in sides:tube((x-.039,yy,h+k*.056),(x-.024,yy,h+k*.056),.012,cooling,6)
  round_path([(ext,yy,16.736),(ext+.021,yy,16.822),(ext+.084,yy,16.871),(-9.206,yy,16.871),(-9.133,yy,16.851),(-9.104,yy,16.743),(-9.104,yy,HIGH+.286)],.023,zinc,12)
 for j in range(16):
  h=11.106+.307*j
  tube((ext,y-.239,h),(ext,y+.239,h),.016,cooling,12)
 for i in range(7):
  h=12.164+i*.621
  ring=[(ext,y-.235,h),(ext-.293,y-.384,h)]
  for j in range(1,16):
   t=j*pi/16
   ring.append((ext-.293-.379*sin(t),y-.384*cos(t),h))
  ring.extend([(ext-.293,y+.384,h),(ext,y+.235,h)])
  round_path(ring,.014,zinc,8)
 for j in [2,5,8,11,14]:
  t=j*pi/16;post(ext-.293-.377*sin(t),y-.384*cos(t),12.147,15.947,.011,ridge,7)
 name('西檐弧形护圈  /  West caged ladder',info='Upper silhouette visible in BV11DNA6YEe3 at 84.533 seconds. Length and foot estimated; unrelated to the exterior stair symbol.')

def condenser(x,y,h,idx,scale=1):
 # The same pressed case serves on both decks. Fan blades sit behind a grille
 # placed clear of the faceted ring; the rain cover is folded over at all edges.
 def pt(a,b,c):return (x+a*scale,y+b*scale,h+c*scale)
 def box3(a,b,c,i,j,k,m):box(pt(a,b,c),(i*scale,j*scale,k*scale),m)
 for s in sides:
  a=s*.341
  box3(a,0,.083,.184,.794,.116,concrete)
  box3(a,0,.151,.142,.582,.028,gasket)
  box3(a,0,.193,.13,.606,.061,ridge)
  for b in [-.264,.264]:tube(pt(a,b,.221),pt(a,b,.258),scale*.016,cooling,6)
 box3(0,0,.793,.998,.536,1.147,alloy)
 box3(0,0,1.387,1.038,.577,.052,alloy)
 box3(0,0,.231,1.013,.548,.049,ridge)
 for a in sides:
  box3(a*.511,0,.839,.022,.448,.889,ridge)
  for j in range(12):box3(a*.526,(j-5.5)*.034,.839,.021,.014,.877,fins)
 for j in range(19):box3(-.121,-.278,.452+.044*j,.645,.023,.021,cooling)
 for a in (-.411,.441):
  for z in [.303,1.283]:tube(pt(a,.27,z),pt(a,.283,z),.01*scale,cooling,6)
 for z in (.532,1.051):
  box3(.318,.275,z,.164,.021,.419,cooling)
  for k in range(5):box3(.318,.294,z+(k-2)*.054,.122,.021,.026,fins)
 for z in (-.104,.104):box3(0,z,1.416,.83,.036,.016,chalk)
 name('机箱与减振座  /  Outdoor %02d'%idx,.0032*scale)
 for z in (.532,1.051):
  a=-.115
  tube(pt(a,.267,z),pt(a,.282,z),.241*scale,fins,40)
  for i in range(4):
   t=.5*pi*i+.134
   p=[pt(a+rad*cos(t+dt),.303+k,z+rad*sin(t+dt)) for rad,dt,k in [(.048,-.044,.011),(.163,-.116,.009),(.214,.087,.006),(.212,.583,0),(.129,.466,-.003),(.048,.275,.004)]]
   part(p,[tuple(reversed(range(6)))],zinc)
  tube(pt(a,.283,z),pt(a,.351,z),.049*scale,cooling,20)
  for j in range(8):tor(pt(a,.343,z),(.048+.0271*j)*scale,.0037*scale,ridge,28,1)
  for k in range(7):
   phase=tau*k/7
   tube(pt(a,.346,z),pt(a+.237*cos(phase),.346,z+.237*sin(phase)),.0044*scale,cooling,6)
 for i in range(2):
  b=.124-i*.164
  round_path([pt(-.515,b,.38),pt(-.574,b,.38),pt(-.605,b,.359),pt(-.632,b,.201),pt(-.641,b,.117),pt(-.741,b,.079),pt(-.741,-.45,.079)],.019*scale,saddle,9)
 name('风机及防护网  /  Grilles %02d'%idx)

def equipment():
 # Placement follows the front right cluster and back row in the oblique
 # aerial. Manufacturer, number and exact arrangement of machines are unknown.
 for j in range(3):condenser(5.048+j*1.368,5.863,HIGH,j+1,1.033)
 for j in range(4):condenser(-1.941+j*1.311,29.817,LOW,j+4,1.026)
 for j,(x,y,h) in enumerate([(-.917,3.334,HIGH),(.519,3.464,HIGH),(8.096,2.721,HIGH),(8.092,3.762,HIGH),(-7.539,29.785,LOW)]):
  for s in sides:
   slab(x+s*.373,y,h+.091,.172,.873,.123,concrete)
   slab(x+s*.373,y,h+.172,.14,.801,.052,gasket)
  slab(x,y,h+.602,1.013,.77,.831,alloy)
  slab(x,y,h+1.026,1.046,.809,.048,alloy)
  for k in range(17):slab(x,y+.391,h+.314+.038*k,.711,.023,.021,ridge)
  post(x,y,h+1.047,h+1.071,.343,fins,40)
  for k in range(10):tor((x,y,h+1.092),.063+.031*k,.0043,cooling,34)
  for k in range(6):
   t=k*pi/3
   tube((x,y,h+1.096),(x+.337*cos(t),y+.337*sin(t),h+1.096),.005,cooling,8)
  post(x,y,h+1.072,h+1.114,.063,zinc,20)
 name('顶出风机群  /  Vertical fans')
 # Bent trunking, two routes raised just off the felt.
 for route,h in [([(-3.371,4.104),(4.265,4.104),(4.265,5.304),(8.074,5.304),(8.074,4.244)],HIGH),
                 ([(-5.14,27.387),(-3.117,27.387),(-3.117,29.114),(3.196,29.114),(3.196,30.559)],LOW)]:
  for a,b in zip(route,route[1:]):
   A=V((*a,h+.152));B=V((*b,h+.152))
   v=B-A
   u=V((v.y,-v.x,0)).normalized();up=V((0,0,1))
   beam(A,B,.267,.119,chalk)
   for k in sides:beam(A+k*.107*u+.057*up,B+k*.107*u+.057*up,.026,.018,ridge)
   n=max(1,round(v.length/.958))
   for i in range(n):
    c=A+v*(i+.5)/n
    beam(c-u*.175-.096*up,c+u*.175-.096*up,.107,.082,zinc)
    beam(c-u*.153+.068*up,c+u*.153+.068*up,.034,.021,cooling)
  for x,y in route[1:-1]:slab(x,y,h+.153,.289,.289,.126,alloy)
 name('架空线槽  /  Service runs',.0025)


def plant():
 # A small pale enclosure behind the crown with a circular roof penetration.
 x=-4.184;y=4.385;h=HIGH
 slab(x,y,h+.669,2.54,2.698,1.317,tan)
 for s in sides:
  slab(x+s*1.248,y,h+.687,.139,2.756,1.374,stone)
  slab(x,y+1.337*s,h+.687,2.567,.151,1.374,stone)
  for j in range(8):
   slab(x+1.331,y+s*.584,h+.523+.086*j,.139,.846,.061,ridge,(0,.235,0))
 slab(x,y,h+1.348,2.733,2.921,.108,chalk)
 for i in range(6):slab(x,y-1.208+i*.483,h+1.411,2.694,.037,.021,cooling)
 post(x+.791,y+.824,h+1.403,h+1.524,.239,zinc,36)
 post(x+.791,y+.824,h+1.524,h+1.531,.198,fins,36)
 for i in range(7):
  b=(i-3)*.052;w=sqrt(.196**2-b*b)
  slab(x+.791+b,y+.824,h+1.54,.016,2*w,.021,ridge)
 for t in [-.78,.27,.87]:
  post(x-1.371,y+t,h+.057,h+1.405,.036,ridge,14)
  for z in [.19,.814,1.296]:slab(x-1.345,y+t,h+z,.084,.062,.041,zinc)
 name('山花后方小间  /  Crown return',.003)
 # Rear corner plant, turned at the southwest corner. The outer street
 # façade and the taller last bay in elevation.py remain the controlling edge.
 p=[(4.942,26.663),(6.868,24.941),(8.982,24.941),(8.982,30.683),(4.942,30.683)]
 def polygon_block(points,z0,z1,m):extrude([(a,b,z0) for a,b in points],(0,0,z1-z0),m)
 polygon_block(p,LOW+.039,13.378,chalk)
 polygon_block(p,13.376,13.597,zinc)
 for a,b in zip(p,p[1:]+p[:1]):
  va=V((*a,0));vb=V((*b,0))
  u=(vb-va).normalized();front=V((u.y,-u.x,0))
  N=max(1,round((vb-va).length/.459))
  for j in range(N):
   q=va+(vb-va)*(j+.5)/N
   beam(q+.014*front+V((0,0,12.122)),q+.014*front+V((0,0,13.36)),.018,.023,cooling)
  for z in [12.171,12.344,13.346]:
   h=V((0,0,z))
   beam(va+front*.032+h,vb+front*.032+h,.078,.094,zinc)
  if va.x>8 or va.y>30 or (vb-va).length<2:continue
  c=(va+vb)/2+front*.032+V((0,0,12.89))
  yaw=atan2(u.y,u.x)
  box(c,(.961,.058,.864),fins,(0,0,yaw))
  for j in range(11):
   q=c+front*.053+V((0,0,(j-5)*.074))
   box(q,(.931,.113,.039),zinc,(.287,0,yaw))
 # Rooftop slab avoids the already modelled street parapet.
 cap=[(4.876,26.623),(6.853,24.87),(9.106,24.87),(9.106,27.161),(6.941,27.161),(6.941,30.777),(4.876,30.777)]
 polygon_block(cap,13.589,13.697,membrane[1])
 for j in range(9):
  b=25.14+j*.67
  if b>30.74:break
  x0=max(4.891,6.85-(b-24.87)*1.105)
  x1=9.059 if b<27.181 else 6.914
  slab((x1+x0)/2,b,13.702,x1-x0,.043,.019,zinc)
 name('后角折面  /  Chamfered housing')
def perimeter():
 # Low caps are spaced along the visible eastern edge. Limit rail to the
 # open portion of the lower deck. Upper and lower runs never float.
 for x,ys in [(8.744,[9.197,13.067,17.048,21.36]),(-8.773,[23.442,26.984])]:
  for y in ys:
   h=LOW+.021
   post(x,y,h,h+.474,.089,zinc,20)
   post(x,y,h+.433,h+.472,.115,frame,20)
   post(x,y,h+.571,h+.608,.147,silver,24,.027)
   for dx in [-.054,.054]:post(x+dx,y,h+.47,h+.591,.01,fins,10)
 for j in range(22):
  y=7.731+.805*j
  post(8.001,y,12.109,13.064,.021,zinc,12)
  slab(8.001,y,12.119,.134,.127,.023,frame)
  for s in sides:post(8.001+s*.044,y,12.122,12.141,.008,cooling,8)
 for z in (12.326,12.65,13.049):tube((8.001,7.711,z),(8.001,24.655,z),.025,zinc,16)
 name('护栏及风帽  /  Deck edges')
def construct():
 base()
 west()
 service_edge()
 equipment()
 plant()
 perimeter()


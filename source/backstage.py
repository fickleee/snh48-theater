"""Independent backstage study based on July and December 2026 official footage.
A removable set. Its position within the building is illustrative.
"""
from core import *
from lobby import acrylic,peach,cream,pearl,ink,white,steel,wood,pale,tile2,mint,lemon,blush,softInk,sea,brushedGold,Cove,roseTube
import makeup as mk
coll('20  ·  化妆间  /  Backstage study')
log('Make-up room')
rr=random.Random(110)
plaster=mat('Backstage emulsion','e6ebee',.73,noise=62)
card=mat('Rattan resin','e99b7d',.421,noise=126)
mirror=mat('Vanity silvering','f6f9ff',.027,.992,coat=.14)
satin=mat('Powder-blue silk','6392c5',.342,.118,fabric=.528)
black=mat('Mirror frame','0b0f14',.214,.248,coat=.387)
enamel=mat('Pewter tube','8c9298',.305,.48,coat=.21)
chip=mat('Beige laminate','caa688',.448,noise=91)
coral=mat('Rose satin','cc2978',.384,fabric=.552)
lac=mat('Lacquer box','46333b',.231,.48,coat=.49)
strap=mat('Elastic band','312934',.585,noise=130)
paper=mat('Tissues','f8f5ef',.776)
backlight=lit('Makeup strip','defbff',5.688)
inks=[mat('Powder '+str(i),c,.698,noise=222) for i,c in enumerate(('eaa181','bc7257','d47f73','745046','f5c8ae','f7dfc7','ed956e','a43b45'))]
# Tiles and floor, matte gypsum shell. X +/- 2.25 in a local set; rear rail on the -Y side.
slab(0,4,-.06,4.83,16,.1,tile2)
for i in range(7):
 for j in range(21):
  x=-2.052+i*.684;y=-1.613+j*.664
  slab(x,y,-.011,.681,.66,.024,pale)
  if j in (3,6,9,12,15,18):slab(x,y-.282,.004,.682,.09,.004,softInk)
slab(0,3.991,3.031,4.942,16.012,.147,plaster)
slab(0,11.887,1.531,4.798,.14,3.17,plaster)
slab(0,-3.854,1.531,4.798,.14,3.17,strap)
for s in sides:
 slab(2.364*s,3.99,1.491,.212,16.056,3.181,plaster if s==1 else cream)
 slab(2.223*s,5.155,.057,.089,13.405,.115,steel)
 slab(1.961*s,5.147,2.86,.763,13.581,.241,plaster)
 slab(s*1.944,.146,1.418,.693,.254,2.89,chip)
frame=mat('Smoked glass · black backing','090d15',.051,.201,coat=.713)
mk.supply_end(frame,mirror,chip,plaster,wood,steel,lemon)
finish('Dressing room · trophy cabinet, flight case and service doors',.0011,2)
# Small service panels under the pinboard seen on the opposite angle.
for j in range(4):
 x=1.171+j*.297
 for k in range(4):
  z=.236+k*.433
  slab(x,.207,z,.294,.213,.429,plaster)
  slab(x,.323,z,.286,.021,.417,steel)
  slab(x-.077,.336,z+.124,.073,.005,.043,paper)
  tube((x+.083,.33,z+.111),(x+.083,.35,z+.111),.011,silver,16)
  for h in range(4):slab(x,.336,z-.108-.013*h,.154,.007,.004,softInk)
slab(1.616,.212,1.787,1.217,.254,.032,plaster)
slab(1.672,.229,2.237,1.128,.133,.854,chip)
# Closely spaced battens in the reflected strip over the wood side.
for j in range(4):
 slab(-1.134+.264*j,4.756,2.858,.014,8.388,.032,steel)
slab(.79,4.835,2.93,.701,7.725,.135,plaster)
# Suspended ceiling. On one side the full-length glossy panel reflects the vanities.
slab(-.753,4.772,2.925,.904,8.503,.074,steel)
slab(-.758,4.777,2.877,.767,8.466,.047,mirror)
slab(-1.475,4.774,2.86,.534,8.485,.085,wood)
for s in [-1,0,1]:
 for j in range(9):
  x=1.354*s;y=1.013+j*1.246
  post(x,y,2.881,2.964,.094,steel,22)
  post(x,y,2.871,2.888,.078,backlight,22)
  if s!=0 and j%2==0:light('Vanity downlight',(x,y,2.83),'f4fcff',24,.256)
for j in range(4):
 y=1.391+j*2.076
 for x in (-1.466,1.621):
  if x>0:continue
  slab(x,y,2.781,.094,1.94,.061,acrylic)
  slab(x,y,2.747,.058,1.864,.024,backlight)
  light('Makeup practical',(x,y,2.714),'e3f5ff',16,(.084,1.816),(x,y,.882))
for y in (1.714,5.193,9.786):
 x=.736
 slab(x,y,2.882,.855,.924,.138,white)
 slab(x,y,2.813,.683,.714,.028,plaster)
 for j in range(4):
  a=j*pi/2
  slab(x+sin(a)*.371,y+cos(a)*.385,2.799,.613,.068,.022,tile2,(0,0,-a))
  for k in [-1,1]:slab(x+sin(a)*(.371+.017*k),y+cos(a)*(.385+.017*k),2.778,.604,.009,.012,steel,(0,0,-a))
 for j in range(17):slab(x,y+(j-8)*.031,2.794,.519,.004,.004,tile2)
for y in [2.936,7.133,10.985]:
 for s in sides:
  tube((0,y,2.779),(1.122*s,y,2.875),.011,enamel)
  post(0,y,2.781,2.897,.019,white)
finish('Dressing room · ceiling cassettes and reflected panels',.003,2)

for side in sides:
 x=side*1.816
 slab(x,4.615,.758,.801,8.533,.082,chip)
 slab(x-side*.391,4.615,.76,.036,8.534,.066,wood)
 slab(side*1.926,4.615,.547,.066,8.467,.349,plaster)
 if side<0:
  for j in range(5):slab(-2.129,4.615,2.252+.114*j,.152,8.537,.111,wood)
  slab(-2.124,4.615,1.47,.142,8.54,1.388,wood)
  for j in range(4):
   slab(-2.05,1.415+2.135*j,1.501,.016,2.132,1.351,mirror)
  # Overshelf lighting is paired with the wood surround only.
  for j in range(4):
   y=1.478+2.037*j
   slab(-1.978,y,2.511,.148,1.979,.052,steel)
   slab(-1.908,y,2.49,.067,1.916,.036,backlight)
 for k in range(mk.positions):
  y=mk.station(k)
  if side==1:
   mk.mirror(2.069,y,.795,.704,1.682,.082,frame,mirror,True,k%2==0)
   if k in (0,5,9):slab(2.048,y+.242,1.752,.019,.041,.086,ink)
  if side>0 and k<2:continue
  slab(side*2.004,y,.861,.096,.692,.119,chip)
  for j in range(2):
   Y=y+(j-.5)*.286
   slab(1.958*side,Y,.869,.036,.151,.082,plaster)
   for t in [-1,1]:slab(1.939*side,Y+t*.011,.872,.007,.005,.016,ink)
   for t in [-1,1]:slab(1.939*side,Y+t*.014+.042,.856,.007,.005,.015,ink,(.482*t,0,0))
  if not k%2:
   for t in sides:
    post(x+.281*t,y-.339,.015,.73,.021,enamel,14)
    post(x+.281*t,y-.339,.004,.034,.024,ink,14)
   slab(x,y-.339,.643,.648,.041,.144,steel)
  slab(side*1.388,y,.753,.021,.073,.032,white)
  for d in [-1,1]:slab(side*1.376,y+d*.008,.752,.006,.004,.016,ink)
finish('Make-up benches · outlets · mirrors · lockers',.001,2)
chairs=(mk.chair(card,enamel,False),mk.chair(card,enamel,True))
# Objects left in use. Drape curves straddle the back of the chair.
accessories=random.Random(170)
def wrap(x,y,angle,n):
 R=Euler((0,0,angle)).to_matrix()
 w=accessories.uniform(.143,.229)
 bias=accessories.uniform(-.035,.029)
 length=accessories.uniform(.289,.517)
 def point(u,v):
  t=u*1.168+1.11*n
  r=.107+.027*sin(7.2*u+1.008*n)+.023*sin(13*u-1.378*n)
  y0=-.28-r*sin(pi*(v-.5))
  z0=.897-length*(.339+v*.856)*abs(2*v-1)**1.596
  z0+=.012*sin(u*5+v*6+n*2)+.022*sin(t)*v+.044*sin(4*u+t)*v**5
  y0+=((.014+.018*v)*sin(13*u-2*v+t)+.011*sin(20*u+t+v*8))*(v-.42)*2
  x0=bias+w*u*(1.03+.024*cos(5*t+2*v)+.132*v)+.021*sin(4*v+n)
  return R@V((x0,y0,z0))+V((x,y,.004))
 color=[satin,strap,black,peach,blush,mint][n%6]
 pts=[point(i/20-1,j/32) for j in range(33) for i in range(41)]
 f=[(i+j*41,i+j*41+1,i+j*41+42,i+j*41+41) for i in range(40) for j in range(32)]
 part(pts,f,color,True)
 for k in [0,32]:
  pipe([pts[k*41+i] for i in range(41)],.0036,color,6)
 for k in [0,40]:pipe([pts[k+41*j] for j in range(33)],.0027,color,6)
 if n%3!=1:
  for k in [30,31]:
   pipe([pts[k*41+i]+R@V((0,-.001,.001)) for i in range(41)],.00174,cream,6)
 for i in range(5):
  t=pts[5+i*7+41*32];tube(t,t+V((0,-.009,-.028)),.0016,cream,5)
for s in sides:
 for j in range(mk.positions):
  if s>0 and j<2:continue
  y=mk.station(j)+rr.uniform(-.041,.044)
  x=(1.057+rr.uniform(-.176,.123))*s
  if (j,s) in [(5,-1),(3,1)]:x-=s*.208;y+=.127
  rot=-s*pi/2+rr.uniform(-.293,.257)
  if (j,s) in [(5,-1),(3,1),(1,1),(7,-1),(2,-1),(6,1)]:wrap(x,y,rot,j+(s>0))
  if (j,s) in [(0,-1),(4,1),(3,-1),(7,1)]:rot+=(-1)**j*.331
  copy(chairs[(j+s)%4!=0],(x,y,.004),(0,0,rot))
for chair in chairs:D.objects.remove(chair,do_unlink=True)
finish('Shawls · rolled hems and fringes')

# Modular prop set. Curved bottles, brushes, coffee cups, mirrored compacts and open palettes.
def bottle(x,y,z,h,r,m):
 tip=rr.choice([cream,blush,steel,peach,ink,brass])
 for k,(z0,z1,r0,r1,mt) in enumerate([(0,.045,.893,1,m),(.045,.75,1,1,m),(.754,.838,.988,.657,m),(.838,.869,.52,.52,tip),(.878,.982,.646,.646,tip),(.981,1,.637,.528,tip)]):
  post(x,y,z+z0*h,z+z1*h,r*r0,mt,12,r*r1)
 post(x,y,z+h*.24,z+h*.604,r+.0007,white if m!=white else blush,12)
 post(x,y,z+h*.475,z+h*.516,r+.0011,tip,12)
 if rr.random()<.392:
  post(x,y,z+h,z+h+.018,.004,steel,9)
  slab(x+.009,y,z+h+.021,.042,.008,.007,tip)
def compact(x,y,z):
 post(x,y,z,z+.016,.051,lac,22)
 post(x,y,z+.013,z+.019,.049,brushedGold,22)
 post(x,y,z+.017,z+.02,.043,rr.choice(inks),22)
 tube((x,y+.056,z+.065),(x,y+.064,z+.066),.051,lac,22)
 tube((x,y+.054,z+.065),(x,y+.052,z+.065),.046,mirror,22)
def brushset(x,y,z):
 post(x,y,z,z+.105,.043,rr.choice([peach,mint,lemon,ink]),16,.056)
 post(x,y,z+.104,z+.105,.051,strap,16)
 for j in range(9):
  a=rr.uniform(0,tau);p=V((x,y,z+.026));v=V((cos(a)*rr.uniform(.028,.103),sin(a)*rr.uniform(.019,.09),rr.uniform(.148,.217)))
  tube(p,p+v*.793,.004,rr.choice([steel,ink,coral,chip,blush]),7)
  tube(p+v*.794,p+v*.9,.006,brass,7)
  tube(p+v*.9,p+v,.007,strap,9,.014)
  orb(p+v,(.014,.014,.013),rr.choice(inks),8,5)
def palette(x,y,z):
 slab(x,y,z+.006,.112,.173,.018,lac)
 for j in range(5):
  for i in range(3):post(x+(i-1)*.032,y+(j-2)*.032,z+.015,z+.017,.013,rr.choice(inks),10)
 slab(x+.062,y,z+.071,.011,.174,.114,lac,(0,.141,0))
 slab(x+.056,y,z+.071,.003,.159,.101,mirror,(0,.141,0))
def cup(x,y,z):
 m=rr.choice([white,peach,mint,blush,softInk])
 post(x,y,z,z+.144,.035,m,18,.051)
 post(x,y,z+.144,z+.157,.052,white,18)
 post(x,y,z+.158,z+.164,.045,cream,18)
 tube((x,y,z+.162),(x+.013,y-.017,z+.236),.004,peach,8)
 tor((x,y,z+.142),.049,.0037,white,19)
def vanity(x,y,z,s):
 # Folded cosmetics pouch, two zip pulls, packet of tissues.
 m=rr.choice([satin,lac,strap,blush,cream,peach,mint,black])
 slab(x,y,z+.051,.146,.213,.101,m)
 for k in range(3):slab(x,y,z+.103+k*.002,.136,.211,.005,m if k<2 else steel)
 for j in range(4):slab(x+.034*j-.052,y,z+.113,.014,.206,.014,m)
 tor((x,y+.104,z+.1),.011,.003,steel,12,0)
 for u in range(3):slab(x+.024*u,y-.112,z+.051,.019,.008,.037,brushedGold)
 if rr.random()>.45:slab(x,y+.037,z+.113,.127,.169,.011,paper,(0,0,.249))
for n in range(9):
 z=.803
 for i in range(rr.randrange(6,11)):
  u=i%5;row=i//5
  bottle(-.156+u*.088+rr.uniform(-.016,.015),-.373+row*.087+rr.uniform(-.02,.016),z,rr.uniform(.092,.231),rr.uniform(.017,.036),rr.choice((peach,blush,mint,white,softInk,lac,acrylic,satin,white)))
 brushset(-.121,.027,z)
 for i in range(4):
  a=rr.uniform(-.117,.134)
  tube((.018,.009+i*.037,z+.009),(.121,.009+i*.037+a,z+.009),.009,rr.choice([softInk,black,steel,chip]),8)
 vanity(.188,.282,z,1)
 if n%2:cup(.21,-.153,z);palette(.04,-.153,z)
 else:cup(.019,.388,z);compact(.196,-.153,z)
 if n%3:compact(.093,.221,z)
 if n%2==0:
  slab(-.193,.264,z+.064,.132,.201,.125,rr.choice([satin,white,peach]))
  slab(-.193,.262,z+.129,.048,.137,.014,paper)
  for j in range(3):slab(-.202+j*.011,.26,z+.168,.006,.11,.071,paper,(.132,(j-1)*.33,-.07))
 slab(.289,-.319,z+.008,.095,.166,.015,rr.choice([peach,paper,strap]),(0,0,-.189))
 slab(.288,-.319,z+.018,.082,.155,.007,black,(0,0,-.189))
 unit=finish('Vanity trays · '+str(n),.001,1)
 for s in sides:
  for j in range(mk.positions):
   if s>0 and j<2:continue
   if (j+int(s>0)*3)%9==n:
    copy(unit,(s*(1.765+rr.uniform(-.033,.012)),mk.station(j),0),(0,0,(pi if s>0 else 0)+rr.uniform(-.054,.063))).scale.y=.721
 D.objects.remove(unit,do_unlink=True)
# Chargers, toiletries, candy wrappers, shopping bags and ribbons at the wardrobe entrance.
def tote(x,y,z,w,h,m):
 q=w*.31
 pts=[];fs=[]
 for j in range(11):
  t=j/10
  for i in range(44):
   a=i*tau/44
   u=cos(a);v=sin(a)
   X=x+copysign(abs(u)**.416,u)*(q+.012*sin(2*a+t*5))+.011*sin(i*1.72)*t
   Y=y+copysign(abs(v)**.367,v)*w*.5+.009*sin(i*3.74)*t**2
   pts.append((X,Y,z+h*t+.013*t*sin(5*a+.1*t)))
   if j:
    p=(j-1)*44+i;b=(j-1)*44+(i+1)%44
    fs.append((p,b,b+44,p+44))
 part(pts,fs,m,True)
 for s in sides:
  pipe([(x+s*q,y+.26*w*cos(a*pi/20),z+h-.019+.131*sin(a*pi/20)) for a in range(21)],.0044,cream,8)
  for k in sides:
   tube((x+s*(q-.013),y+k*.26*w,z+h-.018),(x+s*(q+.014),y+k*.26*w,z+h-.018),.008,steel,8)
 for i in range(7):
  X=x+rr.uniform(-q*.52,q*.52);Y=y+rr.uniform(-w*.42,w*.42)
  orb((X,Y,z+h+.032),(.041,.059,.029),rr.choice([peach,white,mint,satin,strap,blush]),9,5)
for j,s in [(2,1),(3,-1),(5,1),(7,-1)]:
 y=mk.station(j)
 tote(s*1.011,y+.379,.005,.283,.418,[ink,white,blush,cream][(j+s)%4])
for j,s in [(0,-1),(2,1),(2,-1),(4,1),(6,-1),(6,1)]:
 y=mk.station(j)
 tote(s*1.871,y+.287,.807,.224,.213,rr.choice((blush,mint,cream,softInk,ink)))
for j,s in [(2,1),(4,-1),(4,1),(7,1),(0,-1)]:
 y=mk.station(j)
 slab(s*1.891,y+.171,.909,.057,.044,.047,white)
 pipe([(s*(1.865-.441*t/28),y+.171-.226*sin(pi*t/28),.818+.089*(1-t/28)**4) for t in range(29)],.0039,white if j%2 else ink,6)
 pipe([(s*(1.423-.058*sin(4.98*t/40)),y+.317-.146*cos(pi*t/40),.819-.423*sin(.996*pi*t/40)**.307) for t in range(41)],.0039,white if j%2 else ink,6)
for s in sides:
 for j in range(mk.positions):
  if s>0 and j<2:continue
  y=mk.station(j)
  for k in range(accessories.choice([1,2,3])):
   x=s*accessories.uniform(1.457,1.88)
   slab(x,y-.342,.802+.003*k,.121,.052,.004,rr.choice([white,cream,coral,lemon]),(0,0,rr.uniform(-.21,.21)))
  if j in ([0,2,5,7] if s<0 else [1,4,6]):
   x=s*(2.061 if s>0 else 2.041)
   # Cards taped to the edges of the mirrors.
   for k in range(2 if j%3==0 else 1):
    yy=y+.292-.145*k;Z=1.85+.222*sin(j+1.03*s)-.031*k
    slab(x,yy,Z,.0024,.118,.079,lemon if k==0 else blush,(.069,0,0))
    slab(x-.003*s,yy,Z+.032,.003,.051,.024,white,(.118,0,0))
    for h in range(3):slab(x-.002*s,yy,Z+.013-.014*h,.002,.056+.006*h,.001,strap,(.052,0,0))
# Pinboard, coloured ribbons and a waste bin glimpsed from the wardrobe.
for j,(y,z,c) in enumerate([(-.003,1.79,satin),(-.009,1.56,blush),(-.003,1.991,coral)]):
 x=1.837+.102*cos(j*3.087)
 orb((x,y,z),(.02,.017,.021),c)
 for side in sides:
  loop=[(x+side*.088*(1-cos(t*tau/21))*.56,y-.024*sin(t*tau/21),z+.035*sin(t*tau/21)+.017*(1-cos(t*tau/21))) for t in range(22)]
  pipe(loop,.017,c,8)
  pipe([(x+side*(.061*t/13+.006*sin(t*.54)),y-.007*sin(t*.42),z-.144*t/13) for t in range(14)],.011,c,6)
x=1.782;y=-.197
post(x,y,.003,.444,.159,ink,36,.182)
tor((x,y,.444),.184,.013,strap,42)
for j in range(12):
 a=j*tau/12
 orb((x+.111*cos(a),y+.111*sin(a),.444),(.057,.064,.037),rr.choice([paper,white,blush]),7,4)
finish('Backstage • bags, notes, ribbons and power leads')
log('Dressing room furniture')

# Side of the room and wardrobe. No personal items or photographs.
coll('20  ·  化妆间  /  Backstage study')
sheet=mat('Blush curtain','9b737e',.482,fabric=.556)
stageblue=mat('Satin ink','171d2e',.42,fabric=.466)
sequin=mat('Champagne sequins','d8ac53',.289,.62,noise=250,coat=.18)
dusty=mat('Fuchsia trim','823551',.422,fabric=.413)
for s in sides:
 for j in range(6):
  x=s*(.912+j*.202)
  slab(x,.026,2.671,.2,.31,.649,plaster)
 slab(1.596*s,-.058,1.315,1.296,.173,2.573,strap)
 slab(.908*s,-.062,1.402,.128,.234,2.803,ink)
slab(0,-.042,2.581,2.61,.178,.292,graphite:=mat('Pipe black','15161a',.43,.228))
for i in range(7):
 x=-2.064+i*.648
 slab(x,-2.167,2.715,.093,3.543,.119,steel)
for i in range(5):
 y=-.368-.724*i
 slab(0,y,2.701,4.788,.134,.219,graphite)
 if i in [1,4]:
  slab(0,y,2.569,1.012,.117,.046,acrylic)
  slab(0,y,2.552,.945,.098,.032,backlight)
  light('Wardrobe worklight',(0,y,2.464),'dbeaff',48,(1.091,.123),(0,y,.25))
for j in range(4):
 y=-3.219+.419*j
 tube((-2.246,y,2.502),(2.294,y,2.502),.031,[softInk,steel,graphite,white][j],14)
tube((-2.228,-3.286,2.343),(2.2,-3.286,2.343),.029,enamel,14)
def drape(X,Y,w,m):
 pts=[];fs=[];W=104;H=17
 for j in range(H+1):
  v=j/H
  for i in range(W+1):
   u=i/W;wave=sin(19.4*pi*u+.286*v)+.103*sin(41*pi*u+.751*v)
   y=Y+wave*(.041+v*.071)+.033*sin(pi*4*u)
   z=2.293-2.204*v-(1-v)*.096*abs(sin(pi*6*u))-.029*cos(16*pi*u)*v**3
   pts.append((X+(u-.5)*w*(1+.101*v),y,z))
 for j in range(H):
  for i in range(W):
   k=j*(W+1)+i
   fs.append((k,k+1,k+W+2,k+W+1))
 part(pts,fs,m,True)
 for k in range(7):
  x=X+w*(k/6-.5)
  tor((x,Y,2.33),.048,.005,silver,13,0)
  slab(x,Y,2.278,.012,.012,.065,cream)
drape(-1.085,-3.306,2.168,sheet)
drape(.349,-3.298,.767,sheet)
# Rolling rail with dress-shaped garments, hangers and coloured edge binding.
for s in sides:
 y=-1.797+s*1.26
 post(-1.589,y,.086,2.26,.026,steel)
 tube((-1.896,y,.085),(-1.267,y,.085),.026,silver)
 for x in [-1.881,-1.281]:
  tube((x-.032,y,.059),(x+.032,y,.059),.05,rubber,12)
tube((-1.591,-3.063,2.215),(-1.591,-.531,2.215),.029,steel)
for j in range(14):
 y=-2.951+.169*j;x=-1.592
 m=[white,satin,strap,dusty,coral,stageblue,sequin,white][(j+j//6)%8]
 pts=[(x+.052*cos(a/13*pi*1.53),y,2.213+.047*sin(a/13*pi*1.53)) for a in range(14)]
 pipe(pts,.006,silver,6)
 pipe([(x,y,2.181),(x,y,2.094),(x-.264,y,1.939),(x+.264,y,1.939),(x,y,2.097)],.009,enamel,7)
 pts=[];fs=[];N=36
 layers=[(2.066,.113,.016),(1.958,.232,.041),(1.694,.158,.038),(1.501,.183,.039),(1.442,.208,.056),(1.183,.284,.07),(.817-.392*(j%2),.398,.064)]
 for k,(z,r,d) in enumerate(layers):
  for i in range(N):
   a=i*tau/N
   pts.append((x+r*cos(a)+.039*sin(i*1.226)*k/6,y+d*sin(a)+(.011+.005*k)*cos(8*a+.43*j),z+.04*cos(4*a+.761*j)*k/6))
 for k in range(len(layers)-1):
  for i in range(N):
   l=k*N+i;g=k*N+(i+1)%N
   fs.append((l,l+N,g+N,g))
 part(pts,fs,m,True)
 for k in [3,6]:
  pipe(pts[N*k:N*(k+1)]+[pts[N*k]],.009,rr.choice((sequin,white,stageblue)),6)
# Production console and storage drawers
slab(1.585,-3.312,.606,1.193,.571,1.151,black)
for k in range(4):
 for j in range(3):
  x=1.212+.37*j;z=.191+k*.266
  slab(x,-3.005,z,.359,.064,.25,enamel)
  slab(x,-2.968,z,.325,.022,.217,strap)
  for n in range(5):
   slab(x,-2.951,z-.078+n*.033,.272+.025*(n%2),.019,.026,rr.choice([satin,enamel,paper,steel,ink,chip,dusty]),(0,rr.uniform(-.026,.023),0))
  slab(x,-2.942,z+.069,.166,.027,.031,white)
slab(1.576,-3.232,1.198,1.242,.741,.069,enamel)
slab(1.558,-3.32,1.689,1.142,.136,.697,black)
slab(1.557,-3.241,1.688,1.081,.021,.62,stageblue)
for k in [0,1]:
 for j in [0,1]:
  x=1.285+k*.541;z=1.537+.307*j
  slab(x,-3.217,z,.519,.021,.294,lac)
  slab(x,-3.201,z,.49,.012,.26,rr.choice([satin,strap,old:=mat('Preview screen %.2f'%z,'314288',.326,.34,.413)]))
  for n in range(7):slab(x-.18+n*.059,-3.191,z+.085,.024,.006,.024,pearl)
  for n in range(3):
   slab(x+(-1+n)*.164,-3.185,z-.015,.132,.007,.134,[satin,backlight,strap][(n+k)%3])
post(1.571,-3.324,1.181,1.431,.045,steel)
slab(1.476,-2.962,1.256,.794,.203,.045,black)
for i in range(7):
 for j in range(16):slab(1.126+j*.046,-3.029+i*.024,1.282,.038,.022,.012,rr.choice([strap,graphite,ink,plaster if i==0 else graphite]))
for i in range(7):
 for j in range(3):
  y=-2.574+.839*j
  z=.163+i*.31
  slab(1.956,y,z,.552,.789,.034,white)
  m=rr.choice([white,chip,ink,blush])
  slab(1.97,y,z+.141,.472,.679,.224,m)
  slab(1.725,y,z+.165,.017,.176,.058,black if m==white else white)
for j in range(4):
 y=-2.988+j*.837
 post(1.697,y,0,2.342,.019,enamel)
 post(2.212,y,0,2.342,.019,enamel)
# notice board with satin bows at the entrance
slab(1.911,.321,1.524,.692,.053,2.426,wood)
for j,(x,z,c) in enumerate([(1.803,1.654,satin),(2.064,1.689,coral),(1.964,2.083,softInk)]):
 orb((x,.381,z),(.035,.041,.03),c)
 for k in sides:
  orb((x+.054*k,.381,z+.011),(.055,.024,.032),c)
  slab(x+.034*k,.387,z-.083,.047,.016,.159,c,(.096,-.248*k,.117))
for i in range(9):
 tube((1.698+i*.056,.349,2.199),(1.698+i*.056,.382,2.199),.009,brass,7)
slab(1.915,.423,.791,.505,.043,.917,stageblue,(.145,0,-.037))
slab(1.867,.431,.622,.462,.143,.771,dusty,(.176,0,.064))
slab(1.965,.527,.665,.089,.051,.197,paper)
for i in range(5):slab(1.965,.554,.721-i*.017,.068,.006,.006,ink)
for j in range(3):
 x=2.064-.331*j
 post(x,10.504,.012,.047,.104,ink,14)
 post(x,10.504,.044,1.117,.017,steel,12)
light('Wardrobe fill',(.378,-1.77,2.281),'b6daff',34,1.318,(.296,-3.135,1.51))
light('Makeup room diffuse',(-.31,4.233,2.62),'ecf9ff',116,(1.661,6.926),(.01,4.901,1.01))
finish('Wardrobe corner · rails · satin · work monitor')
# Single movable set with local metre coordinates.
collection=D.collections.get('20  ·  化妆间  /  Backstage study')
from datum import STUDY_SHIFT
mount=obj('Backstage · unlocated study',None,(0,15.7,.076+STUDY_SHIFT))
mount['Note']='Independent study, not a measured location'
for ob in list(collection.objects):
 if ob!=mount:ob.parent=mount
log('Backstage study complete')


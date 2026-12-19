"""Street furniture reconstructed as silhouettes from the July walk.
The far anchorage, the reverse faces and unobserved parts of the runs
are representative. The location of the two signs is significant.
"""
from joinery import *
from street import concrete,frame,street_lamp,cream,zinc
from district import cable,wire,roadsign,yellow,blue
r=random.Random(263)
up=V((0,0,1));right=V((1,0,0))
cement=mat('Aged poles','998c80',.726,noise=53)
chalk=mat('Limewashed footing','dcd9ce',.685,noise=111)
binder=mat('Harness tie','171619',.408,.177,noise=73)
white=mat('Street enamel','d3d7d2',.36,.12,noise=75)
tin=mat('Tin plate • bands','adab99',.337,.633,noise=179)
china=mat('Glazed ceramic','706c60',.26,.246,coat=.32)
green=mat('Street cabinet','858482',.439,.531,noise=68)
oxide=mat('Aged rope','393333',.517,.192,noise=128)
grey=mat('Gray insulation','4a4443',.445,.033,noise=187)
signal=mat('Sign red','b81030',.368,.056,coat=.246)
black=mat('Faded black label','241f20',.57,noise=217)
iron=mat('Rail • powder paint','222121',.271,.574,noise=178)
pole=(5.54,-1.69)
left=(-9.79,-1.58)
def line(a,b,c,d,radius,m=cable,samples=16,n=8):
 A,B,C,D=map(V,[a,b,c,d])
 pts=[A*(1-t)**3+B*3*(1-t)**2*t+C*3*(1-t)*t**2+D*t**3 for t in [j/samples for j in range(samples+1)]]
 round_path(pts,radius,m,n)
def hoop(x,y,z,radius,turn=0):
 axis_profile((x,y,z),up,[(-.029,radius),(-.025,radius+.012),(.024,radius+.012),(.027,radius)],zinc,24)
 for a in (turn,turn+pi):
  nv=V((cos(a),sin(a),0));tv=V((-sin(a),cos(a),0))
  cen=V((x,y,z))+nv*(radius+.032)
  box(cen,(.092,.042,.046),zinc,(0,0,a))
  screw(cen+.024*tv,tv,.014,tin,binder)
def tag(x,y,z):
 # Small black reflective label and the narrow index stickers above and below it.
 for Z,w,h,m in [(z,.201,.189,black),(z+.179,.192,.112,white),(z-.189,.213,.147,white)]:
  for t in range(9):
   angle=(t-4)*w/(9*.169)
   slab(x+.168*sin(angle),y-.168*cos(angle),Z,w/9+.00082,.002,h,m,(0,0,angle))
 for col in sides:
  slab(x+col*.042,y-.169,z+.032,.018,.012,.063,white)
  slab(x+col*.042,y-.169,z+.017,.046,.012,.02,white)
 slab(x,y-.169,z-.041,.033,.006,.037,white)
 for j in range(4):
  slab(x,y-.171,z-.224+j*.022,.063+.019*sin(j),.005,.006,green)
 for j in range(6):
  slab(x+(j-2.5)*.019,y-.17,z+.182,.009,.005,.047 if j%2 else .036,green)
def porcelain(p,axis=up):
 profile=[(0,.042),(.028,.038),(.047,.031)]
 for z in [.05,.104,.158]:
  profile.extend([(z,.059),(z+.004,.074),(z+.014,.072),(z+.029,.049),(z+.041,.034)])
 profile.extend([(.217,.034),(.224,.047),(.253,.043)])
 axis_profile(p,axis,profile,china,20)
 tube(p+.213*axis,p+.288*axis,.011,zinc,14)
def standard(x,y,high):
 h=13.06 if high else 11.06
 post(x,y,.096,h,.178,cement,32,.093)
 post(x,y,.086,2.067,.1815,chalk,32,.167)
 if high:tag(x,y,2.921)
 for z in ([1.63,3.842,5.844,5.968,6.019,7.231,8.97,10.716,12.174,12.912] if high else [2.201,3.541,4.192,5.496,6.52,9.754,10.18,10.771]):
  hoop(x,y,z,.18-z*.085/h,z)
 if not high:
  # Black slashes painted on the short amber strip.
  post(x,y,1.058,1.217,.179,yellow,28)
  for k in range(11):
   pts=[]
   for u,v in [(0,0),(.21,0),(.21,1),(0,1)]:
    t=k*tau/11+u-.456*v
    pts.append((x+.184*cos(t),y+.184*sin(t),1.06+.155*v))
   part(pts,[(0,1,2,3)],ink)
 # Crossbars and the staggered row of ribs seen above the pink sign.
 for i,z in enumerate([8.921,10.75,12.24,12.988] if high else [9.37,10.046,10.771]):
  span=1.649 if i==0 else 2.343
  q=x+.113
  for dz in [-.021,.022]:slab(q,y,z+dz,.115,span,.008,zinc)
  slab(q+.024,y,z,.013,span,.05,zinc)
  for side in sides:
   beam((x,y,z-.389),(q,y+span*.339*side,z),.034,.027,zinc)
   screw((q+.059,y+span*.339*side,z),right,.017,tin,iron)
   if i:
    a=V((q,y+side*(span/2-.161),z-.017))
    porcelain(a,-up)
    wire(a-.234*up,(x+.061,y+side*.36,z-.682),.128,.011)
  if i==0:continue
  for k in [-1,0,1]:
   porcelain(V((q,y+k*.783,z+.02)))
   if i==1:wire((q,y+k*.783,z+.278),(x+.105,y+k*.783,z+.681),.023,.009)
 finish('线杆与抱箍  /  Ribbed insulators '+('east' if high else 'west'),.0014,2)
def loops(x,y,z):
 # A bound group of slightly flattened return loops, visible from the corner.
 for j in range(7):
  a=.242+.017*j
  pts=[]
  for i in range(73):
   t=tau*i/72
   U=x-.228+a*cos(t)
   V0=y-.19-.022*j+.121*cos(t)+.017*sin(2*t)
   pts.append((U,V0,z+.984*a*sin(t)+.029*sin(t*2+j*.82)))
  round_path(pts,.0118,cable if j%3 else grey,9)
 for a in [0,.74,2.513,4.264]:
  p=V((x-.228,y-.254,z))
  v=V((cos(a),.43*cos(a)-.49,sin(a)))
  beam(p+v*.203,p+v*.383,.023,.034,binder)
 for j in range(14):
  u,v=r.uniform(-.12,.15),r.uniform(-.045,.088)
  line((x+u,y-.064,z+.081+v),(x-.823+u,y-.475,z+.214),(x-.392+u,y-.551,z-.441+r.uniform(-.41,.214)),(x+.067,y-.037,z+v),.0046 if j%4 else .009)
def across():
 # The thicker trunk goes across the carriageway, not through the frontage.
 x,y=pole
 loops(x,y,5.752)
 for i in range(7):
  q=(i-3)*.012
  a=(x+.072+q,y-.072,5.935+q*.58)
  end=(8.492+q,-11.151,5.623+q)
  line(a,(6.527+q,-4.993,5.45+q),(7.548+q,-8.543,5.355-q),end,.007 if i>2 else .011,grey if i%3 else cable,25)
 for j in range(4):
  v=j*.053
  line((x+v,y,7.618),(x-.74+v,y-.33,6.737-v),(x+.85+v,y-.89,7.946),(10.313,-1.095+v,8.044+v),.009 if j else .014,grey)
  line((x+.117,y,8.971+v),(x-.414+v,y-.394,7.17+v),(x+.413+v,y-.197,6.458+v),(x,y,6.04+v),.011)
 for x,y in [pole,left]:
  for i in range(6):
   z=5.974 if x>0 else 4.196
   line((x+.012*i,y,z-.021*i),(x+.44,y+.148,z-.3-.085*i),(x-.13*i,-.772,z+i*.081),(x*.905,-.174,z+.254),.0067)
 # Dark drops track the edges rather than cutting through the windows.
 for i in range(8):
  h=[8.532,8.557,8.607,9.695,10.786,11.034,11.867,12.581][i]
  y=-1.555+(i%3-1)*(.043 if i<3 else .737)
  for t,(a,b) in enumerate(zip([-50,-32.8,left[0],pole[0],27.43],[-32.8,left[0],pole[0],27.43,52])):
   z=h+[.1,0,-.513,.128,.039][t]
   zz=h+[.0,-.513,.128,.039,.0][t]
   wire((a,y,z),(b,y,zz),.382 if i<3 else r.uniform(.246,.618),.008 if i>2 else .014)
  a0=10.61+(i%3-1)*(.133 if i<4 else .781)
  for a,b in [(-1.22,4.923),(4.923,30.86),(30.86,46.3),(46.3,68)]:
   wire((a0,a,h),(a0,b,h),r.uniform(.2,.632),.009 if i>3 else .015)
 for k in range(14):
  z=5.963+.124*sin(k*1.99);delta=r.uniform(-.223,.223)
  wire((5.574,-1.681,z),(10.398+delta,-.754,6.02+delta),r.uniform(.067,.498),.0057 if k%3 else .012)
  wire((10.398+delta,-.754,6.02+delta),(10.731+delta,4.923,6.236+delta),r.uniform(.098,.308),.006 if k%3 else .009)
  wire((10.731+delta,4.923,6.236+delta),(10.74,30.86,6.588+delta*.688),r.uniform(.568,1.468),.008 if k%2 else .013)
 for i in range(3):
  wire((5.54,-1.69,10.71+i*.512),(19.081,7,11.563+i*.46),.379,.011)
 for k in range(3):
  a=V((10.604+k*.086,-1.071+.364*k,8.512))
  wire(a+right*9.982,a,.107,.0078)
  for j in range(4):
   p=a+right*(1.136+j*2.485)-up*(.107*sin(pi*(1.136+j*2.485)/9.982))
   axis_profile(p,right,[(0,.014),(.032,.043),(.081,.043),(.092,.014)],zinc,12)
 finish('转角线缆  /  Bound loops and street drops')

def turn():
 # A thin silver post next to the poster and a heavier streetlamp at the actual bend.
 x,y=8.74,-1.49
 axis_profile((x,y,.09),up,[(0,.177),(.16,.177),(.21,.118),(4.926,.083),(4.964,.073),(6.472,.067),(6.536,.081),(7.421,.081),(7.44,.071)],tin,36)
 for z in [1.39,4.854,5.282,6.381,6.596]:hoop(x,y,z,.11 if z<2 else .079)
 smooth_box((x,y,7.403),(.238,.178,.173),.024,green)
 slab(x+.015,y-.092,7.406,.196,.028,.112,ink)
 tube((x,y+.085,5.418),(x+.16,y+4.373,5.503),.048,white,20)
 tube((x,y+.085,4.821),(x+.091,y+2.419,5.462),.024,tin,16)
 for k in range(3):
  tube((x+.016+.058*k,y+.644+1.341*k,5.441),(x+.016+.058*k,y+.644+1.341*k,5.376),.038,green)
 x,y=10.398,-.754
 post(x,y,.09,6.411,.142,cement,32,.098)
 for dz in [-.172,.142]:
  tube((x,y,2.907+dz),(x,y+.483,2.907+dz),.032,tin,18)
  tube((x,y+.408,2.907+dz),(x+.123,y+.408,2.907+dz),.026,zinc,18)
 for z in [2.733,3.052,3.801,4.498,5.261,5.902]:
  hoop(x,y,z,.145-z*.006)
 for z in (3.719,4.427):
  slab(x,y-.144,z,.053,.198,.072,tin)
  tube((x,y-.09,z),(x+.16,y-.22,z),.021,green)
 # Offset arm and shallow lamp hood.
 P=V((x,y,6.187));L=P+V((2.554,.03,1.354));B=L+V((.452,0,.017))
 line(P,P+V((.722,.0,1.188)),L-V((.854,0,.085)),L,.039,green)
 tube(L,B,.037,zinc,18)
 orb(B,(.379,.146,.096),green,28,11)
 orb(B-up*.073,(.324,.128,.058),street_lamp,28,10)
 light('Sodium lamp',B-up*.156,'ffca87',153,.51,B-up*6)
 for i in range(5):
  tor((x+.029*i,y+.14,6.271+.012*i),.26-.016*i,.013,cable,48,0)
 # The address 260/258 belongs to the opposite pavement: 108s and 150s of the July clip.
 x,y=6.584,-11.21
 axis_profile((x,y,.125),up,[(0,.11),(.084,.11),(.096,.069),(2.477,.065),(2.639,.096),(2.646,.16),(2.667,.162)],tin,36)
 for z in [.373,1.633,2.532]:
  tor((x,y,z),.067,.007,green,24)
 roadsign((x,y,2.999),0,'嘉兴路','Jiaxing Rd.',[('西','260','W'),('东','258','E')])
 x,y=8.492,-11.151
 post(x,y,.09,5.891,.131,white,32,.087)
 post(x,y,.096,1.68,.136,blue,28,.124)
 hoop(x,y,5.647,.098)
 tube((x,y,5.725),(x+3.31,y,5.725),.043,white,18)
 tube((x,y,5.027),(x+1.147,y,5.725),.027,tin,16)
 for z in (2.878,3.218):
  tube((x,y,z),(x+.186,y,z),.026,green)
 axis_profile((x+.152,y,3.117),right,[(0,.454),(.074,.454)],white,8,phase=pi/8)
 axis_profile((x+.227,y,3.117),right,[(0,.423),(.006,.422)],signal,8,phase=pi/8)
 text('停',(x+.236,y,3.117),.429,.429,white,pi/2,'msyhbd.ttc',.005,.00035)
 finish('两块路牌  /  Signposts and corner lights',.0015,2)
def install():
 standard(*pole,True);standard(*left,False)
 across()
 turn()

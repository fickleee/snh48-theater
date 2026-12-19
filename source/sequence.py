"""The film is a 90-second camera edit. No image interpolation or 2D camera moves."""
from math import *
from datum import house
import matchcut
from functools import lru_cache
FPS=24
def walk(n,label):
 # Frames are rendered from the 3D camera at 24 Hz including shutter motion.
 return (n/FPS,label,None,None,(0,0,0),0)
# (seconds, label, [camera position, target, lens], [end ...], curve midpoint offset, focus distance)
CUTS=[
 (8,'嘉兴路口',((17.114,-15.542,4.563),(1.69,2.48,8.019),17.554),((15.381,-13.489,1.547),(1.165,2.892,7.924),15.583),(.48,.246,-.236),0),
 (5,'哈尔滨路',((16.002,37.826,1.692),(9.62,21.41,7.46),17.571),((17.032,32.581,2.23),(9.67,21.137,7.648),15.957),(0,-.21,.027),0),
 (5,'灯泡字',((-5.12,-5.411,2.461),(-1.063,-1.85,4.24),40.5),((-1.626,-5.802,2.369),(.216,-1.817,4.263),35.5),(0,-.12,.085),5),
 (7,'推门',((.216,-6.24,1.652),(.14,.31,2.864),19.1),((-.05,1.38,2.014),(-.3,5.37,2.244),18.6),(-.08,0,0),0),
 matchcut.shot(36,'兑票'),
 matchcut.shot(78,'票根'),
 walk(66,'抬头看前厅'),
 walk(45,'周边处'),
 walk(38,'唱片墙'),
 walk(37,'向左看咖啡厅'),
 walk(49,'前台左转'),
 walk(60,'楼梯转角'),
 walk(43,'年度 MVP'),
 walk(52,'上到二楼'),
 (2.5,'公式照 · Team NII',((2.106,5.86,6.582),(4.262,4.792,6.455),24.4),((3.017,4.061,6.549),(4.218,4.577,6.481),29.23),(.091,.014,.017),2.5),
 (2,'荣誉毕业生',((2.123,3.254,6.563),(3.192,.352,6.243),21.75),((3.544,1.721,5.647),(3.037,.409,5.554),30.7),(.137,-.089,0),1),
 walk(53,'检票口'),
 walk(79,'红砖通道'),
 walk(44,'寻找八排'),
 matchcut.shot(28,'票上的九'),
 matchcut.shot(48,'九号椅'),
 walk(120,'八排九座'),
 (7,'肆时墟 · 序曲',((0,5.356,10.146),(0,19.17,6.246),22),((0,10.871,8.665),(0,21.209,6.64),22),(.0,0,.05),0),
 (6,'十六杆 · 花',((-5.263,17.853,6.104),(-.377,23.081,7.07),19),((.176,17.387,6.156),(.176,23.139,7.08),20.45),(.46,-.103,.057),0),
 (6,'回望',((.342,21.658,6.884),(-.115,12.419,7.087),22.068),((-.098,23.489,6.923),(-.009,12.728,6.851),18.216),(.089,0,.033),0),
 (5,'再见嘉兴路',((12.852,-11.733,1.493),(.947,1.671,7.628),13.814),((17.489,-15.967,7.669),(.737,2.501,7.571),18.63),(.3,.465,-.283),0)
]
assert isclose(sum(s[0] for s in CUTS),90)
INDEX={row[1]:i for i,row in enumerate(CUTS)}
def span(i):
 return 1+round(FPS*sum(c[0] for c in CUTS[:i])),round(FPS*sum(c[0] for c in CUTS[:i+1]))
from matchcut import mix,smooth
def reflection(t):
 # One continuous move: reflected bulbs to the real letters.
 lift=smooth(.157,.853,t)
 swing=smooth(.198,.842,t)
 x=-.29+.716*t+.148*sin(pi*t)
 y=-6.531+.867*t-.516*sin(pi*t)
 z=.214+.145*t+1.697*lift
 yaw=atan2(-x-.082,-1.782-y)
 angle1=atan2(-4.548-z,-1.782-y)
 angle2=atan2(4.501-z,-1.782-y)
 pitch=mix(angle1,angle2,swing)
 l=mix(49.,36.95,lift)-14.6*sin(pi*t)**2
 ray=(cos(pitch)*sin(yaw),cos(pitch)*cos(yaw),sin(pitch))
 # Reflection→stone during the tip-up, transfer to the glass and then above.
 focus=1/mix(1/hypot(4.542+z,-1.782-y),1/hypot(4.46-z,-1.782-y),swing)
 return (x,y,z),ray,l,focus
def gaze(p,yaw,pitch,lens,focus=0.):
 # Positive yaw here turns right. Traverse uses the opposite sign.
 x,y,z=p
 return p,(x+10*cos(pitch)*sin(yaw),y+10*cos(pitch)*cos(yaw),z+10*sin(pitch)),lens,focus
def ease(t,v=.42):return t+v*t*(1-t)*(2*t-1)
def entrance(frame):
 # Two markers on one curve, carried through the shutter interval.
 t=(frame-1213)/131
 d=.88*t+.12*t*t*(3-2*t)-.063*t*(1-t)
 x=-.202+.243*d+.099*sin(pi*d)
 y=2.58+10.29*d
 z=6.502+.053*d+.093*sin(pi*d)
 yaw=.087-.10*smooth(0,.45,t)+.081*smooth(.61,1,t)
 # Hold the same downward gaze through the brickwork. The floor
 # reflection leads upwards to the house without a second nod.
 pitch=-.241+.109*smooth(.015,.39,t)+.079*smooth(.518,.97,t)
 return gaze((x,y,z),yaw,pitch,19.07+3.26*d)
@lru_cache(maxsize=2)
def take(upper):
 from traverse import WALK,SHOP,track
 return {i:(p,d,l) for i,p,d,l in track(WALK if upper else SHOP)}
def walking(upper,at,pan=0.,lift=0.,lens=None):
 poses=take(upper)
 k=int(at);f=at-k
 p,d,mm=(a*(1-f)+b*f for a,b in zip(poses[k],poses[k+1]))
 return gaze(tuple(p),atan2(d[0],d[1])+radians(pan),atan2(d[2],hypot(*d[:2]))+radians(lift),lens or float(mm))
def arrive(n,t):
 h=ease(t)
 if n=='抬头看前厅':
  # Carry over the last sightline to the kiosk, turn past the white desk,
  # and leave the right aisle clearly visible as we step away.
  p0,q0,l0,_,_,_=matchcut.pose('票根',1.)
  yaw=atan2(q0[0]-p0[0],q0[1]-p0[1]);tilt=atan2(q0[2]-p0[2],dist(p0[:2],q0[:2]))
  p=matchcut.between(p0,(3.299,3.318,1.928),h)
  p=(p[0]-.507*sin(pi*h),p[1],p[2]+.042*sin(pi*h))
  y=yaw*(1-smooth(-.12,.698,t))-.448*sin(pi*t)**2+.151*smooth(.678,1.231,t)
  a=mix(tilt,-.079,smooth(-.1,.701,t))
  return gaze(p,y,a,mix(l0,18.546,smooth(-.107,.67,t)))
 if n=='周边处':
  return walking(False,747+62*h,pan=15-31*sin(pi*h),lift=-1,lens=19.204)
 if n=='唱片墙':
  p=matchcut.between((4.011,6.911,1.903),(3.89,9.012,1.943),h)
  return gaze(p,.084-.115*h,-.117+.105*h,18.89+2.11*h)
 if n=='向左看咖啡厅':
  p=matchcut.between((3.796,9.311,1.933),(2.366,10.522,1.992),h)
  return gaze(p,-1.006-.548*smooth(-.19,.993,t),-.041,18.14+3*h)
 if n=='前台左转':return walking(True,593+66*h,pan=5*(1-h),lens=17.95)
 if n=='楼梯转角':return walking(True,679+87*h,pan=4*sin(pi*h),lens=17.1)
 if n=='年度 MVP':return walking(True,803+86*h,lens=18.11)
 if n=='上到二楼':return walking(True,1081+77*h,lens=18.46)
 if n=='寻找八排':
  p=matchcut.between((.534,10.138,9.278),(3.081,10.724,8.672),h)
  q=matchcut.between((3.777,11.35,8.249),house(matchcut.PLATE),h)
  return p,q,22.555+10.242*h,0.
 if n=='八排九座':
  seat=seat_place()
  p0,q0,l0,_,_,_=matchcut.pose('九号椅',1.)
  d=tuple(a-b for a,b in zip(q0,p0))
  u=smooth(-.011,.363,t)
  p=matchcut.between(p0,seat['pos'],u)
  yaw=mix(atan2(d[0],d[1]),seat['yaw'],u)
  pitch=mix(asin(d[2]),seat['pitch'],u)-.021*sin(pi*u)
  return gaze(p,yaw,pitch,mix(l0,21.74,u))
 raise KeyError(n)
@lru_cache(maxsize=1)
def seat_place():
 from seating import locations
 return locations()[f'r{matchcut.ROW:02d}{matchcut.SEAT:02d}']
def camera(i,t,bulbs=False):
 sec,n,A,B,arc,dof=CUTS[i]
 if n in ('检票口','红砖通道'):
  a,b=span(i)
  return entrance(a+t*(b-a))
 t=max(0,min(t,1))
 if n in matchcut.MACRO:return matchcut.pose(n,t)[:4]
 if A is None:return arrive(n,t)
 if i==2 and not bulbs:
  p,ray,lens,focus=reflection(t)
  return p,tuple(a+focus*b for a,b in zip(p,ray)),lens,focus
 if n=='荣誉毕业生':t=(39+47*t)/119
 t=ease(t,.44)
 if n=='十六杆 · 花':t=t*(1+.8*t*(1-t))
 def mix(a,b,w=t):return a+(b-a)*w
 p=[mix(a,b)+v*sin(pi*t) for a,b,v in zip(A[0],B[0],arc)]
 if i==3:p[2]=1.64+.364*(.5+.5*tanh(13*(t-.655)))
 q=[mix(a,b) for a,b in zip(A[1],B[1])]
 if INDEX['肆时墟 · 序曲']<=i<=INDEX['回望']:p,q=house(p),house(q)
 return p,q,mix(A[2],B[2]),dof

def layer_of(i):
 if INDEX['寻找八排']<=i<=INDEX['回望']:return 'upper'
 if INDEX['上到二楼']<=i<=INDEX['红砖通道']:return 'walls'
 if INDEX['周边处']<=i<=INDEX['年度 MVP']:return 'shop'
 return 'lower'

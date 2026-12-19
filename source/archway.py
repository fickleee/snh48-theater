"""Sliding divider and lighting above the passage to the shop.

The sign seen through the entrance (28 November, 236 s, 330 s)
conceals the base of the fixed leaf. See validation/foyer.py. The floor
line and head track recede to the side of the picture, unlike the long
wall behind the albums. The far ends of the track are extrapolated.
"""
from joinery import *
from lobby import steel,acrylic,floorband,stucco,frame
from datum import LOBBY as F

# The rail runs along the passage towards the terminal wall.
theta=radians(-65.07)
origin=V((2.711,6.451,0))
u=V((cos(theta),sin(theta),0))
v=V((-sin(theta),cos(theta),0))
depth=.546
length=3.748
def pos(x,y,z):
 return origin+x*u+y*v+V((0,0,z))
def run(x,y,z,w,d,h,m):
 box(pos(x,y,z),(w,d,h),m,(0,0,theta))
def ceiling():
 # A squared reveal on the latch side, backed by two anodised strips.
 for d,w,h,m in [(.219,.491,.102,acrylic),(-.068,.042,.079,frame),(.515,.043,.077,steel),(.538,.014,.059,frame)]:
  run(length/2,d,3.277,length,w,h,m)
 run(length/2,.22,3.728,length,.611,.908,stucco)
 for s in (-1,1):
  Y=.214+s*.28
  run(length/2,Y,3.232,length,.034,.012,steel)
  run(length/2,Y+s*.009,3.226,length,.015,.012,frame)
  run(length/2,Y+s*.015,3.23,length,.0031,.018,steel)
  for j in range(13):
   screw(pos(.079+j*.292,Y-.008*s,3.225),(0,0,-1),.00343,steel,ink,phase=j)
 # The locked side panel itself is a single pale vertical panel.
 run(.009,.229,1.809,.084,.548,2.808,acrylic)
 run(.002,.228,.453,.091,.546,.088,steel)
 for h in [-.044,.506]:
  run(.007,h,1.814,.104,.022,2.831,steel)
  run(.065,h,1.814,.017,.012,2.831,frame)
  run(.071,h+.01,1.814,.008,.006,2.833,ink)
  for z in [.48,1.396,2.397,3.16]:
   screw(pos(.074,h,z),u,.0031,steel,frame,phase=z)
 run(.13,.005,3.322,.276,.035,.064,white)
 # The bearing and the last stop are recessed into the lintel.
 for j in (1,2):
  run(length-.271*j,.473,3.239,.079,.087,.028,frame)
  for k in sides:
   a=pos(length-.271*j+.021*k,.502,3.232)
   tube(a,a+v*.018,.015,steel,22)
   tube(a+v*.018,a+v*.02,.0081,ink,20)
 # Fill the triangular return between the walls without closing the passage.
 p=pos(length,-.075,F);q=pos(length,.553,F)
 side=[p,(3.881,2.26,F),(4.071,2.11,F),(5.056,2.502,F),(5.046,3.036,F),q]
 extrude(side,(0,0,3.768),acrylic)
 run(length-.036,.24,.46,.071,.601,.112,steel)
 # Recessed contemporary aisle trim. The location of the rear stop and
 # mullion on the staff side cannot be read in the photographs.
 slab(5.362,6.389,1.82,.148,.589,2.805,acrylic)
 slab(5.363,6.375,3.705,.161,.614,1.04,stucco)
 for x in [5.305,5.421]:
  slab(x,6.07,1.788,.024,.041,2.771,steel)
 # Downlights in the ceiling on the shop side of the tracks.
 for i in range(5):
  P=pos(.422+i*.685,.852,0)
  x,y=P[0],P[1]
  post(x,y,4.158,4.182,.075,acrylic,40)
  post(x,y,4.152,4.166,.064,steel,40)
  post(x,y,4.137,4.153,.053,pearl,40)
  o=light('Shop entrance',(x,y,4.127),'fff0d7',12,.148)
  o.visible_glossy=False
 finish('08.4  ·  周边处斜向顶轨  /  Shop entrance',.00083,3)
def inlay():
 # Measured from 191,411 to 318,450 in the 852 × 480 image.
 # The stone is level with the polished floor, not a raised barrier.
 slab(2.805,4.291,.404,.132,1.608,.0038,floorband,(0,0,theta+pi/2))
def install():
 ceiling()


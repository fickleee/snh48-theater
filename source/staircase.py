"""Lobby to the upper level. See route.py for the fitted runs and landings."""
from joinery import *
from route import flights,landings,level,rise,LOBBY,UPPER,REAR,WEST,START,FRONT,END,STAIR_X as L,JAMB,LAND,POST,EAST
from lobby import stucco,acrylic,wood,pale,steel,floorband,blush,ash,litwhite,brushedGold,mat
coll('09  ·  楼梯  /  Public stair')
log('Three flights • turn 90°, then reverse at the annual MVP wall')
# May 2026: stained timber on all visible runs. A is matched to B.
tread=pbr('Stairs • oak veneer','wood_floor',3.06,(.756,.568,.412),.321,.124,coat=.29)
riser=pbr('Step face • quarter cut','wood_table',3.37,(.639,.409,.232),.476,.12,coat=.13)
stile=pbr('Stairs • second board','wood_floor',3.056,(.691,.53,.389),.321,.114,coat=.284)
joint=mat('Stairs • dark joints','5f3e2e',.52,noise=118)
mop=mat('Stair skirting • moon grey','e4e2df',.419,noise=113,coat=.142)
well=mat('Stair plaster • pearl grey','d9d7d9',.806,noise=69)
lino=mat('Graphite grommet','514d45',.679,noise=286)
lip=mat('Fine brass • nosing','d2a96e',.268,.782,.016,143,coat=.163)
brite=mat('Fine brass • bevel','ecd29c',.225,.668,.018,193)
ferrule=mat('Tapered stainless','999589',.226,.84,noise=237)
rail=mat('Handrail • polished tube','b8b2a9',.157,.906,coat=.138)
yellow=mat('Anti slip labels','f1c82f',.57,noise=125)
typeink=mat('Anti slip labels • ink','281d13',.412)
diode=lit('CCT 3500','ffeddc',3.867)
board=mat('Stair • reveal','e2d9cf',.52)
def between(x0,x1,y0,y1,z0,z1,m):
 slab((x0+x1)/2,(y0+y1)/2,(z0+z1)/2,abs(x1-x0),abs(y1-y0),abs(z1-z0),m)

H=level(flights[1].stop)
# Enclosing walls. Upper enclosure separated from the lower approach by
# a real slab. The return of the hall side door is unchanged above the lobby.
between(WEST-.122,WEST,FRONT-.078,REAR+.08,.323,7.857,well)
between(WEST,EAST+.03,REAR,REAR+.088,.364,7.855,well)
between(WEST,POST,FRONT-.125,FRONT,.348,7.814,well)
between(POST,L,FRONT-.125,FRONT,4.17,7.814,well)
between(WEST,L,FRONT-.078,REAR+.07,7.741,7.873,board)
between(-5.079,POST,.181,START-.002,.385,4.174,well)
between(POST-.27,POST,START-.115,START,.371,level(6)+.016,well)
between(POST,EAST,START-.137,REAR,4.13,4.23,board)
between(EAST,EAST+.084,START+.181,REAR,.371,4.211,well)
between(POST-.098,POST,END-.01,REAR+.012,4.137,7.814,well)
between(POST,L,END,END+.111,4.14,7.814,well)
between(POST,L,END,REAR,4.5,UPPER-.01,board)
between(L-.138,L-.019,END,5.128,4.32,7.737,well)
between(L-.138,L-.019,6.114,6.735,4.32,7.737,well)
between(L-.138,L-.019,5.128,6.114,UPPER+2.162,7.753,well)
between(L-.138,L-.019,5.128,6.114,4.317,UPPER-.01,well)
between(L-.138,L-.019,FRONT,2.544,4.323,7.737,well)
between(L-.138,L-.019,4.211,END,4.323,7.737,well)
between(L-.138,L-.019,2.544,4.211,UPPER+2.371,7.753,well)
# Skirts between the flights, matching the different slopes.
between(LAND,POST,END,START,.33,H-.036,well)
extrude([(LAND,END,H-.1),(LAND,END,H+.053),(-5.08,END,UPPER+.036),(POST,END,UPPER+.036),(POST,END,H-.1)],(0,START-END,0),well)
# Narrow inside joint at each edge of the centre wall.
between(LAND,-5.078,END+.01,START-.01,.358,H-.002,board)
between(-5.119,POST,END,START,.381,UPPER-.008,well)
between(POST-.039,POST,END,START,.376,UPPER-.007,well)
finish('09.1  ·  三段楼梯外墙与内侧分隔 / Stair enclosure',.0018,3)
def caution(f,t,z):
 # Flat vinyl on the penultimate tread. Outline, falling figure and two type sizes.
 a=atan2(-f.dx,f.dy)
 def p(u,d,h=.00146):return f.xyz(t+d,u,z+h)
 box(p(0,.115,.00061),(.443,.119,.00115),yellow,(0,0,a))
 for word,d,w,h,font in [('小心台阶',.133,.247,.051,'msyhbd.ttc'),('WATCH YOUR STEP',.087,.248,.018,'arialbd.ttf')]:
  o=text(word,p(.048,d),w,h,typeink,a,font,.00014,0,1.147)
  o.rotation_euler=(0,0,a)
  # text() centres the outline in the vertical x,z plane. Rotate the
  # bearing correction along with it for flush horizontal labels.
  center=V(((o.bound_box[0][0]+o.bound_box[6][0])*.5*o.scale.x,(o.bound_box[0][1]+o.bound_box[6][1])*.5*o.scale.y,0))
  o.location=V(p(.048,d))-o.rotation_euler.to_matrix()@center
 def ink(points):
  for l,r in zip(points,points[1:]):tube(p(*l),p(*r),.0027,typeink,9)
 ink([(-.199,.071),(-.152,.159),(-.105,.071),(-.199,.071)])
 ink([(-.179,.094),(-.159,.094),(-.159,.084),(-.129,.084)])
 ink([(-.175,.109),(-.161,.117),(-.15,.111),(-.136,.099)])
 ink([(-.161,.117),(-.162,.102),(-.151,.096)])
 ink([(-.159,.115),(-.148,.108),(-.142,.123)])
 orb(p(-.154,.131),(.0068,.0068,.00071),typeink,16,7)
def tile(f):
 w=f.width;R=f.run;a=atan2(-f.dx,f.dy)
 p=f.xyz
 def T(t,k,z,dt,dk,dz,m):box(p(t,k,z),(dk,dt,dz),m,(0,0,a))
 K=w/2
 A=level(f.start);B=level(f.stop)
 bottom=.373 if f.name in 'AB' else A-.174
 high=.373 if f.name in 'AB' else B-rise-.174
 extrude([p(0,-K,bottom),p(0,-K,A-.006),p(f.length,-K,B-rise-.006),p(f.length,-K,high)],(f.dy*w,-f.dx*w,0),board)
 for n in range(f.count):
  z=level(f.start+n+1);t=R*n
  depth=R if n<f.count-1 else .195
  T(t+depth*.5,0,z-.091,depth,w-.005,.152,board)
  T(t-.006,0,z-rise*.521,.014,w-.002,rise-.006,riser)
  T(t-.014,0,z-.029,.006,w-.004,.021,joint)
  T(t+(depth+.025)*.5,0,z-.013,depth-.026,w-.002,.026,stile if n%3==1 else tread)
  T(t+.003,0,z-.012,.047,w-.002,.023,lip)
  T(t-.018,0,z-.004,.005,w-.002,.0086,brite)
  T(t+.017,0,z-.001,.004,w-.004,.0026,brite)
  for q in range(4):T(t-.011+.007*q,0,z+.00031,.0028,w-.019,.00144,lip)
  # White ceramic skirting on the outer cheek of each return.
  if n<f.count-1:
   k=(-1 if f.name=='A' else 1)*(K-.018)
   strip=[p(t,k,z-.047),p(t+R,k,z-.047),p(t+R,k,z+.175+rise),p(t,k,z+.175)]
   s=(-1 if f.name=='A' else 1)
   extrude(strip,(s*f.dy*.021,-s*f.dx*.021,0),mop)
  if n==f.count-2:caution(f,t,z)
 finish('09.2  ·  '+f.name+'  /  Oak boards, brass nosing and fine grooves',.00038,2)
for f in flights:tile(f)
for i,(l,r,y0,y1,n) in enumerate(landings):
 z=level(n)
 between(l,r,y0,y1,z-.21,z-.0205,board)
 if i<2:between(l,r,y0,y1,.367,z-.196,board)
 between(l,r,y0,y1,z-.024,z-.0016,joint)
 if i==0:y0+=.195
 if i==2:l+=.195
 ny=round((y1-y0)/.153)
 for j in range(ny):
  cut=l+.285+((j*7)%11)/11*(r-l-.56)
  q0=y0+.00043+j*(y1-y0)/ny
  q1=y0-.00043+(j+1)*(y1-y0)/ny
  for x0,x1 in ((l,cut),(cut,r)):
   if i==1 and q1>START:x1=min(x1,LAND-.195)
   if x1-x0>.003:between(x0+.00035,x1-.00035,q0,q1,z-.021,z,tread if (j+int(x0==l)+i)%6 else stile)
 if i<2:between(l,r,REAR-.018,REAR+.003,z-.01,z+.115,mop)
 if i==1:between(WEST-.002,WEST+.017,y0,y1,z-.016,z+.124,mop)
 if i>0:between(l,r,FRONT-.002,FRONT+.018,z-.019,z+.123,mop)
 if i==0:between(EAST-.019,EAST+.004,y0,y1,z-.018,z+.12,mop)
# Tiny closure where the last board of flight B meets the return.
between(LAND-.195,LAND,START-.159,START,H-.023,H-.0006,tread)
between(POST,L,END-.018,END+.002,UPPER-.018,UPPER+.12,mop)
finish('09.3  ·  平台 / Landings',.00057,2)
import stairart
log('Staircase complete')

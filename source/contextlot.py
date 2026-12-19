"""The cleared adjoining parcel behind the fencing. Keep the site as
background scenery. There is no verified November layout of this parcel.
The east and south runs of the hoarding are constrained by the street.
"""
from core import *
from random import Random
def lot():
 from street import concrete,zinc,grout,frame
 from district import brick,oldwall,alloy,tube_black
 rr=Random(11338)
 earth=mat('Site · alluvial fill','716150',.915,noise=2.71)
 tan=mat('Site · sandy aggregate','9c8566',.942,noise=3.864)
 dry=mat('Site · compacted ground','968674',.926,noise=.671)
 dark=mat('Site · wet rut','4b4135',.592,noise=4)
 rubber=mat('Site · dust sheet','485952',.74,noise=63)
 mesh=mat('Site · folded mesh','52736a',.83,noise=125)
 wrap=mat('Site · grey cover','777e77',.83,noise=193)
 oxide=mat('Site · weathered plate','674536',.688,.316,noise=98)
 board=mat('Site · stock timber','987551',.886,noise=26)
 plaster=mat('Site · stock bag','b0a696',.916,noise=61)
 zinc2=mat('Site · painted steel','576276',.662,.378,noise=81)
 # Open enclosure along the lane, stepping behind the north wall.
 slab(-27.864,25.34,.004,36.419,49.66,.057,earth)
 slab(-.203,41.135,.004,18.912,18.697,.057,earth)
 for z in [.47,1.647,2.805]:
  slab(9.269,40.84,z,.078,19.232,.063,tube_black)
 for i in range(14):
  y=31.264+(i+.5)*1.367
  slab(9.388,y,1.502,.103,1.355,3.063,alloy)
  slab(9.303,y+.642,1.498,.137,.04,3.124,zinc)
  for j in range(11):slab(9.442,y-.585+j*.118,1.499,.039,.029,3.022,alloy)
  tube((9.306,y-.58,2.701),(8.234,y-.58,.04),.033,zinc,7)
  slab(9.343,y,3.045,.282,1.367,.073,zinc)
 # An access strip along the inside of the south fence and a turn west of
 # the theatre. Broken kerf lines only; no fictitious structural details.
 for j in range(12):
  x=-11.06-2.911*j
  for k in range(2):slab(x,1.873+k*1.67,.056,2.9,1.661,.059,rr.choice([dry,grout,concrete]))
 for j in range(15):
  y=5.761+2.838*j
  for k in range(2):
   slab(-15.523-k*1.52,y,.065,1.509,2.821,.067,rr.choice([dry,dry,grout,concrete]))
  if j in (1,2,6,9,10):slab(-16.193,y,.108,2.816,2.665,.02,oxide,(0,0,rr.uniform(-.036,.036)))
 for j in range(5):
  x=-14.931-.623*j
  for i in range(31):
   a=5.234+1.162*i
   if rr.random()<.34:continue
   b=x+.211*sin(a*.507)
   slab(b,a,.104,.103,1.065,.007,dark,(0,0,-.093*cos(a*.507)))
   for step in range(6):slab(b+.012,a-.476+.165*step,.109,.166,.021,.006,dark,(0,0,.49))
 finish('瑞康里  ·  内场与东侧围挡',.0013)
 def pile(x,y,w,l,h,seed,m):
  vs=[];fs=[]
  grid=27
  for i in range(grid):
   u=i/(grid-1)*2-1
   for j in range(grid):
    v=j/(grid-1)*2-1
    d=abs(u+.023*sin(7*v))**3.74+abs(v-.013*cos(9*u))**3.08
    # Tuned ridges following the side, with occasional small scallops.
    height=max(0,1-d)
    z=h*height**.73
    z+=height**.37*(.071*sin(2.78*u+seed)+.177*sin(5.34*v+seed*.394)*cos(4.121*u)+.096*sin(22.7*(u+.046*sin(4*v))+seed)+.045*sin(49*v+9*u)+rr.uniform(-.049,.061))
    vs.append((x+.5*w*u+.071*cos(seed+8*v),y+.5*l*v+.129*sin(seed+5*u),.034+max(0,z)))
    if i and j:
     n=len(vs)-1
     fs.append((n-grid-1,n-1,n,n-grid))
  part(vs,fs,m,True)
  # Narrow fabric ties. Follow the ridges, not a flat projector.
  if m in (rubber,mesh,wrap):
   for i in [4,15,22]:
    pp=[V(q)+V((0,0,.018)) for q in vs[i*grid:i*grid+grid]]
    pipe(pp,.016,plaster,5)
 for p in [(-24.26,8.391,9.381,6.81,1.281,6,mesh),(-33.512,9.014,7.712,8.312,1.761,11,rubber),
  (-27.758,20.723,13.142,13.328,1.332,14,earth),(-22.819,32.812,7.719,9.427,1.752,3,wrap),
  (-13.251,23.71,2.115,5.371,.719,9,mesh),(-5.318,39.995,12.609,9.275,.954,12,rubber),
  (-38.481,32.317,8.633,14.643,2.024,1,tan),(-24.641,42.143,11.818,7.24,1.612,7,earth)]:
  pile(*p)
 for i in range(645):
  x=rr.uniform(-36.03,-10.155); y=rr.uniform(4.676,44.484)
  if -17.844<x<-14.685 or (x>-12.056 and y>17.63):continue
  slab(x,y,.057,rr.uniform(.06,.273),rr.uniform(.08,.361),rr.uniform(.053,.149),rr.choice([dry,brick,grout,earth,tan]),(rr.uniform(-.29,.26),.14,rr.uniform(-3,3)))
 finish('瑞康里  ·  覆布与土面')
 # A few broken groups of stored materials; keep the strip next to
 # the west wall clear, including the footprint occupied by the stair study.
 for x,y,yaw,kind in [(-12.481,9.411,.066,0),(-12.581,15.358,-.051,1),(-20.796,14.723,.271,0),
     (-24.151,13.645,-1.421,2),(-32.132,16.362,1.372,1),(-29.817,31.829,.287,2),
     (-7.65,33.741,1.658,0),(-.139,33.774,1.487,2),(5.99,37.136,-.223,1)]:
  def P(u,v,z):return (x+cos(yaw)*u-sin(yaw)*v,y+sin(yaw)*u+cos(yaw)*v,z)
  def B(u,v,z,a,b,h,m):box(P(u,v,z),(a,b,h),m,(0,0,yaw))
  for s in (-1,0,1):B(0,s*1.374,.14,2.388,.201,.214,board)
  if kind==0:
   for k in range(9):
    B(rr.uniform(-.091,.097),rr.uniform(-.142,.142),.288+k*.081,1.942,4.181,.069,rr.choice([board,oxide,grout]))
  elif kind==1:
   for k in range(6):
    for j in range(13-k):
     u=(j-(12-k)*.5)*.169
     v=rr.uniform(-.347,.345)
     z=.323+k*.149
     tube(P(u,v-2.106,z),P(u,v+2.106,z),.081,rr.choice([oxide,frame,zinc2]),12)
     for s in sides:tube(P(u,v+s*2.106,z),P(u,v+s*2.109,z),.067,tube_black,10)
  else:
   for k in range(rr.randrange(3,7)):
    for i in range(3):
     for j in range(5):B((i-1)*.631,rr.uniform(-.061,.06)+.753*(j-2),.349+k*.224,.598,.719,.217,plaster)
 finish('瑞康里  ·  临时堆料',.006,2)


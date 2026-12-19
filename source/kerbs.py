"""Pavement that turns the corner without overlapping slabs.

The reveal of the kerb is taken from the July walk around the corner
(139 to 150 s). Radius and tile sizes estimated from the adjoining posts.
"""
from core import *
from street import pavement,concrete,grout
from shapely import Polygon,Point,box as rect,orient_polygons
from joinery import screw
import random as _rng
def lay():
 rand=_rng.Random(754)
 metal=mat('Storm drain • iron','353333',.468,.68,noise=106)
 stain=mat('Curb • streaks','7e7b72',.681,noise=59)
 edge=mat('Kerbs • pale granite','9b9388',.512,noise=137)
 # Join two runs of sett pavers with a radial return cut from full tiles.
 cx=9.407;cy=-.116;r=1.539;w=.173
 x0=-40.27
 R=lambda q,t:(cx+q*sin(t),cy-q*cos(t))
 quad=Polygon([(cx,cy),*(R(r,j*pi/128) for j in range(65))])
 def poly(points,z,d,m):
  extrude([(x,y,z) for x,y in points],(0,0,d),m)
 def tile(x,y,xx,yy,clip=False):
  coin=rand.random()
  m=pavement
  z=.1053+.0016*coin
  x+=.0028;y+=.0028;xx-=.0028;yy-=.0028
  if clip:
   face=quad.intersection(rect(x,y,xx,yy))
   if face.area<.007:return
   poly(list(orient_polygons(face).exterior.coords)[:-1],-.047,z+.047,m)
  else:
   slab((x+xx)/2,(y+yy)/2,(z-.047)/2,xx-x,yy-y,z+.047,m)
 for j in range(4):
  a=cy-r+j*.41375
  b=cx+r-(j+1)*.414
  for i in range(64):tile(cx-(i+1)*.773,a,cx-i*.773,a+.41375)
  for i in range(71):tile(b,cy+i*.773,b+.414,cy+(i+1)*.773)
  for i in range(2):tile(cx+.773*i,a,cx+.773*(i+1),a+.41375,True)
 finish('灰砖 · 按路缘切割  /  Paving',.0021,2)
 slab((cx+x0)/2,cy-r/2,.037,cx-x0,r,.124,grout)
 slab(cx+r/2,27.235,.037,r,54.702,.124,grout)
 poly(list(quad.exterior.coords)[:-1],-.046,.144,grout)
 for j in range(44):
  for x,y,W,H in [(cx-.603-j*1.206,cy-r-w/2,1.197,w),(cx+r+w/2,cy+.603+j*1.206,w,1.197)]:
   slab(x,y,.04,W,H,.135,edge if rand.random()<.68 else concrete)
 for i in range(6):
  a=i*pi/12+.003;b=(i+1)*pi/12-.003
  P=[R(q,a+(b-a)*j/7) for q in [r+.0018,r+w] for j in (range(8) if q>r+.01 else reversed(range(8)))]
  poly(P,-.031,.139,stain if i in (1,4) else edge)
 finish('石缘 · 六段转角  /  Kerb',.0042,3)
 # Grate castings with a recessed slot between raised ridges and two fasteners.
 for x,y,a in [(-8.26,-1.975,0),(-3.581,-1.975,0),(4.196,-1.975,0),(8.634,-1.975,0),(11.252,1.365,pi/2),(11.252,13.704,pi/2)]:
  def P(u,v,z):return (x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v,z)
  def B(u,v,z,l,t,h,m):box(P(u,v,z),(l,t,h),m,(0,0,a))
  B(0,0,-.027,.673,.248,.009,ink)
  for s in sides:
   B(s*.314,0,-.021,.058,.25,.017,metal)
   B(0,s*.109,-.019,.607,.033,.017,metal)
   screw(P(s*.309,0,-.012),(0,0,1),.012,metal,ink)
  B(0,0,-.02,.594,.016,.013,metal)
  for i in range(14):B((i-6.5)*.0412,0,-.016,.021,.207,.012,metal)
 finish('篦子  /  Storm castings',.0012,2)


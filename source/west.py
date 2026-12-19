"""Reference-only collection for the 2026 public-site plan.

The hatched strip is consistent with an exterior stair, but its direction of
rise is not given. Keep one plausible massing study apart from the finished
theatre. No through-wall opening or occupied level follows from a site plan.
"""
from joinery import *
from validation.footprint import PLAN,MODEL,SOURCE,PLATE,PUBLISHED,metres
from datum import UPSTAGE
from street import zinc,concrete,frame,grout
PLAN_LAYER='HK264A  ·  公示图轮廓  /  Viewport only'
TEST_LAYER='WEST  ·  外梯假设  /  Study only'
def reference(name):
 coll(name)
 c=D.collections[name]
 c.hide_render=c.hide_viewport=True
 c['Source']=SOURCE
 c['Published']=PUBLISHED
 c['Status']='For inspection only. Excluded from all film renders and the public route.'
 return c

def finish_ref(name,overlay=False):
 o=finish(name)
 o.show_in_front=overlay
 o.hide_render=True
 o['Source']=SOURCE
 o['Use']='图面轮廓，估读' if overlay else '外梯形体假设。行进方向、级数、材料、标高均未核实。非观众动线。'
 return o
def plan():
 c=reference(PLAN_LAYER)
 c['Plate']=PLATE
 c['Origin']='Centreline across the width, flanking faces at Y=-0.11 m. Scale from 50 m bar.'
 # For an overhead orthographic comparison, display both strokes in
 # front of the roof without changing the actual elevation geometry.
 gold=lit('Map • HK264A','ffb23b',.78)
 blue=lit('Map • theatre','3feaff',.88)
 def trace(ps,r,m,h,closed=True):
  for a,b in zip(ps,ps[1:]+(ps[:1] if closed else [])):
   tube((*a,h),(*b,h),r,m,12)
  for x,y in ps:orb((x,y,h),(r,r,r),m,12,6)
 for name,curve in PLAN.items():
  trace(curve,.086,gold,19.106,name!='east')
  if name=='west':
   # Explicit cross-lines in the exhibit; symbolic and NOT tread counts.
   for v in [198,203,208,213,219,224,229,234,239,244,249,254,259,264,269,274,279,284,289,295]:
    trace([metres(-15,v),metres(0,v)],.033,gold,19.114,False)
  this=finish_ref('图面  /  '+dict(west='西侧条纹',east='侧墙内折',envelope='黑色轮廓')[name],True)
  this['Colour']='Amber • base-map trace'
 trace(MODEL,.079,blue,19.238)
 finish_ref('模型  /  主要墙面',True)['Colour']='Cyan • principal surfaces'
 scene['Public site plan']=SOURCE
 scene['Site estimate / m']=[PLAN['envelope'][5][0]*2,PLAN['envelope'][7][1]-PLAN['envelope'][0][1],PLAN['envelope'][7][1]-PLAN['envelope'][2][1]]
 scene['Scale source']='Street and programme views, cross-checked against 2026 HK264A. Approximate dimensions; no as-built or foundation survey.'
 scene['Public note']='底图标注「混3」。没有逐层平面。西侧条纹疑似外梯，独立假设层不参与成片。'

def study():
 c=reference(TEST_LAYER)
 c['Assumption']='One illustrative rise to the estimated stage level. Other readings are possible. No doorway cut into the envelope.'
 west=PLAN['west']
 x0,x1=west[-1][0],west[0][0]
 y0,y1,y2=[p[1] for p in west[:3]]
 x=(x0+x1)*.5; w=x1-x0
 z0=.033;top=UPSTAGE
 count=27
 rise=(top-z0)/count
 step=(y2-y1)/(count-1)
 def height(y):return top-(max(y1,y)-y1)*rise/step
 rail=mat('Trial • handrail','83807b',.435,.611,noise=46)
 deck=mat('Trial • treads','a29376',.563,.298,noise=39)
 # A landing abutting but not penetrating the closed west wall.
 slab((-9.408+x0)*.5,(y0+y1)*.5,top-.071,-9.408-x0,y1-y0,.142,concrete)
 for j in range(count-1):
  y=y1+(j+.5)*step; z=top-rise*(j+1)
  slab(x,y,z-.034,w-.112,step+.004,.068,deck)
  slab(x,y-step*.5+.009,z+rise*.5,w-.116,.024,rise,grout)
  slab(x,y+step*.5-.021,z+.003,w-.119,.047,.009,zinc)
 # Landing top is estimated at stage height. The riser at grade closes
 # the last half-gap and cannot project below the modelled pavement.
 slab(x,y2-.012,z0+.5*rise,w-.116,.024,rise,grout)
 for s in sides:
  xx=x+s*(w*.5-.04)
  p=V((xx,y1,top-.154));q=V((xx,y2-.177,z0+.125))
  beam(p,q,.082,.222,zinc)
  for y in [y0+.101,y1-.121,y1+3.25,y1+6.54]:
   z=height(y)-.109
   slab(xx,y,z0+.067,.229,.238,.144,concrete)
   slab(xx,y,(z+z0)*.5,.084,.094,z-z0,frame)
   slab(xx,y,z,.143,.208,.054,zinc)
  for a,b in [(y0+.101,y1-.121),(y1-.121,y1+3.25),(y1+3.25,y1+6.54)]:
   for aa,bb in [(a,b),(b,a)]:
    beam((xx,aa,z0+.16),(xx,bb,height(bb)-.203),.037,.038,zinc)
 o=finish_ref('西侧外梯  /  标高假设')
 o['Y start, turn and end / m']=[y0,y1,y2]
 o['Z low and high / m']=[z0,top]
 # Handrails are kept separate for easy revision. No adopted door position.
 for s in sides:
  xx=x+s*(w*.5-.041)
  ylist=[y1]+[y1+k*step for k in range(2,count-1,2)]+[y2-.051]
  if s<0:ylist=[y0+.043]+ylist
  for y in ylist:post(xx,y,max(z0,height(y)-.118),height(y)+.968,.022,rail,12)
  for z in (.436,.963):
   round_path([(xx,y,height(y)+z) for y in ylist],.026 if z>.8 else .014,rail,12)
  for y in ylist[1:-1]:
   for s0 in [-1,1]:slab(xx+s0*.021,y,height(y)-.038,.018,.113,.027,zinc)
 y=y0+.043
 for xx in [x,x1-.041]:post(xx,y,top-.073,top+.963,.022,rail,12)
 for z in [.437,.963]:tube((x0+.041,y,top+z),(x1-.041,y,top+z),.023,rail,12)
 finish_ref('西侧外梯  /  护栏假设')
def construct():
 plan()
 study()
 log('HK264A · viewport-only reference collections')


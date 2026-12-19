"""Two appearances of the same ticket, separated by a visit to the public rooms. All paths use real objects in the same scene, in metres."""
from math import *
from datum import house
from terminalplan import toe
# The printed digit is measured on the same developed surface that drives
# the animated feed. The match is recentered when its position changes.
from ticket_stock import print_axes,NINE,INK_HEIGHT
PRINT,N,BASELINE=print_axes([v/1000 for v in NINE])
ROW=8
SEAT=9
OFFSET=(0.,-.89*(ROW-1),.301*(ROW-1))
def shift(p):return tuple(a+b for a,b in zip(p,OFFSET))
PLATE=shift((1.649+((SEAT-1)//2)*.537,14.003-.32762,5.935+1.111))
REPRISE=(3.797,10.773,8.672)
DRIFT=tuple(a-b for a,b in zip(REPRISE,toe(*PRINT)))
def held(p):return tuple(a+b for a,b in zip(p,DRIFT))
STAMP=INK_HEIGHT/1000
NUMBER=.019
MAG=.285
NUM_F=91.
NUM_D=NUM_F*NUMBER/(20.25*MAG)
PAPER_D=.098
PAPER_F=PAPER_D*MAG*20.25/STAMP
def straighten(p,q):
 # Keep the printed baseline level even while the incident angle changes.
 # Guide the roll by the projection of a longitudinal tangent at the numeral.
 x,y,z=(a-b for a,b in zip(p,q))
 h=hypot(x,y);d=hypot(h,z)
 a,b,c=BASELINE
 return atan2(((-a*x-b*y)*z+c*h*h)/d,-a*y+b*x)
def smooth(a,b,x):
 t=max(0,min((x-a)/(b-a),1))
 return t*t*t*(10+t*(6*t-15))
def mix(a,b,t):return a+(b-a)*t
def between(p,q,t):return tuple(mix(x,y,t) for x,y in zip(p,q))
def pose(n,t):
 # returns xyz, aim, focal length, optical focus distance, roll, f-stop
 if n=='兑票':
  h=t*.46+.54*smooth(-.06,1.05,t)
  p=between((.392,-1.159,.678),(.086,-.451,.518),h)
  q=between((-.171,.164,.287),(.004,.13,.393),h)
  return toe(*p),toe(*q),mix(30.4,40,h),dist(p,q),0.,6.3
 if n=='票上的九':
  # A constant change in log magnification through the middle of the move
  # avoids a late rush. The open stamp book is framed off the near edge.
  u=t
  h=.18*u+.82*smooth(.091,.969,u)
  face=smooth(-.156,.811,t)
  q=between((-.1038,.105,.036),PRINT,smooth(.02,.765,t))
  axis=between((.455,-.614,.646),N,face)
  d=.381*(PAPER_D/.381)**h
  p=tuple(x+d*y/hypot(*axis)for x,y in zip(q,axis))
  lens=60.*(PAPER_F/60.)**h
  roll=straighten(p,q)*(.801+.199*face)
  return held(toe(*p)),held(toe(*q)),lens,dist(p,q),roll,mix(20.,28.,h)
 if n=='票根':
  # The machine shot moves away into the lobby. Only the later insert
  # at row eight moves to the numeral.
  u=t
  t=.457*min(1,u*77/34)+.061*smooth(.356,.779,u)
  lift=smooth(-.16,1.06,t)
  turn=smooth(.247,.997,t)
  push=smooth(.321,1.018,t)
  p=between((.180,-.24,.238),(.09,-.121,.144),lift)
  p=between(p,tuple(x+PAPER_D*u for x,u in zip(PRINT,N)),push)
  q=between((-.089,.163,.048),(-.089,.116,.033),smooth(.119,.635,t))
  q=between(q,PRINT,turn)
  lens=mix(67,55.8,smooth(0,.594,t))
  roll=straighten(p,q)*smooth(.21,.928,t)
  r=smooth(.771,1.041,u)
  p=between(p,(.238,-.889,.646),r)
  q=between(q,(.017,.14,.508),smooth(.842,1.08,u))
  return toe(*p),toe(*q),mix(lens,28.3,r),dist(p,q),roll*(1-r),mix(12.,6.4,r)
 if n=='九号椅':
  # Pull out through the void above the next row. Y is limited by the cushion.
  rise=smooth(.011,1.194,t)
  pull=smooth(.012,.706,t)
  z=PLATE[2]+.521*rise
  p=(PLATE[0]+.136*rise,PLATE[1]-NUM_D-.108*pull+.479*rise,z)
  yaw=-.333*smooth(.306,1.14,t)
  pitch=-.371*smooth(.042,.586,t)+.298*smooth(.438,.931,t)
  focus=mix(NUM_D,dist(p,PLATE),pull)
  # Interpolate dioptres for the rack from the wood to the proscenium.
  focus=1/mix(1/focus,1/10.4,smooth(.381,.89,t))
  q=(p[0]+cos(pitch)*sin(yaw),p[1]+cos(pitch)*cos(yaw),p[2]+sin(pitch))
  return house(p),house(q),mix(NUM_F,24.3,pull),focus,0.,mix(4.61,2.99,rise)
 raise KeyError(n)
def set_pose(c,n,t):
 from mathutils import Quaternion, Vector
 p,q,mm,fd,angle,ap=pose(n,t)
 rot=(Vector(q)-Vector(p)).to_track_quat('-Z','Y')@Quaternion((0,0,1),angle)
 c.location=p;c.rotation_mode='QUATERNION';c.rotation_quaternion=rot
 d=c.data;d.clip_start=.006;d.lens=mm
 d.dof.use_dof=True;d.dof.focus_distance=fd;d.dof.aperture_fstop=ap
 d.dof.aperture_blades=9
def shot(frames,n):
 return (frames/24,n,pose(n,0)[:3],pose(n,1)[:3],(0,0,0),1)
MACRO=('兑票','票根','票上的九','九号椅')
def key(c,label,start,end):
 prev=None
 for frame in range(start,end+1):
  set_pose(c,label,(frame-start)/(end-start))
  if prev and prev.dot(c.rotation_quaternion)<0:c.rotation_quaternion.negate()
  prev=c.rotation_quaternion.copy()
  for o,path in [(c,'location'),(c,'rotation_quaternion'),(c.data,'lens'),(c.data.dof,'focus_distance'),(c.data.dof,'aperture_fstop')]:
   o.keyframe_insert(data_path=path,frame=frame)
def accent(light,keys):
 # Shuttered pools for the two complementary closeups. They never affect
 # the seated view or the independently selectable walkthroughs.
 for p,watts,size,col in [((3.581,12.955,7.638),13.72,(.628,.263),'f3f8ff'),((4.481,13.034,7.869),6.34,(.543,.312),'b9d7ff')]:
  o=light('Seat insert · 09',house(shift(p)),col,watts,size,house(PLATE))
  o.visible_glossy=False
  keys(o.data,'energy',[(1,0),(1416,0),(1417,watts),(1429,watts),(1452,0),(2160,0)])
 p=tuple(a+b for a,b in zip(REPRISE,(-.08,-.141,.184)))
 o=light('Seat insert · paper',p,'fff3ea',1.573,(.109,.091),REPRISE)
 o.visible_glossy=False
 keys(o.data,'energy',[(1,0),(1388,0),(1389,1.573),(1416,1.573),(1417,0),(2160,0)])
def reprise(scene,obj,keys):
 # Freeze the geometry of the actual printed sheet at the end of its feed.
 # Preserve its evaluated UVs, material and global orientation in the house.
 import bpy
 from mathutils import Vector
 ticket=next(o for o in scene.objects if o.name.startswith('热敏票'))
 scene.frame_set(692)
 ctx=bpy.context;ctx.view_layer.update()
 dg=ctx.evaluated_depsgraph_get()
 d=bpy.data.meshes.new_from_object(ticket.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
 d.name='八排九座 · 票面回看'
 m=obj('八排九座 · 票面回看',d)
 m.matrix_world=ticket.matrix_world.copy()
 m.location+=Vector(DRIFT)
 m['Print geometry']=ticket.name
 m['Ticket stock']=ticket['Ticket stock']
 from ticket_album import add
 from pathlib import Path
 import os
 add(m,Path(os.environ.get('THEATER_CACHE',Path(__file__).resolve().parents[1]/'cache'))/'boxoffice')
 for prop in ('hide_render','hide_viewport'):
  keys(m,prop,[(1,True),(1388,True),(1389,False),(1416,False),(1417,True),(2160,True)])
 scene.frame_set(1)

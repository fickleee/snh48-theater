"""Reverse angle, from the stage. See validation/return_rig.py for the photo observations.
Only the directions of the lights are measured. Bar depths and throws are inferred.
"""
from joinery import *
from atmosphere import shaft
from lightingwall import range_on

coll('18  ·  亮灯  /  Cue')
WARM=(6.275,4.645,4.072,3.413,2.753,2.465,1.143,.769,-.556,-.988,-2.258,-2.605,-3.241,-3.820,-4.428,-5.559,-6.052,-6.662)
COOL=(6.275,3.944,2.150,-1.892,-3.698,-6.122)
shell=mat('Face light | case','211f26',.52,.49)
clip=mat('Face light | clamps','43434a',.25,.78)
mirror=mat('Mirror | silver','edebee',.053,.979)
def cue(o,attr,v,delay=0):
 for f,g in [(1,0.),(1896,0.),(1897,.24),(1917+delay,.93),(1955+delay,1.),(1998,.881),(2028,.647),(2040,.445),(2041,0.)]:
  setattr(o,attr,v*g)
  if 'film' in sys.argv:o.keyframe_insert(data_path=attr,frame=f)
def glass(name,c,v,delay=0):
 m=lit(name,c,1.)
 cue(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v,delay)
 return m
amber=glass('Face light | straw','ffdda6',52.,6)
frost=glass('Face light | silk','d2efff',159.)
edges=glass('Face light | end pair','b1e6fa',14.)
# Small articulated lamp cans. The coordinate is the centre of the front lens.
def lamps(xs,y,z,warm):
 heights=(z+.394,z+.566)
 r=.102 if warm else .125
 support=y-.207
 left,right=min(xs)-.23,max(xs)+.23
 for h in heights:tube((left,support,h),(right,support,h),.024,shell,16)
 for a in np.linspace(left,right,24):
  for k in (-1,1):
   tube((a-.132*k,support,heights[0]),(a+.132*k,support,heights[1]),.0103,shell,8)
 for x in np.linspace(left+.28,right-.28,5):
  tube((x,support,heights[0]),(x,support,11.91),.0163,shell,12)
  slab(x,support,11.912,.149,.134,.079,clip)
 haze=[]
 for i,x in enumerate(xs):
  edge=not warm and abs(x)>5.8
  a=V((x,y,z+(.124 if not warm and abs(x)<2.25 else 0.)))
  b=V((x*(.56 if warm else .68),20.404 if warm else 19.701,5.373))
  d=(b-a).normalized()
  side=d.cross(V((0,0,1))).normalized()
  axis_profile(a,d,[(-.376,r*.61),(-.353,r*.87),(-.298,r*.944),(-.27,r),(-.098,r),(-.08,r*1.13),(-.065,r*1.13),(-.061,r),(-.017,r),(-.014,r*1.094),(.008,r*1.094),(.008,r*.91),(-.003,r*.896)],shell,32,False)
  axis_profile(a,d,[(-.009,r*.866),(.0,r*.905),(.009,r*.62),(.011,r*.17)],amber if warm else (edges if edge else frost),32)
  u=a-.201*d
  v=V((u.x,support,heights[0]-.034))
  for k in (-1,1):
   j=u+k*side*(r+.032)
   tube(u,j,.032,clip,14)
   beam(j,v+side*(r+.027)*k,.023,.016,shell)
  beam(v-side*(r+.04),v+side*(r+.04),.023,.019,shell)
  tor((v.x,v.y,heights[0]),.032,.012,clip,16,0)
  c='ffdaae' if warm else 'c9ebff'
  power=127 if warm else 72 if edge else 268
  l=spot('Face light · '+('warm' if warm else 'cool'),a+.13*d,b,c,0.,29 if warm else 31,.936)
  l.data.shadow_soft_size=.144
  cue(l.data,'energy',power,6 if warm else 0)
  if not warm:haze.append((a,b,d,c,edge))
 finish('18.78  ·  面光桥 / '+('Warm' if warm else 'Cold'))
 for a,b,d,c,edge in haze:
  # Stop and fade the scattering volume in the air. Crossing the glossy
  # boards with the cone boundary makes a hard white V in their reflection.
  o,e=shaft('Haze · Front',a+.035*d,a.lerp(b,.657),1.136,c,.077)
  range_on(o,1897,2040)
  node_strength=e.inputs[1].links[0].from_node.inputs[1]
  cue(node_strength,'default_value',.034 if edge else .106)
lamps(WARM,13.4,9.695,True)
lamps(COOL,11.6,9.55,False)
# A faceted sphere rather than a polished chrome reflection.
def pendant(x,y,z,r):
 c=V((x,y,z))
 tube((x,y,z+r-.02),(x,y,11.566),.0065,clip,10)
 axis_profile((x,y,10.537),(0,0,1),[(-.07,.026),(-.065,.072),(.064,.072),(.070,.065)],shell,24)
 orb(c,(r-.003,)*3,shell,44,30)
 for j in range(26):
  lo=-pi/2+pi*(j+.021)/26;hi=lo+pi*.958/26
  count=max(6,round(cos((lo+hi)/2)*52))
  def tile(u,v):
   a=tau*u/count+.119
   return c+V((r*cos(v)*cos(a),r*cos(v)*sin(a),r*sin(v)))
  for i in range(count):
   part([tile(i+.02,lo),tile(i+.98,lo),tile(i+.98,hi),tile(i+.02,hi)],[(0,1,2,3)],mirror)
 for i,p in enumerate(verts):verts[i]=tuple(V(p)-c)
 o=finish('18.79  ·  镜球 / Mirror tiles')
 o.location=c
 if 'film' in sys.argv:
  for f,t in ((1,0.),(1896,0.),(2041,.421),(2160,.421)):
   o.rotation_euler.z=t
   o.keyframe_insert(data_path='rotation_euler',frame=f)
pendant(.271,14.86,9.813,.264)
l=light('Face light · stage return',(.174,18.695,7.184),'6593f1',0,(5.8,1.71),(0,10.175,7.47))
l.visible_glossy=False
cue(l.data,'energy',26.)
# Shallow bounce on the TV housings and the headrests, cut off below the
# auditorium seats. The two monitors have a dark, editable blank signal.
l=light('Face light · apron return',(.23,18.24,6.234),'95a9ed',0,(3.2,.629),(0,15.703,5.726))
l.visible_glossy=False;l.data.spread=radians(88)
cue(l.data,'energy',8.73)
l=spot('Face light · pin',(-.97,19.93,9.442),(.271,14.86,9.813),'bae2ff',0,9,.76)
l.data.shadow_soft_size=.172
cue(l.data,'energy',4.711)

# Small spill returning from the apron gives the central lens a soft catchlight.
l=light('Face light · glass',(.325,18.423,7.194),'98cff8',0,(.557,.248),(.017,15.198,6.834))
l.data.spread=radians(24)
cue(l.data,'energy',4.19)

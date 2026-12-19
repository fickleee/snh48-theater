"""Reconstruct two fixed NII cues from the Nov 5 front camera and the
Nov 14 wide at 04:08. Beam direction and meter levels are
spatial estimates. The LED wall itself remains the source of its reflection.
"""
from math import atan2,hypot
import bpy
from mathutils import Vector
from stageplan import Z

# Shutter cuts traced on the stage plane in the 11/05 wide. In metres.
BLADES=[
 (-3.052,23.89,-1.126,24.72),(-2.866,23.36,-1.048,24.10),
 (-2.70,22.90,-.967,23.46),(-2.529,22.414,-.89,22.911),
 (3.016,23.248,.728,24.11),(2.832,22.725,.674,23.31),
 (2.692,22.326,.638,22.778),(2.527,21.855,.4,22.4),
]
def srgb(hex):
 return tuple(((int(hex[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))
def key(obj,name,f,v):
 setattr(obj,name,v);obj.keyframe_insert(data_path=name,frame=f)
def lamp_curve(p,r):
 return [(1,0.),(1733,0.),(1752,p*.849),(1765,p),(1795,p*.974),(1808,p*.407),(1818,0.),
         (1830,r*.942),(1846,r),(1904,r),(1918,r*.862),(1931,0.)]

def crown_lenses(s):
 # The 11/14 red cue switches from the centre bank to the long ends.
 # Use per-object material slots so the barrels stay linked and editable.
 from rigplan import CROWN,RED_CROWN,BARS,END_LAMPS
 def patch(name,tag,addresses,power):
  old=bpy.data.materials[name]
  mat=old.copy();mat.name=name+' · '+tag
  anim=mat.node_tree.animation_data
  anim.action=anim.action.copy()
  ins=mat.node_tree.nodes['Principled BSDF'].inputs
  if tag=='outer':
   for field in ('Base Color','Emission Color'):
    q=ins[field];base=tuple(q.default_value)
    for f,value in ((1,base),(1808,base),(1820,(*srgb('ff1807'),1)),(1918,(*srgb('ff1807'),1)),(1931,base)):
     key(q,'default_value',f,value)
  for f,value in ((1808,.012),(1821,power),(1918,power)):
   key(ins['Emission Strength'],'default_value',f,value)
  found=set()
  for o in s.objects:
   if o.get('Lamp address') not in addresses:continue
   slot=next(q for q in o.material_slots if q.material==old)
   slot.link='OBJECT';slot.material=mat
   found.add(o['Lamp address'])
  assert found==set(addresses)
 patch('Header PARs','inner',set(range(len(CROWN)))-set(RED_CROWN),.007)
 start=len(CROWN)+2*len(BARS)
 patch('Rig white','outer',range(start,start+len(END_LAMPS)),6.21)
def apply(s):
 D=bpy.data
 col=next(c for c in s.collection.children if c.name.startswith('16 '))
 def source(name,p,q,tint,watts,moon,active,size,spread,yaw=None):
  d=D.lights.new('NII · '+name,'AREA')
  d.shape='RECTANGLE';d.size,d.size_y=size
  d.spread=spread;d.color=srgb(tint)
  obj=D.objects.new(d.name,d);col.objects.link(obj)
  obj.visible_glossy=False
  obj.location=p
  obj.delta_location=(0.,s['Hall Y'],s['Hall Z'])
  if yaw is None:obj.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
  else:obj.rotation_euler.z=yaw
  if active>0:obj['Opening W']=active
  for f,v in lamp_curve(watts,moon):key(d,'energy',f,v)
  return obj

 # Long, narrow lights driven through physical spread rather than a texture
 # on the floor. The raised parts of the deck and the rolling flats occlude them.
 for i,(x,y,u,v) in enumerate(BLADES):
  a=atan2(v-y,u-x)
  length=hypot(v-y,u-x)
  px=x+.213*(u-x);py=y+.213*(v-y)
  # Separated in a multilayer Cycles test. The broad downstage pool
  # and the eight sharper cuts overlap on the right apron.
  power=(15.7 if x>0 else 21.4)*(1-.083*(i%4))
  source('Shutter %02d'%(i+1),(px,py,Z+2.273),None,'ff043c',power,0,power,
         (length*1.943,.104+.003*(i%4)),.047,a)
 for k in [-1,1]:
  power=48.6 if k>0 else 14.7
  source('Apron',(k*3.066,20.741 if k>0 else 21.541,Z+2.51),None,'ff0225',
         power,0,power,(2.874,.702 if k>0 else .459),.383 if k>0 else .325,-k*.109)
  source('Front carve',(k*4.549,19.742,6.827),(k*4.297,22.635,6.164),
         'ff002e',72.8 if k>0 else 17.52,0,79.4 if k>0 else 16.98,(2.382,1.382),1.241)
  source('Stage left return' if k>0 else 'Stage right return',
         (k*4.238,21.161,7.759),(k*3.419,23.897,6.799),'bf1b8c',
         2.28,1.417,1.468,(1.741,2.182),1.817)
  source('Moon wing',(k*4.513,21.762,7.915),None,
         'ff0334',0,48.9,0,(2.831,.698),.426,k*.076)
  source('Moon side',(k*6.184,19.497,6.603),(k*2.879,21.6,6.373),
         'e12473' if k<0 else 'd832e2',0,6.62 if k<0 else 4.59,0,(1.847,1.157),1.63)
  source('Lavender edge',(k*.047,20.163,6.824),(k*2.392,21.949,6.371),
         '9787fc',0,5.22,0,(.813,1.314),1.37)
  # Raking light along the narrow inlays. Soft separation of the two
  # colours below the moon does not suppress the screen's own reflection.
  source('Chisel',(k*5.56,21.482,6.53),(k*4.377,22.033,6.343),
         'fe0c32',15.93,0,15.71,(.034,1.136),.891)
  source('Penumbra',(k*.281,24.155,7.612),(k*.281,22.812,5.371),
         'ff54c5' if k>0 else '77bcff',0,40 if k>0 else 62,0,(.213,.451),.799)
 source('Upstage slit',(-.18,24.489,Z+2.418),None,'ffa25c',30.,0.,34.,(3.568,.486),.251,.004)
 source('Portal bounce',(0.,22.15,8.57),(0.,24.178,8.551),'8924bd',
         5.18,1.77,4.72,(7.338,.548),.853)
 source('Reflected letters',(0.,22.766,8.562),(0.,23.697,8.452),'fe0538',
         0,.831,0,(5.848,.235),.558)
 source('Header reflection',(.021,24.029,7.978),(.012,21.82,9.32),'a460e6',
         27,44,26,(7.366,.756),1.632)
 source('Low violet',(.03,16.278,7.831),(.03,18.768,5.375),'9b69de',
         11.9,19.7,10.83,(8.89,.557),1.481)
 # Between the MC card and first image the iris sees violet reflected
 # around the portal. Compare Nov 5 at 228.7 and 257.47 s. No flat
 # ambient lift: retain real occlusion on the unlit matrix and seating.
 def preshow(name,p,q,tint,power,size,spread):
  o=source('House out · '+name,p,q,tint,0,0,0,size,spread)
  for f,g in ((1514,0),(1516,.084),(1521,.182),(1544,.873),(1555,1.),(1561,.76),(1570,0)):
   key(o.data,'energy',f,g*power)
 preshow('Arch',(0.,22.15,8.57),(0.,24.178,8.551),'967bff',3.83,(7.338,.548),.853)
 preshow('Bridge',(.021,21.084,8.53),(.012,23.41,9.347),'874aff',12.11,(9.65,.452),.437)
 preshow('Louvres',(.176,24.065,6.872),(.176,25.311,6.621),'9e67ff',48.81,(5.835,1.763),.513)
 for k in (-1,1):
  preshow('Return',(k*4.454,19.711,7.173),(k*4.267,21.376,6.791),'8c55ff',15.79,(3.36,2.019),.813)
  preshow('Apron',(k*3.039,16.879,6.431),(k*2.557,18.629,5.431),'883dff',3.27,(3.246,.574),1.131)
  preshow('Wedges',(k*1.861,17.289,6.141),(k*1.645,18.168,5.438),'a33cff',.941,(1.361,.29),.576)
 # Change the apparent colour of the existing luminous lenses without
 # moving them. Key both boundaries so work light and alternate cues survive.
 controls=[('Bridge · frosted globes','b165a3',.354,.434),
           ('Header PARs','ff1e10',.015,4.7),('Side ladder','c4b0ec',.042,.149)]
 for name,tint,a,b in controls:
  ins=D.materials[name].node_tree.nodes['Principled BSDF'].inputs
  for field in ('Base Color','Emission Color'):
   q=ins[field]
   if name=='Bridge · frosted globes':
    base=tuple(q.default_value)
    for f,v in ((1,base),(1732,base),(1751,(*srgb(tint),1)),(1919,(*srgb(tint),1)),(1930,base)):key(q,'default_value',f,v)
   else:
    for f in (1820,1919):key(q,'default_value',f,(*srgb(tint),1))
  if name=='Bridge · frosted globes':key(ins['Emission Strength'],'default_value',1733,.02016)
  for f,val in [(1744,a),(1808,a),(1821,b),(1918,b)]:key(ins['Emission Strength'],'default_value',f,val)
 crown_lenses(s)
 for i in range(12):
  q=D.materials['Marquee · RGB %02d'%i].node_tree.nodes['Principled BSDF'].inputs
  for f,v in [(1812+i,1.286),(1919,1.294)]:key(q['Emission Strength'],'default_value',f,v)
  for name in ['Base Color','Emission Color']:
   for f in [1818,1919]:key(q[name],'default_value',f,(*srgb('ff0531'),1))
 # A cooler specular lobe in the dark number. It follows UVs and the
 # incoming ray. The arc of the pan determines where the reflection lands.
 for page in (4,5):
  tree=D.materials['Opening film %d'%page].node_tree
  path=next(n for n in tree.nodes if n.type=='LIGHT_PATH')
  em=next(n for n in tree.nodes if n.type=='GROUP')
  colsource=em.inputs['Color'].links[0].from_socket
  mix=tree.nodes.new('ShaderNodeMixRGB');mix.location=(-250,293)
  mix.label='斜视反射  /  grazing rays';mix.blend_type='MULTIPLY'
  mix.inputs[2].default_value=(1.874,1.527,2.583,1.)
  tree.links.new(path.outputs['Is Glossy Ray'],mix.inputs[0])
  tree.links.new(colsource,mix.inputs[1])
  tree.links.new(mix.outputs[0],em.inputs['Color'])


"""Weather cues on the real set. Ordinary Blender curves, no registered driver functions.
The timeline animates the dial. Set Override anywhere in [0,4] to light an
independent shot. Use -1 to restore the animation.
"""
from core import *
import street
from mathutils import Vector
NAME='天气与时刻  /  Sky, rain & lamps'
names=['晴昼','云起','骤雨','雨后蓝调','深夜']
SUN='kloofendal_38d_partly_cloudy_puresky_4k.hdr'
STORM='kloofendal_overcast_puresky_4k.hdr'
def custom(o,key,x,low,high,desc):
 o[key]=float(x)
 o.id_properties_ui(key).update(min=low,max=high,soft_min=low,soft_max=high,description=desc,precision=3)
def var(d,key,o,prop):
 v=d.variables.new();v.name=key;v.type='SINGLE_PROP'
 v.targets[0].id=o;v.targets[0].data_path=f'["{prop}"]'
def control():
 global ctrl,linker
 ctrl=obj(NAME,None,(1,-2.713,.218))
 ctrl.empty_display_size=.37;ctrl.empty_display_type='PLAIN_AXES'
 custom(ctrl,'Override',-1.,-1.,4.,'−1 跟随影片。0 晴昼，1 云起，2 骤雨，3 雨后蓝调，4 深夜。可取小数。')
 custom(ctrl,'Clock',0.,0.,4.,'影片光照变化，按时间线插值')
 ctrl['Stops']='  ·  '.join(f'{i} {name}' for i,name in enumerate(names))
 # The lamps stay on into blue hour. The rain lets up under the marquee.
 for f,v in [(1,0.),(31,.073),(68,1.),(109,2.),(124,2.124),(181,3.),(192,3.),(293,3.14),
   (312,3.01),(313,2.656),(336,2.676),(432,2.911),(543,3.),(2001,3.),(2041,3.),(2160,4.)]:
  ctrl['Clock']=v;ctrl.keyframe_insert(data_path='["Clock"]',frame=f)
 # Intermediate isolator so neither a camera nor a shader needs a scene dependency.
 linker=obj('日照值  /  Solar cue',None,(1,-2.713,.218))
 linker.empty_display_size=.03
 custom(linker,'Level',0.,0.,4.,'当前天气')
 d=linker.driver_add('["Level"]').driver;d.type='SCRIPTED'
 var(d,'manual',ctrl,'Override');var(d,'dial',ctrl,'Clock')
 d.expression='manual if manual >= 0 else dial'
def track(tgt,prop,ys,index=None):
 f=tgt.driver_add(prop) if index is None else tgt.driver_add(prop,index)
 d=f.driver;d.type='AVERAGE';var(d,'level',linker,'Level')
 for mod in list(f.modifiers):f.modifiers.remove(mod)
 f.extrapolation='CONSTANT'
 for i,v in enumerate(ys):
  k=f.keyframe_points.insert(i,float(v),options={'FAST'})
  k.interpolation='BEZIER'
  k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
 f.update()
 return f
def val(s,ys):return track(s,'default_value',ys)
def vec(s,cols):
 for j,v in enumerate(zip(*cols)):track(s,'default_value',v,j)
def timekey(inp,n):
 for fr in (1,720,1440,2160):
  inp.default_value=n*(fr-1)/24;inp.keyframe_insert(data_path='default_value',frame=fr)
 from bpy_extras.anim_utils import action_get_channelbag_for_slot
 an=inp.id_data.animation_data
 for fc in action_get_channelbag_for_slot(an.action,an.action_slot).fcurves:
  if fc.data_path==inp.path_from_id('default_value'):
   for k in fc.keyframe_points:k.interpolation='LINEAR'

def sky():
 w=scene.world;nt=w.node_tree
 orig=next(n for n in nt.nodes if n.type=='TEX_ENVIRONMENT')
 old=next(n for n in nt.nodes if n.type=='MIX_RGB')
 d=nt.nodes.get('Background')
 view=next(n for n in nt.nodes if n.type=='BACKGROUND' and n!=d)
 # Blue hour retains the original dusk scan and orientation.
 for m in [orig,old,*[n for n in nt.nodes if n.type in {'TEX_COORD','MAPPING'}]]:
  m.location.x-=924;m.location.y-=463
 coord=next(n for n in nt.nodes if n.type=='TEX_COORD')
 def rig(path,tag,y,rotation):
  mp=node(w,'ShaderNodeMapping',-1754,y)
  mp.inputs['Rotation'].default_value[2]=rotation
  t=node(w,'ShaderNodeTexEnvironment',-1488,y)
  t.image=D.images.load(str(cache/path))
  t.label=tag
  link(w,coord.outputs['Generated'],mp.inputs[0]);link(w,mp.outputs[0],t.inputs[0])
  return t.outputs[0]
 sun=rig(SUN,'晴昼  /  Direct sun',1297,.397)
 rain=rig(STORM,'云层  /  Overcast',728,1.555)
 m=node(w,'ShaderNodeMixRGB',-1050,1195)
 link(w,sun,m.inputs[1]);link(w,rain,m.inputs[2])
 val(m.inputs[0],(0,1,1,1,1))
 m=node2(w,m.outputs[0],old.outputs[0],-832,711,'MIX')
 val(m.inputs[0],(0,0,.142,1,1))
 q=node2(w,m.outputs[0],None,-553,373,'MULTIPLY')
 q.inputs[0].default_value=1
 vec(q.inputs[2],[(1.038,1.023,1,.999),(.996,1.028,1.104,1),(.653,.812,1.11,1),(1,1,1,1),(.816,.888,1.15,1)])
 for o,vv in [(d,(1.68,.875,.387,.072,.019)),(view,(2.081,1.496,.843,.127,.038))]:
  link(w,q.outputs[0],o.inputs[0])
  val(o.inputs[1],vv)
 # Change the colour of the atmospheric perspective with the sky.
 if scene.compositing_node_group:
  fog=next((z for z in scene.compositing_node_group.nodes if z.type=='MIX_RGB'),None)
  if fog:
   vec(fog.inputs[2],[(.766,1.,1.35,1),(.814,.919,1.093,1),(.361,.471,.648,1),(.051,.088,.161,1),(.019,.028,.054,1)])
   # The first 60 m stay clear in sunshine even in the elevated roof
   # views. Bring the dense profile forward only with the rain.
   nt=scene.compositing_node_group
   wet=next(n for n in nt.nodes if n.type=='VALTORGB')
   mask=next(o.to_node for o in wet.outputs[0].links)
   clear=nt.nodes.new('ShaderNodeValToRGB');clear.label='晴天能见度'
   clear.location=(-1205,-564);wet.location.x=-1205
   clear.color_ramp.elements[0].color=(0,0,0,1)
   clear.color_ramp.elements[1].color=(0,0,0,1)
   for dist,v in [(29.233,.002),(59.113,.024),(101.692,.115),(204.28,.51),(312,.694),(422,.782)]:
    clear.color_ramp.elements.new((dist-25)/407).color=(v,v,v,1)
   nt.links.new(wet.inputs[0].links[0].from_socket,clear.inputs[0])
   blend=nt.nodes.new('ShaderNodeMixRGB');blend.label='湿度  /  Atmospheric veil'
   blend.location=(-912,-352);mask.location.x=-723
   val(blend.inputs[0],[0,.289,1.,.329,.12])
   nt.links.new(clear.outputs[0],blend.inputs[1]);nt.links.new(wet.outputs[0],blend.inputs[2])
   nt.links.new(blend.outputs[0],mask.inputs[0])
def node2(m,a,b,x,y,operation):
 z=node(m,'ShaderNodeMixRGB',x,y);z.blend_type=operation
 link(m,a,z.inputs[1])
 if b is not None:link(m,b,z.inputs[2])
 return z
def lamps():
 # Mezzanine and cornice practicals. In the July overcast photographs
 # letters and part of the uplights are on before the sky is dark.
 profile=(.015,.684,.669,1.,.879)
 road=(0.,.01,.682,1.,.917)
 family={'Sodium lamp':road,'Lane lamp':road,'Jiaxing Rd lamps':road,'Dusk skylight':(.08,.37,.72,1.,.26),
         'Canopy return':(.06,.227,.395,1.,.74),
         'Upper floor spill':(.015,.113,.349,1.,.343),
         'Amber reflected on street':(.006,.673,1.114,1.,1.03),
         'Marquee wash':(.015,.865,1.176,1.,.94),
         'Canopy spots':(.105,.947,1.12,1.,.94)}
 # After the film's blue hour, the cool lobby becomes distinct from the
 # sodium-coloured stone. The range in the December street cut is greater
 # than this dial (auto white balance changes within a shot).
 deep={'Lobby bounce':'acd9ff','Lobby downlight':'b2deff','Ticket counter bounce':'ccedff',
       'Canopy spots':'b0d9ff','Counter cove':'d3e8ff','Portal':'c8e7ff',
       'Shop threshold':'d3ebff','Warm stone':'ff9628','Rib light':'ff9d26',
       'Stone along the eaves':'ff9024'}
 for o in scene.objects:
  if o.type!='LIGHT':continue
  k=o.name.split('.')[0]
  if k in deep:
   for i,(base,colour) in enumerate(zip(tuple(o.data.color),rgb(deep[k]))):
    track(o.data,'color',(base,base,base,base,colour),i)
  if k in {'Amber reflected on street','Marquee wash','Canopy spots','Dusk skylight','Canopy return'}:o.visible_glossy=False
  if k not in family and k not in {'Rib light','Window edge','Amber return','Coral fringe','Stone along the eaves','Warm stone','Side reflection','Shop cornice'}:continue
  track(o.data,'energy',tuple(o.data.energy*v for v in family.get(k,profile)))
 for mat0 in list(D.materials):
  k=mat0.name
  if k.startswith(('Window light ','Office film')):p=(.024,.125,.348,1.,.558)
  elif k=='Amber incandescent glass':p=(.012,1.596,1.613,1.287,.902)
  elif mat0 in (street.signbulb,street.turq):p=(.022,.917,1.288,1.,.858)
  elif mat0==street.street_lamp:p=road
  elif mat0==street.rose:p=(.434,.923,1.089,1.,1.)
  elif k=='Acrylic • pink fascia':p=(.838,.962,1.094,1.,1.619)
  elif k.startswith('Lemon light'):p=(.109,.643,1.075,1.,.814)
  else:continue
  v=mat0.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
  val(v,[v.default_value*n for n in p])

def math2(m,k,x,y,a,b=None):
 op=node(m,'ShaderNodeMath',x,y);op.operation=k
 for i,arg in enumerate((a,b)):
  if arg is None:continue
  if isinstance(arg,(int,float)):op.inputs[i].default_value=arg
  else:link(m,arg,op.inputs[i])
 return op.outputs[0]
def signal(m,label,x,y,ys):
 z=node(m,'ShaderNodeValue',x,y);z.label=label
 val(z.outputs[0],ys);return z.outputs[0]
def ripple(m,coord):
 # Expanding, short-lived annuli in world coordinates. Each Voronoi cell
 # has its own birth time. Fade to zero at cell edges and at age one.
 def calc(k,x,y,a,b=None):return math2(m,k,x,y,a,b)
 cell=node(m,'ShaderNodeTexVoronoi',-3154,-1710)
 cell.voronoi_dimensions='2D';cell.feature='F1';cell.distance='EUCLIDEAN'
 cell.inputs['Scale'].default_value=3.97
 cell.inputs['Randomness'].default_value=.579
 link(m,coord,cell.inputs['Vector'])
 parts=node(m,'ShaderNodeSeparateXYZ',-2965,-1982);link(m,cell.outputs['Color'],parts.inputs[0])
 clock=node(m,'ShaderNodeValue',-2989,-2253);clock.label='始于落点 / first contact'
 timekey(clock.outputs[0],1.473)
 phase=calc('FRACT',-2585,-2035,calc('ADD',-2784,-2035,parts.outputs[0],clock.outputs[0]))
 R=calc('MULTIPLY',-2560,-1710,cell.outputs['Distance'],2.54)
 front=calc('SUBTRACT',-2358,-1715,R,phase)
 pulse=calc('SINE',-1950,-1650,calc('MULTIPLY',-2163,-1650,front,95.))
 t=calc('ABSOLUTE',-2170,-1935,front)
 window=calc('SUBTRACT',-1793,-1965,1.,calc('MULTIPLY',-1982,-1942,t,7.81))
 window.node.use_clamp=True
 decay=calc('SUBTRACT',-1970,-2246,1,phase)
 shape=calc('MULTIPLY',-1559,-1974,window,window)
 edge=calc('MULTIPLY',-1365,-1937,shape,pulse)
 wt=calc('MULTIPLY',-1617,-2246,decay,calc('MINIMUM',-1954,-2346,1.,calc('MULTIPLY',-2181,-2331,phase,9)))
 return calc('MULTIPLY',-1168,-2014,edge,wt)
def contact(m,coord,normal):
 # A drop crosses the specular path to the sign at 13.4 s. Distances are
 # in metres on the road. One wave crest travels 11 mm per film frame.
 distance=node(m,'ShaderNodeVectorMath',-3135,-2863);distance.operation='DISTANCE'
 link(m,coord,distance.inputs[0])
 distance.inputs[1].default_value=(-.129,-6.357,-.03)
 def knob(x,label,values):
  z=node(m,'ShaderNodeValue',x,-3249);z.label=label
  v=z.outputs[0]
  for f,a in values:
   v.default_value=a;v.keyframe_insert(data_path='default_value',frame=f)
  from bpy_extras.anim_utils import action_get_channelbag_for_slot
  ad=m.node_tree.animation_data
  bag=action_get_channelbag_for_slot(ad.action,ad.action_slot)
  for c in bag.fcurves:
   if c.data_path==v.path_from_id('default_value'):
    for k in c.keyframe_points:k.interpolation='LINEAR'
  return v
 radius=knob(-3111,'水波半径 / m',[(318,-.011),(345,.286)])
 impulse=knob(-2771,'波峰 / attenuation',[(318,0),(319,.48),(321,1),(324,.735),(330,.4),(337,.155),(345,0)])
 weather=signal(m,'檐下落点 / contact',-2533,-3310,(0.,0.,1.,.081,0.))
 def calc(op,x,y,a,b=None):return math2(m,op,x,y,a,b)
 d=calc('SUBTRACT',-2827,-2925,distance.outputs['Value'],radius)
 phase=calc('MULTIPLY',-2616,-2851,d,287.)
 wave=calc('COSINE',-2388,-2832,phase)
 x=calc('ADD',-2599,-3043,d,.011)
 width=calc('MULTIPLY',-2356,-3071,calc('ABSOLUTE',-2479,-3143,x),24.6)
 envelope=calc('SUBTRACT',-2116,-3113,1,width);envelope.node.use_clamp=True
 height=calc('MULTIPLY',-1883,-2897,wave,calc('MULTIPLY',-1869,-3133,envelope,envelope))
 bump=node(m,'ShaderNodeBump',-112,-1445)
 bump.label='落在霓虹倒影中的水滴'
 bump.inputs['Distance'].default_value=.00053
 link(m,calc('MULTIPLY',-1581,-3082,impulse,weather),bump.inputs['Strength'])
 link(m,height,bump.inputs['Height']);link(m,normal,bump.inputs['Normal'])
 return bump.outputs[0]
def puddles(m,asphalt=True):
 p=m.node_tree.nodes['Principled BSDF'].inputs
 tc=node(m,'ShaderNodeTexCoord',-3768,-1067);tc.object=anchor
 coord=tc.outputs['Object']
 noise=node(m,'ShaderNodeTexNoise',-3174,-795)
 noise.inputs['Scale'].default_value=.796 if asphalt else 2.417
 noise.inputs['Roughness'].default_value=.566
 noise.inputs['Detail'].default_value=6.81
 link(m,coord,noise.inputs[0])
 # Add a shallow depression centred on the marquee reflection.
 dist=node(m,'ShaderNodeVectorMath',-3054,-1237)
 dist.operation='DISTANCE';link(m,coord,dist.inputs[0])
 dist.inputs[1].default_value=(-.123,-6.194,-.03)
 depression=node(m,'ShaderNodeMapRange',-2719,-1224)
 a=depression.inputs;a['From Min'].default_value=.512;a['From Max'].default_value=1.484
 a['To Min'].default_value=.264;a['To Max'].default_value=0.
 link(m,dist.outputs['Value'],a[0])
 wet=signal(m,'湿润 / damp',-2187,-496,(0.,.063,1.,.764,.527))
 fill=signal(m,'蓄水 / depth',-2197,-995,(0.,.0,1.,.952,.697))
 depress=math2(m,'ADD',-2440,-809,noise.outputs[0],depression.outputs[0])
 r=node(m,'ShaderNodeMapRange',-2218,-728);a=r.inputs
 link(m,depress,a[0])
 a['From Min'].default_value=.473 if asphalt else .535
 a['From Max'].default_value=.536 if asphalt else .684
 fraction=math2(m,'MULTIPLY',-1955,-870,r.outputs[0],fill)
 def mul(u,v,x,y):return math2(m,'MULTIPLY',x,y,u,v)
 base=mul(wet,.357 if asphalt else .267,-1760,-423)
 gloss=mul(fraction,.691 if asphalt else .614,-1760,-646)
 weight=math2(m,'ADD',-1567,-458,base,gloss)
 weight.node.use_clamp=True;link(m,weight,p['Coat Weight'])
 p['Coat IOR'].default_value=1.333
 rough=math2(m,'SUBTRACT',-1328,-746,.292 if asphalt else .358,mul(fraction,.256 if asphalt else .291,-1549,-746))
 if asphalt:
  # Smoother capillary film in the depression than on the aggregate.
  water=mul(depression.outputs[0],fraction,-1631,-1181)
  rough=math2(m,'SUBTRACT',-1007,-621,rough,mul(water,.076,-1169,-622))
 link(m,rough,p['Coat Roughness'])
 c=p['Base Color'].links[0].from_socket
 col=node2(m,c,None,-221,839,'MULTIPLY')
 col.inputs[2].default_value=((.471,.469,.479,1.) if asphalt else (.641,.662,.69,1.))
 link(m,wet,col.inputs[0]);link(m,col.outputs[0],p['Base Color'])
 # Water sits in the aggregate. Preserve original relief on dry ridges.
 n=p['Normal'].links[0].from_node
 mag=n.inputs['Strength'].default_value
 light=math2(m,'SUBTRACT',-1117,-939,mag,mul(fraction,mag*.814,-1351,-953))
 link(m,light,n.inputs['Strength'])
 fl=node(m,'ShaderNodeTexNoise',-1212,-1315)
 fl.inputs['Scale'].default_value=9.613;fl.inputs['Detail'].default_value=3.425
 link(m,coord,fl.inputs[0])
 b=node(m,'ShaderNodeBump',-593,-895)
 b.inputs['Strength'].default_value=.627;b.inputs['Distance'].default_value=.00156
 link(m,fl.outputs[0],b.inputs['Height'])
 if asphalt:
  # Keep distant asphalt rough, suppress gravel relief across the pool.
  tilt=math2(m,'SUBTRACT',-846,-1319,.627,mul(water,2.047,-992,-1411))
  link(m,tilt,b.inputs['Strength'])
  rain=ripple(m,coord)
  size=signal(m,'雨圈 / spread',-1003,-1790,(0.,.0,.88,.068,.0))
  ring=node(m,'ShaderNodeBump',-291,-1002)
  ring.inputs['Distance'].default_value=.000453
  link(m,rain,ring.inputs['Height'])
  link(m,size,ring.inputs['Strength'])
  link(m,b.outputs[0],ring.inputs['Normal']);b=ring
 normal=contact(m,coord,b.outputs[0]) if asphalt else b.outputs[0]
 link(m,normal,p['Coat Normal'])

def dim(m,name=.4):
 # Leave indirect and specular paths alone when the drops are dry.
 p=m.node_tree.nodes['Principled BSDF'];p.location=(0,0)
 tr=node(m,'ShaderNodeBsdfTransparent',0,336)
 mix=node(m,'ShaderNodeMixShader',334,196)
 link(m,tr.outputs[0],mix.inputs[1]);link(m,p.outputs[0],mix.inputs[2])
 out=m.node_tree.nodes.get('Material Output');out.location=(601,211)
 link(m,mix.outputs[0],out.inputs[0])
 val(mix.inputs[0],(0,0,name,name*.026,0.))
def fall():
 # A sampled 1/70s exposure of a drop, with separate, faster far layers.
 # Kept OUTSIDE the roof. Wet pavement carries the reflected lighting.
 from bpy_extras.anim_utils import action_get_channelbag_for_slot
 cr=random.Random(6211)
 for j,rate in enumerate([5.72,6.73,7.36]):
  m=mat('Falling water • %d'%j,'b7cadb',.125,.04,1.176+j*.295,glass=.14)
  m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.333
  dim(m,.61-j*.043)
  # A slanted periodic prism: the two vertically adjacent repetitions
  # tile under the velocity vector. Each loop is 79, 91 or 113 frames.
  period=(79,91,113)[j]
  tilt=.097+.028*j
  H=rate*period/24
  vv=[];ff=[]
  for fl in range(2):
   for i in range(5309 if fl==0 else 3786):
    if fl==0:
     y=cr.uniform(-24.,-1.954)
     x=cr.uniform(-14.,24.8)
    else:
     y=cr.uniform(-1.971,44.)
     x=cr.uniform(10.34,22.47)
    z=cr.random()*H
    r=cr.uniform(.00152,.00321)
    reach=rate*cr.uniform(.009,.0187)
    a=cr.uniform(0,tau)
    X=r*cos(a);Y=r*sin(a)
    for t in (-1,0,1):
     k=len(vv)
     L=x-tilt*H*t
     h=z+H*t
     if fl and min(L,L+tilt*H)<10.13:continue
     vv.extend([(L+tilt*reach,y,h-reach),(L+X+tilt*reach*.43,y+Y,h-reach*.43),(L,y,h),(L-X+tilt*reach*.43,y-Y,h-reach*.43)])
     ff.append((k,k+1,k+2,k+3))
  part(vv,ff,m)
  ob=finish(f'Rain · 嘉兴路 {j+1}  /  {rate:g} m s⁻¹')
  ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False
  ob.visible_transmission=False;ob.visible_volume_scatter=False
  ob['Speed / m s⁻¹']=rate
  for f,h in [(1,0.),(1+period,H)]:
   ob.location=(h*tilt,0.,-h);ob.keyframe_insert(data_path='location',frame=f)
  a=ob.animation_data
  for fc in action_get_channelbag_for_slot(a.action,a.action_slot).fcurves:
   for key in fc.keyframe_points:key.interpolation='LINEAR'
   fc.modifiers.new('CYCLES')
  # The material handles the fade. Cull the layer away from rain cues.
  for attr in ['hide_render','hide_viewport']:
   f=ob.driver_add(attr);d=f.driver;d.type='SCRIPTED'
   var(d,'level',linker,'Level');d.expression='level < 1.05 or level > 2.98'
def install():
 global ctrl
 coll('03  ·  路面  /  After rain')
 control();sky();lamps()
 puddles(street.road);puddles(street.pavement,False)
 fall()
 beads()
 scene['Exterior light']='Select 天气与时刻, Object → Custom Properties → Override −1 / 0 / 1 / 2 / 3 / 4'
 ctrl['Reference']='July 2026 face and pavement, November 2026 lighting. Weather is an artistic reconstruction.'
 scene.frame_set(1)
 C.view_layer.update()
 log('Animated light and rain',ctrl['Clock'],linker['Level'])

def beads():
 # Sparse wind-blown water on the lower outside face, sheltered by the
 # deep awning. Drops move with the door leaves. Their curvature reflects
 # the bulbs at grazing angles. Spread is concentrated at the lower rails.
 m=mat('Raindrops • water','e0eff9',.042,0,0,glass=.946)
 a=m.node_tree.nodes['Principled BSDF'].inputs
 a['IOR'].default_value=1.333
 trans=node(m,'ShaderNodeBsdfTransparent',0,396)
 mix=node(m,'ShaderNodeMixShader',326,231)
 link(m,trans.outputs[0],mix.inputs[1])
 link(m,a[0].node.outputs[0],mix.inputs[2])
 val(mix.inputs[0],(0,0,1,.743,.147))
 out=m.node_tree.nodes['Material Output'];out.location=(637,211)
 link(m,mix.outputs[0],out.inputs[0])
 rng0=random.Random(17811)
 for j in range(8):
  parent=scene.objects.get('02.6  ·  铜框地弹门 %02d'%(j+1))
  if not parent:continue
  s=1 if j%2 else -1
  if j in (0,7):s=-s
  for i in range(358 if j not in (3,4) else 468):
   x=s*rng0.uniform(.082,.73)
   z=.515+(rng0.random()**2.16)*1.986
   if abs(z-1.36)<.072:continue
   if abs(x)>.603 and min(abs(z-.935),abs(z-1.976))<.033:continue
   r=rng0.uniform(.000505,.00118)+.00231*rng0.random()**4
   h=r*rng0.uniform(.902,1.154)*(1+81*r)
   # Offset summit toward the heavy, wet lower half of each bead.
   verts=[]
   N=10
   for k,d in enumerate([0,.32,.59,.79,.94,.999]):
    rr=r*sqrt(1-d*d)
    for n in range(N):
     c=cos(n*tau/N);t=sin(n*tau/N)
     verts.append((x+rr*c*(1-.126*t),-.008435-d*r*.759,z+t*h*(rr/r)-d*.232*h))
   faces=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(5) for i in range(N)]
   faces.append(tuple(range(50,60)));faces.append(tuple(reversed(range(10))))
   part(verts,faces,m,True)
   if r>.00196 and i%3==0:
    orb((x+.17*r,-.00893,z+r*2.15),(.318*r,.325*r,.667*r),m,8,4)
  o=finish('Windblown beads · %02d'%(j+1));o.parent=parent
  o.visible_shadow=False;o.visible_diffuse=False
  for attr in ['hide_render','hide_viewport']:
   f=o.driver_add(attr);d=f.driver;d.type='SCRIPTED'
   var(d,'level',linker,'Level');d.expression='level < 1.045'
  if j in (3,4):
   angle=parent['Public angle']
   for f,w in [(1,1.),(246,1.),(292,0.),(477+(j-3)*4,0.),(518+(j-3)*5,.983),(535,1.),(2160,1.)]:
    parent.rotation_euler.z=w*angle
    parent.keyframe_insert(data_path='rotation_euler',index=2,frame=f)


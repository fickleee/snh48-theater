"""Haze and practicals, compositing, moving-head cues."""
from core import *
coll('18  ·  亮灯  /  Cue')
# A thin emission field enclosed by each luminaire. Radial falloff uses the
# local cone coordinates, with the light attenuating over the throw.
def shaft(name,a,b,r,c,gain):
 m=D.materials.new(name);m.use_nodes=True;m.node_tree.nodes.clear()
 def calc(op,A,B=None):
  v=node(m,'ShaderNodeMath',calc.x,calc.y);calc.x+=162
  v.operation=op
  for i,val in enumerate((A,B)):
   if val==None:continue
   if type(val) in (int,float):v.inputs[i].default_value=val
   else:link(m,val,v.inputs[i])
  return v.outputs[0]
 calc.x=-1360;calc.y=0
 tc=node(m,'ShaderNodeTexCoord',-1850,0)
 sep=node(m,'ShaderNodeSeparateXYZ',-1640,0)
 link(m,tc.outputs['Object'],sep.inputs[0])
 x,y,z=sep.outputs[:3];xx=calc('MULTIPLY',x,x);calc.x-=162;calc.y=-198;yy=calc('MULTIPLY',y,y);calc.y=0
 rad=calc('SQRT',calc('ADD',xx,yy))
 L=(V(b)-V(a)).length
 calc.x=-1250;calc.y=-425;f=calc('DIVIDE',z,L)
 R=calc('ADD',calc('MULTIPLY',f,r-.084),.084)
 calc.y=-70
 fall=calc('MAXIMUM',calc('SUBTRACT',1,calc('DIVIDE',rad,R)),0)
 calc.y=-420;calc.x=-797
 brightness=calc('POWER',calc('SUBTRACT',1,calc('MINIMUM',1,f)),1.42)
 calc.y=0;calc.x=-210
 fac=calc('MULTIPLY',calc('MULTIPLY',fall,brightness),gain)
 emission=node(m,'ShaderNodeEmission',185,30);emission.inputs[0].default_value=rgba(c)
 link(m,fac,emission.inputs[1])
 out=node(m,'ShaderNodeOutputMaterial',435,75);link(m,emission.outputs[0],out.inputs['Volume'])
 m.cycles.emission_sampling='NONE'
 tube((0,0,0),(0,0,L),.088,m,24,r*1.02)
 o=finish(name);o.location=a;o.rotation_euler=(V(b)-V(a)).to_track_quat('Z','Y').to_euler()
 # A volume boundary is not a solid surface in a workbench preview.
 o.display_type='WIRE'
 o.visible_diffuse=False;o.visible_glossy=False;o.visible_shadow=False;o.visible_transmission=False
 return o,emission
from rigplan import crown,projected,boom,BARS,END_LAMPS
for s in sides:
 for k,x in enumerate((.568,1.673,2.883,4.47) if s==1 else (-.085,-1.293,-2.581,-4.335)):
  a=projected(crown(x),.161)
  b=(s*(5.61-k*1.212),18.615,5.373)
  shaft('Haze · backlight',a,b,.467,'b6caff' if k%2 else '659dff',1.31)
 for k in range(len(BARS)):
  x,y,z=boom(s,k)
  shaft('Haze · booms',(x,y-.08,z),(s*7.933,19.863,z+(1.5-k)*.921),.35,'4e9aff',1.141)
# A faint haze fan extends from the seven outboard PAR lenses. The camera
# can fly through their real volumes. Park them for the other cues.
for i,x in enumerate(END_LAMPS):
 a=projected(crown(x),.183)
 k=-1 if x<0 else 1
 b=(x+k*(.12+.11*(i%3)),20.274,5.379)
 o,e=shaft('Haze · red ends',a,b,.495,'ff0422',1.)
 from lightingwall import range_on
 range_on(o,1818,1930)
def composite():
 nt=D.node_groups.new('Lens | halation','CompositorNodeTree')
 scene.compositing_node_group=nt
 nt.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 # Ray distances stay in metres. Keep the nearer architecture clean and preserve the sky.
 # The Mist AOV includes stochastic glass/sky samples on the bronze panes.
 # Treat depth on the first surface as distance through the outside air.
 scene.view_layers[0].use_pass_z=True
 scene.view_layers[0].pass_alpha_threshold=0.
 ri=nt.nodes.new('CompositorNodeRLayers');ri.location=(-1541,100)
 depth=nt.nodes.new('ShaderNodeMapRange');depth.location=(-1353,-121)
 depth.inputs[1].default_value=25;depth.inputs[2].default_value=432;depth.clamp=True
 nt.links.new(ri.outputs['Depth'],depth.inputs['Value'])
 ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.location=(-1153,-168)
 ramp.color_ramp.elements[0].color=(0,0,0,1);ramp.color_ramp.elements[1].color=(0,0,0,1)
 # The western roof peaks sit at about 250–300 m. Keep them in haze.
 # An infinite ray still reads the actual sky rather than the haze tint.
 for dist,v in [(29.233,.008),(59.113,.211),(101.692,.378),(204.28,.633),(312,.718),(422,.783)]:
  ramp.color_ramp.elements.new((dist-25)/407).color=(v,v,v,1)
 mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-521,115)
 mix.inputs[2].default_value=(.051,.088,.161,1)
 mask=nt.nodes.new('CompositorNodeAntiAliasing');mask.location=(-811,-157)
 mask.inputs['Threshold'].default_value=.072
 nt.links.new(depth.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],mask.inputs[0])
 nt.links.new(mask.outputs[0],mix.inputs[0]);nt.links.new(ri.outputs['Image'],mix.inputs[1])
 glow=nt.nodes.new('CompositorNodeGlare');glow.inputs['Type'].default_value='Bloom';glow.inputs['Quality'].default_value='High';glow.location=(-300,100)
 for key,val in [('Threshold',1.14),('Strength',.294),('Size',.435),('Smoothness',.32),('Saturation',1.14)]:
  if glow.inputs.get(key):glow.inputs[key].default_value=val
 out=nt.nodes.new('NodeGroupOutput');out.location=(60,100)
 nt.links.new(mix.outputs[0],glow.inputs['Image']);nt.links.new(glow.outputs['Image'],out.inputs[0])
 scene.render.compositor_device='CPU'
composite()
log('Lens')


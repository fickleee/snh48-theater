"""Casework and ticket dispensers, keyed to the Oct/Nov 2026 entrance shots."""
from joinery import *
from lobby import steel,acrylic,ash,floorband,blush,litwhite,pale,stoneWhite,shadow,brushedGold,softInk,marine,sea,cream,peach,redbelt,floorband,Cove
from prints import print_panel
from datum import LOBBY as F
champagne=mat('Counter • champagne','a68149',.283,.784,coat=.286)
alloy=mat('Satin brushed plinth','b4b2ac',.326,.651,noise=174)
reveal=mat('Cabinet reveal','493e35',.444,.27,noise=155)
inset=mat('Counter stone • translucent polymer','e8e6e0',.24,.034,coat=.418)
def satin(m,scale,strength):
 p=m.node_tree.nodes['Principled BSDF']
 tc=node(m,'ShaderNodeTexCoord',-1170,-691);tc.object=anchor
 q=node(m,'ShaderNodeTexNoise',-852,-779)
 q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=5.1
 link(m,tc.outputs['Object'],q.inputs[0])
 b=node(m,'ShaderNodeBump',-289,-730)
 b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=.000017
 link(m,q.outputs[0],b.inputs['Height']);link(m,b.outputs[0],p.inputs['Normal'])
satin(inset,945,.127)
satin(acrylic,846,.092)
mica=mat('Pearl acrylic','fcf9f4',.214,noise=178,coat=.451)
fin=mat('Brushed mullion','524743',.283,.66,noise=131)
backlight=lit('Cove strip • frosted','fff2da',2.693)
finish('Foyer finishes and exposed columns',.0024,3)
def countertop(y,x0,x1,R,z0,z1,m):
 arc=[(x1-R+R*sin(a),y+R-R*cos(a),z0) for a in [i*pi/70 for i in range(36)]]
 # Start with the long straight run so the polygon normal is unambiguous.
 poly=[(x0,y,z0),*arc,(x1,4.995,z0),(x1-.287,4.995,z0),(x1-.287,4.687,z0),(x0+.257,4.687,z0),(x0+.257,5.215,z0),(x0,5.215,z0)]
 extrude(poly,(0,0,z1-z0),m)
# The right-hand arris, desk joint and gold lettering are co-visible in the
# clip from the entrance (Nov 28, t=236). The end cap projects past the joint.
countertop(4.142,-2.811,2.327,.413,.409,.518,alloy)
countertop(4.137,-2.837,2.352,.435,.515,.531,reveal)
countertop(4.127,-2.837,2.361,.433,.531,1.196,stoneWhite)
countertop(4.119,-2.838,2.367,.44,1.176,1.194,fin)
countertop(4.080,-2.844,2.403,.487,1.196,1.292,acrylic)
finish('08.1  ·  弧形台端  /  Solid surface counter',.00463,4)
slab(-.369,4.117,.856,4.572,.021,.655,reveal)
slab(-.369,4.107,.855,4.555,.018,.641,inset)
for x in [-2.666,1.923]:slab(x,4.114,.857,.014,.018,.666,steel)
for z in [.526,1.189]:slab(-.373,4.107,z,4.59,.025,.006,alloy)
text('SNH48',(1.38,4.072,.832),.744,.184,champagne,0,'arial.ttf',.045,.00224,1.064)
text('service',(.048,4.094,.693),.255,.042,champagne,0,'calibril.ttf',.009,.0007,1.056)
text('服 务 台',(.047,4.094,.761),.234,.057,champagne,0,'msyh.ttc',.01,.00061)
slab(.048,4.094,.644,.341,.006,.003,champagne)

# Corner kickplate clips and dark grommets at the rear edge of the top.
for x in [-2.731,2.163]:
 for j in range(3):
  y=4.429+j*.209
  screw((x,y,1.292),(0,0,1),.0042,steel,reveal,j)
for x in [-1.629,.337]:
 axis_profile((x,4.591,1.291),(0,0,1),[(0,.039),(.003,.038),(.004,.035),(.003,.028)],fin,36)
 post(x,4.593,1.293,1.297,.022,ink,32)
# The whites above the desk have a shadow gap and a lower, curved lip.
# The rear edge joins the headrail over the wall joint (236 and 330 s).
corners=[(-3.183,3.185),(1.954,3.185),(4.255,2.901),(2.665,6.489),(-3.18,6.489)]
extrude([(x,y,3.265) for x,y in corners],(0,0,.953),mat('Foyer soffit','f5f2eb',.763))
for z,h,r,m in [(3.271,.034,0,white),(3.238,.035,-.005,fin),(3.214,.013,-.018,backlight),(3.169,.084,-.035,acrylic)]:
 curve=[(-.244+2.713*sin(t),4.879-1.465*cos(t)+r,z-h/2) for t in [-pi*.502+1.004*pi*j/112 for j in range(113)]]
 extrude([*curve,(2.469,5.427,z-h/2),(-2.956,5.427,z-h/2)],(0,0,h),m)
# Glint on the right-hand LCD, back-projected through 13 poses by
# validation/counterlight.py. The armature is an estimate at this height.
for x in [-1.868,-.59,.849,1.87]:
 y=3.784 if x<-1.5 else 4.213 if x<1.5 else 4.385
 post(x,y,3.115,3.139,.071,alloy,40)
 post(x,y,3.112,3.118,.059,backlight,36)
 o=light('Counter cove',(x,y,3.098),'fff6ee',5.7,.163)
 o.visible_glossy=x<-1.5
for x,y in [(1.531,4.357),(2.48,5.636)]:
 z=3.127 if x<2 else 3.265
 axis_profile((x,y,z),(0,0,-1),[(0,.059),(.014,.061),(.028,.063),(.031,.062),(.034,.042),(.056,.036)],acrylic,30)
 tor((x,y,z-.037),.041,.003,alloy,30)
 orb((x,y,z-.061),(.031,.031,.021),steel,28,12)
 tube((x,y-.026,z-.066),(x,y-.031,z-.068),.0069,fin,24)
finish('08.2  ·  背衬、金属字与弧形灯槽  /  Desk fittings',.001,3)
import terminal

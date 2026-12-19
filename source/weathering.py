"""Finishes and details on the public elevations."""
from core import *
from street import stone,fascia,concrete,cream,glass,frame,zinc,bronze,signbulb,opals,road,pavement,reflect
from district import roadpaint,posterGold,litwhite,cable,wire
from blocks import alum,edge
coll('01  ·  嘉兴路 267  /  Stonework')
def weather(m,tint,streak=1,bleach=.38):
 a=m.node_tree.nodes.get('Principled BSDF');p=a.inputs
 old=p['Base Color'].links[0].from_socket
 tc=node(m,'ShaderNodeTexCoord',-1650,-832);tc.object=anchor
 mp=node(m,'ShaderNodeMapping',-1380,-810);mp.inputs['Scale'].default_value=(2.87,2.87,.276*streak)
 link(m,tc.outputs['Object'],mp.inputs[0])
 noise=node(m,'ShaderNodeTexNoise',-1110,-813);noise.inputs['Scale'].default_value=2.783;noise.inputs['Detail'].default_value=6.5;noise.inputs['Roughness'].default_value=.685
 link(m,mp.outputs[0],noise.inputs[0])
 ramp=node(m,'ShaderNodeValToRGB',-886,-759)
 for e,u,v in zip(ramp.color_ramp.elements,[.267,.447],[.474,.011]):e.color=(v,v,v,1);e.position=u
 link(m,noise.outputs[0],ramp.inputs[0])
 paint=node(m,'ShaderNodeMixRGB',-542,-486)
 paint.inputs[0].default_value=bleach;paint.inputs[2].default_value=rgba(tint);link(m,old,paint.inputs[1])
 mix=node(m,'ShaderNodeMixRGB',-286,499)
 mix.inputs[2].default_value=rgba('594b3c');link(m,ramp.outputs[0],mix.inputs[0]);link(m,paint.outputs[0],mix.inputs[1]);link(m,mix.outputs[0],p['Base Color'])
weather(stone,'e4ddcd',1,.681)
weather(cream,'e7dfd1',1.4,.24)
weather(fascia,'83796e',1.1,.28)
weather(concrete,'888888',2.267,.17)
# The returns use exposed wiring above the ground floor.
for j in range(6):
 y=1.617+4.936*j
 for k in range(2):
  wire((9.974,y,5.112+.034*k),(9.958,y+4.936,5.175+.032*k),.179,.009)
finish('Side wall · exposed wiring')
log('Weathering')

"""Two-interface sheet glass for large panes.

The ray passes through parallel flat faces with almost no lateral offset.
Calculate Fresnel loss at each face. The transparent branch keeps a clear
sight line to the actual geometry behind the pane and passes daylight.
"""
from core import *
def coating(name,tint,gloss,ior=1.514):
 m=mat(name,'f9fcff',gloss,1.)
 m.diffuse_color=(.23,.31,.36,.15)
 m.cycles.emission_sampling='NONE'
 nodes=m.node_tree.nodes
 out=nodes['Material Output'];out.location=700,117
 metal=nodes['Principled BSDF'];metal.location=-14,-60
 tr=node(m,'ShaderNodeBsdfTransparent',-14,164)
 tr.inputs[0].default_value=(*tint,1)
 F=node(m,'ShaderNodeFresnel',-194,368)
 g=node(m,'ShaderNodeNewGeometry',-657,467)
 # Air → glass on both sides, including above the internal critical angle.
 u=node(m,'ShaderNodeMath',-445,457);u.operation='MULTIPLY_ADD'
 u.inputs[1].default_value=1/ior-ior;u.inputs[2].default_value=ior
 link(m,g.outputs['Backfacing'],u.inputs[0]);link(m,u.outputs[0],F.inputs[0])
 mix=node(m,'ShaderNodeMixShader',383,239)
 link(m,F.outputs[0],mix.inputs[0]);link(m,tr.outputs[0],mix.inputs[1])
 link(m,metal.outputs[0],mix.inputs[2]);link(m,mix.outputs[0],out.inputs[0])
 return m
entry=coating('Door lights • low iron',(.987,.992,.989),.035)
office=coating('Façade glass • bronze',(.934,.919,.903),.068,1.549)


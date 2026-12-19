"""Flat printed matter on model surfaces, in metres. UV corners are bottom-left first."""
from core import *
from functools import lru_cache
from perspective import patch
@lru_cache(None)
def paper(file,glow):
 m=mat('Print / '+Path(file).stem,'f4f3f2',.43,coat=.15)
 t=tex(m,file,-500,260);t.extension='EXTEND'
 a=m.node_tree.nodes.get('Principled BSDF').inputs
 link(m,t.outputs[0],a['Base Color'])
 if glow:
  link(m,t.outputs[0],a['Emission Color']);a['Emission Strength'].default_value=glow
  m.cycles.emission_sampling='NONE'
 m.node_tree.nodes.active=t
 return m
def print_panel(name,p,w,h,file,angle=0,glow=.14,uv=None,tilt=0):
 m=paper(file,glow)
 d=D.meshes.new(name)
 vertices,faces,corners=patch(w,h,uv or [(0,0),(1,0),(1,1),(0,1)])
 d.from_pydata(vertices,[],faces)
 d.materials.append(m)
 layer=d.uv_layers.new(name='UVMap')
 for i,point in enumerate(corners):layer.data[i].uv=point
 d.update()
 item=obj(name,d,p);item.rotation_euler=(tilt,0,angle)
 item['Print source']=file
 return item
def pixels(w,h,*corners):
 return [(x/w,1-y/h) for x,y in corners]


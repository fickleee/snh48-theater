"""A rotation and an individual clay face on every brick in the entry.
The 4K displacement scan brick_wall_001 has 14 courses. Valleys below
were measured on the repeatable scan in pixels. Discard the two areas
where the photographed joint runs through a broken edge.
"""
import numpy as np,random
rows=[
 (46,1147,1939,2788,3629,4436),
 (344,793,1606,2391,3223,4065),
 (634,1169,1994,2856,3661,4488),
 (923,772,2432,3267,4077),
 (1213,1057,1891,2745,3518,4364),
 (1503,750,1573,2387,3207,4045),
 (1799,1125,1926,2802,3610,4402),
 (2098,627,1447,2250,3094,3917),
 (2388,1049,1869,2740,3521,4331),
 (2677,1456,2254,3112,3916),
 (2970,1088,1915,2726,3551,4376),
 (3270,741,1575,2355,3161,3995),
 (3556,1072,1882,2764,3587,4373),
 (3846,798,1615,2379,3190,4031)]
faces=[]
for i,(top,*positions) in enumerate(rows):
 bottom=(rows[i+1][0] if i+1<len(rows) else rows[0][0]+4096)
 for l,r in zip(positions,[*positions[1:],positions[0]+4096]):
  if 672<r-l<978:faces.append((l+54,r-54,top+45,bottom-45))
assert len(faces)==66
uv='Clay • individual faces'

def map_faces(v,spans):
 rng=random.Random(1122)
 buf=np.zeros((len(v),2),dtype=np.float32)
 previous=-1;order=[]
 for a,b,axis in spans:
  if not order:order=rng.sample(range(len(faces)),len(faces))
  j=order.pop()
  if j==previous:j=(j+13)%len(faces)
  previous=j
  l,r,t,h=faces[j]
  block=v[a:b]
  along=block[:,axis]
  across=block[:,2]
  x0,x1=along.min(),along.max()
  z0,z1=across.min(),across.max()
  assert x1>x0 and z1>z0
  if x1-x0<.18:
   w=(r-l)*(x1-x0)/.218
   l=rng.uniform(l,r-w);r=l+w
  if rng.random()<.5:l,r=r,l
  if rng.random()<.5:t,h=h,t
  buf[a:b,0]=(l+(along-x0)*(r-l)/(x1-x0))/4096
  buf[a:b,1]=1-(t+(across-z0)*(h-t)/(z1-z0))/4096
 return buf

def bind(o,spans):
 d=o.data
 v=np.empty((len(d.vertices),3),np.float32)
 d.vertices.foreach_get('co',v.ravel())
 buf=map_faces(v,spans)
 indices=np.empty(len(d.loops),np.int32)
 d.loops.foreach_get('vertex_index',indices)
 layer=d.uv_layers.new(name=uv,do_init=False)
 layer.data.foreach_set('uv',buf[indices].ravel())
 o['Entry bricks']=len(spans)
 o['Clay faces']=len(faces)
 d.update()

def shade(m,colour,normals):
 from core import node,link,tex
 a=m.node_tree.nodes['Principled BSDF'].inputs
 uvmap=node(m,'ShaderNodeUVMap',-1701,1020);uvmap.uv_map=uv
 diffuse,gloss,depth=[tex(m,'brick_wall_001_'+label+'.jpg',-1450,y,label!='Diffuse')
                      for label,y in [('Diffuse',1105),('Rough',1459),('Height',-684)]]
 for im in (diffuse,gloss,depth):link(m,uvmap.outputs[0],im.inputs[0])
 desat=node(m,'ShaderNodeHueSaturation',-1099,973)
 desat.inputs['Saturation'].default_value=.477
 desat.inputs['Value'].default_value=1.111
 link(m,diffuse.outputs[0],desat.inputs['Color'])
 coat=node(m,'ShaderNodeMixRGB',-402,772)
 coat.inputs[0].default_value=.429
 link(m,colour,coat.inputs[1]);link(m,desat.outputs[0],coat.inputs[2])
 link(m,coat.outputs[0],a['Base Color'])
 rough=node(m,'ShaderNodeMapRange',-779,1313)
 rough.inputs['To Min'].default_value=.486;rough.inputs['To Max'].default_value=.922
 link(m,gloss.outputs[0],rough.inputs[0]);link(m,rough.outputs[0],a['Roughness'])
 relief=node(m,'ShaderNodeBump',-201,-414)
 relief.inputs['Distance'].default_value=.0093;relief.inputs['Strength'].default_value=.59
 link(m,normals,relief.inputs['Normal']);link(m,depth.outputs[0],relief.inputs['Height'])
 link(m,relief.outputs[0],a['Normal'])


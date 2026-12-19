"""NII theatre stamp book behind the ticket, only during the second appearance.
Refs: BV1C6J96VEDF, 488.70, 489.60 and 512.80 (stamp upside down held by
the visitor, then the spread under the ticket). Dimensions inferred.
"""
from math import pi,cos,sin
from pathlib import Path
import numpy as np
from ticket_stock import surface,HELD,LENGTH,WIDTH

def impress(folder):
 from PIL import Image,ImageDraw,ImageFont
 from ticket_press import Plate
 # All linework is laid out in stamp coordinates. Printed book typography
 # is kept on another layer from the discontinuous ink deposit.
 p=Plate(32,(0,0,160,117))
 p.mask.paste(0,(0,0,*p.mask.size))
 for page in range(2):
  x=page*80.
  p.type(x+10,6.75,10.9,4.38,'10','timesbd.ttf',146)
  p.type(x+12.92,6.85,4.3,1.63,'SNH48','ARIALNB.TTF',193)
  p.type(x+22.3,6.02,10.4,1.10,'ANNIVERSARY','times.ttf',184)
  p.type(x+22.3,7.86,10.4,1.22,'星梦剧院十周年','simsun.ttc',165)
  p.type(x+70,7.3,3.8,1.7,str(18+page),'times.ttf',119)
  for y0 in [20,38,56,74,92,110]:
   for x0 in [8,31,54]:
    p.type(x+x0+2.75*((y0-20)//18%2),y0,12.4,3.05,'SNH48','calibril.ttf',30)
 page=Image.new('RGB',p.mask.size,'#fff9ee');page.paste('#505663',(0,0,*page.size),p.mask)
 a=Plate(48,(0.,0.,40.,40.))
 a.pen.ellipse((1,1,*a.pt(39.96,39.96)),fill=250)
 a.type(18.08,15.6,14.1,11.2,'II','timesbd.ttf',0)
 a.type(7.45,15.13,12.6,12.74,'N','timesbd.ttf',0)
 a.type(6.54,24.55,13.75,3.21,'SNH48','timesbd.ttf',0)
 a.type(5.98,28.61,15.27,3.41,'THEATER','timesbd.ttf',0)
 a.type(22.11,28.11,13.25,8.46,'10','timesbd.ttf',0)
 def bez(pts,th=.29):
  t=np.linspace(0,1,93)[:,None];z=1-t
  xy=np.hstack((z**3,3*z*z*t,3*z*t*t,t**3))@np.array(pts)
  a.rule(xy,th,0)
 for k in (-1,1):
  def mirror(pts,width=.34):bez([(20+k*x,y)for x,y in pts],width)
  mirror([(0,6.7),(1.7,4),(5.4,.3),(6.2,5.2)],.36)
  mirror([(6.2,5.2),(5,4.3),(1.9,6.3),(0,7.41)],.45)
  mirror([(0,7.28),(4.5,5.1),(9.8,8.5),(16,6.8)],.37)
  mirror([(0,2.12),(1.14,-.23),(4.8,2.35),(0,5.36)],.5)
  mirror([(0,7.3),(1.3,8.9),(2.1,6.57),(1.8,6.32)],1.)
 bez([(4.6,8.5),(10.4,6.78),(17.1,23.1),(26.7,23.1)],.46)
 # Butterfly silhouettes and the leaves either side of the N.
 for x,y,r in [(3.8,18.,1.68),(36.8,16.9,1.99),(17.44,36.96,1.62),(21,35.8,2.48),(8.7,32.4,1.53),(6.7,14.9,.71)]:
  for side in [-1,1]:
   a.pen.polygon([a.pt(x+u*r*side,y+v*r)for u,v in [(0,.1),(.46,-.52),(1.2,-.85),(.9,.04),(.49,.25),(.69,.46),(.28,.68),(0,.49)]],fill=0)
  a.rule([(x,y-.2*r),(x,y+.72*r)],.14,0)
 # Nonuniform ink in the paper fibres. The pattern is constant in UV.
 rng=np.random.default_rng(5128)
 def grain(w,h):
  layer=Image.fromarray(rng.integers(0,256,(h,w),dtype='uint8'))
  return (np.asarray(layer.resize(a.mask.size,Image.Resampling.BICUBIC),dtype='f')-127)/74
 mask=np.asarray(a.mask,dtype='f')/255
 depth=grain(36,36)*.062+grain(130,220)*.084+grain(521,582)*.105+grain(1132,1416)*.081
 pressure=np.clip(.947+depth,0,1)*np.clip(1+(depth+.275)*4.6,0,1)
 alpha=Image.fromarray(np.clip(pressure*mask*255,0,255).astype('uint8'))
 extent=round(38.4*p.r)
 alpha=alpha.resize((extent,extent),Image.Resampling.LANCZOS)
 alpha=alpha.rotate(21,resample=Image.Resampling.BICUBIC)
 page.paste('#ac1439',(*p.pt(8.7,9.25),*p.pt(8.7+extent/p.r,9.25+extent/p.r)),alpha)
 page.save(Path(folder)/'impression.png',compress_level=5)
def add(stub,folder):
 import bpy
 from ticket_material import colour
 def material(name,stock,r=.68,coat=0):
  m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=colour(stock)
  bs=m.node_tree.nodes['Principled BSDF']
  bs.inputs['Base Color'].default_value=colour(stock)
  bs.inputs['Roughness'].default_value=r;bs.inputs['Coat Weight'].default_value=coat
  return m,bs
 page,p=material('NII · 盖章页','fff9ee')
 nt=page.node_tree
 ink=nt.nodes.new('ShaderNodeTexImage');ink.location=(-627,411);ink.label='NII   /   SNH48 THEATER 10'
 image=bpy.data.images.load(str(Path(folder)/'impression.png'),check_existing=True)
 ink.image=image;nt.links.new(ink.outputs[0],p.inputs['Base Color'])
 uv=nt.nodes.new('ShaderNodeTexCoord');uv.location=(-1100,-130)
 n=nt.nodes.new('ShaderNodeTexNoise');n.location=(-591,-153);n.inputs['Scale'].default_value=1100
 nt.links.new(uv.outputs['UV'],n.inputs[0])
 b=nt.nodes.new('ShaderNodeBump');b.location=(-323,-140)
 b.inputs['Strength'].default_value=.184;b.inputs['Distance'].default_value=.000011
 nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
 stack=material('纪念护照 · 书口','e9e4d7')[0]
 white=material('纪念护照 · 内页','fffaf0')[0]
 bound=material('纪念护照 · 压线','d6b897',.49)[0]
 pvc=material('纪念护照 · 蓝边','6289a9',.28,.427)[0]
 # A loosely bent spread with several individual leaves, an actual hinge
 # depression and a slightly proud soft cover. Position from the print's
 # own arc-length coordinates, with a few degrees of relative torsion.
 coords=[];faces=[];maps=[];ids=[]
 def layer(mat,depth,extra,shear,thickness):
  nx,ny=116,83
  x=np.linspace(0.,1.,nx)[None,:];y=np.linspace(0.,1.,ny)[:,None]
  a=.080+extra;h=.117+extra*2;r=.0063+extra
  trim=r-np.sqrt(r*r-(r-np.minimum(np.minimum(y,1-y)*h,r))**2)
  xx=(2*x-1)*(a-trim)
  yy=y*h-extra
  # The binding sits a fraction below the page stack.
  z=depth+.00148*np.exp(-(xx/.0037)**2)+.00028*(1-abs(xx/a))**2
  z=z+.00038*np.cos(yy/.117*pi)*np.abs(xx/a)
  ang=-.104+shear
  across=xx*sin(ang)+(yy-.0585)*cos(ang)+.0143
  along=xx*cos(ang)-(yy-.0585)*sin(ang)+.073
  p=surface(HELD,across,along,False)
  # Linear continuation of the leading tangent where the open spread
  # extends beyond the printed ticket.
  u=np.maximum(-along,0.)
  end=surface(HELD,across,np.zeros_like(along),False)
  slope=(surface(HELD,across,np.full_like(along,.0002),False)-end)/.0002
  p=np.where((along<0)[:,:,None],end-u[:,:,None]*slope,p)
  p[:,:,2]-=z
  uv=np.stack(np.broadcast_arrays((xx+.08)/.16,1-yy/.117),axis=2)
  top=len(coords);off=ny*nx
  coords.extend(p.reshape(-1,3).tolist());p[:,:,2]-=thickness
  coords.extend(p.reshape(-1,3).tolist())
  maps.extend(uv.reshape(-1,2).tolist()*2)
  for j in range(ny-1):
   for i in range(nx-1):
    ix=top+j*nx+i
    face=(ix,ix+nx,ix+nx+1,ix+1)
    faces.extend((face,tuple(v+off for v in reversed(face))))
    ids.extend((mat,1 if mat==0 else mat))
  for edge in (list(range(nx)),list(range(nx-1,off,nx)),list(range(off-1,off-nx-1,-1)),list(range(off-nx,-1,-nx))):
   for j,k in zip(edge,edge[1:]):
    faces.append((top+j,top+k,top+k+off,top+j+off));ids.append(4 if mat==4 else 1)
 layer(0,.00064,0,0,.000112)
 for j in range(3):
  layer(2,.00087+.000232*j,.00027+j*.00013,.0057-j*.002,.000149)
 layer(1,.00165,.00058,-.0031,.00107)
 layer(4,.00292,.00179,.0022,.00049)
 db=bpy.data;me=db.meshes.new('观演纪念护照 · 内页与封皮');me.from_pydata(coords,[],faces)
 for mat in (page,stack,white,bound,pvc):me.materials.append(mat)
 me.polygons.foreach_set('material_index',np.array(ids,dtype='i'))
 me.polygons.foreach_set('use_smooth',np.ones(len(ids),dtype=np.bool_))
 dst=me.uv_layers.new(name='UVMap')
 dst.data.foreach_set('uv',np.array(maps,dtype='f')[np.array(faces).ravel()].ravel())
 me.update()
 o=db.objects.new('观演护照 · Team NII 纪念章',me)
 stub.users_collection[0].objects.link(o);o.parent=stub
 o['Photograph']='BV1C6J96VEDF / 08:08.7, 08:09.6, 08:32.8'
 for prop in ('hide_render','hide_viewport'):
  for f,v in [(1,True),(1388,True),(1389,False),(1416,False),(1417,True),(2160,True)]:
   setattr(o,prop,v);o.keyframe_insert(data_path=prop,frame=f)
 return image
if __name__=='__main__':
 import sys
 impress(sys.argv[1])


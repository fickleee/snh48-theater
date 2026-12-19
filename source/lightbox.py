"""Backlit merchandise cabinet, transcribed from a frontal January 2026 photograph.
No feature on the wall assumes an inventory at the last performance.
"""
from joinery import *
from lobby import steel,acrylic,stoneWhite,mint,peach,softInk,blush,ash,pale
from retail import foil,clearcase
from prints import print_panel,pixels
from displaycase import jacket,poly,cover
stock='wb0101_06.jpg'
# T = a printed team card. x = photograph in a taller unprinted aperture.
layout=['x......T.xxxxxxx.T.xxxxxx.T.xxxxx.',
 '.xxxxxxT..xxxxxx.T.xxxxxx.Tx.xxx.x',
 '.xxxxxxT.x.xxxxx.T.xxxxxx.Tx.xxx.x',
 'x.xxxxxT.xx.xxxx.T.xxxxxx.Txx.x.xx',
 'xx..xxxT.xxx.xxx.T........Txxx.xxx',
 'xxxx..xT.xxxx.xx.T.xxxxxx.Txx.x.xx',
 'xxxxxx.T.xxxxx.x.T.xxxxxx.Tx.xxx.x',
 'xxxxxx.T.xxxxxx..T.xxxxxx.Tx.xxx.x',
 '......xT.xxxxxxx.T.xxxxxx.T.xxxxx.']
assert all(len(line)==34 for line in layout)
def bounds(i,j):
 u0,ref=next((n,m) for n,m in [(27,3098),(17,2018),(7,940),(0,181)] if i>=n)
 u=ref+(i-u0)*107.04+(i-15)*.031*j + (j-5)*.22
 v=786+154.12*j+(j/8-1)*i*.106
 t=layout[j][i]=='T'
 w=30 if t else 24;h=40 if t else 38.8
 if not t:v+=5.8
 return pixels(4096,3071,(u-w,v+h),(u+w,v+h),(u+w,v-h),(u-w,v-h))
collectors=[(i,j) for j,row in enumerate(layout) for i,mark in enumerate(row) if mark=='x'][5::14]
satin=mat('Silk white • shield','caccc8',.411,coat=.143)
panelEdge=mat('Cut MDF','cbc9bf',.36,coat=.149)
backlit=mat('Cabinet • lightbox','f7f8df',.487,emit=2.418,coat=.209)
textink=mat('My SNH48 • ochre','844703',.347,.369,.024)
glow=mat('Pale glowing header','f9fae9',.343,emit=.932)
railGold=mat('Cabinet • fine gilded rail','965d11',.281,.677,noise=394)
returns=mat('Shelf • shadow backing','afa59b',.576,noise=56)
edge=mat('Poly sleeves','878482',.251,.572)
whitewrap=cover('Packaged • specular',.115)
# Pixel-to-metre conversion uses the shelf merchandise as approximate scale.
width=3.108
# Leave the clear cross-aisle between the end of the steps and the café jamb.
center=3.336
ratio=.00325
Y=lambda x:center-(x-459)*ratio
Z=lambda y:1.054+(548-y)*ratio
face=8.789
def array():
 p0=8.877
 slab(p0,Y(464),Z(273),.088,3.183,1.793,satin)
 for k in sides:slab(p0-.04,Y(464)+k*1.594,1.606,.101,.033,2.365,acrylic)
 # Recesses rather than a print showing a whole shelf.
 X=face
 # A common backing and CNC openings with a rolled lip, including empty holes.
 def center_at(i):return Y(42.1+i*24.976+sum((i>=7,i>=17,i>=26))*2.62)
 def rect(x,lo,hi,bottom,top):
  return [(x,lo,top),(x,hi,top),(x,hi,bottom),(x,lo,bottom)]
 slab(X+.04,center,1.806,.008,width+.036,1.183,backlit)
 for i in range(34):
  y=center_at(i);width0=.05857;height0=.0816
  li=(center_at(i+1)+y)/2 if i<33 else center-1.579
  ri=(center_at(i-1)+y)/2 if i>0 else center+1.579
  for j in range(9):
   z=Z(182.5+j*35.94);mark=layout[j][i]
   ta=z+.5*35.94*ratio if j>0 else Z(137)
   tb=z-.5*35.94*ratio if j<8 else Z(508)
   rings=rect(X,li,ri,tb,ta)
   for xd,d in [(0,.00051),(.00019,.00017),(.000543,0),(.0347,0)]:
    rings+=rect(X+xd,y-width0/2-d,y+width0/2+d,z-height0/2-d,z+height0/2+d)
   # Winding points toward the shop on the front, into the recess on the reveals.
   fs=[(a+k,a+(k+1)%4,a+4+(k+1)%4,a+4+k) for a in (0,4,8,12) for k in range(4)]
   part(rings,fs,satin)
   if not j and i in (7,17,26):slab(X-.00018,ri,(Z(140)+Z(504))/2,.00036,.00067,Z(140)-Z(504),returns)
   if mark!='.':
    t=mark=='T';w=.0502 if t else .0404;h=.0701 if t else .0641
    dz=0 if t else -.0055
    slab(X+.0123,y,z+dz,.0021,w+.0024,h+.0024,acrylic)
    art=print_panel('Card • %02d-%d'%(i+1,j+1),(X+.01098,y,z+dz),w,h,stock,-pi/2,.035,bounds(i,j))
    p=art.active_material.node_tree.nodes['Principled BSDF']
    p.inputs['Specular IOR Level'].default_value=.112
    p.inputs['Coat Weight'].default_value=.021
    m=art.active_material
    if not m.get('Contact paper'):
     m['Contact paper']=True
     q=node(m,'ShaderNodeGamma',-206,267)
     q.inputs[1].default_value=1.197
     link(m,p.inputs['Base Color'].links[0].from_socket,q.inputs[0])
     link(m,q.outputs[0],p.inputs['Base Color'])
    art['As seen']='01 Jan 2026 (reference inventory)'
    slab(X+.0101,y,z+dz,.0007,w+.001,h+.002,poly)
 finish('34 × 9  /  Card apertures')
 for h,t in [(140,.0071),(61,.009),(57,.0025),(144,.0031)]:
  slab(X-.035,Y(460),Z(h),.087,3.173,t,railGold)
 slab(X-.025,Y(460),Z(100),.083,3.169,.234,glow)
 for t,y,w,h,font,space in [('my',348,.189,.109,'calibril.ttf',.964),('SNH48 SHOP',491,.575,.114,'arialbd.ttf',1.08),
 ('w w w . s n h 4 8 . c o m',126,.589,.025,'arial.ttf',1.214),('w w w . s n h 4 8 . c o m',795,.589,.025,'arial.ttf',1.214)]:
  text(t,(X-.069,Y(y),Z(100)),w,h,textink,-pi/2,font,.0045,.00037,space)
 slab(X+.006,Y(461),Z(55)+.511,.089,3.171,1.008,satin)
 slab(X+.014,Y(463),Z(529),.028,3.141,.139,satin)
 finish('my SNH48 SHOP  /  Header',.00091,3)
 for j in range(5):
  y=center+(j-2)*.722
  angle=pi*.136
  start=V((8.275,y,3.482))
  d=V((sin(angle),0,-cos(angle)))
  axis_profile(start,d,[(0,.035),(.015,.045),(.136,.045),(.145,.04)],pale,24)
  tube(start+d*.143,start+d*.147,.033,glow,24)
  post(start.x,y,start.z,3.677,.016,steel,20)
  light('Shop wash',tuple(start+d*.171),'fbfaff',3.481,.192,(8.802,y,1.684))
 slab(8.284,center,3.692,.087,3.299,.064,acrylic)
 finish('Retail track lights',.00083,2)
def stacks():
 # Four steps, with a thin wrapping seam along each aligned stack. The
 # unobstructed photo references are used only on the fronts of the physical cases.
 cr=random.Random(18)
 titles=['22c','25c','15c','16e','18d','16d','18a','15b','14c','19a','19b','19c','24c','24b','24a','25a','25b','13c']
 for j in range(4):
  z=1.016-.16*j;X=8.588-j*.157
  slab((X+8.928)/2,center,z-.082,8.928-X,width+.019,.154,returns)
  for a in (-1,0,1):
   slab((X+8.91)/2,center+a*width/3,z-.019,8.912-X,width/3-.003,.052,acrylic)
   slab(X-.004,center+a*width/3,z-.011,.013,width/3-.004,.051,stoneWhite)
  for k in range(8):
   y=center+1.404-k*.178
   N=cr.choice([2,3,4,5,6])
   angle=cr.uniform(.199,.421)
   c=cos(angle);s=sin(angle);key=titles[(k+(3-j)*5)%len(titles)]
   height=z+.008+.063*c+.006*s
   for q in range(N):
    x=X+.049+.01285*q/c
    slab(x,y,height,.0114,.142,.126,edge if not q else foil[(j+q*k)%9],(0,angle,0))
    for a in sides:slab(x+.059*s*a,y,height+.059*c*a,.0109,.14,.0051,clearcase,(0,angle,0))
   # Local right vector points down -Y along the shelves.
   from mathutils import Matrix
   M=Matrix.Rotation(angle,3,'Y')@Matrix.Rotation(-pi/2,3,'Z')
   p=V((X+.049,y,height))+M@V((.003,-.0059,0))
   im=jacket(key,p,.121,.118,-pi/2,glow=.052,name='CD pack')
   im.rotation_euler=M.to_euler()
   box(V((X+.049,y,height))+M@V((0,-.0076,0)),(.142,.001,.126),whitewrap,M)
  for k in range(11):
   y=center-.066-k*.138
   n=cr.choice([2,5,8,9,14])
   small=cr.random()>.36
   a=.059 if small else .105
   b=.074 if small else .124
   for q in range(n):
    x=X+.096+cr.uniform(-.003,.003);l=y+cr.uniform(-.003,.003);h=z+.014+q*.0065
    slab(x,l,h,b,a,.0063,foil[(k+2*j)%9],(0,0,cr.uniform(-.052,.052)))
    if q==n-1:
     p=print_panel('Stock • packaged photos',(x,l,h+.00338),a*.953,b*.969,stock,-pi/2,.037,bounds(*collectors[(k+j)%len(collectors)]),-pi/2)
     slab(x,l,h+.0043,b,a,.0009,whitewrap)
  finish('Inventory %d  /  Tiered stock'%(j+1),.00029,2)
 slab(8.386,center,.463,.91,width+.018,.11,acrylic)
 finish('Shop • plinth',.0053,3)
def construct():
 coll('08b  ·  周边处  /  Display wall')
 array();stacks()
 coll('08  ·  入口大厅  /  Lobby')


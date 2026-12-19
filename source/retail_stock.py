"""Cabinet samples from the official shop, May and October 2026.
Inserts have measured print coordinates. Arrangement, thickness and stock
are illustrative, separate from the photographed January back wall.
"""
from joinery import *
from prints import paper, pixels
from lobby import steel,acrylic,stoneWhite,softInk

card='qj-card.png'
ep='qj-standard.jpg'
tv='qj-tv.jpg'
mag='qj-magnets.jpg'
duo='same-wave.png'
urls={card:18354,ep:18357,tv:18362,mag:18361,duo:17498}
def rect(x,y,w,h):return [(x,y+h),(x+w,y+h),(x+w,y),(x,y)]

def rounded(w,h,r):
 return [(x+r*cos(a),y+r*sin(a)) for i,(x,y) in
  enumerate(((w/2-r,h/2-r),(-w/2+r,h/2-r),(-w/2+r,-h/2+r),(w/2-r,-h/2+r)))
  for a in (pi*.5*(i+k/6) for k in range(7))]

def prism(x,y,z,loop,depth,m,rot=0):
 v=[(x+u*cos(rot)-t*sin(rot),y+t*cos(rot)+u*sin(rot),b) for b in (z,z+depth) for u,t in loop]
 n=len(loop)
 part(v,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)

def product(name,file,corners,x,y,z,w,h,r=.002,angle=0,outline=None):
 # The entire print is UV-mapped without generating any new portraits.
 path=outline or rounded(w,h,r)
 mat=paper(file,.0625)
 shader=mat.node_tree.nodes['Principled BSDF'].inputs
 shader['Roughness'].default_value=.328
 shader['Coat Weight'].default_value=.263
 shader['Specular IOR Level'].default_value=.22
 d=D.meshes.new(name)
 d.from_pydata([(a,b,0.) for a,b in path],[],[list(range(len(path)))])
 d.materials.append(mat)
 uv=d.uv_layers.new(name='UVMap')
 a,b,c,e=[V(t) for t in pixels(1000,1000,*corners)]
 for i,(u,v) in enumerate(path):
  s=u/w+.5;t=v/h+.5
  uv.data[i].uv=a.lerp(b,s).lerp(e.lerp(c,s),t)
 d.update()
 o=obj(name,d,(x,y,z));o.rotation_euler.z=angle
 o['Print source']=file;o['Catalogue']='https://m.48.cn/goods/item/'+str(urls[file])
 return o

# Bottom-left first. The seven different acrylic charms have no screen in the room.
televisions=[
 [(145,496),(452,424),(400,216),(95,290)],[(492,411),(714,357),(677,209),(455,264)],
 [(155,705),(377,651),(340,503),(118,557)],[(414,644),(637,590),(600,441),(378,495)],
 [(676,581),(899,527),(862,378),(640,432)],[(375,869),(597,815),(560,666),(339,720)],
 [(636,806),(857,752),(820,603),(599,657)]]
magnets=[(92,259,161,205)]+[(x+1,y+1,140,hh) for y,hh,cols in [
 (258,143,[340,506,674]),(403,144,[255,423,590,757]),
 (550,143,[172,340,506,674]),(696,170,[252,420,586,754])] for x in cols]

def install(Y,Z):
 pink=mat('Keychain · rose PMMA','b04645',.264,.039,coat=.477)
 trim=mat('Keychain · polished edge','f8c8bd',.21,.52,coat=.35)
 velvet=mat('Flocked backing','332333',.712,.068,noise=1293,fabric=.44)
 peach=mat('Pink card mount','f6cccf',.37,.22,noise=278,coat=.219)
 navy=mat('Exchange mount','274264',.46,.118,noise=337,coat=.12)
 lining=mat('Silk mount','ecdcc8',.496,.059,noise=807,coat=.132)
 blue=mat('Same wave · edge','7799b5',.196,.17,coat=.39)
 nickel=mat('Merchandise · steel split ring','cacaca',.19,.856,coat=.411)
 pearl=mat('EP · iridescent foil','e6dae3',.209,.884,coat=.192)
 wrap=mat('Poly bag crimp','ebe0d2',.352,.43)
 paperedge=mat('Card edge','f9f4ee',.643,noise=627)
 def holder(x,y,m):
  # A stacked backboard, corner radii, folded edge and the thin seal at the top.
  prism(x,y,Z,rounded(.129,.153,.004),.0037,velvet)
  prism(x,y,Z+.00372,rounded(.128,.152,.0038),.00137,m)
  for z in (-.0715,.0715):
   for k in (-1,1):slab(x,y+z+.00075*k,Z+.00525,.119,.00042,.0002,wrap)
  for side in (-1,1):slab(x+.0619*side,y,Z+.00532,.00063,.136,.00027,wrap)
 def charm(x,y,z,i):
  y-=.007
  w=.099;h=.0675
  prism(x,y,z,rounded(w+.00094,h+.00094,.007),.0016,softInk)
  prism(x,y,z+.0016,rounded(w,h,.0064),.0044,pink)
  product('千金 · 亚克力挂件 %d'%(i+1),tv,televisions[i],x,y,z+.00612,w-.00095,h-.00095,.00655)
  # Split ring with a short nickel link and metal eyelet.
  for k in range(2):tor((x,y+.055,z+.00104+k*.00103),.00996,.00058,nickel,36)
  tor((x,y+.044,z+.00156),.00267,.00056,nickel,24,0)
  tor((x,y+.0398,z+.00167),.00274,.00055,nickel,24)
  tube((x,y+.0335,z+.00216),(x,y+.038,z+.00216),.00077,nickel,14)
  for j in (0,1):
   yy=y+.0195-.0124*j
   tor((x+.0384,yy,z+.0064),.00495,.00056,nickel,32)
   post(x+.0384,yy,z+.00629,z+.00681,.0031,trim,24)
   slab(x+.0384,yy,z+.00696,.0051,.0005,.0003,softInk,(0,0,.61+j*1.31))
 def magnet(x,y,z,i):
  w=.087;h=.104
  prism(x,y,z,rounded(w+.002,h+.002,.003),.00238,softInk)
  prism(x,y,z+.0024,rounded(w+.001,h+.001,.0027),.0026,trim)
  product('千金 · 冰箱贴 %02d'%(i+1),mag,rect(*magnets[i]),x,y,z+.00511,w,h,.00244)
 def pack(x,y,z,i):
  # Loose cards at a measured orientation, card back, paper ply and printed face.
  for j in range(3):
   a=(1-j)*.135-.119;xx=x-.016+.014*j;yy=y+.009-.008*j
   w=.062;h=.100
   zz=z+j*.00112
   prism(xx,yy,zz,rounded(w+.00072,h+.00072,.0036),.00095,paperedge,a)
   src=card if j<2 or i%2==0 else ep
   if src==ep:corners=rect(432,255,163,231)
   elif j<2:corners=[(697,787),(929,842),(929,275),(697,314)]
   else:corners=[(384,850),(692,813),(692,293),(384,272)]
   product('千金 · 主题小卡' if src==card else '千金 · 内封生写',src,corners,xx,yy,zz+.00103,w,h,.0033,a)
 def booklet(x,y,z):
  prism(x,y,z,rounded(.118,.118,.001),.0043,paperedge)
  product('千金 · 歌词本',ep,rect(108,253,234,235),x,y,z+.00443,.118,.118,.00053)
  slab(x-.057,y,z+.00461,.00077,.116,.00027,wrap)
 def disc(x,y,z):
  # The print and recording layer have a real centre hole.
  def annulus(a,b):
   n=80;mesh=D.meshes.new('CD')
   pts=[(r*cos(tau*j/n),r*sin(tau*j/n),0.) for r in (a,b) for j in range(n)]
   mesh.from_pydata(pts,[],[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)])
   mesh.materials.append(paper(ep,.0625));uv=mesh.uv_layers.new(name='UVMap')
   for i,l in enumerate(mesh.loops):
    u,v,_=pts[l.vertex_index]
    uv.data[i].uv=(.789+u*1.977,.633+v*1.977)
   mesh.update()
   o=obj('千金 · CD',mesh,(x,y,z+.0021));o['Print source']=ep
   o['Catalogue']='https://m.48.cn/goods/item/18357'
  axis_profile((x,y,z),(0,0,1),[(0,.0075),(.0004,.060),(.00182,.060),(.00194,.0075),(0,.0075)],pearl,80,False)
  annulus(.012,.0592);tor((x,y,z+.0021),.012,.00029,nickel,48)
  tor((x,y,z+.00191),.05968,.00036,nickel,80)
 def twin(x,y,z):
  # Outline of the two halves of the opened slider, traced around the print.
  path=[(62,464),(64,422),(76,384),(96,352),(126,321),(166,304),(205,298),(251,301),(298,318),
        (335,351),(335,436),(651,436),(651,351),(686,322),(728,303),(770,297),(812,301),
        (851,315),(884,337),(912,373),(926,420),(928,474),(916,528),(886,594),(846,657),
        (781,736),(706,806),(651,846),(651,722),(335,722),(335,846),(258,780),(180,704),
        (121,628),(86,554)]
  outline=[((a-495)*.000126,(573-b)*.000126) for a,b in path[::-1]]
  prism(x,y,z,outline,.00412,blue)
  product('同频 · 双人抽拉挂件',duo,rect(62,297,866,552),x,y,z+.00427,.109116,.069552,outline=outline)
  # Beads and a spring clasp.
  for j in range(25):
   a=2.86-j*.188
   orb((x+.0349+.01212*cos(a),y+.045+.009*sin(a),z+.00122),(.00103,)*3,nickel,10,5)
  tube((x+.044,y+.052,z+.001),(x+.048,y+.046,z+.001),.00145,nickel,14)
 # The rear row is kept lower than the chrome support at the back of the glass.
 for j,slots in enumerate((('p','p','t0','t1','t2','t3','t4','t5','t6','d','b','p'),
                           ('m4','m5','m6','m7','m8','m9','m10','m11','m12','m13','m14','m15'),
                           ('d','b','p','p','m1','m2','m3','m0','b','d','p','b'))):
  for i,s in enumerate(slots):
   x=6.312+.147*i;y=Y-.168+.167*j;z=Z+.00544
   kind=s[0]
   holder(x,y,{'m':velvet,'t':peach,'p':navy,'d':lining,'b':lining}[kind])
   if kind=='m':magnet(x,y,z,int(s[1:]))
   elif kind=='t':charm(x,y,z,int(s[1:]))
   elif kind=='b':booklet(x,y,z)
   elif kind=='d':disc(x,y,z)
   elif (i+j)%3==0:twin(x,y,z)
   else:pack(x,y,z,i)
 finish('08.81 · 千金与同频 / Catalogue samples',.00019,2)

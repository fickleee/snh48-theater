"""Ground floor café: June through November 2026 Mini Live stage.
The stage is at the inland end, looking toward the shop-side glass.
The public door recesses stop at their visible edges.
"""
from joinery import *
from lobby import wood,steel,blush,ash,stucco,stoneWhite,softInk,pale,brushedGold,acrylic,Cove,peach,cream,mint,lemon,glass,litwhite
from prints import print_panel
from datum import LOBBY as F
from cafeplan import BACK,STAGE,stage_pt,FLOOR
coll('10  ·  咖啡区  /  Café')
log('Mini Live stage')
stageRoot=obj('小舞台  /  Mini Live',None,stage_pt(0,0,0))
previous={o.as_pointer() for o in scene.objects}
cr=random.Random(196)
velour=mat('Sateen • champagne drape','938575',.617,noise=337,fabric=.356)
sateen=velour.node_tree.nodes['Principled BSDF'].inputs
sateen['Sheen Tint'].default_value=rgba('f6eacf')
sateen['Sheen Roughness'].default_value=.423
sateen['Specular IOR Level'].default_value=.296
trim=mat('Looped gimp • sand','d1bc93',.455,noise=261,fabric=.147)
pearls=mat('Pearl drop','ddba75',.266,.284,coat=.335)
strand=mat('Fine gold thread','b79c6e',.4,.346,noise=114)
matte=mat('Powder coat • coffee bar','23222a',.459,.434,noise=211)
grey=mat('Speaker fabric','27242a',.732,noise=308,fabric=.151)
enamel=mat('Aquamarine enamel','55b8c2',.328,.241,noise=71,coat=.331)
beech=mat('Folding chair • warm stain','a45d30',.36,noise=123,coat=.31)
lightash=pbr('Platform • clear lacquer','wood_floor',3.724,(1.628,1.27,1.03),.361,.184,rot=1.570796,coat=.328)
paint=mat('Café • taupe','c9b9a9',.667,noise=77)
last=mat('Fascia • coffee','6c4b32',.437,noise=38)
soft=lit('Practical • warm','fff9e8',3.581)
wire=mat('Patch cord','18171a',.466,.211)
X=6.11
H=F+.167
# Local XY remains the long-established coordinate system of the
# table and curtain. One rigid quarter-turn puts the platform into the hall.
# An offset at the rear preserves the open right jamb, seen at 02:45.
slab(X,16.707,2.256,5.087,.174,3.76,paint)
slab(X,15.23,3.569,4.967,2.978,.151,stucco)
slab(X,13.78,3.821,4.972,.18,.617,stucco)
slab(X,16.59,.64,4.878,.047,.127,last)
slab(X,15.203,.476,4.838,2.794,.143,last)
for j in range(21):
 y=13.861+j*.134
 a=cr.uniform(-1.58,1.58)
 for b,d in [(-2.407,a),(a,2.407)]:slab(X+(b+d)/2,y,H-.012,d-b-.002,.133,.024,lightash)
for x in [3.801,4.524,5.31,6.11,6.93,7.681,8.377]:
 screw((x,13.806,H-.071),(0,-1,0),.0046,brass,matte,x)
slab(X,13.812,H-.018,4.838,.048,.036,beech)
slab(X,13.787,H-.014,4.838,.004,.008,brushedGold)
for k in range(3):slab(X,13.804+k*.008,H+.0002,4.783,.003,.002,brass)
finish('10.1  ·  低台、侧门与地板  /  Low stage',.0018,3)
# Actual front of a wall hung television, trim, recessed wall mount, a power bar and loop leads.
slab(X,16.493,1.919,.721,.212,.529,matte)
smooth_box((X,16.383,1.943),(2.046,.083,1.173),.017,ink)
slab(X,16.332,1.943,2.021,.022,1.147,matte)
print_panel('Mini Live • changeable TV slate',(X,16.316,1.944),2.009,1.13,'miniLive.jpg',glow=1.182)
for s in sides:
 slab(X+s*1.015,16.317,1.944,.012,.013,1.156,matte)
 slab(X,16.317,1.944+s*.571,2.03,.013,.012,matte)
slab(X,16.319,1.359,.111,.023,.031,ink)
tube((X+.036,16.31,1.36),(X+.036,16.301,1.36),.0018,teal,12)
slab(X-.09,16.565,.966,.326,.091,.104,acrylic)
for j in range(3):
 x=X-.205+j*.112
 slab(x,16.504,.968,.066,.054,.069,white)
 screw((x,16.475,.985),(0,-1,0),.0039,steel,ink)
 pts=[]
 for i in range(40):
  a=i/39
  pts.append((x+.249*sin(a*pi)+a*.134*j,16.465-.108*sin(pi*a),.948+.527*a-.317*sin(pi*a)))
 round_path(pts,.0056,wire,9)
finish('10.2  ·  挂壁电视与引线  /  TV and art')
def surface(rows,m):
 nr,nc=len(rows),len(rows[0])
 part([p for row in rows for p in row],[(j*nc+i,j*nc+i+1,(j+1)*nc+i+1,(j+1)*nc+i) for j in range(nr-1) for i in range(nc-1)],m,True)
# Full-length sides and interleaved scalloped valances. All folds modelled.
for s in sides:
 rows=[]
 for j in range(28):
  v=j/27;row=[]
  for i in range(167):
   u=i/166
   a=u*tau*9.7+v*.37+sin(u*16)*.42
   x=X+s*(1.057+u*1.273+.029*sin(v*pi*2.1+u*4)+.023*v*u)
   y=16.168+.081*sin(a)+.024*cos(2*a+.56)+.026*u+.023*sin(12*u)-.035*v**3
   z=3.489-v*2.898+.011*sin(a+.698)*v**3
   row.append((x,y,z))
  rows.append(row if s>0 else row[::-1])
 surface(rows,velour)
 for k in [-1,0]:round_path([r[k] for r in rows],.0045,trim,9)
 round_path(rows[-1],.0037,trim,8)
 panel=finish('10.3  ·  '+('右侧可拉帘  /  Tieback' if s>0 else '左侧帘  /  Full drop'))
 if s>0:
  panel.shape_key_add(name='垂下  /  Full drop',from_mix=False)
  key=panel.shape_key_add(name='收拢  /  Passage',from_mix=False)
  for vtx in key.data:
   x,y,z=vtx.co
   v=max(0,min(1,(3.489-z)/2.898))
   k=max(0,min(1,v/.246));k=k*k*(3-2*k)*(.917+.079*sin(pi*v))
   u=(x-X-1.057)/1.273
   vtx.co.x=x-.859*k*u-.051*k
   vtx.co.y=y-.116*k*sin(pi*v)
  key.value=.02
  panel['Access']='Gather the right drape. The doorway further right is outside the stage.'
# Eight drooping bays above the full width of the platform.
for j in range(8):
 width=.582
 x0=X+(j-4)*width
 def xyz(u,v):
  a=sin(u*pi);p=sin((u-.381)*pi)
  x=x0+width*u+.036*cos(u*pi)*(v-1)
  y=16.018-.037*cos(tau*(4.413*v+.213*sin(pi*u)))-.068*v*a-.037*sin(u*pi*.391)-.009*(j%2)
  z=3.519-v*(.162+.307*max(a,.0)**.76)-.046*a+.014*sin(v*7*pi+u*3.16)
  return (x,y,z)
 rows=[[xyz(i/48,k/50) for i in range(49)] for k in range(51)]
 surface(rows,velour)
 for k in [47,50]:round_path(rows[k],.0067 if k==50 else .0043,trim,10)
 for i in range(1,41):
  x,y,z=xyz(i/41,1)
  for p in (-1,1):
   round_path([(x+.0062*p*sin(t*pi/7),y-.0017*p,z-.0196*t/7) for t in range(8)],.00092,trim,5)
  if i%4:continue
  h=.081+.012*cos(i*pi/4)+cr.uniform(-.006,.007)
  post(x,y,z-h,z-.009,.00117,strand,7)
  for v,r in ((.019,.0038),(.03,.0068),(.051,.0041),(h-.012,.0051)):
   orb((x,y,z-v),r,pearls,10,6)
  axis_profile((x,y,z-h),(0,0,-1),[(-.008,.0025),(-.003,.006),(.004,.009),(.011,.0094),(.015,.0087),(.021,.0047),(.022,.002)],pearls,14)
finish('10.3  ·  帘幔、镶边与垂珠  /  Swags and pearl fringe')
# Powder coated turquoise trestle, tabletop and inward diagonal braces.
Y=14.979
for side in sides:
 for k in sides:
  x=X+.303*side;y=Y+.28*k
  slab(x,y,H+.506,.024,.024,.966,enamel)
  post(x,y,H,H+.029,.016,matte,16)
  for l in (0,.951):
   z=H+.048+l
   slab(x,Y,z,.025,.567,.024,enamel)
   slab(X,y,z,.61,.022,.023,enamel)
  beam((x,Y-.273*k,H+.065),(x,y,H+.986),.015,.014,enamel)
  beam((X-.302*side,y,H+.063),(x,y,H+.984),.015,.014,enamel)
  for j in range(2):
   z=H+.048+j*.466
   beam((x,Y,z),(x,y,z+.457),.013,.013,enamel)
   beam((X,y,z),(x,y,z+.457),.013,.013,enamel)
   screw((x,y+k*.013,z+.01),(0,k,0),.0037,steel,ink)
slab(X,Y,H+1.017,.64,.608,.032,acrylic)
slab(X,Y,H+.997,.641,.61,.013,enamel)
finish('10.4  ·  青色交叉杆桌  /  Turquoise table',.0012,3)
for s in sides:
 x=X+.927*s;y=15.013
 R=Euler((0,0,.116*s)).to_matrix()
 def Q(u,v,z):return R@V((u,v,z))+V((x,y,H))
 def K(u,v,z,w,d,h,m):box(Q(u,v,z),(w,d,h),m,R)
 for k in sides:
  P=[]
  for a in range(12):
   j=a*pi/22
   P.append(Q(k*.216,-.188+.047*(1-cos(j)),.474+.047*sin(j)))
  pts=[Q(k*.216,-.219,.012),Q(k*.216,-.188,.471),*P[1:],Q(k*.216,.147,.524)]
  pts.extend(Q(k*.216,.147+.045*sin(j*pi/22),.479+.045*cos(j*pi/22)) for j in range(1,12))
  pts.append(Q(k*.216,.23,.008))
  round_path(pts,.0138,steel,16)
  for u in (-.218,.23):tube(Q(.216*k,u,0),Q(.216*k,u,.028),.015,matte,14)
  tube(Q(.196*k,.147,.419),Q(.196*k,.24,.986),.013,steel,16)
  for j in range(2):
   z=.785+.118*j
   u=.21+.018*j
   if k<0:K(0,u,z,.492,.022,.108,beech)
   screw(Q(.195*k,u-.012,z-.017),R@V((0,-1,0)),.006,alloy:=steel,ink)
   screw(Q(.195*k,u-.012,z+.017),R@V((0,-1,0)),.006,steel,ink)
  tube(Q(-.213,k*.13,.509),Q(.213,k*.13,.509),.01,steel,14)
 for j in range(5):K(0,-.151+.075*j,.545,.404,.072,.029,beech)
finish('10.5  ·  弯管木椅  /  Two chairs',.0012,3)


# Music stand with a drilled plate, folded ledge, wing nut, telescopic pole and spreader.
from shapely import Point as SPoint,box as rect,union_all,constrained_delaunay_triangles,orient_polygons
def holes(p,R,w,h,nx,ny,r,m):
 sh=rect(-w*.5+.019,-h*.5+.019,w*.5-.019,h*.5-.019).buffer(.019,quad_segs=6)
 sh=sh.difference(union_all([SPoint((i-(nx-1)/2)*(w-.083)/(nx-1),(j-(ny-1)/2)*(h-.075)/(ny-1)).buffer(r,quad_segs=5) for i in range(nx) for j in range(ny)]))
 ids={};pts=[];faces=[]
 def vertex(xy,k):
  key=(*xy,k)
  if key not in ids:ids[key]=len(pts);pts.append(p+R@V((xy[0],k*.0011,xy[1])))
  return ids[key]
 for tri in constrained_delaunay_triangles(sh).geoms:
  ring=list(orient_polygons(tri).exterior.coords)[:-1]
  faces.extend(tuple(vertex(q,k) for q in (ring if k<0 else ring[::-1])) for k in (-1,1))
 for contour in (sh.exterior,*sh.interiors):
  coords=list(contour.coords)
  for a,b in zip(coords,coords[1:]):faces.append([vertex(a,-1),vertex(b,-1),vertex(b,1),vertex(a,1)])
 part(pts,faces,m)
def stand(x,y,z,r,m):
 for i in range(3):
  a=tau*i/3-.49
  def P(u,h):return x+cos(a)*u,y+sin(a)*u,z+h
  tube(P(0,.304),P(r,.016),.0127,m,15)
  tube(P(.013,.057),P(.687*r,.112),.0069,m,11)
  post(*P(r,.001),z+.032,.018,rubber,14)
 axis_profile((x,y,z),(0,0,1),[(.043,.019),(.059,.024),(.081,.02),(.286,.02),(.294,.027),(.32,.027),(.327,.02),(.688,.02),(.693,.025),(.74,.025),(.746,.014)],m,22)
 for h in (.313,.719):
  tube((x,y,z+h),(x+.054,y,z+h),.006,steel,14)
  tube((x+.057,y,z+h-.013),(x+.057,y,z+h+.013),.008,m,14)
x=X+1.226;y=14.422
stand(x,y,H,.262,matte)
post(x,y,H+.722,H+1.278,.0133,matte,24)
R=Euler((-.278,0,.197)).to_matrix()
p=V((x-.019,y-.054,H+1.258))
holes(p,R,.534,.346,10,5,.0141,matte)
box(p+R@V((0,-.031,-.169)),(.527,.067,.005),matte,R)
box(p+R@V((0,-.064,-.162)),(.526,.006,.018),matte,R)
tube((x-.061,y,H+1.227),(x+.043,y,H+1.227),.036,matte,24)
tube((x-.09,y,H+1.227),(x+.041,y,H+1.227),.009,steel,18)
slab(x-.077,y,H+1.227,.015,.083,.014,matte)
finish('10.6  ·  谱架  /  Music stand')
# Flowers, paper keepsakes and a wire basket sit on the table.
glassdark=mat('Bottle green','33644a',.138,.23,coat=.48)
T=H+1.034
axis_profile((X-.068,Y+.123,T),(0,0,1),[(0,.049),(.103,.051),(.137,.024),(.182,.024),(.186,.027),(.21,.027),(.212,.022)],glassdark,34)
from petals import bouquet
bouquet((X-.068,Y+.123,T+.189),.143,22)
for j in range(2):
 z=T+.025+j*.074
 smooth_box((X-.121,Y-.079,z+.015),(.229,.137,.069),.0052,peach)
 smooth_box((X-.121,Y-.079,z+.042),(.234,.139,.021),.004,blush)
 slab(X-.121,Y-.152,z+.029,.022,.005,.03,steel)
 slab(X-.121,Y-.156,z+.027,.013,.002,.011,matte)
for j in range(2):
 x=X+.144+j*.091
 axis_profile((x,Y+.07,T),(0,0,1),[(0,.031),(.004,.031),(.009,.033),(.13,.033),(.15,.029),(.17,.014),(.19,.014)],glass,31)
 post(x,Y+.07,T+.055,T+.139,.0335,white,26)
 post(x,Y+.07,T+.065,T+.111,.0336,softInk if j else mint,26)
 post(x,Y+.07,T+.179,T+.194,.0154,white,27)
tube((X+.067,Y-.122,T+.028),(X+.257,Y-.113,T+.028),.021,blackmic:=matte,28,.018)
orb((X+.043,Y-.122,T+.028),.0282,steel,24,12)
for i in range(5):
 tor((X+.032+i*.004,Y-.123,T+.028),.027,.00096,wire,23,0)
finish('10.7  ·  桌边  /  Flowers and microphone')
# Black PA boxes flank each curtain, with a perforated grille material.
def grill(m):
 t=node(m,'ShaderNodeTexCoord',-1120,-413)
 n=node(m,'ShaderNodeTexWave',-917,-351);n.wave_type='BANDS';n.bands_direction='X';n.inputs['Scale'].default_value=92
 n2=node(m,'ShaderNodeTexWave',-914,-646);n2.wave_type='BANDS';n2.bands_direction='Z';n2.inputs['Scale'].default_value=92
 for i in (n,n2):link(m,t.outputs['Object'],i.inputs[0])
 q=node(m,'ShaderNodeMath',-601,-464);q.operation='MULTIPLY'
 link(m,n.outputs[0],q.inputs[0]);link(m,n2.outputs[0],q.inputs[1])
 a=node(m,'ShaderNodeValToRGB',-358,-511)
 for e,c,v in zip(a.color_ramp.elements,['28262b','090a0d'],[.323,.479]):e.color=rgba(c);e.position=v
 link(m,q.outputs[0],a.inputs[0])
 link(m,a.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
grill(grey)
for s in sides:
 x=X+s*1.943;y=15.736
 if s>0:x-=.069
 stand(x,y,H,.426,matte)
 post(x,y,H+.719,H+1.348,.019,matte,28)
 smooth_box((x,y,H+1.65),(.443,.376,.766),.03,matte)
 smooth_box((x,y-.193,H+1.65),(.413,.043,.714),.017,grey)
 for k in sides:
  slab(x+k*.217,y-.013,H+1.704,.015,.104,.232,wire)
  slab(x+k*.225,y-.013,H+1.714,.009,.029,.164,matte)
  for t in sides:
   screw((x+k*.187,y-.214,H+1.65+t*.322),(0,-1,0),.0043,steel,ink)
 slab(x,y-.216,H+1.356,.043,.008,.032,softInk)
 for j in range(4):slab(x+(j-1.5)*.006,y-.221,H+1.356,.004,.001,.014,white)
 round_path([(x,y+.177,H+1.476),(x,y+.265,H+1.453),(x+.057,y+.273,H+1.184),(x-.042,y+.201,H+.043),(x-.14,y+.14,H+.006),(x-.224,y+.329,H+.006),(x-.421*s,y+.38,H+.006),(x-.711*s,16.535,H+.019)],.0052,wire,9)
 light('Side wash',(x,14.733,3.214),'fff2e1',11,.387,(x,16.138,1.857))
finish('10.8  ·  Mini Live PA and stands')
# Header with rail-mounted spots and a camera holder above the left return.
for x in (4.091,4.987,6.11,7.255,8.124):
 post(x,14.745,3.466,3.493,.083,steel,28)
 post(x,14.745,3.459,3.467,.069,soft,28)
 light('Mini Live practical',(x,14.745,3.441),'fff2e3',16,.244)
slab(6.141,13.418,3.719,2.014,.087,.079,ink)
for s in sides:post(6.141+s*.92,13.42,3.744,4.141,.018,steel,20)
for j in range(3):
 x=X+.569*(j-1)
 post(x,13.413,3.521,3.701,.024,ink,18)
 for s in sides:
  slab(x+s*.091,13.414,3.487,.011,.026,.231,ink)
 P=V((x,13.418,3.427));look=V((X+(j-1)*1.058,15.07,1.681))
 d=(look-P).normalized()
 axis_profile(P,d,[(-.113,.076),(-.098,.083),(.034,.083),(.037,.088),(.104,.088),(.107,.079)],matte,30)
 axis_profile(P,d,[(.102,.074),(.109,.074),(.114,.056)],soft,30)
 spot('Mini Live track',P+d*.134,look,'fff2d9',28,44,.856)
for x,y,z in [(3.816,16.25,3.339),(8.386,13.47,3.495)]:
 axis_profile((x,y,z),(0,0,-1),[(0,.087),(.067,.087),(.083,.066)],acrylic,32)
 orb((x,y,z-.085),.066,matte,22,12)
finish('10.9  ·  Rails and Mini Live practicals',.001,2)


# The occupied stage, the rails, lamps and TV share this transform. No
# re-scaling of chairs, microphones, speakers, table or TV.
for o in list(scene.objects):
 if o.as_pointer() not in previous and o.parent is None:o.parent=stageRoot
stageRoot.rotation_euler[2]=pi/2
stageRoot['View']='Through glass from Harbin Road into the building. BV1EtULBFEf3 at 00:55.'
stageRoot['Local width']=4.838
import salon
salon.construct()
import portico
portico.construct()
log('Café and side entrances')

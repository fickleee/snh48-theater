"""Photographic stand by the counter. The back runs perpendicular to the print."""
from joinery import *
from prints import paper
from lobby import brushedGold,acrylic,steel,pale
from frontdesk import champagne,alloy
from terminalplan import K
coll('08b  ·  周边处  /  Display wall')
redback=mat('Burgundy • stand','801622',.422,coat=.163,noise=207)
gold=mat('Foil • brass print','c8a247',.258,.619,.093,coat=.22)
frameink=mat('Red panel print','ece7d5',.46)
prim=mat('Display • warm white','fdfbf7',.417,coat=.281)
pin=mat('Framing pins','595959',.371,.66)
# The frame rotates as one unit, leaving a clear return behind the display.
group=obj('星梦剧院  /  Foyer display',None,(K['bx'],K['by'],.405))
group.rotation_euler.z=K['turn']
group.empty_display_size=.08
started={o.as_pointer() for o in scene.objects}
X=.5*K['bw'];h=K['bz']-.405
def strip(i,X0,z,w,h,file):
 name='Foyer • strip %d'%i
 d=D.meshes.new(name)
 pts=[];r=.025
 for k,(sx,sz) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for j in range(13):
   a=pi*.5*(k+j/12)
   pts.append(((w/2-r)*sx+r*cos(a),-.017,(h/2-r)*sz+r*sin(a)))
 d.from_pydata(pts,[],[tuple(range(len(pts)))])
 d.materials.append(paper(file,.111))
 uv=d.uv_layers.new(name='UVMap')
 for j,(x,y,t) in enumerate(pts):uv.data[j].uv=(.5+.985*x/w,.5+.971*t/h)
 d.update();o=obj(name,d,(X0,0,z))
 o['Programme']='2026-11-28 • BV1mU1Lz9ES8 408.5 s, registered strip. See validation/foyer_print.py'
 o['Print source']=file
 return o
slab(0,.166,.024,2*X+.054,.508,.042,alloy)
slab(0,.168,.049,2*X+.038,.478,.009,steel)
slab(0,.002,(h+.05)/2,2*X,.034,h-.05,prim)
for k in sides:
 slab(k*X,.232,(h+.05)/2,.023,.457,h-.05,redback)
 for v in (.003,.451):
  slab(k*X,v,h/2+.023,.034,.031,h-.046,alloy)
  slab(k*X,v-.0161,h/2+.023,.004,.003,h-.057,pale)
  for z in (.106,.619,1.097,h-.067):screw((k*X,v-.017,z),(0,-1,0),.0043,steel,ink,z*2.2)
 for z in (.063,h-.012):slab(k*X,.23,z,.028,.463,.022,alloy)
slab(0,.453,(h+.05)/2,2*X,.014,h-.05,redback)
slab(0,.224,h-.006,2*X,.448,.017,redback)
finish('星梦 · 酒红侧板  /  Stand returns',.00073,3)
# Coordinates measured after rectifying the four strips at 408.5 s.
# A hand trace of the visible foil preserves its taper and the oblique strokes.
# Points refer to a 1.4 px/mm plane whose centre line is at x = 500.
def foil_profile(label,paths,m,thick=.00046):
 d=D.curves.new(label,'CURVE')
 d.dimensions='2D';d.fill_mode='BOTH';d.extrude=thick/2
 d.resolution_u=3;d.bevel_depth=.000096;d.bevel_resolution=2
 for path in paths:
  sp=d.splines.new('POLY');sp.use_cyclic_u=True
  polygon=[]
  for j,pt in enumerate(path):
   P=V(pt);A=V(path[j-1]);B=V(path[(j+1)%len(path)])
   a=P.lerp(A,min(.24,3.5/(P-A).length));b=P.lerp(B,min(.24,3.5/(P-B).length))
   for i in range(4):
    t=i/3;u=a*(1-t)**2+2*t*(1-t)*P+b*t*t
    polygon.append(((u.x-500)/1400,-u.y/1400,0,1))
  sp.points.add(len(polygon)-1)
  for vertex,pos in zip(sp.points,polygon):vertex.co=pos
 o=obj(label,d,(0,-.01549,h))
 o.rotation_euler.x=pi/2;d.materials.append(m)
 o['Reference']='BV1mU1Lz9ES8 · frame 12255. Approximate outline.'
foil_profile('星 · 金箔',[
 [(85,98),(116,103),(179,98),(221,92),(243,98),(234,137),(227,185),(204,178),(150,180),(114,187),(96,186),(94,142)],
 [(123,120),(126,132),(201,125),(204,111),(167,114)],
 [(125,150),(126,163),(199,157),(201,143),(157,145)],
 [(105,192),(130,197),(122,210),(152,207),(149,185),(173,185),(191,192),(189,205),(227,201),(244,210),(240,223),(188,223),(187,242),(218,239),(234,243),(237,256),(183,260),(181,282),(224,280),(247,283),(255,299),(220,297),(180,298),(129,303),(92,313),(78,302),(114,292),(149,287),(150,265),(106,272),(99,257),(151,247),(152,227),(112,232),(81,250),(94,222)]],gold)
foil_profile('梦 · 金箔',[
 [(309,99),(332,98),(347,105),(343,116),(354,115),(365,126),(359,135),(340,136),(339,143),(359,150),(367,164),(354,173),(337,156),(330,193),(307,201),(308,169),(278,187),(296,157),(303,142),(285,145),(282,129),(309,121)],
 [(394,87),(419,88),(433,98),(427,112),(449,108),(459,119),(454,128),(431,131),(443,152),(463,163),(449,183),(429,164),(420,142),(415,187),(401,194),(390,188),(394,153),(368,181),(372,161),(388,133),(369,135),(363,119),(397,115)],
 [(363,176),(391,191),(373,205),(416,199),(444,220),(404,257),(371,277),(336,290),(295,307),(321,285),(350,264),(330,239),(293,256),(325,218)],
 [(349,226),(370,241),(393,218),(358,220)]],gold)
text('剧院',(.196,-.017,.181),.262,.149,gold,0,'SIMLI.TTF',.0029,.00026,1.022)
text('T H E A T E R',(.128,-.017,h-.119),.186,.022,champagne,0,'times.ttf',.0014,.00013)
# The three tiny seals are below reading resolution. Keep their silhouettes.
seal=mat('Foil • fine seals','cca85c',.392,.254)
foil_profile('浅金小印 · 轮廓',[
 [(642,234),(653,235),(656,242),(670,238),(669,249),(650,253),(651,244),(641,245)],
 [(690,239),(709,230),(718,242),(703,253),(694,253),(699,244)],
 [(534,327),(548,323),(558,331),(555,351),(548,345),(536,347)],
 [(572,323),(606,329),(600,336),(591,334),(592,349),(578,352),(580,333),(570,333)],
 [(764,326),(776,320),(790,327),(783,338),(776,333),(771,343),(762,337)],
 [(803,329),(821,332),(819,341),(824,348),(809,345),(812,336),(804,337)]],seal,.00024)
for i in range(4):
 strip(i,.033*(-1 if not i%2 else 1),h-.414-i*.249,.524,.171,f'foyer/strip{i}.png')
# Non-functional facsimile under the last photo.
rngc=random.Random(151)
for i in range(19):
 for j in range(19):
  if rngc.random()>.49:slab(-.269+i*.0048,-.0162,.307+j*.0048,.0047,.0017,.0047,pin)
slab(-.071,-.0162,.345,.073,.0017,.081,mat('Stand • aqua mark','96d6de',.38))
text('SN\nH\n48',(-.071,-.0174,.345),.058,.067,prim,0,'calibril.ttf',.00026,.00016)
finish('Photo programme • fine print')
for s in sides:
 for title,z,w,l in [('SNH48',.901,.307,.101),('THEATER',.764,.313,.068)]:
  text(title,(s*(X+.0125),.226,z),w,l,frameink,s*pi/2,'times.ttf',.00066,.000067,.896)
 slab(s*(X+.0125),.226,.83,.001,.337,.0031,frameink)
 lettering='SNH48  GNZ48  BEJ48  CKG48  CGT48'
 for i,glyph in enumerate(lettering):
  if glyph==' ':continue
  a=-1.656+3.312*i/(len(lettering)-1)
  # Orient the small cap letters tangentially to an ellipse in the side.
  b=atan2(.293*sin(a),.193*cos(a))
  M=Matrix(((0,s*cos(b),-sin(b)),(0,s*sin(b),cos(b)),(s,0,0))).transposed()
  d=D.curves.new('Foil '+glyph,'FONT');d.font=fonts['times.ttf']
  d.body=glyph;d.align_x='CENTER';d.align_y='CENTER';d.size=.0291;d.extrude=.00007
  o=obj('Foil '+glyph,d,(s*(X+.0121),.236+s*.193*sin(a),.907+.293*cos(a)))
  o.rotation_euler=M.to_euler()
  o.scale.x=.877;d.materials.append(frameink)
finish('Foyer sign • side foil')
for o in list(scene.objects):
 if o.as_pointer() not in started and o.parent is None:o.parent=group
coll('08  ·  入口大厅  /  Lobby')


"""Street furniture, lightboxes, neighbouring lanes and distant skyline."""
from street import *
log('Hongkou street details')
coll('04  ·  海报灯箱与路名牌  /  Lettering')
blue=mat('Street sign blue','075393',.28,.15,.22)
green=mat('Door plate green','065e5a',.4,.15,.16)
litwhite=lit('Paper white','fff8e9',1.48)
warm=lit('Honey','ffb029',2.8)
hot=lit('Pink etching','ff8da8',1.8)
posterInk=[lit('Indigo paper','162471',.98),lit('Vermilion paper','cc2c31',.78),lit('Arctic paper','1f98d5',.91),lit('Violet paper','512276',.98)]
fontcn='msyhbd.ttc'
def signxy(p,w,h,msg,m,angle=0,bg=blue):
 x,y,z=p;r=(0,0,angle)
 box(p,(w,.052,h),cream,r)
 box((x+.03*sin(angle),y-.03*cos(angle),z),(w-.028,.021,h-.028),bg,r)
 text(msg,(x+.05*sin(angle),y-.05*cos(angle),z),w*.82,h*.64,m,angle,fontcn,.006,.0006,1.16)
from prints import print_panel,pixels
paintRed=mat('Crimson sign boards','981e2d',.43,.14,.15)
wineBanner=mat('Russet programme','580e20',.41,.091,.15)
posterGold=mat('Gilt light box','b38c59',.29,.711)
def poster(x,y,z,w,h,i,rot=0):
 a=sin(rot);b=cos(rot)
 def pos(u,d,v):return (x+u*w*b+d*a,y+u*w*a-d*b,z+v*h)
 def B(u,d,v,W,H,l,m):box(pos(u,d,v),(w*W,l,h*H),m,(0,0,rot))
 def tx(s,u,v,W,H,m=litwhite,fo=fontcn):text(s,pos(u,.117,v),w*W,h*H,m,rot,fo,.003,.00045)
 B(0,0,0,1.068,1.046,.13,zinc)
 B(0,.069,0,1.044,1.027,.021,posterGold)
 B(0,.084,0,.999,.999,.016,ink if i==0 else wineBanner)
 if i in (4,5):
  from billboards import lightbox
  lightbox(pos(0,.103,0),w,h,rot,i-4)
  B(0,.11,-.485,1,.025,.011,posterGold)
 elif i==0:
  # Four printed figures in the July 11 street reference. The lower edge
  # was hidden in every usable frame, hence the narrow black footer.
  uv=pixels(852,480,(587,449),(690,446),(688,346),(584,339))
  print_panel('Front box · THEATER MVP 2025',pos(0,.103,.093),w,h*.814,'BV11DNA6YEe3-57.4.jpg',rot,1.146,uv)
  tx('SNH48',0,-.404,.233,.044,fo='arialbd.ttf')
  tx('星 梦 剧 院',0,-.461,.278,.017)
 elif i==1:
  uv=pixels(852,480,(681,418),(806,421),(798,281),(672,283))
  print_panel('Front box · December programme',pos(0,.103,.061),w,.878*h,'BV156kYzVEhj-6.8.jpg',rot,1.236,uv)
  tx('SNH48   GROUP',0,-.411,.523,.032,fo='arialbd.ttf')
  B(0,.106,-.454,.812,.006,.003,posterGold)
  for j in [-1,0,1]:tx(('SII','NII','HII')[j+1],.254*j,-.469,.101,.018,fo='arialbd.ttf')
 elif i==2:
  for j in [0,1]:
   print_panel('Harbin programme',pos(0,.102,.232-.466*j),w*.962,h*.449,['vote26_29.jpg','vote26_26.jpg'][j],rot,1.54)
  tx('SNH48   THEATER',0,.476,.826,.04,fo='arialbd.ttf')
 light('Poster glow',pos(0,.16,0),['b3c3ff','ffa6a1','bee3ff','ffd4aa','ff5643','ff5b5c'][i],14*w,(w*.81,h*.81),pos(0,3,-.407))
def playbill(x,y,angle=0):
 def point(u,z,d):return (x+cos(angle)*u+sin(angle)*d,y+sin(angle)*u-cos(angle)*d,z)
 for z,h in [(2.49,2.095),(.889,.409)]:
  box(point(0,z,.068),(1.02,.064,h+.083),zinc,(0,0,angle))
  box(point(0,z,.11),(.947,.041,h),paintRed,(0,0,angle))
 # 11 July at 40.3 s, and the independent side-wall walk at 5.30 s.
 # The complete wordmark runs up the blade. The timetable is horizontal.
 side=(1 if x>0 and not angle else -1)
 def upright(body,u,z,width,height,font,space=1):
  q=V(point(u*side,z,.1323))
  o=text(body,q,width,height,litwhite,angle,font,.00162,.000069,space)
  # Keep the engraved centre fixed as the line runs from bottom to top.
  rot=Matrix.Rotation(angle,3,'Z')@Matrix.Rotation(pi/2,3,'X')
  dp=rot.transposed()@(o.location-q)
  R=rot@Matrix.Rotation(pi/2,3,'Z')
  o.rotation_euler=R.to_euler();o.location=q+R@dp
 def line(u,z,w,h,material=litwhite):
  box(point(u*side,z,.1317),(w,.00115,h),material,(0,0,angle))
 upright('SNH48',.297,2.479,.698,.174,'arialbd.ttf',.947)
 upright('星梦剧院',.296,3.147,.577,.122,'msyhbd.ttc',1.064)
 upright('SNH48 THEATER',.208,3.138,.541,.029,'arial.ttf',1.086)
 # The fine descriptive strokes below the logo cannot be resolved as words.
 for j in range(3):
  h=(.295,.35,.211)[j]
  line(.269+.042*j,2.071-h*.5,.013,h)
 for j,txt in enumerate(['19:30','13:30','18:30']):
  z=(2.537,2.219,2.065)[j]
  u=-.245*side
  text(txt,point(u,z,.1325),.213,.0683,litwhite,angle,'arialbd.ttf',.0019,.00011,1.04)
  text(('晚场','午场','晚场')[j],point(-.064*side,z,.1325),.106,.042,litwhite,angle,'msyhbd.ttc',.0017,.0001,1.051)
 # Keep the two programme groups legible at street scale.
 for y0,up,title in [(2.641,2.412,'周三 至 周五'),(2.321,1.959,'周六 · 周日')]:
  text(title,point(-.212*side,y0,.1325),.277,.036,litwhite,angle,'msyh.ttc',.00162,.000069,1.047)
  line(-.183,up,.34,.00485)
 for j in range(2):line(-.183,1.894-j*.049,.332-.013*j,.0122)
 text('星 梦 剧 院',point(0,.889,.136),.491,.093,litwhite,angle,'msyhbd.ttc',.002,.00019)
for k,s in enumerate(sides):
 poster(s*7.136,-.183,1.914,1.575,2.248,k)
 playbill(s*4.071,-.204)
for y,w,i in [(2.925,1.573,2),(25.369,3.391,4),(28.848,2.601,5)]:
 poster(9.553,y,1.854,w,2.619,i,pi/2)
# The bay beside TOP 1 is dark in **both** Harbin Rd night walks:
# BV156kYzVEhj 4.05 s and BV1xBkCzsEx1 7.30 s. A square online
# sales listing is not evidence of a poster. Only the return, rim and
# reflected street are visible; no lettering or backlight is inferred.
def quiet_bay():
 shade=mat('Harbin · blank return','251f20',.323,.19,coat=.121)
 smoked=mat('Harbin · night reflection','161417',.195,.349,coat=.275)
 x,y,z=9.504,19.985,1.951
 slab(x,y,z,.068,3.956,3.235,shade)
 slab(x+.043,y,z,.016,3.739,3.068,smoked)
 for side in (-1,1):
  slab(x+.067,y+side*1.901,z,.102,.062,3.185,frame)
  slab(x+.047,y+side*1.845,z,.031,.021,3.115,zinc)
  slab(x+.046,y,z+side*1.564,.087,3.756,.047,frame)
 slab(x+.079,y,.386,.111,3.832,.023,zinc)
quiet_bay()
for y in [7.762,17.358,22.644]:
 playbill(9.506,y,pi/2)
for y in [5.045,30.527]:
 slab(9.546,y,1.783,.202,1.135,3.129,reflect)
 for i in range(3):slab(9.665,y+(i-1)*.7,1.783,.052,.054,3.129,zinc)
for s in [1,2,3]:slab(9.533,1.121,s*.931+.172,.06,1.969,.063,ink)
slab(9.508,1.117,1.917,.063,2.059,3.432,reflect)
for i in range(6):slab(9.566,.148+i*.389,1.929,.084,.066,3.423,frame)
for y in (2.925,25.369,28.848):
 for s in [-1,0,1]:
  post(9.838,y+s*.58,3.622,3.706,.073,ink,18)
  post(9.838,y+s*.58,3.616,3.623,.057,pearl,24)
  spot('Lightbox downlight',(9.838,y+s*.58,3.606),(9.661,y+s*.58,2.936),'dae8ff',7.826 if y<10 else 5.1,76,.844)
# The July views of the bay do not establish an address plate at x = 5.214.
def roadsign(p,a,cn,en,points):
 def R(u,v,d=.043):return V(p)+V((cos(a)*u+d*sin(a),sin(a)*u-d*cos(a),v))
 box(p,(1.341,.066,.428),white,(0,0,a));box(R(0,.057,.035),(1.319,.012,.296),blue,(0,0,a))
 text(cn,R(0,.077),.737,.171,white,a,'msyhbd.ttc',.006,.0005,1.256)
 text(en,R(0,-.141),.741,.069,ink,a,'arial.ttf',.005,.00025,1.15)
 for j,s in enumerate(sides):
  text(points[j][0],R(.543*s,.134),.083,.084,white,a,'msyhbd.ttc',.002,.0001)
  text(points[j][1],R(.539*s,-.02),.137,.062,white,a,'arial.ttf',.002,.0001)
  text(points[j][2],R(.541*s,-.144),.088,.065,ink,a,'arial.ttf',.002,.0001)
roadsign((10.56,-.312,2.927),pi/2,'哈尔滨路','Haerbin Rd.',[('南','·','S'),('北','·','N')])
finish('Art for street lightboxes')
# Independent commemorative print. The artwork is the original square
# sales card for the last performance before repairs, not a claim about
# the content of the window in the two photographic surveys.
def farewell_print():
 coll('04b  ·  12.2 纪念票图  /  Encore')
 x,y,z,w=9.653,19.738,2.042,1.584
 backing=mat('Programme · mineral black','212121',.387,.336)
 trim=mat('Programme · champagne aluminium','a49274',.313,.735)
 insert=mat('Programme · inner gasket','100e0c',.772)
 slab(x-.067,y,z,.057,w+.124,w+.124,backing)
 slab(x-.026,y,z,.024,w+.102,w+.102,trim)
 slab(x-.008,y,z,.012,w+.075,w+.075,insert)
 for i in (-1,1):
  edge=(w+.094)/2
  slab(x-.006,y+i*edge,z,.033,.013,w+.111,trim)
  slab(x-.006,y,z+i*edge,.033,w+.080,.013,trim)
  # Spacers, top and bottom, sit within the silhouette of the frame.
  for j in (-1,1):
   slab(x-.098,y+i*.631,z+j*.672,.029,.042,.042,zinc)
 finish('12.2 · brass slip and reveal',.0016,3)
 poster=print_panel('12.2 · Team HII · Another Season',(x,y,z),w,w,
    'harbin_HII_20261202_8594.jpeg',pi/2,.692)
 poster['Artwork']='https://m.48.cn/tickets/item/8594'
 poster['Date']='2026-12-02 19:30'
 poster['Placement']='Commemorative insert for the film. Not documented on site. Disable collection 04b to show the surveyed dark bay.'
 light('12.2 · warm return',(x+.06,y,z),'ff9c56',8.9,(1.32,1.32),(x+2,y+.03,.599))
farewell_print()
# Warm/cool variations in rainwater and pavement
def wetness(m):
 p=m.node_tree.nodes.get('Principled BSDF')
 tc=node(m,'ShaderNodeTexCoord',-1500,-860);tc.object=anchor
 mp=node(m,'ShaderNodeMapping',-1310,-830);mp.inputs['Scale'].default_value=(1.33,2.87,1)
 link(m,tc.outputs['Object'],mp.inputs[0])
 noise=node(m,'ShaderNodeTexNoise',-1090,-811);noise.inputs['Scale'].default_value=.58;noise.inputs['Detail'].default_value=7;noise.inputs['Roughness'].default_value=.68
 link(m,mp.outputs[0],noise.inputs[0])
 ramp=node(m,'ShaderNodeValToRGB',-800,-610)
 for e,u,v in zip(ramp.color_ramp.elements,[.36,.56],[.79,.025]):e.color=(v,v,v,1);e.position=u
 link(m,noise.outputs[0],ramp.inputs[0]);link(m,ramp.outputs[0],p.inputs['Coat Weight'])
 p.inputs['Coat Roughness'].default_value=.127
 micro=node(m,'ShaderNodeTexNoise',-850,-936);micro.inputs['Scale'].default_value=80
 link(m,mp.outputs[0],micro.inputs[0]);b=node(m,'ShaderNodeBump',-491,-812)
 b.inputs['Strength'].default_value=.17;b.inputs['Distance'].default_value=.004
 link(m,micro.outputs[0],b.inputs['Height']);link(m,b.outputs[0],p.inputs['Coat Normal'])
wetness(road)
coll('05  ·  哈尔滨路  /  Cables and street furniture')
cable=mat('Overhead insulation','211e23',.49,.18)
yellow=mat('Old road paint','d19934',.52,noise=44)
roadpaint=mat('Road paint','bab8ae',.59,noise=35)
for x,y in ((8.9,-2.32),(-5,-2.6),(11.66,5.6),(3,-8.1),(16.247,20.6),(14.21,-5)):
 post(x,y,-.04,-.021,.337,ink,40)
 tor((x,y,-.016),.314,.009,zinc)
 tor((x,y,-.016),.183,.009,zinc)
 for k in range(14):
  a=tau*k/14;slab(x+.23*cos(a),y+.23*sin(a),-.012,.091,.029,.007,zinc,(0,0,a))
for x in range(-38,10,4):
 slab(x,-2.068,-.026,3.88,.078,.005,yellow)
 slab(x,-6.977,-.025,1.85,.076,.006,roadpaint)

for y in range(2,39,4):slab(11.35,y,-.026,.071,3.92,.005,yellow)
for i in range(29):
 t=(i+.5)*pi/58
 slab(9.407+1.943*sin(t),-.116-1.943*cos(t),-.024,.102,.071,.006,yellow,(0,0,t))
slab(8.701,-2.068,-.026,1.454,.078,.005,yellow)
# Black fan-pattern roadside rails and the two threshold lines.
for x0 in [11.393,11.687]:slab(x0,.322,-.021,.121,.252,.009,roadpaint)
for y0 in [-.35,-.07]:slab(14.614,y0,-.017,6.96,.131,.014,roadpaint)
# Rectangular caps, flat fan strips and curb shoes. The gap at the pier
# serves BOTH recesses. It should not read as a second front entrance.
for first,n,bay in [(.61,5,2.156),(13.293,8,2.136)]:
 X=10.906
 for j in range(n+1):
  y=first+j*bay
  slab(X,y,.673,.062,.063,1.085,ink)
  for a,h,z in [(.127,.016,.142),(.092,.057,.172),(.084,.033,1.22),(.071,.012,1.241),(.056,.011,1.252)]:
   slab(X,y,z,a,a,h,ink)
  for sign in sides:
   post(X+.043*sign,y,.15,.16,.0074,silver,8)
  if j==n:continue
  for z in [.264,1.194]:slab(X,y+bay/2,z,.048,bay-.06,.038,ink)
  for s in sides:
   for k in range(5):
    a=.054+.197*k
    pts=[(X,y+bay/2+s*(a+.167*(1-cos(pi*t/32))+.055*t/16),.28+.897*t/16) for t in range(17)]
    for u,v in zip(pts,pts[1:]):beam(u,v,.022,.014,ink)
for j in [0,1]:
 x=-4.741+(j*9.482)
 for i in range(12):
  A=(x-.123+.024*i,-.784,.23);B=(x-.099+.023*i,-.784,1.19)
  beam(A,B,.023,.032,silver)
 for z in (.252,1.163):slab(x+.024,-.784,z,.364,.053,.045,zinc)
 for s in sides:
  post(x+.024+s*.158,-.784,.153,1.247,.028,ink,16)
  orb((x+.02+s*.157,-.784,.163),.061,rubber,16,8)
finish('Manholes · folded barriers · bollards',.002)
def wire(a,b,sag,r,l=18):
 pts=[V(a).lerp(V(b),t/l)-V((0,0,sag*sin(pi*t/l))) for t in range(l+1)]
 pipe(pts,r,cable,6)
def pole(x,y,orient=1,lamp=True):
 post(x,y,0,12.42,.174,concrete,14,.096)
 for h in (.326,1.17,2.9,3.45,4.46,5.15,6.04,7.582,9.3,11.138,12.21):
  post(x,y,h,h+.073,.19-h*.006,zinc,12)
 for z in (6.03,10.41,11.88):
  slab(x,y,z,2.48 if orient else .089,.089 if orient else 2.48,.071,zinc)
  for k in [-1,0,1]:
   a,b=x+k*orient,y+k*(1-orient)
   post(a,b,z+.02,z+.32,.028,ink)
   for j in range(3):post(a,b,z+.088+.052*j,z+.128+.052*j,.067,cream,9)
 slab(x+.22,y-.098,3.53,.34,.42,.689,concrete)
 slab(x+.22,y-.32,3.53,.328,.044,.67,zinc)
 for i in range(6):slab(x+.22,y-.35,3.32+i*.03,.226,.04,.009,ink)
 if lamp:
  X=x+2.62*orient;Y=y-2.62*(1-orient)
  pipe([(x,y,6.47),(x,y,7.23),((x+X)/2,(y+Y)/2,7.89),(X,Y,8.16)],.049,zinc)
  orb((X,Y,8.12),(.33,.255,.092),zinc)
  orb((X,Y,8.043),(.244,.152,.057),street_lamp)
  light('Sodium lamp',(X,Y,7.96),'ffbe76',308,.52,(X,Y,0))
for x in (-32.8,27.43):pole(x,-1.29,0)
for y in (4.923,30.86,46.3):pole(10.78,y,1,y!=30.86)
pole(10.78,12.352,1,False)
finish('Utility grid · poles, ceramic insulators, telephone lines')
import junction
junction.install()
import streetcorner
streetcorner.add()
# A shallow mechanical service deck behind the high parapet.
# Unconfirmed flags and floating wire rail of the early draft are omitted.
coll('06  ·  屋顶  /  Roof')
import roof
roof.construct()
# The adjoining lanes are scenic context. Their shopfronts are deliberately anonymous.
coll('07  ·  里弄  /  Neighbourhood')
oldwall=pbr('Old lime render','concrete_wall_003',8,(.83,.84,.81),.7,.42)
brick=pbr('Shanghai stock brick','brick_wall_001',2.74,(.87,.9,.93),.67,.38)
shutter=pbr('Rolling shutter','painted_metal_shutter',2.82,(.56,.57,.6),.53,.46,.22)
cloth=[mat('Awning '+str(k),s,.5,noise=48) for k,s in enumerate(('862626','8d806d','116769','294a69','715045'))]
def row(origin,yaw,N,offset=0):
 R=Euler((0,0,yaw)).to_matrix()
 def P(x,y,z):return R@V((x,y,z))+V(origin)
 def B(x,y,z,w,d,h,m,pitch=0):box(P(x,y,z),(w,d,h),m,(pitch,0,yaw))
 def line(a,b,r,m):tube(P(*a),P(*b),r,m,7)
 x=offset
 for j in range(N):
  w=rng.uniform(3.55,5.78)
  if offset<0:w=-x/(N-j)
  d=rng.uniform(.0,.68);a=x+w/2
  stories=rng.choice([2,3,3,3,4]);h=stories*3.09+.57
  m=rng.choice([brick,oldwall,stone,oldwall]);tint=rng.choice(cloth)
  B(a,4+d,h*.5,w-.008,8,h,m);B(a,d-.24,h-.52,w,.64,.16,zinc)
  B(a,d-.114,h-.29,w,.36,.144,stone)
  B(a,d-.25,2.76,w-.16,.61,.579,tint)
  B(a,d-.291,2.48,w-.19,.8,.041,frame)
  if j%4:
   B(a,d-.112,1.24,w-.54,.17,2.39,rng.choice([opals[4],opals[5],opals[1],reflect]))
   for k in range(9):
    B(a+(k-4)*.327,d-.213,.447,.288,.068,.84*rng.uniform(.84,1.3),rng.choice([zinc,frame,cream]))
   for k in range(6):B(a+(k-2.5)*(w-.52)/5,d-.237,1.22,.054,.124,2.47,frame)
   for z in (.3,1.96,2.37):B(a,d-.241,z,w-.44,.1,.067,frame)
   for k in range(3):B(a,d-.561,2.673+.102*k,w*(.396,.59,.48)[k],.012,.014,brass)
   if j%3==0:
    B(a,d-.65,2.27,w-.4,1.21,.056,tint,.23)
    B(a,d-1.24,2.028,w-.4,.058,.22,tint)
    light('Shop lantern',P(a,d-.55,2.14),'ffdb99',57,1.91,P(a,d-1,0))
  else:B(a,d-.1,1.24,w-.48,.183,2.4,shutter)
  for l in range(1,stories):
   z=l*3.09+1.62
   for k in (-1,1):
    xw=a+k*w*.234
    B(xw,d-.041,z,1.37,.14,1.75,frame);B(xw,d-.122,z,1.248,.041,1.586,rng.choice(opals))
    for s in sides:B(xw+s*.22,d-.16,z,.032,.04,1.6,cream)
    B(xw,d-.16,z+.38,1.29,.05,.042,cream)
    B(xw,d-.22,z-.905,1.62,.42,.135,concrete)
    if rng.random()<.51:
     B(xw,d-.36,z-1.32,.94,.44,.515,stone)
     line((xw-.144,d-.581,z-1.324),(xw-.144,d-.61,z-1.324),.198,zinc)
     for u in range(8):B(xw-.14,d-.633,z-1.5+u*.05,.407,.042,.018,ink)
   if j%3==1:
    B(a,d-.491,z-1.113,w-.189,.926,.166,concrete)
    B(a,d-.92,z-.156,w-.16,.069,.065,zinc)
    for i in range(18):B(a+w*(i-8.5)/18,d-.91,z-.607,.036,.036,.89,zinc)
  line((x+.183,d-.248,.09),(x+.183,d-.248,h),.069,zinc)
  if j%3==0 and j>0:
   B(x+.42,d-.629,3.843,.229,1.254,1.746,tint)
   B(x+.42,d-.657,3.843,.24,1.065,1.537,opals[4])
   for s in sides:
    for k,ch in enumerate('营业中'):
     text(ch,P(x+.557*s,d-.657,4.256-.431*k),.361,.355,tint,yaw+pi/2*s,'msyhbd.ttc',.019,.003)
  x+=w
 finish('Lane facades',.007,1)
# The lots on the left side of the façade were behind corrugated hoarding by July.
# The perforated grey hoarding, fixed black rail and temporary ochre
# trestles read as three distinct planes at 57–76 s of the street survey.
alloy=mat('Hoarding · ribbed zinc','7d8893',.474,.28,noise=57)
tube_black=mat('Painted tubular rail','202327',.291,.455,coat=.192)
for j in range(25):
 x=-10.178-j*1.648
 slab(x,.692,1.545,1.645,.092,3.091,alloy)
 for k in range(14):
  z=.186+k*.212
  yz=[(.647,z-.091),(.583,z-.048),(.583,z+.037),(.647,z+.084)]
  p=[(x+b,y,h) for b in (-.82,.82) for y,h in yz]
  part(p,[(i,i+4,i+5,i+1) for i in range(3)],alloy)
 slab(x+.814,.565,1.54,.079,.129,3.13,zinc)
 slab(x,.591,3.079,1.654,.073,.079,zinc)
 if j%4==1:
  slab(x+.42,.543,2.308,.257,.016,.311,white)
  for m,h in [(ink,.115),(yellow,.098)]:
   y=.534 if m==ink else .533
   part([(x+.42-h,y,2.238),(x+.42+h,y,2.238),(x+.42,y,2.238+1.71*h)],[(0,1,2)],m)
  slab(x+.42,.529,2.346,.014,.007,.055,ink)
  slab(x+.42,.529,2.298,.014,.007,.014,ink)
for j in range(19):
 x=-10.53-j*2.098
 post(x+1.041,-.075,.109,1.248,.038,tube_black,14)
 orb((x+1.041,-.075,1.238),.045,tube_black,12,7)
 for z in [.258,1.173]:tube((x-1.059,-.075,z),(x+1.054,-.075,z),.023,tube_black,12)
 for k in range(12):
  u=x+(k-5.5)*.168
  post(u,-.074,.257,1.166,.0089,tube_black,9)
  if k%2==0:tube((u,-.074,.264),(u+.168,-.074,.533),.009,tube_black,8)
finish('Site rail and folded zinc sheets')
for j in range(14):
 x=-11.549-j*2.437;y=-.897-.052*sin(3.24*j)
 if j in (5,9):continue
 for z in [.178,1.119]:
  for k in range(6):
   t=x-1.155+k*.385
   tube((t,y,z),(t+.385,y,z),.025,yellow if k%2 else tube_black,12)
 for i in range(7):
  t=x-1.13+i*.313
  for q in range(4):
   A=(t+q*.092,y,.188+q*.23);B=(t+(q+1)*.092,y,.188+(q+1)*.23)
   tube(A,B,.022,yellow if q%2==0 else tube_black,10)
 for s in sides:
  t=x+1.124*s
  for k in sides:
   tube((t,y+k*.284,.131),(t,y,1.138),.026,yellow,12)
   tube((t,y+k*.284,.109),(t,y+k*.284,.148),.029,tube_black,12)
  tube((t,y-.315,.189),(t,y+.315,.189),.028,yellow,12)
  tube((t-.034,y,1.084),(t+.034,y,1.084),.039,yellow,14)
  tube((t-.04,y,1.084),(t+.04,y,1.084),.011,silver,10)
finish('Mobile trestles at adjoining lot')
# Keep the adjoining street's random seed stable when changing the worksite.
for _ in range(12*9*3):rng.random()
finish('Construction hoardings and lane barriers',.006)
from streetplan import EAST,SOUTH,S_Y
row((EAST+.051,12.611,0),-pi/2,9,-40.12)
row((SOUTH+.141,S_Y-10.977,0),-pi/2,8)
import contextlot
contextlot.lot()
row((9.35,50.386,0),pi/2,6)
row((1,-63.5,0),pi/2,9)
log('District complete')

"""Replacement stonework, folded apron, 6 moving doors, two side lights and 197 sighted lamps.
Lamp centres are recovered from multiple frames of BV11DNA6YEe3.
The small-letter strokes regularise adjacent highlights in 480p material.
"""
from joinery import *
from glazing import entry as glass
from street import stone,cream,rock,zinc,frame,reflect,fascia,bronze,signbulb
import json
from shapely import LineString,Polygon,MultiPolygon,union_all,constrained_delaunay_triangles,orient_polygons
from shapely.geometry import Point
lamps=json.loads(Path(__file__).with_name('marquee.json').read_text())
bronzed=mat('Pressed brass • outer face','aa7632',.358,.723,noise=127,coat=.113)
web=mat('Painted sign cabinet','4f301e',.397,.406,noise=52)
trifle=mat('Aged bronze • reflective edge','ad7f42',.198,.846,noise=73,coat=.329)
refl=mat('Bulb reflector','cda357',.168,.91,noise=183,coat=.336)
lip=mat('Brushed door edges','95816b',.293,.733,noise=173,coat=.161)
rub=mat('Gasket • black rubber','292320',.761,noise=118)
etch=alpha('Door film • acid-etched band','f3f8fa',.076,.556,.31)
etched_type=mat('Frosted emblem','a5b9c2',.477,.08,.11)
pull=mat('Satin champagne pull','b98750',.265,.678,noise=326,coat=.15)
darksill=mat('Door stile • dark bronze','37322e',.201,.615,noise=179)
door_seal=mat('Smoked silicone','424440',.356,noise=237)
sole=mat('Door closer • satin bronze','826b53',.241,.713,noise=85)
peen=mat('Brass pan head','c39a58',.282,.743,noise=153)
undercut=mat('Letter tray • shadow','241816',.712)
rc=random.Random(9191)
def filament():
 m=mat('Amber incandescent glass','ffd974',.223,.08,6.46,coat=.281)
 n=node(m,'ShaderNodeLayerWeight',-704,201);n.inputs['Blend'].default_value=.58
 q=node(m,'ShaderNodeValToRGB',-477,288)
 for f,e,c in [(0,9,(1,.537,.097)),(.64,3.88,(1,.297,.023)),(.974,1.63,(1,.184,.012))]:
  r=q.color_ramp
  t=r.elements[0 if f==0 else 1] if f!=.64 else r.elements.new(f)
  if f>.9:t=r.elements[-1]
  t.position=f;t.color=(*(i*e for i in c),1)
 q.color_ramp.interpolation='EASE'
 p=m.node_tree.nodes['Principled BSDF'].inputs
 p['Emission Strength'].default_value=1.051
 link(m,n.outputs['Facing'],q.inputs[0]);link(m,q.outputs[0],p['Emission Color'])
 return m
lightball=filament()
cover=alpha('Bulb • amber-glass glint','ffd86f',.021,.174,.094)
def glamp():
 d=(0,-1,0);p=(0,0,0)
 axis_profile(p,d,((-.111,.036),(-.092,.046),(-.055,.046),(-.052,.052),(-.044,.054),(-.04,.053),(-.036,.049)),web,32)
 axis_profile(p,d,((-.048,.053),(-.041,.055),(-.038,.057),(-.035,.054),(-.037,.047),(-.042,.045)),trifle,40,False)
 axis_profile(p,d,((-.049,.031),(-.046,.041),(-.039,.047),(-.034,.048),(-.034,.046),(-.043,.031)),refl,40,False)
 for i in range(4):tor((0,.055-.0045*i,0),.031,.0024,bronze,28,1)
 axis_profile(p,d,((-.051,.019),(-.041,.021),(-.036,.019),(-.029,.018)),rub,28)
 o=[(-.035,.017),(-.026,.021),(-.019,.026),(-.012,.0295),(-.004,.031),(.004,.0308),(.013,.0284),(.022,.0228),(.026,.0177),(.03,.011),(.032,.002)]
 axis_profile(p,d,o,lightball,32)
 axis_profile(p,d,[(u*1.081,r*1.079) for u,r in o],cover,36)
 for s in sides:screw((s*.051,.033,0),d,.0033,peen,rub,.559)
 return finish('Lamp globe · prototype')
def catmull(p,cyclic=False,n=8):
 # Small, physically rounded corners on the sinuous S and the double loop of the 8.
 p=list(map(V,p))
 pts=[p[-1],*p,p[0],p[1]] if cyclic else [p[0],*p,p[-1]]
 out=[]
 for a,b,c,d in zip(pts,pts[1:],pts[2:],pts[3:]):
  for i in range(n):
   t=i/n
   out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*(t*t)+(-a+3*b-3*c+d)*(t**3))))
 return out+[tuple(p[0] if cyclic else p[-1])]
def solid(shape,front,back,m,side=None):
 # Triangulate the two real faces with holes, and join them through the full depth.
 if shape.is_empty:return
 side=side or m
 sh=orient_polygons(shape)
 points=[];indices=[];facets={}
 def index(t,y):
  key=(t[0],y,t[1])
  if key not in facets:facets[key]=len(points);points.append(key)
  return facets[key]
 for q in constrained_delaunay_triangles(sh).geoms:
  p=orient_polygons(q).exterior.coords[:-1]
  indices.append(tuple(index(t,front) for t in p))
  indices.append(tuple(index(t,back) for t in reversed(p)))
 part(points,indices,m)
 for poly in sh.geoms if hasattr(sh,'geoms') else [sh]:
  for loop in [poly.exterior,*poly.interiors]:
   v=loop.coords[:-1];count=len(v)
   pts=[(x,y,z) for y in [front,back] for x,z in v]
   part(pts,[(k+count,(k+1)%count+count,(k+1)%count,k) for k in range(count)],side)
def mainletters():
 def el(x,z,a,b):
  return [(x+a*cos(tau*i/56),z+b*sin(tau*i/56)) for i in range(57)]
 return [
 ('S',[catmull([(-1.404,4.714),(-1.512,4.792),(-1.644,4.809),(-1.768,4.766),(-1.835,4.677),(-1.832,4.557),(-1.746,4.477),(-1.592,4.432),(-1.444,4.388),(-1.371,4.301),(-1.379,4.176),(-1.479,4.073),(-1.61,4.032),(-1.762,4.077),(-1.841,4.151)])],.0743),
 ('N',[[(-1.081,4.06),(-1.081,4.781),(-1.039,4.781),(-.591,4.065),(-.546,4.065),(-.546,4.781)]],.072),
 ('H',[[(-.261,4.064),(-.261,4.781)],[(.278,4.064),(.278,4.781)],[(-.261,4.411),(.278,4.411)]],.072),
 ('4',[[(.952,4.062),(.952,4.785),(.868,4.785),(.544,4.266),(.544,4.231),(1.069,4.231)]],.071),
 ('8',[el(1.537,4.624,.185,.182),el(1.542,4.237,.212,.203)],.071)]
def rubrics(key):
 # Secondary legends. The scale follows the actual roll of the sign, not the road.
 ge=[]
 def line(g,x,w,z,h=.24):
  def transform(path):return [(x+w*a,z+h*b) for a,b in path]
  paths={
   'H':[[(0,0),(0,1)],[(1,0),(1,1)],[(0,.5),(1,.5)]],
   'E':[[(1,1),(0,1),(0,0),(1,0)],[(0,.495),(.829,.495)]],
   'T':[[(0,1),(1,1)],[(.5,1),(.5,0)]],
   'A':[[(0,0),(.46,1),(.54,1),(1,0)],[(.19,.319),(.81,.319)]],
   'F':[[(1,1),(0,1),(0,0)],[(0,.53),(.85,.53)]],
   'P':[[(0,0),(0,1),(.612,1)],catmull([(.612,1),(.881,.938),(1,.764),(.884,.603),(.617,.522),(.042,.522)])],
   'R':[[(0,0),(0,1),(.488,1)],catmull([(.488,1),(.816,.987),(.983,.819),(.874,.618),(.677,.536),(0,.536)]),[(.466,.519),(1,0)]],
   'O':[catmull([(.5,1),(.879,.901),(1,.5),(.862,.116),(.5,0),(.135,.116),(0,.5),(.128,.907)],True)],
   'C':[catmull([(1,.858),(.712,1),(.283,.962),(.025,.711),(0,.437),(.126,.135),(.451,0),(.817,.049),(1,.177)])],
   'S':[catmull([(.925,.91),(.621,1),(.193,.957),(.034,.729),(.297,.565),(.813,.441),(.99,.223),(.744,.032),(.241,.01),(.01,.124)])],
   '&':[catmull([(.988,0),(.552,.359),(.226,.761),(.397,1),(.633,.992),(.733,.818),(.391,.587),(.01,.317),(.1,.109),(.323,.002),(.699,.125),(.918,.434)])]}
  ge.append((g,[transform(p) for p in paths[g]],.039))
 if key=='THEATER':
  for ch,x,w in zip(key,[-4.318,-4.063,-3.753,-3.526,-3.234,-2.953,-2.742],[.172,.195,.126,.216,.172,.113,.163]):line(ch,x,w,4.008,.246)
 else:
  for ch,x,w in zip(key,[2.225,2.505,2.8,3.011,3.24,3.542,3.79,4.064,4.383],[.181,.192,.105,.108,.192,.151,.178,.222,.129]):line(ch,x,w,3.976,.224)
 return ge
def letters():
 large=glamp()
 large.name='主灯 001  ·  S'
 for key in ('SNH48','THEATER','CAFE&SHOP'):
  big=key=='SNH48'
  paths=mainletters() if big else rubrics(key)
  balls=[q for ch in key for q in lamps[ch]] if big else lamps[key]
  routes=[]
  for g,strokes,r in paths:
   data=[LineString(stroke) for stroke in strokes]
   routes.extend(data)
   shell=union_all([l.buffer(r,quad_segs=6,cap_style='square',join_style='mitre',mitre_limit=1.204) for l in data]).buffer(0).simplify(.0012)
   solid(shell,-1.728,-1.624,web,bronzed)
   solid(shell.buffer(-.004),-1.736,-1.727,bronzed,trifle)
   strip=shell.difference(shell.buffer(-(.0065 if big else .004)))
   solid(strip,-1.753,-1.725,trifle)
   letter=finish('Cabinet  /  '+key+'  ·  '+g)
   letter['Legend']=key
  n=0
  for j,pt in enumerate(balls):
   v=Point(pt);path=min(routes,key=lambda l:v.distance(l))
   p=path.interpolate(path.project(v));x,z=p.x,p.y
   if big and j==0:o=large;o.location=(x,-1.782,z)
   else:o=copy(large,(x,-1.782 if big else -1.762,z))
   o.name=key+'  ·  灯泡 %03d'%(j+1);o['Legend']=key;o['Lamp']=j+1
   if not big:o.scale=(.551,)*3
   n+=1
  log(key,n,'mounted globes')
 light('Marquee wash',(0,-1.866,4.386),'ffc265',19,(6.9,.852),(0,-.11,4.126))
 light('Amber reflected on street',(0,-1.778,3.846),'ffa945',65,(6.713,.47),(0,-4,.268))

def awning():
 # Flat underside, rolled bottom bead and four progressively projecting cornice mouldings.
 slab(0,-.767,4.471,9.896,1.745,1.148,fascia)
 slab(0,-1.643,4.473,9.9,.018,1.153,fascia)
 slab(0,-1.637,3.899,9.911,.063,.038,frame)
 for s in sides:
  x=s*4.95
  slab(x,-.822,4.451,.022,1.679,1.112,fascia)
  slab(x+s*.009,-1.647,4.453,.029,.046,1.141,frame)
  slab(x,-.843,3.899,.044,1.646,.04,frame)
 for j,(h,w,d,m) in enumerate([(.039,9.944,1.668,zinc),(.045,9.979,1.711,stone),(.057,10.063,1.762,frame),(.072,10.14,1.824,fascia),(.041,10.191,1.856,zinc),(.114,10.293,1.947,fascia),(.017,10.319,1.961,zinc)]):
  if j==0:pos=4.962
  slab(0,-d*.5,pos+h*.5,w,d,h,m)
  pos+=h
 for j in range(13):
  x=(j-6)*.754
  slab(x,-.883,3.896,.75,1.457,.011,zinc)
  if j<12:
   slab(x+.376,-.887,3.894,.007,1.46,.013,rub)
  if j in [1,4,6,8,11]:
   tor((x,-.659,3.884),.054,.007,frame,32)
   post(x,-.659,3.871,3.893,.048,pearl,24)
   light('Canopy spots',(x,-.659,3.858),'ffedd9',5.4,.174)
 for x in [-4.85,-3.95,-2.287,-1.262,0,1.262,2.287,3.95,4.85]:
  slab(x,-1.652,4.45,.004,.006,1.036,frame)
  for z in [3.979,4.919]:screw((x,-1.656,z),(0,-1,0),.0055,lip,rub,rc.random()*pi)
 for j in range(4):
  arr=((-4.349,-2.548,4.047),(-4.349,-2.548,4.22),(2.173,4.532,4.037),(2.173,4.532,4.167))
  a,b,z=arr[j]
  slab((a+b)/2,-1.661,z,b-a,.028,.022,bronze)
 for x in [-1.624,-.802,0,.787,1.528]:
  for z in (4.183,4.647):slab(x,-1.648,z,.124,.028,.018,web)
 finish('02.3  ·  雨篷线脚  /  Folded apron and rails',.0017,2)
 # Return over the sidewalk.
 for side in sides:
  x=side*7.393
  slab(x,-.249,4.275,5.09,1.092,1.122,fascia)
 for z,d,w,h,m in [(3.718,.83,19.929,.117,fascia),(3.786,.84,19.951,.036,zinc),(3.812,.843,19.953,.014,frame),(4.746,.805,19.936,.051,zinc),(4.796,.833,19.971,.053,fascia),(4.862,.844,20.005,.066,frame),(4.945,.892,20.093,.117,fascia),(5.012,.903,20.113,.02,zinc)]:
  for side in sides:
   wd=w/2-4.895
   slab(side*(4.895+wd/2),-d/2,z,wd,d,h,m)
  slab(w*.5-.49,15.523,z,.98,31.091,h,m)
 slab(9.495,15.61,4.274,.954,31.118,1.163,fascia)
 litstrip=lit('Lemon light • fascia','ffe572',1.735)
 for j in range(20):
  y=.765+1.549*j
  slab(9.912,y,3.754,.165,1.512,.041,frame)
  slab(9.997,y,3.773,.019,1.494,.02,litstrip)
  l=light('Shop cornice',(10.005,y,3.839),'fff078',15,(1.326,.063),(9.868,y,4.241))
  l.visible_glossy=False
 finish('02.4  ·  沿街檐口  /  Street cornice and shop wash',.004,2)
def rubble(x,z,W,H,M):
 # Split-face stone. The margins meet cleanly but the broad face is quarried.
 z0=z-H*.5;x0=x-W*.5
 n=11;k=5
 points=[];fs=[]
 phase=rc.random()*tau
 for j in range(k+1):
  for i in range(n+1):
   u=i/n;v=j/k
   ug=u+(rc.uniform(-.026,.026) if i not in [0,n] else 0)
   vg=v+(rc.uniform(-.082,.082) if j not in [0,k] else 0)
   slope=sin(u*pi)*sin(v*pi)
   h=rc.uniform(.0,.018)+slope*(.026+.02*sin(phase+u*5.226)+.011*sin(phase+17*u+v*4.82)+rc.uniform(-.017,.017))
   points.append((x0+ug*W,-.103-h,z0+vg*H))
   if i and j:
    a=(n+1)*(j-1)+i-1;b=a+n+1
    fs.extend([(a,a+1,b),(b,a+1,b+1)] if (i+j)%2 else [(a,a+1,b+1),(a,b+1,b)])
 boundary=[i for i in range(n)]+[i*(n+1)+n for i in range(k)]+[k*(n+1)+n-i for i in range(n)]+[(k-i)*(n+1) for i in range(k)]
 N=len(boundary);base=len(points)
 for i in boundary:
  a,_,b=points[i];points.append((x+(a-x)*1.007,.04,z+(b-z)*1.018))
 for i,v in enumerate(boundary):
  r=(i+1)%N;fs.append((v,base+i,base+r,boundary[r]))
 fs.append(tuple(reversed(range(base,base+N))))
 part(points,fs,M)
def piers():
 stoneface=rock.copy();stoneface.name='Shale • split face'
 nd=next(n for n in stoneface.node_tree.nodes if n.type=='MIX_RGB')
 nd.inputs[2].default_value=(.637,.637,.686,1)
 for s in sides:
  slab(s*7.146,.093,1.983,4.522,.209,3.712,concrete_dark)
  for j in range(12):
   n=6
   x0=4.85;end=9.466
   P=[x0]+[x0+(end-x0)*(i+(-.314 if j%2 else .213))/n+rc.uniform(-.117,.117) for i in range(1,n)]+[end]
   for a,b in zip(P,P[1:]):
    rubble(s*(a+b)/2,.2793+j*.2971,b-a-.012,.282,rock if rc.random()>.38 else stoneface)
  slab(s*4.237,.029,1.976,1.477,.36,3.744,fascia)
  slab(s*3.491,-.033,1.945,.073,.316,3.735,zinc)
  slab(s*3.537,-.181,1.916,.031,.065,3.651,frame)
  for i in range(5):slab(s*4.235,-.166,.489+i*.717,1.365,.031,.711,fascia)
  slab(s*4.299,-.189,.288,1.502,.063,.322,zinc)
  slab(s*4.702,-.195,2.93,.102,.041,.193,frame)
  for i in range(5):
   slab(s*4.702,-.22,2.881+i*.019,.072,.016,.007,ink)
 slab(0,.054,3.719,7.508,.497,.978,fascia)
 slab(0,-.181,3.271,7.069,.071,.047,zinc)
 for s in sides:
  slab(4.288*s,-.227,3.325,.294,.173,.126,frame)
  tube((4.288*s,-.291,3.309),(4.288*s,-.337,3.258),.048,rub,20)
 for j in range(12):
  from cafeplan import MOUTH
  a0,m,b0=MOUTH
  for a,b in [(0,a0),(m-.16,m+.16),(b0,31.07)]:
   n=round((b-a)/1.023) or 1
   for k in range(n):slab(9.296,a+(k+.5)*(b-a)/n,.283+j*.297,.386,(b-a)/n-.014,.283,rock)
 finish('02.1  ·  毛面石墙及壁柱  /  Split-face masonry',.0024,2)


def fixedlight(j):
 # The end light has a deep dark transom shoe and a bright outer stop.
 # Sighted from the street through the right-hand bay (28 Nov, 330 s).
 s=1 if j==7 else -1
 slab(s*.493,0,1.57,.783,.017,2.141,glass)
 slab(s*.049,-.011,1.57,.093,.137,2.268,darksill)
 slab(s*.10,-.013,1.57,.012,.127,2.263,rub)
 # Short return and the satin strip just to the right of the broad black
 # upright. Visible past the closing kiosk through the end bay at 330 s.
 slab(s*.108,-.071,1.57,.009,.043,2.257,rub)
 slab(s*.087,-.088,1.57,.022,.003,2.252,lip)
 slab(s*.058,-.081,1.57,.066,.007,2.248,frame)
 for x,y,w in [(.016,-.083,.009),(.082,-.086,.012),(.102,-.076,.007)]:
  slab(s*x,y,1.57,w,.004,2.251,sole)
 slab(s*.893,-.014,1.57,.031,.065,2.269,lip)
 slab(s*.878,0,1.57,.009,.041,2.252,door_seal)
 for z,h in [(.461,.096),(2.659,.076)]:
  slab(s*.491,0,z,.785,.094,h,frame)
  for q in sides:slab(s*.491,.048*q,z-h*.322,.775,.005,.008,lip)
 for z in [.571,1.918,2.532]:
  screw((s*.099,-.078,z),(0,-1,0),.0042,lip,ink,phase=z)
 for k in [0,.055,-.055]:slab(s*.49,-.00938,1.357+k,.767,.0011,.0071 if k else .087,etch)
 o=finish('02.6  ·  铜框地弹门 %02d'%(j+1),.00048,3)
 for txt,offset,w,h,font in [('SNH48',-.042,.164,.034,'arial.ttf'),('星梦剧院',.086,.074,.0146,'msyh.ttc')]:
  title=text(txt,(s*.49+offset,-.01018,1.357),w,h,etched_type,0,font,.00021,.000077,1.0)
  title.parent=o
 o.location=(s*2.472,-.053,0)
 o['Hinge']='Fixed side light';o['Public angle']=0.
def leaf(j):
 if j in (0,7):return fixedlight(j)
 # Build in leaf space. Each leaf has its own pivot at the hinge axis.
 # In the centre pair, the open state is a real swing, not a missing door.
 pitch=.824
 s=1 if j%2==1 else -1
 tx=s*.407
 slab(tx,0,1.566,.775,.017,2.142,glass)
 for side in sides:
  x=tx+side*.383
  slab(x,0,1.57,.044,.097,2.273,darksill)
  slab(x-side*.023,.002,1.57,.007,.071,2.134,door_seal)
  if j in (1,6) and side==-s:
   # Matte draught seal along the edge of the last moving leaf. The hard
   # gloss of a bare bronze edge caused a silver stripe at this angle.
   slab(x-side*.026,0,1.57,.0044,.095,2.135,rub)
   slab(x-side*.0286,-.025,1.57,.0019,.026,2.135,door_seal)
  slab(x+side*.02,0,1.575,.009,.062,2.211,rub)
  for q in sides:
   slab(x-side*.012,q*.045,1.565,.006,.004,2.176,lip)
   slab(x-side*.019,q*.037,1.569,.012,.022,2.142,sole)
 for z,width,h in [(.461,.82,.096),(2.659,.818,.076)]:
  slab(tx,0,z,width,.094,h,frame)
  for q in sides:slab(tx,.048*q,z-h*.322,width,.005,.008,lip)
 slab(tx,0,.419,.815,.072,.014,rub)
 for z in [.493,2.645]:
  post(.015*s,0,z-.046,z+.053,.035,zinc,24)
  for d in [-.04,0,.04]:tor((s*.015,0,z+d),.035,.0023,peen,20)
 # Top rail and overhead closer recessed into the jamb.
 slab(.19*s,.064,2.627,.311,.068,.081,sole)
 post(.068*s,.092,2.658,2.697,.024,frame,24)
 for q in sides:
  # Narrow rectangular pulls with flat faces, through-glass bosses,
  # and a separate inside finish (Nov 28, t=68 and 237.57).
  x=.727*s
  smooth_box((x,.110*q,1.46),(.043,.041,1.305),.0029,pull,4)
  for k in sides:
   slab(x+.021*k,.11*q,1.46,.0019,.028,1.299,sole)
   slab(x,q*.11,1.46+.652*k,.039,.038,.0031,lip)
   screw((x,q*.11,1.46+.653*k),(0,0,k),.0025,peen,darksill,phase=.298)
  for z in (.935,1.976):
   axis_profile((x,0,z),(0,q,0),[(.008,.024),(.013,.024),(.016,.022),(.017,.014),(.023,.014),(.025,.013),(.086,.013),(.091,.017),(.1,.017)],lip,30)
   tube((x,.009*q,z),(x,.012*q,z),.0256,rub,26)
   screw((x-s*.021,q*.11,z),(-s,0,0),.00364,peen,darksill,phase=j*.403)
  for z in (.476,2.674):
   for k in [.047,.617,.786]:screw((s*k,.0475*q,z),(0,q,0),.0058,lip,ink,phase=j*.643)
 # Transparent sight line, fine tempered-glass certification stamp.
 for x in [.067,.165]:
  slab((x+.014)*s,-.0095,.601,.056,.0011,.006,door_seal)
  slab((x+.014)*s,-.0095,.586,.056,.0011,.003,door_seal)
 # Etched film on the exposed face. The long horizontal aligns across pairs.
 slab(tx,-.00918,1.357,.703,.00104,.087,etch)
 for k in (.055,-.055):slab(tx,-.00937,1.357+k,.703,.00106,.0071,etch)
 for k in sides:slab(tx+k*.248,-.00986,1.357,.198,.00106,.0034,etched_type)
 o=finish('02.6  ·  铜框地弹门 %02d'%(j+1),.00041,3)
 title=text('SNH48',(tx-.042,-.01016,1.357),.164,.034,etched_type,0,'arial.ttf',.00021,.000077,1.0)
 title.parent=o
 subtitle=text('星梦剧院',(tx+.086,-.01016,1.357),.074,.0146,etched_type,0,'msyh.ttc',.00021,.000078,1.0)
 subtitle.parent=o
 o.location=(-4*pitch+j*pitch+(.003 if s==1 else pitch-.003),-.053,0)
 o.rotation_euler[2]=(-s*pi*.493) if j in (3,4) else 0
 o['Hinge']='Turn about local Z. 0 = closed'
 o['Public angle']=float(-s*pi*.493)
def doors():
 # Canopy begins above a real lintel. Transom has eight openings.
 for i in range(9):
  x=(i-4)*(.854 if i in (0,8) else .824)
  slab(x,-.051,2.961,.054,.112,.551,frame)
  for q in sides:slab(x+q*.023,-.109,2.969,.009,.009,.459,lip)
 for z,h in [(.407,.029),(2.709,.063),(3.231,.084)]:
  slab(0,-.052,z,6.883,.158,h,frame)
  slab(0,-.131,z+.019,6.896,.017,.011,sole)
 for j in range(8):
  x=(j-3.5)*.824
  w=.885 if j in (0,7) else .765
  if j in (0,7):x+=copysign(.06,x)
  slab(x,-.055,2.966,w,.014,.456,glass)
  for q in sides:
   slab(x+q*(w*.5-.0045),-.07,2.966,.015,.056,.457,door_seal)
   slab(x,-.07,2.966+q*.223,w-.012,.075,.013,bedding2)
  tube((x,-.068,2.907),(x,-.068,3.067),.0025,glass,6)
 for s in sides:
  slab(s*3.416,-.057,1.817,.098,.126,2.794,frame)
  slab(s*3.442,-.123,1.81,.019,.021,2.733,lip)
 slab(0,-.014,.395,6.882,.294,.031,silver)
 finish('02.5  ·  玻璃门及上亮  /  Eight transom lights',.0023,3)
 for j in range(8):leaf(j)
 # Recessed paired bays. Only thin metal jamb wraps reach the street.
 # The glazed leaves and their handles are on the inner reveal (portico.py).
 from cafeplan import MOUTH
 a0,m,b0=MOUTH
 for a,b in [(a0,m-.16),(m+.16,b0)]:
  y=(a+b)*.5
  for y0,sg in ((a,-1),(b,1)):
   slab(9.506,y0+.071*sg,2.022,.151,.138,3.362,zinc)
   slab(9.556,y0+.062*sg,1.986,.054,.102,3.284,sole)
   for dv in [.018,.094]:
    slab(9.585,y0+dv*sg,1.989,.008,.008,3.279,lip)
  slab(9.381,y,3.548,.412,b-a+.018,.246,fascia)
  slab(9.575,y,3.408,.043,b-a,.041,zinc)
 finish('02.7  ·  侧门  /  Side entrance',.002,2)
 # Three stone treads each have a real bullnose, bronze safety inlays and radial anchors.
 for k in range(3):
  top=.2023+.098*k
  front=-1.206+.337*k
  w=8.263-.265*k
  slab(0,(front+.218)/2,top-.055,w,.218-front,.106,concrete_dark)
  for i in range(7):
   x=(i-3)*w/7;W=w/7-.004
   slab(x,front+.172,top-.024,W,.34,.048,stone)
   slab(x,front+.002,top-.021,W,.018,.038,lip)
   for d in [.034,.055,.077]:slab(x,front+d,top-.001,W,.013,.004,frame)
   for xx in [x-W*.45,x+W*.45]:screw((xx,front+.034,top+.001),(0,0,1),.0036,peen,rub)
   if k==2:slab(x,front+.503,top-.03,W,.34,.061,stone)
  for s in sides:
   for j in range(4):slab(s*(w/2-.018),front+.347+j*.016,top-.005,.03,.009,.008,zinc)
 finish('02.8  ·  踏步止滑铜条  /  Nosings and plinth',.0015,2)
def construct():
 global concrete_dark,bedding2
 concrete_dark=mat('Grout • masonry','484742',.741,noise=49)
 bedding2=mat('Glazing strip','261e1c',.624,noise=133)
 coll('02  ·  雨篷与入口  /  Marquee')
 piers();doors();awning();letters()


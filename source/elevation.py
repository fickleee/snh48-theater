"""Jiaxing Road and Harbin Road envelope.
Datum in metres. The ratios are constrained by the July 11 outdoor walk,
the November guide and the early-December night shots. See validation/elevation.json.
"""
from joinery import *
from street import stone,cream,grout,rock,concrete,zinc,rose,roseTube,frame,reflect,opals,opal,fascia,bronze
er=random.Random(8842)
shadow=mat('Weather joint • stone','574f45',.683,noise=122)
sill=mat('Sills • aged edge','948373',.51,.18,noise=47)
bedding=mat('Glazing putty','292520',.44,noise=176)
mullion=mat('Weathered aluminium','554837',.347,.641,noise=105)
shim=mat('Window guide • brushed brass','887551',.333,.598,noise=121)
wall=mat('Offices • shadow','403b35',.843)
louvres=mat('Office blinds','c7bdad',.605,.07,.184,noise=32)
offwhite=lit('Office film','c5d6e6',.708)
creamwhite=lit('Office film • warm','f1dfbb',.879)
low=mat('Darkened window','2b313c',.244,.28,.056)
from glazing import office as warmglass
lens=mat('Linear wall wash • amber','fac765',.218,.29,1.53,coat=.285)
# Sampled levels refer to the exposed outside edges of the frames.
levels=((5.475,6.943),(8.831,10.321),(12.284,13.853))
def frame_wall():
 # Only the solid parts of the wall are built through to the inside.
 # The front row of windows has matching openings facing the upper landing.
 for lo,hi in [(3.706,5.475),(6.943,8.831),(10.321,12.284),(13.853,15.515)]:
  slab(0,.121,(lo+hi)/2,18.706,.241,hi-lo,shadow)
 for i,(b,t) in enumerate(levels):
  for l,r in ([(-9.349,-7.996),(-6.264,-2.149),(-.173,.173),(2.149,6.264),(7.996,9.349)] if i<2 else [(-9.349,-2.149),(-.173,.173),(2.149,9.349)]):
   slab((l+r)*.5,.12,(b+t)*.5,r-l,.239,t-b,shadow)
 # Shape the attic and lowered slab above the house. Exposed soffits are modelled too.
 slab(0,3.648,15.397,18.729,7.156,.221,stone)
 slab(0,18.888,11.928,18.693,24.681,.279,stone)
 slab(0,31,5.974,18.679,.251,11.948,stone)
 slab(-9.245,15.497,5.956,.258,30.972,11.91,stone)
 slab(-9.245,3.58,13.641,.256,7.143,3.698,stone)
 slab(0,7.09,13.594,18.556,.251,3.61,stone)
 slab(9.223,15.503,8.219,.233,31.04,7.784,grout)
 slab(9.225,3.581,13.706,.233,7.146,3.672,grout)
 # Back edge returns to a taller rectangular bay, visible past the last star.
 slab(9.232,29.095,12.45,.273,3.73,2.299,stone)
 slab(8.219,29.082,13.593,2.318,3.83,.237,stone)
 for y in [27.207,30.929]:slab(8.179,y,12.696,2.351,.132,1.77,stone)
 slab(7.051,29.087,12.723,.163,3.794,1.754,stone)
 finish('01.1  ·  实墙及洞口  /  Envelope and stepped attic',.009,3)
def recess(x,w,j,outer=False):
 a,b=levels[j];h=b-a;z=(b+a)/2
 y=.078 if outer else -.081
 n=4 if outer else 3
 v0=y+.076
 # Returns, hidden sub-sill, fall and projecting drip.
 for k in sides:
  slab(x+k*(w/2+.037),.018,z,.074,.396,h+.082,stone)
  slab(x+k*(w/2-.006),y-.021,z,.042,.135,h+.018,mullion)
  slab(x+k*(w/2-.002),y-.102,z,.018,.036,h,bedding)
  slab(x,y-.025,z+k*(h-.055)*.5,w,.142,.064,frame)
 for pos,dy,width,thick,M in [(a-.021,-.018,.302,.051,cream),(a-.064,-.042,.254,.027,sill),(a-.088,-.123,.036,.038,zinc),(b+.034,-.048,.19,.069,cream),(b+.039,-.148,.034,.037,shim)]:
  slab(x,y+dy,pos,w+.097,width,thick,M)
 if not outer:slab(x,y-.083,b-.026,w+.043,.148,.061,shim)
 for c in range(n+1):
  u=x+(c-n/2)*w/n
  slab(u,y-.032,z,.057 if c in (0,n) else .047,.126,h-.038,mullion)
  slab(u,y-.103,z,.043,.02,h-.017,frame)
  for t in sides:slab(u+.022*t,y-.112,z,.007,.021,h-.028,shim)
 # Crossbars at the smaller outer windows and the central row with blinds.
 split=outer or j==1
 if split:
  v=a+(.792 if outer else .943)
  slab(x,y-.045,v,w,.119,.066,frame)
  for d in (-.023,.023):slab(x,y-.111,v+d,w,.023,.009,zinc)
 # Dim backing, sill light, and folded vertical blinds behind the tinted glass.
 if j or (outer and x>0):
  if not j:material=creamwhite if x>0 else opals[2]
  elif j==2:material=opals[1 if x>0 else 0]
  elif outer:material=opals[1]
  else:material=offwhite if x<0 else opals[5]
  slab(x,v0+.021,z,w+.012,.023,h,material)
  if j==1 and not outer and x<0:
   for k in range(27):slab(x+(k-13)*w/27,v0-.012,a+.479,w*.03,.014,.932,louvres,(0,0,.36))
  if j==2:
   for k in range(37):slab(x+(k-18)*w/37,v0-.023,z,.031,.021,h-.061,low,(0,0,.618))
  if not j and outer:
   slab(x,v0-.01,b-.432,w-.081,.016,.048,pearl)
 else:
  # The lower central bays reflect the real gallery luminaires.
  light('Upper floor spill',(x,y-.156,z),'d9ecff',9.4,(w-.144,h-.203),(x,-1.9,.28))
 for k in range(n):
  xx=x+(k-(n-1)/2)*w/n;cw=w/n-.061
  for lo,hi in ([(a+.045,v-.035),(v+.035,b-.045)] if split else [(a+.039,b-.041)]):
   hz=hi-lo
   slab(xx,y+.012,(hi+lo)/2,cw,.012,hz,warmglass)
   for side in sides:
    slab(xx+side*(cw/2-.006),y-.026,(hi+lo)/2,.015,.074,hz,bedding)
    slab(xx+side*(cw/2-.02),y-.065,(hi+lo)/2,.014,.041,hz,zinc)
    slab(xx,y-.04,(lo+hi)/2+side*(hz/2-.009),cw,.036,.017,bedding)
  if k==1:
   xx+=cw*.5
   slab(xx-.038,y-.09,a+.375,.056,.042,.128,frame)
   tube((xx-.039,y-.108,a+.401),(xx-.039,y-.153,a+.401),.013,shim,14)
   tube((xx-.039,y-.153,a+.399),(xx-.039,y-.158,a+.324),.013,shim,14)
   for v1 in [.331,.422]:screw((xx-.04,y-.112,a+v1),(0,-1,0),.005,zinc,ink)
 finish('01.2  ·  '+('外侧八格窗' if outer else '中央钢窗')+'  /  %s%d'%('R' if x>0 else 'L',j+1),.0024,2)
def veneer(a,b,lo,hi,width=.979,depth=.118):
 count=max(1,round((b-a)/width))
 for i in range(count):
  W=(b-a)/count
  slab(a+(i+.5)*W,-depth*.421+er.uniform(-.001,.001),(lo+hi)*.5,W-.01,depth,hi-lo-.011,stone)
def folds(x,width,lo,hi,N,deep):
 # Shallow pleated screens. Each fold returns to a shadow joint.
 W=width/N;z=(hi+lo)*.5
 cut=[lo]+[lo+(hi-lo)*(i+1)/max(1,round((hi-lo)/1.04)) for i in range(max(1,round((hi-lo)/1.04)))]
 for a,b in zip(cut,cut[1:]):
  slab(x,-.144,(a+b)/2,width,.121,b-a-.015,sill)
  for j in range(N):
   cx=x+(j-(N-1)/2)*W
   p=[(-.5*W,-.148),(-.5*W,-.244),(-.324*W,-deep),(-.224*W,-deep),(-.176*W,-deep+.046),(.36*W,-deep+.046),(.435*W,-.26),(.5*W,-.244),(.5*W,-.148)]
   extrude([(cx+u,v,a+.006) for u,v in p],(0,0,b-a-.012),stone)
   slab(cx-.258*W,-deep-.002,.5*(a+b),W*.052,.012,b-a-.012,cream)
 slab(x,-deep+.033,lo-.032,width+.04,.147,.061,shim)
 for k in range(N+1):slab(x+(k-N/2)*W,-deep+.019,lo-.048,.014,.083,.089,bronze)


def frontwall():
 for s in sides:
  for j,(a,b) in enumerate(levels):
   recess(s*1.161,1.976,j)
   if j<2:recess(s*7.13,1.732,j,True)
  for x,w in [(8.667,1.4),(5.534,1.478),(2.805,1.292)]:
   strip=[4.149,5.474,6.193,6.94,7.894,8.834,9.579,10.32,11.302,12.281,13.092,13.851,14.611,15.539]
   if x>5:strip=strip[:-2]+[14.804,15.539]
   for a,b in zip(strip,strip[1:]):veneer(x*s-w/2,x*s+w/2,a,b,.933,.116 if x>5 else .184)
  for a,b in [(4.124,5.475),(6.943,8.831),(10.321,12.284),(13.852,15.434)]:veneer(7.13*s-.87,7.13*s+.87,a,b,.904)
  for a,b in [(6.98,8.793),(10.366,14.834)]:
   folds(7.13*s,1.835,a,b,5,.253)
  for x in [3.623,4.661]:
   # Inset pilasters with a small double step down each side.
   slab(s*x,-.168,10.848,.352,.372,12.43,stone)
   for k in range(13):
    z=4.694+(k+.5)*.945
    slab(s*x,-.319,z,.344,.153,.933,stone)
    slab(s*x,-.391,z,.29,.051,.929,stone)
    for h in sides:slab(s*x+h*.156,-.391,z,.031,.103,.932,cream)
   slab(s*x,-.317,17.033,.369,.274,.071,cream)
  slab(4.141*s,-.149,10.618,.792,.301,11.987,stone)
  for k in range(3):
   for a,b in [(4.833,6.167),(6.193,7.498),(7.516,8.858),(8.874,10.206),(10.222,11.558),(11.576,12.918),(12.941,14.281),(14.301,15.617),(15.631,16.224)]:
    xc=(3.956+k*.184)*s
    slab(xc,-.372,(a+b)*.5,.085,.16,b-a,stone)
    slab(xc,-.443,(a+b)*.5,.061,.042,b-a-.003,cream)
    for d in sides:slab(xc+d*.054,-.29,(a+b)*.5,.018,.171,b-a-.008,sill)
  # Vertical junction rail and the three rectangular mounting blocks for wall wash.
  for k in [2.933,3.106]:
   for a,b in [(5.071,7.92),(7.92,11.327),(11.327,14.168)]:
    slab(k*s,-.195,(a+b)/2,.062,.129,b-a-.022,stone)
  for z,w,h in [(5.359,.57,.335),(7.946,.49,.465),(11.289,.408,.34),(13.889,.16,1.089)]:
   x=3.019*s
   slab(x,-.239,z,w,.228,h,stone)
   slab(x,-.381,z+h*.421,w+.018,.093,.061,shim)
   slab(x,-.329,z-h*.415,w+.014,.147,.064,sill)
   if z<12:
    slab(x,-.459,z-h*.421,.166,.167,.047,mullion)
    slab(x,-.486,z-h*.421+.029,.147,.093,.017,lens)
   else:
    extrude([(x-.242,-.178,z+.453),(x+.242,-.178,z+.453),(x,-.52,z+.698)],(0,0,.018),shim)
    slab(x,-.262,z-.419,.395,.196,.261,stone)
   spot('Rib light',(x,-.536,z-h*.471+.064),(x-.028*s,-.22,z+3.116),'ffae28',143,39,.89)
  for j in range(3):
   y=-.203-j*.079
   slab(s*7.116,y,14.773+j*.161,4.589+j*.033,.14+j*.049,.133,cream if j!=1 else sill)
   slab(s*7.116,y+.071,15.421+j*.117,4.616+j*.072,.21+j*.096,.089 if j==0 else .126,cream if j==0 else stone)
  for k in range(16):slab(s*(5.046+k*.276),-.175,15.226,.083,.163,.244,stone)
  finish('01.3  ·  细柱及侧窗间墙  /  '+('East' if s>0 else 'West'),.0034,2)
 for a,b in levels:
  slab(0,-.152,(a+b)*.5,.324,.313,b-a-.017,stone)
  slab(0,-.284,(a+b)*.5,.282,.099,b-a-.017,cream)
  for k in sides:slab(k*.148,-.251,(a+b)*.5,.05,.188,b-a-.01,shim)
 for a,b in [(6.986,8.777),(10.374,12.235)]:folds(0,4.357,a,b,16,.348)
 for a,b in [(3.85,5.474),(13.85,15.53)]:veneer(-2.187,2.187,a,b,.989,.179)
 for z in [5.439,8.818,12.258,13.879]:slab(0,-.241,z,4.429,.29,.067,cream)
 finish('01.4  ·  褶板、窗台和水平缝  /  Fluted spandrels',.0033,2)
 # Eaves. The cap blocks on the centre line are four-sided pyramids.
 for x in [-3.141,0,3.141]:
  slab(x,-.312,14.326,.477,.226,.393,sill)
  corners=[(x+u,-.434,14.331+v) for u,v in [(-.239,-.196),(.239,-.196),(.239,.196),(-.239,.196)]]
  part([*corners,(x,-.584,14.332)],[(i,(i+1)%4,4) for i in range(4)],cream)
 for k in range(18):slab((k-8.5)*.249,-.293,14.169,.039,.197,.292,stone)
 slab(0,-.244,14.058,4.537,.246,.089,stone)
 slab(0,-.233,15.623,6.967,.208,2.157,stone)
 slab(0,-.171,15.548,6.93,.201,2.354,stone)
 for z in (14.577,16.596):
  slab(0,-.333,z,6.964,.167,.097,sill)
  slab(0,-.416,z,6.969,.04,.079,cream)
 # A stepped pediment with a modest depth, returned to its parapet.
 for i,(x,w,z) in enumerate([(0,5.062,17.14),(0,3.795,17.585),(0,2.239,18.039),(0,1.101,18.291)]):
  slab(x,.097,(z+16.24)*.5,w,.742,z-16.24,stone)
  slab(x,.056,z+.016,w+.052,.818,.054,cream)
 for k in [-1.643,-.587,.587,1.643]:
  z=17.937 if abs(k)<1 else 17.483
  slab(k,-.264,(z+16.696)*.5,.191,.136,z-16.696,stone)
  for side in sides:slab(k+.119*side,-.292,(z+16.77)*.5,.036,.092,z-16.77,sill)
 finish('01.5  ·  正中山花  /  Parapet and diamond keystones',.007,3)
 # Separate backs, PMMA diffuser and narrow light seam at the edges.
 glow=mat('Acrylic • pink fascia','ed3085',.268,.055,1.342,coat=.27)
 for i,(cx,w) in enumerate([(-2.223,.793),(-1.116,.735),(-.005,.758),(1.098,.849),(2.235,.811)]):
  ch='SNH48'[i];height=1.082 if i in (0,4) else 1.027
  for y,dm,hm,ma,ex,bev in [(-.401,w+.034,height+.039,frame,.127,.005),(-.474,w+.017,height+.02,roseTube,.027,.006),(-.494,w,height,glow,.027,.009)]:
   o=text(ch,(cx,y,15.619),dm,hm,ma,0,'arial.ttf',ex,bev)
   o.name='Crown  ·  '+ch+'  /  '+ma.name
 light('Coral fringe',(0,-.624,15.629),'ff3260',17,(5.48,.827),(0,-.123,15.612))
 for s in sides:
  for k,x in enumerate([3.153,4.019,5.938,8.408]):
   x=x*s;y=-.616
   slab(x,y,4.997,.318,.177,.089,zinc)
   slab(x,y,5.047,.276,.133,.013,lens)
   for t in sides:slab(x+.129*t,y,4.948,.032,.095,.091,bronze)
   if k<2:
    slab(x,-.335,4.946,.214,.49,.029,ink)
   spot('Warm stone',(x,-.711,5.074),(x+.051*s,-.203,10.601),'ffab1f',1337 if k else 434,28,.853)
  for i in range(3):
   x=s*(2.212+i*.845)
   slab(x,-.185,6.992,.132,.35,.05,bronze)
   slab(x,-.331,6.967,.135,.098,.076,bronze)
   slab(x,-.416,6.942,.15,.19,.062,bronze)
   slab(x,-.448,6.908,.128,.131,.016,lens)
   spot('Window edge',(x,-.502,6.944),(x,-.165,5.242),'ffae32',24,53,.739)
 finish('01.6  ·  立面灯槽  /  Wall washer brackets',.002,2)
 light('Stone along the eaves',(0,-3.848,8.664),'ffa326',398,(15.487,4.23),(0,.04,10.2))

def star(name,cy,cz,pts,depth=.248):
 # The thick edge appears on the return in the reverse walk.
 # Offsets are in the wall plane. The silhouette is cut individually per star.
 X=9.773
 def ring(x,scale):
  return [(x,cy+u*scale,cz+v*scale) for u,v in pts]
 b=ring(X-depth,1.);outer=ring(X,1.);inner=ring(X,.967)
 painted=mat('Blush infill '+name,'e8a5b1',.417,.06,.016,noise=18,coat=.106)
 folded=mat('Rose fold '+name,'924653',.461,.59,noise=35)
 edge=mat('Fascia toe '+name,'c98e79',.323,.637,noise=131)
 for j in range(10):
  k=(j+1)%10
  part([b[j],b[k],outer[k],outer[j]],[(0,1,2,3)],folded)
  part([outer[j],outer[k],inner[k],inner[j]],[(0,1,2,3)],edge)
  part([(X-.014,cy,cz),inner[k],inner[j]],[(0,1,2)],painted)
  part([(X-depth,cy,cz),b[j],b[k]],[(0,1,2)],shadow)
  a=V(outer[j]).lerp(V(inner[j]),.43);u=V(outer[k]).lerp(V(inner[k]),.43)
  n=max(3,round((a-u).length/.377))
  for m in range(n):screw(a.lerp(u,(m+.37)/n),(1,0,0),.0063,edge,shadow,.53*m)
  tube((X-depth-.141,b[j][1],b[j][2]),b[j],.028,ink,12)
  if j%2:
   my,mz=(b[j][1]+cy)*.5,(b[j][2]+cz)*.5
   slab(X-depth-.07,my,mz,.188,.13,.22,mullion)
   for v in [-.074,.074]:tube((X-depth-.22,my,mz+v),(X-depth+.02,my,mz+v),.012,ink)
 for x,s,m in [(X,1,roseTube),(X+.0001,.965,edge),(X-depth,.998,folded)]:
  round_path(ring(x,s),.013 if s>.99 else .0095,m,10,True)
 o=finish('01.9  ·  星标 '+name+'  /  Folded lightbox')
 # Keep the pivot centred on the sign so that an alternate hypothesis is easy to test.
 o.data.transform(Matrix.Translation((-X,-cy,-cz)))
 o.location=(X,cy,cz)
 o['Basis']='July 11 oblique walk and December night shots. Approximate rear projection.'
def returns():
 for a,b,top in [(0,7.109,15.574),(7.109,11.59,11.961),(11.59,16.721,12.164),(16.721,27.184,11.975),(27.184,31.037,13.736)]:
  count=max(1,round((b-a)/1.347));W=(b-a)/count
  courses=round((top-4.731)/.96);H=(top-4.731)/courses
  for k in range(courses):
   for j in range(count):
    slab(9.387+er.uniform(-.001,.001),a+(j+.5)*W,4.731+(k+.5)*H,.19,W-.014,H-.013,stone)
  for dx,dz,t,h,m in [(.097,-.452,.043,.063,sill),(.128,-.373,.094,.078,cream),(.196,-.061,.184,.127,stone),(.239,.058,.196,.071,cream),(.277,.103,.263,.041,sill)]:
   slab(9.37+dx,(a+b)/2,top+dz,t,b-a+.034,h,m)
  count=round((b-a)/.274)
  for j in range(count):slab(9.542,a+(j+.5)*(b-a)/count,top-.207,.141,.074,.23,cream)
  if a>.1:
   slab(9.392,a+.03,top-.88,.28,.157,1.643,stone)
   slab(9.398,b-.091,top-1.17,.294,.147,2.211,stone)
 for y,top,w in [(.353,15.387,.326),(3.676,15.519,.296),(5.195,15.512,.319),(6.829,15.432,.331),(10.753,11.785,.274),(11.273,11.769,.153),(16.369,11.746,.29),(19.868,11.754,.335),(23.376,11.769,.214),(27.426,13.666,.352),(30.556,13.685,.407)]:
  base=4.733
  if y in [5.195,6.829]:top=9.46
  slab(9.497,y,(top+base)*.5,.112,w,top-base,stone)
  for q in sides:
   slab(9.544,y+q*(w/2-.025),(top+base)*.5,.074,.052,top-base+.057,cream)
   if w>.3:slab(9.513,y+q*(w/2+.081),(top+base)*.5,.038,.072,top-base-.072,sill)
 for i,(a,b) in enumerate(levels):
  # Only the first bay of the upper return has a sash against the power lines.
  if i==2:continue
  y=.858;W=1.353
  slab(9.509,y,(a+b)*.5,.071,W,b-a,reflect)
  for k in range(5):slab(9.578,y+(k-2)*W/4,(a+b)*.5,.104,.047,b-a,frame)
  for z in [a,a+.827,b]:slab(9.593,y,z,.133,W+.08,.054,frame)
  for k in range(4):
   slab(9.554,y+(k-1.5)*W/4,(a+b)/2,.016,W/4-.049,b-a-.068,opals[1 if i else 5])
 for j,z in enumerate([6.533,10.048,13.597]):
  slab(9.569,2.213,z,.186,.706,.603,shadow)
  for i in range(7):slab(9.695,2.213,z-.235+i*.079,.137,.63,.052,ink,(0,.211,0))
 for y,z in [(10.749,9.242),(18.965,9.016),(28.955,10.352)]:
  slab(9.55,y,z,.235,.544,.679,mullion)
  slab(9.666,y,z,.027,.442,.613,frame)
  for j in range(5):slab(9.697,y+(j-2)*.081,z,.049,.042,.566,silver)
  slab(9.603,y,z-.368,.201,.55,.076,bronze)
 for y in [1.636,4.845,7.044,19.804,30.722]:
  peak=15.1 if y<7 else 11.627
  post(9.589,y,4.804,peak,.0416,zinc,20)
  for j in range(8):
   z=5.118+j*1.269
   if z>=peak:break
   post(9.589,y,z,z+.127,.048,frame,20)
   tor((9.589,y,z+.067),.048,.008,shim,20)
   slab(9.523,y,z+.061,.079,.034,.048,frame)
 finish('01.7  ·  哈尔滨路墙面  /  Bays and returns',.003,2)
 # Lightbox silhouettes from July and December. The small star is often partly hidden.
 def regular(r):
  return [(r*sin(tau*k/10+.335)*(.422 if k%2 else 1),r*cos(tau*k/10+.335)*(.422 if k%2 else 1)) for k in range(10)]
 star('I',5.956,11.034,regular(1.381))
 star('II',13.825,8.862,[(.702,2.218),(.879,.581),(2.479,-.044),(.978,-.352),(1.297,-2.459),(-.155,-.882),(-2.604,-1.094),(-.867,.201),(-1.295,2.201),(.056,.884)])
 star('III',25.573,8.218,[(.945,2.897),(1.027,.843),(3.147,.21),(1.173,-.537),(1.204,-2.749),(-.312,-1.036),(-3.073,-1.224),(-1.145,.422),(-1.94,2.605),(.011,1.193)])
 for j,y in enumerate([.736,3.142,4.157,6.082,7.876,9.981,10.81,14.919,17.965,19.611,20.573,23.218,27.541,29.998]):
  slab(9.699,y,5.006,.251,.345,.134,frame)
  slab(9.705,y,5.084,.152,.249,.018,lens)
  spot('Amber return',(9.823,y,5.095),(9.395,y,10.541),'ff911a',883 if j%3 else 1213,19.6,.794)
  if j in (0,1,6,8,10,13):
   light('Side reflection',(11.818,y,7.943),'ffb456',78,3.87,(9.375,y,8.146))
 finish('01.8  ·  侧墙灯具  /  Grazing light wells',.004,2)
def construct():
 coll('01  ·  嘉兴路 267  /  Stonework')
 frame_wall();frontwall();returns()
 log('Calibrated exterior')


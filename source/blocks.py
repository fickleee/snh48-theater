"""Context seen across Jiaxing Rd in July 2026. Dimensions beyond the theatre are scenic estimates."""
from core import *
from streetplan import EAST,SOUTH,N_Y,S_Y,N_CUT,S_CUT,rise,W_EDGE
from street import street_lamp,concrete,stone,frame,zinc,cream,reflect,opals,grout,bronze,roseTube
from district import roadsign, oldwall,shutter,cable,brick,yellow,roadpaint,wire,signxy,litwhite,light,blue
coll('07  ·  里弄  /  Neighbourhood')
smoke=mat('Smoky curtain wall','273952',.169,.52,coat=.42)
edge=mat('Bright trim','8d8e92',.295,.74,noise=145)
alum=mat('Aluminium cladding','93928e',.41,.439,noise=23)
porcelain=mat('Porcelain shophouses','d2c9b3',.621,noise=37)
oldgold=mat('Cast characters','683527',.486,.496)
railcoat=mat('Window grille','4d4642',.51,.528)
darkwall=mat('Cladding · joints','4c4d52',.53)
indoor=[mat('Incandescent interior '+str(i),c,.38,.089,e) for i,(c,e) in enumerate([('0f1e2d',.012),('1f2c43',.143),('292f3a',.18),('d59567',.616),('e9c499',.854),('a8ceec',.728),('ffc084',1.742),('543d37',.272)])]
stripe=mat('Canvas burgundy','72302c',.591,noise=65)
signred=mat('Ruby fascia','a70821',.36,0,.26)
def roundcorner():
 # The rounded, metal-clad building seen opposite. Pale, solid fins and alternating recessed bays.
 r=5.14;cx=W_EDGE-r-.014;cy=-17.759
 for X,y,w,d in [(cx-25.75,-25.336,51.5,24.71),(W_EDGE-8.35,-28.2,16.66,20.42)]:
  slab(X,y,6.36,w,d,12.74,darkwall)
 post(cx,cy,.066,13.386,r-.062,darkwall,60)
 arc=pi*.5*r
 def P(u,z,D):
  if u<=0:return V((cx+u,cy+r+D,z))
  if u>=arc:return V((cx+r+D,cy+arc-u,z))
  a=u/r;return V((cx+sin(a)*(r+D),cy+cos(a)*(r+D),z))
 def B(u,z,w,h,D,t,m):box(P(u,z,D),(w,t,h),m,(0,0,-min(pi*.5,max(0,u/r))))
 for i in range(-48,26):
  w=arc/8;u=(i+.5)*w
  b=(i%7<2 or -1<=i<9)
  for z,t in [(3.598,.73),(4.342,.734),(5.074,.704),(12.473,.274)]:
   B(u,z,w-.009,t,.084,.167,alum)
  for z in (3.173,5.477,12.752,12.952):
   B(u,z,w+.021,.119,.175,.36,edge)
  if b:
   for k in range(7):
    B(u,5.956+.96*k,w-.013,.948,.119,.231,alum)
   if i%2==0:B(u+w*.5,8.776,.039,6.639,.263,.081,edge)
  else:
   for j in range(3):
    B(u,6.588+j*2.233,w-.044,2.149,.033,.091,smoke)
    B(u,5.501+j*2.233,w-.007,.064,.112,.129,edge)
   B(u+w*.5,8.886,.042,6.821,.171,.102,alum)
  if -2<=i<=10 or i%7==1:
   for k in range(3):B(u,1.169*k+.559,w-.017,1.147 if k<2 else .73,.068,.147,stone)
   if i in [-2,3,8] or i%16==8:
    B(u,2.901,.149,.297,.195,.175,ink)
    B(u,2.753,.128,.012,.194,.119,pearl)
    light('Promenade downlight',P(u,2.721,.237),'ffdb9c',21,.205,P(u,.132,.632))
   continue
  v=rng.choice(indoor[:6])
  B(u,1.643,w-.012,2.96,.003,.082,v if i%5 else smoke)
  B(u-w*.486,1.631,.055,3.099,.153,.147,edge)
  B(u,2.52,w,.05,.135,.148,edge)
  B(u,.324,w,.294,.184,.165,ink)
  for j in range(3):
   B(u,1.036+.391*j,w-.07,.034,.095,.08,railcoat)
   for k in range(5):
    B(u+(k-2)*.182,1.151+.391*j,.119,.164,.083,.06,rng.choice([cream,brass,frame,zinc]))
  B(u,1.357,w,.017,.183,.034,edge)
  B(u,3.146,w,.079,.431,.976,alum)
  B(u,3.13,w,.023,.612,.041,pearl)
  if i%4==3:light('Shop spill',P(u,3.008,.655),'ffe6cb',32,2.24,P(u,0,.83))
 # Return beyond the bend, gaps facing down the street
 for k in range(17):
  slab(cx-1.361-2.721*k,-13.087,13.602,2.697,1.102,1.932,concrete)
  slab(cx-1.361-2.721*k,-12.59,13.902,2.607,.318,.992,smoke)
 for k in range(5):
  B(1.56+.938*k,6.547,.931,.098,.376,.09,alum)
 B(3.451,6.248,2.156,.05,.56,.063,alum)
 finish('Across the street · curved reveals',.004,1)
roundcorner()
from opposite import south
south()

# Small low storefronts flanking the opposite lane. Keep names which cannot be read out of the model.
def cornerShop(x,y,a,w,d,tint):
 R=Euler((0,0,a)).to_matrix()
 def p(x0,y0,z):return R@V((x0,y0,z))+V((x,y,0))
 def B(X,Y,z,W,D,h,m):box(p(X,Y,z),(W,D,h),m,R)
 cut=N_CUT if tint==porcelain else S_CUT
 def side(local):
  r0=a+((pi/2 if tint==porcelain else -pi/2) if local else 0)
  W=(d if local else w)-cut
  def P(U,V,Z):
   if local:return p(w-V,U+cut,Z) if tint==porcelain else p(V,d-U,Z)
   return p(U+(cut if tint!=porcelain else 0),V,Z)
  def S(U,V,Z,WW,L,H,M):box(P(U,V,Z),(WW,L,H),M,(0,0,r0))
  S(W/2,-.121,2.988,W+.331,.236,.823,tint)
  S(W/2,-.298,2.527,W+.544,.147,.11,cream)
  S(W/2,-.242,3.417,W+.437,.166,.086,edge)
  S(W/2,-.18,4.101,W+.496,.236,.048,cable)
  S(W/2,-.286,6.422,W+.718,.528,.067,ink)
  S(W/2,-.319,6.527,W+.786,.56,.201,concrete)
  for j in range(3):
   u=(j+.5)*W/3
   S(u,-.029,1.281,W/3-.231,.137,2.339,shutter if (j==0 or local and j==2) else oldwall)
   S(u,-.127,.199,W/3-.141,.269,.269,concrete)
   S(u-W/6+.065,-.083,1.392,.264,.237,2.754,cream)
   if not (j==0 or local and j==2):
    for k in range(5):S(u+W*(k-2)/17,-.146,1.391,.042,.053,2.231,ink)
    S(u,-.148,2.039,W/3-.081,.08,.05,ink)
    S(u,-.162,1.447,1.096,.028,.076,cream)
    S(u,-.124,.533,W/3-.281,.056,.636,oldwall)
    S(u,-.189,1.387,W/3-.061,.083,1.659,concrete)
   S(u,-.058,5.005,W*.216,.135,1.761,frame)
   for k in (-1,0,1):S(u+k*W*.067,-.142,5.005,W*.062,.025,1.579,rng.choice([smoke,indoor[0],indoor[7],indoor[1]]))
   S(u,-.172,5.382,W*.211,.076,.066,frame)
   S(u,-.163,4.143,W*.237,.262,.097,concrete)
   if j==1:
    S(u+.827,-.354,4.051,.918,.502,.628,alum)
    tube(P(u+.915,-.616,4.068),P(u+.915,-.648,4.068),.25,frame,22)
    for k in range(12):S(u+.827,-.657,3.81+.045*k,.884,.022,.015,edge)
    pipe([P(u+1.328,-.373,3.922),P(u+1.402,-.411,3.774),P(u+1.479,-.195,3.644),P(u+1.479,-.195,.077)],.019,cream,8)
  for z in (3.577,3.61,3.667):
   wire(P(.092,-.211,z),P(W,-.243,z),.041,.017)
  if tint==porcelain:
   for j in range(11):
    S(.16+W/11*j,-.21,3.392,.28,.118,.056,zinc)
  for z in (3.284,3.52):
   wire(P(.172,-.387,z),P(W,-.377,z),.16,.016)
  tube(P(W+.041,-.112,.166),P(W+.041,-.112,6.519),.06,railcoat,12)
 # Chamfered corner, a surviving sign and the illustrated hoarding. July street footage, 02:02.
 north=tint==porcelain
 plan=[(0,0),(w-cut,0),(w,cut),(w,d),(0,d)] if north else [(cut,0),(w,0),(w,d),(0,d),(0,cut)]
 extrude([p(u,v,.019) for u,v in plan],(0,0,6.427),porcelain)
 extrude([p(u,v,6.337) for u,v in plan],(0,0,.225),concrete)
 a0=a+(pi/4 if north else -pi/4)
 mid=p(w-cut/2 if north else cut/2,cut/2,0)
 U=V((cos(a0),sin(a0),0));D=V((-sin(a0),cos(a0),0))
 def F(u,v,z):return mid+U*u+D*v+V((0,0,z))
 def A(u,v,z,wi,th,h,m):box(F(u,v,z),(wi,th,h),m,(0,0,a0))
 W=cut*sqrt(2)
 for z,ofs,th,h,extra,m in [(2.934,.119,.278,1.028,.31,tint),(2.433,.226,.229,.116,.472,edge),(3.463,.192,.177,.138,.381,zinc),(6.46,.202,.501,.19,.596,concrete),(6.56,.223,.574,.076,.604,ink)]:
  A(0,-ofs,z,W+extra,th,h,m)
 A(-.53,-.025,4.324,1.613,.126,1.412,frame)
 A(-.53,-.12,5.106,1.89,.457,.108,concrete)
 for k in (-1,1):
  A(-.53+k*.376,-.091,4.301,.71,.027,1.338,stripe if north else indoor[1])
  for j in range(3):A(-.53+k*(.162+j*.209),-.111,4.303,.016,.018,1.339,railcoat)
  A(-.53,-.117,4.318,1.601,.024,.021,railcoat)
 for i in range(5):
  wire(F(-W*.51,-.361,5.01+.033*i),F(W*.51,-.526,3.702+.036*i),.12+.029*i,.023)
 wire(F(-W*.51,-.34,2.538),F(W*.51,-.349,3.081),.28,.009)
 if north:
  text('東嘉興飲食店',F(-.162,-.295,rise(2.957)),W*.826,.683,oldgold,a0,'simkai.ttf',.091,.004,1.197)
  # Low relief mural of the former shop. Painted stripes, counter, lamp pendants and planter.
  garnet=mat('Mural · lacquered brown','512b23',.57);jade=mat('Mural · painted leaves','488053',.611)
  A(-.13,-.018,1.251,4.426,.021,2.177,porcelain)
  A(-.241,-.032,1.1,3.69,.014,1.751,cream)
  for j in range(47):
   u=(j-23)*.082-.225
   A(u,-.039,2.121,.082,.021,.287,garnet if j%2==0 else cream)
  A(-.24,-.057,1.912,3.86,.016,.077,garnet)
  for i in range(5):
   A(-1.876+i*.133,-.052,1.131,.082,.022,1.357,oldgold)
   A(-1.876+i*.132,-.064,1.355,.067,.015,.648,porcelain)
  for i in range(4):
   A(.472+.131*i,-.038,1.353,.128,.027,.361,oldgold)
   for j in range(2):A(.472+.131*i,-.061,1.281+.145*j,.099,.018,.079,cream)
  A(.294,-.058,.558,2.661,.014,.703,alum)
  A(.296,-.078,.918,2.782,.021,.074,oldgold)
  for i in (-1,1):A(-.231+1.919*i,-.04,1.088,.05,.018,1.747,oldgold)
  for i in range(3):
   xx=[-.94,.467,1.415][i]; r=[.056,.071,.118][i]
   A(xx,-.055,1.756,.019,.017,.197,garnet)
   tube(F(xx,-.059,1.632),F(xx,-.085,1.632),r,signred if i==2 else yellow,14)
  for i in range(-3,4):
   part([F(1.341,-.073,1.043),F(1.34+i*.054,-.075,1.24-.013*i*i),F(1.352+i*.021,-.075,1.063)],[(0,1,2)],jade)
  A(1.348,-.085,1.012,.182,.014,.094,stripe)
  # Corner risers and service wires, on the jamb directly before the first character.
  for k in sides:
   x0=k*(W*.511);f=F(x0,-.58,0)
   post(f.x,f.y,.067,6.081,.072,concrete,8)
   A(x0,-.63,2.233,.354,.252,.432,alum)
   A(x0,-.776,2.233,.345,.034,.422,edge)
   if k<0:
    tube(F(x0,-.608,2.392),F(x0+.824,-.649,4.173),.043,cream,10)
    A(x0+.824,-.684,4.201,.243,.258,.129,cream)
    post(f.x,f.y,.273,1.663,.077,blue,12)
   else:
    for j in range(14):tor(F(x0,-.695,2.994+.021*j),.128+.007*j,.009,cable,15,0)
  # Continue the sign around the corner after closing the high storefront.
  light('Reflected shop sign',F(-1.35,-4.611,4.348),'ffc98c',141,2.48,F(0,0,2.132))
 else:
  # BV1Mm1LzxE1U, 2026-11-28, 13.4 and 16.5 s. The sign reads
  # across the chamfer and the blue road blade is mounted on the return.
  office=mat('Office · anodised edging','e4d4bb',.293,.561)
  cyanleaf=mat('Office · corner flash','5babb8',.562)
  letter=mat('Office · lettering','b63b34',.506)
  panel=mat('Office · vinyl ground','f4f2ee',.543,noise=53)
  A(-.065,-.267,2.934,3.856,.05,.925,panel)
  for d in sides:
   A(-.065,-.303,2.934+.458*d,3.889,.024,.037,office)
   A(-.065+1.898*d,-.296,2.934,.014,.019,.912,office)
   A(-.065+1.752*d,-.295,2.934+d*.413,.343,.004,.081,cyanleaf)
   A(-.065+1.609*d,-.296,2.934+d*.359,.564,.006,.047,blue)
  text('虹口区163街坊一班组',F(-.065,-.306,3.112),2.623,.249,letter,a0,'msyh.ttc',.003,.0002,1.065)
  text('现场办公室',F(-.065,-.306,2.739),1.503,.259,letter,a0,'msyhbd.ttc',.003,.0002,1.107)
  A(0,-.053,1.206,W,.137,2.417,ink)
  frost=mat('Office · cool glazing','afcddd',.234,.153,1.297,coat=.41)
  for k in range(5):
   u=(k-2)*W/5
   A(u,-.139,1.232,W/5-.046,.052,2.209,frost)
   A(u,-.18,.304,W/5-.038,.052,.355,darkwall)
   for g in sides:A(u+g*(W/10-.031),-.178,1.326,.032,.031,2.143,frame)
  for u in [-.577,-.309]:
   tube(F(u,-.269,1.),F(u,-.269,1.378),.015,edge,16)
   for z in (1.048,1.32):tube(F(u,-.269,z),F(u,-.152,z),.011,edge,12)
  light('Office • spill',F(0,-.281,1.68),'c7e4ff',31,(2.296,1.241),F(0,-1.941,0))
  f=F(W/2+.047,-.868,0)
  post(f.x,f.y,.02,2.811,.043,cream)
  roadsign((f.x-.06,f.y,2.804),-pi/2,'哈尔滨路','Haerbin Rd.',[('北','·','N'),('南','·','S')])
  for xx in (-1.551,1.372):
   A(xx,-.414,4.518,.912,.685,.784,alum)
   for j in range(15):A(xx,-.772,4.223+j*.042,.843,.031,.021,edge)
   # The old dark protective cages in front of both A/C units.
   for j in range(11):A(xx+(j-5)*.086,-.829,4.518,.012,.018,.783,railcoat)
   for z in (4.146,4.496,4.894):
    A(xx,-.83,z,.965,.026,.028,railcoat)
    for t in sides:A(xx+t*.47,-.497,z,.026,.672,.024,railcoat)
   for j in sides:
    tube(F(xx+.329*j,-.822,4.031),F(xx+.329*j,0,3.627),.022,edge,6)
    A(xx+.329*j,-.416,4.087,.061,.833,.062,zinc)
 B(w*.271,d*.493,7.12,2.711,3.292,1.241,oldwall)
 B(w*.271,d*.493,7.744,2.935,3.489,.155,zinc)
 side(0);side(1)
 house=finish('东嘉兴饮食店  /  Mural' if north else '对街  /  Corner office',.004,1)
 if north:
  for vert in house.data.vertices:vert.co.z=rise(vert.co.z)
  house.data.update()
  f=F(W/2+.858,-.662,0)
  post(f.x,f.y,.02,3.327,.049,zinc)
  roadsign((f.x,f.y,3.172),pi,'嘉兴路','Jiaxing Rd.',[('东','·','E'),('西','·','W')])
  finish('街沿南指  /  Jiaxing',.002)
cornerShop(EAST,12.611,-pi/2,12.611-N_Y,10.786,porcelain)
cornerShop(SOUTH,S_Y,-pi/2,10.977,12.31,signred)

# Distant housing. The pale masonry and vertical brick-red stripes in views looking east.
riser=[mat('Distant masonry '+str(j),c,.67,0,.11,noise=1.1) for j,c in enumerate(['69778b','a09892','848690','626371','99989b','b3ada3'])]
terrac=mat('Ochre masonry','925747',.61,.0,.1,noise=3)
sand=mat('Cream masonry','aaa299',.657,.0,.175,noise=4)
aptglass=mat('Apartments · unlit panes','304364',.368,.15,.156)
recess=mat('Apartments · recesses','2d3e51',.557,0,.174)
def estate(x,y,w,lvl,angle=0,type=0):
 # Keep the west and north sight lines free for the observed buildings.
 # Generate identical choices for all the other windows and the rest of the set.
 ray=degrees(atan2(y,x))
 visible=not (132<ray<161 or 83<ray<94)
 d=w*.691;R=Euler((0,0,angle)).to_matrix()
 def B(t,u,z,L,T,H,m):
  if visible:box(R@V((t,u,z))+V((x,y,0)),(L,T,H),m,R)
 h=lvl*3.035
 base=rng.choice(riser)
 B(0,0,h*.5,w,d,h,base)
 B(0,0,h+.425,w+.067,d+.139,1.068,sand if type else base)
 B(0,0,h+.994,w+.446,d+.525,.169,base)
 B(0,0,h+1.724,w*.5,d*.641,1.991,base)
 n=6 if type==1 else 5
 for sign in sides:
  if type==1:
   B(sign*w*.347,0,h*.5,1.643,d+.552,h+.328,terrac)
   B(sign*w*.461,0,h*.5,.784,d+.912,h+.998,sand)
   B(sign*w*.372,0,h,3.581,d+.112,3.629,sand)
   B(sign*w*.372,0,h+2.221,2.522,d*.768,1.807,base)
  for t in range(n+1):
   B(w*(t/n-.5)*.97,sign*d*.521,h*.5,.23,.403,h,base if type!=1 else sand)
  for j in range(lvl):
   z=1.958+3.035*j
   B(0,sign*(d*.5+.042),z,w*.97,.151,1.917,recess)
   B(0,sign*(d*.5+.082),z-1.112,w*.999,.355,.163,base)
   for k in range(n):
    if (type==1 and k in [0,n-1]):continue
    m=rng.choice(indoor[3:7]) if rng.random()<.25 else aptglass
    X=w*((k+.5)/n-.5)*.97
    B(X,sign*(d*.5+.129),z,w*.697/n,.064,1.481,m)
    B(X+rng.uniform(-.45,.45),sign*(d*.5+.182),z,.069,.069,1.567,recess)
    if m!=aptglass:
     B(X,sign*(d*.5+.182),z+.267,w*.733/n,.071,.081,recess)
     B(X-.237,sign*(d*.5+.199),z,.047,.058,1.533,recess)
    if type and k in [1,n-2]:
     B(X,sign*(d*.5+.361),z-1.001,w*.958/n,.867,.198,sand)
     B(X,sign*(d*.5+.749),z-.249,w*.969/n,.062,.102,base)
     B(X,sign*(d*.5+.707),z-.661,w*.958/n,.047,.712,recess)
   for t in (-1,0,1):
    B(sign*(w*.5+.059),t*d*.272,z, .171,1.49,1.746,rng.choice(indoor[3:7]) if rng.random()<.15 else aptglass)
    B(sign*(w*.5+.154),t*d*.272,z-.921,.271,1.76,.091,base)
 finish('Hongkou · housing')
for p in [(116,-15,18,18,-pi*.5,1),(118,7,17,19,-pi*.5,1),(95,31,19,12,-1.383,1),
          (-91,-10,17.3,18,1.38,0),(-69,46,16,10,.135,1),(-87,39,17,11,.193,1),
          (-19,94,17,13,0,0),(5,118,19,10,.326,1),(35,126,21,11,.33,1),(37,92,17,7,.42,1),
          (-63,-34,16,12,1.26,1),(-44,-68,19,18,2.72,0),(5,-112,15,15,2.936,1),(32,-96,17,14,2.954,1)]:
 estate(*p)
for k in range(29):
 a=tau*(k+.24)/29;rad=rng.uniform(142,169)
 # Keep the white tower clear of the smaller blocks.
 if hypot(cos(a)*rad+87.48,sin(a)*rad-120.83)<34:rad+=43
 estate(cos(a)*rad,sin(a)*rad,rng.uniform(13,21),rng.randrange(6,14),a-pi/2)
import skyline
skyline.landmarks()
skyline.street_ends()
# Lane extensions with a distant traffic signal at the far junction
for x0,y0,r,n in [(-56.1,-11.761,pi,6),(19.512,65.625,-pi/2,6),(19.512,98.022,-pi/2,5),(54,1.47,-pi/2,4),
                   (32.962,-.362,0,9),(72.2,-12.484,pi,8),(9.255,82.732,pi/2,8),(-28.172,54.831,0,5)]:
 R=Euler((0,0,r)).to_matrix()
 def lane(x,y,z,w,d,h,m):box(V((x0,y0,0))+R@V((x,y,z)),(w,d,h),m,R)
 for j in range(n):
  t=5.4*j
  h=rng.randrange(2,4)*3.105+.584
  lane(t,4,h*.5,5.393,8,h,rng.choice([brick,oldwall,concrete]))
  lane(t,-.157,2.962,5.442,.37,.382,concrete)
  lane(t,-.253,2.358,5.28,.608,.53,rng.choice([stripe,frame,alum]))
  lane(t,-.051,1.286,4.715,.122,2.378,rng.choice([recess,shutter,shutter,indoor[4]]))
  for k in range(7):lane(t+(k-3)*.737,-.192,1.316,.05,.115,2.411,zinc)
  for a in range(int(h/3)-1):
   for s in sides:
    lane(t+s*1.27,-.088,4.72+3.08*a,1.631,.227,1.759,rng.choice(indoor))
    lane(t+s*1.27,-.231,4.72+3.08*a,.045,.067,1.759,zinc)
    lane(t+s*1.27,-.188,3.78+3.08*a,1.743,.426,.135,zinc)
  lane(t,-.053,h-.436,5.445,.405,.224,concrete)
finish('Lane extensions')
for x,y in [(-54.1,-2.141),(13.552,77.125),(66.831,-11.562),(18.191,-57.413)]:
 post(x,y,.041,5.761,.068,edge)
 tube((x,y,5.726),(x+.565,y,6.051),.053,edge)
 tube((x+.565,y,6.051),(x+3.211,y,6.051),.053,edge)
 slab(x+2.761,y,5.611,.428,.497,1.192,ink)
 for t in range(3):tube((x+2.761,y-.221,5.996-.376*t),(x+2.761,y-.277,5.996-.376*t),.136,red if t==0 else ink,12)
 point('Far signal',(x+2.73,y-.51,5.937),'ff3322',9,.19)
 for j in range(7):
  slab(x+.68+j*1.313,y-1.741,-.021,.493,2.612,.008,roadpaint)
finish('Traffic signals in distance')
for j in range(26):
 x=-8.069-j*2.554
 slab(x,-6.974,-.023,1.03,.088,.008,roadpaint)
for j in range(22):
 slab(14.488,33.213+j*2.876,-.023,.068,1.318,.008,roadpaint)
for j in range(16):
 slab(24.67+j*3.621,-7.982,-.023,1.596,.099,.008,roadpaint)
for k in range(5):
 for x,y in [(18.033,11.941+k*18.54),(-10.19-16.21*k,-11.778),(34.789+12.732*k,-13.539)]:
  post(x,y,.006,7.779,.071,edge,10,.047)
  tube((x,y,7.65),(x-.755,y,8.107),.036,edge,9)
  orb((x-.884,y,8.132),(.349,.184,.075),zinc)
  orb((x-.905,y,8.065),(.227,.143,.048),street_lamp)
  light('Jiaxing Rd lamps',(x-.872,y,8.009),'ffc78d',187,.427,(x-.731,y,0))
finish('Lane lighting')
log('Street returns')


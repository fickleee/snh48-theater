"""Harbin Road, looking in. Facing the side facade the café doors are on
the left and lockers on the right. The far wood door is a closed leaf.
BV1xptg6LE5x 9–16, 31–37. BV1VfUAzgE15 8–12. BV1EtULBFEf3 53–59.
"""
from joinery import *
from lobby import acrylic,steel,ash,wood,stucco,cream,pale,softInk,glass,stoneWhite,litwhite
from cafeplan import *
from cafe import matte,brass,soft
from displaycase import cover
from salon import metal,led,shadow,tealexit
F=FLOOR
a,m,b=MOUTH
flint=mat('Recess • grey firestone','9c9994',.53,noise=147)
seal=mat('Glass • aqua edge','83aca7',.178,.271,coat=.369)
casement=mat('Recess • cottage cream','e1d5c9',.711,noise=138)
dark=mat('Thresholds • charcoal stone','34343a',.30,.046,noise=84,coat=.248)
silver=mat('Recess • mirror polish','cdcbc6',.148,.856,coat=.184)
clear=cover('Side doors • polished glass',.038)
casing=mat('Recess • off-white aluminium','d2d4d2',.287,.287,coat=.072)
def reveal():
 x=GLASS
 alcove=17.928
 for i,y in enumerate([a,b]):
  sign=-1 if i==0 else 1
  # Keep a real void in the outside wall: separate reveal and lintel.
  if i==0:
   slab((x+9.2)/2,y-.094,2.162,9.2-x,.161,3.694,casement)
   slab(7.759,y-.012,F+.051,3.046,.009,.102,metal)
  else:
   # On the perpendicular wall the 2025-11 film looks into a narrow
   # reveal. Both jambs, the grey plinth and an upper return are visible.
   for p,q in [(x,6.9),(8.589,9.269)]:
    slab((p+q)/2,b+.06,2.114,q-p,.133,3.628,casement)
    slab((p+q)/2,b-.011,F+.047,q-p,.019,.092,metal)
   for X in (6.836,8.655):
    slab(X,(b+alcove)/2,1.988,.134,alcove-b,3.267,casement)
    slab(X+(.073 if X<7 else -.073),(b+alcove)/2,F+.047,.015,alcove-b,.098,metal)
   for p,q in [(6.79,7.174),(8.259,8.726)]:
    slab((p+q)/2,alcove+.062,2.098,q-p,.13,3.633,casement)
    slab((p+q)/2,alcove-.011,F+.047,q-p,.019,.094,metal)
   slab(7.716,alcove+.066,3.207,1.187,.151,.914,casement)
   slab(7.74,17.377,3.287,1.86,1.246,.342,casement)
   slab(7.74,b+.024,3.314,1.8,.073,.483,casement)
   slab(7.74,17.371,F-.092,1.915,1.247,.133,flint)
   for i in range(3):
    for j in range(2):
     slab(7.185+.562*i,b+.287+.575*j,F-.014,.56,.573,.028,flint)
   post(8.287,17.467,3.098,3.121,.063,steel,24)
   post(8.287,17.467,3.093,3.098,.052,led,22)
   light('Recess wood door',(8.287,17.467,3.082),'fff3df',8.1,.104,(7.978,17.897,1.681))
   slab(8.391,alcove-.018,1.623,.078,.027,.085,metal)
   slab(8.391,alcove-.031,1.624,.071,.012,.071,matte)
   post(8.126,17.746,2.984,3.118,.035,acrylic,24)
   axis_profile((8.126,17.746,3.004),(0,0,-1),[(0,.053),(.012,.057),(.053,.045)],acrylic,24)
   orb((8.126,17.746,2.948),.043,dark,18,12)
  slab(x+.011,y-.251*sign,2.07,.166,.492,3.637,casement)
 slab((x+9.292)/2,12.565,3.579,9.292-x,8.472,.286,casement)
 slab((x+9.214)/2,m-.013,F-.058,9.214-x,8.422,.107,flint)
 for y in (8.408,16.731):
  for lug in range(3):
   slab(9.224+.091*lug,y,.36,.101,.099,.428,steel)
 # Grey tile extends around the street-side intermediate pier.
 for i in range(5):
  for j in range(14):
   u=x+.276+i*.555
   slab(u,8.674+j*.597,F-.013,.552,.594,.026,flint)
 for y0,y1 in ((a,m-.16),(m+.16,b)):
  for step in range(3):
   z=F-.111*(2-step);X=9.993-step*.273
   slab(X,(y0+y1)/2,(.122+z)/2,.279,y1-y0,z-.122,flint)
   for j in range(2):slab(X+.079+j*.032,(y0+y1)/2,z+.001,.011,y1-y0-.027,.0021,metal)
   slab(X+.141,(y0+y1)/2,z-.016,.006,y1-y0-.039,.021,metal)
  slab(9.105,(y0+y1)/2,F-.014,.407,y1-y0,.028,flint)
  slab(9.249,(y0+y1)/2,3.427,.293,y1-y0,.026,steel)
 for Y in [9.438,11.291,13.627,15.392]:
  post(7.691,Y,3.422,3.449,.071,steel,24)
  post(7.691,Y,3.414,3.423,.065,soft,24)
  light('Recess pool',(7.691,Y,3.39),'ffefde',13,.154)
  light('Recess downlight',(8.621,Y,3.191),'f9f1e9',11.2,(2.47,1.632),(6.106,Y,1.93))
 finish('10.16 · 双开间门廊  /  Recess and granite',.0012,2)
 # Viewed in 2025/11 and 2026/08. No suggestion of a space behind.
 for x0 in (7.172,8.256):
  slab(x0,alcove+.012,F+1.152,.048,.138,2.322,dark)
 slab(7.714,alcove+.012,F+2.301,1.12,.138,.063,dark)
 slab(7.714,alcove+.044,F+1.138,1.062,.054,2.274,matte)
 slab(7.839,alcove+.013,F+1.129,.786,.039,2.226,wood)
 slab(7.324,alcove+.004,F+1.129,.245,.046,2.226,shadow)
 for z in [F+.381,F+1.827]:
  tube((7.945,alcove-.01,z),(7.945,alcove-.087,z),.016,matte,18)
 slab(7.945,alcove-.088,F+1.111,.036,.041,1.684,matte)
 tube((8.093,alcove-.008,F+.963),(8.093,alcove-.022,F+.963),.017,silver,21)
 finish('10.17 · 门廊木门  /  Closed wood leaf',.0021,3)['Extent']='Only the publicly visible side. Destination unknown.'
def doors():
 # Vertical paired pulls, top and bottom shoes, 12 mm plate and edge tint.
 # The café pair is shut with the pleats behind it on Aug 30 and Nov 29.
 # In the next opening, one locker-room leaf is open at 00:12 on Aug 30.
 X=GLASS
 for cafe,lo,hi in [(True,9.251,11.635),(False,13.348,15.851)]:
  floor=F if cafe else LOBBY
  ztop=floor+2.341
  cy=(lo+hi)*.5
  for u,v in ([(8.215,lo),(hi,12.414)] if cafe else [(12.414,lo),(hi,b+.021)]):
   slab(X,(u+v)/2,2.009,.184,v-u,3.366,casement)
   slab(X+.098,(u+v)/2,floor+.051,.013,v-u,.103,metal)
  slab(X,cy,ztop+.425,.196,hi-lo,.854,casement)
  for y in (lo,hi):
   slab(X,y,floor+1.178,.206,.051,2.356,metal)
   slab(X+.105,y,floor+1.172,.014,.045,2.332,silver)
  slab(X,cy,ztop,.21,hi-lo+.06,.071,metal)
  slab(X,cy,floor+.004,.379,hi-lo,.014,dark)
  if not cafe:
   # A shallow dark transition over the recessed joint.
   slab(X+.125,cy,floor+.03,.293,hi-lo-.052,.021,dark,(0,-.19,0))
  for i in (0,1):
   h=lo+.036 if not i else hi-.036
   d=1 if not i else -1
   bearing=0 if cafe or not i else 1.44
   l=(hi-lo)*.5-.043
   def P(u,v,z):return X+cos(bearing)*v-d*sin(bearing)*u,h+d*cos(bearing)*u+v*sin(bearing),floor+z
   def block(u,v,z,w,t,r,mat):box(P(u,v,z),(t,w,r),mat,(0,0,bearing))
   block(l*.5,0,1.168,l,.012,2.271,clear)
   for k in [0,l]:
    block(k,0,1.166,.004,.013,2.255,seal)
    for j in (0,1):
     z=.055+2.213*j
     block(.104 if k==0 else l-.097,0,z,.194,.031,.071,silver)
     for s in sides:
      for h1 in [.022,.137]:
       p=P(h1 if k==0 else l-h1,s*.016,z)
       screw(p,(cos(bearing)*s,sin(bearing)*s,0),.004,steel,matte)
   for s in sides:
    for z in [.578,1.798]:
     tube(P(l-.111,s*.006,z),P(l-.111,s*.085,z),.012,silver,20)
     tube(P(l-.111,s*.006,z),P(l-.111,s*.014,z),.023,metal,24)
    tube(P(l-.111,s*.085,.485),P(l-.111,s*.085,1.893),.0147,silver,22)
    for z in [.486,1.891]:tube(P(l-.111,s*.085,z-.002),P(l-.111,s*.085,z+.003),.0156,matte,19)
   post(X,h,floor+.006,floor+.083,.024,silver,24)
   post(X,h,floor+2.296,ztop,.023,silver,24)
   if cafe:
    if not i:text('OPEN',P(l*.469,.0071,1.327),.431,.124,matte,pi/2,'arial.ttf',.0008,.0001)
    if not i:
     block(l*.469,.0066,1.208,.391,.001,.003,matte)
     text('SNH48 COFFEE SHOP',P(l*.469,.0071,1.174),.281,.017,matte,pi/2,'arial.ttf',.0004,.00006)
     block(l*.469,.0066,1.143,.25,.001,.003,matte)
    for k in range(3):
     text('SNH48',P(.207+.351*k,.0074,.896),.149,.038,dark,pi/2+bearing,'arial.ttf',.0004,.00007)
  if cafe:
   # See the green marker above the inside of the blind at 00:18 on Nov 7.
   # Its two arrows are visible over the rail. Do not put it on the street.
   slab(5.931,10.265,3.319,.364,3.843,.27,casement)
   slab(5.732,cy,3.319,.035,.316,.128,matte)
   slab(5.713,cy,3.319,.004,.077,.106,tealexit)
   slab(5.71,cy,3.317,.004,.058,.092,matte)
   # Small pictogram behind the arrows.
   orb((5.706,cy+.008,3.351),.0087,tealexit,12,7)
   for va,vb in [((0,.018),(.012,-.004)),((.008,.001),(-.017,-.028)),((.012,-.004),(.022,-.021)),((.022,-.021),(.023,-.042)),((.006,.014),(-.019,.006)),((.006,.014),(.031,.017))]:
    tube((5.705,cy+va[0],3.319+va[1]),(5.705,cy+vb[0],3.319+vb[1]),.0049,tealexit,9)
   for d in sides:
    slab(5.708,cy+.094*d,3.319,.005,.066,.011,tealexit)
    for v in sides:
     tube((5.708,cy+d*.128,3.319),(5.708,cy+d*.103,3.319+v*.021),.0054,tealexit,10)
   text('SNH48 COFFEE SHOP',(X+.116,cy,ztop+.194),1.625,.138,matte,pi/2,'arial.ttf',.019,.00082,1.053)
  else:
   # BV1xptg6LE5x 32.2–32.9 shows the raised letters, not an exit panel.
   name=text('LOCKER ROOM',(X+.117,cy,ztop+.206),1.393,.145,matte,pi/2,'arial.ttf',.02,.00079,1.044)
   name['Reference']='BV1xptg6LE5x 00:32.20 / BV1VfUAzgE15 00:09.8'
   slab(X+.12,cy,ztop-.001,.041,.574,.043,silver)
   slab(X+.128,cy,ztop-.024,.031,.56,.006,metal)
   for d in sides:orb((X+.142,cy+d*.224,ztop-.009),.0058,matte,10,8)
  finish(('10.18 · 咖啡厅' if cafe else '10.19 · 寄存间')+'玻璃门  /  Street leaves',.00091,2)
def drape():
 # Vertical blinds seen inside and outside on Nov 7 and 29. Actual folds,
 # visible at the underside as well as from the origin of the shot.
 from cafe import surface
 drop=mat('Side lobby • ivory pleats','d9cbbd',.681,noise=187,fabric=.246)
 slab(5.885,10.269,3.176,.091,3.871,.043,acrylic)
 for i in range(2):slab(5.885-.023+i*.046,10.283,3.153,.012,3.862,.009,metal)
 finish("10.20 · 竖帘顶轨  /  Track",.00082,2)
 for side in (0,1):
  n=17 if not side else 12
  y0=8.34 if not side else 12.166
  sense=1 if not side else -1
  for j in range(n):
   y=y0+sense*(j+.5)*(3.82/29)
   post(5.884,y,3.091,3.169,.0043,steel,9)
   tube((5.851,y,3.089),(5.922,y,3.089),.006,acrylic,12)
  rows=[]
  for r in range(24):
   t=r/23
   row=[]
   for j in range(n*6+1):
    u=j/6
    row.append((5.877+.036*cos(tau*u)+.005*sin(pi*u)*t+.008*sin(t*pi),y0+sense*(.046*u+.011*t*sin(3*t+u)),3.095-2.576*t-.005*t*cos(6*u)))
   rows.append(row)
  surface(rows,drop)
  round_path(rows[-1],.0042,drop,7)
  for k in (0,-1):round_path([p[k] for p in rows],.004,drop,7)
  panel=finish('10.20 · 玻璃门内侧竖帘  /  Pleats')
  panel.shape_key_add(name='营业 · 收帘',from_mix=False)
  key=panel.shape_key_add(name='合帘',from_mix=False)
  for vtx in key.data:
   p=vtx.co.copy()
   p.y=y0+(p.y-y0)*(3.82/(.046*29))
   p.x=5.877+(p.x-5.877)*.763
   vtx.co=p
  key.value=1
  panel['Reference']='BV1exm2zZEJ1 00:18 / BV1xptg6LE5x 00:35.3 / BV1VfUAzgE15 00:10.9'
 # Black umbrella-sleeve dispenser, old left / right length symbols.
 x,y=5.635,8.719
 slab(x,y,F+.031,.333,.669,.062,matte)
 slab(x,y,F+.424,.288,.619,.758,matte)
 slab(x,y,F+.75,.302,.631,.021,metal)
 for s in sides:
  for k in sides:slab(x+k*.103,y+s*.151,F+.816,.076,.295,.038,dark)
  for k in (-.129,.129):slab(x,y+s*.151+k,F+.817,.156,.041,.037,dark)
  slab(x,y+s*.151,F+.795,.14,.225,.008,shadow)
  slab(x-.149,y+s*.151,F+.619,.004,.063,.031,metal)
  text('长伞' if s==1 else '短伞',(x-.15,y+s*.151,F+.703),.095,.041,acrylic,-pi/2,'msyhbd.ttc',.001,.0001)
 text('温馨提示',(x-.15,y,F+.465),.167,.031,acrylic,-pi/2,'msyhbd.ttc',.0007,.00005)
 for j in range(4):slab(x-.149,y,F+.433-.017*j,.001,.192-.018*(j%3),.007,metal)
 for a0 in (-.08,.08):
  q=[(x-.149,y+a0+.049*cos(pi*i/18),F+.313+.048*sin(pi*i/18)) for i in range(19)]
  round_path(q,.003,acrylic,7)
  tube((x-.149,y+a0,F+.373),(x-.149,y+a0,F+.202),.003,acrylic,9)
 finish('10.21 · 门槛旁伞袋机  /  Long and short sleeves',.00094,2)
def locker_room():
 # The side entrance appears just above the grey landing in the reverse view.
 # Only the visible bays and free-standing bank are identifiable. Approximate
 # depths and row lengths. Numbers repeat locally rather than imply a count.
 enamel=mat('Lockers • cool enamel','e1e2e2',.327,.15,noise=351,coat=.175)
 fold=mat('Lockers • seams','949494',.39,.347)
 ivory=mat('Lockers • limestone','d6d0c6',.36,.075,noise=117,coat=.194)
 squares=lit('Lockers • diffuser','e6f4ff',5.127)
 L=LOBBY
 slab(2.066,14.572,1.943,.138,4.308,3.245,casement)
 slab(4.047,16.813,1.941,4.124,.136,3.236,casement)
 slab(4.075,14.599,L-.079,4.112,4.41,.123,fold)
 for i in range(6):
  for j in range(7):
   slab(2.405+i*.673,12.711+.629*j,L-.012,.671,.627,.024,ivory)
 # At 00:14 and 00:35 on 30 Aug: fluorescent panels, central slot grille,
 # circular downlights, camera housing. No access to the space above the grid.
 slab(4.142,14.619,3.294,4.31,4.422,.074,fold)
 for i in range(7):
  for j in range(7):
   x,y=2.367+i*.575,12.792+.61*j
   if (i,j) in [(1,1),(1,5),(4,1),(4,5)]:
    slab(x,y,3.247,.566,.602,.038,acrylic)
    slab(x,y,3.226,.532,.564,.008,squares)
    light('Fluorescent panel',(x,y,3.205),'edf6ff',24.7,(.542,.554))
   elif j==3 and i in (2,3,4):
    slab(x,y,3.247,.568,.597,.044,enamel)
    slab(x,y,3.222,.574,.289,.009,dark)
    for k in range(10):slab(x,y-.133+.029*k,3.214,.572,.008,.026,fold)
   else:
    slab(x,y,3.243,.564,.602,.037,acrylic)
    if i in (0,3,5) and j in (2,4):
     post(x,y,3.213,3.226,.084,fold,24)
     post(x,y,3.211,3.214,.078,enamel,24)
 for x,y in ((5.724,16.302),(3.052,12.794)):
  axis_profile((x,y,3.225),(0,0,-1),[(0,.087),(.058,.079),(.073,.063)],acrylic,32)
  orb((x,y,3.151),.057,matte,22,14)
 finish('10.22 · 寄存间  /  Fluorescent grid',.00072,2)
 # The thin blades in the grid run perpendicular to the doorway. In the
 # reverse it is seen almost edge-on. Its lettering is too small to read.
 x,y,z=4.967,14.616,3.056
 for d in (-1,1):
  post(x+d*.124,y,z+.068,3.229,.0031,steel,12)
  post(x+d*.124,y,3.211,3.225,.016,metal,15)
 slab(x,y,z,.344,.022,.144,matte)
 for d in (-1,1):
  slab(x,y+d*.011,z,.318,.002,.12,tealexit)
  for v in (-1,1):tube((x+.121,y+d*.014,z),(x+.092,y+d*.014,z+v*.026),.0068,acrylic,9)
  slab(x+.068,y+d*.014,z,.099,.003,.013,acrylic)
  slab(x-.06,y+d*.014,z,.066,.003,.096,acrylic)
  slab(x-.06,y+d*.016,z-.005,.047,.002,.078,tealexit)
  orb((x-.056,y+d*.019,z+.018),.0087,acrylic,10,7)
  for a,b in [((-.054,.006),(-.067,-.016)),((-.067,-.016),(-.043,-.033)),((-.067,-.016),(-.094,-.032)),((-.058,.004),(-.026,.01)),((-.058,.004),(-.087,.001))]:
   tube((x+a[0],y+.021*d,z+a[1]),(x+b[0],y+.021*d,z+b[1]),.0047,acrylic,8)
 blade=finish('10.22 · 柜顶吊牌  /  Interior blade',.00062,2)
 blade['Reference']='BV1EtULBFEf3 00:57.4 & BV1xptg6LE5x 00:32.4. Position and graphics approximate.'
 glyphs={}
 for k in range(10):
  o=text(str(k),(0,0,0),.0089 if k!=1 else .0059,.0164,acrylic,0,'arialbd.ttf',.00035,.000008)
  glyphs[k]=o
 def digit(k,p,a):
  t=glyphs[k]
  obj0=obj('Enamel · '+str(k),t.data,p)
  obj0.scale=t.scale
  obj0.rotation_euler=(pi/2,0,a)
  obj0.location+=V((cos(a)*t.location.x,sin(a)*t.location.x,t.location.z))
 glow=lit('Luggage • LCD blue white','dbeaff',1.255)
 store=lit('Luggage • display orange','fa6f3d',1.087)
 pickup=lit('Luggage • display azure','259be1',1.009)
 glyph=lit('Luggage • display lettering','ffffff',1.427)
 def lcd(n):
  # 2025 guide at 00:58–01:02. Redrawn at physical dimensions, no timestamp.
  # Angular black bezel over enamel, glass and two inset icons.
  X,Y,Z=P(u,.049,1.412)
  smooth_box((X,Y,Z),(.193,.026,.348),.011,matte,4)
  B(u,.063,1.4,.188,.005,.296,ink)
  B(u,.065,1.389,.133,.004,.222,glow)
  B(u,.062,1.575,.181,.007,.012,enamel)
  for d in [-.013,0,.013]:
   tube(P(u+d,.065,1.539),P(u+d,.067,1.539),.0033,fold,18)
  text('欢迎使用智能储物柜',P(u,.0674,1.46),.079,.008,ink,a,'msyhbd.ttc',.0002,.000006)
  text('GZ001',P(u,.0674,1.449),.018,.0047,ink,a,'arial.ttf',.0002,.000005)
  for j,c in enumerate([store,pickup]):
   z=1.398-j*.066
   B(u,.06766,z,.09,.0009,.056,c)
   B(u-.006,.0684,z+.006,.011,.0007,.024,glyph)
   B(u-.003,.06891,z+.006,.0012,.0002,.006,c)
   sign=-1 if not j else 1
   B(u+.009,.0684,z+.006,.016,.0007,.0042,glyph)
   tip=u+.009+sign*.01
   part([P(h,.0688,H) for h,H in [(tip,z+.006),(tip-.008*sign,z+.013),(tip-.008*sign,z-.001)]],[(0,1,2)],glyph)
   text('存入' if j==0 else '取出',P(u,.0689,z-.018),.015,.0068,glyph,a,'msyhbd.ttc',.00015,.000006)
  # Compact reader and lower slot.
  smooth_box(P(u,.053,1.193),(.044,.035,.054),.009,ink,4)
  B(u,.069,1.184,.015,.004,.002,fold)
  smooth_box(P(u,.056,1.083),(.104,.039,.059),.005,matte,4)
  B(u,.077,1.089,.081,.003,.006,shadow)
 for n,(x0,y,s,count) in enumerate([(5.704,12.982,1,9),(2.38,16.228,-1,9),(4.882,15.034,1,5),(3.206,14.034,-1,5)]):
  a=pi if s==1 else 0
  # u = to R in the picture, v = outwards from the doors.
  def P(u,v,z):return (x0-s*u,y+s*v,L+z)
  def B(u,v,z,w,t,h,m):box(P(u,v,z),(w,t,h),m)
  for i in range(count):
   u=.419*i
   B(u,-.253,1.099,.418,.496,2.192,enamel)
   B(u,-.001,1.098,.412,.018,2.176,fold)
   B(u,.009,.048,.416,.033,.073,enamel)
   B(u,.011,2.149,.417,.032,.085,enamel)
   B(u,-.221,.019,.391,.412,.033,matte)
   if i==1 and n<2:
    # Narrow central service strip and inset latch between 01–06 / 07–12.
    B(u,.026,1.097,.409,.027,2.014,enamel)
    lcd(n)
    tube(P(u-.142,.036,1.49),P(u-.142,.052,1.49),.012,silver,19)
    continue
   for j in range(6):
    z=1.936-j*.336
    if i==6:
     if j%3:continue
     B(u,.027,z-.336,.404,.033,1.002,enamel)
     for v in (-.157,.157):tube(P(u+.143,.043,z-.336+v),P(u+.143,.076,z-.336+v),.008,steel,16)
     tube(P(u+.143,.077,z-.493),P(u+.143,.077,z-.179),.009,silver,18)
     tube(P(u-.142,.044,z-.336),P(u-.142,.054,z-.336),.011,metal,21)
     continue
    B(u,.027,z,.404,.029,.331,enamel)
    B(u-.167,.043,z+.14,.057,.0033,.041,matte)
    number=6*(i-int(i>1 and n<2))+j+1
    for f,k in enumerate(divmod(number,10)):
     digit(k,P(u-.174+.014*f,.04493,z+.14),a)
    for v in (-.113,.113):
     B(u+.201,.041,z+v,.005,.005,.027,steel)
     B(u+.19,.043,z+v,.011,.004,.019,fold)
    B(u-.058,.042,z+.149,.016,.002,.008,metal)
  finish('10.23 · 寄存柜  /  Six-high bank %d'%(n+1),.00096,2)['Accuracy']='Rows and numbering illustrative. Six doors in first bank visible in September.'
 for o in glyphs.values():D.objects.remove(o,do_unlink=True)
 # Slim island end panels, with the narrow line at their median.
 for X in [2.986,5.1]:
  for Y in [14.286,14.78]:
   slab(X,Y,L+1.099,.018,.489,2.19,enamel)
   slab(X,Y,L+.03,.019,.477,.033,fold)
 finish('10.24 · 中列端板  /  Island returns',.0014,2)
def construct():
 reveal()
 doors()
 drape()
 locker_room()

"""Permanent light bridges, pivoting luminaires, paired reflector units.
Linked barrels carry individual editable pan and tilt pivots at the trunnion.
"""
from joinery import *
from hall import pinwhite,bluebeam,purplebeam,ceiling,grip,stainless,lightgold
from rigplan import *
paint=mat('Luminaire · cast black','1c1e22',.356,.206,noise=194)
flank=mat('Luminaire · thermoplastic','26272a',.399,.071,noise=269)
cone=mat('Luminaire · silver cones','958d85',.227,.77,coat=.183)
sleeve=mat('Luminaire · polished lip','686361',.258,.746,noise=115)
ring=mat('Luminaire · hard anodised','383843',.224,.698,coat=.17)
loom=mat('Lighting loom · soft black','1d1c20',.58,noise=165)
red_wire=mat('Lighting loom · safety red','732329',.489,noise=111)
honey=mat('Luminaire · reflector glass','817577',.146,.517,coat=.59)
storm=mat('Luminaire · dichroic','232738',.103,.259,coat=.438,glass=.19)
crown_m=lit('Header PARs','4595ff',8.531)
ladder=lit('Side ladder','3976f3',6.127)
service=lit('Luminaire · LCD','698bf1',.123)
opal=lit('Bridge · frosted globes','dbd4cf',.48)
flat=V((0,-1,0))
up=V((0,0,1))
right=V((1,0,0))
def mount(o,name,p,parent=None,angles=(0,0,0),scale=1):
 a=copy(o,p,angles,name)
 a.scale=(scale,)*3
 if parent:a.parent=parent
 return a
def cable(a,b,c,d,r,m=loom,n=16):
 a,b,c,d=map(V,(a,b,c,d))
 route=[]
 for k in range(n+1):
  t=k/n;q=1-t
  route.append((q*q*q)*a+(3*q*q*t)*b+(3*q*t*t)*c+(t*t*t)*d)
 round_path(route,r,m,8)
def convex(p,r,m,axis=flat):
 # Section measured from the lip. The last few millimetres are a convex lens.
 p=V(p)
 def shape(pairs):return [(a*r,b*r) for a,b in pairs]
 axis_profile(p,axis,shape([(-.576,1.049),(-.099,1.103),(.007,1.079),(.031,.972),(-.018,.883),(-.221,.812)]),ring,32,False)
 axis_profile(p,axis,shape([(-.527,.421),(-.41,.604),(-.156,.842),(-.018,.886)]),cone,32,False)
 axis_profile(p,axis,shape([(-.503,.601),(-.093,.834),(-.028,.842),(.021,.768),(.081,.534),(.109,.255),(.113,.069)]),m,28,True)
def seven(m,tag):
 # Pivot at y=0, lens axis along -Y. A true revolve for the cap, vent rings,
 # front retaining ring and each of the seven optical groups.
 axis_profile((0,0,0),flat,[(-.132,.024),(-.127,.045),(-.112,.071),(-.087,.089),(-.044,.102),(-.032,.103),(.002,.104),(.055,.106),(.119,.111),(.14,.11),(.144,.109)],flank,56)
 for h,r in ((-.038,.104),(-.024,.104),(.063,.107),(.08,.11),(.121,.112)):
  axis_profile((0,0,0),flat,[(h-.002,r-.001),(h,r+.001),(h+.006,r+.001),(h+.008,r-.002)],paint,48,False)
 axis_profile((0,0,0),flat,[(.127,.111),(.13,.114),(.141,.114),(.149,.112),(.152,.108),(.152,.102),(.15,.1),(.145,.098)],ring,64,False)
 tube((0,-.142,0),(0,-.145,0),.1,paint,56)
 for j in range(7):
  u=pi*(j/3+.167)
  r=.0619 if j<6 else 0
  p=(r*cos(u),-.153,r*sin(u))
  convex(p,.0277,m)
  if j<6:screw((.0935*cos(u),-.146,.0935*sin(u)),flat,.0029,sleeve,jet,u)
 # Air vents and cooling rotor at the rear.
 for j in range(27):
  u=tau*j/27
  box((.104*cos(u),-.028,.104*sin(u)),(.006,.042,.008),ink,(0,-u,0))
 tube((0,.121,0),(0,.132,0),.042,paint,28)
 for i in range(-3,4):slab(.0094*i,.133,0,.003,.003,.066*sqrt(1-(i/4)**2),ring)
 for s in sides:
  axis_profile((0,0,0),s*right,[(.09,.038),(.108,.041),(.119,.036),(.133,.03)],paint,32)
 return finish('Barrel · '+tag)
def stirrup():
 for s in sides:
  # Powder-coated U yoke and trunnion cap.
  x=.136*s
  smooth_box((x,.008,.109),(.036,.088,.232),.016,paint,3)
  axis_profile((0,0,0),right*s,[(.117,.034),(.121,.046),(.146,.047),(.153,.043),(.157,.034),(.157,.027),(.155,.023)],flank,32)
  axis_profile((0,0,0),right*s,[(.155,.019),(.157,.018),(.158,.015)],ring,32)
  screw((s*.158,0,0),right*s,.008,sleeve,ink)
  for h in (.055,.143,.185):screw((s*.154,.015,h),right*s,.0033,sleeve,ink)
  for j in range(5):
   slab(s*.1542,.005,.078+j*.008,.001,.056,.003,jet)
 smooth_box((0,.013,.221),(.308,.14,.038),.015,flank)
 axis_profile((0,.012,0),up,[(.239,.092),(.243,.096),(.253,.094),(.257,.079),(.262,.081)],ring,32)
 smooth_box((0,.012,.296),(.31,.197,.074),.012,paint)
 slab(.0,-.087,.293,.109,.004,.045,ring)
 slab(-.015,-.09,.296,.062,.002,.031,jet)
 slab(-.015,-.091,.297,.049,.001,.016,service)
 for j in range(4):
  x,z=.027+(j%2)*.015,.289+(j//2)*.015
  tube((x,-.089,z),(x,-.093,z),.0049,flank,16)
 for j in range(5):
  slab(.095+j*.009,-.087,.295,.004,.002,.037,jet)
 for s in sides:
  # Connection panel, power lock, strain relief, DMX link.
  for j in range(2):
   x=s*(.086+.035*j)
   p=(x,.107,.291)
   axis_profile(p,-flat,[(.0,.013),(.008,.012),(.013,.009),(.022,.006)],ring,16)
  cable((s*.121,.124,.291),(s*.161,.183,.229),(s*.248,.156,.366),(s*.111,.102,.422),.0053)
  slab(.091*s,.007,.338,.04,.089,.011,ring)
  tube((.091*s,.012,.34),(.091*s,.012,.377),.009,ring,12)
  tor((s*.091,.012,.388),.031,.006,sleeve,24,0)
  tube((s*.091,.032,.37),(s*.091,.075,.37),.005,sleeve,10)
 return finish('Trunnion · U stirrup')
def twin():
 # November detail photograph. A pair of sealed beams per box, dark
 # perforated retainer with two asymmetric spring catches on each side.
 smooth_box((0,.119,0),(.338,.237,.18),.008,paint)
 for s in sides:
  x=.078*s
  slab(s*.171,.085,0,.006,.186,.187,sleeve)
  post(s*.128,.141,.086,.133,.007,ring,12)
  slab(x,.003,0,.153,.013,.153,ring)
  axis_profile((x,.001,0),flat,[(-.004,.0735),(.007,.075),(.017,.073),(.019,.069),(.016,.063),(.008,.061),(.002,.058)],cone,40,False)
  axis_profile((x,0,0),flat,[(.002,.062),(.009,.058),(.01,.056),(.006,.054)],ring,40,False)
  convex((x,-.009,0),.061,lightgold)
  for j in (-1,1):
   screw((x+j*.068,-.019,0),flat,.004,sleeve,jet,.37*j)
   for k in range(-9,10):
    dx=k*.00497
    w=sqrt(.049**2-dx**2)
    u=V((.707107,0,.707107*j));v=V((-.707107*j,0,.707107))
    c=V((x,-.0162-j*.00042,0))+u*dx
    tube(c-v*w,c+v*w,.00048,honey,6)
  slab(x,.243,0,.135,.017,.129,flank)
  for i in range(10):slab(x+(i-4.5)*.011,.252,0,.006,.002,.113,ink)
 slab(0,.124,.132,.269,.06,.011,ring)
 return finish('Blind · twin PAR sealed beams')
def strip():
 smooth_box((0,0,0),(.104,.113,.539),.017,flank,4)
 smooth_box((0,-.055,0),(.099,.016,.516),.006,paint,3)
 for i in range(8):
  z=(i-3.5)*.061
  convex((0,-.07,z),.0258,ladder)
  for s in sides:
   screw((s*.038,-.063,z+.024),flat,.0025,ring,ink)
 for s in sides:
  axis_profile((0,0,0),up*s,[(.265,.042),(.27,.039),(.273,.026)],ring,20)
  for j in range(13):
   slab(.052*s,.015,(j-6)*.034,.001,.048,.015,ink)
 smooth_box((0,.062,0),(.094,.049,.12),.015,paint)
 tube((0,.083,0),(0,.129,0),.039,ring,24)
 return finish('Ladder · eight-way strip')
def install_optics():
 base=stirrup()
 tubes={m:seven(m,m.name) for m in [pinwhite,bluebeam,purplebeam,crown_m]}
 def par(c,m,label,k=-1,scale=1,upset=0):
  x,y,z,a,b=c
  # The body tilts without moving the clamp. Yaw is independent.
  hinge=mount(base,label+' · yoke',(x,y,z),angles=(0,0,b),scale=scale)
  o=mount(tubes[m],label+' · glass',(0,0,0),hinge,(a,0,0))
  if k>=0:o['Lamp address']=k
  return o
 for i,x in enumerate(CROWN):
  par(crown(x),crown_m,'台眉 · %02d'%(i+1),i)
 for xs in TRIM:
  for x in xs:
   addr=len(CROWN)+len(BARS)*2+END_LAMPS.index(x) if x in END_LAMPS else -1
   par(crown(x),pinwhite,'台眉 · end',addr)
 # Four compact fixtures drop below the black soffit. The twin reflector
 # cans are set higher, alternating with them in the opening.
 pair=twin()
 for i,x in enumerate(OPTICS):
  par(lower(x),pinwhite,'门楣 · tilt %d'%(i+1),scale=.823)
 for i,x in enumerate(TWINS):
  mount(pair,'门楣 · 双杯 %d'%(i+1),(x,24.283,7.651),angles=(.169,0,0))
 for z,y,h,w in [(7.751,24.294,.047,.091),(7.917,24.467,.071,.058),(7.752,24.937,.034,.031)]:
  slab(.091,y,z,6.302,w,h,paint)
 slab(.116,24.937,7.873,6.388,.114,.546,jet)
 for x in TWINS:
  cable((x,24.53,7.632),(x,24.72,7.598),(x+.082,24.71,7.817),(x+.115,24.895,7.769),.006)
 finish('门楣  /  Lower masking, tray and wiring',.0013)
 slat=strip()
 for s in sides:
  for j,z in enumerate(BARS):
   x,y,_=boom(s,j)
   p=(x,y+.104,z)
   arm=obj('耳光 · ' + ('左' if s<0 else '右')+str(j+1),None,p)
   arm.empty_display_type='CIRCLE';arm.empty_display_size=.099
   o=mount(slat,'耳光  /  eight-way bar',(0,-.107,0),arm)
   o['Lamp address']=len(CROWN)+int(s>0)*len(BARS)+j
   # In the garden cue the two upper sections visibly oppose one another.
   for f,a in [(1,.0),(2041,0),(2044,.824),(2080,.824),(2082,0)]:
    arm.rotation_euler.y=s*(1-2*(j%2))*a
    arm.keyframe_insert(data_path='rotation_euler',index=1,frame=f)
   smooth_box((x,y+.173,z),(.139,.128,.318),.019,flank)
   for k in sides:
    slab(x+k*.061,y+.128,z,.012,.094,.349,ring)
    screw((x+k*.059,y+.079,z+.121),flat,.005,sleeve,ink)
    tube((x+k*.055,y+.214,z),(x+k*.055,y+.323,z),.009,sleeve,12)
   cable((x-.046*s,y+.111,z+.13),(x-.071*s,y+.186,z+.327),(x-.062*s,y+.26,z+.207),(x-.032*s,y+.292,z-.049),.005)
   for i in range(6):
    slab(x+.07*s,y+.153,z+.065-i*.025,.002,.068,.008,ink)
  for j in range(2):
   x=4.216*s+(j-.5)*.099
   tube((x,23.924,5.401),(x,23.924,8.907),.021,paint,16)
   tube((x,23.893,5.421),(x,23.893,8.871),.009,loom,12)
  for z in [5.432,5.854,6.627,7.372,8.166,8.859]:
   slab(s*4.159,23.927,z,.331,.16,.041,paint)
  slab(s*4.211,23.885,5.407,.214,.318,.073,paint)
 finish('台柱  /  Pivot boxes and drop cables')
 # White frosted globes and a shallower row of moving heads are on a
 # different batten. The two views constrain the distance between rows.
 for j,x in enumerate((-6.277,-5.065,-3.761,-2.775,-1.669,-.194,.627,1.962,3.184,4.982,6.002,6.902)):
  a=.792+.08*cos(j*2.423)
  par((x,21.742,9.147,a,-x*.066),[bluebeam,purplebeam][j%2],'二道面光')
 for i,x in enumerate(ORB_X):
  z=8.993-.017*cos(i*2.044)
  globe(x,21.781,z,9.478)
 for x in (-5.553,-3.918,-2.469,-1.946,.046,1.946,3.792,5.918,7.014):
  globe(x,22.556,9.089,9.433)
 finish('悬球  /  Staggered pendant rows')
 # Farther overhead rows. Exact lens orientation beyond the two relay
 # views is interpolated from rake and ceiling clearances.
 for j,(y,z,n) in enumerate(BRIDGES):
  for i in range(n):
   x=(i-(n-1)*.5)*14.32/(n-1)
   a=2.333 if j<2 else 1.344+.172*cos(1.735*i)
   b=-.057*x
   m=([pinwhite,bluebeam][i%2] if j<2 else [purplebeam,bluebeam,bluebeam,pinwhite][(i+2*j)%4])
   par((x,y,z-.534,a,b),m,'面光 · %d.%02d'%(j+1,i+1),scale=1)
   if j==1 and i%2==0:spot('Key',(x,y+.3,z-.756),(x*.77,20.51,5.368),'ffddbe',375,29)
 for x in CROWN[::2]+(END_LAMPS[0],END_LAMPS[-2]):
  a=spot('Backlight',(x,23.247,8.884),(x*.63,19.53,5.369),'689fff' if x<0 else 'b25dff',376,33)
  a.visible_glossy=False
 for o in [pair,slat,base,*tubes.values()]:D.objects.remove(o,do_unlink=True)
def globe(x,y,z,top):
 orb((x,y,z),(.096,.096,.096),opal,24,18)
 axis_profile((x,y,z),up,[(.064,.052),(.096,.044),(.11,.034),(.159,.034),(.166,.019)],paint,24)
 post(x,y,z+.138,top,.0056,loom,9)
 for t in [-.036,.036]:
  slab(x+t,y,top,.013,.035,.074,ring)
 slab(x,y,top-.022,.092,.061,.011,ring)
BRIDGES=((10.01,11.662,9),(14.58,11.594,10),(18.65,10.657,13),(20.448,10.331,15))

def gantry():
 # Four chord welded spans, battens, staggered pin plates and cable looms.
 # Secondary battens terminate at their actual bridge, not at open air.
 for j,(y,z,n) in enumerate(BRIDGES):
  a,b=-8.641,8.641
  for s in sides:
   for t in sides:
    tube((a,y+.146*s,z+.146*t),(b,y+.146*s,z+.146*t),.023,paint,16)
   for k in range(60):
    x=a+k*(b-a)/60;X=x+(b-a)/60
    v=.139*(-1)**k
    tube((x,y+.146*s,z+v),(X,y+.146*s,z-v),.0096,ring,9)
    if k%2==j%2:tube((x,y+v,z+.146*s),(X,y-v,z+.146*s),.0093,paint,8)
    if not k%12:
     for t in sides:
      axis_profile((x,y+.146*s,z+.146*t),right,[(-.061,.026),(-.055,.029),(.059,.029),(.064,.026)],sleeve,14)
      tube((x,y+.146*s-.043,z+.146*t),(x,y+.146*s+.043,z+.146*t),.0052,paint,9)
  tube((a,y+.012,z-.146),(b,y+.012,z-.146),.024,ring,18)
  for k in range(23):
   x=a+k*(b-a)/22
   tube((x,y-.144,z-.146),(x,y+.144,z-.146),.016,paint,12)
  for k in range(7):
   x=a+k*(b-a)/6
   for t in sides:
    post(x,y+.146*t,z+.146,12.22,.011,ring,12)
    axis_profile((x,y+.146*t,z),up,[(.153,.034),(.165,.035),(.18,.031),(.242,.026)],paint,12)
    slab(x,y+.146*t,12.185,.19,.183,.067,stainless)
  for k in range(4):
   pts=[(a+(b-a)*q/137,y+.188+k*.036,z-.077-(.068+.011*k)*sin(q*pi/11+.05*k)**2) for q in range(138)]
   round_path(pts,.016 if k!=3 else .0093,loom if k!=2 else ring,8)
  for k in range(n):
   x=(k-(n-1)*.5)*14.32/(n-1)
   cable((x-.113,y+.102,z-.117),(x-.149,y+.197,z-.433),(x-.45,y+.245,z-.339),(x-.215,y+.23,z-.137),.0086)
   cable((x+.113,y+.102,z-.117),(x+.196,y+.221,z-.231),(x+.298,y+.212,z-.174),(x+.244,y+.211,z-.093),.0056)
  finish('灯桥 %02d  /  Pinned chords, droppers and flex'%(j+1))
 # Two lower lighting galleries. Glimpsed just above the arch fascia.
 for y,z in [(21.755,9.535),(22.556,9.433),(23.548,9.543)]:
  for s in sides:
   tube((-8.457,y+s*.135,z),(8.457,y+s*.135,z),.026,ring,16)
  tube((-8.457,y,z),(8.457,y,z),.024,paint,18)
  for i in range(-13,14):
   x=i*.64
   tube((x,y-.14,z),(x,y+.14,z),.017,ring,12)
   if i%3==0:
    post(x,y,z,12.22,.019,paint,14)
    slab(x,y,12.178,.141,.166,.121,stainless)
    slab(x,y,z+.019,.097,.314,.024,ring)
  for i in range(4):
   round_path([(-8.437+q*.13,y+.179+i*.027,z+.057-.077*sin(.56*q+.021*i)**2) for q in range(131)],.0112,loom,9)
  for i in range(-12,13):
   x=.674*i
   cable((x-.247,y+.218,z-.024),(x-.071,y+.227,z-.214),(x+.079,y+.221,z-.283),(x+.234,y+.212,z+.055),.007,loom if i%7 else red_wire)
  slab(0,y+.124,z+.155,16.816,.381,.087,jet)
  finish('顶光排  /  Lower batten · %.2f'%y)
 for y in (5.732,8.328,12.56,16.38,20.448,24.276):
  slab(0,y,11.966,17.81,.529,.53,jet)
  for x in (-6.49,-3.17,0,3.17,6.49):
   axis_profile((x,y,11.716),-up,[(0,.123),(.01,.123),(.019,.111),(.096,.108),(.109,.118),(.113,.119),(.119,.114),(.119,.092)],stainless,32,False)
   tube((x,y,11.61),(x,y,11.604),.091,ceiling,32)
   for s in sides:
    screw((x+.099*s,y,11.596),-up,.0041,ring,ink)
   if y<19:light('House practical',(x,y,11.55),'ffe6ca',28,.348)
 for j in range(16):
  x=(j-7.5)*1.067
  tube((x,4.01,12.04),(x,26.25,12.04),.032,ink,12)
 for x in [-6.891,-2.318,2.318,6.891]:
  for j in range(8):
   Y=6.415+2.372*j
   for s in sides:
    slab(x+s*.162,Y,12.133,.029,2.372,.136,paint)
    tube((x+s*.067,Y-1.182,12.124),(x+s*.067,Y+1.194,12.124),.042,loom)
    tube((x+s*.014,Y-1.182,12.124),(x+s*.014,Y+1.194,12.124),.018,red_wire if x<0 else loom)
   for h in range(13):slab(x,Y+(h-6)*.17,12.073,.329,.046,.013,ring)
 finish('供电及音视频线槽  /  Service ladders')
def valance():
 # Straight dark apron visible between the auditorium ceiling and the bank
 # of moving heads. See BV1yfEW6REpT at 8.63 s and BV1nayLzkEhA P15 1723 s.
 # Standoff and seam spacing are inferred. Keep the moving yokes unobstructed.
 paintwork=mat('Lighting bridge · charcoal plaster','535354',.693,noise=41)
 seam=mat('Valance · graphite reveal','292a2d',.64,noise=64)
 Y=14.083;low=10.055;high=12.236
 slab(0,Y+.145,(low+high)/2,17.873,.248,high-low,jet)
 slab(0,Y+.093,low+.032,17.86,.265,.069,seam)
 for i in range(9):
  x=(i-4)*1.982
  slab(x,Y+.012,(low+high)/2+.039,1.979,.026,high-low-.064,paintwork)
 finish('灯桥前沿  /  Pelmet',.002,2)
 # Pools are brightest on the wall at the top, with reflected light on the
 # ceiling between the recessed fixtures. These turn off with house lighting.
 for x in (-6.49,-3.17,0,3.17,6.49):
  o=spot('Valance wash',(x,12.589,11.497),(x,Y,11.108),'fff3e5',108,101,.97)
  o.visible_glossy=False
  o=light('Ceiling return',(x,11.949,10.726),'ffeeda',11,1.73,(x,11.207,12.28))
  o.visible_glossy=False
def install():
 valance()
 install_optics()
 gantry()
 log('Fixed lighting bridges')

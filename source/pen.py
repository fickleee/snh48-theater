"""Standing zone, three broadcast cameras and two stage-facing cue monitors."""
from joinery import *
from stageplan import F,edge,balustrade,stand_y,direction,TRIPOD_X,TRIPOD_Y,TRIPOD_Z
from terrace import finishcoat as black,fix,pad,ferrule
from hall import grip,trim,nosing,ivory
from prints import print_panel,pixels

def rail():
 # Short straight sections and bolted flanges at the outer corners.
 start=1.19;stop=7.71
 def upright(x,y):
  axis_profile((x,y,F),(0,0,1),[(0,.077),(.008,.077),(.014,.073),(.018,.062),(.021,.04),(.029,.032),(.147,.032),(.858,.032),(.873,.035),(.967,.036),(1.069,.036)],black,32)
  tor((x,y,F+.024),.038,.004,grip,24)
  tor((x,y,F+.957),.0367,.0028,fix,24)
  for k in range(4):
   a=k*tau/4+.413
   px=x+.061*cos(a);py=y+.061*sin(a)
   post(px,py,F+.012,F+.015,.009,fix,16)
   post(px,py,F+.015,F+.023,.0067,grip,6)
 for s in sides:
  xt=[s*(start+(stop-start)*j/74) for j in range(75)]
  for z,r,m in ((.211,.018,black),(.69,.021,black),(1.071,.038,pad)):
   round_path([(x,edge(x),F+z) for x in xt],r,m,22)
   # Curved handrail on the audience side of the three central chairs.
   pts=[(s*start,edge(start),F+z),(s*start,16.574,F+z),(s*start,16.114,F+z),(s*start,15.653,F+z),(s*start,balustrade(start)+.084,F+z)]
   round_path(pts,r,m,20)
  for k in range(9):
   x=s*(start+(stop-start)*k/8);y=edge(x)
   upright(x,y)
   tangent=V((1,tan(direction(edge,x)),0)).normalized()
   axis_profile((x,y,F+1.071),tangent,[(-.022,.0381),(-.021,.04),(.021,.04),(.022,.0381)],ferrule,28,False)
  for yy in (16.115,balustrade(start)+.153):
   upright(s*start,yy)
  for j,count in enumerate((12,10,10,10,8)):
   for i in range(count):
    x=s*(1.48+(i+(12-count)//2)*.54)
    y=stand_y(x,j)
    # Small printed tabs, scaled down from the rail numbers, on the pit floor.
    a=direction(edge,x)
    slab(x,y,F+.00075,.152,.039,.0014,nosing if j==0 else trim,(0,0,a))
 for i in range(24):
  x=(-1 if i%2 else 1)*(1.48+(i//2)*.54);y=edge(x);a=direction(edge,x)
  d=V((sin(a),-cos(a),0));t=V((cos(a),sin(a),0))
  p=V((x,y,F+1.036))
  box(p+d*.036,(.119,.018,.062),black,(0,0,a))
  box(p+d*.046,(.11,.004,.056),grip,(0,0,a))
  for s in sides:screw(p+d*.048+t*.049*s,d,.003,fix,black,i/8)
  text(str(i+1),p+d*.049,.022 if i<9 else .049,.033,ivory,a,'ARIALNB.TTF',.0008,0)
 finish('Standing pen · 24 rail marks and 76 places')
def rules():
 # Keep the blurred, untranscribed body in its original photographed UV.
 # The heading and the bracket are separate from it.
 steel=mat('Placard · folded channel','d1ccc3',.296,.784)
 board=mat('Placard · acrylic','e5e4e3',.358,noise=162,coat=.641)
 edgeInk=mat('Placard · carbon ink','363642',.54)
 x=8.728;y=17.519;z=7.429
 a=-pi/2
 p=V((x,y,z));t=.239
 d=V((-cos(t),0,-sin(t)));h=V((-sin(t),0,cos(t)))
 # Lean over the lower aisle, suspended from an aluminium channel.
 box(p,(.63,.009,.443),board,(t,0,a))
 for u in sides:
  y0=y+.188*u
  v=V((x,y0,z))+h*.222
  tube(v+V((0,0,.028)),(8.85,y0,z+.278),.0053,steel,12)
  box(v+V((0,0,.009)),(.023,.031,.039),steel)
  tube((8.842,y0,z+.278),(8.862,y0,z+.278),.016,black,16)
  screw(v+d*.013,d,.005,steel,black)
 q=p+h*.154+d*.00497
 txt=text('站区规则',q,.243,.061,edgeInk,a,'simhei.ttf',.00031,0,1.12)
 txt.rotation_euler.x+=t
 print_panel('站区 · 11月22日 NII 逆角',p+d*.00494-h*.046,.627,.328,'BV1nayLzkEhAp15-1776.4.jpg',a,0,pixels(852,480,(145,162),(261,171),(276,108),(162,100)),t)
 finish('站区 · under-slung notice',.001,2)
def broadcast():
 # Three units only. No private hand-held camera is part of the permanent set.
 optical=mat('Optical · front element','554074',.052,.616,coat=.861)
 rubberknurl=mat('Focus ring · rubber','222127',.582,noise=318)
 alloy=mat('Viewfinder · oxide','35323a',.418,.561,noise=137)
 whitecap=mat('Viewfinder · diffuser','dddde3',.372,noise=62,fabric=.22)
 readout=lit('Viewfinder · tally','e72a26',1.338)
 lcd=mat('Viewfinder · reflected screen','59677e',.16,.41,.192,coat=.36)
 for code in (-1,1,0):
  s=code or 1
  X=code*TRIPOD_X
  if not code:
   # A compact head straddles the back rail; it does not hang in the
   # cross-aisle. The clip shows a round front glass and an elevated red tally.
   # The bracket and the rear of the camera are not visible in the source.
   Y=15.128;B=6.836
   for x in (-.071,.071):
    slab(x,15.035,6.711,.021,.137,.093,alloy)
    tube((x,14.966,6.725),(x,15.112,6.725),.008,fix,12)
    beam((x,15.035,6.692),(x,15.167,6.724),.015,.012,grip)
    for y in (14.981,15.085):post(x,y,6.745,6.757,.0087,fix,6)
   smooth_box((0,15.109,6.731),(.197,.226,.021),.004,black)
   axis_profile((0,Y,B),(0,0,1),[(-.099,.056),(-.091,.058),(-.082,.051),(-.073,.051)],grip,22)
   smooth_box((0,Y-.027,B),(.178,.171,.148),.012,black,4)
   smooth_box((0,Y-.126,B),(.144,.047,.129),.005,rubberknurl,3)
   for j in sides:
    for k in range(9):
     slab(j*.09,Y-.091+.008*k,B+.016,.003,.004,.062,alloy)
    slab(j*.079,Y+.046,B,.021,.029,.132,alloy)
    screw((j*.079,Y+.064,B-.051),(0,1,0),.004,fix,grip)
    screw((j*.079,Y+.064,B+.051),(0,1,0),.004,fix,grip)
   p=V((0,Y,B));d=V((0,1,0))
   axis_profile(p,d,[(.038,.059),(.052,.069),(.076,.069),(.081,.065),(.116,.069),(.119,.072),(.141,.072),(.143,.064),(.14,.058),(.121,.055)],rubberknurl,54,False)
   for k in range(7):
    a=.081+k*.0046
    axis_profile(p,d,[(a,.066),(a+.001,.069),(a+.0025,.069),(a+.003,.066)],alloy,48,False)
   tor((0,Y+.139,B),.056,.0015,fix,56,1)
   axis_profile(p,d,[(.121,.056),(.134,.048),(.137,.035),(.14,.023),(.141,.011),(.1412,.001)],optical,56)
   post(0,Y-.009,B+.067,B+.164,.015,grip,16)
   smooth_box((0,Y+.001,B+.122),(.066,.073,.028),.005,alloy,3)
   slab(0,Y+.039,B+.122,.032,.002,.006,whitecap)
   smooth_box((0,Y+.013,B+.176),(.067,.084,.049),.009,readout,4)
   tube((-.052,Y-.042,B+.071),(-.093,Y+.032,B+.142),.014,grip,20)
   tube((-.091,Y+.031,B+.144),(-.091,Y+.099,B+.144),.019,alloy,18)
   tor((-.091,Y+.1,B+.144),.018,.002,fix,24,1)
   round_path([(.049,Y-.137,B-.014),(.104,14.981,B-.029),(.108,14.961,B-.088),(.117,14.963,B-.193),(.109,15.034,6.491),(.114,15.098,6.113)],.005,jet,11)
   o=finish('House cameras · C · centre barrel, tally, mount and signal line')
   o['Mount']='Rail clamp inferred. Centre glass and red tally from 5351764896186410, 7.40 s.'
   continue
  Y=TRIPOD_Y;B=TRIPOD_Z
  # Telescoping twin sticks and turn latches.
  for j in range(3):
   a=tau*j/3+.18*s
   base=V((X+.427*cos(a),Y+.462*sin(a),F))
   neck=V((X+.071*cos(a),Y+.079*sin(a),B-.277))
   side=V((-sin(a),cos(a),0))
   direction=(neck-base).normalized()
   axis_profile(base,(0,0,1),[(.001,.034),(.014,.035),(.024,.028),(.041,.021)],rubber,16)
   orb(base+V((0,0,.041)),.021,fix,16)
   tube(base+direction*.04,base.lerp(neck,.627),.018,grip,16)
   for k in sides:
    offset=side*k
    tube(base.lerp(neck,.513)+offset*.018,neck+offset*.026,.0148,black,16)
    tube(base.lerp(neck,.538)+offset*.016,base.lerp(neck,.572)+offset*.017,.018,alloy,16)
    tube(base.lerp(neck,.49)+offset*.013,base.lerp(neck,.519)+offset*.018,.021,grip,12)
   tube(neck-side*.049,neck+side*.049,.021,black,16)
   a0=base.lerp(neck,.543)
   tube(a0-side*.054,a0+side*.054,.0125,alloy,18)
   tube(a0+side*.053,a0+side*.064,.0098,fix,6)
   beam(a0+side*.06,a0+side*.071+direction*.072,.015,.013,rubber)
   u=base.lerp(neck,.222)
   tube(u,(X,Y,F+.463),.011,alloy,12)
   axis_profile(u,direction,[(-.019,.019),(0,.022),(.021,.021)],black,16)
  post(X,Y,F+.441,F+.488,.031,rubber,18)
  # Pan head and cheese plate.
  axis_profile((X,Y,B),(0,0,1),[(-.36,.026),(-.324,.032),(-.304,.064),(-.285,.091),(-.261,.092),(-.258,.084),(-.231,.082),(-.211,.096),(-.193,.093),(-.151,.064),(-.124,.06)],black,44)
  tor((X,Y,B-.259),.086,.0027,fix,36)
  tube((X-.077,Y,B-.161),(X+.08,Y,B-.161),.053,alloy,32)
  for j in sides:
   tube((X+j*.079,Y,B-.165),(X+j*.092,Y,B-.165),.036,rubberknurl,24)
   tube((X+j*.092,Y,B-.165),(X+j*.098,Y,B-.165),.008,fix,6)
   d=V((j*.186,-.637,-.267))
   p=V((X+j*.082,Y-.018,B-.164))
   tube(p,p+d*.673,.012,alloy,14)
   tube(p+d*.638,p+d*.867,.018,rubber,14)
   for k in range(8):
    tube(p+d*(.653+.026*k),p+d*(.659+.026*k),.0198,rubberknurl,16)
   orb(p+d*.867,(.017,.018,.016),rubberknurl,16)
  slab(X,Y,B-.1,.144,.328,.027,alloy)
  # Three-part camera case and stepped battery. A top shoe supports the finder.
  smooth_box((X,Y-.039,B),(.179,.31,.174),.012,black,4)
  smooth_box((X,Y-.233,B-.012),(.15,.101,.161),.008,rubberknurl,4)
  smooth_box((X,Y-.295,B-.014),(.138,.043,.149),.006,alloy,3)
  for j in sides:
   slab(X+j*.091,Y-.038,B+.017,.011,.224,.099,grip)
   for k in range(12):
    slab(X+j*.097,Y-.129+k*.009,B+.027,.004,.0048,.044,jet)
   for k in range(5):
    tube((X+.097*j,Y+.024-k*.016,B+.039),(X+.104*j,Y+.024-k*.016,B+.039),.0048,fix if k==1 else rubber,12)
   for k in range(3):
    tube((X+j*.092,Y-.151+k*.037,B-.047),(X+j*.103,Y-.151+k*.037,B-.047),.015,black,16)
    tube((X+j*.102,Y-.151+k*.037,B-.047),(X+j*.105,Y-.151+k*.037,B-.047),.009,alloy,16)
  p=V((X,Y,B));d=V((0,1,0))
  axis_profile(p,d,[(.086,.053),(.116,.063),(.12,.064),(.123,.059),(.184,.059),(.195,.064),(.234,.065),(.238,.061),(.274,.06),(.302,.069),(.316,.067),(.316,.061),(.287,.052)],black,52)
  for a,n,r in [(.117,5,.063),(.15,7,.062),(.195,6,.066),(.241,7,.062),(.287,4,.069)]:
   for k in range(n):
    u=a+.0046*k
    axis_profile(p,d,[(u,r-.004),(u+.00063,r),(u+.00281,r),(u+.00359,r-.003)],rubberknurl,40,False)
  axis_profile(p,d,[(.288,.052),(.302,.049),(.307,.037),(.309,.024),(.311,.016),(.3111,.003)],optical,48)
  for j in sides:
   slab(X+j*.091,Y+.32,B,.005,.116,.146,black)
   slab(X,Y+.324,B+.073*j,.184,.118,.005,black)
  # Handle with a white diffuser shoe and swing-out EVF.
  round_path([(X,Y-.142,B+.072),(X,Y-.127,B+.113),(X,Y-.108,B+.132),(X,Y-.079,B+.143),(X,Y+.173,B+.143)],.014,black,18)
  smooth_box((X,Y+.117,B+.143),(.075,.134,.046),.006,black)
  slab(X,Y+.185,B+.141,.036,.004,.011,readout)
  tube((X,Y+.109,B+.145),(X-s*.129,Y+.109,B+.145),.014,grip,16)
  smooth_box((X-s*.126,Y+.105,B+.151),(.143,.051,.086),.006,black)
  orb((X,Y+.127,B+.184),(.049,.064,.024),whitecap,24,10)
  for j in sides:
   slab(X-s*.126,Y+.106+j*.026,B+.152,.113,.003,.062,lcd)
   for k in range(4):
    slab(X-s*.169+k*.006,Y+.106+j*.028,B+.129,.004,.001,.009,readout if k==3 else whitecap)
  # Umbilical down the inside leg, relieved near the socket and tied back.
  for j in range(2):
   x0=X+s*(.069+j*.026)
   h=B-.023*j
   axis_profile((x0,Y-.179,h),(0,-1,0),[(.025,.015),(.043,.015),(.06,.012),(.084,.009)],fix,16)
   pts=[(x0,Y-.258,h),(x0+s*.048,Y-.358,h-.018),(X+s*.19,Y-.39,h-.105),(X+s*.205,Y-.36,h-.246),(X+s*.169,Y-.226,h-.374),(X+s*.143,Y-.127,h-.432)]
   pts.extend([(X+s*(.143+.142*k/14),Y-.127-.118*k/14,h-.432-(h-F-.498)*k/14) for k in range(1,15)])
   pts.extend([(X+s*.313,Y-.275,F+.033),(X+s*.38,Y-.34,F+.011),(X+s*.638,Y-.401,F+.011)])
   for k in range(95):
    t=k/94*tau*2
    pts.append((X+s*(.686+.235*sin(t)),Y-.569+.16*cos(t),F+.009+.00183*t+.003*j))
   pts.extend([(s*(2.44+k*.129),balustrade(s*(2.44+k*.129))+.127+.037*cos(k*.547)+.02*j,F+.008) for k in range(41)])
   round_path(pts,.0056 if j else .0073,jet,9)
  o=finish('House cameras · '+('L' if s<0 else 'R')+' · carbon sticks, fluid head, optics, finder and umbilical')
  # November NII height by default. An alternate, lower position for the
  # two side cameras in the October clip is available as a shape key.
  o['Alt. rig reference']='5351764896186410 · 7.40 s'
  o.shape_key_add(name='11.22  /  NII',from_mix=False)
  alt=o.shape_key_add(name='10.08  /  Weibo',from_mix=False)
  z=6.561-.0214*s
  for p in alt.data:
   t=min(1.,max(0.,(p.co.z-F-.492)/(B-F-.952)))
   p.co.z+=(z-B)*t
  alt.value=0.

def prompters():
 # From the stage, the three black chairs sit below two independent monitors.
 # Their faces are idle during the song. The wording in the birthday clip
 # was a cue for that event only, not a title to bake into the November set.
 steel=mat('Cue rack · black anodised','28282d',.362,.63,noise=39)
 poly=mat('Cue monitor · moulded plastic','19191e',.434,noise=237)
 fabric=mat('Cue rack · charcoal scrim','27262c',.798,noise=291,fabric=.094)
 lcd=mat('Cue monitor · blank signal','484e6e',.293,.179,.118,coat=.231)
 diode=lit('Cue monitor · standby','84cb9c',.538)
 white=mat('Cue placard · rear laminate','898892',.58)
 tube((-1.19,15.662,5.561),(1.19,15.662,5.561),.036,pad,28)
 tube((-1.19,15.662,5.269),(1.19,15.662,5.269),.021,black,18)
 for s in sides:
  for h in (5.269,5.561):
   tube((s*1.19,15.598,h),(s*1.19,15.726,h),.041,ferrule,18)
  post(s*1.16,15.519,F+.012,6.094,.027,steel,24)
  smooth_box((s*1.16,15.468,F+.013),(.095,.348,.024),.008,steel)
  beam((s*1.16,15.52,5.444),(s*1.16,15.14,5.86),.034,.032,steel)
  for h in (F+.046,5.61,6.058):tor((s*1.16,15.519,h),.029,.0024,grip,24)
 for h in (5.586,6.085):
  tube((-1.168,15.488,h),(1.168,15.488,h),.02,steel,24)
 smooth_box((0,15.52,5.834),(2.394,.046,.515),.007,fabric,3)
 for y in (15.491,15.548):
  slab(0,y,6.072,2.383,.003,.012,steel)
 smooth_box((0,15.112,6.329),(2.062,.023,.429),.006,white)
 for s in sides:
  for i in range(4):
   z=5.656+i*.122
   screw((1.164*s,15.544,z),(0,1,0),.003,grip,black,.378*i)
  tube((s*.915,15.093,6.039),(s*.915,15.093,6.681),.013,steel,14)
  tube((s*.915,15.034,6.661),(s*.915,15.12,6.661),.014,steel,14)
 finish('提词器  /  下挡板与超 V 区后横杆',.0012,2)
 for s in sides:
  # +Y faces the stage. The screen is leaned back slightly.
  root=obj('返看屏  /  '+('左' if s>0 else '右'),None,(s*.761,15.443,6.301))
  root.rotation_euler.x=.127
  root['Field of view']='SNH48-柏欣妤 2026-10-08 7.40s. Approximate supports.'
  def done(n):
   o=finish(n);o.parent=root
  smooth_box((0,-.019,0),(.836,.042,.416),.0067,poly,4)
  smooth_box((0,-.056,0),(.58,.049,.316),.015,steel,3)
  for side in sides:
   for i in range(22):
    x=(.069+i*.0091)*side
    slab(x,-.081,.092,.004,.003,.068,rubber)
   for z in (-.087,.087):
    screw((side*.115,-.083,z),(0,-1,0),.0041,fix,grip,.031*z)
   smooth_box((side*.399,-.042,-.157),(.029,.062,.12),.006,steel)
   tube((side*.403,-.047,-.166),(side*.428,-.047,-.166),.011,fix,14)
  for z in (-.201,.201):slab(0,.0006,z,.824,.005,.009,steel)
  slab(0,.0018,0,.798,.0026,.376,lcd)
  tube((-.37,.002,-.198),(-.37,.004,-.198),.0022,diode,12)
  for k in range(3):
   tube((-.184+.04*k,-.076,-.089),(-.184+.04*k,-.118,-.089),.0096,steel,12)
  for k in (0,1):
   x=-.184+.04*k
   round_path([(x,-.117,-.089),(x,-.144,-.093),(x+.005,-.151,-.122),(x-.007,-.152,-.167),(x+.014,-.18,-.227),(x+.025,-.159,-.257),(x+.04,-.057,-.278)],.0044,jet,9)
  done('提词器  /  '+('左' if s>0 else '右')+' · LCD, latch and patch leads')
  slab(s*.761,15.421,6.084,.815,.156,.028,steel)
  for t in sides:
   beam((s*.761+t*.392,15.344,6.103),(s*.761+t*.392,15.39,6.158),.015,.014,black)
  finish('提词器  /  Tilt support',.003,2)

def install():
 rail()
 prompters()
 rules()
 broadcast()

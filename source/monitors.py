"""Three pairs of flat black wedges along the apron. Two share one shell,
the central pair are a little longer. The cutouts, wiring and electronics
are inferred and can be repositioned with their cabinets in Blender.
"""
from joinery import *
from stageplan import F,Z,apron,direction
from punch import grille
finishcoat=mat('Monitor · sprayed ply','1b1b1d',.523,.064,noise=249)
metal=mat('Monitor · graphite powdercoat','29272b',.383,.643,noise=238)
satin=mat('Monitor · rolled edge','3c393c',.316,.586,noise=147,coat=.111)
cap=mat('Monitor · edge buff','5e5957',.325,.72,noise=277)
scrim=mat('Monitor · fabric backing','101013',.804,noise=223,fabric=.176)
pulp=mat('Monitor · cone','2b2928',.69,noise=208)
backlit=mat('Loom · blue connector','254473',.471,.112)
gaffer=mat('Cable · charcoal cloth tape','252326',.692,noise=258)
tape=mat('Cable · ivory id tape','c4bdab',.601)
def speaker(p,d,r):
 # Conical paper cones, domed dust caps, rubber suspension and flange.
 axis_profile(p,d,[(-.073,r*.16),(-.061,r*.33),(-.043,r*.52),(-.031,r*.68),(-.021,r*.75),(-.013,r*.84)],pulp,56)
 axis_profile(p,d,[(-.045,r*.314),(-.03,r*.229),(-.023,r*.161),(-.021,r*.095),(-.019,r*.002)],rubber,36)
 axis_profile(p,d,[(-.014,r*.781),(-.007,r*.819),(-.005,r*.854),(-.007,r*.901),(-.009,r*.921),(-.015,r*.942)],rubber,60,False)
 axis_profile(p,d,[(-.023,r*.972),(-.014,r),(-.01,r),(-.008,r*.978),(-.01,r*.936)],metal,64,False)
 for j in range(8):
  a=tau*j/8
  pos=p+V((cos(a),sin(a)*d.z,-sin(a)*d.y))*r*.962-d*.01
  screw(pos,d,.00396,cap,jet,a,False)
def shell():
 w=.866
 outlines=[(-.194,.02),(.206,.02),(.216,.036),(.216,.097),(.169,.129),(-.151,.344),(-.202,.341),(-.218,.318),(-.218,.059)]
 # Closed cheek plates, skid feet, inset grip and bolts.
 for t in sides:
  extrude([(t*(w*.5-.021),y,z) for y,z in outlines],(.022*t,0,0),finishcoat)
  for j in sides:
   smooth_box((.369*t,.146*j,.021),(.063,.049,.042),.009,rubber,3)
  p=V((t*.435,-.045,.146));d=V((t,0,0))
  smooth_box(p,(.004,.148,.076),.002,metal,3)
  box(p+d*.003,(.001,.116,.056),jet)
  tube(p+V((0,-.062,0))+d*.012,p+V((0,.061,0))+d*.012,.011,rubber,20)
  for j in sides:
   box(p+V((0,j*.062,0))+d*.011,(.023,.012,.034),metal)
   for s in sides:
    screw(p+V((0,j*.064,s*.032))+d*.002,d,.0036,cap,jet,.479*t*j)
  for y,z in [(-.171,.299),(-.18,.071),(.171,.062)]:
   screw((t*.434,y,z),d,.0041,satin,jet)
 for j in sides:
  for v in (0,1):
   z=.058 if v==0 else .308
   smooth_box((j*.404,-.209,z),(.065,.024,.049),.008,metal,3)
   screw((j*.384,-.221,z),(0,-1,0),.0041,cap,jet)
   screw((j*.424,-.221,z),(0,-1,0),.0041,cap,jet)
 slab(0,-.204,.175,.835,.029,.261,finishcoat)
 slab(0,.199,.069,.833,.034,.081,finishcoat)
 base=mat('Monitor · unlit interior','0b0a0d')
 slab(0,0,.046,.833,.421,.051,base)
 # Support for the slanted front. Exposed light face tilts towards the dancers.
 a=-.597;R=Matrix.Rotation(a,3,'X')
 p=V((0,.009,.239));d=R@V((0,0,1));v=R@V((0,1,0))
 def box0(x,y,z,w,h,t,m):
  box(p+V((x,0,0))+v*y+d*z,(w,h,t),m,R)
 box0(0,0,-.069,.844,.369,.064,base)
 for t in sides:
  speaker(p+V((.213*t,0,0))-d*.018,d,.151)
  box0(.389*t,0,-.017,.049,.381,.032,metal)
  box0(0,.18*t,-.009,.831,.03,.028,metal)
  for x in (-.36,-.121,.121,.36):
   screw(p+v*(t*.181)+V((x,0,0))+d*.005,d,.0043,satin,jet,x*4)
  round_path([p+v*(-.19)+d*.003+V((t*.411,0,0)),p+d*.004+V((t*.411,0,0)),p+v*.19+d*.003+V((t*.411,0,0))],.0061,rubber,16)
  box0(.397*t,0,.001,.033,.35,.009,metal)
  for k in sides:screw(p+V((.397*t,0,0))+v*(k*.13)+d*.005,d,.0038,cap,jet)
 box0(0,.199,-.011,.838,.018,.034,metal)
 box0(0,-.206,-.019,.839,.041,.051,finishcoat)
 # Short auxiliary horn in between the two 300 mm drivers.
 for j in sides:
  box0(j*.043,0,-.027,.009,.224,.041,metal)
  box0(0,j*.111,-.019,.09,.008,.016,metal)
 for j in (-1,1):
  q=V((j*.028,-.22,.162))
  axis_profile(q,(0,-1,0),[(0,.023),(.009,.024),(.01,.019),(.011,.018),(.009,.013)],metal,28)
  axis_profile(q,(0,-1,0),[(.01,.014),(.012,.013)],jet,22)
  for t in sides:screw(q+V((.016*t,-.009,.013*t)),(0,-1,0),.0033,cap,jet,j+.516)
 # Black rear plate and service label
 slab(.176,-.219,.122,.121,.003,.059,rubber)
 for i in range(9):slab(.173,-.221,.14-i*.0041,.097-.011*(i%4),.0007,.0014,cap)
 for j in sides:
  slab(-.187,-.219,.132+.069*j,.169,.006,.022,scrim)
  for k in range(10):slab(-.253+.015*k,-.223,.132+.069*j,.003,.005,.022,metal)
 body=finish('Wedge · paired coils and recessed grip')
 sheet=grille('Wedge · pierced baffle',metal,.781,.349,.00737,.0056)
 return body,sheet,p,R
def install():
 body,screen,p,R=shell()
 for s in sides:
  for j,(u,y,k,a) in enumerate([(1.324,18.167,1.029,.237),(3.193,19.194,.872,.644),(4.928,20.202,.855,.795)]):
   # Leave the left and right halves of the stage individually adjustable.
   x=s*u+.113
   A=a*s
   o=copy(body,(x,y,Z+.0009),(0,0,A),name='返听  ·  '+('L' if s<0 else 'R')+str(j+1))
   o.scale=(k,.932 if j else 1,.917 if j else .763)
   mesh=obj('返听  /  Powdercoated grille',screen,p)
   mesh.parent=o;mesh.rotation_euler=R.to_euler()
   # Lead exits at the rear and falls directly to a local floor box.
   cable=V((.028*s,-.222,.162));rear=V((0,-1,0));out=V((s,0,0))
   axis_profile(cable,rear,[(.009,.011),(.018,.012),(.022,.016),(.046,.016),(.057,.012),(.069,.01)],rubber,24)
   axis_profile(cable,rear,[(.021,.016),(.024,.017),(.032,.017),(.034,.016)],backlit,24,False)
   if j<2:
    path=[cable+rear*.056,cable+rear*.081-V((0,0,.011)),cable+out*.025+rear*.103-V((0,0,.044)),V((s*.084,-.307,.052)),V((s*.132,-.304,.014)),V((s*.196,-.289,.007)),V((s*.249,-.271,.007)),V((s*.292,-.248,.007)),V((s*.315,-.183,.007))]
    round_path(path,.0066,rubber,10)
    slab(s*.261,-.264,.0148,.03,.088,.0024,gaffer,(0,0,.37*s))
    slab(s*.132,-.304,.021,.019,.019,.018,tape)
    slab(s*.317,-.168,.004,.071,.091,.006,metal)
   else:
    round_path([cable+rear*.055,cable+rear*.073-V((0,0,.023)),V((s*.079,-.303,.084)),V((s*.108,-.31,.033)),V((s*.118,-.299,.016)),V((s*.147,-.276,.006))],.0066,rubber)
   wire=finish('Cable · stage return');wire.parent=o
   if j==2:
    r=Matrix.Rotation(A,3,'Z')
    loc=V((x,y,(F+Z)/2))+r@V((0,-.119,0))
    box(loc,(.929,.573,Z-F-.004),finishcoat,r)
    for v in sides:
     box(loc+r@V((.453*v,0,0)),(.026,.581,.855),metal,r)
     box(loc+r@V((0,0,.41*v)),(.918,.593,.023),metal,r)
    box(loc+r@V((0,-.287,.016)),(.831,.012,.759),jet,r)
    for i in range(28):box(loc+r@V((0,-.293,.016+(i-13.5)*.026)),(.827,.007,.006),metal,r)
    finish('Wing · outer monitor plinth',.001,2)
 D.objects.remove(body,do_unlink=True)
 log('Six wedge monitors')


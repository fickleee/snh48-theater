"""Hanging cabinets, pendants and cable trays.

The bottom silhouettes in the 22 November NII and 28 November X views
are above the rail, before the stage line. They constrain position, not
the model of loudspeaker. Opposite side, hardware and patches inferred.
"""
from joinery import *
from fixedrig import ring,paint,sleeve,cable,loom
from monitors import (speaker,scrim,metal,satin,cap,finishcoat,backlit,tape)
from punch import grille
black=mat('Cabinet • baffle','111218',.629,noise=362)
epoxy=mat('Cabinet • hammered finish','232328',.459,.327,noise=496)
iron=mat('Brace • field scratches','4a4743',.342,.63,noise=163)
labels=mat('Cabinet • stamped foil','a5a196',.445,.421,noise=151)
side=V((1,0,0))
up=V((0,0,1))
rear=V((0,1,0))
def horn(x,y,z,w,h):
 # A rolled lip and a curved expansion into the rectangular waveguide.
 p=[(1,0),(.97,-.004),(.93,-.0047),(.87,-.003),(.817,.003),(.696,.019),(.56,.044),(.39,.078),(.26,.116),(.237,.124)]
 vv=[];ff=[];n=32
 for j,(r,t) in enumerate(p):
  exp=.316+.469*j/(len(p)-1)
  for k in range(n):
   a=tau*k/n
   u,c=cos(a),sin(a)
   vv.append((x+w*.5*r*copysign(abs(u)**exp,u),y+t,z+h*.5*r*copysign(abs(c)**exp,c)))
   a0=j*n+k;b0=j*n+(k+1)%n
   if j:ff.append((a0-n,b0-n,b0,a0))
 ff.append(tuple(range(len(vv)-n,len(vv))))
 part(vv,ff,black,True)
def jack(x,y,z):
 pos=V((x,y,z))
 axis_profile(pos,rear,[(0,.018),(.003,.018),(.006,.016),(.006,.014),(.002,.013)],satin,30)
 axis_profile(pos,rear,[(0,.012),(.015,.012),(.016,.015),(.022,.015),(.023,.014),(.033,.014)],backlit,30)
 axis_profile(pos,rear,[(.033,.014),(.041,.014),(.086,.009),(.087,.0086)],rubber,26)
 for h in range(4):tube(pos+rear*(.041+.007*h),pos+rear*(.044+.007*h),.0141-h*.0007,satin,20)
 for h in (-.012,.012):screw((x+h,y+.003,z+h),rear,.0031,iron,ink)
 return pos+rear*.083
def boxwork(w,h,d,long):
 X=w/2;Z=h/2;Y=d/2
 back=Y-.015
 # Tapered Baltic birch enclosure, front lip, two side cheeks.
 outline=[(-X+.012,-Y+.019),(X-.012,-Y+.019),(X,-Y+.059),(X-.007,-.041),(X-.047,back),(-X+.047,back),(-X+.007,-.041),(-X,-Y+.059)]
 for sign in sides:
  extrude([(x,y,sign*(Z-.016)) for x,y in outline],(0,0,sign*.016),finishcoat)
  extrude([(sign*x,y,-Z+.012) for x,y in [*outline[1:5],(X-.069,back),(X-.028,-.042),(X-.022,-Y+.063),(X-.026,-Y+.019)]],(0,0,h-.024),epoxy)
  # Raised powdercoated side plate, flush pins, lift grip.
  x=sign*(X-.001)
  smooth_box((x,-.068,.012),(.015,.153,min(.319,h-.041)),.005,metal)
  slab(x+.009*sign,-.069,.017,.002,.081,.135,jet)
  for z in (-.042,.077):
   slab(x+.013*sign,-.069,z,.028,.031,.023,satin)
  tube((x+.023*sign,-.069,-.042),(x+.023*sign,-.069,.078),.0097,rubber,18)
  for t in sides:
   for k in sides:
    screw((x+.0077*sign,-.068+t*.06,k*min(.123,Z-.043)+.012),sign*side,.0047,sleeve,black,phase=t)
  for z in (-1,1):
   smooth_box((sign*(X-.024),-.067,z*Z),(.037,.184,.009),.004,metal)
   for y in [-.146,-.098,-.038,.015]:
    screw((sign*(X-.026),y,z*(Z+.004)),up*z,.004,iron,jet)
 smooth_box((0,back,.002),(w-.091,.029,h-.026),.007,finishcoat)
 smooth_box((0,back+.017,-.011),(.148,.007,min(h-.061,.259)),.003,satin)
 slab(0,back+.021,.0,.129,.002,.169,black)
 for j in range(8):
  slab(-.015,back+.022,.072-.004*j,.032 if j%2 else .067,.001,.001,labels)
 for t in sides:
  for z in [-.114,.097]:screw((t*.064,back+.021,z),rear,.0034,iron,ink,phase=z)
 jp=jack(-.028,back+.022,-.035)
 axis_profile((.028,back+.022,-.035),rear,[(0,.018),(.004,.018),(.006,.016),(.006,.013),(-.005,.013)],sleeve,24)
 tube((.028,back+.022,-.035),(.028,back+.024,-.035),.011,jet,24)
 # Two transducers, backed by a dark cloth inside the patterned sheet.
 b=-Y+.025
 if long:
  for x in [-.233,.233]:speaker(V((x,b,0)),-rear,.144)
  horn(0,b+.007,.006,.162,.241)
 else:
  speaker(V((0,b,-.133)),-rear,.134)
  horn(0,b+.01,.133,.226,.223)
 slab(0,-Y+.163,0,w-.055,.027,h-.048,black)
 for s in sides:
  smooth_box((s*(X-.013),-Y+.017,0),(.027,.043,h-.018),.005,epoxy)
  smooth_box((0,-Y+.018,s*(Z-.013)),(w-.039,.048,.03),.005,metal)
  for j in range(5):
   screw((s*(X-.012),-Y-.004,(j-2)*(h-.074)/4),-rear,.00335,sleeve,jet,phase=j)
  for j in range(3 if not long else 6):
   screw(((w-.133)*(j/(5 if long else 2)-.5),-Y-.006,s*(Z-.013)),-rear,.0034,sleeve,jet,phase=j)
 slab(0,-Y+.006,0,w-.047,.0016,h-.037,scrim)
 # Small pressed metal badge, with the brand left blank.
 smooth_box((.011,-Y-.018,-Z+.044),(.064,.004,.028),.0014,metal)
 for j in range(3):
  slab(j*.007,-Y-.021,-Z+.043,.003,.001,.018,iron,(0,.369,0))
 shell=finish('悬吊音箱  /  reference cabinet',.00078,2)
 sheet=grille('PA • bowed perforated screen',satin,w-.046,h-.041,.00836,.0076)
 return shell,sheet,(X,Y,Z),jp
def yoke(x,y,z,W,H,top,large):
 # Forked hanger descending from a separate short length of barrel.
 for s in sides:
  X=s*(W+.044)
  axis_profile((s*W,-.068,z),side*s,[(.004,.052),(.013,.058),(.024,.057),(.032,.035),(.058,.035),(.065,.023),(.069,.023)],metal,40)
  tube((X,-.068,z),(X,-.068,z+.028),.015,satin)
  slab(X,-.068,(z+top)*.5,.015,.067,top-z+.006,paint)
  slab(X-s*.004,-.043,(z+top)*.5,.025,.007,top-z+.004,satin)
  screw((X+s*.025,-.068,z),side*s,.0084,iron,jet)
  for t in range(3):screw((X+s*.01,-.068,top-.036-t*.021),side*s,.0055,iron,jet,phase=t)
 smooth_box((0,-.068,top),(2*W+.118,.074,.041),.006,metal)
 for a in [-.58,.58]:
  X=a*W
  axis_profile((X,-.068,top),up,[(.016,.029),(.026,.028),(.029,.021),(.05,.017),(.059,.016)],paint,20)
  tor((X,-.068,top+.073),.035,.009,sleeve,24,axis=0)
  slab(X,-.041,top+.057,.026,.031,.054,metal)
  screw((X+.014,-.042,top+.052),side,.0061,iron,black)
 return finish('悬吊  /  Side plates, hangers and clamps',.00081,2)
def install():
 short=boxwork(.339,.623,.353,False);wide=boxwork(.836,.378,.511,True)
 # x,y and bottom sighting in house coordinates, metres. The mirrored
 # copies are separate objects and can be moved without unpacking the set.
 rows=[(3.737,13.132,9.073,.171,.591,False),(4.004,13.737,8.835,.179,.544,False),
       (4.047,16.016,8.868,.252,.214,False),(4.897,18.517,8.815,.211,.122,True)]
 for s in sides:
  for j,(x,y,low,tilt,yaw,large) in enumerate(rows):
   original,holes,(X,Y,Z),jp=wide if large else short
   mid=low+Z*cos(tilt)+Y*sin(tilt)
   L='R' if s>0 else 'L'
   group=obj('扩声 · %s%d  /  Flown group'%(L,j+1),None,(s*x,y,0))
   group.rotation_euler.z=-s*yaw;group.empty_display_size=.151
   if j<2:group.scale=(.726,.726,1)
   group['Basis']='22/28 Nov high views. Sighting on R. Hanging assembly and L inferred.'
   group['Sighting']=low
   module=copy(original,(0,0,mid),(tilt,0,0),f'扩声 · {L}{j+1}  /  Spray-coated ply')
   module.parent=group
   screen=obj(f'扩声 · {L}{j+1}  /  Perforated baffle',holes,(0,-Y-.005,0))
   screen.rotation_euler.x=pi/2;screen.parent=module
   top=mid+Z+.308
   v=yoke(x,y,mid,X,Z,top,large);v.parent=group
   # Local geometry follows the actual rear socket through the cabinet tilt.
   a=V((jp.x,jp.y*cos(tilt)-jp.z*sin(tilt),mid+jp.y*sin(tilt)+jp.z*cos(tilt)))
   cable(a,a+V((0,.136,.072)),(.2,.376,mid+.586),(.169,.133,top+.052),.0068)
   cable((.169,.133,top+.052),(.159,.081,top+.089),(.121,.053,top+.1),(.109,-.021,top+.094),.0068)
   tube((-.512,-.068,top+.073),(.512,-.068,top+.073),.0258,paint,18)
   for side0 in sides:
    u=.375*side0
    for h in [.029,.052]:
     tube((u-h,-.068,top+.073),(u+h,-.068,top+.073),.029 if h>.04 else .031,metal,20)
    post(u,-.068,top+.073,12.15,.011,paint,14)
    post(u,-.068,12.076,12.116,.038,metal,16)
    slab(u,-.068,12.138,.162,.143,.085,paint)
    for b in sides:
     screw((u+.054*b,-.071,12.095),-up,.0054,iron,jet,phase=j)
    if side0>0:
     cable((.109,-.021,top+.094),(.537,-.039,top+.031),(.431,.054,11.459),(.437,-.016,12.144),.0065)
    # Curved secondary line, swage ferrules, and an attachment eye.
    cable((side0*(X-.031),.005,mid+Z),(u,.188,mid+Z+.205),(u,.091,top-.166),(u,-.04,top+.047),.0036,sleeve)
    tor((side0*(X-.031),.018,mid+Z),.013,.0037,metal,16,axis=1)
    axis_profile((u,-.031,top),up,[(-.013,.0053),(.015,.0053),(.016,.00454)],sleeve,13)
   v=finish('悬挂回线 · %s%d  /  Bar and looms'%(L,j+1));v.parent=group
 for prototype in [short,wide]:D.objects.remove(prototype[0],do_unlink=True)


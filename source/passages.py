"""Aisles beside the two wings. The two doors occupy different planes.
Photographic constraints: NII 22 November upper right and Nov 5, part 9.
Position, finish and proportions are estimates. No areas beyond the doors assumed.
"""
from joinery import *
from hall import grip,port,ivory,exitgreen
from stageplan import F,SIDE_LEVEL
steel=mat('Hardware · grey satin','7b7873',.267,.714,noise=327)
powder=mat('Passage · powdercoat','242026',.483,.237,noise=95)
grey=mat('Passage · satin grey','514a4a',.512,.161,noise=17)
bracket=mat('Passage · black oxide','101015',.329,.34,noise=161)
nickel=mat('Spindle · nickel','bbb3a9',.286,.688,noise=330)
redpaint=mat('Bell plate','9b0d16',.371,.204,noise=175,coat=.114)
phosphor=lit('Wing sign · letters','72ffab',2.557)
room=lit('Wing sign · perspex','017536',.79)
def doorway(side):
 wood=side<0
 x,y,z=(-8.836,18.591,SIDE_LEVEL) if wood else (8.219,23.734,F)
 w=.839 if wood else 1.137
 h=2.014 if wood else 2.306
 angle=pi/2 if wood else 0.
 signz=(7.016 if wood else 7.064)-z
 g=obj('左 · 侧墙单门' if wood else '右 · 翼墙双门',None,(x,y,z))
 g.rotation_euler.z=angle
 g.empty_display_size=.174
 g['Reference']='BV1nayLzkEhA p15 t=1744 & BV1Cq4h6aETf p9 t=1539.2'
 g['Assumptions']='Door face, lower clearance, swing hardware and details estimated'
 start={o.as_pointer() for o in scene.objects}
 # Wraparound stop, frame, rebate, head and threshold strip in doorway space.
 for e in sides:
  X=e*(w+.066)*.5
  slab(X,-.018,h*.5,.064,.101,h+.008,powder)
  slab(X+e*.036,-.021,h*.5,.013,.054,h+.018,bracket)
  slab(X-e*.025,-.073,h*.5,.011,.009,h+.012,ink)
  for v in (.315,h*.5+.084,h-.229):
   axis_profile((X-e*.033,-.062,v),(0,0,1),[(-.071,.008),(-.064,.011),(.065,.011),(.071,.009)],steel,17)
   tor((X-e*.033,-.062,v),.0109,.0013,jet,14)
   for j in (-1,1):screw((X-e*.02,-.071,v+.042*j),(0,-1,0),.0036,steel,ink,.725*j)
 slab(0,-.017,h+.034,w+.158,.106,.068,powder)
 slab(0,-.012,h*.5,w+.012,.024,h,bracket)
 slab(0,-.051,.004,w+.086,.124,.009,steel)
 for j in range(6):slab(0,-.058-.008*j,.009,w+.044,.002,.0012,ink)
 n=1 if wood else 2
 for j in range(n):
  left=-w/2+w*j/n
  cx=left+.5*w/n
  slab(cx,-.036,h*.5,w/n-.009,.042,h-.016,grey if wood else powder)
  slab(cx,-.057,.165,w/n-.041,.004,.285,steel if wood else bracket)
  # Crossbar and recessed keeper.
  for k in sides:
   px=cx+(w/n*.5-.067)*k
   smooth_box((px,-.093,.94),(.071,.076,.123),.007,bracket,2)
   tube((px,-.11,.941),(px,-.145,.941),.0184,steel,18)
   for v in (.895,.985):
    screw((px,-.133,v),(0,-1,0),.0043,steel,jet,.374*j)
  smooth_box((cx,-.141,.939),(w/n-.082,.046,.048),.014,steel,3)
  smooth_box((cx,-.161,.939),(w/n-.108,.015,.035),.0043,grip,3)
  for k in sides:screw((cx+k*(w/n*.5-.071),-.171,.941),(0,-1,0),.0032,steel,jet,.77*k)
  side0=1 if j else -1
  # Overhead linkage with separate spindle and shoe.
  q=cx+side0*(w/n*.5-.114)
  smooth_box((q,-.081,h-.086),(.198,.052,.059),.004,powder,3)
  post(q,-.089,h-.072,h-.015,.009,steel,18)
  beam((q,-.09,h-.026),(q-side0*.148,-.163,h-.024),.019,.008,steel)
  beam((q-side0*.148,-.163,h-.024),(q-side0*.296,-.08,h+.016),.014,.008,steel)
  slab(q-side0*.296,-.075,h+.016,.067,.028,.032,powder)
 finish('Shut leaves · push bars and pivot arms',.00071,3)
 smooth_box((0,-.039,signz),(.379,.076,.158),.009,ink,3)
 slab(0,-.0773,signz,.345,.004,.132,bracket)
 slab(0,-.0801,signz,.313,.0026,.089,room)
 for e in sides:slab(e*.165,-.081,signz,.009,.006,.052,steel)
 for x1 in [-.156,.156]:
  for y1 in [-.055,.055]:screw((x1,-.081,signz+y1),(0,-1,0),.0031,steel,jet,.373*y1)
 finish('Emergency light · diffuser',.00047,3)
 text('安全出口',(0,-.0815,signz+.011),.224,.044,phosphor,0,'simhei.ttf',.0006,0)
 text('E X I T',(0,-.0816,signz-.026),.082,.014,phosphor,0,'arialbd.ttf',.00061,0)
 light('Door spill',(0,-.241,signz),'4bf183',1.25,(.396,.187),(0,-.018,.912))
 # Conduit terminates over the sign. The black return has an exposed elbow.
 if wood:
  smooth_box((.713,-.054,signz+.061),(.142,.118,.163),.014,powder,2)
  axis_profile((.713,-.111,signz+.061),(0,-1,0),[(0,.057),(.013,.072),(.032,.078),(.049,.067),(.059,.015)],redpaint,24)
  screw((.713,-.171,signz+.061),(0,-1,0),.006,steel,ink,.5)
  for k in (-1,1):post(.713+k*.008,-.015,signz+.124,4.315,.0071,powder)
 else:
  round_path([(-.618,-.069,.041),(-.618,-.069,3.11),(-.608,-.069,3.162),(-.574,-.069,3.195),(-.525,-.069,3.206),(.582,-.069,3.206)],.021,grey,18)
  for h0 in [.436,1.236,2.394,3.023]:slab(-.618,-.063,h0,.067,.066,.018,steel)
  slab(.014,-.013,2.912,1.267,.013,.989,powder)
 finish('Return · metalwork and conduit',.00069,2)
 for o in list(scene.objects):
  if o.as_pointer() in start or o.parent:continue
  o.parent=g
def install():
 slab(8.062,23.858,7.219,1.665,.233,5.517,jet)
 slab(8.065,23.797,10.78,1.67,.232,2.93,jet)
 slab(7.337,23.711,7.009,.207,.182,5.053,powder)
 finish('Stage-right return to the side wall',.0028,3)
 doorway(-1);doorway(1)
 for name in ('左 · 侧墙单门','右 · 翼墙双门'):
  D.objects[name]['Interpretation']='Opening constrained in photos. Landing / remaining stair details are not verified.'


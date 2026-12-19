"""Parked bikes, drain lines and individual shop signs give the lane a human scale."""
from street import *
from district import signxy,blue,green,litwhite,roadpaint,brick,shutter,cloth,oldwall
coll('07  ·  里弄  /  Neighbourhood')
black=mat('Soft vinyl','111316',.57,noise=123)
lacquer=[mat('Enamel '+str(i),c,.26,.38,coat=.42) for i,c in enumerate(['991d29','f4e8cd','234258','245f64','754d41'])]
alloy=mat('Wheel alloy','9f9b98',.29,.73)
stopglass=mat('Tail light','c01a10',.22,.33,.276,coat=.44)
plate=mat('Rear plate','70b94c',.38,noise=91)
def scooter(x,y,a,i,base=.11):
 paint=lacquer[i%len(lacquer)]
 for X in (-.611,.613):
  tor((X,0,.235),.186,.054,rubber,24,1)
  tor((X,0,.235),.131,.016,alloy,24,1)
  tube((X,-.074,.235),(X,.074,.235),.069,ink,14)
  for j in range(8):
   th=j*tau/8;tube((X,0,.235),(X+.135*sin(th),0,.235+.134*cos(th)),.012,silver,6)
  for s in sides:tube((X,.069*s,.235),(X-.052,.069*s,.491),.024,ink,8)
 orb((-.508,0,.474),(.368,.214,.182),paint,18,9)
 orb((-.414,0,.59),(.408,.201,.193),paint,16,8)
 orb((-.388,0,.777),(.382,.179,.071),black,20,10)
 orb((-.612,0,.816),(.201,.174,.067),black)
 orb((-.821,0,.531),(.053,.107,.049),stopglass)
 orb((.569,0,.451),(.219,.105,.058),paint,16)
 slab(.021,0,.28,.787,.392,.132,paint)
 slab(.07,0,.352,.547,.33,.02,black)
 slab(.447,0,.529,.144,.391,.537,paint,(0,.295,0))
 orb((.478,0,.668),(.118,.204,.203),paint)
 post(.529,0,.617,.986,.031,alloy)
 orb((.534,0,.942),(.123,.206,.11),paint)
 tube((.633,0,.94),(.666,0,.945),.091,silver,16)
 orb((.665,0,.945),(.026,.084,.083),cream)
 for s in sides:
  tube((.511,0,.955),(.438,.34*s,.976),.016,alloy)
  tube((.462,.202*s,.968),(.438,.347*s,.976),.022,ink)
  tube((.513,.173*s,.994),(.531,.242*s,1.226),.009,alloy,7)
  orb((.531,.256*s,1.232),(.031,.072,.046),black)
  orb((.51,.256*s,1.232),(.019,.062,.036),silver)
  tube((-.301,.053*s,.332),(-.312,.117*s,.007),.011,ink)
 if i%2:
  slab(-.782,0,.932,.33,.396,.272,paint)
  slab(-.782,0,1.062,.344,.412,.066,black)
  slab(-.958,0,.937,.03,.32,.035,stopglass)
 else:
  for z,r in [(.558,.132),(.679,.168),(.794,.178)]:tor((.741,0,z),r,.006,ink,16)
  for j in range(15):
   u,v=cos(j*tau/15),sin(j*tau/15)
   tube((.741+.132*u,.132*v,.558),(.741+.178*u,.178*v,.791),.004,ink,6)
 slab(-.889,0,.424,.018,.18,.091,plate,(0,-.24,0))
 for k in range(5):slab(-.908,-.057+k*.027,.42,.006,.012,.043,white)
 o=finish('E-bike '+str(i),.003,2);o.rotation_euler=(0,0,a);o.location=(x,y,base)
for i,(x,y,a) in enumerate([(-8.902,-1.17,2.981),(10.157,4.275,1.526),(10.182,15.43,1.33),(10.217,17.53,1.563),(10.164,20.707,1.531),(1.601,-11.839,.209),(18.489,10.876,.075)]):
 scooter(x,y,a,i)
for s in sides:
 x=s*8.53
 post(x,-.309,.201,4.318,.071,zinc)
 for z in (.45,1.3,2.223,3.45):post(x,-.309,z,z+.079,.086,ink)
for x,y in [(-9.294,-.44),(10.016,30.238)]:
 slab(x,y,.729,.692,.408,1.242,concrete)
 slab(x,y,1.352,.721,.439,.064,zinc)
 for j in range(5):slab(x,y-.211,.958+j*.036,.518,.04,.014,ink)
finish('Along the curb',.006)
# Continuous pavement returns at the other three corners of the junction.
paving=mat('Old granite kerb','7f7b76',.41,noise=44)
roadline=mat('Scuffed paint','aaa59a',.6,noise=55)
from streetplan import PAVING
for rim,back in PAVING:
 extrude([(x,y,-.094) for x,y in rim+back],(0,0,.2145),concrete)
 for start,end in zip(rim,rim[1:]):
  a=V((*start,0));b=V((*end,0));d=b-a
  n=round(d.length/1.124);normal=V((-d.y,d.x,0)).normalized()
  for j in range(n):
   p=a+d*((j+.5)/n)+normal*.078
   slab(p.x,p.y,.049,d.length/n-.007,.165,.166,paving,(0,0,atan2(d.y,d.x)))
   if j%2==1:
    p=a+d*((j+1.)/n)+normal*.748
    slab(p.x,p.y,.1202,.006,1.164,.003,grout,(0,0,atan2(d.y,d.x)))
finish('三角街沿  /  Three pavement returns',.0021)
for j in range(9):
 y=-5.23-j*3.5
 if y<-12:slab(14.56,y,-.024,.103,1.691,.007,roadline)
 if j<6:slab(14.491,1.128+4.7*j,-.024,.09,1.72,.007,roadline)
for k in range(7):
 slab(11.226+k*1.037,-11.952,-.025,.424,2.664,.006,roadline)
for x,y in [(18.224,1.841),(10.261,-14.761),(18.58,-14.554),(-20.1,-11.948),(18.429,31.889)]:
 post(x,y,.056,7.135,.08,ink,12,.061)
 post(x,y,.117,1.139,.124,ink)
 post(x,y,6.44,6.611,.119,brass)
 from street import street_lamp
 orb((x,y,7.251),(.219,.219,.276),street_lamp)
 post(x,y,7.49,7.659,.332,ink,14,.058)
 point('Lane lamp',(x,y,7.129),'ffcd91',176,.348)
for x,y in [(-15.31,-1.117),(18.686,-15.25),(18.38,9.516),(.295,-12.251),(-3.343,-11.943)]:
 post(x,y,.143,.671,.164,concrete,16,.234)
 post(x,y,.632,.686,.246,concrete,16)
 for j in range(68):
  a=rng.uniform(0,tau);r=rng.uniform(.025,.488)
  v=V((cos(a)*r,sin(a)*r,rng.uniform(.133,.994)))
  u=V((-sin(a),cos(a),0))*.058
  p=V((x,y,.682));q=p+v*.68+V((0,0,.136))
  part([p,q+u,p+v,q-u,q+V((0,0,.065))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],cloth[2],True)
finish('Pavement corners and lane lanterns',.003)


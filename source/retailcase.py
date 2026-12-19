"""November shop threshold and glazed point-of-sale case, in front coordinates.
2024 classroom tour 2:48, 29 August 2026 00:20 and 7 November 00:17.
The exact merchandise and operating position of the register vary.
"""
from joinery import *
from prints import print_panel
from lobby import pale,litwhite,stoneWhite,acrylic,steel,peach,redbelt,softInk,glass,sea,shadow
from datum import LOBBY as F
import lightbox
def install():
 from retail import foil
 from displaycase import cover
 # Four open shelves of the return directly left of the card wall.
 for z in [.933,1.273,1.659,2.021,2.416]:
  slab(7.46,6.083,z,2.54,.376,.04,pale)
  slab(7.46,5.955,z-.027,2.498,.029,.009,litwhite)
 for x in (6.197,7.51,8.705):
  slab(x,6.121,1.87,.046,.312,2.72,acrylic)
 for i in range(13):
  x=6.375+.179*i
  print_panel('Shelf card',(x,5.959,2.562),.144,.207,lightbox.stock,0,.047,lightbox.bounds(*lightbox.collectors[i%12]))
  slab(x,5.973,2.561,.147,.019,.211,acrylic)
 for k in range(17):
  x=6.322+.141*k
  slab(x,5.976,2.141,.126,.143,.199,foil[k%len(foil)])
  slab(x,5.898,2.09,.091,.004,.014,pale)
 # Service wall integrated into the shop alcove.
 slab(7.472,6.32,2.341,2.618,.151,3.783,acrylic)
 slab(5.783,6.388,2.274,.712,.133,3.84,acrylic)
 for z in (.551,3.684):
  slab(7.49,6.116,z,2.643,.434,.186,stoneWhite)
 # Matching full-height glass display return. Keep the edge green, polished.
 edge=mat('Retail · laminated edge','7eae9d',.22,.39,coat=.324)
 clear=cover('Retail · low iron',.057)
 X=6.958;Y=5.789
 slab(X,Y,F+.178,2.862,.532,.344,acrylic)
 slab(X,Y,F+.039,2.886,.549,.057,steel)
 slab(X,Y,F+.403,2.899,.598,.103,pale)
 slab(X,Y,F+.469,2.842,.573,.013,litwhite)
 for x in (5.534,6.483,7.432,8.38):
  slab(x,Y,F+.719,.009,.579,.503,clear)
  slab(x,Y-.292,F+.719,.009,.007,.503,edge)
 for j in range(3):
  x=6.011+.95*j
  slab(x,Y-.29,F+.72,.942,.009,.486,clear)
  slab(x,Y+.274,F+.715,.939,.007,.45,clear)
 slab(X,Y,F+.973,2.876,.601,.014,clear)
 for s in sides:
  slab(X,Y+.3*s,F+.974,2.876,.003,.013,edge)
  slab(X+1.437*s,Y,F+.974,.003,.602,.013,edge)
 for z in (F+.473,F+.966):
  slab(X,Y+.264,z,2.872,.022,.018,steel)
 for i in range(5):
  x=5.687+.108*i;z=F+.509
  tube((x,Y-.133,z),(x,Y+.176,z),.021,foil[(i+2)%8],20)
  tube((x,Y-.175,z),(x,Y-.047,z),.022,acrylic,18)
  tor((x,Y-.139,z),.023,.003,steel,16,1)
  tube((x,Y+.165,z),(x,Y+.176,z),.025,steel,20)
 finish('08.8 · 周边处玻璃柜  /  Display case and under-glass stock',.00085,3)
 import retail_stock
 retail_stock.install(Y,F+.478)
 # Register, payment pad, screen bezel and cord at the east end.
 slab(8.676,5.93,F+.472,.578,.836,.924,acrylic)
 slab(8.661,5.927,F+.958,.601,.848,.052,pale)
 smooth_box((8.618,5.893,1.416),(.315,.237,.044),.012,shadow)
 post(8.619,5.921,1.412,1.716,.029,steel,22)
 smooth_box((8.619,5.927,1.724),(.446,.047,.302),.012,shadow)
 slab(8.62,5.902,1.725,.418,.008,.272,softInk)
 for j in range(4):slab(8.55,5.895,1.781-.032*j,.224-j*.017,.005,.012,litwhite)
 slab(8.202,5.71,1.436,.192,.196,.052,ink,(-.11,0,0))
 for i in range(4):
  for j in range(3):slab(8.158+.042*j,5.645+.032*i,1.477-.0035*i,.029,.021,.005,peach if i==3 else steel)
 round_path([(8.22,5.828,1.431),(8.316,5.884,1.412),(8.473,6.079,1.416),(8.59,6.098,1.446),(8.61,5.973,1.664)],.005,ink,9)
 # Luminous blue balls in a transparent cylinder beside the step.
 sapphire=mat('Capsules • powder blue','a2d8ec',.224,.071,coat=.464)
 x=5.428;y=6.074
 post(x,y,F+.033,F+1.426,.177,clear,52)
 cr=random.Random(325)
 for j in range(18):
  for i in range(10):
   a=i*tau/10+j*.313
   p=(x+.133*cos(a),y+.133*sin(a),F+.102+j*.0737+cr.uniform(-.004,.004))
   orb(p,.0397,sapphire,14,9)
   if not i%3:tor(p,.0398,.00086,steel,18,2)
 for z,m in [(F,steel),(F+.032,pale),(F+1.416,steel),(F+1.454,stoneWhite)]:
  post(x,y,z,z+.031,.182,m,48)
 slab(x,y,F+1.489,.197,.058,.011,shadow)
 for s in sides:post(x+.115*s,y,1.872,1.899,.018,softInk,18)
 finish('08.9 · 收银台与蓝色扭蛋  /  Register and capsules',.0015,3)

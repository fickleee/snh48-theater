"""Set changes for Team NII. The rolling screens use open, solid geometry.
Cue references: 2026-11-05 and 2026-11-14. The four pairs and the motion
between cuts are interpretations of the front camera, not blocking notes.
"""
from core import *
from rolling import move
def keyed(o,name,values):
 for f,v in values:
  setattr(o,name,v);o.keyframe_insert(data_path=name,frame=f)
def set_dress(Z,range_on):
 move(Z,range_on)
 # The red floor streaks sit beside the dark centre rather than covering the whole apron.
 for k in sides:
  for xx,yy,h,px,py,level,angle in [(6.744,22.811,2.611,4.431,22.033,167,46),(3.682,22.752,3.36,3.179,22.027,224,41),(7.73,21.491,1.188,4.799,22.337,87,34),(5.929,23.729,2.919,5.749,22.871,177,38)]:
   lamp=spot('花 · lip',(k*xx,yy,Z+h),(k*px,py,Z+.049),'ff0421',level,angle,.682)
   keyed(lamp.data,'energy',[(1,0),(1733,0),(1757,level),(1795,level*.845),(1817,level*.21),(1835,level*.216),(1921,level*.207),(1931,0)])
  l=light('花 · reflected red',(6.051*k,21.126,6.837),'ff0020',55,(1.422,1.307),(4*k,23.3,6.075))
  l.visible_glossy=False
  keyed(l.data,'energy',[(1,0),(1732,0),(1746,3.81),(1792,3.36),(1813,1.98),(1830,7.83),(1919,6.42),(1931,0)])
  # Inclined shutter cuts and the reflected truss wash are installed at the end of the edit.
 # Raking crimson specials leave a pool in front of the screens and a cool reflection downstage.
 for k in sides:
  for name,x,y,z,tx,ty,r,p,col in [('Garden cross',6.538,22.812,8.12,1.218,20.003,24,392,'6b8fff'),('Garden pink',5.613,18.41,9.956,2.538,23.094,31,311,'fa69ff'),('Garden wing',7.331,21.234,9.82,4.114,23.945,33,135,'748dff')]:
   l=spot(name,(k*x,y,z),(k*tx,ty,5.291),col,p,r,.81)
   l.visible_glossy=False
   keyed(l.data,'energy',[(1,0),(2043,0),(2044,p),(2080,p),(2081,0)])
  for j in range(7):
   ang=j*tau/7
   X=k*(2.817+.537*cos(ang))
   Y=20.581+.582*sin(ang)
   l=light('Moving head · blossom',(k*3.64,19.733,10.41),'a079fe' if j%2 else '56a7ff',32,.044,(X,Y,5.288),'SPOT',7.1,.935)
   l.visible_glossy=False
   keyed(l.data,'energy',[(1,0),(2043,0),(2044,62),(2080,62),(2081,0)])
  l=light('Flower pool',(k*2.695,22.718,7.731),'ff0322',26,(1.184,.756),(k*2.591,21.241,5.318))
  l.visible_glossy=False
  keyed(l.data,'energy',[(1,0),(1812,0),(1828,10.8),(1918,10.8),(1931,0)])
 l=spot('Moon reflection',(0,24.572,7.329),(0,21.716,5.331),'d0edff',53,32,.93)
 keyed(l.data,'energy',[(1,0),(1820,0),(1831,70),(1919,70),(1931,0)])
 # Small pieces of foil visible on the floor during the title song.
 r=random.Random(7732)
 foil=[mat('Paper petals · '+str(i),c,.331,.121) for i,c in enumerate(['72b3ff','fec3e6','ffe5e9','87a5ff','c3b8fc'])]
 for j in range(159):
  xx=max(-4,min(4,r.gauss(-.361,1.286)))
  yy=max(19.68,min(23.37,r.gauss(20.916,.947)))
  slab(xx,yy,Z+.005,r.uniform(.016,.054),r.uniform(.013,.035),.0006,r.choice(foil),(r.uniform(-.161,.161),r.uniform(-.087,.089),r.random()*tau))
 petals=finish('肆时墟 · petals')
 range_on(petals,2044,2080)


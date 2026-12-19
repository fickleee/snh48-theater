"""Curled petal and calyx surfaces in millimetre-scale clusters."""
from joinery import *
leaf=mat('Spray rose • leaf','364d25',.39,noise=151,coat=.162)
tissue=mat('Young leaf','718343',.43,noise=214,coat=.173)
wood=mat('Rose cane','556132',.638,noise=85)
light=mat('Anther','d29837',.623,noise=155,fabric=.073)
ivories=[mat('Petal • '+t,t,.612,noise=482,fabric=.231) for t in ['ebdcb8','f6dfca','ffcfc3','ffb998','ffe8d3','f6eece','c6b270','f3ddd1']]
def bloom(p,d,r,palette,rr):
 w=V(d).normalized()
 u=w.orthogonal().normalized();v=w.cross(u)
 x=V(p)
 for i in range(18):
  angle=i*2.399963+rr.uniform(-.13,.13)
  a=u*cos(angle)+v*sin(angle)
  b=w.cross(a)
  R=r*(.26+i*.043)
  opening=rr.uniform(.91,1.096)
  pts=[];fs=[]
  for j in range(7):
   f=j/6
   for k in range(8):
    g=k/3.5-1
    width=.81*sin(.481*pi*f)**.46*(.91+.11*cos(f*pi*2))
    depth=R*(.021+f**1.61*opening-.241*g*g*f)
    h=r*(-.372+.787*sin(.473*pi*f)+.461*f-i*.0241*f**3-.122*g*g*f+.052*sin(g*7+i)*f**4)
    pt=x+a*depth+b*(R*width*g)+w*h
    pts.append(tuple(pt))
    if j and k:
     t=len(pts)-1;fs.append((t-9,t-8,t,t-1))
  part(pts,fs,rr.choice(palette),True)
 for i in range(6):
  a=u*cos(i*pi/3)+v*sin(i*pi/3)
  b=w.cross(a)
  part([x-w*r*.497,x-w*r*.185+a*r*.497+b*r*.121,x-w*r*.031+a*r*.789,x-w*r*.224+a*r*.455-b*r*.142],[(0,1,2,3)],leaf,True)
def bouquet(p,size,n=14,seed=877):
 rr=random.Random(seed);x=V(p)
 for j in range(n):
  a=j*2.399963
  r=(j/n)**.6
  d=V((.89*r*cos(a),.91*r*sin(a),1-.859*r**2))
  q=x+V((cos(a)*r,sin(a)*r,.841-.44*r*r+rr.uniform(-.091,.111)))*size
  start=x+V((.071*cos(a),.071*sin(a),-.547))*size
  tube(start,q,size*.0097,wood,6)
  for i in range(3):
   t=a+(1-i)*.651
   axis=V((cos(t),sin(t),rr.uniform(-.748,.779)))
   base=start.lerp(q,rr.uniform(.588,.793))
   side=V((axis.y,-axis.x,.13))*size*.162
   edge=base+axis*size*.58
   mid=base.lerp(edge,.57)
   pts=[base,mid+side,edge,mid-side,mid+V((0,0,.043*size))]
   part(pts,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rr.choice([leaf,leaf,tissue]),True)
  palette=ivories[:2]+ivories[4:6] if j%4 else ivories[2:4]
  bloom(q,d,rr.uniform(.154,.236)*size,palette,rr)


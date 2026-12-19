"""Late-autumn roadside foliage. Per-leaf geometry casts real shadows."""
from core import *
from street import concrete,zinc,stone,frame
coll('07  ·  里弄  /  Neighbourhood')
leafmat=[mat('Canopy '+str(i),c,.573,0,.041,noise=42) for i,c in enumerate(['383f25','405126','748433','b68632','c49738','947040','77632c','93954a'])]
bark=mat('Plane bark','51493d',.736,noise=24)
lightbark=mat('Sycamore bark','99927a',.773,noise=14)
leafmat.extend([mat('Dry leaf '+str(i),c,.537,noise=112) for i,c in enumerate(['ca8b2f','843e20','796135'])])
R=random.Random(1298)
def leaf(p,u,v,m):
 a=V(p);u=V(u);v=V(v)
 q=u.cross(v).normalized()*.004
 part([a,a+v*.45-u,a+v*.741-u*.891,a+v,a+v*.661+u*.875,a+v*.405+u,a+v*.47+q],
      [(6,i,(i+1)%6) for i in range(6)],m,True)
def tree(j):
 starts=[V((0,0,0)),V((.073,.053,.947)),V((.134,-.033,1.957)),V((.069,.104,2.664))]
 for i in range(3):tube(starts[i],starts[i+1],.188-.023*i,lightbark if i==0 else bark,13,.16-.022*i)
 def twig(p,v,r,n):
  b=V((R.random()-.5,R.random()-.5,R.random()-.394))*.302
  q=p+v*.433+b
  end=p+v
  tube(p,q,r,bark,6,r*.928);tube(q,end,r*.957,bark,6,r*.685)
  if n==0:
   for i in range(R.randint(18,38)):
    a=R.uniform(-pi,pi)
    rad=R.random()**.57*.493
    u=V((cos(a),sin(a),R.uniform(-.58,.59)))
    b=V((-sin(a),cos(a),R.uniform(-.9,.75)))
    c=V((R.uniform(-.148,.142),R.uniform(-.141,.146),.211*R.random()-.129))
    if not i%4:tube(end,end+u*rad+c,.004,bark,4,.0015)
    leaf(end+u*rad+c,b*R.uniform(.033,.081),u*R.uniform(.102,.212)+V((0,0,R.uniform(-.151,.091))),R.choice(leafmat[:6+(j%2)]))
  else:
   for i in range(3 if n>=2 else 2):
    a=atan2(v.y,v.x)+R.uniform(-1.693,1.711)+i*1.075
    w=v*.428+V((cos(a)*R.uniform(.427,.935),sin(a)*R.uniform(.433,.944),R.uniform(.079,.633)))
    twig(end,w,r*.568,n-1)
 for i in range(6):
  a=tau*i/6+.674*j
  w=V((cos(a)*R.uniform(.639,1.129),sin(a)*R.uniform(.71,1.218),R.uniform(.892,2.213)))
  twig(starts[-1],w,.084,3)
 return finish('Plane tree · '+str(j))
def plant(x,y,o):
 h=R.uniform(.73,1.238)
 t=copy(o,(x,y,.094),(0,0,R.uniform(-3,3)))
 t.scale=(h,h,h*R.uniform(1,1.296))
for i,pts in enumerate([[(-43.99,4.911),(-38,-12.327),(18.641,27.667),(-52.46,23.248),(7.972,71.76),(18.752,-52.16),(33.521,-13.54)],[(18.53,44.196),(8.782,36.031),(9.998,-39.173),(-40.28,21.281),(-54.641,11.46),(18.608,87.217),(52.66,-12.81)],[(18.62,16.461),(-42.36,16.38),(18.471,56.61),(10.196,-24.31),(35.312,2.133),(10.168,-61.173),(67.112,-13.06)]]):
 t=tree(i)
 for x,y in pts:plant(x,y,t)
 # The pair of lines converge towards the pale block beyond the signal.
 # Reuse the mesh here without perturbing near-camera autumn leaves.
 for j in range(i,10,3):
  x=(9.69,18.517)[j%2];y=42.982+6.86*j
  out=copy(t,(x,y,.04),(0,0,j*2.68))
  h=1.139+.246*sin(j*1.08);out.scale=(h,h,h*1.056)
 D.objects.remove(t,do_unlink=True)
for x,y in [(18.641,27.667),(18.62,16.461),(10.196,-24.31),(18.53,44.196),(9.998,-39.173),(-38,-12.327),(8.782,36.031)]:
 slab(x,y,.026,1.179,1.216,.17,concrete)
 for s in sides:
  slab(x,y+s*.616,.171,1.386,.116,.189,zinc)
  slab(x+.629*s,y,.171,.123,1.192,.189,zinc)
  for t in range(12):slab(x+.389*s,y-.541+t*.096,.116,.45,.057,.056,frame)
finish('Street tree wells',.011,2)
# Organic debris collects in gutters. Keep the three entrance steps clear.
for j in range(1725):
 if j<718:x=R.uniform(-33.1,10.92);y=-1.927-abs(R.gauss(0,.311))
 elif j<1211:x=11.155+abs(R.gauss(0,.386));y=R.uniform(-1.53,38.747)
 elif j<1488:x=R.uniform(-14.291,25.183);y=R.uniform(-13.164,-2.483)
 else:x=R.uniform(11.21,17.667);y=R.uniform(-1.503,36.041)
 a=R.uniform(0,tau);s=R.uniform(.023,.091)
 leaf((x,y,-.026+R.uniform(0,.004)),(s*.472*cos(a),s*.472*sin(a),s*R.uniform(0,.076)),(-s*sin(a),s*cos(a),s*R.uniform(.01,.188)),R.choice(leafmat[2:]))
finish('Plane and ginkgo leaves in rain gutters')
log('Trees')


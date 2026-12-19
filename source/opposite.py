"""Southern corner and stone storefront. Only its street-facing portions
are visible in the July 2026 walk at 01:44 and 02:29. Unreadable branding
is omitted. The rear profile follows the site block at reduced detail.
"""
from core import *
from streetplan import W_X as X,W_Y as Y,W_CUT as CUT,W_EDGE
def south():
 from street import concrete,frame,stone,cream,zinc,reflect
 from blocks import smoke,pearl,edge,alum,oldgold,darkwall
 coll('07  ·  里弄  /  Neighbourhood')
 cement=mat('South corner · cream render','c3b9a5',.735,.046,noise=2.53)
 shadow=mat('South corner · reveal','615b53',.824,noise=46)
 opal=mat('South corner · opal glass','89989d',.286,.248,noise=127,coat=.371)
 mid=mat('South corner · spandrel','9e9b91',.406,.133,noise=24)
 bronze=mat('South corner · bead','5e5044',.373,.621,noise=117)
 shell=[(W_EDGE,-38.5),(X,-38.5),(X,Y-CUT),(X-CUT,Y),(W_EDGE,Y)]
 extrude([(x,y,.067) for x,y in shell],(0,0,7.325),cement)
 extrude([(x,y,7.401) for x,y in shell],(0,0,.147),concrete)
 for j in range(6):
  slab(X-5.528,Y-4.783-j*4.23,7.627,10.441,4.203,.183,mid)
 # A separate low back volume, with darker window reveals towards the lane.
 for i in range(5):
  y=-39.3-i*4.761
  slab(X-4.714,y,4.484,9.38,4.753,8.943,mid if i%2 else cement)
  for j in range(3):
   z=1.647+2.829*j
   slab(X-.037,y,z,.22,3.392,1.731,frame)
   for k in (-1,0,1):slab(X+.097,y+1.104*k,z,.07,1.083,1.615,smoke if (k+i)%3 else opal)
   slab(X+.072,y,z-.875,.389,3.665,.073,edge)
 finish('嘉兴路南侧  ·  斜角轮廓',.006)
 def run(start,stop,n,facet):
  O=V((*start,0));T=V((*stop,0))-O;w=T.length;T.normalize()
  normal=V((-T.y,T.x,0));a=atan2(T.y,T.x)
  def P(u,k,z):return O+T*u+normal*k+V((0,0,z))
  def B(u,k,z,l,d,h,m):box(P(u,k,z),(l,d,h),m,(0,0,a))
  for z,h,d,k,m in [(3.348,.272,.16,.074,cement),(3.114,.077,.156,.076,shadow),(.249,.261,.193,.094,shadow),
    (3.977,.905,.16,.066,cement),(4.573,.236,.182,.071,cement),(6.928,.753,.129,.061,cement),(7.361,.131,.252,.096,cream),(7.547,.079,.288,.079,zinc)]:
   B(w/2,k,z,w+.031,d,h,m)
  for z in [4.417,6.517,7.165]:
   B(w/2,.078,z,w,.052,.027,shadow)
  pitch=w/n
  for j in range(n):
   u=pitch*(j+.5);door=facet==1 or (facet==0 and j==n-1)
   l=pitch-(.41 if door else .697)
   B(u,.018,1.726,l+.188,.061,2.776,shadow)
   B(u,.048,1.701,l+.109,.055,2.743,bronze)
   B(u,.078,1.71,l,.035,2.666,smoke if door else opal)
   for s in sides:
    if door:
     B(u+s*.013,.119,1.613,.023,.045,2.418,frame)
     B(u+s*.095,.186,1.346,.029,.039,.494,alum)
     for z in (1.119,1.576):B(u+s*.095,.138,z,.031,.079,.031,alum)
    B(u+s*(l/2+.021),.12,1.703,.042,.077,2.733,bronze)
   if door:B(u,.126,2.772,l,.058,.044,frame)
   else:B(u,.157,.385,l+.092,.212,.071,concrete)
   for s in sides:
    B(u+s*(pitch-.164)*.5,.063,1.71,.162,.119,2.796,cement)
   # Slim rectangular sconces and their lighting slits.
   if j>0 or facet==1:
    B(u-pitch*.5+.017,.208,2.147,.122,.191,.324,frame)
    for dz in (-.158,.158):B(u-pitch*.5+.017,.218,2.147+dz,.103,.143,.011,pearl)
   if facet!=1:
    B(u,.021,5.631,l+.122,.056,1.531,frame)
    for k in range(3):
     B(u+(k-1)*l/3,.052,5.613,l/3-.023,.025,1.481,smoke)
    B(u,.08,5.976,l,.061,.032,alum)
    B(u,.102,4.872,l+.237,.285,.081,cream)
   else:
    B(u,.079,5.642,pitch,.15,1.909,cement)
    for z in (4.903,6.309):B(u,.146,z,pitch,.026,.017,mid)
  # Drainage and stainless pipe clamps at the change of direction.
  if facet!=1:
   for z in [3.491,4.561]:tube(P(0,.184,z),P(w,.184,z),.016,edge,9)
   tube(P(.21,.174,.264),P(.21,.174,7.303),.061,cream,14)
   for j in range(6):
    z=.426+1.31*j
    tube(P(.21,.174,z),P(.21,.174,z+.034),.068,edge,14)
  else:
   for s in sides:
    B(u+s*.866,.171,3.326,.186,.256,.067,edge)
    B(u+s*.866,.263,3.269,.128,.161,.064,pearl)
   light('Jiaxing · entrance wash',P(u,.493,3.125),'ffe4c8',43,.358,P(u,.69,.13))
  finish('嘉兴路南侧  ·  '+('正街','转角橱窗','侧巷')[facet],.0034)
 run((W_EDGE,Y),(X-CUT,Y),3,0)
 run((X-CUT,Y),(X,Y-CUT),1,1)
 run((X,Y-CUT),(X,-37.349),8,2)


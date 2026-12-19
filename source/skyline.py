"""Two recognizable profiles in the gaps between buildings on Jiaxing Road.
The dimensions are an angular fit to the public July walk. The back walls,
window count and depth of the two buildings remain scenic estimates.
"""
from math import sin,cos,atan2,hypot,pi,tau
from random import Random

DRUM=(-87.479,120.835,19.119,92.085)
SLAB=((-216.96,35.006),(-210.575,66.836),136.761)

def landmarks():
 from core import post,slab,box,finish,mat,ink
 from blocks import edge,smoke
 rr=Random(30667)
 pale=mat('Round tower · pale mullions','e3e4e6',.46,.112)
 grey=mat('Round tower · sill','b6b7bc',.381,.166)
 under=mat('Round tower · reveals','424858',.31,.214)
 white=mat('Office film · daylight','acccea',.32,.389,1.469,coat=.164)
 warm=mat('Office film · dusk','ffd19c',.36,.306,1.122,coat=.161)
 cool=mat('Office film · night','91adc6',.26,.34,.859,coat=.277)
 strips=[mat('Slate fins %d'%i,c,.342,.219) for i,c in enumerate(['344352','4a5969','516070','617080'])]
 x,y,r,h=DRUM
 # Separate floor rings, vertical joints, recesses, projecting hoods and sill edges.
 n=78;levels=32
 d=tau/n
 step=(h-3.71)/levels
 post(x,y,0,h-3.72,r-1.112,under,n)
 post(x,y,h-3.715,h,r-.573,pale,n)
 post(x,y,h-3.944,h-3.651,r,grey,n)
 post(x,y,h-.654,h-.454,r-.431,grey,n)
 post(x,y,h-.38,h-.082,r-.452,pale,n)
 for j in range(levels+1):
  z=h-3.72-j*step
  post(x,y,z-.152,z+.143,r-.165,pale,n)
  post(x,y,z-.235,z-.157,r-.204,grey,n)
 for i in range(n):
  a=(i+.5)*d
  def tile(a,r,z,w,t,h,m):
   slab(x+r*cos(a),y+r*sin(a),z,t,w,h,m,(0,0,a))
  tile(a-.5*d,r-.631,(h-3.86)/2,.222,.774,h-3.86,pale)
  for j in range(levels):
   z=h-3.727-(j+.5)*step
   tile(a,r-.776,z,1.44,.152,step-.29,rr.choice([cool,warm,white]) if rr.random()<.187 else smoke)
   tile(a,r-.402,z-step*.444,1.475,.59,.13,pale)
   # The staggered diagonal edge is the repeating figure visible in the reference.
   off=(1-2*(j%2))
   tile(a+off*.027,r-.314,z,.18,.54,step-.259,pale)
   tile(a+off*.022,r-.714,z,.044,.273,step-.369,edge)
   tile(a,r-.437,z+.448*step,1.453,.505,.064,pale)
  if abs((a+tau*.161)%tau-.414)<.993:
   tile(a,r-.454,h-1.864,.94,.118,1.584,under)
   for j in range(5):tile(a,r-.362,h-2.53+.28*j,.982,.17,.051,grey)
 finish('嘉兴路西侧  /  Pale tower and staggered reveals')
 u,v,high=SLAB
 a=atan2(v[1]-u[1],v[0]-u[0]);w=hypot(v[0]-u[0],v[1]-u[1])
 # Front plane given by the two visible roof corners. Recesses turn
 # independently of the other housing along the edge of the set.
 def face(t,b,z,dt,db,dz,material):
  box((u[0]+t*cos(a)-b*sin(a),u[1]+t*sin(a)+b*cos(a),z),(dt,db,dz),material,(0.,0.,a))
 for s in [-1,1]:
  t=(w*.5-.163)*s+w*.5
  face(t,13.449,high*.495,.557,26.997,high*.991,strips[2])
  for j in range(18):
   face(t+s*.311,1.031+j*1.446,high*.465,.209,1.211,high*.928,smoke if j%3 else strips[1])
 face(w*.5,13.57,(high-4.166)*.5,w-.375,25.948,high-4.166,strips[1])
 for i in range(20):
  z=high-4.365
  t=(i+.5)*w/20
  face(t,.157,z*.5,w/20+.026,.336,z,strips[(i//3)%3] if i%3==0 else smoke)
  face(t-.5*w/20,-.085,z*.5,.188,.431,z,strips[1+i%3])
  for j in range(34):
   level=(j+.5)*z/34
   if j<10 or rr.random()<.088:face(t,-.096,level,1.301,.153,z/34-.33,rr.choice([white,cool]) if rr.random()<.203 else smoke)
   face(t,-.102,level+.5*z/34,1.52,.066,.113,strips[1])
  if i%3==0:
   face(t,-.141,z*.506,1.171,.643,z*1.007,strips[2])
 for t in (0.,w*.263,w*.504,w*.631,w*.902,w):
  face(t,.145,high-2.678,.837,.65,4.904,strips[2])
 face(w*.449,-.023,high-.447,w*.913,.723,.835,strips[1])
 face(w*.5,3.26,high-5.813,w-.926,5.79,4.356,strips[0])
 face(w*.5,3.851,high-4.142,w-2.083,7.665,1.793,ink)
 finish('嘉兴路西侧  /  Dark fins and open crown')


# Five roof features held across 30.133, 34.000, and 76.067 seconds. The
# baselines resolve bearings much better than range. Use conservative depths,
# and keep the skyline visible through the gap at every recovered view.
WEST=[
 (-229.951,109.277,30.769,14.8,9),
 (-234.099,141.246,38.507,18.9,11),
 (-203.452,163.021,42.409,17.9,13),
 (-209.228,187.586,43.703,11.7,13),
 (-203.155,200.426,45.392,13.4,14)]
NORTH_Y=118.
def street_ends():
 from core import slab,box,finish,mat,ink
 from blocks import edge,smoke,sand,indoor,aptglass,recess,terrac
 rr=Random(76067)
 rendered=mat('West • render','ada395',.682,.0,.06,noise=4)
 pink=mat('West • clay','91594e',.608,.026,.032,noise=16)
 light=mat('West • limestone','c4b9aa',.585,.024,.08,noise=14)
 quartz=mat('West • shadow','766267',.614,.013,.067,noise=8)
 def glass(p=.15):
  return rr.choice(indoor[3:7]) if rr.random()<p else rr.choice((aptglass,recess,smoke))
 for j,(x,y,h,w,n) in enumerate(WEST):
  # Screen-facing tangent and outward normal of the main bay.
  a=atan2(y,x)-pi*.5;T=(cos(a),sin(a));D=(-sin(a),cos(a))
  def B(u,b,z,l,d,t,m):
   box((x+T[0]*u+D[0]*b,y+T[1]*u+D[1]*b,z),(l,d,t),m,(0,0,a))
  step=(h-(4.293 if j==1 else 2.473))/n
  z=n*step
  wall=[rendered,pink,quartz,rendered,pink][j]
  B(0,4.33,z/2,w-.42,10.188,z,wall)
  B(0,4.36,z+.32,w,10.514,.752,wall)
  B(0,4.36,z+.751,w+.196,10.621,.134,light)
  B(0,3.51,(h+z+.63)*.5,w*.369,7.38,h-z-.63,wall)
  B(0,3.53,h-.068,w*.389,7.58,.136,light)
  if j==1:
   B(0,-.296,h-1.131,w*.391,.56,.59,pink)
   B(0,-.57,h-1.938,w*.311,.36,1.009,recess)
   for i in (-1,0,1):B(i*w*.151,-.83,h-1.773,.163,.291,1.363,light)
  for s in [-1,1]:
   B(s*w*.452,2.839,z*.5,.083*w,8.231,z+.51,wall)
   B(s*w*.392,1.096,z*.5,.035*w,5.453,z+1,light if j!=1 else quartz)
   B(s*w*.179,.008,z*.5,.019*w,3.59,z+.94,terrac)
   for k in range(n):
    p=(k+.5)*step
    for q in (.084,.291):
     B(s*w*q,-1.044,p,w*.136,.814,.68*step,glass())
     B(s*w*q,-1.519,p,.068,.135,.701*step,sand)
    B(s*w*.293,-1.17,p-.382*step,w*.17,1.43,.169,light)
    B(s*w*.293,-1.872,p-.246*step,w*.17,.096,.59,wall)
    B(s*w*.293,-1.964,p-.124*step,w*.167,.061,.085,light)
    for i in (1.141,4.328,7.241):
     B(s*(w*.5-.144),i,p,.213,1.48,1.849,glass(.09))
     B(s*(w*.5-.053),i,p-1.021,.446,1.741,.15,light)
  finish('嘉兴路西侧  /  Housing %02d'%(j+1))
 # Looking along Harbin Road at 143.93 s: white piers peeking out
 # around a grey return, a stepped roof above, and tree line below.
 # The grid is structural interpretation. No temporary crane.
 Y=NORTH_Y
 pier=mat('North • ceramic','d4d6d0',.483,.093,.081,noise=12)
 spandrel=mat('North • cladding','70777c',.543,.122,.013,noise=14)
 grille=mat('North • screen','737273',.484,.119,.034,noise=28)
 slab(3.47,Y+8.277,11.96,27.987,15.922,23.92,spandrel)
 slab(3.47,Y+8.317,23.91,28.292,16.32,.484,pier)
 slab(10.319,Y+3.692,25.058,10.353,7.237,2.534,spandrel)
 slab(10.319,Y+3.702,26.49,10.771,7.615,.379,pier)
 for j in range(5):slab(6.383+1.894*j,Y+.023,25.068,1.451,.218,1.381,smoke)
 for j in range(10):
  u=-10.377+j*3.047
  slab(u,Y,12.018,.378,.769,24.036,pier)
  if not j:continue
  for k in range(7):
   z=1.683+3.412*k
   slab(u-1.522,Y+.217,z,2.684,.252,2.988,glass(.171))
   slab(u-1.523,Y-.041,z,.111,.349,2.927,edge)
   slab(u-1.523,Y-.061,z+.725,2.897,.217,.143,smoke)
   slab(u-1.52,Y-.013,z+1.673,2.911,.706,.389,pier)
   if k%2:slab(u-1.524,Y-.294,z+1.386,2.764,.293,.058,spandrel)
 # Projecting bays and fine louvres of the nearer dark portion.
 slab(1.543,Y-2.302,12.134,19.347,3.956,24.267,grille)
 for j in range(7):
  x=-7.828+3.117*j
  slab(x,Y-4.313,12.264,.208,.498,24.532,spandrel)
  if j==6:continue
  for row in range(7):
   h=1.951+row*3.402
   slab(x+1.553,Y-4.352,h,2.831,.15,2.319,glass(.052))
   for i in range(9):
    slab(x+.277+i*.322,Y-4.556,h,.222,.256,2.51,grille,(0,0,.516))
   slab(x+1.547,Y-4.51,h-1.392,2.983,.439,.243,spandrel)
 for j in range(27):
  slab(-10.214+1.055*j,Y+11.22,24.906,.084,.098,1.644,edge)
 slab(3.501,Y+11.224,25.709,27.588,.123,.084,edge)
 finish('哈尔滨路尽头  /  Stepped roof and white piers')


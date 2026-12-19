"""2026-11 fitted geometry in the auditorium's local coordinates, metres.
The grid, rail, centre plane, arch and active side rectangles come from
validation/stage_solve.py. The curved outline interpolates visible points
on both wings. No construction drawings or lifted dimensions are assumed.
"""
from math import cos,sin,tan,atan,pi
F=4.48
Z=5.371
G=5.935
ARCH_Y=23.721
WING_Y=23.759
MID_Y=25.326
MAIN=(.176,6.6425,5.684,1.845)
SIDES=[(s*5.769,7.093,2.779,2.918) for s in (-1,1)]
GRID_X=(-2.462,-.719,1.023,2.766)
GRID_Y=(18.8065,20.151,21.496)
RAIL_END=7.73
TRIPOD_X=1.645
TRIPOD_Y=16.038
TRIPOD_Z=6.817
SIDE_STAIR=17.19
AUX_SEATS=16.663
# A shallow splay on the outer seats. Two first-row profiles constrain
# the bend, not its precise radius (validation/rowshape.py). Rows 2–4
# show much less splay. For the less visible rows use the latter estimate.
SEAT_BEND=4.15
SEAT_EDGE=1.649+11.5*.537
def seat_arc(row,x):
 # Zero-based row. Centre, stairs and the ticket's 8/9 remain on the datum.
 span=SEAT_EDGE-SEAT_BEND
 a=max(0.,(abs(x)-SEAT_BEND)/span)
 forward=.18 if row==0 else .04
 return forward*a*a,atan((1 if x>0 else -1)*2*forward*a/span)
# Left side return is shorter and includes the landing seen under the
# side-wall exit. The exact split in risers behind the equipment is inferred.
SIDE_RISE=(G-F)/9
SIDE_LEVEL=G-7*SIDE_RISE
def stair_edges(s):
 if s<0:return (16.737,16.964,17.191,17.418,17.645,17.872,18.099,19.175,19.412)
 return tuple(SIDE_STAIR+.237*n for n in range(9))
def balustrade(x):
 u=abs(x)
 return 15.014+.2528*(u/5)**2+1.562*max(0.,(u-4.38)/(RAIL_END-4.38))**2.51-.453*max(0.,(-x-5.28)/(RAIL_END-5.28))**2.62
def direction(f,x):
 return atan((f(x+.0001)-f(x-.0001))/.0002)
def walk(x):
 return balustrade(x)-.082
def edge(x):
 # The front standing pen follows the apron. The splayed ends have a
 # longer gap to the side monitors than the centre.
 u=abs(x)
 return 17.188+.0745*u**2-.00283*max(0,u-1.)**3
def stand_y(x,j):
 lo=balustrade(x)+.297
 hi=edge(x)-.246
 return hi-max(.0,min(.879,(hi-lo)*.25))*j
def apron(x):
 # Fitted points from the Nov. 22 and 28 reverse angles and the first
 # row walk. A small centre offset also appears in the floor grid.
 t=x-.114
 if abs(t)<4.574:return 17.611+.1153*t*t-.000048*t**4
 d=abs(t)-4.574
 p=min(1,d/1.143)
 r=17.611+.1153*4.574**2-.000048*4.574**4
 return r+1.144*(p-.221*p*p-.185*p**3)+.171*max(0,d-1.143)
def roofpoints():
 # Downstage edge, then the port and starboard lobes and returns. Both
 # small upstage returns are partially screened by the live relay boxes.
 points=[(s/48,apron(s/48)) for s in range(-278,279)]
 for k in (-1,1):
  start=points[0 if k<0 else -1]
  edges=[((abs(start[0]),start[1]),(6.187,20.777),(6.955,20.843),(7.017,21.843)),
  ((7.017,21.843),(7.113,22.635),(6.829,22.925),(6.221,23.046))]
  for curve in edges:
   for i in range(1,43):
    q=i/42;t=1-q
    x,y=[sum(v*w for v,w in zip(line,(t*t*t,3*t*t*q,3*t*q*q,q*q*q))) for line in zip(*curve)]
    if k<0:points.insert(0,(-x,y))
    else:points.append((x,y))
 return points
def match(j='n5'):
 # Parameters for the several calibrated cameras, in normalized pinhole
 # coordinates here. Lens distortion remains in the numerical tests only.
 p={'n5':(.107,15.082,6.916,.0077,-.0754,23.42),'n22':(7.587,9.688,9.317,.6044,-.358,22.82),
 'n5r':(7.69,9.681,9.373,.614,-.356,23.59),'x28':(7.915,9.32,9.666,.485,-.253,37.44),
 'n5c':(7.752,10.168,9.149,.556,-.291,23.1),'s29':(.097,15.018,6.923,.0146,-.06,23.64)}
 x,y,z,yaw,pitch,lens=p[j]
 return (x,y,z),(x-9*sin(yaw)*cos(pitch),y+9*cos(yaw)*cos(pitch),z+9*sin(pitch)),lens

# 11/5 ~280.8 s and 11/14 ~235.1 s. Each tuple is
# (stencil, entry x, entry y, flank x, flank y, moon x, moon y, angle).
# Stage right and stage left differ visibly. The off-axis fourth panel
# on the right is partly masked behind its neighbour.
PANELS={
 -1:((5,3.169,22.669,3.115,22.60,3.081,22.61,-.048),
     (6,3.242,21.32,3.736,21.322,1.159,21.36,.016),
     (0,6.036,22.651,5.237,22.744,5.052,22.497,.127),
     (3,5.273,21.392,5.927,21.669,3.214,21.044,-.094)),
 1:((7,3.111,22.731,3.473,22.523,2.931,22.661,-.132),
    (1,3.358,21.393,4.138,21.446,1.567,21.396,.041),
    (4,6.053,22.648,5.319,22.71,5.411,22.435,-.141),
    (2,5.362,21.416,6.016,21.634,4.435,21.174,.126))
}


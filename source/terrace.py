"""Fore-row walk, enclosure and pair of stair returns in house coordinates.
The outer portions follow the front handrail in the rear diagonal shots.
The less visible retaining face and fixes behind it are interpretations.
"""
from joinery import *
from stageplan import F,G,RAIL_END as R,stair_edges,balustrade,direction,edge,stand_y
from hall import wine,grip,nosing,riser,trim,reflector,stepglow
H=6.711
L=G-.036
TREAD=.237
RISE=(G-F)/9
outside=8.846
timber=pbr('Parterre · stained ply','wood_table',2.7,(.604,.203,.165),.423,.129,coat=.316)
walkfinish=pbr('Parterre · dark sealed boards','wood_floor',3.23,(.734,.274,.214),.502,.153,coat=.286)
finishcoat=mat('Satin black · mild steel','1b1a1e',.352,.439,noise=104,coat=.13)
pad=mat('Fitted sleeve · grain','1e1e21',.656,noise=267,coat=.035,fabric=.039)
ferrule=mat('Cuffed joint','2a272b',.422,.17,noise=127)
fix=mat('Fixings · warm zinc','8f8a7d',.271,.808,noise=126)
tie=mat('Nylon tie','ddd8c6',.512,noise=316)
sealtape=mat('Duct tape','a19e9a',.45,.281,noise=194,coat=.177)
# A strip swept between two planar polylines. Give each lip its own
# normals, so reflected lines on a bend do not turn across the top edge.
def strip(inner,outer,z1,z2,m):
 n=len(inner);a,b=inner[0],inner[1]
 flip=(b[0]-a[0])*(outer[0][1]-a[1])-(b[1]-a[1])*(outer[0][0]-a[0])<0
 L,R=(outer,inner) if flip else (inner,outer)
 v=[(x,y,z) for z in (z1,z2) for line in (L,R) for x,y in line]
 quads=[]
 for i in range(n-1):
  for k in ((0,n,1+n,1),(2*n,2*n+1,3*n+1,3*n),(0,1,2*n+1,2*n),(n,3*n,3*n+1,n+1)):
   quads.append(tuple(i+t for t in k))
 quads.extend([(0,2*n,3*n,n),(n-1,n*2-1,n*4-1,n*3-1)])
 part(v,quads,m)
def landing():
 # Front floor starts flush with the ten ranks, including the centre aisle.
 X=[R*i/129 for i in range(-129,130)]
 def front(xs,dy):return [(x,balustrade(x)+dy) for x in xs]
 start=[(x,14.4845) for x in X]
 strip(start,front(X,.036),F-.002,L,jet)
 strip(start,front(X,.047),L,G,walkfinish)
 strip(front(X,.046),front(X,.056),G-.071,G-.004,trim)
 strip(front(X,.055),front(X,.061),G-.04,G-.036,silver)
 strip(front(X,.036),front(X,.049),F+.002,F+.116,trim)
 for s in sides:
  # Scribed wooden panels; sheet edges diverge a little at the ends of the bend.
  for j in range(13):
   l=s*R*j/13+s*.002;r=s*R*(j+1)/13-s*.002
   xs=[l+(r-l)*k/10 for k in range(11)]
   strip(front(xs,.034),front(xs,.047),F+.12,G-.077,timber)
   for i in (1,9):
    x=xs[i];y=balustrade(x)+.047
    d=V((-tan(direction(balustrade,x)),1,0)).normalized()
    for z in (F+.161,G-.136):
     screw((x,y,z),d,.0043,fix,ink,.631*j)
  # Small louvres near the bottom of the panels.
  for j in (1,4,7,10):
   x=s*(.5+j)*R/13;a=direction(balustrade,x)
   n=V((-sin(a),cos(a),0))
   p=V((x,balustrade(x)+.047,F+.302))
   box(p+n*.003,(.384,.013,.162),finishcoat,(0,0,a))
   box(p+n*.011,(.351,.006,.132),jet,(0,0,a))
   for q in range(7):
    box(p+n*.017+V((0,0,(q-3)*.0175)),(.344,.019,.005),ferrule,(.294,0,a))
 finish('First row · scribed dark wood, brass reveal and tapered rail face')
def descent():
 # Neither staircase opens immediately after row 1: there is a level
 # return at each end of the rail, then the flight towards the wing.
 w=outside-R
 for s in sides:
  x=(outside+R)*s/2
  edges=stair_edges(s);S=edges[0]
  slab(x,(14.485+S)/2,(F+L)/2,w,S-14.485,L-F,trim)
  slab(x,(14.485+S)/2,L+.018,w,S-14.485,.036,walkfinish)
  # Thin mitre seam in the two sections of the hardwood return.
  slab(s*(R+.001),(S+14.484)/2,G+.0003,.003,S-14.484,.0009,trim)
  for k in range(9):
   z=G-k*RISE;y=edges[k];length=y-edges[k-1] if k else .169
   if k:
    slab(x,y-length/2,(z+F-.017)/2,w,length,z-F-.017,timber)
    slab(x,y-length/2,z-.0085,w,length,.017,riser)
   slab(x,y-.006,z-.5*RISE,w-.002,.012,RISE-.002,timber)
   slab(x,y-.018,z+.0012,w-.007,.054,.004,reflector)
   slab(x,y+.002,z-.012,w-.007,.006,.028,reflector)
   slab(x,y-.021,z+.0045,w-.026,.023,.003,nosing)
   for j in range(3):
    slab(x,y-.021+j*.0045,z+.00638,w-.027,.00148,.00096,fix)
   for j in sides:
    screw((x+.456*j,y-.036,z+.003),(0,0,1),.0041,fix,jet,k/13)
   if not k%3:
    slab(x+s*.394,y+.004,z-.093,.154,.008,.061,finishcoat)
    slab(x+s*.394,y+.01,z-.091,.097,.005,.012,stepglow)
   # Side stringer cap follows the nine step noses; square side supports below.
   slab(s*(R+.046),y-length/2,z+.013,.072,length,.027,trim)
   if length<.46:
    slab(s*(outside-.026),y-length/2,z+.029,.034,length,.063,timber)
  # Leave the side door free of the outer stringer at the landing.
  for i,j in ([(0,6),(7,8)] if s<0 else [(0,8)]):
   beam((s*(outside-.047),edges[i]-.116,G-i*RISE+.094),(s*(outside-.047),edges[j]+.047,G-j*RISE+.026),.026,.103,trim)
  x=s*(R+.031)
  for h in (.405,.779):
   pts=[(s*R,balustrade(s*R),G+h),(x,S-.003,G+h-.021)]
   for j,y in enumerate(edges):
    if j==7 and s<0:
     pts.extend([(x,18.274,G+h-6.986*RISE),(x,18.357,G+h-7*RISE),(x,19.105,G+h-7*RISE)])
    pts.append((x,y+.047,G+h-(j+.142)*RISE))
   pts.extend([(x,edges[-1]+.084,F+h+.127),(x,edges[-1]+.117,F+h+.083)])
   round_path(pts,.031 if h>.5 else .018,finishcoat,16)
  for j in ([2,5,6,8] if s<0 else [2,5,8]):
   z=G-(j+1)*RISE;y=edges[j]+(.537 if j==6 else .112)
   tall=.767 if j==6 else .841
   slab(x,y,z+.008+tall/2,.044,.041,tall,finishcoat)
   slab(x,y,z+.011,.088,.121,.019,fix)
   slab(x,y,z+.046,.061,.053,.061,ferrule)
   for v in sides:post(x,y+.044*v,z+.018,z+.027,.0075,finishcoat,6)
 finish('Aisle return · nine treads and non-slip nosings',.00064,2)
def handrail():
 # Square posts carry a padded round tube. The final four bays are
 # compact where the arc steepens, as seen opposite the wing stairs.
 n=445
 X=[R*(i*2/n-1) for i in range(n+1)]
 for dz,r,m in [(0,.0424,pad),(-.328,.0169,finishcoat),(-.684,.018,finishcoat)]:
  round_path([(x,balustrade(x),H+dz) for x in X],r,m,24 if not dz else 12)
 # Longitudinal seam below the cover.
 round_path([(x,balustrade(x)-.017,H-.038) for x in X],.0028,ferrule,7)
 fixings=(.717,1.943,3.267,4.542,5.754,6.632,7.226,7.73)
 for s in sides:
  for j,r in enumerate(fixings):
   x=s*r;y=balustrade(x);a=direction(balustrade,x)
   m=(0,0,a)
   tangent=V((cos(a),sin(a),0));norm=V((-sin(a),cos(a),0))
   pa=V((x,y,H))
   slab(x,y,(H-.024+G)/2,.042,.048,H-G-.024,finishcoat,m)
   slab(x,y,G+.007,.143,.078,.014,finishcoat,m)
   slab(x,y,G+.029,.048,.054,.035,ferrule,m)
   slab(x,y,H-.055,.114,.049,.044,finishcoat,m)
   for sign in sides:
    p=V((x,y,G+.014))+tangent*sign*.054
    axis_profile(p,(0,0,1),[(0,.011),(.004,.011)],fix,14)
    tube(p,p+V((0,0,.012)),.008,finishcoat,6)
    for z in (.055,.354,.675):
     p=pa+norm*.024*sign-V((0,0,z))
     screw(p,norm*sign,.0056,fix,jet,x*.4)
   # Bracing alternates towards the end. Clamp plates face the standing pen.
   if j in (0,2,4,6):
    b=fixings[j+1]
    end=V((s*b,balustrade(s*b),H-.682))
    beam(pa-V((0,0,.32))-norm*.012,end-norm*.01,.019,.02,finishcoat)
   if j in (0,3,6):
    pos=pa+norm*.068
    box(pos-V((0,0,.345)),(.054,.214,.033),finishcoat,m)
    beam(pa+norm*.068-V((0,0,.344)),pa-V((0,0,.621)),.019,.019,ferrule)
    screw(pos+norm*.046-V((0,0,.328)),(0,0,1),.004,fix,jet)
  # Painted collars, taped splice, and the remaining white ties.
  for j,r in enumerate((.321,1.183,2.684,3.837,5.176,6.26,6.948,7.52)):
   x=s*r;y=balustrade(x);a=direction(balustrade,x)
   base=V((x,y,H));d=V((cos(a),sin(a),0));nt=V((-sin(a),cos(a),0))
   axis_profile(base,d,[(-.018,.042),(-.017,.044),(-.012,.0446),(.012,.0446),(.018,.044),(.019,.042)],ferrule,36,False)
   if j in (2,6):
    b=base+d*.031
    axis_profile(b,d,[(-.003,.0422),(-.002,.0438),(.002,.0438),(.003,.0422)],tie,32,False)
    box(b-nt*.043,(.008,.009,.009),tie,(0,0,a))
    beam(b-nt*.043,b-nt*.051+d*.044-V((0,0,.019)),.002,.004,tie)
   if (s,j) in [(1,1),(-1,4)]:
    for k in range(3):
     c=base+d*(-.031+.025*k)
     axis_profile(c,d+nt*(k-1)*.046,[(-.018,.043),(-.016,.0448+k*.00036),(.017,.0448+k*.00036),(.018,.043)],sealtape,32,False)
 for x in (-.043,.043):
  axis_profile((x,balustrade(x),H),(1,0,0),[(-.004,.042),(-.003,.044),(.003,.044),(.004,.042)],tie,32,False)
 finish('曲栏  /  Padded rail, tabs, wrapped splices and brackets')
def install():
 landing()
 descent()
 handrail()
 log('Continuous first row return')


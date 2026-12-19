"""The wheeled panels in NII's 花, November.
Curve control points are hand traced, using an elevation 100 × 270.
Some small curls are reconstructed where the material catches a highlight
or is occluded by the cast. Warm red accents and silver mirror inlays are
set behind a subset of the cuts. Distinct stencils, not one tiled design.
"""
from math import sin,cos,radians,pi,exp,hypot
from shapely import Polygon,Point,box,union_all
def curve(p):
 c=[tuple(p[i:i+2]) for i in range(0,len(p),2)]
 assert (len(c)-1)%3==0,p
 out=[]
 for i in range(0,len(c)-1,3):
  a,b,d,e=c[i:i+4]
  for k in range(23):
   t=k/23;h=1-t
   out.append(tuple(a[j]*h**3+3*b[j]*t*h*h+3*d[j]*t*t*h+e[j]*t**3 for j in (0,1)))
 return out+[c[-1]]
def ribbon(line,width,tip=.0):
 l=[];r=[]
 for i,(x,y) in enumerate(line):
  a,b=line[max(0,i-1)];p,q=line[min(len(line)-1,i+1)]
  dx,dy=p-a,q-b
  t=i/(len(line)-1)
  w=width*(.006+sin(pi*t)**.821*(.626+.733*t)+tip*exp(-195*(t-.908)**2))
  f=w/(hypot(dx,dy)+.00001)
  l.append((x+dy*f,y-dx*f));r.append((x-dy*f,y+dx*f))
 return Polygon(l+r[::-1])
def pattern(index):
 holes=[]
 def add(p,m):
  if not p.is_empty:holes.append((p.buffer(0).simplify(.095),m))
 def leaf(a,*p,m=0):add(ribbon(curve(p),a),m)
 def scroll(x,y,r,a,d,m=0,b=1.,wide=.189,arc=312):
  line=[]
  for j in range(73):
   t=j/72;u=radians(a+d*arc*t)
   R=r*(1-t*.786)
   line.append((x+R*cos(u),y+R*b*sin(u)))
  add(ribbon(line,r*wide,.66),m)
 def spot(x,y,r,m=2):add(Point(x,y).buffer(r,quad_segs=13),m)
 def pair(x,y,s,d=1,m=2):
  for k in (-1,1):
   leaf(2.77*s,x,y,x+2*k*s,y-5*d*s,x+12*s*k,y-9*d*s,x+k*8*s,y-14*d*s,m=m)
  leaf(2.97*s,x,y-5*s*d,x-1*s,y-9*d*s,x-5*s,y-14*d*s,x+1*s,y-20*d*s,m=m)
 def wing(x,y,r,d=1,m=1):
  for k in range(4):
   s=k*r
   leaf(r*(1.516+k*.32),x+1.1*d*s,y-1.5*s,x+d*r*(13+1.98*k),y-6*r-2*s,x+r*d*(21-k*.757),y-21*r-2*s,x+r*d*(18-2.6*k),y-r*(27+1.275*k),m=m if k!=2 else 0)
 def spray(x,y,r=1,d=1):
  scroll(x,y,r*11,121,-1,1)
  scroll(x-9*r*d,y-14*r,r*9,69,1,0)
  leaf(2.9*r,x,y+26*r,x-8*r*d,y+17*r,x-26*r*d,y+4*r,x-30*r*d,y+7*r,m=1)
  leaf(1.9*r,x,y+31*r,x-17*r*d,y+12*r,x-28*r*d,y+26*r,x-29*r*d,y+17*r)
  spot(x-r*19*d,y+15*r,2.3*r)
 # 5 November, 5:39.7, from audience left. The outer stencil has a
 # horizontal interruption between two floral sprays.
 if index==0:
  scroll(24,28,19,92,1,0,1.08);scroll(77,17,21,197,1,2,.653)
  leaf(4.56,41,19,61,25,66,49,86,37,m=1)
  leaf(3.87,38,40,55,57,81,61,85,44)
  scroll(33,51,10,62,1,1)
  scroll(59,71,18,207,1,0,1.01,.149)
  scroll(29,85,16,105,1,0,1.167,.163)
  leaf(2.7,24,96,15,74,26,57,12,59,m=2)
  leaf(1.95,43,107,54,92,64,87,74,93,m=1)
  leaf(4.4,78,79,74,92,88,105,84,118,m=2)
  scroll(14,123,13,27,1,2,1.05)
  leaf(2.7,12,118,29,112,34,80,42,89)
  leaf(2.4,22,125,46,118,62,140,91,118,m=1)
  pair(15,178,1.12,1,2);scroll(87,165,9,117,-1,0,1.067)
  for k in (-1,1):
   for j in range(4):
    leaf(1.77,51,159+j*4,51+k*21,138+j*9,53+k*23,135+7*j,52+k*26,143+9*j,m=1 if j%2 else 0)
   leaf(3.4,51,186,54+k*7,177,56+k*4,189,51+k*9,195)
  leaf(2.4,17,188,42,158,34,198,53,202,m=1)
  scroll(48,225,20,144,1,2,.998)
  scroll(71,201,15,283,1,1,1.413)
  leaf(3.63,21,190,8,222,32,263,56,254,m=1)
  leaf(3.1,42,245,69,260,84,250,86,225)
  leaf(2.1,61,242,71,237,80,239,86,217,m=1)
  spot(9,9,4.49)
 elif index==1:
  # Deep S, twin red commas and small corner drops.
  scroll(11,17,11,331,-1,2,.932)
  leaf(5.94,18,25,48,9,77,34,50,53,m=2)
  scroll(35,47,16,167,1,1,1.06,.173)
  leaf(4.54,65,24,79,54,51,75,23,61,m=1)
  scroll(46,73,16,34,1,0,.679)
  leaf(4.88,2,94,8,73,16,69,23,78,m=2)
  leaf(4.12,7,125,11,96,47,58,64,57,m=1)
  wing(46,99,1.21,1,1)
  leaf(2.228,70,14,75,67,82,87,50,101,m=1)
  scroll(90,9,8,157,1,2,.84)
  leaf(1.816,36,179,9,151,26,112,63,88)
  scroll(63,114,18,284,-1,1,1.133)
  scroll(85,139,13,66,-1,2,1.07)
  leaf(3.8,7,185,9,158,1,150,11,143,m=2)
  scroll(48,169,22,188,1,0,1.33)
  leaf(2.73,39,146,28,171,52,203,70,201,m=1)
  leaf(2.335,51,178,67,155,77,168,82,184)
  scroll(47,217,18,34,1,2,1.047)
  leaf(3.958,17,197,22,235,49,251,78,210,m=1)
  scroll(67,216,18,190,1,1,.82)
  leaf(3.4,18,214,35,251,87,234,91,197,m=2)
  leaf(3.54,64,240,51,235,30,238,18,257,m=2)
  leaf(2.75,44,246,71,232,73,259,85,247,m=1)
  scroll(10,239,7,253,1,1)
 elif index==2:
  # Long fine tendrils rising from the lower right.
  leaf(3.71,19,139,56,94,27,37,72,23,m=1)
  scroll(68,48,26,188,1,0,1.153)
  scroll(73,44,12,212,1,1,1.067)
  leaf(4.82,57,35,53,6,76,2,88,19,m=1)
  leaf(2.13,49,21,25,25,19,38,10,16)
  wing(15,99,1.47)
  scroll(62,85,16,259,-1,0,1.102)
  leaf(3.19,49,88,76,75,80,106,92,83,m=2)
  spot(89,111,3.93)
  for i in range(4):
   leaf(2.3,62+i*3,135-i*2,36-i*3,106,20-i*3,111,12,86-i*7,m=2 if i==3 else 1)
  leaf(2.286,11,115,86,153,67,164,26,216)
  scroll(32,151,17,327,1,2,.94)
  leaf(2.66,86,155,80,117,54,124,44,147,m=1)
  scroll(49,184,26,83,1,0,1.032,.154)
  scroll(58,183,11,331,1,1,1.12,.156)
  leaf(2.82,21,161,17,195,12,218,7,220,m=2)
  scroll(85,195,12,157,1,2,1.082)
  leaf(2.816,25,210,51,195,57,244,78,254,m=1)
  scroll(68,228,21,175,-1,0)
  scroll(29,237,13,46,1,1)
  leaf(3.96,44,252,19,251,14,235,7,235,m=2)
 elif index==3:
  # Droplet, smaller red offset teardrops and curled stems.
  scroll(13,15,12,87,1,2,.779,.195)
  spray(28,31,.735)
  leaf(1.691,34,14,56,17,28,73,35,83)
  scroll(71,26,18,150,1,1)
  leaf(3.33,78,22,91,4,93,11,95,31,m=2)
  leaf(2.66,77,44,47,46,72,67,47,83,m=1)
  pair(15,83,1.128)
  leaf(3.923,21,129,6,102,16,89,29,99,m=2)
  leaf(2.12,33,130,39,115,54,97,91,91,m=1)
  scroll(61,120,19,206,1,1)
  scroll(65,108,31,126,1,0,1.084,.11,210)
  leaf(3.93,73,92,98,92,92,104,95,106,m=2)
  scroll(80,140,13,46,-1,2,1.121)
  spot(20,140,3.86)
  leaf(2.6,32,113,22,187,62,220,72,185,m=1)
  scroll(46,151,13,94,1,0)
  leaf(3.54,21,167,13,179,17,160,8,171,m=2)
  scroll(73,169,12,85,1,0,1.316)
  for i in range(4):leaf(1.99,27,154+i*4,50,175+i*9,35,185+i*5,84,193+i*7,m=1)
  leaf(4.37,16,186,15,222,43,232,38,220,m=2)
  scroll(39,204,15,76,1,1,.711)
  leaf(2.74,51,207,88,185,88,231,94,217,m=2)
  scroll(28,240,16,241,1,1)
  scroll(66,242,14,147,-1,0,1.21)
  leaf(2.49,36,224,45,247,44,253,56,253,m=1)

 elif index==4:
  # Centre arch visible at 5:45.
  scroll(21,14,17,126,1,2,.767,.179,232)
  leaf(2.37,7,25,11,14,17,10,19,15,m=2)
  leaf(1.71,18,35,38,37,25,44,44,50)
  scroll(69,32,22,212,-1,1,.996,.183,287)
  spot(73,24,3.35)
  leaf(2.673,81,4,73,21,103,27,82,56,m=1)
  leaf(3.084,35,59,16,52,22,39,31,41,m=2)
  leaf(3.911,25,105,37,65,48,58,29,34,m=1)
  leaf(2.321,27,98,66,51,48,62,66,36)
  leaf(3.363,63,66,84,65,83,45,95,56,m=2)
  leaf(2.542,32,89,67,55,94,83,89,91)
  scroll(64,85,16,218,1,0,.883,.212,248)
  leaf(3.189,68,109,80,100,90,91,85,82,m=2)
  scroll(36,112,19,254,-1,1,1.213)
  leaf(3.948,27,105,13,110,10,140,8,97,m=2)
  leaf(1.924,21,113,36,153,32,172,68,160,m=1)
  scroll(74,148,22,98,1,0,.805)
  leaf(3.544,55,157,46,114,86,115,92,139,m=1)
  leaf(1.898,58,164,84,162,85,139,95,159)
  scroll(25,181,12,67,-1,1,1.171)
  spot(14,163,3.259)
  spray(41,196,.607,-1)
  pair(64,199,1.074,1,0)
  for k in (-1,1):
   leaf(3.8,63,238,65+k*26,219,64+k*22,209,64,188,m=1)
   leaf(3.19,63,247,63+k*14,238,63+k*28,236,63+k*27,214)
  leaf(2.95,12,263,18,237,31,237,40,245,m=2)
 elif index==5:
  scroll(19,17,14,169,1,0,1.032,.141,163)
  pair(41,44,1.242,1,2)
  scroll(79,32,18,62,1,1,1.17)
  leaf(3.454,75,14,89,23,92,39,85,50,m=1)
  scroll(29,75,18,117,1,0,1.272)
  leaf(2.971,25,112,7,93,5,67,19,64,m=1)
  spot(68,62,4.61)
  scroll(82,87,14,105,-1,0,1.491,.166,151)
  pair(13,118,.852)
  for k in sides:
   leaf(2.644,53,125,54+k*15,106,55+k*11,93,54,81,m=1)
   leaf(2.719,52,127,52+k*15,113,57+k*23,101,55+k*19,93)
   leaf(2.91,52,131,56+k*12,119,69+k*24,125,60+k*26,111,m=2 if k==1 else 0)
  leaf(2.268,22,129,37,132,38,152,54,151,m=1)
  scroll(79,149,14,205,1,1)
  spot(55,151,3.26,0)
  scroll(26,167,14,321,-1,2,.904)
  leaf(2.771,83,146,83,185,65,171,43,189,m=1)
  scroll(50,197,23,304,-1,0,1.216)
  leaf(3.69,78,205,90,197,92,184,90,182,m=2)
  leaf(2.099,39,179,23,191,38,236,74,235,m=1)
  leaf(2.62,34,181,25,188,25,212,12,222,m=2)
  leaf(2.85,28,215,43,242,68,244,86,231,m=1)
  scroll(77,234,16,130,-1,0,.963)
  leaf(3.9,64,254,19,234,16,249,16,258,m=2)
 elif index==6:
  # Tall double scroll, three separate drops under the crest.
  for k in (-1,1):
   leaf(2.946,53,47,52+k*1,17,51+k*27,17,52+k*21,32)
   scroll(45+k*18,43,12,349 if k<0 else 191,-k,1,1.211)
   leaf(2.602,49,87,48+k*12,76,52+k*28,39,51+k*9,30,m=1)
  for j in range(2):
   leaf(2.909,19,26,14,12,10,22-j*8,8,10-j*6,m=2)
  scroll(86,11,11,165,1,2,.98,.194,159)
  spot(76,49,4.071)
  leaf(6.17,19,101,12,94,3,50,23,64,m=2)
  leaf(3.49,25,106,25,86,36,79,55,90,m=1)
  leaf(2.59,68,95,79,75,96,78,83,61,m=1)
  scroll(77,115,17,261,1,2,.907)
  scroll(43,103,16,164,-1,0,.886)
  for j in range(4):
   leaf(2.802,35+j*8,106,31+j*9,128,50+j*9,137-j*4,61+j*8,142-j*1.7,m=0 if j%2 else 1)
  scroll(60,132,13,125,1,1,1.063)
  leaf(5.177,9,176,6,155,19,146,30,149,m=2)
  leaf(2.989,17,144,36,164,73,152,86,161,m=1)
  scroll(46,165,15,27,-1,0,.842)
  for i in (0,1):
   leaf(3.19,51,172-i*12,64+9*i,192-i*14,76+9*i,226-23*i,86+9*i,210-16*i,m=2)
  leaf(4.33,15,163,20,207,62,177,61,206)
  scroll(40,225,24,178,1,0,.931)
  scroll(26,239,15,87,1,1)
  leaf(2.05,46,188,75,211,49,237,60,249,m=1)
  scroll(79,239,17,164,-1,1)
  spot(14,199,3.2)
 else:
  # Outside right, a larger sweeping vine with a small fleur-de-lis at the foot.
  scroll(80,24,16,144,1,0)
  leaf(3.002,72,38,59,33,43,34,56,46)
  scroll(63,50,15,56,-1,1)
  leaf(4.299,5,21,19,7,10,6,36,15,m=2)
  wing(26,59,1.114,-1,1)
  leaf(2.564,30,36,36,85,85,73,84,131)
  leaf(4.752,66,77,88,74,78,57,90,52,m=2)
  scroll(51,100,15,270,1,0,1.215,.148)
  leaf(3.332,45,86,22,94,60,120,54,134,m=1)
  scroll(32,130,24,167,1,1,.84)
  scroll(22,145,13,309,1,2,1.091)
  leaf(2.157,74,86,108,179,36,193,27,216,m=1)
  leaf(2.41,24,205,33,180,80,174,75,130)
  leaf(3.781,84,168,70,169,71,182,92,162,m=2)
  leaf(2.91,8,189,13,172,21,141,31,171,m=1)
  scroll(67,212,14,111,-1,0)
  scroll(86,216,11,164,-1,1)
  scroll(31,221,14,79,-1,1)
  leaf(2.88,15,237,19,203,60,177,58,193,m=1)
  leaf(3.614,20,227,13,226,3,212,7,210,m=2)
  leaf(3.11,54,229,67,227,87,241,88,253,m=1)
  pair(53,231,1.198,-1,2)
  for k in (-1,1):
   leaf(2.94,48+k*8,238,50+k*21,257,53+k*25,245,50+k*29,248)
 return holes
sides=(-1,1)
def geometry(index):
 rim=box(0,0,100,270)
 voids=pattern(index)
 # Close the narrowest unsupported slivers and restore a 19 mm rim.
 shape=union_all([v for v,m in voids]).intersection(box(2.74,3.32,97.26,266.68))
 holes=shape.buffer(.31,quad_segs=3).buffer(-.31,quad_segs=3).simplify(.143)
 plate=rim.difference(holes)
 if plate.geom_type!='Polygon':plate=max(plate.geoms,key=lambda p:p.area)
 specs=[]
 for m in (2,1):
  g=union_all([v for v,a in voids if a==m]).buffer(.091).intersection(rim.difference(plate))
  if m==1:g=g.difference(specs[0].buffer(.071))
  specs.append(g.simplify(.162))
 return plate,*specs


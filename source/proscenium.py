"""Proscenium profiles in metres, keyed to the November relays.
2026-11-05 NII main / 2026-11-28 angled and close relay / 11-29.
"""
from joinery import *
from hall import arch,lip,stainless
from stageplan import Z,ARCH_Y as A
P=3.807
W=.504
X=3.555
CUT=7.847
TOP=8.269
cornice=mat('Stucco · light cream','e3dac6',.435,.01,noise=121,coat=.102)
returnpaint=mat('Stucco · vertical returns','d8d0c1',.522,noise=149)
line=mat('Stucco · rectified joints','aa9e89',.643,noise=173)
shadow=mat('Stucco · lintel recess','584943',.781)
baffle=mat('Lintel · recessed panel','17171a',.512,.176)
from pixelwall import pixel_face
pixel_face(baffle,.00364)
black=mat('Lintel · lipping','141416',.317,.569,noise=93)
ox=mat('House tabs · crimson velour','810e24',.836,noise=298,fabric=.518)
hem=mat('House tabs · selvage','600b14',.774,noise=297,fabric=.381)
back=mat('House tabs · lining','2b151a',.912,fabric=.19)
brassrim=mat('Marquee · return edge','b9ab91',.282,.631,noise=214)
acrylic=mat('Marquee · translucent edge','cec7bc',.291,.181,coat=.331)
def capital(s):
 # The pier has seven facets; the joints are eased concave channels.
 x=P*s
 rings=[(.616,.763,-.054,.0),(.616,.763,-.054,.061),(.615,.762,-.053,.066),(.603,.749,-.045,.072),(.568,.726,-.034,.074),(.557,.718,-.031,.078),(.557,.718,-.031,.093),(.548,.713,-.028,.099),(.523,.698,-.013,.104),(.519,.691,-.01,.111),(.519,.691,-.01,.115)]
 def mitre(profiles):
  v=[];f=[]
  for w,d,off,z in profiles:
   v.extend([(x+t*w*.5,A+off+u*d,z) for t,u in ((-1,0),(1,0),(1,1),(-1,1))])
  for i in range(len(profiles)-1):
   for k in range(4):
    a=i*4+k;b=i*4+(k+1)%4
    f.append((a,b,b+4,a+4))
  f.extend([(3,2,1,0),tuple(range(len(v)-4,len(v)))])
  part(v,f,cornice)
 mitre([(w,d,v,Z+z) for w,d,v,z in rings])
 mitre([(.517,.7,-.008,7.713),(.531,.707,-.016,7.719),(.531,.707,-.016,7.726),(.542,.717,-.021,7.73),(.587,.746,-.032,7.744),(.587,.746,-.032,7.782),(.597,.752,-.036,7.788)])
 slab(x,A+.321,7.781,.589,.719,.004,line)
 finish('台柱基座  ·  Stepped foot and neck',.0012,2)
 v0=Z+.115;v1=7.716
 def carve(y,t,z):
  return (x+t,A+y,z)
 # Backing and returns continue well behind the leading arris.
 slab(x,A+.356,(v1+v0)/2,W,.666,v1-v0,cornice)
 for side in sides:
  slab(x+side*(W/2-.011),A+.014,(v0+v1)/2,.022,.028,v1-v0,cornice)
 for i in range(7):
  c=(i-3)*.0687
  pts=[]
  for k in range(23):
   t=k/22*2-1
   d=.0038*t**2+.0127*abs(t)**10
   pts.append((c+.03435*t,d))
  # Extrude the actual flutes so the grazing light moves with a shot.
  line1=[carve(y,u,v0) for u,y in pts]
  line2=[carve(y,u,v1) for u,y in pts]
  N=len(pts)
  part(line1+line2,[(j,j+1,j+N+1,j+N) for j in range(N-1)],arch,True)
  for z in (v0,v1):
   poly=[carve(y,u,z) for u,y in pts]+[carve(.025,pts[-1][0],z),carve(.025,pts[0][0],z)]
   part(poly,[tuple(range(N+2)) if z==v1 else tuple(reversed(range(N+2)))],cornice)
 for t in sides:
  for i in range(2):slab(x+t*(.2446+i*.005),A+.0008+i*.0015,(v0+v1)/2,.005,.008,v1-v0,returnpaint)
 finish('台柱  ·  Seven eased flutes / '+('L' if s<0 else 'R'))
def lintel():
 # Dark display set back into a pale frame. Protect the narrow gap at
 # the four corners; the visible face contains no artificial slats.
 a=A-.008
 for z,h in ((7.814,.067),(8.295,.055)):
  slab(0,a+.327,z,8.177,.658,h,cornice)
 for s in sides:
  slab(s*(3.556+4.088)*.5,a+.328,(TOP+CUT)/2,.532,.658,TOP-CUT,cornice)
 slab(0,A+.039,(TOP+CUT)/2,7.116,.044,TOP-CUT,black)
 slab(0,A+.005,(TOP+CUT)/2,7.088,.012,TOP-CUT-.014,baffle)
 for z in (CUT+.005,TOP-.005):slab(0,A+.002,z,7.112,.018,.012,black)
 for s in sides:slab(s*3.551,A+.002,(CUT+TOP)/2,.012,.018,TOP-CUT,black)
 # A narrow lower shadow, aluminium angle and black soffit.
 slab(0,A+.037,7.782,8.175,.089,.006,returnpaint)
 slab(0,A+.368,7.782,7.1,.564,.004,line)
 slab(0,A+.678,7.782,7.082,.055,.017,shadow)
 finish('Embedded header  /  7.1 m black inset',.0022,3)
 # Extruded arch cap. All fillet arcs share a centre.
 radius=.247;length=3.849;h=8.638
 def path(r):
  line=[(-length-r,8.312)]
  for j in range(41):
   t=pi/2*j/40
   line.append((-length-r*cos(t),h+r*sin(t)))
  for j in range(41):
   t=pi/2*j/40
   line.append((length+r*sin(t),h+r*cos(t)))
  line.append((length+r,8.312))
  return line
 outline=path(radius)
 # Vertical x/z polygon, closed at the underside.
 extrude([(x,A+.034,z) for x,z in outline],(0,.641,0),cornice)
 finish('眉板  /  Continuous tangent corners',.0026,3)
 rims=[(0,.049),(.0,.004),(-.0004,-.002),(-.0023,-.0061),(-.0048,-.0083),(-.010,-.0093),
       (-.061,-.0093),(-.0651,-.0083),(-.0688,-.0061),(-.0709,.0),(-.0711,.033),(-.073,.0357)]
 strip=[]
 for off,y in rims:strip.extend([(x,A+y,z) for x,z in path(radius+off)])
 n=len(outline)
 ix=[]
 for i in range(len(rims)-1):
  for j in range(n-1):
   u=i*n+j
   ix.append((u,u+n,u+n+1,u+1))
 part(strip,ix,arch,True)
 round_path([(x,A+.032,z) for x,z in path(radius-.073)],.00243,line,8)
 # Front step at the shoulder. Antique white return distinct from the shadow.
 slab(0,A+.004,8.318,8.092,.05,.024,arch)
 finish('Round-over and cove at crown')
def wordmark():
 # Optical positions measured at 180.8 s. They differ a little from
 # uniform character spacing, particularly beside the two numerals.
 centres=(-2.56,-2.056,-1.581,-1.137,-.694,-.267,.203,.688,1.158,1.585,2.051,2.536)
 widths=(.234,.251,.239,.195,.2,.223,.244,.218,.25,.224,.218,.272)
 prism=[]
 for j,(ch,x,w) in enumerate(zip('SNH48THEATER',centres,widths)):
  z=8.51
  m=lit('Marquee · RGB %02d'%j,'8bcaff',2.344)
  prism.append(m)
  # Thin cast returns, silver reveal and opal face.
  for y,d,margin,mt,bevel in [(A+.007,.046,.017,brassrim,.0028),(A-.039,.047,.008,acrylic,.0021),(23.645,.021,0,m,.0019)]:
   txt=text(ch,(x,y,z),w+margin,.298+margin,mt,0,'arial.ttf',d,bevel)
   txt.name='SNH48 THEATER · %02d · '%(j+1)+('face' if mt==m else ('side' if mt==acrylic else 'return'))
  # Twin stand-offs in the strokes, hidden from the master frontal shot.
  u=x if ch=='T' else x-w*.391
  for h in (-.068,.069):
   tube((u,A-.002,z+h),(u,A+.04,z+h),.006,black,12)
 finish('Channel letters · stand-offs')
 return prism
def tabs(s):
 # Pleats have depth on the reverse. Uneven phase and relief increase at
 # the hem and settle under the rings rather than dangling as cylinders.
 def fold(u,v):
  wave=u*(6.23+.018*sin(v*13))*tau+.067*cos(v*7.2+3*u)
  low=(1-v)**5
  x=3.143-.056*low+.527*u+.026*sin(wave+.23)+.0067*sin(v*7+u*3.43)
  y=24.459+(.068+.033*low+.014*sin(v*3.982+u))*sin(wave)+.0123*sin(2*wave+1.39)+.032*cos(v*4+u)
  z=Z+.008+v*(7.914-Z)+.014*low*(1+.755*sin(wave+.591))+.0094*sin(v*7.286)*sin(wave+1.757)
  return V((x*s,y,z))
 n=201;m=52
 pts=[fold(i/n,j/m) for j in range(m+1) for i in range(n+1)]
 faces=[]
 for j in range(m):
  for k in range(n):
   i=j*(n+1)+k
   p=(i,i+1,i+n+2,i+n+1)
   faces.append(p if s>0 else p[::-1])
 part(pts,faces,ox,True)
 for u in [0,1]:
  round_path([fold(u,j/m) for j in range(m+1)],.0051,hem,12)
 for k in [.0,.013,.977]:
  round_path([fold(i/n,k)+V((0,-.0014,0)) for i in range(n+1)],.0018,hem,9)
 tube((s*3.031,24.49,7.965),(s*3.826,24.49,7.965),.016,black,24)
 for i in range(13):
  x=s*(3.143+.527*i/12)
  tor((x,24.49,7.965),.032,.004,stainless,18,0)
  tube(fold(i/12,1),(x,24.49,7.943),.007,hem,10)
 slab(s*3.804,24.756,6.553,.417,.065,2.597,back)
 finish('绒幕  /  Drawn crimson tabs · '+('left' if s<0 else 'right'))
def install():
 for s in sides:capital(s)
 lintel()
 for s in sides:tabs(s)
 light('Fascia light',(0,23.371,8.649),'efc8b4',8,(5.271,.233),(0,A,8.601))
 log('Proscenium cross sections')
 return wordmark()


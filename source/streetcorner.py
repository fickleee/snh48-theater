"""Jiaxing / Harbin corner, public street observations at 154–175 seconds
of BV11DNA6YEe3 (July 2026). These fittings are architectural shells.
The bronze tablet's fine print is unresolved and intentionally omitted.
"""
from joinery import *
from street import bronze,zinc,frame
U=V((0,0,1))
dark=mat('Corner • dark patinated brass','4c3b2e',.598,.641,noise=167)
lap=mat('Corner • oxidised beading','685442',.465,.689,noise=74)
edge=mat('Corner • worn brass','a48b62',.388,.726,noise=97)
back=mat('Corner • bituminous bed','312921',.773,noise=146)
tin=mat('Corner • tubular steel','a7a6a2',.477,.534,noise=92)
enamel=mat('Corner • ivory enamel','d3d2cf',.392,.23,noise=87,coat=.1)
shadow=mat('Corner • smoked face','191920',.23,.254,coat=.32)
graphite=mat('Corner • grommet','303136',.668,noise=142)
label=mat('Corner • ochre decal','c1aa51',.619,noise=92)
wine=mat('Corner • garnet','5f252c',.318,.237,coat=.31)
def plaque():
 # Street coordinates were checked against the largely obscured
 # 166.467 and 168.400 s views and the clearer earlier part of the turn.
 x,y,z=8.794,-.192,1.949
 w,h=.427,.468
 slab(x,y+.063,z,w-.044,.121,h-.043,back)
 smooth_box((x,y,z),(w,.034,h),.0068,dark,3)
 smooth_box((x,y-.0167,z),(w-.019,.012,h-.021),.0041,lap,3)
 smooth_box((x,y-.0226,z),(w-.046,.0041,h-.047),.0019,dark,3)
 for s in sides:
  # A shallow cast bevel with a double fillet.
  for r,t,m in [(.0053,.003,lap),(.0146,.00126,edge),(.0221,.0023,lap)]:
   yy=y-.0222 if r>.014 else y-.0171
   tube((x+s*(w*.5-r),yy,z-h*.5+r),(x+s*(w*.5-r),yy,z+h*.5-r),t,m,9)
   tube((x-w*.5+r,yy,z+s*(h*.5-r)),(x+w*.5-r,yy,z+s*(h*.5-r)),t,m,9)
  for k in sides:
   p=(x+s*(w*.5-.031),y-.0247,z+k*(h*.5-.031))
   axis_profile(p,(0,-1,0),[(0,.0079),(.0024,.0079),(.0031,.0063)],lap,14)
   screw((p[0],p[1]-.0031,p[2]),(0,-1,0),.00472,edge,back,.48*s+.089*k,False)
 o=finish('门右  ·  街角铜牌  /  Patinated tablet')
 o['Public frame']='BV11DNA6YEe3 / 156.867 s and 168.400 s'
 o['Basis']='Approximate dimensions. Only the name was reported, 2020-09-12. Current fine lettering unknown.'
 o['Anchor / m']=(x,y-.0247,z)
 title=text('星梦剧院',(x,y-.0258,z+.092),.225,.0437,edge,font='msyhbd.ttc',depth=.0021,edge=.00024,spacing=1.31)
 title.name='门右  ·  铭牌题名（字形推测）'
 title['Title source']='https://static.nfnews.com/content/202009/12/c4026523.html?enterColumnId=8019'
 # Do not add a legal designation or invent the text on the real object.

def case(p,d,n,scale=1.):
 # Low-profile shell, a dark end and a projecting sunshade. No internals.
 center=V(p);f=V(d).normalized();v=U.cross(f).normalized();up=f.cross(v)
 def Q(a,b,c):return center+scale*(v*a+f*b+up*c)
 def B(a,b,c,w,depth,h,m):
  box(Q(a,b,c),(w*scale,depth*scale,h*scale),m,Matrix([v,-f,up]).transposed())
 B(0,0,0,.112,.244,.097,enamel)
 B(0,.003,.052,.128,.314,.017,enamel)
 B(0,.118,.009,.106,.034,.087,shadow)
 B(0,.141,.009,.095,.016,.077,graphite)
 for s in sides:
  B(.06*s,.003,.043,.009,.32,.024,enamel)
  B(.055*s,-.039,.009,.005,.078,.022,tin)
  for t in [.066,-.086]:
   tube(Q(.054*s,t,-.019),Q(.06*s,t,-.019),.005*scale,tin,8)
 tube(Q(0,.151,.013),Q(0,.154,.013),.024*scale,shadow,24)
 tube(Q(0,.154,.013),Q(0,.155,.013),.016*scale,ink,18)
 for j in range(3):B(0,-.087+.016*j,-.05,.052,.007,.004,graphite)
 tube(Q(0,-.129,0),Q(0,-.143,0),.019*scale,graphite,14)
 foot=Q(0,0,-.061)
 orb(foot,(.033*scale,)*3,tin,12,7)
 tube(foot,V(n),.022*scale,tin,14)
 slab(n[0],n[1],n[2],.093*scale,.085*scale,.024*scale,enamel)
def fittings():
 x=9.812;y=-.638
 post(x,y,3.107,3.678,.0234,tin,18)
 post(x,y,3.621,3.665,.067,enamel,20)
 post(x,y,3.107,3.143,.053,zinc,18)
 for s in sides:
  n=V((x+s*.128,y,3.11))
  tube((x,y,3.118),n,.019,tin,12)
  case(n+V((s*.042,-.034,.111)),(s,-.621,-.393),n,.81)
 x=10.398;y=-.754
 for z in (3.651,4.483):
  # Corner-pole terminal covers and hinges, visible above the road sign.
  smooth_box((x,y-.226,z),(.338,.215,.444),.0097,enamel,3)
  smooth_box((x,y-.331,z),(.351,.027,.443),.007,tin,3)
  smooth_box((x,y-.346,z),(.333,.009,.419),.0035,enamel,2)
  for s in sides:
   slab(x+.17,y-.326,z+s*.144,.029,.042,.063,tin)
   tube((x-.141,y-.346,z+s*.16),(x-.141,y-.365,z+s*.16),.012,graphite,12)
  slab(x,y-.351,z-.161,.194,.002,.036,label)
  for j in range(2):slab(x,y-.3524,z-.156-.012*j,.142-j*.051,.001,.0035,graphite)
  for j in range(3):post(x-.101+.103*j,y-.248,z-.248,z-.216,.023,zinc,14)
 # Projecting cluster lower than the canopy and close to the street corner.
 p=V((x,y,2.547));b=V((9.737,-1.026,2.544))
 tube(p,b,.044,tin,20)
 tube(p-U*.121,p+U*.169,.151,tin,24)
 right=(p-b).normalized()
 for j in range(2):
  n=b+right*(.084+j*.391)+U*.056
  d=V((j*2-1,-.281,-.26))
  case(n+d*.059+U*.153,d,n,1.215)
  tail=n-d*.101+U*.166
  round_path([tail,tail-V((0,0,.071)),n+V((.053,0,.015)),n+V((.057,-.01,-.097)),n+V((.093,-.021,-.132)),n+V((.156,-.011,-.136)),n+V((.194,0,-.055))],.012,graphite,10)
 # Narrow post adjacent to the light box. The small burgundy face is
 # a distinctive identifier in the daylight and evening views.
 x=8.74;y=-1.49
 for z in [2.443,2.634]:
  post(x,y,z,z+.023,.112,tin,20)
  slab(x+.123,y,z,.086,.048,.032,frame)
 slab(x+.174,y,2.543,.041,.054,.239,tin)
 smooth_box((x+.244,y,2.638),(.243,.121,.106),.016,graphite,4)
 slab(x+.248,y-.061,2.647,.221,.008,.074,wine)
 slab(x+.247,y-.066,2.654,.164,.005,.029,shadow)
 finish('街角  ·  挑臂与壳体  /  Pole brackets and housings')
def returnarm():
 # Profile at the corner across the intersection, July walk at 108 s.
 a=V((8.492+3.31,-11.151,5.725))
 tube(a,a+V((.19,0,-.129)),.043,tin,14)
 for j in range(2):
  base=a-V((.053+.113*j,0,0))
  tube(base-V((.022,0,0)),base+V((.022,0,0)),.052,graphite,14)
 case(a+V((.181,.033,-.195)),(.672,.34,-.31),a,1.19)
 smooth_box((8.492,-11.302,4.716),(.269,.229,.357),.015,enamel,3)
 smooth_box((8.492,-11.419,4.716),(.244,.014,.319),.006,tin,2)
 for i in range(3):
  slab(8.492,-11.43,4.622+.018*i,.131,.007,.0065,graphite)
 for k in (4.927,5.725):
  post(8.492,-11.151,k-.057,k+.052,.103,tin,18)
 for j in range(3):
  x=19.081;y=7.
  if j==0:post(x,y,.017,12.685,.132,tin,24,.088)
  post(x,y,11.531+j*.46,11.617+j*.46,.112,graphite,14)
  tor((x,y,11.571+j*.46),.113,.009,zinc,17,2)
 finish('街对面  ·  路灯与招牌支架')
def add():
 coll('05  ·  哈尔滨路  /  Cables and street furniture')
 plaque()
 fittings()
 returnarm()


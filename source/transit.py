"""Secondary street geometry and passing-through cars for scale. No real plates."""
from core import *
from street import concrete,cream,zinc,frame,opal,reflect,road,bronze,signbulb,pavement
from district import roadpaint,yellow,oldwall,cable,litwhite
from blocks import edge,alum,indoor
from props import scooter
coll('07  ·  里弄  /  Neighbourhood')
paint=[mat('Body enamel '+c,c,.228,.531,coat=.68) for c in ['e7e3da','36373d','d0d0d0','1f2a38','42536b','52222a']]
carwindow=mat('Car glazing','182430',.095,.556,coat=.786)
headlamp=lit('Headlight','ddf8ff',9.1)
brakelamp=lit('Stop lights','ff1103',5.326)
tail=mat('Rear reflector','ac2011',.25,.465,coat=.56)
signal=lit('Parking lamps','fa9e31',2.574)
registration=mat('Plate','488273',.37,.18,.063)
def transport(x,y,angle,col=0,on=False,van=False):
 # Only moving cars need a separate mechanical assembly.
 moving=(x==13.61 or x==42.71)
 wheels=[]
 colour=paint[col%len(paint)]
 # Body shell lofted in sections from tail to nose. Forward along x.
 sets=[(-2.267,.722,.606,.994),(-2.231,.831,.446,1.085),(-2.117,.883,.348,1.121),(-1.742,.923,.244,1.114),(-1.17,.929,.216,1.103),(-.181,.927,.216,1.057),(.687,.934,.206,1.023),(1.406,.941,.218,.987),(1.957,.912,.24,.902),(2.199,.861,.268,.826),(2.243,.721,.317,.732)]
 def loft(rows,window=False):
  pts=[];faces=[]
  for X,W,A,H in rows:
   Z=[(0,H+.039),(.71,H+.017),(.895,H-.017),(.97,H-.073),(1,H*.836+A*.164),(.986,A*.409+H*.591),(.969,A+.084),(.91,A+.015),(.67,A),(0,A)]
   if window:Z=[(0,H+.038),(.77,H+.012),(.858,H),(.897,H-.027),(.921,H*.811+A*.189),(.965,A*.546+H*.454),(.994,A+.057),(1,A),(.85,A-.05),(0,A-.05)]
   Z+= [(-a,b) for a,b in Z[1:-1][::-1]]
   pts.extend((X,W*Y,z) for Y,z in Z)
  n=len(Z)
  for j in range(len(rows)-1):
   for i in range(n):
    k=i+j*n;l=(i+1)%n+j*n;faces.append((k,k+n,l+n,l))
  faces.extend([tuple(range(n)),tuple(range(len(pts)-1,len(pts)-n-1,-1))])
  part(pts,faces,carwindow if window else colour,True)
 loft(sets)
 roof=1.853 if van else 1.453
 if van:top=[(-2.144,.839,.981,1.692),(-1.969,.889,.954,1.806),(-1.625,.896,.951,1.851),(-.683,.905,.934,1.868),(.503,.904,.938,1.823),(.685,.899,.954,1.736),(1.598,.851,.93,1.098)]
 else:top=[(-1.907,.806,.993,1.096),(-1.761,.873,.996,1.196),(-1.17,.894,.996,1.419),(-.681,.905,.986,1.471),(-.223,.915,.963,1.473),(.282,.907,.933,1.428),(.436,.89,.946,1.374),(1.292,.864,.895,1.005)]
 loft(top,True)
 def roofsheet():
  for s in sides:
   pipe([(X,s*W*.787,H+.021) for X,W,A,H in top],.019,colour,8)
   for (X,W,A,H),(X1,W1,A1,H1) in zip(top,top[1:]):
    q=top.index((X,W,A,H))
    if q>=(1 if van else 2) and q<=(4 if van else 4):
     part([(X,s*W*.802,H+.022),(X1,s*W1*.802,H1+.022),(X1,0,H1+.048),(X,0,H+.048)],[(0,1,2,3) if s>0 else (0,3,2,1)],colour,True)
   pipe([(X,W*s,A+.007) for X,W,A,H in top],.012,edge,8)
   for k in [1,2,4,-1]:
    X,W,A,H=top[k]
    if k<0:X1,W1,_,H=top[-2]
    else:X1,W1=X+(-.144 if k==1 else .022),W
    beam((X,s*W,A),(X1,s*W1*.857,H-.013),.088 if k!=4 else .079,.083,colour if k!=4 else ink)
 roofsheet()
 for s in sides:
  for k in [-1,1]:
   X=k*1.443;Y=.92*s
   if moving:
    v0=len(verts);f0=len(faces)
   tor((X,Y-.04*s,.321),.266,.084,rubber,32,1)
   tube((X,Y,.321),(X,Y+.067*s,.321),.232,ink,25)
   tor((X,Y+.077*s,.321),.209,.018,edge,24,1)
   tube((X,Y+.067*s,.321),(X,Y+.091*s,.321),.069,edge,14)
   for i in range(9):
    a=i*tau/9
    beam((X,Y+.081*s,.321),(X+.221*cos(a),Y+.079*s,.321+.221*sin(a)),.036,.041,edge)
   if moving:
    pp=V((X,Y,.321))
    d=D.meshes.new('Alloy wheel')
    d.from_pydata([V(v)-pp for v in verts[v0:]],[],[tuple(t-v0 for t in f) for f in faces[f0:]])
    for m in ml:d.materials.append(m)
    d.polygons.foreach_set('material_index',np.asarray(mi[f0:],dtype=np.int32))
    d.polygons.foreach_set('use_smooth',np.asarray(sm[f0:],dtype=np.bool_));d.update()
    wheels.append(obj('Wheel',d,pp))
    del verts[v0:];del faces[f0:];del mi[f0:];del sm[f0:]
   pts=[(X+.404*cos(i*pi/16),Y+.031*s,.309+.409*sin(i*pi/16)) for i in range(17)]
   pipe(pts,.021,rubber,7)
  slab(0,.915*s,.261,2.179,.043,.069,ink)
  for X in (-.996,-.023,.913):
   pipe([(X-.138,.914*s,.298),(X,.925*s,.837),(X-.018,.899*s,1.053)],.005,ink,6)
   if X<.5:orb((X+.127,.924*s,.886),(.092,.026,.017),edge)
  tube((.773,.856*s,1.024),(.681,1.043*s,1.077),.019,ink,8)
  orb((.672,1.037*s,1.111),(.11,.144,.053),colour)
  orb((.601,1.056*s,1.113),(.048,.111,.044),reflect)
  orb((2.199,.644*s,.732),(.083,.232,.086),edge)
  orb((2.243,.651*s,.746),(.068,.19,.040),headlamp if on else cream)
  orb((2.229,.801*s,.698),(.044,.049,.022),signal if on else bronze)
  orb((-2.217,.658*s,.86),(.077,.178,.091),tail)
  orb((-2.251,.654*s,.875),(.069,.157,.027),brakelamp if on else tail)
  if van:
   post(-2.211,.792*s,.86,1.673,.047,tail)
  slab(2.191,.62*s,.422,.106,.199,.044,jet)
 slab(2.237,0,.587,.06,.974,.256,ink)
 for j in range(5):slab(2.281,0,.531+j*.027,.014,.91,.011,zinc)
 for s in sides:
  slab(2.277*s,0,.563,.039,.437,.134,registration)
  for k in range(6):slab(2.298*s,(k-2.5)*.065,.552,.002,.028,.054,cream)
 slab(-2.27,0,.815,.042,1.313,.036,edge)
 slab(-2.244,0,.377,.126,1.556,.066,ink)
 o=finish('Lane · MPV' if van else 'Lane · sedan')
 o.location=(x,y,-.025);o.rotation_euler.z=angle
 lamps=[]
 if on:
  def P(X,Y,Z):return V((x,y,-.026))+Euler((0,0,angle)).to_matrix()@V((X,Y,Z))
  for s in sides:
   lamps.append(light('Headlamps',P(2.378,.672*s,.72),'deefff',67,.074,P(5.379,s*.898,-.072),'SPOT',44,.74))
   lamps.append(point('Tail lamps',P(-2.382,.676*s,.804),'ff1908',4,.136))
 if moving:
  # Wheel rolling at ground speed. The empty parent carries both the body and the headlamp rig.
  guide=obj('Traffic · north lane' if x==13.61 else 'Traffic · east lane',None)
  for l in lamps+[o]:l.parent=guide
  for wheel in wheels:wheel.parent=o
  a,b,speed=(1,600,4.67) if x==13.61 else (1993,2160,4.724)
  for t in range(a,b+1):
   # Slight braking near the stop mark, independent of the shot boundary.
   dt=(t-a)/24
   dist=speed*dt-(.152*max(0,dt-7.)**2 if x==13.61 else 0)
   if x==13.61 and t>345:
    dt=(t-345)/24
    dist=4.67*344/24-.152*(344/24-7.)**2+2.44*dt+.128*dt**2
   guide.location=V((cos(angle),sin(angle),0))*dist
   guide.keyframe_insert(data_path='location',frame=t)
   for wheel in wheels:
    wheel.rotation_euler.y=dist/.347
    wheel.keyframe_insert(data_path='rotation_euler',frame=t)
for p in [(-18.762,-3.159,.019,0,False,True),(-27.185,-5.166,.012,4,True),(-36.212,-8.428,pi,2,True),
          (16.463,12.987,pi*.501,3,False),(13.61,52.476,-pi/2,0,True),(16.535,56.313,pi/2,3,True),
          (11.975,-34.421,-pi*.494,4,True),(16.871,-42.617,pi/2,3,True),(15.626,-56.45,-pi/2,2,True),
          (42.71,-3.647,pi,0,True),(55.124,-10.278,.015,2,True)]:
 transport(*p)
# Street furniture, tree pits and local transport
for k in range(10):
 x=18.45+rng.uniform(-.065,.038);y=3.997+k*.703
 if k in [5,8]:continue
 scooter(x,y,rng.uniform(-.4,.04),k%4)
for j in (0,1,2):
 scooter(-18.741-j*.881,-.951,rng.uniform(-1.531,-1.27),j%3)
coll('05  ·  哈尔滨路  /  Cables and street furniture')

for j in range(12):
 z=.461+j*.061
 for t in range(30):
  a=t*tau/30
  x=10.398+.145*cos(a);y=-.754+.145*sin(a)
  m=yellow if (int(t+j*1.756)%10)<5 else ink
  slab(x,y,z,.04,.007,.066,m,(0,0,a+pi/2))
for y in (2.967,6.513,12.22,19.006,27.623):
 slab(11.261,y,-.019,.286,.641,.016,edge)
 for j in range(15):slab(11.268,y-.276+j*.04,-.011,.221,.017,.008,ink)
for (x,y) in [(10.398,-.754),(10.78,12.352)]:
 for i in range(2):
  slab(x+.162,y-.279,3.826+.672*i,.467,.242,.616,cream)
  slab(x+.162,y-.413,3.826+.672*i,.395,.015,.55,alum)
  for k in range(9):slab(x+.118,y-.427,3.634+.672*i+.019*k,.244,.01,.005,ink)
  for k in range(3):
   pipe([(x+.062+.079*k,y-.355,3.56+i*.674),(x+.062+.079*k,y-.355,3.333+i*.674),(x-.106,y-.253-.03*k,3.267+i*.657),(x-.16,y-.184-.03*k,3.72+i*.687)],.008,cable,8)
for k in range(3):
 x=-5.841+1.789*k
 slab(x,-1.577,.112,.373,.294,.012,zinc)
 for j in range(6):slab(x-.134+.054*j,-1.577,.12,.021,.24,.008,ink)
finish('Banding • connections • pavement covers',.001,1)
log('Street assets')

# A worn stop mark near the pair of white cross-lines.
t=text('停',(13.68,1.54,-.026),1.337,1.682,roadpaint,font='simhei.ttf',depth=.001,edge=0)
t.rotation_euler=(0,0,pi);t.location=(13.68,1.54,-.027)
def scuffed(m):
 a=m.node_tree.nodes['Principled BSDF']
 tc=node(m,'ShaderNodeTexCoord',-1828,-709);tc.object=anchor
 q=node(m,'ShaderNodeTexNoise',-1467,-763)
 q.inputs['Scale'].default_value=21.7;q.inputs['Detail'].default_value=5.5;q.inputs['Roughness'].default_value=.756
 link(m,tc.outputs['Object'],q.inputs[0])
 v=node(m,'ShaderNodeMapRange',-1007,-731)
 v.inputs['From Min'].default_value=.377;v.inputs['From Max'].default_value=.453
 link(m,q.outputs[0],v.inputs[0])
 p=node(m,'ShaderNodeMixShader',272,56)
 t=node(m,'ShaderNodeBsdfTransparent',-70,462)
 link(m,v.outputs[0],p.inputs[0]);link(m,t.outputs[0],p.inputs[1]);link(m,a.outputs[0],p.inputs[2])
 o=m.node_tree.nodes['Material Output'];o.location=(547,98);link(m,p.outputs[0],o.inputs[0])
 a.inputs['Coat Weight'].default_value=.35;a.inputs['Coat Roughness'].default_value=.237
from props import roadline
for m in [roadpaint,roadline]:scuffed(m)


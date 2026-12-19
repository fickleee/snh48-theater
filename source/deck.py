"""The stage is cut around the six moving units, not a plane below them.
The outline and joints are 2026 estimates. Internal frames, jacks, abrasion,
tape details and the hidden returns are scenic interpretations.
"""
from joinery import *
from stageplan import F,Z,GRID_X as X,GRID_Y as Y,apron,roofpoints,direction,ARCH_Y
from hall import trim,nosing,floor,stainless,ivory,grip,reflector
from shapely import Polygon,constrained_delaunay_triangles,get_parts,orient_polygons
from terrace import strip
from functools import lru_cache
base=mat('Deck · black box','151517',.472,.122,noise=103)
skirt=mat('Deck · satin fascia','19171a',.414,.279,noise=58,coat=.141)
brushed=mat('Deck · extruded edge','998975',.341,.738,noise=207)
silverline=mat('Deck · line reflector','c6b58d',.477,.315,noise=171,coat=.166)
mark=mat('Deck · bone spiking','d2c195',.51,noise=138)
blackmark=mat('Deck · black spiking','282428',.649,noise=367)
patina=mat('Deck · aged seam','645241',.516,.282,noise=99)
laminate=mat('Deck · end grain','75391d',.571,noise=161)
screws=mat('Deck · countersunk head','6f675e',.218,.796)
cut=mat('Deck · paper edge','bc9c64',.628,noise=278)
fix=mat('Deck · zinc','979189',.263,.829)
stone=mat('Wings · grey vinyl','716c69',.618,noise=212)
rng=random.Random(120544)
def varnish():
 bs=floor.node_tree.nodes['Principled BSDF'];bs.location=(1131,459)
 floor.node_tree.nodes['Material Output'].location=(1442,490)
 p=bs.inputs
 # Long skid marks break up the mirror gloss at glancing angles.
 tex=node(floor,'ShaderNodeTexCoord',-1897,-713);tex.object=anchor
 factors=[]
 for j,(a,scale) in enumerate(((.256,(1.8,203.,.1)),(1.832,(1.3,346.,.14)),(-.823,(1.9,214.,.12)),(0.,(1.72,1.62,.54)))):
  zh=-811-j*402
  r=node(floor,'ShaderNodeVectorRotate',-1657,zh);r.rotation_type='Z_AXIS'
  r.inputs['Angle'].default_value=a
  link(floor,tex.outputs['Object'],r.inputs['Vector'])
  v=node(floor,'ShaderNodeVectorMath',-1447,zh);v.operation='MULTIPLY'
  v.inputs[1].default_value=scale
  link(floor,r.outputs[0],v.inputs[0])
  n=node(floor,'ShaderNodeTexNoise',-1191,zh)
  n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=2.61
  n.inputs['Roughness'].default_value=.578
  link(floor,v.outputs[0],n.inputs[0])
  rr=node(floor,'ShaderNodeMapRange',-922,zh);rr.interpolation_type='SMOOTHERSTEP'
  rr.inputs['From Min'].default_value=.649 if j<3 else .21
  rr.inputs['From Max'].default_value=.793 if j<3 else .763
  rr.inputs['To Max'].default_value=.684 if j<3 else .411
  link(floor,n.outputs[0],rr.inputs[0])
  factors.append(rr.outputs[0])
 def mathop(a,b,name,x,y):
  op=node(floor,'ShaderNodeMath',x,y);op.operation=name
  link(floor,a,op.inputs[0])
  if isinstance(b,float):op.inputs[1].default_value=b
  else:link(floor,b,op.inputs[1])
  return op.outputs[0]
 scuff=mathop(mathop(factors[0],factors[1],'MAXIMUM',-651,-885),factors[2],'MAXIMUM',-424,-1216)
 scuff=mathop(scuff,factors[3],'MULTIPLY',-161,-1406)
 added=mathop(scuff,mathop(factors[3],.23,'MULTIPLY',-209,-1681),'ADD',113,-1250)
 rough=mathop(p['Roughness'].links[0].from_socket,added,'ADD',618,168)
 link(floor,rough,p['Roughness'])
 coat=mathop(mathop(added,1.284,'MULTIPLY',325,-917),.159,'ADD',591,-854)
 link(floor,coat,p['Coat Roughness'])
 bump=node(floor,'ShaderNodeBump',493,-323)
 bump.inputs['Strength'].default_value=.286;bump.inputs['Distance'].default_value=.000418;bump.invert=True
 link(floor,p['Normal'].links[0].from_socket,bump.inputs['Normal'])
 link(floor,scuff,bump.inputs['Height']);link(floor,bump.outputs[0],p['Normal'])
 # A shallow amber stain warms the diffuse pass, keeping screen colours
 # neutral in the reflected coat.
 color=node(floor,'ShaderNodeMixRGB',368,584);color.blend_type='MIX'
 tone=node(floor,'ShaderNodeHueSaturation',14,641)
 tone.inputs['Saturation'].default_value=1.03
 tone.inputs['Value'].default_value=1.084
 link(floor,p['Base Color'].links[0].from_socket,tone.inputs['Color'])
 stain=node(floor,'ShaderNodeMixRGB',164,749)
 stain.inputs[0].default_value=.561
 stain.inputs[2].default_value=rgba('7d4326')
 link(floor,tone.outputs[0],stain.inputs[1])
 link(floor,stain.outputs[0],color.inputs[1])
 link(floor,mathop(scuff,.217,'MULTIPLY',186,-728),color.inputs[0])
 color.inputs[2].default_value=rgba('bf9862')
 link(floor,color.outputs[0],p['Base Color'])
def surface():
 # Constrained triangulation preserves the inner rectangle and tangent returns.
 path=roofpoints()
 outline=path+[(6.221,23.785),(7.23,23.785),(7.23,26.924),(-7.23,26.924),(-7.23,23.785),(-6.221,23.785)]
 hole=[(X[0],Y[0]),(X[-1],Y[0]),(X[-1],Y[-1]),(X[0],Y[-1])]
 poly=Polygon(outline,[hole])
 assert poly.is_valid
 mesh=orient_polygons(constrained_delaunay_triangles(poly))
 coords={};faces=[]
 for tri in get_parts(mesh):
  f=tuple(coords.setdefault((x,y,Z),len(coords)) for x,y in list(tri.exterior.coords)[:3])
  faces.append(f)
 assert abs(sum(t.area for t in get_parts(mesh))-poly.area)<1e-6
 part(list(coords),faces,floor)
 part([(x,y,Z-.116) for x,y,_ in coords],[f[::-1] for f in faces],base)
 for outline0 in (outline,hole[::-1]):
  part([(x,y,z) for x,y in outline0 for z in (Z-.116,Z)],
   [(2*i,2*j,2*j+1,2*i+1) for i in range(len(outline0)) for j in [(i+1)%len(outline0)]],laminate)
 fixed=finish('台口  /  Sprung timber, true aperture')
 fixed['Height']=Z;fixed['Open void area']=round(Polygon(hole).area,3)
 # The side cheeks return behind the edge of the narrow thrust.
 def inset(t):
  pts=[]
  for i,(x,y) in enumerate(path):
   a,b=path[max(0,i-1)],path[min(len(path)-1,i+1)]
   q=atan2(b[1]-a[1],b[0]-a[0])
   pts.append((x-sin(q)*t,y+cos(q)*t))
  return pts
 for a,b,z,h,m in [
  (-.002,.038,Z-.033,.029,laminate),(-.004,.025,Z-.014,.013,trim),
  (-.001,.013,Z-.053,.017,base),(.003,.022,Z-.803,.752,skirt),
  (.013,.027,F+.001,.114,base),(.0,.014,Z-.801,.007,blackmark)]:
  strip(inset(a),inset(b),z,z+h,m)
 round_path([(x,y,Z-.008) for x,y in path],.0068,cut,12)
 for s in sides:
  slab(s*6.203,23.416,(Z+F)/2,.036,.75,Z-F,skirt)
  slab(s*6.689,23.812,(Z+F)/2,1.077,.066,Z-F,skirt)
  slab(s*7.206,25.361,(Z+F)/2,.041,3.113,Z-F,skirt)
 # Fine joints in the flexible ply and dark countersinks.
 for i in range(-8,9):
  x=.696*i+.054;y=apron(x);a=direction(apron,x)
  n=V((sin(a),-cos(a),0));t=V((cos(a),sin(a),0))
  box(V((x,y,Z-.435))-n*.002,(.0036,.008,.719),base,(0,0,a))
  for s in sides:
   for j,z in enumerate((Z-.068,Z-.414,Z-.791)):
    p=V((x,y,z))+s*.021*t
    screw(p,n,.0039,screws,jet,.394*i+.26*s*j)
 # Front area floor, return to the grey aisle behind the speakers.
 slab(0,20.89,F-.0031,17.72,12.76,.0069,stone)
 finish('Apron · curved fascia, capping, wings, pit vinyl')
def spike(x,y,dx,dy,w,m,z=Z+.0008):
 # Slivers of paper tape with small hand-torn ends, not flat black ruled lines.
 length=hypot(dx,dy);v=V((dx/length,dy/length,0))
 cross=V((-v.y,v.x,0))
 p=V((x,y,z));pts=[]
 for sign in (1,-1):
  b=p if sign==1 else p+length*v
  for i in range(11):
   u=sign*(-.5+i/10)
   j=rng.uniform(-.0016,.0016)
   pts.append(b+cross*(u*w)+v*j)
 # Rotate to CCW at the upper face.
 part(pts,[tuple(reversed(range(len(pts))))],m)
def lip_marks():
 # Dark splice at the centre, short ivory ticks elsewhere. Approximate
 # spacing is taken from the uncropped move in the November relay.
 for j in range(-10,11):
  x=.114+j*.532;y=apron(x);a=direction(apron,x)
  p=V((x,y,Z+.00065))
  t=V((cos(a),sin(a),0));n=V((-sin(a),cos(a),0))
  sign=p+n*(.119 if j%2 else .135)
  v=sign-.037*t
  spike(v.x,v.y,.074*t.x,.074*t.y,.033,blackmark)
  v=sign-.019*t
  spike(v.x,v.y,.038*t.x,.038*t.y,.009,mark,Z+.00113)
  if not j%2:
   v=sign+n*.042
   spike(v.x,v.y,n.x*.052,n.y*.052,.013,mark)
  for k in sides:
   q=p+n*.022+t*(.117*k)
   post(q.x,q.y,Z-.001,Z+.00056,.0047,patina,18)
 for s in sides:
  for i in range(9):
   x=s*(5.39+.13*sin(i*.642));y=21.035+.262*i
   spike(x,y,.061,.0017,.016,patina)
   if i%2:
    spike(x+.028,y-.026,-.001,.053,.012,mark,Z+.0012)
 finish('Spike tape · worn returns and station ticks')
def baseframes():
 # Inner black box and guides remain under the surface. The lift assemblies
 # do not intersect an uninterrupted sheet of floor when raised.
 slab((X[0]+X[-1])/2,(Y[0]+Y[-1])/2,F+.024,X[-1]-X[0]+.086,Y[-1]-Y[0]+.084,.043,jet)
 for x in (X[0]-.013,X[-1]+.013):
  slab(x,(Y[0]+Y[-1])/2,(F+Z-.096)/2,.024,Y[-1]-Y[0]+.02,Z-F-.096,base)
 for s in sides:
  slab((X[0]+X[-1])/2,(Y[0]+Y[-1])/2+s*((Y[-1]-Y[0])/2+.019),(F+Z-.085)/2,X[-1]-X[0]+.024,.037,Z-F-.085,base)
 for i in range(3):
  for j in range(2):
   c=(X[i]+X[i+1])/2;v=(Y[j]+Y[j+1])/2
   for sx in sides:
    for sy in sides:
     x,y=c+sx*.581,v+sy*.412
     slab(x,y,F+.061,.153,.151,.032,grip)
     post(x,y,F+.064,Z-.24,.059,stainless,28)
     tor((x,y,Z-.249),.058,.0052,blackmark,26)
     for u in sides:post(x+.058*u,y+.061*sy,F+.077,F+.088,.009,fix,6)
 finish('Subdeck · lift frames and masks',.0007,2)
def carriage(i,j):
 w=X[i+1]-X[i]-.010;d=Y[j+1]-Y[j]-.010
 px=(X[i]+X[i+1])/2;py=(Y[j]+Y[j+1])/2
 # Local origin at the centre of the upper surface. Z motion, no scripts.
 tag=('前','后')[j]+('左','中','右')[i]
 carriage=obj('升降台  ·  '+tag,None,(px,py,Z))
 carriage.empty_display_type='CUBE';carriage.empty_display_size=.22
 carriage.lock_location=(True,True,False);carriage.lock_rotation=(True,True,True);carriage.lock_scale=(True,True,True)
 carriage['Deck index']=j*3+i
 carriage['Projection X / house']=px;carriage['Projection Y / house']=py
 carriage['Rest height / house']=Z
 carriage['Note']='Move along Z. Travel and hidden fittings are inferred.'
 def attach(name,r=0,segs=2):
  child=finish(tag+' · '+name,r,segs)
  child.parent=carriage
  return child
 slab(0,0,-.029,w,d,.058,floor)
 plate=attach('Maple',.0019,3)
 # Framing and a deep, dark moving valance. It covers the unit to .48 m above deck.
 for t in sides:
  slab(t*(w/2-.019),0,-.304,.033,d-.007,.501,base)
  slab(0,t*(d/2-.017),-.304,w-.052,.03,.501,base)
  slab(t*(w/2-.003),0,-.051,.005,d-.003,.069,skirt)
  slab(0,t*(d/2-.003),-.051,w-.011,.005,.069,skirt)
  for v in (-.412,.412):
   slab(t*.581,v,-.082,.166,.151,.045,grip)
   post(t*.581,v,-.687,-.069,.037,fix,24)
   tor((t*.581,v,-.106),.046,.006,grip,28)
 for u in (-.609,0,.609):
  slab(u,0,-.09,.077,d-.098,.071,stainless)
 for k in sides:slab(0,k*.411,-.124,w-.109,.055,.042,stainless)
 attach('Moving skirt and carriers',.0013)
 # Paired seam highlights frame the thin dark gaps seen during the dance.
 for t in sides:
  for ii,(cx,cy,dx,dy) in enumerate(((t*(w/2-.0087),0,.016,d-.002),(0,t*(d/2-.0087),w-.034,.016))):
   slab(cx,cy,.00004,dx,dy,.00096,silverline)
   for k in range(6 if ii else 5):
    u=.104+(k/(5 if ii else 4))*((w if ii else d)-.208)
    x=cx+(u-w/2 if ii else 0);y=cy+(0 if ii else u-d/2)
    post(x,y,.00042,.00085,.00281,patina,14)
    if k in (0,2,4):
     screw((x,y,.00077),(0,0,1),.00217,screws,jet,.643*i*.527*k)
  # Scuffs interrupt the specular seam and the narrow reflective tape.
  for k in range(11):
   h=rng.uniform(.01,.126);x=rng.uniform(-w/2+.031,w/2-.046-h)
   spike(x,t*(d/2-.009),h,.0,rng.uniform(.002,.008),mark if k%3 else patina,.00061)
   h=rng.uniform(.017,.119);y=rng.uniform(-d/2+.03,d/2-.048-h)
   spike(t*(w/2-.008),y,0,h,.006,mark if k%4 else patina,.00062)
  for corner in sides:
   x=t*(w/2-.033);y=corner*(d/2-.033)
   post(x,y,.00002,.00063,.0068,patina,18)
   screw((x,y,.00051),(0,0,1),.0046,fix,blackmark,.32*corner-i)
 attach('Seam strips · tab screws and spiking')
 return carriage


STAIR_START=21.489
STAIR_RUN=.251
STAIR_TOP=STAIR_START+3*STAIR_RUN
def wings():
 # Four risers at the side lobe, climbing towards the rear display.
 # The deck returns through a cut-out behind the last tread.
 # The house-left landing is visible in the 22 November recording.
 # A second full-size landing across the right exit would close the door.
 for s in (-1,):
  X0=7.021;X1=8.309;x=s*(X0+X1)/2;w=X1-X0
  for j in range(4):
   rise=(Z-F)/4;z=F+rise*(j+1)
   y=STAIR_START+STAIR_RUN*j
   end=y+STAIR_RUN if j<3 else 23.735
   slab(x,(y+end)/2,(z+F-.022)/2,w,end-y,z-F-.022,laminate)
   slab(x,(y+end)/2,z-.011,w,end-y,.022,floor)
   slab(x,y-.002,z-.026,w+.005,.007,.053,trim)
   slab(x,y+.011,z+.0006,w+.005,.033,.0028,brushed)
   slab(x,y+.017,z+.0021,w-.014,.014,.0016,nosing)
   for k in range(3):slab(x,y+.01+.004*k,z+.003,w-.016,.0015,.0009,cut)
   for k in sides:
    screw((x+k*(w*.5-.079),y+.024,z+.0028),(0,0,1),.0039,fix,jet,.27*j)
   for k in range(6):
    slab(x-.5*w+(k+.5)*w/6,y-.00065,z-.129,.0018,.0016,.117,trim)
  # Scribed infill follows the round side of the stage; a strip of dark
  # metal protects the return behind this landing.
  edges=[(u,v) for u,v in roofpoints() if u>0 and v>STAIR_TOP]
  y0=edges[0][1];x0=edges[0][0]
  left=[(s*x0,STAIR_TOP)]+[(s*u,v) for u,v in edges]+[(6.221*s,23.735)]
  right=[(X0*s,v) for x,v in left]
  strip(left,right,Z-.081,Z-.0001,floor)
  slab(s*(X1-.009),22.991,(Z+F)/2,.019,1.491,Z-F,base)
 # House right: the small cut behind the lobe is visible on Nov 5
 # part 9. The short black return here is an inferred connection.
 for j in range(4):
  h=(Z-F)*.25;z=F+(4-j)*h;x=6.22+j*.251
  slab(x+.1255,23.422,(F+z-.019)/2,.251,.73,z-.019-F,base)
  slab(x+.1255,23.422,z-.0095,.251,.73,.019,skirt)
  slab(x+.234,23.422,z+.001,.035,.73,.0037,brushed)
  slab(x+.231,23.422,z+.0036,.018,.719,.002,cut)
  for y in (23.124,23.675):screw((x+.232,y,z+.004),(0,0,1),.00234,brushed,jet,.42)
 for s in sides:
  # The back wall, wing pockets and an unlit return behind the proscenium.
  slab(s*6.514,24.794,7.488,4.671,.56,4.876,jet)
  if s<0:slab(s*7.109,23.953,4.918,2.13,.43,.886,base)
 slab(0,27.045,8.401,17.78,.292,7.842,jet)
 slab(0,25.653,10.735,17.004,2.51,2.857,jet)
 finish('侧阶  /  Wing steps, infill, pockets and rear shell')
def install():
 varnish()
 surface()
 lip_marks()
 baseframes()
 for j in (0,1):
  for i in range(3):carriage(i,j)
 wings()
 log('Six independent lift assemblies')


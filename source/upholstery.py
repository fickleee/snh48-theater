"""Turned timber, velour, welted seat profiles and metalwork.
Proportions checked on Team NII, 5 November, part 9, 26:19 and 26:32.
Construction under the seats and seam design are inferred from the visible shell.
"""
from joinery import *

def coloured_ramp(m,src,entries,x,y):
 r=node(m,'ShaderNodeValToRGB',x,y)
 link(m,src,r.inputs[0])
 e=r.color_ramp.elements
 for i,(pos,col) in enumerate(entries):
  a=e[i] if i<2 else e.new(pos);a.position=pos;a.color=rgba(col)
 r.color_ramp.interpolation='EASE'
 return r.outputs[0]
def grain_wood():
 # The grain is volumetric. End cuts show the annual rings instead of a
 # stretched duplicate of a flat photograph. Each arm shifts along the grain.
 m=mat('Beech · turned long grain','cb8d46',.359,.013,coat=.263)
 t=node(m,'ShaderNodeTexCoord',-2130,111)
 info=node(m,'ShaderNodeObjectInfo',-2162,751)
 def vec(kind,a,b,x,y):
  f=node(m,'ShaderNodeVectorMath',x,y);f.operation=kind
  link(m,a,f.inputs[0])
  if isinstance(b,tuple):f.inputs[1].default_value=b
  else:link(m,b,f.inputs[1])
  return f.outputs[0]
 def grain(a,k,x,y):
  f=node(m,'ShaderNodeTexNoise',x,y)
  link(m,a,f.inputs[0])
  f.inputs['Scale'].default_value=k
  f.inputs['Detail'].default_value=3.27;f.inputs['Roughness'].default_value=.532
  return f
 v=vec('MULTIPLY',info.outputs['Random'],(.073,1.96,-.019),-1942,736)
 p=vec('ADD',t.outputs['Object'],v,-1761,433)
 p=vec('ADD',p,(.061,0,-.695),-1553,371)
 wobble=grain(vec('MULTIPLY',p,(1.,.328,1.),-1381,651),19,-1184,721)
 disp=vec('MULTIPLY',wobble.outputs[1],(.017,.006,.013),-1002,685)
 q=vec('ADD',p,disp,-814,476)
 q=vec('MULTIPLY',q,(1,.003,1.),-618,521)
 ring=node(m,'ShaderNodeTexWave',-422,507)
 ring.wave_type='RINGS';ring.rings_direction='Y';ring.wave_profile='SIN'
 ring.inputs['Scale'].default_value=81.67;ring.inputs['Distortion'].default_value=3.16
 ring.inputs['Detail Scale'].default_value=2.44;ring.inputs['Detail'].default_value=4.339
 link(m,q,ring.inputs[0])
 tone=coloured_ramp(m,ring.outputs[0],[(.017,'ad6a2e'),(.914,'d89a52'),(.104,'c9914b'),(.651,'d69c53')],-188,531)
 fine=grain(vec('MULTIPLY',p,(1.7,.041,1.89),-1297,-15),697,-1033,-84)
 flecks=coloured_ramp(m,fine.outputs[0],[(.184,(.24,.148,.085)),(.747,(1.154,1.149,1.139)),(.397,(.822,.783,.734))],-774,-61)
 brown=node(m,'ShaderNodeMixRGB',62,287);brown.inputs[0].default_value=.809;brown.blend_type='MULTIPLY'
 link(m,tone,brown.inputs[1]);link(m,flecks,brown.inputs[2])
 f=node(m,'ShaderNodeBump',2,-151);f.inputs['Strength'].default_value=.198;f.inputs['Distance'].default_value=.000233
 link(m,fine.outputs[0],f.inputs['Height'])
 rough=node(m,'ShaderNodeMapRange',-312,-246);rough.inputs['To Min'].default_value=.195;rough.inputs['To Max'].default_value=.495
 link(m,fine.outputs[0],rough.inputs[0])
 p=m.node_tree.nodes['Principled BSDF'];p.location=(332,295)
 m.node_tree.nodes['Material Output'].location=(636,345)
 a=p.inputs
 a['Coat Roughness'].default_value=.182
 a['Specular IOR Level'].default_value=.334
 a['Anisotropic'].default_value=.128
 link(m,brown.outputs[0],a['Base Color']);link(m,f.outputs[0],a['Normal']);link(m,rough.outputs[0],a['Roughness'])
 return m
def nap(m,red):
 a=m.node_tree.nodes['Principled BSDF'].inputs
 if red:
  for n in m.node_tree.nodes:
   if n.type=='MIX_RGB' and n.blend_type=='MULTIPLY' and not n.inputs[2].is_linked:
    n.inputs[2].default_value=(1.059,.689,.902,1)
 a['Sheen Weight'].default_value=.339 if red else .235
 a['Sheen Roughness'].default_value=.673
 a['Sheen Tint'].default_value=rgba('ed798d' if red else 'cdc5b7')
 a['Specular IOR Level'].default_value=.233
 a['Anisotropic'].default_value=.161
 # Velvet pile has a directional, slightly crushed surface. Lay and lint
 # remain at real millimetre scales even on the end panel of each row.
 tc=node(m,'ShaderNodeTexCoord',-1848,-948)
 weave=node(m,'ShaderNodeVectorMath',-1651,-944);weave.operation='MULTIPLY'
 weave.inputs[1].default_value=(1.177,1.441,.732)
 link(m,tc.outputs['Object'],weave.inputs[0])
 fiber=node(m,'ShaderNodeTexNoise',-1434,-909)
 link(m,weave.outputs[0],fiber.inputs[0])
 fiber.inputs['Scale'].default_value=1376.2
 fiber.inputs['Roughness'].default_value=.546;fiber.inputs['Detail'].default_value=2.34
 pulp=node(m,'ShaderNodeValToRGB',-1162,-911)
 lo,hi=pulp.color_ramp.elements
 lo.position=.282;lo.color=(.313,.261,.256,1)
 hi.position=.737;hi.color=(1.365,1.445,1.465,1)
 link(m,fiber.outputs[0],pulp.inputs[0])
 # Very shallow streaks in the nap along the long axis of the back cushion.
 streak=node(m,'ShaderNodeVectorMath',-1401,-1237);streak.operation='MULTIPLY'
 link(m,tc.outputs['Object'],streak.inputs[0]);streak.inputs[1].default_value=(2.57,1.31,.51)
 wear=node(m,'ShaderNodeTexNoise',-1136,-1281)
 wear.inputs['Scale'].default_value=18.24;wear.inputs['Roughness'].default_value=.596;wear.inputs['Detail'].default_value=4.
 link(m,streak.outputs[0],wear.inputs[0])
 flat=node(m,'ShaderNodeMapRange',-832,-1304);flat.inputs['To Min'].default_value=.664;flat.inputs['To Max'].default_value=1.358
 link(m,wear.outputs[0],flat.inputs[0])
 for i,source in enumerate([pulp.outputs[0],flat.outputs[0]]):
  mx=node(m,'ShaderNodeMixRGB',-411+i*191,-949);mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.823 if i==0 else .75
  inp=a['Base Color']
  if inp.is_linked:link(m,inp.links[0].from_socket,mx.inputs[1])
  else:mx.inputs[1].default_value=inp.default_value
  link(m,source,mx.inputs[2]);link(m,mx.outputs[0],inp)
 b=node(m,'ShaderNodeBump',-514,-1268)
 b.inputs['Strength'].default_value=.38;b.inputs['Distance'].default_value=.00075
 link(m,fiber.outputs[0],b.inputs['Height'])
 if a['Normal'].is_linked:
  existing=a['Normal'].links[0].from_socket
  if existing.node.type=='BUMP':existing.node.inputs['Strength'].default_value=.264
  link(m,existing,b.inputs['Normal'])
 link(m,b.outputs[0],a['Normal'])
 return m
def crown_curve(x,y,z):
 # A shallow dish in both directions. The seat tag remains on the same
 # flat central tangent so the close-up and the engraved numbers still meet.
 a=max(0.,min(1.,(z-.955)/.192))
 t=a*a*(3-2*a)*(x/.18)**2
 return x,y+.0165*t,z+.034*t

def crown_edge():
 # Exposed laminated beech, rolled over a small radius. Real sections,
 # including the thin glue lines on the cut edge, share their boundaries.
 pale=D.materials['Plywood · beech edge']
 dark=D.materials['Plywood · inner ply']
 honey=D.materials['Plywood · crossband']
 profile=[(-.322,1.15),(-.3231,1.154),(-.3232,1.1576),(-.32274,1.1597),
  (-.32153,1.16118),(-.3201,1.1618),(-.3174,1.162),(-.3164,1.162),
  (-.31325,1.162),(-.31235,1.162),(-.3092,1.162),(-.3082,1.162),
  (-.3051,1.162),(-.3042,1.162),(-.3018,1.1617),(-.30037,1.16078),
  (-.29941,1.1592),(-.2993,1.15743),(-.3,1.151)]
 for i,((y,z),(y2,z2)) in enumerate(zip(profile,profile[1:])):
  m=dark if i in (6,8,10,12) else honey if i in (1,4,7,11,15) else pale
  verts=[];fs=[]
  for j in range(-40,41):
   x=.17635*sin(.5*pi*j/40)
   fall=.011*(1-sqrt(max(0.,1.-(max(0.,abs(x)-.16335)/.013)**2)))
   for yy,zz in ((y,z),(y2,z2)):
    verts.append(crown_curve(x,yy+.021*(x/.22)**2,zz-fall))
   if j>-40:
    k=len(verts)-4
    fs.append((k,k+2,k+3,k+1))
  part(verts,fs,m,True)

def shape(row,t):
 # Rounded profile with a continuous gradient, narrower pressed corners and
 # the shallow central depression that distinguishes the seat from the back.
 z,w,d,offset,bow,loft,n=row
 a=cos(t);b=sin(t)
 s=1./(abs(a)**n+abs(b)**n)**(1/n)
 x=w*a*s;y=d*b*s
 y+=offset+bow*(x/.22)**2+loft*max(0.,b*s)*(1-(x/w)**2)
 return crown_curve(x,y,z) if z>.955 and w<.205 else (x,y,z)
def face(row,t,axis):
 x,y,z=shape(row,t)
 return (x,z,y) if axis=='Y' else (x,y,z)
def shell(profiles,material,axis='Z',sub=3,n=64):
 data=list(soft_sections(profiles,sub))
 loft(data,n,material,lambda row,t:face(row,t,axis),axis=='Y',True,axis=='Z' and data[-1][0]>1.15)
 return data
def sew(samples,t,axis,m,thread,r=.0018):
 # Undercut piping and slightly pitched lock stitches, actual geometry.
 side=1 if cos(t)>0 else -1
 line=[V(face(a,t,axis)) for a in samples]
 round_path(line,r,m,8)
 chord=[0]
 for a,b in zip(line,line[1:]):chord.append(chord[-1]+(b-a).length)
 if chord[-1]<.04:return
 lengths=np.arange(.002,chord[-1]-.004,.0058)
 def sample_at(values):
  return [V(p) for p in np.stack([np.interp(values,chord,c) for c in zip(*line)],axis=1)]
 off=V((side*.82,0,.77)) if axis=='Y' else V((side*.82,.77,0))
 off*=r*.78
 for start,tail in zip(sample_at(lengths),sample_at(lengths+.00344)):
  tube(start+off,tail+off,.000317,thread,5)

def cushion(m,welt,thread,wood,walnut,bead,tag,alloy,oxide):
 # Pressed back and the seat pan. The front ribs overlap the rear shell.
 shell([(.276,.169,.008,-.159,.016,0,3.8),(.289,.201,.013,-.168,.021,0,4.63),
 (.331,.217,.016,-.181,.023,0,6),(.448,.226,.016,-.191,.024,0,6.6),
 (.77,.231,.016,-.2486,.023,0,6.7),(.879,.23,.018,-.269,.024,0,6.6),
 (.911,.229,.0173,-.272,.025,0,5.8),(.938,.224,.016,-.2733,.025,0,5.1),
 (.954,.217,.014,-.2754,.024,0,5.3),(.965,.194,.013,-.278,.023,0,5.4),
 (.978,.184,.0128,-.28,.022,0,5.3),(1.025,.182,.0125,-.294,.022,0,5.8),
 (1.103,.181,.012,-.3063,.022,0,6.1),(1.143,.18,.0116,-.3106,.021,0,6.2),
 (1.151,.1765,.0113,-.311,.021,0,6.1),(1.156,.17,.011,-.311,.021,0,5.9),
 (1.158,.164,.0109,-.311,.021,0,5.9)],walnut,sub=3,n=96)
 crown_edge()
 shell([(-.138,.139,.008,.354,.008,0,4.5),(-.127,.193,.022,.351,.011,0,6.3),
 (-.081,.206,.026,.353,.011,0,6.6),(.139,.211,.0253,.357,.012,0,6.6),
 (.196,.189,.021,.364,.011,0,5.6),(.217,.137,.005,.368,.012,0,4.6)],D.materials['Dark maple trim'],'Y',2)
 behind=shell([(.378,.136,.028,-.121,.046,0,3.1),(.401,.187,.048,-.115,.043,.004,4.6),
 (.465,.207,.057,-.117,.039,.006,4.7),(.514,.216,.063,-.127,.037,.0093,4.75),
 (.578,.221,.069,-.14,.034,.011,4.9),(.632,.222,.068,-.154,.033,.011,4.92),
 (.719,.223,.066,-.169,.036,.009,5.16),(.824,.222,.064,-.188,.034,.008,5.46),
 (.908,.221,.059,-.206,.031,.006,5.39),(.936,.217,.053,-.211,.031,.0052,5.3),
 (.954,.209,.047,-.215,.031,.0046,5.),(.967,.196,.039,-.219,.029,.0039,4.8),
 (.975,.174,.029,-.224,.026,.0036,4.4),(.979,.159,.015,-.226,.024,.0031,3.7),
 (.98,.152,.004,-.227,.021,.0014,3.3)],m)
 pan=shell([(-.124,.135,.016,.418,-.009,.001,3),(-.114,.178,.037,.418,-.007,.001,3.86),
 (-.081,.211,.052,.418,.006,.002,4.37),(-.026,.221,.054,.419,.009,.0021,4.13),
 (.064,.224,.058,.424,.009,.003,4.24),(.139,.224,.058,.429,.01,.0034,4.53),
 (.199,.221,.056,.432,.0101,.0031,4.76),(.234,.216,.052,.433,.008,.002,4.57),
 (.265,.204,.041,.431,.006,.0018,4.1),(.279,.188,.029,.429,.005,.0016,3.7),
 (.285,.168,.016,.426,.004,.001,3.5),(.287,.139,.005,.424,.003,.0006,3.2)],m,'Y')
 head=shell([(.978,.119,.008,-.228,.024,.002,3.1),(.982,.154,.033,-.223,.027,.0028,3.94),
 (.993,.172,.051,-.222,.028,.0056,4.9),(1.013,.179,.056,-.224,.027,.0068,5.1),
 (1.071,.18,.06,-.233,.027,.0074,5.2),(1.119,.179,.058,-.243,.026,.0067,5.21),
 (1.141,.179,.053,-.248,.025,.006,5.12),(1.154,.176,.046,-.253,.021,.005,4.95),
 (1.161,.167,.031,-.26,.021,.003,4.74),(1.164,.156,.019,-.264,.02,.0017,4.26),
 (1.165,.149,.002,-.264,.019,.0005,3.74)],m,n=80)
 for side in sides:
  for j,partset in enumerate((behind,pan,head)):
   theta=(.761,.747,.78)[j]
   if side<0:theta=pi-theta
   radius=.00127 if j!=2 else .00122
   axis='Y' if j==1 else 'Z'
   sew(partset[3:-2],theta,axis,welt,thread,radius)
   if side>0:
    round_path([face(partset[-3],theta+(pi-2*theta)*i/30,axis) for i in range(31)],radius,welt,9)
    if j==2:round_path([face(partset[3],theta+(pi-2*theta)*i/26,axis) for i in range(27)],radius,welt,9)
  # Frame, hinge hub, spring return and the two floor anchors.
  X=.207*side
  beam((X,-.084,.035),(X,-.097,.39),.035,.048,ink)
  smooth_box((X,-.07,.024),(.068,.308,.043),.007,oxide,2)
  smooth_box((X,-.072,.0074),(.074,.317,.013),.004,rubber,2)
  axis_profile((X,-.076,.318),(side,0,0),[(-.018,.044),(-.016,.051),(.015,.051),(.019,.047),(.022,.036),(.049,.036)],ink,23)
  axis_profile((X,-.076,.318),(side,0,0),[(.02,.037),(.022,.038),(.029,.038),(.032,.035)],brass,27)
  for k in [-.174,.036]:
   axis_profile((X,k,.042),(0,0,1),[(0,.019),(.003,.019),(.006,.016)],alloy,17)
   axis_profile((X,k,.048),(0,0,1),[(0,.013),(.009,.013),(.012,.010)],oxide,6)
   post(X,k,.056,.063,.007,alloy,15)
  # A small textile tab attached at the welt, not a card in space.
  strip=[]
  for j in range(9):
   z=.654+j*.0041
   i=min(len(behind)-2,max(0,next(i for i,a in enumerate(behind) if a[0]>=z)-1))
   q,r=behind[i:i+2]
   row=tuple(u+(v-u)*(z-q[0])/(r[0]-q[0]) for u,v in zip(q,r))
   x,y,z=shape(row,.785 if side==1 else pi-.785)
   strip.append((x,y-.002,z))
   strip.append((x+.008*side,y+.0011+.0004*cos(j),z))
   strip.append((x+.0114*side,y+.0021+.00213*sin(j*.39),z))
  front=[(j*3+t,j*3+t+1,j*3+t+4,j*3+t+3) for j in range(8) for t in range(2)]
  edge=list(range(3))+list(range(5,27,3))+[25,24]+list(range(21,0,-3))
  body=strip+[(x,y-.00041,z) for x,y,z in strip]
  fs=front+[tuple(k+27 for k in reversed(f)) for f in front]
  fs.extend((b,a,a+27,b+27) for a,b in zip(edge,edge[1:]+edge[:1]))
  part(body,fs if side>0 else [f[::-1] for f in fs],tag,True)
  for j,z in enumerate((.427,.808)):
   y=(-.204,-.27)[j]
   screw((side*.174,y,z),(0,-1,-.16),.0042,alloy,oxide,.529*side)
  axis_profile((side*.117,-.251,.95),(0,0,1),[(0,.014),(.012,.014),(.015,.012),(.067,.012)],brass,14)
 # The curved shell grips the moulded collar. The numeral itself has
 # a flat bearing surface. Keep the flats independent of the rim normals.
 N=88
 ring=lambda w,h,y:[(w*cos(tau*i/N),y,1.111+h*sin(tau*i/N)) for i in range(N)]
 rims=[(.03621,.01519,-.3074),(.04002,.01791,-.3227),(.04004,.0179,-.32438),
       (.03987,.01775,-.32531),(.03951,.01741,-.32604),(.03897,.0169,-.32663),
       (.03825,.01643,-.32705),(.03734,.01607,-.32724),(.03675,.0157,-.32725)]
 loops=[ring(*v) for v in rims]
 sidewall=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i)
           for k in range(len(rims)-1) for i in range(N)]
 part(sum(loops,[]),sidewall,bead,True)
 part(loops[0]+loops[-1],[tuple(reversed(range(N))),tuple(range(N,2*N))],bead)
 round_path([(j*.00935,-.278+.024*(j/21)**2,.9557-.029*(j/21)**6) for j in range(-21,22)],.0038,wood,11)
 for j in range(3):
  z=.475+j*.0278
  round_path([(x*.0121,-.212-.0053*j+.015*(x/13)**2,z) for x in range(-13,14)],.0019,oxide,8)
 return finish('Chair · '+m.name)

def armrest(m,welt,thread,wood,plate,oxide,bead,end):
 # The padded side tapers towards the skirting. The beech cap runs down
 # towards the seat front with a return radius on all four corners.
 data=shell([(.052,.014,.135,-.071,0,0,4.),(.069,.02,.171,-.056,0,0,5.),
 (.168,.0223,.186,-.035,0,0,5.7),(.354,.0233,.196,-.012,0,0,5.8),
 (.479,.0242,.199,-.003,0,0,5.9),(.553,.0242,.2,-.002,0,0,6.),
 (.608,.024,.195,-.001,0,0,5.6),(.621,.021,.19,-.003,0,0,5.5),
 (.641,.016,.037,-.149,0,0,4.1)],m,sub=2,n=36)
 for s in sides:
  t=.876 if s>0 else pi-.876
  sew(data[1:-3],t,'Z',welt,thread,.00124)
 # Dark insert follows the lower edge of the cap.
 shell([(-.192,.016,.006,.643,0,0,4.2),(-.15,.026,.009,.642,0,0,4.5),
 (.066,.025,.009,.624,0,0,4.5),(.174,.026,.009,.611,0,0,4.5),
 (.206,.021,.007,.607,0,0,4.5)],oxide,'Y',2,24)
 shell([(-.209,.018,.008,.675,0,.001,3.2),(-.205,.025,.016,.674,0,.0011,4.2),
 (-.192,.03,.02,.673,0,.001,4.8),(-.158,.0315,.021,.671,0,.0013,5.2),
 (-.051,.0315,.0213,.663,0,.0022,5.3),(.053,.031,.022,.655,0,.0028,5.2),
 (.128,.0314,.022,.648,0,.0024,5.),(.176,.0323,.021,.641,0,.0019,4.9),
 (.199,.0318,.021,.6364,0,.0015,4.7),(.214,.0311,.0201,.632,0,.001,4.2),
 (.221,.0296,.0184,.628,0,.0006,3.7),(.225,.0264,.0157,.626,0,.0004,3.51),
 (.226,.021,.011,.6256,0,.00026,3.33)],wood,'Y',3,44)
 axis_profile((0,-.076,.318),(1,0,0),[(-.04,.035),(-.037,.039),(.037,.039),(.04,.035)],brass,24)
 if not end:
  smooth_box((0,.199,.562),(.049,.028,.0435),.0045,plate,3)
  smooth_box((0,.212,.562),(.045,.008,.039),.0034,bead,3)
  for s in sides:
   screw((0,.2161,.562+.01592*s),(0,1,0),.00134,plate,oxide,s*.221)
 return finish('Armchair cap · '+m.name+(' · aisle' if end else ''))
def install():
 coll('12  ·  观众席  /  10 × 24')
 timber=grain_wood()
 mat('Plywood · beech edge','edba78',.362,noise=316,coat=.278)
 mat('Plywood · crossband','d9974c',.398,noise=277,coat=.238)
 mat('Plywood · inner ply','955833',.435,noise=301,coat=.154)
 shellwood=D.materials['Beech shell']
 bs=shellwood.node_tree.nodes['Principled BSDF'].inputs
 bs['Coat Weight'].default_value=.129
 bs['Coat Roughness'].default_value=.281
 for node0 in shellwood.node_tree.nodes:
  if node0.type=='MIX_RGB':
   node0.inputs[0].default_value=.47
   node0.blend_type='MIX'
   node0.inputs[2].default_value=rgba('95422a')
  if node0.type=='MAPPING':node0.inputs['Scale'].default_value=(.726,.726,.726)
 white_enamel=mat('Porcelain white seat marker','ebeae5',.331,.065,noise=276,coat=.159)
 powder=mat('Seat base · powder coat','292b30',.462,.441,noise=114)
 tag=mat('Cotton seat tag','ebe0d9',.817,noise=195,fabric=.224)
 enamel=D.materials['Seat medallion enamel'];plate=D.materials['Brass inlay']
 plate.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.461
 for red in [True,False]:
  matname='Crimson velour' if red else 'Warm grey moquette'
  m=nap(D.materials[matname],red)
  welt=mat('Seat welt · '+matname,'a82135' if red else '857c6f',.83,noise=269,fabric=.16)
  thread=mat('Lock stitch · '+matname,'d24054' if red else 'c4bfb1',.64,noise=324)
  d=D.meshes['Seat | '+matname]
  instances=[o for o in scene.objects if o.type=='MESH' and o.data==d]
  assert len(instances)==(106 if red else 134),len(instances)
  new=cushion(m,welt,thread,timber,shellwood,white_enamel,tag,D.materials['Mount bolt alloy'],powder)
  chair=replace(instances,new)
  chair['Standard']='Velour cushion · timber back + leg assembly'
  d=D.meshes['Shared beech cap · '+matname]
  for end in [True,False]:
   arms=[o for o in scene.objects if o.type=='MESH' and o.data==d and (abs(o.location.x)<1.5)==end]
   replace(arms,armrest(m,welt,thread,timber,plate,powder,enamel,end))
   for o in arms:o['Part']='Aisle cap' if end else 'Numbered beech cap'
  log(matname,len(chair.vertices),'vertices ×',len(instances))
 # Bronze side medallions are distinct from the rectangular number plates.
 for name in ('Row marker','Row marker.001'):
  d=D.meshes[name]
  instances=[o for o in scene.objects if o.type=='MESH' and o.data==d]
  side=1 if sum(v.co.x for v in d.vertices)>0 else -1
  axis_profile((0,.023,.528),(side,0,0),[(.021,.0421),(.025,.043),(.029,.0423),(.031,.04),(.032,.039)],plate,48)
  axis_profile((0,.023,.528),(side,0,0),[(.031,.0356),(.032,.0356),(.03256,.0345)],enamel,48)
  tor((side*.03251,.023,.528),.0366,.000825,plate,42,0)
  for k in sides:screw((side*.0321,.023,.528+k*.0385),(side,0,0),.0029,plate,powder,.769+k*.773)
  replace(instances,finish('Row medallion · '+str(side)))


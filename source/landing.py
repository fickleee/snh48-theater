"""Threshold, suspended slats and street-facing windows, as seen on 14 November."""
from joinery import *
from route import JAMB
from datum import RETURN_JAMB,LEAF_DEGREES
from datum import UPPER as G,DOOR,PHOTO_X as R, STAIR_X as L, TEAM_Y, TEAM_PITCH
from gallery import linen,pale,banding,displaygold,shiny,deep,silk,black,smoke,az,rail,frame_dark,woodwork,sunny,spotWhite
from lobby import steel,ash,acrylic,blush
from prints import print_panel,pixels
def B(l,r,b,t,u,v,mat):
 slab((l+r)/2,(b+t)/2,G+(u+v)/2,abs(r-l),abs(t-b),abs(v-u),mat)
joint=mat('Floor • gallery joint','a5998c',.6,noise=113)
cornice=mat('Lighting trough','665849',.323,.402,noise=54)
long=mat('Oak grille • sand','c9ab86',.508,noise=101)
shade=mat('Oak grille • pale','d6b993',.47,noise=103)
lining=mat('Reeded backing','68584b',.71,noise=56)
foot=mat('Painted skirting','e7dacb',.376,noise=51)
almond=mat('Calcareous terrazzo','e0d8cd',.324,noise=61,coat=.31)
# A single floor and a cut in the west face at the top of flight C.
B(L-.018,R+.075,.235,7.136,-.376,-.029,joint)
# Two concurrent photo fits put the last grout line 0.88 m in front of
# the frame centre. The pieces near the stairwell are cut to the return.
xs=[L]+[R-.884*n for n in range(10,0,-1) if R-.884*n>L+.07]+[R]
ys=[.257]+[.372+3.496+.884*n for n in range(-3,4)]+[7.136]
for j,(y0,y1) in enumerate(zip(ys,ys[1:])):
 for i,(x0,x1) in enumerate(zip(xs,xs[1:])):
  B(x0+.001,x1-.001,y0+.001,y1-.001,-.034,0,pale if (i+j)%7 else almond)
# The two staggered lengths are seen looking towards the glazing on
# Aug 17 and looking through the landing doors on Aug 29. Back portions
# are reconstructions where the floor is covered by event decorations.
for u,y0,y1 in [(.636,.376,1.303),(1.655,2.985,4.755),(1.655,6.462,7.346),
                (2.524,4.76,6.46),(3.349,1.218,2.981),(5.087,2.986,4.754)]:
 B(R-u-.111,R-u+.111,y0,y1,.00013,.00055,banding)
# Seven dark strips lead to a marble threshold and folded aluminium cover.
# Their spacing is constrained by the guide at 51s, their concealed ends interpolated.
for i in range(7):
 y=5.052+i*.282
 B(-.872,.872,y-.024,y+.024,.00016,.002,banding)
B(-.871,.871,6.856,7.16,.00001,.003,banding)
for y in (6.864,7.083,7.139):
 B(-.864,.864,y-.012,y+.013,.002,.0075,steel)
 for k in range(5):screw((-.776+.388*k,y,G+.007),(0,0,1),.0036,steel,black,k)
B(R,R+.184,.248,7.09,-.016,2.875,linen)
B(R-.027,R+.01,.356,6.94,0,.1,foot)
j0,j1=JAMB
B(L-.081,L,.254,j0,0,2.843,linen)
a0,a1,ah=RETURN_JAMB
B(L-.081,L,j1,a0,0,2.843,linen)
B(L-.081,L,a1,7.1,0,2.843,linen)
B(L-.081,L,a0,a1,ah,2.843,linen)
B(L-.081,L,j0,j1,2.371,2.877,linen)
B(L-.014,L+.019,j1,a0,0,.086,foot)
B(L-.014,L+.019,a1,6.923,0,.086,foot)
B(L-.014,L+.019,.34,j0,0,.086,foot)
# Both 7 Nov and 14 Nov turn to the right immediately outside the doors.
# The recess goes under the last row. The soffit and its depth are inferred.
for a,b in [(L,-.91),(.91,1.182)]:
 B(a,b,6.867,7.184,-.009,2.43,linen)
 B(a,b,6.843,6.869,0,.1,foot)
B(3.88,R,6.933,6.96,0,.108,foot)
B(1.182,3.88,6.867,7.195,2.213,2.414,linen)
B(1.16,3.893,7.135,8.794,-.346,-.031,joint)
for k in range(3):
 for j in range(2):
  B(1.159+k*.91,2.066+k*.91,7.137+j*.824,7.959+j*.824,-.034,0,pale)
B(1.033,1.181,7.153,8.891,0,2.401,linen)
B(3.883,4.026,7.151,8.883,0,2.401,linen)
B(1.168,3.921,8.702,8.857,0,2.388,linen)
B(1.159,3.923,7.164,8.778,2.368,2.422,linen)
B(1.16,3.924,7.893,8.113,2.267,2.383,linen)
B(1.16,3.924,8.546,8.708,2.187,2.383,linen)
B(1.179,1.197,6.888,8.699,0,.098,foot)
B(3.868,3.887,6.978,8.699,0,.098,foot)
B(1.172,3.881,8.684,8.706,0,.098,foot)
# Corner post and shaded wall beside SII. The red cabinet, visible in the
# Aug 17 reverse view at 184.6, is recessed beyond the edge of the photo wall.
B(3.879,4.277,6.957,7.203,.002,2.672,linen)
B(3.867,3.886,6.941,7.212,.01,.117,foot)
B(3.875,4.262,6.947,6.972,.096,2.61,lip0:=mat('Recess • architrave','eee5de',.588))
B(3.916,4.041,6.943,6.95,1.895,1.948,smoke)
for i in (0,1):
 B(3.898+.061*i,3.954+.061*i,6.921,6.942,1.237,1.325,lip0)
 B(3.904+.061*i,3.948+.061*i,6.914,6.929,1.249,1.313,silk)
crimson=mat('Foyer • red lacquer','8e2032',.352,.299,coat=.319)
cab=mat('Foyer • cabinet glass','452739',.185,.321,coat=.619)
B(3.806,3.884,7.539,8.296,.117,1.897,crimson)
for h,z in ((.165,.687),(.732,1.85)):
 B(3.798,3.813,7.576,8.248,h,z,satin_c:=mat('Foyer • satin %s'%h,'bfb7ba',.284,.727))
 B(3.795,3.799,7.606,8.217,h+.039,z-.039,cab)
 B(3.786,3.796,7.634,7.647,h+.23,h+.342,steel)
for u in (7.584,8.229):
 for h in (.141,.71,1.871):screw((3.806,u,G+h),(-1,0,0),.0044,steel,smoke)
light('Gallery downlight',(2.308,7.501,G+2.283),'fff5eb',7.79,.518,(2.307,7.497,G+.576))
post(2.308,7.501,G+2.36,G+2.376,.087,smoke,32)
post(2.308,7.501,G+2.357,G+2.362,.069,spotWhite,32)
B(-.91,.91,6.879,7.184,2.301,2.431,linen)
# Inclined cheeks over the two returns, visible in the same view at
# 26.5 s. The triangular profile is visible, the volume above it isn't.
# The short right side continues into the stanchion recess.
for x0,x1,b,t,z0,z1 in [(-2.43,-1.733,5.325,6.87,2.376,1.628),(1.454,2.043,6.356,7.502,2.341,1.584)]:
 extrude([(x0,b,G+z0),(x0,t,G+z1),(x0,t,G+2.711),(x0,b,G+2.711)],(x1-x0,0,0),linen)
B(1.156,2.042,7.476,7.572,.001,2.385,linen)
B(1.166,1.476,7.173,7.5,0,2.277,linen)
B(1.153,2.041,7.457,7.5,0,.09,foot)
for lo,hi in [(L,-2.149),(-.173,.173),(2.149,R)]:
 B(lo,hi,.23,.372,0,2.856,linen)
 B(lo,hi,.362,.386,0,.1,foot)
# Secondary glazing on the inside. The parapet stands well above the
# exterior sill. Keep the original masonry opening on the street face.
for lo,hi in [(-2.149,-.173),(.173,2.149)]:
 B(lo,hi,.23,.375,0,.843,linen)
 B(lo,hi,.23,.375,2.303,2.861,linen)
 B(lo,hi,.039,.541,.838,.886,pale)
 B(lo,hi,.467,.542,.817,.846,pale)
 B(lo,hi,.362,.382,0,.1,foot)
 for x in (lo,hi):B(x-.013,x+.013,.02,.377,.848,2.317,linen)
 B(lo,hi,.025,.227,.567,.838,frame_dark)
 B(lo,hi,.025,.227,2.045,2.302,frame_dark)
finish('09.6  ·  门槛、楼板与七道石材嵌线  /  Threshold',.0011,3)
# Dusk neutral interlayer. Actual hall reflections are produced by Cycles, also from oblique angles.
pane=bpy.data.materials.new('Sill • semi-reflective bronze glass')
pane.use_nodes=True
nt=pane.node_tree
nt.nodes.clear()
out=node(pane,'ShaderNodeOutputMaterial',451,15)
mix=node(pane,'ShaderNodeMixShader',221,14)
clear=node(pane,'ShaderNodeBsdfTransparent',-44,-126)
clear.inputs[0].default_value=rgba('c8c7c1')
mirror=node(pane,'ShaderNodeBsdfAnisotropic',-73,79)
mirror.inputs['Color'].default_value=rgba('d2cfcd')
mirror.inputs['Roughness'].default_value=.058
layer=node(pane,'ShaderNodeLayerWeight',-477,117)
f=node(pane,'ShaderNodeMapRange',-256,252)
f.inputs['To Min'].default_value=.126;f.inputs['To Max'].default_value=.388
link(pane,layer.outputs['Facing'],f.inputs[0]);link(pane,f.outputs[0],mix.inputs[0])
link(pane,clear.outputs[0],mix.inputs[1]);link(pane,mirror.outputs[0],mix.inputs[2]);link(pane,mix.outputs[0],out.inputs[0])
for X in [-1.161,1.161]:
 for j in [-1,0,1]:
  x=X+j*1.976/3
  part([(x+u,.161,G+z) for u,z in ((-.323,.884),(-.323,2.295),(.323,2.295),(.323,.884))],[(0,1,2,3)],pane)
  for t in sides:
   B(x+.326*t-.013,x+.326*t+.013,.139,.214,.865,2.315,frame_dark)
   B(x+.316*t-.005,x+.316*t+.005,.205,.218,.88,2.315,ash)
  for z in [.897,2.287]:B(x-.332,x+.332,.132,.207,z-.021,z+.021,frame_dark)
  if j==0:
   for z in [1.232,1.332]:tube((x+.293,.215,G+z),(x+.293,.255,G+z),.01,steel,16)
   tube((x+.293,.255,G+1.227),(x+.293,.255,G+1.332),.0115,steel,20)
 # Lamps hidden on the outer sill. Keep the bright reflection at the foot of the glazing.
 for k in (-1,1):
  slab(X+.678*k,.082,G+.906,.186,.027,.018,sunny)
  point('Amber sill return',(X+.678*k,.099,G+.934),'ffb542',.342,.073)
# Single retained water bottle at the end of the sill.
x=2.046;y=.395
axis_profile((x,y,G+.886),(0,0,1),[(0,.029),(.006,.032),(.02,.032),(.024,.031),(.029,.031),(.128,.033),(.138,.029),(.157,.016),(.169,.014),(.176,.013)],glass,40)
post(x,y,G+.934,G+1.001,.0332,mat('Emerald label','256956',.32),36)
for i in range(3):post(x,y,G+.992-i*.004,G+.993-i*.004,.0334,white,36)
post(x,y,G+1.054,G+1.072,.0162,cream_cap:=mat('Citrus cap','d2bc43',.536),36)
for i in range(23):
 a=tau*i/23
 tube((x+.0162*sin(a),y+.0162*cos(a),G+1.056),(x+.0162*sin(a),y+.0162*cos(a),G+1.07),.00036,cream_cap,6)
finish('09.7  ·  连续窗台  /  Dark bronze secondary glazing')


# Six-panel dark timber door, exposed pivots, open leaves and an inset transom.
brassplate=mat('Knob plate','a88253',.304,.738,noise=141)
bead=mat('Door bead • carmine','c22724',.51,coat=.061)
seal=mat('Door gasket • red','9c191d',.653)
lever=mat('Latch • satin nickel','adaba2',.206,.832,coat=.127)
edge=mat('Meranti varnish','5e3923',.327,noise=84,coat=.314)
facing=pbr('Redmeranti face','wood_table',3.81,(1.741,1.503,1.361),.39,.022,coat=.26)
finish_tint=node(facing,'ShaderNodeMixRGB',-207,527)
finish_tint.inputs[0].default_value=.18
finish_tint.inputs[1].default_value=rgba('834b2b')
grain_node=next(n for n in facing.node_tree.nodes if n.type=='MIX_RGB' and n!=finish_tint)
link(facing,grain_node.outputs[0],finish_tint.inputs[2])
link(facing,finish_tint.outputs[0],facing.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
# The auxiliary opening appears on the stair wall in both reverse walks.
# Reconstruct only the lining to a dark stop. No assumed room beyond.
darkjamb=mat('Meranti • shaded opening','693528',.38,noise=89,coat=.26)
stop=mat('Auxiliary opening • beyond survey','161319',.94)
for k,y in [(-1,a0),(1,a1)]:
 B(L-.149,L+.021,y-.033,y+.033,-.004,ah+.038,darkjamb)
 B(L-.161,L+.028,y-.016,y+.016,.001,ah+.019,edge)
 B(L+.021,L+.026,y-.03,y+.029,0,ah+.024,darkjamb)
 B(L-.169,L-.017,y-.012,y+.012,0,ah-.009,seal)
 for z in (.19,.957,1.857):
  if k==-1:
   axis_profile((L-.143,y+.039,G+z),(0,0,1),[(0,.009),(.008,.012),(.086,.012),(.093,.009)],lever,20)
 B(L-.936,L-.146,y-.026,y+.026,-.009,ah+.009,stop)
B(L-.149,L+.027,a0-.035,a1+.035,ah-.029,ah+.031,darkjamb)
B(L-.954,L-.119,a0,a1,ah-.009,ah+.111,stop)
B(L-.976,L-.927,a0-.02,a1+.018,-.004,ah+.009,stop)
B(L-.962,L-.009,a0,a1,-.163,-.001,joint)
B(L-.047,L+.012,a0+.029,a1-.029,-.002,.005,steel)
B(L-.93,L-.141,a0+.049,a0+.089,.01,ah-.041,darkjamb)
light('Gallery • side opening',(L-.566,a0+.205,G+2.05),'cbb5ec',6.171,.19,(L-.946,a0+.31,G+1.35))
finish('09.71 · 侧门 · 可见部分 / Unassigned opening',.0016,2)
for k in sides:
 x=k*.903;xx=k*.856
 B(x-.047,x+.047,6.775,7.22,-.003,2.346,edge)
 B(x-.061,x+.061,6.75,6.827,.009,2.334,facing)
 for z in (.187,1.021,2.048):
  axis_profile((k*.856,6.81,G+z),(0,0,1),[(0,.014),(.012,.016),(.022,.013),(.112,.013),(.121,.016),(.132,.014)],brassplate,24)
  B(k*.849,k*.893,6.794,6.818,z+.022,z+.101,brassplate)
 finish('09.72  ·  门框、铰链 / Fixed jamb',.0013,2)
 pivot=V((xx,6.81,0))
 angle=radians(LEAF_DEGREES[k])
 B(xx-.027,xx+.027,5.988,6.829,.012,2.265,woodwork)
 B(xx-.031,xx+.031,6.019,6.791,.037,2.239,facing)
 B(xx-.033,xx+.033,5.978,6.018,.017,2.251,edge)
 B(xx-.031,xx+.031,6.017,6.766,.034,.133,brassplate)
 B(xx-.021,xx+.021,5.976,5.989,.012,2.251,seal)
 B(xx-.012,xx+.012,5.973,5.98,.014,2.25,bead)
 # Overlapping astragal on the audience side closes the bright meeting joint.
 if k>0:B(xx-.039,xx-.033,5.916,6.022,.017,2.25,seal)
 B(xx-.019,xx+.019,5.97,5.978,.888,1.078,lever)
 B(xx-.008,xx+.008,5.964,5.977,1.002,1.032,steel)
 for z in (.902,1.066):screw((xx,5.969,G+z),(0,-1,0),.0047,lever,black)
 for z in (.187,1.021,2.048):
  B(xx-.015,xx+.015,6.743,6.813,z+.028,z+.097,brassplate)
 for side in sides:
  d=xx+side*.032
  tube((d,6.084,G+1.022),(d+side*.017,6.084,G+1.022),.037,brassplate,32)
  points=[(d,6.084,G+1.022),(d+side*.061,6.084,G+1.022)]
  for i in range(1,8):points.append((d+side*(.061+.022*sin(pi*i/14)),6.106-.022*cos(pi*i/14),G+1.022))
  points.append((d+side*.083,6.226,G+1.022))
  round_path(points,.0132,lever,24)
  tube((d,6.084,G+.924),(d+side*.008,6.084,G+.924),.018,brassplate,28)
  tube((d+side*.008,6.084,G+.924),(d+side*.01,6.084,G+.924),.006,black,12)
 B(xx-.027,xx+.027,6.72,6.766,2.182,2.231,edge)
 B(xx-.033,xx+.033,6.081,6.376,2.147,2.209,steel)
 if k==1:
  B(.818,.825,6.158,6.695,1.151,2.170,deep)
  B(.817,.818,6.158,6.695,1.886,2.170,silk)
 for i,p in enumerate(verts):verts[i]=tuple(V(p)-pivot)
 leaf=finish('09.73  ·  木门 / '+('Right' if k>0 else 'Left'),.00119,3)
 leaf.location=pivot
 leaf.rotation_euler.z=angle
 leaf['Additional opening degrees']=LEAF_DEGREES[k]
 if k>0:board_leaf=leaf
 # The audience enters through the open pair. Closing the actual leaves
 # cuts the line of sight to the lit gallery for the performance reverse.
 # Linkage pivots ride the same hinge curve as the timber.
 end=V((k*.823,6.792,G+2.241))
 arms=[]
 for name,length in (('Crank',.389),('Stay',.364)):
  beam((0,0,0),(length,0,0),.017,.011,steel)
  post(0,0,-.014,.014,.0118,lever,20)
  arms.append(finish('09.74  ·  闭门器 / '+name,.0011,2))
 post(end.x,end.y,end.z-.015,end.z+.016,.0118,lever,20)
 finish('09.74  ·  闭门器 / Fixed pin',.0012,2)
 def swing(f,u):
  alpha=angle+(-k*pi/2-angle)*u
  leaf.rotation_euler.z=alpha
  q=pivot+Euler((0,0,alpha)).to_matrix()@V((0,-.696,G+2.218))
  d=end-q
  assert .025<d.length<.753, (f,k,d.length)
  chord=V((d.x,d.y,0)).normalized()
  along=(.389**2-.364**2+d.length_squared)/(2*d.length)
  elbow=q+along*d.normalized()+k*V((-chord.y,chord.x,0))*sqrt(max(0,.389**2-along**2))
  for a,p,r in zip(arms,(q,elbow),(elbow,end)):
   a.location=p
   a.rotation_mode='QUATERNION'
   rot=(r-p).to_track_quat('X','Z')
   if a.rotation_quaternion.dot(rot)<0:rot.negate()
   a.rotation_quaternion=rot
   if f:
    a.keyframe_insert(data_path='location',frame=f)
    a.keyframe_insert(data_path='rotation_quaternion',frame=f)
  if f:leaf.keyframe_insert(data_path='rotation_euler',frame=f)
 if 'film' in sys.argv:
  for t in [1]+list(range(1395,1502,2))+list(range(2045,2118,2))+[2160]:
   u=max(0.,min(1.,(t-1405-6*k)/82,(2113-t-3*k)/61))
   swing(t,u*u*(3-2*u))
 swing(0,0.)
for y in (6.805,7.161):
 B(-.969,.969,y-.062,y+.062,2.259,2.365,edge)
 B(-.968,.968,y-.093,y+.093,2.296,2.319,facing)
B(-.88,.88,6.817,7.16,2.273,2.341,woodwork)
# Reverse walk, 7 November 24.9 s / 25.267 s, checked against 14 November 9 s.
# It is a local information board. Keep the print as seen rather than
# typesetting uncertain telephone numbers or attributing rules to the venue.
for name,x,z,width,height,f,quad in [
 ('印刷面',.8169,1.5185,.537,.735,'24.9',[(697.7,350),(791,430),(806,56),(702.8,119)]),
 ('上标',.8168,2.028,.266,.241,'25.267',[(656,119),(694,94),(694,3),(656,31)])]:
 item=print_panel('右门公示牌 · '+name,(x-.856,6.4265-6.81,G+z),width,height,'BV1y54E6fEU9-'+f+'.jpg',-pi/2,.057,pixels(852,480,*quad))
 item.parent=board_leaf
finish('09.8  ·  实木横楣 / Meranti lintel',.0017,3)

# Recessed linear diffusers, ventilation returns, a low beam and a suspended timber grid.
B(L,R,.238,6.705,2.83,2.921,linen)
B(R-.403,R,6.586,6.974,2.573,2.866,linen)
B(L,R-.403,6.589,6.904,2.343,2.881,linen)
B(L,R-.403,6.452,6.688,2.395,2.889,linen)
B(L,R,.244,.732,2.68,2.863,linen)
for x in (L,R):B(x-.448*(1 if x>0 else 0),x+.448*(1 if x<0 else 0),.716,6.636,2.68,2.842,linen)
# 14 Nov • Liu Zengyan support gallery, post 5365281423624300, views 1,2,3.
# The narrow window bay and broad inset slots run parallel to Y.
# The spacing, unobserved western repeat and heights remain inferred.
soffit=mat('Ivory folded slats','eee9e4',.581,noise=156)
lip=mat('Pearl lacquer • lighting reveals','f6efe6',.402,noise=91,coat=.11)
satin=mat('Cross lighting tray','b5aaa0',.568,.18,noise=113)
slit=mat('Light covers • black edge','272623',.39,.244)
recess=mat('Gallery plenum','5a534e',.616)
B(L+.035,R-.247,.377,5.893,2.787,2.83,linen)
B(L,R-.329,2.179,2.336,2.6,2.817,lip)
B(L,R-.752,5.61,6.199,2.462,2.83,linen)
B(L,R-.752,5.61,5.686,2.442,2.476,lip)
bays=4
bay=(R-L-1.088)/bays
span=bay-.072
for k in range(bays+1):
 x=L+.483+k*bay
 B(x-.035,x+.035,.378,5.622,2.581,2.822,lip)
def strip(x,a,b,height,power):
 # Black end caps, a stepped diffuser and a narrow return on the back.
 B(x-.036,x+.036,a,b,height+.012,2.799,slit)
 B(x-.028,x+.028,a+.012,b-.012,height-.001,height+.013,spotWhite)
 for s in sides:
  B(x+s*.028-.0028,x+s*.028+.0028,a+.007,b-.007,height+.004,height+.022,acrylic)
 for y in (a+.004,b-.004):B(x-.035,x+.035,y-.004,y+.004,height,height+.014,slit)
 lamp=light('Gallery linear diffuser',(x,(a+b)*.5,G+height-.024),'fff5ed',power,(.09,b-a-.015),(x,(a+b)*.5,G+.15))
 lamp.visible_glossy=False
for k in range(bays):
 left=L+.518+k*bay
 right=left+span
 # Eleven slats per bay near the windows with vents cut out of two bays.
 B(left,right,.39,2.179,2.74,2.797,satin)
 for j in range(11):
  x=left+(j+.5)*span/11
  if k in (1,3) and 2<=j<=5:continue
  for s in (-1,1):B(x+s*.043-.002,x+s*.043+.002,.391,2.18,2.635,2.749,soffit)
  B(x-.045,x+.045,.391,2.18,2.619,2.636,lip)
  for y in (.395,2.176):B(x-.043,x+.043,y-.004,y+.004,2.627,2.743,soffit)
 if k in (1,3):
  x=left+4*span/11
  B(x-.309,x+.309,.398,2.176,2.657,2.744,soffit)
  # Square service panel with four fasteners, then the grille.
  B(x-.268,x+.268,.414,.876,2.646,2.658,cornice)
  B(x-.262,x+.262,.42,.87,2.641,2.65,lip)
  for side in sides:
   for y in (.44,.849):screw((x+.236*side,y,G+2.64),(0,0,-1),.004,steel,cornice,side)
  B(x-.309,x+.309,.909,2.176,2.634,2.659,lip)
  B(x-.274,x+.274,.947,2.138,2.63,2.636,recess)
  for j in range(41):
   y=.962+j*.029
   slab(x,y,G+2.61,.548,.0092,.046,soffit,(.267,0,0))
  for u in (-.153,0,.153):B(x+u-.0045,x+u+.0045,.947,2.138,2.606,2.63,satin)
 for j in (1,9):strip(left+j*span/11,.669,1.873,2.638,6.875)
 # The broader centre coffers have a pale perimeter, two small pools
 # in the outer groove and one central recessed tube per bay.
 for j in range(5):
  x=left+(j+.5)*(right-left)/5
  gap=.17 if j%2 else .133
  B(x-span/10,x-gap/2,2.336,5.61,2.631,2.798,soffit)
  B(x+gap/2,x+span/10,2.336,5.61,2.631,2.798,soffit)
  B(x-gap/2,x+gap/2,2.337,5.61,2.77,2.796,satin)
  for d in sides:
   xx=x+d*(gap/2+.006)
   B(xx-.006,xx+.006,2.338,5.61,2.625,2.639,lip)
  if j==2:strip(x,3.037,4.246,2.633,17.7)
  if j==4:
   for y in (2.531,5.415):
    B(x-.052,x+.052,y-.116,y+.116,2.731,2.771,sunny)
    light('End return',(x,y,G+2.696),'ffddbf',1.38,.089,(x,y,G+1.776))
# A small surface-mounted white grille immediately to the right of the
# eastern window, its round transducer just visible through the cloth.
pa=mat('PA • linen scrim','e1ded9',.71,noise=416)
pa2=mat('PA • driver','c2bdb6',.772,noise=393)
x=.061;z=G+2.209
slab(x,.414,z,.119,.079,.146,satin)
smooth_box((x,.494,z),(.19,.14,.253),.0124,lip,4)
smooth_box((x,.564,z),(.172,.003,.227),.0012,pa,3)
for dz,r in ((-.043,.051),(.061,.021)):
 tube((x,.5651,z+dz),(x,.5664,z+dz),r,pa2,48)
 tube((x,.5664,z+dz),(x,.5666,z+dz),r*.257,pa,36)
 tor((x,.5664,z+dz),r*.916,.002,pa,40,1)
for i in range(40):B(x-.079,x+.079,.5667,.5673,2.106+i*.00528,2.107+i*.00528,soffit)
for side in sides:
 for dz in (-.108,.108):screw((x+.078*side,.566,z+dz),(0,1,0),.0021,steel,shade,side)
finish('09.8b  ·  窗边格栅、风口和墙面音箱  /  14 Nov',.0007,2)
# Dark horizontal returns, in groups of three over each team, above the
# upper rail. The black insert sits behind a bank of inclined blades.
blade=mat('Powder-coated grille','151412',.402,.312)
grain=mat('Vent backing • charcoal','090909',.769,noise=353)
for j in range(4):
 for i in (-1,0,1):
  y=TEAM_Y-j*TEAM_PITCH+i*.462;z=G+2.465
  slab(R-.005,y,z,.012,.384,.104,grain)
  for s in sides:
   slab(R-.015,y,z+.05*s,.029,.386,.006,slit)
   slab(R-.015,y+s*.19,z,.029,.006,.104,slit)
   screw((R-.03,y+s*.1895,z),(-1,0,0),.0021,black,grain)
  for q in range(7):
   slab(R-.018,y,z+(q-3)*.013,.0192,.378,.0028,blade,(0,.309,0))
  for v in sides:slab(R-.013,y+v*.068,z,.009,.002,.098,slit)
finish('二层 · 四组三联黑色风口',.00052,2)
# Two small white domes visible in the full frontal and corner views.
dark_glass=mat('Smoke • dome window','201e1c',.109,.416,coat=.391)
for x,y,zz in [(R-.503,3.827,2.626),(R-.203,.567,2.68)]:
 z=G+zz
 axis_profile((x,y,z),(0,0,-1),[(0,.065),(.012,.066),(.016,.063),(.024,.069),(.036,.068),(.047,.061)],lip,32)
 tor((x,y,z-.019),.064,.0018,satin)
 orb((x,y,z-.053),(.056,.056,.058),lip,36,20)
 d=V((-.758,.171,-.628)).normalized();o=V((x,y,z-.054))
 axis_profile(o,d,[(.032,.038),(.044,.04),(.048,.039),(.052,.036)],lip,36)
 axis_profile(o,d,[(.052,.035),(.054,.032),(.055,.03)],dark_glass,36)
 axis_profile(o,d,[(.055,.018),(.056,.014)],grain,24)
 orb(o+d*.057,.007,dark_glass,20,12)
finish('二层 · 小型白色球罩')
for x in [R-.619]:
 for j in range(4):
  y=TEAM_Y-j*TEAM_PITCH
  B(x-.067,x+.071,y-.694,y+.694,2.662,2.829,cornice)
  for i in (-1,0,1):
   u=y+i*.451
   tube((x,u,G+2.674),(x+.066,u,G+2.558),.048,black,24)
   tube((x+.066,u,G+2.558),(x+.073,u,G+2.548),.043,spotWhite,24)
   spot('Team wall cutter',(x+.079,u,G+2.528),(R-.07,u,G+1.613),'fff0d4',7.57,60,.858)
  light('Team portrait wash',(x-.136,y,G+2.516),'fff0dc',17.3,(.304,1.329),(R-.09,y,G+1.33))
for x in (R-1.714,R-1.054,R-.398):
 post(x,1.034,G+2.65,G+2.764,.067,cornice,28)
 post(x,1.034,G+2.644,G+2.653,.052,spotWhite,28)
 s0=spot('Alumni light',(x,1.034,G+2.617),(x,.403,G+2.081),'fff1d5',11.88,54,.799)
 s0.data.shadow_soft_size=.0417
light('Alumni fill',(R-1.04,1.491,G+2.512),'ffe8d1',21.6,(2.271,.395),(R-1.04,.395,G+1.367))
light('Ceiling bounce',(-.563,4.624,G+2.461),'fff1df',53,(6.362,1.226),(-.614,.376,G+1.31))
finish('09.9  ·  格栅、检修口与回光  /  Luminaires',.0021,2)
# The stored equipment in the return on both 7 and 14 November.
yellow=mat('Safety stands','edbe17',.404,coat=.16)
softyellow=mat('Safety stands • lip','fad030',.37,coat=.178)
rubber=mat('Stanchion feet','181713',.541)
graphite=mat('Stanchion • black lacquer','252121',.411,.319,coat=.122)
for j in range(4):
 x=1.674+j*.365;y=8.375+sin(2.4*j)*.023
 axis_profile((x,y,G),(0,0,1),[(.001,.158),(.006,.167),(.018,.167),(.024,.16)],rubber,40)
 axis_profile((x,y,G),(0,0,1),[(.024,.161),(.033,.151),(.048,.099),(.051,.042),(.07,.033)],graphite,40)
 post(x,y,G+.041,G+.861,.028,graphite,28)
 axis_profile((x,y,G),(0,0,1),[(.786,.031),(.79,.044),(.815,.047),(.898,.047),(.911,.043),(.913,.039)],rubber,32)
 for a in (0,.5*pi,pi,1.5*pi):
  slab(x+.046*cos(a),y+.046*sin(a),G+.844,.009,.018,.081,blade if j!=1 else rail,(0,0,a))
 if j==1:
  round_path([(x,y-.041,G+.836),(x+.006,y-.049,G+.795),(x-.004,y-.051,G+.488),(x+.006,y-.043,G+.153)],.003,rail,9)
  slab(x,y-.048,G+.497,.037,.007,.677,rail)
finish('门侧 · 收起的伸缩带隔离柱',.0011,2)
# Thin blow mouldings, a handle opening, raised feet and pivot barrels.
def marker(x,y,z,angle):
 for s in sides:
  def plank(l,r,b,t,th,m,d=0):
   h=(b+t)*.5;p=(l+r)*.5
   slab(x+p,y+s*((.634-h)*sin(angle)+.025+d),G+z+.634-(.634-h)*cos(angle),r-l,th,t-b,m,(s*angle,0,0))
  plank(-.135,.135,.056,.536,.017,yellow)
  for t in sides:
   plank(t*.139-.012,t*.139+.012,0,.612,.026,softyellow)
   plank(t*.115-.019,t*.115+.019,.001,.073,.022,yellow)
   plank(t*.115-.024,t*.115+.024,.504,.599,.019,yellow)
  plank(-.13,.13,.597,.631,.025,softyellow)
  for h in (.081,.473):plank(-.126,.126,h,h+.006,.005,softyellow,.009)
  for t in sides:plank(.118*t-.003,.118*t+.003,.086,.473,.005,softyellow,.009)
  # The icon is recessed but the small lettering is not legible in either source.
  for h in (.178,.196,.212):plank(-.073,.073,h,h+.004,.002,black,.01)
  def mark(u,v):
   def point(a,b):return (x+a,y+s*((.634-b)*sin(angle)+.0355),G+z+.634-(.634-b)*cos(angle))
   tube(point(*u),point(*v),.005,black,10)
  mark((-.083,.262),(0,.404));mark((.083,.262),(0,.404));mark((-.083,.262),(.083,.262))
 for j in range(7):
  tube((x-.143+.041*j,y,G+z+.626),(x-.103+.041*j,y,G+z+.626),.015,softyellow,18)
for k in range(7):marker(3.391,8.37,k*.199,.227)
marker(3.197,7.088,0,.33)
finish('门侧 · 黄色折叠牌',.00121,2)
# Two dark rectangular containers next to the raised return.
for i in range(2):
 x=3.611;y=7.18+i*.362
 smooth_box((x,y,G+.353),(.319,.341,.702),.011,graphite,4)
 smooth_box((x,y,G+.699),(.326,.348,.027),.009,blade,3)
 smooth_box((x,y-.012,G+.715),(.243,.262,.017),.008,grain,4)
 for q in sides:
  slab(x+q*.162,y,G+.698,.01,.354,.047,blade)
  slab(x,y+q*.176,G+.699,.321,.008,.043,blade)
finish('门侧 · 深色双桶',.0014,2)
# Seasonal display: rectangular truss with diagonal lacing.
for a in (-.118,.118):
 for b in (-.117,.117):
  x=.799+a;y=2.714+b
  post(x,y,G,G+2.417,.018,steel,16)
  for j in range(8):
   z=G+.298*j
   if a<0:tube((.681,y,z),(.917,y,z+.297),.008,silver,8)
   if b>0:tube((x,2.831,z),(x,2.597,z+.297),.008,silver,8)
slab(.795,2.71,G+.012,.419,.418,.024,steel)
slab(.795,2.71,G+2.417,.272,.274,.029,silver)
truss=finish('Temporary fittings at the gallery return',.0013,2)
truss.hide_render=truss.hide_viewport=True


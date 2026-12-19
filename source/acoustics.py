"""Slotted hardwood linings, aisle notices and paired battery lamps.
The small slot cadence is taken from the November NII reverse cameras.
The 80 mm module, depth of the kerf and fasteners remain estimates.
"""
from joinery import *
from hall import sidewall,trim,ivory,stepglow,grip
import shapely as sh
CELL=.080
BOARD=CELL*8
SIDE=8.855
def mahogany():
 # Subtle changes follow the direction of the veneer. The perforations
 # themselves are cut through the wood and reveal a black textile scrim.
 m=mat('Audience wall · sapele veneer','79383a',.496,coat=.093)
 p=m.node_tree.nodes['Principled BSDF'].inputs
 uv=node(m,'ShaderNodeTexCoord',-1463,778);uv.object=anchor
 grain=node(m,'ShaderNodeVectorMath',-1242,800);grain.operation='MULTIPLY'
 grain.inputs[1].default_value=(3.83,92,3.56)
 n=node(m,'ShaderNodeTexNoise',-1005,759)
 n.inputs['Scale'].default_value=1.15;n.inputs['Detail'].default_value=5
 n.inputs['Roughness'].default_value=.636;n.inputs['Distortion'].default_value=.291
 link(m,uv.outputs['Object'],grain.inputs[0]);link(m,grain.outputs[0],n.inputs['Vector'])
 r=node(m,'ShaderNodeValToRGB',-740,872)
 for pt,h in zip(r.color_ramp.elements,((.128,'532322'),(.828,'88413e'))):pt.position=h[0];pt.color=rgba(h[1])
 r.color_ramp.elements.new(.46).color=rgba('703132')
 link(m,n.outputs[0],r.inputs[0])
 oi=node(m,'ShaderNodeObjectInfo',-745,421)
 remap=node(m,'ShaderNodeMapRange',-544,306)
 remap.inputs['To Min'].default_value=.863;remap.inputs['To Max'].default_value=1.075
 link(m,oi.outputs['Random'],remap.inputs[0])
 mx=node(m,'ShaderNodeMixRGB',-278,812);mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.
 link(m,r.outputs[0],mx.inputs[1]);link(m,remap.outputs[0],mx.inputs[2]);link(m,mx.outputs[0],p['Base Color'])
 coat=node(m,'ShaderNodeBump',-254,438);coat.inputs['Distance'].default_value=.00092;coat.inputs['Strength'].default_value=.481
 link(m,n.outputs[0],coat.inputs['Height']);link(m,coat.outputs[0],p['Normal'])
 return m
veneer=mahogany()
saw=mat('Slots · end grain','6b2f2b',.631,noise=358)
bottom=mat('Acoustic scrim','251618',.964,noise=314,fabric=.092)
returnEdge=mat('Shadow joint · oxblood','3f2021',.478,noise=98)
def board():
 # Produce one closed sheet with radiused slots (including their bevels)
 # and a second instance for the final row. The board has no texture mask.
 reach=.5*BOARD-.00053
 half=sh.box(-reach,-reach,reach,reach)
 u=.0048
 def template(horizontal):
  pts=[(-.0232,0),(.0232,0)] if horizontal else [(0,-.0232),(0,.0232)]
  return np.array(sh.orient_polygons(sh.LineString(pts).buffer(u,quad_segs=5)).exterior.coords[:-1])
 a,b=template(1),template(0)
 holes=[];offsets=[];axes=[]
 for i in range(8):
  for j in range(8):
   center=np.array([(i-3.5)*CELL,(j-3.5)*CELL])
   for k in (-1,0,1):
    horizontal=(i+j)%2
    d=np.array([0.,k*CELL/3]) if horizontal else np.array([k*CELL/3,0.])
    v=(a if horizontal else b)
    q=np.array(v)
    q[:,1-horizontal]-=np.sign(q[:,1-horizontal])*.0232
    holes.append(center+v+d)
    offsets.append(q/u)
 holes=np.asarray(holes)
 outlines=np.asarray(offsets)
 outer=holes+outlines*.00079
 sh0=np.array(half.exterior.coords)[:-1]
 V0=[];F0=[];idx={}
 def vertex(q,y):
  c=(float(q[0]),y,float(q[1]))
  if c not in idx:idx[c]=len(V0);V0.append(c)
  return idx[c]
 def bridge(r0,r1,y0,y1,rev=False):
  rows=[[vertex(v,y) for v in r] for r,y in [(r0,y0),(r1,y1)]]
  u,v=rows
  for i in range(len(u)):
   face=(u[i-1],u[i],v[i],v[i-1])
   F0.append(face[::-1] if rev else face)
 def surface(bound,paths,depth,back):
  q=sh.Polygon(bound,paths)
  assert q.is_valid
  tr=sh.get_coordinates(sh.get_parts(sh.orient_polygons(sh.constrained_delaunay_triangles(q)))).reshape(-1,4,2)
  for r in tr:
   f=tuple(vertex(t,depth) for t in r[:3])
   F0.append(f[::-1] if back else f)
 surface(sh0*.9981,outer,0,False)
 start=len(F0)
 bridge(sh0*.9981,sh0,0,.00063,True)
 for o,w,v in zip(outer,holes,outlines):
  mid=w+v*.000207
  bridge(o,mid,0,.000245)
  bridge(mid,w,.000245,.00091)
 cuts=len(F0)
 bridge(sh0,sh0,.00063,.0133,True)
 for w in holes:bridge(w,w,.00091,.0133)
 backs=len(F0)
 surface(sh0,holes,.0133,True)
 d=D.meshes.new('64 cells · 192 apertures with eased edges')
 d.from_pydata(V0,[],F0)
 for m in (veneer,saw,returnEdge):d.materials.append(m)
 idx=np.zeros(len(F0),dtype=np.int32);idx[cuts:backs]=1;idx[backs:]=2
 d.polygons.foreach_set('material_index',idx)
 smooth=np.zeros(len(F0),dtype=bool);smooth[start+4:cuts]=True
 d.polygons.foreach_set('use_smooth',smooth)
 d.update()
 return obj('穿孔木板  ·  8 × 8',d)
def lining():
 master=board()
 # Cut off fully hidden panels under the rake for sightline inspection.
 for s in sides:
  for i in range(38):
   y=3.004+(i+.5)*BOARD
   floor=min(8.52,max(4.48,5.8+(14.01-y)*.338)) if y<14.47 else 4.442
   for j in range(13):
    z=4.414+(j+.5)*BOARD
    if z+.32<floor-.203:continue
    a=copy(master,(s*SIDE,y,z),(0,0,-s*pi/2),name='槽木 · %s %02d/%02d'%('左' if s<0 else '右',i+1,j+1))
    a['Open slots']=192
  slab(s*(SIDE+.024),15.164,8.61,.012,24.348,8.434,bottom)
  for k in (0,5,10,15,20,25,30,35,38):
   y=3.004+k*BOARD
   slab(s*(SIDE-.0041),y,8.43,.013,.018,8.046,returnEdge)
   slab(s*(SIDE-.009),y,8.43,.004,.007,8.046,trim)
  for h in (4.53,12.162):slab((SIDE-.007)*s,15.162,h,.025,24.31,.062,returnEdge)
 D.objects.remove(master,do_unlink=True)
 finish('Sapele · textile backing and vertical nibs',.0017,3)

ivory_sign=mat('Laminated placard · aged','dcd1bb',.432,noise=129,coat=.166)
snow=mat('Laminated placard · new','fcfbf8',.323,noise=103,coat=.265)
serif=mat('Placard · lettering','221f22',.592)
ox=mat('Placard · red','a52f36',.443,coat=.16)
screws=mat('Flush cap · stainless','b9b5b2',.222,.746,noise=81)
def notice():
 # Local +Z is up, image faces -Y.  A small white placard sits above
 # a faded three-section panel, as on the 22 November NII reverse shot.
 slab(0,-.0012,0,.329,.0018,.37,ivory_sign)
 slab(0,-.0014,.254,.319,.0023,.102,snow)
 def rule(x,z,w,h,col,y=.00237):slab(x,-y,z,w,.00013,h,col)
 for j in range(3):
  dz=.118*(1-j)
  for k in sides:
   rule(k*.153,dz,.00104,.108,ox)
   rule(0,dz+.054*k,.306,.00104,ox)
 for z in (.158,-.158,.282):
  for k in sides:screw((k*.151,-.0027,z),(0,-1,0),.0021,screws,serif,z*24,False)
 for i,dz in enumerate((.254,.118,0,-.118)):
  x=-.114;f=.00298
  def line(a,b,r=.002,col=serif,y=f):
   tube((x+a[0],-y,dz+a[1]),(x+b[0],-y,dz+b[1]),r,col,12)
  def icon(a,b,w,h,m=serif,d=f):rule(x+a,dz+b,w,h,m,d)
  def disc(a,b,r,m=serif,d=f):
   tube((x+a,-d+.00037,dz+b),(x+a,-d-.00016,dz+b),r,m,32)
  if i==0:
   icon(-.009,-.003,.012,.031)
   disc(-.009,.011,.006)
   icon(-.009,.018,.006,.016)
   icon(-.009,.025,.008,.002)
   icon(-.009,-.003,.012,.008,snow,.00344)
   disc(.009,.004,.0088)
   icon(.009,.009,.017,.009)
   icon(.009,-.008,.002,.014)
   icon(.009,-.016,.011,.002)
  if i==1:
   icon(0,-.001,.038,.023)
   icon(.001,.012,.017,.007)
   disc(.001,0,.0093,snow,.00331);disc(.001,0,.0073,serif,.00358)
   icon(-.012,.006,.006,.003,snow,.00333)
  if i==2:
   icon(-.005,-.001,.026,.019)
   icon(-.005,.01,.01,.0027)
   part([(x+a,-.0031,dz+b) for a,b in [(.01,.006),(.021,.012),(.021,-.012),(.01,-.007)]],[(3,2,1,0)],serif)
  if i==3:
   line((.015,.012),(-.011,-.015),.00351)
   disc(.011,.012,.0071)
   line((-.017,-.016),(-.01,-.011),.00121)
  # Illustrated obstruction symbol, separate from the headline and rules.
  tor((x,-.00356,dz),.0305,.0028,ox,40,1)
  line((-.021,.021),(.021,-.021),.0032,ox,.00424)
 return finish('观众须知  /  Screen-printed signs')
def signage():
 pattern=notice()
 words=[('禁止饮酒','NO ALCOHOL'),('禁止拍照','NO PHOTOS'),('禁止摄像','NO VIDEO'),('禁止录音','NO RECORDING')]
 glyphs={}
 for s in sides:
  for idx,(yy,zz) in enumerate([(15.092,7.791),(10.232,9.168)]):
   a=-s*pi/2
   copy(pattern,(s*8.8529,yy,zz),(0,0,a))
   for i,dz in enumerate((.254,.118,0,-.118)):
    for k,txt in enumerate(words[i]):
     p=(s*8.8498,yy-s*.039,zz+dz+(.012 if not k else -.021))
     if txt in glyphs:copy(glyphs[txt],p,(pi/2,0,a))
     else:
      w=[.165,.151,.119,.181][i] if k else .184
      glyphs[txt]=text(txt,p,w,.0153 if k else .0342,serif if k or not i else ox,a,'arialbd.ttf' if k else 'msyhbd.ttc',.00012,0,1.026 if k else 1.171)
 D.objects.remove(pattern,do_unlink=True)
def emergency():
 ivory_case=mat('Standby · powder enamel','e0dace',.424,noise=116)
 seal=mat('Standby · rear seal','514c4d',.581)
 dish=mat('Standby · reflector','edebe0',.221,.701,noise=93)
 rim=mat('Standby · diffuser','f2f1ea',.423,.322,.103,coat=.315)
 charge=lit('Standby · charge','7bbd5c',.627)
 cable=mat('Standby · cable','b7ae9e',.504,noise=234)
 # Test switches, two pivoted reflector heads with radial facets, and an outlet.
 smooth_box((0,-.047,0),(.276,.094,.123),.0063,ivory_case,4)
 smooth_box((0,-.094,0),(.265,.009,.113),.0035,rim,3)
 for i in range(15):
  slab(-.081+i*.008,-.0987,-.022,.004,.0011,.018,seal)
 for i,m in enumerate((charge,charge,serif)):
  tube((.076+i*.014,-.099,.012),(.076+i*.014,-.101,.012),.0034,m,18)
 for k in sides:
  for j in sides:screw((k*.121,-.099,j*.041),(0,-1,0),.0031,screws,serif,j+k/8)
 for k in sides:
  x=k*.084
  post(x,-.044,.054,.136,.009,screws,16)
  post(x,-.044,.065,.106,.015,ivory_case,24)
  p=(x,-.049,.133)
  d=V((k*.107,-1,-.156)).normalized()
  axis_profile(p,d,[(-.023,.017),(-.021,.031),(-.009,.048),(.009,.056),(.025,.057),(.028,.056),(.031,.052),(.032,.047),(.029,.046),(.026,.043)],ivory_case,48,False)
  axis_profile(p,d,[(.025,.045),(.029,.042),(.031,.03),(.032,.007),(.032,.001)],dish,32)
  for i in range(5):
   t=.009+i*.0083
   axis_profile(p,d,[(.033,t),(.034,t+.00061),(.033,t+.0013)],rim,36,False)
  tube(V(p)+d*.031,V(p)+d*.032,.0083,ivory,24)
  for i in range(12):
   a=tau*i/12
   q=V(p)+d*.033
   u=d.orthogonal().normalized()
   v=Matrix.Rotation(a,3,d)@u
   tube(q+v*.014,q+v*.043,.00058,rim,6)
 smooth_box((.322,-.011,.075),(.087,.024,.089),.0039,ivory_case,4)
 slab(.321,-.028,.075,.069,.012,.068,ivory_case)
 for k in sides:
  slab(.32+.011*k,-.0343,.091,.0031,.001,.0093,serif)
 smooth_box((.323,-.057,.066),(.038,.048,.036),.0043,cable,3)
 pts=[(.141,-.039,-.022),(.169,-.043,-.028),(.19,-.048,-.047),(.206,-.051,-.087)]
 pts+=[(.26-.051*cos(t),-.065+.014*cos(t),-.089-.077*sin(t)) for t in (i*pi/13 for i in range(14))]
 pts.extend([(.312,-.071,-.041),(.322,-.067,.048)])
 round_path(pts,.00353,cable,12)
 head=finish('电池箱 · 双头应急灯')
 for s in sides:
  for y,z in [(12.408,8.531),(17.531,7.775)]:
   copy(head,(s*8.85,y,z),(0,0,-s*pi/2))
 D.objects.remove(head,do_unlink=True)
def sconces():
 from hall import stepglow
 # Matching wall shoes, turned reflectors and pebbled lower diffusers.
 black=mat('Aisle sconce · stove black','211e1e',.482,.39,noise=178)
 bronze=mat('Sconce · reflector foil','a18b68',.295,.886)
 slab(0,-.008,0,.171,.017,.124,black)
 for t in sides:
  screw((.067*t,-.017,0),(0,-1,0),.0048,screws,ink,t*.417)
 smooth_box((0,-.051,-.009),(.071,.086,.074),.01,black,4)
 axis_profile((0,-.102,-.004),(0,0,-1),[(-.056,.051),(-.054,.063),(-.038,.064),(.044,.065),(.055,.061),(.055,.054),(.05,.052)],black,48,False)
 axis_profile((0,-.102,-.004),(0,0,-1),[(.02,.049),(.049,.053),(.052,.052),(.054,.049),(.036,.034)],bronze,42,False)
 post(0,-.102,-.054,-.036,.042,stepglow,38)
 shape=finish('Side wall · amber sconce')
 for s in sides:
  for y in (8.13,11.57,14.63,18.42,22.43):
   z=max(7.35,11.63-.298*(y-5))
   copy(shape,(s*8.854,y,z),(0,0,-s*pi/2))
   point('Wall wash',(s*8.746,y,z-.113),'ffb066',8,.051)
 D.objects.remove(shape,do_unlink=True)

def install():
 log('Mahogany acoustic linings')
 lining()
 signage()
 emergency()
 sconces()
 log('Screen print, slotted veneer and standby fittings')


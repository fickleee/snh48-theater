"""Cabinets visible through the extreme right of the lobby.

Local +X runs to the right of the screen, +Y into the printer, and Z=0
at the top of the tray. House, tray, print path, LCD and surround are
editable independently. The paper feeds through a real opening.
"""
from joinery import *
from terminalplan import K,A,GAP,WZ,toe
from ticket_material import channel,spill,rollers
from datum import LOBBY
from lobby import steel,redbelt,acrylic,shadow
from frontdesk import fin,alloy,reveal
from prints import print_panel
if not (cache/'boxoffice'/'touch0.png').is_file():
 import ticketart
 ticketart.prepare()
else:
 from PIL import Image as _Image
 _front=cache/'boxoffice'/'thermal.png'
 if not (_front.is_file() and (_front.parent/'seatline.png').is_file() and (_front.parent/'impression.png').is_file() and _Image.open(_front).size==(3000,7400)):
  import ticketart
  ticketart.thermal()
coll('08a  ·  自助兑票  /  Ticket machines')
enamel=mat('Enameled sheet • neutral white','f2f3f0',.196,.037,coat=.391)
satin=mat('Pressed side • warm satin gray','d8dad6',.152,.332,coat=.51)
edge=mat('Warm white edge tape','e4e5df',.267,.052,coat=.338)
slot=mat('Paper channel','272625',.276,.47)
throat=mat('Sheet guide','b4acab',.309,.572,noise=438)
gasket=mat('Screen print • ink black','08090b',.124,.044,coat=.183)
printblue=mat('Screen print • 306 C','308ab8',.316,.012,.002,coat=.238)
logo=mat('Enamel legend','77c1db',.284,.014,coat=.239)
decal=mat('Reader label','e1e1df',.364,coat=.219)
decalink=mat('Reader label • ink','0d0f13',.341,noise=661)
photodiode=mat('Recognition • IR filter','3d3741',.145,.302,coat=.672)
scanner=mat('Luminous reader','fbfad9',.182,.077,emit=.88,coat=.241)
led=lit('Readout • 5050 lens','fffae4',18.45)
small=mat('Brushed screws','9b9f9e',.272,.662,noise=550)
X=K['width']*.5
I=X-K['shell']
H=K['height'];z0=K['start'];s0=K['sill'];T=K['top'];Y=K['reach']
a=K['slope'];B=K['bow']
b=K['trim'];sw=K['screenW'];sh=K['screenH']
W=K['portW'];h=K['portH'];z=K['portZ'];x=K['portX']
base=LOBBY-WZ
def coating(m,scale,delta,low,hi):
 # Fine orange-peel and faint broad tracks affect grazing reflections.
 # Do not print visible stone-like noise into white paint or glass.
 p=m.node_tree.nodes['Principled BSDF']
 tc=node(m,'ShaderNodeTexCoord',-1800,-1127);tc.object=anchor
 q=node(m,'ShaderNodeTexNoise',-1390,-1153)
 q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=3.3
 link(m,tc.outputs['Object'],q.inputs[0])
 b=node(m,'ShaderNodeBump',-698,-1371)
 b.inputs['Strength'].default_value=.116;b.inputs['Distance'].default_value=delta
 link(m,q.outputs[0],b.inputs['Height']);link(m,b.outputs[0],p.inputs['Normal'])
 link(m,b.outputs[0],p.inputs['Coat Normal'])
 q=node(m,'ShaderNodeTexNoise',-1390,-1590)
 q.inputs['Scale'].default_value=24.3;q.inputs['Detail'].default_value=6.3
 link(m,tc.outputs['Object'],q.inputs[0])
 r=node(m,'ShaderNodeMapRange',-465,-849)
 r.inputs[3].default_value=low;r.inputs[4].default_value=hi
 link(m,q.outputs[0],r.inputs[0]);link(m,r.outputs[0],p.inputs['Roughness'])
coating(enamel,1119,.000012,.133,.312)
coating(satin,913,.000008,.083,.234)
coating(decal,1510,.000009,.316,.434)
def setvalue(sock,frames):
 for f,v in frames:
  sock.default_value=v
  sock.keyframe_insert(data_path='default_value',frame=f)
# At closing (28 Nov, 339.5 and 389.97 s), the guide lamps
# are dark and the two ID readers have dark labels. The operating
# machine has a pale printed label and four lights on the Oct 3 clip.
def night(sock,value):
 day=sock.default_value
 if not isinstance(day,(float,int)):day=tuple(day)
 setvalue(sock,[(1,day),(1990,day),(1992,value)])
for part0 in (led,scanner,decal,decalink):
 t0=part0.node_tree.nodes['Principled BSDF'].inputs
 if part0 in (scanner,led):night(t0['Emission Strength'],0)
 night(t0['Base Color'],rgba('878885' if part0==decalink else '24262a' if part0==decal else '202226'))
def front(Z):return tan(a)*(Z-z0)
def face(u,v,d=0):return (u,front(s0)+sin(a)*v-cos(a)*d,s0+cos(a)*v+sin(a)*d)
def top(u):return H-B*(u/X)**2
def inkmark(t,p,w,l,m,rot=pi/2,bold=True):
 o=text(t,(0,0,0),w,l,m,0,'msyhbd.ttc' if bold else 'msyh.ttc',.000041,.000011)
 o.location=V(p)+V((o.location.x,cos(rot)*o.location.z,sin(rot)*o.location.z))
 o.rotation_euler=(rot,0,0)
 return o
def rounded(p,w,l,r,t,m,rot=0,n=9):
 P=[]
 for sx,sy,r0 in [(1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)]:
  for k in range(n+1):
   q=pi*.5*(r0+k/n)
   u=(w/2-r)*sx+r*cos(q);v=(l/2-r)*sy+r*sin(q)
   P.append((p[0]+u,p[1]+v*cos(rot),p[2]+v*sin(rot)))
 extrude(P,(0,-sin(rot)*t,cos(rot)*t),m)
def arrow(u,v,Z,theta):
 outline=[(0,.0102),(-.0131,-.0005),(-.008,-.0005),(-.008,-.0077),(.008,-.0077),(.008,-.0005),(.0131,-.0005)]
 P=[(u+dx*cos(theta)-dy*sin(theta),v,Z+dx*sin(theta)+dy*cos(theta)) for dx,dy in outline]
 extrude(P,(0,-.000064,0),printblue)
def screen(left):
 m=mat('Touch LCD · '+('A' if left else 'B'),'1e201f',.061,.129,coat=.61)
 coating(m,421,.000001,.017,.064)
 ps=m.node_tree.nodes['Principled BSDF']
 ps.inputs['Coat Roughness'].default_value=.029
 ps.inputs['IOR'].default_value=1.526
 ps.inputs['Specular IOR Level'].default_value=.416
 m.cycles.emission_sampling='NONE'
 n=tex(m,'boxoffice/touch0.png',-1540,510)
 n.extension='EXTEND';n.label='11.05  Team NII'
 c=n.outputs[0]
 if not left:
  # Real, switchable content behind a single piece of black glass.
  for i,f in enumerate([612,628,647],1):
   t=tex(m,'boxoffice/touch%d.png'%i,-1540,490-378*i)
   t.extension='EXTEND'
   q=node(m,'ShaderNodeMixRGB',-1362+295*i,546-165*i)
   q.label=['兑票规则','读卡区','正在打印'][i-1]
   setvalue(q.inputs[0],[(f-1,0),(f,1),(718,1),(719,0)])
   link(m,c,q.inputs[1]);link(m,t.outputs[0],q.inputs[2]);c=q.outputs[0]
 # Mild loss of dark tones and a cool cast, as in the shop footage.
 tone=node(m,'ShaderNodeGamma',-320,733)
 tone.inputs[1].default_value=1.291
 link(m,c,tone.inputs[0]);link(m,tone.outputs[0],ps.inputs['Emission Color'])
 setvalue(ps.inputs['Emission Strength'],[(1,1.148),(1990,1.148),(1992,0)])
 item=print_panel('LCD  ·  '+('A' if left else 'B'),face(0,sh/2,.0016),sw-2*b,sh-2*b,'boxoffice/touch0.png',glow=0,tilt=-a)
 item.data.materials[0]=m
 item['Ticket date']='Team NII • 2026.11.05 19:30  肆时墟'
 item['Reference']='Oct 3 ticket recording. Rebuilt text, date and controls.'
def touch(left):
 # Curved crown in the sloping blank, with a separate rolled corner transition.
 # Preserve a constant depth across all sections of the opening.
 P=[(-X,front(T),T),(X,front(T),T)]
 for s in (1,-1):
  for j in range(13):
   q=j*pi/24
   u=s*(X-.021+.021*cos(q));Z=top(u)-.021+.021*sin(q)
   if s==1:P.append((u,front(Z),Z))
   else:P.insert(-j if j else len(P),(u,front(Z),Z))
  if s==1:
   for k in range(1,64):
    u=(X-.021)*(1-k/32)
    P.append((u,front(top(u)),top(u)))
 # The moulding tapers back from the white face toward the rear shell.
 extrude(P,(0,.0204,-.0069),enamel)
 finish('斜面  /  Crown',.00175,4)
 # Turn-under of the upper surface, the rear and the shadow gaps at the sides.
 for j in range(72):
  u1,u2=[(X-.019)*(q/36-1) for q in (j,j+1)]
  Q=[(u1,front(top(u1))+.006,top(u1)-.0021),(u2,front(top(u2))+.006,top(u2)-.0021),
     (u2,.413,.558),(u1,.413,.558)]
  part(Q,[(0,1,2,3)],edge,True)
  part([(u1,.413,.558),(u2,.413,.558),(u2,.413,.546),(u1,.413,.546)],[(0,1,2,3)],satin)
 Q=[(-I,.412,.55),(-I,.412,T-.023),(-I,front(T)+.022,T-.023),(-I,front(H-.02)+.021,H-.034)]
 extrude(Q,(I*2,0,0),satin)
 finish('顶盖  /  Fold at rear of screen',.00071,3)
 inkmark('自助兑票机',face(0,sh+.0403,.00038),.185,.0307,logo,pi/2-a)
 for s in sides:
  rounded(face(s*.12,sh+.031,.00021),.034,.00072,.00033,.000064,logo,pi/2-a)
 rounded(face(0,sh/2,-.0005),sw+.0024,sh+.0024,.0052,.0014,slot,pi/2-a)
 rounded(face(0,sh/2,.00089),sw,sh,.0039,.00061,gasket,pi/2-a)
 rounded(face(0,sh/2,.00151),sw-2*b+.002,sh-2*b+.002,.00087,.000058,slot,pi/2-a)
 finish('触摸玻璃 · 黑边  /  LCD surround')
 screen(left)
def body():
 # Rear edge at 415 mm from a second sighting of the hand pull
 # and the edge at the height of the shelf on Nov 28.
 # Tall, constant-thickness side cheeks. The throat blends into the slanted panel.
 # points ordered around YZ, inside surface flush with the shelf.
 for s in sides:
  v=-.002;f=base+.059
  Q=[(v,f),(.388,f),(.405,f+.004),(.415,f+.022),(.415,.535),(.409,.553),
     (.388,.564),(front(H-B)+.021,H-B-.002)]
  for t in np.linspace(1,0,13):
   P=np.asarray([(front(H-B-.019)+.003,H-B-.019),(front(H-B)+.002,H-B+.002),(front(H-B)+.021,H-B-.002)])
   if t<.999:Q.append(tuple(np.asarray([(1-t)**2,2*t*(1-t),t*t])@P))
  for t in np.linspace(1,0,20):
   P=np.asarray([(v,-.013),(v,.062),(.0094,.099),(front(.162)+.004,.162)])
   Q.append(tuple(np.asarray([(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3])@P))
  extrude([(s*I,b1,c) for b1,c in Q],(s*(X-I),0,0),enamel)
  side=[(s*(X+.00026),v1+.0037,z1) for v1,z1 in Q]
  side=[(q[0],q[1],max(f+.001,q[2]-.0044)) for q in side]
  # A flush side panel and the black recessed hand pull.
  extrude(side,(s*.00065,0,0),satin)
  smooth_box((s*(X+.00138),.212,-.156),(.0024,.112,.052),.0011,slot)
  smooth_box((s*(X+.00266),.212,-.155),(.00097,.102,.041),.00046,jet)
  slab(s*(X+.003),.212,-.134,.002,.105,.004,satin)
  for q in (-.196,-.293,-.472):
   screw((s*(X+.001),.38,q),(s,0,0),.0035,small,slot,phase=q*26)
 finish('灰侧板 · 内凹提手  /  Side returns',.00042,3)
 for dims in channel(False):slab(*dims,edge)
 slab(0,.20,T-.008,2*I,.317,.014,enamel)
 slab(0,.030,base+.351,2*I,.059,.578,enamel)
 slab(0,.209,base+.3485,I*2,.388,.575,satin)
 finish('柜体 · 喉部  /  Paper well',.0021,4)

 slab(0,.406,base+.36,2*I-.018,.005,.546,edge)
 for i in range(16):
  v=base+.195+i*.0116
  slab(0,.409,v,.219,.0015,.004,slot)
  slab(0,.411,v+.002,.217,.004,.003,satin,(.516,0,0))
 for s in sides:
  for q in (-.122,-.586):screw((s*(I-.025),.409,q),(0,1,0),.0041,small,slot,phase=q*26)
 finish('背面折边 · 百叶  /  Return louvers',.00035,2)
 # Rounded, projecting plinth.
 smooth_box((0,.165,base+.046),(X*2+.012,.533,.056),.012,edge)
 smooth_box((0,.183,base+.013),(.419,.421,.024),.008,slot)
 for s in sides:
  for v in (.015,.352):
   post(.183*s,v,base,base+.016,.022,rubber,24)
 finish('落地支脚  /  Plinth')

def tray():
 u=K['eyeX'];v=K['eyeY'];w=K['eyeW'];l=K['eyeH']
 # The load-bearing portion of the shelf stops below scanner depth.
 slab(0,.101,-.0494,2*I,.201,.061,enamel)
 # Slotted metalwork, each fold has its own arris. Never fill the optical well.
 u0=u-w/2;u1=u+w/2;v0=v-l/2;v1=v+l/2
 for le,ri,lo,hi in [(-I,u0,0,.178),(u1,I,0,.178),(u0,u1,0,v0),(u0,u1,v1,.178)]:
  slab((le+ri)/2,(lo+hi)/2,-.0095,ri-le,hi-lo,.019,enamel)
 finish('工作台 · 扫码孔  /  Deck aperture')
 # Finish the face across the front, leaving the sides just proud.
 slab(0,-.00028,-.04156,I*2,.00172,.0821,enamel)
 round_path([(-I,.00045,-.001),(I,.00045,-.001)],.00105,enamel,12)
 finish('工作台 · 前沿  /  Bent sheet')
 # Warm LEDs in two pairs and a central opto receiver inside the scanning window.
 rounded((u,v,-.00328),w+.0021,l+.0024,.0041,.00467,slot)
 rounded((u,v,.00132),w-.0021,l-.002,.00365,.00019,gasket)
 rounded((u,v,.00152),w-.0083,l-.0125,.0028,.00027,scanner)
 axis_profile((u+.0092,v-.0067,.00178),(0,0,1),[(0,.00261),(.00013,.00248),(.00024,.00224)],alloy,32)
 post(u+.0092,v-.0067,.00191,.00204,.00181,photodiode,32)
 for s in sides:
  bY=v+s*(l/2-.00339)
  for dx in [-.0103,.0103]:
   U=u+dx
   post(U,bY,.00146,.00158,.0024,small,28)
   rounded((U,bY,.00153),.0037,.0036,.00081,.00034,led)
   orb((U,bY,.00189),(.00164,.00167,.00042),led,20,9)
  axis_profile((u,bY,.00141),(0,0,1),[(0,.00256),(.00037,.00239),(.00051,.00186)],throat,32)
  post(u,bY,.00186,.00196,.00154,photodiode,28)
  post(u,bY,.00194,.002,.00071,rubber,20)
 finish('扫码窗  /  Four diodes & receiver')
 for s in sides:
  # Low energy point at the lens shows the paired lights in the folded
  # sheet and the underside of the receipt.
  for dx in (-.0103,.0103):
   guide=point('Scan • guide',(u+dx,v+s*(l/2-.00339),.00341),'fff7d9',.000774,.00178)
   guide.data.keyframe_insert(data_path='energy',frame=1990)
   guide.data.energy=0
   guide.data.keyframe_insert(data_path='energy',frame=1992)
 # Label ink is on the tray surface. Do not put personal data on the model.
 X0=K['padX'];Y0=K['padY'];dx=K['padW'];dy=K['padH']
 rounded((X0,Y0,.000012),dx,dy,.0011,.00026,decalink)
 rounded((X0,Y0,.00025),dx-.00091,dy-.001,.00088,.000048,decal)
 inkmark('身份证读卡区',(X0,Y0+.0325,.00034),.073,.0095,decalink,0,False)
 rounded((X0,Y0-.0085,.00031),.033,.023,.00192,.000066,decalink)
 rounded((X0,Y0-.0085,.00038),.0293,.0194,.0016,.000041,decal)
 post(X0-.007,Y0-.00645,.000422,.00048,.0037,decalink,32)
 rounded((X0-.007,Y0-.01295,.000426),.0108,.0042,.00183,.00005,decalink)
 for j in range(3):slab(X0+.0058,Y0-.0041-.0043*j,.000443,.0105,.001,.00006,decalink)
 for k in sides:
  for j in range(3):
   rr=.023+.0064*j;limit=.624+.026*j
   paths=[(X0+k*rr*cos(t),Y0-.0091+rr*sin(t),.00035) for t in np.linspace(-limit,limit,25)]
   paths.extend((X0+k*(rr-.0023)*cos(t),Y0-.0091+(rr-.0023)*sin(t),.00035) for t in np.linspace(limit,-limit,25))
   extrude(paths,(0,0,.000081),decalink)
 finish('身份证读卡区  /  Contactless label')
 for j,(U,t) in enumerate([(u,'扫描区'),(X0,'读卡区')]):
  arrow(U,-.001232,-.028,0.)
  inkmark(t,(U,-.001239,-.052),.058,.0157,printblue,pi/2,False)
 finish('读卡标志  /  Two arrows')
def paperout():
 # Backplate at the rear edge of the tray with an open rectangular aperture
 xl=x-W/2;xr=x+W/2;lo=z-h/2;hi=z+h/2
 for a0,b0,c0,d0 in [(-I,xl,0,T),(xr,I,0,T),(xl,xr,hi,T),(xl,xr,0,lo)]:
  slab((a0+b0)/2,Y+.006,(c0+d0)/2,b0-a0,.012,d0-c0,enamel)
 finish('出口背板  /  Open paper slot')
 for k in sides:
  # Stainless reveal, folded return, two black rollers and their shafts.
  slab(x+k*(W/2-.00044),Y+.011,z,.00085,.031,h,throat)
  slab(x,Y+.011,z+k*(h/2-.00041),W,.032,.00083,small)
  slab(x,Y-.00138,z+k*(h/2+.0038),W+.026,.00268,.0076,enamel)
  slab(x+k*(W/2+.00652),Y-.00138,z,.013,.00268,h,enamel)
  tube((xl+.002,Y+.0095,z+.001+k*.00439),(xr-.002,Y+.0095,z+.001+k*.00439),.0027,throat,28)
  for ux in [-.037,-.012,.012,.037]:
   axis_profile((x+ux-.007,Y+.0095,z+.001+k*.00439),(1,0,0),[(0,.00349),(.00044,.00425),(.0136,.00425),(.014,.00346)],rubber,28)
  slab(x,Y-.002765,z+k*(h/2-.00022),W,.0004,.00041,slot)
  slab(x+k*(W/2-.00031),Y-.002751,z,.00061,.00053,h,slot)
 for dims in channel(True):slab(*dims,jet)
 finish('打印机  /  Feed rollers & guides',.000141,3)
 arrow(.0274,Y-.00011,z+.001,pi/2)
 inkmark('出票口',(.079,Y-.00019,z+.001),.0589,.0162,printblue,pi/2,False)
 finish('出票口  /  Thermal exit')
def logo_panel():
 # t=336.40 (Nov 28): the blue field begins with a straight horizontal
 # at about 0.21 m below the tray. Lower edge is inferred from the Oct view.
 u=.0;v=-.000203;Z=-.296
 slab(0,v,Z,.156,.000091,.189,printblue)
 text('SNH',(0,v-.000102,Z+.045),.149,.093,edge,0,'calibril.ttf',.000075,.000012,.909)
 text('48',(-.022,v-.000102,Z-.041),.107,.089,edge,0,'calibril.ttf',.000075,.000012,.961)
 text('SNH48 THEATER',(0,v-.000099,Z-.122),.169,.0153,printblue,0,'calibril.ttf',.000079,.000013)
 finish('下部丝印 · 推定  /  Replaceable lower mark')
def feedpaper():
 from ticket_stock import build_mesh
 from ticket_material import papers
 name='热敏票 · 八排九座  /  Team NII'
 ticket=obj(name,D.meshes.new('Feed blank'))
 old=ticket.data
 build_mesh(ticket,papers(cache/'boxoffice'))
 D.meshes.remove(old)
 # The ticket leaves the frame after the cut. Hide only when the stub is beyond the camera.
 for f,v in [(701,(0,0,0)),(712,(.015,-.026,.027)),(720,(.062,-.297,.114)),(728,(.387,-.594,.289))]:
  ticket.location=v
  ticket.keyframe_insert(data_path='location',frame=f)
 for f,isgone in [(1,False),(728,False),(729,True)]:
  ticket.hide_render=isgone
  ticket.keyframe_insert(data_path='hide_render',frame=f)

def backing():
 # Short, angled return visible from the right leaf. A narrow shadow behind
 # both cabinets separates the TV from the touch panels.
 v=K['wall'];u=K['tvU'];w=K['tvW'];l=w*9/16;Z=K['tvZ']+l/2
 r=.075
 inner=-1.12;outer=.747
 slab((inner+outer)/2,v+.159,(4.176-WZ+base)/2,outer-inner,.158,4.176-LOBBY,acrylic)
 slab((inner+outer)/2,v+.075,base+.053,outer-inner,.013,.106,alloy)
 for i in [inner+.002,outer-.002]:
  slab(i,v+.15,(4.176-WZ+base)/2,.006,.162,4.176-LOBBY,steel)
 slab(u,v+.069,Z,.341,.046,.243,slot)
 smooth_box((u,v+.043,Z),(w-.078,.069,l-.078),.014,slot)
 smooth_box((u,v+.0095,Z),(w,.017,l),.004,ink)
 inactive=mat('TV after the show','202326',.111,.311,coat=.75)
 slab(u,v+.00045,Z,w-.013,.0012,l-.017,inactive)
 for k in sides:
  slab(u,v,Z+k*(l/2-.0051),w-.007,.0037,.0093,slot)
  slab(u+k*(w/2-.0041),v,Z,.0082,.0038,l-.01,gasket)
 slab(u,v-.00038,Z-l/2,.046,.009,.006,slot)
 tube((u+.012,v-.004,Z-l/2),(u+.012,v-.0051,Z-l/2),.00093,red,16)
 for i in (-.007,0,.007):slab(u+i,v-.0026,Z-l/2+.0028,.005,.00022,.0016,alloy)
 # Small fittings; the upper disk is separate from the lower red fitting.
 X0=K['alarmU'];Z=K['alarmZ'];Z2=K['bellZ']
 smooth_box((X0,v+.052,Z),(.083,.052,.09),.0052,redbelt)
 slab(X0,v+.024,Z+.004,.041,.004,.041,slot)
 tube((X0,v+.022,Z+.005),(X0,v+.017,Z+.005),.014,alloy,24)
 axis_profile((X0,v+.081,Z2),(0,-1,0),[(0,.069),(.027,.074),(.041,.074),(.054,.068),(.066,.055),(.069,.029),(.07,.013)],redbelt,48)
 screw((X0,v+.011,Z2),(0,-1,0),.0053,alloy,slot)
 for i in range(3):slab(X0-.032,v+.013,Z2-.01+i*.009,.011,.001,.0032,slot)
 finish('共用液晶屏 · 壁面  /  Shared monitor',.00045,2)
def make(name,u,proc):
 group=obj(name,None,toe(u,0,0))
 group.empty_display_size=.106
 group.rotation_euler.z=A-pi/2
 previous={o.as_pointer() for o in scene.objects}
 proc()
 for ob in list(scene.objects):
  if ob.as_pointer() in previous:continue
  if ob.parent is None:ob.parent=group
 if name.endswith('Right'):
  sheet=next(o for o in group.children if o.name.startswith('热敏票'))
  spill(sheet)
  rollers(next(o for o in group.children if o.name.startswith('打印机  /  Feed')))
 group['Reference']='BV1C6J96VEDF t=466.82–476.30 / BV1mU1Lz9ES8 t=236.0, 269, 339.5, 389.97'
 group['Placement']='Door centres and photographic estimates. Cabinet flank and wall depth partly inferred.'
 return group
def assemble(left):
 body();touch(left);tray();paperout();logo_panel()
 if not left:feedpaper()
make('08.3  ·  壁挂屏  /  Standby',0,backing)
make('08.4  ·  自助兑票机 A  /  Left',-GAP,lambda:assemble(True))
make('08.4  ·  自助兑票机 B  /  Right',0,lambda:assemble(False))
coll('08  ·  入口大厅  /  Lobby')


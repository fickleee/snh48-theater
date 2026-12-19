"""Three dark seats below the prompters. Silhouette and colour from the
SNH48-柏欣妤 video of 8 Oct 2026. Internal hardware and seams inferred.
"""
from joinery import *
from upholstery import shell,sew,face
from stageplan import F,AUX_SEATS
leather=mat('Front chairs · anthracite','24232a',.421,noise=217,coat=.13)
border=mat('Pit chairs • welt','16161c',.405,noise=251,coat=.16)
thread=mat('Pit chairs • thread','54525b',.708,fabric=.12)
sole=mat('Pit chairs • foot','211e22',.569,.236,noise=128)
base=mat('Pit chairs • rails','413431',.384,.443,noise=101)
plug=mat('Pit chairs • black screws','3b393f',.291,.685)
nickel=mat('Pit chairs • hooks','9e9586',.349,.816)
def pebble():
 p=leather.node_tree.nodes['Principled BSDF']
 coord=node(leather,'ShaderNodeTexCoord',-1533,-1178)
 n=node(leather,'ShaderNodeTexVoronoi',-1131,-1184)
 n.feature='DISTANCE_TO_EDGE'
 n.inputs['Scale'].default_value=512
 n.inputs['Randomness'].default_value=.819
 link(leather,coord.outputs['Object'],n.inputs[0])
 r=node(leather,'ShaderNodeMapRange',-877,-1122)
 r.interpolation_type='SMOOTHSTEP'
 r.inputs[2].default_value=.183
 link(leather,n.outputs['Distance'],r.inputs[0])
 bump=node(leather,'ShaderNodeBump',-286,-1121)
 bump.inputs['Strength'].default_value=.381
 bump.inputs['Distance'].default_value=.000174
 link(leather,r.outputs[0],bump.inputs['Height'])
 if p.inputs['Normal'].is_linked:link(leather,p.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
 link(leather,bump.outputs[0],p.inputs['Normal'])
 p.inputs['Coat Roughness'].default_value=.269
 p.inputs['Specular IOR Level'].default_value=.318
def band(row,axis,material,r=.0023):
 path=[V(face(row,tau*k/128,axis)) for k in range(128)]
 round_path(path,r,material,9,closed=True)
def foot():
 smooth_box((0,-.013,.076),(.537,.526,.084),.022,sole,5)
 smooth_box((0,-.013,.121),(.552,.542,.017),.006,base)
 smooth_box((0,-.013,.132),(.547,.538,.007),.003,ink)
 for s in sides:
  for k in sides:
   x=.214*s;y=.211*k-.009
   axis_profile((x,y,0),(0,0,1),[(0,.038),(.002,.042),(.017,.043),(.021,.035),(.029,.035)],rubber,32)
   post(x,y,.022,.061,.026,plug,24)
   tor((x,y,.033),.026,.002,nickel,22)
   screw((x,k*.277-.013,.102),(0,k,0),.0049,plug,ink,phase=s)
  slab(s*.166,-.274,.156,.119,.009,.071,base)
  for k in sides:screw((s*.166+k*.039,-.278,.156),(0,-1,0),.0046,plug,ink,phase=s)
 data=shell([(.113,.234,.207,-.022,0,0,6),(.145,.262,.239,-.021,0,.001,6),
  (.223,.275,.249,-.02,0,0,7),(.347,.284,.268,-.016,.003,.005,7),
  (.374,.27,.254,-.016,.001,.002,6)],leather,sub=4)
 band(data[4],'Z',border)
 band(data[-4],'Z',border,.0021)
 return finish('底座  /  Recessed plinth and foot pads')
def seat():
 S=[(-.247,.191,.013,.411,.012,0,2.8),(-.223,.214,.053,.411,.012,-.005,3),
    (-.117,.241,.066,.414,.012,-.004,3.7),(.036,.252,.079,.421,.012,-.009,4.32),
    (.229,.254,.081,.441,.009,-.003,4.27),(.291,.243,.071,.44,.007,-.004,3.16),
    (.316,.214,.05,.432,.004,0,2.89),(.329,.183,.012,.431,0,0,2.61)]
 pan=shell(S,leather,'Y',sub=4,n=80)
 for a in (.378,pi-.378):
  sew(pan,a,'Y',border,thread,.00212)
 band(pan[-5],'Y',border,.00216)
 return finish('座包  /  Crowned seat')
def back():
 D=[(.354,.222,.045,-.214,.052,0,4.2),(.477,.261,.059,-.228,.041,.003,4.2),
    (.56,.267,.079,-.229,.039,.009,4.56),(.65,.269,.085,-.246,.032,.014,4.89),
    (.773,.273,.078,-.27,.028,.009,5.12),(.906,.271,.073,-.284,.027,.012,5),
    (1.,.261,.084,-.297,.022,.005,4.1),(1.036,.247,.076,-.304,.02,.001,3.8),
    (1.059,.224,.055,-.302,.018,0,3.4),(1.069,.206,.014,-.301,.014,0,2.9)]
 data=shell(D,leather,'Z',sub=5,n=84)
 for a in (.267,pi-.267):
  sew(data,a,'Z',border,thread,.0022)
 for a in (-.242,pi+.242):sew(data,a,'Z',border,thread,.00154)
 band(data[-9],'Z',border,.00226)
 # Rear finger grip runs under the small roll at shoulder height.
 for s in sides:
  axis_profile((s*.094,-.347,.839),(0,-1,0),[(0,.016),(.022,.016),(.026,.013),(.028,.011),(.037,.011)],base,22)
  screw((s*.094,-.388,.839),(0,-1,0),.0038,plug,ink,phase=s)
 round_path([(-.097,-.353,.839),(-.095,-.385,.839),(-.088,-.391,.839),(.088,-.391,.839),(.095,-.385,.839),(.097,-.353,.839)],.009,base,16)
 return finish('靠背  /  Upholstered back')
def arms():
 S=[(-.238,.021,.068,.473,0,0,4.3),(-.212,.047,.168,.469,0,0,5.4),
    (-.098,.054,.181,.469,0,0,6.4),(.145,.055,.183,.476,0,0,5.5),
    (.236,.054,.172,.481,0,0,4.5),(.292,.05,.158,.486,0,0,4.7),
    (.316,.039,.123,.487,0,0,3.6),(.325,.016,.081,.481,0,0,3.42)]
 C=[(-.231,.024,.021,.654,0,0,3),(-.204,.048,.033,.663,0,0,4.2),
    (-.034,.055,.039,.663,0,0,4.27),(.162,.054,.043,.665,0,0,3.9),
    (.25,.053,.041,.666,0,0,3.44),(.299,.047,.034,.664,0,0,3.33),
    (.316,.028,.021,.662,0,0,2.8)]
 a=shell(S,leather,'Y',sub=4)
 band(a[-5],'Y',border)
 b=shell(C,leather,'Y',sub=5)
 for t in (.129,pi-.129):sew(b,t,'Y',border,thread,.00181)
 for j in range(2):
  z=.415+j*.112
  for s in sides:
   screw((s*.054,-.133,z),(s,0,0),.0054,plug,ink,phase=j)
 return finish('扶手  /  Side bolster')
def install():
 pebble()
 parts=[foot(),seat(),back(),arms()]
 for n in range(3):
  root=obj('超级 VIP  ·  '+'左中右'[n],None,((n-1)*.697,AUX_SEATS,F))
  root['Status']='Seat chart confirmed. Near-black upholstery. Finish and dimensions inferred.'
  root.empty_display_size=.24
  for p in parts[:3]:
   item=copy(p,(0,0,0));item.parent=root
  for s in sides:
   item=copy(parts[3],(s*.283,0,0));item.parent=root
 for p in parts:D.objects.remove(p,do_unlink=True)


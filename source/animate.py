from core import *
from sequence import CUTS,FPS,span,camera
from render import aim
import matchcut
def keys(o,path,values):
 for f,v in values:
  setattr(o,path,v)
  o.keyframe_insert(data_path=path,frame=f)
def cue(o,prop,dark,lo,hi,fade=None):
 base=getattr(o,prop)
 keys(o,prop,[(1,base),(40*FPS,base),(42*FPS,base*dark),(int(lo*FPS),base*dark),(int(hi*FPS),base),(75*FPS,base)]+(fade or []))
def produce():
 coll('19  ·  九十秒  /  Film')
 scene.frame_start=1;scene.frame_end=90*FPS
 for i,cut in enumerate(CUTS):
  start,end=span(i)
  n=f'{i+1:02d}   {cut[1]}'
  d=D.cameras.new(n);d.clip_start=.043;d.clip_end=370
  c=obj(n,d)
  if cut[1]=='回望':c['Take range']=[start,end]
  marker=scene.timeline_markers.new(n,frame=start);marker.camera=c
  if i==2:
   # The hero tilt is also available as an unbound take in work files.
   if D.objects.get('rainLift'):
    c.name='bulbOrbit';d.name=c.name
    m=D.objects['rainLift'];m.name=n;m.data.name=n;marker.camera=m
   else:
    from optics import tilt
    tilt(c)
    continue
  if cut[1] in matchcut.MACRO:
   matchcut.key(c,cut[1],start,end)
   continue
  prev=None
  sample_frames=[*range(start,end,5),end]
  if cut[1] in ('检票口','红砖通道'):sample_frames=list(range(start-3,end+4))
  elif cut[2] is None:sample_frames=list(range(start,end+1))
  for f in sample_frames:
   p,t,l,focus=camera(i,(f-start)/(end-start),bulbs=True)
   v=V(t)-V(p);q=v.to_track_quat('-Z','Y')
   rot=q.to_euler('XYZ',prev) if prev else q.to_euler()
   c.location=p;c.rotation_euler=rot;prev=rot
   c.keyframe_insert(data_path='location',frame=f)
   c.keyframe_insert(data_path='rotation_euler',frame=f)
   d.lens=l;d.keyframe_insert(data_path='lens',frame=f)
   if focus:
    d.dof.use_dof=True;d.dof.focus_distance=v.length;d.dof.aperture_fstop=3.2
    d.dof.keyframe_insert(data_path='focus_distance',frame=f)
 matchcut.reprise(scene,obj,keys)
 matchcut.accent(light,keys)
 # Fade from architectural viewing light into the violet NII standby room,
 # hold through the seat dolly, run the overture and finish with a subdued house return.
 def state(o,prop,work,pre,off,show,bow):
  # Remain at performance level for the reverse. The front lights rake the stage.
  bow=show
  base=getattr(o,prop)
  keys(o,prop,[(f,base*v) for f,v in [(1,work),(944,work),(1005,pre),(1489,pre),(1516,off),(1559,off),(1596,show*.31),(1625,show),(1918,show),(1939,bow),(2023,bow),(2040,bow*.679),(2044,show*1.68),(2080,show*1.68),(2091,pre),(2140,pre)]])
 for o in scene.objects:
  n=o.name.split('.')[0]
  if o.type=='LIGHT':
   if n in ['Blue floor','Centre lintel']:
    p=o.data.energy
    keys(o.data,'energy',[(f,p*v) for f,v in [(1,0),(916,0),(943,1.183),(1513,1.183),(1515,0),(2081,0),(2091,1.132),(2141,1.132),(2160,0)]])
   elif n=='Seat spill':
    o.delta_location+=V(matchcut.OFFSET)
    p=o.data.energy
    keys(o.data,'energy',[(f,p*v) for f,v in [(1,0),(1344,0),(1345,1.19),(1388,1.19),(1389,0),(2160,0)]])
   elif n in ['House practical','Audience wash']:
    state(o.data,'energy',.552,.065,.019,.031,.342)
   elif n in ['Valance wash','Ceiling return']:
    state(o.data,'energy',1.,1.,0.,0.,.2)
   elif n=='Aisle practical':
    state(o.data,'energy',1.,.035,.002,.012,.362)
   elif n=='Bridge practical':
    state(o.data,'energy',.964,.001,0.,.001,.177)
   elif n in ['Wall wash','Booth practical']:
    state(o.data,'energy',.578,.061,.014,.032,.291)
   elif n in ['Key','Side fill']:
    state(o.data,'energy',.461,.001,.001,.002,.219)
   elif n in ['Fascia light','Porcelain arc','Wing']:
    state(o.data,'energy',.341,.001,.001,.015,.093)
   elif n=='Blinder array':
    state(o.data,'energy',.05,0,0,0,.002)
   elif n=='Backlight':
    state(o.data,'energy',.117,0,0,.027,.12)
    col=o.data.color[:]
    keys(o.data,'color',[(1,col),(1728,col),(1745,rgb('ff0d2c')),(1919,rgb('ff0d2c')),(1933,col)])
   elif n in ['LED return','Screen reflection']:
    base=o.data.energy;center=n=='Screen reflection'
    orig=.086 if center else .001
    curve=[(1,0),(912,0),(928,orig),(1513,orig),(1515,0),(1561,0),(1578,.126),(1594,.117),(1617,.184),(1646,.137),(1692,.083),(1707,.098),(1732,.021),(1751,.057),(1792,.038),(1827,.114),(1919,.113),(1921,0),(2041,0),(2044,.19),(2080,.19),(2084,0),(2091,orig),(2140,orig),(2160,0)]
    keys(o.data,'energy',[(f,base*v*(.24 if not center and 1550<f<1826 else 1)) for f,v in curve])
    for f,c in [(1,'391afa'),(1514,'3a0eff'),(1561,'4d8bff'),(1612,'a5bdfa'),(1688,'5793ff'),(1697,'fa992f'),(1738,'fb6f2a'),(1742,'571f93' if center else 'ff0623'),(1817,'5f3999' if center else 'fa0824'),(1828,'d69dbc' if center else 'fb0925'),(1922,'60214f'),(2044,'523cff'),(2080,'78c3fd'),(2091,'683eff')]:
     o.data.color=rgb(c);o.data.keyframe_insert(data_path='color',frame=f)
   elif n=='Passage wash':
    state(o.data,'energy',1.17,.083,.027,.048,.284)
   elif n in ['Tunnel downlight','House entry','Door spill']:
    state(o.data,'energy',.497,.294,.121,.121,.32)
   elif n in ['Step','Stair guide','Aisle guide']:
    state(o.data,'energy',.51,.182,.139,.109,.24)
  if o.name.startswith('Haze') and not o.name.startswith('Haze · Front'):
   e=next(q for q in o.data.materials[0].node_tree.nodes if q.type=='EMISSION')
   lnk=e.inputs[1].links[0];a=lnk.from_node.inputs[1]
   power=a.default_value
   if o.name.startswith('Haze · red ends'):
    gain=.423 if abs(o.location.x)>4.2 else .142
    keys(a,'default_value',[(1,0),(1818,0),(1829,gain),(1917,gain*.816),(1930,0)])
    continue
   keys(a,'default_value',[(f,power*v) for f,v in [(1,.026),(965,.026),(990,0),(1606,0),(1628,.058),(1691,.079),(1695,.167),(1721,.087),(1730,.041),(1745,.004),(1815,.017),(1850,.023),(1917,.011),(1934,.013),(2044,.184),(2080,.184),(2090,0)]])
   orig=o.rotation_euler.copy()
   for sec,delta in [(65,0),(67,-.115),(70,.183),(73.18,-.071),(76.2,.194),(80,0)]:
    o.rotation_euler=orig.copy();o.rotation_euler.z+=delta*(1 if o.location.x>0 else -1)
    o.keyframe_insert(data_path='rotation_euler',frame=round(sec*FPS))
 for name,work,dim,dark,show,bow in [
  ('Matrix bulb',.019,.00,0,0,.019),('InGaN LED',.136,.001,.001,.019,.134),('Iris LED',.14,.001,.001,.024,.13),
  ('Side ladder',.177,.00014,.00011,.0014,.169),('Header PARs',.169,.0004,.0001,.004,.123),
  ('Bridge · frosted globes',.571,.002,.001,.042,.29),('Luminaire · LCD',.56,.12,.051,.21,.31),
  ('Rig white',.208,.00017,.0001,.003,.143),('Rig downlight',.431,.017,.009,.014,.321),
  ('Letter faces',.085,.011,.002,.021,.342),('Cove',.213,.012,.004,.021,.235),
  ('Step lamp',.564,.169,.063,.116,.332),('Wayfinding',.714,.304,.146,.21,.41),
  ('Booth | screens',.81,.547,.413,.437,.48),('Booth | blue',.371,.21,.124,.183,.257),
  ('Booth | signal',.511,.356,.184,.241,.42),('Escape sign',.715,.246,.19,.21,.211)]:
  m=D.materials.get(name)
  if m:state(m.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'],'default_value',work,dim,dark,show,bow)
 # A row of clustered fixtures changes to ruby in the first number.
 for name in ['InGaN LED','Iris LED','Header PARs','Side ladder']:
  inputs=D.materials[name].node_tree.nodes['Principled BSDF'].inputs
  for field in ['Base Color','Emission Color']:
   old=inputs[field].default_value[:]
   keys(inputs[field],'default_value',[(1,old),(1730,old),(1745,rgba('8c0528')),(1813,rgba('a40928')),(1820,rgba('ff0421')),(1919,rgba('ff0421')),(1930,old)])
  power=inputs['Emission Strength']
  level=2.158 if name=='Header PARs' else .016 if name=='Side ladder' else .004
  garden=4.399 if name=='Side ladder' else 2.21
  keys(power,'default_value',[(1744,.013),(1808,.013),(1821,level),(1918,level),(2044,garden),(2080,garden)])
 # Violet chase across the twelve channel letters. They go out in the overture.

 from hall import prism
 import colorsys
 for j,m in enumerate(prism):
  p=m.node_tree.nodes.get('Principled BSDF').inputs
  energy=p['Emission Strength']
  flips=[(1,1.466),(897,1.466),(930,1.849)]
  for f in range(946,1509,6):
   v=(j-(f-944)*.0541)%12.
   flips.append((f,.014+1.314*(.5-.5*cos(tau*(v+4.27)/12))**.75))
  flips.extend([(1514,.034),(1518,0),(1735,0),(1758,.011),(1802,.023),(1812+j,2.834),(1919,2.876),(1938,1.518),(2040,1.363),(2044,1.173),(2080,1.544),(2091,.022+1.738*(.5+.5*cos(j*.557+.368))),(2140,1.193),(2160,.062)])
  keys(energy,'default_value',flips)
  e=p['Emission Color'];b=p['Base Color']
  vals=[(1,rgba('6cbfff')),(892,rgba('6cbfff')),(926,rgba('7214ff')),(1514,rgba('7214ff')),(1518,rgba('080c1f')),(1730,rgba('080c1f')),(1762,rgba('650619')),(1818,rgba('ff061a')),(1919,rgba('ff061a'))]
  for f in range(1930,2044,12):
   u=(.858-j*.0873+(f-1930)*.00397)%1
   vals.append((f,(*colorsys.hsv_to_rgb(u,.997,.897),1)))
  vals.extend([(2044,rgba('b48bff')),(2080,rgba('b48bff')),(2091,rgba('325bff')),(2140,rgba('325bff')),(2160,rgba('7b6aaf'))])
  keys(e,'default_value',vals);keys(b,'default_value',vals)
  # In the interval between the programme card and the first title the
  # LEDs are off. The opal letter fronts still reflect the violet fill.
  keys(b,'default_value',[(1518,rgba('c3c1bf')),(1558,rgba('c3c1bf')),(1566,rgba('080c1f'))])
 import flowerlight
 flowerlight.apply(scene)
 scene.frame_set(1)
 scene.camera=scene.timeline_markers[0].camera
 for area in C.screen.areas:
  if area.type=='VIEW_3D':
   sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA'
   sp.shading.color_type='TEXTURE';sp.shading.show_cavity=True
 scene.render.filepath='//frames/SD_'
 scene.cycles.volume_step_rate=3
 scene.cycles.volume_max_steps=96
 scene.cycles.samples=32
 scene.cycles.device='GPU'
 scene['Screening']='Run the script in the text editor. Independent video screens start at frame 2161.'
 player=D.texts.new('三屏放映.py')
 player.write((root/'source'/'player.py').read_text(encoding='utf8'))
 mapping=D.texts.new('正面取景.py')
 mapping.write((root/'source'/'rectify.py').read_text(encoding='utf8'))
 lenses=D.texts.new('拍摄机位.py')
 lenses.write((root/'source'/'lenses.py').read_text(encoding='utf8'))
 for sp in bpy.data.screens:
  for area in sp.areas:
   if area.type=='TEXT_EDITOR':area.spaces.active.text=player
 scene['Reconstruction']='Photographic interpretation of the November 2026 theatre. Measured proportions are estimates. See README.md.'
 from housecue import arrival
 arrival(scene)
 log('Timeline 1–2160')
produce()

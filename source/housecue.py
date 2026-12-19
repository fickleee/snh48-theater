"""White house lights and cool stage standby for the November NII preshow.

Work-light powers at frame one are the reference for each circuit. Screen
reflection is independent of the houselights, as are the later performance cues.
"""
from datum import DY
from bpy import data as D

WHITE=(1.,.947,.872)
VIOLET=(.445,.404,.925)
PASSAGE=(.938,.97,1.)
PRESHOW={
 'Audience wash':(3.05,WHITE),'Side fill':(1.38,(.825,.912,1.)),
 'Wall wash':(1.68,None),'Booth practical':(1.81,None),
 'Bridge practical':(.018,WHITE),'Key':(.011,(.724,.794,1.)),
 'Wing':(.17,(.107,.202,1.)),'Backlight':(.131,(.115,.22,1.)),
 'Fascia light':(.088,VIOLET),'Porcelain arc':(.058,VIOLET),
 'Blinder array':(0.,None),'Passage wash':(2.3347,PASSAGE),
 'Tunnel downlight':(2.738,PASSAGE),'House entry':(2.248,PASSAGE),'Door spill':(2.248,PASSAGE),
 'Step':(1.52,None),'Stair guide':(1.52,None),'Aisle guide':(1.52,None),
 'Valance wash':(1.,None),'Ceiling return':(1.,None)}
SURFACES={
 'Matrix bulb':.21,'InGaN LED':.46,'Iris LED':.35,'Side ladder':.51,
 'Header PARs':.52,'Bridge · frosted globes':.57,'Luminaire · LCD':.87,
 'Rig white':.78,'Rig downlight':2.71,'Letter faces':1.42,'Cove':1.08,
 'Step lamp':1.51,'Wayfinding':1.4,'Booth | screens':1.56,'Booth | blue':1.4,
 'Booth | signal':1.24,'Escape sign':1.36}
def arrival(s):
 if s.get('House cue')=='NII / 11.05 / doors':return
 frame,sub=s.frame_current,s.frame_subframe
 s.frame_set(1)
 def put(o,field,values):
  for f,w in values:
   setattr(o,field,w)
   o.keyframe_insert(data_path=field,frame=f)
 def hold(o,field,value):
  put(o,field,[(f,value) for f in (944,1005,1489,1513)])
 count=0
 for o in s.objects:
  if o.type!='LIGHT':continue
  key=o.name.split('.')[0]
  y=o.matrix_world.translation.y-DY
  if key=='House practical':
   mult,col=(3.71 if y<15 else .697),WHITE
  elif key=='Aisle practical':
   mult,col=(1.33,.992,.157,.038)[sum(y>t for t in (12,17,20))],WHITE
  elif key in PRESHOW:mult,col=PRESHOW[key]
  else:continue
  d=o.data
  hold(d,'energy',d.energy*mult)
  if col:
   c=d.color[:]
   put(d,'color',[(899,c),(944,col),(1513,col),(1516,c)])
  count+=1
 for name,gain in SURFACES.items():
  if m:=D.materials.get(name):
   socket=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
   hold(socket,'default_value',socket.default_value*gain)
   count+=1
 assert count>30,count
 s['House cue']='NII / 11.05 / doors'
 s.frame_set(frame,subframe=sub)
 print('House standby:',count,'circuits and luminous surfaces',flush=True)

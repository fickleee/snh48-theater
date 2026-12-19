"""Test the native weather dial and render repeatable light studies from fixed cameras."""
from pathlib import Path
import sys,os,argparse
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from render import configure,bpy,unlock_stills,output
from pano import layer_set
def set_state(s,level,frame):
 ctrl=next(o for o in s.objects if 'Override' in o and 'Clock' in o)
 ctrl['Override']=float(level)
 ctrl.update_tag(refresh={'OBJECT'})
 s.frame_set(frame)
 bpy.context.view_layer.update()
 v=next(o['Level'] for o in s.objects if o.name.endswith('Solar cue'))
 assert abs(v-(float(level) if level>=0 else ctrl['Clock']))<.0002
def verify(s):
 snapshots=[]
 for j,(level,f) in enumerate([(0,109),(1,68),(2,31),(3,109),(4,161),(-1,109),(-1,181),(-1,2160)]):
  set_state(s,level,f)
  w=s.world.node_tree.nodes['Background'].inputs['Strength'].default_value
  bulbs=bpy.data.materials['Amber incandescent glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
  lamps=s.objects['Warm stone'].data.energy
  rain=[o for o in s.objects if o.name.startswith('Rain ·') and not o.hide_render]
  beads=[o for o in s.objects if o.name.startswith('Windblown beads ·') and not o.hide_render]
  if j in (0,1):assert not rain and not beads
  if j in (2,5):assert len(rain)==3 and len(beads)==8
  humidity=next(n for n in s.compositing_node_group.nodes if n.label.endswith("Atmospheric veil"))
  amount=humidity.inputs[0].default_value
  assert abs(amount-[0,.289,1,.329,.12,1,.329,.12][j])<1e-4,(amount,level,f)
  snapshots.append([w,bulbs,lamps,len(rain),len(beads),amount])
  print('dial',level,'at',f,[round(x,4) for x in snapshots[-1]],flush=True)
 assert snapshots[5:]==snapshots[2:5]
 assert all(x[0]>y[0] for x,y in zip(snapshots,snapshots[1:5]))
 assert snapshots[0][1]<snapshots[2][1] and snapshots[3][2]>snapshots[0][2]
 for f in (432,462,505,556):
  s.frame_set(f)
  g=s.objects['02.6  ·  铜框地弹门 04']
  if f==462:assert abs(g.rotation_euler.z)<1e-4
  if f==556:assert abs(g.rotation_euler.z)>1.54
 for ob in list(s.objects)+list(bpy.data.lights)+[m.node_tree for m in bpy.data.materials if m.node_tree]+[s.world.node_tree,s.compositing_node_group]:
  if not ob.animation_data:continue
  for curve in ob.animation_data.drivers:
   assert curve.driver.is_valid,(ob.name,curve.data_path)
   if curve.driver.type=='SCRIPTED':assert curve.driver.is_simple_expression,(ob.name,curve.data_path)
 print('PASS • sky, lamps, rain, window beads, entrance movement and native expressions',flush=True)
def run(p,dest,w,spp,labels):
 bpy.ops.wm.open_mainfile(filepath=str(Path(p).resolve()))
 s=bpy.context.scene;unlock_stills(s)
 verify(s)
 if not labels:return
 layer_set('lower')
 configure(s,int(spp))
 dest=Path(dest);w=int(w);dest.mkdir(exist_ok=True,parents=True)
 for i,label in enumerate(labels,1):
  stem,*more=label.split('-')
  name=dest/(label+'.jpg')
  if name.is_file():continue
  fr=int(more[1]) if len(more)>1 else 109
  level=float(more[0]) if more and more[0]!='t' else -1
  set_state(s,level,fr)
  s.camera=s.objects.get(stem) or next(o for o in s.objects if o.type=='CAMERA' and stem=='rainLift' and o.name.startswith('03   灯泡字'))
  print(f'[{i}/{len(labels)}] {name}',flush=True)
  output(s,dest/'exposing.jpg',w,round(w*9/16))
  (dest/'exposing.jpg').replace(name)
if __name__=='__main__':run(*sys.argv[1:5],sys.argv[5:])


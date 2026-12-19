"""Exercise the UI operators using the scripts embedded in the delivered project.
Usage: python source/validation/controls.py <scene> <scratch directory> [--source]
No global preferences or scene files are written.
"""
from pathlib import Path
import sys,bpy,math
from projection import make

def cycle(project,dest,local):
 dest.mkdir(exist_ok=True,parents=True)
 make(dest)
 bpy.ops.wm.open_mainfile(filepath=str(project.resolve()))
 s=bpy.context.scene
 scripts={'三屏放映.py':'player.py','正面取景.py':'rectify.py','拍摄机位.py':'lenses.py'}
 for title,fn in scripts.items():
  src=(Path(__file__).resolve().parents[1]/fn).read_text(encoding='utf8')
  t=bpy.data.texts.get(title)
  if local:
   t=t or bpy.data.texts.new(title)
   t.clear();t.write(src)
  assert t is not None and t.as_string().strip()==src.strip(),title
 def op(fn):assert fn()=={'FINISHED'},fn
 code=bpy.data.texts['三屏放映.py'].as_string()
 def start():exec(compile(code,'三屏放映.py','exec'),{'__name__':'__main__'})
 start();start()
 l=bpy.data.texts['拍摄机位.py'].as_module()
 m=bpy.ops.sd267
 markers=lambda:{a.frame:a.camera.name for a in s.timeline_markers if a.camera}
 stored=markers()
 assert len(stored)==26 and s.frame_start==1
 def restored():
  assert s.frame_start==1 and s.frame_end==2160 and s.frame_current==1
  assert markers()==stored and s.camera.name==stored[1],(markers(),stored,s.camera)
  assert l.PARK not in s
 for i,(key,_,_) in enumerate(l.TAKES,1):
  s.sd267_take=key
  s.sd267_cue='1865'
  op(m.take)
  assert markers()=={} and s.camera.name==key,(key,s.camera.name)
  for prefix,take in [('HK264A','planCheck'),('WEST','westAngle')]:
   layer=next(c for c in s.collection.children if c.name.startswith(prefix+'  ·  '))
   assert layer.hide_viewport==(key!=take) and layer.hide_render
   assert all(o.hide_render for o in layer.objects)
  if key=='planCheck':assert s.camera.data.type=='ORTHO'
  if key in l.HALL:assert s.frame_current==1865 and abs(s.view_settings.exposure+.261)<.001
  if 'Take range' in s.camera:assert (s.frame_start,s.frame_end)==tuple(s.camera['Take range'])
  print(f'[{i}/{len(l.TAKES)}]',key,s.frame_current,flush=True)
 l.controller(s)['Override']=3.0
 op(m.film)
 restored()
 assert l.controller(s)['Override']==-1.
 for j,(cue,_,_) in enumerate(l.CUES):
  s.sd267_take='row08'
  s.sd267_cue=cue
  op(m.take);assert s.frame_current==int(cue)
 s.sd267_view='broadcast'
 s.sd267_center=str(dest/'triptych.mp4')
 s.sd267_mode='NII'
 op(m.project)
 assert s.frame_start==2161 and s.frame_end==2232 and s.camera.name=='broadcast'
 assert len(markers())==len(stored)+1
 def mapped(k):
  nt=s.objects['Video | '+k].active_material.node_tree
  return nt.nodes['Movie'].inputs[0].links[0].from_node.name!='Crop'
 assert all(mapped(k) for k in 'LCR')
 s.sd267_left,s.sd267_center,s.sd267_right=(str(dest/('p'+k+'.mp4')) for k in 'LCR')
 s.sd267_mode='FIT'
 s.sd267_start=.25
 op(m.project)
 assert not any(mapped(k) for k in 'LCR')
 assert s.frame_start==2161 and s.frame_end==2202,(s.frame_start,s.frame_end)
 for f in [2161,2167,2183,2202]:
  s.frame_set(f)
  for k,fps in zip('LCR',[24,30,25]):
   o=s.objects['Video | '+k]
   n=o.active_material.node_tree.nodes['Movie']
   assert Path(n.image.filepath).name=='p'+k+'.mp4'
   t=f-2161
   assert n.image_user.frame_offset==math.floor(t*fps/24)+round(.25*fps)-t,(k,f,n.image_user.frame_offset)
 op(m.back)
 restored()
 # Replacing a movie in place must update cached picture size, rate and duration.
 import shutil
 custom=(s.sd267_left,s.sd267_center,s.sd267_right,s.sd267_start)
 switch=dest/'reload.mp4'
 s.sd267_center=str(switch);s.sd267_left=s.sd267_right='';s.sd267_start=0
 for clip,dur,frames,dim in [('pC',48,60,(640,360)),('triptych',72,72,(852,480))]:
  shutil.copyfile(dest/(clip+'.mp4'),switch)
  op(m.project)
  assert s.frame_end-s.frame_start+1==dur
  node=s.objects['Video | C'].active_material.node_tree.nodes['Movie']
  assert tuple(node.image.size)==dim,(node.image.size[:],dim)
  assert node.image_user.frame_duration==frames
  op(m.back);restored()
 s.sd267_left,s.sd267_center,s.sd267_right,s.sd267_start=custom
 print('PASS reloaded delivery, same path with different frame rate and size')
 s.sd267_take='coffee'
 op(m.take);op(m.project);op(m.take);op(m.film)
 restored()
 if (project.resolve().parent/'media/Center.mp4').is_file():
  paths=(s.sd267_left,s.sd267_center,s.sd267_right)
  op(m.trial)
  assert (s.frame_start,s.frame_end)==(2161,2520)
  assert paths==(s.sd267_left,s.sd267_center,s.sd267_right)
  for key,name in zip('LCR',['Left','Center','Right']):
   node=s.objects['Video | '+key].active_material.node_tree.nodes['Movie']
   assert node.image.filepath.replace(chr(92),'/')=='//media/'+name+'.mp4'
   assert node.image_user.frame_duration==360
  op(m.back)
  restored()
  print('PASS trial, relative paths, custom paths preserved')
 print('PASS controls, repeated registration, camera unbinding, all cues, independent film rates, rectification and restoration')
if __name__=='__main__':cycle(Path(sys.argv[1]),Path(sys.argv[2]).resolve(),'--source' in sys.argv)


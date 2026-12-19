"""Ray-cast the finished model at the timber door, under the booth and by
the tier wall. Coordinates are metres in the model, not on-site measurements.
Usage: python source/validation/aisle_clearance.py FILE OUT.json [--before]
"""
from pathlib import Path
import bpy,json,sys,math,statistics
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from datum import UPPER,DY,MIDDLE
def check(file,dest,old=False):
 bpy.ops.wm.open_mainfile(filepath=str(Path(file).resolve()),use_scripts=False)
 ctx=bpy.context;s=ctx.scene
 for ob in s.objects:
  if ob.name.startswith(('Haze ·','Rain ·','Steam ·')):ob.hide_viewport=True
 s.frame_set(1291)
 ctx.view_layer.update()
 ctrl=s.objects.get('红砖通道  /  入场与击掌')
 if not old:
  assert ctrl is not None and not ctrl['击掌围栏']
  queue=next(o for o in s.objects if o.name.startswith('击掌时的移动隔离柱'))
  fixed=next(o for o in s.objects if o.name.startswith('Stepped rake'))
 def ray(x,y,h,direction,dist=3.):
  ok,hit,_,_,ob,_=s.ray_cast(ctx.evaluated_depsgraph_get(),(x,y+DY,h+UPPER),direction,distance=dist)
  return (math.dist((x,y+DY,h+UPPER),hit),ob.name) if ok else (None,'')
 def section(y,h):
  a,b=[ray(0,y,h,(i,0,0)) for i in (-1,1)]
  return dict(y=round(y,3),z=round(h,3),span=round(a[0]+b[0],5) if a[0] and b[0] else None,left=a[1],right=b[1])
 points=[(3.25,.952),(3.413,1.06),(3.637,1.105),(3.734,1.088),(3.93,.824),(4.566,.701),(5.62,.376),(5.704,1.27),
       (5.993,.018),(5.993,.858),(6.568,.347),(7.031,.598),(8.664,.018),(8.664,.858),(9.924,.483),(11.351,.018),(11.351,.523),(12.077,.169)]
 selected=[section(y,h) for y,h in points]
 floor=[section(3.82+i*.081,.11) for i in range(120)]
 lower=[p['span'] for p in floor if p['span']]
 ceilings=[(round(v,3),round(d+.2,4) if d else None,o) for v in [3.244,3.522,3.708,4.12,5.42,5.69,5.756,6.1] for d,o in [ray(0,v,.2,(0,0,1),5)]]
 print('Floor-level sections',len(lower),min(lower),statistics.median(lower),max(lower),flush=True)
 print('Cross-sections',[(p['y'],p['span']) for p in selected],flush=True)
 print('Headroom',[(y,c) for y,c,n in ceilings],flush=True)
 result=dict(selected=selected,head=ceilings,floor=floor)
 if not old:
  # On entrance the plaque is on the left only. The November
  # stage-facing-out camera sees the same fitting on screen right.
  guide=[ray(0,6.757,.648,(k,0,0)) for k in (-1,1)]
  print('Lower sign, entry left and right',guide,flush=True)
  assert '左墙低位灯牌' in guide[0][1] and '左墙低位灯牌' not in guide[1][1]
  assert guide[0][0] is not None and guide[1][0] is not None
  assert 1.73 < guide[0][0]+guide[1][0]<1.82
  result['plaque']=guide
  assert abs(statistics.median(lower)-MIDDLE)<.01
  assert min(lower)>MIDDLE-.066
  assert all(p['span']>1.62 for p in selected)
  assert all(c is None or c>2.08 for y,c,_ in ceilings)
  # Two parallel unobstructed travel lines, then the same pick with the belt in frame.
  for x in (-.52,.52):
   for z in (.062,.444,.86,1.22,1.62,1.85):
    hit=ray(x,3.09,z,(0,1,0),11.06)
    assert hit[0] is None,(x,z,hit)
  def toggle(enabled):
   ctrl['击掌围栏']=enabled;ctrl.update_tag();ctx.view_layer.update()
   s.frame_set(1291+int(enabled));ctx.view_layer.update()
   assert bool(queue.hide_render)==bool(queue.hide_viewport)==(not enabled)
   assert not fixed.hide_render and not fixed.hide_viewport
   test=section(4.896,.86)
   print('Farewell',enabled,test['span'],test['right'],flush=True)
   assert (test['right']==queue.name)==enabled
   return test
  result['mode']=[toggle(b) for b in [False,True,False]]
 Path(dest).write_text(json.dumps(result,ensure_ascii=False,indent=1),encoding='utf8')
if __name__=='__main__':check(*sys.argv[1:3],'--before' in sys.argv)

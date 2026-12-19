"""Open the native side panel and select the local OptiX GPU for this process.
Executed explicitly by Open.cmd, with Blender's automatic script execution disabled.
"""
import sys
from pathlib import Path
import bpy
source=Path(__file__).resolve().parent
sys.path.insert(0,str(source))
import player

def start():
 context=bpy.context
 if 'Video | C' not in context.scene.objects:raise RuntimeError('Open StarDream.blend first')
 context.preferences.view.show_splash=False
 pref=context.preferences.addons['cycles'].preferences
 try:
  pref.compute_device_type='OPTIX'
  pref.get_devices()
  gpu=[d for d in pref.devices if d.type=='OPTIX']
  if gpu:
   for d in pref.devices:d.use=d.type=='OPTIX'
   context.scene.cycles.device='GPU'
   print('OptiX', [d.name for d in gpu],flush=True)
  else:print('No OptiX GPU available for Cycles',flush=True)
 except (ValueError,TypeError) as e:print('OptiX unavailable',e,flush=True)
 player.register()
 if bpy.app.background:return
 import explore
 explore.register()
 # Show the project controls without changing the saved startup file.
 win=context.window
 area=max((a for a in win.screen.areas if a.type=='VIEW_3D'),key=lambda a:a.width)
 space=area.spaces.active
 space.show_region_ui=True
 if context.scene.camera:
  space.camera=context.scene.camera
  space.region_3d.view_perspective='CAMERA'
  space.region_3d.view_camera_offset=(0.,0.)
  space.region_3d.view_camera_zoom=0.
 area.tag_redraw()
 count=0
 def reveal():
  nonlocal count
  count+=1
  panel=next((r for r in area.regions if r.type=='UI'),None)
  if panel and panel.width>5:
   try:
    with context.temp_override(window=win,area=area,region=panel):
     panel.active_panel_category='星梦剧院'
    area.tag_redraw()
    if panel.active_panel_category=='星梦剧院':
     # Workbench draws its camera behind overlapping side regions.
     # Fit the gate to the remaining space after the sidebar has unfolded.
     main=next(r for r in area.regions if r.type=='WINDOW')
     tools=next((r.width for r in area.regions if r.type=='TOOLS'),0)
     w,h=main.width,main.height
     inset=panel.width if context.preferences.system.use_region_overlap else 0
     left=tools if inset else 0
     gate=min((w-inset-left)*.948,(h-56)*1.648)
     ratio=max(.18,gate/max(w,h))
     space.region_3d.view_camera_zoom=50*(2*ratio**.5-2**.5)
     space.region_3d.view_camera_offset=((inset-left)/(4*max(gate,1)),.006)
     area.tag_redraw()
     print('Ready • Star Dream Theater',flush=True)
     return
   except (RuntimeError,TypeError,AttributeError) as e:
    if count==8:print('Open side tab manually:',e,flush=True)
  if count<8:return .3
 bpy.app.timers.register(reveal,first_interval=.65)
start()


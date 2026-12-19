"""First-person exploration for the portable Windows launcher.
The viewport starts at the evaluated lens, never navigates the camera itself.
"""
import bpy
from mathutils import Vector

def leave_camera(context):
 sp=context.space_data
 rv=sp.region_3d
 if rv.view_perspective=='CAMERA':
  cam=(sp.camera or context.scene.camera).evaluated_get(context.evaluated_depsgraph_get())
  p,q,_=cam.matrix_world.decompose()
  rv.view_perspective='PERSP'
  rv.view_rotation=q
  rv.view_distance=1.6
  rv.view_location=p+q@Vector((0.,0.,-rv.view_distance))
  sp.lens=30.
 else:rv.view_perspective='PERSP'
 sp.clip_start=.017
 sp.clip_end=max(sp.clip_end,350.)
 sp.overlay.show_overlays=False
 sp.show_gizmo=False
 if sp.shading.type in {'SOLID','WIREFRAME'}:
  sp.shading.type='SOLID'
  sp.shading.light='STUDIO'
  sp.shading.color_type='TEXTURE'
 rv.update()
 context.area.tag_redraw()

class SD267_OT_roam(bpy.types.Operator):
 bl_idname='sd267.roam'
 bl_label='从这里自由行走'
 bl_description='从当前画面出发，鼠标转头，WASD 移动，左键停留。不会改动摄影机'
 @classmethod
 def poll(cls,c):return c.area and c.area.type=='VIEW_3D' and c.scene.camera is not None
 def execute(self,c):
  if c.screen.is_animation_playing:bpy.ops.screen.animation_cancel(restore_frame=False)
  window=next(r for r in c.area.regions if r.type=='WINDOW')
  with c.temp_override(region=window):
   leave_camera(c)
   if bpy.app.background or not bpy.ops.view3d.walk.poll():return {'FINISHED'}
   bpy.ops.view3d.walk('INVOKE_DEFAULT')
  return {'FINISHED'}

class SD267_OT_return_view(bpy.types.Operator):
 bl_idname='sd267.return_view'
 bl_label='回到原机位'
 bl_description='回到当前帧的摄影机，保留时间轴与相机动画'
 def execute(self,c):
  sp=c.space_data
  sp.camera=c.scene.camera
  sp.region_3d.view_perspective='CAMERA'
  sp.show_gizmo=True
  c.area.tag_redraw()
  return {'FINISHED'}

def draw_walk(self,c):
 l=self.layout
 row=l.row(align=True);row.scale_y=1.25
 row.operator('sd267.roam',text='自由探索',icon='ORIENTATION_VIEW')
 if c.space_data.region_3d.view_perspective!='CAMERA':
  row.operator('sd267.return_view',text='回到机位',icon='CAMERA_DATA')
 col=l.column(align=True)
 col.label(text='WASD 移动　E 上升　Q 下降')
 col.label(text='左键停留　Esc 撤回　滚轮调速')

def register():
 for cls in (SD267_OT_roam,SD267_OT_return_view):
  old=getattr(bpy.types,cls.__name__,None)
  if old:bpy.utils.unregister_class(old)
  bpy.utils.register_class(cls)
 bpy.types.SD267_PT_lens.prepend(draw_walk)


"""星梦剧院 · 三屏放映

在 Blender 文本编辑器执行本文件，回到 3D 视图按 N，打开「星梦剧院」。
先点「试映三路示例」可载入同目录 media 内的原创片。自选中屏视频时，两侧留空可跟随中屏。切到渲染预览或按 F12。
放映从第 2161 帧开始，原片 1 至 2160 帧始终保留。请另存工程以保留自己的片源链接。
「N 队正面录播」将一段固定正机的三块屏幕分别投射到场内。移动镜头或遮挡需要另行选段。
Blender 预览用于检查画面和投光。带原声导出使用 source/visit.py。
"""
import bpy
from pathlib import Path
import math
from bpy.props import StringProperty, EnumProperty, FloatProperty
BEGIN=2161
POSITIONS=[
 ('front','舞台正中',''),('row08','八排九座',''),('broadcast','正面全景',''),('stalls','后区斜视',''),
 ('rail','十六杆',''),('house','前区',''),('booth','控台',''),('stage','回望观众席','')
]
def source(path):
 p=Path(bpy.path.abspath(str(path))).expanduser().resolve()
 if not p.is_file():raise ValueError('没有找到文件  '+p.name)
 clip=bpy.data.movieclips.load(str(p),check_existing=False)
 try:
  fps=float(clip.fps);frames=int(clip.frame_duration);w,h=clip.size
 finally:bpy.data.movieclips.remove(clip)
 if fps<=0 or frames<1 or not w or not h:raise ValueError('无法解码视频  '+p.name)
 img=bpy.data.images.load(str(p),check_existing=True)
 if str(path).startswith('//'):img.filepath=str(path)
 img.source='MOVIE'
 # A file can be replaced under the same name during rehearsal.
 # Refresh the movie cache before switching any of the native screen nodes.
 img.reload()
 return img,fps,frames,w/h
def apply(center,left='',right='',mode='FIT',gain=2.7,view='front',start=0):
 """Set clips for real emission planes. Only the auxiliary range is affected."""
 s=bpy.context.scene
 if not all('Video | '+k in s.objects for k in 'LCR'):raise RuntimeError('需要先打开 StarDream.blend')
 if not center:raise ValueError('请先指定中屏视频')
 if mode in ('NII','QUAD','STRIP') and (left or right):
  raise ValueError('选择单片取景模式时请清空左、右分屏')
 if view not in s.objects or s.objects[view].type!='CAMERA':raise ValueError('找不到机位  '+view)
 if start<0:raise ValueError('视频起点不能小于零')
 videos={p:source(p) for p in {center,left,right} if p}
 duration=videos[center][2]/videos[center][1]-start
 if duration<=0:raise ValueError('起点不能超出中屏视频长度')
 rate=s.render.fps/s.render.fps_base
 for i,(key,filename) in enumerate([('L',left),('C',center),('R',right)]):
  img,fps,frames,aspect=videos[filename or center]
  o=s.objects['Video | '+key]
  w,h=o['Size']
  m=o.active_material
  nt=m.node_tree
  node=nt.nodes['Movie']
  # Previous projective mappings must not carry over to a new clip.
  for n in list(nt.nodes):
   if n.name.startswith('取景 · '):nt.nodes.remove(n)
  nt.links.new(nt.nodes['Crop'].outputs[0],node.inputs[0])
  node.image=img
  user=node.image_user
  user.use_auto_refresh=True;user.use_cyclic=True
  user.frame_start=BEGIN
  user.frame_duration=frames
  # Fractional frame rates also play at their original speed. The expression
  # consists only of Blender's simple math subset, without runtime handlers.
  user.driver_remove('frame_offset')
  user.frame_offset=0
  skip=round(start*fps)%frames
  if abs(fps-rate)<.00001:user.frame_offset=skip
  else:
   f=user.driver_add('frame_offset')
   f.driver.type='SCRIPTED'
   f.driver.expression=f'floor((frame-{BEGIN})*{fps/rate:.12f}+0.00001)+{skip}-(frame-{BEGIN})'
  uv=nt.nodes['Crop']
  k=(w/h)/aspect
  scale=(1,1);offset=(0,0)
  if mode in ('FIT','FILL'):
   choose=max if mode=='FIT' else min
   scale=(choose(1,k),choose(1,1/k))
   offset=tuple((1-v)/2 for v in scale)
  elif mode=='STRIP':
   scale=(1/3,1);offset=(i/3,0)
  uv.inputs[1].default_value=(*scale,1);uv.inputs[2].default_value=(*offset,0)
  out=nt.nodes['LED']
  out.inputs[1].default_value=gain
  if not out.inputs[0].is_linked:
   nt.links.new(node.outputs[0],out.inputs[0])
  node.label=img.name
  nt.nodes.active=node
 if mode=='NII':
  r=calibration()
  r.install(s,r.normalized())
 if bpy.data.texts.get('拍摄机位.py'):bpy.data.texts['拍摄机位.py'].as_module().rebind(s)
 s.frame_start=BEGIN
 s.frame_end=min(1048574,BEGIN+max(1,math.ceil(duration*rate))-1)
 marker=s.timeline_markers.get('三屏放映') or s.timeline_markers.new('三屏放映',frame=BEGIN)
 marker.frame=BEGIN;marker.camera=s.objects[view];s.camera=marker.camera
 s.view_settings.look='None'
 s.view_settings.view_transform='Khronos PBR Neutral'
 s.view_settings.exposure=-.261
 s.frame_set(BEGIN)
 bpy.context.view_layer.update()
 return s
def restore():
 s=bpy.context.scene
 marker=s.timeline_markers.get('三屏放映')
 if marker:s.timeline_markers.remove(marker)
 s.frame_start=1;s.frame_end=2160;s.frame_set(1)
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=0
 bpy.context.view_layer.update()
class SD267_OT_play(bpy.types.Operator):
 bl_idname='sd267.project'
 bl_label='载入三屏'
 bl_options={'UNDO'}
 def execute(self,context):
  s=context.scene
  try:apply(s.sd267_center,s.sd267_left,s.sd267_right,s.sd267_mode,s.sd267_gain,s.sd267_view,s.sd267_start)
  except Exception as e:
   self.report({'ERROR'},str(e));return {'CANCELLED'}
  self.report({'INFO'},'已载入。渲染预览或 F12 可查看视频投光。')
  return {'FINISHED'}
class SD267_OT_trial(bpy.types.Operator):
 bl_idname='sd267.trial'
 bl_label='试映三路示例'
 bl_description='使用工程旁 media 文件夹下的左、中、右三段独立视频，保留上方的自选文件路径'
 bl_options={'UNDO'}
 def execute(self,context):
  s=context.scene
  try:apply('//media/Center.mp4','//media/Left.mp4','//media/Right.mp4','STRETCH',s.sd267_gain,s.sd267_view)
  except Exception as e:
   self.report({'ERROR'},str(e));return {'CANCELLED'}
  self.report({'INFO'},f'三路视频已载入，播放范围 {s.frame_start} 至 {s.frame_end}')
  return {'FINISHED'}
class SD267_OT_back(bpy.types.Operator):
 bl_idname='sd267.back'
 bl_label='返回九十秒原片'
 bl_options={'UNDO'}
 def execute(self,context):
  restore()
  return {'FINISHED'}
class SD267_PT_project(bpy.types.Panel):
 bl_idname='SD267_PT_project'
 bl_label='三屏放映'
 bl_order=2
 bl_space_type='VIEW_3D'
 bl_region_type='UI'
 bl_category='星梦剧院'
 @classmethod
 def poll(cls,context):return context.scene and 'Video | C' in context.scene.objects
 def draw(self,context):
  l=self.layout;s=context.scene
  l.label(text='两侧留空时跟随中屏')
  for field in ['center','left','right','mode','view','start','gain']:l.prop(s,'sd267_'+field)
  l.operator('sd267.project',icon='PLAY')
  if Path(bpy.path.abspath('//media/Center.mp4')).is_file():l.operator('sd267.trial',icon='FILE_MOVIE')
  if s.frame_start>=BEGIN:l.operator('sd267.back',icon='LOOP_BACK')
  l.label(text='切换到渲染预览或按 F12')
  l.label(text='保留片源链接请另存工程')
def calibration():
 text=bpy.data.texts.get('正面取景.py')
 if text:return text.as_module()
 import rectify
 return rectify
def register():
 for cls in [SD267_OT_play,SD267_OT_trial,SD267_OT_back,SD267_PT_project]:
  old=getattr(bpy.types,cls.__name__,None)
  if old:bpy.utils.unregister_class(old)
  bpy.utils.register_class(cls)
 S=bpy.types.Scene
 for field,label in [('center','中屏'),('left','左屏'),('right','右屏')]:
  setattr(S,'sd267_'+field,StringProperty(name=label,subtype='FILE_PATH'))
 S.sd267_mode=EnumProperty(name='画面',items=[('FIT','画面完整',''),('FILL','裁剪铺满',''),('STRETCH','拉伸',''),('STRIP','横排三等分',''),('NII','N 队正面录播','11 月开场正机。只需选择中屏文件')])
 S.sd267_view=EnumProperty(name='机位',items=POSITIONS)
 S.sd267_start=FloatProperty(name='起点（秒）',default=0,min=0)
 S.sd267_gain=FloatProperty(name='屏幕亮度',default=2.7,min=0,max=20)
 if bpy.data.texts.get('正面取景.py'):calibration().register()
 if bpy.data.texts.get('拍摄机位.py'):bpy.data.texts['拍摄机位.py'].as_module().register()
 print('3D 视图 → N → 星梦剧院')
if __name__=='__main__':register()


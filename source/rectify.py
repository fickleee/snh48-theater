"""可选的正面录播校正。只改变放映材质，保留影片本身。

先在工程中运行「三屏放映.py」，载入同一个中屏视频，左右留空。
到 3D 视图按 N，在「星梦剧院」中选择单独标定的 screens.json。
留空时用 N 队 11 月录播的近似取景。
"""
import json, math
from pathlib import Path
LABEL='取景 · '
DEFAULT={
 'L':[(1,92),(130,96),(133,275),(1,280)],
 'C':[(279,161),(593,161),(591,262),(281,261)],
 'R':[(713,96),(851,92),(851,280),(710,275)]}
def normalized():
 return {k:[[x/852,y/480] for x,y in v] for k,v in DEFAULT.items()}
def transform(q):
 # Browser image coordinates start at top left. UV in Blender starts at bottom left.
 pts=[(float(x),1-float(y)) for x,y in reversed(q)]
 if len(pts)!=4:raise ValueError('一块屏幕需要四个角')
 for j,(x,y) in enumerate(pts):
  u,v=pts[(j+1)%4];s,t=pts[(j+2)%4]
  if not (0<=x<=1 and 0<=y<=1 and (u-x)*(t-v)-(v-y)*(s-u)>.00024):
   raise ValueError('请检查校正坐标、顺序及每个取景框的面积')
 (x0,y0),(x1,y1),(x2,y2),(x3,y3)=pts
 a=x1-x2;b=x3-x2;c=x0-x1+x2-x3
 d=y1-y2;e=y3-y2;f=y0-y1+y2-y3
 den=a*e-b*d;g=(c*e-b*f)/den;h=(a*f-c*d)/den
 return [(x1-x0+g*x1,x3-x0+h*x3,x0),(y1-y0+g*y1,y3-y0+h*y3,y0),(g,h,1.)]
def install(scene,channels=None):
 import bpy
 trs={k:transform(channels[k]) for k in 'LCR'} if channels else {}
 materials={k:scene.objects['Video | '+k].active_material.node_tree for k in 'LCR'}
 if channels:
  imgs=[m.nodes['Movie'].image for m in materials.values()]
  if not imgs[0] or len(set(imgs))>1:
   raise ValueError('请先载入中屏视频，左右两侧留空')
 for key,nodes in materials.items():
  tex=nodes.nodes['Movie']
  for v in list(nodes.nodes):
   if v.name.startswith(LABEL):nodes.nodes.remove(v)
  if not channels:
   nodes.links.new(nodes.nodes['Crop'].outputs[0],tex.inputs[0])
   continue
  def add(kind,name,x,y,op=''):
   n=nodes.nodes.new('ShaderNode'+kind);n.name=LABEL+name;n.label=n.name;n.location=(x,y)
   if op:n.operation=op
   return n
  src=nodes.nodes['UV'].outputs['UV']
  # Compute homogeneous coordinates with actual shader nodes. The
  # resulting material remains functional in a saved file without an addon.
  prep=add('VectorMath','齐次坐标',-1522,-304,'ADD')
  nodes.links.new(src,prep.inputs[0]);prep.inputs[1].default_value=(0,0,1)
  dots=[]
  for j,name in enumerate('xyw'):
   n=add('VectorMath',name,-1281,-314-j*234,'DOT_PRODUCT')
   n.inputs[1].default_value=trs[key][j]
   nodes.links.new(prep.outputs[0],n.inputs[0]);dots.append(n.outputs['Value'])
  xy=add('CombineXYZ','视频采样坐标',-775,-337)
  for j,axis in enumerate('uv'):
   divide=add('Math',axis,-1021,-326-206*j,'DIVIDE')
   nodes.links.new(dots[j],divide.inputs[0]);nodes.links.new(dots[2],divide.inputs[1])
   nodes.links.new(divide.outputs[0],xy.inputs[j])
  nodes.links.new(xy.outputs[0],tex.inputs[0])
 bpy.context.view_layer.update()
def register():
 import bpy
 class SD267_OT_crop(bpy.types.Operator):
  bl_idname='sd267.warp'
  bl_label='应用录播取景'
  bl_options={'UNDO'}
  def execute(self,context):
   try:
    path=context.scene.sd267_calibration
    data=json.loads(Path(bpy.path.abspath(path)).read_text(encoding='utf8'))['channels'] if path else normalized()
    install(context.scene,data)
    self.report({'INFO'},'已应用校正。下一次载入会重新设置取景。')
    return {'FINISHED'}
   except Exception as err:self.report({'ERROR'},str(err));return {'CANCELLED'}
 class SD267_OT_resetUV(bpy.types.Operator):
  bl_idname='sd267.reset_uv'
  bl_label='解除取景'
  bl_options={'UNDO'}
  def execute(self,context):
   install(context.scene)
   return {'FINISHED'}
 class SD267_PT_crop(bpy.types.Panel):
  bl_idname='SD267_PT_crop'
  bl_label='正面录播取景'
  bl_order=3
  bl_options={'DEFAULT_CLOSED'}
  bl_space_type='VIEW_3D'
  bl_region_type='UI'
  bl_category='星梦剧院'
  @classmethod
  def poll(cls,context):return context.scene and 'Video | C' in context.scene.objects
  def draw(self,context):
   u=self.layout
   u.label(text='仅中屏选片，两侧留空')
   u.prop(context.scene,'sd267_calibration')
   u.label(text='留空采用 N 队 11 月开场')
   u.operator('sd267.warp');u.operator('sd267.reset_uv')
 for cls in [SD267_OT_crop,SD267_OT_resetUV,SD267_PT_crop]:
  old=getattr(bpy.types,cls.__name__,None)
  if old:bpy.utils.unregister_class(old)
  bpy.utils.register_class(cls)
 bpy.types.Scene.sd267_calibration=bpy.props.StringProperty(name='取景 JSON',subtype='FILE_PATH')
if __name__=='__main__':register()

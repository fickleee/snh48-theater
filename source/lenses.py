"""星梦剧院 · 机位、场灯与天气。在「三屏放映.py」启动时一同载入。"""
import bpy,json
from bpy.props import EnumProperty
TAKES=[
 ('upstairs','进门上楼到座位','三段楼梯，在四队灯箱前左转，年度 MVP 前平地掉头，级数估测'),
 ('coffee','进门到咖啡馆','经过取票机、周边处与唱片墙'),
 ('walkUp','沿街仰望','依据 7 月 11 日实拍相机轨迹'),
 ('crossing','街口横移','依据 7 月 11 日实拍相机轨迹'),
 ('followDoor','隔着玻璃看前台','依据 11 月 28 日晚场实拍相机轨迹'),
 ('bulbOrbit','灯泡字横移','雨中倒影的备选镜头'),
 ('corner','嘉兴路口',''),('west','门前向西','2026 年 7 月沿街机位，放平地平线'),('door','门前',''),('marquee','灯泡字',''),('stars','哈尔滨路',''),
 ('crossStreet','沿街向东','从 7 月走拍的西南位置看门头、路口与东嘉兴饮食店。'),
 ('tablet','街角铭牌','7 月走拍，深色牌面。题名字形推测，未补写小字。'),
 ('roofAir','屋顶俯瞰','以旧航拍和 7 月街景校核。设备布置推测。'),('roofReturn','屋顶西翼','高低两级屋面与折角'),
 ('planCheck','公示图叠合','金色为公示图，蓝色为模型主要墙面。对照线仅在视口显示。'),('westAngle','西侧外梯假设','只验证一种坡向和标高，未查实通往楼层。试搭部分仅在视口显示。'),
 ('foyer','服务台',''),('kiosk','取票机',''),('pick','出票口',''),('receipt','票根',''),
 ('discs','唱片墙',''),('sleeves','唱片墙正面','站在咖啡厅门内，正对木饰面唱片陈列。'),('album','唱片细部',''),('shop','周边',''),('pass','周边处通向咖啡厅','经过右手的扭蛋机和门槛'),('cafe','咖啡厅','面朝内侧小舞台'),
 ('study161','咖啡厅双柱','2024 导览中的固定骨架，陈列按近年更新'),('viewstage','小舞台回看侧门',''),('cafeentry','唱片墙旁的竖帘','11 月 7 日视角。竖帘背后是通向侧廊的玻璃门。'),('portico','哈尔滨路门廊','左边是咖啡厅，右边是寄存间'),
 ('locker','寄存间','中列和两侧柜体，纵深及编号为推定'),('lockercontrol','寄存终端','细部按 11 月导览近似'),('lockerleaf','门廊尽端','木门外侧，门后空间未复原'),
 ('stairs','前台左转',''),('firstbend','一楼转角',''),('teamboard','四队灯箱和演出海报','首个平台，右墙海报取自 7 月 19 日走拍'),('stairwell','第二段楼梯',''),('mvp','年度 MVP 墙','按 5 月和 8 月实拍，2025 年度四人'),('stairhead','楼梯上端',''),
 ('landing','二楼门前','从楼梯上端看向公式照墙'),('louvre','二楼格栅与走廊','兼顾照片墙与窗侧灯槽'),('mullion','毕业墙旁的窗','11 月 14 日应援会照片所示一侧'),
 ('niiwall','N 队公式照',''),('grad','荣誉毕业生',''),('cornerwall','两墙转角','十月正面照片重建机位，保留十一月的排布'),('backdoor','门厅回望','按 11 月 7 日反向机位，左侧门后空间未知'),('recess','木门右侧','黄牌与隔离柱所在的凹间，进深推定'),('entry','入场',''),
 ('row08','八排九座','11 月 5 日普通座票的落座视点'),('desk22','11 月 22 日斜俯机位',''),('broadcast','录播正机',''),
 ('stalls','观众席',''),('rail','十六杆',''),('stage','舞台回望',''),('25   回望','台上回望 · 6 秒','面光照向舞台，观众席保持暗场'),('prompters','超 V、提词器与三台主机','配合面光查看正中和左右机位'),('oblique','边梯望向座区',''),('window','观察窗外','窗后陈设为推测'),('booth','控台视野',''),
 ('vanity','化妆间','后台为独立布景，不推定其在楼内的位置'),('vanityBack','化妆间反向','朝向衣架一侧'),('mirror','镜台',''),('chair','镜前椅',''),('greenroom','衣架','')]
HALL={'row08','row01','desk22','broadcast','stalls','rail','stage','booth','oblique','window','prompters'}
CUES=[('1','工作灯',''),('1320','待场',''),('1544','熄灯',''),('1585','序曲开头',''),
 ('1715','序曲 · 格栅',''),('1775','序曲 · 花',''),('1865','红月',''),('1952','面光 · 暗场回望',''),('2064','藤花',''),('2110','48Hz','')]
PARK='JX267 • cameras'
def controller(s):return next((o for o in s.objects if 'Clock' in o and 'Override' in o),None)
def unbind(s):
 if PARK not in s:
  mapped={m.name:m.camera.name for m in s.timeline_markers if m.camera and m.name!='三屏放映'}
  s[PARK]=json.dumps(mapped,ensure_ascii=False)
 for m in s.timeline_markers:
  if m.name!='三屏放映':m.camera=None
def rebind(s):
 if PARK in s:
  for k,v in json.loads(s[PARK]).items():
   if k in s.timeline_markers and v in s.objects:s.timeline_markers[k].camera=s.objects[v]
  del s[PARK]
def studies(s,name=''):
 for group in s.collection.children:
  key={'HK264A':'planCheck','WEST':'westAngle'}.get(group.name.split('  ·  ')[0])
  if key:group.hide_viewport=(name!=key)
def mainfilm(s):
 studies(s)
 marker=s.timeline_markers.get('三屏放映')
 if marker:s.timeline_markers.remove(marker)
 rebind(s)
 s.frame_start=1;s.frame_end=2160
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=0
 if controller(s):
  ob=controller(s);ob['Override']=-1.0;ob.update_tag(refresh={'OBJECT'})
 s.frame_set(1)
 marker=next((m for m in s.timeline_markers if m.frame==1 and m.camera),None)
 if marker:s.camera=marker.camera
 bpy.context.view_layer.update()
def select(s,name,cue=1320):
 cam=s.objects.get(name)
 if cam is None or cam.type!='CAMERA':raise ValueError('工程中没有这个机位')
 marker=s.timeline_markers.get('三屏放映')
 if marker:s.timeline_markers.remove(marker)
 unbind(s)
 studies(s,name)
 if name=='bulbOrbit':a,b=313,432
 elif 'Take range' in cam:a,b=cam['Take range']
 elif name in HALL:a=b=int(cue)
 elif name in ('pick','receipt'):a=b=674
 elif name=='kiosk':a=b=632
 else:a=b=181
 # Keep a scrub range for a static camera, including all lighting cues.
 if a==b:s.frame_start=1;s.frame_end=2160
 else:
  s.frame_start=1;s.frame_end=b;s.frame_start=a
 s.camera=cam;s.frame_set(a);s.camera=cam
 s.view_settings.look='None'
 if name in HALL and a>=1033:
  s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=-.261
 else:
  s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=0
 bpy.context.view_layer.update()
class SD267_OT_take(bpy.types.Operator):
 bl_idname='sd267.take'
 bl_label='切到机位'
 bl_options={'UNDO'}
 def execute(self,context):
  s=context.scene
  try:select(s,s.sd267_take,s.sd267_cue)
  except Exception as e:
   self.report({'ERROR'},str(e));return {'CANCELLED'}
  for a in context.screen.areas:
   if a.type=='VIEW_3D':
    sp=a.spaces.active;sp.camera=s.camera;sp.region_3d.view_perspective='CAMERA'
  return {'FINISHED'}
class SD267_OT_film(bpy.types.Operator):
 bl_idname='sd267.film'
 bl_label='恢复影片和自动天气'
 bl_options={'UNDO'}
 def execute(self,context):
  mainfilm(context.scene)
  return {'FINISHED'}
class SD267_PT_lens(bpy.types.Panel):
 bl_idname='SD267_PT_lens'
 bl_label='拍摄机位'
 bl_space_type='VIEW_3D'
 bl_region_type='UI'
 bl_category='星梦剧院'
 bl_order=1
 @classmethod
 def poll(cls,context):return context.scene and controller(context.scene) is not None
 def draw(self,context):
  l=self.layout;s=context.scene;q=controller(s)
  l.prop(s,'sd267_take')
  if s.sd267_take in HALL:l.prop(s,'sd267_cue')
  if s.sd267_take=='upstairs':
   aisle=s.objects.get('红砖通道  /  入场与击掌')
   if aisle:l.prop(aisle,'["击掌围栏"]',text='击掌围栏')
  if s.sd267_take=='planCheck':l.label(text='金色为公示图，蓝色为模型')
  if s.sd267_take=='westAngle':l.label(text='外梯高度与方向仅是假设')
  if s.sd267_take in ('westAngle','planCheck'):l.label(text='对照层仅供实体视图查看')
  l.operator('sd267.take',icon='CAMERA_DATA')
  l.label(text='自动 −1   晴 0   阴 1   雨 2')
  l.label(text='雨后 3   夜 4   可用小数')
  l.prop(q,'["Override"]',text='天气',slider=True)
  l.operator('sd267.film',icon='LOOP_BACK')
def register():
 for c in [SD267_OT_take,SD267_OT_film,SD267_PT_lens]:
  old=getattr(bpy.types,c.__name__,None)
  if old:bpy.utils.unregister_class(old)
  bpy.utils.register_class(c)
 bpy.types.Scene.sd267_take=EnumProperty(name='镜头',items=TAKES)
 bpy.types.Scene.sd267_cue=EnumProperty(name='灯光',items=CUES,default='1320')
if __name__=='__main__':register()

"""Camera positions using the ticket chart and the geometry in hall.py.
Rows r01..r10 run front to back. 'p' is standing and 'v' is the three
front chairs. The camera sits at estimated eye height in the empty house.
The viewing window covers 144° × 81° at a uniform angular resolution.
"""
from math import atan2,hypot,pi,radians,degrees
import json
from pathlib import Path
import sys
from stageplan import edge,seat_arc,stand_y,AUX_SEATS,MID_Y,WING_Y
ANGLE=radians(144)
LAT=ANGLE*9/16
def seat(zone,row,n,x,y,z):
 center=atan2(-x,23.721-y)
 left=atan2(-7.16-x,WING_Y-y)
 right=atan2(7.16-x,WING_Y-y)
 middle=(left+right)*.5
 # From a corner the wings occupy different horizontal angles.
 # Leave room for the nearer wing without swinging away from centre.
 yaw=center*.58+middle*.42
 pitch=atan2(7.03-z,hypot(x,23.721-y))
 if zone=='r':
  key=f'r{row:02d}{n:02d}'
  label=f'{row} 排 {n} 座'
 elif zone=='p':
  key=f'p{n:03d}'
  label=f'{n} 杆' if n<=24 else f'站区 {n} 号'
 else:
  key=f'v{n}';label='超级 VIP · '+'左中右'[n-1]
 return key,dict(zone=zone,row=row,number=n,pos=[round(a,5) for a in (x,y,z)],
     label=label,yaw=round(yaw,7),pitch=round(pitch,7),fov=round(radians(49 if zone=='r' else 58),7))
def locations():
 data={}
 def add(*args):
  k,st=seat(*args)
  assert k not in data
  data[k]=st
 for j in range(10):
  for i in range(12):
   for side in (1,-1):
    n=2*i+(1 if side>0 else 2)
    x=side*(1.649+i*.537)
    add('r',j+1,n,x,14.04-.89*j+seat_arc(j,x)[0],5.935+.301*j+1.210)
 start=1
 for j,count in enumerate((12,10,10,10,8)):
  for i in range(count):
   for side in (1,-1):
    n=start+2*i+(side<0)
    x=side*(1.48+(i+(12-count)//2)*.54)
    y=stand_y(x,j)
    add('p',j+1,n,x,y,4.48+1.625)
  start+=2*count
 for j in range(3):
  add('v',1,j+1,(j-1)*.697,AUX_SEATS,4.48+1.21)
 assert len(data)==343
 assert [s['number'] for s in data.values() if s['zone']=='p']==list(range(1,101))
 for st in data.values():
  x,y,z=st['pos']
  for a,b in [(-7.16,WING_Y),(7.16,WING_Y),(0.,MID_Y)]:
   assert abs(atan2(a-x,b-y)-st['yaw'])<ANGLE*.49,st
   for h in (5.54,8.55):
    assert abs(atan2(h-z,hypot(a-x,b-y))-st['pitch'])<LAT*.49
 from datum import house
 for st in data.values():st["pos"]=[round(x,5) for x in house(st["pos"])]
 return data
def remove_tripods(scene):
 """Free numbered standing places, including the temporary camera fittings."""
 for obj in scene.objects:
  if obj.name.startswith(('House cameras ·','Lens hoods ·')):obj.hide_render=True
def camera(cam,seat,wide=False):
 from mathutils import Euler
 data=cam.data
 cam.location=seat['pos']
 yaw,pitch=seat['yaw'],seat['pitch']
 cam.rotation_mode='XYZ'
 cam.rotation_euler=Euler((pi/2 if wide else pi/2+pitch,0,-yaw),'XYZ')
 data.clip_start=.033
 data.clip_end=180
 if wide:
  data.type='PANO'
  data.panorama_type='EQUIRECTANGULAR'
  data.longitude_min=-ANGLE/2;data.longitude_max=ANGLE/2
  data.latitude_min=pitch-LAT/2;data.latitude_max=pitch+LAT/2
 else:
  data.type='PERSP'
  data.sensor_width=36;data.sensor_fit='HORIZONTAL'
  data.lens=21.74 if seat['zone']=='r' else 18.21
def index(dest):
 data=dict(range=[ANGLE,LAT],places=locations())
 Path(dest).write_text('window.SDseats='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
if __name__=='__main__':
 data=locations()
 print(len(data),'viewpoints')
 for k in ('r0109','r1024','p016','p100','v2'):print(k,data[k])
 if len(sys.argv)>1:index(sys.argv[1])

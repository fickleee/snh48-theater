"""Compare the front camera with two fixed standby shots at a common scale.
Python + numpy + opencv-python. Supply your own stills in the stated order.
The footage is not embedded in the project. Pixel intensities are not lux.
"""
from pathlib import Path
import argparse,json,cv2 as cv,numpy as np
root=Path(__file__).resolve().parents[2]
times=['BV1Cq4h6aETf 00:27','BV1oMsj6MEtV 00:57','broadcast_dim']
zones={'header':[210,66,638,110], 'panel':[294,176,570,246], 'floor':[295,289,574,346],
       'left_dark':[100,221,175,385], 'apron':[192,343,620,429]}
def measure(path):
 im=cv.imdecode(np.fromfile(path,dtype=np.uint8),cv.IMREAD_COLOR)
 if im is None: raise ValueError(path)
 if abs(im.shape[1]/im.shape[0]-16/9)>.02:raise ValueError('Use a 16:9 frame without extra letterboxing')
 a=cv.resize(im,(852,480),interpolation=cv.INTER_AREA)
 x,y=215,120
 blue=(a[y:293,x:666,0]>113).astype('uint8')
 c=max(cv.findContours(blue,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0],key=cv.contourArea)
 outline=cv.approxPolyDP(c,6,True).reshape(-1,2)+[x,y]
 if len(outline)!=4:raise ValueError('Expected 4 visible corners '+str(outline))
 center=outline.mean(axis=0)
 # TL, TR, BR, BL
 q=outline[np.argsort(np.arctan2(outline[:,1]-center[1],outline[:,0]-center[0]))]
 mono=cv.cvtColor(a,cv.COLOR_BGR2GRAY)
 values={name:float(round(float(mono[y:r,x:w].mean()),2)) for name,(x,y,w,r) in zones.items()}
 return dict(corners=q.tolist(),gray=values)
def compare(paths):
 values={label:measure(p) for label,p in zip(times,paths)}
 image=values[times[-1]]
 for label in times[:2]:
  e=np.array(values[label]['corners'])-image['corners']
  errors=np.linalg.norm(e,axis=1)
  values[label]['distance_px']=errors.round(2).tolist()
 return dict(size=[852,480],zones=zones,measurements=values)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('nov05',type=Path)
 p.add_argument('nov14',type=Path)
 p.add_argument('render',nargs='?',default=root/'views'/'Standby.jpg',type=Path)
 p.add_argument('--save',type=Path)
 args=p.parse_args()
 output=json.dumps(compare([args.nov05,args.nov14,args.render]),indent=2)
 print(output)
 if args.save:args.save.write_text(output+'\n',encoding='utf8')

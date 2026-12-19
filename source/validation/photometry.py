"""Check a matched pair of full-stage camera images at 852 × 480.

Example sources are the 2026-11-05 opening at 280.79 s or the red moon
in the Nov 14 performance at 248 s. Use a frame without text in the sample
regions. These are mean code values in the two display images, not lux.
The source files stay with the user and do not enter the model.
"""
from pathlib import Path
import argparse,json
import cv2 as cv
import numpy as np

# Bounds are on the original full-stage camera. Leave out the station
# mark, the centre of the movie, and the performer on the centre mark.
show={
 'rig':[(75,11,810,36)],
 'portal':[(175,75,235,104),(583,72,668,103)],
 'wings':[(1,97,138,180),(702,88,840,166)],
 'letters':[(246,81,603,101)],
 'reveal':[(201,111,650,132)],
 'pilasters':[(166,153,183,245),(669,150,684,261)],
 'left':[(74,177,140,313)],
 'inner':[(276,177,331,310)],
 'right':[(724,185,812,305)],
 'shutter':[(226,294,345,315),(526,301,658,319)],
 'leftpool':[(22,326,233,355)],
 'rightpool':[(615,332,779,357)],
 'apron':[(371,277,484,306)],
 'cool':[(377,319,430,366)],
 'warm':[(432,319,478,366)],
 'front':[(140,382,300,421),(565,385,740,419)],
 'floor':[(361,401,489,437)],
 'halo':[(199,49,664,63)]
}
out={
 'portal':[(196,71,642,96)],'blinders':[(293,174,569,259)],
 'left':[(73,201,119,298)],'rig':[(312,6,619,56)],'floor':[(185,361,655,421)]
}
def read(p,areas):
 im=cv.imdecode(np.fromfile(str(p),np.uint8),cv.IMREAD_COLOR)
 if im is None or abs(im.shape[1]/im.shape[0]-16/9)>.015:
  raise ValueError(f'Expected a 16:9 frame, without letterboxing. {p}')
 rgb=cv.resize(im,(852,480),interpolation=cv.INTER_AREA)[:,:,::-1]
 return np.array([np.vstack([rgb[y:b,x:a].reshape(-1,3) for x,y,a,b in boxes]).mean(0)
                  for boxes in areas.values()])
def compare(ref,pic,areas):
 reference=read(ref,areas);test=read(pic,areas)
 return dict(file=pic.name,reference=ref.name,mean_absolute_difference=round(float(np.abs(test-reference).mean()),3),
  regions={k:dict(reference=a.round(2).tolist(),render=b.round(2).tolist()) for k,a,b in zip(areas,reference,test)})
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('reference',type=Path);p.add_argument('render',type=Path,nargs='+')
 p.add_argument('--dark',action='store_true')
 a=p.parse_args()
 print(json.dumps([compare(a.reference,f,out if a.dark else show) for f in a.render],indent=2,ensure_ascii=False))


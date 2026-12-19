"""Resample the two measured walk-through camera paths only. No video in the project."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation,Slerp
def prepare(path):
 cfg=json.loads((Path(__file__).with_name('elevation.json')).read_text(encoding='utf8'))
 paths=[]
 for stem in ('poses10','poses2660'):
  raw=json.loads((path/(stem+'.json')).read_text())
  ids=sorted(int(i) for i in raw)
  fields=[raw[str(i)] for i in ids]
  C=np.array([v['c'] for v in fields]);Q=np.array([v['q'] for v in fields])
  for i in range(1,len(Q)):
   if Q[i]@Q[i-1]<0:Q[i]*=-1
  base=np.arange(ids[0],ids[-1],30/24)
  centres=gaussian_filter1d(C,2.1,axis=0)
  centres=np.array([np.interp(base,ids,a) for a in centres.T]).T
  R=Rotation.from_quat(gaussian_filter1d(Q,1.86,axis=0))
  R=Slerp(ids,R)(base)
  # Camera coordinates: right, down, forward → right, up, backward
  M=R.inv().as_matrix()@np.diag([1,-1,-1])
  orient=np.roll(Rotation.from_matrix(M).as_quat(),1,axis=1)
  for i in range(1,len(orient)):
   if orient[i]@orient[i-1]<0:orient[i]*=-1
  paths.append(dict(source=cfg['url'],starts=ids[0]/30,focal=cfg['focal_px']*36/852,k=cfg['k'],
   raw_count=len(ids),fps=24,median=float(np.median([v['median'] for v in fields])),
   samples=[[list(p.round(7)),list(q.round(8))] for p,q in zip(centres,orient)]))
  print(stem,paths[-1]['raw_count'],len(base),paths[-1]['median'])
 Path(__file__).with_suffix('.json').write_text(json.dumps(paths,separators=(',',':')),encoding='utf-8')
if __name__=='__main__':prepare(Path(sys.argv[1]))


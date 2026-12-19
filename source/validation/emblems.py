"""Vectorise the four SNH48 team emblems at a common physical size.
Input references are listed below. The master uses the saved outlines, not an
enlargement of the 82px team tags. Run separately from Blender in CPython.
"""
from pathlib import Path
import sys,json
import numpy as np
from PIL import Image
import contourpy as cp
from scipy.ndimage import gaussian_filter,zoom,gaussian_filter1d
import shapely as sh
sources={
 's':'https://bkimg.cdn.bcebos.com/pic/d31b0ef41bd5ad6ed1c196b382cb39dbb6fd3caa',
 'n':'https://bkimg.cdn.bcebos.com/pic/f636afc379310a55831e2cadb44543a9822610b4',
 'h':'https://bkimg.cdn.bcebos.com/pic/09fa513d269759ee57849392b1fb43166c22df97',
 'x':'https://bkimg.cdn.bcebos.com/pic/d50735fae6cd7b896adceb97032442a7d9330e76'
}
def outline(image):
 rgb=np.asarray(image,dtype=float)
 h,w=rgb.shape[:2]
 base=np.median(rgb[:min(h//20,12),:,:],axis=(0,1))
 pure=255-base
 a=((rgb-base)*pure).sum(2)/(pure**2).sum()
 r=max(1,min(3,round(1450/w)))
 a=zoom(gaussian_filter(a,max(.426,w/1300)),r,order=3)
 lines=[]
 for p in cp.contour_generator(z=a).lines(.48):
  if len(p)<12:continue
  # Subpixel smoothing with periodic conditions so the last point joins cleanly.
  p=gaussian_filter1d(p[:-1],1.59,axis=0,mode='wrap')
  if np.ptp(p,axis=0).max()<3:continue
  lines.append(sh.LinearRing(p))
 shape=sh.build_area(sh.MultiLineString(lines))
 x0,y0,x1,y1=shape.bounds
 scale=2320/(x1-x0)
 # Coordinates in 0.1 mm with 1/100 mm precision.
 shape=sh.transform(shape,lambda p:(p-[(x0+x1)*.5,(y0+y1)*.5])*[scale,-scale])
 shape=sh.simplify(sh.set_precision(shape,.1),.58,preserve_topology=True)
 assert shape.is_valid
 return [ [list(np.rint(np.asarray(w.coords[:-1])*10).astype(int).reshape(-1).tolist()) for w in (p.exterior,*p.interiors)] for p in sh.get_parts(shape) if p.area>3 ]
if __name__=='__main__':
 src=Path(sys.argv[1])
 dst=Path(__file__).resolve().parents[1]/'crests.json'
 result={}
 for k in sources:
  points=outline(Image.open(src/('stamp_'+k+'.jpg')).convert('RGB'))
  print(k,len(points),sum(len(b)-1 for b in points),'voids',sum(len(w) for b in points for w in b)//2,'pts',file=sys.stderr)
  result[k]=points
 dst.write_text(json.dumps(result,separators=(',',':')),encoding='ascii')


"""Scale check on the October NII feed and the July, February and April tickets.
Do not treat recovered dimensions as a manufacturer specification. The camera
solution is relative to the kiosk, and the held tickets can be curled/tilted.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import least_squares
from terminal_solve import dims,form,project

cal=json.loads(Path(__file__).with_name('terminal.json').read_text())
k=cal['estimate']
marks=form([k[n]for n,*_ in dims])
prior=cal['cameras'][5]['camera']
# BV1C6J96VEDF seconds, landmarks in a 852x480 frame, paper edges near the
# slot, outer tip corners. No features of the visitor's ID card are used.
anchors=[
(475.828,dict(lipL=(206,183),rearL=(384,75),lt=(438,30),rt=(586,99),
 rb=(583,124),lb=(438,52),e0=(393,135),e3=(333,171),p0=(628,256),p1=(768,332),
 p2=(691,436),p3=(548,342)),[(464,55),(551,95)],[(366,164),(453,217)]),
(476.30,dict(lipL=(219,239),rearL=(417,93),lt=(490,54),rt=(677,150),
 rb=(667,173),lb=(487,79),e0=(425,178),e3=(370,223),p0=(723,329),p3=(635,447)),
 [(520,86),(630,140)],[(365,284),(465,355)]),
(476.50,dict(lipL=(159,277),rearL=(367,92),lt=(448,69),rt=(646,169),
 rb=(646,179),lb=(446,80),e0=(387,191),e3=(326,248),p0=(719,344),p3=(625,478)),
 [(478,96),(601,152)],[(320,319),(440,398)])]
# Parallel-edge averages. A near-normal, mildly curved sheet should be judged
# over multiple shots. These are apparent proportions, not rectified scans.
props={
 'BV1QGMC6aE7c / 226.5':[(41,78),(812,150),(807,467),(-9,398)],
 'BV1MsRMB6EdF / 113.5':[(236,272),(687,294),(698,480),(217,467)],
 'yas / lower ticket':[(177,355),(948,358),(965,678),(142,678)],
 'BV1VN411F73Y / 25.5':[(117,115),(713,133),(718,363),(108,374)],
 'BV1C6J96VEDF / 513.5':[(37,145),(375,294),(314,436),(-21,279)]}
def norm(p):return np.linalg.norm(p,axis=-1)
def ratios():
 for name,corners in props.items():
  edges=norm(np.roll(corners,-1,axis=0)-corners)
  yield name,edges[::2].sum()/edges[1::2].sum()
def capture(o):
 def loss(cam):
  proxy=project(cam,[marks[q]for q in o])
  delta=proxy-np.array(list(o.values()))
  uncertainty=np.array([6 if q in ('lipL','rearL','p3') else 4 for q in o])
  return np.r_[(delta/uncertainty[:,None]).ravel(),(cam-prior)/[260,260,.17,.29,.32,.18,120,.07]]
 return least_squares(loss,prior,loss='soft_l1',x_scale='jac').x
def sheet(sample):
 t,o,mouth,tip=sample
 c=capture(o)
 def line(u,y,z,w):return project(c,[(k['portX']+u+d*w/2,y,z)for d in (-1,1)])
 def estimate(params):
  u,w,dy,z,tipshift=params
  front=line(u,k['reach']-.001,k['portZ']+.001,w)
  end=line(u+tipshift,k['reach']-dy,z,w)
  return np.r_[(front-mouth).ravel()/5,(end-tip).ravel()/4,u/.005,tipshift/.004,(z-(.024 if t<476 else .003))/.009]
 a=least_squares(estimate,[0,.08,.1,.01,0],bounds=([-.01,.058,.045,.001,-.012],[.01,.10,.188,.054,.012]),x_scale='jac')
 u,w,d,z,dev=a.x
 camera_residual=norm(project(c,[marks[q] for q in o])-np.array(list(o.values())))
 return t,w,d,z,np.mean(camera_residual),float(np.sqrt(np.mean((estimate(a.x)[:8])**2)))*4.5
if __name__=='__main__':
 samples=np.array([sheet(a)for a in anchors])
 for t,w,d,z,e,f in samples:print(f'{t:7.3f}s | width {w*1e3:.1f}, reach {d*1e3:.1f}, height {z*1e3:.1f} mm | cabinet {e:.1f} px paper {f:.1f} px')
 r=dict(ratios());print({q:round(a,3)for q,a in r.items()})
 width=float(np.median(samples[:,1]))
 print('median width, apparent ratio, estimated length',width,np.median(list(r.values())),width*np.median(list(r.values())))


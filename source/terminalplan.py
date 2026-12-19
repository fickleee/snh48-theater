"""Constrained fit of the pair viewed from the entrance. Angles in radians."""
import json
from math import sin,cos,pi
from pathlib import Path
fit=json.loads((Path(__file__).parent/'validation/terminal.json').read_text(encoding='utf-8'))
K=fit['estimate']
A=K['mx_angle']
WX,WY,WZ=[K[k] for k in ('mx','my','mz')]
GAP=K['width']+K['gap']
def toe(u,v,w):
 return (WX+sin(A)*u+cos(A)*v,WY-cos(A)*u+sin(A)*v,WZ+w)
def view(p,q,l):
 return toe(*p),toe(*q),l
def match_lens(index):
 # Render the principal ray with the equivalent pinhole lens. The small barrel
 # distortion in each of the two source videos is kept in the solve only.
 import numpy as np
 from math import tan
 u,v,dist,yaw,pitch,roll,f,k=fit['cameras'][index]['camera']
 n=np.array([-sin(yaw)*cos(pitch),cos(yaw)*cos(pitch),sin(pitch)])
 r=np.array([cos(yaw),sin(yaw),0.])
 b=np.cross(n,r)
 R=np.array([r*cos(roll)+b*sin(roll),b*cos(roll)-r*sin(roll),n])
 ray=np.array([u-426.,v-240.])/f
 adj=ray.copy()
 for i in range(4):adj=ray/(1+k*(adj@adj))
 p=-R.T@np.r_[adj,1]*dist
 return view(p,p+n,f*36/852)
cameras={
 'kiosk':view((.413,-1.549,.723),(-.252,.133,.203),32.1),
 'pick':view((.314,-.521,.552),(-.059,.092,.138),38.1),
 'receipt':view((.098,-.118,.267),(-.094,.123,.028),54.4),
 'desk339':match_lens(0),
 'desk390':match_lens(1),
 'reader':match_lens(4),
 'thermal':match_lens(5),
 'menu':view((.111,-.473,.588),(.004,.101,.392),40.4),
 'slot':view((.071,-.131,.124),(-.055,.122,.035),59.8),
 'cashier':view((.041,-1.621,.486),(-.241,.173,.212),36),
 'labels':view((.135,-.708,.053),(-.006,.075,-.219),29),
 'stub':view((.141,-.163,.356),(-.084,.118,.036),60.1),
 'paper':view((.047,-.142,.264),(-.089,.121,.036),44.6),
 'standby':view((.29,-1.594,.775),(-.249,.155,.217),24.977),
 'till':view((.361,-1.334,.749),(-.127,.134,.196),29.83),
 'eye':view((-.046,-.044,.156),(-.135,.089,.001),72)
}


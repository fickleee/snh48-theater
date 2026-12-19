"""November 7, BV1y54E6fEU9, 00:24 to 00:27. 852 x 480 reference.

Only fixed features. Independent comparison in BV1gvs36LEFj, 00:07–00:10.
Priors on the openings and an eye-height regularizer fix similarity scale.
One radial term shared over six frames. Points covered by people are omitted.
The dark opening has no known destination. This fit only locates its jamb.
Angles reported relative to the 90-degree-open door position.
"""
from scipy.optimize import least_squares
from math import sin,cos,degrees
import numpy as np
# left aperture TL,TR,BL. Exit door - left jamb & tip, right jamb & tip,
# handle of right door, left handle and left tip at floor, LED at centre, right door bulletin panel.
D={
24:[[46,125],[206,136],[53,465],[425,72],[277,92],None,None,None,[286,345],None,None,None,None],
24.5:[[130,134],[268,142],[137,431],[456,83],[327,102],[752,-38],None,None,None,None,[320,-1],None,None],
25.5:[[151,138],[274,144],[153,396],[438,91],None,[645,3],[727,-61],[711,392],None,None,[331,26],[702,327],[639,303]],
26:[[139,135],[255,140],[143,388],None,None,[592,23],[662,-21],[648,357],None,None,[323,35],[637,314],[593,292]],
26.5:[[36,129],[160,136],[39,395],[329,94],[227,115],[494,42],[554,15],[546,334],[235,287],[227,401],[243,39],[544,290],[508,275]],
27:[None,[58,136],None,[244,111],[132,116],None,None,None,[140,285],[139,393],[154,41],None,None]}
def result(w,o=False,scale=.019):
 x,a,b,h,al,ar,LH,X,Y,Z,f,k=w[:12]
 # hall opens to the left and slightly ahead
 xl=-.856-.826*sin(al);yl=6.81-.826*cos(al)
 xr=.856+.826*sin(ar);yr=6.81-.826*cos(ar)
 pts=np.array([[x,a,h],[x,a+b,h],[x,a,0],[-.856,6.81,LH],[xl,yl,LH],[.856,6.81,LH],[xr,yr,LH],[xr,yr+.08,1.008],[xl+.06*sin(al),yl+.06*cos(al),1.008],[xl,yl,0],[X,Y,Z],[xr-.126*sin(ar),yr+.126*cos(ar),1.15],[xr-.671*sin(ar),yr+.671*cos(ar),1.15]])
 e=[]
 for i,(j,uv) in enumerate(D.items()):
  p=w[12+i*6:18+i*6]
  vx,vy,vz,u,v,r=p
  right=np.array([cos(u),sin(u),0])
  forward=np.array([-sin(u)*cos(v),cos(u)*cos(v),sin(v)])
  down=np.cross(forward,right)
  mat=np.array([cos(r)*right+sin(r)*down,cos(r)*down-sin(r)*right,forward])
  xy=(pts-p[:3])@mat.T
  flat=xy[:,:2]/np.maximum(.12,xy[:,2,None])
  pr=[426,240]+f*flat*(1+k*np.sum(flat**2,axis=1,keepdims=True))
  pick=[q for q,b in enumerate(uv) if b]
  error=pr[pick]-np.array([uv[q] for q in pick])
  e.extend((error/np.array([5 if t<3 else 15 if t in (6,7,9,11,12) else 7 for t in pick])[:,None]).flatten())
  e.extend([r/.02,(vz-1.52)/.103,(v+.057)/.08])
  if i:e.extend((p[:3]-w[(i-1)*6+12:15+6*(i-1)])/[.73,.71,.13])
  if o:print(j,p.round(3),'e',np.abs(error).mean().round(2),[list(map(int,row)) for row in error] if o==2 else '')
 e.extend((w[:12]-[-2.67,5.228,1.034,2.173,.03,.04,2.251,0,5.763,2.4,562,-.01])/[scale,.56,.113,.113,.297,.19,.04,.31,.49,.165,116,.168])
 return np.array(e)
def solve(scale=.019):
 sol=[]
 for A in [.036,.86]:
  w=[-2.67,5.3,1.02,2.17,A,0,2.25,0,5.8,2.4,560,0]+[q for i in range(len(D)) for q in (.62,4.-.22*i,1.52,1.05-i*.062,-.07,0)]
  for n in [4,1]:
   res=least_squares(result,w,kwargs={'scale':scale},loss='soft_l1',f_scale=n,max_nfev=40)
   w=res.x
  sol.append([res.cost,w])
 return min(sol,key=lambda v:v[0])[1]
if __name__=='__main__':
 for scale in (.45,.019):
  w=solve(scale)
  print('wall, near jamb, width, height',w[:4].round(3),'additional rotation',*[round(degrees(a),2) for a in w[4:6]])
  print('relative fit, origin at centre of corridor with Y = 6.81 at hinges, Z = 0 at floor')
  result(w,True,scale)


"""Harbin Rd public portico. Does a single Y offset agree in three frames?
July 11, BV11DNA6YEe3. Manual pixels on the actual 852 x 480 frames.
The lower corner of the projecting return is NOT the plane of the wall.
Estimates in our model scale. They are not surveyed coordinates.
"""
import numpy as np
from math import sin,cos,pi
from scipy.optimize import least_squares
source='https://www.bilibili.com/video/BV11DNA6YEe3/?t=129'
# Physical point names. A,B are the edges of the open recess at the street.
# M is the intermediate pier. D = lower cornice, T = upper cornice.
images={
128933:dict(
 top=[(201,159),(352,226)],bottom=[(0,144),(177,199),(207,208),(395,266)],
 pts=dict(D2=(451,285),T2=(454,261),P=(95,232),Q=(163,243),
 A=(286,249),M=(343,264),B=(377,273),W=(418,282)),
 eye=(19.1,-1.9,1.62,.2,.14,-.06)),
143933:dict(
 top=[(415,199),(545,250),(310,154),(401,193)],bottom=[(281,203),(397,237),(420,244),(608,300)],
 pts=dict(T=(236,117),D=(224,181),F=(214,408),D2=(661,317),T2=(665,295),
 P=(341,266),Q=(385,274),A=(486,279),M=(540,293),B=(581,304),W=(623,312),
 # The corners of a poster seen at a grazing angle.
 J=(152,243),K=(189,240)),
 eye=(18.3,-5.9,1.615,.64,.166,-.06)),
151867:dict(
 top=[(515,170),(579,204),(595,206),(702,261)],bottom=[(493,211),(575,243),(601,253),(728,304)],
 pts=dict(T=(451,119),D=(446,190),F=(425,410),D2=(790,331),T2=(794,306),P=(516,269),Q=(551,278),
 A=(638,293),M=(687,306),B=(724,318),W=(757,326),J=(342,239),K=(384,239)),
 eye=(15.4,-8.4,1.621,.874,.17,-.11))}
def xyz(v):
 a,m,b,p,q,w,l,h,e,foot,tip=v[:11]
 return dict(T=(10.056,-.903,tip),D=(9.966,-.83,foot),F=(9.463,-.098,.116),
 D2=(9.966,l,foot),T2=(10.056,l,tip),P=(9.612,p,h),Q=(9.612,q,h),A=(9.635,a,e),
 M=(9.625,m,e),B=(9.622,b,e),W=(9.61,w,3.55),J=(6.348,-.249,3.062),K=(7.923,-.249,3.062))
def project(cam,pts,f,k):
 x,y,z,a,b,d=cam
 front=np.array([-sin(a)*cos(b),cos(a)*cos(b),sin(b)])
 right=np.array([cos(a),sin(a),0])
 down=np.cross(front,right)
 axes=np.array([right*cos(d)+down*sin(d),down*cos(d)-right*sin(d),front])
 pc=(np.array(pts)-[x,y,z])@axes.T
 q=pc[...,:2]/pc[...,2:]
 return [426.,240.]+f*q*(1+k*(q*q).sum(axis=-1,keepdims=True))
def fit(relax=1,omit=0,report=True):
 seed=np.array([5.8,10.,13.8,2.34,4.03,22.65,31.1,3.16,3.42,3.66,5.,477,.0185]+[e for d in images.values() for e in d['eye']])
 sigma=np.array([1.7]*3+[1.2,1.2,2,.48,.25,.22,.12,.15,16,.035]+[z for d in images for z in (4,5,.165,.39,.17,.13)])
 def residual(v,stats=False):
  P=xyz(v)
  err=list((v-seed)/sigma/relax)
  for i,(j,marks) in enumerate(images.items()):
   cam=v[13+6*i:19+6*i]
   if omit==j:continue
   def pr(*p):return project(cam,[P[k] for k in p],*v[11:13])
   for a,b,key in [('D','D2','bottom'),('T','T2','top')]:
    full=np.array([P[a],P[b]])
    # Perspective-correct the longitudinal parameter of each edge.
    ends=pr(a,b)
    u,t=np.array(marks[key]).T
    k=(u-ends[0,0])/(ends[1,0]-ends[0,0])
    iz=(full-cam[:3])@np.array([-sin(cam[3])*cos(cam[4]),cos(cam[3])*cos(cam[4]),sin(cam[4])])
    alpha=k*iz[0]/(iz[1]*(1-k)+iz[0]*k)
    seg=project(cam,full[0]+(alpha[:,None]+[-.003,.003])[:,:,None]*(full[1]-full[0]),*v[11:13])
    err.extend((seg[:,0,1]+(u-seg[:,0,0])*np.diff(seg[:,:,1])[:,0]/np.diff(seg[:,:,0])[:,0]-t)/2.73)
   d=pr(*marks['pts'])-np.array(list(marks['pts'].values()))
   for k,w in zip(marks['pts'],d):
    err.extend(w/([3.2,4.8] if k in ('P','Q','A','M','B','W') else [7,7] if k in ('J','K','F') else [4,4]))
   if stats:print(j,cam.round(2),'resid px',dict(zip(marks['pts'],np.rint(d).astype(int).tolist())))
  err.append((v[4]-v[3]-1.69)/.23)
  return err
 r=least_squares(residual,seed,loss='soft_l1',f_scale=1.88,max_nfev=210)
 if report:
  print('Y A, M, B, p, q, w, L, H poster, H bays, low, high, f, k',r.x[:13].round(3))
  residual(r.x,True)
 return r.x
if __name__=='__main__':
 fit()
 for omit in images:print('omit',omit,fit(1,omit,False)[:3].round(2))


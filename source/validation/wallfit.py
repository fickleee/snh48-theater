"""Geometry check using jxy05's 2026-10-30 1440 x 1080 corner photograph.
The team-front controls are from the adjacent full-room photograph.
No picture files required. The Oct positions of individual paper prints are
not used to date the November wall. The outer reveal is shared by all prints.
"""
import numpy as np
from math import sin,cos
from scipy.optimize import least_squares
rows=[[(35,7),(123,7),(219,7),(324,8),(440,9),(568,9),(709,9)],[(34,138),(122,144),(218,151),(321,157),(435,165),(560,173),(700,181)],[(32,266),(119,277),(215,290),(318,305),(430,319),(554,335),(691,353)],[(28,395),(117,411),(211,427)]]
br=[[(115,131),(210,138),(311,145),(423,152),(550,159),(689,169),(843,177)],[(112,262),(206,275),(309,287),(421,303),(540,318),(679,336),(831,353)],[(108,396),(202,410),(305,431),(418,453),(533,476),(668,501),(818,529)],[(104,526),(201,550),(300,572)]]

# Team X: last two columns, rows under and alongside the crest.
left=[
 (0,-2,(195,-22),(288,159)),(0,-1,(198,147),(289,301)),
 (0,0,(199,302),(291,445)),(0,1,(200,454),(292,581)),(0,2,(201,603),(292,714)),
 (1,-1,(66,104),(188,287)),(1,0,(71,280),(191,445)),
 (1,1,(75,453),(193,593)),(1,2,(80,623),(195,738))]
def rotation(y,p,r):
 f=np.array([sin(y)*cos(p),-cos(y)*cos(p),sin(p)])
 a=np.array([-cos(y),-sin(y),0.])
 b=np.cross(f,a)
 return np.stack([a*cos(r)+b*sin(r),b*cos(r)-a*sin(r),f])
# Near-frontal shot (gallery1030_2). Corners at top left and bottom right
# of the last and first columns. A unit of scale is defined by a 254 mm
# wide frame, pending measured drawings.
front=[
 ((38,327),(97,399),(294,329),(350,402),(39,629),(98,696),(292,630),(350,696)),
 ((421,337),(477,405),(665,342),(720,410),(418,629),(476,697),(661,630),(717,697)),
 ((790,345),(844,412),(1028,350),(1080,415),(786,631),(841,698),(1022,633),(1076,699)),
 ((1146,352),(1199,416),(1375,356),(1428,421),(1140,635),(1193,699),(1368,636),(1420,700))]
def pin(x):
 u,v,h,y,p,r,f,k=x[:8]
 M=rotation(y,p,r)
 C=np.array([-u,v,h])
 def project(src):
  P=(np.asarray(src)*[-1,1,1]-C)@M.T
  a=P[:,:2]/P[:,2:]
  return [720,540]+f*a*(1+k*np.square(a).sum(axis=1,keepdims=True))
 return C,M,project
def solver(x,details=False):
 C,M,project=pin(x)
 dx,dz,w,q,X,Z,d0,z0,tx,tz,th=x[8:19]
 src=[];dst=[]
 for j,row in enumerate(rows):
  for i,(a,b) in enumerate(row):
   for sign,(A,B) in enumerate([(a,b),br[j][i]]):
    s=2*sign-1
    src.append((X+i*dx+s*w*.5,.038,Z-j*dz-s*q*.5))
    dst.append((350+A,362+B))
 for i,j,a,b in left:
  for sign,(A,B) in enumerate([a,b]):
   if B<0:continue
   s=2*sign-1
   src.append((.038,d0+i*tx-s*.127,z0-j*tz-s*th*.5))
   dst.append((A,B))
 src.extend([[.004,0,x[27]],[.012,.012,.1],[.012,.012,0]])
 dst.extend([[359,0],[346,942],[345,981]])
 c,m,frontal=pin(x[19:27])
 src2=[]; dst2=[]
 for k,marks in enumerate(front):
  for j,(A,B) in enumerate(marks):
   s=2*(j%2)-1
   side=4 if (j//2)%2==0 else 0
   row=2 if j<4 else -2
   src2.append((.038,d0+side*tx+(3-k)*x[28]-s*.127,z0+row*tz-s*th*.5))
   dst2.append((A,B))
 for n,A in enumerate((129,331,529,724,916,1101,1287)):
  src2.append((.012,x[29]+(3-n)*x[30],0))
  dst2.append((A,863 if n<4 else 862))
  src2.append((.012,x[29]+(3-n)*x[30],.1))
  dst2.append((A,841 if n<4 else 840))
 if details:return C,M,np.vstack((dst,dst2)),np.vstack((project(src),frontal(src2)))
 return np.r_[(project(src)-dst).ravel(),(frontal(src2)-dst2).ravel(),(x[7]-.008)/.015,(x[26]-.008)/.015,(x[6]-1047)/144,(x[25]-1047)/144,(x[25]-x[6])/64,(w-.254)/.009,(th-.307)/.009,(tz-.332)/.009,(tx-.271)/.009]
def locate(x,j,uv,plane=.04):
 C,M,_,_=solver(x,True)
 px=np.array(uv)
 q=(px-[720,540])/x[6];a=q.copy()
 for _ in range(7):a=q/(1+x[7]*np.square(a).sum(axis=1,keepdims=True))
 d=np.column_stack([a,np.ones(len(a))])@M
 p=C+d*(plane-C[j])/d[:,j,None]
 return p*[-1,1,1]
def fit():
 from math import pi
 guess=[1.94,2.261,1.424,.45,-.083,.006,1047,0.,.342,.407,.319,.386,.443,1.623,.405,1.387,.271,.332,.313,4.46,3.416,1.57,pi/2,-.02,0,1047,0.,2.605,1.635,3.112,.8]
 out=least_squares(solver,guess,x_scale='jac',loss='soft_l1',f_scale=2.)
 x=out.x
 c,R,obs,pred=solver(x,True)
 errors=np.linalg.norm(obs-pred,axis=1)
 print('Pose and dimensions',x.round(5).tolist())
 print('Mean • p95 • max reprojection error',np.round([errors.mean(),np.percentile(errors,95),errors.max()],3))
 assert errors.mean()<2.0 and np.percentile(errors,95)<4.5
 print('Outliers',np.column_stack([obs,pred]).round(2)[errors>6][:4])
 print('Centres',locate(x,1,[(532,204),(674,193),(823,181),(1015,167)])[:,[0,2]].round(4))
 print('Signs',locate(x,1,[(608,54),(880,40),(741,1),(741,84),(592,312),(871,310),(619,291),(619,345)],.018)[:,[0,2]].round(4))
 print('Sill',locate(x,1,[(1247,775),(1271,776),(1302,25)],0)[:,[0,2]].round(4))
 print('Corners',len(obs))
 return x
if __name__=='__main__':fit()
def check_scene(scene,roster):
 """Project the actual rail corners from the open Blender scene into the
 two survey poses. Four hall-of-fame frames are a held-out check."""
 import io,contextlib
 from mathutils import Vector
 from datum import PHOTO_X as R,UPPER as G
 with contextlib.redirect_stdout(io.StringIO()):x=fit()
 cam1=pin(x)[2];cam2=pin(x[19:])[2]
 poses=[];measurements=[]
 bars=[o for o in scene.objects if '边框' in o.name and o.get('Mounted')]
 prints=[o for o in scene.objects if 'Display' in o]
 assert len(bars)==126 and len(prints)==94
 # Oct 30, one-based row/column, cross-checked against whole-print
 # correlation and the Nov removals. SII 3/1 was removed, no reassignment.
 pins=[o for o in scene.objects if o.name.startswith('公式照 · 小金冠')]
 targets={o.parent:o['Display'] for o in prints}
 expected={'柏欣妤','胡晓慧','金莹玥','蒋舒婷','宋昕冉','杨冰怡'}
 assert len(pins)==len(expected) and {targets[o.parent] for o in pins}==expected
 print('Verified six physical pins against their current mounted prints')
 for item in prints:
  assert item.parent in bars and .034<(item.matrix_world.translation-item.parent.matrix_world.translation).length<.036
  assert len(item.data.uv_layers)>0 and len(item.data.materials)==1
 def corners(obj,side):
  # Local rails retain +/- .089 mm mitre gaps.
  w,_,h=obj.dimensions
  p=obj.matrix_world@Vector((side*w*.5,-.038,-side*h*.5))
  return (R-p.x,p.y-.372,p.z-G)
 def observe(proj,obj,side,target):
  poses.append(proj([corners(obj,side)])[0])
  measurements.append(target)
 graduates={o['Display']:o.parent for o in prints}
 for j,row in enumerate(rows):
  for i,(A,B) in enumerate(row):
   ob=graduates[roster['graduates'][j*7+i][0]]
   observe(cam1,ob,-1,(350+A,362+B))
   a,b=br[j][i]
   observe(cam1,ob,1,(350+a,362+b))
 team=[o for o in bars if abs(o.location.x-R)<.002]
 assert len(team)==96
 def locate_frame(k,col,row):
  y=x[14]+(4-col)*x[16]+(3-k)*x[28]+.372
  z=G+x[15]+(2-row)*x[17]
  matches=[o for o in team if abs(o.location.y-y)<.02 and abs(o.location.z-z)<.02]
  assert len(matches)==1,(k,col,row)
  return matches[0]
 for i,j,p,q in left:
  ob=locate_frame(3,4-i,2+j)
  if p[1]>=0:observe(cam1,ob,-1,p)
  observe(cam1,ob,1,q)
 for k,marks in enumerate(front):
  for j,pt in enumerate(marks):
   ob=locate_frame(k,4 if (j//2)%2 else 0,0 if j<4 else 4)
   observe(cam2,ob,2*(j%2)-1,pt)
 d=np.linalg.norm(np.subtract(poses,measurements),axis=1)
 print('Gallery rails',len(d),'mean, p95 and max reprojection residual in px',np.round([d.mean(),np.percentile(d,95),d.max()],3))
 assert d.mean()<2.9 and np.percentile(d,95)<5.75
 frames=sorted([o for o in bars if '殿堂' in o.name],key=lambda o:-o.location.x)
 assert len(frames)==4
 controls=[(488,140),(575,269),(627,127),(725,267),(771,110),(881,258),(950,93),(1077,252)]
 pos=cam1([corners(ob,s) for ob in frames for s in (-1,1)])
 dif=np.linalg.norm(np.subtract(pos,controls),axis=1)
 print('Upper rail checks',len(dif),'mean, max in px',np.round([dif.mean(),dif.max()],3))
 assert dif.max()<8.1


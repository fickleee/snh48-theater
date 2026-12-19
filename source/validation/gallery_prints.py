"""Cross-check the original paper prints across two October photos and two
November hanging videos. Use the whole printed surface. No face detection.
Run with the research stills and extracted zp images in one working folder.
"""
from pathlib import Path
import sys,os
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src))
tmp=Path(sys.argv[1])
os.environ['OPENBLAS_NUM_THREADS']='2'
import cv2 as cv,numpy as np,json,contextlib,io
from validation.wallfit import fit,pin
cv.setNumThreads(2)
with contextlib.redirect_stdout(io.StringIO()):
 x=fit()
q=json.loads((src/'roster.json').read_text(encoding='utf8'))

# Compare the printed artwork as a whole: no face features.
def norm(I):
 I=cv.resize(I,(45,56),interpolation=cv.INTER_AREA).astype('float32')[:,:,1]
 I=cv.GaussianBlur(I,(3,3),.7)
 return I
ids=sorted([i for group in q.values() for _,i in group])
known=[cv.imread(str(tmp/('zp_'+key+'.jpg'))) for key in ids]
def one(I,box):
 box=np.array(box,np.float32)
 V=cv.warpPerspective(I,cv.getPerspectiveTransform(box,np.array([[0,0],[44,0],[44,55],[0,55]],np.float32)),(45,56),flags=cv.INTER_LINEAR)
 return V
def query():
 I=cv.imread(str(tmp/'gallery1030_2.jpg'))
 J=cv.imread(str(tmp/'gallery1030_3.jpg'))
 dx,dz,w,h,X,Z,d0,z0,tx,tz,th=x[8:19]
 def corners(a,b,w,h):
  return [(a+u*w/2,b+v*h/2) for u,v in [(-1,1),(1,1),(1,-1),(-1,-1)]]
 for k,team in enumerate(['SII','NII','HII','X']):
  for j in range(5):
   for i in range(5):
    if i==j==2:continue
    z=z0+(2-j)*tz
    y=d0+(4-i)*tx+(3-k)*x[28]
    A=pin(x[19:])[2]([(.038,-u,v) for u,v in corners(-y,z,.224,th-.03)])
    yield (team,j,i),one(I,A)
 for k in range(24):
  j,i=divmod(k,7)
  A=pin(x)[2]([(u,.038,v) for u,v in corners(X+i*dx,Z-j*dz,w-.03,h-.03)])
  yield ('graduates',j,i),one(J,A)
pics=list(query())
def prep(img):
 # remove smooth gradients caused by the spotlights
 g=norm(img)
 a=cv.GaussianBlur(g,(13,13),3.4)
 return g-.86*a
def strip(a):
 a=np.float32(a).reshape(len(a),-1)
 a-=a.mean(axis=1,keepdims=True)
 a/=np.linalg.norm(a,axis=1,keepdims=True)+1.e-9
 return a
raw=np.array([prep(p) for k,p in pics])
def corr(sx,sy):
 r1=[prep(cv.warpAffine(d,np.float32([[sx,0,150*(1-sx)],[0,sy,200*(1-sy)]]),(300,400),borderMode=cv.BORDER_REPLICATE)) for d in known]
 k=np.asarray(r1)
 train=strip(k[:,6:-8,5:-5])
 v=np.array([strip(raw[:,6+y:48+y,5+x:40+x]) for y in range(-5,6) for x in range(-4,5)])
 res=np.einsum('pij,kj->pik',v,train,optimize=True)
 return res.max(axis=0),res.argmax(axis=0)
# Indices occupied in October that have no identical copy in the later
# website set. They stay out of the check. Do not shift the empty spaces
# into the middle of a team; the November footage shows full rows first.
left=[
 [7,10],[7,16],[1,7],[]]
def eligible():
 for k,team in enumerate(['SII','NII','HII','X','graduates']):
  raw=[i for i in range(24) if i not in (left[k] if k<4 else [])]
  for col,(n,jid) in zip(raw,q[team]):
   yield (k,24*k+col,ids.index(jid))
K,I,J=np.array(list(eligible())).T
M,S=corr(.826,.921)
a,b=corr(.937,.947)
M[96:]=a[96:];S[96:]=b[96:]

R=M[I,J]
order=M[I].argmax(axis=1)==J
print(len(I),'comparable prints in the two photos, best template agrees on',int(order.sum()),'median normalized correlation',round(float(np.median(R)),3))
assert order.all() and np.min(R)>.72
# Separate checks for the two additions, not present on the October wall.
for ix,img,box in [
 (-2,'BV1y54E6fEU9-48.jpg',[(332,269),(461,265),(468,434),(333,440)]),
 (-1,'BV1gvs36LEFj-30.7.jpg',[(185,155),(399,141),(413,415),(213,417)])]:
 raw=np.array([prep(one(cv.imread(str(tmp/img)),box))])
 r,_=corr(.937,.947)
 n,which=q['graduates'][ix]
 print(img,'order check',which==ids[r.argmax()],round(float(r.max()),3))
 assert which==ids[r.argmax()] and r.max()>.58


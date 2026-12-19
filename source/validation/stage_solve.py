"""Fit a common proscenium, floor lift and screens to three stage cameras.
The opening width is the arbitrary gauge. Observations are 852x480 pixels.
Cameras have a single focal length and weak first-order radial coefficient.
"""
import numpy as np
from scipy.optimize import least_squares
from math import sin,cos,atan2,pi
from pathlib import Path
import json
def rotate(a,b,c):
 x=a+pi/2
 r=np.array([sin(x),-cos(x),0])
 n=np.array([cos(x)*cos(b),sin(x)*cos(b),sin(b)])
 u=np.cross(n,r)
 return np.array([r*cos(c)+u*sin(c),u*cos(c)-r*sin(c),n])
def projection(params,points):
 x,y,z,yaw,pitch,roll,f,k=params
 v=(np.array(points)-[x,y,z])@rotate(yaw,pitch,roll).T
 xy=v[...,:2]/v[...,2:]
 return xy*f*(1+k*(xy*xy).sum(axis=-1,keepdims=True))+[426,240]
def back(params,xy,z=5.318,axis=2):
 u=(np.array(xy)-[426,240])/params[6]
 r=u.copy()
 for i in range(6):r=u/(1+params[7]*np.dot(r,r))
 ray=rotate(*params[3:6]).T@np.r_[r,1]
 return np.array(params[:3])+ray*((z-params[axis])/ray[axis])
# point measurement types (image x,y,uncertainty px)
def measurement(seq):
 d={}
 for keys,values in seq.items():
  pts=list(values)
  for k in keys.split():
   xy=pts.pop(0)
   if xy:d[k]=list(xy) if len(xy)==3 else [*xy,2.]
  assert not pts
 return d
# In the fixed broadside view two instants of 5 November share the exact
# same angle, including taped joints and proscenium. These are one view.
cams=[
 ('n5','BV1Cq4h6aETf 27 + p5 180.8',
 [.0,14.61,8.386,0,-.209,0,575,0],[.28,1.38,.644,.12,.15,.023,120,.069],
 {'L0 L1 R1 R0':[(194,137),(192,110),(659,110),(657,137)],
  'CLT CRT CLB CRB':[(276,162),(593,162),(278,262),(590,264)],
  'AL AR':[(194,294,6),(654,296,6)],
  'SLT SRT SLB SRB':[(138,94,5),(707,98,5),(146,275,4),(698,278,4)],
  'LIL RIL':[(246,92),(601,93)],
  'VLT VRT':[(168,66,7),(677,66,7)],
  'G01 G02 G10 G11 G12 G13 G20 G21 G22 G23':[(359,330),(510,332),(154,361,5),(340,365),(531,366),(714,367,5),(69,414),(309,424),(563,426),(803,420)]}),
 ('s29','BV1xg1LzDEuG 306',
 [.0,14.61,8.386,0,-.195,0,575,0],[.28,1.38,.644,.12,.15,.023,120,.069],
 {'L0 L1 R1 R0':[(197,148),(197,120),(661,117),(662,146)],
  'G00 G03 G10 G11 G12 G13 G20 G21 G22 G23':[(216,338,4),(664,339,5),(166,373,4),(345,374,3),(533,375,3),(718,375,5),(76,424,6),(316,433),(570,433),(812,425)],
  'CLT CRT':[(279,170),(598,170)],
  'SLT SRT SLB SRB':[(148,99,5),(712,97,5),(159,290,4),(705,292,4)],
  'LIL':[(249,102)],'AL AR':[(201,301,5),(655,300,5)]}),
 ('n22','BV1nayLzkEhA p15 1744',
 [5.75,8.47,10.19,.445,-.304,0,505,0],[2.85,3.45,1.1,.3,.25,.061,180,.128],
 {'L0 L1 R1 R0':[(384,84,1.5),(384,69),(613,74),(613,93)],
  'AL AR BL BR':[(391,160),(605,193),(374,158),(625,195)],
  'LIL RIL':[(403,59),(580,63)],
  'SLT SRT SLB SRB':[(369,87,6),(649,91,4),(363,146),(641,173)],
  'SOLT SORT SOLB SORB':[(304,75),(783,96),(305,134),(765,192)],
  'G00 G01 G02 G03 G10 G11 G12 G13 G20 G21 G22':[(366,180,4),(420,188),(478,198),(545,209),(334,190,5),(388,200),(450,211),(512,225),(299,204),(356,215,4),(417,230)],
  'edgeL edgeR':[(263,171,5),(747,229,6)],'cutR cutL':[(717,206,5),(264,154,6)]}),
 ('n5r','BV1Cq4h6aETf p9 1552.4',
 [5.75,8.47,10.19,.445,-.304,0,505,0],[2.85,3.45,1.1,.3,.25,.061,180,.128],
 {'L0 L1 R1 R0':[(385,81),(385,65),(624,73),(624,90)],
  'AL AR BL BR':[(391,162),(611,193),(375,160),(633,195)],
  'LIL RIL':[(407,56),(587,61)],'SLB SRB SOLB SORB':[(367,147,4),(649,177,4),(300,132,5),(777,196,6)],
  'CLB CRB CRT':[(444,145),(609,162),(608,93,4)],
  'G00 G01 G02 G03 G10 G11 G12 G13 G20 G21 G22':[(370,181),(423,190),(484,200,3),(548,212),(332,193,5),(391,202),(452,214),(519,227,4),(296,205),(355,219,4),(416,231)],
  'edgeL edgeR':[(263,170,5),(764,235,6)],'cutR':[(727,207,6)]}),
 ('x28','BV1b91MzMExf p10 1694',
 [5.75,8.47,10.19,.354,-.304,0,786,0],[2.45,3.45,1.1,.3,.25,.062,245,.123],
 {'L0 L1 R1 R0':[(258,98),(258,78),(603,100),(602,125)],
  'AL AR BL BR':[(260,217),(589,272),(241,215),(618,276)],
  'LIL RIL':[(286,67,4),(555,83,6)],
  'SLB SRB SOLB SORB':[(223,198,5),(643,249,3),(135,168,4),(820,274,3)],
  'CLB CRB':[(346,194),(595,227,5)],
  'G00 G01 G02 G03 G10 G11 G12 G13 G20 G21 G22':[(233,249),(311,263),(395,280),(498,297,3),(178,266,4),(264,282),(356,303),(453,330,3),(119,284,2),(205,308,6),(304,328)],
  'edgeL edgeR':[(65,231),(792,340,6)],'cutR cutL':[(754,295,5),(81,212,5)]}),
 ('n5c','BV1Cq4h6aETf p9 1539.2',
 [5.75,8.47,10.19,.354,-.304,0,546,0],[2.45,3.45,1.1,.3,.25,.062,180,.122],
 {'L0 L1 R1 R0':[(342,117),(341,103),(574,107),(574,126)],
  'AL AR BL BR':[(351,197),(569,221),(335,195),(588,225)],
  'LIL RIL':[(364,94),(540,99)],'CLB CRB':[(401,181),(560,194,5)],
  'G00 G01 G02 G03 G10 G11 G12 G13 G20 G21':[(326,218),(376,226),(437,235,4),(502,244,5),(286,229,4),(343,239,4),(404,250,4),(469,261,6),(254,243,3),(304,254,5)],
  'edgeL edgeR':[(216,207,4),(705,267,6)],'cutR':[(678,236,5)]})]
Z=5.318
nominal=dict(hstrip=(2.716,.096),strip=(.42,.076),outer=(4.39,.104),uTop=(3.682,.1),letx=(2.85,.097),letz=(3.388,.096),
 midx=(.171,.128),midy=(25.535,.494),mw=(6.074,.197),mh=(1.946,.179),mb=(.286,.117),
 inside=(4.697,.176),outside=(8.289,.423),sy=(23.984,.421),st=(3.421,.26),sb=(.137,.228),
 xGrid=(.0,.051),yGrid=(20.892,.506),unitx=(2.283,.153),unity=(1.318,.222),
 radius=(8.23,.683),lip=(21.181,1.156),cut=(7.614,.83),cy=(22.365,.918))
def build(d):
 p={}
 def add(k,x,y,z):p[k]=(x,y,Z+z)
 for s,w in [(-1,'L'),(1,'R')]:
  add(w+'0',s*3.836,23.953,d['hstrip'])
  add(w+'1',s*3.836,23.953,d['hstrip']+d['strip'])
  add('A'+w,s*3.834,23.956,.014)
  add('B'+w,s*d['outer'],23.956,.014)
  add(w+'IL',s*d['letx'],23.861,d['letz'])
  add('V'+w+'T',s*d['outer']*.975,23.963,d['uTop'])
  for v,h in [('T',d['mb']+d['mh']),('B',d['mb'])]:
   add('C'+w+v,d['midx']+s*d['mw']*.5,d['midy'],h)
  for v,h in [('T',d['st']),('B',d['sb'])]:
   add('S'+w+v,s*d['inside'],d['sy'],h)
   add('SO'+w+v,s*d['outside'],d['sy'],h)
  add('edge'+w,d['radius']*s,d['lip'],0)
  add('cut'+w,d['cut']*s,d['cy'],0)
 for j in range(3):
  for i in range(4):add('G%d%d'%(j,i),d['xGrid']+(i-1.5)*d['unitx'],d['yGrid']+d['unity']*(1-j),0)
 return p
# Relay pictures on the wing screens occupy a letterboxed band. Treat
# their size separately from the live pixel region during the opening.
for name,src,p,sd,o in cams:
 if name in ('n5','s29'):
  p[2]=7.112;p[4]=-.073
 else:
  p[:3]=[8.06,8.79,9.453]
  sd[:3]=[.456,.739,.504]
  o['edgeR']=[o.pop("edgeL edgeR")[1]]
  if 'cutR cutL' in o:o['cutR']=[o.pop('cutR cutL')[0]]
  for key in list(o):
   if key.startswith('S'):
    o['Relay'+key.replace(' ',' Relay')]=o.pop(key)
nominal.update(unitx=(1.98,.27),unity=(1.467,.277),lip=(22.03,.629),cy=(23.867,.292),srb=(.569,.268),srt=(2.856,.298))
baseBuild=build
def build(d):
 p=baseBuild(d)
 for p0 in ('SL','SR','SOL','SOR'):
  for suffix,q in [('T','srt'),('B','srb')]:
   x,y,z=p[p0+suffix]
   p['Relay'+p0+suffix]=(x,y,Z+d[q])
 return p
def fit(ids=None):
 chosen=[c for c in cams if ids==None or c[0] in ids]
 N=len(chosen)
 labels=[measurement(obs) for _,_,_,_,obs in chosen]
 obs=np.array([v for t in labels for v in t.values()])
 initialPars=np.array([*np.array([p for _,_,p,_,_ in chosen]).ravel(),*[v for v,sd in nominal.values()]])
 sd=np.array([*np.array([p for _,_,_,p,_ in chosen]).ravel(),*[sd for v,sd in nominal.values()]])
 def unravel(p):
  return p[:8*N].reshape(-1,8),dict(zip(nominal,p[8*N:]))
 indices=list(build(nominal0()))
 table=[[indices.index(k) for k in t] for t in labels]
 def residual(p):
  parms,q=unravel(p)
  pp=np.array(list(build(q).values()))
  z=np.vstack([projection(k,pp[ix]) for k,ix in zip(parms,table)])
  return z-obs[:,:2]
 def error(p):return np.r_[(residual(p)/obs[:,2:3]).ravel(),(p-initialPars)/sd]
 fit=least_squares(error,initialPars,max_nfev=180,loss='soft_l1',ftol=1.e-8,f_scale=1.6,x_scale=sd)
 pa,d=unravel(fit.x)
 data={};pred=build(d)
 for x,c,L in zip(pa,chosen,labels):
  keys=list(L)
  A=projection(x,[pred[k] for k in keys]);o=np.array(list(L.values()));er=(A-o[:,:2])
  print(c[0],x.round(4),round(np.mean(np.linalg.norm(er,axis=1)),3), 'worst',[(k,round(e[0],1).item(),round(e[1],1).item()) for e,k in zip(er,keys) if np.linalg.norm(e)>5.6])
  data[c[0]]={'params':x.tolist(),'labels':L,'source':c[1]}
 return data,d
def nominal0():return {k:v for k,(v,_) in nominal.items()}

# Silhouette on the centre of the horizontal padding, and right end post.
rail={
 'n22':[(185,202),(282,221),(391,245),(536,265),(612,271),(683,271),(764,262),(785,258)],
 'n5r':[(201,207),(278,226),(358,241),(463,261),(570,274),(663,277),(713,276),(794,260)],
 'x28':[(24,300),(114,318),(234,351),(350,379),(484,393),(627,400),(722,396),(810,389)],
 'n5c':[(216,236),(260,258),(418,297),(541,306),(682,306),(751,290)]}
railend={'n22':(784,256),'n5r':(792,259),'n5c':(749,289)}
# Centroids of the oval seat tags, identified from the November 22 sweep.
seat={'n22':[(2,21,644,371),(2,23,742,390),(3,19,490,377),(3,21,599,401),(4,21,506,471)],
 'n5r':[(2,23,742,404),(3,21,581,419),(3,23,711,447)]}
# Horizontal width is constrained by the calibrated external walls.  Rear
# seats look the same width to both lenses. Keep the nominal ticket spacing.
stageNom={
 'scale':(.935,.063),'shift':(.45,.75),'raise':(.0,.361),
 'grip':(6.81,.089),'rail':(15.18,.144),'bend':(.09,.21),'width':(7.795,.082),'sweep':(1.493,.5),
 'seatH':(1.111,.033),'rise':(.301,.024),'run':(.89,.071)}

def solve(db0,d0):
 # Fit using previously solved stage proportions as a rigid reference.
 names=list(rail);n=len(names)
 p0=np.r_[np.ravel([db0[k]['params'] for k in names]),[v for v,d in stageNom.values()]]
 sd=np.r_[np.tile([.314,.357,.211,.039,.026,.017,48,.053],n),[d for v,d in stageNom.values()]]
 pred=build(d0)
 stage=[]
 for k in names:
  src=db0[k]['labels']
  stage.append((np.array([pred[m] for m in src]),np.array(list(src.values()))))
 def parse(p):return p[:8*n].reshape(-1,8),dict(zip(stageNom,p[8*n:]))
 def error(p,write=False):
  cameras,d=parse(p)
  centre=np.array([0,14,5.935]);delta=np.array([0,d['shift'],d['raise']])
  def inv(m):
   return centre+(np.array(m)-centre-delta)/d['scale']
  def map(p):
   return centre+(np.array(p)-centre)*d['scale']+delta
  x=np.linspace(-1.8,d['width'],110)
  y=d['rail']+d['bend']*(x/5)**2+d['sweep']*np.maximum(0,(x-4.38)/(d['width']-4.38))**2.51
  bal=inv(np.c_[x,y,np.full_like(x,d['grip'])])
  er=[(p-p0)/sd];debug=[]
  for k,c,(xyz,obs) in zip(names,cameras,stage):
   stRes=projection(c,xyz)-obs[:,:2]
   er.append((stRes/obs[:,2:3]).ravel())
   uv=projection(c,bal);rx,ry=np.transpose(rail[k])
   rRes=np.interp(rx,uv[:,0],uv[:,1])-ry
   er.append(rRes/3.5)
   if k in railend:er.append((uv[-1]-railend[k])/4.0)
   seatRes=np.zeros((0,2))
   if k in seat:
    anchors=[(1.649+nr//2*.537,13.695-(j-1)*d['run'],5.935+d['seatH']+(j-1)*d['rise']) for j,nr,u,v in seat[k]]
    seatRes=projection(c,inv(anchors))-np.array(seat[k])[:,2:]
    er.append((seatRes/(5.5 if k=='n22' else 8.7)).ravel())
   eye=map(c[:3]);er.append((eye-[8.156,8.833,9.571])/[.286,1.291,.334])
   if write:
    print(k,'camera',eye.round(3),'R',np.mean(np.linalg.norm(stRes,axis=1)).round(2),'rail',rRes.round(1),'end',uv[-1].round(1),'tags',seatRes.round(1))
    debug.append({'name':k,'view':c.tolist()})
  return debug if write else np.concatenate(er)
 fit=least_squares(error,p0,x_scale=sd,loss='soft_l1',f_scale=2.)
 cameras,d=parse(fit.x)
 dbg=error(fit.x,True)
 print({k:round(float(v),4) for k,v in d.items()})
 print('Front to stage',14+d['shift']+d['scale']*(24-14))
 return {'solve':dbg,'adjust':d,'stage':d0}

def reconstruct():
 db,baseline=fit()
 alignment=solve(db,baseline)
 a=alignment['adjust']
 views={c['name']:c['view'] for c in alignment['solve']}
 u=np.array([0.,14.,5.935])
 def shift(v):return (np.asarray(v)-u)*a['scale']+u+[0,a['shift'],a['raise']]
 for k,v in db.items():
  pose=views.get(k,v['params'])
  pose[:3]=shift(pose[:3]).tolist()
  v['params']=pose
 return dict(pose=db,landmarks={k:shift(v).tolist() for k,v in build(baseline).items()},alignment=a)
if __name__=='__main__':
 Path(__file__).with_name('stage_landmarks.json').write_text(json.dumps(reconstruct(),indent=1))

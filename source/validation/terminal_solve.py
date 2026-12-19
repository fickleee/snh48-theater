"""Constrained multi-view reconstruction of the two ticket kiosks.

Manual marks on two public 2026 walks, size 852 by 480. No photographs
or card information in this file. A loose size prior for a card outline,
a 5:4 screen and rear monitor bound the estimated scale.
"""
import math,json
import numpy as np
from pathlib import Path
from scipy.optimize import least_squares
# x right as you stand at the machine, y toward back, z above white tray
#   name   estimate     sigma
dims=[
 ('width',.488,.056),('gap',.034,.026),('shell',.019,.006),
 ('slope',.319,.109),('bow',.012,.009),('height',.569,.063),
 ('start',.10,.024),('screenW',.395,.041),('screenH',.319,.038),('trim',.022,.006),
 ('sill',.197,.03),('reach',.186,.038),('top',.165,.029),
 ('portX',-.064,.018),('portZ',.08,.018),('portW',.126,.019),('portH',.022,.005),
 ('eyeX',-.108,.024),('eyeY',.082,.018),('eyeW',.049,.012),('eyeH',.064,.013),
 ('padX',.098,.022),('padY',.08,.021),('padW',.111,.019),('padH',.11,.016),
 ('tvU',-.056,.132),('tvZ',.616,.121),('tvW',.959,.117),('wall',.512,.161),
 ('alarmU',-.638,.158),('alarmZ',.801,.092),('bellZ',1.389,.167),
 ('mx',4.19,.38),('my',1.52,.4),('mz',1.195,.1),('mx_angle',0,.1),
 ('bx',2.127,.38),('by',4.507,.48),('bz',2.334,.168),('bw',.883,.11),
 ('turn',0,.147),('deskX',1.59,.34),('deskY',4.003,.46),('deskZ',1.464,.083),('wordX',-.178,.571)]
base=np.asarray([v for _,v,_ in dims])
spread=np.asarray([s for _,_,s in dims])
def form(vals):
 d=dict(zip([q[0] for q in dims],vals))
 X=d['width']*.5;b=d['trim'];H=d['height'];Y=d['reach'];c=d['shell']
 sw=d['screenW']/2;s=d['sill'];h=d['screenH'];a=d['slope']
 def deck(x,y):return (x,y,0.)
 def face(x,z):return (x,(z-d['start'])*math.tan(a),z)
 def screen(x,y):return face(x,s+y*math.cos(a))
 def screen4(x,z0,z1,left=0):return [screen(left+u,v) for u,v in [(-x,z1),(x,z1),(x,z0),(-x,z0)]]
 ret={'topL':face(-X,H-d['bow']),'topR':face(X,H-d['bow']),'peak':face(0,H),
      'lipL':deck(-X+c,0),'lipR':deck(X-c,0),
      'rearL':deck(-X+c,Y),'rearR':deck(X-c,Y),
      'bayL':face(-X+c,d['top']),'bayR':face(X-c,d['top'])}
 for n,pts in [('s',screen4(sw,0,h)),('i',screen4(sw-b,b,h-b)),('a',screen4(sw,0,h,-X*2-d['gap']))]:
  for j,p in enumerate(pts):ret[n+str(j)]=p
 for key,pref in [('e','eye'),('p','pad')]:
  u,v,w,l=(d[pref+q] for q in 'XYWH')
  for j,(dx,dy) in enumerate([(-1,1),(1,1),(1,-1),(-1,-1)]):ret[key+str(j)]=(u+dx*w/2,v+dy*l/2,.0012)
  ret[key]=(u,v,.0012)
 for name,p,q in [('lt',-1,1),('rt',1,1),('rb',1,-1),('lb',-1,-1)]:
  ret[name]=(d['portX']+p*d['portW']/2,Y-.002,d['portZ']+q*d['portH']/2)
  ret['tv'+name]=(d['tvU']+p*d['tvW']/2,d['wall'],d['tvZ']+(q+1)*d['tvW']*.28125)
 ret['port']=(d['portX'],Y,d['portZ'])
 ret['alarm']=(d['alarmU'],d['wall']+.024,d['alarmZ'])
 ret['bell']=(d['alarmU'],d['wall']+.007,d['bellZ'])
 for k,v in list(ret.items()):
  if not k.startswith('tv') and k not in ('bell','alarm'):ret['L'+k]=(v[0]-X*2-d['gap'],*v[1:])
 def coord(x,y,z):
  A=d['mx_angle'];u=d['my']-y;v=x-d['mx']
  return(u*math.cos(A)+v*math.sin(A),v*math.cos(A)-u*math.sin(A),z-d['mz'])
 for k,p,q in [('bl',-1,0),('br',1,0),('tr',1,1),('tl',-1,1)]:
  ret['b'+k]=coord(d['bx']+p*math.cos(d['turn'])*d['bw']/2,d['by']+p*math.sin(d['turn'])*d['bw']/2,.456 if not q else d['bz'])
 ret['counter']=coord(d['deskX'],d['deskY']+.384,d['deskZ'])
 ret['joint']=coord(d['deskX']-.48,d['deskY'],d['deskZ']-.096)
 ret['jointLow']=coord(d['deskX']-.48,d['deskY'],.553)
 ret['logo']=coord(d['wordX'],d['deskY'],d['deskZ']-.497)
 return ret
def orient(params):
 u,v,dist,yaw,pitch,roll,f,k=params
 n=np.array([-math.sin(yaw)*math.cos(pitch),math.cos(yaw)*math.cos(pitch),math.sin(pitch)])
 r=np.array([math.cos(yaw),math.sin(yaw),0])
 b=np.cross(n,r)
 R=np.array([r*math.cos(roll)+b*math.sin(roll),b*math.cos(roll)-r*math.sin(roll),n])
 ray=np.array([u-426.,v-240.])/f
 adj=ray.copy()
 for i in range(4):adj=ray/(1+k*(adj@adj))
 return -R.T@np.r_[adj,1]*dist,R
def project(params,X):
 eye,R=orient(params);f,k=params[-2:]
 q=(np.asarray(X)-eye)@R.T
 r=q[...,:2]/q[...,2:]
 return r*f*(1+k*(r*r).sum(axis=-1,keepdims=True))+[426,240]
def marks(names,uv,rad=2.36):
 assert len(names.split())==len(uv)
 return {k:(*pt,rad) for k,pt in zip(names.split(),uv) if pt}
# BV1mU1Lz9ES8 shot on Nov 28. BV1C6J96VEDF recorded Oct 3.
views=[
 ('door339',[595,431,2.75,.668,-.067,.015,639,-.016],
 {**marks('tvlt tvrt tvrb tvlb alarm bell',[(548,121),(751,99),(755,261),(558,251),(531,211),(530,72)],1.77),
  **marks('topL peak topR s0 s1 s2 s3 a1 a2',[(566,256),(622,253),(677,262),(574,275),(663,282),(647,369),(558,355),(552,272),(534,351)]),
  **marks('lipL lipR bayL bayR e p port',[(545,424),(646,444),(551,373),(651,389),(584,424),(627,435),(598,405)])}),
 ('door390',[564,392,2.97,.683,-.056,.012,639,-.016],
 {**marks('tvlt tvrt tvrb tvlb alarm bell',[(529,89),(730,73),(725,232),(535,218),(509,179),(513,39)],1.86),
  **marks('topL peak topR s0 s1 s2 s3 a1 a2',[(544,221),(605,219),(650,229),(550,240),(636,248),(618,332),(532,316),(531,236),(508,311)]),
  **marks('lipL lipR bayL bayR e p port',[(516,385),(609,403),(525,332),(620,351),(554,384),(594,393),(567,365)])}),
 ('door269',[666,406,2.73,.621,-.018,-.034,639,-.016],
 {**marks('tvlt tvrt tvrb tvlb',[(585,64),(815,28),(830,204),(608,207)],1.7),
  **marks('topL peak topR s0 s1 s2 s3 a1 a2',[(620,214),(683,209),(745,216),(634,238),(732,238),(722,333),(623,324),(609,237),None]),
  **marks('lipL lipR bayL bayR e p port',[(615,400),(723,416),(616,342),(725,352),(657,395),(705,404),(670,375)])}),
 ('door236',[834,360,3.51,.675,-.053,-.01,691,-.011],
 {**marks('tvlt alarm bell',[(745,85),(714,177),(713,37)]),
  **marks('LtopL Lpeak LtopR Ls0 Ls1 Ls2 Ls3',[(700,206),(756,204),(805,209),(714,224),(797,224),(791,297),(704,293)]),
  **marks('LbayL LbayR Lport',[(701,309),(792,313),(739,335)])}),
 ('read469',[427,481,.369,.294,-.891,.069,586,-.032],
 {**marks('lipL rearL bayL',[(108,332),(278,188),(60,20)],5),
  **marks('lt lb rt rb',[(333,145),(334,160),(489,197),(489,211)],3),
  **marks('e0 e1 e2 e3 p0 p1 p3',[(293,253),(353,275),(303,327),(243,298),(560,337),(706,397),(491,445)],3.45)}),
 ('read475',[534,412,.398,.42,-.9,.133,594,-.043],
 {**marks('lipL rearL',[(206,183),(384,75)],6),
  **marks('lt rt rb lb',[(438,30),(586,99),(583,124),(438,52)],3),
  **marks('e0 e3 p0 p1 p2 p3',[(393,135),(333,171),(628,256),(768,332),(691,436),(548,342)],4.1)}),
 ('read468',[408,572,.456,.338,-.741,.176,597,-.034],
 {**marks('s2 s3 i2 i3',[(741,333),(165,54),(713,261),(193,32)],4),
  **marks('lipL rearL bayL',[(151,370),(316,258),(141,138)],5),
  **marks('e0 e1 e2 e3 p0',[(307,319),(350,350),(305,384),(259,357),(505,427)],3)}),
 ('read469b',[412,509,.411,.331,-.789,.154,591,-.031],
 {**marks('s2 i2',[(844,195),(816,116)],4),
  **marks('lipL rearL bayL bayR',[(145,303),None,(122,43),None],6),
  **marks('e0 e1 e2 e3 p0 p1 p3',[(312,247),(360,275),(313,315),(263,288),(533,346),(652,411),(457,437)],3)})]
# Longer baseline. The same junctions appear behind both machines. The
# door jamb moves disproportionately because it is close to the camera.
for i,obs in enumerate([
 [(187,189),(258,184),(279,364),(202,377),(168,302),None,None,None],
 [(153,144),(246,141),(254,329),(169,342),(146,259),None,None,None],
 [(183,164),(271,149),None,None,None,None,None,None],
 [(279,167),(355,164),None,None,(283,297),(241,324),(251,426),(163,402)]]):
 views[i][2].update(marks('btl btr bbr bbl counter joint jointLow logo',obs,5.3))
def fit():
 n=len(base)
 priors=np.asarray([p for key,p,obs in views])
 cvsig=np.array([91,137,.081,.4,.246,.174,116,.08])
 def fun(p,inspect=False):
  ret=form(p[:n])
  residual=list((p[:n]-base)/spread)
  values=dict(zip([q[0] for q in dims],p[:n]))
  res=[]
  for j,(name,q,obs) in enumerate(views):
   V,W=orient(p[n+8*j:n+8*j+8]);cam=p[n+8*j:n+8*j+8]
   expected=np.array(list(obs.values()))
   diff=project(cam,[ret[k] for k in obs])-expected[:,:2]
   residual.extend((diff/expected[:,2:]).ravel())
   delta=(cam-priors[j])/cvsig
   if j<4:
    delta[2]*=.105
    wall=values['mx_angle'];cu=V[0]*math.cos(wall)-V[1]*math.sin(wall)
    residual.append(max(0,(values['my']-cu+.08))/.114)
    residual.append((V[2]+values['mz']-1.962)/.152)
    residual.append((values['mx']+values['wall']-4.787)/.175)
   if j<4:
    # Sightlines through the right-hand entrance. A pair of nearly
    # coincident rails at the centre of the picture, and one jamb.
    for u,x,tol in [[(440,2.472,8),(807,3.296,21)],[(418,2.472,8),(733,3.296,21)],[(526,2.472,18)],[(590,1.648,26)]][j]:
     alt=values['my']+.053
     offset=x-values['mx']
     u0=offset*math.sin(wall)+alt*math.cos(wall)
     v0=offset*math.cos(wall)-alt*math.sin(wall)
     residual.append((project(cam,(u0,v0,V[2]-.18))[0]-u)/tol)
   if j not in (0,4):delta[6]=(cam[6]-p[n+8*(0 if j<4 else 4)+6])/(55 if j==3 else 12)
   if j in (1,2,3):
    delta[7]=(cam[7]-p[n+7])/.027
    residual.append((V[2]-orient(p[n:n+8])[0][2])/.073)
   elif j>=5:delta[7]=(cam[7]-p[n+8*4+7])/.031
   residual.extend(delta)
   if inspect:
    dist=np.linalg.norm(diff,axis=1)
    print(name,'eye',V.round(4),'params',cam.round(4),'err',round(float(dist.mean()),2),'off',{k:pair.round(1).tolist() for k,pair,d in zip(obs,diff,dist) if d>4})
   res.append(dict(name=name,camera=cam.tolist(),measured_uv={k:list(v[:2]) for k,v in obs.items()},mean_px=float(np.linalg.norm(diff,axis=1).mean())))
  residual.extend([(values['screenW']-2*values['trim']-1.32*(values['screenH']-2*values['trim']))/.013,
    (values['padW']-values['padH']*1.01)/.016,(values['eyeW']-values['eyeH']*.82)/.012,
    (values['height']-values['sill']-math.cos(values['slope'])*values['screenH']-.082)/.027])
  residual.extend([(values['wall']-.563)/.081,(values['bz']-2.222)/.087,
    max(0,values['by']-5.668)/.047,(values['deskX']-2.34)/.214,
    (values['mx_angle']-.227)/.133,(values['turn']-.125)/.19,
    (values['tvU']+.258)/.06])
  if inspect:return dict(estimate=values,cameras=res)
  return residual
 start=np.r_[base,priors.ravel()]
 fit=least_squares(fun,start,loss='soft_l1',f_scale=2.,x_scale='jac',max_nfev=120)
 print(fit.cost,fit.nfev)
 print({q[0]:round(float(x),4) for x,q in zip(fit.x,dims)})
 return fun(fit.x,True)
if __name__=='__main__':
 import sys
 data=fit()
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')

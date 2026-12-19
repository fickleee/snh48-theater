"""Scene-level continuity tests in the evaluated geometry, with all public sets loaded.
These are camera-clearance checks, not a survey or building-code assessment.
"""
import argparse,sys,json,os,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from route import itinerary,flights,landings,level
from datum import LOBBY as F, UPPER as G,house
from cafeplan import FLOOR as CAFE
S=itinerary()
def points(z,xy):return [(x,y,z) for x,y in xy]
routes={
 'door':[(0,-1.559,.106),(0,-1.315,.106),(0,-1.042,.202),(0,-.706,.30),(0,-.357,.398),(0,-.058,.421)]+points(F,[(0,.333),(0,1.711)]),
 'stairs':points(F,[(0,1.711),(-2.628,2.116),(-3.699,2.194),(-3.976,2.618)])+S,
 'gallery':[S[-1]]+points(G,[(-3.057,3.39),(-2.748,3.386),(-1.31,3.386),(-.146,3.651),(.0,4.002),(0,5.447)]),
 'threshold':points(G,[(0,5.447),(0,6.429),(0,7.259),(0,8.762),(.081,9.732)]),
 'house':points(G,[(.081,9.732),(.077,14.041),(.068,16.753),(.019,17.621),(.132,18.24)]),
 'portraits':points(G,[(0,5.447),(1.891,5.039),(3.281,4.788),(3.281,3.271),(3.522,2.242),(2.947,1.286),(1.211,.983),(0,1.299),(-2.024,1.571),(-2.188,3.38)]),
 'store':points(G,[(0,5.447),(1.468,5.373),(2.476,5.974),(2.479,6.984),(2.522,7.807)]),
 'tickets':points(F,[(0,1.711),(1.714,2.184),(2.947,.976),(2.852,1.388),(2.966,2.201),(3.367,3.466)]),
 'merch':points(F,[(3.367,3.466),(3.47,4.503),(3.638,4.738),(4.357,4.797),(5.546,4.986),(6.794,4.815),(7.061,3.62),(6.996,2.333)]),

 'albums':points(F,[(4.357,4.797),(4.051,5.712),(4.02,6.91),(3.951,8.032)])+points(CAFE,[(3.951,8.242),(3.96,10.8)]),
 'cafe':points(CAFE,[(3.96,10.8),(2.49,10.78),(1.02,10.86),(.57,11.25),(-1.96,11.37)]),
 'portico':points(CAFE,[(3.96,10.8),(5.504,10.865),(6.698,10.937),(7.451,10.933),(8.58,11.65),(8.64,14.46),(7.8,15.28),(6.7,15.36),(6.238,15.371)])+points(F,[(5.7,15.37),(4.72,15.41),(3.18,15.40)]),
 'side':[(10.576,10.834,.105),(9.99,10.834,CAFE-.222),(9.712,10.834,CAFE-.111),(9.442,10.834,CAFE),(7.451,10.933,CAFE)],
}
def aisle(s):
 from stageplan import F,G,SIDE_RISE,stair_edges
 # Extend the centre walk down the two side flights. Each point lies
 # inside a tread. The landing in the left-hand wing breaks the run.
 X=s*8.246
 way=[(s*x,y,G) for x,y in [(0.,14.683),(3.64,14.719),(6.813,14.991),(7.646,15.256),(8.246,15.362)]]
 edge=stair_edges(s)
 way.append((X,edge[0]-.116,G))
 for j,y in enumerate(edge):
  mid=(y+edge[j+1])/2 if j<8 else y+.116
  way.append((X,mid,G-SIDE_RISE*(j+1)))
 if s<0:way.extend([(X,19.886,F),(-8.18,20.746,F),(-8.087,21.126,F),(-7.718,21.159,F)])
 else:way.extend([(X,19.84,F),(8.235,22.201,F),(8.23,23.315,F)])
 return [house(p) for p in way]
for s in [-1,1]:routes['sideL' if s<0 else 'sideR']=aisle(s)
def stations(path,pitch=.074):
 for i,(a,b) in enumerate(zip(path,path[1:])):
  n=max(1,math.ceil(math.dist(a,b)/pitch))
  theta=math.atan2(b[1]-a[1],b[0]-a[0])
  for j in range(n+(i==len(path)-2)):
   yield [(1-j/n)*u+j/n*v for u,v in zip(a,b)],theta,(j in (0,n))
def audit(project,out):
 import bpy
 from mathutils import Vector
 bpy.ops.wm.open_mainfile(filepath=str(project.resolve()))
 ctx=bpy.context
 s=ctx.scene
 # Exclude the closed volumes used to evaluate theatrical haze in Cycles.
 for o in s.objects:
  if o.name.startswith(('Haze ·','Rain ·')):o.hide_viewport=True
 s.frame_set(1)
 ctx.view_layer.update()
 dg=ctx.evaluated_depsgraph_get()
 def fire(x,y,z,d=1,dist=5):
  ok,p,_,_,obj,_=s.ray_cast(dg,(x,y,z),(0,0,d),distance=dist)
  if ok:return p.z,obj.name
  return None,'no return'
 result={}
 for name,route in routes.items():
  checks=[];prev=None;errors=[];dist=0.
  for (x,y,z),alpha,fiducial in stations(route):
   if prev is not None:dist+=math.dist(prev,(x,y,z))
   prev=(x,y,z)
   for u in (0,-.24,.24):
    X=x-math.sin(alpha)*u;Y=y+math.cos(alpha)*u
    floor,obj=fire(X,Y,z+.24,-1,.485)
    def issue(what,value,body):
     errors.append((what,[round(a,3) for a in (X,Y,z)],round(value,4) if value is not None else None,body))
    if floor is None or abs(floor-z)>(.058 if fiducial and u==0 else .182):issue('floor',floor,obj)
    ceil,part=fire(X,Y,z+.246)
    clear=(ceil if ceil is not None else z+5)-(floor if floor is not None else z)
    if clear<1.92:issue('headroom',clear,part)
    checks.append((round(clear,3),round(X,3),round(Y,3),part,round(floor-z,4) if floor is not None else 0))
  limited=min(checks)
  print(name,'profiles',len(checks),'length',round(dist,2),'low',limited[:4],'errors',len(errors),flush=True)
  for e in errors[:5]:print('    ',e,flush=True)
  result[name]=dict(profiles=len(checks),metres=round(dist,2),min_headroom=limited[0],limit=limited[1:4],errors=errors)
 print('Total',sum(row['profiles'] for row in result.values()),flush=True)
 out.write_text(json.dumps(result,ensure_ascii=False,indent=1),encoding='utf8')
 assert not any(row['errors'] for row in result.values()),'Resolve continuity issues above'
if __name__=='__main__':
 if len(sys.argv)>3:routes={k:routes[k] for k in sys.argv[3:]}
 audit(*map(Path,sys.argv[1:3]))


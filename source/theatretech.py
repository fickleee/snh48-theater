"""House equipment, surface wear and small production details, modelled at camera distance."""
from core import *
from hall import jet,rubber,stainless,port,trim,grip,panel,pewter,exitgreen,ivory,lightgold,arch,lip,F,Z,apron,edge
coll('11  ·  二层剧场  /  Surround')
graphite=mat('Anodised black','353342',.32,.65,noise=89)
steel=mat('Painted rig clamps','484747',.335,.711,noise=98)
from booth import cabin
cabin(graphite)
for s in sides:
 for t in sides:
  x=s*6.452+.429*t
  slab(x,4.018,10.795,.42,.093,.067,grip)
  beam((x,4.068,10.81),(x+t*.194,4.123,10.996),.021,.023,steel)
  for dh in [9.26,10.443]:
   post(x+.389*t,4.038,dh,dh+.122,.022,steel)
  slab(x,4.022,9.123,.816,.036,.256,graphite)
  slab(x+.275*t,4.014,9.777,.049,.081,.112,steel)

 for y in (23.926,24.79):
  slab(s*8.319,y,4.943,.539,.831,.832,ink)
  slab(s*8.022,y,4.942,.063,.758,.779,graphite)
  for k in range(21):
   slab(s*7.993,y,4.622+k*.034,.038,.71,.013,rubber)
  for k in sides:
   slab(s*8.28,y+k*.426,4.986,.191,.028,.059,grip)
  for z in (4.529,5.341):slab(s*8.332,y,z,.565,.834,.022,steel)
finish('Rear doors · stage equipment returns',.003,2)




log('Technical equipment')


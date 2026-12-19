from core import *
log('Street / Jiaxing Road')
coll('01  ·  嘉兴路 267  /  Stonework')
stone=pbr('Streaked terrazzo','grey_plaster',3.65,(1.28,1.28,1.238),.68,.386)
cream=mat('Limestone trim','d6d0bc',.47,noise=14)
grout=mat('Expansion joints','666260',.77)
rock=pbr('Basalt','granite_tile',2.25,(1.1,1.04,1.02),.58,.64)
concrete=mat('Cement','777574',.69,noise=14)
zinc=mat('Oxidised zinc','665e53',.5,.55,noise=26)
rose=lit('Ruby channel letters','ff177b',.874)
roseTube=mat('Rose channel edge','a15c71',.368,.35,.103)
turq=lit('Cyan tubing','3febff',4)
frame=mat('Bronze window frame','44342a',.37,.71,noise=62)
reflect=mat('Smoked panes','192534',.17,.54)
opals=[mat('Window light '+str(i),c,.25,.16,f) for i,(c,f) in enumerate([('233347',.15),('0d1c29',.08),('424c52',.09),('ffdb98',1),('ffbd71',.52),('a5c6dd',.3)])]
opal=mat('Pink enamel','f7b0bd',.355,.14,.038)
fascia=mat('Champagne stone apron','7a7165',.466,.172,noise=46)
street_lamp=lit('Roadway opal light','fff0d6',5)
bronze=mat('Bronze bulb sockets','754221',.273,.69)
signbulb=lit('Individual amber bulbs','ffb223',7.464)
import elevation
elevation.construct()
import marquee
marquee.construct()
coll('03  ·  路面  /  After rain')
road=pbr('Rain on asphalt','asphalt_02',7.3,(.45,.435,.46),.48,.64,coat=.2)
slab(0,0,-.135,350,350,.21,road)
pavement=pbr('Paving','grey_plaster_02',3.1,(.63,.64,.69),.5,.44)
import kerbs
kerbs.lay()
light('Dusk skylight',(2,-14,23),'aacdff',608,16,(0,4,7))
light('Canopy return',(15,10,14),'ffac53',318,11,(9,10,8))
light('Foyer | diffuse',(0,2.38,3.6),'c9e8ff',248,5,(0,0,1.15)).visible_glossy=False
slab(0,5.671,.19,18.7,11.342,.36,rock)
slab(.046,14.158,.19,18.592,5.632,.36,rock)
finish('Lobby slab')
from district import *
log('Exterior structure done')

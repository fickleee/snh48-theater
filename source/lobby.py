"""Lower public rooms and inferred stair circulation."""
from core import *
from street import glass,frame,cream,stone,poster,signxy,blue,litwhite,rock,roseTube,opals
log('Foyer and stair')
coll('08  ·  入口大厅  /  Lobby')
stucco=mat('Soft pink plaster','edece8',.63,noise=74)
blush=mat('Rose trim','bfa79c',.39,noise=41)
acrylic=mat('White Corian','f6f1ee',.33,coat=.27)
steel=mat('Polished stainless','adadb3',.19,.87)
pale=mat('Porcelain','e6dcc7',.233,noise=78,coat=.41)
tile2=mat('Stone inlay','9b9792',.49,noise=42,coat=.1)
wood=pbr('Retail ash','wood_floor',3.6,(1.13,1.01,.86),.46,.22)
redstrip=lit('Digital crimson','ff301a',3.26)
Cove=lit('Cove light','ffedd6',3.04)
peach=mat('Pink seats','fb98ad',.46,coat=.29)
lemon=mat('Lemon','eaca65',.48,coat=.31)
mint=mat('Mint','5ccbbd',.42,coat=.25)
colours=[lit('Team '+n,c,1.025) for n,c in zip(['SII','NII','HII','X','Retail'],['46c5eb','ab67cf','efac39','7ec835','e2355b'])]

# Entry floor, foyer ceiling recess and return towards the open staircase
for i in range(23):
 for j in range(10):
  x=-8.797+.8*i;y=.541+j*.8
  slab(x,y,.385,.796,.796,.037,pale)
floorband=mat('Smoked granite • foyer inlay','473b36',.245,noise=69,coat=.36)
slab(-2.939,3.926,.404,.151,1.772,.004,floorband)
# Both the floor inlay and the line of machines turn in the 28 November view.
import archway
archway.inlay()
slab(1.854,4.046,.404,.195,.473,.004,floorband)
slab(-.602,5.087,.404,4.823,.099,.004,floorband)
for x in [-5.591,4.831]:
 slab(x,4.798,.404,1.128,.155,.004,floorband)
slab(2.212,5.395,4.273,14.022,10.51,.188,white)
slab(-4.81075,5.395,4.166,.0285,10.51,.132,white)
slab(.065,13.519,4.217,18.55,6.288,.158,white)
slab(-7.114,9.35,4.273,3.75,2.61,.188,white)
slab(-8.964,5.576,2.383,.221,11.138,4.27,stucco)
# The first flight turns left into the long ascent here.
from route import START,POST
slab(-5.145,(.15+START-.002)/2,2.261,.17,START-.152,3.831,stucco)
slab(-3.044,6.651,2.244,.212,2.965,3.866,stucco)
# The wall behind the desk turns in toward the service core. The open
# passage beside it goes to the coffee room; the albums sit IN the room.
slab(-.074,6.567,2.269,5.476,.166,3.89,stucco)
slab(-.096,7.387,2.265,5.466,1.49,3.781,stucco)
slab(-5.914,8.123,2.233,6.318,.105,3.757,stucco)
slab(-2.966,7.348,2.318,.298,.771,3.736,stucco)
slab(2.683,7.309,1.825,.139,1.626,2.857,acrylic)
slab(2.712,7.314,3.716,.194,1.687,.929,stucco)
slab(2.974,6.494,3.733,.679,.172,.903,stucco)
# A single horizontal reveal, deeper than the diagonal ceiling track.
slab(4.099,7.321,3.71,2.688,1.622,.943,stucco)
for x in [3.26,4.821]:
 post(x,7.355,3.224,3.251,.067,white,24)
 post(x,7.355,3.222,3.225,.055,litwhite,24)
 light('Shop passage',(x,7.355,3.178),'fff6ee',7,.177)
slab(4.172,8.086,3.152,2.87,.096,.173,acrylic)
slab(4.173,8.046,3.066,2.863,.021,.033,steel)
finish('08  ·  前厅灰缝与分隔  /  Foyer inlay and partition',.0017,3)
archway.install()
# The hatch in the side of the actual sales counter is modelled in retail.
slab(7.375,8.15,2.259,3.829,.139,3.79,stucco)
for x in (4.593,):
 post(x,.386,.401,4.17,.233,stucco,32)
 post(x,.386,.392,.595,.269,steel,32)
 post(x,.386,3.933,4.161,.292,acrylic,32)
# Entry as seen in the 2026-11-28 door footage. Straightened counter, two kiosks, upper LCD.
from prints import print_panel
stoneWhite=mat('Counter stone','e8e5e0',.25,coat=.28)
brushedGold=mat('Raised logo gold','c29548',.241,.69,coat=.3)
shadow=mat('LCD glass','141b1d',.101,.53)
sea=mat('Kiosk cyan','049ca5',.43,.04,.49)
lcdpink=mat('Touchscreen','f6838e',.4,.14,.53)
marine=mat('Kiosk text','244351',.36,.06,.14)
softInk=mat('Muted red','9b2938',.378)
redbelt=mat('Rope red','912839',.45,fabric=.29)
ash=mat('Milled oak','9e775b',.431,noise=41)
for i in range(6):
 x=-4.421+1.841*i
 for y in [1.277,3.014,4.867]:
  if (y>4.5 and -3.26<x<3.8) or (y>2.97 and -3.23<x<4.12):continue
  post(x,y,4.13,4.184,.089,steel,14)
  post(x,y,4.116,4.139,.068,pearl,14)
  light('Lobby downlight',(x,y,4.103),'fff7e3',12,.354)
for s in (-1,):
 slab(s*2.977,5.419,2.268,.268,.242,3.788,acrylic)
 slab(s*2.982,5.332,2.163,.289,.168,3.506,white)
for x in [-1.037,.57,1.913]:
 slab(x,6.45,2.235,.016,.104,3.749,steel)
import frontdesk
slab(-.543,6.404,2.472,4.153,.122,1.906,white)
slab(-.543,6.316,2.472,4.101,.073,1.857,stoneWhite)
for k in range(4):slab(-2.467+1.276*k,6.266,2.465,.002,.032,1.817,pale)
# Five shallow numbered holders, a counter-side umbrella rack and a modest notice at the wall.
# Laminated shelf carries all five return bins.
slab(-.822,5.112,1.344,1.248,.415,.028,alloyRack:=frontdesk.alloy)
for d in (-1.388,-.256):
 for y in [4.987,5.24]:
  post(d,y,.409,1.344,.0142,alloyRack,16)
  post(d,y,.4035,.428,.026,ink,18)
 tube((d,4.98,.545),(d,5.24,.545),.01,alloyRack,16)
slab(-.822,5.112,.552,1.248,.416,.015,alloyRack)
for k in range(5):
 x=-1.284+k*.231
 slab(x,5.112,1.576,.204,.316,.437,smoky:=mat('Tray '+str(k),'77898f',.29,.13))
 slab(x,4.943,1.64,.171,.029,.268,white)
 text(str(k+1),(x,4.914,1.661),.06,.099,ink,0,'arial.ttf',.005,.0003)
for j in range(2):
 X=-2.601;Y=4.882+.245*j
 for k in range(8):
  x=X+k*.134
  post(x,Y,.426,1.607,.011,ink,8)
  tor((x,Y,1.607),.065,.009,ink,16)
  if (k+3*j)%4==2:
   post(x,Y,.449,1.762,.033,ink if j else frame,8)
   pipe([(x+.05-.05*cos(n*pi/12),Y,1.756+.073*sin(n*pi/12)) for n in range(13)],.012,ink,6)
 for z in (.442,1.583):tube((X-.082,Y,z),(X+1.037,Y,z),.014,ink)
for s in [-1,1]:
 slab(-.545+s*1.911,6.284,2.675,.176,.019,.236,acrylic)
 slab(-.545+s*1.911,6.262,2.727,.121,.014,.007,peach)
 for j in range(5):slab(-.545+s*1.911,6.261,2.693-.014*j,.097,.009,.004,ink)
for x in [-1.653,-.503]:
 post(x,4.559,1.289,1.623,.024,ink,12)
 slab(x,4.55,1.618,.477,.046,.276,shadow,(.119,0,0))
 slab(x,4.512,1.622,.238,.054,.027,ink)
 slab(x+.023,4.283,1.317,.217,.172,.037,white)
 slab(x+.089,4.271,1.514,.224,.03,.297,pale,(.226,0,0))
 for j in range(7):slab(x+.087,4.241-.004*j,1.483+.017*j,.147,.015,.004,ink)
 for i in range(3):
  tube((x-.152+.089*i,4.551,1.521),(x-.219+.116*i,4.758,1.372),.006,jet)
for i in range(19):slab(-1.085,4.283,1.293+i*.003,.32,.146,.003,white if i%4 else softInk,(0,0,rng.uniform(-.099,.099)))
# Slanted notice at the quiet end and the black rope rack beyond it.
slab(1.587,4.197,1.302,.192,.171,.02,acrylic)
slab(1.587,4.198,1.43,.192,.007,.269,acrylic,(.476,0,0))
for j in range(9):
 dz=(j-4)*.0193
 slab(1.587,4.193-dz*sin(.476),1.43+dz*cos(.476),.153 if j!=8 else .087,.0018,.0029,pale,(.476,0,0))
for j in range(6):
 x=.547+j*.213
 post(x,5.227,.417,.478,.104,ink,24)
 post(x,5.227,.478,1.478,.0158,ink,20)
 post(x,5.227,1.435,1.516,.041,ink,20)
for j in range(5):slab(.654+j*.213,5.225,1.476,.211,.007,.041,ink)
finish('08.5  ·  服务台后墙、立牌与寄存架  /  Counter accessories',.0013,3)

# Sign cabinet. The second camera sees the burgundy return at a steep angle.
# Construct in its own coordinates. Placement comes from terminal.json.
finish('Foyer returns')
import standee
# Store queue fittings against the edge of the staircase, leaving the head clear.
for y in (1.009,1.946,2.716):
 x=-4.623
 post(x,y,.404,.449,.139,steel,32);post(x,y,.448,1.285,.021,steel,18)
 post(x,y,1.197,1.312,.045,ink,24);post(x,y,1.309,1.316,.031,steel,24)
slab(-4.623,1.86,1.256,.009,1.69,.049,redbelt)
light('Ticket counter bounce',(-.753,4.318,3.083),'fff9ec',46,(4.657,.828),(-.639,5.453,1.881))
light('Lobby bounce',(-.153,2.281,3.021),'f4faff',57,(6.781,3.654),(-.21,2.904,.674))
ob=light('Portal',(3.898,3.112,3.192),'fff5e1',38,.692,(4.16,1.634,1.621))
ob.visible_glossy=False
ob=light('Shop threshold',(3.611,5.688,3.189),'fff4dd',38,(1.469,1.317),(3.693,4.532,.551))
ob.visible_glossy=False
finish('Corian reception · gold lettering · terminals · programme displays',.004)

# Counter notices and the tear-off voucher trays.
slab(-2.228,4.307,1.341,.292,.083,.051,peach)
slab(-2.235,4.357,1.414,.304,.046,.206,glass,(.124,0,0))
text('服 务 台',(-2.235,4.319,1.419),.246,.059,ink,0,'msyhbd.ttc',.003,.0002)
text('SERVICE',(-2.235,4.313,1.362),.162,.029,ink,0,'arial.ttf',.002,0,1.216)
# Wall-mounted sign remains on the outside of the turn.
slab(-3.003,4.525,2.739,.411,.294,.261,white)
slab(-3.003,4.363,2.739,.383,.036,.24,softInk)
text('2F',(-3.003,4.335,2.739),.224,.137,white,0,'arialbd.ttf',.004,.0002)
for i in range(4):
 slab(-2.914,5.296,1.487+.14*i,.079,.092,.113,pale)
# Frosted partition with aluminum edge, visible under the rear jamb
# and a subtle square hatch behind it (door camera, 11/28).
frost=mat('Laminated frosted acrylic','acc4c3',.33,.08,coat=.33)
alloy=frontdesk.alloy
fin=frontdesk.fin
for i in range(2):
 x=2.139+i*.021;y=6.07-i*.058;z=1.293
 a=-.092+i*.023
 slab(x,y,z,.824,.028,1.573,frost,(0,0,a))
 for k in sides:
  slab(x+k*.415,y+k*.416*a,z,.022,.041,1.613,alloy,(0,0,a))
  slab(x,y,z+k*.799,.853,.042,.018,alloy,(0,0,a))
  post(x+.388*k,y+.388*k*a,.404,.504,.021,steel)
for x in (1.658,2.426):slab(x,6.482,1.482,.006,.009,1.818,fin)
slab(2.042,6.482,2.391,.771,.009,.005,fin)
# Sign at the shop opening. Wheels, flush clips and angle wires remain visible.
x=4.737;y=6.348
post(x+.29,y,.421,2.442,.0106,steel,18)
post(x+.29,y,.406,.417,.134,steel,32)
slab(x+.141,y,2.448,.52,.012,.013,steel)
slab(x,y,2.008,.549,.015,.737,steel)
slab(x,y-.009,2.008,.538,.007,.725,acrylic)
for q in (-1,1):
 post(x+q*.169,y,2.34,2.454,.0023,steel,10)
 slab(x+q*.169,y-.014,2.364,.039,.011,.022,steel)
# Double spring clips hold a replaceable sheet, in front of the backing.
from prints import print_panel
if not (cache/'boxoffice/notice.png').exists():
 from ticketart import programme
 programme()
o=print_panel('公演须知  /  Removable notice',(x,y-.01298,2.008),.529,.713,'boxoffice/notice.png',glow=.018)
o['Type']='Re-typeset programme and seat diagram. Wording and layout estimated.'
for k in sides:
 tube((x+.169*k-.0095,y-.025,2.377),(x+.169*k+.0095,y-.025,2.377),.0056,steel,17)
 for h in sides:
  tube((x+.169*k+.009*h,y-.026,2.377),(x+.169*k+.006*h,y-.018,2.326),.00139,steel,9)
 tube((x+.169*k-.006,y-.018,2.326),(x+.169*k+.006,y-.018,2.326),.00139,steel,9)
# Slim info slip next to the screen.
slab(4.877,.786,2.431,.024,.246,.421,frost)
for j in range(4):
 slab(4.86,.786,2.573-.102*j,.004,.236,.031,sea)
slab(3.98,3.504,4.15,1.876,.081,.065,white)
for k in range(5):
 slab(3.98,3.531-.014*k,4.116,1.86,.007,.006,ink)
post(-.947,1.776,4.109,4.185,.064,white,24)
post(-.947,1.776,4.107,4.124,.051,steel,24)
orb((-.947,1.776,4.096),(.038,.038,.036),shadow,16,8)
finish('Counter signs, queuing posts and ticket information',.002,2)
import retail
log('Lobby')

import staircase
import gallery
import cafe

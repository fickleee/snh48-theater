"""Cabinet and discs from photographs posted on 1 January. Stock and shelf coordinates are illustrative."""
from core import *
from lobby import ash,acrylic,cream,mat,white,steel,shadow,wood,peach,lemon,mint,ink,brushedGold,sea,blush,glass,pale,pearl,tile2,stoneWhite,Cove,softInk,colours,litwhite
from prints import print_panel
from datum import LOBBY as F
coll('08  ·  入口大厅  /  Lobby')

# The entrance runs past the left end of a long, shallow product cabinet.
slab(6.978,.569,2.216,4.535,.336,3.795,wood)
slab(7.062,.749,2.274,4.053,.091,3.682,acrylic)
slab(9.081,4.328,2.256,.219,7.941,3.74,wood)
slab(8.952,3.358,2.23,.118,4.997,3.44,stoneWhite)
clearcase=mat('Clear packaging','c4d3df',.134,.66,coat=.43)
softmat=mat('Album black','292d31',.48,noise=152)
goldfoil=mat('Record foil','c9ad83',.276,.64,coat=.55)
edgeInk=mat('Reflective sleeve','191d24',.233,.417,coat=.22)
sleeves=[white,pale,mint,peach,softmat,blush,lemon]
# Shop materials above are shared with the independent glass frames.
finish('Shop • side lining',.002,3)
# Record display. CDs, inner labels and insert cards are individual planes.
foil=[mat('Record sleeve '+str(j),c,.373,.22,coat=.254) for j,c in enumerate(['7f2d4d','234565','5f967e','c6ab9d','37314d','b2a1db','b28562','80555b','2e3952'])]
# Exhibition wall on the far side of the arch. The January photograph
# shows short and tall boxes interleaved, not one square grid.
from joinery import screw,smooth_box,axis_profile
tape=mat('Anniversary wall • brushed aluminium','8d8992',.26,.79,noise=138)
beige=mat('EP backing • linen','ead9bd',.529,noise=193)
mirror=mat('CD • silver','a7b2c7',.194,.898,coat=.346)
rim=mat('Record frames','141417',.293,.245,noise=132)
import displaycase
displaycase.construct()
import lightbox
lightbox.construct()
slab(5.036,1.601,2.231,.153,2.823,3.839,wood)
slab(5.132,1.589,2.23,.043,2.826,3.819,stoneWhite)
# Perforated freestanding pin-board, without the January holiday installation.
slab(5.157,1.983,2.211,.046,1.926,2.504,pale)
for i in range(32):
 for k in range(41):
  y=1.983+(i-15.5)*.0585;z=2.211+(k-20)*.0585
  tube((5.177,y,z),(5.18,y,z),.0062,shadow,8)
for j in range(12):
 Y=1.222+(j%6)*.291;z=1.582+(j//6)*.707
 for k in (-.063,.063):tube((5.172,Y+k,z+.216),(5.254,Y+k,z+.216),.004,steel,10)
 slab(5.24,Y,z,.026,.216,.337,foil[j%9])
 print_panel('Blister pack '+str(j),(5.254,Y,z),.185,.282,lightbox.stock,pi/2,.045,lightbox.bounds(*lightbox.collectors[j]))
 slab(5.261,Y,z,.006,.207,.34,glass)
# The floor is cream tile up to the step into the café (07 November).
# A charcoal inlay turns in front of the backlit rack and the glass case.
for x,y,w,d in [(7.823,3.385,.132,3.275),(7.342,5.023,1.095,.139),(5.562,5.93,.133,.82),(6.621,5.527,2.25,.141)]:
 slab(x,y,.404,w,d,.0028,shadow)
# A raised track at the booth head and a recessed air curtain.
slab(5.039,4.517,4.121,.275,2.942,.083,white)
for x in (4.947,5.123):
 slab(x,4.515,4.066,.046,3.04,.033,steel)
 slab(x,4.515,4.049,.022,3.04,.004,ink)
for j in range(3):slab(4.983+j*.032,4.498,4.078,.012,2.588,.018,ink)
slab(6.957,1.034,.826,2.495,.497,.799,acrylic)
slab(6.955,1.045,1.236,2.551,.542,.055,wood)
for t in range(6):
 x=5.964+t*.407
 for j in range(rng.randrange(4,9)):
  slab(x,1.089,1.286+j*.029,.357,.287,.032,rng.choice(sleeves),(0,0,rng.uniform(-.047,.047)))
for j,f in enumerate(['vote26_16.jpg','vote26_29.jpg','vote26_26.jpg']):
 x=5.983+.961*j
 slab(x,.836,2.385,.878,.105,1.12,brushedGold)
 slab(x,.901,2.385,.853,.034,1.098,white)
 print_panel('Event still',(x,.923,2.386),.799,1.039,f,pi,.103,[(.24,.018),(.744,.018),(.744,.981),(.24,.981)])
slab(6.956,.911,3.274,3.193,.231,.423,brushedGold)
slab(6.953,1.031,3.265,3.121,.031,.389,white)
text('SNH48   GROUP',(6.949,1.058,3.27),2.046,.206,ink,pi,'arial.ttf',.013,.001,1.22)
for x in (5.828,7.708):
 for y in (1.627,3.616,5.28):
  post(x,y,4.142,4.181,.093,steel,16)
  post(x,y,4.116,4.141,.074,pearl,16)
  light('Retail hall',(x,y,4.087),'fbf5ef',23.1,.277)

light('Retail bounce',(6.918,3.423,3.766),'fdf7f4',85.2,(2.116,2.888),(6.963,3.165,.421))
finish('Accessories • pin board & retail counter',.003,2)
import retailcase
retailcase.install()
log('Shop')


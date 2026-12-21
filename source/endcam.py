"""Camera and event clock for the two continuous Cycles moves in the coda.
Frame index zero is the first live November frame. Camera units are metres.
"""
from math import sin,cos,pi,radians,atan2,hypot,tan,atan
from datum import house
from stageplan import MID_Y,MAIN
REVEAL=(48,74)
RETURN_LIVE=(126,151)
LIVE_END=180
FLIGHT=228
END=LIVE_END+FLIGHT

def soft(a,b,t):
 u=min(1.,max(0.,(t-a)/(b-a)))
 return u*u*(3-2*u)

def travel(a,b,t,run=.23,brake=.29):
 # Constant middle velocity with smooth acceleration and landing.
 u=min(1.,max(0.,(t-a)/(b-a)))
 k=1./(1.-.5*(run+brake))
 def launch(x,y):return k*x*(x/y)**2*(1-(x/y)*.5)
 if u<run:return launch(u,run)
 if u>1-brake:return 1.-launch(1-u,brake)
 return k*(u-.5*run)

def lens(p,yaw,pitch,mm,bank=0.):
 x,y,z=p
 return house(p),house((x+9*sin(yaw)*cos(pitch),y+9*cos(yaw)*cos(pitch),z+9*sin(pitch))),mm,0.,bank,5.6

def pull(i):
 # Anchor the projected moon, not the construction around it. Move the
 # camera 3.5 m on its rail and ease off a small amount of optical zoom.
 t=travel(45,145,i,.221,.248)
 x=.107+.036*(1-t)
 y=18.945-3.533*t
 z=6.631+.285*t
 origin=(x,y,z)
 # Interpolate the diameter in log space so the perceived rate stays even.
 mark=MAIN[0]+.055
 rise=MAIN[1]-z
 dist=MID_Y-y
 mm=23.42*(2.211**(1-t))*dist/(MID_Y-15.082)
 az=atan2(mark-x,dist)-atan((25.-17.65*t)*36./(852*mm))
 # The sign clears the top of frame as the proscenium comes in.
 el=atan2(rise,hypot(mark-x,dist))-atan((56.-29.9*(1-(1-t)**3))*36./(852*mm))
 return lens(origin,az,el,mm)

def fly(f):
 # A flying boom travels over the chairs, eases down over the lip,
 # then arcs across the boards. Heading is unwrapped through half a turn.
 x=-2.45+2.67*travel(-24,141,f,.33,.37)+.68*soft(67,138,f)-1.025*soft(134,234,f)
 y=8.06+12.076*travel(-28,139,f,.35,.40)+3.36*travel(99,251,f,.46,.49)
 z=9.206+.134*soft(-6,10,f)-.523*soft(7,38,f)-1.457*travel(29,151,f,.42,.38)-.482*soft(135,223,f)
 yaw=11.2-13.6*soft(0,89,f)-177.9*travel(66,202,f,.415,.375)
 pitch=-13.65+.65*soft(-30,19,f)-3.86*soft(15,65,f)+9.31*soft(60,120,f)+8.23*soft(116,205,f)
 bank=-2.77*soft(59,108,f)+3.62*soft(112,169,f)-.85*soft(168,212,f)
 mm=21.425-3.47*soft(21,129,f)+1.66*soft(149,230,f)
 return lens((x,y,z),radians(yaw),radians(pitch),mm,radians(bank))

def pose(i):return pull(i) if i<LIVE_END else fly(i-LIVE_END)

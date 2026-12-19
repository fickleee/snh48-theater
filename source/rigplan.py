"""House rig. Lines of sight use the November frontal cast at 852 × 480.

The centre bank has a double gap left of centre. At the NII red moon cue
seven end lamps and four in the centre bank form a 4–2–5 pattern.
The two vertical ladders have four rotating bars each. Y is upstage.
"""
from math import sin,cos
CROWN=(-3.155,-2.581,-1.882,-1.293,-.085,.568,1.105,1.673,2.201,2.883,3.515)
CROWN_U=(210,248,295,335,418,463,500,539,575,621,663)
BARS=(8.521,7.754,6.949,6.182)
BAR_V=(92,143,196,246)
# The two wide views have slightly different lens distortion on the edges.
# Use the November 14 positions on the curved ends, fitted to the 11/05 camera.
TRIM=((-6.209,-5.727,-4.916,-4.276,-3.652),(3.976,4.489,5.206,5.749,6.471))
END_LAMPS=TRIM[0][2:]+TRIM[1][:4]
END_U=(92,135,177,693,728,777,814)
RED_CROWN=(0,4,5,10)
OPTICS=(-1.89,-.736,.946,2.175)
TWINS=(-2.35,-.292,.606,2.586)
# Pendant row triangulated from the front and house-right high camera.
ORB_X=(-6.294,-5.389,-4.268,-2.534,-.465,.81,2.879,4.623,5.846,6.933)
# (X pivot, Y pivot, Z pivot, forward tilt, yaw).
# Tilt is measured from the front of the casting towards the stage.
def crown(x):
 a=.557+.132*cos(1.251*x)
 return x,23.409+.157*cos(a),9.053+.157*sin(a),a,-.047*x
def lower(x):
 return x,24.411,7.596,.98,-.082*x
def boom(s,i):
 return (s*4.213,23.611,BARS[i])
# Optical centre of the motorised front glass in housing coordinates.
def projected(c,d=.157):
 x,y,z,a,b=c
 return (x+d*cos(a)*sin(b),y-d*cos(a)*cos(b),z-d*sin(a))
def cue_points():
 for x in CROWN_U:yield (x,51.62,10.3,9.8)
 for s in (-1,1):
  for v in BAR_V:yield (426+s*275,v,9.8,15.7)

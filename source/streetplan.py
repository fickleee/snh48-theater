"""Public junction relative to the foyer centre, in metres. Context only.

The registry map and the July shop sign give different positions along
the view ray. Preserve the registry facing walls, allow the fascia to project.
"""
# X of the returns along Haerbin, Y of the elevations parallel to Jiaxing.
EAST=19.386
SOUTH=19.64
N_Y=-.924
S_Y=-12.426
N_CUT=3.986
S_CUT=3.152
# Height of the fascia lower edge in July. Piecewise lift preserves
# the semi-circular trim above the shutter and the roof pitch.
def rise(z):
 return z+min(max(z-.12,0),2.321)*.493+min(max(z-2.441,0),1.13)*.199
# The chamfer endpoints, including the metal lip in blocks.py.
def face(u,d):
 from math import sqrt
 return (EAST+N_CUT*.5+(u+d)/sqrt(2),N_Y+N_CUT*.5+(d-u)/sqrt(2))
def sign_edges():
 from math import sqrt
 return [(*face(s*(N_CUT/sqrt(2)+.155),-.258), rise(2.934-1.028*.5)) for s in (-1,1)]
W_X=9.401
W_Y=-12.237
W_CUT=2.457
W_EDGE=-2.446
# Edges visible in the aerial. The inside runs are buried beneath the façades.
PAVING=[
 ([(17.918,94.8),(17.918,.923),(20.535,-1.694),(70,-1.694)],
  [(70,2.154),(21.862,2.154),(21.862,94.8)]),
 ([(70,-10.717),(20.171,-10.717),(17.951,-12.937),(17.951,-65.77)],
  [(21.971,-65.77),(21.971,-15.594),(70,-15.594)]),
 ([(10.879,-65.77),(10.879,-12.609),(8.911,-10.641),(-56.72,-10.641)],
  [(-56.72,-16.11),(6.915,-16.11),(6.915,-65.77)])
]

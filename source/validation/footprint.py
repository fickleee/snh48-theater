"""Jiaxing Rd 267, district base-map cross-check. No survey or CAD files.

Reproducible pick points on the original 4238 x 2993 public exhibit (north
roughly up). Trace the *black* wall strokes. The red line bounds the adjoining
project. Its dimension strings and spot levels are NOT theatre dimensions.
At 1:500 the apparent line thickness alone corresponds to decimetres.
All Y distances here are positive into the building.

Run python source/validation/footprint.py. No source image is required.
"""
from math import cos, sin, hypot
SOURCE="https://ghzyj.sh.gov.cn/nw2268/20260107/b4ea8ffb07ad4afaacb9f96fa57764f2.html"
PLATE="https://ghzyj.sh.gov.cn/cmsres/32/32610f698306420bb52cf5ef8f05641b/8fdfb2637f55015957ba9552d06c26f3.png"
PUBLISHED="2026-01-07"
# Graphic scale, metres 0 to 50. Test against the 20 and 10 m subdivisions.
BAR=[(3382,0),(3392,1),(3432,5),(3481,10),(3581,20),(3880,50)]
SCALE=(BAR[-1][0]-BAR[0][0])/50
# Approximate SW corner, west shoulder, middle projection, east shoulder,
# then anticlockwise. Measured on the original, unrotated digital plate.
PIXELS={
    'envelope':[(2328,2028),(2373,2037),(2372,2041),(2470,2060),
                (2471,2056),(2519,2065),(2579,1758),(2387,1721)],
    'west':[(2362,1851),(2365,1837),(2385,1735),(2370,1732),
            (2350,1834),(2347,1849)],
    'east':[(2532,1996),(2515,1993),(2551,1807),(2569,1810)],
}
# Orthogonal coordinates of line centrelines read from the rotated raster,
# quantised to one pixel. Use the central doorway as the horizontal origin.
# The flanking panels of the existing July SfM model are at Y ~= -0.11 m.
ANGLE=.192
C,S=cos(ANGLE),sin(ANGLE)
def read(u,v):
    x,y=u-2327,v-2031
    return x*C+y*S, x*S-y*C
TRACED={
    'envelope':[(0,3),(46,3),(46,-1),(146,-1),
                (146,3),(195,3),(195,316),(0,316)],
    'west':[(0,183),(0,198),(0,302),(-15,302),(-15,198),(-15,183)],
    'east':[(195,73),(177,73),(177,263),(195,263)]}
def metres(u,v):
    return ((u-97.5)/SCALE, (v-3)/SCALE-.11)
PLAN={k:[metres(*p) for p in row] for k,row in TRACED.items()}
# Outer west and last pilaster plane, no eaves / rainwater goods / signage.
MODEL=[(-9.374,-.11),(-4.825,-.11),(-4.825,-.37),(4.825,-.37),
       (4.825,-.11),(9.553,-.11),(9.553,31.1255),(-9.374,31.1255)]
def dist(a,b):
    return hypot(a[0]-b[0],a[1]-b[1])
def dims(p):
    a,b,m,n,o,r,s,t=p
    return (dist(a,r),dist(a,t),t[1]-m[1],dist(m,n),a[1]-m[1])
def audit():
    errors=[dist(read(*a),b) for k in PIXELS for a,b in zip(PIXELS[k],TRACED[k])]
    assert max(errors)<1.0,max(errors)
    assert max(abs((x-BAR[0][0])/SCALE-m) for x,m in BAR)<.095
    print(f'{SCALE:.2f} pixels/m, maximum trace rounding {max(errors):.2f} px')
    a,b=dims(PLAN['envelope']),dims(MODEL)
    for label,x,y in zip(['width','depth at side','depth at centre','centre width','projection'],a,b):
        print(f'{label:18} plan ~{x:5.2f} m, model ~{y:5.2f} m, delta {y-x:+.2f} m')
    assert all(abs(x-y)<.8 for x,y in zip(a,b))
    p=PLAN['west']
    print('west symbol ~%.2f x %.2f m, Y %.2f..%.2f m' % (dist(p[0],p[-1]),dist(p[0],p[2]),p[0][1],p[2][1]))
    print('No Z heights, floor connections or load paths follow from this plan.')
if __name__=='__main__':audit()

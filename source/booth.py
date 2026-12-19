"""Rear viewing slot above the centre aisle.

Only the proportions, broad colours, transom and cool glow are supported by
the oblique empty-house photograph. The shadow boxes and everything behind
the glass are a shallow study. There is no survey of the control room.
"""
from joinery import *
def cabin(graphite):
 from hall import jet,rubber,stainless,trim,grip
 from glazing import coating
 backlit=lit('Booth | screens','30547a',.976)
 electric=lit('Booth | blue','85d5ff',5.262)
 readout=lit('Booth | signal','95fbd7',2.498)
 frosted=mat('Booth • painted reveal','bdc7cc',.47,.152,noise=88)
 black=mat('Booth • absorptive lining','191d28',.86,noise=114)
 foil=mat('Booth • silver track','9a9284',.318,.705,noise=152)
 blackframe=mat('Booth • pressed frame','2c2824',.31,.501,noise=66)
 window=coating('Booth • studio glass',(.876,.941,.953),.074)
 panel=mat('Booth • ABS enclosure','26272c',.456,.04,noise=154)
 # Stepped perimeter and front gasket. The casing sits flush against
 # the veneer. The inner absorber is modelled past the sides of the cut.
 z0=10.455
 for s in sides:
  for d,w,h,z,m in [(3.681,5.363,.066,.461,blackframe),(3.792,5.34,.058,.445,foil),
                    (3.805,5.273,.018,.413,trim),(3.616,5.18,.029,.393,frosted),
                    (3.731,5.163,.013,.379,jet),(3.746,5.169,.008,.374,foil)]:
   slab(0,d,z0+z*s,w,.043 if d>=3.73 else .223,h,m)
  for x,d,w,h,m in [(2.609,3.667,.067,.886,blackframe),(2.633,3.791,.058,.933,foil),
                    (2.576,3.804,.026,.837,trim),(2.563,3.593,.06,.802,frosted),
                    (2.548,3.731,.028,.764,rubber)]:
   slab(s*x,d,z0,w,.046 if d>=3.73 else .246,h,m)
  slab(0,3.565,z0+.384*s,5.09,.386,.014,blackframe)
  for k in range(-7,8):
   screw((k*.348,3.815,z0+.441*s),(0,1,0),.0035,foil,jet,phase=.73*k)
  for k in range(7):
   screw((2.635*s,3.815,z0+(k-3)*.132),(0,1,0),.0035,foil,jet,phase=k)
  # Pair of thin skins. Reflections are sampled from the auditorium.
  slab(1.267*s,3.738,z0,2.531,.009,.755,window)
 slab(0,3.722,z0,.006,.016,.759,rubber)
 slab(0,3.766,10.009,5.437,.308,.057,foil)
 slab(0,3.812,9.978,5.42,.186,.014,jet)
 rim=finish('后场 · 观察窗  /  Glazed frame and seals',.0011,3)
 rim['Basis']='Window ratio and height from the theatre overview. See source/validation/rearwall.py.'
 # Beyond the glazed slot, the silhouette, not the desk layout, is visible.
 slab(0,1.586,10.4,5.96,.113,2.648,black)
 for s in sides:
  slab(2.946*s,2.611,10.381,.11,2.087,2.59,black)
  slab(0,2.582,10.4+1.274*s,5.91,2.141,.113,black)
 for j in range(57):
  slab((j-28)*.101,1.647,10.41,.069,.014,2.46,graphite)
 slab(0,3.201,9.946,5.782,.817,.049,foil)
 slab(0,3.217,9.974,5.781,.856,.009,rubber)
 slab(0,3.411,10.081,5.089,.051,.046,grip)
 for x in (-2.482,-1.412,-.358,.7,1.724,2.479):
  post(x,3.41,9.971,10.091,.016,graphite,18)
 for q in range(6):
  slab(0,2.64,10.957+.037*q,5.861,.443,.021,jet)
 for x in [-1.452,1.583]:
  slab(x,2.379,10.899,1.071,.109,.045,foil)
  slab(x,2.379,10.875,1.021,.094,.017,electric)
  for s in sides:post(x+.412*s,2.369,10.91,11.625,.006,foil,10)
  o=light('Booth practical',(x,2.46,10.81),'93d8ff',31,(1.072,.169),(x,2.751,9.78))
  o.visible_glossy=False
 # Small ceiling returns and two wall brackets for the desk lamps.
 for x in (-2.843,2.843):
  slab(x,2.43,10.45,.075,.22,.815,jet)
  slab(x*.985,2.426,10.48,.016,.029,.391,electric)
  o=light('Booth practical',(x*.965,2.436,10.356),'5ca4e9',11,(.14,.46),(0,2.948,10.1))
  o.visible_glossy=False
 shell=finish('后场 · 控台窗后  /  Shadow box',.0034,3)
 shell['Estimate']='Fittings behind glass are conjectural. The window is not a reconstructed room.'
 # Operator monitors face away from the aperture, except the two small
 # confidence displays buried in the recess. Avoid front-facing animated UI.
 for j,x in enumerate((-2.073,-1.473,-.872,.509,1.127,1.785,2.369)):
  y=3.319-.084*(j%3)
  cz=10.142+.056*(j in (1,4,5))
  slab(x,y,9.996,.284,.203,.019,graphite)
  slab(x,y+.058,10.112,.047,.044,.245,grip)
  slab(x,y,cz,.542,.044,.326,panel)
  slab(x,y-.024,cz,.528,.004,.299,backlit)
  slab(x,y+.025,cz-.013,.421,.027,.215,graphite)
  slab(x,y+.044,cz,.118,.013,.12,grip)
  for t in sides:
   for k in range(10):
    slab(x+t*(.09+k*.0111),y+.039,cz+.021,.005,.0024,.066,jet)
   for u in sides:
    screw((x+.045*t,y+.052,cz+.046*u),(0,1,0),.003,foil,jet,phase=j)
  slab(x-.182,y+.039,cz-.065,.041,.002,.014,foil)
  slab(x+.192,y+.039,cz-.068,.004,.002,.0027,readout)
  for line in range(2):
   dx=.046+line*.047
   slab(x+dx,y+.042,cz-.098,.026,.027,.014,rubber)
   pts=[(x+dx,y+.047,cz-.101),(x+dx,y+.06,cz-.125),(x+dx,y+.088,cz-.147),
        (x+.027+dx,y+.107,10.008),(x+.023+dx,y+.073,9.983),(x+.023+dx,y-.255,9.979)]
   round_path(pts,.0038,rubber,8)
 for j,x in enumerate((-.282,.023)):
  y=2.547
  post(x,y,9.901,10.238,.016,grip,18)
  slab(x,y,10.245,.302,.061,.203,jet)
  slab(x,y+.031,10.247,.284,.004,.175,backlit)
  for i in range(3):
   for s in sides:
    slab(x+(i-1)*.092,y+.034,10.247+s*.041,.087,.001,.073,electric if (i+j)%3==0 else graphite)
  slab(x-.115,y+.036,10.16,.016,.002,.003,readout)
 equip=finish('后场 · 设备背面  /  Desk silhouettes and leads',.0012,3)
 equip['Estimate']='Monitor positions, equipment count, wiring and labels inferred.'


"""Public side of 267 in metres. +Y is away from the principal entrance.

See validation/portico.py and validation/cafe_fit.py for independent scales.
The coffee shop extends in -X from the street. Do not confound the display
beside the vestibule with the white illuminated retail cabinet.
"""
from datum import LOBBY
MOUTH=(8.36,12.55,16.78)
EAST=9.454
GLASS=6.126
THRESHOLD=8.131
FLOOR=LOBBY+.066
LEFT=8.22
BACK=-8.667
STAGE=10.657
CORNICE=3.562
BAY=12.265
RETURN=5.217
CENTRES=((.014,9.642),(-3.638,9.642))
FIRST=(BACK,13.587,14.501)
SECOND=(-7.608,16.49,17.396)
HATCH=-.054
def stage_pt(x,y,z):
 return (BACK+16.62-y,STAGE+x-6.11,z+.066)
def bay_pt(x,y,z):
 return (RETURN+x-4.015,BAY+y-8.034,z+.066)
def stage_shot(p,q,lens):return stage_pt(*p),stage_pt(*q),lens
def bay_shot(p,q,lens):return bay_pt(*p),bay_pt(*q),lens

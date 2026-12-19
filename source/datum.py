"""Physical fit of the two sets of coordinates in metres. No non-uniform scaling.

The public wing and landing are in street coordinates. The auditorium uses
local coordinates to keep the cue keyframes, seating and stage lights together.
"""
LOBBY=.4035
DY=3.56
DZ=-1.02
UPPER=5.935+DZ
PIT=4.48+DZ
from stageplan import Z
UPSTAGE=Z+DZ
# The dressing room is an unlocated study set. Keep it out of the cafe. 
STUDY_SHIFT=-16.
BACKSTAGE=STUDY_SHIFT-.32
DOOR=3.52+DY
STAIR_X=-2.67
# BV1y54E6fEU9 00:24 to 00:27. See validation/gallery_return.py.
RETURN_JAMB=(5.128,6.114,2.162)
LEAF_DEGREES={-1:-49.6,1:55.7}
# Team wall at the measured image offset from the eastern jamb. Scale is inferred.
PHOTO_X=4.27
# Projection from 30 Oct, validation/wallfit.py
TEAM_Y=6.225
TEAM_PITCH=1.648
TEAM_Z=1.566
# Clear brick-to-brick width at the central flat aisle, estimated in metres.
MIDDLE=1.804
def house(p):
 return p[0],p[1]+DY,p[2]+DZ
def fit(scene):
 for ob in scene.objects:
  if ob.parent is None and any(c.name[:2].isdigit() and 11<=int(c.name[:2])<=18 for c in ob.users_collection):
   ob.delta_location.y+=DY
   ob.delta_location.z+=DZ
 scene['Hall Y']=DY
 scene['Hall Z']=DZ
 scene['Lobby, gallery, pit and stage / m']=[LOBBY,UPPER,PIT,UPSTAGE]
 scene['Scale source']='Calibrated proportions, inferred metric scale and intermediate levels.'


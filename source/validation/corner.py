"""Registered sightings of the three posts on Jiaxing Rd (July 2026).
The line poles are tapered. Measurements address the centre at that level.
Coordinates are across frames of the same clip and use the same scale as
the building. Resolution 852×480. The stars below the wires are separate.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from registration import projection
units={
 'right tag': ([5.54,-1.69,2.92],{1333:(726,257),6867:(846,451),169800:(448,271),15000:(689,477),171067:(475,299),166467:(506,269)}),
 'right bundle':([5.54,-1.69,5.969],{91667:(621,238),169800:(460,101),1333:(706,96),6867:(775,264),15000:(640,310),46933:(606,366),171067:(487,137),166467:(514,99)}),
 'right crown':([5.54,-1.69,13.06],{15000:(574,71),46933:(587,166),91667:(616,56)}),
 'silver post':([8.74,-1.49,7.53],{15000:(748,254),46933:(649,348),171067:(687,27),51067:(635,161)}),
 'left tie':([-9.79,-1.58,4.20],{91667:(109,124),83133:(327,238)}),
 'left brace':([-9.79,-1.58,9.76],{11133:(140,141),6867:(48,120),171067:(67,96),166467:(104,99),169800:(16,66)})}
def run():
 errors=[]
 for n,(chosen,marks) in units.items():
  def errs(v):return np.array([projection(k,v)-target for k,target in marks.items()])
  fit=least_squares(lambda x:errs(x).flatten(),chosen,loss='soft_l1',f_scale=2)
  err=np.linalg.norm(errs(chosen),axis=-1)
  errors.extend(err)
  print(n,'estimate',fit.x.round(3),'model',chosen,'median px',round(float(np.median(err)),2))
 print(len(errors),'sightings. median, 90th, max (px)',np.percentile(errors,[50,90,100]).round(3))
def tablet(x=8.794,y=-.209,z=1.949):
 # The left edge is hidden by the silver post in all three frontal views.
 # Only test the right edge. The width comes from an earlier part of the turn.
 observed={166467:((764,322),(766,355)),169800:((681,334),(682,366)),171067:((722,368),(723,402))}
 top=(x+.427/2,y,z+.468/2)
 bottom=(x+.427/2,y,z-.468/2)
 errors=[np.linalg.norm(projection(t,[top,bottom])-v,axis=1) for t,v in observed.items()]
 print('Tablet right edge. Median and max (px)',np.percentile(errors,[50,100]).round(2))
 assert np.max(errors)<3.9
if __name__=='__main__':
 run();tablet()

"""Three public stair flights in metres. +k on the visitor's right.

BV1QGMC6aE7c at 229.12 s (19 July ticket) looks back across the first
landing at the glass rail. BV1RSLp6wEnm at 35.9–38.0 s turns left here,
climbs to the annual MVP wall and reverses on one flat landing. No
intermediate flight. The initial and final counts and levels are inferred.
"""
from datum import LOBBY,UPPER,STAIR_X
WEST=-8.85;FRONT=2.456;END=4.312;START=4.465;REAR=6.455;LAND=-7.48;POST=-4.82
FIRST=2.97;EAST=-3.15;YM=5.052
total=29
rise=(UPPER-LOBBY)/total
def level(n):return LOBBY+n*rise
JAMB=(2.544,4.211)
class Flight:
 def __init__(self,name,x,y,dx,dy,w,length,start,stop):
  self.name=name;self.x=x;self.y=y
  self.dx=dx;self.dy=dy
  self.width=w;self.length=length
  self.start=start;self.stop=stop
  self.count=stop-start;self.run=length/(self.count-1)
 def xyz(self,t,k,z):
  return (self.x+self.dx*t+self.dy*k,self.y+self.dy*t-self.dx*k,z)
 def pt(self,t,k=0):
  return self.xyz(t,k,level(self.start+max(0,min(self.count,1+t/self.run))))
a=Flight('A',(POST+EAST)/2,FIRST,0,1,EAST-POST,START-FIRST,0,6)
b=Flight('B',POST,(START+REAR)/2,-1,0,REAR-START,POST-LAND,6,19)
c=Flight('C',LAND,(FRONT+END)/2,1,0,END-FRONT,-5.08-LAND,19,29)
flights=[a,b,c]
# The only landing that changes heading by 180 degrees spans both flights.
landings=[(POST,EAST,START,REAR,6),(WEST,LAND,FRONT,REAR,19),(LAND+c.length,STAIR_X,FRONT,END,29)]

def itinerary():
 # Cross the common landing away from the newel. Stay on the same floor
 # until the first tread of the returning flight.
 points=[]
 def turn(x,y,n):points.append((x,y,level(n)))
 for f,(l,r,b,t,n) in zip(flights,landings):
  points.append(f.xyz(-.158,0,level(f.start)))
  for j in range(f.count):
   run=.096 if j==f.count-1 else .5*f.run
   points.append(f.xyz(j*f.run+run,0,level(f.start+j+1)))
  if f.name=='B':turn(r-.524,f.y-.251,n)
  turn((l+r)/2,(b+t)/2,n)
  if f.name=='B':turn(r-.524,flights[2].y+.251,n)
 return points

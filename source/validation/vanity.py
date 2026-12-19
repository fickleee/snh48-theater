"""Check reverse angle, mirror spacing and physical openings in the chair.
The reference measures mirror joints in 852x480, not a survey in metres.
"""
import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from makeup import pierced_back,station,pitch
from core import np,verts,mi,ml,faces,white
from shots import places
from datum import STUDY_SHIFT
holes=pierced_back(white)
# The continuous border tube forms the second connected component.
edges=Counter((a,b) for f in faces for a,b in zip(f,f[1:]+f[:1]))
assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
assert len(verts)-len(edges)//2+len(faces)==2-2*holes
print(holes,'openings,',len(verts),'vertices, no unmatched edges.')
def pixel(p):
 c,t,lens=places['vanity']
 d=np.array(p)-c
 front=np.array(t)-c;front/=np.linalg.norm(front)
 right=np.cross(front,[0.,0.,1.]);right/=np.linalg.norm(right)
 up=np.cross(right,front)
 return (426,240)+np.array([d@right,-d@up])*(852*lens/36)/(d@front)
ref=np.array([(580,235),(591,231),(605,227),(622,222),(643,215),(670,207),(703,198),(749,182),(813,164)])
p=np.array([pixel((2.069,station(11-i)+.5*pitch+15.7,2.477+.076+STUDY_SHIFT)) for i in range(len(ref))])
errors=np.linalg.norm(p-ref,axis=1)
print('Black mirror headers, nominal top corners along the visible run',p.round(1).tolist())
print('Projection error on fitted points / pixels',errors.round(2).tolist())
assert np.max(errors)<6


"""Bowed or flat sheets of perforated metal, shared between matching cabinets.
There is a real opening through each hexagonal cell. Model the front fillet
and the material thickness explicitly for glancing views in 4K.
"""
from core import *
def grille(name,metal,width,height,pitch=.00741,bow=0):
 spacing=pitch*sqrt(3)/2
 nx=ceil(width/pitch);ny=ceil(height/spacing)
 x,y=np.meshgrid(np.arange(nx),np.arange(ny))
 X,Y=((x+.5*(y%2)-(nx-.5)*.5)*pitch).ravel(),((y-(ny-1)*.5)*spacing).ravel()
 n=len(X);t=tau*np.arange(12)/12
 r=np.array([np.where(np.arange(12)%2==0,.5,1/sqrt(3)),*[np.full(12,k) for k in (.379,.339,.339)]])*pitch
 rings=np.stack((r*np.cos(t),r*np.sin(t),np.broadcast_to(np.array([0,0,-.000313,-.0017])[:,None],r.shape)),axis=-1)
 vertices=rings[None,:,:,:]+np.stack((X,Y,np.zeros_like(X)),axis=-1)[:,None,None,:]
 if bow:vertices[:,:,:,2]+=bow*(1-(vertices[:,:,:,1]*2/height)**2)
 vertices=vertices.reshape(-1,3).astype('f')
 step=np.arange(12)
 nxt=(step+1)%12
 # CCW outer ring; inward wall and eased edge are distinct so that smooth
 # normals never leak from the aperture onto the planar strip.
 face=np.stack([step,nxt,12+nxt,12+step],axis=-1)
 ix=(face[None,None,:,:]+(np.arange(3)*12)[None,:,None,None]+(np.arange(n)*48)[:,None,None,None]).reshape(-1,4).astype('i')
 d=D.meshes.new(name)
 d.vertices.add(len(vertices));d.vertices.foreach_set('co',vertices.ravel())
 d.loops.add(ix.size);d.loops.foreach_set('vertex_index',ix.ravel())
 d.polygons.add(len(ix));d.polygons.foreach_set('loop_start',np.arange(len(ix),dtype='i')*4)
 d.materials.append(metal)
 smooth=np.zeros((n,3,12),dtype=np.bool_);smooth[:,2,:]=True
 d.polygons.foreach_set('use_smooth',smooth.ravel())
 d.update(calc_edges=True)
 d['Through holes']=n;d['Pitch · m']=pitch
 return d


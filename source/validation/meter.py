"""Check the LED homographies and how they meet the light probes above the stage.
Uses synthetic flat fields, no Blender, credentials or concert footage.
"""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import livelights as ll
import rectify

def check():
 q=rectify.normalized()
 corners=np.array([(0.,0.),(1.,0.),(1.,1.),(0.,1.)])
 for p in q.values():
  np.testing.assert_allclose(ll.warp(ll.world_to_video(p),corners),p,atol=1e-7)
 # The central panel fixes the extrapolated camera axes. A broadcast
 # with a smaller, offset gate must also place every outside light.
 t=ll.nominal(q['C'])
 np.testing.assert_allclose(t,np.eye(3),atol=1e-7)
 m=ll.Meter(q)
 off=np.array([.046,.079])
 s=np.array([.853,.874])
 gate={k:(np.array(p)*s+off).tolist() for k,p in q.items()}
 n=ll.Meter(gate)
 for attr in ['frames','control','deck']:
  loc=getattr(m,attr)
  assert loc.shape[-1]==2 and np.isfinite(loc).all()
  np.testing.assert_allclose(getattr(n,attr),loc*s+off,atol=1e-7)
 assert m.control.shape[0]==38 and m.deck.shape[0]==len(ll.observations())
 np.testing.assert_allclose(m.control[-7:,:,0].mean(axis=1)*852,ll.END_U,atol=.01)
 # The wings must keep their independent horizontal pickup in colour mode.
 planes=np.zeros((3,20,48,3),'f4')
 planes[0,:,:,0]=.9;planes[1,:,:,1]=.85;planes[2,:,:,2]=.8
 v,p=ll.pigment(planes)
 assert v.shape==(38,3) and np.all(v[-7:-4,0]>.3) and np.all(v[-4:,2]>.3)
 for aperture in (m,n):
  im=np.zeros((480,852,3),'f4')
  d,p=aperture.estimate(im)
  assert np.max(d)==0 and np.max(p)==0
  for ch in range(3):
   im.fill(0)
   im[:,:,ch]=.39
   d,p=aperture.estimate(im)
   assert np.isfinite(p).all() and p.shape==(17,3)
   assert p[:,ch].max()>.1 and d[:,ch].mean()>.16
   assert p[:,[k for k in range(3) if k!=ch]].max()<1e-5
 print('PASS • perspective, framing, 38 control samples, 17 lights and RGB isolation.')
if __name__=='__main__':check()


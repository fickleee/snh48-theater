"""Check the projector UV calculation against independent screen-space homographies."""
from pathlib import Path
import sys
import numpy as np
import cv2
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from perspective import patch
cases=[[(697.7,350),(791,430),(806,56),(702.8,119)],
       [(656,119),(694,94),(694,3),(656,31)],
       [(105,424),(402,434),(415,207),(132,178)],
       [(0,0),(1,0),(1,1),(0,1)]]
for coords in cases:
 v,f,u=patch(.535,.73,coords)
 pos=np.asarray(v)[np.array(f).ravel()][:,[0,2]]/[.535,.73]+.5
 m=cv2.getPerspectiveTransform(np.float32([[0,0],[1,0],[1,1],[0,1]]),np.float32(coords))
 dest=cv2.perspectiveTransform(pos.reshape(-1,1,2),m).reshape(-1,2)
 err=np.abs(dest-u).max()
 center=pos.reshape(-1,4,2).mean(1)
 ref=cv2.perspectiveTransform(center.reshape(-1,1,2),m).reshape(-1,2)
 diff=max(np.linalg.norm(np.asarray(u).reshape(-1,4,2)[:,k::2].mean(1)-ref,axis=1).max() for k in [0,1])
 print('faces',len(f),'corner err',round(err,4),'diagonal interp err',round(diff,3))
 assert err<.001 and diff<.1


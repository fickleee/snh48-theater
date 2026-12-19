"""Evaluate the two sides of the B / 267 ticket-to-seat cut from the active camera and actual type."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bpy,numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector as V
from matchcut import PLATE
from ticket_stock import U,V as stock_y,NX,NY,NINE,INKBOX
from datum import house
def check(path):
 bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()))
 s=bpy.context.scene;c=bpy.context
 def proj(x):
  v=world_to_camera_view(s,s.camera,V(x))
  return np.array([v.x,1-v.y])
 def report(corners):
  a,b=np.min(corners,axis=0),np.max(corners,axis=0)
  print('width, height and centre at 3840x2160',np.round((b-a)*[3840,2160],2),np.round((a+b)*[1920,1080],2))
  return np.r_[a,b]
 s.frame_set(1416)
 c.view_layer.update()
 # The current stock has a non-uniform grid near the cut edges. Read
 # the held sheet at the end of the macro move, not the kiosk feed object.
 t=s.objects['八排九座 · 票面回看']
 assert not t.hide_render and t['Ticket stock']=='B / 嘉兴路 267'
 t=t.evaluated_get(c.evaluated_depsgraph_get())
 X=np.array([v.co[:] for v in t.data.vertices[:NX*NY]]).reshape(NY,NX,3)
 def paper(x,y):
  i,j=np.searchsorted(U,y)-1,np.searchsorted(stock_y,x)-1
  u=(y-U[i])/(U[i+1]-U[i]);v=(x-stock_y[j])/(stock_y[j+1]-stock_y[j])
  a=(1-u)*X[:,i]+u*X[:,i+1]
  return proj(t.matrix_world@V((1-v)*a[j]+v*a[j+1]))
 # Measure the actual ink on the packed 8/9 overprint (bottom-up in bpy).
 image=bpy.data.images['seatline.png']
 w,h=image.size
 pix=np.empty(w*h*4,'f')
 image.pixels.foreach_get(pix)
 alpha=pix.reshape(h,w,4)[:,:,3]
 x0,y0,x1,y1=INKBOX
 row=(np.arange(h)+.5)*(x1-x0)/h+x0
 ii,jj=np.nonzero((abs(row[:,None]-NINE[0])<1.77)&(alpha>.5))
 xs=(x0+np.array([min(ii),max(ii)+1])*(x1-x0)/h)*.001
 ys=(y0+np.array([min(jj),max(jj)+1])*(y1-y0)/w)*.001
 printed=report([paper(x,y) for x in xs for y in ys])
 s.frame_set(1417)
 c.view_layer.update()
 centre=V(house(PLATE))
 o=min((o for o in s.objects if o.type=='MESH' and o.data.vertices and 'Number' not in o),key=lambda o:(o.matrix_world.translation-centre).length)
 print('glyph:',o.name,o.location,o.dimensions)
 plate=report([proj(o.matrix_world@v.co) for v in o.data.vertices])
 print('maximum corner error',max(abs(printed-plate)*[3840,2160,3840,2160]))
 assert np.max(abs(printed-plate)*[3840,2160,3840,2160])<17
 print('PASS')
if __name__=='__main__':check(sys.argv[1])


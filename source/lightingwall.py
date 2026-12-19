"""The three displays and the paired five-by-five rear blinders.
November 2026. Main cues follow Team NII on the 5th and 14th. The 48Hz
reference from the 26th and 29th can be inspected at frame 2110.
"""
from core import *
from stageplan import MID_Y,WING_Y,MAIN,SIDES
from pixelwall import bank,rails,sidewalls,emitter
from datum import house
START=1561
PAGE=72
def range_on(o,start,stop):
 # Set discrete visibility in the saved file. No compositing or external movie needed.
 for key,val in [(1,True),(start-1,True),(start,False),(stop,False),(stop+1,True)]:
  if key<1:continue
  o.hide_render=val;o.keyframe_insert(data_path='hide_render',frame=key)
  o.hide_viewport=val;o.keyframe_insert(data_path='hide_viewport',frame=key)
def plane(name,y,m,quads):
 points=[];ids=[];uv=[]
 for x,z,w,h,coords in quads:
  i=len(points)
  points.extend([(x+u*w*.5,y,z+v*h*.5) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))])
  ids.append((i,i+1,i+2,i+3))
  uv.extend(coords)
 d=D.meshes.new(name)
 d.from_pydata(points,[],ids)
 d.materials.append(m)
 layer=d.uv_layers.new(name='Artwork')
 for i,p in enumerate(uv):layer.data[i].uv=p
 d.update()
 return obj(name,d)
def corners(u=0,v=0,U=1,W=1):
 return [(u,v),(U,v),(U,W),(u,W)]
def feed(name,path,gain,animated=None):
 m=D.materials.new(name);m.use_nodes=True
 m.node_tree.nodes.clear()
 coords=node(m,'ShaderNodeTexCoord',-1330,100)
 data=tex(m,path,-698,130)
 data.interpolation='Linear';data.extension='EXTEND'
 if animated is not None:
  shift=node(m,'ShaderNodeVectorMath',-1040,116)
  shift.operation='ADD'
  link(m,coords.outputs['UV'],shift.inputs[0])
  translate=shift.inputs[1]
  for i in range(PAGE):
   translate.default_value=((i%4)/4,(17-i//4)/18,0)
   translate.keyframe_insert(data_path='default_value',frame=animated+i)
  link(m,shift.outputs[0],data.inputs[0])
 else:
  link(m,coords.outputs['UV'],data.inputs[0])
 # Light propagates into the room and returns in the floor. Reduce only the diffuse bounce.
 ray=node(m,'ShaderNodeLightPath',-592,-282)
 strength=node(m,'ShaderNodeMapRange',-258,-171)
 strength.inputs['To Min'].default_value=gain
 strength.inputs['To Max'].default_value=gain*.589
 link(m,ray.outputs['Is Diffuse Ray'],strength.inputs['Value'])
 em=emitter(m,61,76)
 link(m,strength.outputs['Result'],em.inputs['Strength'])
 link(m,data.outputs[0],em.inputs['Color'])
 out=node(m,'ShaderNodeOutputMaterial',331,86)
 link(m,em.outputs[0],out.inputs['Surface'])
 m.cycles.emission_sampling='FRONT'
 return m,em,strength
def install(Z,bulbs,steel,jet,ink):
 main=MAIN;side=SIDES
 bank(bulbs)
 rails(steel)
 sidewalls(steel)
 # The lower driver channel is coupled to the source. There is never an
 # opaque slab across the centre image, even while the movie is running.
 x,z,w,h=main
 slab(x,MID_Y+.106,5.673,w+.053,.224,.042,steel)
 for u in range(6):slab(x-w/2+(u+.5)*w/6,MID_Y-.011,5.669,w/6-.041,.019,.05,ink)
 base=finish('Central display · bottom connector row',.0034)
 housing=copy(base,(0,0,0),name='放映 · 中屏箱体')
 def playback_only(o):
  for n in ['hide_render','hide_viewport']:
   for f,state in [(1,True),(2160,True),(2161,False)]:
    setattr(o,n,state);o.keyframe_insert(data_path=n,frame=f)
 playback_only(housing)
 for key,y,geom in [('L',WING_Y,side[0]),('C',MID_Y,main),('R',WING_Y,side[1])]:
  m=D.materials.new('Video | '+key);m.use_nodes=True
  m.node_tree.nodes.clear()
  def named(kind,label,x):
   n=node(m,'ShaderNode'+kind,x,110);n.name=label;n.label=label;return n
  texcoords=named('TexCoord','UV',-1100)
  transform=named('VectorMath','Crop',-851);transform.operation='MULTIPLY_ADD'
  transform.inputs[1].default_value=(1,1,1);transform.inputs[2].default_value=(0,0,0)
  movie=named('TexImage','Movie',-531)
  movie.interpolation='Linear';movie.extension='CLIP'
  em=emitter(m,-98,110);em.name='LED';em.label='LED'
  em.inputs[0].default_value=(0,0,0,1);em.inputs[1].default_value=2.69
  out=named('OutputMaterial','Display',161)
  link(m,texcoords.outputs['UV'],transform.inputs[0]);link(m,transform.outputs[0],movie.inputs[0])
  link(m,em.outputs[0],out.inputs[0])
  m.cycles.emission_sampling='FRONT'
  screen=plane('Video | '+key,y,m,[(*geom,corners())])
  screen['Screen']=key;screen['Size']=list(geom[2:])
  screen['Centre']=list(house((geom[0],y,geom[1])))
  playback_only(screen)
 def visible(o,intervals):
  for frame,hide in [(1,True)]+[(f,v) for a,b in intervals for f,v in [(a-1,True),(a,False),(b,False),(b+1,True)] if f>=1]:
   for field in ('hide_render','hide_viewport'):
    setattr(o,field,hide);o.keyframe_insert(data_path=field,frame=frame)
 visible(base,[(913,1930),(2044,2080),(2091,2140)])
 # MC placard, Team NII emblem and the alternate Team SII disc.
 wait,_,_=feed('MC · programme card','standby.png',2.559)
 plaque=plane('待场  /  MC',MID_Y,wait,[(*main,corners())])
 visible(plaque,[(918,1514),(2091,2140)])
 # A pair of circular faces. The reverse has the powder blue theatre monogram.
 emblem,_,_=feed('48Hz · programme badge','hzPoster.jpg',2.142)
 # The white mark is isolated by luminance in the shader, retaining the original artwork.
 nii,em,_=feed('肆时墟 · flame and lotus','niiPoster.jpg',3.485)
 pic=next(n for n in nii.node_tree.nodes if n.type=='TEX_IMAGE')
 ramp=node(nii,'ShaderNodeValToRGB',-392,102)
 ramp.color_ramp.elements[0].position=.18
 ramp.color_ramp.elements[0].color=(0,0,.001,1)
 ramp.color_ramp.elements[1].position=.393
 ramp.color_ramp.elements[1].color=(.617,.786,1,1)
 link(nii,pic.outputs[0],ramp.inputs[0]);link(nii,ramp.outputs[0],em.inputs[0])
 # Simple UV circle, oriented in the vertical plane and trimmed to the printed border.
 for k in sides:
  x=k*5.734
  parent=obj('Programme flip',None,(x,WING_Y,7.163))
  pts=[(0,-.003,0)];uv=[(.49884,1-.5204)]
  for j in range(96):
   a=j*tau/96
   pts.append((.316*cos(a),-.003,.435*sin(a)))
   uv.append((.49884+.175*cos(a),1-.5204+.36*sin(a)))
  d=D.meshes.new('48Hz · disc')
  d.from_pydata(pts,[],[(0,j+1,1+(j+1)%96) for j in range(96)])
  d.materials.append(emblem)
  layer=d.uv_layers.new(name='48Hz emblem')
  for loop in d.loops:layer.data[loop.index].uv=uv[loop.vertex_index]
  d.update()
  item=obj('48Hz  ·  School radio',d)
  item.parent=parent
  # Compress only the picture width. No geometry swings out into the
  # auditorium or intersects the face of the LED panel.
  visible(item,[(2091,2140)])
  badge=plane('肆时墟 · 侧屏',-.003,nii,[(0,0,.781,1.074,corners(.34,.039,.66,.954))])
  badge.parent=parent
  visible(badge,[(1,1079),(1240,1514)])
  monogram=lit('Azure rectangle '+str(k),'83c5ea',2.37)
  slab(0,-.001,0,.437,.001,.722,monogram)
  rear=finish('Theatre monogram')
  reverse=[rear]
  for q,xx,zz,w,h in [('SNH',0,.148,.386,.247),('48',-.064,-.113,.27,.243)]:
   letter=text(q,(xx,-.0022,zz),w,h,pearl,0,'calibril.ttf',.0006,.00002,.915)
   reverse.append(letter)
  for o in reverse:
   o.parent=parent;range_on(o,1080,1239)
  for f in (1,1034,*range(1036,1127,3),1194,*range(1195,1287,3),1286,1514,2091):
   v=abs(cos(pi*min(1,max(0,(f-1034)/92)))) if f<1194 else abs(cos(pi*min(1,max(0,(f-1194)/92))))
   if f in (1080,1240):v=.002
   parent.scale.x=max(.002,v);parent.keyframe_insert(data_path='scale',index=0,frame=f)
 # Garden lattice and lilac racemes for the eponymous song. During the final
 # exterior cut the alternate lighting looks can be sampled without extending the film.
 garden,_,_=feed('肆时墟 · 紫藤与窗棂','garden.jpg',2.314)
 for key,y,panels,uv in [('中屏',MID_Y,[main],corners(.001,.001,.749,.999)),('侧屏',WING_Y,side,corners(.751,.002,.999,.998))]:
  screen=plane('肆时墟 · '+key,y,garden,[(*panel,uv) for panel in panels])
  range_on(screen,2044,2080)
 # Exact frame address in one atlas page. Gutters stay inside the crop facet.
 for page in range(5):
  begin=START+PAGE*page;end=begin+PAGE-1
  m,e,g=feed('Opening film %d'%(page+1),'cueatlas%d.jpg'%page,[3.03,3.11,3.72,2.67,2.72][page],begin)
  for which,y,panels,uv in [('wall',MID_Y,[main],corners(.001/4,.002/18,.749/4,.998/18)),('sides',WING_Y,side,corners(.751/4,.002/18,.999/4,.998/18))]:
   # The two cloud banks rise from opposite sides in the wide view.
   # Typographic cues earlier in the programme always read left to right.
   artwork=[]
   for panel in panels:
    if page==4 and which=='sides' and panel[0]<0:
     artwork.append((*panel,[uv[i] for i in (1,0,3,2)]))
    else:artwork.append((*panel,uv))
   o=plane('Overture %d · %s'%(page+1,which),y,m,artwork)
   range_on(o,begin,end)
   o['Frame start']=begin
   o['Frame end']=end
 from sijixu import set_dress
 set_dress(Z,range_on)
 log('Team NII · mobile screens and five pages of moving artwork')

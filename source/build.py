from core import *
from render import aim,configure,output
def world():
 w=D.worlds.new('Shanghai · dusk');scene.world=w;w.use_nodes=True
 env=node(w,'ShaderNodeTexEnvironment',-580,250);env.image=D.images.load(str(cache/'aarfontein_dusk_4k.hdr'))
 tc=node(w,'ShaderNodeTexCoord',-1080,230)
 mp=node(w,'ShaderNodeMapping',-857,245)
 mp.inputs['Rotation'].default_value[2]=1.667
 link(w,tc.outputs['Generated'],mp.inputs[0]);link(w,mp.outputs[0],env.inputs[0])
 bg=w.node_tree.nodes.get('Background')
 mix=node(w,'ShaderNodeMixRGB',-291,250);mix.blend_type='MULTIPLY'
 mix.inputs[0].default_value=1;mix.inputs[2].default_value=(.241,.43,1,1)
 link(w,env.outputs[0],mix.inputs[1]);link(w,mix.outputs[0],bg.inputs['Color']);bg.inputs[1].default_value=.072
 # Cool reflected light a short time after sunset. The two strengths emulate camera adaptation.
 sky=node(w,'ShaderNodeBackground',-40,-182);link(w,mix.outputs[0],sky.inputs[0]);sky.inputs[1].default_value=.127
 ray=node(w,'ShaderNodeLightPath',-233,-379)
 m=node(w,'ShaderNodeMixShader',300,60);link(w,ray.outputs[0],m.inputs[0]);link(w,bg.outputs[0],m.inputs[1]);link(w,sky.outputs[0],m.inputs[2])
 out=w.node_tree.nodes.get('World Output');out.location=(540,90);link(w,m.outputs[0],out.inputs[0])
def cam(n,p,t,mm):
 d=D.cameras.new(n);d.clip_start=.045;d.clip_end=450
 c=obj(n,d);aim(c,p,t,mm)
 return c
world()
if 'test' in sys.argv:
 slab(0,0,0,8,6,.15,pbr('stone','grey_plaster',2))
 slab(0,1,1,5,.2,2,ink);finish('Test',.03)
 text('SNH48 星梦剧院',(0,.8,1),4,.5,red,font='simhei.ttf')
 light('temp',(0,-2,4),'fff0d0',220,4)
 scene.camera=cam('cam',(2,-4,2),(0,0,1),28)
 print('compositor',getattr(scene,'compositing_node_group','missing'))
 configure(scene,8)
 output(scene,cache/'test.jpg',960,540);output(scene,cache/'test2.jpg',1920,1080)
else:
 if 'hall' not in sys.argv:
  import street
  import props
  import blocks
  import weathering
  import transit
  import trees
 if 'street' not in sys.argv:
  import hall
  import theatretech
 if 'street' not in sys.argv and 'hall' not in sys.argv:
  import lobby
  import backstage
 if 'street' not in sys.argv:
  import atmosphere
  import showreturn
  if "detail" in sys.argv:
   from refine import install
   install()
  elif "seating" in sys.argv:
   from refine import install
   install(("upholstery",))
  import datum
  datum.fit(scene)
  if 'hall' not in sys.argv:
   import west
   west.construct()
 coll('00  ·  Cameras')
 from shots import places
 for name,(pos,tgt,mm) in places.items():cam(name,pos,tgt,mm)
 # Orthographic front elevation of the framed records in the café.
 plan=D.objects['planCheck']
 plan.data.type='ORTHO';plan.data.ortho_scale=64.1
 plan.rotation_euler=(0,0,0)
 sleeve=D.objects['sleeves'].data
 sleeve.type='ORTHO';sleeve.ortho_scale=4.137
 scene.camera=D.objects['corner']
 if 'hall' not in sys.argv:
  import climate
  climate.install()
  import optics
  optics.setup()
 if 'film' in sys.argv:import animate
 log('Built',len(D.objects),'objects')
 bpy.context.view_layer.update()
 path=cache/'model.blend'
 if 'pack' in sys.argv or 'portable' in sys.argv:
  # Keep the outlines, without carrying any local system font files.
  bpy.ops.object.select_all(action='DESELECT')
  glyphs=[o for o in scene.objects if o.type=='FONT']
  for o in glyphs:o.hide_viewport=False
  bpy.context.view_layer.update()
  for o in glyphs:o.select_set(True)
  C.view_layer.objects.active=glyphs[0]
  bpy.ops.object.convert(target='MESH')
  bpy.ops.object.select_all(action='DESELECT')
  C.view_layer.objects.active=scene.camera
  scene.frame_set(1)
  bpy.data.orphans_purge(do_recursive=True)
  bpy.ops.file.pack_all()
  for image in D.images:
   if image.packed_file:
    asset=Path(image.filepath).resolve()
    key=asset.relative_to(cache.resolve()) if asset.is_relative_to(cache.resolve()) else Path(asset.name)
    # On re-extraction the same PBR files serve at either resolution.
    # Ticket and stamp-book textures live in their own directory.
    if key.parts[0]=='hires':key=Path(key.name)
    image.filepath='//textures/'+key.as_posix()
    for part in image.packed_files:part.filepath=image.filepath
  path=root/'StarDream.blend' if 'pack' in sys.argv else cache/'testpack.blend'
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress='pack' in sys.argv or 'portable' in sys.argv)
 log(path)
 if '--' in sys.argv:
  w,samples,*names=sys.argv[sys.argv.index('--')+1:]
  from render import unlock_stills
  configure(scene,int(samples));unlock_stills(scene)
  from pano import layer_set,location_layer,decode_view
  for name in names:
   basekey,f=decode_view(name)
   layer_set(location_layer(basekey))
   scene.frame_set(f)
   scene.camera=D.objects[basekey];output(scene,cache/(name+'.jpg'),int(w),round(int(w)*9/16))


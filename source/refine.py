"""Apply the close-up modelling passes to the packed production scene.
A separate output file is required. For QA, pass --only and --views.
"""
from pathlib import Path
import argparse,importlib,os,sys,time
import core as g
import bpy
from mathutils import Vector
modules=('hires','upholstery')
def load(path):
 bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()))
 g.scene=g.C.scene
 g.anchor=g.D.objects['Material coordinates']
 for attr,name in zip(['ink','jet','rubber','silver','brass','white','glass','bulb','pearl','red','cyan','teal'],
 ['Black steel','Stage masks','Rubber','Brushed aluminum','Patina brass','Warm ivory','Reflective glazing','Tungsten filament','Frosted light','Rouge','Ice blue','Exit lamp']):
  setattr(g,attr,g.D.materials.get(name))
 g.coll('00  ·  Cameras')
 return g.scene
def install(use=modules):
 for name in use:
  g.log('Building',name)
  importlib.import_module(name).install()
  g.log('Built',name,'objects',len(g.scene.objects))
 g.scene.frame_set(1)
 g.C.view_layer.update()
def save(dest):
 g.C.preferences.filepaths.save_version=0
 bpy.ops.object.select_all(action='DESELECT')
 idx=[o for o in g.scene.objects if o.type=='FONT']
 if idx:
  for o in idx:o.select_set(True)
  g.C.view_layer.objects.active=idx[0]
  bpy.ops.object.convert(target='MESH')
  bpy.ops.object.select_all(action='DESELECT')
 g.C.view_layer.objects.active=g.scene.camera
 bpy.data.orphans_purge(do_recursive=True)
 # Pack additional texture maps just as the original project does.
 for image in g.D.images:
  if image.source=='FILE':
   if not image.packed_file:image.pack()
   raw=image.filepath.replace(chr(92),'/')
   if not raw.startswith('//textures/'):
    image.filepath='//textures/'+('boxoffice/' if '/boxoffice/' in raw else '')+Path(raw).name
   for part in image.packed_files:part.filepath=image.filepath
 bpy.ops.wm.save_as_mainfile(filepath=str(dest.resolve()),compress=True,relative_remap=False)
 g.log('Saved',dest)
def study_lighting():
 # A silent setup for modelling checks. It is not part of a show cue.
 g.coll('00  ·  Cameras')
 for loc,target,watts,size,col in [
 ((1.143,15.142,9.217),(2.447,13.781,6.838),71,(2.6,1.241),'ffebd7'),
 ((4.301,13.037,8.148),(1.261,14.024,6.89),56,(1.085,1.324),'deeaff'),
 ((-.139,14.078,6.567),(1.783,14.006,6.405),14,(.422,.875),'ffedcf'),
 ((.674,16.78,6.415),(1.478,18.107,5.472),71,(1.34,.641),'f2efff'),
 ((2.144,18.798,6.964),(1.384,18.142,5.418),108,(2.463,.646),'ffeddd'),
 ((-3.545,19.991,7.663),(-3.964,19.062,5.611),138,(1.464,2.916),'f1e9f3'),
 ((-.624,21.083,8.667),(.162,23.65,7.2),159,(4.314,1.041),'fffbf2'),
 ((1.548,20.136,8.591),(-.755,23.454,9.023),295,(4.3,1.381),'fff5ec'),
 ((-4.882,19.219,8.227),(-1.582,23.364,8.991),217,(1.411,2.534),'b8d4ff'),
 ((2.424,17.911,8.663),(-.117,14.264,10.221),258,(2.36,1.215),'ffd8b2'),
 ((.457,12.612,7.929),(2.912,14.001,6.981),42,(.885,.481),'fff0de')]:
  l=g.light('Inspection softbox',loc,col,watts,size,target)
  l.delta_location=(0,g.scene.get('Hall Y',0),g.scene.get('Hall Z',0))
  if loc[2]<7 or loc[0]>4:l.visible_glossy=False
def proof(s,views,folder,width,samples,cpu):
 from validation.inspection import closeups
 from render import configure,unlock_stills,aim,output
 from pano import location_layer,layer_set,decode_view
 folder.mkdir(exist_ok=True,parents=True)
 configure(s,samples);unlock_stills(s)
 if cpu:
  s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
  s.render.threads_mode='FIXED';s.render.threads=cpu
 else:assert s.cycles.device=='GPU'
 c=bpy.data.objects.new('Proof',bpy.data.cameras.new('Proof'));s.collection.objects.link(c)
 for i,key in enumerate(views,1):
  dst=folder/(key+'.jpg')
  if dst.exists():continue
  if key in closeups:
   level,f,p,q,lens=closeups[key];cam=c;aim(cam,p,q,lens)
  else:
   k,f=decode_view(key);level=location_layer(k);cam=s.objects[k]
  layer_set(level)
  s.frame_set(f);s.camera=cam
  print(f'[{i}/{len(views)}] {key} → {dst}',file=sys.stderr,flush=True)
  output(s,folder/'building.jpg',width,width*9//16)
  for pause in (0,.08,.16,.32,.64):
   time.sleep(pause)
   try:
    (folder/'building.jpg').replace(dst)
    break
   except PermissionError:
    if pause==.64:raise
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('project',type=Path)
 p.add_argument('--out',type=Path)
 p.add_argument('--only',nargs='*',choices=modules,default=modules)
 p.add_argument('--views',nargs='*')
 p.add_argument('--folder',type=Path)
 p.add_argument('--width',type=int,default=1600)
 p.add_argument('--samples',type=int,default=12)
 p.add_argument('--cpu',type=int,default=0)
 p.add_argument('--inspect',action='store_true')
 a=p.parse_args()
 if a.out and a.out.resolve()==a.project.resolve():raise ValueError('Use another destination')
 s=load(a.project)
 install(a.only)
 if a.out:save(a.out)
 if a.inspect:study_lighting()
 if a.views:proof(s,a.views,a.folder,a.width,a.samples,a.cpu)
if __name__=='__main__':main()

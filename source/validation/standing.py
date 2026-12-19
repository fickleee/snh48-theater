"""Temporary camera removal must never hide the rail or the seat furniture."""
from pathlib import Path
import sys,bpy
home=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(home/'source'))
import seating
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
p=Path(sys.argv[1]) if len(sys.argv)>1 else home/'StarDream.blend'
with bpy.data.libraries.load(str(p.resolve()),link=False) as (library,refs):
 refs.objects=[name for name in library.objects if name.startswith(('Standing pen ·','House cameras ·','站区 · under-slung','超级 VIP  ·','提词器  /'))]
for o in refs.objects:s.collection.objects.link(o)
bpy.context.view_layer.update()
def visible():
 return {o.name:len(o.data.vertices) if o.type=='MESH' else 1 for o in refs.objects if not o.hide_render}
before=visible()
seating.remove_tripods(s)
after=visible()
removed=set(before)-set(after)
assert len(removed)==3 and all(n.startswith('House cameras ·') for n in removed),removed
assert any(n.startswith('Standing pen ·') for n in after)
assert any(n.startswith('提词器  /') for n in after)
assert sum(n.startswith('超级 VIP  ·') for n in after)==3
assert all(before[n]==after[n] for n in after)
print('PASS • 3 camera units excluded. Retained rail, placards and chair groups',len(after))


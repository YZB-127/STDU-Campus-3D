"""Open each delivered landmark GLB from scratch. No rendering or file modifications.
Blender -b --factory-startup --disable-autoexec --python-exit-code 5 -P landmark_read.py
"""
import bpy as b
from mathutils import Vector,Matrix
import math
from pathlib import Path
import json,gc,numpy as np,hashlib
root=Path(__file__).resolve().parents[1];proof=root/'工作'/'核验'
folder=root/'成果'/'工具'/'地标模型'
checks={}
def extremes(ob):
 coords=np.empty(len(ob.data.vertices)*3,'f')
 ob.data.vertices.foreach_get('co',coords)
 matrix=np.array(ob.matrix_world,dtype='d')
 pts=coords.reshape(-1,3) @ matrix[:3,:3].T + matrix[:3,3]
 return np.stack([pts.min(0),pts.max(0)])
for k in ['B02','E15','E16','E17','A02','C01','D01','D02','A01','H01']:
 b.ops.wm.read_factory_settings(use_empty=True)
 rec=json.loads((proof/'单体GLB'/(k+'.json')).read_text('utf8'))
 path=folder/rec['filename']
 assert hashlib.sha256(path.read_bytes()).hexdigest()==rec['sha256'],k
 assert b.ops.import_scene.gltf(filepath=str(path),merge_vertices=False,import_pack_images=True)=={'FINISHED'}
 b.context.view_layer.update()
 objs=b.context.scene.objects
 ctrl,=[o for o in objs if o.parent is None]
 assert ctrl.type=='EMPTY' and ctrl.get('code')==k and ctrl.matrix_world.translation.length<.0001,k
 assert np.max(np.abs(np.array(ctrl['originBlender'])-rec['origin']))<.0001
 parts=[o for o in objs if o.type=='MESH']
 assert len(parts)==rec['objects'],(k,len(parts),rec['objects'])
 box=[];tri=0;foliage=0
 for child in parts:
  me=child.data;assert child.parent==ctrl and len(me.polygons) and len(me.vertices)
  assert me.color_attributes and len(me.materials)>0 and all(m and m.node_tree for m in me.materials)
  assert all(any(n.type in ('VERTEX_COLOR','ATTRIBUTE')for n in m.node_tree.nodes)for m in me.materials)
  box.extend([tuple(child.matrix_world@Vector(x))for x in child.bound_box])
  tri+=len(me.polygons);foliage+=bool(child.get('foliage'))
 assert tri==rec['triangles'] and foliage==rec['instances'],(k,tri,foliage)
 pts=np.asarray(box)[:,[0,2,1]];pts[:,2]*=-1
 observed=np.array([pts.min(0),pts.max(0)])
 err=float(np.max(np.abs(observed-np.array(rec['bbox']))))
 assert err<.001,(k,err)
 assert not b.data.libraries
 # Imported glTF X points east and -Y points south. The native campus uses +Y east,
 # +X south. Restore the +90 degree rotation before writing the saved translation.
 ctrl.matrix_world=Matrix.Translation(Vector(rec['origin']))@Matrix.Rotation(math.pi*.5,4,'Z')
 b.context.view_layer.update()
 ours={p.name:extremes(p)for p in parts if not p.get('foliage')}
 native=root/'成果'/'工具'/'地标单体.blend'
 with b.data.libraries.load(str(native),link=True)as (source,selection):
  selection.collections=[c for c in source.collections if c.startswith(k+'  ')and not c.startswith(k+'  |')]
 col,=selection.collections
 b.context.scene.collection.children.link(col);b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 original={o.name:extremes(o.evaluated_get(dg))+rec['origin']for o in col.all_objects if o.type=='MESH'and not o.hide_render}
 assert set(ours)==set(original),(k,list(set(ours)-set(original))[:4],list(set(original)-set(ours))[:4])
 placement=max(float(np.abs(original[n]-q).max())for n,q in ours.items())
 print('RESTORE',k,len(ours),placement,flush=True)
 assert placement<.001,(k,placement)
 checks[k]=dict(objects=len(parts),triangles=tri,plant_instances=foliage,max_bbox_error_m=err,checked_positions=len(ours),max_placed_error_m=placement)
 print('IMPORT',k,len(parts),tri,'tri',err,'m',flush=True)
 del parts,objs,ctrl,box,me,child
 gc.collect()
(proof/'地标GLB回读.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1),'utf8')
print('PASS',len(checks),'landmarks,',sum(c['objects']for c in checks.values()),'mesh objects,',sum(c['triangles']for c in checks.values()),'triangles',flush=True)

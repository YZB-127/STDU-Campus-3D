"""Round trip from an empty Blender session. Convert Blender glTF orientation back to E,up,S."""
from pathlib import Path
import bpy as b
from mathutils import Vector
import numpy as np,json
root=Path(__file__).resolve().parent.parent;folder=root/'工作'/'核验'
reference=json.loads((folder/'网页模型.json').read_text('utf8'))
b.ops.wm.read_factory_settings(use_empty=True)
filename=root/'成果'/'铁大校本部_轻量版.glb'
assert b.ops.import_scene.gltf(filepath=str(filename),merge_vertices=False,import_pack_images=True)=={'FINISHED'}
b.context.view_layer.update()
loaded={o.name[:3]:o for o in b.context.scene.objects if o.type=='MESH'}
assert len(reference)==len(loaded)
summary={};polys=0
for ref in reference:
 o=loaded[ref['id']]
 q=np.array([o.matrix_world@Vector(v) for v in o.bound_box])
 q=q[:,[0,2,1]];q[:,2]*=-1
 a=q.min(0);z=q.max(0);err=float(np.abs(np.array([a-ref['min'],z-ref['max']])).max())
 assert err<.005,(o.name,err)
 me=o.data
 assert me.color_attributes and len(me.materials)>0 and me.materials[0]
 assert len(me.polygons)==ref['triangles']
 assert len(me.vertices)==ref['vertices']
 n=len(me.polygons);polys+=n
 assert me.materials[0].node_tree is not None and any(n.type in ('VERTEX_COLOR','ATTRIBUTE')for n in me.materials[0].node_tree.nodes)
 summary[ref['id']]=dict(name=o.name,tri=n,color=me.color_attributes[0].name,extent_error_m=err)
result=dict(imported=len(loaded),triangles=polys,bounds_tolerance_m=.005,largest_error_m=max(v['extent_error_m']for v in summary.values()),checks=summary)
(folder/'GLB_回读.json').write_text(json.dumps(result,ensure_ascii=False,indent=1),'utf8')
print('GLB roundtrip PASS',len(loaded),'meshes',polys,'triangles, colored. BBox maximum delta',result['largest_error_m'],flush=True)

"""Open 地标单体.blend and check placement, cameras, assets and source mesh parity.
Optional argument after -- is the native campus file to read as a reference.
Never saves or updates either input model.
"""
from pathlib import Path
import bpy as b,sys,json
from mathutils import Vector
import numpy as np
import hashlib
root=Path(__file__).resolve().parents[1]
out=root/'工作'/'核验';out.mkdir(exist_ok=True,parents=True)
args=sys.argv[sys.argv.index('--')+1:]if '--' in sys.argv else []
native=(root/(args[0] if args else '成果/石家庄铁道大学_校本部.blend')).resolve()
d=b.data;ctx=b.context
assert not d.libraries and not b.utils.blend_paths(absolute=True,packed=False)
assert all(not im.filepath or im.packed_file for im in d.images if im.source=='FILE')
assert len(d.scenes)==10 and len([c for c in d.collections if c.asset_data])==10
assert ctx.scene['地标']=='B02' and ctx.scene.camera.name.startswith('SB02')
site={}
for s in list(d.scenes):
 code=s['地标'];ctx.window.scene=s
 c,=[c for c in s.collection.children if c.asset_data]
 assert code==c.name[:3]and code not in site
 top,=[o for o in c.all_objects if o.get('索引')==code]
 assert top.location.length<1e-5 and len(top['校本部原坐标'])==3
 assert len(s.timeline_markers)==s.frame_end
 assert s.world and s.world.node_tree and s.world.library==None
 assert any(o.type=='LIGHT'and o.data.type=='SUN' for o in s.objects)
 assert len([o for o in c.all_objects if o.parent is None])==1
 assert not [o for o in c.all_objects if o.type not in ('MESH','EMPTY')]
 cams=[]
 for f in range(1,s.frame_end+1):
  s.frame_set(f);ctx.view_layer.update()
  cam=s.camera;assert cam==next(m.camera for m in s.timeline_markers if m.frame==f)
  assert cam.name in s.objects and cam.type=='CAMERA'
  target=Vector(cam['目标']);axis=cam.matrix_world.to_quaternion()@Vector((0,0,-1))
  assert (target-cam.location).normalized().dot(axis)>.99998
  cams.append(cam.name.split(' ')[0])
 s.frame_set(1);ctx.view_layer.update()
 objs=[o for o in c.all_objects if o.type=='MESH'and not o.hide_render]
 assert all(o.data.polygons and len(o.material_slots)>0 for o in objs)
 pv=tuple(c.preview.image_size)if c.preview else None
 if '--proofs'in args:assert pv and pv[0]>=120
 site[code]=dict(name=c.name,objects=len(objs),verts=sum(len(o.data.vertices)for o in objs),faces=sum(len(o.data.polygons)for o in objs),cameras=cams,origin=list(top['校本部原坐标']),thumbnail=pv)
 print('CHECK',code,len(objs),site[code]['faces'],pv,cams,flush=True)
assert sum(len(r['cameras']) for r in site.values())==28
def digest(mesh):
 h=hashlib.sha256()
 def field(a,k,dtype,dim=1):
  r=np.empty(len(a)*dim,dtype=dtype);a.foreach_get(k,r)
  h.update(r.tobytes())
 field(mesh.vertices,'co','f',3)
 field(mesh.loops,'vertex_index','i')
 field(mesh.polygons,'loop_start','i')
 field(mesh.polygons,'material_index','i')
 h.update(json.dumps([(m.name,list(m.diffuse_color))if m else None for m in mesh.materials],ensure_ascii=False).encode())
 return h.digest()
# Same untransformed mesh, same assignments, local transform and modifier stack.
mine={c.name[:3]:c for c in d.collections if c.asset_data}
with d.libraries.load(str(native),link=True)as (src,read):
 read.collections=[k for k in src.collections if k[:3]in mine and k[3:5]=='  ']
 read.objects=[o for o in src.objects if o.split(' ')[0]in [x for r in site.values()for x in r['cameras'][1:]]]
assert len(read.collections)==10 and len(read.objects)==18
seen=set()
for c in read.collections:
 k=c.name[:3];col=mine[k]
 ours={o.name:o for o in col.all_objects}
 assert set(ours)=={o.name for o in c.all_objects}
 for other in c.all_objects:
  ob=ours[other.name]
  assert (ob.type,ob.hide_render,ob.hide_viewport)==(other.type,other.hide_render,other.hide_viewport)
  if not other.parent:
   assert other.get('索引')==k and (other.location-Vector(site[k]['origin'])).length<.00001
   continue
  assert ob.parent.name==other.parent.name
  for prop in ('location','rotation_euler','scale'):
   assert tuple(getattr(ob,prop))==tuple(getattr(other,prop)),(ob.name,prop)
  assert [(m.type,m.name)for m in ob.modifiers]==[(m.type,m.name)for m in other.modifiers]
  if ob.type=='MESH' and ob.data.name not in seen:
   assert digest(ob.data)==digest(other.data),ob.name
   seen.add(ob.data.name)
for ca in read.objects:
 code,=[k for k,r in site.items()if ca.name.split(' ')[0]in r['cameras']]
 local=next(o for o in d.objects if not o.library and o.name==ca.name)
 assert (local.location+Vector(site[code]['origin'])-ca.location).length<.0002
 assert local.data.lens==ca.data.lens and tuple(local.rotation_euler)==tuple(ca.rotation_euler)
print('verified',len(seen),'unique mesh blocks, all objects and materials, cameras and origins',flush=True)
(out/'单体回读.json').write_text(json.dumps(dict(scenes=site,meshes=len(seen),issues=[]),ensure_ascii=False,indent=1),'utf8')

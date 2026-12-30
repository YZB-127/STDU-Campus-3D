"""Read-only cross-version comparison. Run in Blender, once for each .blend.
blender -b ... --disable-autoexec -P westcheck.py -- original
blender -b ... --disable-autoexec -P westcheck.py -- refined
"""
from pathlib import Path
import bpy, numpy as np, sys, json, hashlib, struct
here=Path(__file__).resolve().parent
out=here.parent/'工作'/'核验'
out.mkdir(exist_ok=True,parents=True)
tag=sys.argv[sys.argv.index('--')+1]
assert tag in ('original','refined')
sce=next(s for s in bpy.data.scenes if s.name.startswith('石家庄'))
bpy.context.window.scene=sce
sce.frame_set(1)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
west=next(c for c in sce.collection.children if c.name.startswith('20  '))
def fingerprint(o):
 ev=o.evaluated_get(dg)
 h=hashlib.sha256()
 def arr(data,dtype):h.update(np.asarray(data,dtype=dtype).tobytes())
 def field(seq,name,dtype='i',n=1):
  a=np.empty(len(seq)*n,dtype=dtype); seq.foreach_get(name,a);h.update(a.tobytes())
 h.update(o.type.encode())
 arr(ev.matrix_world,'<f4');arr([ev.hide_render,ev.hide_viewport],np.uint8)
 if o.type=='MESH':
  m=ev.data
  arr([len(m.vertices),len(m.loops),len(m.polygons)],'<i4')
  field(m.vertices,'co','f',3);field(m.loops,'vertex_index')
  field(m.polygons,'loop_start');field(m.polygons,'material_index')
  return [h.hexdigest(),len(m.vertices),len(m.polygons)]
 return [h.hexdigest(),0,0]
w={o.name:fingerprint(o) for o in west.all_objects}
land={}
for code in ['B02','E15','E16','E17','A02','C01','D01','D02','A01','H01']:
 col=next(c for c in bpy.data.collections if c.name.startswith(code+'  ') and c.get('来源'))
 objs=[o for o in col.all_objects if o.type=='MESH' and not o.hide_render]
 land[code]=dict(title=col.name,objects=len(objs),verts=sum(len(o.data.vertices)for o in objs),faces=sum(len(o.data.polygons) for o in objs))
doc=dict(name=west.name,objects=len(w),verts=sum(v[1]for v in w.values()),faces=sum(v[2]for v in w.values()),hash=hashlib.sha256(''.join(sorted(q[0]for q in w.values())).encode()).hexdigest())
print('WEST', doc,flush=True)
(out/('west_'+tag+'.json')).write_text(json.dumps(dict(west=doc,landmarks=land,items=w),ensure_ascii=False,indent=1),'utf-8')
if tag=='refined' and (out/'west_original.json').is_file():
 old=json.loads((out/'west_original.json').read_text('utf-8'))
 changed=[name for name in sorted(set(old['items'])|set(w)) if w.get(name)!=old['items'].get(name)]
 print('WEST changed',len(changed),changed[:10],flush=True)
 for code in land:print(code,old['landmarks'][code]['faces'],'->',land[code]['faces'],flush=True)
 assert old['west']['hash']==doc['hash'], 'west geometry, placement or material index changed'

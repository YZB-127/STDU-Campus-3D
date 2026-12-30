"""Validate shared geometry, collections, data dependencies and camera placement after reopening."""
import bpy as b
from pathlib import Path
import numpy as np
from collections import Counter
import json,sys,hashlib,os,time
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from filmplan import PLAN,frames
from filmsetup import xy,Vector
d=b.data;scene=b.context.scene
rep={};errors=[]
def check(test,msg):
 if not test:errors.append(msg);print('FAIL',msg)
meta=json.loads((root/'工作'/'构件'/'manifest.json').read_text('utf8'))
rep['version']=b.app.version_string;rep['file']=d.filepath
rep['scenes']={s.name:[len(s.objects),s.camera.name,s.use_fake_user]for s in d.scenes}
check(len(d.scenes)==5 and scene.name.startswith('石家庄'),'五个场景与默认场景')
check(scene.camera.name.startswith('P01 '),'默认机位')
items=[o for o in scene.objects if o.type=='CAMERA' and o.name.startswith('P')]
from shots import shots
check(len(items)==len(shots),'静态机位数量')
rep['presets']=len(items)
rep['hdr']=[(im.name,im.filepath,im.size[:],bool(im.packed_file))for im in d.images if im.type not in ('RENDER_RESULT','COMPOSITING')]
print('images',rep['hdr'],flush=True)
print('fonts',[(f.name,f.users,f.filepath)for f in d.fonts])
print('libraries',[(l.name,l.filepath)for l in d.libraries])
print('workspace',b.context.window.workspace.name,[w.name for w in d.workspaces][:14])
print('screen',[(sc.name,a.spaces.active.shading.studio_light,a.spaces.active.shading.show_object_outline)for sc in d.screens if sc.name.startswith('Layout')for a in sc.areas if a.type=='VIEW_3D'])
print('sun',[(o.name,o.data.energy)for o in scene.objects if o.type=='LIGHT'])
rep['external']={k:list(b.utils.blend_paths(absolute=True,packed=p))for k,p in [('paths',False),('packed',True)]} if hasattr(b.utils,'blend_paths')else {}
for im in d.images:
 if im.source=='FILE' and im.size[0]>0:check(bool(im.packed_file),im.name+' 未内嵌')
check(len(d.libraries)==0,'外部库')
check(not [o for o in d.objects if o.type=='FONT'],'未转换的文本对象')
check(all(s.unit_settings.system=='METRIC' and abs(s.unit_settings.scale_length-1.)<.0001 for s in d.scenes),'米制单位')
check(not [s for s in d.texts if s.use_module],'文本脚本启用')
print('units',scene.unit_settings.system,scene.unit_settings.scale_length)
total=faces=tri=0;slots=0;empty=[];zero=[]
for m in d.meshes:
 n=len(m.vertices);p=len(m.polygons)
 if not n or not p:empty.append(m.name);continue
 a=np.empty(n*3,'f');m.vertices.foreach_get('co',a)
 check(np.isfinite(a).all(),m.name+' 含非数值坐标')
 total+=n;faces+=p;tri+=len(m.loops)-p*2
 if not m.materials:zero.append(m.name);continue
 ar=np.empty(p,'i');m.polygons.foreach_get('material_index',ar)
 slots+=len(m.materials)
 check(ar.min()>=0 and ar.max()<len(m.materials),m.name+' 材质索引')
 if any(t is None for t in m.materials):
  check(all(m.materials[i]is not None for i in np.unique(ar)),m.name+' 空材质')
rep.update(verts=total,faces=faces,tris=tri,meshes=len(d.meshes),materials=len(d.materials),empty=empty,no_mat=zero)
print('all meshes',len(d.meshes),'vertices',total,'polygons',faces,'triangles',tri,'slots',slots,'nomat',zero[:8],'empty',empty[:5])
for o in d.objects:
 check(np.isfinite(np.asarray(o.matrix_basis)).all(),o.name+' 变换无效')
 if o.instance_type=='COLLECTION':check(o.instance_collection and len(o.instance_collection.all_objects),o.name+' 实例缺失')
for g in meta['groups']:
 code=g['code']
 if code[0] in 'XY':continue
 c=next((c for c in d.collections if c.name.startswith(code+'  ') and c.get('来源')==g['source']),None)
 check(bool(c),code+' 缺少集合')
 if not c:continue
 check(any(e.get('索引')==code for e in c.objects),code+' 无控制柄')
 check(len(c.objects)==1+len(g['items'])+len(g['labels'])+len(g['meshes']),code+' 数量不同')
city=next(s for s in d.scenes if s.name.startswith('漫游'))
film=next(s for s in d.scenes if s.name.startswith('放映'))
ext=next(s for s in d.scenes if s.name.startswith('扩展'))
heritage=next(s for s in d.scenes if s.name.startswith('旧馆对照'))
for s in [scene,city,ext,film,heritage]:
 ids={o.get('索引')for o in s.objects if o.get('索引')}
 check({'F01','F02','F03'}<=ids, s.name+' 西北教学区')
 check(({'U01','U02','U03'}<=ids and not ids.intersection({'F04','F05'})) if s==heritage else ({'F04','F05'}<=ids and not ids.intersection({'U01','U02','U03'})), s.name+' 新旧场地分离')
check(len(film.timeline_markers)==len(PLAN),'时间线标记')
check(film.frame_end==2088 and film.render.fps==24,'放映设置')
def zone(s,code):return next((c for c in s.collection.children if c.name.startswith(code+' ')),None)
check(not zone(scene,'33') and not zone(scene,'34') and not zone(scene,'36'),'沙盘可见集合')
check(zone(ext,'33') and not zone(ext,'34'),'扩展可见集合')
check(zone(city,'33')and zone(city,'34')and not zone(city,'36'),'漫游可见集合')
check(zone(film,'33') and zone(film,'35') and zone(film,'36'),'放映可见集合')
for s in [scene,ext,city,film]:
 check(zone(scene,'21')==zone(s,'21')and zone(scene,'20')==zone(s,'20'),s.name+' 共享西区与教学楼')
check(all(not s.render.use_border for s in d.scenes),'存在裁剪渲染')
rep['issues']=errors
(root/'工作'/'核验'/'回读核验.json').write_text(json.dumps(rep,ensure_ascii=False,indent=2),'utf8')
print('readback',len(errors),'issues',flush=True)
assert not errors,errors[:12]

"""Blender offline bridge. Evaluate west objects (including arrays), signs and trees in place.
No source file is modified. All dimensions are in original XYZ or S,E,Z metres.
"""
import bpy as b
from pathlib import Path
import numpy as np,json,gc
root=Path(__file__).resolve().parent.parent
out=root/'工作'/'导出缓存';out.mkdir(exist_ok=True,parents=True)
sc=next(s for s in b.data.scenes if s.name.startswith('石家庄'))
b.context.window.scene=sc
for scene in list(b.data.scenes):
 if scene!=sc and not scene.name.startswith('扩展'):b.data.scenes.remove(scene)
sc=next(s for s in b.data.scenes if s.name.startswith('扩展'))
b.context.window.scene=sc
sc.frame_set(1);b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
west=next(c for c in sc.collection.children if c.name.startswith('20  '))
picks={};trees=[];info={}
for c in west.children:
 code='W'+c.name[:2]
 if code not in ['W01','W02','W05','W06','W07','W08','W09','W10']:continue
 fac=[]
 for o in c.all_objects:
  if o.type!='MESH' or o.hide_render:continue
  nm=o.name
  if any(k in nm for k in ['盆栽','乔木','灌木','花丛','园景  |  树','树池  |  树','绿化  ·  树池']):
   pts=np.array(o.bound_box,dtype='f');M=np.asarray(o.matrix_world)
   pts=pts@M[:3,:3].T+M[:3,3]
   size=np.ptp(pts,axis=0)
   if size[2]>.57 and max(size[:2])<20:
    trees.append([nm,*np.mean(pts,axis=0).tolist(),*size.tolist()])
   continue
  if any(k in nm for k in ['单车','小汽车','共享车','电动  ','石材分格','缝隙','空调机位','发光字']):continue
  fac.append(o)
 picks[code]=fac;info[code]=c.name.split('|',1)[-1].strip()
for o in sc.objects:
 if o.type=='MESH'and '  ·  题字  |  ' in o.name and not o.hide_render:
  code=o.name[:3]
  if code.startswith(('M','V','S','U')):continue
  precision={'A01','A02','B02','C01','D01','D02','E15','E16','E17','H01'}
  if code in precision:
   # Keep individual name glyphs at full pitch, including the shorter 一 and 二.
   if max(o.dimensions)<(.096 if code in {'E15','E16'} else .346):continue
   if len(o.data.materials) and o.data.materials[0].name.endswith(('teaBronze','redEdge','bronzeStone')) and '第二餐厅' not in o.name:continue
  elif max(o.dimensions)<4.7 and code not in ('H06','N03'):continue
  picks.setdefault('T'+code,[]).append(o)
def array(seq,prop,n=1,tp='i'):
 a=np.empty(len(seq)*n,dtype=tp)
 seq.foreach_get(prop,a)
 return a.reshape(-1,n)if n>1 else a
for key,objects in sorted(picks.items()):
 verts=[];indices=[];colors=[];tags=[];meta=[];cur=0
 for o in objects:
  ev=o.evaluated_get(dg);me=ev.data
  if not me.polygons:continue
  v=array(me.vertices,'co',3,'f')
  M=np.asarray(ev.matrix_world,dtype='f')
  v=v@M[:3,:3].T+M[:3,3];verts.append(v)
  me.calc_loop_triangles()
  tri=array(me.loop_triangles,'vertices',3)
  if np.linalg.det(M[:3,:3])<0:tri=tri[:,::-1]
  indices.append(cur+tri)
  mi=array(me.polygons,'material_index')[array(me.loop_triangles,'polygon_index')]
  palette=np.array([(list(sl.material.diffuse_color[:3]) if sl.material else [.58,.58,.58])for sl in ev.material_slots]or [[.58,.58,.58]],dtype='f')
  col=np.clip(np.rint(palette[np.minimum(mi,len(palette)-1)]*255),0,255).astype('uint8')
  colors.append(col)
  tags.append(np.full(len(tri),len(meta),dtype='i'))
  meta.append(o.name);cur+=len(v)
 if verts:
  np.savez(out/(key+'.npz'),v=np.concatenate(verts),tri=np.concatenate(indices),col=np.concatenate(colors),id=np.concatenate(tags),names=meta)
  print(key,len(meta),cur,sum(map(len,indices)),flush=True)
 del verts,indices,colors,tags
 gc.collect()
(out/'西区.json').write_text(json.dumps(dict(names=info,trees=trees,parts=list(picks)),ensure_ascii=False,indent=1),'utf-8')
print('west trees',len(trees),flush=True)

"""Self-contained portable copies of ten detailed landmark collections.
Run in a clean background Blender. Optional -- <library.blend> [B02 E15 ...]
Uses the native triangulation and the actual per-part material assignments.
World origin, lamps and presentation planes stay outside the geometry.
"""
from pathlib import Path
import sys,math,json,base64,gzip,struct,hashlib,time,os
import bpy as b,numpy as np
here=Path(__file__).resolve().parent;root=here.parent
sys.path.insert(0,str(here))
import glbfinish
args=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
library=(root/(args[0]if args else '成果/工具/地标单体.blend')).resolve()
assert library.is_file()
dest=root/'成果'/'工具'/'地标模型'
media=root/'成果'/'导览资源'/'单体'
reports=root/'工作'/'核验'/'单体GLB'
for p in (dest,media,reports):p.mkdir(exist_ok=True,parents=True)
order=['B02','E15','E16','E17','A02','C01','D01','D02','A01','H01']
palette=json.loads((root/'工作'/'构件'/'manifest.json').read_text('utf8'))['colors']
clamp=lambda x,maxv=1:max(.0,min(maxv,float(x)))
def log(*a):print('DETAIL',*a,flush=True)
def field(a,prop,dtype,n=1):
 arr=np.empty(len(a)*n,dtype=dtype)
 a.foreach_get(prop,arr)
 return arr
def describe(m):
 name=m.name if m else '原作 · 默认'
 key=name.split('  |  ')[-1]
 kind=palette.get(key,('',''))[1]
 base=np.array(m.diffuse_color[:3] if m else [.52,.52,.50],dtype='f')
 rough=clamp(m.roughness if m else .7)
 met=clamp(m.metallic if m else .0,.39)
 alpha=1.
 if kind in ('glass','windowpanes')and key not in ('milk','matteGreen'):
  # No transmission/volume map dependencies. Thin tinted panes let a viewer see
  # the model's real drapes and rails. Both faces of closed panes use one-sided shading.
  alpha={'clockPane':.13,'springPane':.52,'stairGlass':.86,'stairSea':.85,'hallBlue':.82,
         'jiSilver':.7,'jiSash':.66,'shop':.71,'skygrey':.7,'jadePane':.77,'willowTint':.68,
         'doorsTint':.72,'portTint':.66,'jiLake':.84,'clearSky':.52,'louvreSmoke':.56,'jiBlue':.89}.get(key,.92)
  if key=='shop':base=np.array([.052,.13,.142])
  elif key=='doorsTint':base=np.array([.081,.154,.163])
  elif key=='springPane':base*=np.array([.77,1.28,.97])
  elif key=='jadePane':base*=np.array([.87,1.27,1.03])
  else:base*=np.array([.66,.84,.99])
  met=.105;rough=max(rough,.26)
 elif kind=='water':met=.09;rough=.36
 elif kind=='metal':rough=max(.276,rough)
 elif kind=='leaf':rough=.88
 rgba=[round(clamp(v),6)for v in base]+[alpha]
 mat=dict(name=name,pbrMetallicRoughness=dict(baseColorFactor=rgba,metallicFactor=round(met,4),roughnessFactor=round(max(.16,rough),4)),doubleSided=alpha==1)
 if alpha<1:mat.update(alphaMode='BLEND')
 if kind in ('screenled','emit'):mat['emissiveFactor']=[round(.22*x,6)for x in rgba[:3]]
 return mat
def gather(code):
 b.ops.wm.read_factory_settings(use_empty=True)
 d=b.data;ctx=b.context
 with d.libraries.load(str(library),link=True)as (fr,to):
  to.collections=[c for c in fr.collections if c.startswith(code+'  ') and not c.startswith(code+'  |')]
 col,=to.collections
 ctx.scene.collection.children.link(col);ctx.view_layer.update()
 origin=list(col['原位置 XYZ'])
 dg=ctx.evaluated_depsgraph_get()
 rows=[];materials={};prim=[];running=0;positions=[];alltri=[];counts=[]
 def take(o,matrix,name,tree=False):
  nonlocal running
  me=o.data
  if not me.vertices or not me.polygons:return
  me.calc_loop_triangles()
  mm=np.asarray(matrix,dtype=np.float64)
  xyz=field(me.vertices,'co','f',3).reshape(-1,3)
  pos=(xyz@mm[:3,:3].T+mm[:3,3])[:,[1,2,0]].astype('<f4',order='C')
  tri=field(me.loop_triangles,'vertices','i',3).reshape(-1,3)
  if np.linalg.det(mm[:3,:3])<0.:tri=tri[:,[0,2,1]]
  mid=field(me.loop_triangles,'material_index','i')
  slots=[slot.material for slot in o.material_slots]or [None]
  # Keep winding, material slots and the component names, including raised lettering.
  draws=[]
  for v in np.unique(mid):
   material=slots[int(v)]
   label=material.name if material else '原作 · 默认'
   if label not in materials:materials[label]=describe(material)
   draws.append((list(materials).index(label),tri[mid==v].copy()))
  assert len(pos) and np.isfinite(pos).all() and len(tri)==sum(len(a)for _,a in draws)
  rows.append((name,running,len(pos),draws,tree))
  running+=len(pos);positions.append(pos);alltri.append(tri+(running-len(pos)))
 for ob in sorted(col.all_objects,key=lambda o:o.name):
  if ob.hide_render or ob.type!='MESH':continue
  e=ob.evaluated_get(dg);take(e,e.matrix_world,e.name)
 # H01 instanced foliage uses its viewport model. The clock, edges, bridge, railings,
 # basins and other in-place architecture retain the native meshes.
 for inst in dg.object_instances:
  if inst.is_instance and inst.parent is not None and inst.object.type=='MESH' and not inst.parent.hide_render:
   take(inst.object,inst.matrix_world.copy(),inst.parent.name,True)
 return col.name,origin,rows,list(materials.values()),np.vstack(positions),np.vstack(alltri).astype('<i4')
def encode(code):
 start=time.perf_counter()
 title,origin,rows,materials,pos,tri=gather(code)
 cache='detail_'+code
 geom=(pos,tri,np.full(pos.shape,255,dtype='u1'))
 glbfinish.shade(cache,geom,{},{});color=glbfinish.read(cache,geom)
 c=0.87*color[:,0].astype('f')+255*.13
 rgba=np.full((len(pos),4),255,dtype='u1');rgba[:,:3]=np.rint(c[:,None]).astype('u1')
 data=bytearray();acc=[];views=[];nodes=[];meshes=[]
 def attach(arr,kind,typ,target,norm=False,span=False):
  off=len(data)
  data.extend(arr.tobytes(order='C'))
  views.append(dict(buffer=0,byteOffset=off,byteLength=arr.nbytes,target=target))
  data.extend(bytes((-len(data))%4))
  item=dict(bufferView=len(views)-1,componentType=typ,count=len(arr),type=kind)
  if norm:item['normalized']=True
  if span:item.update(min=arr.min(axis=0).tolist(),max=arr.max(axis=0).tolist())
  acc.append(item)
  return len(acc)-1
 # The root is the assembly origin. The transformation back into the campus
 # is metadata only, so importing an individual GLB places it near the origin.
 nodes.append(dict(name=title,children=[],extras=dict(code=code,originBlender=origin,originGltf=[origin[1],origin[2],origin[0]],units='m')))
 for name,off,n,prims,tree in rows:
  attrs={'POSITION':attach(pos[off:off+n],'VEC3',5126,34962,span=True),'COLOR_0':attach(rgba[off:off+n],'VEC4',5121,34962,norm=True)}
  faces=[]
  for mat,t in prims:
   idx=attach(t.astype('<u2' if n<65535 else '<u4',copy=False).ravel(),'SCALAR',5123 if n<65535 else 5125,34963)
   faces.append(dict(attributes=attrs,indices=idx,material=mat))
  nodes[0]['children'].append(len(nodes))
  nodes.append(dict(name=name,mesh=len(meshes),extras=dict(foliage=tree)))
  meshes.append(dict(name=name,primitives=faces))
 gltf=dict(asset=dict(version='2.0',generator='STDU campus · landmark collections'),scene=0,scenes=[dict(name=title,nodes=[0])],nodes=nodes,materials=materials,meshes=meshes,buffers=[dict(byteLength=len(data))],bufferViews=views,accessors=acc)
 head=json.dumps(gltf,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf8')
 head+=b' '*((-len(head))%4)
 glb=struct.pack('<4sIIII',b'glTF',2,28+len(head)+len(data),len(head),0x4e4f534a)+head+struct.pack('<II',len(data),0x004e4942)+data
 assert len(glb)%4==0
 filename=code+'_'+title.split('  ')[1].split(' ·')[0]+'.glb'
 (dest/filename).write_bytes(glb)
 zipped=base64.b64encode(gzip.compress(glb,compresslevel=6,mtime=0)).decode('ascii')
 tag='window.__STDU_DETAIL__=window.__STDU_DETAIL__||{};window.__STDU_DETAIL__['+json.dumps(code)+']="'+zipped+'";\n'
 (media/(code+'.js')).write_text(tag,encoding='utf8')
 report=dict(code=code,name=title,filename=filename,origin=origin,objects=len(rows),instances=sum(1 for row in rows if row[-1]),vertices=len(pos),triangles=len(tri),primitives=sum(len(m['primitives'])for m in meshes),materials=len(materials),bbox=[pos.min(axis=0).tolist(),pos.max(axis=0).tolist()],bytes=len(glb),sha256=hashlib.sha256(glb).hexdigest())
 (reports/(code+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1),'utf8')
 log(code,filename,len(rows),'meshes',len(pos),'v',len(tri),'t',len(glb),'bytes',len(zipped),'pack',round(time.perf_counter()-start,2),'s')
for key in args[1:]or order:
 assert key in order;encode(key)

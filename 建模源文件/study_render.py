"""Read back or render a frame range of the light native diorama.
Blender with -- check | preview 864 486 3 all | film 2560 1440 16 1 720.
"""
import bpy as b
from pathlib import Path
import os,sys,time,struct,json,math
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from studyplan import *
a=sys.argv[sys.argv.index('--')+1:]
mode=a[0]
d=b.data;s=b.context.scene;camera=s.camera
assert s.name.startswith('从线稿到校园') and len(d.scenes)==1 and len(s.timeline_markers)==len(TITLES)
assert s.frame_end==END and s.render.fps==FPS and s.frame_start==1
assert not d.libraries and not list(b.utils.blend_paths(absolute=True,packed=False))
lineobjs=[o for o in s.objects if o.type=='CURVE']
objs=[o for o in s.objects if '编号'in o]
assert len(set(o['编号']for o in objs))==103
tris=sum(len(o.data.polygons)for o in objs);assert tris==s['校园原始面数']
assert all(o.data.color_attributes.get('色彩')for o in objs)
assert sum(len(o.data.splines)for o in lineobjs)==s['线稿原始笔画数']
def verify():
 errors=[]
 plate=next(c for c in d.collections if c.name.startswith('12  展台'))
 tags=[o for o in plate.objects if o.type=='MESH']
 assert len(tags)==5 and not [o for o in s.objects if o.type=='FONT']
 summary={'parts':len(objs),'lines':len(lineobjs),'triangles':tris,'camera':{},'frames':END,'dependencies':list(d.libraries.keys())}
 s.frame_set(END);b.context.view_layer.update()
 assert all(c.hide_render and c.hide_viewport for c in lineobjs)
 assert all(abs(o.delta_location.z)<.0001 and not o.hide_render and not o.hide_viewport for o in objs)
 for o in objs:
  me=o.data;v=np.empty(len(me.vertices)*3,dtype='f');me.vertices.foreach_get('co',v)
  assert np.isfinite(v).all() and not me.validate(verbose=False)
  q=np.empty(len(me.vertices)*4,dtype='f')
  me.color_attributes['色彩'].data.foreach_get('color',q)
  assert np.isfinite(q).all()and 0<=q.min()<=q.max()<=1.0
  assert q.reshape(-1,4)[:,:3].mean()>.001,o.name
 s.frame_set(1);b.context.view_layer.update()
 assert all(o.hide_render for o in objs if '入场帧'in o)
 assert all(not o.hide_render for o in lineobjs)
 assert max(o.data.bevel_factor_end for o in lineobjs)<.05
 s.frame_set(f(2.88));b.context.view_layer.update()
 assert min(o.data.bevel_factor_end for o in lineobjs)>.97
 lastz={}
 for j,eye,target,width in poses():
  s.frame_set(j)
  assert (camera.location-Vector(eye)).length<.002 and abs(camera.data.ortho_scale-width)<.002
  for o in objs:
   if '入场帧' not in o:continue
   if j>=o['入场帧']:
    assert not o.hide_render and o.delta_location.z>=lastz.get(o.name,-300)-.0001
    if j>=o['就位帧']:assert abs(o.delta_location.z)<.00001
    lastz[o.name]=o.delta_location.z
  if j%3==1 or j==END:
   for part in tags:
    if part.hide_render:continue
    pts=[part.matrix_world@Vector(p) for p in part.bound_box]
    if max(p.z for p in pts)<-9.273:continue
    q=np.asarray([world_to_camera_view(s,camera,p) for p in pts])
    assert q[:,:2].min()>.007 and q[:,:2].max()<.994,(j,part.name,q[:,:2].min(),q[:,:2].max())
    assert min(p.y for p in pts)>664 and min(p.x for p in pts)>-135
  if j%12==0 or j==1:
   ring=[(-317,329),(662.8,329),(987.173,-374.3),(-77.8,-374.3),(987.173,-139),(-240,-196.5)]
   q=np.asarray([world_to_camera_view(s,camera,Vector((south,east,0)))for east,south in ring])
   bounds=list(map(float,[*q.min(0)[:2],*q.max(0)[:2]]))
   summary['camera'][str(j)]=bounds
   if j in (1,END):assert min(bounds[:2])>0.003 and max(bounds[2:])<.998,(j,bounds)
 (root/'工作'/'核验'/'线稿生长核验.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),'utf8')
 print('PASS',len(objs),'animated and fixed mesh groups',len(lineobjs),'curves',tris,'triangles',END,'poses',summary['camera']['720'])
def render():
 W,H,SS=map(int,a[1:4])
 shots=[1,18,32,53,70,83,94,105,131,158,171,186,202,230,252,272,296,321,346,371,389,411,444,468,503,536,557,589,620,646,680,720]
 preview=mode=='preview' or mode=='test'
 base=root/'工作'/('线稿样图'if preview else '线稿序列')
 base.mkdir(parents=True,exist_ok=True)
 if preview:
  if 'all'not in a:shots=[int(x)for x in a[4:]]
 else:shots=range(int(a[4]),int(a[5])+1)
 s.cycles.device='CPU'
 if mode!='preview':
  try:
   prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
   for dev in prefs.devices:dev.use=dev.type=='OPTIX'
   s.cycles.device='GPU'if any(dev.use for dev in prefs.devices)else 'CPU'
  except Exception:pass
 s.render.threads_mode='FIXED';s.render.threads=3 if mode=='preview'else 9
 s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100
 s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=15
 s.render.use_persistent_data=True;s.cycles.samples=SS;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=SS>=8
 s.cycles.seed=2154;s.cycles.use_animated_seed=False
 if mode=='preview':
  try:s.cycles.denoising_use_gpu=False
  except Exception:pass
 print('study',mode,s.cycles.device,W,H,SS,'render',len(shots),flush=True)
 def valid(path):
  if not path.exists()or path.stat().st_size<10000:return False
  with path.open('rb')as fp:
   fp.seek(16);dim=struct.unpack('>II',fp.read(8))
   fp.seek(-8,2);return dim==(W,H)and fp.read(4)==b'IEND'
 for j in shots:
  dest=base/('D%04d.png'%j)
  if not preview and valid(dest):continue
  start=time.perf_counter()
  s.frame_set(j);b.context.view_layer.update()
  tmp=base/('build_%04d.png'%j)
  s.render.filepath=str(tmp)
  b.ops.render.render(write_still=True)
  assert valid(tmp),tmp
  os.replace(tmp,dest)
  elapsed=round(time.perf_counter()-start,3)
  print('OK',j,elapsed,dest.stat().st_size,time.strftime('%d %H:%M:%S'),flush=True)
  with (base/'time.tsv').open('a',encoding='utf8')as f1:print(j,W,H,SS,elapsed,time.strftime('%Y-%m-%d %H:%M:%S'),sep='\t',file=f1)
if mode=='check':verify()
else:render()

"""Render one calibrated camera group in a single non-destructive Blender process.
blender -b <native> -P album.py -- core 4800 2880 32 P01 P02
"""
import bpy as b
from pathlib import Path
import time,sys,os,gc
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from shots import shots
args=sys.argv[sys.argv.index('--')+1:]
tag=args[0];w,h,n=[int(i)for i in args[1:4]]
names={name.split()[0]:name for name,*_ in shots}
output_names={'second':'复核城市原图','north_preview':'新馆试景','center':'融创重制原图','draft':'新馆校准','rev':'镜位修订原图','rev_draft':'镜位修订试图'}
out=root/'工作'/('旧馆对照原图' if tag=='old' and os.getenv('STDU_ATLAS')=='center' else '旧馆试景' if tag=='old' else output_names.get(os.getenv('STDU_ATLAS'),'高清原图'))
out.mkdir(exist_ok=True,parents=True)
allcodes=set(names)
core={'P01','P02','P17'}
east={'P70','P74','P75','P76'}
groups={'core':core,'ext':east,'city':allcodes-core-east,'old':{'P98','P32','P31'}}
keys=sorted(groups[tag],key=lambda k:int(k[1:]))if args[4:]==['all'] else args[4:]
assert all(k in names for k in keys)
prefix={'core':'石家庄','ext':'扩展','city':'漫游','old':'旧馆对照'}[tag]
scene=next(s for s in b.data.scenes if s.name.startswith(prefix))
b.context.window.scene=scene
for sc in list(b.data.scenes):
 if sc!=scene:b.data.scenes.remove(sc)
b.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True);gc.collect()
scene.frame_set(1)
try:
 prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='OPTIX'
 if any(dev.use for dev in prefs.devices):scene.cycles.device='GPU'
 else:scene.cycles.device='CPU'
except Exception as e:print('device',e,flush=True)
scene.cycles.samples=n;scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=True
scene.cycles.adaptive_min_samples=6 if n>=20 else 4;scene.cycles.adaptive_threshold=.024 if n>=24 else .039
scene.cycles.use_animated_seed=False;scene.cycles.seed=1950
scene.render.resolution_x=w;scene.render.resolution_y=h;scene.render.resolution_percentage=100
scene.render.use_persistent_data=True;scene.render.use_sequencer=False;scene.render.film_transparent=False
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.compression=23
scene.render.use_border=False;scene.render.use_motion_blur=False
scene.cycles.use_auto_tile=True;scene.cycles.tile_size=1664 if w>2600 else 2432
print('Start',scene.name,w,h,n,scene.cycles.device,len(keys),flush=True)
def good(file):
 if not file.is_file():return False
 with file.open('rb')as f:
  f.seek(16);W=int.from_bytes(f.read(4),'big');H=int.from_bytes(f.read(4),'big')
  if W<w or H<h:return False
  f.seek(-8,2);return f.read(4)==b'IEND'
# A private camera enables Cycles to reuse the same acceleration structure.
ca=b.data.cameras.new('临时 · 图册');cam=b.data.objects.new('临时 · 图册',ca)
scene.collection.objects.link(cam);scene.camera=cam;ca.clip_end=5600;ca.sensor_width=36;ca.sensor_fit='HORIZONTAL'
for key in keys:
 dest=out/(key+'.png')
 if good(dest):continue
 ref=b.data.objects[names[key]];ca.type=ref.data.type;ca.clip_start=ref.data.clip_start;ca.lens=ref.data.lens
 if ca.type=='ORTHO':ca.ortho_scale=ref.data.ortho_scale
 cam.matrix_world=ref.matrix_world.copy()
 scene.render.filepath=str(dest)
 start=time.perf_counter();b.context.view_layer.update()
 b.ops.render.render(write_still=True)
 assert good(dest)
 dt=round(time.perf_counter()-start,3)
 print('ALBUM',key,w,h,n,dt,'s',dest.stat().st_size,time.strftime('%d %H:%M:%S'),flush=True)
 with (out/'time.tsv').open('a',encoding='utf8')as f:print(key,w,h,n,dt,time.strftime('%d %H:%M:%S'),sep='\t',file=f)

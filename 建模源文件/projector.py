"""Blender batch renderer, restartable. With no final movie scene, draft it in memory.
Examples for CLI after --
proof 928 522 4 T01 T12
film 1920 1080 16 001 120
"""
import bpy as b,sys,time,os,gc,struct
from pathlib import Path
from mathutils import Vector
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from filmplan import PLAN,LAST,FPS,frames,cinematic
from filmsetup import setup,xy
args=sys.argv[sys.argv.index('--')+1:]
mode=args[0];w,h,ss=map(int,args[1:4]);opts=args[4:]
fast='wb'in opts
opts=[t for t in opts if t!='wb']
city=next(s for s in b.data.scenes if s.name.startswith('漫游'))
film=next((s for s in b.data.scenes if s.name.startswith('放映')),None)
if not film:film=setup(city)
b.context.window.scene=scene=film
if mode=='film':
 for sc in list(b.data.scenes):
  if sc!=film:b.data.scenes.remove(sc)
 b.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True);gc.collect()
scene.frame_set(1)
folder=root/'工作'/('影片序列' if mode=='film'else '试映'if mode=='proof'else '影片测速')
folder.mkdir(exist_ok=True,parents=True)
def prepare():
 try:
  prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
  for dev in prefs.devices:dev.use=dev.type=='OPTIX'
  scene.cycles.device='GPU'if any(dev.use for dev in prefs.devices)else 'CPU'
 except Exception as e:print('device',e)
 scene.cycles.samples=ss;scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=ss>=12
 scene.cycles.adaptive_min_samples=6 if ss>=20 else 5;scene.cycles.adaptive_threshold=.036 if ss>=20 else .043
 scene.cycles.use_auto_tile=True;scene.cycles.tile_size=3072 if w<=2760 else 1816
 scene.render.use_motion_blur=False
 scene.render.use_border=False
 scene.cycles.max_bounces=4;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=2
 scene.cycles.use_animated_seed=False;scene.cycles.seed=318
 scene.render.resolution_x=w;scene.render.resolution_y=h;scene.render.resolution_percentage=100
 scene.render.use_persistent_data=True;scene.render.use_sequencer=False
 scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.compression=12
 print('device',scene.cycles.device,w,h,ss,'fps',scene.render.fps,'frames',scene.frame_end,flush=True)
 if fast:
  scene.render.engine='BLENDER_WORKBENCH';scene.display.shading.light='STUDIO';scene.display.shading.studio_light='paint.sl'
  scene.display.shading.show_object_outline=False;scene.display.shading.color_type='MATERIAL';scene.display.shading.show_shadows=False
  scene.display.shading.show_cavity=False;scene.display.render_aa='FXAA';scene.view_settings.view_transform='Standard';scene.view_settings.look='None'
  for o in b.data.objects:
   if o.type=='MESH'and o.name.startswith(('X','Q')):
    if '视口'in o.name:o.hide_render=False
    if '渲染'in o.name:o.hide_render=True
prepare()
def valid(dest):
 if not dest.is_file()or dest.stat().st_size<65000:return False
 try:
  with dest.open('rb')as fp:
   fp.seek(16)
   if struct.unpack('>II',fp.read(8))!=(w,h):return False
   fp.seek(-8,2);return fp.read(4)==b'IEND'
 except (OSError,struct.error):return False
def frame(fr,name):
 dest=folder/(name+'.png')
 if mode=='film' and valid(dest):return
 start=time.perf_counter()
 scene.frame_set(fr)
 b.context.view_layer.update()
 key,(p,t,l)=cinematic(fr);cam=scene.camera
 assert (xy(p)-cam.location).length<.35,(key,fr,cam.location,xy(p))
 assert abs(cam.data.lens-l)<.01,(key,fr,cam.data.lens,l)
 assert (xy(t)-xy(p)).normalized().dot(cam.rotation_quaternion@Vector((0,0,-1)))>.9999,(key,fr,cam.rotation_quaternion)
 tmp=dest.with_name('pending_'+dest.name) if mode=='film'else dest
 scene.render.filepath=str(tmp)
 b.ops.render.render(write_still=True)
 if mode=='film':
  assert valid(tmp),tmp
  os.replace(tmp,dest)
 assert dest.is_file()and dest.stat().st_size>4000,dest
 dt=round(time.perf_counter()-start,3)
 print('OK',name,fr,key,dt,'s',time.strftime('%Y-%m-%d %H:%M:%S'),flush=True)
 with (folder/'time.tsv').open('a',encoding='utf8')as out:print(name,fr,key,dt,time.strftime('%Y-%m-%d %H:%M:%S'),w,h,ss,sep='\t',file=out)
if mode=='proof':
 for k in opts or PLAN:
  if k=='wb':continue
  p=PLAN[k[:3]]
  for step in (k[3:] or '024'):
   t=int(step)/4
   frame(round((1-t)*p['start']+t*p['end']),k[:3]+step)
else:
 for j in range(int(opts[0]),int(opts[1])+1):
  frame(j,str(j).zfill(5))

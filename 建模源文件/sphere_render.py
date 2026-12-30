"""Cycles equirectangular images and position checks. Does not save or change the master.
blender -b <campus> -P sphere_render.py -- check
blender -b <campus> -P sphere_render.py -- pilot 1792 8 all
blender -b <campus> -P sphere_render.py -- full 6144 32 V01 V02
"""
import bpy as b,sys,time,os,json,struct,math,gc
from pathlib import Path
from mathutils import Vector
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from spheres import stations
from math import cos,sin,pi,radians
args=sys.argv[sys.argv.index('--')+1:];mode=args[0]
assert mode in ('check','pilot','full','test')
is_check=mode=='check'
scene=next(s for s in b.data.scenes if s.name.startswith('漫游'))
b.context.window.scene=scene
for sc in list(b.data.scenes):
 if sc!=scene:b.data.scenes.remove(sc)
b.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True);gc.collect()
scene.frame_set(1)
def point(s):
 e,s,h=s['eye'];return Vector((s,e,h))
def axis(s):
 az=radians(s['angle'])
 return Vector((-cos(az),sin(az),0.))
def inspect():
 dg=b.context.evaluated_depsgraph_get()
 record=[]
 for s in stations:
  o=point(s);front=axis(s);eye=o.copy();pitch=radians(s['tilt']);front=front*cos(pitch)+Vector((0,0,sin(pitch)))
  def cast(d,r):
   hit,loc,n,index,obj,m=scene.ray_cast(dg,eye,d,distance=r)
   return [round((loc-eye).length,3),obj.name]if hit else None
  ground=cast(Vector((0,0,-1)),200.)
  initial=cast(front,500.)
  obstacles=[]
  for a in (-.61,0.,.61):
   for i in range(16):
    t=i*pi/8;d=Vector((-cos(t)*cos(a),sin(t)*cos(a),sin(a)))
    obj=cast(d,1.51)
    if obj:obstacles.append(obj)
  proximity=min(obstacles) if obstacles else None
  row=dict(id=s['id'],name=s['title'],eye=list(o),below=ground,front=initial,nearest=proximity)
  record.append(row)
  condition=bool(proximity or (initial and initial[0]<2.1)or not ground or ground[0]<1.22)
  print(s['id'],'!' if condition else ' ',s['title'],ground and ground[0],initial and initial[0],proximity,flush=True)
 check=root/'工作'/'核验';check.mkdir(parents=True,exist_ok=True)
 (check/'环景位置核验.json').write_text(json.dumps(record,ensure_ascii=False,indent=1),'utf8')
def render():
 w,n=map(int,args[1:3]);h=w//2
 assert w%2==0 and n>0
 sel=[s['id']for s in stations] if args[3:]==['all'] else args[3:]
 index={s['id']:s for s in stations}
 assert sel and len(set(sel))==len(sel)and set(sel)<=set(index)
 folder=root/'工作'/dict(pilot='环景试片',full='环景原图',test='环景校准')[mode];folder.mkdir(exist_ok=True,parents=True)
 try:
  prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
  for dev in prefs.devices:dev.use=dev.type=='OPTIX'
  scene.cycles.device='GPU'if any(dev.use for dev in prefs.devices)else 'CPU'
 except Exception as x:print(x,flush=True)
 scene.cycles.samples=n;scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=n>=12
 scene.cycles.adaptive_min_samples=6 if n>=20 else 4
 scene.cycles.adaptive_threshold=.027
 scene.cycles.use_animated_seed=False;scene.cycles.seed=1950
 scene.cycles.use_auto_tile=True;scene.cycles.tile_size=1536 if w>=3900 else 2100
 r=scene.render;r.use_persistent_data=True;r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=100
 r.use_sequencer=False;r.use_border=False;r.film_transparent=False;r.use_motion_blur=False
 r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.compression=18
 ca=b.data.cameras.new('全景 · 等距柱状');cam=b.data.objects.new('360° 环景相机',ca)
 scene.collection.objects.link(cam);scene.camera=cam
 ca.type='PANO';ca.panorama_type='EQUIRECTANGULAR'
 ca.clip_start=.081;ca.clip_end=5600.
 for a,x in [('longitude_min',-pi),('longitude_max',pi),('latitude_min',-pi/2),('latitude_max',pi/2)]:
  if hasattr(ca,a):setattr(ca,a,x)
 print('Start',mode,w,h,n,len(sel),scene.cycles.device,flush=True)
 def valid(f):
  if not f.is_file()or f.stat().st_size<60000:return False
  with f.open('rb')as fp:
   fp.seek(16)
   if struct.unpack('>II',fp.read(8))!=(w,h):return False
   fp.seek(-8,2);return fp.read(4)==b'IEND'
 for key in sel:
  s=index[key];dest=folder/(key+'.png')
  if valid(dest):continue
  cam.location=point(s);cam.rotation_euler=axis(s).to_track_quat('-Z','Y').to_euler()
  tmp=folder/('tmp_'+dest.name);r.filepath=str(tmp)
  t0=time.perf_counter();b.context.view_layer.update()
  b.ops.render.render(write_still=True)
  assert valid(tmp),tmp
  os.replace(tmp,dest);dt=round(time.perf_counter()-t0,3)
  stamp=time.strftime('%d %H:%M:%S')
  print('PANO',key,w,h,n,dt,'s',dest.stat().st_size,stamp,flush=True)
  with (folder/'time.tsv').open('a',encoding='utf8')as f:print(key,w,h,n,dt,stamp,sep='\t',file=f)
if is_check:inspect()
else:render()

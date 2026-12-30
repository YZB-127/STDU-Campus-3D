"""Render only, never resave. Run inside Blender with -- output_dir width height samples P01 ..."""
import bpy as b, sys,time,os,math
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:];scene=b.context.scene
if args[4:5]==['city']:
 scene=b.context.window.scene=next(s for s in b.data.scenes if s.name.startswith('漫游'));del args[4]
elif args[4:5] and args[4]!='live' and int(args[4][1:]) in [*range(69,77),109]:
 scene=b.context.window.scene=next(s for s in b.data.scenes if s.name.startswith('扩展'))
if args[4:5]==['live']:
 del args[4]
 sys.path.insert(0,str(Path(__file__).resolve().parent))
 from shots import shots
 world=lambda p:Vector((p[1],p[0],p[2]))
 for name,pos,look,lens,ort in shots:
  if not name.split()[0] in args[4:]:continue
  o=next(i for i in scene.objects if i.type=='CAMERA' and i.name.startswith(name.split()[0]+' '))
  o.location=world(pos);o.rotation_euler=(world(look)-world(pos)).to_track_quat('-Z','Y').to_euler()
  if pos[:2]==look[:2]:o.rotation_euler=(0,0,math.pi*.5)
  o.data.lens=lens
  if ort:o.data.ortho_scale=ort
folder=Path(args[0]).resolve();folder.mkdir(parents=True,exist_ok=True)
try:
 prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='OPTIX'
 if any(dev.use for dev in prefs.devices):scene.cycles.device='GPU'
except Exception as e:print('device',e)
print('render device',scene.cycles.device)
scene.cycles.samples=int(args[3]);scene.cycles.use_denoising=True;scene.cycles.use_adaptive_sampling=int(args[3])>=12
scene.render.resolution_x=int(args[1]);scene.render.resolution_y=int(args[2]);scene.render.resolution_percentage=100;scene.render.use_persistent_data=True
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.compression=32
for c in args[4:]:
 start=time.time()
 o=next(i for i in scene.objects if i.type=='CAMERA' and i.name.startswith(c+' '))
 scene.camera=o;scene.render.filepath=str(folder/(c+'.png'));b.ops.render.render(write_still=True)
 print(c,round(time.time()-start,2),'seconds',flush=True)

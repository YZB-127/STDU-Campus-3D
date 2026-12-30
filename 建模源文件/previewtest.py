"""Report viewport instancing and verify the stored screen layouts from the saved blend."""
import bpy as b,sys
from collections import Counter
from pathlib import Path
base=Path(__file__).resolve().parent.parent
scene=b.context.scene
def liststaff():
 print('saved',b.data.filepath,flush=True)
 print([(s.name,len(s.objects),s.camera.name,s.users)for s in b.data.scenes],flush=True)
 print([(s.name,ar.spaces.active.region_3d.view_perspective,ar.spaces.active.region_3d.view_distance,ar.spaces.active.clip_start,ar.spaces.active.clip_end)for s in b.data.screens for ar in s.areas if ar.type=='VIEW_3D' and s.name.startswith('Layout')])
 for sc in b.data.scenes:
  b.context.window.scene=sc
  b.context.view_layer.update()
  graph=b.context.evaluated_depsgraph_get()
  counts=Counter();counts0=Counter()
  for inst in graph.object_instances:
   obj=inst.object
   if obj.type!='MESH':continue
   if inst.is_instance:tag='PROXY'if '视口'in obj.name else 'FULL'if '渲染'in obj.name else 'etcInst'
   else:tag='scene'
   counts[tag]+=1;counts0[tag]+=len(obj.data.vertices)
  print('viewport review',sc.name,counts,counts0,flush=True)
  assert not counts['FULL'] and counts['PROXY']>=2671
 b.context.window.scene=scene
def fastview():
 import time
 scene.render.engine='BLENDER_WORKBENCH'
 scene.display.shading.light='STUDIO'
 scene.display.shading.color_type='MATERIAL'
 scene.display.shading.show_shadows=False
 scene.display.shading.show_object_outline=False
 scene.display.shading.studio_light='paint.sl'
 scene.view_settings.view_transform='Standard';scene.view_settings.look='None'
 scene.display.shading.show_cavity=True
 scene.display.shading.cavity_type='WORLD'
 scene.display.render_aa='FXAA'
 scene.render.resolution_x=1520;scene.render.resolution_y=912
 for o in b.data.objects:
  if o.type=='MESH' and o.name.startswith(('X','Q')):
   if '视口' in o.name:o.hide_render=False
   if '渲染'in o.name:o.hide_render=True
 for code in ('P01','P13','P05'):
  start=time.time()
  scene.camera=next(o for o in scene.objects if o.name.startswith(code+'  ')and o.type=='CAMERA')
  scene.render.image_settings.file_format='PNG';scene.render.filepath=str(base/'工作'/'核验'/('编辑示意_'+code+'.png'))
  b.ops.render.render(write_still=True)
  print(code,time.time()-start,flush=True)
liststaff()
if 'image' in sys.argv:fastview()

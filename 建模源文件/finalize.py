"""Pin relative paths on the approved native project, without changing geometry."""
from pathlib import Path
import bpy as b,sys
here=Path(__file__).resolve().parent;root=here.parent
out=(root/'成果'/'石家庄铁道大学_校本部.blend').resolve()
if '--' in sys.argv and sys.argv[-1]!='--':out=(root/sys.argv[-1]).resolve()
assert root in out.parents and out!=Path(b.data.filepath).resolve()
out.parent.mkdir(parents=True,exist_ok=True)
s=b.context.scene;assert s.name.startswith('石家庄')
for im in b.data.images:
 if im.packed_file:
  im.filepath_raw='//内嵌环境/'+im.name
  for packed in im.packed_files:
   try:packed.filepath=im.filepath_raw
   except Exception:pass
  assert im.packed_file
for scene in b.data.scenes:
 scene.cycles.device='GPU'
 scene.frame_set(1)
 scene.render.resolution_percentage=100
 if not scene.name.startswith('放映'):scene.render.use_persistent_data=False
scene=b.context.scene
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(out),check_existing=False,compress=True,relative_remap=False)
print('saved',out,out.stat().st_size)

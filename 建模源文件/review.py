"""Replay model cameras on any version of the campus without saving changes."""
from pathlib import Path
import bpy as b,sys,os
from mathutils import Vector
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from shots import shots
def pt(x):return Vector((x[1],x[0],x[2]))
argv=sys.argv[sys.argv.index('--')+1:]
folder=argv.pop(0)
sys.argv[sys.argv.index('--')+1:]=argv
sc=next(s for s in b.data.scenes if s.name.startswith('漫游'))
for nm,pos,look,lens,ort in shots:
 key=nm.split()[0]
 if key not in argv and 'all' not in argv:continue
 cam=b.data.objects.get(nm)
 if not cam:
  ca=b.data.cameras.new(nm)
  cam=b.data.objects.new(nm,ca)
  sc.collection.objects.link(cam)
 cam.location=pt(pos)
 cam.rotation_euler=(pt(look)-pt(pos)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=lens;cam.data.clip_start=.11;cam.data.clip_end=5600
b.context.view_layer.update()
os.environ['STDU_ATLAS']='review'
src=(here/'album.py').read_text('utf8').replace("output_names={","output_names={'review':folder,")
exec(compile(src,str(here/'album.py'),'exec'))

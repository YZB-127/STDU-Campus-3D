"""Read the original school's drawing without edits. Extract only the support outlines for clipping."""
import bpy,json
from pathlib import Path
from mathutils import Vector
res={}
for o in bpy.context.scene.objects:
 if o.type!='MESH' or o.hide_render or o.name.startswith('远景'):continue
 pts=[o.matrix_world@Vector(p)for p in o.bound_box]
 if min(p[2]for p in pts)>-1.11:continue
 faces=[]
 for p in o.data.polygons:
  v=[o.matrix_world@o.data.vertices[i].co for i in p.vertices]
  if max(q[2]for q in v)>-1.1:continue
  xy=[(round(q.y,4),round(q.x,4))for q in v]
  if abs(sum(x*b-a*y for (x,y),(a,b)in zip(xy,xy[1:]+xy[:1])))<.001:continue
  faces.append(xy)
 res[o.name]=faces
 print(o.name,len(faces))
Path(__file__).with_name('西区底界.json').write_text(json.dumps(res,ensure_ascii=False),'utf8')

import bpy as b
from mathutils import Vector
s=b.context.scene
for key in ['小汽车  | ','电动 ','园景  |  乔木','园景  |  灌木','园景  |  花丛','科技楼南路  |  沿街乔木','P  ·  双向路面','S  ·  高铁路基','T  ·  普铁路基']:
 pool=[o for o in s.objects if o.type=='MESH' and o.name.startswith(key) and not o.hide_render]
 print(key,len(pool),len(set(o.data for o in pool)))
 for o in pool[:2]:
  print(o.name,o.parent.name if o.parent else 'None','s/r/l',list(map(lambda q:[round(i,2)for i in q],[o.scale,o.rotation_euler,o.location,o.bound_box[0],o.bound_box[6]])),len(o.data.polygons),'mods',[(m.type)for m in o.modifiers])
  if key.startswith(('P ','S ','T ')):
   for p in sorted(o.data.polygons,key=lambda p:-p.area)[:6]:
    print('     ',p.material_index, o.data.materials[p.material_index].name, round(p.area),[[round(k,2)for k in (o.matrix_world@o.data.vertices[v].co)] for v in list(p.vertices)[:6]])

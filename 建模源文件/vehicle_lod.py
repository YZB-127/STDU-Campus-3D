"""Linked, editable bicycle families. The inherited source file is read-only.
Each parked vehicle is selectable in the saved project, with its source name,
placement and paint. A compact representation is drawn in the editor only."""
import bpy as b
import numpy as np
from mathutils import Matrix
def make(bikes,scene,info):
 # Work once per wheel/basket configuration, not once per parked vehicle.
 tmp=b.data.collections.new('临时 · 电动车简化');scene.collection.children.link(tmp)
 sm={}
 for ob in bikes:
  key=ob.data
  if key in sm:continue
  assert not ob.modifiers and not ob.animation_data
  stub=b.data.objects.new('临时 · '+key.name,key);tmp.objects.link(stub)
  dec=stub.modifiers.new('视口预备','DECIMATE');dec.ratio=.0512;dec.use_collapse_triangulate=True
  sm[key]=stub
 b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
 proxies={}
 for key,o in sm.items():
  q=b.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg)
  q.name='骑行 · 简模  |  '+key.name.split('|')[-1].strip()
  if q.validate():q.update()
  assert len(q.vertices)<.33*len(key.vertices)
  proxies[key]=q
 b.data.batch_remove(list(sm.values())+[tmp])
 groups={}
 for o in bikes:
  base=o.data
  tag=(base,tuple(s.material for s in o.material_slots))
  if tag not in groups:
   n='Q%03d  |  '%(len(groups)+1)+base.name.split('|')[-1].strip()+' · '+o.name.split('·')[-1].strip()
   groups[tag]=c=b.data.collections.new(n)
   for i in range(2):
    p=o.copy();p.parent=None;p.matrix_parent_inverse=Matrix.Identity(4)
    p.location=(0,0,0);p.rotation_mode='XYZ';p.rotation_euler=(0,0,0);p.scale=(1,1,1)
    p.hide_viewport=not i;p.hide_render=bool(i);p.hide_select=False
    p.name=n+(' · 视口' if i else ' · 渲染')
    if i:
     p.data=proxies[base]
     for sl,slot in zip(p.material_slots,o.material_slots):
      if slot.link=='OBJECT':sl.link='OBJECT';sl.material=slot.material
    c.objects.link(p)
  nm=o.name;o.name='临时 · 待释放'
  inst=b.data.objects.new(nm,None);inst.instance_type='COLLECTION';inst.instance_collection=groups[tag];inst.empty_display_size=.087
  inst.parent=o.parent;inst.matrix_parent_inverse=o.matrix_parent_inverse.copy();inst.matrix_basis=o.matrix_basis.copy()
  inst.hide_render=o.hide_render;inst.hide_viewport=o.hide_viewport
  for oldgroup in o.users_collection:oldgroup.objects.link(inst)
  for tag0 in o.keys():
   try:inst[tag0]=o[tag0]
   except TypeError:pass
 b.data.batch_remove(bikes)
 info('bike display meshes',len(groups),'families',len(proxies),'types',sum(len(q.vertices)for q in proxies.values()),'verts /',sum(len(q.vertices)for q in proxies),'full')

"""Match atmospheric perspective on off-site rail lines, streets and planting to skyline materials.
Only the S collection is affected. Tree geometry remains data-linked to campus sources.
"""
from pathlib import Path
import bpy as b,sys
def boundary():
 # Smoothly grow atmospheric distance across the external continuation of the road and rail.
 # Geometry node Position is world space. XY follows (south, east).
 group=b.data.node_groups.new('空气透视  ·  距离校园模型边沿','ShaderNodeTree')
 group.interface.new_socket(name='背景权重',in_out='OUTPUT',socket_type='NodeSocketFloat')
 n=group.nodes;link=group.links.new
 geo=n.new('ShaderNodeNewGeometry');geo.location=(-1120,270)
 def arm(x,y,offset,z):
  a=n.new('ShaderNodeVectorMath');a.location=(-896,z);a.operation='DOT_PRODUCT'
  link(geo.outputs['Position'],a.inputs[0]);a.inputs[1].default_value=(x,y,0.)
  m=n.new('ShaderNodeMath');m.operation='ADD';m.location=(-663,z)
  link(a.outputs['Value'],m.inputs[0]);m.inputs[1].default_value=offset
  return m.outputs[0]
 def combine(a,b,x,y,fn='MAXIMUM'):
  c=n.new('ShaderNodeMath');c.operation=fn;c.location=(x,y)
  link(a,c.inputs[0]);link(b,c.inputs[1]);return c.outputs[0]
 def side(edges,y):
  v=[arm(*a,y-208*i)for i,a in enumerate(edges)]
  p=combine(v[0],v[1],-457,y-108);q=combine(v[2],v[3],-457,y-524)
  return combine(p,q,-259,y-294)
 south=side([(-1,0,-196.5),(1,0,-329.5),(0,1,-662.8),(-.14685,-1,-268.662)],944)
 east=side([(-1,0,-374.3),(1,0,138.82),(0,1,-987.173),(-.224804,-1,-161.944)],74)
 d=combine(south,east,-43,239,'MINIMUM')
 f=n.new('ShaderNodeMapRange');f.location=(150,234)
 f.interpolation_type='SMOOTHERSTEP';f.clamp=True;link(d,f.inputs[0])
 for j,value in enumerate([-.7,179.8,.108,1.],1):f.inputs[j].default_value=value
 outlet=n.new('NodeGroupOutput');outlet.location=(383,221)
 link(f.outputs[0],outlet.inputs[0])
 return group
def tune(mat,group):
 nodes=mat.node_tree.nodes
 for n in nodes:
  if n.type=='MAP_RANGE':
   angle=n.inputs[1].default_value<1
   vals=(.072,.416,1.,.119)if angle else(110.,1940.,.017,.971)
   for i,q in enumerate(vals,1):n.inputs[i].default_value=q
  if n.type=='EMISSION':
   n.inputs['Color'].default_value=(.738,.91,1.119,1.)
   n.inputs['Strength'].default_value=.876
 mix=next(m for m in nodes if m.type=='MIX_SHADER')
 first=mix.inputs[0].links[0].from_socket
 calc=nodes.new('ShaderNodeGroup');calc.node_tree=group;calc.location=(-189,584)
 weight=nodes.new('ShaderNodeMath');weight.operation='MULTIPLY';weight.location=(161,498)
 link=mat.node_tree.links.new
 link(calc.outputs[0],weight.inputs[0]);link(first,weight.inputs[1]);link(weight.outputs[0],mix.inputs[0])
def blend_surroundings(city):
 outer=next(k for k in city.collection.children if k.name.startswith('34  '))
 if outer.get('统一空气透视'):return
 old=[m for m in b.data.materials if m.name.startswith('本部 · 远景  |')]
 assert len(old)>12,len(old)
 group=boundary()
 for m in old:tune(m,group)
 ref=next(m for m in old if 'distantWall'in m.name)
 seen={};trees={}
 def medium(mat):
  if not mat or mat in old:return mat
  if mat in seen:return seen[mat]
  # Data outside the campus has separate shading, no changes to any on-campus material.
  q=ref.copy();seen[mat]=q;q.name='校外  ·  '+mat.name
  q.diffuse_color=mat.diffuse_color;q.metallic=mat.metallic;q.roughness=mat.roughness
  dst=next(n for n in q.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
  cur=next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)if mat.node_tree else None
  for prop,val in [('Base Color',mat.diffuse_color),('Metallic',mat.metallic),('Roughness',mat.roughness)]:
   dst.inputs[prop].default_value=cur.inputs[prop].default_value if cur is not None and not cur.inputs[prop].is_linked else val
  return q
 def local(o):
  if o.type!='MESH':return
  for slot in o.material_slots:
   src=slot.material;dst=medium(src)
   if dst==src:continue
   slot.link='OBJECT'
   slot.material=dst
  assert all(s.material is not None for s in o.material_slots),o.name
 for o in list(outer.all_objects):
  if o.instance_type=='COLLECTION' and o.instance_collection:
   src=o.instance_collection
   if src not in trees:
    dest=b.data.collections.new('城郊  ·  '+src.name)
    dest.instance_offset=src.instance_offset;trees[src]=dest
    assert not len(src.children),src.name
    for t in list(src.objects):
     q=t.copy();q.name='城郊  ·  '+t.name;dest.objects.link(q)
     if not q.hide_render:local(q)
   o.instance_collection=trees[src]
  elif o.type=='MESH':local(o)
 outer['统一空气透视']=True
 print('aerial',len(old),'existing',len(seen),'out-of-campus materials',len(trees),'tree types',flush=True)
if __name__=='__main__':
 city=next(s for s in b.data.scenes if s.name.startswith('漫游'))
 blend_surroundings(city)
 base=Path(__file__).resolve().parent.parent
 dest=base/'工作'/'空气透视.blend'
 assert dest.resolve()!=Path(b.data.filepath).resolve()
 b.context.preferences.filepaths.save_version=0
 b.context.view_layer.update()
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,check_existing=False,relative_remap=False)

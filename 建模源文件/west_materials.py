"""Read only the western collection datablocks. No insertion into the scene or rendering."""
from pathlib import Path
import bpy as b
import json,hashlib,sys
from mathutils import Vector,Color,Matrix,Euler,Quaternion
root=Path(__file__).resolve().parents[1];work=root/'工作'
(work/'核验').mkdir(exist_ok=True,parents=True)
args=sys.argv[sys.argv.index('--')+1:]
tag=args[0];assert tag in ('original','refined')
src=Path(args[1]).expanduser().resolve()
assert src.is_file()
b.ops.wm.read_factory_settings(use_empty=True)
with b.data.libraries.load(str(src),link=True) as (source,dst):
 dst.collections=[c for c in source.collections if c.startswith('20  西校门')]
col,=dst.collections
def digest(obj):
 return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def norm(v):
 if v is None:return None
 if isinstance(v,(str,int,float,bool)):return v
 if isinstance(v,(Vector,Color,Matrix,Euler,Quaternion)):return list(v)
 if isinstance(v,set):return sorted(v)
 if isinstance(v,b.types.ID):return [v.bl_rna.identifier,v.name]
 try:return [norm(x)for x in v]
 except:return v.__class__.__name__
def selected(obj,keys):
 return {name:norm(getattr(obj,name))for name in keys if hasattr(obj,name)}
def plugs(io):
 return [(sock.identifier,sock.type,sock.enabled,getattr(sock,'hide_value',False),norm(getattr(sock,'default_value',None)))for sock in io]
def graph(nt):
 if nt is None:return None
 nodes={}
 for n in nt.nodes:
  item=selected(n,['bl_idname','type','mute','operation','clamp_type','blend_type','attribute_name','attribute_type','uv_map','space','normalize','data_type','clamp_factor','invert','target','transform_space','direction_type','vector_type','distribution','subsurface_method','gradient_type','noise_dimensions','noise_type','musgrave_dimensions','wave_type','wave_profile','bands_direction','rings_direction','voronoi_dimensions','distance','feature','interpolation','projection','extension','object','from_instancer','image','is_active_output','is_active_preview'])
  item['inputs']=plugs(n.inputs);item['outputs']=plugs(n.outputs)
  if hasattr(n,'color_ramp'):
   ramp=n.color_ramp
   item['ramp']=[ramp.color_mode,ramp.interpolation,ramp.hue_interpolation,[(e.position,list(e.color))for e in ramp.elements]]
  if hasattr(n,'node_tree') and n.node_tree:item['group']=graph(n.node_tree)
  nodes[n.name]=item
 links=sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier,l.is_muted)for l in nt.links)
 return dict(nodes=nodes,links=links)
mats={m.name:m for o in col.all_objects for slot in o.material_slots if (m:=slot.material)}
objects={o.name:[[s.link,s.material.name if s.material else None]for s in o.material_slots]for o in col.all_objects}
signatures={}
for n,m in mats.items():
 item=selected(m,['diffuse_color','specular_color','specular_intensity','metallic','roughness','use_backface_culling','use_backface_culling_shadow','use_backface_culling_lightprobe_volume','surface_render_method','use_transparency_overlap','use_transparent_shadow','displacement_method','pass_index','alpha_threshold','use_raytrace_refraction','thickness_mode'])
 item['tree']=graph(m.node_tree)
 signatures[n]=digest(item)
doc=dict(objects=objects,materials=signatures,counts=[len(objects),len(mats),sum(len(m.node_tree.nodes)for m in mats.values() if m.node_tree)])
print('CHECK',tag,doc['counts'],digest(objects),digest(signatures),flush=True)
result=work/'核验'/('西区材质_'+tag+'.json')
result.write_text(json.dumps(doc,ensure_ascii=False,sort_keys=True,indent=1),'utf8')
if tag=='refined':
 before=json.loads((work/'核验'/'西区材质_original.json').read_text('utf8'))
 for name in ('objects','materials'):
  diff=[k for k in set(doc[name])|set(before[name]) if doc[name].get(k)!=before[name].get(k)]
  print('DIFF',name,len(diff),sorted(diff)[:6],flush=True)
 assert before==doc
 print('PASS',flush=True)

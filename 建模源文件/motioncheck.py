"""Offline QA of the saved terrain, take sweep and foot contact.
Speed up broad queries with each object's display bounds; cache trees per datablock."""
import sys,math,json,time,bpy as b,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from pathlib import Path
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from filmplan import *
from filmsetup import xy
from casting import PATHS
from collections import Counter,defaultdict
film=b.context.window.scene=next(s for s in b.data.scenes if s.name.startswith('放映'));film.frame_set(1)
sample=time.perf_counter()
dg=b.context.evaluated_depsgraph_get()
cache={}
boxes=[];objects=[]
arr=[]
for item in dg.object_instances:
 ob=item.object
 if ob.type!='MESH' or not item.show_self:continue
 if ob.name.startswith('Q'):continue
 mat=item.matrix_world.copy();key=ob.data.as_pointer()
 if key not in cache:
  cache[key]=np.array(ob.bound_box).T
 v=np.asarray(mat)[:3,:3]@cache[key]+np.asarray(mat)[:3,3:]
 low=v.min(1);high=v.max(1);boxes.append((low,high));objects.append((ob.name,ob.data,mat.inverted_safe(),key))
boxes=np.array(boxes)
print(len(boxes),'objects',len(cache),'meshes',round(time.perf_counter()-sample,2),flush=True)
lo,hi=boxes[:,0],boxes[:,1]
bvh={}
def query(p,r,d,limit,ix):
 result=(None,0,limit)
 for ind in ix:
  nm,me,m,k=objects[ind]
  if k not in bvh:bvh[k]=BVHTree.FromPolygons([tuple(v.co)for v in me.vertices],[tuple(f.vertices)for f in me.polygons])
  tree=bvh[k];v=m.to_3x3()@d;scale=v.length
  if scale<.001:continue
  loc,normal,t,d0=tree.ray_cast(m@p,v.normalized(),scale*result[2])
  if loc is not None:result=(nm,t,d0/scale)
 return result
def crop(p,q,margin=.0):
 return np.nonzero(np.all((lo<=np.maximum(p,q)+margin)&(hi>=np.minimum(p,q)-margin),axis=1))[0]
down=Vector((0.,0.,-1.))
# Check the 128 cameras as well as every shot, including intermediate poses.
bad=[];stat=[]
for key,v in PLAN.items():
 distances=[]
 for fr,(p,t,l)in frames(key,3):
  eye=xy(p);u=(xy(t)-eye).normalized();d=min(2.3,(xy(t)-eye).length*.245)
  hit,_,dist=query(eye,0,u,d,crop(eye,eye+u*d,.15))
  if hit:distances.append((fr,round(dist,4),hit))
 if distances:bad.append((key,len(distances),distances[:3]))
for o in film.objects:
 if o.type!='CAMERA' or not o.name.startswith('P'):continue
 eye=o.matrix_world.translation;u=o.matrix_world.to_quaternion()@down
 d=1.11;hit,_,dist=query(eye,0,u,d,crop(eye,eye+u*d,.01))
 if hit:stat.append((o.name,hit,round(dist,2)))
print('camera',bad,'still',stat,flush=True)
report={}
for idx,lines in PATHS.items():
 key='T%02d'%idx;cut=PLAN[key]
 for j,(kind,x,y,z,angle)in enumerate(lines):
  ob=next(o for o in film.objects if o.name.startswith(key+' 行人 %02d'%(j+1)))
  from bpy_extras import anim_utils
  slot=ob.animation_data.action_slot;act=ob.animation_data.action
  fc=anim_utils.action_get_channelbag_for_slot(act,slot).fcurves
  curves=[f for f in fc if f.data_path=='location']
  assert len(curves)==3
  def at(fr):return Vector(tuple(c.evaluate(fr) for c in sorted(curves,key=lambda a:a.array_index)))
  if 'draft' in sys.argv:
   from math import radians
   data=next(c for c in b.data.collections if c.name.startswith('Y%02d '%kind));SPAN=1.266
   h,period=ob.scale.x,data['周期']
   def at(fr):
    dt=SPAN*h*(fr-(cut['start']+cut['end'])*.5)/period
    return Vector((y+dt*sin(radians(angle)),x+dt*cos(radians(angle)),z))
  ix=crop(at(cut['start'])-.7*down,at(cut['end'])-.7*down,1.181)
  poses=[]
  lifts=[];collisions=[]
  for fr in np.linspace(cut['start'],cut['end'],35):
   pt=at(fr)
   top=pt-down*1.736
   sel=[i for i in ix if lo[i,0]-.241<=pt.x<=hi[i,0]+.241 and lo[i,1]-.241<=pt.y<=hi[i,1]+.241]
   hit,_,dist=query(top,0,down,2.725,sel)
   diff=round(1.736-dist,3)
   lifts.append(diff);poses.append([round(float(fr),3),round(pt.y,2),round(pt.x,2),round(pt.z,3),diff,hit])
   if diff>.149:collisions.append(hit)
  name=key+'.'+str(j+1);report[name]=poses
  if min(lifts)<-.026 or max(lifts)>.026:print('ground',name,min(lifts),max(lifts),list(set(a[5]for a in poses))[:4],flush=True)
out=dict(views=bad,still=stat,grounds=report)
(root/'工作'/'核验'/'镜头与步态.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),'utf8')
print('Done',len(bvh),'bvh',len(report),'tracks',len(bad)+len(stat),'lens issues',time.perf_counter()-sample,flush=True)

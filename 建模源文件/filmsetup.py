"""Native campus film. No imported animation, driver scripts or third-party add-ons."""
import bpy as b
from bpy_extras import anim_utils
from mathutils import Vector,Quaternion
from math import pi,atan,sin,cos,sqrt
import numpy as np
from filmplan import PLAN,LAST,FPS,frames,pose
def xy(v):return Vector((v[1],v[0],v[2]))
def obj(name,data,col):
 o=b.data.objects.new(name,data);col.objects.link(o)
 return o
def subgroup(name,par):
 g=b.data.collections.new(name);par.children.link(g);return g
def keys(o,items,periodic=False,label='',hold=()):
 # Bulk-allocate samples into each RNA slot, without reevaluating a large
 # campus for every hand-authored trajectory sample.
 assert not o.animation_data or not o.animation_data.action
 for path,p in items.items():
  first=p[0][1]
  setattr(o,path,first)
  o.keyframe_insert(data_path=path,frame=p[0][0])
 slot=o.animation_data.action_slot;act=o.animation_data.action
 if label:act.name=label
 bag=anim_utils.action_get_channelbag_for_slot(act,slot)
 for curve in bag.fcurves:
  p=items[curve.data_path]
  idx=curve.array_index
  seq=np.array([(fr,v[idx] if isinstance(v,(tuple,Vector,Quaternion,list))else v) for fr,v in p],dtype=np.float32)
  points=curve.keyframe_points
  points.add(len(seq)-1);points.foreach_set('co',seq.ravel())
  # Between samples we use piecewise linear interpolation. Hold during hard cuts.
  for i,k in enumerate(points):
   k.interpolation='CONSTANT' if seq[i,0] in hold or curve.data_path in ('hide_render','hide_viewport') else 'LINEAR'
  if periodic:
   m=curve.modifiers.new('CYCLES');m.mode_before='REPEAT';m.mode_after='REPEAT'
  curve.update()
def camera(scene,C):
 ca=b.data.cameras.new('电影镜头  |  36 mm 画幅');o=obj('T00  |  校本部漫游 · 放映相机',ca,C)
 ca.type='PERSP';ca.sensor_fit='HORIZONTAL';ca.sensor_width=36.;ca.clip_start=.123;ca.clip_end=5416;ca.display_size=1.278;ca.passepartout_alpha=1.
 o.rotation_mode='QUATERNION'
 loc=[];rot=[];lens=[];q0=None;ends=set()
 for key,c in PLAN.items():
  scene.timeline_markers.new(key+'  '+c['name'],frame=c['start'])
  ends.add(c['end'])
  for fr,(e,v,l)in frames(key,3):
   p=xy(e);t=xy(v)
   q=(t-p).to_track_quat('-Z','Y')
   if q0 is not None and q0.dot(q)<0:q.negate()
   q0=q;loc.append((fr,p));rot.append((fr,q))
  lens.extend([(c['start'],c['lens']),(c['end'],c['lens'])])
 keys(o,{'location':loc,'rotation_quaternion':rot},label='放映 · 相机轨迹与朝向',hold=ends)
 keys(ca,{'lens':lens},label='放映 · 焦距',hold=ends)
 scene.camera=o
 return o
def setup(city,with_crowd=None):
 film=city.copy();film.name='放映  |  铁大的一天 · 87 秒';film.use_fake_user=True
 if film.animation_data:film.animation_data_clear()
 film.timeline_markers.clear();film.frame_start=1;film.frame_end=LAST;film.frame_step=1;film.use_preview_range=False
 film.render.fps=FPS;film.render.fps_base=1;film.render.resolution_x=1920;film.render.resolution_y=1080;film.render.resolution_percentage=100
 film.render.image_settings.file_format='PNG';film.render.filepath='//渲染/影片_';film.cycles.samples=16
 film.render.use_persistent_data=True;film.render.use_motion_blur=False
 film['范围']='可播放的实景近似漫游，路径按镜头重构。动画用车、人物和街区为艺术配景。'
 film['分镜数']=len(PLAN)
 film['说明']='从第 1 帧开始，按数字小键盘 0 进入放映相机。时间轴上的 T 编号标记每段镜头的起点。快捷键 Page Up / Page Down 跳转标记。'
 film.frame_set(1)
 C=subgroup('35  放映  |  摄影机与运动轨迹',film.collection);C.color_tag='COLOR_02'
 cam=camera(film,C)
 trainroot=next(c for c in film.collection.children if c.name.startswith('31  '))
 film.collection.children.unlink(trainroot)
 foot=subgroup('31  本部周界  |  放映画面',film.collection)
 for c in trainroot.children:
  if c.name.startswith('L08'):
   # Parent space of the linked collection is the existing railway. Move
   # along its own track axes without offsetting or re-tessellating the cars.
   train=obj('T01  |  京广高铁 · 南行',None,C)
   train.instance_type='COLLECTION';train.instance_collection=c
   train.empty_display_size=.512
   def path(s):return (s-175,-(s-175)*(55.5736/311.0749),0.)
   train['动画说明']='行驶速度为镜头配速。列车前轴及轮对共用 L08 的几何数据。'
   trainPath=[(1,path(31.)),(529,path(777.5))]
   keys(train,{'location':trainPath,'hide_render':[(1,False),(536,True)],'hide_viewport':[(1,False),(536,True)]},label='放映 · 京广高铁')
  elif c.name.startswith('L03'):traffic(c,foot,C)
  else:foot.children.link(c)
 if with_crowd:with_crowd(film,C)
 film.frame_set(1);film.render.use_sequencer=False
 return film
def traffic(cl,foot,C):
 # The westbound lanes are the visible lanes when approaching from the south.
 # Use the same inherited car meshes and follow the grade in the underpass.
 park=subgroup('L03  北二环与沿街设施  |  放映',foot)
 cc=subgroup('T04  北二环 · 行驶车辆',C)
 for ob in cl.objects:
  if '北二环车辆' not in ob.name:
   park.objects.link(ob);continue
  p=ob.matrix_world.translation
  s=float(p.x);e=float(p.y)
  odd=s<279
  # A four-second close-up from the road is shot just to the north of the carriageway.
  new=ob.copy();new.name='T04  行车  ·  '+ob.name.split(' ')[-1]
  new.parent=None;new.matrix_world=ob.matrix_world.copy();cc.objects.link(new)
  new.rotation_mode='XYZ'
  speed=(7.82 if s<274 else 8.62) if odd else (13.47 if s<286 else 15.992 if s<290 else 16.43)
  up=655.;lo=-26. if odd else -293.821
  def place(x):
   h=-.127 if odd else max(-4.62,min(-.158,-.158+(x+51)*.042))+.011
   return (s,x,h)
  def rot(x):
   grade=atan(.042) if not odd and -157.3<x<-51 else 0.
   return (0.,grade,-pi*.5)
  # Ledger of positions in a lane. Reset only on a hard cut or while out of frame.
  vals=[];orient=[];stops=set()
  # More distance between cars on the ring road than in the campus approaches.
  for key,cut in PLAN.items():
   t=cut['start'];n=cut['end']
   x0=e+speed*(2.5 if key=='T04' else 1.61 if key=='T22' else .0)
   # The camera is in the closed section of the service lane below the gate.
   if key=='T05' and odd and 138<=e<=231:x0+=92.26
   if x0>up+12:x0-=speed*3.26
   x1=x0-(n-t)*speed/FPS
   if (x1<lo and key not in ('T22','T01','T04'))or(x1<-64 and odd):
    x0=e+speed*(n-t)/FPS;x1=e
   tx=[t,n]
   if not odd:
    for loc in (-157.3,-51.):
     f=t+(x0-loc)*FPS/speed
     if t+2<f<n-2:tx.extend([f-2,f,f+2])
   for frame in sorted(tx):
    x=x0-speed*(frame-t)/FPS
    vals.append((frame,place(x)));orient.append((frame,rot(x)))
   stops.add(n)
  keys(new,{'location':vals,'rotation_euler':orient},label='放映 · 行车 '+ob.name[-4:],hold=stops)

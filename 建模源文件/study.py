"""Create a separate, compact Blender study from the finished GLB and base linework.
Usage from an empty Blender 5.3: -b --factory-startup -P study.py -- 工作/生长预演.blend
"""
from pathlib import Path
import bpy as b,numpy as np,sys,time,json,math
from mathutils import Vector
from math import radians,cos,sin
here=Path(__file__).resolve().parent;root=here.parent;sys.path.insert(0,str(here))
from studyplan import *
from filmsetup import keys
from bpy_extras import anim_utils
args=sys.argv[sys.argv.index('--')+1:]
out=(root/args[0]).resolve()
assert root in out.parents and out.suffix=='.blend' and not out.name.startswith('石家庄铁道大学')
out.parent.mkdir(exist_ok=True,parents=True)
b.ops.wm.read_factory_settings(use_empty=True)
d=b.data;c=b.context;s=c.scene;s.name='从线稿到校园  |  石家庄铁道大学'
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1.
s.frame_start=1;s.frame_end=END;s.render.fps=FPS;s.render.fps_base=1.
s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=24
s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.044;s.cycles.adaptive_min_samples=5
s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=1;s.cycles.transparent_max_bounces=5
s.cycles.use_animated_seed=False;s.cycles.seed=2154
s.render.use_motion_blur=False;s.render.use_persistent_data=True
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.render.filepath='//渲染/线稿_';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False;s.render.use_sequencer=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.07
def col(name,tag):
 C=d.collections.new(name);s.collection.children.link(C);C.color_tag='COLOR_%02d'%tag;return C
def make(name,me,C):
 o=d.objects.new(name,me);C.objects.link(o);return o
def rgb(h):
 def part(a):
  v=int(a,16)/255
  return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
 return tuple(part(h[j:j+2])for j in [0,2,4])+(1,)
def stock(name,h,attr=False,em=0.):
 mat=d.materials.new(name);mat.diffuse_color=rgb(h);mat.roughness=.934
 if not mat.node_tree:mat.use_nodes=True
 tree=mat.node_tree;n=tree.nodes;ln=tree.links.new
 bs=next(i for i in n if i.type=='BSDF_PRINCIPLED')
 bs.inputs['Roughness'].default_value=.934;bs.inputs['IOR'].default_value=1.365
 bs.inputs['Base Color'].default_value=rgb(h)
 if attr:
  value=n.new('ShaderNodeVertexColor');value.layer_name='色彩';value.location=(-563,110)
  ln(value.outputs['Color'],bs.inputs['Base Color'])
 if em:
  bs.inputs['Emission Color'].default_value=rgb(h);bs.inputs['Emission Strength'].default_value=em
  if hasattr(mat,'cycles')and hasattr(mat.cycles,'emission_sampling'):mat.cycles.emission_sampling='NONE'
 return mat
C0=col('00  构图与照明',2);C1=col('01  线稿 · 按区域绘制',1)
base=col('02  底板与周边',7);green=col('11  树木、庭荫和车流',4)
WEST=col('03  西门、运动场与双楼',5);R=col('04  铁道实训与列车',2)
A=col('05  南门与教学楼',1);B=col('06  中轴与科研院落',3)
D=col('07  春晖楼与东南建筑群',6);E=col('08  宿舍及食堂',3)
H=col('09  园林与球场',4);N=col('10  家属院及东门',7)
def coll(code):
 if code in ['L08','L05']:return R
 if code=='J01':return base
 return {'W':WEST,'G':R,'A':A,'B':B,'C':B,'D':D,'E':E,'H':H,'J':H,'F':B,'N':N,'M':N,'R':green}.get(code[0],base)
def mesh(name,xyz,ind,material,C,colors=None):
 data=d.meshes.new(name)
 data.vertices.add(len(xyz));data.vertices.foreach_set('co',np.ascontiguousarray(xyz,dtype='f').ravel())
 data.loops.add(3*len(ind));data.loops.foreach_set('vertex_index',np.ascontiguousarray(ind,dtype='i').ravel())
 data.polygons.add(len(ind));data.polygons.foreach_set('loop_start',np.arange(0,len(ind)*3,3,dtype='i'))
 data.materials.append(material)
 data.update(calc_edges=True)
 if colors is not None:
  attr=data.color_attributes.new(name='色彩',type='FLOAT_COLOR',domain='POINT')
  attr.data.foreach_set('color',np.ascontiguousarray(colors,dtype='f').ravel()/255.)
  data.color_attributes.active_color_index=0;data.color_attributes.render_color_index=0
 o=make(name,data,C);return o
def polygon(name,points,z,ma,C):
 data=d.meshes.new(name);data.from_pydata([(y,x,z)for x,y in points],[],[tuple(reversed(range(len(points))))])
 data.materials.append(ma);data.update()
 o=make(name,data,C);o.color=ma.diffuse_color
 if data.polygons[0].normal.z<0:data.flip_normals()
 return o
ma=stock('校园 · 顶点色','DDD3C1',True)
ground=stock('纸面 · 暖玉白','E8E9E4',em=.032)
ivory=stock('线图 · 米白底纸','FDF7E8',em=.042)
ink=[stock('线图 · '+name,h,False,.08)for name,h in [('轮廓','143942'),('街道','486166'),('辅线','819191'),('屋顶','B65232'),('楼体','163A42')]]
floor=polygon('台面  |  暖灰', [(-2800,-3200),(3710,-3200),(3710,3200),(-2800,3200)],-9.273,ground,C0)
# Exact model perimeter. The beveled base extends by a small shadow reveal.
edge=lambda south:-247.21-(south+146.08)*.14685
paper=polygon('校本部  |  线图纸面',[(edge(-196.5),-196.5),(-117.77,-196.5),(-77.8,-374.3),(987.173,-374.3),(987.173,-138.82),(662.8,-138.82),(662.8,329.5),(edge(329.5),329.5)],0,ivory,C1)
paper.visible_shadow=False
keys(paper,{'location':[(1,(0,0,13.13)),(f(3.24),(0,0,13.13)),(f(4.06),(0,0,-9.46))],
 'hide_render':[(1,False),(f(4.2),True)],'hide_viewport':[(1,False),(f(4.2),True)]},label='总图纸面 · 退场')
bs=next(n for n in ivory.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
for t,a in [(0,1.),(2.79,1.),(3.03,.883),(3.46,.29),(3.73,0),(4.2,0)]:
 p=bs.inputs['Alpha'];p.default_value=a;p.keyframe_insert(data_path='default_value',frame=f(t))
# Translate each building from below the ground. No stretching and no remapped imagery.
def raise_body(o,h,start,length):
 t0=f(start);t1=f(start+length);low=-max(1.,h+1.655)
 p=[]
 for j in sorted(set([t0,t1]+[f(start+length*i/12)for i in range(1,12)])):
  t=(j-t0)/(t1-t0);rise=.89*(1-(1-t)**2.15)+.11*ease(t)
  p.append((j,(0,0,low*(1-rise))))
 mask=[(1,True),(t0,False)]
 keys(o,{'delta_location':p,'hide_render':mask,'hide_viewport':mask},label=o.name+' · 升起')
 o['入场帧']=t0;o['就位帧']=t1
tot=0;polys=0;codes=set();visible=[];stages={}
for key,title,v,tri,rgba in packets():
 C=coll(key);codes.add(key)
 xen,yen=((v.max(0)+v.min(0))*.5)[[0,2]]
 a=np.ascontiguousarray(v[:,[2,0,1]]);a[:,0]-=yen;a[:,1]-=xen
 nm=key+'  |  '+title
 o=mesh(nm,a,tri,ma,C,rgba)
 o.location=(yen,xen,0.);o['编号']=key;o['分区']=C.name
 o.color=tuple(np.clip(np.mean(rgba[::11],axis=0)/255,0,1))
 timing=schedule(key,xen,yen)
 if timing:
  start,length=timing
  raise_body(o,float(a[:,2].max()),float(start),float(length))
  stages[key]=min(stages.get(key,99.),float(start))
 else:visible.append(key)
 polys+=len(tri);tot+=1
print('geometry',tot,len(codes),'source meshes',polys,'tris','stationary',visible,flush=True)
audit=json.loads((root/'工作'/'核验'/'网页模型.json').read_text('utf8'))
assert polys==sum(q['triangles']for q in audit) and codes=={q['id']for q in audit}
s['校园原始面数']=polys
# Polyline trajectories. Each group gets an independent native "bevel end" animation.
draft=json.loads((here/'导览'/'轮廓.json').read_text('utf8'))
sets={}
for code,style,points in draft:
 sets.setdefault((code,style),[]).append(np.array(points,dtype='f').reshape(-1,2)/50.)
for (code,style),paths in sets.items():
 total=sum(len(p) for p in paths);horizontal=float(np.mean([p[:,0].mean()for p in paths]))
 cu=d.curves.new('线稿 '+code+' · '+str(style),'CURVE');cu.dimensions='3D'
 cu.bevel_depth=[.724,.443,.335,.372,.61][style];cu.bevel_resolution=1
 cu.resolution_u=1;cu.use_fill_caps=True
 cu.materials.append(ink[style])
 for p in paths:
  spline=cu.splines.new('POLY');spline.points.add(len(p)-1)
  xyz=np.ones((len(p),4),dtype='f');xyz[:,:2]=p[:,::-1];xyz[:,2]=0.
  spline.points.foreach_set('co',xyz.ravel())
  # Keep the explicit end point so only a single open stroke is needed.
  spline.use_cyclic_u=False
 x=max(0,min(1,(horizontal+256)/1218))
 when=[0.,.13,.3,.93,.49][style]+x*[.16,.36,.48,.84,.87][style]
 until=when+[.71,1.05,.97,.99,1.05][style]
 if style==0 and code=='L01':when=0.;until=.61
 keys(cu,{'bevel_factor_end':[(f(when),.041 if when==0 else .00001),(f(until),1.0)],
          'bevel_depth':[(f(row[0]),[.724,.443,.335,.372,.61][style]*max(.60,1.58*(row[-1]/1512.0)**.8)) for row in CAMERA]},label='落笔  |  '+code+' · '+str(style))
 ob=make('轮廓  |  '+code+' · '+['底板','街道','辅线','屋面','楼座'][style],cu,C1)
 ob.visible_shadow=False;ob.visible_glossy=False
 ob.color=ink[style].diffuse_color
 z=14.55+style*.038
 leave=max(3.96,stages.get(code,3.46)-.071)if style in [3,4]else 3.99
 leave=min(leave,21.27)
 path=[(1,(0,0,z)),(f(3.25),(0,0,z)),(f(3.82),(0,0,1.053+.017*style))]
 if leave>=4.18:path.append((f(leave-.29),(0,0,1.053+.017*style)))
 path.append((f(leave),(0,0,-1.862)))
 mask=[(1,False),(f(leave)+1,True)]
 keys(ob,{'location':path,'hide_render':mask,'hide_viewport':mask},label='收线  |  '+code+' · '+str(style))
print('strokes',len(draft),len(sets),flush=True)
s['线稿原始笔画数']=len(draft)
from studyplate import add_plate
plate,labels=add_plate(col,make,stock,keys,f)
world=s.world=d.worlds.new('纸上日光')
if not world.node_tree:world.use_nodes=True
back=next(n for n in world.node_tree.nodes if n.type=='BACKGROUND')
back.inputs['Color'].default_value=(.867,.925,1.,1.);back.inputs['Strength'].default_value=.744
light=d.lights.new('太阳 · 西南','SUN');light.energy=2.38;light.color=(1.,.932,.818);light.angle=radians(8.2)
sun=make('日照  |  西南',light,C0);sun.location=(779,-376,1420)
sun.rotation_euler=Vector((-624,516,-1255)).to_track_quat('-Z','Y').to_euler()
ca=d.cameras.new('正投影  |  三维展示');s.camera=cam=make('01  |  从线稿到校园',ca,C0)
cam.rotation_mode='QUATERNION';ca.type='ORTHO';ca.sensor_fit='HORIZONTAL';ca.clip_end=5800;ca.clip_start=1.;ca.passepartout_alpha=1.;ca.display_size=24
loc=[];rot=[];wid=[];last=None
for j,pos,to,width in poses():
 q=(Vector(to)-Vector(pos)).to_track_quat('-Z','Y')
 if last and q.dot(last)<0:q.negate()
 last=q
 loc.append((j,pos));rot.append((j,tuple(q)));wid.append((j,width))
keys(cam,{'location':loc,'rotation_quaternion':rot},label='摄影机  |  校园巡览')
keys(ca,{'ortho_scale':wid},label='摄影机  |  取景宽度')
for t,title in TITLES:s.timeline_markers.new(title,frame=f(t))
s['名称']='从线稿到校园  /  石家庄铁道大学 · 校本部'
s['来源']='取自主工程的演示用轻量网格，含东门和家属院。整个演示为艺术编排。'
s['使用']='切到第 1 帧后按空格。720 帧为完整校园。线稿由真实几何中提取，升起使用原生位置关键帧。'
guide=d.texts.new('00  线稿生长演示 · 使用说明')
guide.write("""石家庄铁道大学   /   从线稿到校园

使用数字小键盘 0 切换相机，按空格播放。24 帧每秒，共 720 帧。
想看完整校园可到第 720 帧。按 Home 键在时间轴查看完整动画范围。
初始视口为实体着色，使用顶点色。按 F12 可以看到日照、环境阴影和纸面淡出。

这是按空间关系编排的三维展示，画面顺序不代表真实建设时间。
源自校本部完整版的轻量网格。小型附件、窗线、树木和车辆作了简化。
校舍位移使用 Delta Location 增量变换，楼体大小始终保持不变。每组可整体移动。
楼体按西区、教学区、生活区、家属院等分组，树木按片区分组。
12 集合是展台题签，取用西区原作中的校名字样，隐藏整个集合可以移除。\n01 集合保留轮廓曲线。绘制顺序由曲线数据的倒角终点控制，最终收至底板下并关闭。
顶部相机为正投影，焦段通过正交缩放值控制，时间轴带有地点标记。
和完整版一样，单位为米，原点在十八栋。+X 为校园南向，+Y 为校园东向，+Z 向上。
详细依据、日期差异、原作和模型边界见校本部主工程、使用说明及图册。
""")
# Store a useful overview when opening the file. The first frame of the film is still frame 1.
s.frame_set(END);b.context.view_layer.update()
for pane in b.context.screen.areas:
 if pane.type=='VIEW_3D':
  space=pane.spaces.active;space.overlay.show_overlays=False;space.show_gizmo=False
  space.clip_end=6100.;space.clip_start=.14;space.camera=cam
  space.shading.type='SOLID';space.shading.light='STUDIO';space.shading.studio_light='paint.sl';space.shading.color_type='VERTEX'
  space.shading.show_object_outline=False;space.shading.show_specular_highlight=False
  rv=space.region_3d;rv.view_perspective='CAMERA';rv.view_camera_zoom=7.6;rv.view_distance=1274;rv.view_rotation=cam.rotation_quaternion.copy();rv.view_location=(0,331,6)
b.context.window.workspace.name='轻量沙盘'
b.context.preferences.filepaths.save_version=0
assert not d.libraries and len(s.timeline_markers)==len(TITLES)
d.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=str(out),compress=True,check_existing=False,relative_remap=False)
print('study',s.name,len(s.objects),'objects',len(d.actions),'actions',out.stat().st_size,'bytes',flush=True)

"""A full-resolution, independently usable ten-collection file. No export or decimation.
Blender -b --factory-startup --disable-autoexec -t 3 --python-exit-code 5 -P landmark_library.py
Optional -- <source.blend> <out.blend> [--proofs] [--new-previews] [--plates]
"""
from pathlib import Path
import sys,json,math,time
import bpy as b
from mathutils import Vector
import numpy as np
here=Path(__file__).resolve().parent;root=here.parent;work=root/'工作'
argv=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
params=[s for s in argv if not s.startswith('--')]
src=(root/(params[0] if params else '成果/石家庄铁道大学_校本部.blend')).resolve()
out=(root/(params[1] if len(params)>1 else '成果/工具/地标单体.blend')).resolve()
assert out!=src and root in out.parents and out.suffix=='.blend'
assert src.is_file()
plates='--plates'in argv
proof=work/('单体高清'if plates else '单体检查');proof.mkdir(exist_ok=True,parents=True)
out.parent.mkdir(exist_ok=True,parents=True)
# Pass in viewing directions in the native project axes, X south and Y east.
index={
 'B02':('基础教学大楼',(.95,-.61,.46),(113,114,115,116,127,128),('基教 · ',)),
 'E15':('学一食堂',(.54,-1.,.51),(117,118),()),
 'E16':('学二食堂',(.56,-1.,.52),(119,120),()),
 'E17':('综合餐厅',(.52,-1.,.51),(122,),()),
 'A02':('第一教学楼',(1.,-.47,.50),(124,),('一教 · ',)),
 'C01':('图书馆',(1.,-.53,.51),(123,),('图书馆 · ',)),
 'D01':('春晖楼',(1.,-.52,.41),(27,125),('春晖楼 · ',)),
 'D02':('开元楼',(1.,-.43,.48),(126,),('开元楼 · ',)),
 'A01':('南门',(1.,-.36,.39),(18,),()),
 'H01':('沁园与世纪钟',(1.,.47,.91),(55,),('沁园 · ',))}
def log(*a):print('LIB',*a,flush=True)
camera_ids={'P%02d'%x for _,_,shots,_ in index.values()for x in shots}
lamps=tuple(s for _,_,_,starts in index.values()for s in starts)
b.ops.wm.read_factory_settings(use_empty=True)
ctx=b.context; data=b.data;first=ctx.scene
def read_assets():
 # Linking and making the referenced IDs local together keeps shared dependencies
 # shared. The temporary main file reference is removed before saving the output.
 with data.libraries.load(str(src),link=True) as (attr,read):
  read.collections=[n for n in attr.collections if n[:3]in index and n[3:5]=='  ']
  read.objects=[n for n in attr.objects if n.split(' ')[0]in camera_ids or n.startswith('日光  |')or n.startswith(lamps)and n.endswith('漫反射')]
  read.worlds=[n for n in attr.worlds if n.startswith('校园日光')]
 assert len(read.collections)==10 and len(read.worlds)==1
 for c in read.collections:first.collection.children.link(c)
 for o in read.objects:first.collection.objects.link(o)
 first.world=read.worlds[0]
 ctx.view_layer.update()
 assert 'FINISHED'in b.ops.object.make_local(type='ALL')
 for lib in list(data.libraries):
  for seq in (data.collections,data.objects,data.meshes,data.materials,data.images,data.lights,data.cameras,data.worlds):
   assert not [i.name for i in seq if i.library==lib],(seq,lib.name)
  data.libraries.remove(lib)
 ctx.view_layer.update()
 return {c.name[:3]:c for c in first.collection.children},{o.name.split(' ')[0]:o for o in first.collection.objects if o.type=='CAMERA'},[o for o in first.collection.objects if o.type=='LIGHT']
cols,cams,lights=read_assets()
world=first.world
assert len(cams)==len(camera_ids) and len(cols)==10 and len(data.libraries)==0
for c in list(first.collection.children):first.collection.children.unlink(c)
for o in list(first.collection.objects):first.collection.objects.unlink(o)
log('源工程',src.name,'灯光',len(lights),'取景',len(cams))
for image in data.images:
 if not image.packed_file:continue
 image.filepath_raw='//内嵌环境/'+image.name
 for im in image.packed_files:
  try:im.filepath=image.filepath_raw
  except Exception:pass
def createnode(name,mesh,collection):
 obj=data.objects.new(name,mesh);collection.objects.link(obj)
 return obj
# This plane catches shadows only in the presentation. No site-wide slab in the asset.
gnd=data.meshes.new('单体展示  |  影面')
gnd.from_pydata([(-750,-750,-.0015),(750,-750,-.0015),(750,750,-.0015),(-750,750,-.0015)],[],[(0,1,2,3)])
gnd.update()
mat=data.materials.new('单体展示  |  暖灰纸');mat.diffuse_color=(.567,.543,.511,1);mat.roughness=.89
gnd.materials.append(mat)
plane=data.objects.new('单体展示  |  承影面 · 仅渲染',gnd);plane.hide_select=True;plane.hide_viewport=True
def setup(s,code):
 s.world=world
 s.use_fake_user=True
 s.unit_settings.system='METRIC';s.unit_settings.scale_length=1.
 s.render.engine='CYCLES'
 s.render.resolution_x=3200;s.render.resolution_y=1920;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 s.render.film_transparent=False;s.render.use_persistent_data=False
 s.render.filepath='//渲染/单体_'+code+'_'
 cy=s.cycles;cy.samples=48;cy.use_denoising=True;cy.use_adaptive_sampling=True
 cy.adaptive_threshold=.026
 cy.max_bounces=6;cy.diffuse_bounces=3;cy.glossy_bounces=2;cy.transparent_max_bounces=10
 cy.device='GPU'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.0
def fit(code,base,rig,d):
 aim=Vector(d).normalized();rot=(-aim).to_track_quat('-Z','Y')
 # Compute tight extents in camera space. Avoid the stacked bounding boxes
 # of complex wings, which would otherwise waste most of the camera margin.
 low=np.array([1e9]*3);high=-low
 inv=rot.inverted().to_matrix().to_4x4()
 for ob in base.all_objects:
  if ob.hide_render or ob.type!='MESH':continue
  mesh=ob.data
  if not len(mesh.vertices):continue
  pts=np.empty(3*len(mesh.vertices),dtype=np.float32)
  mesh.vertices.foreach_get('co',pts)
  m=np.array(inv@ob.matrix_world)
  p=pts.reshape((-1,3))@m[:3,:3].T+m[:3,3]
  low=np.minimum(low,p.min(axis=0));high=np.maximum(high,p.max(axis=0))
 center=rot@Vector((high+low)/2)
 name='S'+code+'  ·  单体全景'
 ca=data.cameras.new(name);cam=createnode(name,ca,rig)
 ca.type='ORTHO';ca.ortho_scale=1.133*max((high-low)[0],(high-low)[1]*5/3)
 ca.clip_start=.03;ca.clip_end=3000;ca.display_size=1.96;ca.passepartout_alpha=.966
 cam.location=center+aim*max(float((high-low)[2])*1.4,127.)
 cam.rotation_euler=rot.to_euler();cam['目标']=list(center)
 return cam
def set_marker(s,f,cam):
 k=s.timeline_markers.new(cam.name,frame=f);k.camera=cam
def build(i,code):
 name,d,ids,lc=index[code];col=cols[code]
 s=first if i==1 else data.scenes.new('新场景')
 s.name=('%02d  '%i)+name+'  ·  '+code
 setup(s,code)
 s.collection.children.link(col)
 col.color_tag='COLOR_04'if code.startswith('E')else 'COLOR_05'
 top,=[o for o in col.all_objects if o.get('索引')==code]
 assert not top.parent
 offset=top.location.copy()
 top['校本部原坐标']=list(offset);top.location=(0.,0.,0.)
 col.instance_offset=(0,0,0)
 top['单体使用']='整组按米计。恢复校本部位置时，把校本部原坐标的 X、Y、Z 写回位置。'
 col['原位置 XYZ']=list(offset)
 col.asset_mark()
 col.asset_data.author='校本部外观模型'
 col.asset_data.description=code+' '+name+'  ·  '+str(top.get('说明',''))[:210]
 for kw in ('石家庄铁道大学',code,name,'外观单体',str(col.get('类别','地标'))):
  col.asset_data.tags.new(kw,skip_if_exists=True)
 rig=data.collections.new(code+'  |  单体取景与灯光');rig.color_tag='COLOR_03';s.collection.children.link(rig)
 rig.objects.link(plane)
 for lamp in lights:
  if lamp.data.type=='SUN':rig.objects.link(lamp)
  elif lamp.name.startswith(lc):
   rig.objects.link(lamp);lamp.location-=offset
 ctx.window.scene=s
 ctx.view_layer.update()
 overview=fit(code,col,rig,d)
 s.camera=overview
 s.frame_start=1;s.frame_end=1+len(ids)
 set_marker(s,1,overview)
 for f,id in enumerate(ids,2):
  ca=cams['P%02d'%id];rig.objects.link(ca)
  ca.location-=offset
  ca['目标']=list(Vector(ca['目标'])-offset)
  set_marker(s,f,ca)
 s.frame_set(1)
 s['地标']=code
 s['查看']='第 1 帧为轴测全景，按右方向键逐帧查看各个细部机位。'
 s['机位顺序']=' / '.join(['轴测']+['P%02d'%id for id in ids])
 s['范围']='校本部地标单体 · 外观近似，整组坐标归零。路网、周边建筑和行人见校本部主工程。'
 ctx.view_layer.update()
 for o in ctx.selected_objects:o.select_set(False)
 ctx.view_layer.objects.active=top
 log(s.name,len(col.all_objects),'原点',list(offset),'相机',round(overview.data.ortho_scale,2))
 return s
scenes=[build(i,code)for i,code in enumerate(index,1)]
ctx.window.scene=first
ctx.view_layer.update()
data.orphans_purge(do_recursive=True)
log('外部库',len(data.libraries),'外部文件',set(b.utils.blend_paths(absolute=True,packed=False)))
assert not b.utils.blend_paths(absolute=True,packed=False)
gpu=False
if plates:
 try:
  prefs=ctx.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
  for dev in prefs.devices:dev.use=dev.type=='OPTIX'
  gpu=any(dev.use for dev in prefs.devices)
 except Exception as err:log('CPU 后备',str(err))
def render_proof(s,path):
 ctx.window.scene=s
 s.frame_set(1);ctx.view_layer.update()
 s.render.resolution_percentage=60 if plates else 30;s.render.filepath=str(path)
 s.cycles.samples=36 if plates else 10;s.cycles.use_adaptive_sampling=plates
 s.cycles.device='GPU'if gpu else 'CPU'
 s.cycles.denoiser='OPENIMAGEDENOISE'
 if hasattr(s.cycles,'denoising_use_gpu'):s.cycles.denoising_use_gpu=False
 try:
  start=time.monotonic()
  b.ops.render.render(write_still=True,scene=s.name)
  assert path.is_file()
  log('渲染',path.name,round(time.monotonic()-start,2))
 finally:
  setup(s,s['地标'])
def preview(s,filepath):
 c=cols[s['地标']]
 with ctx.temp_override(id=c):
  res=b.ops.ed.lib_id_load_custom_preview(filepath=str(filepath))
  assert 'FINISHED'in res
 assert c.preview and c.preview.image_size[0]>1
 log('缩略图',s['地标'],tuple(c.preview.image_size))
for i,s in enumerate(scenes,1):
 pic=proof/('P%02d.png'%i)
 if plates or '--proofs'in argv or '--new-previews'in argv:
  if not pic.is_file()or '--new-previews'in argv:render_proof(s,pic)
  preview(s,pic)
ctx.window.scene=first
for s in scenes:s.frame_set(1)
ctx.view_layer.update()
for scr in data.screens:
 for area in scr.areas:
  if area.type=='OUTLINER'and scr==ctx.screen:
   try:area.spaces.active.show_restrict_column_viewport=True
   except Exception:pass
  if area.type!='VIEW_3D':continue
  sp=area.spaces.active
  sp.overlay.show_overlays=False;sp.use_local_camera=False;sp.camera=first.camera
  sp.shading.type='SOLID';sp.shading.light='STUDIO';sp.shading.color_type='MATERIAL'
  sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
  sp.shading.cavity_ridge_factor=.65;sp.shading.cavity_valley_factor=1.35
  sp.clip_start=.04;sp.clip_end=4000;sp.lens=53
  r=sp.region_3d;r.view_location=Vector(first.camera['目标'])
  r.view_rotation=first.camera.rotation_euler.to_quaternion()
  r.view_distance=143.;r.view_perspective='CAMERA';r.view_camera_offset=(0,0)
  r.view_camera_zoom=3
guide=data.texts.new('00  使用说明 · 地标单体')
guide.write("""石家庄铁道大学  /  校本部地标单体
在顶栏的场景下拉菜单中切换地标。第 1 帧为全貌，按右方向键逐帧查看各处近景。
按数字小键盘 0 切换相机视图。F12 渲染当前画面。模型默认以米为单位。
每个地标都是可追加的独立集合。在资产浏览器里选择“当前文件”即可看到十组资产。
单体集合保留原工程构件、材质、修改器和楼组控制器，拍摄灯光与承影面独立在集合外。
控制器已平移到原点。自定义属性“校本部原坐标”记录原始坐标。X 轴正向为南，Y 轴正向为东。
本文件为独立副本。对它的编辑不会自动写回校本部主工程。
模型按校园影像近似还原外观。背面、屋面设备、临时告示和局部标高包含推定。

"""+'\n'.join(s.name+'   |   '+s['机位顺序']for s in scenes)+'\n')
guide.use_fake_user=True
ctx.preferences.filepaths.save_version=0
data.orphans_purge(do_recursive=True)
assert len(data.scenes)==len(index) and ctx.scene==first
assert not b.utils.blend_paths(absolute=True,packed=False)
b.ops.wm.save_as_mainfile(filepath=str(out),check_existing=False,compress=True,relative_remap=False)
log('成品',out.name,out.stat().st_size)

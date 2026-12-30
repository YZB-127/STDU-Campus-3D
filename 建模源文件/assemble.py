"""Run with Blender using the original 01 .blend as input, saving a distinct project.
No network access; no handlers/addons are installed or required by the result."""
from pathlib import Path
import bpy as b,math,mathutils as mu,sys,json,random,numpy as np,time,os
from mathutils import Matrix,Vector
from math import radians,pi,cos,sin
here=Path(__file__).resolve().parent;root=here.parent
sys.path.insert(0,str(here))
from shots import shots
folder=root/'工作'/'构件'
data=json.loads((folder/'manifest.json').read_text('utf8'))
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
scene=b.context.scene
out=(root/argv[0] if argv else root/'工作'/'模型核对.blend').resolve()
assert out!=Path(b.data.filepath).resolve() and root in out.parents
assert any(o.name.startswith('L  ·  题字')for o in scene.objects),'需要打开 18 栋西门更新主版'
rng=random.Random(1950);log=[];timer=time.perf_counter()
def info(*a):print(' +',round(time.perf_counter()-timer,2),' '.join(str(i) for i in a),flush=True)
def collection(n,parent=None,tag=None):
 c=b.data.collections.new(n);(parent or scene.collection).children.link(c)
 if tag:c.color_tag=tag
 return c
def world(p):return Vector((p[1],p[0],p[2]))
def add(name,mesh,c,parent=None):
 o=b.data.objects.new(name,mesh);c.objects.link(o)
 if parent:o.parent=parent
 return o
def linear(val):return (val/255/12.92 if val/255<=.04045 else ((val/255+.055)/1.055)**2.4)
def clr(h):return tuple(linear(int(h[j:j+2],16))for j in (0,2,4))+(1.0,)
from finish_surface import detail_surface
matlib={}
mnames={'glass':'玻璃','stucco':'面砖','stone':'石材','ground':'场地','roof':'屋顶','metal':'金属','paint':'涂装','base':'展台','cast':'铸造','leaf':'叶色','wood':'木','water':'水景','emit':'灯','urban':'远景'}
def mat(k):
 if k in matlib:return matlib[k]
 hx,t=data['colors'][k]
 m=b.data.materials.new('本部 · '+mnames.get(t,t)+'  |  '+k)
 if m.node_tree==None:m.use_nodes=True
 n=m.node_tree.nodes;link=m.node_tree.links.new;bs=next(i for i in n if i.type=='BSDF_PRINCIPLED');bs.location=(100,100)
 next(i for i in n if i.type=='OUTPUT_MATERIAL').location=(410,80)
 base=clr(hx);m.diffuse_color=base
 bs.inputs['Base Color'].default_value=base
 rough,met={'metal':(.39,.43),'glass':(.207,.34),'water':(.149,.21),'cast':(.42,.64),'paint':(.53,.04),'leaf':(.795,0),'stone':(.536,.026),'base':(.681,.012)}.get(t,(.787,0))
 bs.inputs['Roughness'].default_value=rough;m.roughness=rough
 bs.inputs['Metallic'].default_value=met;m.metallic=met
 if k=='goalboard':
  bs.inputs['Transmission Weight'].default_value=.776
  bs.inputs['Metallic'].default_value=.06;bs.inputs['Roughness'].default_value=.093
 if t=='glass':
  bs.inputs['Coat Weight'].default_value=.225;bs.inputs['Coat Roughness'].default_value=.116
  bs.inputs['IOR'].default_value=1.48
 if t in ('leaf','emit'):
  bs.inputs['Emission Color'].default_value=base;bs.inputs['Emission Strength'].default_value=.086 if t=='leaf' else .71
 if t=='leaf':
  # relatively diffuse waxy surfaces plus soft transparency when sunlight comes from behind
  bs.inputs['Specular IOR Level'].default_value=.207
  tc=n.new('ShaderNodeTexCoord');tc.location=(-810,12)
  ns=n.new('ShaderNodeTexNoise');ns.location=(-585,35);ns.inputs['Scale'].default_value=11.74;ns.inputs['Detail'].default_value=2.68
  ramp=n.new('ShaderNodeValToRGB');ramp.location=(-363,114)
  for e,v,pos in zip(ramp.color_ramp.elements,(.311,1.424),(.295,.689)):
   e.position=pos;e.color=tuple(i*v for i in base[:3])+(1,)
  link(tc.outputs['Object'],ns.inputs['Vector']);link(ns.outputs['Fac'],ramp.inputs['Fac']);link(ramp.outputs[0],bs.inputs['Base Color'])
  bs.inputs['Emission Strength'].default_value=.193
  link(ramp.outputs[0],bs.inputs['Emission Color'])
 if t in ('ground','stucco','roof','stone','water','wood'):
  def noise(scale,x,y):
   tc=n.new('ShaderNodeTexCoord');tc.location=(x-218,y)
   ns=n.new('ShaderNodeTexNoise');ns.location=(x,y);ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=3.0;ns.inputs['Roughness'].default_value=.665
   link(tc.outputs['Object'],ns.inputs['Vector']);return ns
  green=k in ('grass','turf','meadow','glade','park','lawn','deepgrass','drygrass')
  fr=noise(.264 if green else (1.6 if t=='water' else 4.12 if t in ('stone','wood') else .91),-768,90)
  col=n.new('ShaderNodeValToRGB');col.location=(-322,290)
  amount=.33 if green else .126 if t=='roof' else .165 if t=='ground' else .084
  col.color_ramp.elements[0].position=.19;col.color_ramp.elements[1].position=.824
  for i,cm in enumerate((1-amount,1+amount)):
   col.color_ramp.elements[i].color=tuple(v*cm for v in base[:3])+(1,)
  link(fr.outputs['Fac'],col.inputs[0]);link(col.outputs['Color'],bs.inputs['Base Color'])
  if t in ('ground','water','stone','stucco'):
   ns=noise(22.0 if t=='ground' else 33 if t!='water' else 4.81,-735,-327)
   bu=n.new('ShaderNodeBump');bu.location=(-263,-250)
   bu.inputs['Strength'].default_value=.287 if green else .165 if t=='water' else .128
   bu.inputs['Distance'].default_value=.056 if t=='water' else .019 if green else .007
   link(ns.outputs['Fac'],bu.inputs['Height']);link(bu.outputs['Normal'],bs.inputs['Normal'])
 if t=='urban':
  cam=n.new('ShaderNodeCameraData');cam.location=(-831,-42)
  r=n.new('ShaderNodeMapRange');r.location=(-583,-71)
  for j,v in enumerate([121.,1831.,.023,.963],1):r.inputs[j].default_value=v
  r.clamp=True
  link(cam.outputs['View Distance'],r.inputs[0])
  blend=n.new('ShaderNodeMixShader');blend.location=(443,104)
  haze=n.new('ShaderNodeEmission');haze.location=(85,-252)
  haze.inputs['Color'].default_value=(.93,1.086,1.3,1.0);haze.inputs['Strength'].default_value=1.116
  # Keep the near neighbourhood legible in high obliques. Haze is strongest
  # on horizontal, low-altitude sightlines, as in the actual campus panoramas.
  geo=n.new('ShaderNodeNewGeometry');geo.location=(-1051,321)
  dot=n.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.location=(-803,412);dot.inputs[1].default_value=(0.,0.,1.)
  link(geo.outputs['Incoming'],dot.inputs[0])
  angle=n.new('ShaderNodeMapRange');angle.location=(-551,461)
  for j,v in enumerate([.087,.482,1.,.206],1):angle.inputs[j].default_value=v
  angle.clamp=True;link(dot.outputs['Value'],angle.inputs[0])
  amount=n.new('ShaderNodeMath');amount.operation='MULTIPLY';amount.location=(-146,438)
  link(r.outputs[0],amount.inputs[0]);link(angle.outputs[0],amount.inputs[1])
  link(amount.outputs[0],blend.inputs[0]);link(bs.outputs[0],blend.inputs[1]);link(haze.outputs[0],blend.inputs[2])
  outMat=next(t for t in n if t.type=='OUTPUT_MATERIAL')
  outMat.location=(716,112);link(blend.outputs[0],outMat.inputs['Surface'])
  if hasattr(m,'cycles') and hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
 detail_surface(k,t,m,bs,base)
 matlib[k]=m;return m
# Re-parent only collections. Do not change any surveyed meshes.
originals=list(scene.collection.children);orig=collection('20  西校门、运动场与双楼  |  原作',tag='COLOR_05')
for c in originals:
 if c.name.startswith('03  '):
  scene.collection.children.unlink(c)
  continue
 orig.children.link(c);scene.collection.children.unlink(c)
scene.name='石家庄铁道大学  |  校本部'
# The previous camera and position controls remain available inside the original collection.
for o in b.context.selected_objects:o.select_set(False)
b.context.view_layer.objects.active=None
scene.render.use_border=False;scene.render.use_crop_to_border=False
scene.render.use_sequencer=False
scene.frame_set(1)
roots={};controls={};bundles={};prototypes={};pending=[];texts=[];people={}
for tag,key in enumerate(data['zone']):
 if key!='X':roots[key]=collection(data['zone'][key],tag='COLOR_%02d'%(tag%8+1))
if 'V' in roots:
 roots['V'].hide_render=True;roots['V'].hide_viewport=True
def getMesh(sec,name):
 with np.load(folder/sec['file'])as q:
  v=q['v'];idx=q['ind'];tot=q['cnt'];ma=q['mat']
 me=b.data.meshes.new(name)
 me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
 me.loops.add(len(idx));me.loops.foreach_set('vertex_index',idx.ravel())
 me.polygons.add(len(tot));me.polygons.foreach_set('loop_start',np.cumsum(tot,dtype='i')-tot)
 for k in sec['mats']:me.materials.append(mat(k))
 me.polygons.foreach_set('material_index',ma)
 me.update(calc_edges=True)
 me.shade_flat()
 if sec['id'] in ('雕像','假山','景石','流线型车壳','动车组玻璃','涂装与腰线','bush','石刻','紫藤'):
  me.shade_smooth()
  if hasattr(me,'set_sharp_from_angle'):me.set_sharp_from_angle(angle=.962)
 if me.validate(verbose=False):log.append('mesh_fixed '+name)
 return me
# Original geometry has its own calibrated transformations; only data-linked details are reused.
choices={'@tree':[],'@bike':[],'@car':[],'@bush':[],'@flower':[]}
for o in list(orig.all_objects):
 if o.type!='MESH' or o.hide_render:continue
 if o.name.startswith('园景  |  乔木'):choices['@tree'].append(o)
 if o.name.startswith('园景  |  灌木'):choices['@bush'].append(o)
 if o.name.startswith('园景  |  花丛'):choices['@flower'].append(o)
 if o.name.startswith('电动 '):choices['@bike'].append(o)
 if o.name.startswith('小汽车  | '):choices['@car'].append(o)
calligraphy=next(o for o in orig.all_objects if o.name.startswith('L  ·  题字'))
crest=next(o for o in orig.all_objects if o.name.startswith('L  ·  校徽'))
parked=list(choices['@bike'])
info('seed library',{k:len(v)for k,v in choices.items()})
for group in data['groups']:
 code=group['code'];nm=group['name']
 if code[0]=='Y':
  people[code]=(group,{sec['id']:getMesh(sec,code+'  |  '+sec['id'])for sec in group['meshes']})
  continue
 if code[0]=='X':
  assert len(group['meshes'])==2,code
  prototype=b.data.collections.new(code+'  |  '+nm)
  prototype.instance_offset=(0.,0.,0.);prototypes[code]=prototype
  for sec in group['meshes']:
   quick=sec['id']=='视口简模'
   part_name=prototype.name+(' · 视口' if quick else ' · 渲染')
   copy=add(part_name,getMesh(sec,part_name),prototype)
   copy.hide_viewport=not quick;copy.hide_render=quick
  continue
 C=bundles[code]=collection(code+'  '+nm,roots[code[0]])
 parent=controls[code]=add(code+'  ·  '+nm+'  |  整组移动',None,C)
 parent.empty_display_size=1.44;parent.empty_display_type='PLAIN_AXES';parent.location=world(group['at']);parent.show_in_front=False
 parent['索引']=code;parent['来源']=group['source'];parent['说明']=group['desc']
 if group.get('bind'):
  parent.parent=controls[group['bind']];parent.location=Vector((0,0,0))
 C['类别']=group['typ'];C['来源']=group['source']
 for sec in group['meshes']:
  name=code+'  |  '+nm.split(' · ')[0]+'  ·  '+sec['part']
  me=getMesh(sec,name);o=add(name,me,C,parent)
  if group.get('precision') and sec['id'] in ('body','door','wall','栏板与檐口','花岗岩踏步','门厅配套','门厅饰面','外墙板','屋面收边','窗间墙','花池与坐凳','入口石框','弧形门楣','石材饰面','石柱与基座','陶砖墙身','屋面女儿墙','悬挑雨篷','洞口石材','木饰面基层','廊下梁格','石材基座','玻璃窗台','基教门廊','框架与遮阳'):
   beve=o.modifiers.new('石材与金属收边','BEVEL');beve.width=.018 if sec['id']=='body' else .008
   beve.segments=2;beve.limit_method='ANGLE';beve.angle_limit=.62;beve.harden_normals=True;beve.show_viewport=False
  elif not group.get('precision') and sec['id'] in ('body','roof','door','wall','stairs','sign') and len(me.polygons)<24000:
   bvel=o.modifiers.new('外角细倒角','BEVEL');bvel.width=.033 if sec['id']=='body' else .012
   bvel.segments=2 if sec['id']=='body' else 1;bvel.limit_method='ANGLE';bvel.angle_limit=.55;bvel.harden_normals=True
   bvel.show_viewport=False
 for lab in group['labels']:texts.append((code,lab))
 for item in group['items']:pending.append((code,item))
info('mesh datablocks',len(b.data.meshes),'signs',len(texts),'instances',len(pending))
fonts={}
for font,fn in {'kai':'simkai.ttf','hei':'msyhbd.ttc','script':'STXINGKA.TTF','song':'simsun.ttc','li':'STLITI.TTF','wei':'STXINWEI.TTF'}.items():
 path=Path('C:/Windows/Fonts')/fn
 if path.exists():fonts[font]=b.data.fonts.load(str(path),check_existing=True)
if not fonts:raise RuntimeError('需中文字体')
if 'kai' not in fonts:fonts['kai']=next(iter(fonts.values()))
def raw_label(lab):
 sm=lab['style']
 if sm in ('sealname','seal'):
  o=calligraphy if sm=='sealname' else crest
  v=np.array([tuple(x.co)for x in o.data.vertices])
  v=v[:,[0,2,1]];v[:,2]*=-1
  fa=[list(p.vertices)for p in o.data.polygons]
  if sm=='sealname':
   # The original campus sign is compact. Letterspacing is independent of glyph width.
   x=v[:,0];mn,mx=min(x),max(x);pitch=(mx-mn)/7.0
   xx=np.linspace(mn,mx,8)
   for j in range(1,7):
    cand=np.linspace(xx[j]-.32*pitch,xx[j]+.32*pitch,105)
    cuts=[]
    edges=np.array([e.vertices[:] for e in o.data.edges])
    lo=np.min(x[edges],axis=1);hi=np.max(x[edges],axis=1)
    for a in cand:cuts.append(np.sum((lo<a)&(hi>a))*.2+abs(a-xx[j]))
    xx[j]=cand[np.argmin(cuts)]
   glyphs=np.digitize(x,xx[1:-1])
   for i in range(7):
    sel=glyphs==i
    if not np.any(sel):continue
    ctr=np.mean([x[sel].min(),x[sel].max()])
    x[sel]=(x[sel]-ctr)*.97+(i-3)*1.34
  return v,fa,list(o.data.materials)if sm=='seal'else None,[p.material_index for p in o.data.polygons]if sm=='seal'else None
 cu=b.data.curves.new('字形母版','FONT');cu.body=lab['s'];cu.align_x='CENTER';cu.align_y='CENTER';cu.font=fonts.get(sm,fonts['kai']);cu.extrude=.031;cu.resolution_u=5;cu.space_character=1.036
 o=add('字形',cu,temp)
 return o,cu
temp=collection('临时字形')
caches={}
for _,lab in texts:
 key=(lab['style'],lab['s'])
 if key not in caches:caches[key]=raw_label(lab)
b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
for key,pair in list(caches.items()):
 if len(pair)==4:continue
 o,cu=pair
 ev=o.evaluated_get(dg);m=ev.to_mesh()
 v=np.array([tuple(x.co)for x in m.vertices]);fa=[list(p.vertices)for p in m.polygons]
 ev.to_mesh_clear()
 caches[key]=(v,fa,None,None)
for code,lab in texts:
 vs,fa,slots,mats=caches[(lab['style'],lab['s'])]
 if not len(vs):raise RuntimeError(lab)
 span=vs.max(axis=0)-vs.min(axis=0);vs=(vs-(vs.max(axis=0)+vs.min(axis=0))*.5)/np.maximum(span,.00001)
 w,h,D=lab['w'],lab['h'],lab['depth'];a=lab['a']
 v=vs*np.array([w,h,D])
 # local horizontal along +E, local vertical +Z and the normal +S.
 vv=np.stack([v[:,0]*sin(a)+v[:,2]*cos(a),v[:,0]*cos(a)-v[:,2]*sin(a),v[:,1]],axis=1)
 if 'basis' in lab:vv=(v@np.array(lab['basis']))[:,[1,0,2]]
 m=b.data.meshes.new('字  |  '+lab['s']);m.from_pydata(vv.tolist(),[],fa);m.update()
 if slots:
  for ma in slots:m.materials.append(ma)
  m.polygons.foreach_set('material_index',np.array(mats,'i'))
 else:m.materials.append(mat(lab['k']))
 o=add(code+'  ·  题字  |  '+lab['s'],m,bundles[code],controls[code])
 o.location=world(lab['at'])-controls[code].location
b.data.batch_remove(list(temp.objects)+[temp])
info('converted fonts',len(caches))
for j,(code,(master,x,y,z,a,sc,tag)) in enumerate(pending):
 pr=controls[code];C=bundles[code];nm=code+'  ·  '+(tag or master)+' '+str(j+1).zfill(4)
 if master.startswith('@'):
  base=rng.choice(choices[master]);o=base.copy();o.parent=pr;o.matrix_parent_inverse=Matrix.Identity(4);C.objects.link(o)
  o.name=nm;o.hide_render=False;o.hide_viewport=False
  if master=='@bike':parked.append(o)
  rot=pi/2-a if master in ('@car','@bike') else -a
  scl=(sc[0],sc[1],sc[2])
 else:
  o=add(nm,None,C,pr);o.instance_type='COLLECTION';o.instance_collection=prototypes[master];o.empty_display_size=.178
  rot=-a;scl=(sc[1],sc[0],sc[2])
 o.rotation_mode='XYZ';o.rotation_euler=(0.,0.,rot)
 o.scale=scl;o.location=Vector((y,x,z))-pr.location
import vehicle_lod
vehicle_lod.make(parked,scene,info)
info('instance pass',len(scene.objects))

# Studio plinth and lamps are also visible when there are no external images on disk.
cs=collection('00  取景相机  |  P01 起',tag='COLOR_02')
cams={}
for nm,pos,look,lens,ort in shots:
 ca=b.data.cameras.new(nm);o=add(nm,ca,cs);o.location=world(pos);o.rotation_euler=(world(look)-world(pos)).to_track_quat('-Z','Y').to_euler()
 if pos[:2]==look[:2]:o.rotation_euler=(0,0,pi*.5)
 ca.lens=lens;ca.sensor_width=36;ca.clip_start=.16 if not ort else 6;ca.clip_end=5600;ca.display_size=2.05;ca.passepartout_alpha=.946
 if ort:ca.type='ORTHO';ca.ortho_scale=ort
 cams[nm.split()[0]]=o;o['目标']=[float(t) for t in world(look)]
scene.camera=cams['P01']
def bounce(n,p,look,w,h,strength):
 ld=b.data.lights.new(n,'AREA');ld.shape='RECTANGLE';ld.size=w;ld.size_y=h;ld.energy=strength;ld.color=(.956,.982,1)
 lo=add(n,ld,cs);lo.location=world(p);lo.rotation_euler=(world(look)-lo.location).to_track_quat('-Z','Y').to_euler()
 if n.startswith(('基教','图书馆','一教','春晖楼','开元楼','沁园')):
  lo.visible_glossy=False;lo.visible_transmission=False
  ld.specular_factor=0.
bounce('林下补光 · 石刻',(96.146,111.914,5.656),(90.897,111.856,2.659),6.772,3.623,471.3)
bounce('沁园 · 双池漫反射',(135.714,112.222,6.007),(127.811,111.856,6.556),5.485,6.933,243.75)
bounce('基教 · 北门前坪漫反射',(359.692,-1.046,4.186),(360.1,14.06,4.5),14.741,4.22,268.34)
bounce('基教 · 南门台阶漫反射',(360.1,77.38,3.904),(360.1,65.1,4.1),12.386,4.138,197.98)
bounce('春晖楼 · 门廊地坪漫反射',(495.792,192.177,3.798),(496.821,176.02,6.667),15.019,6.314,524.49)
bounce('开元楼 · 门阶漫反射',(496.388,254.597,2.52),(496.782,247.621,3.41),8.415,2.667,138.5)
bounce('图书馆 · 石阶漫反射',(155.327,77.315,2.542),(154.923,67.536,1.884),7.062,2.946,211.21)
sun=next(o for o in scene.objects if o.type=='LIGHT' and o.data.type=='SUN')
sun.name='日光  |  石家庄 · 西南斜照';sun.rotation_euler=Vector((-.61,.725,-1.32)).to_track_quat('-Z','Y').to_euler();sun.data.energy=2.665;sun.data.angle=.054;sun.data.color=(1.,.907,.785)
bg=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
bg.inputs['Strength'].default_value=.698
if 'proof' in argv:
 m=b.data.meshes.new('核验底面');m.from_pydata([(-300,-120,-.395),(280,-120,-.395),(280,710,-.395),(-300,710,-.395)],[],[(0,1,2,3)])
 m.materials.append(mat('pav'));add('核验底面',m,cs)
scene.render.engine='CYCLES';scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=3;scene.cycles.glossy_bounces=2
scene.cycles.samples=40;scene.cycles.use_adaptive_sampling=True;scene.cycles.adaptive_threshold=.022;scene.cycles.use_denoising=True
scene.cycles.device='GPU';scene.render.use_persistent_data=False
scene.render.resolution_x=3200;scene.render.resolution_y=1920;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.filepath='//渲染/全景_'
scene.view_settings.exposure=.0;scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast';scene.render.film_transparent=False
scene['范围']='石家庄铁道大学 · 校本部｜外观展示，建筑与树木为实景近似'
scene['新增相机']='P01 全景  ·  P02 北向总平  ·  P03 校门  ·  P06 基础教学大楼  ·  P07 春晖楼'
scene['坐标说明']='米；原点为18栋中塔楼，+X 顺校园向南，+Y 顺校园向东，+Z 向上。'
scene['资产来源']='20 西区为 18 栋西门更新 01 主版，去掉示意远景。其余为本部外观项目。'
b.context.view_layer.update()
for screen in b.data.screens:
 for ar in screen.areas:
  if ar.type!='VIEW_3D':continue
  sp=ar.spaces.active
  if screen.name not in ('Layout','Layout.001'):
   sp.clip_end=4800;continue
  sp.shading.type='SOLID';sp.shading.light='STUDIO';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
  sp.shading.show_shadows=False;sp.shading.show_specular_highlight=True
  sp.overlay.show_overlays=False;sp.show_region_ui=False
  sp.clip_end=5000;sp.lens=52;sp.region_3d.view_camera_zoom=0
  near=screen.name=='Layout.001'
  sp.clip_start=.07 if near else .35
  sp.region_3d.view_perspective='PERSP' if near else 'ORTHO'
  cam=cams['P117'] if near else cams['P01']
  sp.region_3d.view_location=Vector(cam['目标'])
  sp.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
  sp.region_3d.view_distance=22 if near else 819
scene.cursor.location=(42,184,0)
for te in list(b.data.texts):
 if not te.name.startswith('原工程'):te.name='原工程 · '+te.name
guide=b.data.texts.new('00 先读我 · 校本部')
guide.write("""石家庄铁道大学   SHIJIAZHUANG TIEDAO UNIVERSITY
校本部  /  建筑外景与园林沙盘

本版精修    B02 基础教学大楼    E15 学一食堂    E16 学二食堂    E17 综合餐厅
             A01 南门    A02 第一教学楼    C01 图书馆    D01 春晖楼    D02 开元楼    H01 沁园世纪钟与双池
             P113 至 P128 为新增机位，正门可先看 P114、P115、P117、P119、P122。
             灰缝、陶砖、石材、玻璃反射等以 Cycles 渲染为准。

01  从哪里看

打开时处于「校园总览」工作区。「楼下近景」保留适合地面观察的裁剪距离。
右上角的场景下拉框可以切换五种视图。主体几何和材质共用，编辑一处会同步。
  石家庄铁道大学   主校园沙盘。P01 为全景，P02 为校内北向总平。
  扩展            P70 展示东门与家属区，P76 为扩展总平。
  漫游            增加周边城市轮廓，适合楼下和低空拍摄。默认 P113 俯瞰基教。P77 为南门上空。
  旧馆对照        P98 为旧游泳教学场、体育馆与机械楼南配楼的对照视角。\n  放映            T00 是动画相机。24 帧每秒，共 2088 帧，时间线上有 22 段标记。

在「场景属性」的摄影机栏键入 P 编号选择机位，数字小键盘 0 切换相机视角。
F12 渲染单张。查看动画时先切到放映场景，回到第 1 帧，按空格键播放。
原工程的 01 至 38 等数字相机也保留在西区集合里。
P69 至 P76 和 P109 需要「扩展」或「漫游」。看远景建议使用「漫游」。

02  怎么改

楼名可在大纲视图搜索。选名称带「整组移动」的空物体，可同时移动墙身与门窗。
按数字小键盘小数点聚焦选中对象。可用右上角的叠加层图标显示编辑辅助。
视口的树木和电动车为简模。F12 自动换用细节网格。行人只在放映场景的 36 集合。
关闭 31 下的 L02 隐藏摄影台。关闭 L08 可移除列车，放映场景中的列车由 T01 控制。
4、5、7、8 号楼的阳台封闭方案为可选示意，默认关闭。打开时需同步切换显示器和相机图标。
调色由材质控制，未使用外链底图。环境天空已打包。单位为米。
原点为 18 栋中塔楼，+X 顺校园向南，+Y 顺校园向东，+Z 向上。

03  资料与边界

20 西区沿用用户的 18 栋西门更新主版，移除旧远景占位。其余部分为本次外观重建。
建筑依据公开影像、骑行录像和卫星外廓近似，年代不同的部分参照可见外观。
F04、F05 取自学校 2026 年 1 月 15 日公布的融创和活动中心方案及影像。\n旧馆对照保留同址较早影像中的 U01 至 U03，仅替换该院落，周围道路按现有模型共用。\n三教保留照片中的旧楼。远楼与商铺为配景。无室内、测绘精度或权属边界保证。
详细依据和差异见同目录的使用说明。楼组空物体也带有资料来源和说明。

04  相机索引

""" + '\n'.join(i[0]for i in shots)+'\n\n05  集合与依据\n\n'+'\n'.join(g['code']+'  '+g['name']+'   '+g['source']for g in data['groups']if not g['code'].startswith(('X','Y'))))
for image in b.data.images:
 if image.source=='FILE'and image.packed_file:
  image.filepath_raw='//内嵌环境/'+Path(image.filepath).name
  assert image.packed_file
if 'S' in roots:
 city=scene.copy();city.use_fake_user=True;city.name='漫游  |  校本部与城市远景'
 city['范围']='以校内为主，周边街区概略，天际线仅用作构图。'
 city.camera=cams['P113'];city.render.filepath='//渲染/漫游_'
 from aerial import blend_surroundings
 blend_surroundings(city)
 if 'U' in roots:
  earlier=city.copy();earlier.use_fake_user=True;earlier.name='旧馆对照  |  游泳教学场与原体育馆'
  earlier['范围']='保留较早实景中的泳池、机械楼南配楼和体育教学馆。周围环境沿用主模型。'
  earlier.camera=cams['P98'];earlier.render.filepath='//渲染/旧馆_'
  earlier.collection.children.unlink(roots['F'])
  F=b.data.collections.new('26  西北教学与训练 · 共享部分')
  earlier.collection.children.link(F)
  for code in ['F01','F02','F03']:F.children.link(bundles[code])
  city.collection.children.unlink(roots['U'])
  scene.collection.children.unlink(roots['U'])
 scene.collection.children.unlink(roots['S'])
 info('city scene',len(city.objects))
if 'N' in roots:
 ext=scene.copy();ext.use_fake_user=True;ext.name='扩展  |  校本部、东门与家属区'
 assert ext.collection!=scene.collection and ext.collection.children.get(roots['N'].name)==roots['N']
 scene.collection.children.unlink(roots['N'])
 ext.camera=cams['P70'];ext.render.filepath='//渲染/东门_'
 ext['范围']='延伸至胜利北街口的环境和家属院背景，地块轮廓不代表学校产权红线。'
 assert b.context.window.scene==scene
 info('extended scene',len(ext.objects))
if 'S' in roots and 'static' not in argv:
 from filmsetup import setup
 import casting
 cast=lambda film,cc:casting.install(film,cc,people)
 film=setup(city,cast if people else None)
 from filmplan import PLAN
 guide.write('\n\n06  放映时间线\n\n'+'\n'.join('%s  %04d — %04d   %s'%(k,r['start'],r['end'],r['name'])for k,r in PLAN.items()))
 info('film scene',len(film.objects),'cast types',len(people))
b.context.preferences.filepaths.save_version=0
b.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
b.context.view_layer.update()
info('FINAL',len(scene.objects),'objects',len(b.data.meshes),'meshes','warnings',log[:12])
(root/'工作'/'核验'/'装配检查.json').write_text(json.dumps(log,ensure_ascii=False),'utf8')
b.ops.wm.save_as_mainfile(filepath=str(out),compress=True,check_existing=False,relative_remap=False)
info('saved',out)

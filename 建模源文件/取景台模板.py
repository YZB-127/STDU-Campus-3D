"""铁大 · 校园取景台   |   Blender 5.3

在校本部主工程中打开「脚本」工作区，将本文件作为文本打开，按 Alt+P 运行。
回到 3D 视图，N 键 → 铁大。只在当前进程注册。退出 Blender 后自动失效。
不会保存文件或修改几何。切换机位会设置活动场景与相机，切换片段还会跳到相应帧。
"""
import bpy
import math
import unicodedata
from mathutils import Vector

# Compact index generated from the same catalog as the offline guide.
PLACES,PHOTOS,TAKES = {},{},{}  # STDU_DATA
CHAPTERS=list(TAKES)
ALL={**PLACES,**PHOTOS,**TAKES}
GROUPS=list(dict.fromkeys(v['group'] for v in PLACES.values()))
PAGESIZE=8
SCENES=('石家庄铁道大学','扩展','漫游','放映','旧馆对照')
OLD={'OLD98':'P98','OLD32':'P32'}
def scene_at(index):
    return next((scene for scene in bpy.data.scenes if scene.name.startswith(SCENES[index]+'  |')),None)
def supported():
    return all(scene_at(i) for i in range(5)) and '00 先读我 · 校本部' in bpy.data.texts
def clean(value):
    return ''.join(ch for ch in unicodedata.normalize('NFKC',value).lower() if ch.isalnum())
def matches(kind,filter_id,query):
    import re
    q=clean(query)
    numbers='0-9零〇一二三四五六七八九十两'
    numbered=re.fullmatch('['+numbers+']+号?(?:公寓|宿舍|栋|舍|楼|院)',q)
    exact=re.compile('(?:^|[^'+numbers+'])'+re.escape(q)) if numbered else None
    source=(PLACES,PHOTOS,TAKES)[int(kind)]
    is_id=q[:1].isascii() and q[1:].isdecimal() if len(q)>1 else False
    if is_id:
        label=q[0].upper()+str(int(q[1:])).zfill(2)
        if label in ALL:return [label]
    if q.isdecimal() and kind in {'1','2'}:
        key=('P' if kind=='1' else 'T')+str(int(q)).zfill(2)
        if key in ALL:return [key]
    ans=[]
    for code,entry in source.items():
        if not q and kind=='0' and filter_id!='all' and entry['group']!=GROUPS[int(filter_id)]:continue
        title=clean(entry['title'])
        target=title+clean(entry.get('aliases','')+entry.get('group',''))
        for ref in entry.get('links',[]):
            if ref in PLACES:target+=clean(PLACES[ref]['title']+PLACES[ref]['aliases'])
        if exact and not exact.search(target):continue
        if not q:rank=0
        elif title==q:rank=-1
        elif q in [clean(a)for a in entry.get('aliases','').split()]:rank=0
        elif title.startswith(q):rank=1
        elif q in target:rank=2
        elif q in clean(code):rank=3
        else:continue
        ans.append((rank,code))
    return [item[1]for item in sorted(ans,key=lambda p:p[0])]
def page_zero(self,_context):self.page=0
class STDU_PG_index(bpy.types.PropertyGroup):
    kind:bpy.props.EnumProperty(name="浏览",items=[("0","地点","按楼名、别名或编号查找位置"),("1","机位","128 张图对应的静态相机"),("2","影片","22 个放映片段")],default="0",update=page_zero,options={'SKIP_SAVE'})
    group:bpy.props.EnumProperty(name="分区",items=[("all","全部地点","")]+[(str(i),label,"")for i,label in enumerate(GROUPS)],default="all",update=page_zero,options={'SKIP_SAVE'})
    query:bpy.props.StringProperty(name="搜索",description="试试基教、十八栋、9号楼、P43、T05。回车确定",default="",update=page_zero,options={'SKIP_SAVE'},maxlen=48)
    page:bpy.props.IntProperty(default=0,min=0,options={'SKIP_SAVE'})
    selected:bpy.props.StringProperty(default="",options={'SKIP_SAVE'})
class STDU_OT_page(bpy.types.Operator):
    bl_idname="stdu.page"
    bl_label="翻页"
    bl_description="在匹配结果中翻页"
    delta:bpy.props.IntProperty()
    def execute(self,context):
        state=context.window_manager.stdu_campus5
        state.page=max(0,state.page+self.delta)
        return {'FINISHED'}
def scene_for(key):
    if key in OLD:return 4
    if key in PLACES:return 1 if PLACES[key]['ext']else 0
    if key in TAKES:return 3
    if key in ('P01','P02','P17'):return 0
    if key in ('P70','P74','P75','P76'):return 1
    return 2
def get_camera(scene,key):
    name='T00' if key in TAKES else OLD.get(key,key)
    return next((o for o in scene.objects if o.type=='CAMERA' and o.name.startswith(name+' ')),None)
def controller(scene,key):
    return next((o for o in scene.objects if o.type=='EMPTY'and o.name.startswith(key+' ') and '整组移动'in o.name),None)
def navigate(ctx,key,select=False):
    if key not in ALL and key not in OLD:raise ValueError("查不到此编号。")
    if not supported():raise ValueError("请先打开校本部主工程。")
    if ctx.mode!='OBJECT':raise ValueError("请先切到物体模式。")
    if not ctx.area or ctx.area.type!='VIEW_3D':raise ValueError("请从 3D 视图的铁大侧栏操作。")
    space=ctx.space_data
    if space.local_view or space.region_quadviews:raise ValueError("请先退出局部视图或四视图。")
    if space.lock_object or space.lock_cursor:raise ValueError("请先解除视图锁定。")
    if ctx.screen.is_animation_playing:raise ValueError("请先暂停时间轴。")
    scene=scene_at(scene_for(key))
    cam=get_camera(scene,key) if key not in PLACES else None
    if key not in PLACES and not cam:raise ValueError("相机不存在或名称已改。")
    ctrl=controller(scene,key) if select else None
    if select and not ctrl:raise ValueError("该地点沿用原集合，请在大纲视图按名称查找。")
    if ctx.window.scene!=scene:ctx.window.scene=scene
    space=ctx.space_data
    region=space.region_3d
    space.lock_camera=False
    if key in PLACES:
        p=PLACES[key]
        east,south=p['at']
        height=min(p['height'],112.)
        r=max(44.,p['size'])
        view=p['view']
        azi,elev=view[:2] if view else (.32,.51)
        direction=Vector((math.cos(azi)*math.cos(elev),math.sin(azi)*math.cos(elev),math.sin(elev)))
        region.view_perspective='PERSP'
        width=max(1.,ctx.area.width-sum(a.width for a in ctx.area.regions if a.type in ('UI','TOOLS')))
        aspect=max(1.,width/max(1.,ctx.area.height))
        framing=math.radians(view[4] if len(view)>4 else 34.)
        space.lens=min(81.,max(27.,36./(aspect*math.tan(framing*.5))))
        dist=max(42.,r*1.80,height*2.72,r/(aspect*.51))
        if len(view)>2:dist=view[2]*(1 if view[2]<=46 else max(1.,min(2.24,1.16/aspect)))
        space.clip_end=max(5000.,dist*2.9)
        space.clip_start=min(space.clip_start,.20 if r<300 else .64)
        region.view_location=(view[6] if len(view)>6 else south,view[5] if len(view)>5 else east,view[3] if len(view)>3 else max(1.6,.45*height))
        region.view_rotation=(-direction).to_track_quat('-Z','Y')
        region.view_distance=dist
        region.view_camera_offset=(0.,0.)
        if select:
            ctx.view_layer.update()
            if ctrl.name not in ctx.view_layer.objects or not ctrl.visible_get()or ctrl.hide_select:raise ValueError("该楼组当前被隐藏或锁定。")
            for obj in list(ctx.selected_objects):obj.select_set(False)
            ctrl.select_set(True)
            ctx.view_layer.objects.active=ctrl
    else:
        if key in TAKES:scene.frame_set(TAKES[key]['frame'])
        scene.camera=cam
        space.camera=cam
        region.view_camera_zoom=0
        region.view_camera_offset=(0.,0.)
        region.view_perspective='CAMERA'
    ctx.window_manager.stdu_campus5.selected=key
    ctx.area.tag_redraw()
class STDU_OT_go(bpy.types.Operator):
    bl_idname="stdu.go"
    bl_label="转到校园位置"
    bl_description="地点会跳到斜俯视。P 号切换到静态相机，T 号跳到放映片段"
    key:bpy.props.StringProperty()
    select_control:bpy.props.BoolProperty(default=False,options={'HIDDEN'})
    @classmethod
    def description(cls,context,props):
        code=props.key
        if code in OLD:return OLD[code]+' 旧场馆。与融创方案使用相同的相机，方便切换对照。'
        if props.select_control:return "只选中该组的父级空物体，不会移动它"
        label=ALL.get(code,{}).get("title","")
        return code+"  "+label+"  /  "+("定位到此处" if code in PLACES else "切换片段并定位到首帧" if code in TAKES else "切换到该相机和对应场景")
    def execute(self,context):
        try:navigate(context,self.key,self.select_control)
        except (ValueError,RuntimeError) as err:
            self.report({'WARNING'},str(err))
            return {'CANCELLED'}
        return {'FINISHED'}
def button(layout,key,title=None,icon='NONE',mark=False,select=False):
    op=layout.operator("stdu.go",text=title or key+"  "+ALL[key]["title"],icon=icon,depress=mark)
    op.key=key;op.select_control=select
def series(layout,keys):
    for i in range(0,len(keys),3):
        row=layout.row(align=True)
        for key in keys[i:i+3]:button(row,key,key)
class STDU_PT_view(bpy.types.Panel):
    bl_idname='STDU_PT_view'
    bl_label='校园取景台'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='铁大'
    @classmethod
    def poll(cls,context):return supported()
    def draw(self,context):
        layout=self.layout
        state=context.window_manager.stdu_campus5
        row=layout.row(align=True)
        for k,label in [('P01','本部'),('P70','含东门'),('P76','总图')]:button(row,k,label)
        for old,current,mode in [('OLD98','P98','俯视'),('OLD32','P32','街景')]:
            row=layout.row(align=True)
            button(row,current,'融创 · '+mode,mark=state.selected==current)
            button(row,old,'旧馆 · '+mode,mark=state.selected==old)
        layout.separator(factor=.6)
        layout.row().prop(state,'kind',expand=True)
        layout.prop(state,'query',text='',icon='VIEWZOOM')
        if state.kind=='0' and not state.query:layout.prop(state,'group',text='')
        ls=matches(state.kind,state.group,state.query)
        page=min(state.page,max(0,(len(ls)-1)//PAGESIZE))
        column=layout.column(align=True)
        for k in ls[page*PAGESIZE:(page+1)*PAGESIZE]:
            icon='CAMERA_DATA'if k in PHOTOS else 'PLAY'if k in TAKES else 'EMPTY_AXIS'
            button(column,k,icon=icon,mark=k==state.selected)
        if not ls:layout.label(text='换个楼名或编号试试',icon='INFO')
        if ls:
            last=(len(ls)-1)//PAGESIZE
            row=layout.row(align=True)
            sub=row.row(align=True);sub.enabled=page>0
            sub.operator('stdu.page',text='',icon='TRIA_LEFT').delta=-1
            row.label(text=f"{page+1} / {last+1}  ·  {len(ls)} 项")
            sub=row.row(align=True);sub.enabled=page<last
            sub.operator('stdu.page',text='',icon='TRIA_RIGHT').delta=1
        key=state.selected
        if key in OLD:
            box=layout.box()
            box.label(text="旧馆对照  ·  "+OLD[key])
            button(box,OLD[key],'同一机位看融创方案',icon='CAMERA_DATA')
            return
        if not key in ALL:return
        d=ALL[key]
        box=layout.box()
        box.label(text=key+'  '+d['title'])
        if key in PLACES:
            if not key.startswith('W'):button(box,key,'选中楼组控制物',icon='RESTRICT_SELECT_OFF',select=True)
            series(box,d['shots'])
            for k in TAKES:
                if key in TAKES[k]['links']:button(box,k,icon='PLAY')
        else:
            seq=list(PHOTOS) if key in PHOTOS else CHAPTERS
            index=seq.index(key)
            row=box.row(align=True)
            button(row,seq[index-1],'上一镜',icon='PREV_KEYFRAME')
            button(row,seq[(index+1)%len(seq)],'下一镜',icon='NEXT_KEYFRAME')
            if key in TAKES:box.label(text=f"首帧  {d['frame']}   /   空格播放")
            for k in d['links'][:5]:button(box,k,icon='EMPTY_AXIS')
CLASSES=(STDU_PG_index,STDU_OT_page,STDU_OT_go,STDU_PT_view)
def unregister():
    if hasattr(bpy.types.WindowManager,'stdu_campus5'):del bpy.types.WindowManager.stdu_campus5
    for cls in reversed(CLASSES):
        old=getattr(bpy.types,cls.__name__,None)
        if old and getattr(old,'is_registered',False):bpy.utils.unregister_class(old)
def register():
    unregister()
    for cls in CLASSES:bpy.utils.register_class(cls)
    bpy.types.WindowManager.stdu_campus5=bpy.props.PointerProperty(type=STDU_PG_index,options={'SKIP_SAVE'})
if __name__=='__main__':
    register()
    print("校园取景台已就绪。回到 3D 视图按 N，选择「铁大」。")

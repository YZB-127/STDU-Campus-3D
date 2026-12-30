"""Headless regression for selection, native camera routing, chapter frames and search."""
from pathlib import Path
import bpy as b,sys,runpy,json,math
root=Path(__file__).resolve().parent.parent
file=root/'成果/工具/校园取景台.py'
n=runpy.run_path(str(file),run_name='__main__')
assert n['supported']()
data=b.data;ctx=b.context
def out(*args):print(*args,flush=True)
out('screen',ctx.screen.name,'window',ctx.window, 'mode',ctx.mode)
n=runpy.run_path(str(file),run_name='__main__')
state=ctx.window_manager.stdu_campus5
icons=b.types.UILayout.bl_rna.functions['operator'].parameters['icon'].enum_items.keys()
for icon in ['VIEWZOOM','CAMERA_DATA','PLAY','EMPTY_AXIS','INFO','TRIA_LEFT','TRIA_RIGHT','RESTRICT_SELECT_OFF','PREV_KEYFRAME','NEXT_KEYFRAME']:
 assert icon in icons,icon
a=next(a for a in ctx.screen.areas if a.type=='VIEW_3D')
reg=next(r for r in a.regions if r.type=='WINDOW')
out('3D',a,a.width,a.height,'screen',reg)
res={}
def lookup(kind,word,wanted):
 state.kind=kind
 state.query=word
 ls=n['matches'](state.kind,state.group,state.query)
 assert wanted in ls,(word,ls)
 res[word]=ls[:9]
for kind,q,k in [('0','基教','B02'),('0','学一','E15'),('0','学二','E16'),('0','第二餐厅','E16'),('1','P119','P119'),('0','十八栋','W01'),('0','P43','P43'),('1','图书馆','P21'),('0','9号楼','E09'),('0','T4','T04'),('0','ｐ０２','P02'),('2','西门','T02'),('0','融创','F04'),('0','体育馆','F05')]:lookup(kind,q,k)
assert set(n['matches']('0','all',''))==set(n['PLACES'])
assert set(n['matches']('1','all',''))==set(n['PHOTOS'])
assert set(n['matches']('2','all',''))==set(n['TAKES'])
state.query="";state.kind="0"
out('found',res)
count=0;selected=0
with ctx.temp_override(window=ctx.window,area=a,region=reg):
 def call(k,sel=False):
  global count
  result=b.ops.stdu.go('EXEC_DEFAULT',key=k,select_control=sel)
  assert 'FINISHED' in result,(k,result)
  assert ctx.window.scene==n['scene_at'](n['scene_for'](k))
  assert ctx.window_manager.stdu_campus5.selected==k
  count+=1
 for k,p in n['PLACES'].items():
  use=k[0]!='W'
  call(k,use)
  r=ctx.space_data.region_3d
  east,south=p['at']
  view=p.get('view')or []
  if len(view)>6:east,south=view[5:7]
  assert r.view_perspective=='PERSP'and abs(r.view_location.x-south)<.001 and abs(r.view_location.y-east)<.001,(k,r.view_location)
  if use:
   assert ctx.active_object and ctx.active_object.name.startswith(k+' '),k
   assert ctx.active_object.select_get()
   selected+=1
 out('placed',count,selected)
 for k in n['PHOTOS']:
  call(k)
  assert ctx.scene.camera and ctx.scene.camera.name.startswith(k+' '),(k,ctx.scene.camera)
  assert ctx.space_data.camera==ctx.scene.camera and ctx.space_data.region_3d.view_perspective=='CAMERA'
 out('cameras',count)
 for old,current in n['OLD'].items():
  call(current)
  ca=ctx.scene.camera
  assert any(o.name.startswith('F04 ') for o in ctx.scene.objects)
  call(old)
  assert ctx.scene.camera==ca and ctx.scene.name.startswith('旧馆对照')
  assert any(o.name.startswith('U01 ') for o in ctx.scene.objects)
  assert not any(o.name.startswith('F04 ') for o in ctx.scene.objects)
  call(current)
  assert ctx.scene.camera==ca and ctx.scene.name.startswith('漫游')
 for k,p in n['TAKES'].items():
  call(k);assert ctx.scene.camera.name.startswith('T00 ')
  assert ctx.scene.frame_current==p['frame']and ctx.scene.timeline_markers.find_frame(p['frame']) if hasattr(ctx.scene.timeline_markers,'find_frame')else any(m.frame==p['frame'] for m in ctx.scene.timeline_markers)
  assert ctx.scene.frame_current==p['frame']
 call('P01');call('W01');call('P76');call('T01');call('P02')
 assert b.ops.stdu.page('EXEC_DEFAULT',delta=1)=={'FINISHED'} and state.page==1
 state.query='南门';assert state.page==0
out('all operations',count)
n['unregister']()
assert not hasattr(b.types.WindowManager,'stdu_campus5')
assert not getattr(b.types,'STDU_PT_view',None)
summary={'search':res,'operations':count,'selected':selected,'places':len(n['PLACES']),'P':len(n['PHOTOS']),'T':len(n['TAKES'])}
(root/'工作/核验/取景台验收.json').write_text(json.dumps(summary,ensure_ascii=False,indent=1),'utf8')
out('panel registration, aliases, navigation and unregister PASS')

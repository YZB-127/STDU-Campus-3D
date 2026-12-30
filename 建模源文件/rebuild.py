"""Rebuild a fresh, self-contained native scene from the west file and parametric campus source.
Outputs are kept separate from the working model and user deliverables. No external service is called.
"""
from pathlib import Path
import argparse,datetime,shutil,subprocess,sys,json,os,hashlib
here=Path(__file__).resolve().parent
root=here.parent
westname='01_18栋_德馨食堂与院内停车_通道清空版_西门更新.blend'
source_hash='5694e245111cdaf5c5a0e6b4dcebcdf6192341c63dac197a4cf1a66892014c20'
def find(path,possibles,helpflag):
 if path:
  p=Path(path).expanduser().resolve()
  if p.is_file():return p
  raise FileNotFoundError(p)
 for p in possibles:
  if p and Path(p).is_file():return Path(p).resolve()
 raise FileNotFoundError('请提供 '+helpflag+' 路径')
def main():
 ap=argparse.ArgumentParser(description='从西区原作和参数脚本建立全新的校本部工程')
 ap.add_argument('--west',help='已有西区原始 BLEND')
 ap.add_argument('--blender',help='Blender 5.3 的可执行文件')
 ap.add_argument('--geometry-only',action='store_true',help='只生成几何构件和检查平面')
 ap.add_argument('--walk-check',action='store_true',help='回读后检查静帧、环景、影片镜头与行人脚下的地形高度')
 ap.add_argument('--study',action='store_true',help='同时生成轻量 GLB、单体集合、十份单体 GLB、独立的 30 秒 Blender 动画和取景侧栏')
 opts=ap.parse_args()
 if opts.study and opts.geometry_only:ap.error('独立演示的西区和题字需要完整装配')
 if opts.walk_check and opts.geometry_only:ap.error('镜头检查需要完整装配')
 if not opts.geometry_only:
  src=find(opts.west,[here/'原作'/westname],'--west')
  exe=find(opts.blender,[shutil.which('blender'),'D:/steam/steamapps/common/Blender/blender.exe','C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'],'--blender')
  with src.open('rb')as fp:used_hash=hashlib.file_digest(fp,'sha256').hexdigest()
  print('使用西区底稿',src,'SHA256',used_hash,flush=True)
  if used_hash!=source_hash:print('西区源文件与初次制作时不同。请在完成后检查接缝。',flush=True)
  for name in ('msyhbd.ttc','simkai.ttf','simsun.ttc','STXINGKA.TTF','STLITI.TTF','STXINWEI.TTF'):
   if not (Path('C:/Windows/Fonts')/name).exists():
    print('本机缺少字体，文字外形可能不同',name)
 # Isolate this pass from all existing npz, render work and the named deliverable.
 base=root/'工作'/('重建_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
 base.mkdir(parents=True,exist_ok=False)
 logdir=base/'工作'/'核验';logdir.mkdir(parents=True)
 partdir=base/'建模源文件';partdir.mkdir()
 for f in [*here.glob('*.py'),here/'西区底界.json']:
  shutil.copy2(f,partdir/f.name)
 if opts.study:
  (partdir/'导览').mkdir()
  for f in (here/'导览').iterdir():
   if f.is_file() and f.suffix.lower() in ('.js','.cjs','.css','.html','.json') and f.name not in ('轮廓.json','环景机位.json'):
    shutil.copy2(f,partdir/'导览'/f.name)
  for name in ('重建说明.md','校名笔画.json','gltfcheck.cjs','landmark_check.cjs'):
   if (here/name).is_file():shutil.copy2(here/name,partdir/name)
 childenv=os.environ.copy();childenv.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1')
 print('本次输出',base,flush=True)
 def invoke(name,cmd):
  log=logdir/(name+'.log')
  print('运行',name,flush=True)
  with log.open('w',encoding='utf8')as fp:
   status=subprocess.run(list(map(str,cmd)),env=childenv,cwd=base,stdout=fp,stderr=subprocess.STDOUT)
  txt=log.read_text('utf-8',errors='replace')
  if status.returncode:
   print(txt[-4200:]);raise RuntimeError(f'{name} 失败，日志在 {log}')
  print('\n'.join(txt.splitlines()[-4:]),flush=True)
 invoke('01_构件',[sys.executable,partdir/'generate.py'])
 invoke('02_建筑占地',[sys.executable,partdir/'checkplan.py'])
 manifest=base/'工作'/'构件'/'manifest.json'
 info=json.loads(manifest.read_text('utf8'));print('组件组数',len(info['groups']),'份几何',sum(len(g['meshes'])for g in info['groups']),flush=True)
 for g in info['groups']:
  for m in g['meshes']:
   if not (manifest.parent/m['file']).is_file():raise FileNotFoundError(m['file'])
 if not opts.geometry_only:
  def blender(label,inp,script,*args):
   invoke(label,[exe,'-b','--factory-startup','--disable-autoexec',inp,'--python-exit-code','5','-P',partdir/(script+'.py'),'--',*args])
  first=base/'工作'/'装配.blend';final=base/'校本部_重建.blend'
  blender('03_装配',src,'assemble',first)
  blender('04_打包',first,'finalize',final)
  blender('05_回读',final,'inspection')
  status=json.loads((logdir/'回读核验.json').read_text('utf8'))
  assert not status['issues']and status['presets']==128
  if opts.walk_check:
   blender('06_镜头与步态',final,'motioncheck')
   tests=json.loads((logdir/'镜头与步态.json').read_text('utf8'))
   assert not tests['views'] and not tests['still'],'有机位需要复查'
   high=max(abs(row[4]) for tr in tests['grounds'].values() for row in tr)
   print('行人路线',len(tests['grounds']),'条，最大地表高差',high,'m',flush=True)
   if high>.026:print('请复看行人脚下地面，具体采样点在镜头与步态.json',flush=True)
   blender('06a_环景位置',final,'sphere_render','check')
   stops=json.loads((logdir/'环景位置核验.json').read_text('utf8'))
   near=[row['id']for row in stops if row['nearest']or not row['below']or row['below'][0]<1.22 or (row['front']and row['front'][0]<2.1)]
   print('环景视点',len(stops),'个，需要复查',near,flush=True)
  if opts.study:
   products=base/'成果';products.mkdir()
   (base/'工作'/'导出缓存').mkdir()
   def py(label,script,*args):invoke(label,[sys.executable,partdir/(script+'.py'),*args])
   def clean(label,script,*args):
    invoke(label,[exe,'-b','--factory-startup','--disable-autoexec','--python-exit-code','5','-P',partdir/(script+'.py'),'--',*args])
   blender('07_西区取样',final,'exportwest')
   clean('08_原生三角面','atlasmesh','--tessellate')
   py('09_轻量版','atlasmesh')
   clean('10_轻量回读','gltfread')
   py('11_导览索引','guide_data')
   py('12_线稿','linework')
   presentation=products/'从线稿到校园.blend'
   clean('13_生长演示','study',presentation)
   blender('14_演示核验',presentation,'study_render','check')
   py('15_取景台','make_panel')
   py('16_环景站点','spheres')
   py('17_地点表','data_index')
   print('轻量模型与演示工程',products,flush=True)
   library=products/'工具'/'地标单体.blend'
   clean('18_单体集合','landmark_library',final,library)
   blender('19_集合核验',library,'library_verify',final)
   blender('20_取景台核验',final,'panel_verify')
   clean('21_单体GLB','landmark_glb',library)
   clean('22_单体回读','landmark_read')
   # Copy published historical comparisons only. The new images are rendered separately.
   original=root/'成果'/'导览资源'/'地标对照'/'原'
   if original.is_dir():
    target=products/'导览资源'/'地标对照'/'原'
    target.mkdir(exist_ok=True,parents=True)
    for p in original.glob('P*.webp'):shutil.copy2(p,target/p.name)
    print('保留原版地标对照',len(list(target.glob('P*.webp'))),'张',flush=True)
  print('重建完成',final,flush=True)
 else:print('仅几何模式',manifest,flush=True)
if __name__=='__main__':main()

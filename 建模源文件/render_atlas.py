"""Render all 128 camera positions plus two old-gym views. No edits to any .blend.
Use in a fresh rebuild directory. Re-running skips completed frames if the scene matches.
"""
import argparse,os,sys,hashlib,shutil,subprocess
from pathlib import Path
from publish import ready
from publish_landmarks import pairs
from shots import shots
from rebuild import find
here=Path(__file__).resolve().parent;root=here.parent
work=root/'工作';logdir=work/'核验'
def plan():
 def keys(seq):return [('P%02d'%i if isinstance(i,int)else i) for i in seq]
 first=keys([113,117,119,114,118,120,115,116,127,128,121,122,124,123,27,125,126,18,55])
 assert set(first)==set(pairs)
 jobs=[('地标细部','city',56,first),
       ('全校沙盘','core',36,keys([1,2,17])),
       ('全校扩展','ext',36,keys([70,76,74,75])),
       ('旧馆','old',30,keys([32,98])),
       ('地标周边','city',40,keys([21,30,28,56,3,4,6,19,20,40,41]))]
 seen={k for _,sc,_,ks in jobs if sc!='old' for k in ks}
 names=sorted([t[0].split()[0]for t in shots],key=lambda x:int(x[1:]))
 jobs.append(('校园全貌','city',30,[k for k in names if k not in seen]))
 assert len(names)==len(set(names))==128 and sum(len(ks)for _,_,_,ks in jobs)==130
 return jobs
def main():
 ap=argparse.ArgumentParser(description='按精修版采样上限渲染校园图集，保留原场景')
 ap.add_argument('--blender')
 ap.add_argument('--native',help='用作输入的校园主文件')
 ap.add_argument('--verify-only',action='store_true',help='核对成图数量、尺寸与当次出图的主文件指纹，不启动 Blender')
 args=ap.parse_args()
 native=find(args.native,[root/'校本部_重建.blend',root/'成果/石家庄铁道大学_校本部.blend'],'--native')
 if not args.verify_only:
  exe=find(args.blender,[shutil.which('blender'),'D:/steam/steamapps/common/Blender/blender.exe','C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'],'--blender')
  logdir.mkdir(exist_ok=True,parents=True)
 with native.open('rb')as f:trace=hashlib.file_digest(f,'sha256').hexdigest()
 check=logdir/'最终出图来源.txt'
 if check.exists():
  if check.read_text('utf8').strip()!=trace:raise ValueError('主文件已改动。请在新的重建目录出图，避免混入旧帧。')
 elif args.verify_only:raise FileNotFoundError(check)
 else:
  if any(next((work/d).glob('P*.png'),None) for d in ('高清原图','旧馆试景')):raise FileExistsError('出图目录已有来源未知的图片，请在新目录执行')
  check.write_text(trace,'utf8')
 env=os.environ.copy();env.pop('STDU_ATLAS',None);env.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8')
 missing=[]
 for label,sc,n,ids in plan():
  album=work/('旧馆试景'if sc=='old'else '高清原图')
  left=[k for k in ids if ready(album/(k+'.png'))!=(3840,2304)]
  print(label,len(ids)-len(left),'/',len(ids),'完成，采样上限',n,flush=True)
  if not left:continue
  if args.verify_only:missing.extend([sc+'/'+x for x in left]);continue
  log=logdir/('定稿_'+label+'.log')
  cmd=[exe,'-b','--factory-startup','--disable-autoexec',native,'--python-exit-code','5','-P',here/'album.py','--',sc,3840,2304,n,*left]
  with log.open('a',encoding='utf8')as f:
   ret=subprocess.run(list(map(str,cmd)),cwd=root,env=env,stdout=f,stderr=subprocess.STDOUT)
  if ret.returncode or any(ready(album/(k+'.png'))!=(3840,2304)for k in ids):raise RuntimeError('未完整出图，请核对 '+str(log))
  print(label,'完成',flush=True)
 if missing:raise RuntimeError('未完成 '+', '.join(missing))
 print('图集 128 张，旧馆 2 张，均为 3840 × 2304',flush=True)
if __name__=='__main__':main()

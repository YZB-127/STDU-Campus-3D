"""Make size-specific JPEG derivatives of the Blender renders using a local FFmpeg binary for print layout."""
from pathlib import Path
import subprocess,sys,os,re,json
root=Path(__file__).resolve().parent.parent;work=root/'工作';tmp=root/'tmp'/'pdfs'/('试图' if '--proof' in sys.argv else 'jpg');tmp.mkdir(exist_ok=True,parents=True)
strict='--proof'not in sys.argv
doc=json.loads((work/'核验'/'地点.json').read_text('utf8'))
def jpeg(src,tag,maxwidth):
 target=tmp/(tag+'.jpg')
 if target.exists()and target.stat().st_mtime_ns>src.stat().st_mtime_ns:return
 cmd=['ffmpeg','-threads','2','-hide_banner','-loglevel','error','-y','-i',str(src),'-vf',f"scale='min(iw,{maxwidth})':-2:flags=lanczos",'-frames:v','1','-q:v','2','-threads','2','-pix_fmt','yuvj444p',str(target)]
 subprocess.run(cmd,check=True)
photos={r['id']:r for r in doc['photos']}
def picture(tag):
 file=work/'高清原图'/(tag+'.png')
 if file.is_file()and file.stat().st_size>45000:
  with file.open('rb')as f:
   f.seek(-8,2)
   if f.read(4)==b'IEND':return file
 if strict:raise FileNotFoundError(file)
 for sub in ('核验','总校三版','总校一版'):
  trial=work/sub/(tag+'.png')
  if trial.is_file():return trial
 raise FileNotFoundError(file)
for i,r in enumerate(photos.values()):
 k=r['id']
 pic=picture(k)
 if not pic.exists():raise ValueError(pic)
 jpeg(pic,'t'+k,512)
 if i%14==0:print('thumbnail',k,flush=True)
for n in [1,2,70,76,77,112,113]:
 k='P%02d'%n;jpeg(picture(k),'b'+k,3840 if n in [2,76]else 2530)
from bookcontent import features,edits
large={3,5,10,19,27,77,43,53,89,98,31,94,100,42,108,45,21,26,109,14,111,18,30,99,38,106,22,95,107}
for _,_,a,b,c,*_ in features:large|={a,b,c}
for code,title,key,detail,idx,*_ in edits:
 k='P%02d'%key
 source=work/'原版对照'/(k+'.png')
 if not source.is_file():source=root/'成果'/'导览资源'/'地标对照'/'原'/(k+'.webp')
 jpeg(source,'r'+k,1720)
 jpeg(picture(k),'u'+k,1720)
 jpeg(work/'单体高清'/('P%02d.png'%idx),'s'+k,1130)
 large.add(detail)
for n in sorted(large):
 k='P%02d'%n;jpeg(picture(k),'f'+k,1650 if any(n==p[2]for p in features)or n==5 else 1030)
print('ready',len(list(tmp.glob('*.jpg'))),flush=True)

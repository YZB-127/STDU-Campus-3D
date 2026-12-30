"""Publish completed Cycles stills and WebP thumbnails. The HDR-free originals stay untouched."""
from pathlib import Path
import subprocess,shutil,os,json,re,sys,struct
from shots import shots
here=Path(__file__).resolve().parent;root=here.parent
pub=root/'成果';folder=root/'工作'/'高清原图'
album=pub/'校园图集';res=pub/'导览资源';small=res/'预览'
pages=pub/'导览资源'/'大图'
png={'P01','P02','P70','P76'}
def shotdetail(name):
 k,s=name.split(None,1)
 clean=re.sub(r'[\\/:*?"<>|]', '-',s.replace(' · ','-').replace(' ',''))
 return k,s,k+'_'+clean+('.png' if k in png else '.jpg')
def ready(f):
 if not f.is_file()or f.stat().st_size<60000:return None
 with f.open('rb') as fp:
  fp.seek(-8,2)
  if fp.read(4)!=b'IEND':return None
  fp.seek(16);return struct.unpack('>II',fp.read(8))
def publish(src,dst,opts=None):
 if dst.is_file()and dst.stat().st_mtime_ns>=src.stat().st_mtime_ns and dst.stat().st_size>1000:return
 temp=dst.with_name('_'+dst.name)
 if opts is None:shutil.copyfile(src,temp)
 else:
  subprocess.run(['ffmpeg','-loglevel','error','-y','-threads','2','-i',str(src),'-frames:v','1','-an','-threads','3']+opts+ [str(temp)],check=True)
 os.replace(temp,dst)
def main():
 for d in (small,album):d.mkdir(parents=True,exist_ok=True)
 index=[]
 for name,eye,target,lens,scale in sorted(shots,key=lambda x:int(x[0].split()[0][1:])):
  k,s,fn=shotdetail(name)
  src=folder/(k+'.png')
  dim=ready(src)
  if not dim:continue
  publish(src,album/fn,None if k in png else ['-q:v','2','-pix_fmt','yuvj444p'])
  publish(src,small/(k+'.webp'),['-vf','scale=560:336:flags=lanczos','-c:v','libwebp','-quality','83'])
  if int(k[1:])>=113 or k in {'P01','P02','P03','P05','P06','P08','P10','P17','P30','P43','P53','P70','P76','P77','P111'}:
   pages.mkdir(exist_ok=True)
   publish(src,pages/(k+'.webp'),['-vf','scale=1780:1068:flags=lanczos','-c:v','libwebp','-quality','90'])
  index.append(dict(id=k,title=s,file=fn,w=dim[0],h=dim[1],eye=eye,aim=target,lens=lens,ortho=scale))
 (root/'工作'/'核验'/'图集.json').write_text(json.dumps(index,ensure_ascii=False,indent=1),'utf-8')
 print(len(index),'/',len(shots),'published.',len([i for i in index if i['w']>=3840]),'4K.',flush=True)
 if '--check'in sys.argv:assert len(index)==len(shots)and all((i['w'],i['h'])==(3840,2304) for i in index)
if __name__=='__main__':main()

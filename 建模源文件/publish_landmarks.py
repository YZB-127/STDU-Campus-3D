"""Publish same-camera pairs, small 1:1 comparison page images and gallery opener.
Outputs are local. Requires ffmpeg with libwebp on PATH.
For matching source images and commands see 重建说明.md.
"""
from pathlib import Path
from publish import publish,ready
import sys,subprocess,os
root=Path(__file__).resolve().parent.parent
work=root/'工作'
pairs=['P%02d'%i for i in [113,114,115,116,127,128,117,118,119,120,121,122,124,123,27,125,126,18,55]]
preview=['P113','P117','P119']
def delivered(path):
 # The comparison baseline can be copied verbatim from an earlier release.
 if not path.is_file() or path.stat().st_size<1000:return False
 with path.open('rb') as stream:head=stream.read(30)
 if head[:4]!=b'RIFF'or head[8:16]!=b'WEBPVP8 'or head[23:26]!=bytes.fromhex('9d012a'):return False
 return int.from_bytes(head[4:8],'little')+8==path.stat().st_size and tuple(int.from_bytes(head[offset:offset+2],'little')&0x3fff for offset in [26,28])==(1920,1152)
def generate(pub=None,choose=None,verify=False):
 pub=Path(pub) if pub else root/'成果'
 select=choose or (lambda key:work/'高清原图'/(key+'.png'))
 res=pub/'导览资源'
 dst=res/'地标对照'
 for name in ('原','新'):(dst/name).mkdir(exist_ok=True,parents=True)
 opts=['-vf','scale=1920:1152:flags=lanczos','-c:v','libwebp','-quality','92']
 done=[]
 for id in pairs:
  prior=work/'原版对照'/(id+'.png')
  actual=select(id)
  if ready(prior):publish(prior,dst/'原'/(id+'.webp'),opts)
  if ready(actual):
   publish(actual,dst/'新'/(id+'.webp'),opts)
   if delivered(dst/'原'/(id+'.webp'))and delivered(dst/'新'/(id+'.webp')):done.append(id)
 print('同机位',len(done),'/',len(pairs),flush=True)
 if verify:assert len(done)==len(pairs)
 before=res/'旧馆';before.mkdir(parents=True,exist_ok=True)
 for key in ['P32','P98']:
  img=work/'旧馆试景'/(key+'.png')
  if ready(img):publish(img,before/(key+'.jpg'),['-q:v','2','-pix_fmt','yuvj444p'])
  elif verify:raise FileNotFoundError(img)
 if set(preview)<=set(done):
  # Three full pairs in the same order and without any crop or synthetic camera shift.
  inputs=[dst/mark/(id+'.webp')for id in preview for mark in ('原','新')]
  out=pub/'地标精修预览.jpg'
  if out.is_file()and out.stat().st_mtime_ns>=max(p.stat().st_mtime_ns for p in inputs):return
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-y']
  for i in inputs:cmd+=['-threads','1','-i',str(i)]
  w,h,gap=820,492,6
  process=[]
  for j in range(6):process.append('[%d:v]scale=%d:%d:flags=lanczos,setsar=1,format=yuv444p[v%d]'%(j,w,h,j))
  process.append(''.join('[v%d]'%j for j in range(6))+'xstack=inputs=6:layout='+'|'.join('%s_%s'%((j%2)*(w+gap),(j//2)*(h+gap)) for j in range(6))+':fill=0xf6f5f0')
  subprocess.run(cmd+['-filter_complex_threads','2','-filter_complex',';'.join(process),'-frames:v','1','-q:v','2','-pix_fmt','yuvj444p',str(out)],check=True)
if __name__=='__main__':generate(verify='--check' in sys.argv)

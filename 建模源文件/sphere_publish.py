"""Verify equiangular frames and bundle each station as a separate offline texture."""
from pathlib import Path
import os,sys,json,base64,subprocess,struct,hashlib,zlib
from spheres import stations
from PIL import Image
root=Path(__file__).resolve().parent.parent
work=root/'工作'
mode=sys.argv[1]
assert mode in ('full','test','pilot')
folder=work/dict(full='环景原图',test='环景校准',pilot='环景试片')[mode]
site=root/'成果'if mode=='full'else work/'环景预览站'
dst=site/'导览资源'/'环景';dst.mkdir(parents=True,exist_ok=True)
codes=[s['id']for s in stations]
select=sys.argv[2:] if sys.argv[2:] and sys.argv[2:]!=['all']else codes
done={};size=0
for key in select:
 assert key in codes
 f=folder/(key+'.png')
 with Image.open(f)as pic:
  w,h=pic.size
  assert w==2*h and pic.format=='PNG' and pic.mode=='RGB',(key,w,h)
  pic.verify()
 if mode=='full':assert w>=4096
 out=dst/(key+'.js')
 prefix=('window.STDU_PANORAMA("'+key+'","').encode('ascii')
 suffix=b'");\n'
 if not out.is_file() or out.stat().st_mtime_ns<=f.stat().st_mtime_ns:
  args=['ffmpeg','-threads','2','-hide_banner','-loglevel','error','-i',str(f),'-frames:v','1','-c:v','mjpeg','-pix_fmt','yuvj444p','-threads','2','-q:v','2','-f','image2pipe','-']
  jpeg=subprocess.check_output(args)
  tmp=out.with_suffix('.tmp')
  tmp.write_bytes(prefix+base64.b64encode(jpeg)+suffix)
  os.replace(tmp,out)
 raw=out.read_bytes();assert raw.startswith(prefix)and raw.endswith(suffix)
 check=base64.b64decode(raw[len(prefix):-len(suffix)],validate=True)
 from io import BytesIO
 assert check[-2:]==b'\xff\xd9'
 with Image.open(BytesIO(check))as im:
  assert im.size==(w,h)
  im.verify()
 done[key]=dict(size=[w,h],kilobytes=round(len(check)/1024,1),sha256=hashlib.sha256(check).hexdigest())
 size+=len(raw)
 print(key,w,h,len(check),flush=True)
if select==codes:
 (work/'核验'/('环景'+mode+'.json')).write_text(json.dumps(done,indent=1),'utf-8')
print('PASS',mode,len(done),size/1024/1024,'MiB')

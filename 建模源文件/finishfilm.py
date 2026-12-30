"""Caption, master, encode and inspect the 87s campus fly-through. No downloaded audio or footage.
python finishfilm.py --proof        # temporary montage from the built-in motion studies
python finishfilm.py --check        # validate image sequence, no compression
python finishfilm.py --film         # master the complete movie from the final PNGs
"""
from pathlib import Path
import json,os,struct,subprocess,sys,math,re,zlib,shutil
from filmplan import PLAN,LAST,FPS
root=Path(__file__).resolve().parent.parent;work=root/'工作'
out=work/'电影后期';out.mkdir(exist_ok=True,parents=True)
pre=work/'试映';seq=work/'影片序列';sound=work/'声音';pub=root/'成果'
dur=LAST/FPS;hd=(2560,1440)
if '--1080'in sys.argv:hd=1920,1080
metadata=out/'chapters.txt';audio=out/'master.wav'
plate=out/'captions.ass';sidecar=out/'幕表.srt'
def cli(args,**kw):
 print(' '.join(map(str,args[:12]))[:210],flush=True)
 return subprocess.run([str(a)for a in args],cwd=out,check=True,**kw)
def audioMaster():
 inp=sound/'窗边_预混.wav'
 if audio.is_file()and audio.stat().st_mtime_ns>inp.stat().st_mtime_ns:return
 # The original mix is measured at -15.70 LUFS, -3.74 dBTP, LRA 2.4 LU.
 # Static gain keeps all musical dynamics.
 cli(['ffmpeg','-y','-hide_banner','-v','error','-i',inp,'-af','volume=-1.30dB,aresample=48000','-c:a','pcm_s24le',audio])
def assTime(t):
 v=round(t*100)
 return '%d:%02d:%02d.%02d'%(v//360000,v//6000%60,v//100%60,v%100)
def subTime(t):
 v=round(t*1000)
 return '%02d:%02d:%02d,%03d'%(v//3600000,v//60000%60,v//1000%60,v%1000)
def captions():
 (out/'lettering').mkdir(exist_ok=True,parents=True)
 shutil.copyfile(root/'tmp'/'pdfs'/'Song.ttf',out/'lettering'/'Song.ttf')
 sections=[';FFMETADATA1','title=铁大漫游 · 石家庄铁道大学校本部','album=石家庄铁道大学 · 校本部三维图志','comment=校本部外观复原  /  Blender  /  24 fps','artist=Astra']
 ass=['''[Script Info]
ScriptType: v4.00+
Title: 石家庄铁道大学 · 校本部
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Name,Microsoft YaHei,43,&H00F6FAFF,&H00FFFFFF,&HA020180F,&H920F1416,-1,0,0,0,100,100,1.1,0,1,0,0,7,0,0,0,1
Style: Small,Microsoft YaHei,37,&H00E4F1FB,&H00FFFFFF,&H88131B1C,&H99000000,-1,0,0,0,100,100,4,0,1,0.6,1.1,7,0,0,0,1
Style: Title,CampusSubsetSong,103,&H00F1F7FF,&H00FFFFFF,&H88503014,&H67141C1C,-1,0,0,0,100,100,6,0,1,1.6,2.6,7,0,0,0,1
Style: Paint,Microsoft YaHei,36,&H00464128,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text''']
 sub=[]
 def txt(layer,t,u,style,content):
  ass.append('Dialogue: %s,%s,%s,%s,,0,0,0,,%s'%(layer,assTime(t),assTime(u),style,content))
 def box(layer,t,u,x,y,w,h,hx,opacity='00',fade=(320,380)):
  cmd=r'{\an7\pos(%d,%d)\bord0\shad0\1c&H%s&\1a&H%s&\fad(%d,%d)\p1}m 0 0 l %d 0 %d %d 0 %d'%(x,y,hx,opacity,*fade,w,w,h,h)
  txt(layer,t,u,'Paint',cmd)
 def label(t,u,x,y,name,style='Name',fade=(320,380),extra=''):
  cmd=r'{\an7\pos(%d,%d)\fad(%d,%d)%s}%s'%(x,y,*fade,extra,name)
  txt(4,t,u,style,cmd)
 def headline(t,u,title,desc):
  # A small, soft shadow illuminates lettering over track ballast and the high-key city.
  txt(0,t,u,'Paint',r'{\an7\pos(-180,723)\bord0\shad0\blur92\1c&H18130A&\1a&H91&\fad(560,640)\p1}m 0 0 l 964 0 964 494 0 494')
  for n in range(1):
   label(t,u,100,776,title,'Title',(590,610),r'\1c&H191209&\1a&H81&\blur10\shad0\bord3.5\3c&H191209&\3a&H81&')
  label(t,u,100,774,title,'Title',(590,610))
  box(3,t,u,103,923,63,5,'567DE2','00',(620,610))
  label(t,u,184,899,desc,'Small',(620,610),r'\shad1.7\bord1.1\blur.42')
 titles={'T01':'京广高铁','T03':'西操场与 18 栋','T06':'第一教学楼','T07':'沁园与世纪钟','T10':'科研与实验楼群',
  'T12':'五教北院','T13':'八零广场','T15':'东门路','T16':'生活区篮球场','T18':'春晖楼',
  'T20':'东风 4 型 7149 号机车','T21':'桥梁实训场','T22':'校本部全景'}
 for idx,(key,c)in enumerate(PLAN.items()):
  a=(c['start']-1)/FPS;b=c['end']/FPS;name=titles.get(key,c['name'])
  sections+=['[CHAPTER]','TIMEBASE=1/1000','START=%d'%round(a*1000),'END=%d'%round(b*1000),'title='+name]
  if idx==0:
   t,u=.53,5.15;headline(t,u,'石家庄铁道大学','校本部  ·  三维漫游')
   caption='石家庄铁道大学 / 校本部三维漫游'
  elif idx==len(PLAN)-1:
   t=a+2.018;u=b-.49;headline(t,u,'铁大漫游','校本部  ·  全景')
   caption='铁大漫游 / 校本部全景'
  else:
   t=a+.229;u=min(b-.232,t+2.497);caption=name
   n=sum(.52 if ord(ch)<128 else 1 for ch in name)
   width=round(43+36.2*n)
   box(1,t,u,80,920,width,72,'241F10','37',(183,241))
   box(2,t,u,80,920,5,72,'5275DA','00',(183,241))
   label(t,u,103,931,name,'Name',(183,241))
  sub+=['%d'%(idx+1),subTime(t)+' --> '+subTime(u),caption,'']
 plate.write_text('\n'.join(ass)+'\n','utf-8-sig')
 metadata.write_text('\n'.join(sections)+'\n','utf8')
 sidecar.write_text('\n'.join(sub)+'\n','utf8')
def checkFrame(p,crc=False):
 if not p.exists()or p.stat().st_size<65000:return False
 with p.open('rb')as f:
  head=f.read(24)
  if len(head)!=24 or head[:8]!=b'\x89PNG\r\n\x1a\n'or struct.unpack('>II',head[16:24])!=hd:return False
  if not crc:
   f.seek(-8,2);return f.read(4)==b'IEND'
  f.seek(8)
  while True:
   word=f.read(8)
   if len(word)<8:return False
   n,typ=struct.unpack('>I4s',word)
   if n>100_000_000:return False
   data=f.read(n);cs=f.read(4)
   if len(data)!=n or len(cs)!=4 or zlib.crc32(data,zlib.crc32(typ))!=int.from_bytes(cs,'big'):return False
   if typ==b'IEND':return True
def verify(a=1,b=LAST,crc=True):
 missing=[];size=0
 for idx in range(a,b+1):
  p=seq/('%05d.png'%idx)
  if not checkFrame(p,crc):missing.append(idx)
  else:size+=p.stat().st_size
 print('frame check',a,b,'bad',len(missing),'GB',round(size/1e9,3),flush=True)
 if missing:
  (out/'待补帧.txt').write_text(' '.join(map(str,missing)),'utf-8');raise RuntimeError('需要回查帧 '+str(missing[:25]))
 return size
def draft():
 # This is an internal caption-layout proof with the T camera thumbnails. Never shipped.
 listing=['ffconcat version 1.0']
 for key,c in PLAN.items():
  for step,f in [('0',.25),('2',.50),('4',.25)]:
   file=pre/(key+step+'.png')
   assert file.is_file(),file
   listing+=["file '"+file.as_posix()+"'","duration %.6f"%(c['duration']*f)]
 listing+=["file '"+file.as_posix()+"'"]
 (out/'study.txt').write_text('\n'.join(listing),'utf8')
 inputs=['-f','concat','-safe','0','-i','study.txt']
 encode(inputs,(1280,720),'校对片.mp4',True)
def encode(inputs,size,filename,proof=False):
 w,h=size
 videofilt=('fps=24,scale=%d:%d:flags=lanczos,setsar=1,'%size if proof else '')+'format=rgb24,scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,ass=captions.ass:fontsdir=lettering,fade=t=in:st=0:d=0.46,fade=t=out:st=86.03:d=0.97,setsar=1'
 cmd=['ffmpeg','-nostdin','-hide_banner','-y','-threads','3',*inputs,'-i',audio,'-f','ffmetadata','-i',metadata,'-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-filter_threads','3','-vf',videofilt,
 '-c:v','libx264','-threads','5'if proof else '8','-preset','veryfast'if proof else 'slow','-crf','19'if proof else '16',
 '-tune','animation'if proof else 'film','-pix_fmt','yuv420p','-profile:v','high',
 '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-r','24','-fps_mode','cfr',
 '-force_key_frames','chapters','-g','96','-bf','3','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart',
 '-t','87','-stats_period','15',filename]
 cli(cmd)
def main():
 captions();audioMaster()
 if '--proof'in sys.argv:draft()
 if '--check'in sys.argv:
  p=sys.argv.index('--check')+1;nums=[int(x)for x in sys.argv[p:]if x.isdigit()]
  verify(*nums,crc='--fast'not in sys.argv)
 if '--film'in sys.argv:
  verify()
  inp=['-f','image2','-framerate','24','-start_number','1','-i',seq/'%05d.png']
  encode(inp,hd,'master.mp4')
  os.replace(out/'master.mp4',pub/'铁大漫游.mp4')
if __name__=='__main__':main()

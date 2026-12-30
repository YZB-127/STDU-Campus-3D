"""Master the native model-building film from the 720 finished pictures and the new stereo score."""
from pathlib import Path
import subprocess as sp,sys,os,json
from finishfilm import checkFrame,hd
from studyplan import TITLES,END,FPS,f
root=Path(__file__).resolve().parent.parent
seq=root/'工作'/'线稿序列'
out=root/'工作'/'电影后期';out.mkdir(exist_ok=True,parents=True)
mix=root/'工作'/'声音'/'铅笔列车.wav'
chapters=out/'线稿章节.txt'
def prepare():
 data=[';FFMETADATA1','title=从线稿到校园','album=石家庄铁道大学 · 校本部','comment=校园外观沙盘  /  配乐《铅笔列车》']
 for j,(at,name)in enumerate(TITLES):
  lo=f(at)-1;hi=f(TITLES[j+1][0])-1 if j<len(TITLES)-1 else END
  assert lo<hi
  data.extend(['[CHAPTER]','TIMEBASE=1/24','START='+str(lo),'END='+str(hi),'title='+name])
 chapters.write_text('\n'.join(data)+'\n',encoding='utf8')
 assert mix.exists()
 missing=[j for j in range(1,END+1) if not checkFrame(seq/('D%04d.png'%j),True)]
 print('checked sequence',len(missing),'bad /',END,'frames',flush=True)
 if missing:raise RuntimeError('复核帧 '+str(missing[:37]))
def encode():
 # Retain the sharp drafted strokes, with a very brief fade from the clean board.
 vf='format=rgb24,scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,fade=t=in:st=0:d=0.24:color=0xD4D4D2,fade=t=out:st=29.50:d=0.50,setsar=1'
 movie=out/'沙盘成片.mp4'
 cmd=['ffmpeg','-y','-nostdin','-hide_banner','-threads','3','-f','image2','-framerate',str(FPS),'-start_number','1','-i',seq/'D%04d.png','-i',mix,'-f','ffmetadata','-i',chapters,
     '-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-filter_threads','3','-vf',vf,'-c:v','libx264','-threads','7','-preset','slow','-crf','15','-tune','animation',
     '-pix_fmt','yuv420p','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-r','24','-fps_mode','cfr',
     '-force_key_frames','chapters','-g','72','-bf','3','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart','-t','30','-stats_period','12',movie]
 sp.run([str(p)for p in cmd],check=True,cwd=out)
 obj=json.loads(sp.check_output(['ffprobe','-v','error','-show_chapters','-show_streams','-of','json',str(movie)]))
 assert len(obj['chapters'])==len(TITLES)
 v,a=obj['streams'][:2]
 assert v['codec_type']=='video'and int(v['nb_frames'])==END and (v['width'],v['height'])==hd
 assert a['codec_type']=='audio'and abs(float(a['duration'])-30)<.01
 os.replace(movie,root/'成果'/'从线稿到校园.mp4')
if __name__=='__main__':
 prepare()
 if '--check'not in sys.argv:encode()

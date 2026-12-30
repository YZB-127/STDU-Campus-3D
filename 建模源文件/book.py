"""Compose the 40-page, bookmarked model atlas with accurate map projections."""
from pathlib import Path
import os,sys,json,math,re,statistics
from bookcontent import sectors,features,chapters,reference,updates,edits
from reportlab import rl_config
rl_config.useA85=0
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4,landscape
from pypdf import PdfReader
root=Path(__file__).resolve().parent.parent
tmp=root/'tmp'/'pdfs';jpg=tmp/('试图'if '--proof'in sys.argv else 'jpg');work=root/'工作';proof='--proof'in sys.argv
data=json.loads((work/'核验'/'地点.json').read_text('utf8'))
P={p['code']:p for p in data['places']};photos=data['photos']
codes=[k for *_,ks,_ in sectors for k in ks.split()]
assert len(codes)==len(set(codes))==len(P)==85,(len(codes),set(P)-set(codes))
A={int(p['id'][1:]):p for p in photos}
for name in ['Text','Head','Song']:fm.registerFont(TTFont(name,str(tmp/(name+'.ttf'))))
for name,fn in [('Mono','consola.ttf'),('Bold','consolab.ttf')]:
 fm.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/fn)))
W,H=landscape(A4)
doc=tmp/('样册.pdf'if proof else '校本部图册.pdf')
c=canvas.Canvas(str(doc),pagesize=(W,H),pageCompression=1)
c.setAuthor('Astra  /  Campus model study')
c.setTitle('石家庄铁道大学 · 校本部三维图志 · 地标精修版')
c.setSubject('校园建模、建筑外观、分区地图、相机索引、参考资料')
c.showOutline()
PAPER='#F8F7F2';WHITE='#FFFFFF';INK='#142F34';SOFT='#526568';FADE='#7A8C8B';RED='#A43928';LINE='#CAD3CC';LIGHT='#E5E9E3';SKY='#D5DEDB';BRICK='#E79172'
missing=set();chart=[];page=0;M=36.5;R=W-M;CW=R-M
def color(x):return HexColor(x)
def rect(x,y,w,h,fill,r=0):
 c.setFillColor(color(fill))
 if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
 else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,x2,y2,ink=LINE,t=.5):
 c.setStrokeColor(color(ink));c.setLineWidth(t);c.line(x,H-y,x2,H-y2)
def dot(x,y,r,ink):
 c.setFillColor(color(ink));c.circle(x,H-y,r,stroke=0,fill=1)
def span(s,f,n):return fm.stringWidth(str(s),f,n)
def draw(x,y,s,n=10,f='Text',ink=INK,a='L',limit=None):
 text=str(s);width=span(text,f,n)
 if limit is not None and width>limit:
  n=n*limit/width;width=limit
  assert n>=6.3,(page,text,n)
 for ch in text:
  if ord(ch)not in fm.getFont(f).face.charToGlyph:missing.add((f,ch))
 if a=='R':x-=width
 elif a=='C':x-=width*.5
 assert -.3<=x<=W and y>0 and x+width<W+.3 and y<H+1,(page,text,x,y,width)
 c.setFillColor(color(ink));c.setFont(f,n);c.drawString(x,H-y,text)
 return width
def wrap(txt,n,f,w):
 lines=[]
 for para in txt.split('\n'):
  s=''
  for ch in para:
   if s and span(s+ch,f,n)>w-.32*n:
    if ch in '，、。；：」）》】！？”…':
     if span(s+ch,f,n)<=w+.13*n:s+=ch;continue
     pivot=max(1,len(s)-1)
     while pivot>1 and (s[pivot]in '，、。；：」）》】！？”…' or s[pivot-1]in '「《（【“'):pivot-=1
     lines.append(s[:pivot].rstrip());s=s[pivot:]+ch
     continue
    if s[-1]in '「《（【“':
     t=s[-1];lines.append(s[:-1]);s=t
    elif s[-1].isascii() and ch.isascii()and s[-1].isalnum()and ch.isalnum():
     m=re.search(r'[a-zA-Z0-9]+$',s)
     if m and m.start()>0:lines.append(s[:m.start()].rstrip());s=m.group()
     else:lines.append(s.rstrip());s=''
    else:lines.append(s.rstrip());s=''
   if not s and ch==' ':continue
   s+=ch
  if s:lines.append(s.rstrip())
 return lines
def para(x,y,s,w,n=10,f='Text',ink=SOFT,lead=17.8,cap=90):
 lines=wrap(s,n,f,w)
 assert len(lines)<=cap,(page,x,y,len(lines),s)
 for k,q in enumerate(lines):draw(x,y+lead*k,q,n,f,ink)
 return y+lead*len(lines)
def link(x,y,w,h,dest):
 box=(x,H-y-h,x+w,H-y)
 if type(dest)==str and dest.startswith('http'):c.linkURL(dest,box,relative=0,thickness=0)
 else:c.linkRect('',f'p{dest}',box,relative=0,thickness=0)
def pic(number,x,y,w,h,kind='f',focus=(.5,.5),mode='fill',jump=True):
 tag='P%02d'%number
 file=jpg/(kind+tag+'.jpg')
 if not file.exists():
  if not proof:raise FileNotFoundError(file)
  file=jpg/('t'+tag+'.jpg')
 assert file.exists(),file
 sw=max(w,h/.6)if mode=='fill'else min(w,h/.6);sh=sw*.6
 left=x+(w-sw)*focus[0];top=y+(h-sh)*focus[1]
 c.saveState();p=c.beginPath();p.rect(x,H-y-h,w,h);c.clipPath(p,stroke=0)
 c.drawImage(str(file),left,H-top-sh,width=sw,height=sh);c.restoreState()
 if jump:link(x,y,w,h,25+(number-1)//16)
def caption(x,y,w,num,title=None,n=8.7):
 draw(x,y,'P%02d'%num,9,'Bold',RED)
 draw(x+29,y,title or A[num]['name'],n,'Head',INK,limit=w-29)
def start(title,bg=PAPER,family=''):
 global page
 page+=1
 assert c.getPageNumber()==page
 c.bookmarkPage('p%d'%page,fit='Fit')
 c.addOutlineEntry('%02d   %s'%(page,title),'p%d'%page,level=0,closed=False)
 rect(0,0,W,H,bg)
 if family:
  rect(M,23,17,1.7,RED)
  draw(M+25,27,'石家庄铁道大学  /  校本部三维图志',8.8,'Head',INK)
  draw(R,27,family,8.5,'Bold',SOFT,'R')
  line(M,38,R,38)
 chart.append(title)
def end(family='',shade=False):
 if family:
  ink=PAPER if shade else INK;rule='#61787B'if shade else LINE
  line(M,H-33,R,H-33,rule,.6)
  draw(M,H-15,'返回目录',8.45,'Head',ink);link(M,H-28,59,23,2)
  draw(M+77,H-15,family,8.4,'Text',SKY if shade else SOFT)
  draw(R,H-15,'%02d  /  40'%page,9,'Bold',ink,'R')
 c.showPage()
def logo(x,y,k=1,col=RED):
 for coords in [[(2,32),(2,14),(50,14),(50,32)],[(2,18),(50,18)],[(6,32),(6,23),(14,23),(14,32)],[(38,32),(38,23),(46,23),(46,32)],[(17,32),(17,21),(35,21),(35,32)],[(2,32),(16,32)],[(36,32),(50,32)],[(23,26),(10,44)],[(29,26),(42,44)],[(19,33),(33,33)],[(15,38),(37,38)],[(11,43),(41,43)]]:
  for p,q in zip(coords,coords[1:]):line(x+k*p[0],y+k*p[1],x+k*q[0],y+k*q[1],col,k*1.75)
 for a in [20,26,32]:dot(x+k*a,y+k*8,1.1*k,col)
def cover():
 start('封面')
 pic(77,0,0,W,393,'b',(.5,.71),jump=False)
 rect(0,393,12,H-393,RED)
 draw(M+6,431,'SHIJIAZHUANG TIEDAO UNIVERSITY     /     MAIN CAMPUS',11,'Bold',RED)
 draw(M+4,495,'石家庄铁道大学',44,'Song',INK)
 draw(M+8,536,'校 本 部 三 维 图 志',16,'Head',INK)
 logo(R-77,412,1.48)
 draw(R,508,'地标精修版  /  128 个取景机位',10.7,'Head',INK,'R')
 draw(R,536,'石家庄市北二环东路 17 号',10.5,'Text',SOFT,'R')
 draw(R,H-23,'2026.12',9.6,'Mono',SOFT,'R')
 link(0,0,W,H,2);end()
def contents():
 start('目录与范围',family='CONTENTS')
 x=M+362
 pic(113,M,58,330,436,'b',(.505,.51));caption(M,514,320,113)
 draw(x,92,'图志目录',27,'Song')
 y=para(x,124,'本册呈现石家庄铁道大学校本部的建筑外观、道路、庭院和铁道实训设施。西门、西操场、18 栋和科技实验楼沿用原工程。图中不含龙山校区。',R-x,10.5,cap=4)
 for i,(label,p,desc)in enumerate(chapters):
  top=179+i*47
  line(x,top,R,top)
  draw(x,top+19,str(p).zfill(2),12.5,'Bold',RED)
  draw(x+40,top+19,label,12.2,'Head')
  draw(x+40,top+35,desc,9.0,'Text',SOFT)
  draw(R,top+28,'>',13,'Mono',RED,'R')
  link(x,top,R-x,47,p)
 line(x,508,R,508)
 para(x,531,'点击章节或图片可跳转。各页左下角可返回目录。',R-x,9.4,lead=16,cap=2)
 end('本册使用模型渲染图，原始照片与视频见资料链接。')
def overview(n,title,en,body):
 start(title)
 pic(n,0,0,W,474,'b',(.5,.5))
 rect(M,506,19,2,RED);draw(M+27,511,'P%02d    /    '%n+en,10,'Bold',RED)
 draw(M,548,title,23,'Song')
 para(M+325,510,body,CW-325,10.4,lead=17.2,cap=3)
 end('建筑外观复原  /  以模型米为单位')
def feature(i,data):
 title,en,n,n2,n3,one,two=data
 start(title,family='CAMPUS VIEWS   /   %02d'%i)
 left=M;right=M+505;w=R-right
 draw(M,79,title,24,'Song');draw(R,78,en,10.2,'Mono',RED,'R')
 pic(n,left,100,482,299,'f');caption(M,418,480,n,n=9.8)
 pic(n2,right,100,w,177,'f');caption(right,293,w,n2)
 pic(n3,right,318,w,178,'f');caption(right,514,w,n3)
 y=para(left,450,one,474,11.2,'Text',INK,19.1,3)
 y=para(left,y+8,two,474,10.3,'Text',SOFT,18.3,2)
 assert y<561,(page,y)
 end('校园近景  /  图像下方的 P 编号对应 Blender 相机')

def mapcrop(n,x,y,w,h,cx,cy,span):
 cam=A[n];k=w/span
 left=x+w/2+(cam['aim'][0]-cx-cam['scale']/2)*k
 top=y+h/2+(cam['aim'][1]-cy-cam['scale']*.3)*k
 sw=cam['scale']*k
 c.saveState();p=c.beginPath();p.rect(x,H-y-h,w,h);c.clipPath(p,stroke=0)
 rect(x,y,w,h,'#DEDDDB')
 c.drawImage(str(jpg/f'bP{n:02}.jpg'),left,H-top-sw*.6,width=sw,height=sw*.6)
 c.restoreState()
 def position(code):
  e,s=P[code]['at'];a,b=x+w*.5+(e-cx)*k,y+h*.5+(s-cy)*k
  assert x+3<a<x+w-3 and y+3<b<y+h-3,(code,a,b,x,y,w,h)
  return a,b
 return k,position
def needle(x,y):
 rect(x-12,y-12,24,40,PAPER,3)
 draw(x,y,'N',9.2,'Bold',INK,'C')
 line(x,y+3,x-4.4,y+19,RED,1.34)
 line(x,y+3,x+4.4,y+19,RED,1.34)
 line(x,y+4,x,y+23,INK,1)
def ruler(x,y,k,m=100):
 w=k*m
 rect(x-6,y-20,w+12,26,PAPER,2.4)
 line(x,y,x+w,y,INK,1.2)
 for i in [0,.5,1]:line(x+w*i,y,x+w*i,y-4,INK,.8)
 draw(x+w*.5,y-7.2,f'{m} m',7.8,'Mono',INK,'C')
def intersects(a,b):return a[0]<b[2]and a[2]>b[0]and a[1]<b[3]and a[3]>b[1]
def attached(a,b,name,code,pageNo,off,seen,x1,y1,x2,y2):
 x,y=a+off[0],b+off[1]
 n=8.85
 width=span(name,'Head',n)+13
 x=max(x1+width/2+3,min(x,x2-width/2-3));y=max(y1+11,min(y,y2-11))
 box=(x-width*.5-1,y-9.3,x+width*.5+1,y+9.3)
 check=[tag for tag,area in seen if intersects(box,area)]
 assert not check,(page,name,check,box)
 seen.append((name,box))
 ink=RED if code in ['W06','A01','N05']else INK
 line(a,b,x,y,PAPER,2.65);line(a,b,x,y,ink,.96)
 dot(a,b,3.45,PAPER);dot(a,b,2.15,ink)
 rect(x-width*.5,y-8.45,width,16.9,PAPER,2.3)
 rect(x-width*.5+.6,y-7.85,width-1.2,15.7,ink,1.9)
 draw(x,y+3.05,name,n,'Head',PAPER,'C')
 link(x-width*.5,y-8.45,width,17,pageNo)
def general(n):
 ext=n==76
 start('东门与北部家属区总图'if ext else '校本部总平面图',family='SITE PLAN   /   P%02d'%n)
 draw(M,71,'扩展总平面' if ext else '校本部总平面',21,'Song')
 draw(R,69,'上北下南    /    点击地名打开分区图',9.6,'Head',SOFT,'R')
 x=M;y=86;w=CW;h=CW*.6
 k,pos=mapcrop(n,x,y,w,h,*A[n]['aim'][:2],A[n]['scale'])
 seen=[]
 if not ext:
  notes=[('W06','西门',-23,39),('W05','科技实验楼',13,32),('W01','18 栋',4,-33),('W09','西操场',-35,-15),
    ('F01','工程训练中心',-46,-16),('C05','土木科研楼',10,-18),('B03','国家重点实验室',-1,-17),
    ('H02','詹天佑像',-14,19),('F05','活动中心体育馆',4,-21),('C01','图书馆',13,-25),
    ('A01','南门',0,19),('A02','第一教学楼',0,-20),('G01','铁道实训场',-26,21),('A03','第二教学楼',-6,18),
    ('B02','基础教学大楼',4,21),('H01','沁园',-20,13),('H05','泽园',-6,-18),
    ('D01','春晖楼',-4,18),('D02','开元楼',0,25),('B04','学生服务大厅',39,-26),
    ('H06','八零广场',-5,25),('E09','9 号公寓',9,-16),('E15','学一食堂',-10,-24),('E16','学二食堂',1,27),
    ('E17','综合餐厅',-5,-20),('E12','12 号公寓',-7,23),('D05','大礼堂',-5,22),('A05','第四教学楼',0,19)]
 else:
  notes=[('N01','北部家属院',15,-25),('N02','红瓦住宅区',-30,-20),('N03','东门路',-4,25),('N04','东街北侧住宅',15,-20),
   ('N05','东门',10,-24),('N06','胜利北街',48,13),('M01','教工住宅',-30,-7),('M04','秦沈道',-49,6),
   ('W06','西门',-29,13),('W09','西操场',-39,-24),('W01','18 栋',15,18),('B02','基础教学大楼',12,21),
   ('A01','南门',-5,23),('H06','八零广场',-5,-18),('E15','学一食堂',44,-3),('E16','学二食堂',42,5),('E12','学生公寓',65,-6),
   ('D01','春晖楼',0,21),('C01','图书馆',-12,-21),('L08','京广高铁',34,20),('G01','铁道实训场',-21,22)]
 for code,label,dx,dy in notes:
  area=next(j for j,t in enumerate(sectors,19)if code in t[3].split())
  attached(*pos(code),label,code,area,(dx,dy),seen,x,y,x+w,y+h)
 needle(R-19,y+18);ruler(M+14,y+h-11,k)
 end('平面位置以原工程的校园轴线为基准。图上比例仅适用于模型，不作实地测量依据。')
def dotlabel(code,a,b,used,step,x1,y1,x2,y2):
 shifts={'G01':(-9,3),'G02':(10,3),'D03':(-7,-3),'D04':(7,3),'W01':(-3,-1),'W10':(6,3),'N06':(19,9),'N05':(-8,-6),'H02':(-4,1)}
 dx,dy=shifts.get(code,(0,0));w=25.3
 off=[(dx,dy)]+[(ix*r,iy*r)for r in [11,18,27,32]for ix,iy in [(1,0),(0,1),(-1,0),(0,-1),(-1,-1),(1,1),(1,-1),(-1,1)]]
 for u,v in off:
  x=a+u;y=b+v;box=(x-w*.5-1,y-8.7,x+w*.5+1,y+8.7)
  if box[0]<x1 or box[2]>x2 or box[1]<y1 or box[3]>y2:continue
  if not any(intersects(box,p) for p in used):break
 else:raise ValueError(('map crowding',page,code))
 used.append(box)
 if abs(u)>12 or abs(v)>7:
  line(a,b,x,y,WHITE,2.5);line(a,b,x,y,INK,1);dot(a,b,2.5,WHITE);dot(a,b,1.5,INK)
 ink=RED if code[0] in 'HW' or code in ('A01','G01','N05','D01','E09')else INK
 rect(x-w/2,y-7.7,w,15.4,WHITE,2.1);rect(x-w/2+.81,y-6.89,w-1.62,13.78,ink,1.72)
 draw(x,y+3.1,code,9.1,'Bold',WHITE,'C')
 number=int(P[code]['shots'][0][1:]);link(x-w/2,y-7.7,w,15.4,25+(number-1)//16)
def sector(i,data):
 title,en,(cx,cy,m),keys,note=data;ext=i==6
 start(title,family='BUILDING INDEX   /   %02d'%i)
 draw(M,74,title,21.5,'Song');draw(R,72,en,9.8,'Mono',RED,'R')
 x=M;y=91;w=463;h=182 if ext else 410
 k,pos=mapcrop(76 if ext else 2,x,y,w,h,cx,cy,m)
 needles=(x+19,y+18)
 anchors=[(needles[0]-14,needles[1]-14,needles[0]+14,needles[1]+30),(x+8,y+h-32,x+81,y+h-3)]
 for code in keys.split():dotlabel(code,*pos(code),anchors,i,x,y,x+w,y+h)
 needle(*needles);ruler(x+15,y+h-11,k,100 if ext else 50)
 if ext:
  pic(71,x,287,w,214,'f',(.5,.518))
  caption(x,518,w,71)
 else:para(x,521,note,w,9.35,cap=2,lead=15.4)
 q=x+w+22;tw=R-q
 rect(q,y,tw,23,INK)
 for off,txt in ((9,'编号'),(52,'名称'),(tw-46,'主机位')):draw(q+off,y+15.7,txt,8.3,'Head',PAPER)
 num=keys.split()
 rh=min(29.8,430/len(num))
 for j,code in enumerate(num):
  top=y+23+j*rh
  if j%2:rect(q,top,tw,rh,'#EEEFE9')
  r=P[code];cap=top+rh*.5+3.45
  draw(q+9,cap,code,10.65,'Bold',RED)
  draw(q+52,cap,r['title'],10.25,'Head',limit=tw-102)
  draw(R-13,cap,r['shots'][0],10,'Mono',SOFT,'R')
  link(q,top,tw,rh,25+(int(r['shots'][0][1:])-1)//16)
 line(q,y+23+rh*len(num),R,y+23+rh*len(num))
 if ext:
  draw(q,360,'从总图找到东门',14.5,'Song')
  para(q,386,note,tw,10.4,lead=18.7,cap=4)
  para(q,468,'在 Blender 中切换至扩展场景。P72 沿东门路向东，P71 从校内望向胜利北街，P109 从校外回看校门。',tw,10.4,lead=18.7,cap=4)
 end('分区索引  /  点击图上的编号或右侧条目，可查对应主机位。')
def contact(index):
 startIndex=(index-1)*16+1;last=startIndex+15
 start('机位 P%02d 至 P%02d'%(startIndex,last),family='CAMERA INDEX   /   %02d'%index)
 draw(M,67,'机位图集',18.5,'Song');draw(R,66,'P%02d   /   P%02d'%(startIndex,last),11,'Bold',RED,'R')
 col=193.5;row=119.4;ww=171.5;hh=ww*.6
 for j in range(16):
  n=j+startIndex
  x=M+(j%4)*col;y=78+(j//4)*row
  pic(n,x,y,ww,hh,'t',jump=False)
  label=A[n]['name'].replace(' · ','  ')
  draw(x,y+hh+10.5,'P%02d'%n,8.1,'Bold',RED)
  draw(x+25,y+hh+10.5,label,7.89,'Head',INK,limit=col-34)
  where={113:33,127:33,128:33,117:34,118:34,119:35,120:35}.get(n) or next((idx for idx,g in enumerate(features,7)if n in g[2:5]),None)
  if where is None and A[n]['links']:where=next(idx for idx,g in enumerate(sectors,19)if A[n]['links'][0]in g[3].split())
  link(x,y,ww,hh+12,where or {1:3,2:4,70:5,76:6}.get(n,2))
 end('机位图集  /  在大纲视图搜索 P 编号，或在本地图集按同一编号查看原图。')

def detailpage(code,name,num,zoom,idx,label,body,note):
 start('精修前后 · '+name,family='LANDMARK STUDY   /   '+code)
 draw(M,75,name,22,'Song')
 draw(R,73,'同机位对照     /     P%02d'%num,10.1,'Head',RED,'R')
 gap=13;xw=(CW-gap)*.5
 for i,(kind,tag,ink) in enumerate([('r','原版',SOFT),('u','精修版',RED)]):
  x=M+i*(xw+gap)
  pic(num,x,92,xw,xw*.6,kind)
  draw(x,336,tag,10,'Head',ink)
  draw(x+xw,336,A[num]['name'],9.4,'Text',SOFT,'R')
 line(M,351,R,351)
 w=(CW-2*gap)/3;y=367
 pic(num,M,y,w,w*.6,'s',jump=False)
 draw(M,533,code,9.7,'Bold',RED);draw(M+28,533,'单体全貌',9.55,'Head')
 link(M,y,w,176,37)
 x=M+w+gap
 pic(zoom,x,y,w,w*.6,'f')
 caption(x,533,w,zoom,n=9.2)
 x+=w+gap
 draw(x,383,label,14.4,'Song')
 bottom=para(x,408,body,w,10.5,'Text',INK,17.7,6)
 assert bottom<515
 para(x,532,note,w,8.9,'Text',SOFT,14,1)
 if idx==1:link(x,517,w,24,12)
 else:link(x,517,w,24,'https://www.redian720.com/pano/demo/sjztddx/?from=singlemessage')
 end('地标精修对照  /  点击单体图查看编辑方法，点击校园画面查找相机编号。')

def film():
 start('漫游时间线',family='NATIVE ANIMATION')
 draw(M,75,'铁大漫游',23,'Song');draw(R,74,'87 秒   /   24 帧每秒   /   2,088 帧',10.1,'Head',RED,'R')
 cw=(CW-25)/2
 pic(89,M,95,cw,122,'f',(.57,.535));pic(3,M+cw+25,95,cw,122,'f',(.53,.545))
 for i in range(2):
  x=M+i*(cw+25)
  rect(x,232,cw,22,INK)
  for off,label in [(10,'镜头'),(62,'片中时间'),(140,'画面'),(cw-94,'Blender 帧段')]:draw(x+off,246.7,label,8.3,'Head',PAPER)
  for j in range(11):
   r=data['chapters'][i*11+j];y=254+j*23.4
   sec=r['start']
   tt='%02d:%02d'%(int(sec//60),int(sec%60))+('.5' if sec%1 else '')
   begin=round(sec*24)+1;last=begin+round(r['duration']*24)-1
   if j%2==1:rect(x,y,cw,23.4,'#EEEFE9')
   draw(x+10,y+15.35,r['id'],10.4,'Bold',RED)
   draw(x+62,y+15.35,tt,10,'Mono',SOFT)
   draw(x+140,y+15.35,r['name'],9.64,'Head',limit=cw-246)
   draw(x+cw-11,y+15.35,'%04d - %04d'%(begin,last),9.55,'Mono',SOFT,'R')
   if r['link']:
    where=next(k for k,region in enumerate(sectors,19)if r['link']in region[3].split())
    link(x,y,cw,23.4,where)
  line(x,254+11*23.4,x+cw,254+11*23.4)
 para(M,537,'从西侧铁路出发，经南门和校园中轴抵达生活区，最后回到铁道实训场和全校鸟瞰。不同镜头之间使用剪辑跳转。',CW,10.1,cap=1)
 end('在放映场景选择相机 T00。点击表中镜头可查相应片区。')
def user():
 start('Blender 工程使用',family='WORKING WITH THE MODEL')
 draw(M,75,'打开与编辑模型',22,'Song')
 levels=[
  (1,'校本部','P01 全景  /  P02 北向总平'),
  (70,'扩展','P70 东门与家属区  /  P76 扩展总图'),
  (113,'漫游','P113 基教  /  城市街景背景'),
  (89,'放映','T00 动画相机  /  22 段镜头')]
 for i,(n,title,remark)in enumerate(levels):
  x=M+i*195
  pic(n,x,94,183,102,'b'if n!=89 else 'f',jump=False)
  draw(x,216,title,12.2,'Head')
  draw(x,232,remark,8.15,'Text',SOFT,limit=184)
  link(x,94,184,143,[3,5,33,36][i])
 line(M,252,R,252)
 notes=[
  ('选择场景','右上方可切换五个场景。除上图四种，还可在「旧馆对照」里用 P98 看原泳池和体育馆。共用物体的修改会同步。'),
  ('定位建筑','在大纲视图搜索楼名或编号。选名称含“整组移动”的空物体，再按数字小键盘小数点聚焦。打开叠加层可显示编辑辅助。'),
  ('调用机位','到场景属性的摄影机栏输入 P 编号，按数字小键盘 0 查看，按 F12 渲染。东门和家属区机位请在扩展或漫游场景调用。'),
  ('检查外观','视口显示简化树木和电动车，渲染时自动切换细节。楼下近景工作区可近距离看门窗。阳台封窗备选方案位于 89 号集合。'),
  ('查看地标','打开工具目录中的「地标单体.blend」，切换十个场景。每组第 1 帧看全貌，按右方向键切换近景。场景中的原点已移到建筑附近。'),
  ('坐标与材质','单位为米。18 栋中塔是原点。X 正向顺校园向南，Y 正向顺校园向东，Z 正向朝上。天空已内嵌，打开工程无需联网。')]
 for i,(title,note) in enumerate(notes):
  x=M+(i%2)*396;y=281+(i//2)*94
  draw(x,y,'%02d'% (i+1),11.7,'Bold',RED)
  draw(x+28,y,title,12.9,'Head')
  para(x+28,y+20,note,329,10.0,lead=16.65,cap=4)
 end('推荐使用 Blender 5.3.1。轻量 GLB 保留分组和顶点色，适合快速查看。')
def sources():
 start('资料链接与校准方法',family='SOURCES')
 draw(M,74,'资料链接与校准方法',22,'Song')
 draw(R,72,'点击带下划线的名称打开网页',9.62,'Head',SOFT,'R')
 y=97
 for k,(category,title,url,text) in enumerate(reference):
  if category:
   if k:y+=11
   line(M,y,R,y,INK,.89)
   draw(M,y+17,category,10.2,'Head',RED)
  else:line(M+126,y,R,y,LINE,.51)
  w=draw(M+126,y+17,title,9.93,'Head',INK,limit=208)
  line(M+126,y+20.65,M+126+w,y+20.65,SOFT,.6);link(M+126,y+1,215,22.2,url)
  draw(M+370,y+17,text,9.67,'Text',SOFT,limit=CW-370)
  y+=23.7
 line(M,y,R,y)
 para(M,y+24,'对齐方法',130,11,'Head',RED)
 y=para(M+126,y+24,'以西区已完成模型为基准，利用 25 个控制点将两套底图对齐至同一平面，再依据航拍和地面视角调整高差与立面。两套底图在所选控制点上的残差中位数约为 0.66 米、0.49 米。该数值只衡量底图配准，不能作为单栋建筑的实测精度。',CW-126,9.7,'Text',SOFT,16.2,4)
 assert y<559,y
 end('资料按公开可见画面综合使用，年份有差异。视频平台和地图网页可能要求登录。')
def choices():
 start('影像差异与待核对项',family='SCOPE & ASSUMPTIONS')
 draw(M,74,'影像差异与待核对项',22,'Song')
 para(M,100,'本册展示校园外观。楼层、背立面、次要入口和屋顶设备按可见资料推定。门牌、楼号和改建情况以学校现场为准。',CW,10.35,'Text',SOFT,17,2)
 for j,((heading,label,url,body),n)in enumerate(zip(updates,[98,94,100,8,42])):
  top=119+87*j
  line(M,top,R,top)
  pic(n,M,top+7.2,139,73,'f'if n!=8 else 't')
  x=M+160
  draw(x,top+20,heading,13.4,'Head')
  para(x,top+40,body,589,10.1,'Text',SOFT,15.4,2)
  a=draw(x,top+72,'依据  /  '+label,8.97,'Head',RED)
  line(x,top+75.5,x+a,top+75.5,RED,.55);link(x,top+60,a+2,20,url)
  draw(R,top+20,'P%02d'%n,9.75,'Bold',SOFT,'R')
 end('城市天际线、家属区窗格、树木、车辆和人物含艺术化处理。模型不适用于施工或测绘。')
def finish():
 start('封底',INK)
 pic(112,0,0,W,389,'b',(.46,.53))
 logo(M-2,414,1.48,BRICK)
 draw(M,516,'石家庄铁道大学',25,'Song',PAPER)
 draw(M,543,'校本部三维图志   /   2026.12',10.4,'Text',SKY)
 draw(R,463,'SHIJIAZHUANG TIEDAO UNIVERSITY',11.2,'Bold',PAPER,'R')
 draw(R,486,'MAIN CAMPUS    /    ARCHITECTURAL MODEL',9.9,'Mono',SKY,'R')
 draw(R,539,'个人建模项目    /    校园外观近似复原',9.8,'Text',SKY,'R')
 end('由同一份 Blender 工程取景与渲染',True)
def build():
 cover();contents()
 overview(1,'校本部全景','MAIN CAMPUS','西侧铁路与操场相邻，南侧为北二环东路和石津干渠。南门、第一教学楼、沁园与图书馆沿校园中轴排列。')
 general(2)
 overview(70,'东门与北侧家属院','EXTENDED MODEL','东北侧延伸经过住宅组团，接到东门外的胜利北街。围墙以内的主要校舍按单体分组，家属区和沿街配楼按区块组织。')
 general(76)
 for j,r in enumerate(features,1):feature(j,r)
 for j,r in enumerate(sectors,1):sector(j,r)
 for j in range(1,9):contact(j)
 for row in edits:detailpage(*row)
 film();user();sources();choices();finish()
 print(page,'pages',len(missing),'glyph errors',missing,flush=True)
 assert page==40
 assert not missing
 c.save()
 report={'pages':len(chart),'chapters':chart,'missing':list(missing)}
 with doc.open('rb')as source:
  pdf=PdfReader(source)
  assert len(pdf.pages)==page
  txt=[p.extract_text()for p in pdf.pages]
  assert all(t.strip()for t in txt)and '石家庄铁道大学'in txt[0]
  assert all('P%02d'%n in txt[24+(n-1)//16]for n in range(1,129))
  assert all(code in txt[index] for index,(_,_,_,keys,_)in enumerate(sectors,18) for code in keys.split())
  report['links']=sum(len(p.get('/Annots',[]))for p in pdf.pages)
  report['toc']=len(pdf.outline)
  print('PDF',len(pdf.pages),'pages,',report['links'],'links,',report['toc'],'outline entries',doc.stat().st_size)
 (work/'核验'/'图册核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=1),'utf8')
 if not proof:os.replace(doc,root/'成果'/'校本部图册.pdf')
if __name__=='__main__':build()

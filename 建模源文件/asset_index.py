"""One-page image index of the ten native Blender assets. Requires --plates and bookfonts.py."""
from pathlib import Path
import json,subprocess
from reportlab import rl_config
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
rl_config.useA85=0
root=Path(__file__).resolve().parent.parent
work=root/'工作';proof=work/'核验';tmp=root/'tmp'/'pdfs';dest=root/'成果'/'工具'
index=json.loads((proof/'单体回读.json').read_text('utf8'))['scenes']
for key in ['Text','Head','Song']:fm.registerFont(TTFont(key,str(tmp/(key+'.ttf'))))
fm.registerFont(TTFont('Mono','C:/Windows/Fonts/consolab.ttf'))
W,H=1152,902
M=39;R=W-M;G=15
doc=tmp/'地标单体索引.pdf'
c=canvas.Canvas(str(doc),pagesize=(W,H),pageCompression=1)
c.setTitle('石家庄铁道大学 · 十处地标单体索引')
ink,dim,paper,red,rule=map(HexColor,['#142f34','#53676a','#f8f7f2','#af3826','#c4d2cc'])
def text(x,y,t,f='Head',s=13,col=ink,right=False):
 w=fm.stringWidth(t,f,s)
 c.setFont(f,s);c.setFillColor(col);c.drawString(x-w if right else x,H-y,t)
 return w
def stroke(y,color=rule,t=.75,x=M,w=R-M):
 c.setLineWidth(t);c.setStrokeColor(color);c.line(x,H-y,x+w,H-y)
c.setFillColor(paper);c.rect(0,0,W,H,fill=1,stroke=0)
stroke(35,red,2.6,M,25)
text(M+35,39,'石家庄铁道大学   /   校本部三维图志','Head',12)
text(R,39,'MODEL LIBRARY    /    01 - 10','Mono',12,dim,True)
text(M,85,'校本部地标单体','Song',31)
text(R,84,'编号与主工程的集合一致。P 编号对应校园相机。','Text',12,dim,True)
items=list(index.items())
assert [k for k,_ in items]==['B02','E15','E16','E17','A02','C01','D01','D02','A01','H01']
y=107
for row in ((1,2,3),(4,5,6),(7,8,9,10)):
 w=(R-M-G*(len(row)-1))/len(row);h=w*.6
 for j,i in enumerate(row):
  k,info=items[i-1];x=M+j*(w+G);title=info['name'].split('  ')[1].split(' ·')[0]
  if k=='H01':title='沁园与世纪钟'
  img=work/'单体高清'/('P%02d.png'%i)
  c.drawImage(str(img),x,H-y-h,width=w,height=h)
  text(x,y+h+20,k,'Mono',13.8,red)
  span=text(x+37,y+h+20,title,'Head',13.7)
  cams=info['cameras'][1:]
  key=cams[0]+('  /  '+cams[-1] if len(cams)>1 else '')
  assert span+47+fm.stringWidth(key,'Mono',11.8)<w
  text(x+w,y+h+20,key,'Mono',11.8,dim,True)
 y+=h+43
assert y<861
stroke(853)
text(M,880,'在「地标单体.blend」中切换场景。第 1 帧看全貌，按右方向键查看其他机位。','Text',11.8,dim)
text(R,880,'外观近似复原   /   各图比例不同','Head',11.8,ink,True)
c.showPage();c.save()
subprocess.run(['pdftoppm','-jpeg','-jpegopt','quality=96','-scale-to','2688','-singlefile',doc,dest/'地标单体索引'],check=True)
print(dest/'地标单体索引.jpg')

"""A2 scale drawing and one large-screen PNG. Annotation centres in local campus metres."""
from pathlib import Path
import sys,math,os,json,itertools,subprocess,shutil
from reportlab import rl_config
rl_config.useA85=0
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A2,landscape
from pypdf import PdfReader
root=Path(__file__).resolve().parent.parent
tmp=root/'tmp'/'pdfs';jpg=tmp/'jpg';work=root/'工作'
data=json.loads((work/'核验'/'地点.json').read_text('utf8'))
P={p['code']:p for p in data['places']};A=next(p for p in data['photos']if p['id']=='P76')
for name in ['Text','Head','Song']:fm.registerFont(TTFont(name,str(tmp/(name+'.ttf'))))
for name,fn in [('Mono','consola.ttf'),('Bold','consolab.ttf')]:
 fm.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/fn)))
W,H=landscape(A2);M=42;CW=W-2*M;k=CW/A['scale'];x0=M+(A['scale']/2-A['aim'][0])*k;y0=143+(.3*A['scale']-A['aim'][1])*k
doc=tmp/'校本部定位图.pdf'
c=canvas.Canvas(str(doc),pagesize=(W,H),pageCompression=1)
c.setAuthor('Astra  /  Campus model study')
c.setTitle('石家庄铁道大学 · 校本部建筑定位图')
c.setSubject('85 处地标与 3 座校门，含东门及家属区。基于 P76 北向正投影。')
PAPER='#F8F7F2';WHITE='#FFFFFF';INK='#142F34';SOFT='#526568';FADE='#7A8C8B';RED='#AC3922';LINE='#C8D1CB';LIGHT='#DFE8E1';SKY='#D5DEDB'
palette={'校门与沿街':'#96391F','教学与科研':'#133D51','院落与公共建筑':'#4C4540','宿舍与食堂':'#60405B','园林与运动':'#205438','铁道与实训':'#795012'}
def rect(x,y,w,h,fill,r=0):
 c.setFillColor(HexColor(fill))
 if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
 else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(x,y,x2,y2,ink=LINE,t=.7):
 c.setStrokeColor(HexColor(ink));c.setLineWidth(t);c.line(x,H-y,x2,H-y2)
def dot(x,y,r,ink):
 c.setFillColor(HexColor(ink));c.circle(x,H-y,r,stroke=0,fill=1)
def span(s,f,n):return fm.stringWidth(str(s),f,n)
missing=set()
def text(x,y,s,n=12,f='Text',col=INK,align='L',maxw=None):
 for a in s:
  if ord(a)not in fm.getFont(f).face.charToGlyph:missing.add((f,a))
 w=span(s,f,n)
 if maxw:assert w<maxw,(s,w,maxw)
 if align=='C':x-=w*.5
 if align=='R':x-=w
 assert x>0 and y>0 and x+w<=W and y<H,(s,x,y,w)
 c.setFillColor(HexColor(col));c.setFont(f,n);c.drawString(x,H-y,s)
def X(e):return x0+e*k
def Y(s):return y0+s*k
def base():
 rect(0,0,W,H,PAPER)
 line(M,44,M+36,44,RED,3.8)
 text(M+52,48,'石家庄铁道大学',16,'Head')
 text(M+186,48,'SHIJIAZHUANG TIEDAO UNIVERSITY',14,'Bold',SOFT)
 text(W-M,48,'CAMPUS PLAN    /    85 PLACES    /    P76',14,'Bold',SOFT,'R')
 line(M,65,W-M,65)
 text(M,118,'校本部建筑定位图',37,'Song')
 text(W-M,114,'北二环东路 17 号      /      教学区、生活区、铁道实训场与家属院',16,'Head',SOFT,'R')
 c.drawImage(str(jpg/'bP76.jpg'),M,H-143-CW*.6,width=CW,height=CW*.6)
 line(M,H-58,W-M,H-58)
 text(M,H-29,'石家庄铁道大学   /   校本部三维图志',14,'Head')
 text(W/2,H-29,'按校园轴线定向，上北下南。比例尺仅适用于三维模型，建筑外观取自不同年份的资料。',13,'Text',SOFT,'C')
 text(W-M,H-29,'3D MODEL    /    A2',13,'Bold',SOFT,'R')
 # North and scale in the naturally empty northwest corner of the extended plinth.
 x=X(-260);y=Y(-321)
 line(x,y-23,x,y+23,INK,1.4);line(x,y-23,x-10,y+15,RED,2.8);line(x,y-23,x+10,y+15,INK,2.8)
 text(x,y-32,'N',16,'Bold',INK,'C')
 y+=49
 for j in [0,1]:rect(x-50*k+j*50*k,y,50*k,4,[INK,PAPER][j])
 line(x-50*k,y,x+50*k,y,INK,1);line(x-50*k,y+4,x+50*k,y+4,INK,1)
 for j in [0,1,2]:
  u=x+(j-1)*50*k
  line(u,y-3,u,y+5,INK,1)
  text(u,y+18,['0','50','100 m'][j],11.6,'Bold',INK,'C')
def inset():
 a=X(706);b=Y(-98);w=280*k;h=420*k
 rect(a,b,w,h,PAPER,5)
 l=a+23;r=a+w-23
 text(l,b+31,'图例',17.2,'Head')
 text(r,b+31,'85 处地点',13,'Head',SOFT,'R')
 line(l,b+45,r,b+45)
 for i,(name,ink)in enumerate(palette.items()):
  x=l+i%2*(w-42)*.5;y=b+71+(i//2)*24
  rect(x,y-9.5,13,10,ink,1.5)
  text(x+22,y,name,13,'Text')
 line(l,b+139,r,b+139)
 text(l,b+171,'从哪里看',17.2,'Head')
 text(r,b+171,'Blender 相机',13,'Head',SOFT,'R')
 for j,(label,nums)in enumerate([('西门与西操场','P105   P106'),('18 栋与科技实验楼','P88    P108'),('南门与第一教学楼','P18   P124'),('沁园与图书馆','P55   P123'),('基础教学大楼（基教）','P113   P114'),('春晖楼与开元楼','P125   P126'),('学一与学二食堂','P117   P119'),('机车与桥梁实训场','P43    P47 '),('东门与家属院','P71    P74 ')]):
  y=b+203+24*j
  text(l,y,label,13,'Text')
  text(r,y,nums,13.6,'Bold',RED,'R')
 line(l,b+417,r,b+417)
 text(l,b+444,'按机位号打开同名图片，或在离线导览中',12.7,'Text',SOFT,maxw=r-l)
 text(l,b+464,'搜索地点，查看楼体和周边环境。',12.7,'Text',SOFT,maxw=r-l)
# Each entry is label centre (not the pin). Use a short title where a long title obscures the building.
notes={
 'A01':(137,278),'W06':(-201,97),'N05':(825,-233),
 'L03':(111,353),'W07':(-227,41),'L04':(268,353,'石津干渠与天桥'),
 'A02':(169,161),'A03':(30,187),'A04':(-5,137),'A05':(266,206),'B01':(250,79),
 'B02':(363,66),'C01':(142,80),'C02':(189,10),'W05':(-92,128),
 'B03':(255,-126),'C05':(162,-184),'F03':(42,-75),'D04':(342,138,'一实'),'C03':(165,-45),'F02':(42,-107),
 'D03':(310,92,'五实'),'C04':(206,-68),'B06':(285,-75),'F01':(56,-185,'工程训练中心'),'D10':(263,259,'教材与水力实验'),
 'D01':(496,198),'D02':(499,261),'D05':(393,137),'B04':(332,-126,'学生服务大厅'),'D06':(349,161),'D08':(350,261),
 'M01':(-36,-198),'M02':(309,-197),'M03':(446,-193),'M04':(575,-193,'秦沈道旁住宅'),
 'N01':(168,-324),'N02':(575,-327),'N03':(675,-234),'N04':(841,-339),'N06':(875,-156),
 'W01':(-30,-5,'18 栋'),'W10':(13,41),'E15':(670,-109),'E16':(673,-55),'E17':(673,108),
 'B05':(393,-123),'D07':(418,165),'D09':(427,260),
 'E04':(539,76),'E05':(453,77),'E06':(646,0),'E07':(539,1),'E08':(454,0),
 'E09':(493,-70),'E10':(533,-125),'E11':(458,-125),
 'E12':(661,211),'E13':(663,164),'E14':(654,54),
 'W09':(-117,-46),'F05':(60,69),'F04':(67,6),'H01':(160,133),'H02':(108,-73),
 'H03':(68,93),'H04':(250,137),'H05':(463,99),'H06':(412,-29),'H07':(494,-33),
 'H08':(237,31),'H09':(353,-58),'H10':(117,229),
 'J02':(269,-44,'篮球场'),'J03':(526,137,'篮球场'),'J04':(600,139,'篮球场'),'J05':(578,-27),
 'G01':(-51,268,'东风 4 型 7149'),'G02':(42,267),'G03':(-57,223),'G04':(-32,198),'G05':(90,209),
 'G06':(-112,195),'W08':(-284,-85),'L08':(-272,209,'京广高铁')
}

def labels():
 assert notes.keys()==P.keys(),(notes.keys()-P.keys(),P.keys()-notes.keys())
 cards={};issues=[]
 for code,(u,v,*rest)in notes.items():
  loc=P[code];a,b=loc['at'];label=rest[0]if rest else loc['title']
  gate=code in ('W06','N05','A01')
  color=RED if gate else palette[loc['group']]
  size=13.5 if gate else 10.1 if loc['pin']>=3 else 9.4
  width=span(label,'Head',size)+(19 if gate else 10.8)
  height=23.4 if gate else 17.3
  cards[code]=(u,v,width,height,a,b,label,color,size)
 def inside(a,b,u,v,w,h,buf):
  return abs(a-u)<w*.5+buf and abs(b-v)<h*.5+buf
 for code,(u,v,w,h,a,b,label,ink,n)in cards.items():
  if u+w*.5>706 and v+h*.5>-98:issues.append((code,'inset'))
  if abs(u-A['aim'][0])+w/2>690 or abs(v-A['aim'][1])+h/2>413:issues.append((code,'outside'))
  for name,(i,j,f,g,m,o,*_)in cards.items():
   if name<code and abs(u-i)<.5*(w+f)+1.8 and abs(v-j)<.5*(h+g)+1.8:issues.append(('overlap',name,code))
   if inside(a,b,i,j,f,g,4.2):issues.append(('pin',code,name))
   if name!=code and any(inside(a+(u-a)*t/24,b+(v-b)*t/24,i,j,f,g,1.5)for t in range(1,24)):issues.append(('lead',code,name))
   if name!=code and any(math.hypot(a+(u-a)*t/24-m,b+(v-b)*t/24-o)<4.5 for t in range(1,24)):issues.append(('dot',code,name))
  line(X(a),Y(b),X(u),Y(v),WHITE,3.15)
  line(X(a),Y(b),X(u),Y(v),ink,1.45)
 for u,v,w,h,a,b,label,ink,n in cards.values():
  dot(X(a),Y(b),4.45,WHITE);dot(X(a),Y(b),3.05,ink)
  x=X(u-w*.5);y=Y(v-h*.5);r=3.2
  rect(x,y,w*k,h*k,WHITE,r)
  rect(x+.85,y+.85,w*k-1.70,h*k-1.70,ink,r-.62)
  text(X(u),Y(v+n*.355),label,n*k,'Head',WHITE,'C')
 return issues
base();inset();issues=labels();c.showPage();c.save()
print('labels',len(P),'conflicts',issues,'missing',missing)
if '--proof'in sys.argv:
 subprocess.run(['pdftoppm','-png','-singlefile','-scale-to','1800',str(doc),str(tmp/'定位预览')],check=True)
else:
 assert not issues and not missing
 pdf=PdfReader(doc)
 assert len(pdf.pages)==1 and '石家庄铁道大学'in pdf.pages[0].extract_text()
 target=root/'成果'/doc.name
 shutil.copyfile(doc,target)
 subprocess.run(['pdftoppm','-png','-singlefile','-scale-to','5200',str(doc),str(target.with_suffix(''))],check=True)
 print('printed',target,target.stat().st_size)

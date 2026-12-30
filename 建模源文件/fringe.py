"""South fence, median topiary and the narrow wooded walk beside the canal."""
from gardenkit import *
import urban
import siteplan as T
import greens
r=Random(3882)
palette("""
leaf canopyGold=CCBD49 canopyLime=AFB744 canopyLight=EDD466 canopyWine=853F3C canopyDark=643739 canopyRed=AE4A41
metal paintedgreen=286656
""")
def hedgetree(n,cs):
 with G(n,'修剪树 · '+('金叶'if n=='X15'else'红叶'),(0,0),typ='构件')as g:
  m=g['tree']
  p=g['视口简模']
  p.disc(0,0,-.042,.119,2.062,'bark1',6)
  p.box(0,0,1.861,2.16,2.04,1.374,cs[0])
  p.box(0,0,3.218,2.113,2,.129,cs[2])
  m.disc(0,0,-.043,.111,2.317,'bark1',8,.078)
  for j in range(6):
   p=walk((0,0),vec(j*TAU/6),r.uniform(.411,.716))
   m.rod((0,0,1.511),(*p,2.341),.058,'bark',6,.031)
  m.box(0,0,1.981,1.855,1.84,1.281,cs[0])
  for i in range(8):
   for j in range(8):
    for k in range(6):
     if i not in(0,7)and j not in(0,7)and k not in(0,5):continue
     x=(i-3.5)*.269+r.uniform(-.045,.048);y=(j-3.5)*.259+r.uniform(-.051,.039);z=2.04+k*.233+r.uniform(-.051,.068)
     c=r.choice(([cs[0],cs[0],cs[1],cs[2],cs[1]]) if k<4 else [cs[2],cs[0],cs[0]])
     m.ball(x,y,z,r.uniform(.226,.329),r.uniform(.228,.311),r.uniform(.162,.221),c,6,3,.14)
     for t in range(5):
      a=r.uniform(0,TAU);p=(x+.253*cos(a),y+.254*sin(a),z+r.uniform(-.123,.161))
      u=walk(p,vec(a),.136)
      m.patch([p,(u[0],u[1],p[2]+.059),(p[0]+.146*sin(a),p[1]-.151*cos(a),p[2]+.111)],c)
def enclosure(g,ps,c='iron',pillar='limestone',solid=False):
 for a,b in pairs(ps,False):
  f=edge(g,a,b);L=dist(a,b)
  n=max(1,round(L/4.688))
  f.box('墙体',0,0,-.117,L,.478,.563 if not solid else 2.263,'schist' if not solid else 'linen')
  f.box('墙体',0,0,.43 if not solid else 2.135,L,.558,.12,'stone')
  for x in lin(-L*.5,L*.5,n+1):
   f.box('墙体',x,0,.01,.497,.531,2.461,pillar)
   f.box('墙体',x,0,.02,.563,.575,.544,'granite')
   f.box('墙体',x,0,2.392,.563,.619,.092,'stone')
   f.box('墙体',x,0,2.48,.438,.487,.088,'cap')
  if solid:continue
  for z in [.641,1.864,2.002]:f.box('铁艺',0,0,z,L,.061,.046,c)
  for u in centers(-L*.5,L*.5,n):
   for t in centers(u-L*.5/n+.211,u+L*.5/n-.211,25):
    f.box('铁艺',t,0,.536,.036,.041,1.621,c)
def screenwall():
 with G('L06','南侧校墙与东侧围栏',(201,262),'全景 02、09｜校区边线与道路','分段石柱与铁栏杆，未画明的出入口和具体边界按画面推估。','配景')as g:
  enclosure(g,[(-172.88,194.688),(-125.13,209.821),(-84.905,230.379),(-48.102,246.82),(-13.998,262.151),(147.973,262.151)])
  enclosure(g,[(190.032,262.151),(373.242,262.149),(567.334,262.149),(662.197,262.152),(662.197,116.93),(662.197,-30.58),(662.197,-130.649)])
  enclosure(g,[(-117.81,-195.416),(-117.812,-149.568),(-124.752,-134.118)],'gun','putty',True)
  # Utility crossing carried above the south sidewalk.
  for x0,x1 in [(-3,145.611),(193.291,331.9),(383.71,661.422)]:
   n=ceil((x1-x0)/43)
   ln=lin(x0,x1,n+1)
   for x in ln:
    g['沿街管线'].disc(x,263.71,-.09,.178,10.341,'schist',9,.121)
    for j in (8.472,9.617):
     g['沿街管线'].box(x,263.71,j,.135,1.831,.081,'iron')
     for v in [-.686,0,.686]:g['沿街管线'].disc(x,263.71+v,j+.075,.071,.235,'guard',8)
   for x,y in pairs(ln,False):
    for j in (8.773,9.923):
     for v in [-.686,0,.686]:
      pts=[(x+(y-x)*t,263.71+v,j-2.68*t*(1-t)) for t in lin(0,1,9)]
      for p,q in pairs(pts,False):g['沿街管线'].rod(p,q,.017,'iron',5)

def gantry(g):
 m=g['横跨道路指示牌'];x=87.611;cy=288.691
 for y in (280.935,296.447):
  m.disc(x,y,-.127,.211,7.863,'alu',12,.146)
  m.disc(x,y,-.082,.379,.841,'granite',10)
 for v in [-.277,.277]:
  for z in (6.614,7.591):m.line((x+v,280.647),(x+v,296.731),z,.114,.131,'alu')
  for b in lin(280.81,295.72,17):
   m.rod((x+v,b,6.711),(x+v,b+.861,7.633),.042,'alu',6)
   m.rod((x+v,b,6.726),(x+v,b,7.663),.032,'alu',6)
 for y in [284.024,288.114,292.153]:
  f=Frame(g,x+.313,y,-pi/2)
  f.box('横跨道路指示牌',0,0,5.321,3.156,.116,1.973,'white')
  f.box('横跨道路指示牌',0,.061,5.381,3.039,.075,1.854,'paintedgreen')
  for d in [-1,1]:
   f.rod('横跨道路指示牌',(0,.11,5.561),(.236*d,.11,5.835),.049,'whitePaint',6)
  f.rod('横跨道路指示牌',(0,.11,5.561),(0,.11,6.079),.054,'whitePaint',6)
  f.box('横跨道路指示牌',0,.118,6.255,1.196,.048,.531,'white')
  f.box('横跨道路指示牌',0,.145,6.469,1.011,.052,.234,'paintedgreen')
  for s in [-1,1]:
   f.box('横跨道路指示牌',s*.496,.111,6.127,.175,.051,.213,'whitePaint')
   f.box('横跨道路指示牌',s*.514,.112,6.251,.517,.058,.227,'whitePaint')
def plantings():
 hedgetree('X15',('canopyGold','canopyLime','canopyLight'))
 hedgetree('X16',('canopyWine','canopyDark','canopyRed'))
 with G('L07','北二环隔离带、沿街树与岸边垂柳',(293,282.34),'官方全景 02、09｜卫星图','夹道修剪树、通行提示牌以及干渠步道。','配景')as g:
  gantry(g)
  m=g['路中绿带']
  for a,b in [(-45.45,83.83),(91.49,349.02),(361.26,662.14)]:
   for x in centers(a,b,round((b-a)/2.071)):
    i=round((x+50)/2.071)
    g.obj('X15' if i%8<5 else'X16',x,280.118,-.032,r.choice([0,pi]),[1.032,.957,r.uniform(.98,1.038)],'修剪乔木')
   for v in (279.019,281.147):
    m.line((a,v),(b,v),-.041,.611,.623,'hedge')
    for x in centers(a,b,round((b-a)/.735)):
     m.ball(x,v,.533,.528,.416,.223,r.choice(['hedge','privet','hedge2']),6,3,.127)
  for y,start,s,h in [(297.794,-193.96,6.787,1.131),(301.569,-195.201,6.483,1.31),(307.419,-194.614,9.831,.942)]:
   for v in np.arange(start,661.49,s):
    x=v+r.uniform(-.872,.875)
    if abs(x-355.324)<5.415:continue
    name=r.choice(['X01','X13','X05','X04','X01','X13','X02','X03'])if y<300 else r.choice(['X11','X11','X11','X02','X13'])
    tree(g,x,y+r.uniform(-.48,.421),-.232,h*r.uniform(.85,1.122),name,record=False)
    if y<300 and r.random()<.72:
     g.obj('@bush',x+1.747,y-.216,-.219,r.uniform(0,TAU),r.uniform(.858,1.525),'河岸灌木')
  for x in np.arange(-3.674,661.5,7.092):
   if abs(x-169)<22.481 or abs(x-355.3)<19:continue
   name=r.choice(['X01','X02','X02','X13','X13','X13','X03'])
   tree(g,x,265.911,-.065,r.uniform(.983,1.263),name,record=False)
   m.path(rectpts(x,265.911,1.873,1.883),-.081,.102,.129,'stone',True)
  # Unplanted shadows below the railway bridges are trimmed against the track alignments.
  tubes=[]
  for pts in urban.LINKS:
   direction=unit(sub(pts[1],pts[0]))
   tubes.append(strip([walk(pts[0],direction,-132.4),walk(pts[1],direction,202.8)],19.875))
  land=urban.VERGES.buffer(-1.028).difference(U(tubes)).intersection(rect(-336,-194.53,-6.847,263.32))
  sh.prepare(land)
  for x in np.arange(-313,2,4.997):
   for y in np.arange(-193.447,264.319,5.135):
    v=x+r.uniform(-1.113,1.131);w=y+r.uniform(-1.194,1.137)
    if not sh.contains_xy(land,v,w):continue
    if r.random()>.48:
     g.obj('@bush',v,w,-.252,r.uniform(0,TAU),r.uniform(.94,1.337),'路基灌丛')
    elif v>-203 and w>211:
     tree(g,v,w,-.275,r.uniform(.717,1.013),r.choice(['X03','X05','X01','X06','X02','X09']),record=False)
    elif r.random()<.31:
     tree(g,v,w,-.278,r.uniform(.55,.875),'X12',record=False)
  for v in [-89.612,-67.318,-44.411]:
   p=LineString(urban.spur)
   q=p.interpolate(p.project(Point(v,220)))
   x0=q.x+6.484;y0=q.y-13.531
   if land.contains(Point(x0,y0)):tree(g,x0,y0,-.263,1.047,'X01',record=False)
def border():
 screenwall();plantings()

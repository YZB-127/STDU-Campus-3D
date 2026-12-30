"""Geometry in a local grid. Drawing coordinates are east, south, height in metres.
The transfer to Blender swaps E and S and rewinds every polygon so it is compatible
with the existing West Gate drawing, which is in south, east, up coordinates.
"""
from pathlib import Path
from math import sin,cos,atan2,hypot,sqrt,pi,radians,ceil,floor
from random import Random
from collections import defaultdict
from array import array
import numpy as np
import shapely as sh
from shapely import Polygon,LineString,Point,box as rect
import json,sys,os
HERE=Path(__file__).resolve().parent
PROJECT=HERE.parent
WORK=PROJECT/'工作'/'构件'
WORK.mkdir(parents=True,exist_ok=True)
TAU=2*pi
rand=Random(1950)
ZONES={
'A':'21  南门与教学轴',
'B':'22  基础教学与校园中轴',
'C':'23  图书馆与科研院落',
'D':'24  春晖楼与东南院落',
'E':'25  学生生活区',
'F':'26  西北教学与训练',
'G':'27  铁道文化园与西南院落',
'H':'28  园林、雕塑与纪念场所',
'J':'29  街巷、运动空间与场地',
'K':'30  行道树、车辆与街具',
'L':'31  本部周界与底座',
'M':'32  家属区及东门引道  ·  环境',
'N':'33  东门、外街及北侧家属区  ·  延伸',
'S':'34  城市远景  ·  仅漫游',
'X':'90  构件母版'
}
# Display values are sRGB, followed by a surface family.
colors={}
def palette(text):
 for l in text.strip().splitlines():
  a=l.split()
  if len(a)<2:continue
  for pair in a[1:]:
   k,v=pair.split('=')
   colors[k]=(v,a[0])
palette("""
stucco white=F6F3E9 city=E4DED2 warm=DDD2BF porcelain=E9E5DB shell=EDE5D6 corn=EADBBE ivory=D6C9AD cotton=EEE9DB hall=E6DFC9 amber=D3AE7C pink=E6C1AA peach=E5BCAB salmon=CA9A83 sand=DBC2A9 shade=ACA396 lemon=F3DFAD buff=C8A785 putty=B7A48B clay=C69780 cream=F1DFC5 beige=DFD1BE cool=CAD2D5 graphite=697678 slate=869297 pale=DBDEE1 silver=B3B9BC linen=E1D3C7
stone limestone=EBE6D9 stone=D4C6AD jamb=A89B84 granite=6E7373 basalt=49494B vermilion=B17058 cap=E9E4D4 block=998F7A schist=88867D marble=F6F3E9 bronzeStone=895C48 darkred=8A4640 tan=BB8060 tawny=C79674 feldspar=CAAD99 blueStone=607782 mosaic=93724C plum=986960
metal iron=3D4649 gun=2D373E inox=ABB4B8 alu=D4DAD8 champagne=C7B69D lead=656F74 rust=975542 teal=467474 china=275285 black=1B2A32 greenframe=2F6052 yellow=ECB248 guard=EBD9BC sky=568AB8 copper=AE6F36 signal=D48839 navy=214866 rail=9D9586 seal=AF3830 darkblue=305374 brass=C49D59 bloom=D5BC72 grayblue=486276
glass window=4C6C77 glassB=386378 glassC=7593A0 glassD=293F4E glassE=587F8D glassF=9BB2B8 glassG=46656B glassH=71898A blue=19597B blue2=2E6A8F blue3=5086A8 mint=497364 mint2=688877 mint3=305948 curtain=999D91 emerald=1D4B4D curtain2=ABAA9A pv=274A6B pv2=355E81 atrium=597B81 skylight=91AFB2
paint whiteLine=F6F2DA whitePaint=F1F1E5 red=BA2526 faceRed=D5372B wine=82292C school=1A5081 clock=FAF1D9 time=393B36 creamline=ECD9AC courtblue=315892 courtsea=327A70 redcourt=B3453E courtline=EBDCCA green=C0C894 tealpaint=43817C safety=E8BB40
roof felt=8D8A80 asphalt=696964 lightroof=B2B0A6 edge=AFADA4 zinc=A7AEAB tile=6F7477 tile2=747573 tile3=918C85 claytile=AB6754 roofblue=688DA2 ridges=A29E92 cocoa=927E6D
ground path=C2BAAA pav=CCC5B9 graypav=BABAB3 finepav=D9D1BD joint=877E71 walk=CDAD90 walk2=BC9580 walk3=CFB6A3 road=686B6B road2=7C807E alley=9D9E95 gutter=535B5D kerb=DAD3C3 plaza=D9D2C3 steps=B3AEA5 graphitep=969287 riverbank=8F8A7D dust=AC9D83 gravel=938E82 darkroad=50595C
ground grass=8B9F65 turf=98AA70 park=83985C meadow=9AAE64 lawn=789557 glade=88A860 drygrass=ACB479 deepgrass=6D8550 earth=816746
leaf hedge=557341 sage=748850 hedge2=668246 privet=506237 auburn=91463A hedgelight=8C9D4D goldleaf=C79839 myrtle=355944 shadowleaf=2A4D36 brightleaf=739649 flower=DA533D rose=DE8664 marigold=F6C042
wood bark=705A45 trunk=594D41 timber=956840 board=B38457 darkwood=493E36 plank=BD9665
water lake=487E7C pool=72A9A4 wet=396665
cast monument=725842 monument2=4B5046 bronze=9B713E statue=B5864D
base paper=E9E6DD plinth=DBD6C9 plinthSide=B5AE9C reveal=574F45 ring=987344
emit lamp=FFF2CA signlight=CA3C2E
""")
def vec(th):return cos(th),sin(th)
def perp(v):return (-v[1],v[0])
def walk(p,v,a):return (p[0]+v[0]*a,p[1]+v[1]*a)
def mean(*pts):return tuple(sum(x)/len(x) for x in zip(*pts))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(p,t):return tuple(q*t for q in p)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(p):return scale(p,1/sqrt(dot(p,p)))
def arc(x,y,r,n=32,a=0,b=TAU,closed=True):
 return [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+int(not closed))]
def rectpts(x,y,w,d,th=0):
 c=cos(th);s=sin(th);a=w*.5*c;b=w*.5*s;j=d*.5*s;k=d*.5*c
 return [(x-a+j,y-b-k),(x+a+j,y+b-k),(x+a-j,y+b+k),(x-a-j,y-b+k)]
def area(p):
 return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))*.5
def loops(g):
 if g is None or g.is_empty:return
 if g.geom_type=='Polygon':
  yield g
 elif hasattr(g,'geoms'):
  for q in g.geoms:yield from loops(q)
def pairs(poly,closed=True):
 return zip(poly,poly[1:]+(poly[:1] if closed else []))
def lin(a,b,n):return [a+(b-a)*i/max(1,n-1) for i in range(n)]
def centers(lo,hi,n):return [lo+(hi-lo)*(j+.5)/n for j in range(n)]
def dist(a,b):return hypot(a[0]-b[0],a[1]-b[1])
def faceang(a,b):return atan2(b[1]-a[1],b[0]-a[0])
def seg(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def randglass(kind='window'):
 return rand.choice({'blue':('blue','blue','blue2','blue2','blue3','glassB'),'mint':('mint','mint','mint','mint2','mint3','mint2'),'deep':('glassB','glassD','glassD','glassG','glassB','window'),'old':('glassG','glassH','glassG','window','curtain','glassD','glassC','curtain2')}.get(kind,('window','window','glassB','glassC','glassD','glassE','glassG','glassH')))
class Mesh:
 def __init__(self):
  self.v=array('f');self.counts=array('i');self.indices=array('i');self.slots={};self.mats=array('H')
 def face(self,idx,k):
  # left-handed drawing plane, reverse indices for Blender
  self.indices.extend(reversed(idx));self.counts.append(len(idx));self.mats.append(self.slots.setdefault(k,len(self.slots)))
 def pts(self,vs):
  i=len(self.v)//3
  ext=self.v.extend
  for x,y,z in vs:ext((y,x,z))
  return i
 def patch(self,vs,k):
  i=self.pts(vs);self.face(range(i,i+len(vs)),k)
 def tube(self,rings,k,cap=True):
  n=len(rings[0]);i=self.pts((p for row in rings for p in row))
  if cap:self.face(range(i+n-1,i-1,-1),k)
  for row in range(len(rings)-1):
   for j in range(n):
    a=i+j;b=i+(j+1)%n
    self.face((a,b,b+n,a+n),k)
   i+=n
  if cap:self.face(range(i,i+n),k)
 def box(self,x,y,z,w,d,h,k,th=0):
  if min(w,d,h)<.0003:return
  a,b,c,e=rectpts(x,y,w,d,th);top=z+h
  i=len(self.v)//3;self.v.extend((a[1],a[0],z,b[1],b[0],z,c[1],c[0],z,e[1],e[0],z,a[1],a[0],top,b[1],b[0],top,c[1],c[0],top,e[1],e[0],top))
  self.indices.extend((i,i+1,i+2,i+3,i+7,i+6,i+5,i+4,i+4,i+5,i+1,i,i+5,i+6,i+2,i+1,i+6,i+7,i+3,i+2,i+7,i+4,i,i+3));self.counts.extend((4,)*6);self.mats.extend((self.slots.setdefault(k,len(self.slots)),)*6)
 def block(self,x,y,r,b,z0,z1,k):self.box((x+r)/2,(y+b)/2,z0,r-x,b-y,z1-z0,k)
 def poly(self,p,z,h,k):
  p=list(p)
  if p[0]==p[-1]:p=p[:-1]
  if len(p)<3 or abs(area(p))<1e-6:return
  if area(p)<0:p=p[::-1]
  if abs(h)<1e-6:self.patch([(x,y,z) for x,y in p],k)
  else:self.tube([[(x,y,t) for x,y in p] for t in (z,z+h)],k)
 def surface(self,g,z,k,h=0,side=None):
  for poly in loops(g):
   if poly.area<.0001:continue
   if not poly.is_valid:poly=poly.buffer(0)
   if poly.is_empty:continue
   if poly.geom_type!='Polygon':self.surface(poly,z,k,h,side);continue
   poly=sh.orient_polygons(poly)
   if not poly.interiors and len(poly.exterior.coords)<14 and not side:
    self.poly(list(poly.exterior.coords)[:-1],z-h,h,k)
    continue
   poly=sh.set_precision(poly,grid_size=.001)
   if poly.geom_type!='Polygon':self.surface(poly,z,k,h,side);continue
   tris=sh.constrained_delaunay_triangles(poly)
   for tri in tris.geoms:
    ps=list(tri.exterior.coords)[:-1]
    if area(ps)<0:ps.reverse()
    self.patch([(x,y,z) for x,y in ps],k)
    if h:self.patch([(x,y,z-h)for x,y in ps[::-1]],side or k)
   if h:
    poly=sh.orient_polygons(poly)
    for ring in [poly.exterior,*poly.interiors]:
     for a,b in pairs(list(ring.coords),False):
      self.patch([(*a,z-h),(*b,z-h),(*b,z),(*a,z)],side or k)
 def disc(self,x,y,z,r,h,k,n=24,r2=None):
  if not h:self.poly(arc(x,y,r,n),z,0,k)
  else:self.tube([[(u,v,t)for u,v in arc(x,y,rr,n)] for rr,t in [(r,z),(r if r2==None else r2,z+h)]],k)
 def rod(self,p,q,r,k,n=8,r2=None):
  if sum(abs(v) for v in sub(q,p))<.0001:return
  a=unit(sub(q,p));u=unit(cross(a,(1,0,0) if abs(a[0])<.85 else (0,1,0)));v=cross(a,u)
  vs=[plus(scale(u,cos(i*TAU/n)),scale(v,sin(i*TAU/n)))for i in range(n)]
  self.tube([[plus(t,scale(f,r0))for f in vs] for t,r0 in ((p,r),(q,r2 if r2!=None else r))],k)
 def ball(self,x,y,z,rx,ry,rz,k,n=10,m=5,rough=0):
  rings=[]
  for l in range(m+1):
   a=pi*(l/m-.5)*.952
   row=[]
   for j in range(n):
    t=TAU*(j+.45*(l%2))/n
    g=rand.uniform(1-rough,1+rough) if rough else 1
    row.append((x+g*rx*cos(t)*cos(a),y+g*ry*sin(t)*cos(a),z+g*rz*sin(a)))
   rings.append(row)
  self.tube(rings,k)
 def line(self,p,q,z,w,h,k,extra=0):self.box(*mean(p,q),z,dist(p,q)+extra,w,h,k,faceang(p,q))
 def path(self,points,z,w,h,k,closed=False):
  for p,q in pairs(points,closed):self.line(p,q,z,w,h,k,w*.06)
 def rim(self,x,y,z,r,w,h,k,n=36,a=0,b=TAU):
  self.path(arc(x,y,r,n,a,b,False),z,w,h,k)
 def store(self,name,center):
  keys=list(self.slots)
  for k in keys:assert k in colors, k
  f=WORK/(name+'.npz')
  v=np.frombuffer(self.v,'f').reshape(-1,3)
  pos=np.array([center[1],center[0],center[2]],dtype='f')
  np.savez(f,v=v-pos,ind=np.frombuffer(self.indices,'i'),cnt=np.frombuffer(self.counts,'i'),mat=np.frombuffer(self.mats,'H').astype('i'))
  return dict(file=f.name,mats=keys,verts=len(v),faces=len(self.counts),low=v.min(axis=0).tolist(),high=v.max(axis=0).tolist())

NAMES={'body':'主体与分翼','roof':'屋面、檐口与女儿墙','wall':'柱带、腰线与勒脚','frame':'窗框、窗台与遮阳','glass':'玻璃与门扇','door':'出入口与台阶','extra':'附属细部','air':'室外机与管线','plant':'屋顶机房与设备','solar':'太阳能阵列','sign':'标牌与铭刻','floor':'铺地','green':'绿地','rails':'栏杆','tree':'树冠与枝叶','mark':'地面标绘','metal':'金属构件','pool':'水面','bush':'灌木与花境','wood':'木作','bench':'座椅与桌凳','lamp':'夜间照明设施'}
groups=[]; placed=[]; bounds=[]; prototypes={}
# Regenerate individual buildings without disturbing the other groups' random sequences.
refinements={}
def G(code,name,origin,source='',desc='',typ='建筑',mode=''):
 g=Group(code,name,origin,source,desc,typ,mode);return g
class Group:
 def __init__(self,code,name,origin,source,desc,typ,mode):
  self.code=code;self.name=name;self.origin=tuple(origin)+(0,)*(3-len(origin))
  self.info=dict(code=code,name=name,at=self.origin,source=source,desc=desc,typ=typ,mode=mode,meshes=[],labels=[],items=[],footprints=[])
  self.parts=defaultdict(Mesh);self.saved=False
  assert not any(m['code']==code for m in groups),code
  groups.append(self.info)
 def __getitem__(self,part):return self.parts[part]
 def occupy(self,pts,margin=.0):
  if not hasattr(pts,'geom_type'):pts=Polygon(pts)
  for p in loops(pts):
   if margin:p=p.buffer(margin,join_style='mitre')
   bounds.append((self.code,p));self.info['footprints'].append(list(p.exterior.coords)[:-1])
 def text(self,s,x,y,z,w,h,k='red',angle=0,style='kai',depth=.056):
  assert k in colors,k
  self.info['labels'].append(dict(s=s,at=(x,y,z),w=w,h=h,k=k,a=angle,style=style,depth=depth))
 def obj(self,master,x,y,z=0,angle=0,s=1,tag=''):
  self.info['items'].append([master,x,y,z,angle,[s]*3 if isinstance(s,(int,float))else s,tag])
 def end(self):
  if self.saved:return
  self.saved=True
  if self.code in refinements:
   state=rand.getstate()
   try:
    rand.seed(810000+ord(self.code[0])*100+int(self.code[1:]))
    refinements[self.code](self)
   finally:rand.setstate(state)
  for j,(k,m) in enumerate(self.parts.items()):
   if len(m.counts):
    dat=m.store(self.code+'_'+str(j).zfill(2),self.origin);dat['part']=NAMES.get(k,k);dat['id']=k
    self.info['meshes'].append(dat)
  self.parts.clear()
 def __enter__(self):return self
 def __exit__(self,et,ev,tb):
  if et is None:self.end()
def export():
 m=sum([g['meshes'] for g in groups],[])
 info={'zone':ZONES,'colors':colors,'groups':groups}
 (WORK/'manifest.json').write_text(json.dumps(info,ensure_ascii=False,indent=1),'utf8')
 print('groups',len(groups),'meshes',len(m),'vertices',sum(i['verts']for i in m),'faces',sum(i['faces']for i in m),'instances',sum(len(g['items'])for g in groups),'signs',sum(len(g['labels'])for g in groups))
class Frame:
 """Horizontal local axis u runs from left to right when seen from outside.
 v is the outward-facing axis. Coordinates are measured from the facade centre."""
 def __init__(self,g,x,y,a=0,L=0):
  self.g=g;self.x=x;self.y=y;self.a=a;self.u=vec(a);self.v=perp(self.u);self.L=L
 def at(self,u=0,v=0):
  x,y=self.u;return (self.x+u*x-v*y,self.y+u*y+v*x)
 def p(self,u,v,z):return (*self.at(u,v),z)
 def off(self,u=0,v=0,theta=0,L=None):return Frame(self.g,*self.at(u,v),self.a+theta,self.L if L is None else L)
 def box(self,part,u,v,z,w,d,h,k):
  self.g[part].box(*self.at(u,v),z,w,d,h,k,self.a)
 def disc(self,part,u,v,z,r,h,k,n=16,r2=None):
  self.g[part].disc(*self.at(u,v),z,r,h,k,n,r2)
 def rod(self,part,p,q,r,k,n=8,r2=None):
  self.g[part].rod(self.p(*p),self.p(*q),r,k,n,r2)
 def poly(self,part,p,z,h,k):
  self.g[part].poly([self.at(a,b)for a,b in p],z,h,k)
 def text(self,s,u,v,z,w,h,k='red',style='kai',depth=.06):
  self.g.text(s,*self.at(u,v),z,w,h,k,self.a,style,depth)
 def footprint(self,u,v,w,d,margin=0):
  self.g.occupy(rectpts(*self.at(u,v),w,d,self.a),margin)
def edge(g,p,q):return Frame(g,*mean(p,q),faceang(p,q),dist(p,q))
def faces(g,x,y,w,d,a=0):
 fr=Frame(g,x,y,a,w)
 return {s:fr.off(u,v,t,n)for s,u,v,t,n in [('S',0,d*.5,0,w),('E',w*.5,0,-pi*.5,d),('N',0,-d*.5,pi,w),('W',-w*.5,0,pi*.5,d)]}
def courtyard(f,w,d,z,h,k):
 f.box('body',0,0,z,w,d,h,k);f.footprint(0,0,w,d);return faces(f.g,f.x,f.y,w,d,f.a)

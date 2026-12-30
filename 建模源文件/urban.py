"""External setting. The road gallery, canal, bridge and track continuations are schematic."""
import siteplan as T
from siteplan import *
from shapely.affinity import translate
def avenue(points,width):return strip(points,width,'round').intersection(BOARD)
westNorth=[(-146.354,-128.28),(-133.71,-199.08)]
westSouth=[(-201.925,182.773),(-206.987,211.123),(-213.278,252.66),(-225.064,332.676)]
def spline(ps,n=24):
 return [tuple((1-t)**3*v[0]+3*t*(1-t)**2*v[1]+3*t*t*(1-t)*v[2]+t**3*v[3]for v in zip(*ps))for t in lin(0,1,n+1)]
spur=spline([(-207.57,209.17),(-144.137,196.592),(-114.715,221.53),(-29.64,263.817)])+spline([(-29.64,263.817),(-14.36,270.71),(-9.42,275.532),(10.68,275.532)],12)[1:]
railCut=rect(-345,269.034,-190,295.827)
# Mainline and frontage road of the northern arc, shown in their westbound half.
def descent(e):return max(-4.622,min(-.158,-.158+(e+51)*.042))
def westc(s):return -146.354-.17865*(s+128.28)
def westcar(g,poly):
 road=g['车行桥与引道'];a=LineString(poly)
 for width,zbase,z,c in [(25.04,-1.12,-.304,'stonebeam'),(22.94,-.326,-.158,'darkroad'),(18.112,-.181,-.153,'tarmac')]:
  cover=avenue(poly,width).difference(WEST)
  road.surface(cover,z,c,z-zbase,'stonebeam')
 for j in [-1,1]:
  for d,w,z,c in [(9.436,.32,-.19,'kerb'),(10.567,2.096,-.231,'graypav'),(11.512,.29,-.14,'stonebeam')]:
   sh0=a.offset_curve(j*d)
   road.surface(sh0.buffer(w*.5,cap_style='flat').difference(WEST).intersection(BOARD),.015 if d<11 else .46,c,(-z+.035)if d<11 else .621)
  for r,mat in [(.146,'oldyellow'),(8.78,'oldwhite')]:
   linearP(g['mark'],a.offset_curve(j*r).intersection(BOARD),-.149,.133,.007,mat)
  for t in np.arange(4.84,a.length-2,7.16):
   l=a.offset_curve(j*4.54)
   p=l.interpolate(t);q=l.interpolate(t+3.56)
   if 193<p.y<223 or q.y>SOUTH:continue
   g['mark'].line((p.x,p.y),(q.x,q.y),-.146,.137,.006,'oldwhite')
   if (int(t*11)%4==1 and 184>p.y) or (p.y>234 and int(t)%3==1):
    x,y=walk((p.x,p.y),vec(faceang((p.x,p.y),(q.x,q.y))+pi/2),j*2.093)
    g.obj('@car',x,y,-.148,faceang((p.x,p.y),(q.x,q.y))+(pi if j<0 else 0),.992,'街道车辆')
 if poly is westSouth:
  for s in [257.6,268.117,296.86,302.45,325.146]:
   x=-213.3-(s-252.66)*.14731
   road.box(x,s,-5.79 if s<295 else -1.294,19.44,2.417,4.776 if s<295 else .356,'slate',.146)
   if s<295:road.box(x,s,-5.71,9.25,2.184,4.69,'stonebeam',.146)
  for j in [-1,1]:
   for v in np.arange(32.,a.length-2,2.86):
    p=a.offset_curve(11.58*j).interpolate(v)
    road.disc(p.x,p.y,.421,.056,.722,'alu',8)
   for z in [.61,.908,1.1]:linearP(road,a.offset_curve(11.58*j).intersection(rect(-330,214,-120,329)),z,.087,.071,'alu')

def hillside(m,ps,depth,k,t=.0):
 rings=[[(x,y,z+t)for x,y,z in ps],[(x,y,z+t+depth) for x,y,z in ps]]
 if area([p[:2]for p in ps])<0:rings=[p[::-1] for p in rings]
 m.tube(rings,k)
def streetlevel(g):
 r=g['北二环东路'];n=g['mark'];w=g['地道与挡墙'];extern=BOARD.difference(ECORE).difference(WEST)
 # lane cross sections
 for s,d,k,z in [(270,25,'tarmac',-.167),(270.148,8.373,'road',-.158),(278.643,3.08,'grass0',-.036),(294.337,.652,'kerb',.012),(281.61,.235,'kerb',-.023)]:
  xs=[westEdge(s),-160.632,-157.3,-51.,EAST]
  for (i,j) in pairs(xs,False):
   a=westEdge(s+d)if i==xs[0]else i
   zs=descent(i)+z+.158;zt=descent(j)+z+.158
   hillside(r,[(i,s,zs),(j,s,zt),(j,s+d,zt),(a,s+d,zs)],.215 if z<-.1 else .34,k,-.215 if z<-.1 else -.34)
 for x1,x2 in [(-299.986,-157.3),(-157.3,-51),(-51,EAST)]:
  for s in [270.8,277.93,282.364,294.2]:
   if s<281 and x1==-51:continue
   n.rod((x1,s,descent(x1)+.009),(x2,s,descent(x2)+.009),.057,'oldwhite',5)
 for s in [274.215,286.21,290.118]:
  for x in np.arange(-297,657,9.4):
   if s<276 and -116<x<58:continue
   n.rod((x,s,descent(x)+.008),(x+4.4,s,descent(x+4.4)+.008),.068,'oldwhite',6)
 for s in (270.19,294.793):
  for a,b in [(-297.2,-157.3),(-157.3,-51)]:
   lo=descent(a)-.46;hi=descent(b)-.46
   hillside(w,[(a,s-.196,lo),(b,s-.196,hi),(b,s+.196,hi),(a,s+.196,lo)],.52,'basalt')
   for v in [-.146,.146]:
    # solid wall between the sloping underpass road and street level
    ps=[(a,s+v,lo),(b,s+v,hi),(b,s+v,.136),(a,s+v,.136)]
    if v>0:ps.reverse()
    w.patch(ps,'schist')
   w.line((a,s),(b,s),.094,.466,.162,'stone')
   for x in np.arange(a,b-.1,3.28):w.box(x,s,.21,.124,.148,.89,'iron')
   for z in (.632,1.012):w.line((a,s),(b,s),z,.077,.071,'iron')
 # restored hard shoulders, southern service lane and school-gate plaza
 m=g['辅路与慢行系统']
 m.surface(rect(-54,269.419,EAST,278.477),-.141,'road',.36,'granite')
 m.box(304.4,268.73,-.51,716.8,2.75,.36,'road2')
 for s in [270.19,277.817]:
  n.box(304.647,s,-.133,714.4,.123,.006,'oldwhite')
 for x in np.arange(-31,657,6.5):n.box(x,274.021,-.127,3.19,.125,.009,'oldwhite')
 m.surface(BOARD.intersection(rect(-350,295,EAST,310.975)),-.213,'grass0',.365,'riverbank')
 m.surface(BOARD .intersection(rect(-350,303.356,EAST,306.483)).difference(avenue(westSouth,23.421)),-.092,'path',.23,'riverbank')
 for j in [-1,1]:
  for x in [29,199,379,554]:
   arrow(n,x,274.1+j*1.773,pi,3.217,.881,-.116)
   arrow(n,x,288.1+j*3.82,pi,4.189,1.111,-.141)
 for i in [145.42,192.546]:crosswalk(n,i,274.1,7.43,pi*.5,-.113,2.81)

def ramps(g):
 m=g['转向匝道'];n=g['mark']
 carry=LineString(spur)
 R=strip(spur,18.066,'round').intersection(BOARD).difference(ECORE).difference(rect(-240,170,-193.4,270))
 for side,s in [(-1,19.04),(1,22.56)]:
  field=strip(spur,s,'round').difference(R).difference(ECORE).difference(WEST).difference(avenue(westSouth,24.8))
  m.surface(field.intersection(rect(-224,176,7,270)),.003 if s<20 else -.033,'graypav',.193,'gutter')
 m.surface(R,-.093,'tarmac',.296,'stonebeam')
 m.surface(R.intersection(rect(-218,188,-183,228)),-.091,'darkroad')
 for i in [-1,1]:
  for a in [8.526,.146]:
   lane=carry.offset_curve(i*a)
   linearP(n,lane.intersection(rect(-192,192,-42,268)),-.085,.137,.006,'oldyellow' if a<1 else 'oldwhite')
  lane=carry.offset_curve(i*4.366)
  for x in np.arange(25,lane.length-44,8.38):
   p,q=lane.interpolate(x),lane.interpolate(x+4.3)
   n.line((p.x,p.y),(q.x,q.y),-.079,.103,.008,'oldwhite')
 for x,y,a in [(-186.931,206.211,.024),(-163.936,206.604,.031),(-102.669,227.876,.39),(-60.33,248.677,.432)]:
  if x<-181:crosswalk(n,x,y,16.43,a+pi*.5,-.075)
  else:
   for i in (-1,1):
    p=walk((x,y),vec(a+pi*.5),i*2.13)
    arrow(n,*p,a if i>0 else a+pi,4.26,1.11,-.064)
def water(g):
 w=g['pool'];m=g['沿岸石墙'];n=g['rails']
 w.surface(BOARD.intersection(rect(-355,308.63,EAST,SOUTH)),-1.058,'canal',.356,'riverbank')
 lo=westEdge(308.39)
 m.surface(rect(lo,308.351,EAST,310.164).difference(avenue(westSouth,23.421)),.048,'riverbank',1.433,'riverbank')
 m.surface(rect(lo,308.395,EAST,309.942).difference(avenue(westSouth,23.421)),.158,'stone',.141,'stone')
 banks=[(-243.32,-238.5),(-212.05,349.23),(360.91,EAST)]
 for a,b in banks:
  for z in [.197,.923,1.237]:n.line((a,308.9),(b,308.9),z,.073,.071,'greenframe')
  for x in lin(a,b,ceil((b-a)/2.49)+1):
   n.disc(x,308.9,.145,.049,1.15,'greenframe',7)
   n.disc(x,308.9,.152,.114,.153,'stonebeam',8)
 # Abstract bridge at the guesthouse footpath
 x=355.324
 for s in [267.464,299.577,313.71,326.018]:
  m.box(x,s,-1.356,3.741,1.1,7.742,'slate')
  m.box(x,s,5.938,6.216,1.794,.692,'graypav')
 m.block(x-2.953,264.63,x+2.953,329.471,6.386,7.148,'granite')
 m.box(x,297.014,7.134,5.826,64.767,.145,'bridgepath')
 for j in [-1,1]:
  a=x+2.816*j
  for ss in lin(264.67,329.39,42):n.box(a,ss,7.273,.07,.068,1.19,'greenframe')
  for z in (7.421,7.95,8.391):n.box(a,297.03,z,.091,64.774,.079,'greenframe')
 for i in (-1,1):
  f=Frame(g,x,266.819)
  for j in range(44):
   z=7.279*(44-j)/44.
   v=3.246+.316*(j+.5)
   f.box('沿岸石墙',i*v,0,z-.353,.318,3.638,.357,'steps')
   for ss in (-1,1):
    if j%4==0:f.box('rails',i*v,1.71*ss,z-.084,.069,.07,1.176,'greenframe')
  for e in (-1,1):
   for zz in (.5,1.084):
    f.rod('rails',(i*2.99,e*1.71,7.369+zz),(i*17.197,e*1.71,.109+zz),.047,'greenframe')
   f.rod('沿岸石墙',(i*2.993,e*1.47,6.904),(i*17.097,e*1.47,-.17),.216,'stonebeam')

def streetcars(g):
 r=Random(7149);count=0
 for y in [272.41,275.784,284.15,288.184,291.513]:
  for x0 in np.arange(-37.76 if y<281 else -291.475,655,17.875):
   x=x0+r.uniform(-4.6,4.6)
   if r.random()>.44 or -67<x<5 or (148<x<190) or -160<x<-49:continue
   g.obj('@car',x,y+r.uniform(-.145,.145),-.127 if y<281 else descent(x),pi+r.uniform(-.017,.017),r.uniform(.926,1.045),'北二环车辆')
   count+=1
 for i in [-1,1]:
  cur=LineString(spur).offset_curve(i*3.4)
  for t in [51,78,113,144]:
   p=cur.interpolate(t+r.uniform(-3.65,3.65));q=cur.interpolate(t+6.)
   g.obj('@car',p.x,p.y,-.082,faceang((p.x,p.y),(q.x,q.y))+(pi if i<0 else 0),r.uniform(.93,1.01),'匝道')
def lights(g,points,z=0,hi=9.41,side=pi*.5):
 m=g['lamp']
 for x,y in points:
  f=Frame(g,x,y,side)
  m.disc(x,y,z,.192,.73,'schist',9,.136)
  m.disc(x,y,z+.703,.115,hi-.75,'alu',10,.071)
  f.rod('lamp',(0,0,z+hi-.38),(.9,0,z+hi+.24),.057,'alu')
  f.rod('lamp',(.89,0,z+hi+.24),(2.147,0,z+hi+.48),.066,'alu')
  f.box('lamp',2.419,0,z+hi+.31,1.076,.374,.102,'lamp')
  f.box('lamp',2.419,0,z+hi+.401,1.076,.424,.138,'lead')
def exterior():
 global VERGES
 with G('L03','北二环东路与胜利西街',(32,244),'卫星影像、原模型西侧道路断面','街角、辅路、绿带与下穿桥为周边环境示意。','场地') as g:
  ground=BOARD.difference(ECORE).difference(WEST).intersection(rect(-334,-202,EAST,306.98)).difference(TRENCH)
  m=g['green']
  m.surface(ground,-.393,'meadow',.157,'plinthSide')
  VERGES=ground.difference(union(avenue(westSouth,25.12),avenue(westNorth,24.86),avenue(spur,24.328),rect(-325,269.71,EAST,312)))
  m.surface(VERGES,-.261,'lawn0',.16,'earth')
  westcar(g,westNorth);westcar(g,westSouth);streetlevel(g);ramps(g)
  m.surface(rect(-8.34,262.61,EAST,266.948),-.064,'path',.37,'stonebeam')
  m.surface(rect(149.5,262.32,187.517,270.1),-.014,'pav',.173,'granite')
  m.surface(Polygon([(164.81,246.07),(173.19,246.07),(173.19,264.08),(174.67,266.027),(177.118,269.71),(160.84,269.71),(164.81,264.08)]),.024,'road2',.194,'granite')
  hillside(m,[(160.84,269.71,.025),(177.118,269.71,.025),(177.722,271.32,-.138),(160.236,271.32,-.138)],.197,'road2',-.197)
  lights(g,[(x,295.53)for x in np.arange(-150,657,36.927) if abs(x-355)>8],-.161,9.77,-pi*.5)
  lights(g,[(x,269.089)for x in np.arange(-125,655,36.927)if abs(x-169)>21 and abs(x-355)>9],-.161,8.673,pi*.5)
  streetcars(g)
 with G('L04','石津干渠与跨河天桥',(357,316),'校外配景｜卫星图','水线、护栏及步行天桥为截断模型，南侧对岸未表现。','场地')as g:water(g)

LINKS=[
 ((-185.1402,-135.2329),(-240.7138,175.842)),((-180.2181,-134.3535),(-235.7917,176.7213)),
 ((-239.3516,-144.9177),(-285.2858,167.8792)),((-234.2695,-144.0098),(-280.2038,168.7871)),((-229.6406,-143.1829),(-275.5748,169.6141))]
def corridor(g,hst):
 links=LINKS[:2]if hst else LINKS[2:]
 rot=faceang(*links[0]);u=vec(rot);v=perp(u);r=g['轨道接长'];b=g['桥面与支承'];j=g['围护与隔音板'];top=1.990 if hst else 1.747
 for end in [0,1]:
  target=SOUTH if end else NORTH
  for t,pair in enumerate(links):
   o=pair[end];f=Frame(g,*o,rot);length=(target-o[1])/u[1]
   for d in [-.752,.752]:
    for w,z0,z1,k in [(.124,-.176,-.15,'lead'),(.036,-.157,-.032,'rail'),(.069,-.045,0,'inox')]:
     f.box('轨道接长',length/2,d,top+z0,abs(length),w,z1-z0,k)
   f.box('轨道接长',length/2,0,top-.517,abs(length),3.01 if hst else 3.764,.222 if hst else .116,'cool' if hst else 'gravel')
   for x in centers(0,length,round(abs(length)/.648)):
    if hst:
     for off in [-.752,.752]:f.box('轨道接长',x,off,top-.307,.361,.747,.127,'schist')
    else:f.box('轨道接长',x,0,top-.413,.291,2.504,.23,'steps')
    for sign in [-1,1]:
     f.box('轨道接长',x,.752*sign,top-.211,.202,.342,.036,'iron')
     for c in [-.136,.136]:
      f.box('轨道接长',x,.752*sign+c,top-.185,.087,.061,.058,'rust')
  pt=mean(links[0][end],links[-1][end]);f=Frame(g,*pt,rot);length=(target-pt[1])/u[1]
  w=14.822 if hst else 23.94
  for q in [-1,1]:
   off=q*(w*.5-.63)
   d=(target-pt[1]-v[1]*off)/u[1]
   f.box('围护与隔音板',d/2,off,top-.894,abs(d),.498,.974 if hst else .591,'stonebeam')
   for z in [.14,.67]:
    f.box('围护与隔音板',d/2,off,top+z-(0 if hst else .346),abs(d),.105,.083,'lead')
   for x in centers(0,d,ceil(abs(d)/2.854)):
    f.box('围护与隔音板',x,off,top-(.064 if hst else .42),.098,.122,2.895 if hst and q<0 else .796,'alu')
   if hst and q<0:
    f.box('围护与隔音板',d/2,off,top-.06,abs(d),.068,1.27,'slate')
    f.box('围护与隔音板',d/2,off,top+1.17,abs(d),.064,1.16,'glassC')
    for z in [0.087,.295,.5,.712,.917,1.132,2.386,2.589,2.789]:
     f.box('围护与隔音板',d/2,off,top+z,abs(d),.139,.104,'alu')
  ps=[f.at(0,-w*.5),f.at((target-pt[1]+v[1]*w*.5)/u[1],-w*.5),f.at((target-pt[1]-v[1]*w*.5)/u[1],w*.5),f.at(0,w*.5)]
  body=Polygon(ps).intersection(BOARD)
  b.surface(body,top-.485,'graypav' if hst else 'gravel',1.258,'stonebeam')
  for z0 in ([182,204,227,249,264,300,312,327] if end else [-190,-168,-150]):
   a=(z0-pt[1])/u[1]
   for d in [-w*.26,w*.26]:
    f.box('桥面与支承',a,d,-1.346,2.22,w*.298,top-.361,'slate')
  infill=body.difference(union(TRENCH,rect(-350,306,-200,SOUTH+.01)))
  b.surface(infill,.129,'earth',.659,'riverbank')
def catenary(g,hst):
 """The inherited 316-metre central section has original wires and posts at both ends.
 End chains meet its real railhead heights and terminate slightly staggered."""
 paths=LINKS[:2] if hst else LINKS[2:]
 u=unit(sub(paths[0][1],paths[0][0]));a=atan2(u[1],u[0]);v=perp(u)
 top=1.99 if hst else 1.747;half=5.6 if hst else 8.64
 wire=7.42 if hst else 7.357
 m=g['接触网和门架']
 for j,end in enumerate((NORTH,SOUTH)):
  p0=mean(paths[0][j],paths[-1][j])
  f=Frame(g,*p0,a)
  sp=(end-p0[1])/u[1];gap=3 if j else 1
  posts=lin(sp/(gap+.254)*.93,sp/(gap+.254)*(gap-.07),gap)
  for q in posts:
   for k in [-1,1]:
    f.box('接触网和门架',q,k*half,top-.632,.281,.297,8.463,'slate')
    f.box('接触网和门架',q,k*half,top-.49,.543,.641,.73,'schist')
    f.rod('接触网和门架',(q,k*half,top+6.1),(q,k*(half-1.56),top+7.643),.079,'slate')
   f.box('接触网和门架',q,0,top+7.481,.247,2*half+.601,.321,'lead')
   for line in paths:
    dv=dot(sub(line[j],p0),v)+.12
    f.rod('接触网和门架',(q,dv,wire),(q,dv,top+7.571),.028,'gun')
    for z in lin(6.81,7.33,5):f.disc('接触网和门架',q,dv,top+z,.121,.064,'iron',8)
  for line in paths:
   dv=dot(sub(line[j],p0),v)+.12
   offset=dot(sub(line[j],p0),u)
   length=(end-p0[1]-v[1]*dv)/u[1]
   f.box('接触网和门架',(length+offset)/2,dv,wire-.013,abs(length-offset),.031,.026,'iron')
   for x0,x1 in pairs([offset]+posts+[length],False):
    for t in range(8):
     n=(x1-x0)/8;s=x0+n*t
     h=lambda x:wire+1.046-.124*(1-cos(x*pi*.25))
     f.rod('接触网和门架',(s,dv,h(t)),(s+n,dv,h(t+1)),.016,'lead')
     if t%2==0:f.rod('接触网和门架',(s,dv,h(t)),(s,dv,wire),.01,'lead',5)
def tracks():
 with G('L05','西侧铁路 · 接长与接触网',(-224.58,75.767),'原作两条无砟轨道与三条普速轨道端部','续接原工程轨头标高和走向，跨越外环与水道。','场地') as g:
  for typ in [True,False]:
   corridor(g,typ);catenary(g,typ)

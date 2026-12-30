from gardenkit import *
import siteplan as T
def clock(g,x,y):
 from poolclock import clock as make_clock
 make_clock(g,x,y)
def basin(g,shape):
 # raise the lining so the display-model base never pokes through the shallow water
 m=g['池岸与陶砖'];n=g['pool']
 m.surface(shape.buffer(.263,join_style='mitre'),.304,'skyborder',.287,'skyborder')
 m.surface(shape.buffer(.064,join_style='mitre'),.313,'tealpaint')
 curb=shape.buffer(.275,join_style='mitre').difference(shape)
 m.surface(curb,.419,'granite',.121,'skyborder')
 n.surface(shape,.332,'goldpool')
 ctr=shape.centroid;x,y=ctr.x,ctr.y
 # Stone coping with real joints and narrow ceramic poolside facing.
 for a,b in pairs(list(shape.exterior.coords),False):
  L=dist(a,b)
  if L<.001:continue
  f=edge(g,a,b)
  sign=-1 if shape.exterior.is_ccw else 1
  face=f.off(0,0,pi if sign<0 else 0)
  face.box('池岸与陶砖',0,.135,.308,L-.002,.279,.199,'skyTile')
  count=max(1,round(L/.964))
  for x in centers(-L/2,L/2,count):
   face.box('花岗石池岸',x,.131,.494,L/count-.008,.304,.075,'inkPearl')
   face.box('花岗石池岸',x,.278,.445,L/count-.005,.027,.051,'stoneEdge')
 for i in range(15):
  x,y=walk((ctr.x,ctr.y),vec(sr.uniform(0,TAU)),sr.uniform(.82,5.53))
  if not sh.contains_xy(shape,x,y):continue
  a=sr.uniform(0,TAU)
  m.rod((*walk((x,y),vec(a),-.11),.332),(*walk((x,y),vec(a),.104),.334),.026,sr.choice(['oldbrick','copper','bronze']),6,.005)
 g.occupy(shape)
def qinyuan():
 with G('H01','沁园 · 钟塔与双池',(155,112),'官网沁园秋景｜全景 13、16、17','池间小径、校钟、弧形小广场和林下花池。','园林')as g:
  Y=111.856
  site=rect(117.05,88.02,211.82,148.908)
  main=union(rect(116,108.529,183.756,115.167),rect(145.49,96.54,174.698,129.551),strip([(144.877,88.02),(144.877,148.908)],4.193),strip([(173.526,87.8),(173.526,148.9)],3.96),circle(127.18,Y,9.516),rect(160.93,104.49,193,120.671))
  plaza=circle(196.439,Y,10.844,64)
  for r in [14.865,20.184]:
   main=union(main,strip(arc(196.439,Y,r,37,.22,2.277,False),2.113),strip(arc(196.439,Y,r,32,-2.337,-.22,False),2.006))
  main=union(main,plaza.buffer(2.7),strip([(178.17,90.68),(187.682,102.162),(200.286,121.426),(211.61,134.84)],2.13),rect(192.881,88.092,201.143,104),rect(195.06,119.323,202.483,148.91),rect(202.335,Y-1.73,212.22,Y+1.73))
  main=main.intersection(site.buffer(.296))
  greens=roundoff(site.difference(main),.331)
  paved(g,site.difference(greens),1.087,.018,'gtile','linep')
  turf(g,greens,.118,'lawn')
  clock(g,127.62,Y)
  basin(g,Polygon([(150.125,99.071),(165.107,99.071),(169.35,109.826),(169.35,111.069),(150.125,111.069)]))
  basin(g,rect(150.125,112.643,169.35,125.48))
  for i in range(15):
   e=150.207+i*1.27
   g['池间小径'].box(e+.562,Y,.016,1.261,1.175,.351,'walkBlock' if i%3==0 else 'pebble')
  m=g['花池沿']
  for e in (149.55,169.78):
   for j in range(4):m.box(e+.132*(j-1.5)*(1 if e<160 else -1),Y,.018,.169,1.178,.087*(j+1),'graystep')
  for e in [147.23,172.51]:
   for a in [-1,1]:
    y=Y+a*6.427;lamp(g,e,y,.021,3,.95)
  for side in [-1,1]:
   a=Y+side*4.373
   sq=roundoff(rectc(177.79,a,6.413,6.484),.401)
   turf(g,sq,.136,'glade')
   hedgepath(g,list(rectpts(177.79,a,5.876,5.978)),.518,.764,.136,'hedge2',True)
   coppice(g,177.91,a,.14,1.875)
   hedge(g,(117.54,Y+side*4.113),(125.644,Y+side*4.113),.642,.829)
   hedge(g,(131.39,Y+side*4.084),(142.336,Y+side*4.084),.744,.924)
   for x in [135.634,141.13]:tree(g,x,Y+side*6.172,.105,sr.uniform(.857,1.017),'X02')
   for v in [.76,1.12,1.56]:
    r=11.27+v
    g['弧形坐阶'].rim(196.439,Y,.016+v*.002,r,.496,.095+v*.242,'steps',36,.221*side,2.327*side)
   hedgepath(g,arc(196.439,Y,13.736,27,.254*side,2.262*side,False),.766,.936,.104,'auburn' if side==1 else 'hedge',style=2 if side==1 else 0)
   hedgepath(g,arc(196.439,Y,16.543,25,.197*side,1.402*side,False),.616,.814,.16,'hedge')
   for x in [198.57,188.88,205.719]:
    y=Y+side*(18.1 if x<201 else 14.442)
    tree(g,x,y,.088,sr.uniform(.896,1.16),'X11')
   for k,y in enumerate([121.425,131.711]if side>0 else[102.285,94.022]):tree(g,122.375+4.045*k,y,.112,.962,'X08')
   tree(g,182.222,Y+side*6.421,.066,.531,'X09')
  row(g,(132.66,93.087),(170.629,92.347),6,.119,(.895,1.176),('X06','X07','X02'))
  row(g,(120.49,143.6),(170.625,143.629),8,.119,(.849,1.253),('X08','X02','X04','X09'))
  row(g,(131.836,129.656),(164.827,130.522),5,.119,(.89,1.071),('X01','X02','X13'))
  for x,y,a in [(149.32,129.293,pi),(157.122,96.391,0),(118.32,119.631,-pi/2),(134.55,108.563,0),(203.44,132.19,pi*.761)]:bench(g,x,y,a,.08,True)
  m=g['广场与弧形铺装']
  m.surface(plaza,.072,'granitepath',.049,'steps')
  for i in range(3):m.rim(196.439,Y,.021,10.933+i*.402,.379,.063+i*.107,'limestone',72,-2.684,2.751)
  for i in range(5):m.rim(196.439,Y,.073,2.19*(i+1),.041,.004,'linep',72)
  for i in range(20):
   t=TAU*i/20;m.line(walk((196.439,Y),vec(t),1.82),walk((196.439,Y),vec(t),10.74),.074,.025,.003,'linep')
  m.disc(196.439,Y,.073,1.84,.009,'warmstone',36)
  m.rim(196.439,Y,.083,1.69,.047,.007,'granite',36)
  for t in [0,pi*.5,pi,pi*1.5]:
   m.poly([walk((196.439,Y),vec(t+a),r)for a,r in [(0,1.58),(-.866,.48),(0,.112),(.866,.48)]],.085,.011,'creamline')
  from monuments import engineer
  engineer(g,184.466,Y)

def northcourt():
 with G('H02','詹天佑像 · 第九实验楼前庭',(143.72,-89.177),'校方全景 23、25｜骑行 02′48″','铜像、花带、石桩和院落，另有东北方向的银色飘带雕塑。','园林')as g:
  x,y=143.72,-89.177
  area=rect(130.011,-109.667,179.11,-68.6).difference(T.BUILD)
  paved(g,area,1.54,.019,'finepav')
  for sign in [-1,1]:
   g['板缝'].box(150.26,y+5.51*sign,.022,40.38,.441,.007,'warmrose')
   g['板缝'].box(150.26,y+11.51*sign,.022,40.38,.441,.007,'warmrose')
  ring=roundoff(rectc(x,y,12.11,8.63),.695)
  bed(g,ring.difference(ring.buffer(-.871)),.161,'plum',.461)
  bed(g,ring.buffer(-.867).difference(ring.buffer(-1.54)),.187,'gold',.517)
  bed(g,ring.buffer(-1.53),.198,'red',.416)
  g.occupy(ring)
  from monuments import zhan
  zhan(g,x,y)
  for a in lin(-4.172,4.172,7):
   if abs(a)<.1:continue
   boll(g,130.373,y+a,.021,.363)
  # The small intertwined metal sculpture at the entrance to the north court.
  b=g['交织曲带'];x=125.43;y=-119.376
  g.occupy(circle(x,y,2.069))
  b.box(x,y,.0,2.714,2.793,.521,'redgranite')
  for d in range(2):
   rings=[]
   for t in lin(0,1,43):
    a=(1.87*t+d)*pi
    r=.49*sin(pi*t)+.264*(1-t)+.094
    rings.append([(*xy,.498+4.021*t)for xy in rectpts(x+r*cos(a),y+r*sin(a),.127,.54*sin(pi*t)+.081,a)])
   b.tube(rings,'inox')
  b.ball(x,y,1.96,.167,.167,.167,'brass',15,8)
  for i in [-1,1]:
   for t in lin(-.616,.743,6):b.rod((x,y+i*.106,1.96),(x,y+i*1.566,1.96+t),.012,'inox',6)
  g.text('祝福母校  回报社会',x-1.378,y,.297,1.986,.173,'bloom',pi/2,'kai',.012)

def westwood():
 with G('H03','精心育人 · 青藏道西侧林地',(90.865,111.856),'校方全景 13、16｜骑行','带拱洞的石座朝向沁园，沿街有树列与绿篱。','园林')as g:
  x=90.865;y=111.856
  f=Frame(g,x,y,-pi/2)
  path=union(rect(51,110.515,103.425,113.197),rect(70.923,87.95,73.46,149.938),rect(85.1,88.23,87.111,142.44),rect(55.68,132.69,102.92,135.38),strip([(60.15,88.557),(76.52,113.44),(85.48,134.83),(99.109,148.034)],1.61),rectc(x,y,6.412,12.68))
  green=rect(54.24,88.34,102.861,148.972)
  lawn=roundoff(green.difference(path),.428)
  paved(g,green.difference(lawn),1.134,.02,'warmstone','graystep')
  turf(g,lawn,.092,'lawn')
  a=g['石刻'];f.footprint(0,0,8.288,3.246)
  f.box('石刻',0,0,.023,8.936,3.174,.182,'redgranite')
  f.box('石刻',0,0,.205,8.043,2.731,.105,'pinkstone')
  for i in [-1,1]:
   f.box('石刻',3.141*i,0,.296,.431,1.233,1.415,'roughrock2')
   f.box('石刻',1.136*i,0,.296,.978,1.222,1.393,'roughrock')
   f.box('石刻',3.24*i,0,1.881,.415,1.357,2.609,'roughrock2')
  for j in range(18):
   a0=pi*j/18;b0=pi*(j+1)/18
   body=[]
   for w in [-.573,.573]:
    body.append([f.p(.697*cos(a0),w,.817+.731*sin(a0)),f.p(.697*cos(b0),w,.817+.731*sin(b0)),f.p(.697*cos(b0),w,1.687),f.p(.697*cos(a0),w,1.687)])
   a.tube(body,'roughrock2')
  f.box('石刻',0,0,1.69,6.875,1.41,.498,'roughrock2')
  f.box('石刻',0,0,4.319,6.976,1.494,.456,'roughrock')
  for j in [1.741,4.543]:
   for t in lin(-3.299,3.295,16):
    a.ball(*f.p(t,0,j+.041),.819,.26,.234,'roughrock',7,3,.173)
  for i in range(3):f.box('石刻',(i-1)*2.061,0,2.175,2.054,1.293,2.153,'roughrock3' if i==1 else 'roughrock')
  f.text('精心育人',0,.682,3.194,5.216,1.436,'wine','script',.049)
  f.box('石刻',0,.834,1.777,2.93,.124,.339,'goldenrock')
  f.text('中国铁道建筑总公司',0,.914,1.936,2.609,.204,'wine','kai',.018)
  for a,b in [(89.36,109.89),(114.069,131.688),(136.34,148.602)]:
   hedge(g,(102.383,a),(102.383,b),.591,.886)
  hedge(g,(75,148.552),(102.653,148.552),.71)
  for i in range(6):
   for j in range(8):
    e=58.81+i*7.839+sr.uniform(-.537,.661);v=91.573+j*7.633+sr.uniform(-.781,.891)
    if lawn.buffer(-.74).contains(Point(e,v)) and not (abs(e-x)<4 and abs(v-y)<6):tree(g,e,v,.085,sr.uniform(.974,1.332),sr.choice(['X13','X13','X02','X01','X06']))
  for i in [-1,1]:tree(g,97.477,y+3.429*i,.087,1.112,'X13')
  for a,b in [(67.01,131.68),(66.116,109.296),(83.911,136.84)]:bench(g,a,b,0,.122)

def cuiyuan():
 with G('H04','翠园 · 叠石水池',(271.35,116.557),'校方全景 30、33及官网航拍','菱纹池壁、假山及环形通路。','园林')as g:
  x,y=271.35,116.557
  m=g['镶饰石池']
  site=rect(224.52,88.019,294.826,148.964)
  circle0=circle(x,y,9.381,68)
  paths=union(circle0,strip([(223.41,y),(295.044,y)],3.348),strip([(x,88.01),(x,148.97)],2.758),strip([(242.64,87.541),(242.64,148.987)],1.822),strip([(224.88,104.07),(242.22,104.07),(272.116,94.021),(295.11,94.021)],1.521),strip([(224.663,114.591),(240.367,104.08),(249.77,87.491)],1.644),strip([(227.52,148.99),(247.69,117.898),(264.88,109.97),(284.89,88.647)],1.62),strip([(267.29,120.703),(246.051,139.121),(224.183,139.121)],1.419))
  lawn=roundoff(site.difference(paths),.37)
  paved(g,site.difference(lawn),.612,.021,'gtile','linep')
  turf(g,lawn,.105,'lawn0')
  g.occupy(circle(x,y,6.334))
  m.disc(x,y,.014,6.31,.354,'pinkstone',72)
  m.disc(x,y,.364,6.07,.038,'granite',72)
  m.rim(x,y,.332,6.057,.218,.801,'roughrock',72)
  m.rim(x,y,1.103,6.039,.473,.093,'pinkstone',72)
  m.rim(x,y,.071,6.149,.327,.147,'bronzeStone',72)
  g['pool'].disc(x,y,.397,5.983,.041,'fountain',64)
  for th in np.arange(0,TAU-.01,pi/8):
   f=Frame(g,*walk((x,y),vec(th),6.161),th-pi/2)
   f.box('镶饰石池',-1.17,-.067,.171,.147,.277,1.008,'pinkstone')
   for u in [-.423,0,.423]:
    for a,b in pairs([(u-.452,.664),(u,.938),(u+.452,.664),(u,.396)]):f.rod('镶饰石池',(a[0],.052,a[1]),(b[0],.052,b[1]),.033,'stone',5)
  r=Random(1993);m=g['假山']
  for j,(u,v,h,ra) in enumerate([(-.639,.744,5.619,1.863),(-1.358,-.462,3.357,1.677),(.696,-1.99,3.122,1.292),(1.119,2.867,3.511,1.224),(-2.41,-2.645,1.531,1.255),(-2.71,1.358,2.391,1.426),(1.747,.425,2.548,1.346),(2.863,-.68,1.527,1.229)]):
   n=ceil(h/.331)
   for t in lin(0,1,n):
    e=x+u+.374*sin(t*4.67+j);s=y+v+.357*sin(t*3.711*j)
    rr=ra*(1.0-.769*t)
    for l in range(4):
     a=r.uniform(0,TAU)
     c=r.choice(['roughrock','roughrock2','roughrock4','roughrock3','jamb'])
     m.ball(e+cos(a)*rr*.488,s+sin(a)*rr*.488,.433+t*h,rr*r.uniform(.48,.851),rr*r.uniform(.428,.76),r.uniform(.195,.589),c,7,4,.339)
  f=Frame(g,x-2.126,y-1.844,pi/2)
  f.box('假山',0,0,2.125,1.136,.281,.736,'goldenrock')
  f.text('翠 园',0,.16,2.493,.74,.373,'darkred','kai',.021)
  for a in range(6):
   t=(a+.5)*pi/3;u,v=walk((x,y),vec(t),9.541)
   if sh.contains_xy(lawn,u,v):bench(g,u,v,t+pi/2,.107,True,2.16)
  for e in np.arange(229.4,295,7.673):
   for v in np.arange(92.435,148,7.78):
    q=e+sr.uniform(-1.052,1.05),v+sr.uniform(-1.073,1.081)
    if not lawn.buffer(-.657).contains(Point(q)):continue
    if abs(q[1]-y)<5.89 and q[0]<x+6:continue
    tree(g,*q,.105,sr.uniform(.834,1.241),sr.choice(['X08','X08','X09','X01','X02','X14','X03','X10']))
  for j in [-1,1]:
   hedge(g,(224.896,y+3.576*j),(224.896,y+26.055*j),.531)
   hedge(g,(246.96,y+j*2.014),(258.114,y+j*2.014),.598)
   hedgepath(g,arc(x,y,9.802,11,.283*j,1.375*j,False),.61,.778,.094)
   hedgepath(g,arc(x,y,9.802,11,1.797*j,2.806*j,False),.61,.778,.094)
   lamp(g,x-11.877,y+3.314*j,.115,3,.779)
   lamp(g,232.557,y+2.791*j,.103,3,.874)
   bushes(g,(285.368,y+6.311*j),11,2.5,.108,.917)

def pergola(g,x,y):
 w=6.124;L=19.899;a=g['拱廊'];m=g['紫藤']
 rr=Random(84);g.occupy(rectc(x,y,L,w))
 def arcpoint(t):return (3.044*cos(t),1.858+2.241*sin(t))
 for e in lin(x-L*.5,x+L*.5,10):
  for i in [-1,1]:
   a.box(e,y+i*3.044,.021,.286,.283,1.878,'warm')
   if abs(e-x)>.86 and rr.random()<.846:
    ps=[]
    for u in lin(0,1,11):
     pt=(e+.211*cos(9.2*u),y+i*(3.044+.217*sin(u*9.2)-1.264*u**2.7),.123+3.651*u)
     if ps:m.rod(ps[-1],pt,.094*(1.05-u*.632),'bark2',7)
     ps.append(pt)
  for p,q in pairs(lin(0,pi,20),False):
   u,z=arcpoint(p);v,t=arcpoint(q)
   a.rod((e,y+u,z),(e,y+v,t),.147,'stone',8)
 for t in lin(.174,pi-.174,15):
  v,z=arcpoint(t)
  a.box(x,y+v,z,L+1.185,.116,.148,'beigeclock')
 for i in [-1,1]:
  for j in [-1,1]:
   a.box(x+j*5.544,y+i*2.878,.356,8.772,.43,.121,'stone')
   for e in [-1,1]:a.box(x+j*5.544+e*3.59,y+i*2.878,.034,.19,.317,.345,'schist')
 a.box(x,y,.03,5.671,1.131,.287,'graystep')
 a.box(x,y,.308,5.729,1.172,.094,'limestone');a.box(x,y,.404,5.41,.973,.016,'earth')
 for i in range(63):
  a0=rr.uniform(-1,1)
  v0=rr.uniform(.301,pi-.301);j=rr.choice([-1,1]);e=x+rr.uniform(-10,10)
  prev=None
  for t in lin(0,1,10):
   v,z=arcpoint(v0+sin(t*3.137+a0)*.396)
   p=(e+j*t*2.171,y+v,z+.141+t*.134)
   if prev:m.rod(prev,p,.028,'timber',5,.013)
   prev=p
   if rr.random()<.544:m.ball(p[0],p[1],p[2],rr.uniform(.335,.922),rr.uniform(.317,.655),rr.uniform(.139,.448),rr.choice(['privet','myrtle','hedge','hedgelight','spring','sagegreen']),6,3,.361)
 for i in range(426):
  v,z=arcpoint(rr.uniform(.524,pi-.524));e=x+rr.uniform(-10.49,10.49)
  h=rr.uniform(.124,.781)
  m.rod((e,y+v,z+.134),(e+.08,y+v+.134,z-h),.012,'trunk',5,.006)
  for j in range(6):
   t=TAU*j/6;pt=(e+.071,y+v+.1,z-h*j*.15)
   m.patch([pt,(pt[0]+.116*cos(t),pt[1]+.142*sin(t),pt[2]-.19),(pt[0]+.124*cos(t+1.121),pt[1]+.11*sin(t+1.121),pt[2]-.082)],rr.choice(['spring','hedge','privet','bay','hedgelight']))

def zeyuan():
 with G('H05','泽园 · 纪念台与藤廊',(495.975,109.774),'全景 07、50、51、52 ｜ 骑行 06′54″','按春晖楼架空通道对齐，复原园中高台、石栏、花池与架藤步道。','园林')as g:
  x=495.7;y=101.78
  site=rect(429.95,88.54,529.797,148.766)
  platform=rect(x-8.919,92.91,x+8.919,112.75)
  plaza=rect(x-13.184,88.095,x+13.184,144.39)
  cross=union(rectc(478.558,121.078,102.438,6.784),rect(469.778,88.37,472.726,148.99),rect(451.91,88.37,455.26,148.99),rect(517.148,88.11,519.862,149.031),rect(490.441,130.657,500.79,149),rect(429.68,95.99,480.11,98.796),rect(429.64,140.37,530.41,142.76))
  lawns=roundoff(site.difference(union(cross,plaza)),.661)
  paved(g,site.difference(lawns),1.027,.018,'gtile','graystep')
  turf(g,lawns,.126,'lawn0')
  m=g['石栏与台阶']
  m.surface(platform,1.003,'graystep',1.,'stonebeam')
  m.surface(platform.buffer(.097,join_style='mitre'),1.061,'granitepath',.069,'steps')
  paving_grid(g['板缝'],platform,1.064,1.099,'graystep',.019)
  g.occupy(platform)
  for yy,a in [(112.77,0),(92.89,pi)]:
   f=Frame(g,x,yy,a)
   for i in range(6):
    f.box('石栏与台阶',0,.181+.369*i,.018,10.242,.375,1.039-i*.173,'steps')
    f.box('石栏与台阶',0,.361+.369*i,1.024-i*.173,10.324,.061,.042,'stone')
   for k in [-1,1]:
    for i in range(3):f.box('石栏与台阶',k*(5.317+i*1.608),.065,1.053,.277,.29,.864,'limestone')
    for z in (1.24,1.618):f.box('石栏与台阶',k*7.111,.065,z,3.674,.194,.146,'stone')
  for j in [-1,1]:
   for v in lin(92.975,112.75,12):
    m.box(x+8.775*j,v,1.054,.322,.309,.877,'limestone')
    m.box(x+8.775*j,v,1.917,.356,.33,.091,'cap')
   for z in [1.219,1.608]:m.box(x+8.775*j,102.83,z,.19,19.834,.148,'stone')
   for v in (93.589,112.144):
    lamp(g,x+7.763*j,v,1.051,4,1.095,'champagne','schist')
   for v in (107.802,137.646):bench(g,x+12.308*j,v,pi/2*j,.021,True,3.182)
  from monuments import zeyuan_bronze
  zeyuan_bronze(g,x,y)
  for p,q in pairs(rectpts(x,y,5.233,5.441)):
   m.line(p,q,1.36,.033,.031,'brass')
   for t in lin(0,1,5):m.disc(*seg(p,q,t),1.054,.043,.369,'brass',7)
  bed0=rectc(x,124.111,14.115,9.527)
  frame=union(rectc(x,124.111,15.213,9.527),rectc(x,124.111,14.115,10.561))
  g['花池沿'].surface(frame,.578,'graystep',.577,'limestone')
  g['花池沿'].surface(frame.buffer(-.29),.597,'earth',.09,'graystep')
  g.occupy(frame)
  for j in [-1,1]:
   for i in [-1,1]:coppice(g,x+j*4.258,124.111+i*1.624,.599,2.017,'sagegreen')
   for t in lin(-5.947,5.86,11):bushes(g,(x+t,124.11+j*3.879),4,.52,.575,.792,True)
  for t in lin(-2.697,2.697,6):bushes(g,(x+t*.3,124.114+t),6,1.391,.63,1.046)
  stones(g,x,124.11,2.162,27)
  pergola(g,518.634,121.061)
  for side in [-1,1]:
   a=x+12.647*side
   row(g,(a+2.194*side,91.324),(a+2.194*side,113.354),5,.115,(.897,1.189),('X08','X09','X10'))
   row(g,(a+1.84*side,128.316),(a+1.84*side,144.422),3,.117,(.96,1.179),('X08','X09','X02'))
   hedge(g,(a+1.19*side,91.521),(a+1.19*side,115.63),.813,.962)
   hedge(g,(a+1.19*side,126.445),(a+1.19*side,144.819),.908,1.093)
   hedge(g,(a+1.773*side,145.252),(x+5.785*side,145.252),.64,.75)
  for e in np.arange(435.219,530,6.613):
   for v in np.arange(92.367,148,7.384):
    q=(e+sr.uniform(-1.254,1.043),v+sr.uniform(-.849,1.501))
    if 477.1<e<513.732 or not lawnclear(lawns,q):continue
    tree(g,*q,.118,sr.uniform(.79,1.278),sr.choice(['X02','X03','X10','X08','X07','X13','X09','X05']))
  for j in range(7):
   a,b=433+7.049*j,447+7.049*j
   bench(g,a,118.266,0,.025)
   lamp(g,a-1.876,117.538,.115,3,.821)
  for i in range(4):
   for j in [-1,1]:
    u=x+j*(4.271+i*.962)
    boll(g,u,146.428,.026,.323)
def lawnclear(shape,pt,d=.529):return shape.contains(Point(pt).buffer(d,quad_segs=3))

def plaza80():
 with G('H06','八零广场 · 铁道兵纪念石',(455.68,-15.821),'校方全景 37｜骑行 06′06″','金色题字与斜置方石。徽章为简化几何浮雕，两侧小字以行纹示意。','园林')as g:
  x=455.68;y=-15.821
  site=rect(415.521,-30.517,490.88,-2.467)
  sq=union(rect(415.812,y-5.965,459.127,y+5.965),circle(x,y,11.33),strip([(466.427,-28.6),(450.146,-22.149),(447.41,-9.438),(438.11,-2.444)],2.977))
  lawns=roundoff(site.difference(sq),.961)
  paved(g,site.difference(lawns),1.053,.026,'gtile','graystep')
  turf(g,lawns,.136,'turf0')
  monument80(Frame(g,x,y,pi/2))
  path=arc(x+.066,y,10.143,23,pi-.965,pi+.965,False)
  g['地灯'].path(path,.028,.102,.026,'brass')
  for p in arc(x+.066,y,11.457,12,pi-.915,pi+.915,False):
   g['地灯'].disc(*p,.026,.162,.016,'iron',10);g['地灯'].disc(*p,.044,.093,.008,'lamp',10)
  bed(g,strip([(x-1.846,y-7.114),(x-3.073,y-3.417),(x-3.073,y+3.417),(x-1.846,y+7.114)],1.18,'round'),.149,'red',.43)
  for i in [-1,1]:
   hedge(g,(418.866,y+i*7.038),(440.832,y+i*7.038),.613,.7)
   for e in lin(421.472,441.532,4):bench(g,e,y+i*5.64,-pi if i>0 else 0,.034,True,1.953)
   for e in [417.404,435.428,445.562]:lamp(g,e,y+i*5.508,.027,3,.71)
   row(g,(419.775,y+i*10.2),(445.976,y+i*10.2),5,.135,(.743,1.147),('X02','X03','X05','X13'))
   hedge(g,(458.624,y+i*9.07),(474.421,y+i*9.07),.828,1.019)
   for j in [465.92,472.282,479.328,486.431]:
    tree(g,j,y+i*sr.uniform(4.35,9.77),.127,sr.uniform(.771,1.091),sr.choice(['X03','X01','X04']))
  for v in lin(y-4.189,y+4.189,7):boll(g,417.026,v,.029,.319)
  tree(g,462.526,y,.133,1.128,'X01')

def sportwalk():
 with G('H07','运动雕塑与林下小径',(516.56,-15.342),'全景 47、48','羽毛球场西的双人跑步造型，按全景方位约置。','园林')as g:
  from monuments import runners
  runners(g,516.56,-15.342)
  site=rect(499.533,-26.832,532.197,-3.927)
  path=union(rect(498.225,-18.797,522.11,-12.267),rect(517.88,-24.891,520.18,-3.79),rect(520.054,-16.7,533.07,-13.731))
  paved(g,path,.694,.033,'rosegray')
  turf(g,roundoff(site.difference(path),.48),.147,'grass0')
  for s in [-1,1]:
   y=-15.548+3.312*s
   for x,w in [(507.11,14.36),(516.111,2.205)]:
    g['彩石矮墙'].box(x,y,.03,w,.391,.443,'schist')
    for i,u in enumerate(centers(x-w*.497,x+w*.497,round(w*2.668))):g['彩石矮墙'].box(u,y,.061,.347,.404,.377,sr.choice(['tan','cocoa','redgranite','limestone']))
    g['彩石矮墙'].box(x,y,.442,w+.085,.47,.085,'warm')
   row(g,(501.414,y+4.118*s),(530.671,y+3.732*s),5,.124,(.75,1.063),('X02','X10','X05','X03'))
   for e in (503.845,511.76,518.995):bushes(g,(e,y+2.151*s),5,.97,.141,.818,True)
  tree(g,526.492,-17.179,.147,.736,'X09')
def teachinggarden():
 with G('H08','第五教学楼 · 北院花园',(271,27.3),'学校官网春景横图｜卫星图','中央景石、花境与弧形铺装，侧道连至两翼门厅。','园林')as g:
  x=271;y=26.32;site=rect(230.29,6.445,309.846,49.55).difference(T.BUILD.buffer(.141))
  mid=circle(x,y,8.071,64)
  path=union(mid,rect(268.901,6.091,273.099,50.151),rect(230.47,24.388,311.386,28.375))
  red=[]
  for j in [-1,1]:
   red.append(roundoff(rectc(x+19.158*j,14.795,32.021,12.252),4.09))
   path=union(path,strip([(x+j*29.801,34.571),(x+j*29.801,32.11),(x+j*26.79,26.373)],3.424),strip([(x+j*25.998,22.857),(x+j*19.78,18.219)],2.094),strip([(x+j*32.741,14.34),(x+j*36.59,23.97)],2.114),strip([(x+j*10.81,25.957),(x+j*11.19,17.4)],1.382))
  lawn=roundoff(site.difference(union(path,*red)),.857)
  paved(g,site.difference(lawn),.81,.023,'granitepath','linep')
  for s in red:paved(g,s.intersection(site).difference(path),1.034,.037,'brickpav','warmrose')
  turf(g,lawn,.142,'lawn0')
  g.occupy(circle(x,y,3.727))
  m=g['景石与花境']
  for i in range(2):
   r=3.616-.203*i
   m.disc(x,y,.03+.163*i,r,.171,'steps' if i==0 else'stone',48)
  bed(g,circle(x,y,3.227),.448,'rose',.457)
  stone=g['景石'];r=Random(98)
  stone.tube([[(x+.3*sin(z)+rx*cos(i*.392699)*r.uniform(.9,1.123),y+ry*sin(i*.392699)*r.uniform(.891,1.144),z)for i in range(16)]for rx,ry,z in [(1.05,.74,.33),(.923,.583,.92),(.681,.52,1.562),(.451,.39,2.06),(.253,.347,2.373)]],'roughrock3')
  for j in [-1,1]:
   for v in [19,33]:lamp(g,x+9.48*j,v,.039,3,.734)
   for e,v in [(4.431,11.76),(7.837,19.604),(12.861,22.8),(18.22,24.019),(29.167,26.644),(33.6,18.71),(35.27,14.73),(4.411,33.706),(17.33,31.28)]:coppice(g,x+e*j,v,.102,1.27,'hedge2')
   for v in (.0,7.611,15.72,23.84):
    e=x+j*(9.071+v)
    tree(g,e,14.23,.047,.88,'X12')
    g['花池沿'].rim(e,14.23,.04,1.006,.106,.062,'granite',12)
    if v<20:
     bench(g,e+j*2.314,18.506,0,.042)
     bench(g,e+j*2.314,10.016,pi,.042)
   row(g,(x+4.501*j,46.2),(x+19.536*j,46.2),4,.134,(.902,1.136),('X10',))
   row(g,(x+6.31*j,37.9),(x+18.361*j,37.9),3,.124,(.821,.985),('X12','X05','X14'))
   for i in range(4):
    bench(g,x+j*(8.187+6.472*i),27.809,pi,.036)
    bushes(g,(x+j*(8.037+3.576*i),43.512),6,1.227,.121,.677,True)
   for v in [8.437,19.235,27.681]:
    tree(g,x+j*v,6.755,.071,.807,'X05')
   for v in [68.69,70.248]:
    hedge(g,(x+7.356*j,v),(x+33.691*j,v),.537,.814,.105)
  for e in [245.85,259.669,282.495,295.221,303.991]:
   tree(g,e,71.612,.091,1.006,'X02' if e<300 else'X13')

def plaza_main():
 with G('H09','基础教学大楼 · 北广场',(357.485,-35.827),'卫星图与全景 38、39','中央树列、铺石外环、分块草坪和南楼前坪。','园林')as g:
  x,y=357.72,-39.213
  site=rect(305.752,-67.642,402.61,12.442).difference(union(T.ROAD.buffer(.29),T.BUILD.buffer(.184)))
  oval=circle(x,y,30.741,88).intersection(site)
  walk0=union(oval,rect(337.67,-24.216,380.38,11.12),rect(311.98,-53.811,350.285,-49.869),rect(304.526,-32.497,357.63,-28.852),rect(350.12,-43.241,399.62,-37.23),rect(380.517,-55.21,399.57,-11.694))
  lawn=roundoff(site.difference(walk0).difference(rect(300,-70,331.8,-55.07)),.643)
  paved(g,site.difference(lawn),1.41,.028,'plaza','linep')
  entrance=rect(341.4,-8.718,378.8,11.12).intersection(site).difference(lawn).difference(circle(x,y,30.755,88))
  g['北门花岗石地坪'].surface(entrance,.045,'northPave')
  for v in (-7.447,1.114,3.155):
   g['北门花岗石地坪'].surface(rect(341.4,v,378.8,v+.234).intersection(entrance),.047,'slateBlock')
  turf(g,lawn,.123,'meadow')
  m=g['环形铺石']
  for i,r in enumerate([30.22,28.97,28.445,26.868]):
   ring=circle(x,y,r,84).difference(circle(x,y,r-[1.173,.407,1.51,.352][i],84)).intersection(site)
   m.surface(ring,.033+(.004 if i%2 else 0),'warmstone' if i%2 else 'pav')
  for j in range(60):
   a=j*TAU/60
   linearP(m,LineString([walk((x,y),vec(a),26.655),walk((x,y),vec(a),30.517)]).intersection(site),.039,.034,.004,'linep')
  for a in [-1.021,-.395,.449,1.027,pi-1.027,pi-.448,pi+.41,pi+.957]:
   p=walk((x,y),vec(a),25.871)
   f=Frame(g,*p,a+pi*.5)
   turf(g,roundoff(rectc(*p,5.183,1.411,f.a),.31),.266,'lawn0')
   hedge(g,f.at(-2.151),f.at(2.151),.643,.929,.214,'hedge2')
   bench(g,*f.at(0,1.244),f.a,.043,True,3.763)
  for j in range(2):
   xx=x+(-4.497 if j==0 else 5.488)
   for i,v in enumerate([-61.11,-54.876,-48.57,-42.11,-35.64,-29.36,-23.27,-17.28]):
    turf(g,rectc(xx,v,2.567,2.333),.104,'earth')
    tree(g,xx,v,.109,sr.uniform(.737,1.052),'X13' if i%3 else'X02')
  for x0,y0,x1,y1 in [(315.981,-48.862,324.361,-34.66),(308.774,-26.71,324.632,-13.68),(388.628,-64.336,401.17,-57.231),(386.31,-9.364,401.78,3.657)]:
   p=roundoff(rect(x0,y0,x1,y1),.64)
   if p.intersects(T.ROAD):p=p.difference(T.ROAD.buffer(1.06))
   turf(g,p,.147,'lawn0')
   if x0>380:
    hedge(g,(x0+.35,y1-.36),(x1-.35,y1-.36),.68,.858)
    for k in range(3):tree(g,x0+(k+.5)*(x1-x0)/3,(y1+y0)*.5,.138,sr.uniform(.716,1.17),'X02')
  for i in [-1,1]:
   lamp(g,x+30.226*i,-51.615,.123,4,1.13)
   lamp(g,x+21.661*i,-14.907,.113,4,1.17)
   lamp(g,360.1+16.786*i,2.38,.048,3,1.04)
   hedge(g,(360.1+14.87*i,75.864),(360.1+31.49*i,75.864),.567,.85)
   for u in (21.593,28.556,35.092):
    tree(g,360.1+i*u,7.623,.134,.861,'X05')
  for i in range(12):
   a=TAU*i/12
   if abs(cos(a))<.312:continue
   p=walk((x,y),vec(a),31.77)
   if lawnclear(lawn,p,.832):tree(g,*p,.127,sr.uniform(.77,1.018),sr.choice(['X01','X02','X09','X05']))
  for v in [18.283,29.338,44.958,57.882]:
   for e in [319.538,402.27]:
    if T.BUILD.distance(Point(e,v))>2.31:tree(g,e,v,.035,.697,'X05')
def park():
 qinyuan();westwood();northcourt();cuiyuan();zeyuan();plaza80();sportwalk();teachinggarden();plaza_main()

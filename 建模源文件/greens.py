"""Campus tree-lined avenues, green strips, planting pits and understorey.
Keep the walkways out of the central lawns and maintain a clear approach to each portal.
"""
from gardenkit import *
from math import floor
import siteplan as T
import streetscape as K
import urban
from shapely.strtree import STRtree
from collections import defaultdict
r=Random(1661)
memory=defaultdict(list)
def mark(x,y,ra):
 memory[floor(x/9),floor(y/9)].append((x,y,ra))
def free(x,y,ra):
 X,Y=floor(x/9),floor(y/9)
 for i in range(X-1,X+2):
  for j in range(Y-1,Y+2):
   if any((a-x)**2+(b-y)**2<(ra+c)**2 for a,b,c in memory.get((i,j),[])):return False
 return True
def mainpits():
 global grass,avoid,openT,aprons,court,soil,access,bare,greenspace,streetFree,special,patio
 patio=union(rect(123,201.2,214.3,262.5),rect(154,196.24,181,211.7))
 special=union(patio,rect(118.1,88.469,211.1,147.78),rect(56.23,87.796,102.97,151.603),rect(223.583,87.96,295.12,149.051),rect(428,87.588,529.62,150.92),rect(416.019,-30.68,531.14,-1.989),rect(230.29,6.367,309.846,49.55),rect(303.1,-67.973,403.72,10.137),rect(127.29,-109.83,181,-67.071))
 # keep school doors and cross-campus lines clear through gaps between buildings
 passages=[
  (149.343,68.3,173.15,88.91),(195.72,29,216.73,38.463),(162.419,-8,171.792,8.21),
  (68.54,65,77.234,111.987),(11.111,108.417,49.116,115.17),(10.39,127.973,29,133.7),
  (13.497,137.462,17.113,155.112),(40.118,143.828,48.774,155.112),(46.476,171.716,60.551,190.133),
  (33.077,-13.582,48.442,.37),(62.346,-36,76.239,5.238),(89.783,-36,110.495,-27.891),(91.28,-64.335,111.997,-58.124),
  (106.115,-93.535,144.614,-83.91),(178.81,-19.821,217.37,-13.242),(136.419,-146,157.717,-124.31),
  (27.666,-133.43,42.632,-126.172),(51.21,-143,73.426,-128.814),(247.946,-94.81,268.335,-71.77),
  (307.311,-90.375,326,-69.396),(212.116,-60.446,232.265,-55.118),(208.969,-42.5,249.81,-38.986),
  (263.4,-9.66,279.737,10.797),(263.964,60.68,277.58,87.12),(303.016,30.57,312.853,40.29),
  (350.25,63.237,370.641,89.44),(401,106,431.25,120.78),(288.555,113.438,316.675,119.413),
  (441.64,66,455.45,75.414),(487.97,145,505.96,166.4),(488.714,187,504.634,231.221),
  (459.1,182.034,535.71,199.71),
  (487.84,246.585,505.263,263),(609.111,71.385,619.329,85.318),(568.23,113.747,632.45,120.764),
  # The two western entrances and the covered passage need uninterrupted circulation.
  (575.32,-125.56,600.96,-82.02),(581.14,-70.55,596.78,-40.85),
  (569.5,-60.42,588.48,-49.486),(568.45,-102.23,577.318,-88.67),
  (567.7,-118.96,575.49,-107.39),(600.61,107.741,613.781,132.05),
  (349.61,73.48,370.66,97.173),(323.07,72.15,398.07,78.86),
  (564.22,-29.62,604.717,-20.783),(409.26,-17.803,444.081,-13.843),(484.32,-43.584,502.018,-24.59),
  (428.119,-91.118,460.91,-79.164),(519.078,-93.744,545.628,-81.23),
  (261.783,199.128,280.257,216.381),(349.511,235.737,362.545,263.18),(438.085,201.579,461.327,205.237),
  (327.663,194.886,341.866,217.58),(-35.59,219.19,-28.373,248.51),(-12.712,187.664,1.99,207.14),
  (517.881,202.9,523.987,218.428),(580.417,152.851,584.895,172.129),(596,202.357,605.599,222.992)]
 access=U([rect(*j)for j in passages])
 court=U(COURTS).buffer(.327)
 aprons=U(K.parking).buffer(.183,quad_segs=2)
 occupied=U(reserved)
 avoid=union(special,court,aprons,occupied,access,T.BUILD.buffer(1.221),T.ROAD.buffer(1.003),T.WEST)
 grass0=T.PLOTS.difference(avoid)
 # Irregular pockets of lawn among the hard surface courtyards
 shapes=[
  (1.83,88.665,17.14,149.5),(20.58,89.653,55.337,108.321),(4.43,158.077,12.247,182.847),(8.519,178.642,94.735,184.624),
  (41.072,-82.268,46.117,-52.327),(76.41,-46.127,99.4,-44.123),(53.36,-5.888,82.837,-3.771),(60.014,19.361,95.335,21.073),
  (98.737,-127.175,104.196,-56.017),(99.278,-38.75,103.497,71.89),(117.184,-123.377,129.146,-52.629),
  (124.48,-46.651,197.682,-42.742),(205.234,-76.278,211.23,-3.573),(118.574,9.088,208.777,14.029),
  (120.088,48.91,127.715,73.095),(196.103,56.604,205.679,78.651),(220.235,-125.473,222.22,-89.463),
  (280.614,-126.127,394.412,-122.924),(241.372,-80.74,307.049,-78.201),(329.471,-81.563,354.535,-75.61),
  (317.716,20.558,322.624,71.61),(400.874,8.321,405.193,71.218),(229.113,67.992,313.231,73.409),
  (317.655,71.244,404.431,75.194),(420.369,-128.157,568.642,-120.315),
  (414.126,-122.277,425.654,-89.537),(452.291,-91.57,478.843,-85.521),(527.415,-91.57,555.052,-85.57),
  (416.166,-76.425,435.76,-39.282),(422.329,-77.228,554.778,-71.044),(453.487,-40.181,533.218,-36.721),
  (566.067,-121.589,569.354,-91.809),(566.808,-72.692,574.234,-39.742),
  (418.681,29.158,488.604,32.924),(502.613,28.418,570.252,32.856),(417.833,44.373,571.393,47.591),
  (418.051,67.723,570.813,72.285),(415.829,5.76,487.714,8.384),(504.247,5.421,569.194,8.374),
  (585.393,32.245,650.718,36.032),(585.416,69.631,648.891,74.68),(583.541,-66.342,591.842,-8.151),
  (642.934,-129.117,650.517,-9.367),(604.178,-132.277,650.431,-125.237),(577.667,190.309,586.338,212.124),
  (588.124,172.799,645.787,177.12),(582.601,213.055,651.498,216.731),(565.246,231.61,650.937,254.592),
  (223.614,166.037,230.974,209.066),(247.859,186.754,297.664,203.853),(305.775,199.881,313.921,211.017),
  (318.598,147.061,400.658,150.619),(329.175,85.262,395.084,89.681),(388.34,166.026,428.394,178.694),
  (440.844,189.363,551.889,194.07),(447.808,213.579,545.543,219.44),(446.843,240.611,455.549,251.874),
  (539.914,224.718,552.353,252.151),(320.761,246.727,431.634,257.29),(49.174,248.677,83.414,259.718),
  (244.113,216.48,307.742,228.737),(521.397,7.019,570.642,8.371)]
 flower=U([rect(*j)for j in shapes]).intersection(CENTRE).difference(avoid)
 grass=crisp(roundoff(union(grass0,flower).difference(rect(12.412,-133.81,29.6,-131.928)),.622),.031)
 # less crowded sidewalks have a low hedge along the building side
 gaps=union(avoid,grass.buffer(.211),T.ROAD.buffer(2.327)).buffer(.68,quad_segs=3)
 strips=[]
 for name,w,ps in AXIAL[:-1]+SECOND[10:]:
  if name in ('西门至三教','北广场边道','西南门内巷','图书馆后院'):continue
  for side in [-1,1]:
   ln=LineString(ps).offset_curve(side*(w*.5+3.01))
   q=ln.difference(gaps).intersection(CENTRE.buffer(-1.656))
   for ps0 in pathlines(q):
    route=LineString(ps0)
    if route.length<5.8:continue
    strips.append(route.buffer(.637,quad_segs=3))
 bare=crisp(U(strips),.017) if strips else Polygon()
 greenspace=union(grass,bare)
 # Precompute point tests, including narrow post locations. Parking spaces are reserved even when empty.
 openT=CENTRE.buffer(-1.12).difference(union(T.ROAD.buffer(.978),T.BUILD.buffer(2.037),access.buffer(.5),special,court.buffer(.681),aprons.buffer(.331),occupied.buffer(.436)))
 streetFree=CENTRE.buffer(-.61).difference(union(T.BUILD.buffer(.71),access.buffer(.02),T.ROAD.buffer(.615),court,special,aprons.buffer(.226),occupied.buffer(.357)))
 for a in (openT,streetFree,grass,bare,greenspace):sh.prepare(a)
 for x,y,s,n in planted:mark(x,y,(2.31 if n not in ('X12','X10') else 1.34)*s)
def ground():
 with G('K03','庭院与校园绿地 · 树池外的草坪',(180,68),'卫星图、街景全景与骑行','在庭院、临街带状绿地、北区密林与沿墙空间留出建筑入口和道路。','园林')as g:
  for poly in loops(grass):
   if poly.area<1.766:continue
   k=r.choice(['grass','lawn','lawn0','turf','meadow','glade','turf0','park'])
   turf(g,poly,.076,k,True,'stone')
  for poly in loops(bare):
   if poly.area<1.478:continue
   turf(g,poly,.093,'lawn',True)
   b=poly.buffer(-.055)
   g['bush'].surface(b,.591,'hedge2',.536,'hedge')
   if poly.length<70:
    for v in np.arange(.619,b.length,.937):
     p=b.boundary.interpolate(v)
     g['bush'].ball(p.x,p.y,.527,.354,.313,r.uniform(.147,.262),r.choice(['sage','hedge','hedge2']),6,3,.104)
  print('lawns',round(grass.area),'m2, hedges',round(bare.area),'m2')

def safe_circle(p,radius):
 return T.BUILD.distance(p)>radius and T.ROAD.distance(p)>.813
def planting(g,x,y,base,name,ratio=1.,pit=True,sizeMin=.613,a=0):
 if not sh.contains_xy(openT,x,y):return False
 slender=name in ('X10','X12','X13')
 if not free(x,y,1.48 if slender else 2.143):return False
 p=Point(x,y)
 r0=2.32 if slender else 4.32 if name!='X11' else 4.92
 s=min(base,T.BUILD.distance(p)/(r0*.845))
 if s<sizeMin:return False
 ra=max(1.332,1.514*s) if slender else max(1.927,2.323*s)
 if not free(x,y,ra):return False
 mark(x,y,ra)
 grassed=sh.contains_xy(greenspace,x,y)
 z=.072 if grassed else .027
 if pit and not grassed:
  L=1.494 if slender else 1.637
  pitshape=rectc(x,y,L,L,a)
  turf(g,pitshape,.051,'treedust',False)
  g['树池缘'].path(rectpts(x,y,L,L,a),.009,.114,.088,'stone',True)
  if r.random()<.34:
   m=g['树池缘']
   for j in range(5):m.rim(x,y,.054,.273+j*.083,.027,.012,'lead',14)
   for b in range(8):m.line(walk((x,y),vec(b*pi/4),.246),walk((x,y),vec(b*pi/4),.642),.053,.024,.015,'lead')
  z=.052
 tree(g,x,y,z,s,name,ratio=ratio)
 return True
sysTrees=['X01','X02','X03','X04','X05']
shade=['X01','X01','X02','X02','X03','X04','X13','X05','X06']
parkTrees=['X03','X04','X05','X05','X01','X02','X13','X14','X06','X09','X02','X05','X13','X07','X02']
def streets():
 with G('K04','校园行道树 · 法桐、槐、垂柳与银杏',(217.34,81.7),'沿途实拍与校方全景','白色树干下段与独立树池，按街道宽度和建筑间距配置树冠。','园林')as g:
  for name,w,ps in AXIAL[:-1]+SECOND:
   if name.startswith('北广场'):continue
   primary=name in [a[0]for a in AXIAL]
   green=name in ('夏馨路','西康道','青藏道','春华路','秋实路 · 东段','生活区横街')
   track=LineString(ps);d=7.09 if green else 7.634 if primary else 8.396
   if name in ('体育馆西侧','西北车道'):d=11.337
   for side in [-1,1]:
    pal=r.choice([['X01','X02','X05','X01','X03','X04'],['X02','X01','X13','X04','X02'],['X04','X05','X03','X02','X06','X02']])
    rowname=r.choice(pal)
    for t in np.arange(r.uniform(1.86,6.42),track.length-1,d):
     p=track.interpolate(t);q=track.interpolate(t+.314)
     theta=faceang((p.x,p.y),(q.x,q.y))
     z1=r.uniform(1.04,1.327) if green else r.uniform(.951,1.232) if primary else r.uniform(.885,1.166)
     n=rowname if r.random()<.393 else r.choice(pal)
     if name=='秦沈道' and p.y<11 and side>0:n=r.choice(['X11','X11','X11','X02'])
     if name=='生活区横街':n=r.choice(['X02','X01','X02','X13','X03','X01'])
     if name in ('彩虹路','京九道')and r.random()<.265:n=r.choice(['X06','X07'])
     for offset,push in [(1.225,r.uniform(-.336,.425)),(2.927,0),(1.311,1.697),(3.916,-1.661),(1.221,-1.698)]:
      pt=walk(walk((p.x,p.y),vec(theta+pi/2),side*(w*.5+offset+r.uniform(-.159,.161))),vec(theta),push)
      if planting(g,*pt,z1,n,1.013,True,.735,theta):break
     else:
      pt=walk((p.x,p.y),vec(theta+pi/2),side*(w*.5+1.38))
      planting(g,*pt,.937,'X13',1.036,True,.67,theta)
  # Two crowns frame the approach from across Qinshen Road, away from its centreline.
  for item in g.info['items']:
   if item[0]=='X03' and abs(item[1]-568.24)<.59 and abs(item[2]+47.8)<.53:
    item[0]='X11';item[5]=[1.061,1.109,1.053];item[6]='垂柳'
  x,y=569.316,-90.342
  mark(x,y,2.16)
  turf(g,rectc(x,y,1.681,1.681,0),.051,'treedust',False)
  g['树池缘'].path(rectpts(x,y,1.681,1.681,0),.009,.114,.088,'stone',True)
  g.obj('X02',x,y,.052,.684,[1.266,1.24,1.148],'庭荫树')
  print('street tree instances',len(g.info['items']))

def groves():
 with G('K05','林地、楼间庭院与绿篱',(249,-25),'卫星投影、校内全景、官网秋景','按绿量与取景留白，树种与株数为景观近似。','园林')as g:
  # Tighter groves beside the laboratory courts and taller trees behind the lecture wings.
  for a,b,n in [
   ((559.874,-129.417),(439.692,-129.417),17),((235.361,222.78),(300.401,222.78),12),
   ((238.172,249.132),(306.423,249.132),11),((241.83,259.799),(308.725,259.799),12),
   ((274.936,-126.069),(397.971,-125.418),19),((215.712,-137.273),(410.157,-137.274),27),
   ((416.856,-138.981),(564.004,-139.789),22),((432.056,-28.576),(479.53,-29.823),7),
   ((383.955,219.0),(425.518,218.767),7),((341.136,200.982),(378.472,200.421),6),
   ((306.212,181.492),(306.212,206.514),5),((252.73,194.917),(290.272,194.917),6),
   ((337.295,86.125),(407.231,88.621),12),((12.25,90.033),(12.25,144.654),9),
   ((44.761,92.88),(44.761,104.273),3),((6.841,182.72),(97.467,182.72),14),
   ((104.05,12.34),(103.971,69.401),10),((392.811,207.652),(427.383,207.652),6),
   ((583.447,143.673),(588.564,215.148),11),((641.996,30),(645.49,160),17)]:
   for t in lin(0,1,n):
    x,y=seg(a,b,t);planting(g,x,y,r.uniform(.854,1.18),r.choice(parkTrees))
  cand=[]
  for p in loops(grass):
   if p.area<7:continue
   e,s,r1,b=p.bounds
   # jittered triangular grid
   for j,y in enumerate(np.arange(s+1.1,b-.801,4.731)):
    for x in np.arange(e+1.131+1.685*(j%2),r1-.749,5.142):
     x+=r.uniform(-1.14,1.142);y0=y+r.uniform(-.889,.923)
     if not sh.contains_xy(grass,x,y0):continue
     cand.append((x,y0))
  r.shuffle(cand)
  for x,y in cand:
   dense=(y<-130 or (y>224 and 199<x<432)or x<0 or(y<0 and x<294))
   if r.random()>(.897 if dense else .677):continue
   n=r.choice(parkTrees)
   if x>557 and y>228:n=r.choice(['X08','X08','X05','X09','X02','X03','X07'])
   if not planting(g,x,y,r.uniform(.882,1.279 if dense else 1.099),n):
    if r.random()<.296:planting(g,x,y,r.uniform(.795,1.064),r.choice(['X12','X10']))
  print('grove trees',len(g.info['items']))
  # Low rounded shrubs in front of softer building edges.
  for x,y in cand:
   if r.random()>.56 or not free(x,y,-1.23):continue
   if not sh.contains_xy(grass,x,y):continue
   if r.random()<.561:g.obj('@bush',x,y,.072,r.uniform(0,TAU),r.uniform(.681,1.087),'灌木')
   else:
    c=r.choice(['privet','bay','hedge','hedge','sage','auburn','hedge2'])
    coppice(g,x,y,.076,r.uniform(.673,1.486),c)
  # Hedgerows with regular breaks for cross paths.
  for a,b,n in [
   ((226.47,-43.779),(226.47,-6.499),2),((230.822,-5.117),(257.314,-5.117),2),
   ((228.774,-43.377),(258.439,-43.377),1),((262.558,-4.816),(262.558,-38.84),1),
   ((113.983,-127),(114.661,76),7),((205.213,-118),(206.336,-9),4),
   ((116.429,162.479),(116.717,208.68),2),((209.63,165.316),(210.553,194.536),2),
   ((6.358,91.104),(6.358,145.336),2),((50.721,92.132),(50.721,107.639),1),
   ((21.49,180.844),(99.484,180.844),3),((18.229,160),(18.229,177.185),1),
   ((225.629,161.687),(225.629,209.653),2),((314.152,259.667),(428.818,259.687),3),
   ((225.717,261.26),(303.142,261.26),3),((560.791,232.77),(644.914,232.77),4),
   ((584.583,256.647),(646.381,257.741),2),((594.615,172.943),(644.619,172.943),2),
   ((419.346,31.891),(567.823,31.891),5),((418.489,68.714),(567.871,68.714),5),
   ((417.337,-76.75),(555.791,-76.55),4),((418.32,-125.674),(553.255,-125.363),4),
   ((371.899,-126.42),(408.737,-126.42),2),((346.761,86.272),(396.668,86.272),2)]:
   for j in range(n):
    q=LineString([seg(a,b,(j+.067)/n),seg(a,b,(j+.949)/n)]).intersection(grass)
    for ps in pathlines(q):
     if LineString(ps).length>2.415:hedgepath(g,ps,.63,.821,.084,r.choice(['hedge','hedge2','privet']))
  print('all campus trees',len(planted))
def generate():
 mainpits();ground();streets();groves()

def aperture(x,y,q=.41):
 return sh.contains_xy(streetFree,x,y) and free(x,y,q-.861) and not any(m.distance(Point(x,y))<q for m in streetExtras)
streetExtras=[]
def litter(f,z):
 for i in [-1,1]:
  f.box('分类果皮箱',.31*i,0,z+.127,.536,.472,.671,'teal' if i>0 else'china')
  f.box('分类果皮箱',.31*i,0,z+.811,.557,.493,.202,'gun')
  f.box('分类果皮箱',.31*i,0,z+1.022,.613,.55,.074,'lead')
  f.box('分类果皮箱',.31*i,.249,z+.441,.191,.027,.189,'whitePaint')
 for x in [-.629,0,.629]:
  f.box('分类果皮箱',x,0,z,.064,.521,1.062,'lead')
  f.box('分类果皮箱',x,0,z+.008,.145,.611,.063,'granite')
 streetExtras.append(rectc(f.x,f.y,1.411,.56,f.a))
def guide(f,t):
 # The plate faces both directions. Names denote the roads used for positioning.
 m=f.g['街牌与指向']
 z=.024
 m.disc(f.x,f.y,z,.119,2.813,'lead',9,.058)
 m.disc(f.x,f.y,z,.19,.184,'basalt')
 f.box('街牌与指向',0,0,z+2.381,1.749,.154,.556,'white')
 for d in [-1,1]:
  q=f if d==1 else f.off(theta=pi)
  q.box('街牌与指向',0,.078,z+2.416,1.67,.071,.482,'china' if t[-1]=='路'else'greenframe')
  q.text(t,0,.123,z+2.671,1.109,.314,'white','hei',.019)
  q.box('街牌与指向',.69,.123,z+2.633,.187,.017,.041,'white')
  q.box('街牌与指向',-.69,.123,z+2.633,.187,.017,.041,'white')
 f.box('街牌与指向',0,0,z+2.946,1.818,.277,.062,'slate')
 streetExtras.append(rectc(f.x,f.y,1.94,.374,f.a))
def smalllight(f,z,high):
 f.disc('lamp',0,0,z,.154,.368,'lead',8,.117)
 f.disc('lamp',0,0,z+.311,.094,high-.357,'guard',9,.069)
 f.rod('lamp',(0,0,z+high-.361),(0,.81,z+high+.091),.054,'guard',7)
 f.rod('lamp',(0,.81,z+high+.092),(0,1.324,z+high+.106),.057,'guard',7)
 f.box('lamp',0,1.556,z+high+.012,.337,.859,.126,'lamp')
 f.box('lamp',0,1.556,z+high+.133,.36,.876,.08,'lead')
 streetExtras.append(circle(f.x,f.y,.278,8))
def fixtures():
 with G('K06','路名牌、路灯与分类果皮箱',(211,83),'路名按地图｜形式取自校园街景','路牌为导览元素。位置、个数和色彩经适当调整。','配景')as g:
  for name,w,ps in AXIAL[:-1]:
   title=name.split(' · ')[0]
   route=LineString(ps)
   for d in range(0,int(route.length-31),143):
    for side,disp in [(1,10),(-1,17),(1,25),(-1,31),(-1,7),(1,39)]:
     p=route.interpolate(d+disp);q=route.interpolate(d+disp+.201)
     a=faceang((p.x,p.y),(q.x,q.y))
     x,y=walk((p.x,p.y),vec(a+pi/2),side*(w*.5+1.061))
     if not aperture(x,y,.72):continue
     guide(Frame(g,x,y,a),title);break
  for i,(name,w,ps)in enumerate(AXIAL[:-1]+SECOND[10:]):
   route=LineString(ps)
   light=i<len(AXIAL)-1
   for j,s in enumerate(np.arange(12.541,route.length-3,22.334 if light else 31.317)):
    for side,typ in [((-1)**(i+j),1),((-1)**(j+i+1),0)]:
     if typ==0 and r.random()<(.547 if light else .735):continue
     for d,u in [(-1.961,1.226),(1.926,1.177),(3.214,1.461),(-4.31,1.079),(1.396,2.781)]:
      p=route.interpolate(s+d);q=route.interpolate(s+d+.151)
      a=faceang((p.x,p.y),(q.x,q.y))
      x,y=walk((p.x,p.y),vec(a+pi/2),side*(w*.5+u))
      if not aperture(x,y,.456 if typ else .958):continue
      f=Frame(g,x,y,a+(pi if side==1 else 0))
      z=.081 if sh.contains_xy(greenspace,x,y) else .005
      if typ:
       if light and j%3==2:
        lamp(g,x,y,z,2,.967,'standard','gun',f.a)
        streetExtras.append(circle(x,y,.406,8))
       else:smalllight(f,z,6.181 if light else 5.127)
      else:litter(f,z)
      break
  print('street fixtures',len(streetExtras))

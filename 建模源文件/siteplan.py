"""Campus survey in E/S. All geometries in this file are original reconstructions,
not imported map textures. West includes the south apron and the two railway beds."""
from building import *
palette("""
ground roadcamp=B7AFA0 roadnew=A8A398 rdfoot=BAA79A brickpav=B18E7A rosepav=D0AD94 rosegray=B59887 roadextra=AAA89F roadmain=B5B2A9 rtrim=AC9C87 yellowedge=DFB353 sandfill=D3C5AE redpath=B07B64 tarmac=555C5C stonebeam=827C73 hardpave=CEC2A9 bridgepath=B4AEA1
ground grass0=759254 turf0=96A763 turf1=91A657 lawn0=7E985A edge0=758847 earth0=817255 greenmat=739859 treedust=837157
paint oldyellow=E8B847 oldwhite=EDE4CE jet=354042 fleck=ACA18C
water canal=4B7575
""")
U=sh.union_all
def union(*g):return U(g)
def rectc(x,y,w,d,a=0):return Polygon(rectpts(x,y,w,d,a))
def circle(x,y,r,n=48):return Polygon(arc(x,y,r,n))
def strip(p,w,cap='flat',join='round'):
 return LineString(p).buffer(w*.5,quad_segs=6,cap_style=cap,join_style=join)
def roundoff(geom,r=.96):
 if geom.is_empty:return geom
 return geom.buffer(-r,quad_segs=5,join_style='round').buffer(r,quad_segs=5).simplify(.034)
def crisp(g,t=.008):return sh.set_precision(g.buffer(0),t).simplify(t)
def pathlines(g):
 if g.is_empty:return
 if g.geom_type in ('LineString','LinearRing'):
  yield list(g.coords)
 elif hasattr(g,'geoms'):
  for a in g.geoms:yield from pathlines(a)
def linearP(m,g,z,w,h,k,limit=.029):
 for line in pathlines(g):
  for a,b in pairs(line,False):
   if dist(a,b)>limit:m.line(a,b,z,w,h,k,w*.073)
def paving_grid(m,g,z,pitch=2.44,c='joint',w=.022,sides=(True,True),tilt=0,thick=.003):
 if g.is_empty:return
 x,y,r,b=g.bounds
 assert max(r-x,b-y)<1800
 lines=[]
 if sides[0]:
  for i in range(floor(x/pitch),ceil(r/pitch)+1):
   lines.append(LineString([(i*pitch,y-.1),(i*pitch,b+.1)]))
 if sides[1]:
  for j in range(floor(y/pitch),ceil(b/pitch)+1):
   lines.append(LineString([(x-.1,j*pitch),(r+.1,j*pitch)]))
 for l in lines:
  linearP(m,l.intersection(g),z,w,thick,c,.18)
def roadreg(name,w,*ps):return (name,w,ps)
def zone(reg):return strip(reg[2],reg[1])
def oldsite():
 raw=json.loads((HERE/'西区底界.json').read_text('utf8'))
 combined=U([Polygon(xy).buffer(0)for v in raw.values()for xy in v],grid_size=.001)
 closed=combined.buffer(.08).buffer(-.08).simplify(.012)
 return U([Polygon(j.exterior) for j in loops(closed)]+[Polygon([(-158.33,-130.44),(-161.514,-131.012),(-202.84,100.325),(-212.159,133.199),(-220.425,179.467),(-217.239,180.036),(-208.974,133.768),(-199.657,100.894)])]).buffer(.013).buffer(-.013).simplify(.035)
WEST=oldsite()
# The base follows the railway right of way. There is an adjoining section for M.
def westEdge(s):return -245.85-(s+146.08)*.14685-1.36
NORTH=-196.5;SOUTH=329.5;EAST=662.8
BOARD=Polygon([(westEdge(NORTH),NORTH),(EAST,NORTH),(EAST,SOUTH),(westEdge(SOUTH),SOUTH)])
ECORE=Polygon([(-117.77,NORTH),(EAST,NORTH),(EAST,262.6),(-14,262.6),(-85,230.8),(-125,210.4),(-174,194.8),(-186.024,185.6124),(-130.45,-125.4625)])
CENTRE=ECORE.difference(WEST)
TRENCH=rect(-370,270,-51,295)
# Explicit lanes plus the short links at the west side. A gap is left in front of main doors.
AXIAL=[
 roadreg('青藏道',9.0,(109.24,NORTH),(109.24,-135),(109.46,-48.7),(109.91,2),(110.1,86),(110.47,157.6),(111.72,221),(111.72,262.5)),
 roadreg('京九道',7.18,(215.4,-131.32),(215.4,1.285),(217.74,81.33),(219.95,158),(220.14,216.251)),
 roadreg('西康道',8.48,(409.46,NORTH),(409.46,78.66),(418.44,91),(422.64,100),(424.252,110),(424.96,148),(433.64,169),(434.168,212.21),(436.72,246.05),(441.73,254.85),(450.801,257.961),(548.04,257.961),(554.14,253.613),(558.56,244.69),(558.56,155.33)),
 roadreg('秦沈道 · 北段',5.618,(575.4,NORTH),(574.1,-130.03),(573.54,-120.4),(573.54,-86.15),(575.21,-80.387)),
 roadreg('秦沈道',8,(574.94,-81.26),(578.7,-63.1),(579.42,7.447),(579.609,152.376)),
 roadreg('冬韵路',5.46,(-127.52,-129.88),(51.93,-129.88),(106.71,-131.32),(218.413,-131.32),(308.86,-131.78),(409.46,-131.78)),
 roadreg('秋实路 · 西段',6.5,(99.7,4.2),(109.46,1.49),(215.6,1.285),(311.76,1.285)),
 roadreg('秋实路 · 东段',6.71,(409.46,1.68),(493.795,1.68),(580.53,1.15),(653.21,1.15)),
 roadreg('夏馨路',8.51,(-3.631,81.96),(31.78,82.04),(59.31,81.75),(105.65,81.69),(216.96,81.69),(307.647,81.69),(320.13,82.634),(334.8,81.636),(410.292,81.73),(496.15,81.33),(585.46,80.43),(654.482,80.43)),
 roadreg('春华路',6.41,(-3.618,154.145),(48.761,154.145),(110.09,154.145),(219.559,154.516),(306.82,155.167),(425.08,154.241),(527.84,154.241),(579.61,151.15)),
 roadreg('彩虹路',6.792,(110.42,217.368),(217,217.368),(271.97,215.421),(308.574,215.421),(434.17,213.89)),
 roadreg('一教前广场',8.344,(169,214),(169,263.4))]
SECOND=[
 roadreg('西北住宅西巷',4.08,(-103,-196.5),(-103,-129.92)),
 roadreg('西北住宅院巷',4.61,(-103,-168.42),(28.15,-168.42)),
 roadreg('西北住宅东巷',4.54,(28.15,-196.5),(28.15,-129.92)),
 roadreg('实验院北引道',4.29,(215.4,-196.5),(215.4,-131.32)),
 roadreg('教工区西巷',4.281,(215.4,-168.74),(409.46,-168.74)),
 roadreg('教工区中巷',3.984,(267.25,-196.5),(267.25,-131.32)),
 roadreg('教工区东巷',4.146,(409.46,-168.74),(575.4,-168.74)),
 roadreg('教工区内巷',4.639,(491.34,-196.5),(491.34,-132.88)),
 roadreg('东社区',4.13,(574.988,-168.84),(657.84,-168.84)),
 roadreg('东社区边路',4.04,(657.848,-196.5),(657.848,-134.32)),
 roadreg('西门至三教',5.7,(.965,81.93),(.965,153.951),(.65,188.511)),
 roadreg('体育馆西侧',4.79,(34.16,-43.03),(34.16,80.728)),
 roadreg('西北车道',4.762,(30.474,-73.91),(30.474,-49.93),(34.16,-43.03),(109.68,-43.03)),
 roadreg('图书馆后院',5.575,(109.2,-47.79),(176.42,-47.481),(216.19,-47.154)),
 roadreg('九实验楼东侧院道',4.853,(110.968,-88.7),(134.318,-88.7)),
 roadreg('冬韵路东支',5.31,(409.363,-131.78),(475.38,-131.78),(523.48,-131.4),(575.6,-133.644),(655.911,-133.644)),
 roadreg('浴室南侧',5.443,(215.4,-73.895),(266.45,-73.895),(319.03,-72.259),(409.46,-72.259)),
 roadreg('北广场边道',4.55,(311.08,-72.28),(326.879,-72.28),(326.879,-38.21),(316.249,-31.49),(308.244,-31.49),(302.35,-26.07),(302.35,-3.49),(309.24,12.55),(315.71,33.272),(315.71,80.419)),
 roadreg('五教西侧',4.02,(229.7,1.16),(225.5,14.21),(225.5,79.49)),
 roadreg('四教东侧',4.679,(316.846,154.812),(316.846,213.42)),
 roadreg('礼堂西侧',4.21,(339.8,81.89),(339.8,153.591)),
 roadreg('九号楼北',5.593,(409.46,-81.67),(488.7,-81.67),(574.428,-81.67)),
 roadreg('九号楼南',5.622,(409.46,-33.89),(476.33,-33.89),(542.28,-32.788),(578.69,-29.89)),
 roadreg('九号楼东',5.02,(556.017,-80.63),(564.52,-68.5),(564.52,-32.788)),
 roadreg('学生公寓中路',5.716,(494.01,-32.84),(494.6,41.37),(494.8,78.75)),
 roadreg('生活区横街',6.256,(409.46,38.886),(495.56,38.886),(579.24,38.886),(654.5,38.886)),
 roadreg('东侧后巷',4.5,(657.848,-134.32),(657.848,-49.57),(653.864,1.09),(653.864,217.761)),
 roadreg('春晖楼与开元楼间',6.376,(433.467,203.041),(498.12,203.041),(558.76,204.04)),
 roadreg('生活区南支',5.4,(559.27,150.82),(564.364,158.741),(564.364,175.136),(571.62,181.75),(653.86,181.75)),
 roadreg('公寓南车场',5.52,(558.52,222.63),(653.86,222.63)),
 roadreg('西南门内巷',5.659,(-118.86,185.409),(-111.67,189.741),(-76.481,189.741),(-39.472,190.452),(.61,188.48),(55.367,187.61),(111.04,187.61)),
 roadreg('实训场西侧',5.092,(-41.19,190.391),(-42.479,240.11)),
 roadreg('三号公寓东侧',4.105,(382.644,154.877),(382.644,214.153))]
SQUARES=[
 rect(119.5,88.88,211.1,147.99),rect(224.3,89.125,294.825,149),rect(127.29,-109.67,180,-67.1),
 rect(303.62,-66.72,401.864,2.112),rect(428.814,89.368,528.83,150.81),rect(416.324,-30.613,531.13,-1.77),
 rect(230.669,6.08,306.02,34.192),rect(125.14,205.47,210.5,251.96),rect(57.292,89.11,102.7,151)]
COURTS=[rect(263.2,-42.882,297.126,-3.229),rect(530.26,92.74,570.342,147.84),rect(583.762,91.23,603.683,144.25),rect(533.514,-24.786,569.643,-3.412)]
def structures():
 return U([p for code,p in bounds if code[0] in 'ABCDEFGM' and code!='A01']).buffer(.018)
def prepare():
 global BUILD,DRIVE,ROAD,MAIN,MINOR,FOOTWAYS,YARDS,ZONE,PLOTS,STEPS,PROTECTED
 BUILD=structures()
 for e in AXIAL+SECOND:
  overlap=zone(e).intersection(BUILD)
  if overlap.area>.1:print('lane check',e[0],round(overlap.area,2),[round(z,2)for z in overlap.bounds])
 MAIN=U([zone(i)for i in AXIAL])
 MINOR=U([zone(i)for i in SECOND])
 DRIVE=U([MAIN,MINOR]).buffer(2.89,quad_segs=5).buffer(-2.89,quad_segs=5)
 ROAD=crisp(DRIVE.intersection(CENTRE).difference(BUILD.buffer(.31)))
 MAIN=MAIN.intersection(ROAD);MINOR=ROAD.difference(MAIN)
 FOOTWAYS=crisp(ROAD.buffer(2.04).intersection(CENTRE).difference(ROAD).difference(BUILD.buffer(-.3)))
 STEPS=BUILD.buffer(2.75,quad_segs=3)
 ZONE=U(SQUARES+COURTS)
 # Areas that should remain hardscaped even before site-specific paving.
 YARDS=U([rect(*data) for data in [
  (-51,193.6,99.27,261.4),(-104.014,161,-41.87,184.563),(33.18,-124.921,100.81,-51.21),(33.22,-41.3,101.47,75.13),
  (129,-127,204.39,-49.9),(119,-41.8,202.978,-3.89),(119,10.764,208.8,77.946),
  (126.045,158.17,206.91,211.7),(219.617,-128,404.31,-77.391),(232.09,-71.97,321.309,-44.4),
  (230.7,35.39,310.249,69.21),(296.7,-63.656,318.42,5.09),(317.29,4.32,404.96,75.78),
  (416.37,-129.87,570.395,-87.58),(416.36,-79.124,570.46,-34.05),(582.34,-130.69,655.521,1.152),
  (416.87,6.73,654.39,75.69),(599.9,88.7,654.165,149.171),(575.47,150.6,653.856,218.017),
  (295,88.16,418.4,147.26),(440.1,159.313,548.36,196.17),(430.12,216.11,542.41,254.22),
  (227.852,162.93,314.07,209.04),(319.52,159.76,430.21,210.76),(315.65,220.06,428.58,258.751)
 ]])
 PROTECTED=union(ZONE,YARDS,STEPS,ROAD.buffer(2.2))
 PLOTS=crisp(roundoff(CENTRE.difference(PROTECTED),.87))
 print('existing ground',round(WEST.area),'m2, new core',round(CENTRE.area),'m2, road',round(ROAD.area),'m2, verge',round(PLOTS.area),'m2')

def slab(g,board,baseTop=-.452,extension=False):
 # Three setbacks suggest the edge of a physical campus model.
 name=g['底板与收口']
 for offset,z,h,col,side in [(-1.416,-9.155,1.71,'reveal','reveal'),(-.63,-7.32,.852,'ring','ring'),(-.53,-6.454,.79,'reveal','reveal'),(0,-5.702,3.357,'plinth','plinthSide'),(.188,-2.383,.338,'plinth','ring'),(0,-2.032,baseTop+2.032,'plinth','plinth')]:
  a=board.buffer(offset,join_style='mitre')if offset else board
  if not extension and z+h>-5.7:
   a=a.difference(TRENCH)
  name.surface(a,z+h,col,h+.018,side)
def plinth():
 with G('L01','模型底板 · 校本部',(182.19,71.8),'西区原作底板接缝与卫星图','北界衔接家属区环境，南至石津干渠。','场地')as g:
  slab(g,BOARD,-1.352)
  m=g['场地基层']
  m.surface(BOARD.intersection(rect(-330,-240,665,307.12)).difference(WEST).difference(TRENCH),-.532,'plinth',.857,'plinthSide')
  m.surface(CENTRE,-.162,'joint',.393,'plinthSide')
  # West terrace is already modelled. The new cover stops at all those exact edges.
  m.surface(crisp(CENTRE.difference(ROAD)),.001,'pav',.192,'stonebeam')
 with G('L02','摄影台 · 可单独关闭',(0,0),'展示环境','隐藏本组可单看实体底座。','场地')as g:
  g['摄影台'].box(0,0,-10.51,8200,8200,1.349,'paper')
def arrow(m,x,y,angle,l=3.463,w=1.02,z=-.05,k='whiteLine'):
 f=vec(angle);v=perp(f)
 m.poly([walk(walk((x,y),f,i*l),v,j*w)for i,j in [(-.5,-.11),(.09,-.11),(.09,-.5),(.5,0),(.09,.5),(.09,.11),(-.5,.11)]],z,.005,k)
def crosswalk(m,x,y,span=8,theta=0,z=-.064,depth=2.63):
 n=max(int(span/.77),2)
 for v in centers(-span*.5,span*.5,n):
  m.box(*walk((x,y),vec(theta),v),z,.388,depth,.005,'oldwhite',theta)
def speedbump(m,x,y,w,angle=0,z=-.074):
 n=ceil(w/.412)
 for i,t in enumerate(centers(-.5,.5,n)):
  pt=walk((x,y),vec(angle),w*t)
  m.box(*pt,z,w/n,.327,.054,'jet' if i%2==0 else 'oldyellow',angle)
  m.box(*pt,z+.049,w/n*.94,.225,.016,'jet' if i%2==0 else 'oldyellow',angle)
def streets():
 with G('J01','校内道路 · 主路与支路',(216.86,77.84),'骑行与校方全景｜高德图路名','以青藏、京九、西康和秦沈四条南北向通道为骨架，接西校门。','场地')as g:
  m=g['floor'];n=g['mark'];k=g['沟沿与窨井']
  m.surface(ROAD,-.073,'roadcamp',.114,'joint')
  m.surface(MAIN,-.069,'roadmain')
  cold=ROAD.intersection(U([rect(560,-82,661.1,148.4),rect(157.7,245.44,180.47,262.644),rect(28,151,577,157.3)]))
  m.surface(cold,-.065,'roadnew')
  paving_grid(n,ROAD,-.063,5.46,'fleck',.018,thick=.002)
  m.surface(FOOTWAYS,.006,'rdfoot')
  paving_grid(n,FOOTWAYS,.008,1.573,'rtrim',.017)
  # White edges and yellow nosing fade out where cross lanes start.
  curb=ROAD.boundary.intersection(CENTRE.buffer(-.376))
  linearP(k,curb,-.082,.234,.116,'kerb',.016)
  linearP(n,ROAD.buffer(-.303).boundary.intersection(MAIN.buffer(.32)).intersection(CENTRE.buffer(-.563)),-.065,.122,.006,'oldwhite')
  linearP(n,curb.intersection(MAIN.buffer(.25)),.031,.199,.006,'yellowedge')
  # Short yellow divides on wider sections, drain outlets at the road edge.
  r=Random(1888)
  for name,w,poly in AXIAL+SECOND:
   route=LineString(poly)
   for i in np.arange(8.,route.length-2,17.62):
    p=route.interpolate(i);q=route.interpolate(i+.15);a=faceang((p.x,p.y),(q.x,q.y))
    for sign in (-1,1):
     pt=walk((p.x,p.y),vec(a+pi*.5),sign*(w*.5-.427));P=Point(pt)
     if ROAD.contains(P) and ROAD.boundary.distance(P)<.63:
      f=Frame(g,*pt,a)
      f.box('沟沿与窨井',0,0,-.05,.821,.339,.027,'gutter')
      for t in lin(-.33,.33,8):f.box('沟沿与窨井',t,0,-.024,.045,.29,.009,'schist')
    if r.random()<.4:
     x,y=walk((p.x,p.y),vec(a+pi*.5),w*.29)
     if ROAD.contains(Point(x,y)):
      k.disc(x,y,-.061,.334,.011,'stonebeam',18)
      k.disc(x,y,-.05,.301,.006,'gutter',18)
      k.rim(x,y,-.044,.205,.018,.005,'iron',14)
   if w>7.1 and '广场'not in name:
    for i in np.arange(6.,route.length-5,6.4):
     p=route.interpolate(i);q=route.interpolate(i+2.82)
     if ROAD.boundary.distance(p)>w*.53 or ROAD.boundary.distance(q)>w*.53:continue
     if min(p.distance(Point(*j[:2]))for j in CROSSINGS)<4.:continue
     n.line((p.x,p.y),(q.x,q.y),-.065,.134,.006,'oldyellow')
  for x,y,w,a in CROSSINGS:crosswalk(n,x,y,w,a,-.064)
  for x,y,w,a in [(111.41,198,8,0),(109.26,-124.65,8,0),(216.57,61.78,6,0),(577.91,-49.721,6.9,.07),(410.38,61.57,7.43,0),(313.06,81.78,7.21,pi/2),(109.7,94,7.33,0)]:speedbump(n,x,y,w,a)
  for x,y,theta in [(407.19,28,pi*.5),(411.65,54,-pi*.5),(168.41,83.746,0),(181.335,79.67,pi),(112.389,121.67,-pi*.5),(107.8,46.336,pi*.5),(572.736,1.687,0),(164.25,155.61,0),(126.385,80.021,pi)]:arrow(n,x,y,theta,3.119,.846,-.064)
CROSSINGS=[(109.34,-58.41,7.94,0),(109.51,11.866,7.62,0),(110.,70.842,8,0),(110.22,143.97,7.76,0),(110.9,206.41,7.78,0),(120.91,81.72,7.294,pi/2),(206.94,81.69,7.491,pi/2),(229.23,81.69,7.491,pi/2),(217.445,92.47,6.32,0),(228.8,154.55,5.53,pi/2),(215.4,-10.755,6.145,0),(314.55,81.981,7.291,pi/2),(360,81.65,7.346,pi/2),(399.09,81.745,7.46,pi/2),(423.16,81.641,7.31,pi/2),(409.46,-20.773,7.251,0),(409.46,13.136,7.251,0),(409.46,70.235,7.251,0),(496.806,81.32,7.421,pi/2),(568.37,80.689,7.251,pi/2),(579.607,90.5,7.11,0),(579.36,28.211,7.11,0),(496.826,154.233,5.736,pi/2)]

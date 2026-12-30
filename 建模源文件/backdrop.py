"""Shallow city background for eye-level and oblique camera views.
Only in the third scene. First ring follows the neighbouring skyline roughly.
Beyond the first ring the silhouettes are atmospheric filler, not a street map.
"""
from siteplan import *
from gardenkit import tree
from extension import EDGE
from urban import LINKS
palette("""
urban distantWall=C5BEB4 distantGlass=697882 distantGray=A5ADB1 distantRed=A5806C distantTan=C7B598 distantCool=BCC8D1 distantDark=676C73 distantLow=8E9B81 distantGreen=697F64 distantRoad=858688 distantSky=D6E0E6 distantTrim=E1E3DA distantTile=677481 distantLight=D8D5C6 distantWater=5D8185 distantEarth=958676 distantLeaf=65804F distantDarkLeaf=516842 distantOlive=7F975A distantWheat=C2B2A8 distantRust=AC7259
""")
randx=Random(22620)
CAMPUS=union(BOARD,EDGE)
WORLD=rect(-3224,-2950,3213,2875)
TOWER=['distantWall','distantLight','distantGray','distantCool','distantTan','distantWheat']
def skygarden(g,x,y,size=1.):
 # modeled hollows of tree crowns in the distance
 m=g['远景绿化'];c=randx.choice(['distantGreen','distantLeaf','distantOlive','distantDarkLeaf'])
 m.disc(x,y,-.918,.228*size,6.22*size,'distantDark',5,.084)
 m.ball(x,y,6.3*size,4.73*size,4.562*size,4.622*size,c,6,3,.214)
def row0(g,ps,n,size=1.07,dev=1.034,real=False):
 line=LineString(ps)
 for t in centers(0,1,n):
  p=line.interpolate(t,normalized=True)
  x=p.x+randx.uniform(-dev,dev);y=p.y+randx.uniform(-dev,dev);k=size*randx.uniform(.819,1.171)
  if CAMPUS.contains(Point(x,y)):continue
  if real:tree(g,x,y,-.419,k,randx.choice(['X01','X02','X03','X13','X03','X01','X04','X05','X02']),record=False)
  else:skygarden(g,x,y,k)
def stack(g,x,y,w,d,h,style=1,detail=1,a=0,k=None):
 c=k or randx.choice(TOWER);b=g['楼体体量'];m=g['立面窗列']
 high=h>34
 ext='distantTan' if style==2 else 'distantGray' if style==1 else 'distantWheat'
 q=Frame(g,x,y,a)
 b.box(x,y,-.731,w,d,h+.731,c,a)
 if detail or high:
  b.box(x,y,h-.921,w+.588,d+.588,1.281,ext,a)
  b.box(x,y,h+.323,w-.556,d-.611,.134,'distantDark',a)
  if high:
   for t in [-.264,.264]:
    q.box('楼体体量',t*w,0,h+.292,.254*w,d*.537,h*.047,'distantTrim')
    q.box('楼体体量',t*w,0,h+.317+h*.047,.244*w,d*.519,.417,ext)
  if high and style==2:
   b.box(x,y,h-5.337,w+.344,d+.344,4.719,'distantDark',a)
   b.box(x,y,h-1.838,w+1.131,d+1.139,.459,'distantTrim',a)
  if high and style==0:
   b.box(x,y,h-2.417,w+.744,d+.847,1.176,'distantRust',a)
  if high and detail:b.box(x,y,-.421,w+.371,d+.381,6.419,'distantRed'if style==1 else'distantWheat',a)
 if not detail:return
 for i in (1,-1):
  f=q.off(0,d*i*.5,0 if i>0 else pi)
  num=max(3,round(w/(3.688 if detail>1 else 5.044)))
  for j,t in enumerate(centers(-w*.5,w*.5,num)):
   if detail>1 and j%4 in (0,1) and high:
    f.box('楼体体量',t,.411,-.443,w/num-.02,.959,h-.371,ext)
    v=.947
   else:v=.134
   f.box('立面窗列',t,v,1.446,(.428 if j%2 else .603)*w/num,.189,h-2.871,'distantGlass'if j%3 else'distantTile')
  side=q.off(w*i/2,0,-i*pi/2)
  for u in [-.243,.236]:side.box('立面窗列',u*d,.091,1.144,d*.161,.219,h-2.831,'distantGlass')
  for j in range(max(1,int(h/3.152))):
   z=j*3.152+.854
   if z+1.41>h:continue
   f.box('立面窗列',0,.169,z,w+.046,.283+(1.951 if detail>1 and high else 0),1.11,c)
   side.box('立面窗列',0,.124,z,d+.034,.221,1.111,c)
  if detail>1 and high:
   for j in lin(-.499,.499,5):
    f.box('立面窗列',j*w,.412,.071,.486,1.264,h-1.46,'distantLight')
def bridgework(g):
 m=g['南岸衔接']
 for ps,w,z,k in [
  ([(-1746,319.54),(1196,319.54)],20.012,-1.058,'canal'),
  ([(-1746,337.338),(1289,337.338)],15.421,-.237,'distantGreen'),
  ([(-1700,356.091),(1234.6,356.091)],21.744,-.223,'road'),
  ([(-1776,373.069),(1234,373.069)],11.924,-.181,'distantGreen'),
  ([(-1776,285.086),(1334.1,285.086)],27.34,-.347,'distantRoad'),
  ([(-1776,303.581),(1196,303.581)],11.014,-.41,'distantGreen')]:
  c=strip(ps,w).difference(CAMPUS)
  m.surface(c,z,k,.514,'distantRoad')
 m.box(193.061,330.083,-1.379,1687.29,1.189,1.489,'riverbank')
 m.box(193.061,330.073,.102,1687.29,1.194,.186,'stone')
 m.box(355.324,356.61,6.388,5.882,54.258,.872,'granite')
 for y in [340.187,371.547,382.488]:
  m.box(355.324,y,-.671,3.814,1.333,7.334,'stonebeam')
 for i in [-1,1]:
  m.box(355.324+2.828*i,356.688,7.24,.179,54.489,1.165,'lead')
 for j in range(44):
  z=7.26*(44-j)/44.
  m.box(355.324,383.901+j*.318,z-.31,5.211,.331,.323,'steps')
 for j in range(2):
  a=-345 if not j else 362.44;b=348.11 if not j else 938
  for y,n in [(333.432,1.276),(341.133,1.079),(373.458,1.134)]:
   row0(g,[(a,y),(b,y)],ceil((b-a)/8.171),n,1.221,True)
 for y in [347.143,351.1,354.856,358.923,363.137,366.015]:
  for x in np.arange(-373,842,8.335):
   m.box(x,y,-.217,3.691,.149,.011,'oldwhite')
 for y in [348.872,352.629,356.735,361.143,364.386]:
  for x in np.arange(-185,800,32.33):
   if randx.random()<.671:g.obj('@car',x+randx.uniform(-6.,7.743),y,-.209,0,randx.uniform(.947,1.033),'远处车辆')
def roadway(g):
 m=g['周边道路']
 # The campus western tracks and road continue into the background. Keep the original centre spacing.
 for t,ps in enumerate(LINKS):
  k=1.99 if t<2 else 1.747
  u=unit(sub(*ps));a=faceang(*ps)
  for i in [0,1]:
   p=walk(ps[0],u,((NORTH if not i else SOUTH)-ps[0][1])/u[1])
   q=walk(p,u,(-1097 if i else 1227))
   m.line(p,q,k-.902,5.193,.458,'gravel')
   for s in [-.751,.751]:
    dir=perp(u)
    m.line(walk(p,dir,s),walk(q,dir,s),k-.539,.126,.53,'rail')
 for path,w in [([(-224.63,329.5),(-391.61,1477)],23.73),([(-134.186,-196.453),(-8.421,-877.7),(64.191,-1338.71)],23.528),([(971.278,-138.812),(903.033,144.5),(852.599,341.093),(713.128,853.77)],31.269),([(971.543,-374.36),(1050.06,-1184.297)],27.337)]:
  m.surface(strip(path,w).difference(CAMPUS),-.151,'road',.492,'granite')
  for j in [-1,1]:linearP(m,LineString(path).offset_curve(w*.46*j),-.143,.113,.012,'oldwhite')
 for x,y in [(843.48,369.34),(851.72,337.48),(860.165,304.44),(871.34,268.484)]:
  m.box(x,y,-1.487,6.648,2.78,8.831,'stonebeam',.258)
 p=[(828.36,425.011),(889.647,182.211)]
 m.surface(strip(p,28.612),7.826,'road',1.242,'granite')
 for j in [-1,1]:linearP(m,LineString(p).offset_curve(j*13.87),7.326,.411,1.682,'slate')
 for x,y,w,h in [(816.569,275.41,64,41),(895.706,287.65,64,36)]:
  pts=[(x+w*cos(t),y+h*sin(t))for t in lin(0,TAU,64)]
  m.surface(strip(pts,8.136),.096,'road',.641,'granite')

def context():
 with G('S01','镜头周边 · 北二环南幅、河岸与路网',(182,346),'全景 02、09、48 与周边卫星图','仅为远景。水道、桥与铁路向外延伸，街道端头作简化处理。','背景')as g:
  g['地面'].surface(WORLD.difference(union(CAMPUS,rect(-1746,309.465,1196,329.534))),-.521,'distantLow',1.32,'distantDark')
  g['地面'].surface(WORLD.difference(CAMPUS),-1.821,'distantGreen',3.429)
  bridgework(g);roadway(g)
 with G('S02','隔河住宅与西侧城市轮廓',(58,428),'首排建筑取卫星图与校方全景轮廓','仅为漫游远景，窗列、远楼与屋顶均为概括。','背景')as g:
  for row,base in enumerate([413.493,485.132,564.73]):
   for i,x in enumerate([-70.44,-29.855,20.65,59.77,114.296,151.781,203.616]):
    if row==1 and i in (0,3,6):continue
    stack(g,x+row*3.017,base+(5.7 if i<2 else 0),33.556,16.571,randx.uniform(83.663,96.38),2,2,.017,'distantLight')
  for y in [393.4,433.265,474.912,518.715,563.19]:
   for x,w in [(299.3,76.767),(405.79,71.09),(474.781,49.827),(548.821,77.444),(630.837,69.478),(716.182,73.111)]:
    stack(g,x,y,w,12.561,randx.uniform(14.16,21.019),1,1,.012,randx.choice(['distantWheat','distantLight','distantWall']))
   row0(g,[(252,y+14),(766,y+14)],66,1.142,1.163)
  for y in [449.084,514.78]:row0(g,[(-177,y),(240.37,y)],49,1.184,2.124)
  for i in range(5):
   x=-367.76+i*11.711
   stack(g,x,159.12-i*68.506,43.335,17.232,randx.uniform(58.4,91.1),2,1,.083)
  for y in [-328,-214,-85,56,145,218]:
   stack(g,-481.368-.16*y,y,91,24,randx.uniform(17.81,41.94),1,1,.126)
  row0(g,[(-283.112,-145),(-351.24,263)],57,1.012,1.92,True)
 with G('S03','东侧邻区与北部远景',(771,9),'骑行中出现的东侧楼群与卫星屋顶','东侧医院和沿街住宅用轮廓表示，未标楼号和具体功能。','背景')as g:
  for a,b,y,h in [(672.01,723.67,-123,16.712),(729.173,785.09,-118,22.881),(803.313,899.744,-124,32.48),(673,701.131,-85.222,13.123),(734.71,769.391,-87.429,16.193),(806.314,901.298,-94,25.224),(817.78,865.24,-25.176,43.271),(673.348,713.296,92,34.147),(726.822,782.224,92.467,14.377),(803.274,827.316,95.882,53.161),(672.717,715.926,142.445,33.456),(724.19,782.462,142.333,14.083),(676.627,785.721,166.542,15.881),(677.174,801.335,218,17.896),(684.156,750.11,247.31,17.562)]:
   stack(g,(a+b)/2,y,b-a,18.082,h,1,1,.014)
  for x,y,h in [(844,35,55),(674,-53,18),(795,26,12),(780,-46,14)]:stack(g,x,y,52.073,17.577,h,2,1,pi*.5)
  g['临街'].box(755,-15.61,-.498,45.68,98.33,.449,'distantGreen')
  g['临街'].path(rectpts(755,-15.61,38.55,91.28),-.046,.163,.004,'distantTrim',True)
  g['临街'].rim(755,-15.61,-.046,7.89,.163,.004,'distantTrim')
  for x1,x2,y1,y2 in [(666.76,666.76,-132,259),(724,724,-101,70),(778.14,778.14,-107,75),(876.12,868.8,-118,114)]:
   row0(g,[(x1,y1),(x2,y2)],round((y2-y1)/6.73),1.138,1.187,True)
  for y in [-66.1,76.55,112.87,189,236,262.767]:
   row0(g,[(674.22,y),(815.38,y)],21,1.146,3.1,(y>186))
  for j in [-408,-446,-482]:
   stack(g,196,j,91.544,19.781,20.124,1,1)
   stack(g,468,j,76.931,15.673,17.21,0,1)
   for i in range(4):stack(g,618.77+i*86.411,j,44.81,16.496,randx.uniform(54.581,92.314),2,1)
   row0(g,[(-72,j+16.3),(968,j+16.3)],123,1.144,1.891)
  for x in [-21,39,117]:
   stack(g,x,-409.76,48.414,15.473,randx.uniform(15,26),0,1)
  for x in [304,371]:
   for y in [-411,-457]:g['附属水面'].box(x,y,-.626,56,37,.256,'distantWater')
  for y in [-386.,-513.941]:row0(g,[(-65.11,y),(908.417,y)],127,1.14,3.631,True)
 with G('S04','天际线 · 构图用城市剪影',(272,41),'参照航拍中远处城区的明度与层次','近校区以外为近似城市背景，不对应实际楼位。','背景')as g:
  grid=randx
  for iy,y in enumerate(np.arange(-1457,1490,144)):
   for ix,x in enumerate(np.arange(-1466,1996,155)):
    if -547<x<1077 and -575<y<687:continue
    h0=grid.choice([21,30,39,55,66,79,95,111])
    color=grid.choice(TOWER);style=grid.randint(0,2)
    for j in range(2):
     for i in range(2):
      if grid.random()<.148:continue
      h=h0*grid.uniform(.617,1.35)
      w=grid.uniform(23.01,55.9)
      E=x+i*67.39+grid.uniform(-9.93,7.37);S=y+64*j+grid.uniform(-11,10.3)
      near=abs(E-252)<1106 and abs(S-29)<889
      stack(g,E,S,w,grid.uniform(14.917,23.187),h,style,int(near),grid.uniform(-.118,.142),color)
    if (x<-437 or x>1077) and abs(y)<800:
     row0(g,[(x-39.31,y+36.14),(x+97.873,y+36.14)],13,1.56,2.17)
  for i in range(795):
   a=i*2.39996321;R=grid.uniform(1641,2412)
   x=219+R*cos(a);y=R*sin(a)
   if -1400<x<2020 and -1400<y<1551:continue
   stack(g,x,y,grid.uniform(32,81),19.73,grid.uniform(24,156),1,0)

def western():
 """Houses and embankments visible beyond the original railways."""
 with G('S05','沿铁路线 · 西北延伸',(-355,-92),'两套卫星图上的西北楼群及铁路轮廓','仅作校外拍摄背景，采用概略窗列及层高。','背景')as g:
  my=Random(24186);m=g['路网与绿带']
  def pave(ps,w,z,k):
   m.surface(strip(ps,w).difference(CAMPUS),z,k,.31,'distantDark')
  for ps,w,z,k in [
   ([(-378.1,-785),(-389,-375),(-403,-85),(-453,255)],13.37,-.31,'distantRoad'),
   ([(-228,-520),(-243,-297),(-267,-117),(-305,158),(-315,243)],8.421,-.256,'distantRoad'),
   ([(-479,-150),(-259,-150)],9.128,-.23,'distantRoad'),
   ([(-518,-274),(-238,-274)],9.372,-.232,'distantRoad'),
   ([(-509,192),(-321,192)],5.51,-.183,'distantRoad'),
   ([(-514,-405),(-180,-405)],6.278,-.175,'distantRoad'),
   ([(-211,-198),(-124,-739)],34.561,-.412,'distantGreen'),
   ([(-260,193),(-286,266)],22.619,-.014,'distantGreen'),
   ([(-455,241),(-311,250)],41.153,-.317,'distantGreen'),
   ([(-448,270),(-325,270)],6.212,-.223,'distantGreen'),
   ([(-378,303.132),(-315,303.132)],9.612,-.061,'distantGreen')]:pave(ps,w,z,k)
  for q,n,sz,dev in [
   ([(-393,-532),(-425,-88),(-445,218)],103,1.032,2.26),
   ([(-230,-514),(-257,-220),(-296,60),(-319,243)],107,1.466,2.129),
   ([(-235,-191),(-156,-732)],69,1.431,3.21),
   ([(-208,-196),(-125,-691)],61,1.052,2.726),
   ([(-186,-208),(-99,-676)],69,1.096,4.634),
   ([(-154,-211),(-78,-607)],54,1.356,1.749),
   ([(-110,-227),(-31,-683)],67,1.191,1.537),
   ([(-527,264),(-317.9,264)],29,1.277,2.361),([(-504,301),(-315,301)],31,1.193,1.711),
   ([(-549,333),(-320,333)],32,1.573,1.488),([(-526,375),(-311,375)],27,1.123,1.439)]:
   row0(g,q,n,sz,dev,q[0][0] in [-230,-235,-208,-186,-154,-110,-527,-504])
  for x,y,w,d,h,a in [(-312,-114,32.61,18.25,70.183,.162),(-302,-303,42.26,16.15,84.225,.03),(-351,-305,42.11,16.65,86.17,.025),(-294,-359,42.27,18.41,73.023,.04),(-357,-361,45.713,17.14,72.756,.032)]:
   stack(g,x,y,w,d,h,2,2,a,'distantWall')
  for j,y in enumerate([-170,-209,-255]):
   stack(g,-344+j*3,y,86.339,13.013,my.uniform(15.871,22.122),0,1,-.034,'distantTan')
   row0(g,[(-384,y+11),(-292,y+11)],11,.839,1.557)
  for j in range(6):
   x=-263+j*1.624;y=-131-j*24.04
   stack(g,x-6.327,y,19.1,11.813,my.uniform(3.336,7.871),1,1,-.05,'distantCool')
  for x,y,w,d,h in [(-344.8,97,27.431,16.883,14.01),(-359,211.79,53.57,13.738,6.03),(-388,233.66,31.581,17.158,4.661),(-168.454,-374,23.144,32.484,7.347)]:
   stack(g,x,y,w,d,h,0,1,.09,'distantLight')
  for i in range(6):
   y=-428.637-i*40.013
   for x in (-322,-266):
    stack(g,x+i*4.609,y,49.247,13.139,17.916 if i%2 else 20.66,0,1,-.043,'distantWall')
    row0(g,[(x-25+i*4.609,y+12),(x+28+i*4.609,y+11)],7,.991,.611)
  # The two rail corridors remain separate. Silhouette gantries for long-lens views.
  for hf,chains in [(True,LINKS[:2]),(False,LINKS[2:])]:
   uu=unit(sub(chains[0][1],chains[0][0]));a=atan2(uu[1],uu[0])
   for end in (0,1):
    p=mean(chains[0][end],chains[-1][end])
    p=walk(p,uu,((SOUTH if end else NORTH)-p[1])/uu[1])
    f=Frame(g,*p,a);s=1 if end else -1
    half=5.824 if hf else 8.683
    for t in range(10):
     x=s*(38.613+t*49.678)
     for sy in (-1,1):
      f.box('续接杆线',x,sy*half,.573,.292,.257,8.893,'distantDark')
     f.box('续接杆线',x,0,9.288,.437,2*half+.384,.439,'distantDark')
    for q in chains:
     v=dot(sub(q[end],p),f.v)
     f.box('续接杆线',s*282,v,7.401 if hf else 7.339,564,.057,.055,'distantDark')
    f.box('远处挡墙',s*298.3,0,-.581,596.47,2*half+1.371,1.742 if hf else 1.394,'distantGray')
    for sg in [-1,1]:
     f.box('远处挡墙',s*258.76,sg*(half+.581),1.113,517.51,.489,.732 if hf else .38,'distantTrim')
  for j in range(16):
   x=-336-j*27.119
   for y in (285.384,292.1):
    m.box(x,y,-.337,5.91,.193,.011,'oldwhite')

"""Reviewed against STDU's public panoramas and the walking video."""
from building import *
def gate():
 with G('A01','南门 · 北二环东路 17 号',(169,257),'校方 VR 02、09｜骑行 00′15″','两翼石材门廊、红褐色内柱、石质校名额枋；题字基于原西门工程。') as g:
  t=Frame(g,169,257)
  t.footprint(0,0,42,9.8)
  for s in (-1,1):
   u=s*17.62
   t.box('body',u,0,-.068,5.84,10.5,7.538,'gateSide')
   t.box('wall',u,0,-.035,6.06,10.7,.545,'granite')
   for j in lin(-2.87,2.87,5):t.box('wall',u+j,5.264,.48,.025,.057,6.87,'stone')
   for j in lin(.56,7.17,9):
    t.box('wall',u,5.263,j,5.88,.052,.024,'stone')
    t.box('wall',u+s*2.94,0,j,.063,10.468,.024,'stone')
   t.box('roof',u,0,7.45,6.28,10.85,.28,'cap')
   t.box('roof',u,0,7.72,5.73,10.1,.045,'felt')
   t.box('wall',s*20.74,0,-.048,.45,11,7.848,'marble')
   # Recessed glazed bays and pedestrian lanes.
   t.box('body',s*13.17,.0,.018,3.01,8.65,5.89,'emerald')
   for dy,ang in [(4.345,0),(-4.345,pi)]:
    q=t.off(s*13.17,dy,ang)
    q.box('wall',0,.04,.0,3.05,.22,.59,'feldspar')
    for i in range(2):band(q,0,.59+i*2.49,3.04,2.389,3,'mint','inox',.04,.37,'mint')
   q=t.off(s*11.651,0,s*pi/2)
   band(q,0,.47,8.66,5.05,7,'mint','inox',0,.57,'mint2')
   for v in (-3.74,3.74):
    t.box('body',s*8.49,v,-.02,1.97,1.89,7.884,'gateSide')
    t.box('wall',s*8.49,v,0,2.03,1.98,.29,'basalt')
    for i in range(1,8):t.box('wall',s*8.49,v,.26+i*.933,1.995,1.916,.018,'stone')
    t.box('roof',s*8.49,v,7.848,2.1,1.99,.154,'cap')
    t.box('body',s*4.85,v-.55,-.006,1.216,1.33,5.995,'portRed')
    t.box('wall',s*4.85,v-.55,.07,1.228,1.35,.315,'mosaic')
    for i in range(1,8):t.box('wall',s*4.85,v-.55,.65*i,1.234,1.36,.019,'vermilion')
   t.box('body',s*4.85,-1.7,4.21,1.19,7.84,.708,'portRed')
   for x in (6.15,7.21,9.86,11.04):
    t.box('door',s*x,1.847,0,.34,1.69,1.027,'inox')
    t.box('door',s*x,1.847,1.02,.332,1.68,.081,'gun')
    t.box('door',s*x,2.532,1.109,.173,.148,.034,'greenframe')
   # Signs in and ahead of the opening.
   for v in (3.64,6.78):
    t.disc('extra',s*4.058,v,0,.113,.93,'yellow',12)
    for j in (.11,.45,.744):t.disc('extra',s*4.058,v,j,.12,.114,'black',12)
   # The division signs, controls, traffic barriers and plaques are in southgate.py.
  # horizontal enclosure, full soffit and four-sided stone fascia
  t.box('body',0,0,5.634,39.38,9.28,.54,'porcelain')
  t.box('roof',0,0,6.154,39.311,9.221,.251,'felt')
  for v in (-4.4,4.438):
   t.box('body',0,v,5.62,31.4,.759,1.432,'gateSide')
   t.box('wall',0,v,6.968,31.55,.86,.147,'cap')
   t.box('wall',0,v,5.616,16.91,1.225,1.991,'gateGrid')
   t.box('wall',0,v,7.594,17.075,1.31,.099,'cap')
   for u in lin(-7.3,7.3,12):
    t.box('wall',u,v,5.64,.017,1.24,1.95,'stone')
   t.box('wall',0,v,6.635,16.8,1.253,.02,'stone')
  t.text('石家庄铁道大学',0,5.101,6.596,13.781,1.453,'redGlaze','sealname',.113)
  # The inner lintel has plain stone on the north face (scene 10b).
  for u in (-11,-6,-2,2,6,11):
   for v in (-2.06,2.06):t.disc('door',u,v,5.59,.24,.047,'lamp',12)
  t.box('door',0,-2.63,4.34,10.66,1.1,.904,'portRed')
  for u in (-4.86,4.86):t.box('door',u,0,4.565,1.23,7.255,1.26,'portRed')
  # Drive apron is on grade with the school plaza. North Ring footway
  # sits 16 cm lower so the threshold has a shallow vehicle ramp.
  t.box('车行门道铺地',0,1.154,-.141,8.291,18.211,.16,'roadcamp')
  left=-4.1455;right=4.1455
  g['车行门道铺地'].tube([[t.p(x,y,z)for y,z in [(10.256,-.243),(12.786,-.243),(12.786,-.13),(10.256,.019)]]for x in (left,right)],'roadcamp')
  for s in (-1,1):
   t.box('roof',s*8.49,0,6.4,.42,7.78,.57,'cap')
   for dx in (-.68,.68):t.box('solar',s*13.18+dx,-2.894,6.373,.211,.21,.108,'edge')
   solar(t,s*13.18,-1.95,6.44,2.1,2.14,1)
   # bike separation hoops with actual gaps and rubber strips
   for y in lin(4.14,10.18,9):
    u=s*4.421
    for yy in [y-.287,y+.287]:t.disc('rails',u,yy,.02,.029,.523,'alu',7)
    for j in range(8):
     a=j*pi/8;b=(j+1)*pi/8
     t.rod('rails',(u,y+cos(a)*.287,.54+sin(a)*.22),(u,y+cos(b)*.287,.54+sin(b)*.22),.027,'alu',6)
   for j,x in enumerate(centers(-4.24,4.24,20)):
    if s==1:t.box('mark',x,10.67,-.023,.418,.378,.103,'yellow' if j%2 else 'gun')
   # Split turn arrow and reading zone are aligned with the lane centre in southgate.py.
  for u in (-.096,.096):t.box('mark',u,4.282,.018,.092,11.946,.009,'safety')
def lecture():
 with G('A02','第一教学楼 · 双内院',(169,180),'VR 02、05、10｜骑行 00′21″｜考场平面图','南北双排，中央连楼和两端相接，双天井敞开。折面窗下墙与入口雨篷。')as g:
  s=3.99;n=5;b=.825;z=s*n+b
  fs,h=wing(g,169,192.7,85.4,12.85,n,s,b,'lecture','beige',front='',bays=15,sides='EW',endstyle='old',air=0,shade='lightroof',hp=.97)
  for x in [153.7,184.3]:facade(Frame(g,x,186.275,pi,21.6),n,s,b,'lab','beige',6,air=.23)
  fn,h=wing(g,169,166.37,60,10.94,n,s,b,'lab','porcelain',front='N',bays=13,sides='EW',air=.12,hp=.91,shade='lightroof')
  for x,w in [(139.7,7.65),(169,8.86),(198.3,7.65)]:
   fs0,_=wing(g,x,179.04,w,14.66,n,s,b,'old','beige',front='',sides='EW',air=.17,shade='lightroof',hp=.64,height=z-.068,sourceZ=.032)
  for x in [153.7,184.3]:facade(Frame(g,x,171.84,0,21.6),n,s,b,'broad','beige',5,air=.09)
  for x in (140.,198.):
   g['body'].box(x,165.41,.0,15.84,11.08,z+.13,'porcelain')
   roof_flat(Frame(g,x,165.41),15.84,11.08,z+.13,'lightroof','porcelain',.45)
   g.occupy(rectpts(x,165.41,15.84,11.08))
  # Rear faces of intersecting side blocks replace flush overlaps
  # Detailed front and public steps are supplied by scholars.lecture_front.
  for x in (139.7,198.3):
   for i in range(6):g['wall'].box(x,159.76,b+i*s-.14,15.84,.31,.125,'cap')
  plant(Frame(g,169,164),0,0,z+.17,13.8,6.53,2.214,'warm')
  plant(Frame(g,169,192.7),0,0,z+.17,7.61,5.452,2.856,'warm')
  for x in (-37,-34,32,35):cooler(Frame(g,169,192.7),x,-2.18,z+.13)
  for x in (133,205):
   g['plant'].disc(x,195,z+.098,.129,.163,'lead',12)
   g['plant'].rod((x,195,z+.19),(x,195,z+3.67),.031,'inox',6)
  g['plant'].line((135,191),(203,191),z+.19,.145,.155,'inox')
  g['plant'].line((135,191.281),(203,191.281),z+.19,.11,.14,'alu')
  for x in (153.7,184.3):
   g['floor'].box(x,179.1,.021,21.09,14.5,.061,'graypav')
   for xx in (-5.3,5.3):
    g['green'].disc(x+xx,179,.08,1.57,.136,'hedge',14)
    g.obj('@tree',x+xx,179,.22,rand.random()*TAU,1.03)
def teaching():
 with G('A03','第二教学楼',(56.1,165.8),'VR 12｜骑行 00′33″｜校方本部航拍','粉色五层长楼，石质入口、侧山墙与东侧连通车道。')as g:
  fs,z=wing(g,56,165.35,74.4,14.06,5,3.82,.5,'ochre','pink',bays=20,endbays=2,air=.12,skip={'S':lambda j,i,x:i==0 and abs(x)<5},hp=.72)
  entry(fs['S'],0,10.98,.58,2.974,'第二教学楼',h=3.03,frame='corn',face='linen',col='round',doorW=4.8,letter='bronzeStone')
  west=fs['W']
  west.disc('door',0,0,.0,4.228,.583,'steps',40)
  for j in range(4):west.disc('door',0,0,.145*j,5.264-j*.333,.151,'steps',40)
  west.disc('body',0,-1.864,.568,4.134,3.386,'pink',40)
  west.disc('door',0,-1.749,3.926,4.615,.773,'linen',40)
  west.disc('door',0,-1.739,4.683,4.667,.099,'granite',40)
  doors(west,3.141,.609,2.814,2.298,1,'deep')
  west.footprint(0,2.527,10.537,5.467)
  for u in (-10,10):fs['S'].box('wall',u,.09,.59,.331,.264,z-.45,'cream')
  plant(Frame(g,54,165),0,.0,z+.12,6.9,4.9,2.032,'pink')
  for x in (22.,90.):g['wall'].box(x,165.31,z-.44,.42,14.61,.635,'cream')
 with G('A04','第三教学楼 · 影像所示旧楼',(34.5,130.2),'骑行 01′24″｜2020 考场图｜卫星轮廓','保留骑行影像的凹凸立面。现代轨道交通实验楼为规划，未作为建成楼替换。')as g:
  q,h=wing(g,35.65,130.5,21.34,39,3,3.85,.52,'old','slate',front='SN',sides='',bays=5,shade='asphalt',air=.06)
  for sig in [1,-1]:
   for i,y in enumerate([117.68,140.98]):
    side='E' if sig>0 else 'W';x=35.65+sig*12.02
    f,h=wing(g,x,y,6.67,11.34,3,3.85,.52,'plain','slate',front='SN',sides=side,endbays=3,bays=1,air=0,hp=.72)
    for t in (-5.61,-1.87,1.87,5.61):f[side].box('wall',t,.145,.21,.326,.41,h-.1,'pale')
   f=Frame(g,35.65+sig*10.67,129.33,-sig*pi/2,11.9)
   facade(f,3,3.85,.52,'old','slate',3,air=0,skip=lambda j,i,t:i==0 and j==1)
   entry(f,0,5.27,.49,2.29,'第三教学楼' if sig<0 else '',h=2.93,signH=.52,frame='pale',col='square')
 with G('A05','第四教学楼 · 传统坡顶院落',(274,182.4),'VR 32、05、06｜屋顶航拍','浅色三层墙体、深色竖窗与暖褐坡屋顶。') as g:
  historic(g,273.89,179.5,77.5,31.6,3,0,'第四教学楼','cream','cocoa')
 with G('B01','第五教学楼 · 北院',(271,52),'VR 01、05｜校方主页庭院照｜骑行 04′45″','三层合院、北向花园、红星山墙与灰瓦屋面。') as g:
  historic(g,271,57.7,78.4,30.3,3,pi,'第五教学楼','porcelain','tile')
def historic(g,x,y,w,d,n,a,name,wall,roof):
 # A shallow three-sided composition with raised end pavilions.
 f=Frame(g,x,y,a,w);b=.482;h=3.875;z=b+n*h
 mw=w-31.96
 q,H=wing(g,x,y,mw,13.68,n,h,b,'classic',wall,a,'SN','',bays=12,roof='hip',shade=roof,hp=3.53,skip={'S':lambda j,i,t:abs(t)<1.9,'N':lambda j,i,t:abs(t)<1.9},air=.24)
 for s in (-1,1):
  c=f.off(s*(w/2-7.99),d/2-6.84)
  ff,_=wing(g,c.x,c.y,15.98,d,n,h,b,'classic',wall,a,'SN','E' if s>0 else 'W',bays=4,endbays=8,endstyle='classic',roof='hip',shade=roof,hp=4.24,air=.224)
  inside=c.off(-s*7.99,d/2-(d-13.68)/2,s*pi/2,d-13.68)
  facade(inside,n,h,b,'classic',wall,4,pad=1.2,air=.29)
  for t in (-1,1):c.box('wall',t*7.79,0,z-.49,.391,d+.38,.26,'greenframe')
 for r in ('N','S'):
  side=q[r]
  for t in lin(-mw/2,mw/2,13):side.box('wall',t,.114,b,.178,.281,z-.5,'cap')
  entry(side,0,5.852,b,1.684,name if r=='N' else '',h=2.84,col='square',frame=wall,face=wall,letter='bronzeStone',signH=.43,doorW=3.54)
  for i in range(1,3):window(side,0,b+i*h+.76,1.82,2.46,'deep','iron',2,sill=True)
  star(side,0,z-.55,.494,.392)
  side.box('wall',0,.025,z-.164,mw,.167,.181,'greenframe')

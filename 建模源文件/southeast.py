"""Chunhui, Kaiyuan, the materials centre, assembly hall and the southern guest rooms."""
from building import *
palette("""
stucco chunhui=E9D0C4 chBand=EAD6CA chShadow=CCA99E
stone chBase=877A68 kaiGray=86878B
glass chGlass=477657 chGlassB=64876A chGlassC=396244
""")
def chunhui():
 x=496.821;y=173.62;H=3.576;N=13;b=1.413;top=b+N*H;h=3*H+b
 W=98.27;d=16.74
 with G('D01','春晖楼 · 连体楼与架空门厅',(x,y),'VR 07、08、54｜泽园南端实景｜两套影像高差校正','十三道窗带、三层高过街门洞、绿色横窗、两侧弧形退台与花岗石基座。')as g:
  center=Frame(g,x,y)
  q=Frame(g,x,y+d/2);r=Frame(g,x,y-d/2,pi)
  for s in (-1,1):
   w2=W*.5-11.331;cx=s*(11.331+w2*.5)
   center.box('body',cx,0,-.056,w2,d,top+.045,'springPink')
   center.box('wall',cx,0,.0,w2+.058,d+.113,H+b-.25,'chBase')
   center.footprint(cx,0,w2,d)
   roof_flat(center.off(cx),w2,d,top,'felt','chunhui',.969)
   # South facade and stoops are made by eastgate.spring_front.
   # End elevation and windowless stone pier
   side=Frame(g,x+s*(W/2),y,-s*pi/2,d)
   side.box('wall',0,.062,top-.344,16.756,.147,1.55,'chunhui')
   side.box('wall',s*6.537,.218,.0,3.823,.457,top+.59,'chBand')
   for t in [-6.91,1.911]:
    side.disc('air',t,.138,.0,.092,top+.653,'edge',7)
   for i in range(13):
    for t in [-4.637,-.916]:
     window(side,s*t,b+i*H+1.149,1.754,1.417,'mint','alu',2,'cap',False,transom=0,detail=0)
   # North elevation (from the memorial grove)
   for u in [14.598,20.51,24.158,27.79,31.385,34.991,38.681,42.319]:
    for i in range(13):
     v=.127 if u<18 else 0
     if not i and 21<u<36:continue
     window(r,u*s,b+H*i+1.042,2.255 if u<18 else 2.02,1.456,'mint','alu',3,'cap',False,v,0,0)
     if i>0 and (u in [20.51,24.158,34.991,38.681]) and rand.random()<.85:
      for t in (-.297,.297):r.box('air',(u+.845)*s+t,v+.196,b+i*H+.016,.054,.458,.064,'lead')
      ac(r,(u+.845)*s,b+i*H+.073,s,v,True)
   r.box('wall',s*15.196,.026,-.011,7.824,.267,top+1.831,'chunhui')
   for t in [22.331,36.812]:r.disc('air',s*t,.248,.59,.071,top-.156,'chShadow',7)
   entry(r,s*28.582,12.554,.877,2.12,'',h=3.087,frame='sand',face='chBand',doorW=7.915)
   r.box('wall',s*37.516,.255,top-3.731,14.399,.548,.471,'chBand')
   r.box('wall',s*45.711,.291,.007,4.777,.647,top+.404,'chBand')
   # Roof penthouse and maintenance deck.
   plant(center,s*22.115,-3.447,top+.137,6.812,6.042,3.141,'chBand')
   for xx in (26.325,29.247):
    for t in (-.556,.556):center.box('plant',s*xx+t,-3.465,top+.108,.163,1.114,.084,'lead')
    cooler(center,s*xx,-3.465,top+.179,'alu',.98)
   finial(center,29.72*s,-5.567,top+.09,4.24)

  # Ten-storey bridge with an open three-storey public passage beneath
  center.box('body',0,0,h,22.664,d,top-h,'springPink')
  roof_flat(center,22.638,d-.026,top+.021,'asphalt','chBand',1.346)
  for s in (-1,1):
   for i in range(3,13):
    z=b+H*i
    for u in (4.47,8.381):
     window(r,s*u,z+1.012,2.258,1.457,'mint','alu',3,'cap',False,.052,0)
     r.box('frame',s*u,.019,z+.961,2.34,.161,.111,'cap')
     if rand.random()<.994:
      for t in (-.297,.297):r.box('air',s*u+t,.265,z+.124,.052,.605,.069,'lead')
      ac(r,s*u,z+.182,s,.116,True)
   r.disc('air',s*6.498,.162,h,.071,top-h+.264,'edge',7)
  for i in range(3,11):window(r,0,b+H*i+.996,2.728,1.695,'mint','alu',3,'cap',False,.01,0)
  glasswall(r,4.679,b+11*H+.25,H*2-.44,4,4,'mint')
  for t in (-5.35,5.35):plant(center,t,-3.033,top+.123,6.016,4.722,1.973,'chBand')

def kaiyuan():
 with G('D02','开元楼 · 灰砖红星',(496.78,237.4),'VR 08、55｜卫星轮廓','长坡屋面、红星山花、绿檐、廊柱与门上题字。')as g:
  x=496.782;y=236.61;H=3.999;b=1.003
  center=Frame(g,x,y);w=83.495;d=14.862
  fs,T=wing(g,x,y,w,d,2,H,b,'classic','brickLiner',front='N',sides='WE',bays=22,endbays=4,pad=1.534,endstyle='classic',roof='hip',shade='tile',hp=3.875,skip={s:lambda j,i,t:abs(t)<7.67 for s in 'SN'},air=.241,plinth='granite')
  p=Frame(g,x,y,pi)
  p.box('body',0,0,-.018,14.494,19.548,T+.413,'brickLiner')
  p.footprint(0,0,14.49,19.587)
  for i in (-1,1):
   f=fs['N' if i==1 else 'S']
   for t in (lin(-w/2+1.296,w/2-1.297,23) if i==1 else ()):
    if abs(t)<8.118:continue
    for u in lin(-.753,.753,6):f.box('frame',t+u,.158,b+.78,.028,.041,2.904,'iron')
   f.box('wall',0,.267,T-.634,w+1.073,.673,.259,'greenframe')
   f.box('wall',0,.472,T-.723,w+1.257,.53,.095,'tan')
   for q in (b+.553,b+H-.309,b+H+.632,T-.937):f.box('wall',0,.153,q,w+.31,.312,.167,'edge')
  # Cross-gable spans the whole entrance. Modelled soffits extend beyond the face.
  g['body'].tube([[p.p(u,v,z)for u,z in [(-7.247,T+.377),(0,T+3.883),(7.247,T+.377)]]for v in [-9.745,9.745]],'brickLiner')
  z0=T+.401;zt=T+4.019
  for s in (-1,1):
   u=8.004*s
   g['roof'].tube([[(x+xx,y+yy,t+off)for xx,yy,t in [(0,-10.763,zt),(8.127,-10.763,z0-.26),(8.127,10.763,z0-.26),(0,10.763,zt)]]for off in (-.21,.087)],'tile') if s>0 else g['roof'].tube([[(x+xx,y+yy,t+off)for xx,yy,t in [(-8.127,-10.763,z0-.26),(0,-10.763,zt),(0,10.763,zt),(-8.127,10.763,z0-.26)]]for off in (-.21,.087)],'tile')
   for v in (-10.761,10.761):
    p.rod('roof',(0,v,zt-.169),(8.146*s,v,z0-.407),.227,'greenframe',6)
    p.rod('roof',(0,v,zt+.078),(8.146*s,v,z0-.156),.135,'alu',7)
   for t in lin(.07,.946,15):p.box('roof',u*t,0,zt+(z0-.317-zt)*t+.086,.063,21.533,.052,'edge')
  p.rod('roof',(0,-10.924,zt+.049),(0,10.924,zt+.049),.188,'ridges',7)
  for a in (pi,):
   q=Frame(g,x,y,a).off(0,9.767)
   for u in (-4.839,-1.684,1.684,4.839):window(q,u,T-3.676,1.525,2.548,'deep','iron',2,sill=False)
   for u in (-5.961,5.961):window(q,u,b+.798,1.296,2.396,'deep','iron',2,sill=False)
   entry(q,0,10.733,b,3.766,'',h=3.742,frame='stone',face='porcelain',col='square',doorW=4.24)
   for s in [-1,1]:
    q.box('door',4.845*s,3.175,b+.007,.928,.959,3.827,'stone')
    for j in range(6):q.box('door',4.845*s,3.175,b+.558*j+.019,.947,.981,.037,'jamb')
   q.box('sign',0,3.92,4.944,10.933,.187,1.087,'basalt')
   q.box('door',0,3.964,6.012,11.147,.38,.176,'pale')
   q.box('door',0,3.964,4.758,11.147,.38,.224,'pale')
   star(q,0,T+1.267,.968,.183,'faceRed')
  # The south gable, star, masonry and lettering are rebuilt by eastgate.kaiyuan_front.

def materials_centre():
 with G('D03','第五实验楼 · 材料试验中心',(312.475,116.733),'VR 05、06、30、33｜骑行导览图｜卫星外廓','朝向翠园的折线翼楼，中心蓝色玻璃竖井、西侧红色入口墙、弧形挑檐与斜撑。')as g:
  B=.348;H=3.968;N=6;z=B+H*N
  for sig in (-1,1):
   p0=(307.91,116.691+sig*2.848);p1=(302.641,116.691+sig*23.932)
   q=edge(g,p0,p1) if sig==1 else edge(g,p1,p0)
   # Wing centre from surveyed inner corner
   c=q.off(0,-6.228)
   f,T=wing(g,c.x,c.y,c.L,12.514,N,H,B,'broad','porcelain',q.a,'N','',bays=5,air=.161,glass='blue',hp=.836,shade='felt')
   front=f['S']
   coursing(front,.223,z+.34,pitch=1.241,rh=.532,k='shade',thick=.013)
   for j in range(N):
    ht=B+j*H+1.171
    for i,u in enumerate(centers(-q.L/2+.669,q.L/2-.669,3)):
     band(front,u,ht,q.L/3-.837,1.928,6,'blue','alu',.091,.807)
     front.box('wall',u,.224,ht-.133,q.L/3-.679,.478,.167,'limestone')
     if (i+2*j)%5==0:ac(front,u+.716,ht+.423*H+.346,1)
     if rand.random()<.376:ac(front,u-.933,ht-.991,-1)
   for t in lin(-q.L*.5+.469,q.L*.5-.469,4):front.box('wall',t,.149,.0,.413,.358,z+.893,'cap')
   # End slit set behind a pair of curved vertical cheeks
   q=q.off(sig*(q.L*.5-.113),-1.397)
   q.disc('body',0,0,-.038,2.042,z+1.291,'porcelain',32)
   for u in (-.91,.91):
    q.disc('wall',u,.727,-.047,1.274,z+1.806,'porcelain',24)
   glasswall(q.off(0,2.031),.781,B+1.374,z-1.643,1,12,'blue',tone='blue',frame='alu')
   q.disc('roof',0,.062,z+1.264,1.786,.098,'felt',32)
   q.footprint(0,0,4.13,4.203)
   ff=f['E' if sig==1 else 'W']
   facade(ff,N,H,B,'old','porcelain',3,air=.15,glass='blue')
   if sig==1:plant(c,.26,-.68,z+.136,7.186,5.813,2.423,'porcelain')
   else:
    for t in [-4.25,2.46]:
     g['plant'].disc(*c.at(t,1.341),z+.37,.98,2.087,'alu',15)
     for j in range(6):g['plant'].rim(*c.at(t,1.341),z+.423+.349*j,1.013,.115,.098,'lead',15)
     for u in [-.641,.641]:c.box('plant',t+u,1.341,z+.068,.176,1.411,.519,'lead')
   # Common stair and recessed landings between the two laboratory faces
   r=f['N']
   for j in range(1,6):
    u=sig*.62;vz=B+j*H
    r.disc('floor',u,1.542,vz,1.728,.164,'pale',18)
    pp=[(u+cos(theta)*1.692,1.542+sin(theta)*1.692) for theta in lin(0,pi,12)]
    for a,bb in pairs(pp,False):
     r.rod('rails',(*a,vz+.99),(*bb,vz+.99),.074,'rust',6)
     r.rod('rails',(*a,vz+.04),(*a,vz+1.032),.045,'rust',6)
  # The blue curtain-wall riser just behind the two-storey porch
  q=Frame(g,307.131,116.691,pi/2)
  q.box('body',0,-7.318,-.117,6.396,14.87,z+.31,'porcelain')
  q.footprint(0,-7.318,6.4,14.878)
  glasswall(q,5.961,.48,z-.441,6,14,'blue',v=.31,frame='alu')
  q.box('roof',0,-7.341,z+.172,6.877,15.112,.257,'edge')
  for a in [-1,1]:
   q.box('wall',3.249*a,.243,.138,.47,1.332,z+.582,'porcelain')
   finial(q,3.173*a,-7.026,z+.228,4.442,'inox')
  entrance=q.off(0,3.457)
  entrance.box('body',0,-2.153,-.049,12.534,4.422,8.617,'vermilion')
  entrance.footprint(0,-2.037,12.538,4.685)
  coursing(entrance,.05,8.432,12.44,.457,.418,.061,'salmon',.014)
  for t in [-4.72,-1.711,1.704,4.721]:window(entrance,t,5.546,1.467,1.88,'blue','alu',2,'cap',False,.163)
  doors(entrance,3.722,B,3.072,.449,2,'mint','brass')
  entrance.box('door',0,2.193,-.027,10.06,4.614,.391,'walk')
  stairs(entrance,7.21,4.468,B,3,k='steps',stringer=None)
  entrance.footprint(0,2.268,10.428,4.674)
  curve=[(x,4.405+.742*(1-(x/4.712)**2))for x in lin(-4.712,4.712,19)]
  entrance.poly('door',curve+[(4.712,.065),(-4.712,.065)],3.882,.738,'porcelain')
  for p in curve:entrance.box('door',p[0],p[1],3.909,.023,.032,.668,'silver')
  for sig in (-1,1):
   for v in [1.333,3.635]:entrance.rod('door',(5.218*sig,v,.316),(3.667*sig,v,3.935),.36,'amber',5)
   entrance.box('door',sig*3.681,4.267,.287,2.118,1.696,.656,'stone')
   g['bush'].ball(*entrance.at(3.681*sig,4.267),1.898,1.316,1.19,1.339,'hedge',14,8,.109)
  entrance.text('材料试验中心',0,5.227,5.164,7.284,.945,'brass','kai',.106)
  for u in lin(-3.037,3.037,6):entrance.disc('metal',u,5.218,4.443,.032,.453,'brass',7)
  for u in (-2,0,2):entrance.disc('lamp',u,3.22,3.842,.244,.06,'lamp',14)
 with G('D04','第一实验楼与附属用房',(327.596,118.023),'VR 06、34｜东侧通道航拍','第一实验楼标牌及附楼按实景位置近似，后院连接关系为推定。')as g:
  fs,h=wing(g,327.851,117.868,26.041,11.852,3,4.212,.459,'tiny','porcelain',pi/2,'N','EW',bays=7,endbays=3,air=.096,glass='old',skip={'N':lambda j,i,t:i==1 and abs(t)<6.5})
  f=fs['N']
  f.text('第一实验楼',0,.256,7.009,8.36,1.017,'red','kai')
  f.text('阶梯教室',1.133,.257,5.697,5.83,.739,'navy','kai')
  plant(Frame(g,327.771,118.892),0,0,h+.14,6.261,9.324,2.852,'silver')
  for s in (-1,1):
   x=326.881;s0=116.87+s*21.418
   fs,h=wing(g,x,s0,11.673,11.443,3,3.467,.384,'old','warm',front='S' if s==1 else 'N',sides='E',air=.08)
   # Rounded spiral service stair on the east
   c=Frame(g,332.53,s0)
   c.disc('body',0,0,-.034,2.914,h+.876,'stone',26)
   c.disc('roof',0,0,h+.817,2.826,.131,'felt',26)
   for j in range(3):
    for t in lin(-1.025,.793,6):window(c.off(0,0,-pi/2+t).off(0,2.89),0,.72+j*3.467,.782,1.338,'window','lead',1,sill=False)
   c.footprint(0,0,5.832,5.84)

def auditorium():
 with G('D05','大礼堂 · 职工活动中心',(383.854,117.973),'VR 01、06、35｜卫星轮廓','高低两段舞台屋盖，大跨礼堂、东侧圆角长窗和悬挑门厅。')as g:
  # Stage house and auditorium, changing vertical scale and service doors
  for x,y,w,d,h,i in [(356.37,116.648,13.227,27.95,17.743,0),(381.383,116.688,36.856,27.534,13.291,1)]:
   f=Frame(g,x,y)
   f.box('body',0,0,-.064,w,d,h+.053,'porcelain')
   f.footprint(0,0,w,d)
   f.box('wall',0,0,-.03,w+.16,d+.156,1.509,'granite')
   roof_flat(f,w,d,h,'asphalt','edge',.331,.28,False)
   for u in lin(-w/2+.642,w/2-.687,round(w/.93)):f.box('roof',u,0,h+.129,.058,d-.694,.034,'edge')
   for sig in (-1,1):
    q=f.off(0,sig*d/2,0 if sig>0 else pi,w)
    for t in lin(-w/2+.31,w/2-.31,9 if i else 4):
     q.box('wall',t,.294,.763,.416,.694,h-.514,'pale')
    for t in centers(-w/2+.39,w/2-.39,8 if i else 3):
     window(q,t,h-3.068,1.33,.933,'old','alu',2,sill=True,detail=1)
     if i:window(q,t,1.992,1.494,2.591,'deep','iron',2,sill=False)
    if i:
     for t in [-9.161,9.072]:
      doors(q.off(t),2.6,.477,2.793,.066,1,'deep')
      q.box('door',t,.731,3.262,3.7,1.642,.27,'edge')
      stairs(q.off(t),3.491,.145,.448,3,stringer=None)
    q.box('wall',0,.299,h-1.098,w+.15,.68,.393,'pale')
   if not i:
    for t in (-8.991,9.077):
     f.disc('plant',.53,t,h+.138,.625,1.477,'lead',18)
     f.disc('plant',.53,t,h+1.595,.71,.098,'rust',18)
    wing(g,347.203,118.317,4.988,34.089,2,4.129,.373,'old','city',front='SN',sides='W',endstyle='tiny',air=.012,shade='felt')
  # Foyer. Deep landing wraps around the southern end.
  q=Frame(g,407.82,117.32,-pi/2)
  q.box('body',0,-4.053,-.099,35.939,8.172,6.486,'porcelain')
  q.footprint(0,-4.053,36.005,8.191)
  q.box('door',0,1.955,-.044,36.637,4.313,1.614,'steps')
  stairs(q,36.71,4.098,1.553,10,.336,0,stringer=None)
  q.footprint(0,2.081,36.537,4.586)
  for u in [-13.815,-9.647,-5.294,-1.693,1.693,5.294,9.647,13.815]:
   q.disc('door',u,3.071,1.508,.443,4.741,'porcelain',28)
   q.disc('door',u,3.071,1.516,.481,.173,'granite',22)
  for u in (-13.538,-9.331,9.331,13.538):
   window(q,u,2.311,2.606,3.143,'deep','iron',3,sill=False)
  for u in (-4.112,0,4.112):
   doors(q.off(u),3.911,1.591,3.856,.146,2,'deep')
  # Quarter circles resolved into mullion bays and individually glazed facets.
  rad=4.677;half=18.04;r0=half-rad;v0=.226
  pts=arc(-r0,v0,rad,9,pi,pi/2,False)
  pts.extend([(-5.616,4.907),(-5.235,5.518),(-3.027,5.518),(-2.583,6.105),(2.583,6.105),(3.027,5.518),(5.235,5.518),(5.616,4.907)])
  pts.extend(arc(r0,v0,rad,9,pi/2,0,False))
  p=pts+[(half,-8.453),(-half,-8.453)]
  for t,h,shade in [(6.058,2.167,'porcelain'),(8.205,3.256,'slate'),(11.383,2.258,'porcelain'),(13.59,.249,'limestone')]:
   q.poly('body',p,t,h,shade)
  q.poly('roof',[(x*.963,y-.23)for x,y in p],13.845,.104,'felt')
  for a,b in pairs(pts,False):
   s=edge(g,q.at(*a),q.at(*b))
   glasswall(s,s.L,8.186,3.286,max(1,round(s.L/1.449)),3,'blue','blue2',.004,'alu',.069,.071)
  for s in (-1,1):
   f=q.off(s*half,-4.073,-s*pi*.5,L=8.366)
   for u in [-2.67,0,2.67]:window(f,u,8.368,1.632,2.113,'deep','alu',2,'cap',False)
   f.box('wall',0,.116,6.654,8.212,.294,1.098,'porcelain')
   f.text('职工活动中心',0,.291,7.079,6.331,.781,'brass','kai')
   f.box('door',0,1.153,-.057,8.578,2.541,1.609,'steps')
   stairs(f,8.581,2.386,1.559,10,stringer=None)
   doors(f,4.912,1.586,3.772,.143,2,'deep')
  for x in (-3.31,3.31):q.box('roof',x,-3.511,13.948,6.132,4.871,.243,'zinc')
  for t in lin(-8.08,8.08,6):q.disc('lamp',t,2.253,5.991,.171,.079,'lamp',10)

def international():
 with G('D06','学生第三栋宿舍 · 3 号公寓',(350.671,184.67),'校本部平面图｜VR 01、06、31、34｜建筑屋顶轮廓','第四教学楼与 2 号公寓之间的 3 号公寓。北侧低楼为学生第三栋宿舍，弧形楼入口保留“留学生公寓”题字。')as g:
  f,h=wing(g,334.237,174.561,28.032,11.273,3,3.648,.394,'classic','lemon',front='SN',sides='W',bays=7,endbays=2,air=.394,skip={'N':lambda j,i,t:i==0 and abs(t)<3.389})
  entry(f['N'],0,6.533,.492,2.359,'学生第三栋宿舍',h=2.798,signH=.642,face='shell',letter='red',frame='porcelain',doorW=4.32)
  solar(Frame(g,334.224,174.556),0,0,h+.153,25.111,8.377,3)
  wing(g,352.372,173.763,8.431,12.862,3,3.65,.417,'tiny','lemon',front='SN',sides='E',bays=3,endbays=2,air=.2,hp=.57)
  # South accommodation, stacked curved sun rooms aligned to a round entrance
  f,h=wing(g,361.641,191.826,30.841,12.073,5,3.492,.613,'living','beige',front='SN',sides='E',bays=8,glass='old',air=.527,skip={'N':lambda j,i,t:t>10.2,'S':lambda j,i,t:t<-9.57})
  f1,h1=wing(g,348.453,188.596,16.793,9.052,5,3.493,.619,'tiny','beige',pi/2,'SN','',bays=5,air=.12)
  c=Frame(g,347.951,193.68,pi/3)
  c.disc('body',0,0,.012,5.196,h,'beige',44)
  c.footprint(0,0,10.518,10.624)
  c.disc('roof',0,0,h+.022,5.368,.235,'cap',46)
  c.disc('roof',0,0,h+.224,5.02,.114,'asphalt',46)
  for i in range(1,5):
   t=.644+3.487*i
   c.disc('wall',0,0,t,5.348,.91,'cap',42)
   for a in lin(-1.045,1.045,7):
    q=c.off(0,0,a).off(0,5.151)
    window(q,0,t+1.044,1.747,1.738,'window','alu',2,'cap',False)
  for a in [-.666,0,.666]:
   q=c.off(0,0,a).off(0,5.13)
   doors(q,3.423,.571,2.807,.027,1,'deep')
   for s in (-1,1):q.box('door',s*1.631,.317,.476,.326,.483,3.151,'bronzeStone')
  c.disc('door',0,0,3.463,6.787,1.264,'city',52)
  for z0 in [3.47,4.698]:c.disc('door',0,0,z0,6.86,.091,'lead',52)
  for j,txt in enumerate('留学生公寓'):
   q=c.off(0,0,(2-j)*.287)
   q.text(txt,0,6.862,4.111,.72,.642,'red')
  for i in range(4):c.disc('door',0,0,.141*i,8.226-.389*i,.166,'steps',28)
  c.footprint(0,0,16.427,16.427)
  plant(Frame(g,362.54,191.473),-3.221,.0,h+.131,6.325,5.716,2.389,'beige')
 with G('D07','2 号公寓',(407.296,188.612),'校园图｜VR 35、63','南侧低层公寓、窗栅、蓝色双开门与入口深色雨篷。')as g:
  f,z=wing(g,408.38,188.982,37.858,13.56,3,3.693,.464,'living','sand',bays=11,skip={'S':lambda j,i,t:abs(t)<1.736},endbays=3,air=.391,plinth='granite',glass='old',roof='flat',hp=.74,shade='tile3')
  q=f['S']
  q.box('door',0,.177,.248,2.341,.466,2.959,'teal')
  q.box('door',0,.411,.269,.048,.055,2.937,'iron')
  window(q,0,2.309,1.432,.614,'blue',bars=2,sill=False,v=.407)
  q.box('door',0,.594,3.569,3.193,1.234,1.011,'basalt')
  for i in range(1,3):window(q,0,1.014+3.645*i,1.981,2.033,'deep','alu',3)
  for u in lin(-17.22,17.22,11):
   for v in lin(-.989,.989,10):q.box('frame',u+v,.211,1.363,.023,.036,1.967,'alu')
  signbox(q,-1.988,2.645,1.098,.636,'2 号楼','school',v=.241)
def southern_rooms():
 with G('D08','学术交流中心 · 招待所',(357.39,232.49),'VR 57｜航拍与导览图','南侧学术交流中心，玻璃入口、连排客房、倾斜西翼和小院门房。')as g:
  f,z=wing(g,367.846,226.728,36.561,14.474,6,3.45,.67,'living','linen',bays=10,endbays=3,air=.605,hp=.592,skip={'S':lambda j,i,t:abs(t)<5.298},plantroom=(.45,-2.671,7.49,5.177,2.277,'porcelain'))
  q=f['S']
  for x0 in [-15.61,-9.12,-4.858,4.858,9.12,15.61]:
   q.box('wall',x0,.494,.456,.865,1.113,z+.195,'limestone')
   for j in range(1,6):q.box('wall',x0,.921,j*3.489-.46,.874,.313,.648,'shell')
  for i in range(1,6):band(q,0,1.031+i*3.429,8.753,1.957,6,'blue','alu',.117,.727)
  entry(q,0,11.193,.651,4.132,'学术交流中心',h=3.571,signH=1.043,face='stone',frame='shell',doorW=8.119,letter='greenframe',col='hung',signW=8.452)
  for sig in (-1,1):
   panel=q.off(sig*4.501,2.088,-sig*pi/2)
   glasswall(panel,4.293,.731,3.326,4,2,'mint',frame='alu')
  for x0 in [-5.273,5.273]:q.box('door',x0,2.204,.656,.466,4.618,3.964,'shell')
  # Slanted west building and kitchen
  fs,h=wing(g,332.149,234.772,19.496,13.548,4,3.412,.571,'old','city',a=-.373,bays=6,air=.46,glass='old')
  w,z=wing(g,342.998,230.849,12.969,23.425,3,3.626,.431,'plain','city',front='SN',sides='EW',bays=3,air=.261,shade='felt')
  wing(g,344.135,248.347,10.582,9.81,1,3.743,.373,'plain','pale',bays=3,front='S',sides='EW',shade='tile')
  fw,h=wing(g,386.922,234.761,21.664,8.827,2,3.874,.336,'broad','porcelain',a=.168,front='S',sides='E',bays=5,air=.183,shade='asphalt')
  signbox(fw['S'],.037,4.391,14.229,.935,'餐饮服务','wine','whitePaint',v=.376)
  g['wall'].box(380.63,236.149,.0,10.034,5.38,3.22,'shell')
  for t in (381.13,383.404,385.711):doors(Frame(g,t,238.847),2.016,.198,2.762,.115,1)
  # Separate dormitory with southeast facade
 with G('D09','留学生公寓 · 南侧楼',(412.13,227.384),'VR 56、57｜卫星图','留学生宿舍小楼与入口，楼号名称沿用实拍。')as g:
  q,z=wing(g,413.553,228.833,26.357,13.367,4,3.489,.506,'living','linen',front='SN',sides='WE',bays=7,air=.441,shade='felt',plantroom=(3.185,-3.331,7.072,4.021,2.03,'city'),skip={'S':lambda j,i,t:i==0 and abs(t)<2.027})
  entry(q['S'],0,6.599,.496,2.712,'留学生公寓',h=2.934,frame='vermilion',face='beige',letter='red',signH=.658)
  solar(Frame(g,412.96,228.83),-.14,1.432,z+.195,23.747,6.439,2)
  fs,h=wing(g,402.813,253.396,4.871,4.642,1,3.184,.095,'plain','sand',bays=1,endbays=1,air=0,roof='hip',shade='claytile',hp=1.129,front='S')
  doors(fs['N'],1.439,.162,2.329,.089,1,'old')
 with G('D10','教材中心与水力实验用房',(259.365,236.17),'VR 58、59｜本部平面图｜俯视影像','南围墙内沿线的低层库房，门面与山墙位置近似。')as g:
  for j,(x,y,w,d,n) in enumerate([(244.196,236.75,70.376,11.112,1),(290.361,237.546,20.254,12.76,2)]):
   f,T=wing(g,x,y,w,d,n,4.519,.348,'old','warm',bays=round(w/4.3),air=.073,shade='zinc',hp=.275,skip={'N':lambda j,i,t:abs(t)<2.117})
   q=f['N']
   for u in lin(-w/2+.343,w/2-.343,round(w/4.328)+1):q.box('wall',u,.183,.18,.427,.437,T-.05,'pink')
   q.box('wall',0,.242,T-.311,w+.41,.74,.456,'wine')
   q.box('door',0,.184,.0,3.11,.486,3.279,'teal')
   q.box('door',0,.451,.0,.051,.038,3.293,'iron')
   q.box('door',0,.784,3.421,4.41,1.757,.245,'beige')
   signbox(q,2.921,2.664,1.889,.763,'水力实验室' if j else '教材中心','pale','iron',v=.493)
   for s in [-1,1]:
    for a in lin(.67,w*.44,3):q.disc('air',s*a,.18,.117,.071,T+.274,'lead',7)

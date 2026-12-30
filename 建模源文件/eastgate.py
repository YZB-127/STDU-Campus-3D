"""The broad gateway of Chunhui and the gabled entrance of Kaiyuan.
The arches can still be viewed from both sides of the campus.
"""
from finekit import *
from scholars import bars,classroom
sides=(-1,1)
def rocks(f,u,v,z,w,h,holes=(),N=None):
 # Split-face stone on a running bond, with hand-cut corners and varied depth.
 N=N or round(h/.358);H=h/N
 f.box('基座灰缝',u,v-.105,z,w,.238,h,'grayCornice')
 for row in range(N):
  bottom=z+row*H+.012
  n=max(2,round(w/.709))
  xs=lin(u-w/2,u+w/2,n+1)
  if row%2:xs=[xs[0]]+[a+w*.5/n for a in xs[:-1]]+[xs[-1]]
  for a,b in pairs(xs,False):
   intervals=[(a,b)]
   for x,ww,low,high in holes:
    if bottom>=high or bottom+H<=low:continue
    new=[]
    for aa,bb in intervals:
     if x+ww*.5<=aa or x-ww*.5>=bb:new.append((aa,bb))
     else:
      if x-ww*.5-aa>.081:new.append((aa,x-ww*.5))
      if bb-x-ww*.5>.081:new.append((x+ww*.5,bb))
    intervals=new
   for a0,b0 in intervals:
    a0+=.013;b0-=.013;low=bottom;hi=low+H-.022;d=rand.uniform(.082,.144)
    k='granite'+str(rand.randint(1,6))
    def rect(a,b,x,y):return [(a,x),(a,y),(b,y),(b,x)]
    # Clockwise winding in u-z projects towards +v.
    levels=[(v-.021,rect(a0,b0,low,hi)),(v+.045,rect(a0+.001,b0-.001,low+.002,hi-.002)),
            (v+d,rect(a0+.045,b0-.052,low+.047,hi-.043))]
    f.g['蘑菇石勒脚'].tube([[f.p(x,vv,zc) for x,zc in ring] for vv,ring in levels],k)
def green_sash(q,u,v,z,w,h,n=3,grate=False,opaque=False):
 # Deep metal reveal, green fabric, bright top-hung slivers.
 v+=.083
 q.box('窗洞收口',u,v-.239,z-.063,w+.115,.333,h+.116,'inkPearl')
 col=rand.choice(['greenCurtain','seaCurtain','appleCurtain','leafCurtain','leafCurtain'])
 sash(q,u,v+.028,z,w,h,n,(),'springPane','alloyLite',None if opaque else col,bar=.042,back=None,openAt=-1,detail=0,deep=.112)
 # A backlit strip is shown between the jamb and the leading edge.
 if not opaque:
  s=1 if rand.random()>.5 else -1
  drape(q,u+s*w*.295,v+.001,z+.044,w*.208,h-.076,col,5,'绿帘',.006)
 q.box('窗台石',u,v-.017,z-.117,w+.154,.365,.114,'stoneEdge')
 if grate:bars(q,u,v+.144,z-.008,w+.035,h+.044,.092,'steelBright')
def belt(f,u,v,z,w,h,n):
 # Long ribbon windows. Curtains are grouped by office, not painted over the frames.
 t=f.off(u,v)
 t.box('窗洞收口',0,.021,z,w,.048,h,'inside')
 t.box('绿帘',0,.098,z+h-.067,w-.024,.175,.043,'steelDull')
 for i in range(0,n,3):
  count=min(n-i,3);width=w/n*count
  x=-w/2+w/n*i+width/2
  col=rand.choice(['greenCurtain','leafCurtain','greenCurtain','appleCurtain','seaCurtain','greenCurtain'])
  for s,wd in [(-1,rand.uniform(.117,.466)),(1,rand.uniform(.193,.457))]:
   t.box('绿帘',x+s*(width-wd*width)/2,.133,z+.021,width*wd,.029,h-.056,col)
   for a in centers(-wd*width/2,wd*width/2,round(wd*width/.154)+1):
    t.box('绿帘褶',x+s*(width-wd*width)/2+a,.152,z+.041,.026,.025,h-.124,col)
 for i,x in enumerate(centers(-w/2,w/2,n)):
  if i%9==6 and int(z)%3==1:opener(t,x,.301,z+.036,w/n-.026,h*.73,'springPane','alloyLite',.152)
  else:t.box('glass',x,.244,z,w/n-.017,.039,h*.737,'springPane')
  t.box('glass',x,.242,z+h*.734,w/n-.017,.041,h*.264,'hallBlue')
 for x in lin(-w/2,w/2,n+1):t.box('横窗压板',x,.297,z-.006,.054,.099,h+.011,'alloyLite')
 for a in [0,h*.729,h]:t.box('横窗压板',0,.301,z+a-.023,w,.106,.053,'steelBright')
 t.box('窗台石',0,.181,z-.112,w+.046,.417,.102,'stoneEdge')
 t.box('窗台石',0,.159,z+h,w,.402,.127,'springPorcelain')
def staircase(q,s,b):
 p=q.off(s*28.305)
 def shape(w,d):
  return [(-w*.5,-.073),(w*.5,-.073),(w*.5,d-2.306),(w*.5-2.883,d),(-w*.5+2.883,d),(-w*.5,d-2.306)]
 n=10;R=(b-.032)/n
 for i in range(n):
  w=17.31-i*.452;d=7.907-i*.354
  level=b-(n-1-i)*R
  a=shape(w,d)
  p.poly('八角踏步',a,level-R-.017,R+.013,'fleck')
  p.poly('八角踏步',[(x,v+.008) for x,v in shape(w+.048,d+.024)],level-.043,.044,'pinkLip')
  for j,(x,y) in enumerate(pairs(a,False)):
   if j in (0,1,5):continue
   t=edge(p.g,p.at(*y),p.at(*x))
   t.box('八角踏步包边',0,.011,level-.056,t.L+.021,.065,.052,'grayCornice')
   t.box('八角踏步止滑条',0,-.067,level+.002,t.L-.034,.037,.006,'baseShale')
   for u in lin(-t.L/2,t.L/2,max(3,round(t.L/1.437)+1))[1:-1]:
    t.box('踏步分缝',u,.023,level-R+.007,.011,.017,R-.039,'inkPearl')
 q.g.occupy([p.at(*t)for t in shape(17.354,7.928)])
 for t in [-5.044,5.044]:
  p.box('门厅立柱',t,.316,b,.586,.922,3.586,'springPink')
  p.box('门厅立柱',t,.324,b+.007,.648,.949,.519,'whiteGranite')
 vestibule(p,0,.693,b,9.464,3.176,10,'steelBright','beryl',.767,pairsAt=[2,5,8])
 for t in lin(-4.064,4.064,6):downlight(p,t,1.729,b+3.317,.092)
 for t in [-3.976,3.967]:
  p.disc('门廊支柱',t,2.163,b+.197,.354,3.336,'springPink',20)
  p.disc('门廊支柱',t,2.163,b,.388,.215,'grayCornice',20)
  p.disc('门廊支柱',t,2.163,b+3.196,.398,.223,'frost',20)
def balcony(q,s,z,j):
 # Four levels, each with successively fewer bays and a curved, capped parapet.
 start=18.608;end=[37.857,33.816,30.067,26.514][j]
 w=end-start
 ps=[(s*x,2.092+.632*(3-j)+1.072*(1-((x-start)*2/w-1)**2))for x in lin(start,end,25)]
 r=ps+[(s*end,-.113),(s*start,-.113)]
 q.poly('弧形露台',r,z-.284,.262,'springPorcelain')
 q.poly('露台排水面',[(x-s*.039*(1 if abs(x)>start+.3 else -1),v-.103 if v>0 else v+.024)for x,v in r],z-.024,.041,'deck')
 for offset,depth,low,ht,k in [(0,.214,-.087,1.197,'springPorcelain'),(.022,.241,1.1,.086,'stoneEdge'),(.014,.115,-.178,.103,'pebble')]:
  stretch=1+offset*.039
  mid=.5*(ps[0][0]+ps[-1][0])
  line=[(mid+(x-mid)*stretch,v)for x,v in ps]
  q.poly('弧形栏板',[(x,v+offset)for x,v in line]+[(x,v-depth)for x,v in reversed(line)],z+low,ht,k)
 for u,v in [ps[-1],ps[0]]:
  q.box('弧形栏板',u,v*.5,z-.227,.19,v,1.328,'springPink')
  q.box('弧形栏板',u,v*.5,z+1.074,.243,v+.026,.121,'stoneEdge')
 for t in (start+.447,end-.708):
  q.box('露台支柱',s*t,1.562,z,.525,.548,3.493,'springPink')
 for i,u in enumerate(lin(start+1.226,end-1.029,max(2,round(w/3.09)))):
  if i%3!=1:condense(q,s*u,.461,z+.146,s=.939,side=s)
  if not i%2:
   q.box('设备管槽',s*u,1.388,z+.037,.165,1.797,.113,'steelDull')
   q.disc('露台通风帽',s*u,1.966,z+.091,.084,.319,'steelDull',10)
   q.disc('露台通风帽',s*u,1.966,z+.389,.112,.082,'steelBright',10)
def spring_front(g):
 g.info.update(precision=True,desc='十三层横窗与绿帘，逐级收进的四层弧形露台。中央架空通道保留通视，六根石柱、梁格、蘑菇石勒脚、花砖前坪和两翼折角台阶分件建模。')
 x=496.821;y=173.62;H=3.576;b=1.413;top=b+13*H;h=b+3*H;d=16.74
 c=Frame(g,x,y);q=c.off(0,d/2);k='springPink';p='springPorcelain'
 for s in sides:
  q.box('外侧框架',s*46.735,1.118,-.043,4.833,2.546,top+1.19,p)
  q.box('外侧框架',s*38.92,1.343,top-3.394,20.138,2.21,4.529,p)
  q.box('电梯塔',s*15.04,.885,-.059,7.481,2.926,top+2.663,k)
  q.box('电梯塔',s*15.031,-5.866,top,7.411,12.459,3.984,k)
  q.box('屋顶电梯房',s*15.061,-5.918,top+3.981,7.58,12.747,.254,p)
  q.box('屋顶电梯房',s*15.096,-5.93,top+4.208,7.041,11.992,.077,'slabRoof')
  q.box('电梯塔',s*15.053,1.549,top,7.571,1.628,4.223,k)
  q.footprint(s*15.04,1.352,7.62,2.16)
  q.footprint(s*46.722,1.159,4.817,2.421)
  # Base windows and the masonry wrapping the inside of the passage.
  rocks(q,s*15.032,2.421,.003,7.584,H+b-.093,[(s*15.035,2.375,b+.971,b+2.545)],13)
  for a in [1,-1]:
   t=q.off(s*15.032+a*3.801,1.18,-pi*a/2)
   rocks(t,0,.01,.005,2.377,H+b-.093,N=13)
  q.box('石材压顶',s*15.04,1.282,b+H-.151,7.911,2.497,.116,'fleck')
  for y in (1.519,1.799):q.box('标识底板',s*17.563,2.546,b+y,.861,.096,.036,'steelDull')
  nameplate(q,'春晖楼',s*17.563,2.583,b+1.664,.989,.486,'whiteGranite','alloyDark','kai',.069,'board',.529)
  for i in range(13):
   ht=b+H*i
   green_sash(q,15.034*s,2.466 if not i else 2.368,ht+1.065,2.279,1.383,3,i in [0,3,4],i in [3,4])
   if i not in [0,3,4,8]:condense(q,(15.034+.477*s)*s,2.389,ht+.173,.935,s)
   if not i and s<0:condense(q,15.572*s,2.571,ht+.136,.862,s)
  # Four rising steps into the two outer head panels.
  for i in range(1,13):
   ht=b+i*H;count=max(0,i-8)
   if i==12:count=4
   boundary=18.719+count*3.618
   if count:
    q.box('折线退台',s*(18.58+count*1.81),.938,ht-.307,count*3.621+.074,1.936,H+.397,p)
    for j in range(count):
     u=20.438+3.614*j
     v=2.484 if i==12 and u>28.79 else 1.954
     green_sash(q,s*u,v,ht+1.12,1.812,1.357,2)
     if j==0 or (j+i)%4==1:condense(q,s*u,v+.095,ht+.323,.908,s)
   if i==12:
    green_sash(q,s*34.853,2.486,ht+1.081,1.739,1.37,2)
    continue
   width=44.423-boundary;u=s*(44.423+boundary)/2
   belt(q,u,.009,ht+.695,width,1.629,round(width/.902))
   q.box('窗下砖墙',u,.187,ht-.934,width,.472,1.603,p)
   q.box('遮阳带',u,.162,ht+2.331,width,.428,.359,p)
   # Paired condensers underneath the long bands of tinted glass.
   for j,t in enumerate(lin(boundary+1.193,43.043,max(2,round(width/2.278)))):
    if i<=4 and t<38-3.423*(i-1):continue
    if (i+j)%4!=0:condense(q,t*s,.429,ht-.139,.933,s)
  for j in range(4):balcony(q,s,b+(j+1)*H,j)
  for u in (38.29,42.03):green_sash(q,s*u,.214,b+.615,2.836,1.819,3,True)
  staircase(q,s,b)
  for u in [22.426,34.244]:
   condense(q,s*u,.305,b+.246,.94,s)
  rocks(q,s*39.324,.103,.006,9.859,H+b-.182,[(s*t,2.91,b+.557,b+2.505)for t in [38.29,42.03]],13)
  rocks(q,s*21.091,.123,.006,4.539,H+b-.182,N=13)
 spring_portal(c,q,b,H,h,top)

def spring_portal(c,q,b,H,h,top):
 g=c.g
 # Patterned apron and slightly raised pedestrian passage. Leave the park visible.
 c.box('门前圆花砖',0,17.896,-.031,78.26,17.969,.044,'springFan')
 c.box('门廊架空地坪',0,-.301,-.048,22.621,17.083,.469,'walkBlock')
 c.box('门廊架空地坪',0,.122,.384,22.617,17.142,.063,'walkBlock')
 for s in sides:
  t=q if s==1 else c.off(0,-8.37,pi)
  deck_steps(t,22.694,.487,.447,3,'stepsGray','whiteGranite',.379,.022,False,rear=.105,plate='walkBlock',foot=False)
  for a in (-1,1):
   t.box('台阶收边',a*11.214,.689,.013,.356,1.387,.449,'fleck')
 # Light strip along the main beams. The ceiling terminates at each wall.
 c.box('门廊顶面',0,.021,h-.114,22.577,16.702,.118,'flatPanel')
 for v in lin(-8.141,8.141,3):
  c.box('廊下梁格',0,v,h-.789,22.704,.787,.771,'springPorcelain')
  c.box('廊下梁格',0,v,h-.814,22.68,.862,.089,'stoneEdge')
  if v>0:c.box('廊下梁格',0,v+.421,h-.602,11.337,.064,.115,'lamp')
 for u in lin(-10.297,10.297,9):
  c.box('廊下梁格',u,0,h-.442,.21,16.707,.357,'frost')
  for v in [-4.027,4.027]:
   if abs(u)<5:downlight(c,u+.661,v,h-.119,.142)
 for s in sides:
  u=s*6.348
  for v in [-7.974,-.035,7.999]:
   c.box('门廊石柱',u,v,.412,1.217,1.216,h-1.036,'pearlPillar')
   c.box('门廊柱脚',u,v,.427,1.554,1.619,1.146,'whiteGranite')
   c.box('门廊柱脚',u,v,.418,1.613,1.711,.149,'grayCornice')
   c.box('门廊柱脚',u,v,1.512,1.721,1.839,.15,'baseShale')
   c.box('门廊柱脚',u,v,1.662,1.685,1.791,.274,'pebble')
   c.box('门廊石柱',u,v,h-1.016,1.377,1.363,.313,'whiteGranite')
   for t in lin(2.561,h-1.428,14):
    c.box('柱石横缝',u,v,t,1.222,1.221,.013,'grayCornice')
   c.footprint(u,v,1.7,1.71)
  # Passage cheeks with stone pilasters and square guarded windows.
  inner=c.off(s*11.327,0,s*pi/2,16.74)
  for i in range(3):
   for x in (-5.11,0,5.11):
    z=b+i*H+.414
    green_sash(inner,x,.229 if not i else .163,z,2.289,1.737,3,i==0)
  rocks(inner,0,.052,.442,16.695,b+H-.528,[(t,2.411,b+.351,b+2.205)for t in [-5.11,0,5.11]],12)
  for t in [-7.826,-2.73,2.73,7.826]:
   inner.box('门洞壁柱',t,.237,.456,.672,.737,h-.754,'springPink')
   rocks(inner,t,.609,.451,.702,b+H-.53,N=12)
  for i in range(3,9):
   z=b+H*i
   green_sash(q,s*8.589,.149,z+.999,2.212,1.256)
   for j in ([-1,1] if i==3 else [-1,0,1]):condense(q,s*(8.591+j*.944),.181,z+.201,.879,s)
  # Glazed daylit central stair, the external fins return beside the large window.
  q.box('幕墙侧面收口',s*6.252,.118,h+.303,.369,.416,H*6-.475,'springPink')
  q.box('幕墙侧面收口',s*11.115,.15,h-.196,.329,.441,H*6+.442,'springPink')
  if s<0:q.box('门廊柱铭牌',s*6.347,.275,2.125,.814,.079,.587,'steelDull')
  if s<0:
   for i in range(6):q.box('门廊柱铭牌',s*6.347,.322,2.227+.066*i,.627,.013,.017,'alloyDark')
 # Central glazing uses two tones and opaque stair landings behind it.
 for i in range(6):
  level=h+i*H
  u0=-4.717*(-1)**i;u1=-u0
  q.rod('楼梯斜梁',(u0,.115,level+.138),(u1,.115,level+H+.138),.091,'silver',6)
  for j in range(21):
   q.box('内置梯段',u0+(u1-u0)*((j+.5)/21),.166,level+H*j/21,.491,.274,.144,'grayCornice')
  q.box('楼梯休息平台',0,.156,level+.031,12.318,.323,.139,'pebble')
 curtainwall(q,0,.397,h+.974,12.189,H*6-1.196,14,13,['stairGlass','stairSea','stairGlass','hallBlue'],'beryl',.036,'幕墙玻璃胶缝',False,[(1,1),(9,1),(2,5),(5,8),(10,4),(11,9)])
 for i in (4,5):q.box('幕墙层间梁',0,.592,h+i*H+.265,12.528,1.284,.635,'springPorcelain')
 q.box('幕墙层间梁',0,.332,h-.177,22.631,.768,1.166,'springPink')
 for i in range(9,13):
  z=b+i*H
  q.box('横窗外挑层',0,.706,z-.418,22.798,1.472,H+.043,'springPink')
  belt(q,0,1.469,z+.647,22.298,2.012,25)
  for j,a in enumerate([-8.751,-5.741,-2.292,2.173,5.751,9.055]):condense(q,a,1.872,z-.163,.866,1 if j%2 else -1,anchorage=.48)
 q.box('幕墙层间梁',0,.758,top-.497,23.212,1.62,1.947,'springPorcelain')
 q.box('屋面收边',0,.798,top+1.442,23.288,1.668,.097,'pebble')
 q.box('悬挑底板',0,.803,b+9*H-.612,22.537,1.819,.271,'springPorcelain')

def scarlet(q,z,r,v,k='redGlaze'):
 # Two rings and a single apex form a folded, closed metal star.
 ps=[(r*cos(a)*(1 if j%2==0 else .405),z+r*sin(a)*(1 if j%2==0 else .405)) for j in range(10) for a in [pi*.5-j*pi/5]]
 m=q.g['浮雕红星'];idx=m.pts([q.p(x,v0,y) for v0 in [v,v+.105] for x,y in ps]+[q.p(0,v+.309,z)])
 m.face([idx+i for i in range(9,-1,-1)],'redEdge')
 for i in range(10):
  a=idx+i;b=idx+(i+1)%10
  m.face([a,b,b+10,a+10],'redEdge')
  m.face([a+10,b+10,idx+20],k if i%2==0 else 'vermillion')
 # Concealed mounting plate on the gable. Three pins meet the back of the relief.
 q.box('浮雕红星',0,-.016,z-.235,.474,.052,.469,'steelDull')
 for u,d in ((-.151,-.137),(.151,-.137),(0.,.157)):
  q.rod('浮雕红星',(u,-.009,z+d),(u,v+.029,z+d),.038,'steelDull',12)
def kaiyuan_wings(f,b,H):
 # The inscription belongs on the brick piers separating pairs of dark upper windows.
 k='brickLiner'
 for s in sides:
  for i in range(9):
   u=s*(9.127+i*3.804)
   for j in [0,1]:
    z=b+j*H+(1.017 if j else .636)
    w=1.704 if j else 1.786;h=1.751 if j else 2.346
    if i==8:w=1.493
    sash(f,u,.252,z,w,h,2,(.711,),'skygrey','alloyDark',j and i%2,bar=.052,deep=.218)
    for a in sides:f.box('窗楣与砖柱',u+a*(w+.094)/2,.134,z-.034,.101,.326,h+.121,k)
    f.box('窗下压顶',u,.244,z-.121,w+.073,.518,.116,'stoneEdge')
    f.box('窗楣与砖柱',u,.301,z+h-.004,w+.147,.194,.142,'stoneEdge')
    if not j:bars(f,u,.386,z,w,h,.123,'steelDull')
    for t in [-.51,.51]:
     if not j:
      f.rod('底层护窗',(u+t-.117,.411,z+.906),(u+t,.411,z+1.106),.014,'steelDull',7)
      f.rod('底层护窗',(u+t+.117,.411,z+.906),(u+t,.411,z+1.106),.014,'steelDull',7)
   if i in [0,2,5,7]:condense(f,u+.222*s,.352,b+H+.108,.922,s)
   if i in [0,3,5,7]:
    for j in [0,1]:
     x=u+s*1.336
     condense(f,x,.192,b+.267+j*.897,.886,-s)
   if i in [4,7]:drain(f,u-1.639*s,.39,.338,b+H*2-.479,'matteGreen',.078)
  for i,ch in enumerate('张紧结团' if s<0 else '严肃活泼'):
   x=(11.026+i*3.804)*s
   f.text(ch,x,.227,b+H+1.914,1.252,1.251,'redGlaze','hei',.146)
   for a in [-.382,.382]:
    f.rod('题字支座',(x+a,-.021,b+H+1.925),(x+a,.166,b+H+1.925),.031,'inkPearl',6)
   if ch=='结':
    f.rod('题字支座',(x-.388,-.024,b+H+1.474),(x-.388,.176,b+H+1.474),.027,'inkPearl',8)
  f.box('铜绿檐口',24.381*s,.621,b+2*H-.356,34.831,.281,.236,'copperEave')
  f.box('檐口底板',24.373*s,.373,b+H*2-.452,34.799,.827,.097,'frost')
  f.box('石材基座',24.378*s,.064,.012,34.796,.219,b+.474,'slateBlock')
  f.box('檐下滴水',24.376*s,.767,b+2*H-.217,34.832,.114,.089,'steelBright')
  for j in [0,1]:
   z=b+.538+j*H
   f.box('石材饰面',24.372*s,.084,z+.017,34.752,.377,.12,'whiteGranite')
def kaiyuan_port(q,u,v,b,main=True):
 # Cream stone blocks with two return mouldings and an inset surveillance camera.
 w=.853 if main else .676;D=w+.083
 q.box('门廊立柱',u,v,b+.008,w,D,3.824,'pebble')
 for a,x,y,h,k in [(.0,.477,.494,.144,'whiteGranite'),(.134,.262,.279,.123,'frost'),(.243,.082,.099,.141,'stoneEdge'),(3.361,.061,.112,.121,'frost'),(3.444,.271,.313,.182,'whiteGranite'),(3.62,.357,.391,.126,'pebble')]:
  q.box('门廊柱脚',u,v,b+a,w+x,D+y,h,k)
 for i in range(1,6):q.box('石柱横缝',u,v,b+.297+i*.535,w+.003,D+.009,.014,'shadowGray')
 if main:
  q.box('壁装摄像机',u,v+D/2,b+3.156,.118,.173,.097,'whitePaint')
  q.rod('壁装摄像机',(u,v+D/2+.01,b+3.172),(u,v+D/2+.214,b+3.051),.056,'alloyLite',12)
  q.rod('壁装摄像机',(u,v+D/2+.184,b+3.077),(u,v+D/2+.222,b+3.043),.036,'alloyDark',12)

def kaiyuan_front(g):
 g.info.update(precision=True,desc='保留四坡顶与通长侧翼。南门以灰砖券面、绿色出檐、立体红星、三段题字、石柱分缝和黑色信息屏为识别要素。')
 b=1.003;H=3.999;T=b+2*H
 f=Frame(g,496.782,244.041);q=Frame(g,496.782,246.377)
 kaiyuan_wings(f,b,H)
 # Sheathing and gutter returns under both slopes of the eave.
 for s in sides:
  a=.003*s;c=8.111*s
  for v,k,offset,h,th in [(.046,'frost',-.19,.127,1.001),(.999,'copperEave',-.187,.246,.106),(1.075,'steelBright',.058,.067,.068)]:
   x0=T+4.013+offset;x1=T+.128+offset
   uprofile(q,'斜檐与封边',[(a,x0-h),(a,x0),(c,x1),(c,x1-h)],v,th,k)
  q.box('铜绿檐口',s*8.096,.295,T-.465,.178,1.382,.401,'copperEave')
  for t in [-1,1]:
   u=(3.421+t*1.748)*s
   sash(q,u,.293,T-3.611,1.523,2.616,2,(.747,),'shop','alloyDark',False,bar=.057)
   q.box('窗下压顶',u,.204,T-3.737,1.681,.537,.136,'stoneEdge')
  u=s*5.973
  sash(q,u,.254,b+.736,1.467,2.367,2,(.704,),'jiSash','steelDull',True)
  bars(q,u,.385,b+.741,1.526,2.378,.097,'alloyLite')
  q.box('窗下压顶',u,.172,b+.605,1.688,.605,.143,'whiteGranite')
  for j in range(5):q.box('墙身勒缝',s*6.656,.033,1.819+j*1.383,1.126,.079,.019,'inkPearl')
 # White fascia and raised folded star with a restrained dark-red return.
 scarlet(q,T+1.543,.909,.103)
 q.box('石材题壁',0,.129,8.013,12.58,.211,.843,'frost')
 for t in [-6.169,-2.102,2.102,6.169]:
  q.box('题壁分缝',t,.241,8.018,.012,.024,.818,'grayCornice')
 for i,word in enumerate(['坚定正确的政治方向','艰苦朴素的工作作风','灵活机动的战略战术']):
  q.text(word,(i-1)*4.157,.259,8.436,3.982,.552,'vermillion','hei',.047)
 # Broad stone platform and five steps, each facing set back from the tread.
 deck_steps(q,15.796,3.963,b,6,'whiteGranite','pebble',.349,.033,False,plate='walkBlock')
 for i in range(6):
  v=3.963+i*.349;z=b-i*(b-.033)/6
  for s in sides:
   w=.476*i+.272
   q.box('台阶端头',s*(7.884+w*.5),v-.186,-.031,w,.374,z+.024,'whiteGranite')
   q.box('台阶端头',s*(7.878+w*.5),v-.175,z-.053,w+.033,.366,.056,'pebble')
   q.box('台阶端头',s*(7.889+w*.5),v-.04,z+.002,w,.027,.004,'shadowGray')
 q.footprint(0,4.971,19.55,1.797)
 q.box('门厅内衬',0,.112,b,4.804,.241,3.573,'inside')
 vestibule(q,0,.807,b,4.201,3.256,4,'steelDull',None,.782,pairsAt=[2],push=False)
 for s in sides:
  nameplate(q,'石家庄铁道大学',s*1.568,.877,b+1.384,.951,.17,'signNavy','ivoryText','hei',.019,'plain',.524)
  q.box('门框包边',s*2.109,.682,b,.107,.414,3.278,'steelDull')
  q.box('石材饰面',s*2.737,.075,b-.012,1.208,.319,3.205,'brickLiner')
  q.box('门侧墙裙',s*2.787,.173,b+1.923,1.181,.184,.641,'grayCornice')
  kaiyuan_port(q,s*5.326,3.432,b)
  kaiyuan_port(q,s*3.733,.456,b,False)
  q.box('廊下梁格',s*5.336,1.983,b+3.437,1.169,4.114,.437,'frost')
 q.box('门框包边',0,.621,b+3.213,4.367,.519,.106,'steelBright')
 nameplate(q,'开 元 楼',2.754,.274,b+2.354,1.098,.641,'stoneEdge','alloyDark','kai',.099,'board',.352)
 q.text('KAIYUAN BUILDING',2.753,.384,b+2.179,.853,.053,'inkPearl','hei',.011)
 # A dark unlit display within the parapet of the porch, seam pattern visible even when blank.
 q.box('悬挑雨篷',0,1.949,b+3.679,12.944,4.633,.491,'frost')
 q.box('雨篷底板',0,2.033,b+3.633,12.507,4.402,.062,'flatPanel')
 q.box('石材饰面',0,1.943,b+4.097,12.872,4.483,.168,'deck')
 q.box('电子屏外壳',0,4.089,b+3.831,12.476,.293,1.359,'baseShale')
 q.box('电子屏板',0,4.261,b+3.922,12.393,.062,1.144,'dormant')
 for s in sides:q.box('电子屏包边',s*6.224,4.203,b+3.877,.057,.231,1.219,'steelDull')
 for u in lin(-6.163,6.163,25):
  q.box('显示屏分块',u,4.297,b+3.936,.008,.013,1.103,'footBlack')
 for i in range(1,6):q.box('显示屏分块',0,4.296,b+3.922+i*.189,12.401,.008,.009,'footBlack')
 for y in [3.725,5.051]:
  q.box('电子屏包边',0,4.189,b+y,12.742,.464,.228,'whiteGranite')
  q.box('电子屏包边',0,4.421,b+y+.212,12.832,.097,.067,'pebble')
 for u in [-4.942,-2.471,0,2.471,4.942]:
  q.box('雨篷女儿墙',u,3.448,b+4.17,.246,1.167,.243,'grayCornice')
  q.rod('屏幕后支架',(u,2.987,b+4.177),(u,4.021,b+5.055),.041,'steelDull',8)
 for u in (-2.391,0,2.391):downlight(q,u,2.282,b+3.626,.134)
 for s in sides:
  q.box('雨篷女儿墙',s*6.372,1.854,b+4.226,.213,4.257,.184,'pebble')
  q.box('雨篷女儿墙',s*6.374,1.852,b+4.397,.254,4.291,.063,'stoneEdge')
  q.box('雨篷侧封板',s*6.153,2.072,b+4.296,.087,3.776,.893,'grayCornice')

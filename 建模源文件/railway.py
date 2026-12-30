"""Railway practicum yard. Number read from the locomotive in the bicycle video at 00:51.5.
All parts below are drawn for this model, including wheels and the main bridge sections."""
from building import *
palette("""
paint livery=18473C stripe=E7BC61 dfedge=1B3C36 pilot=B6263B railplate=832331 lightgray=9DA6AA stationBlue=205996 boxCar=403733 boxCar2=5D5046 bridge=DADFE4 beam=ABB9CC
metal grille=172E2F gear=373A3B steel=5E6263 wheel=403E39 wheelrim=979FA2 spring=626466 headlamp=CECAB8 brass2=DCC478
glass cab=21303A cab2=324A52
ground beds=78736B
roof membrane=E4DFD4
""")
def rail(f,length,z,noballast=False,off=.0,cnts=1):
 # Track centreline lies on u. z is railhead height.
 part='steel'
 for c in range(cnts):
  offset=off+(c-.5*(cnts-1))*3.781
  for sig in (-1,1):
   v=offset+sig*.756
   f.box('metal',0,v,z-.173,length,.171,.033,'rust')
   f.box('metal',0,v,z-.141,length,.041,.098,'steel')
   f.box('metal',0,v,z-.054,length,.086,.054,'wheelrim')
  if noballast:
   for t in centers(-length/2,length/2,round(length/4.116)):
    f.box('floor',t,offset,z-.347,length/round(length/4.116)-.038,2.54,.146,'steps')
  n=round(length/.623)
  for j,u in enumerate(centers(-length/2,length/2,n)):
   if not noballast:f.box('floor',u,offset,z-.371,.242,2.693,.171,'edge')
   for sig in (-1,1):
    v=offset+.756*sig
    f.box('metal',u,v,z-.203,.231,.357,.047,'gear')
    for s in (-1,1):f.box('metal',u,v+.132*s,z-.165,.131,.071,.08,'rust')
def bogie(f,z,axles=3,bare=False):
 # z is the top of the running rail.
 g=f.g
 positions=[-1.764,0,1.764] if axles==3 else [-.948,.948]
 r=.524 if axles==3 else .423
 w=4.58 if axles==3 else 2.809
 f.box('底架',0,0,z+.71,w*.83,1.773,.301,'gear')
 f.box('底架',0,0,z+.858,w-.172,2.182,.279,'wheel')
 for u in positions:
  f.rod('轮对',(u,-1.237,z+r),(u,1.237,z+r),.117,'steel',12)
  for sig in (-1,1):
   def disk(v1,v2,r0,k):f.rod('轮对',(u,v1*sig,z+r),(u,v2*sig,z+r),r0,k,24)
   disk(.598,.686,r+.026,'wheel')
   disk(.684,.845,r,'wheelrim')
   disk(.843,.894,r-.036,'wheel')
   disk(.891,.918,r*.717,'gear')
   disk(.916,1.11,r*.373,'steel')
   disk(1.103,1.239,r*.291,'gear')
   for t in range(6):
    a=t*TAU/6;sx=u+cos(a)*.098;sz=z+r+sin(a)*.098
    f.rod('轮对',(sx,1.224*sig,sz),(sx,1.267*sig,sz),.024,'alu',6)
   f.box('底架',u,1.061*sig,z+r-.155,.377,.357,.361,'steel')
   for s in [-1,1]:
    u0=u+.31*s
    f.box('底架',u0,1.076*sig,z+.357,.167,.171,.418,'steel')
    for j in range(6):
     f.disc('底架',u0,1.128*sig,z+.414+.052*j,.113,.029,'spring' if j%2 else 'wheelrim',10)
    f.box('底架',u0,1.13*sig,z+.687,.243,.24,.084,'steel')
   if axles==3:
    f.rod('底架',(u-.176,1.24*sig,z+.433),(u-.614,1.24*sig,z+.927),.067,'wheel',6)
    f.rod('底架',(u+.176,1.24*sig,z+.433),(u+.614,1.24*sig,z+.927),.066,'wheel',6)
 for sig in (-1,1):
  f.box('底架',0,sig*1.051,z+.764,w,.243,.327,'steel')
  f.box('底架',0,sig*1.156,z+.993,w-.172,.114,.083,'wheelrim')
  for u in [-w*.387,w*.387]:
   f.rod('底架',(u,.827*sig,z+1.132),(u,1.317*sig,z+1.132),.131,'gear',12)
   if bare:f.disc('底架',u,.789*sig,z+1.117,.254,.094,'steel',14)
 if bare:
  f.disc('底架',0,0,z+1.09,.449,.132,'wheelrim',20)
  f.disc('底架',0,0,z+1.217,.39,.106,'gear',20)
def loco_nose(q,z,starred):
 # Nose frame set at the centre of the front sheet. Wrap the V stripe round both cab corners.
 def plane(u,v,t):return q.p(u,v,z+t)
 for sig in [-1,1]:
  # glass and rubber seals
  u=.644*sig
  profile=[(-.528,-.404),(.524,-.404),(.59,-.32),(.59,.311),(.519,.405),(-.527,.405),(-.591,.334),(-.59,-.316)]
  for i,k in enumerate(('dfedge','black','cab2')):
   a=1.119-.063*i
   ps=[plane(u+xx*a,.045+.026*i-(t+.411)*.106,3.613+t*a) for xx,t in profile]
   q.g['前窗'].patch(ps[::-1],k)
  q.rod('前窗',(u-sig*.276,.115,z+3.21),(u+sig*.185,.066,z+3.591),.016,'black',6)
  q.rod('前窗',(u+sig*.342,.083,z+3.727),(u+sig*.081,.113,z+3.285),.027,'iron',5)
  q.box('前窗',u,.068,z+3.143,1.242,.152,.045,'black')
  pts=[(.0,.021,1.972),(.39,.023,2.273),(.864,.025,2.615)]+[(1.218+.47*sin(a),-.438+.47*cos(a),2.723)for a in lin(0,pi/2,10)]
  for a,bt in pairs(pts,False):
   r=[plane(sig*u,v,t+dz) for (u,v,t),dz in [(a,0),(bt,0),(bt,.184),(a,.184)]]
   q.g['腰线'].patch(r[::-1] if sig>0 else r,'stripe')
  # Twin head lamps and small marker lights
  u=sig*1.102
  q.box('车灯',u,.057,z+2.222,.473,.118,.283,'headlamp')
  for j in [-1,1]:
   q.rod('车灯',(u+j*.101,.11,z+2.376),(u+j*.101,.139,z+2.376),.086,'iron',16)
   q.rod('车灯',(u+j*.101,.139,z+2.376),(u+j*.101,.155,z+2.376),.067,'marble' if j==sig else 'red',16)
  # Pilot, reinforcing ribs and footstep
  q.box('排障器',.69*sig,-.008,z+.241,.071,.202,.474,'pilot')
  q.box('排障器',1.249*sig,-.185,z+.243,.236,.547,.511,'pilot')
  for tt in (1.277,1.143,.836):
   q.box('排障器',.914*sig,.112,z+tt,.673,.186,.044,'lead')
  q.rod('排障器',(.487*sig,.179,z+.869),(.638*sig,.31,z+.207),.035,'wine',7)

 # lower horizontal livery line
 q.box('腰线',0,.029,z+1.514,2.785,.071,.236,'stripe')
 q.box('腰线',0,.021,z+1.778,2.666,.11,.055,'dfedge')
 q.box('排障器',0,-.118,z+.71,2.856,.398,.536,'lightgray')
 for s in [-1,1]:
  q.box('排障器',s*1.272,-.133,z+.217,.28,.353,.535,'pilot')
  for t in (.196,.373,.546,.713):
   q.rod('排障器',(s*.053,.176,z+t),(s*1.291,.096,z+t),.051,'pilot',6)
  q.rod('排障器',(s*.661,.113,z+.896),(s*.913,.433,z+.62),.037,'iron',8)
  q.rod('排障器',(s*.913,.433,z+.62),(s*.878,.397,z+.142),.035,'iron',8)
 q.box('排障器',0,.064,z+.144,.224,.274,.651,'pilot')
 q.box('排障器',0,.212,z+.857,.339,.423,.194,'gear')
 q.box('排障器',.033,.512,z+.838,.393,.247,.194,'iron')
 q.box('排障器',.178,.721,z+.838,.141,.263,.229,'gear')
 q.box('排障器',-.084,.784,z+.84,.358,.094,.227,'wheel')
 q.box('排障器',0,.113,z+.738,.561,.136,.088,'gear')
 # Numberplate and upper lamp
 q.box('sign',0,.094,z+1.469,1.162,.092,.276,'alu')
 q.box('sign',0,.149,z+1.483,1.133,.041,.248,'railplate')
 q.text('东风₄7149'.replace('₄','4 '),0,.176,z+1.605,1.003,.153,'whitePaint','hei',.013)
 for s in [-1,1]:
  q.rod('sign',(s*.534,.173,z+1.611),(s*.534,.187,z+1.611),.018,'inox')
 q.rod('车灯',(0,-.207,z+4.331),(0,.126,z+4.331),.214,'dfedge',24)
 q.rod('车灯',(0,.125,z+4.331),(0,.177,z+4.331),.176,'inox',24)
 q.rod('车灯',(0,.172,z+4.331),(0,.196,z+4.331),.146,'headlamp',24)
 # Crest and contrasting marks shown on opposite faces
 if starred:
  q.rod('sign',(0,.041,z+2.397),(0,.098,z+2.397),.263,'porcelain',32)
  for t in lin(0,TAU,17)[:-1]:
   u=cos(t)*.256;r=z+2.397+sin(t)*.256
   q.rod('sign',(u,.086,r),(u,.117,r),.054,'whitePaint',10)
  star(q,0,z+2.401,.194,.138,'red')
 else:
  for a,b in pairs(arc(0,z+2.395,.262,26,pi*.66,pi*2.347,False),False):q.rod('sign',(a[0],.064,a[1]),(b[0],.064,b[1]),.032,'whitePaint',8)
  q.box('sign',0,.068,z+2.165,.073,.046,.266,'whitePaint')
  q.box('sign',0,.071,z+2.385,.209,.05,.056,'whitePaint')
  q.box('sign',0,.067,z+2.13,.269,.053,.039,'whitePaint')
def locomotive(center,rh):
 g=center.g
 length=20.372;W=3.312
 def line(z,w,d,k,h):center.box('底架',0,0,rh+z,w,d,h,k)
 for s in (-1,1):bogie(center.off(s*6.424),rh)
 line(1.142,19.517,2.901,'gear',.259)
 line(.344,6.061,2.327,'steel',.858)
 for sig in (-1,1):
  center.rod('底架',(-3.79,1.229*sig,rh+.746),(3.79,1.229*sig,rh+.746),.269,'steel',14)
  for u in lin(-3.18,3.18,6):center.rod('底架',(u-.041,1.229*sig,rh+.746),(u+.041,1.229*sig,rh+.746),.288,'gear',14)
  for x in (-4.158,4.158):center.box('底架',x,sig*1.179,rh+.449,.69,.539,.779,'steel')
 def outline(length,width,rad,z):
  points=[]
  for u,v,st in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,pi*1.5)):
   points+=[center.p(x,y,z+rh)for x,y in arc(u*(length/2-rad),v*(width/2-rad),rad,6,st,st+pi/2,False)]
  return points
 g['车身'].tube([outline(length-.098,3.242,.468,1.119),outline(length,W,.438,1.631),outline(length,W,.438,3.105),outline(length-.197,W-.011,.461,4.113)],'livery')
 g['腰线'].tube([outline(length+.03,W+.037,.434,1.537),outline(length+.035,W+.041,.43,1.623)],'stripe')
 g['车顶'].tube([outline(length-.167,W+.048,.44,4.092),outline(length-.086,W+.167,.49,4.173),outline(length-.141,W+.132,.496,4.244)],'dfedge')
 g['车顶'].tube([outline(length-.207,W+.028,.429,4.246),outline(length-.436,W-.398,.433,4.46),outline(length-.616,W-1.119,.429,4.599)],'steel')
 for s in (-1,1):
  q=center.off(length*.5*s,0,-s*pi/2)
  loco_nose(q,rh,s<0)
  f=center.off(0,s*W*.5,pi if s<0 else 0,length)
  f.box('腰线',0,.018,rh+2.723,length-.858,.043,.184,'stripe')
  f.box('腰线',0,.059,rh+1.486,length-.834,.095,.098,'stripe')
  f.box('腰线',0,.069,rh+1.716,length-.839,.142,.069,'dfedge')
  for j in [-1,1]:
   # Cab, service door, white grabs
   window(f,j*8.699,rh+3.047,1.262,.896,'deep','dfedge',2,'gear',False,.003,0,shade='cab')
   u=j*7.434
   f.box('车身',u,.057,rh+1.842,.796,.086,2.192,'dfedge')
   f.box('腰线',u,.093,rh+2.719,.796,.023,.176,'stripe')
   window(f,u,rh+3.076,.567,.79,'deep','dfedge',1,'cap',False,.103,0,0,'cab')
   for a in [-1,1]:
    f.disc('金属扶手',u+.434*a,.139,rh+1.363,.026,1.871,'whitePaint',9)
    for t in [1.359,3.206]:f.box('金属扶手',u+.434*a,.094,rh+t,.061,.202,.072,'steel')
   for t in [1.346,1.119,.883]:f.box('金属扶手',u,.137,rh+t,.824,.268,.049,'gear')
   f.text('东风4 7149',j*8.926,.053,rh+2.053,1.223,.244,'whitePaint','kai',.017)
   f.box('sign',j*6.648,.088,rh+1.223,.574,.167,.236,'railplate')
   f.text('大连',j*6.648,.18,rh+1.331,.37,.141,'white','hei',.013)
  # Motor-room louvres, trunk vents and side windows
  for j,u in enumerate(centers(-6.784,6.784,11)):
   f.box('车身',u,.06,rh+3.04,1.162,.115,.889,'grille')
   for t in (3.056,3.948):f.box('车身',u,.142,rh+t,1.235,.142,.052,'dfedge')
   if j in (4,5,6):
    window(f,u,rh+3.073,1.032,.777,'deep','dfedge',1,sill=False,v=.096,transom=0,detail=1,shade='cab')
    window(f,u,rh+1.986,.826,.556,'deep','dfedge',1,sill=False,v=.016,transom=0,detail=1,shade='cab2')
   else:
    for t in lin(-.537,.537,12):f.box('百叶',u+t,.128,rh+3.077,.026,.046,.802,'steel')
    if j in (0,1,2,8,9,10):
     f.box('百叶',u,.049,rh+1.832,1.096,.105,.785,'grille')
     for t in lin(-.51,.51,12):f.box('百叶',u+t,.123,rh+1.872,.038,.047,.721,'dfedge')
   f.box('车身',u-.618,.105,rh+1.768,.066,.095,2.276,'dfedge')
   f.box('腰线',u-.618,.152,rh+2.727,.067,.035,.156,'stripe')

 for i,x in enumerate([-4.209,-1.716,1.105,4.037]):
  center.disc('车顶',x,0,rh+4.423,1.054,.221,'wheelrim',26)
  center.disc('车顶',x,0,rh+4.641,.95,.065,'grille',28)
  for a in lin(0,TAU,15)[:-1]:
   g['车顶'].line(center.at(x,0),center.at(x+.96*cos(a),.96*sin(a)),rh+4.705,.043,.046,'steel')
  center.disc('车顶',x,0,rh+4.731,.176,.052,'lead',12)
  for r in (.41,.65,.87):g['车顶'].rim(*center.at(x,0),rh+4.726,r,.026,.019,'steel',n=16)
 for s in (-1,1):center.box('车顶',s*6.344,0,rh+4.557,1.245,1.433,.095,'gun')
def wagon(f,z):
 for s in (-1,1):bogie(f.off(4.673*s),z,2)
 f.box('货车',0,0,z+1.063,13.134,3.234,.316,'gear')
 f.box('货车',0,0,z+1.363,13.093,2.923,.179,'boxCar')
 for sig in (-1,1):
  q=f.off(0,1.492*sig,pi if sig<0 else 0)
  q.box('货车',0,0,z+1.401,13.11,.14,2.114,'boxCar')
  q.box('货车',0,.032,z+3.454,13.344,.247,.14,'boxCar2')
  q.box('货车',0,.072,z+1.359,13.223,.125,.196,'gear')
  for j,u in enumerate(lin(-6.473,6.473,12)):
   q.box('货车',u,.112,z+1.386,.172,.231,2.143,'boxCar2')
   q.box('货车',u,.261,z+1.389,.144,.062,.368,'steel')
  for u in [-4.718,.0,4.718]:
   q.box('货车',u,.092,z+2.031,.81,.117,.799,'grille')
   q.box('货车',u,.187,z+2.121,.836,.113,.736,'boxCar2')
  q.box('货车',-5.823,.141,z+2.666,.862,.081,.328,'basalt')
  q.text('C 64',-5.823,.192,z+2.823,.668,.181,'whitePaint','hei',.016)
  q=f.off(6.494*sig,0,-sig*pi/2)
  q.box('货车',0,.048,z+1.335,3.129,.163,2.22,'boxCar')
  q.box('货车',0,.06,z+3.436,3.198,.267,.147,'boxCar2')
  for a in [-1.21,0,1.21]:q.box('货车',a,.162,z+1.389,.174,.144,2.146,'boxCar2')
  q.box('货车',0,.167,z+.912,.389,.821,.27,'iron')
  for h in lin(1.398,3.347,7):q.box('货车',-.861,.283,z+h,.521,.126,.064,'steel')
  for t in [-1.1,-.642]:q.disc('货车',t,.284,z+1.213,.031,2.314,'steel',7)
  q.box('货车',0,.484,z+.723,2.682,.047,.067,'iron')

def trainyard():
 y=242.604;rh=.868
 with G('G01','东风4 7149 · 机车车辆实训场',(-10.832,y),'骑行 00′37″–00′54″｜实训基地报道','按视频第 51 秒所见铭牌和端面装饰重建。车体、司机窗、黄带、侧栅、排障器、轮对与设备分开编辑。')as g:
  g.info['typ']='实训装置'
  locomotive(Frame(g,-10.832,y),rh)
  wagon(Frame(g,10.92,y),rh)
  bogie(Frame(g,24.052,y),rh,3,True)
  g.occupy(rectpts(2.64,y,49.03,3.6))
 with G('G02','机车棚与站台',(3.651,242.654),'骑行 00′37″–00′54″｜卫星与实训基地报道','白色连拱张拉膜、站台标识、钢轨木枕和展示轨道。','实训装置')as g:
  f=Frame(g,3.66,y)
  f.box('floor',0,0,-.209,66.217,4.629,.701,'beds')
  f.box('floor',0,0,.299,65.919,3.721,.218,'riverbank')
  rail(f,65.817,rh)
  for t in [-31.367,31.367]:
   for sig in [-1,1]:f.rod('metal',(t-.546,sig*.744,rh),(t+.07,sig*.744,rh+.934),.098,'wine',7)
   f.box('metal',t+.02,0,rh+.812,.234,2.343,.291,'red')
   for j in range(3):f.box('metal',t+.025,(j-1)*.711,rh+.813,.263,.249,.297,'whitePaint')
  f.box('floor',0,3.723,-.117,66.317,3.964,1.852,'graphitep')
  f.box('floor',0,3.725,1.733,66.417,4.004,.158,'pav')
  f.box('mark',0,2.372,1.894,66.372,.197,.016,'whiteLine')
  f.box('floor',0,-3.995,-.153,66.316,4.266,.688,'path')
  f.box('floor',0,-5.991,.507,66.379,.218,.086,'edge')
  f.box('mark',0,-5.293,.537,65.742,.114,.011,'whiteLine')
  # Platform ends towards the street
  stairs(f.off(-26.633,0,pi),4.518,6.126,.521,4,stringer=None)
  stairs(f.off(23.829,0,pi),5.114,6.126,.521,4,stringer=None)
  for i in (-1,1):stairs(f.off(i*33.109,3.824,-i*pi/2),3.369,.0,1.891,12,.293,rail=False)
  # Fabric vault, divided into shallow bays in the long direction. Cast shadows form the roof rhythm.
  for j,u in enumerate(lin(-29.75,29.75,10)):
   for v,b in ((-3.778,.464),(4.648,1.807)):
    f.disc('厂棚',u,v,b,.249,.227,'lead',12)
    f.disc('厂棚',u,v,b+.17,.136,6.348-b,'white',16)
    f.disc('厂棚',u,v,6.22,.198,.308,'alu',12)
    f.rod('厂棚',(u,v,5.808),(u,.0,6.516),.059,'edge',7)
    if j:f.rod('厂棚',(u,v,5.83),(u-1.449,v,6.475),.067,'porcelain',7)
    if j<9:f.rod('厂棚',(u,v,5.83),(u+1.449,v,6.475),.067,'porcelain',7)
   f.box('厂棚',u,.435,6.358,.119,10.42,.173,'alu')
   f.disc('厂棚',u,.436,6.454,.056,.894,'inox',7)
  for v in (-4.688,5.548):f.box('厂棚',0,v,6.372,59.711,.131,.157,'white')
  for i in range(9):
   u=-29.75+59.5/9*(i+.5);q=f.off(u,.409)
   vault(q,59.5/9+.021,10.336,6.482,.694,'厂棚','membrane','porcelain',n=10,m=4,frame=.043)
   q.box('lamp',0,-1.826,6.378,.969,.267,.143,'lamp')
  # Channel, railing and station name
  f.box('floor',0,-6.978,-.126,66.238,.586,.194,'gutter')
  for t in centers(-32.92,32.92,213):f.box('metal',t,-6.978,.067,.114,.559,.036,'lead')
  fence(f,2.892,-7.721,.03,58.53,1.025,'inox',post=2.17,pitch=.162)
  for s in [-1,1]:
   f.box('mark',0,3.83+s*.437,1.891,60.251,.041,.019,'joint')
  f.footprint(0,.02,67.02,15.816)
  for u in [-25.342,21.531]:
   e=f.off(u,5.204,pi)
   for sig in (-1,1):e.disc('sign',sig*2.427,0,1.849,.074,3.108,'inox',9)
   e.box('sign',0,0,3.789,5.337,.169,1.133,'white')
   for a in (0,pi):
    d=e.off(0,0,a)
    d.box('sign',0,.094,3.821,5.279,.063,.245,'stationBlue')
    d.text('石家庄铁道大学站',0,.104,4.61,4.399,.403,'black','hei',.028)
    d.text('SHIJIAZHUANG TIEDAO UNIVERSITY',0,.105,4.247,4.158,.134,'iron','hei',.021)
  for u in [-18.978,2.964,19.769]:
   s=f.off(u,-5.671,pi)
   s.box('sign',0,0,.522,.129,.197,1.407,'lead')
   s.box('sign',0,0,1.66,2.248,.112,.887,'whitePaint')
   s.box('sign',0,.071,2.246,2.286,.057,.347,'stationBlue')
   s.text('机车车辆实训场',0,.113,2.406,1.859,.208,'white','hei',.018)
   for t in lin(1.789,2.151,5):s.box('sign',0,.077,t,1.867,.025,.023,'slate')

def bridges():
 y=227.934
 with G('G03','桥梁实训场 · 钢拱桥与斜拉桥',(-1.501,y),'骑行 00′35″–00′49″｜卫星与实训基地报道','两条拱肋、吊杆、偏置塔柱、两侧拉索。轨道沿两段相接，桥面两侧可见防护栏。','实训装置')as g:
  x=-2.873;w=62.688;t=1.392
  f=Frame(g,x,y,-.035)
  f.footprint(0,0,w+3.111,7.951)
  for a,b in [(-w*.5,.435),(.435,w*.5)]:
   c=(a+b)/2
   f.box('桥面',c,0,.578,b-a-.04,3.83,.443,'beam')
   f.box('桥面',c,0,.953,b-a-.013,4.893,.122,'bridge')
   for s in [-1,1]:
    f.box('桥面',c,2.071*s,.221,b-a-.071,.181,.84,'grayblue')
    f.box('桥面',c,2.071*s,.181,b-a-.027,.311,.12,'beam')
    f.box('rails',c,s*2.317,.996,b-a,.201,.2,'beam')
    for z in lin(1.262,2.095,5):f.rod('rails',(a,s*2.299,z),(b,s*2.299,z),.037 if z<2 else .055,'bridge',7)
    for u in lin(a,b,round((b-a)/1.576)+1):f.box('rails',u,s*2.279,1.089,.078,.103,1.064,'bridge')
   for u in lin(a+.291,b-.353,round((b-a)/1.36)):
    f.box('桥面',u,0,.451,.176,4.197,.374,'slate')
  rail(f,w,t,True)
  for u in (-30.746,-19.848,.389,4.431,26.827,30.761):
   for s in [-1,1]:f.disc('桥墩',u,s*1.443,-.095,.553,.679,'pale',10)
   f.box('桥墩',u,0,.483,1.413,4.792,.203,'silver')
  # Through arch over the eastern half of the teaching deck
  for sig in (-1,1):
   arc0=[(u,2.018*sig,1.103+4.409*(1-((u-14.665)/11.168)**2))for u in lin(3.497,25.833,41)]
   g['拱肋'].tube([[f.p(u,v+dv,z+dz)for dv,dz in [(-.181,-.225),(.181,-.225),(.181,.225),(-.181,.225)]]for u,v,z in arc0],'beam')
   for i,(u,v,z)in enumerate(arc0):
    if i%5==0 and i and i<40:
     f.disc('吊杆与拉索',u,v,1.037,.041,z-.99,'bridge',9)
     f.disc('吊杆与拉索',u,v,z-.131,.077,.357,'slate',9)
     f.disc('吊杆与拉索',u,v,1.121,.09,.372,'slate',9)
    if i<40:
     b=arc0[i+1]
     f.rod('拱肋',(u,v+.162*sig,z+.211),(b[0],b[1]+.162*sig,b[2]+.211),.041,'bridge',5)
  for u in (9.212,14.688,20.099):
   z=1.103+4.409*(1-((u-14.665)/11.168)**2)
   f.box('拱肋',u,0,z-.09,.297,4.149,.171,'beam')
  # The leaning western tower has a clear opening through it
  for s in (-1,1):
   def pylon(t):return (-19.831-1.183*t,s*(2.402-.729*t),.469+8.011*t)
   a,b=pylon(0),pylon(1)
   g['斜拉塔'].tube([[f.p(u+dx,v+dy,z)for dx,dy in rectpts(0,0,w0,.478)]for (u,v,z),w0 in [(a,1.161),(b,.461)]],'bridge')
   for j in range(5):
    u,v,z=pylon(.936-j*.043)
    for end in [-13.225+j*2.693,-24.01-j*1.309]:
     f.rod('吊杆与拉索',(u,v,z),(end,2.048*s,1.132),.034,'bridge',8)
     f.rod('吊杆与拉索',(end,2.048*s,1.151),(end+(u-end)*.061,2.047*s,1.151+(z-1.151)*.061),.066,'steel',8)
   f.box('斜拉塔',a[0],a[1],.421,1.332,.776,1.171,'silver')
  f.box('斜拉塔',-20.851,0,7.379,.521,3.714,.426,'bridge')
  # Access steps, inspection handrails
  for sig in (-1,1):
   q=f.off(sig*w/2,0,-sig*pi/2)
   stairs(q,4.639,0,1.082,7)
  for v in [-3.826,3.826]:
   fence(f,-1.153,v,.006,54.189,.989,'inox',2.032,.167)
   f.box('floor',-.731,v,-.081,55.619,.183,.166,'kerb')

def depot():
 with G('G04','线路、信号与道岔实训区',(-3.28,211.518),'实训基地报道｜校区影像｜骑行 00′35″','有砟和无砟区段、信号机、轨道分岔及蓝顶廊棚。展示细节按实训主题近似。','实训装置')as g:
  f=Frame(g,-4.236,212.648,-.029)
  f.box('floor',0,.0,-.124,48.098,14.916,.246,'graypav')
  f.footprint(0,0,48.37,14.96)
  f.box('floor',0,4.772,.108,47.98,3.65,.259,'beds')
  rail(f,46.729,.705,False,4.712)
  rail(f,44.64,.597,True,-1.621)
  for v in [-.752,.752]:
   pts=[f.at(15-30*t,4.712+v-6.339*(3*t*t-2*t*t*t)) for t in lin(0,1,45)]
   g['metal'].path(pts,.443,.092,.157,'wheelrim')
   for j,(x,y)in enumerate(pts):
    if j%2:continue
    g['floor'].box(x,y,.143,.214,1.576,.307,'riverbank')
  for tx,yy in [(-20.63,2.166),(20.226,.465),(-11.669,2.211)]:
   q=f.off(tx,yy,pi/2 if tx>0 else -pi/2)
   q.disc('信号',0,0,.103,.313,.388,'granite',12)
   q.disc('信号',0,0,.477,.083,4.321,'silver',10)
   q.box('信号',0,.142,3.294,.558,.156,1.429,'black')
   for j,cs in enumerate(('tealpaint','safety','red')):
    z=3.588+.424*j
    q.rod('信号',(0,.186,z),(0,.267,z),.166,'iron',16)
    q.rod('信号',(0,.265,z),(0,.289,z),.127,cs,16)
    q.box('信号',0,.319,z+.173,.381,.398,.043,'gun')
   for u in (-.19,.19):q.disc('信号',u,-.391,.183,.021,4.09,'lead',6)
   for t in lin(.532,3.868,12):q.box('信号',0,-.39,t,.391,.059,.046,'lead')
  for u in lin(-21.58,21.58,8):
   for v in (-5.765,.598):f.disc('蓝棚',u,v,.058,.121,4.213,'alu',10)
  vault(f.off(0,-2.582,pi/2),7.51,44.043,4.26,.616,'蓝棚','roofblue','alu',10,15,.056)
  for u in lin(-21.51,21.51,6):
   f.disc('接触网',u,6.969,.097,.117,5.571,'slate',9)
   f.rod('接触网',(u,6.961,5.5),(u,4.282,4.728),.036,'steel')
   f.rod('接触网',(u,6.958,4.727),(u,4.282,4.728),.033,'steel')
  for z in (4.672,5.116):f.rod('接触网',(-21.52,4.472,z),(21.52,4.472,z),.018,'iron',5)
  g['floor'].box(-3.713,227.384,-.305,63.023,26.31,.277,'gravel')
 with G('G05','西南实训配楼与停车院',(63.22,225.64),'VR 01、02｜屋面影像｜骑行 00′28″','北侧教学配楼、西侧简易车间和围合的后勤小院。')as g:
  f,t=wing(g,62.316,204.89,62.665,10.828,4,3.227,.582,'living','cream',bays=17,endbays=2,air=.5,plinth='granite',skip={'N':lambda j,i,t:i==0 and abs(t)<2.61})
  entry(f['N'],0,6.476,.572,1.575,'',h=2.678,frame='beige',face='sand',doorW=3.747)
  for u in (-12.24,13.256):plant(Frame(g,62.3,204.9),u,0,t+.124,5.393,3.854,2.274,'beige')
  a,t=wing(g,39.26,225.619,30.706,17.562,1,5.173,.212,'broad','cream',pi/2,'SN','E',bays=6,endbays=3,air=0,shade='tile',hp=1.267,roof='hip')
  q=a['N']
  for u in (-9.981,.0,9.981):
   q.box('door',u,.265,.01,4.828,.405,4.219,'lead')
   for j in range(21):q.box('door',u,.483,.267+.173*j,4.741,.064,.051,'silver')
  ss,H=wing(g,73.852,252.745,46.207,10.836,4,3.421,.612,'living','shell',front='NS',bays=13,air=.437,shade='asphalt',skip={'N':lambda j,i,t:i==0 and abs(t)<2.452})
  entry(ss['N'],0,6.258,.563,2.71,'',h=2.926,col='round')
  for sig in (-1,1):
   wing(g,73.836+sig*19.86,244.58,7.541,6.353,4,3.426,.584,'old','shell',front='N',sides='WE',air=.149,endbays=1,bays=2)
  for t in lin(54.663,87.116,8):g['metal'].disc(t,212.364,.0,.062,3.316,'lead',8)
  g['roof'].box(70.9,214.234,3.281,34.231,4.474,.242,'roofblue')
  g.occupy(rectpts(70.9,214.233,34.231,4.474))
 with G('G06','西区生活配楼与临街店面',(-78.39,170.311),'骑行 00′55″｜校园图局部｜卫星影像','西区小院北侧的生活配套楼与沿街店面。局部用途未核实，按影像体量补全。')as g:
  fs,h=wing(g,-79.351,169.741,41.831,10.652,3,3.376,.247,'old','cream',front='S',sides='WE',bays=13,air=.426,hp=.826,shade='asphalt')
  f=fs['N']
  for t in lin(-18.171,18.171,7):
   doors(f.off(t),5.644,.181,2.845,.241,3,'deep')
   f.box('door',t,.36,3.009,6.071,.918,.828,'porcelain')
  for j,st in enumerate(['文印','便民服务','校园超市']):f.text(st,-17.418+11.825*j,.849,3.456,3.836,.507,'wine','hei')
  for j in range(2):band(f,0,4.561+j*3.132,40.239,1.923,29,'window','alu',.137)
  for s in [-1,1]:plant(Frame(g,-79.123,169.712),s*12.116,.271,h+.13,6.434,5.018,1.737,'beige')
  wing(g,-55.163,170.349,7.372,13.866,2,3.718,.469,'tiny','sand',bays=2,air=.129,shade='roofblue')
  g['roof'].box(-79.154,179.265,2.471,38.181,3.739,.258,'roofblue')
  for t in lin(-98.043,-60.335,14):g['metal'].disc(t,179.241,.0,.061,2.482,'lead',7)
  g.occupy(rectpts(-79.154,179.265,38.181,3.754))

"""North Second Ring entrance. Public-facing details based on scenes 02, 09 and 10."""
from finekit import *
from eastgate import rocks
sides=(-1,1)
def blue_board(q,s):
 # Both panels give directions relative to the person standing in front of the sign.
 k='stairBlue'
 for a in [-1,1]:q.box('指路牌立柱',a*.057,0,.004,.053,.084,2.557,'steelBright')
 for j,z in enumerate([2.122,1.251]):
  q.box('指路牌',0,.046,z-.434,.936,.117,.863,'signNavy')
  reveal(q,0,.106,z-.426,.931,.849,'steelBright',.026,.029,'指路牌')
  q.text('非机动车道' if j else '机动车道',0,.129,z+.236,.824,.221,'whitePaint','hei',.012)
  a=s*(1 if j else -1)
  pts=[(-.274,.158),(-.183,.229),(.184,-.071),(.206,.071),(.296,-.031),(.296,-.298),(.018,-.283),(-.072,-.195),(.079,-.165)]
  uprofile(q,'反光箭头',[(a*x,z-.136+y*.836)for x,y in pts],.126,.009,'whitePaint')
 q.box('指路牌底座',0,.032,.0,.767,.49,.039,'steelDull')
 for t in sides:
  q.rod('指路牌底座',(0,0,.688),(t*.329,-.202,.046),.024,'steelBright',6)
def camera(q,u,v,z,alt=.207):
 q.box('门岗摄像机',u,v,z,.121,.131,.156,'steelDull')
 q.rod('门岗摄像机',(u,v,z+.083),(u,v+.317,z+.082),.014,'steelBright',8)
 q.rod('门岗摄像机',(u,v+.176,z+.134),(u,v+.456,z+alt),.077,'alloyLite',12,.062)
 q.rod('门岗摄像机',(u,v+.454,z+alt),(u,v+.479,z+alt),.044,'alloyDark',12)
def boom(q,s):
 q.box('道闸机座',0,0,.024,.449,.433,1.05,'brassTile')
 q.box('道闸机座',0,0,.034,.474,.466,.103,'teaBronze')
 q.box('道闸机座',0,0,1.051,.451,.459,.267,'stairGold')
 q.box('道闸机座',0,.235,.653,.368,.014,.151,'shadowGray')
 q.rod('升降闸杆',(0,-.243,.918),(0,.237,.918),.103,'steelDull',12)
 q.box('升降闸杆',-s*1.928,.244,.884,3.882,.093,.087,'stairGold')
 for t in range(6):
  q.box('升降闸杆',-s*(.304+t*.649),.248,.889,.254,.106,.077,'noticeRed')
 q.box('识别机',0,.029,1.316,.231,.267,.276,'alloyDark')
 if s>0:
  q.box('识别机',0,.201,.156,.461,.158,1.042,'footBlack')
  q.box('识别机',0,.297,.846,.397,.044,.307,'matteGreen')
  q.box('识别机',0,.278,.216,.382,.08,.531,'whitePaint')
  q.rod('识别机',(0,.312,.551),(0,.339,.551),.157,'noticeRed',28)
  q.rod('识别机',(0,.339,.551),(0,.349,.551),.124,'whitePaint',28)
  q.text('停',0,.358,.558,.177,.179,'footBlack','hei',.013)
  q.text('请刷卡',0,.324,.298,.306,.087,'noticeRed','hei',.009)
 else:
  q.box('识别机',0,.013,1.596,.232,.242,.033,'steelBright')
 camera(q,0,.118,1.437,.073)
def gate(g):
 g.info.update(precision=True,desc='北二环南门。沿用西门原作的校名字形，内侧素石额枋。红褐色石柱、门卫窗、不锈钢伸缩门、分道牌、行车读卡区和隔离护栏分件建模。')
 t=Frame(g,169,257)
 for d in [-1,1]:
  q=t.off(0,3.042*d,0 if d>0 else pi)
  q.box('门廊横梁',0,.002,4.238,9.478,.869,.771,'portRed')
  q.box('门廊檐底',0,.004,4.182,8.636,.638,.068,'flatPanel')
  q.box('门廊檐底',0,.168,4.057,.532,.411,.153,'iron')
  camera(q,0,.334,4.027,.022)
  for s in sides:
   x=s*4.852
   q.box('石柱阴缝',x,.938 if d>0 else 1.929,.188,.163,.225,5.362,'redEdge')
   for u in [-.347,.347]:
    q.box('石柱正面',x+u,.882 if d>0 else 1.903,.238,.578,.194,5.38,'portRed')
   q.box('石柱基础',x,.195 if d>0 else 1.249,.006,1.295,1.686,.253,'baseShale')
   for z in [.892,2.245,3.636,4.872]:
    q.box('石材分缝',x,.984 if d>0 else 2.008,z,1.228,.017,.014,'teaBronze')
   q.box('门廊横梁',s*8.521,-.437,3.676,6.529,.669,.814,'portRed')
   for u in (6.13,10.031):downlight(q,s*u,-.234,3.666,.136)
   q.box('外柱石材',s*8.489,1.738,7.302,2.062,.191,.716,'gateGrid')
   q.box('塔冠压顶',s*8.488,.688,7.966,2.116,2.115,.094,'whiteGranite')
   q.box('外柱石材',s*8.494,1.672,.284,2.019,.122,3.589,'gateGrid')
   q.box('外柱石材',s*8.486,1.622,3.827,.481,.283,1.811,'gateGrid')
  if d<0:
   blue_board(t.off(-6.271,-5.71,pi),-1)
   redstop=t.off(3.976,-6.163,pi)
   redstop.disc('道闸机座',0,0,.011,.144,.884,'stairGold',10)
 # Small service wings and retractable pedestrian gates.
 for s in sides:
  rocks(t,17.62*s,5.363,.032,5.896,.947,N=3)
  t.box('值班窗',s*15.263,5.348,1.137,.792,.087,1.524,'alloyDark')
  sash(t,s*15.263,5.438,1.148,.77,1.511,2,(.735,),'shop','steelDull',None,bar=.024,back=None)
  t.box('值班窗',s*15.263,5.46,1.073,.861,.361,.083,'pebble')
  t.box('石材饰面',s*17.587,5.362,7.083,5.763,.601,.625,'gateGrid')
  t.box('石材饰面',s*20.421,5.336,.954,.641,.618,6.669,'gateGrid')
  t.box('值班玻璃门',s*13.099,4.574,.061,3.052,.189,.886,'portRed')
  for a in range(13):
   u=s*(9.55+a*.153)
   t.disc('伸缩门',u,3.863,.142,.024,1.532,'steelBright',8)
   if a!=12:
    for j in [-1,1]:
     t.rod('伸缩门',(u,3.868,.866+j*.688),(u+s*.157,3.868,.866-j*.688),.018,'steelDull',6)
   if not a%3:t.rod('伸缩门',(u,3.724,.131),(u,4.01,.131),.077,'footBlack',10)
  for z in [.172,1.647]:t.rod('伸缩门',(9.519*s,3.868,z),(11.397*s,3.868,z),.033,'steelBright',8)
  # Small door plaques and monitors, aligned with the approach.
  if s<0:
   nameplate(t,'17',s*8.501,4.773,3.063,.589,.416,'teaBronze','metalGold','hei',.066,'plain',.63)
   notice(t,-8.685,4.788,1.504,.516,.794,'whitePaint','noticeRed')
   notice(t,-8.073,4.795,1.659,.542,.954,'noticeRed','ivoryText')
   notice(t,-4.87,4.086,1.498,.519,.808,'whitePaint','signAqua')
  nameplate(t,'治安岗亭',s*8.485,4.773,2.398,.859,.457,'teaBronze','metalGold','hei',.071,'plain',.359)
  camera(t,s*9.156,4.776,2.816,.038)
  blue_board(t.off(s*5.993,5.801),s)
  boom(t.off(s*3.968,4.424),s)
  t.box('护栏底托',s*4.427,7.129,.013,.104,6.628,.083,'steelDull')
  for y in [3.971,6.776,10.346]:
   t.box('护栏底托',s*4.424,y,.032,.534,.129,.065,'steelDull')
   t.rod('护栏底托',(s*4.432,y,.66),(s*4.674,y,.086),.027,'alloyLite',6)
  # Inbound arrow points towards campus. The other curves out through the exit.
  p=[(-.141,-1.729),(.141,-1.729),(.141,.514),(.518,.514),(0,1.669),(-.518,.514),(-.141,.514)]
  t.poly('地面箭头',[(2.163*s+x-.65*max(y-.091,0)*(s<0),6.803-s*y)for x,y in p],.022,.009,'whiteLine')
  t.box('地感线圈',s*2.124,2.076,.021,3.317,.028,.005,'shadowGray')
 # Driveway marking is true horizontal type, using the same font outline as vertical signs.
 t.text('读 卡 区',2.147,9.511,.031,2.248,.714,'whiteLine','hei',.005)
 g.info['labels'][-1]['basis']=[[1,0,0],[0,-1,0],[0,0,1]]
 pts=[(.747,9.108),(.955,8.881),(3.373,8.881),(3.63,9.123),(3.63,9.948),(3.371,10.152),(.979,10.152),(.747,9.942)]
 # Eight mitred lengths retain a clean outline through the chamfered ends.
 def offset(a,b,c):
  ux,uy=unit(sub(b,a));vx,vy=unit(sub(c,b))
  k=.057/(1+ux*vx+uy*vy)
  return [(b[0]-j*(uy+vy)*k,b[1]+j*(ux+vx)*k) for j in [-1,1]]
 mitres=[offset(pts[i-1],p,pts[(i+1)%8]) for i,p in enumerate(pts)]
 for (a,b),(c,d) in pairs(mitres):
  t.poly('卡区标线',[a,c,d,b],.024,.007,'stairGold')
 for i,u in enumerate(centers(-4.141,4.141,20)):
  t.box('门内减速带',u,.712,.019,.407,.316,.041,'stairGold' if i%2 else 'footBlack')
  for x in [-.11,.11]:t.disc('道钉',u+x,.711,.058,.026,.009,'steelBright',8)

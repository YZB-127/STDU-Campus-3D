"""B02 · Foundation Teaching Building.
The two gridded window fields, the blind gables, centre bays and the two
entrances are built separately. The point of origin and Z datum are shared
with the campus. Model dimensions are estimates, not drawings for construction.
"""
from finekit import *
E=360.10;S=25.4;W=77.54;D=22.68
B=1.294;R=3.935;TOP=B+19*R;CROWN=TOP+2.348
C=15.97;PITCH=2.085
# Width over 10 bays plus the edges, repeated on both faces.
BW=22.574;MID=2*C-BW;EDGE=C+BW/2
PB=1.516;PH=4.266;PT=PB+6*PH
sides=(-1,1)
def tower_grid(f,z,N,H,wide=False,reverse=False):
 pitch=1.954 if wide else PITCH
 W0=20.907 if wide else BW
 offset=.018 if wide else 0
 pane=.15+offset;face=.839 if wide else 1.034;recess=-.281
 finish='beigeSlab' if wide else 'travertine'
 Z=z+N*H
 # The glass is set well behind the stone. The piers, headers and sill returns have thickness.
 f.box('窗洞内衬',0,-.535,z-.193,W0-.072,.713,N*H+.323,'inside')
 for j,u in enumerate(lin(-pitch*5,pitch*5,11)):
  d=.496 if j%2==0 else .411
  if j in [0,10]:
   d=(W0-10*pitch)/2+.201
   u=(1 if j else -1)*(W0/2-d*.5)
  course(f,u-d/2,u+d/2,z-.246,Z+.005,recess,face,finish,'窗间石柱')
  if j%2==0 and j not in [0,10]:
   f.box('石材竖缝',u,face+.001,z-.198,.012,.01,N*H+.201,'jamb')
  # Horizontal return joints are continuous across the shadow side.
  if j in [0,2,4,6,8,10]:
   for i in range(N):
    f.box('石材横缝',u,face+.003,z+H*(i+.503),d-.014,.012,.012,'jamb')
 for level in range(N):
  low=z+H*level
  for j,u in enumerate(centers(-pitch*5,pitch*5,10)):
   if reverse:j=9-j
   vent=j in [0,1,4,5,8,9]
   x=u+(.019 if j%2==0 else -.019)
   ww=pitch-.431
   height=H-(.986 if vent else .476)
   sill=low+(.742 if vent else .239)
   # Paired opaque spandrel vents below three of the five pairs of windows.
   course(f,x-ww/2-.022,x+ww/2+.022,low-.235,low+.203,recess,face-.024,finish,'石材层间梁')
   if vent:
    f.box('百叶底衬',x,.067,low+.165,ww+.028,.682,.641,'darkSill')
    louver(f,x,.566,low+.201,ww-.023,.476,5,'steelDull','层间通风百叶',.15)
    f.box('百叶压边',x,.513,low+.663,ww+.042,.904,.093,'ivoryRock')
   else:
    f.box('窗下磨砂板',x,pane+.028,sill+.05,ww-.084,.026,.556,'milk')
   shade=rand.choice(['jiSash','jiSash','jiSilver','skygrey','jiSilver'])
   # Most openings have a pair of pale curtains; leave a few dark for depth.
   style=rand.choices(['ivoryVeil','silverVeil','sandVeil','drapeStripe',None],[38,19,11,7,25])[0]
   sash(f,x,pane,sill,ww,height,2,(.697,.882) if vent else (.189,.728,.887),shade,'alloyDark',style,
        openAt=-1,back=None,part='主楼铝窗',bar=.046,detail=int(wide or level%5==0))
   # Full-depth stone return below sill and a folded metal drip.
   f.box('窗台泛水',x,(face+pane)/2,sill-.056,ww+.058,face-pane+.057,.055,'steelDull')
   f.box('窗台泛水',x,face-.019,sill-.087,ww+.048,.063,.081,'pebble')
   if not vent:
    f.box('窗下内栏',x,pane-.104,sill+.862,ww,.038,.043,'steelBright')
   if wide or level<3:
    for a in (-1,1):
     f.box('窗扇执手',x+.086*a,pane+.119,sill+1.07,.016,.037,.18,'steelDull')
     f.box('窗扇执手',x+.042*a,pane+.091,sill+1.18,.099,.065,.028,'steelDull')
 # Lower apron and crown measured independently from the central and side elevations.
 course(f,-W0/2,W0/2,z-.492,z-.214,recess,face+.008,finish,'石材层间梁')
 height=1.389 if wide else 2.348
 course(f,-W0*.5-.021,W0*.5+.021,Z-.244,Z+height,-1.47,face+.013,finish,'主楼檐墙')
 f.box('檐墙压顶',0,-.192,Z+height,W0+.113,2.598,.091,'stoneEdge')
 f.box('檐口滴线',0,face-.028,Z+height-.121,W0+.042,.108,.052,'sandBlock')
def north_lower(f,sg):
 # Five-storey stone screen, tall blue slot and rows of lower paired lecture bays.
 # All u positions are absolute on the north elevation before mirroring.
 top=B+R*5
 for i in range(3):
  z=B+i*R
  for j,x in enumerate([sg*(18.805+3.84*j) for j in range(5)]):
   sash(f,x,-.453,z+.374,3.131,3.214,3,(.20,.738),'jiSash','alloyDark',('ivoryVeil','silverVeil'),bar=.065)
   f.box('玻璃窗台',x,-.04,z+.162,3.223,1.053,.219,'beigeSlab')
   f.box('玻璃窗台',x,-.015,z+3.573,3.243,.941,.469,'beigeSlab')
 for j,x in enumerate(lin(16.886,36.086,6)):
  f.box('北楼墙垛',sg*x,-.028,B-.16,.749,1.202,3*R+.39,'beigeSlab')
 f.box('北楼墙垛',sg*37.319,-.218,B-.106,2.91,1.62,5*R+.109,'beigeSlab')
 # Narrow vertical slots in the two storeys immediately above the main porch.
 for j,x in enumerate([18.803,22.646,26.489,30.332,34.175]):
  for k in range(2):
   z=B+(k+3)*R
   sash(f,sg*x,-.375,z-.147,1.837,R+.076,2,(.24,.672),'jiSilver','alloyDark',k==1 and j%2,bar=.064)
  f.box('北楼腰线',sg*x,-.057,B+R*3-.033,3.861,1.073,.695,'beigeSlab')
  f.box('北楼腰线',sg*x,-.057,top-.678,3.861,1.064,.603,'beigeSlab')
 for j,x in enumerate(lin(16.883,36.093,6)):f.box('北楼墙垛',sg*x,-.035,B+3*R+.014,2.031,1.112,R*2-.016,'beigeSlab')
 curtainwall(f,14.752*sg,-.667,B+.022,2.512,5*R-.395,3,17,['jiLake','jiLake','jiSilver','jiLake'],'alloyDark',.036)
 for x in [16.284,13.289]:f.box('竖向玻璃收边',sg*x,-.187,B-.098,.66,1.387,R*5+.142,'beigeSlab')
 f.box('北楼腰线',sg*25.881,-.142,B-.374,25.834,1.399,.517,'beigeSlab')
 for i in range(4):
  louver(f,sg*(19.529+4.724*i),.112,.276,1.027,.33,4,'steelDull')
def tower_ends(f,s,north=False):
 # Three deeply separated stone fins at either end of the front elevations.
 t=5 if north else 0;bottom=B+t*R;N=18-t
 pitch=(W/2-EDGE)/3
 for j in range(3):
  u=EDGE+j*pitch;ww=1.733 if j==0 else 1.359
  center=u+ww*.5
  depth=1.313+j*.159
  width=pitch-ww
  course(f,s*(u+ww) if s>0 else -u-pitch,s*(u+pitch) if s>0 else -u-ww,bottom-.36,TOP-R+.721,-1.174,depth,'travertine','端部石翼')
  for i in range(N):
   z=bottom+R*i
   sash(f,s*center,-.586,z+.277,ww+.057,R-.577,2,(.697,.881),'jiSilver','alloyDark',rand.random()>.48,bar=.047,detail=0)
   f.box('翼间窗台',s*center,-.138,z-.059,ww+.014,1.572,.315,'sunBlock')
   f.box('翼间窗台',s*center,.668,z+.168,ww+.079,.076,.079,'pebble')
   if j<2:
    for x in [-1,1]:
     f.box('遮阳板金属收口',s*center+x*(ww-.079)/2,-.257,z+.262,.065,.691,R-.337,'teaBronze')
  f.box('端部压顶',s*(u+ww+width/2),.186,TOP-R+.715,width+.082,2.64+.19*j,.117,'pebble')
  f.box('檐墙上槛',s*center,-.582,TOP-R-.307,ww+.012,1.201,.479,'beigeSlab')
def north_middle(f):
 # The north looks through four paired office windows, never the broad blue curtain wall on the south.
 z=B+5*R;W0=MID
 for i in range(5,19):
  zz=B+i*R
  count=4 if i<15 else 6
  ww=1.735 if count==4 else 1.003
  xs=[-3.008,-1.116,1.116,3.008] if count==4 else [-3.652,-2.391,-1.131,1.131,2.391,3.652]
  opens=[]
  for j,x in enumerate(xs):
   low=zz+(.701 if count==4 else -.047)
   h=2.619 if count==4 else R-.009
   opens.append((x,ww,low,low+h))
   sash(f,x,-.723,low,ww,h,2 if count==4 else 1,(.70,),'jiSilver','alloyDark',j%2==1,bar=.054,detail=0)
  infill(f,0,W0+.026,zz-.054,zz+R-.057,-.344,.673,'beigeSlab',opens,'北面中窗')
 f.box('北面中窗',0,-.713,TOP-.097,W0+.096,1.357,1.04,'travertine')
 # A lower band of vertical windows across the entry and above the arch.
 z0=B+2*R-.132
 for i in range(3):
  zz=z0+i*R
  xs=lin(-11.586,11.586,9)
  op=[]
  for j,x in enumerate(xs):
   low=zz+(.625 if i==0 else .013);ht=R-(.814 if i==0 else .046)
   op.append((x,1.771,low,low+ht))
   sash(f,x,-.62,low,1.771,ht,2,(.244,.672),'jiSilver','alloyDark',j%3==0,bar=.055)
  infill(f,0,26.41,zz,zz+R-.003,.227,1.012,'beigeSlab',op,'北面中窗')
 for i in [-1,1]:
  f.box('北厅内框',i*8.481,.474,9.26,.716,.927,3.947,'beigeSlab')
 f.box('北厅内框',0,.499,12.834,17.502,.94,.716,'beigeSlab')
 f.box('北厅内框',0,.101,z0+3*R-.26,26.171,.92,.381,'beigeSlab')
def south_middle(f):
 # Double-height glazing fields are separated by six projecting stone beams.
 w=MID+.016
 for i in range(9):
  z=B+2*i*R
  f.box('双层腰梁',0,-.264,z-.271,w,1.546,1.087,'travertine')
  f.box('双层腰梁压边',0,.491,z+.815,w+.062,.139,.083,'stoneEdge')
  color=['jiBlue','jiLake','jiBlue','jiBlue','jiLake','jiBlue']
  curtainwall(f,0,-.712,z+.909,w,R*2-1.181,7,5,color,'alloyDark',.054,'中区幕墙明框',False,shift=i)
  f.box('连廊暗部',0,-1.763,z+.503,w,.201,2*R-.162,'inside')
  for h in [R-.354,2*R-.447]:
   f.box('连廊楼板',0,-1.213,z+h,w-.048,.922,.33,'blueStone')
   for s in [-1,1]:
    f.box('连廊竖柱',s*3.178,-1.297,z+h-R+.13,.228,.454,R-.337,'steelDull')
  for x in lin(-3.751,3.751,5):
   f.box('连廊灯带',x,-1.607,z+R-.41,.734,.201,.064,'lamp')
 f.box('双层腰梁',0,-.267,TOP-R-.266,w,1.547,1.129,'travertine')
 curtainwall(f,0,-.746,TOP-R+.917,w,1.169,8,1,'jiSilver','alloyDark')
 f.box('双层腰梁',0,-.51,TOP-R+2.04,w,1.607,1.932,'travertine')
def gable(f):
 z=B;h=TOP-R+.683
 f.box('山墙',0,-.438,-.061,D,1.367,h+.07,'travertine')
 for s in sides:
  f.box('山墙侧边柱',s*10.147,.136,.011,2.539,.679,h,'beigeSlab')
  for i in range(18):
   low=z+i*R+1.576
   sash(f,s*8.435,.298,low,1.427,.531,2,(),'jiLake','steelDull',None,back=None,bar=.033)
   f.box('侧向窗台',s*8.435,.371,low-.122,1.671,.451,.125,'pebble')
 for t in lin(-6.494,6.494,13):
  f.box('山墙竖肋',t,.553,z,.318,.717,h-z-3.748,'beigeSlab')
 for i in range(18):
  low=z+R*i
  f.box('山墙横向拉结',0,.307,low+.947,14.896,.153,.151,'stone')
  f.box('山墙横向拉结',0,.312,low+1.544,14.896,.171,.213,'stone')
 for s in sides:sash(f,.745*s,.416,h-3.017,.84,1.968,1,(.591,),'jiLake','alloyDark')
 f.box('山墙压顶',0,.311,h-4.019,14.603,.912,.622,'beigeSlab')

def stone_bowl(f,u,v):
 # Stepped plinth, fluted shallow stone bowl and compact seasonal planting.
 f.box('花钵石座',u,v,.011,1.13,1.13,.534,'pebble')
 f.box('花钵石座',u,v,.487,1.211,1.211,.113,'whiteGranite')
 f.disc('花钵石座',u,v,.598,.391,.147,'whiteGranite',24,.521)
 f.disc('石钵',u,v,.732,.437,.316,'pebble',28,.816)
 f.disc('石钵',u,v,1.026,.853,.114,'whiteGranite',28,.897)
 f.disc('石钵',u,v,1.136,.769,.023,'earth',28)
 for j in range(24):
  a=j*pi/12
  f.rod('石钵凹槽',(u+.473*cos(a),v+.473*sin(a),.753),(u+.829*cos(a),v+.829*sin(a),1.059),.056,'whiteGranite',6,.085)
 for j in range(47):
  a=j*2.39996;r=.701*sqrt(j/46)
  x=u+r*cos(a);y=v+r*sin(a);z=1.311-.16*r*r
  f.g['钵内花叶'].ball(*f.p(x,y,z-.089),.14,.14,.105,'privet' if j%3 else 'hedge',6,3,.16)
  f.g['钵内花叶'].ball(*f.p(x,y,z),.062,.061,.063,rand.choice(['flower','marigold','rose','flower']),6,3,.25)
def north_porch(f):
 b=B;w=23.773;opening=18.606;D=6.43
 # Side glazing full-height at either end, and a gently recessed central wall.
 # The fan-shaped roof projects about six metres beyond the mullion line.
 f.box('北门内衬',0,-1.258,b,26.117,.243,8.336,'inside')
 for s in [-1,1]:
  f.box('门廊内衬',s*8.395,2.349,b,1.696,3.198,.078,'walkBlock')
  f.box('门廊内衬',s*11.764,3.359,b,.158,4.134,.16,'stoneEdge')
 for j in range(16):
  a=-9.36+1.17*j;t=a+1.17
  curve=lambda x:-.218+1.403*(x/9.36)**2
  p,q=f.at(a,curve(a)),f.at(t,curve(t))
  ff=edge(f.g,p,q)
  curtainwall(ff,0,0,b,ff.L,7.811,1,7,['jiReflect'],'alloyDark',.038,back=False)
  if j%2==1:
   for z in [b+3.586,b+6.665]:
    ff.box('北厅穿孔吊顶',0,-.546,z,ff.L-.026,.673,.146,'steelDull')
    for a in (-1,1):ff.box('北厅穿孔吊顶',a*(ff.L*.5-.036),-.133,z+.016,.058,.282,.098,'steelDull')
 for s in sides:
  # Stone frames at the cheeks of the portal, with the side doors left clear.
  pier=(w-opening)/2
  f.box('入口石框',s*(w+opening)/4,D-.835,-.029,pier,1.668,9.471,'lintel')
  f.box('入口石框',s*(w+opening)/4,.63,b,pier-.018,1.853,8.377,'beigeSlab')
  f.box('入口石框',s*(w+opening)/4,3.344,6.821,pier-.023,4.986,2.801,'beigeSlab')
  f.box('入口石框',s*12.373,-.366,b,1.653,1.226,8.193,'beigeSlab')
  f.box('北门内柱',s*4.657,.411,b,1.258,1.501,7.914,'beigeSlab')
  for x in [-.421,.421]:
   f.box('门柱面板收缝',s*4.657+x,1.164,b+.017,.012,.013,7.719,'bronzeStone')
  for x in [s*6.923,s*8.308]:
   rail(f,(x,.981),(x,2.317),b,1.033,'steelBright',.15,True)
  # low vents on wing returns
  louver(f,s*12.261,.251,b+.926,1.061,.747,9,'steelDull','侧墙风口')
  for a in [-1,1]:
   f.box('入口基座',s*(w+opening)/4+a*.574,D+.153,.016,.961,.45,1.133,'stoneEdge')
  f.box('入口柱脚',s*(w+opening)/4,D+.253,.051,2.254,.524,.141,'pebble')
  # Reveal lining closes the side bay and receives the ventilation grille.
  f.box('入口石框',s*9.388,3.168,b-.029,.239,3.329,5.624,'beigeSlab')
  # The linear lamps sit in a channel just below the sloped soffit.
  recess=8.678+.739*(8.938/(opening/2))**2
  f.box('入口背光带',s*8.938,3.887,recess-.031,.079,4.204,.099,'steelDull')
  f.box('入口背光带',s*8.938,3.887,recess-.059,.047,4.163,.032,'lamp')
 f.box('入口石框',0,D*.5-.078,9.416,w,D+.168,1.762,'lintel')
 f.box('入口石框',0,D*.5-.071,11.17,w+.041,D+.176,.111,'pebble')
 f.box('入口石框',0,2.142,11.286,18.164,4.343,.097,'slabRoof')
 # Folded curve beneath the stone lintel, twenty-four soffit segments.
 for j,(x0,x1) in enumerate(pairs(lin(-opening/2,opening/2,25),False)):
  def level(x):return 8.678+.739*(x/(opening/2))**2
  uprofile(f,'弧形门楣',[(x0+.004,level(x0)),(x1-.004,level(x1)),(x1-.004,9.492),(x0+.004,9.492)],-.582,6.759,'lintel')
  z=level((x0+x1)/2)
  f.rod('弧形门楣滴线',(x0,6.178,level(x0)+.029),(x1,6.178,level(x1)+.029),.023,'steelDull',7)
  if j in (0,1,4,7,10,13,16,19,22,23):
   for v in [2.661,4.721]:
    downlight(f,(x0+x1)/2,v,z-.029,.141)
 # Raised forecourt, stairs and accessible route.
 f.box('北门平台',-.097,3.102,-.048,37.63,6.827,b+.013,'whiteGranite')
 f.box('铺装石材',-.097,3.105,b-.081,37.637,6.806,.082,'walkBlock')
 # The narrow overlap below a riser is hidden underneath the paving, with no competing top on the landing.
 main=f.off(0,6.517)
 deck_steps(main,14.353,.091,b,8,'stepsGray','pebble',.355,.036,True,(),(),'steelBright',rear=-.008,plate='walkBlock')
 for s in sides:
  rail(f,(s*7.059,3.419),(s*7.059,6.523),b,1.009,'steelBright',.149)
  rail(f,(s*7.168,6.519),(s*9.233,6.519),b,.999,'steelDull',.147)
  if s>0:rail(f,(s*12.03,6.517),(s*15.209,6.517),b,1.006,'steelBright',.143)
  crownlight(f,s*8.044,8.723,.034,4.076)
  f.box('路灯石墩',s*8.049,8.714,-.035,.562,.562,.727,'whiteGranite')
  drainbox(f,s*9.274,9.469,.817,.453,.042)
  stone_bowl(f,s*13.93,12.82)
  f.box('低矮花池',s*10.73,7.263,.019,3.548,1.25,.16,'slateBlock')
  for x in lin(-1.489,1.489,11):
   f.g['台前绿篱'].ball(*f.p(s*10.73+x,7.139,.34),.29,.39,.261,rand.choice(['hedge2','sage','privet']),7,4,.116)
 # Stairs to the west. The accessible ramp runs east on the outside of the parapet.
 deck_steps(main.off(16.891),3.329,.084,b,8,'stepsGray','pebble',.338,.036,True,(),(),'steelBright',rear=-.009,plate='walkBlock')
 for s in sides:
  rail(f,(s*18.529,1.543),(s*18.529,6.347),b,1.006,'steelDull')
 length=15.537
 uprofile(f,'北门无障碍坡道',[(-15.186,-.015),(-15.186-length,-.015),(-15.186-length,.054),(-15.186,b)],6.562,1.898,'whiteGranite')
 f.box('北门无障碍坡道',-13.927,7.492,-.019,2.655,1.985,b+.019,'pebble')
 for v in [6.661,8.356]:
  rail(f,(-15.197,v),(-15.186-length,v),(b,.054),.982,'steelBright',.157)
 rail(f,(-12.687,8.349),(-15.156,8.349),b,.982,'steelBright',.155)
 # Glazed entrance, central mat and unlit information panel.
 vestibule(f,0,.305,b,6.158,2.746,6,'alloyLite',None,None,pairsAt=[1,3,5])
 f.box('北门地垫',0,1.238,b+.003,6.464,1.366,.017,'slateBlock')
 for s in sides:
  for z in [b+.175,b+2.734]:
   f.box('门框包边',s*2.998,.353,z-.073,.222,.176,.154,'alloyLite')
  f.box('门框包边',s*3.094,.307,b,.148,.21,2.821,'steelBright')
  for j in range(5):
   f.box('条形防撞贴',s*(.48+j*.546),.338,b+1.1,.149,.015,.026,'alloyLite')
  f.box('门厅配套',s*9.204,3.56,5.041,.151,1.81,.775,'darkSill')
  for j in range(9):
   f.box('门侧风口',s*9.113,3.56,5.083+j*.081,.081,1.779,.028,'steelDull')
 nameplate(f,'基础教学大楼',-4.651,1.169,b+2.263,1.086,.357,'teaBronze','ivoryText','hei',.038,'plain',.45)
 # Small alarm and indicator beside the door.
 f.rod('安全指示灯',(2.62,-.082,b+5.301),(2.62,.069,b+5.301),.2,'redEdge',24)
 f.rod('安全指示灯',(2.62,.068,b+5.301),(2.62,.108,b+5.301),.12,'redGlaze',24)
 f.box('通行按钮',-3.405,.063,b+1.279,.191,.104,.314,'steelDull')
 f.box('通行按钮',-3.405,.124,b+1.33,.137,.025,.113,'black')
def fanroof(f):
 # A translucent barrel vault over a real slot; doubled edge truss with alternating diagonals.
 w=12.394;D=19.241;n=22;m=13;z=PT+.636
 def X(i):return w*(i/n-.5)
 def Z(i):return z+1.919*(1-(i*2/n-1)**2)
 def V(j):return D*(j/m-.5)
 for i in range(n):
  x0=X(i);x1=X(i+1);a=Z(i);b=Z(i+1)
  for j in range(m):
   uprofile(f,'拱顶夹胶玻璃',[(x0,a-.061),(x1,b-.061),(x1,b),(x0,a)],V(j)+.008,V(j+1)-V(j)-.016,'clearSky')
  for j in range(m+1):
   v=V(j)
   f.rod('拱顶横拱',(x0,v,a+.013),(x1,v,b+.013),.081 if j in [0,m]else .047,'steelBright',8)
   if not j%3 or j==m:
    f.rod('采光顶下弦',(x0,v,a-.293),(x1,v,b-.293),.062,'alloyLite',8)
    f.rod('拱顶斜腹杆',(x0,v,a-.293*(i%2)),(x1,v,b-.293*(1-i%2)),.026,'steelBright',6)
 for i in range(n+1):
  f.rod('拱顶纵檩',(X(i),V(0)-.035,Z(i)+.021),(X(i),V(m)+.035,Z(i)+.021),.058,'steelBright',7)
 for s in sides:
  f.box('采光顶钢槽',s*w/2,0,z-.377,.329,D+.166,.478,'steelBright')
  for v in lin(-D/2,D/2,7):
   f.box('采光顶钢柱',s*w/2,v,PT-.581,.187,.214,1.114,'alloyLite')
 for j in range(0,m+1,3):
  f.box('采光顶拉杆',0,V(j),z-.298,w,.097,.074,'steelDull')
 # Small end glazing on the curved springing.
 for i in range(n):
  for s in sides:
   uprofile(f,'弧顶端窗',[(X(i),z-.367),(X(i+1),z-.367),(X(i+1),Z(i+1)-.063),(X(i),Z(i)-.063)],s*D/2-.029,.039,'portTint')
   f.box('弧顶端框',X(i),s*D/2,z-.359,.053,.105,Z(i)-z+.317,'steelBright')

def south_porch(f):
 b=PB;z=b+5.204;upper=b+7.439
 deck_steps(f,16.044,8.062,b,10,'stepsGray','whiteGranite',.391,.027,True,(),(),'alloyDark',lateral=False)
 # Side rails stop at the edge of the stair return.
 for s in sides:
  rail(f,(s*7.877,4.126),(s*7.877,7.982),b,1.031,'alloyDark',.131)
  for u,v,rad,h in [(s*5.514,7.038,.371,z+1.327),(s*2.496,6.719,.428,upper+.072)]:
   f.disc('石柱与基座',u,v,b,.598,.096,'steelDull',36,.566)
   f.disc('石柱与基座',u,v,b+.091,.566,.177,'cloudGrey',36,rad+.046)
   f.disc('石柱与基座',u,v,b+.261,rad+.028,.121,'steelDull',36)
   f.disc('石柱与基座',u,v,b+.37,rad,h-b-.37,'coolPillar',40)
   for t in lin(b+.638,h-.407,6):f.disc('石柱分节',u,v,t,rad+.003,.013,'pebble',40)
   if abs(u)>4:
    f.disc('石柱分节',u,v,h-.022,rad+.008,.045,'whiteGranite',36)
    # Small pictogram plaque, framed against the column.
    f.box('标识底板',u,v+rad,b+1.773,.274,.041,.329,'alloyLite')
    for j in [-1,1]:
     f.rod('校门提示标志',(u+j*.094,v+rad+.025,b+2.02),(u,v+rad+.025,b+1.901),.009,'signNavy',5)
   else:f.disc('柱头',u,v,upper-.532,rad+.043,.751,'coolPillar',32)
  # A second row for the wall abutments, deliberately kept back.
  f.box('后墙梁托',s*5.462,.336,b,.682,.915,5.717,'beigeSlab')
  f.box('后墙梁托',s*2.946,1.17,z+.432,.473,2.464,upper-z-.428,'beigeSlab')
 for s in sides:
  f.box('基教门廊',s*5.563,3.396,z,1.237,6.859,.896,'beigeSlab')
  f.box('基教门廊',s*2.939,3.983,upper,1.699,8.119,.844,'beigeSlab')
  for v in [1.171,3.787,6.891]:downlight(f,s*2.953,v,upper,.092)
 # Lower canopy is glazed and has real metal purlins. The taller crown is an open ladder.
 for j,v in enumerate([.205,2.661,6.773]):
  f.box('基教门廊',0,v,z,13.211 if j==2 else 11.336,.598,.886,'beigeSlab')
 for i,u in enumerate(centers(-4.918,4.918,12)):
  for j,v in enumerate(centers(.497,6.491,6)):
   f.box('雨篷夹胶玻璃',u,v,z+.331,9.836/12-.021,5.994/6-.024,.041,'clearSky')
 for u in lin(-4.926,4.926,13):f.box('雨篷横竖龙骨',u,3.301,z+.196,.068,6.461,.139,'alloyLite')
 for v in lin(.486,6.506,7):f.box('雨篷横竖龙骨',0,v,z+.238,9.961,.061,.126,'steelDull')
 for j,v in enumerate([.319,2.805,5.427,7.936]):
  f.box('基教门廊',0,v,upper-.009,7.672 if j==3 else 4.28,.584,.864,'beigeSlab')
  if j==3:
   for x in lin(-2.581,2.581,5):downlight(f,x,v,upper-.009,.097)
 for x in [-3.892,-1.291,1.291,3.892]:downlight(f,x,6.793,z-.008,.078)
 vestibule(f,0,.341,b,6.137,2.415,6,'alloyLite',None,None,pairsAt=[1,3,5])
 f.box('入口上亮',0,.371,b+2.393,6.31,.257,.137,'steelBright')
 for a in sides:f.box('标识底板',a*.346,.417,b+2.501,.059,.062,.156,'steelDull')
 nameplate(f,'基础教学大楼',0,.417,b+2.724,1.031,.293,'signNavy','ivoryText','hei',.093,'plain',.46)
 # The paired entrance doors carry a small freestanding blue information board.
 f.box('入厅指示牌',.568,.615,b+.033,.719,.055,1.547,'skyTile')
 f.box('入厅指示牌',.568,.734,b+.054,.781,.427,.061,'steelDull')
 for i,c in enumerate('请保持安静'):
  f.text(c,.569,.651,b+1.327-i*.238,.204,.194,'signNavy','hei',.017)
 for x in [-2.465,-1.192,1.197,2.463]:
  vinepot(f,x,.084,b+2.532,.147,.185)
 # Chalkboard seated on two side stands.
 bb=f.off(6.827,4.327,1.196)
 bb.box('活动告示板',0,0,b+.613,1.768,.114,1.176,'darkSill')
 bb.box('活动告示板',0,.061,b+.667,1.651,.019,1.072,'greenframe')
 for s in sides:
  bb.rod('活动告示板',(s*.724,-.357,b),(s*.724,.055,b+1.773),.022,'steelDull',8)
  bb.rod('活动告示板',(s*.724,.33,b),(s*.724,-.031,b+1.498),.022,'steelDull',8)
  bb.box('活动告示板',s*.725,0,b,.073,.751,.036,'steelDull')
 # Flanking lamps and small service points outside the paving.
 for s in sides:
  crownlight(f,8.792*s,10.587,.027,3.842)
  drainbox(f,9.278*s,12.138,.943,.312,.033)
  f.box('侧墙壁灯',s*11.661,8.124,4.643,.128,.191,.184,'steelDull')
  f.rod('侧墙壁灯',(s*11.66,8.084,4.725),(s*11.66,8.761,5.413),.032,'steelDull',8)
  f.rod('侧墙壁灯',(s*11.66,8.731,5.396),(s*11.66,9.064,5.395),.033,'steelDull',8)
  f.disc('侧墙壁灯',s*11.66,9.048,5.171,.091,.179,'alloyLite',10)
  f.disc('侧墙壁灯',s*11.66,9.048,5.137,.084,.047,'lamp',10)
  for j,k in enumerate(['signNavy','tealpaint' if s==-1 else 'noticeRed']):
   u=s*(9.809+j*.528);v=8.793
   f.box('分类桶',u,v,.031,.449,.473,.817,k)
   f.box('分类桶',u,v,.847,.477,.513,.077,k)
   f.box('分类桶',u,v+.251,.473,.261,.012,.204,'whitePaint')
   for a in [-1,1]:f.rod('分类桶',(u+.165*a,v-.114,.081),(u+.213*a,v-.114,.081),.072,'black',10)
def atrium(g):
 # The glass neck linking tower and podium, plus the two projecting side bays.
 f=Frame(g,E,64.804)
 f.footprint(0,-14.024,16.113,28.119)
 f.box('中庭内衬',0,-15.219,-.046,15.787,25.817,PT-.21,'darkSill')
 f.box('中庭楼板',0,-13.862,PT-.286,16.314,28.267,.39,'slabRoof')
 for s in sides:
  q=f.off(6.384*s,3.413)
  # Reinforced vertical corners and full-height glass return to the stone cheek.
  q.box('中庭内衬',0,-2.958,.067,2.783,5.147,PT-.406,'inside')
  curtainwall(q,0,.007,PB-.238,3.214,PT-PB+.152,3,23,['jiLake','jiBlue','jiReflect','jiSilver'],'alloyDark',.045,'门厅幕墙压板',False,shift=1)
  curtainwall(q.off(-1.609*s,-1.71,s*pi/2),0,0,PB,3.418,PT-PB-.057,3,23,['jiLake','jiReflect','jiLake'],'alloyDark',.041,'门厅幕墙压板',False)
  q.box('门厅玻璃基座',0,-1.784,-.026,3.263,3.874,PB-.185,'gateSide')
  q.box('屋面收边',0,-1.695,PT-.119,3.365,3.771,.164,'sheetZinc')
  neck=f.off(s*8.036,-24.617,-s*pi/2)
  curtainwall(neck,0,.067,PB,7.349,PT-PB,5,18,['jiLake','portTint','jiSilver'],'alloyDark',.049)
 for i in range(6):
  z=PB+i*PH
  curtainwall(f,0,0,z,9.538,PH-.016,9,4,['jiBlue','jiBlue','jiLake','jiReflect'] if i>=1 else ['portTint','jiReflect','jiLake','jiBlue'],'alloyDark',.049,'门厅幕墙压板',False)
  f.box('中庭楼板',0,-1.226,z-.206,15.945,2.066,.314,'steelDull')
  f.box('中庭窗边',0,-.127,z-.185,9.557,.102,.274,'blueStone')
  for x in (-3.634,3.634):f.box('中庭竖向结构',x,-1.207,z,.295,.536,PH,'coolPillar')
  for x in [-2.448,0,2.448]:f.box('门厅天花灯带',x,-1.476,z+PH-.257,1.214,.221,.101,'lamp')
  if i:
   rail(f,(-4.477,-.381),(4.477,-.381),z+.094,1.018,'steelBright',solid=True)
 f.box('中庭台基',0,-1.184,-.078,9.743,2.467,PB+.136,'stoneEdge')
 for s in sides:
  inner=f.off(8.001*s,5.741,s*pi/2)
  inner.box('入口侧墙',0,-.151,.01,4.715,.39,PT+1.178,'beigeSlab')
 fanroof(f.off(0,-5.229))
 south_porch(f)

def rooftop_unit(f,u,v,z,w,d,h,vent='steelDull'):
 f.box('设备基础',u,v,z,w+.124,d+.142,.195,'pebble')
 f.box('屋面风机',u,v,z+.173,w,d,h,'alloyLite')
 f.box('屋面风机',u,v,z+h+.152,w+.093,d+.125,.119,'steelBright')
 for y,ang in [(v+d/2,0),(v-d/2,pi)]:
  t=f.off(u,y,ang)
  louver(t,0,.043,z+.269,w-.156,h-.18,8,vent,'屋顶设备百叶')
 for x in [u-w*.215,u+w*.215]:
  r=min(d*.338,w*.189);t=z+h+.27
  f.disc('风机扇环',x,v,t,r+.044,.063,'steelDull',24)
  f.disc('风机扇环',x,v,t+.063,r,.017,'darkSill',24)
  f.disc('风机扇环',x,v,t+.072,r*.204,.035,'steelDull',12)
  for i in range(6):
   a=i*pi/3;t0=vec(a);y0=walk((x,v),t0,r*.886)
   f.rod('风机格栅',(x,v,t+.109),(*y0,t+.109),.014,'steelBright',6)
  for j in [.41,.619,.811]:
   f.g['风机格栅'].rim(*f.at(x,v),t+.103,r*j,.021,.014,'steelBright',18)
def duct(f,ps,z,w=.723,h=.46):
 for a,b in pairs(ps,False):
  L=dist(a,b)
  if L<.01:continue
  q=edge(f.g,f.at(*a),f.at(*b))
  q.box('排风管',0,0,z+.219,L+.044,w,h,'sheetZinc')
  for t in centers(-L*.5,L*.5,ceil(L/1.75)):
   q.box('风管法兰',t,0,z+.206,.057,w+.066,h+.036,'steelBright')
   q.box('管架底座',t,0,z-.015,.222,w+.253,.22,'pebble')
def annex_wing(g,s):
 x=E+24.02*s;y=58.337;w=32.;d=28.812
 q=Frame(g,x,y)
 q.footprint(0,0,w,d)
 q.box('body',0,0,-.049,w-1.17,d-1.3,PT+.026,'beigeSlab')
 q.box('石材基座',0,0,-.038,w+.013,d-.011,PB+.078,'gateSide')
 roofkit(q,w,d,PT,'beigeSlab',1.069)
 fac=faces(g,x,y,w,d)
 f=fac['S']
 grid=f.off(s*4.233)
 tower_grid(grid,PB+PH,5,PH,True)
 # Five larger podium windows below the ten upper units. Basement vent slots in the apron.
 for j,u in enumerate(centers(-9.813,9.813,5)):
  sash(grid,u,-.198,PB+1.227,3.292,2.574,4,(.713,),'jiSash','alloyDark',('ivoryVeil','sandVeil'),bar=.058)
  grid.box('基座窗台',u,.042,PB+.181,3.465,.746,1.073,'beigeSlab')
  grid.box('基座窗台',u,.056,.003,3.48,.748,PB+.217,'beigeSlab')
  louver(grid,u,.465,.422,.971,.308,4,'steelDull','裙楼排风口')
 for u in lin(-9.811,9.811,6):
  grid.box('洞口石材',u,.101,.009,.729,1.632,PB+PH-.38,'beigeSlab')
 # Glazed strip and smaller return form the characteristic stepped T at the top.
 ff=f.off(-s*7.568)
 curtainwall(ff,0,-.095,PB-.186,2.301,PT-PB+.672,2,23,['jiLake','willowTint','jiLake','jiReflect'],'alloyDark',.043,'侧边玻璃明框',False)
 for a in lin(PB,PT,7):ff.box('层间暗槛',0,-.327,a-.219,2.394,.216,.462,'slate')
 curtainwall(f,-s*9.903,-.053,PT-4.514,2.376,3.341,3,3,['jiSilver','jiLake','jiLake'],'alloyDark',.051,'侧边玻璃明框',False)
 for a0,a1,lo,hi in [(-16.0,-11.061,0,PT+1.368),(-11.061,-8.69,0,PT-4.493),(-11.061,-8.69,PT-1.196,PT+1.359),(-8.69,-6.429,PT+.454,PT+1.02),(-6.429,-6.212,.02,PT+1.304),(14.655,16.0,0,PT+1.376)]:
  a,b=sorted([a0*s,a1*s])
  course(f,a,b,lo,hi,-.835,.296 if a0<0 else .823,'beigeSlab','外墙板')
 f.box('外墙板',s*14.263,-.02,0,1.303,1.064,PB+PH-.421,'beigeSlab')
 # Front landscaping line between the cheek and the street. Tree pits stay out of the stairs.
 for a,b in [(8.625,15.321),(15.839,38.98)]:
  u=(a+b)/2*s
  xx=u-s*24.02
  f.box('花池与坐凳',xx,1.791,.021,b-a,1.627,.09,'pebble')
  f.box('裙楼绿地',xx,1.793,.108,b-a-.097,1.503,.058,'lawn')
  for j in range(ceil((b-a)/.55)):
   t=(a+.229+j*.542)*s-s*24.02
   f.g['裙楼绿篱'].ball(*f.p(t,1.413,.346),.367,.392,.283,rand.choice(['hedge','privet','sage']),7,3,.134)
  for t in centers(a,b,round((b-a)/5.8)):
   t=s*(t-24.02)
   f.disc('修剪小乔木',t,2.014,.152,.053,1.077,'bark',8)
   for j in range(6):
    a0=j*pi/3
    f.g['修剪小乔木'].ball(*f.p(t+.238*cos(a0),2.02+.264*sin(a0),1.202+.099*(j%2)),.342,.327,.438,rand.choice(['privet','hedge','sage','hedge2']),7,4,.149)
 # The side facade has deep horizontal strips and tall inner glass slots.
 t=fac['E' if s>0 else 'W']
 for i in range(6):
  z=PB+i*PH
  x0=-s*5.759
  sash(t,x0,-.159,z+.899,14.678,2.692,12,(.712,),'skygrey','alloyDark',('silverVeil','ivoryVeil'),bar=.075,openAt=3 if i in (1,4)else -1)
  t.box('裙楼横窗石梁',x0,.043,z-.437,15.748,1.727,1.327,'beigeSlab')
  t.box('裙楼横窗石梁',x0,.123,z+3.543,15.739,1.777,.341,'beigeSlab')
  for j,u in enumerate([s*8.305,s*11.832]):
   sash(t,u,-.159,z+.878,2.443,2.73,2,(.731,),'jiSilver','alloyDark',True,bar=.075)
   t.box('侧墙窗下槛',u,-.19,z-.474,3.462,.979,1.392,'beigeSlab')
   t.box('侧墙窗上槛',u,-.187,z+3.587,3.46,.983,.26,'beigeSlab')
 for u,width in [(-13.77,1.242),(2.163,1.198),(6.474,1.324),(10.087,1.163),(13.774,1.51)]:
  t.box('侧墙竖柱',u*s,-.019,.043,width,1.306,PT+1.149,'beigeSlab')
 curtainwall(t,s*4.339,-.235,PB,3.16,PT-PB,3,22,['jiLake','jiReflect','jiLake'],'alloyDark',.052,'侧向通高玻璃收口')
 t.box('侧墙竖柱',0,-.013,PT-.763,d,1.592,2.122,'beigeSlab')
 t.box('压顶收边',0,-.007,PT+1.347,d+.196,1.622,.097,'pebble')
 # Glazed returns face the atrium and the connecting gallery.
 inside=fac['W' if s>0 else 'E']
 curtainwall(inside,s*4.26,-.213,PB,20.256,PT-PB-.267,13,18,['jiLake','jiSilver','jiBlue'],'alloyDark',.059)
 for i in range(1,6):
  inside.box('中庭层间楼板',s*4.26,-.182,PB+i*PH-.147,20.246,.286,.27,'blueStone')
 tn=fac['N']
 for i in range(6):
  z=PB+i*PH;op=[]
  for j,u in enumerate(centers(-15.326,15.326,7)):
   op.append((u,3.249,z+.838,z+3.43))
   sash(tn,u,-.179,z+.838,3.249,2.592,3,(.732,),'jiSilver','alloyDark',j%3==0,detail=0)
  infill(tn,0,w-.103,z,z+PH-.005,.196,.896,'beigeSlab',op,'北侧墙面')
 for a in [-1,1]:
  tn.box('北侧墙面',a*15.705,-.025,PT,.513,.649,1.279,'beigeSlab')
  finial(q,a*14.687,13.166,PT+.127,3.273)
 # Rooftop services on two different wings.
 if s<0:
  solar(q,-1.131,2.336,PT+.126,26.737,19.093,5)
  for a in [-12.61,-4.434,3.496,11.468]:
   q.box('光伏桥架',a,-.229,PT+.141,.138,22.031,.174,'steelDull')
 else:
  for j in range(3):rooftop_unit(q,-12.284+j*3.375,-6.61,PT+.117,2.872,1.845,1.133)
  duct(q,[(-12.286,-5.329),(-12.286,4.041),(-6.733,4.041),(-6.733,-4.639)],PT+.12,.913,.771)
  duct(q,[(-12.286,.013),(-9.365,.013),(-9.365,-5.727)],PT+.12,.686,.567)
  for x0 in [-2.18,6.713,12.427]:
   for v in [-11.37,1.367,11.735]:
    q.disc('排气短管',x0,v,PT+.096,.104,.439,'steelDull',10)
    q.disc('排气短管',x0,v,PT+.511,.163,.059,'steelBright',10)
 for j in range(3):rooftop_unit(q,-s*(12.273-j*3.422),-11.438,PT+.106,2.799,1.769,1.174)
 for u in [-14.832,14.832]:
  drain(tn,u,.291,.316,PT+.567,'steelDull',.083)
def tower(g):
 reset(g,'基础教学大楼 · 主塔与南裙楼','校园全景 04、05、06、36、38，项目报道及航拍屋面','十九层主塔与六层南裙楼。南面通高中庭和两层一段的玻璃带，北面成组竖窗与弧形门廊。东西山墙、成对百叶和屋面均分件。')
 g.info.update(height_ref=81,floors=19)
 q=Frame(g,E,S)
 q.footprint(0,0,W,D)
 q.box('body',0,0,-.078,W-1.95,D-3.865,TOP-R+.096,'inside')
 q.box('石材基座',0,0,-.096,W+.061,D+.149,B+.156,'gateSide')
 q.box('十九层退台',0,0,TOP-R-.25,54.411,D-1.887,R+.169,'travertine')
 fac=faces(g,E,S,W,D)
 for dr in ('N','S'):
  f=fac[dr]
  for s in sides:
   start=5 if dr=='N' else 0
   tower_grid(f.off(s*C),B+start*R,19-start,R,reverse=s<0)
   tower_ends(f,s,dr=='N')
   if start:north_lower(f,s)
  if dr=='S':south_middle(f)
  else:
   north_middle(f)
   north_porch(f)
 for side in ['W','E']:gable(fac[side])
 # Actual end roofs step down one level. Stone closures to the uppermost windows.
 roofkit(q,54.358,D-.049,TOP,'beigeSlab',1.291)
 for s in sides:
  roofkit(q.off(s*32.946),11.627,D-.044,TOP-R,'beigeSlab',.584)
  q.box('塔楼封边',s*26.73,0,TOP-R-.236,1.048,D+.013,6.419,'travertine')
  q.box('塔楼封边',s*15.984,0,TOP+.073,22.46,D-.661,2.121,'beigeSlab')
  q.box('塔顶防水',s*15.984,0,TOP+2.184,22.43,D-.677,.084,'slabRoof')
  for a in [-1,1]:
   q.box('塔顶女儿墙',s*(15.983+a*11.099),0,TOP+2.212,.237,D-.516,.232,'pebble')
  plantbox(q,15.673*s,-1.874,TOP+2.276,13.197,11.988,2.659,'travertine')
  plantbox(q,31.536*s,-1.329,TOP-R+.12,5.218,6.42,2.248,'gateSide')
  for j in range(3):rooftop_unit(q,s*(10.588+3.659*j),6.714,TOP+2.283,2.518,1.577,.847)
  duct(q,[(s*8.346,5.773),(s*8.346,-8.831),(s*21.879,-8.831)],TOP+2.286,.519,.408)
  for u in [7.147,24.637]:
   for v in [-9.193,9.136]:
    finial(q,s*u,v,TOP+2.279,2.674,'steelDull',.031)
  for v in [-9.622,9.632]:finial(q,36.832*s,v,TOP-R+.125,3.827,'steelDull',.048)
  annex_wing(g,s)
 # A steel rail runs between the roof caps.
 for v in (-9.886,9.89):rail(q,(-4.851,v),(4.851,v),TOP+.127,.983,'steelDull',.281)
 atrium(g)

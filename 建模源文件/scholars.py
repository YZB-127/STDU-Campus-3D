"""Reading rooms and lecture halls. Preserve the courtyard buildings and stacks.
Only the street-facing sections are replaced, on their existing datums.
"""
from finekit import *
from math import copysign
sides=(-1,1)
def bars(f,u,v,z,w,h,pitch=.111,paint='steelBright',crossbar=True):
 # Metal guard in front of the lower sashes, a separate element for visibility control.
 reveal(f,u,v,z,w,h,paint,.028,.053,'底层护窗')
 n=round(w/pitch)
 for x in lin(u-w*.5,u+w*.5,n+1)[1:-1]:
  f.box('护窗方钢',x,v,z+.025,.015,.021,h-.05,paint)
 if crossbar:
  for t in [.297,.737]:f.box('底层护窗',u,v+.018,z+t*h,w,.025,.021,paint)
def classroom(f,u,v,z,w,h,n,blind,move=(),curtain='ivoryVeil',clear='jiSash',opening=.713,metal='alloyLite',trim=None):
 # A real sliding frame. The mobile pane overlaps its neighbour when open.
 cell=w/n;low=h*opening;side=.056
 f.box('窗洞内衬',u,v-.295,z,w+.012,.051,h,'inside')
 if blind:
  col=curtain
  for s,frac in [(-1,rand.uniform(.177,.489)),(1,rand.uniform(.136,.439))]:
   wd=w*frac
   drape(f,u+s*(w-wd)*.5,v-.226,z+.013,wd,h-.102,col,round(wd/.14)+2,'布帘',.089)
  f.box('窗帘杆',u,v-.187,z+h-.106,w,.051,.045,'steelDull')
 else:
  for x in [-.329,.329]:f.box('室内顶灯',u+w*x,v-.249,z+h-.393,.672,.049,.043,'lamp')
 reveal(f,u,v+.012,z,w,h,metal,.047,.118,'推拉窗框')
 f.box('上亮窗',u,v-.022,z+low,w-.052,.036,h-low-.035,clear)
 for a in [z+.04,z+low-.032]:
  f.box('推拉窗框',u,v+.027,a,w-.08,.108,.056,metal)
 for j in range(1,n):
  x=u-w*.5+j*cell
  if j%2==0 or n==3:
   f.box('上亮窗框',x,v+.02,z+low+.019,.052,.088,h-low-.061,metal)
  if trim and j in trim:
   f.box('窗间肋',x,v+.098,z-.026,.123,.363,h+.079,'frost')
 for i,x in enumerate(centers(u-w*.5,u+w*.5,n)):
  slider=i in move
  if slider:x+=cell*.851*(1 if i%2==0 else -1)
  a=v+.057 if slider else v-.022
  t=.026 if n>5 else .032
  f.box('glass',x,a,z+.071,cell-.011,.027,low-.095,clear)
  for s in sides:f.box('推拉窗框',x+s*(cell-.042)/2,a+.031,z+.063,t,.042,low-.087,metal)
  if slider:
   f.box('活动窗轨',x,a+.052,z+low-.054,cell,.078,.035,'steelBright')
   f.box('活动窗轨',x+.36*cell,a+.039,z+.617,.019,.078,.148,'inkPearl')
def boxwood(f,x,y,b,r):
 # Clipped evergreen on the two stone corner plinths.
 m=f.g['门前黄杨']
 f.box('树池与花座',x,y,b,r*1.42,r*1.42,.659,'whiteGranite')
 f.box('树池与花座',x,y,b+.623,r*1.548,r*1.548,.071,'stoneEdge')
 f.disc('树池与花座',x,y,b+.677,r*.65,.043,'earth',28)
 f.disc('树池与花座',x,y,b+.686,.117,.526,'oakEdge',9)
 z=b+.871+r*.562
 m.ball(*f.p(x,y,z),r,.937*r,.765*r,'privet',21,11,.058)
 # Staggered leaf clusters follow the ellipsoid on the outside.
 for i in range(238):
  a=i*2.399963;v=1-1.911*(i+.5)/238;t=sqrt(1-v*v)
  q=rand.uniform(.148,.239)*r
  m.ball(*f.p(x+t*cos(a)*r*.917,y+.891*t*sin(a)*r,z+v*r*.714),q,q*.85,q*.76,rand.choice(['hedge','privet','hedge2','privet','privet','sage']),6,3,.14)
def folded_sill(f,x,w,z,h,pitch,k):
 # Faceted ceramic spandrel. Its small folded returns continue to the piers.
 n=6 if w>5.931 else 4
 uu=lin(x-w/2,x+w/2,n+1)
 vv=[pitch+(0 if i%2==0 else .331) for i in range(n+1)]
 pts=list(zip(uu,vv))
 f.poly('折面窗下墙',[(uu[0],-.041),(uu[-1],-.041)]+pts[::-1],z,h,k)
 f.poly('折面滴水线',[(uu[0]-.012,.16),(uu[-1]+.012,.16)]+[(a+.012*copysign(1,a-x) if abs(a-x)>.497*w else a,b+.022)for a,b in pts[::-1]],z+h-.009,.047,'frost')
 for (a,b),(c,d) in pairs(pts,False):
  t=edge(f.g,f.at(a,b),f.at(c,d))
  t.box('折面滴水线',0,.001,z-.017,t.L,.048,.033,'roughPink')
  t.box('折面立缝',-t.L/2,.001,z,.014,.016,h,'grayCornice')
def lecture_front(g):
 g.info.update(precision=True,desc='双内院与原有后翼。南立面十五开间，中央加宽、相邻两间收窄；折面窗下墙、底层护窗、推拉扇、分段雨篷、校训屏与两侧树池。')
 B=.825;H=3.99;Z=B+5*H;f=Frame(g,169,199.125,0,85.4)
 k='snowTessera';d=5.624
 widths=[d]*6+[4.376,8.12,4.376]+[d]*6
 left=-sum(widths)*.5
 us=[left]
 for w in widths:us.append(us[-1]+w)
 f.footprint(0,.423,85.374,.981)
 for j,u in enumerate(us):
  thick=.445 if j in (0,15) else .369
  dep=1.037 if j in (0,6,9,15) else .906
  f.box('陶砖墙身',u,(dep-.045)/2,.002,thick,dep+.045,Z+.968,k)
  f.box('立柱压顶',u,(dep-.037)/2,Z+.959,thick+.085,dep+.156,.113,'stoneEdge')
  if j in (2,6,9,13):drain(f,u,dep+.114,.346,Z+.73,'frost',.093)
  if j==15:continue
  x=(u+us[j+1])/2;w=widths[j]-thick+.038
  f.box('立柱压顶',x,.273,Z-.948,w,.716,1.919,'dormGrid')
  f.box('立柱压顶',x,.342,Z+.951,w+.093,.784,.093,'pebble')
  for i in range(5):
   if not i and j in [6,7,8]:continue
   z=B+i*H
   h=2.139 if i<4 else 2.074
   c=z+.963
   count=8 if j==7 else (4 if j in (6,8) else 6)
   col=rand.choice(['ivoryVeil','ivoryVeil','sandVeil','silverVeil'])
   is_open={(1,5):[3],(2,5):[4],(2,6):[2],(2,7):[2,6],(3,5):[4],(3,8):[2],(1,10):[1],(2,11):[5],(1,2):[2],(3,14):[2],(2,0):[3]}
   open_set=is_open.get((i,j),())
   classroom(f,x,.391,c,w,h,count,not open_set and (j+2*i)%9!=0,open_set,col,'skygrey' if i==0 else 'jiSash',.706,trim=([2,4,6] if count==8 else []))
   # The lowest sill is flat and barred. Three storeys have the folding ceramic skirt.
   if i==0:
    f.box('陶砖墙身',x,.311,B-.066,w,.703,1.039,k)
    f.box('窗台石',x,.401,c-.094,w+.061,.894,.089,'stoneEdge')
    bars(f,x,.743,c+.022,w-.021,h-.039,.102,'frost',False)
    f.box('石材基座',x,.321,.003,w-.018,.722,B-.031,'fleck')
   else:
    bottom=c-1.702 if i<4 else c-1.348
    folded_sill(f,x,w-.041,bottom,c-bottom-.013,.573,k)
    f.box('陶砖墙身',x,.247,z-.943,w-.011,.634,.363 if i<4 else .671,k)
   if i==3:
    f.box('四层遮阳板',x,.438,c+h+.336,w,.997,.261,k)
   if i==4:f.box('檐下板',x,.403,c+h-.004,w-.019,.854,.217,k)
 for s in sides:
  f.box('建筑封边',s*42.481,.119,.011,.424,.392,Z+.891,k)
 # Ground floor between the two rainwater pipes.
 deck_steps(f,15.627,4.456,B,5,'stepsGray','whiteGranite',.336,.039,False,plate='bluePave')
 f.box('门厅内衬',0,.059,B-.009,16.683,.121,3.933,'baseShale')
 vestibule(f,0,.846,B,7.788,3.247,8,'steelBright','beryl',.757,pairsAt=[1,3,5,7])
 for s in sides:
  sash(f,s*5.486,.551,B+.451,2.976,2.813,4,(.731,),'shop','alloyLite',None,bar=.065)
  f.box('陶砖墙身',s*5.51,.257,B,3.19,.807,.485,k)
  for u in [3.941,7.271,8.031]:f.box('陶砖墙身',s*u,.447,B,.317,.973,3.886,k)
  f.box('陶砖墙身',s*7.913,.261,B,.917,.648,3.297,k)
  f.box('门厅立柱',s*7.214,3.463,B,.573,.786,3.412,k)
  f.box('石材基座',s*7.214,3.468,B+.003,.613,.829,.751,'slateBlock')
  f.box('门厅立柱',s*7.202,1.817,3.648,.612,3.431,.502,'frost')
  boxwood(f,8.719*s,4.27,.014,1.231)
  vinepot(f,s*6.486,3.481,B,.402,.493)
  nameplate(f,'第一教学楼' if s==1 else '一教',s*7.211,3.861,B+1.692,.413,.245,'signNavy','ivoryText','hei',.029,'plain',.382 if s==1 else .652)
 # Extended, faceted canopy with a lighter soffit.
 edgepts=[(-16.611,1.461),(-9.246,1.461),(-5.238,4.177),(5.238,4.177),(9.246,1.461),(16.611,1.461)]
 outline=[(-16.611,.007),(16.611,.007)]+edgepts[::-1]
 f.poly('悬挑雨篷',outline,4.051,.934,k)
 f.poly('廊下梁格',[(a,b-.031) for a,b in outline],4.012,.047,'flatPanel')
 for (a,b),(c,l) in pairs(edgepts,False):
  t=edge(g,f.at(a,b),f.at(c,l))
  t.box('悬挑雨篷',0,.017,4.948,t.L+.013,.079,.081,'stoneEdge')
  t.box('雨篷底边',0,.013,4.034,t.L,.064,.059,'pebble')
 for x in lin(-6.1,6.1,5):downlight(f,x,2.152,4.005,.259)
 letters(f,'第一教学楼',0,4.179,4.548,1.011,.577,'metalGold','kai',.068,.668,'teaBronze')
 f.box('电子屏外壳',0,3.354,5.269,14.116,.223,1.442,'alloyDark')
 f.box('电子屏板',0,3.472,5.347,13.984,.036,1.286,'dormant')
 for t in lin(-6.637,6.637,7):
  f.box('电子屏支架',t,3.382,4.989,.103,.114,.313,'steelDull')
  f.rod('电子屏支架',(t,2.652,4.973),(t,3.288,6.311),.034,'steelDull',8)
 for j in range(18):
  f.box('显示屏分块',0,3.491,5.376+j*.071,13.951,.006,.007,'footBlack')
 f.text('慎 思 明 辨    知 行 合 一',0,3.504,5.971,9.917,.681,'monoRed','hei',.018)

def book_wall(q,b):
 # Split the stone over the podium into eight columns with a slight variation in warmth.
 q.box('馆名墙基层',0,3.499,b,4.791,1.162,3.664,'roughPink')
 w=4.537;h=2.763
 for j,t in enumerate(centers(-w/2,w/2,8)):
  for r,z in enumerate(centers(b+.39,b+.39+h,4)):
   k=['peachLight','peachMat','peachWarm','peachMat','peachClay','peachLight','peachMat'][(j*5+r*3+r*j)%7]
   q.box('馆名墙红石',t,4.098,z-h/8,w/8-.009,.107,h/4-.008,k)
 for a in [-1,1]:
  u=a*2.461
  q.box('石材饰面',u,3.811,b-.011,.401,.784,3.713,'whiteGranite')
  q.box('石材饰面',u,3.817,b-.038,.473,.826,.728,'fleck')
 q.box('石材饰面',0,3.764,b+.006,4.654,.881,.327,'pebble')
 q.box('石材饰面',0,3.776,b+3.154,4.62,.831,.439,'grayCornice')
 letters(q,'图书馆',0,4.156,b+2.092,1.113,.789,'haloGold','script',.097,.877,'teaBronze')
 q.text('LIBRARY',0,4.195,b+1.151,1.872,.279,'metalGold','hei',.083)
 q.box('馆名墙基座',0,3.175,-.064,4.984,5.653,b+.049,'baseShale')
 for t in centers(-2.491,2.491,11):
  q.box('馆名墙基座',t,5.994,.013,4.98/11-.011,.104,b-.04,'stepsGray')
 q.box('馆名墙基座',0,5.069,b-.064,5.107,2.048,.071,'whiteGranite')
 q.footprint(0,3.173,5.118,5.796)
 for t in [-2.397,-1.2,0,1.2,2.397]:
  q.disc('馆名墙栏杆',t,5.826,b,.047,.357,'steelBright',12)
  q.disc('馆名墙栏杆',t,5.826,b+.004,.093,.058,'steelDull',12)
  if abs(t)>2:q.disc('馆名墙栏杆',t,5.826,b+.352,.047,.309,'steelBright',12)
 for z in [.344,.661]:
  if z>.4:
   for t in [-2.399,2.399]:
    q.rod('馆名墙栏杆',(t-.142,5.827,b+z),(t+.142,5.827,b+z),.046,'steelBright',12)
  else:q.rod('馆名墙栏杆',(-2.399,5.827,b+z),(2.399,5.827,b+z),.049,'steelBright',12)
 # Short cone at the edge of the approach, white safety bands.
 q.box('门前路锥',0,7.332,.008,.39,.39,.078,'footBlack')
 q.box('门前路锥',0,7.332,.085,.346,.346,.044,'footBlack')
 for z,z1,k in [(0,.149,'footBlack'),(.149,.26,'stairGold'),(.26,.373,'footBlack'),(.373,.473,'whitePaint'),(.473,.587,'noticeRed')]:
  q.disc('门前路锥',0,7.332,.119+z,.148-z*.193,z1-z,k,20,.148-z1*.193)
def library_front(g):
 g.info.update(precision=True,desc='保留西侧书库、内院采光带、后排与连廊。南面粉砖柱与灰砖窗下墙、双层水平遮阳板、左玻璃门右侧窗、两部石阶和红色馆名墙重做。')
 B=1.028;H=4.217;N=4;Z=B+N*H;pitch=4.382
 f=Frame(g,160.702,67.2635)
 f.footprint(2.938,.401,50.581,.976)
 p='blushTessera';k='grayTessera'
 # Tall salmon piers on the reading-room wing.
 for i,t in enumerate(lin(-4.5*pitch,5.5*pitch,11)):
  z=B+H-.098 if -12<t<12 else 0
  f.box('陶砖墙身',t,.413,z,.453,.974,Z-z+.169,p)
  f.box('陶砖墙身',t,.412,Z+.149,.512,1.012,.122,'frost')
  if i in [1,4,8]:drain(f,t,.963,z+.129,Z+.134,'softPillar',.064)
 for i in range(-4,6):
  u=i*pitch;w=pitch-.445
  for j in range(N):
   z=B+j*H
   if j==0 and -3<i<3:continue
   # Pair of spandrel panels and parallel sunshades, not a single flat bar.
   sill=z+.889;high=z+3.851
   f.box('陶砖墙身',u,.286,z-.376,w-.009,.674,1.259,k)
   f.box('窗台石',u,.372,sill-.125,w+.018,.697,.126,'stoneEdge')
   f.box('遮阳板',u,.462,high-.166,w-.012,1.007,.174,'frost')
   f.box('遮阳板',u,.487,high-.839,w,.992,.159,'frost')
   f.box('遮阳板包边',u,.985,high-.798,w-.017,.054,.054,'steelDull')
   f.box('遮阳板包边',u,.967,high-.165,w-.021,.058,.057,'steelBright')
   classroom(f,u,.385,sill,w-.017,high-sill-.085,6,j>0 and ((i+5)*9+j)%11!=0,(),rand.choice(['ivoryVeil','ivoryVeil','paperShade','silverVeil']),'jiSilver',.498,trim=None)
   for a in sides:
    x=u+a*w*.301
    f.box('遮阳竖肋',x,.619,sill+.017,.141,.496,high-sill-.107,'frost')
    f.box('遮阳竖肋',x,.539,sill+.006,.171,.404,.127,'pebble')
   if j==0:
    bars(f,u,.894,sill,w-.092,high-sill-.651,.126,'shadowGray')
    f.box('石材基座',u,.29,-.016,w,.673,B-.309,'slateBlock')
   elif (i,j)in [(1,2),(4,3),(-3,1),(2,3),(-1,3),(-4,2),(5,1)]:
    for s in sides:condense(f,u+s*.81,.659,z+.193,.921,int(s))
  f.box('陶砖墙身',u,.249,Z-.317,w,.615,2.272,k)
  f.box('屋面收边',u,.329,Z+1.944,w+.048,.826,.102,'frost')
 # Wing end service lights, with their own slab reveals.
 for left,right in [(-22.359,-4.5*pitch-.223),(5.5*pitch+.223,28.236)]:
  x=(left+right)*.5
  for i in range(N):
   z=B+i*H
   infill(f,x,right-left,z,z+H-.003,.592,.661,p,[(x,1.17,z+.947,z+3.22)])
   sash(f,x,.321,z+.944,1.171,2.282,2,(.45,.571),'jiSash','alloyLite',True)
  f.box('陶砖墙身',x,.233,Z,right-left,.716,1.982,p)
  f.box('石材基座',x,.309,.01,right-left,.68,B-.009,'baseShale')
 for s in sides:
  deck_steps(f.off(s*6.883),8.773,4.309,B,7,'stepsGray' if s<0 else 'fleck','stepsGray' if s<0 else 'whiteGranite',.316,.043,False,plate='walkBlock')
  f.box('门厅基层',s*7.276,.109,B-.005,9.706,.226,3.686,'inside' if s<0 else p)
  for j in [1,2]:
   u=4.484*s*j
   if s<0:
    vestibule(f,u,.857,B,4.116,3.152,4,'steelDull','matteGreen',.744,pairsAt=[2],push=False)
    f.box('玻璃门楣',u,.818,B+2.282,4.139,.255,.261,'alloyDark')
    f.box('玻璃门楣',u,.943,B+2.337,4.127,.048,.129,'steelBright')
    for a in sides:f.box('门厅安全贴',u+.301*a,.8765,B+1.621,.259,.004,.116,'noticeRed')
   else:
    classroom(f,u,.418,B+.837,3.713,2.249,5,False,(),clear='shop')
    f.box('陶砖墙身',u,.372,B,3.98,.848,.803,p)
    f.box('窗台石',u,.456,B+.766,4.073,.823,.105,'baseShale')
    if j==2:bars(f,u,.723,B+.851,3.72,2.181,.108,'inkPearl')
    if j==1:
     for a in sides:f.box('公告栏',u+.079,.491,B+1.594+a*.302,.303,.177,.034,'alloyDark')
     notice(f,u+.079,.571,B+1.594,.433,.926,'signNavy')
  for u in [2.344,6.739,11.132]:
   f.box('门厅配套',u*s,.267,B+.005,.492,.952,3.691,p)
   if u<3:continue
   x=s*(u-.229)
   f.box('陶砖墙身',x,3.579,B,.486,.807,3.644,p if s>0 else 'whiteGranite')
   f.box('石材基座',x,3.591,B-.006,.541,.865,.718,'baseShale' if s<0 else 'whiteGranite')
   f.box('廊下梁格',x,2.107,B+3.26,.531,4.133,.404,'grayCornice')
   if s<0:
    for a in sides:
     f.box('消防器具',x+a*.113,4.036,B+1.482,.193,.107,.671,'noticeRed')
     for j,c in enumerate('灭火器'):f.text(c,x+a*.113,4.098,B+1.998-j*.169,.102,.124,'ivoryText','hei',.012)
   elif u<10:
    notice(f,x,3.993,B+1.921,.436,.591,'signAqua')
    drain(f,x-.221,3.864,B+.225,B+3.567,'alloyLite',.061)
 # The stone trim ends above the lettering. The part on the right is pale grid tile.
 for a,t,k0,v in [(-11.692,2.688,'whiteGranite',4.589),(2.688,11.614,p,4.462)]:
  w=t-a;x=(t+a)*.5
  f.box('悬挑雨篷',x,v/2-.07,B+3.573,w,v+.127,.714,k0)
  f.box('平顶板',x,v/2-.047,B+3.497,w-.023,v+.04,.088,'flatPanel')
  f.box('雨篷滴水',x,v-.013,B+4.227,w,.091,.083,'pebble')
  f.box('悬挑雨篷',x,v*.5,B+4.292,w-.092,v-.124,.059,'deck')
  for u in centers(a,t,round(w/2.31)):downlight(f,u,2.256,B+3.491,.112)
 book_wall(f,B)

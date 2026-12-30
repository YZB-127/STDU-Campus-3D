"""School-published design for the new innovation & activity center, current precinct.
2026-01-15  https://xcbnew.stdu.edu.cn/news/2026-01-15-01
The scheme depicts an ivory tower, an orange end panel, a set-back court and a square sports hall.
Independent earlier precinct in training.legacy(). Units are model metres, not construction data.
"""
from building import *
palette("""
stucco icepanel=EBE9E9 mineral=E0E0E5 sandwhite=EAE6E0 snow=F4F1EE shadowwall=ACABA9 coolshadow=818389
metal centerorange=EB8329 clayorange=BE551C whitealu=E2E5EC grayfin=727884 bronzeL=9A765A lightbar=CBD1D5 newrail=B5B7BE
glass screenA=445266 screenB=535F70 screenC=354961 screenD=627281 screenE=7C8893 screenF=2D3947
paint perfs=767778 innerhole=686974 fadedhole=A7A6A5 hallvent=3C4652
roof gmemb=D9D3C8 gseam=B3ABA0 towerdeck=A2A9AF
ground apricotp=CE8C48 courtbed=AAAEB1 pathrock=CCCECD glazepave=AEA7A1 curbblue=ADB5C2
""")
source='校方建设方案图 2026.01.15 · 铁大答卷⑥｜骑行 02′17″｜Esri 与高德新旧屋面'
R=Random(50380)
def slab(g,west,east,north,south):
 # Seam courses are aligned at the junction of the two precincts.
 m=g['floor'];m.box((west+east)/2,(north+south)/2,-.088,east-west,south-north,.133,'pathrock')
 for x in np.arange(39,101.91,3.61):
  if west<x<east:m.box(x,(north+south)/2,.045,.024,south-north,.003,'gseam')
 for y in np.arange(-33,73,3.61):
  if north<y<south:m.box((west+east)/2,y,.045,east-west,.028,.003,'gseam')
def gloss():return R.choice(('screenA','screenB','screenB','screenC','screenD'))
def roofwork(f,w,d,z,kind='gmemb',rise=.504):
 f.box('roof',0,0,z,w-.095,d-.095,.136,kind)
 for k,r,dx,dy in [('E',1,w/2,d),('W',-1,w/2,d)]:
  f.box('roof',r*(dx-.084),0,z,.211,d,rise,'icepanel')
  f.box('roof',r*(dx-.084),0,z+rise,.254,d+.071,.071,'newrail')
 for k in (-1,1):
  f.box('roof',0,k*(d/2-.084),z,w-.374,.211,rise,'icepanel')
  f.box('roof',0,k*(d/2-.084),z+rise,w-.311,.254,.071,'newrail')
 for u in lin(-w/2+.31,w/2-.31,round(w/3.145)+1):
  f.box('frame',u,0,z+.136,.031,d-.46,.012,'gseam')
 for v in lin(-d/2+.31,d/2-.31,round(d/3.645)+1):
  f.box('frame',0,v,z+.136,w-.46,.03,.012,'gseam')
def shine(f,u,z,w,h,v=.026,n=2):
 f.box('glass',u,v+.02,z,w,.116,h,gloss())
 for j in range(n):
  mid=u+w*((j+.5)/n-.5)
  f.box('glass',mid,v+.092,z+.087,w/n-.052,.064,h*.691,gloss())
 for t in lin(u-w/2,u+w/2,n+1):f.box('frame',t,v+.158,z,.053,.104,h,'grayfin')
 for H in (0,.704*h,h):f.box('frame',u,v+.163,z+H,w+.016,.104,.056,'grayfin')
 f.box('frame',u,v+.179,z-.082,w+.08,.285,.079,'newrail')
def bay(f,u,w,maxz=42.825,level=4.76,n=10):
 f.box('wall',u,.094,.192,w,.211,maxz-.174,'coolshadow')
 zh=(maxz-level)/n
 for i in range(n):
  z=level+zh*i
  shine(f,u,z+.394,w-.095,2.427,.208,3)
  f.box('wall',u,.176,z-.194,w-.014,.109,.528,'shadowwall')
  f.box('wall',u,.23,z+2.916,w-.071,.102,.646,'coolshadow')
def blade_run(f,lo,hi,bays,h,dep):
 pitch=(hi-lo)/bays
 for a in range(bays):
  u=lo+pitch*(a+.5)
  bay(f,u-.265,pitch*.55,h-.52)
  f.box('glass',u+pitch*.36,.213,.744,.655,.094,h-1.23,'screenA')
  for v in lin(1.1,h-.83,12):f.box('frame',u+pitch*.36,.296,v,.638,.094,.073,'whitealu')
  for offset,th in [(-.444,.137),(.221,.102)]:
   p=u+pitch*offset
   f.box('wall',p,dep/2,.247,th*pitch,dep,h-.247,'snow')
   f.box('wall',p+.379*th*pitch,dep+.008,.247,.242*th*pitch,.059,h-.247,'mineral')
   for z in lin(4.65,h-1.,11):f.box('frame',p,dep+.015,z,th*pitch+.009,.027,.022,'newrail')
 f.box('wall',.5*(lo+hi),dep*.5,h-.761,hi-lo+.143,dep+.06,.769,'snow')
def fin_cap(f,w,d,h):
 f.box('roof',0,0,h-.123,w+.053,d+.117,.22,'whitealu')
 f.box('roof',0,0,h+.1,w-.154,d-.152,.032,'towerdeck')
def tower(g):
 w=55.65;dep=15.373;x=67.982;y=-22.215;h=43.93
 c=Frame(g,x,y);q=faces(g,x,y,w,dep)
 c.box('body',0,0,-.071,w,dep,h+.071,'icepanel')
 c.footprint(0,0,w,dep)
 c.box('wall',0,0,-.042,w+.24,dep+.25,.411,'granite')
 south=q['S'];north=q['N'];east=q['E'];west=q['W']
 # Twelve deep bay pairs and a solid coloured west pier in the school illustration.
 blade_run(south,-22.774,23.872,12,h,.714)
 south.box('wall',-25.35,.357,.251,5.036,.735,h-.251,'snow')
 south.box('wall',-25.27,.748,.459,3.547,.103,h-1.402,'centerorange')
 south.box('wall',-23.49,.803,.459,.113,.057,h-1.402,'clayorange')
 for k in lin(.62,h-1.21,23):south.box('frame',-25.27,.804,k,3.551,.022,.026,'clayorange')
 south.box('wall',25.845,.381,.069,4.051,.79,h-.064,'snow')
 for u in [-27.84,27.84]:
  south.box('wall',u,.369,.184,.198,.798,h-.185,'snow')
 # Recessed vertical slots wrap the side elevations.
 for sign,f in [(1,east),(-1,west)]:
  f.box('wall',0,.18,.103,dep+.029,.37,h-.101,'icepanel')
  for m,t in enumerate(lin(-5.892,2.024,5)):
   u=t*sign
   f.box('glass',u,.413,.479,.654,.131,h-1.583,'screenC')
   for offset in (-.529,.529):f.box('wall',u+offset,.459,.315,.595,.313,h-.512,'snow')
   for z in lin(4.49,h-1.09,11):f.box('frame',u,.505,z,.708,.078,.165,'lightbar')
  f.box('wall',-6.94*sign,.398,.14,1.891,.654,h-.14,'snow')
  for u in lin(3.095,7.423,4):f.box('frame',u*sign,.369,.212,.017,.02,h-.254,'newrail')
  for z in lin(2.,h-1.4,20):f.box('frame',5.2*sign,.371,z,4.79,.027,.019,'newrail')
  doors(f.off(sign*4.911),3.318,.275,3.144,.374,2,key='deep',frame='grayfin')
  f.box('door',4.911*sign,1.278,3.731,4.027,2.49,.219,'whitealu')
 # Rows on the rear elevation are inferred; detailed construction data is unavailable.
 for j in range(15):
  u=-24.78+j*3.54
  bay(north,u,2.634,h-.758)
  for a in (-1,1):north.box('wall',u+a*1.43,.361,.12,.179,.733,h-.11,'snow')
  north.box('wall',u,.166,.343,2.933,.319,4.262,'shadowwall')
  shine(north,u,1.29,2.664,2.697,.302,3)
 for i in (-9.15,9.15):
  doors(north.off(i),5.786,.237,3.469,.789,3,key='deep',frame='grayfin')
  north.box('door',i,1.626,4.109,7.254,3.424,.354,'whitealu')
  for j in range(2):north.box('stairs',i,1.49+.185*j,.064,7.102,3.137+.37*j,.171-.087*j,'steps')
 roofwork(c,w+.75,dep+1.006,h-.308,'towerdeck',.38)
 # Upstand with spaced openings, twin stair cores and stepped service screen.
 for sign in (-1,1):c.box('plant',sign*(w/2+.256),-.145,h-.095,.241,dep-.412,2.24,'icepanel')
 c.box('plant',0,-7.67,h-.095,w+.799,.279,2.37,'icepanel')
 c.box('plant',0,-7.67,h+2.279,w+.911,.353,.082,'whitealu')
 for t in lin(-24.73,18.62,12):c.box('plant',t,-7.514,h-.095,1.924,.064,1.86,'screenA')
 for x0,y0,ww,dd,hh in [(-18.771,-4.206,2.646,4.255,2.403),(6.89,-4.336,4.027,5.567,2.758),(12.95,-6.146,7.41,2.728,1.859)]:
  c.box('plant',x0,y0,h-.16,ww,dd,hh+.17,'snow')
  fin_cap(c.off(x0,y0),ww,dd,h+hh)
  c.box('plant',x0+.16,y0+dd/2,h-.13,1.046,.055,1.832,'grayfin')
 for x0,y0,ww,dd in [(17.6,-4.836,2.726,3.522),(20.43,-3.12,3.624,1.958),(23.52,-1.99,2.844,2.788),(25.775,-.605,1.978,1.031)]:
  c.box('plant',x0,y0,h-.169,ww,dd,1.458,'whitealu')
 for n in range(6):c.box('plant',23.277,-2.92+.212*n,h+.267,4.199,.101,.083,'lead')
 return q
def courtyard_link(g):
 # East wing. Double-height slot above the reception and a shaded central passage.
 x=84.032;w=23.504;n=-14.502;s=14.882;y=(n+s)*.5;d=s-n;h=16.521
 c=Frame(g,x,y);walls=faces(g,x,y,w,d)
 c.box('body',0,0,-.036,w,d,h+.021,'mineral')
 c.footprint(0,0,w,d)
 roofwork(c,w+.51,d+.208,h-.14,'gmemb',.184)
 c.box('wall',0,0,.08,w+.115,d+.137,.625,'blueStone')
 for dr in ['E','W']:
  q=walls[dr]
  for t in centers(-d*.5+.375,d*.5-.375,10):
   q.box('glass',t,.085,.826,1.944,.211,h-1.375,'screenF')
   for j in range(4):
    shine(q,t,1.254+3.811*j,1.739,2.838,.145,2)
   for k in [-1,1]:q.box('wall',t+k*1.173,.24,.17,.42,.691,h-.268,'icepanel')
   q.box('wall',t+1.397,.164,.58,.283,.369,h-.675,'snow')
  q.box('wall',0,.233,h-.563,d+.283,.74,.603,'snow')
  q.box('frame',0,.527,4.217,d-.028,.17,.232,'lightbar')
  if dr=='E':
   enter=q.off(-8.34)
   doors(enter,5.432,.278,3.446,.635,3,key='deep',frame='grayfin')
   enter.box('door',.0,1.664,4.071,6.55,3.448,.187,'whitealu')
   for st in range(2):enter.box('stairs',0,1.23+.221*st,.068,6.552,3.13+.442*st,.201-.1*st,'steps')
 # South-end projecting stair with an open light well alongside.
 c.box('body',6.016,d/2+3.56,-.029,11.492,7.12,13.631,'icepanel')
 c.box('roof',6.016,d/2+3.511,13.61,11.667,7.025,.228,'towerdeck')
 for u in [-11.62,-.22]:
  c.box('wall',u,d/2+3.48,.054,.33,6.977,13.585,'cool')
 c.box('plant',-5.921,d/2+3.08,.034,11.561,6.155,1.033,'shadowwall')
 c.box('wall',-5.81,d/2+6.815,.081,11.613,.357,13.57,'mineral')
 # A covered elevated walk along the tower. The space under the walk remains open.
 q=Frame(g,55.632,-9.834)
 q.box('roof',0,0,13.363,33.724,9.347,.672,'lightbar')
 q.box('roof',0,0,14.035,33.848,9.41,.079,'towerdeck')
 for k in (-1,1):
  q.box('wall',0,k*4.654,13.52,33.708,.213,.695,'whitealu')
  q.box('frame',0,k*4.762,13.541,33.656,.079,.165,'grayfin')
 for u in lin(-15.931,15.567,6):
  for t in [-3.162,3.634]:
   q.disc('wall',u,t,.063,.257,13.301,'whitealu',16)
   q.disc('wall',u,t,.063,.352,.517,'graphite',16)
 glasswall(q.off(4.014,-3.32),24.92,.422,12.857,20,4,'deep','screenC',.1,'grayfin')
 doors(q.off(2.224,-3.035),7.74,.291,3.681,.181,4,key='deep',frame='whitealu')
 for i in range(3):q.box('stairs',2.224,-2.201+i*.232,.047,10.04,1.79+i*.464,.269-.089*i,'steps')
 # Lower sheltered terrace above a planted court, plus two shade trees.
 g['floor'].box(55.512,4.687,.052,31.213,19.646,.038,'courtbed')
 g['floor'].box(43.856,-5.228,.079,8.456,18.35,.053,'apricotp')
 for j,xx in enumerate([53.624,65.793]):
  c0=Frame(g,xx,4.39)
  c0.box('floor',0,0,.087,8.02,10.586,.44,'shadowwall')
  c0.box('green',0,0,.522,7.531,10.071,.085,'turf')
  for sg in (-1,1):
   c0.box('wall',0,sg*5.177,.525,8.159,.371,.136,'white')
   c0.box('wall',sg*3.893,0,.525,.381,10.277,.136,'white')
  g.obj('X01',xx,4.18,.607,.53+j*1.1,.756,'连廊中庭')
 for i in range(5):
  g['floor'].box(45.05,2.21+i*2.348,.139,4.314,.376,.034,'whitePaint')
 for t in [37.85,41.091,44.44]:
  g['lamp'].disc(t,-3.618,.078,.124,.864,'grayfin',12)
  g['lamp'].disc(t,-3.618,.911,.141,.131,'lamp',12)
 # Low central connection to the lobby.
 g['body'].box(61.81,18.48,.046,20.817,7.005,8.009,'coolshadow')
 g['roof'].box(61.81,18.48,8.019,21.038,7.365,.258,'towerdeck')
 for j in range(12):
  g['frame'].box(52.195+1.739*j,18.48,8.257,.09,7.283,.167,'lightbar')
def dots(f,w,h,k):
 # A field of darker openings under the light metal cladding. Flat surface inserts keep
 # these sub-decimetre accents inexpensive in overview shots.
 rng=Random(8031+k);m=f.g['穿孔铝板 · 孔位']
 for j in range(24):
  z=h-1.147-.304*j
  for i in range(56):
   u=(w*.5-.205-.316*(i+.5*(j%2)))*(1 if k==0 else -1)
   amp=.782-.014*i+.17*cos(i*.374-j*.48)+.132*cos(i*.413+j*.64)
   if j>20:amp-=(j-20)*.143
   if amp<rng.uniform(.02,.788):continue
   if 13.34<z<14.746 and any(abs(u-t)<.814 for t in centers(-w/2+1.415,w/2-1.415,13)):continue
   r=rng.uniform(.026,.079)*(.54+amp)
   tone=rng.choice(('perfs','innerhole','fadedhole','fadedhole'))
   m.patch([f.p(u+r*cos(a*pi/3),.193,z+r*sin(a*pi/3)) for a in reversed(range(6))],tone)
def hall(g):
 x=73.261;y=43.903;w=46.238;d=43.798;h=18.806
 c=Frame(g,x,y)
 c.footprint(0,0,w,d)
 c.box('body',0,0,-.063,w-2.041,d-2.041,8.31,'screenF')
 c.box('body',0,0,8.24,w,d,h-8.229,'icepanel')
 c.box('wall',0,0,.0,w-1.782,d-1.782,.553,'blueStone')
 c.box('wall',0,0,3.978,w-.886,d-.886,.294,'newrail')
 c.box('wall',0,0,7.471,w+.173,d+.173,.768,'lightbar')
 c.box('wall',0,0,7.131,w-.291,d-.291,.34,'whitealu')
 roofwork(c,w+.219,d+.219,h-.089,'gmemb',.288)
 fs=faces(g,x,y,w,d)
 for k,dr in enumerate(['S','E','W','N']):
  q=fs[dr];L=q.L
  if dr=='N':
   for a in centers(-L*.5+1,L*.5-1,13):q.box('wall',a,.065,8.51,.052,.199,9.402,'mineral')
   continue
  low=q.off(0,-1.023)
  glasswall(low,L-2.082,.577,6.592,round((L-2.08)/1.468),3,kind='deep',tone='screenF',frame='grayfin',vthick=.072,joint=.061)
  for u in lin(-L*.5+1.131,L*.5-1.131,9):
   q.box('wall',u,-.497,.144,.471,.798,7.148,'grayfin')
   q.box('frame',u,-.094,.132,.295,.068,7.16,'lightbar')
  q.box('wall',0,.063,8.239,L+.096,.157,h-8.262,'icepanel')
  for t in lin(-L*.5+.256,L*.5-.256,27):q.box('frame',t,.154,8.307,.019,.029,10.253,'lightbar')
  for zz in lin(8.404,h-.25,7):q.box('frame',0,.153,zz,L-.042,.024,.021,'lightbar')
  for t in centers(-L/2+1.415,L/2-1.415,13):
   q.box('wall',t,.182,13.402,1.085,.104,1.187,'whitealu')
   q.box('glass',t,.242,13.477,.882,.053,1.014,'screenF')
   q.box('frame',t,.296,13.472,.076,.048,1.045,'grayfin')
   q.box('frame',t,.312,13.436,1.06,.131,.067,'lightbar')
  if k<2:dots(q,L,h,k)
  for t in lin(-L/2+1.254,L/2-1.013,15):q.box('lamp',t,-.1,7.055,.303,.203,.079,'lamp')
 # Bronze canopies and three pairs of entry doors.
 face=fs['S']
 for a in (-13.92,-4.432,4.51):
  doors(face.off(a),6.894,.295,3.322,-.001,3,'deep','lightbar')
  face.box('door',a,1.203,3.694,9.174,3.646,.285,'bronzeL')
  face.box('frame',a,3.034,3.797,9.174,.072,.283,'newrail')
  for u in [-4.059,4.067]:face.disc('door',a+u,2.594,.119,.091,3.691,'grayfin',12)
 for j in range(3):face.box('stairs',-4.365,1.697+.198*j,.053,30.183,3.929+.401*j,.249-.083*j,'steps')
 for a in [-17.831,13.86,18.877]:
  for t in (-1.045,.985):face.box('floor',a+t,4.432,.071,.34,.471,.383,'shadowwall')
  for t in range(4):face.box('floor',a,4.22+.145*t,.439,3.336,.126,.086,'timber')
 for sig in (-1,1):
  g['wall'].box(x+sig*(w*.5-.901),y,.106,.164,d-2.933,.694,'newrail')
 east=fs['E'];side=east.off(d/2+.36)
 doors(side,4.79,.318,3.848,-.598,2,'deep','whitealu')
 side.box('door',0,2.474,10.154,5.67,6.432,.603,'centerorange')
 for sg in [-1,1]:
  side.box('door',sg*2.605,2.61,.117,.516,6.139,10.16,'centerorange')
  side.box('frame',sg*2.355,2.942,.141,.053,5.42,9.991,'clayorange')
 side.box('door',0,1.441,4.73,4.94,3.535,.361,'whitealu')
 for j in range(3):side.box('stairs',0,2.594+.187*j,.067,5.337,5.749+.374*j,.252-.084*j,'steps')
 for j in range(6):east.box('stairs',-3.76,1.094+j*.177,.05,31.091,2.611+.36*j,.768-.127*j,'curbblue')
 for t in (-19.297,11.766):
  east.rod('rails',(t,.76,1.802),(t,4.366,1.067),.05,'inox')
  for i in range(5):east.disc('rails',t,.76+i*.896,.8-.151*i,.057,1.002,'inox',10)
 for t in (-13.244,4.299,15.514):
  doors(fs['W'].off(t),3.724,.201,3.439,.051,2,'deep','whitealu')
  fs['W'].box('door',t,.746,3.96,4.772,2.847,.201,'whitealu')
def build():
 with G('F04','融创中心 · 校方建设方案',(67.982,-17.701),source,'白色高层、连续竖向分格、橙色端墙，东翼连通体育馆，院内有架空连廊。层高与不可见面按比例推定。')as g:
  slab(g,38.155,102.209,-33.278,21.986)
  tower(g);courtyard_link(g)
  g.occupy(rectpts(68.192,-4.598,57.821,53.117))
 with G('F05','活动中心 · 体育馆',(73.261,43.903),source,'方形的大跨度体育馆，上部浅色穿孔表皮，下部内退玻璃立面与门廊。按校方建设效果图和屋面影像复原。')as g:
  slab(g,38.155,102.209,21.986,74.16)
  hall(g)
  g.occupy(rectpts(68.192,45.877,57.821,47.783))

"""Student dining halls, west facades facing the Qinshen road.
Geometry comes from the identified panoramas and rectified aerials. The dated
service signs follow the view being modelled, not a claim of current tenancy.
"""
from finekit import *
def woodfield(f,u,v,z,w,h,pitch=.116,repeat=1):
 # Mitred planks, trimmed explicitly at every edge rather than a picture/decal.
 for j in range(repeat):
  l=-w/2+j*w/repeat;r=l+w/repeat
  ang=(1 if j%2 else -1)
  gap=.0035
  def clip(poly,bound,sgn):
   result=[]
   for p,q in pairs(poly):
    a=sgn*(p[1]-ang*p[0]-bound);b=sgn*(q[1]-ang*q[0]-bound)
    if a>=0:result.append(p)
    if (a<0)!=(b<0):result.append(seg(p,q,a/(a-b)))
   return result
  for i in range(floor(-w*.5/pitch)-1,ceil((h+w*.5)/pitch)+1):
   pts=clip(clip([(l+.002,.004),(r-.002,.004),(r-.002,h-.004),(l+.002,h-.004)],i*pitch+gap,1),(i+1)*pitch-gap,-1)
   if len(pts)>2 and abs(area(pts))>.00018:
    uprofile(f,'斜拼木饰面',[(u+x,z+t) for x,t in pts],v,.018,'boardOak'+str(rand.choice([1,1,2,2,3,4,4,5])))
def one_porch(f,b):
 # Doorway, bronze slider tracks, timber panels and raised stone name fascia.
 z=b+3.97;d=4.124;w=16.55
 deck_steps(f,w+.19,d+.107,b,10,'stepsRose','whiteGranite',.333,mid=[0],warning=[.801,3.27,5.849],lateral=True)
 vestibule(f,0,.177,b,8.272,2.799,8,'teaBronze','alloyLite',.801,pairsAt=[2,4,6])
 for s in [-1,1]:
  vestibule(f,s*5.298,.104,b,1.88,2.721,2,'alloyDark','signNavy',None,pairsAt=[1])
  for x,width in [(4.202,.363),(6.411,.475)]:
   f.box('木饰面基层',x*s,.208,b,width,.421,3.585,'oakEdge')
   woodfield(f,x*s,.416,b,width-.021,3.581,.139)
  for x in [1.898,2.251,2.63,2.956]:
   f.box('门帘',s*x,.302,b+.063,.318,.019,2.247,'louvreSmoke')
 f.box('木饰面基层',0,.207,b+2.689,13.388,.598,1.262,'oakEdge')
 woodfield(f,0,.502,b+2.714,13.293,1.206,.121,10)
 for t in [2.681,3.869]:f.box('木饰面基层',0,.526,b+t,13.457,.095,.065,'teaBronze')
 letters(f,'禧进甲餐厅',.362,.531,b+3.304,.974,.644,'ivoryText','wei',.051,.638)
 # Curved inlaid marks on the timber sign, trimmed in pale metal.
 for u0,v0,off,k in [(-2.653,.498,0,'oakEdge'),(-2.653,.564,0,'ivoryText'),(-2.653,.578,.058,'vermillion')]:
  pts=[(-.365,-.175),(-.226,-.09),(-.028,.08),(.002,.228),(-.108,.374),(.126,.316),(.249,.212),(.165,.046),(.016,-.152),(-.162,-.206)]
  uprofile(f,'木楣嵌饰',[(u0+x*(1-3*off),b+3.282+y*(1-2*off))for x,y in pts],v0,.072 if k=='oakEdge' else .022,k)
 for off,v0,k in [(0,.498,'oakEdge'),(0,.562,'ivoryText'),(.037,.579,'stairBlue')]:
  uprofile(f,'木楣嵌饰',[(-2.645+x*(1-4*off),b+3.29+y*(1-3*off))for x,y in [(-.275,-.262),(.081,-.143),(.313,.141),(.387,.065),(.274,-.194),(.04,-.307)]],v0,.068 if k=='oakEdge' else .019,k)
 for s in [-1,1]:
  xx=s*5.773
  f.box('防撞腰贴',xx,.125,b+1.031,.684,.007,.105,'stairBlue')
  for i,ch in enumerate('大吉' if s<0 else '开业'):
   f.text(ch,xx,.128,b+1.461-i*.746,.259,.235,'porcelainInk','li',.014)
 # A squat wooden stool at the side of the entrance, next to the return.
 f.box('门厅配套',4.914,.947,b+.365,.403,.369,.05,'brassTile')
 for x in [-.143,.143]:
  for t in [-.137,.137]:f.box('门厅配套',4.914+x,.947+t,b,.046,.048,.379,'brassTile')
 for z0 in [.133,.303]:
  for s in (-1,1):f.box('门厅配套',4.914,.947+.137*s,z0+b,.297,.035,.038,'brassTile')
 for side,st in [(-1,'博雅餐厅'),(1,'餐厅')]:
  f.text(st,side*5.571,.558,b+3.309,1.575,.413,'ivoryText','wei',.037)
 # Wooden posts with diagonally laid strips wrapping all 4 faces and bronze corner flashing.
 for s in [-1,1]:
  u=s*3.734;v=3.376
  f.box('木饰面基层',u,v,b,.965,1.035,z-b+.026,'oakEdge')
  f.box('门厅配套',u,v,b+.003,1.004,1.086,.113,'footBlack')
  for ff in faces(f.g,*f.at(u,v),.965,1.035,f.a).values():
   woodfield(ff,0,-.002,b+.113,ff.L-.063,z-b-.128,.119)
   for t in [-1,1]:ff.box('包角铜条',t*(ff.L-.033)*.5,.003,b+.11,.042,.042,z-b-.11,'teaBronze')
  notice(f,u,v+.542,b+1.83,.534,.696,'noticeLime','metalGold',10)
  f.box('门厅配套',s*6.996,.138,b+.623,.603,.176,.212,'steelDull')
  f.box('门厅配套',s*6.996,.073,b+.578,.514,.122,.058,'alloyDark')
  if s<0:nameplate(f,'学一食堂',s*7.14,.188,b+.644,.884,.208,'signNavy','ivoryText',th=.046)
 # Coffered underside, spotlight lenses and granite fascia.
 f.box('悬挑雨篷',0,d/2,z-.013,w,d+.09,.216,'flatPanel')
 f.box('门厅饰面',0,d/2,z+.186,w-.132,d-.028,1.333,'gateSide')
 for zz in [z+.049,z+1.473]:
  f.box('栏板与檐口',0,d/2,zz,w+.147,d+.181,.186,'whiteGranite')
 f.box('檐口滴线',0,d/2,z+1.401,w+.061,d+.113,.079,'teaBronze')
 f.box('檐口防水',0,d/2,z+1.66,w-.141,d-.17,.037,'deck')
 for u in centers(-8.029,8.029,10):
  for v in (1.389,3.282):
   if abs(abs(u)-3.734)>.69 or v<2:downlight(f,u,v,z-.013,.098)
 letters(f,'学一食堂',0,d-.011,z+.831,2.583,.766,'redGlaze','li',.096,.943,'teaBronze')
 for u in lin(-7.76,7.76,7):
  f.box('门檐金属接缝',u,d-.001,z+.256,.012,.016,1.14,'cloudGrey')
 # A refuse bin tucked under the canopy and a small entrance mat.
 f.box('门厅配套',2.975,1.178,b,.487,.476,.793,'noticeRed')
 f.box('门厅配套',2.975,1.178,b+.781,.541,.542,.086,'redEdge')
 for s in [-1,1]:f.box('门垫',1.94*s,1.101,b+.003,2.397,1.335,.017,'darkSill')
def one_arc(g):
 # North building: a real round SW corner wrapping round the stairwell.
 cx,cy=591.854,-120.527;r=6.663;N=15;h=15.894
 xs=653.715;yn=-127.46
 arcPts=arc(cx,cy,r,N,pi*.5,pi,False)
 pts=[(cx-r,yn),(xs,yn),(xs,cy+r)]+arcPts
 g.occupy(pts)
 m=g['附楼与弧形楼梯间'];m.poly(pts,-.056,h+.055,'roseGrid')
 g['附楼屋面'].poly(pts,h,.157,'slabRoof')
 for i,(a,b) in enumerate(pairs(pts)):
  t=edge(g,b,a);w=t.L
  t.box('屋面收边',0,-.025,h-(.137 if i>2 else .14),w+.002,.258,.553,'gateSide' if i>2 else 'roseGrid')
  t.box('铝板压顶',0,-.021,h+.403,w+.022,.312,.093,'whiteGranite')
  if i==0 or i==1 or i==2:
   start=0 if i!=2 else 1.0
   n=[17,3,16][i]
   for l in range(4):
    z=.347+l*3.837
    for j,u in enumerate(centers(-w/2+.463,w/2-.463-start,n)):
     if i==2 and not l and j<3:continue
     ww=(w-.933-start)/n-.395
     sash(t,u,.264,z+1.093,ww,2.001,3,(.709,),'skygrey','steelDull',rand.random()<.5,openAt=0 if rand.random()<.114 else -1,detail=0)
     t.box('附楼窗台',u,.202,z+.95,ww+.138,.541,.145,'pebble')
     if l>0 and rand.random()<.417:condense(t,u+.847,.014,z+.187,.922)
    t.box('附楼层间',-.5*start,.107,z-.083,w-start-.068,.273,.205,'roseGrid')
   continue
  t.box('幕墙内衬',0,.054,0,w+.044,.267,h,'inside')
  t.box('弧形楼梯间基座',0,.245,-.039,w+.049,.463,.812,'whiteGranite')
  t.box('弧形楼梯间冠部',0,.245,h-1.163,w+.051,.494,1.537,'gateSide')
  for k in range(4):
   z=.762+k*3.507
   # Stagger the framing returns by 1.4 mm where adjacent bevel caps meet.
   curtainwall(t,0,.323,z+.0014*(i%2),w+.025,3.408,1,3,['jadePane','willowTint','jadePane'],'steelDull',.033,part='弧形幕墙龙骨',back=False,opens=[(0,1)] if k and i in [5,8,12,15] else [])
   t.box('弧形水平分带',0,.377,z+3.228,w+.065,.199,.297,'alloyLite')
   # inner landing slab silhouette
   t.box('楼梯间休息平台',0,.207,z+1.566,w+.017,.119,.137,'sandVeil')
 # The upper link is kept off the ground to leave a passage.
 q=Frame(g,585.311,-111.299,pi/2)
 W=5.242
 q.box('架空连廊',0,-4.924,5.065,W,9.881,10.24,'gateSide')
 q.box('连廊檐带',0,-4.939,5.036,W+.036,10.06,.168,'flatPanel')
 q.box('连廊檐带',0,-4.929,15.304,W+.093,10.181,.242,'sheetZinc')
 for j in range(3):
  z=5.55+3.294*j
  for out in [q,q.off(0,-9.89,pi)]:
   sash(out,0,.172,z+.233,W-.557,2.139,5,(.677,),'willowTint','steelDull',detail=0)
   for s in [-1,1]:out.box('连廊边框',s*(W-.234)/2,.121,z-.327,.253,.389,3.347,'whiteGranite')
   out.box('连廊边框',0,.111,z+2.377,W-.496,.349,.933,'gateSide')
 for v in [-1.14,-4.51,-8.457]:
  q.box('廊下梁格',0,v,4.798,W,.287,.248,'steelDull')
  downlight(q,0,v,4.789,.128)
 q.box('连廊后门',0,-8.419,-.004,W-.042,.24,5.04,'alloyDark')
 vestibule(q,0,-8.277,.094,4.273,3.151,4,'alloyLite','signAqua',back=False)
 nameplate(q,'美食城',0,-7.92,3.811,4.95,.793,'bannerGarnet','ivoryText','li')
 q.box('连廊后门',0,-7.67,4.272,W,1.756,.197,'sheetZinc')
 solar(Frame(g,622.75,-120.54),0,0,h+.219,49.831,10.17,3)
 plantbox(Frame(g,648,-120),0,0,h+.165,5.683,5.113,2.231,'roseGrid',False)
def first(g):
 reset(g,'学一食堂','校园全景 45、46 与航拍屋面','粉色小面砖与白色中框。西门有挑檐、木饰面方柱和防滑石阶。北侧以架空连廊接通弧形玻璃楼梯间。')
 f=Frame(g,585.078,-94.916,pi/2)
 w=27.652;d=36.818;b=1.485;H=4.097;top=b+4*H
 # The structural core sits behind the plane of the outer sashes, including the glass entry.
 frame=f.off(0,-d/2-.193)
 fs=shell(frame,w-.741,d-1.322,top,'roseGrid',foot=False)
 f.footprint(0,-d/2,w,d)
 f.box('石材基座',0,-d*.5,-.038,w+.071,d+.058,b+.044,'whiteGranite')
 roofkit(f.off(0,-d*.5),w,d,top,'roseGrid',.596)
 for i in range(4):
  z=b+i*H;openings=[]
  if i:
   for s in [-1,1]:
    for j in range(3):openings.append((s*(5.097+3.376*j),2.936,z+1.071,z+3.439))
   openings.append((0,6.735,z+.63,z+3.62))
  else:openings=[(-11.849,2.876,z+.954,z+3.525),(-8.459,2.965,z+.954,z+3.525),(0,13.106,z,z+3.713),(8.459,2.965,z+.954,z+3.525),(11.849,2.876,z+.954,z+3.525)]
  infill(f,0,w,z,top+.031 if i==3 else z+H-.003,.013,.755,'roseGrid',openings)
  for j,(u,ww,lo,hi)in enumerate(openings):
   if ww>8:continue
   central=ww>5
   sash(f,u,-.155,lo,ww,hi-lo,8 if central else 4,(.236,.709) if central else (.704,),
        'shop' if not i else ('skygrey' if i%2 else 'jiSilver'),'steelDull',
        ('silverVeil','ivoryVeil','blueVeil') if i>1 and j%3 else None,
        openAt=(3 if central else 0) if i and (j+2*i)%4==2 else -1,bar=.061)
   f.box('玻璃窗台',u,-.055,lo-.09,ww+.109,.345,.094,'roughPink' if not central else 'alloyLite')
   if central and i>1:
    for ix,x in enumerate(centers(-ww/2,ww/2,8)):
     f.box('窗下磨砂玻璃',x,-.117,lo+.057,ww/8-.069,.019,.613,'milk')
  if i:
   for s in [-1,1]:
    for t in [3.529,6.79,10.167,13.622]:
     f.box('陶砖竖肋',s*t,.087,z-.003,.288 if t!=3.529 else .463,.409,H-.001,'roseGrid' if t!=3.529 else 'gateSide')
    if i>=2:
     for j in range(3):
      if s<0 or j==1:
       x=s*(5.087+3.374*j)
       if s<0:blueawning(f,x,.061,z+3.569,3.133,.947)
       condense(f,x+.651,.12,z+.108,.951)
   for x in [-2.387,1.422]:
    if i>=2:condense(f,x,.25,z-.167,.96)
   f.box('白色窗间墙',0,.118,z-.391,7.44,.412,1.012,'gateSide')
   if i>=2:blueawning(f,0,.153,z+3.693,6.885,.879)
 f.box('白色窗间墙',0,.131,top-.463,7.436,.436,1.585,'gateSide')
 f.box('白色窗间墙',0,.128,top+1.084,7.533,.585,.112,'alloyLite')
 for sig in [-1,1]:
  t=f.off(sig*w/2,-d/2,-sig*pi/2)
  for i in range(4):
   z=b+H*i;opens=[]
   for j,u in enumerate(centers(-d/2+.571,d/2-.571,9)):
    end=(u*sig< -12.95)
    if sig<0 and u*sig< -9:continue
    ww=1.644 if end else 3.145
    start=z+(1.331 if end else .82);height=1.321 if end else 2.613
    opens.append((u,ww,start,start+height))
    sash(t,u,-.168,start,ww,height,2 if end else 4,(.731,),'skygrey','steelDull',rand.random()<.466,bar=.054,detail=0)
    t.box('玻璃窗台',u,-.031,start-.12,ww+.119,.399,.123,'pebble')
    if i and not end and rand.random()<.42:condense(t,u-.688,.016,z+.099,.965)
   infill(t,0,d-.046,z,z+H-.002,.001,.428,'roseGrid',opens)
  for u in [-d/2+.295,d/2-.295]:drain(t,u,.126,.364,top+.21,'alloyLite')
 # Match the less visible rear with a shallow service entrance and regular windows.
 t=f.off(0,-d,pi)
 for i in range(4):
  z=b+H*i;op=[]
  for j,u in enumerate(centers(-w/2+.61,w/2-.61,7)):
   if i==0 and j==3:continue
   op.append((u,3.143,z+1.047,z+3.321))
   sash(t,u,-.062,z+1.047,3.143,2.274,4,(.697,),'skygrey','steelDull',j%3==0,detail=0)
  infill(t,0,w-.74,z,z+H-.004,.02,.533,'roseGrid',op)
 vestibule(t,0,.214,b,3.47,2.841,4)
 deck_steps(t,4.452,1.483,b,10,'stepsGray','pebble')
 t.box('后场雨篷',0,1.024,b+3.083,4.65,2.388,.193,'gateSide')
 one_porch(f,b)
 one_arc(g)
 r=Frame(g,603.49,-94.918)
 plantbox(r,7.29,-3.47,top+.124,7.116,8.499,2.752,'roseGrid')
 # Flat ducts and extract vents, all sitting on the roof.
 for u,v in [(-3.342,-7.501),(12.661,2.386)]:
  for j in range(3):cooler(r,u-2.05*j,v,top+.108,'alloyLite',1.047)
  r.box('屋面风管',u-2.053,v+1.021,top+.113,6.07,.493,.389,'sheetZinc')
 for s in [-1,1]:
  for u in [-16.77,16.77]:finial(r,u,s*12.529,top+.106,2.883)
 wing(g,644.562,-95.689,17.974,29.663,2,4.236,.424,'old','sugarGrid',front='NS',sides='EW',bays=4,air=.125)

def freestanding(q,base,title,body,large=False):
 # Matched pair of folding wheeled direction boards, clear of the three entrances.
 k='活动告示板'; w=.674 if large else .584
 angle=.186;h=1.123;d=sin(angle);c=cos(angle)
 def point(x,t,a=0):return (x,(h-t)*d+a*c,base+.114+t*c+a*d)
 def panel(x,t,w,H,a,k0):
  pbox(q,k,[point(x+dx,t+dz,a) for dx,dz in rectpts(0,0,w,H)],.014,(0,c,d),k0)
 def ink(s,t,w0,h0):
  q.text(s,*point(0,t,.021),w0,h0,'porcelainInk','hei',.006)
  ux,uy=q.u;vx,vy=q.v
  q.g.info['labels'][-1]['basis']=[[ux,uy,0],[-vx*d,-vy*d,c],[vx*c,vy*c,d]]
 panel(0,h/2,w-.023,h,.001,'kioskAqua' if large else 'signNavy')
 for side in [-1,1]:
  x=side*w/2
  for t0 in [-1,1]:
   q.rod(k,(x,t0*(h+.052)*d,base+.051),(x,0,base+.114+h*c),.022,'steelDull',9)
   q.rod(k,(x-.016,t0*(h+.052)*d,base+.05),(x+.016,t0*(h+.052)*d,base+.05),.049,'footBlack',12)
  q.rod(k,(x,-.157,base+.351),(x,.157,base+.351),.013,'steelDull',8)
 for t in [.002,h]:
  q.rod(k,point(-w/2,t),point(w/2,t),.022,'steelBright',8)
 if large:
  ink(title,.957,.455,.097)
  for j,ch in enumerate(body):ink(ch,.768-j*.138,.122,.109)
 else:
  panel(0,.982,w-.057,.189,.022,'ivoryText')
  for j in range(7):panel(0,.765-.083*j,w-.196-(j%3)*.041,.02,.023,'ivoryText')
  panel(0,.112,w-.054,.092,.023,'noticeRed')
def two_porch(f,b):
 # A full-width eave with four tiled round columns, reveal and repeated soffit beams.
 w=26.718;d=4.331;z=b+4.03
 end=deck_steps(f,w+.235,d+.536,b,3,'footBlack','darkSill',.402,side=False,plate='slabRoof')
 f.box('悬挑雨篷',0,d/2,z-.017,w,d+.12,.311,'softPillar')
 f.box('门厅饰面',0,d/2,z+.24,w+.034,d+.156,1.125,'ivoryGrid')
 f.box('栏板与檐口',0,d/2,z+1.336,w+.178,d+.261,.235,'ivoryGrid')
 f.box('檐口滴线',0,d/2,z+1.298,w+.101,d+.198,.046,'steelDull')
 f.box('檐口防水',0,d/2,z+1.572,w-.211,d-.09,.054,'deck')
 for x in lin(-12.58,12.58,9):
  f.box('廊下梁格',x,1.789,z-.212,.244,3.613,.214,'softPillar')
 f.box('廊下梁格',0,3.611,z-.235,w-.093,.3,.233,'softPillar')
 for x in [-10.762,-4.737,4.737,10.762]:
  f.disc('圆柱面砖',x,3.57,b+.066,.415,z-b-.235,'ivoryGrid',48)
  f.disc('圆柱面砖',x,3.57,b,.433,.098,'slateBlock',40)
  f.disc('圆柱面砖',x,3.57,z-.261,.439,.064,'ivoryGrid',40)
  for h in lin(b+.248,z-.553,15):f.disc('柱箍与砖缝',x,3.57,h,.42,.009,'whiteGranite',32)
  if abs(x)<5:
   notice(f,x,3.966,b+1.733,.514,.913,'signAqua','ivoryText',9)
 for x in [-9.57,-6.79,-2.84,0,2.84,6.79,9.57]:
  downlight(f,x,2.132,z-.02,.111)
 spots(f,22.076,d-.177,z-.013,7)
 letters(f,'学二食堂',0,d+.08,z+.775,2.558,.727,'redGlaze','li',.1,.927,'redEdge')
 # Actual secondary signs are 第二餐厅, distinct from the name over the eave.
 vestibule(f,0,-.042,b,8.66,2.759,10,'steelBright','signNavy',.767,pairsAt=[3,5,7])
 f.box('标识底板',0,.103,b+2.736,8.723,.246,.865,'footBlack')
 for s in [-1,1]:
  nameplate(f,'第二餐厅',s*2.641,.205,b+3.182,3.414,.782,'menuLight','redEdge','hei',.063,'plain',.628)
  # Doorway leaf, narrow side panels and visible striped protection curtains.
  for j in range(8):
   x=s*(.918+(j+.5)*.211)
   f.box('门口软帘',x,.066,b+.059,.207,.024,2.043,'louvreSmoke')
   f.box('门口软帘',x-.095,.084,b+.059,.011,.018,2.043,'steelDull')
  notice(f,s*5.017,.035,b+1.956,1.063,1.011,'noticeYellow','noticeRed',9)
  sash(f,s*7.783,-.112,b+1.103,2.349,2.129,3,(.69,),'willowTint','steelDull',None)
  f.box('玻璃窗台',s*7.783,-.09,b+1.011,2.52,.477,.096,'whiteGranite')
  sink(f,s*8.477,.571,b,3.985,5)
  nameplate(f,'洗手消毒处',s*9.894,.029,b+1.844,1.739,.365,'signNavy','ivoryText','hei',.045)
  f.disc('排水立管',s*11.302,.164,b+1.069,.066,2.972,'alloyLite',10)
  f.rod('排水立管',(s*11.302,.164,b+1.074),(s*12.331,.164,b+.098),.07,'alloyLite',9)
  f.box('廊下告示牌',s*12.473,.106,b+2.029,.822,.194,.47,'signAqua')
  # Stainless stanchions confined to each edge of the central path.
  for x in [s*3.166,s*.982]:
   for vv in [end+.309,end+1.364,end+2.461]:
    f.disc('排队栏杆',x,vv,.014,.196,.048,'steelBright',16,.134)
    f.disc('排队栏杆',x,vv,.054,.026,.738,'steelBright',10)
    f.disc('排队栏杆',x,vv,.753,.041,.095,'alloyDark',9)
   f.box('排队栏杆',x,end+1.391,.766,.019,2.151,.059,'noticeRed')
  for j in range(3):
   f.box('步级标贴',s*2.071,d+.55+j*.402,b-.142-j*(b-.024)/3,.934,.016,.068,'noticeRed')
 for x in [-2.065,0,2.065]:
  f.box('入口防滑毯',x,end+1.378,.014,1.143,2.619,.031,'bannerGarnet')
  for j in range(10):f.box('入口防滑毯',x,end+.221+j*.255,.045,1.112,.017,.003,'noticeRed')
 # Period-neutral wayfinding in the positions of the temporary signs on the reference.
 for u,v,a in [(-1.265,end+2.875,.131),(3.698,end+2.84,-.223)]:
  freestanding(f.off(u,v,a),.032,'进入餐厅','请排队就餐',True)
 for u in [-1.355,1.351]:
  freestanding(f.off(u,end+.488),.036,'','')
 for u,k in [(4.078,'signNavy'),(4.452,'noticeRed')]:
  f.box('门厅配套',u,.731,b-.003,.247,.295,.045,'footBlack')
  f.box('门厅配套',u,.731,b+.027,.271,.324,.788,k)
  f.box('门厅配套',u,.743,b+.78,.307,.352,.048,'steelDull')
  f.box('门厅配套',u,.919,b+.648,.158,.024,.075,'footBlack')
 for i in range(3):
  for x in [-2.071,2.071]:
   for j in range(10):
    f.box('步级标贴',x-.351+.078*j,d+.563+i*.402,b-.127-i*(b-.024)/3,.041,.008,.029,'ivoryText')
 nameplate(f,'第二餐厅欢迎您',0,.233,b+3.008,1.835,.298,'textBlack','brightLed','hei',.033,'plain',.677)
def service_lane(f,d,b,H,N,material,n,style=0):
 for k in range(N):
  t=b+H*k
  holes=[]
  for i,x in enumerate(centers(-d/2+.733,d/2-.733,n)):
   dw=(d-1.466)/n;ww=dw*(.79 if k else .894)
   if k==0 and i in (n-3,) and style:
    holes.append((x,ww,b,b+3.18))
    vestibule(f,x,-.103,b,ww,3.18,4,'steelDull','signNavy',.739,pairsAt=[2])
    f.box('侧门雨篷',x,.598,b+3.29,ww+.695,1.928,.164,'gateSide')
    deck_steps(f.off(x),ww+.402,1.076,b,4,step=.311,side=False,foot=False)
    continue
   s=t+(1.126 if k else .873);h=H*(.567 if k else .632)
   holes.append((x,ww,s,s+h))
   sash(f,x,-.144,s,ww,h,4,(.73,),'skygrey' if k else 'willowTint','steelDull',k and i%4==2,openAt=0 if (k+i)%7==3 else -1,detail=0)
   f.box('玻璃窗台',x,-.052,s-.081,ww+.063,.375,.086,'pebble')
   if (i+style)%3==1 and k:condense(f,x-.743,.045,t+.15,1.011)
   if not k and i%5==1:
    for x0 in centers(x-ww/2,x+ww/2,max(2,round(ww/.168))):f.box('防护窗栅',x0,.079,s,.021,.027,h,'alloyLite')
  infill(f,0,d,t,t+H-.004,.015,.556,material,holes)
 for s in [-1,1]:
  drain(f,s*(d/2-.323),.13,.256,b+H*N+.381)
 f.box('外墙板',0,.122,b+H*N-.551,d+.062,.267,.667,material)
def second(g):
 reset(g,'学二食堂','校园全景 46、45、49 与航拍屋面','西立面为白色竖向面砖、斜收窗洞、四根圆柱与长挑檐。檐下保留第二餐厅的两块副牌和两组不锈钢洗手池。')
 f=Frame(g,593.0195,-55.619,pi/2)
 w=29.251;d=46.919;b=.527;H=4.595;h=b+H*2
 q=f.off(0,-d/2)
 f.footprint(0,-d/2,w,d)
 # Core is recessed behind both the splayed aperture and the entrance.
 f.box('body',0,-(d+1.847)/2,-.067,w-.854,d-2.591,h+.068,'sugarGrid')
 f.box('石材基座',0,-d/2,-.058,w+.042,d-.007,b+.061,'slateBlock')
 f.box('首层内墙',0,-1.19,b+.009,w-.787,1.408,4.293,'inside')
 infill(f,0,w,b+.006,4.691,.017,.56,'ivoryGrid',[(-7.783,2.349,b+1.103,b+3.232),(0,8.66,b,b+2.798),(7.783,2.349,b+1.103,b+3.232)])
 f.box('上层过梁',0,-.993,4.68,w,2.869,1.134,'ivoryGrid')
 # A 1.67 m deep recess with an actual trapezoidal cross section and five paired windows.
 low=5.629;head=10.048
 f.box('外墙板',0,-1.728,low,11.095,.589,head-low+.749,'ivoryGrid')
 for s in [-1,1]:
  pts=[(5.299,-1.448),(8.613,.322),(w/2,.322),(w/2,-2.744),(5.299,-2.744)]
  f.poly('斜收洞口',[(s*x,v)for x,v in pts],low,head-low+.811,'ivoryGrid')
  f.box('上层窗边框',s*5.263,-1.323,low,.246,.294,head-low+.413,'ivoryGrid')
 for j,x in enumerate(centers(-5.18,5.18,5)):
  for i,z in enumerate([low+.004,8.371]):
   sash(f,x,-1.369,z,1.922,1.653 if i else 2.494,2,(),'jiSilver','steelBright',None,back=None,bar=.044)
  if j<4:f.box('上层窗边框',x+1.036,-1.238,low,.241,.445,head-low+.127,'ivoryGrid')
 f.box('上层窗边框',0,-1.246,8.134,10.55,.352,.248,'ivoryGrid')
 f.box('上层窗边框',0,-1.261,9.998,10.66,.35,.502,'ivoryGrid')
 f.box('外墙板',0,-.964,10.177,w,2.576,1.462,'ivoryGrid')
 f.box('铝板压顶',0,-.854,11.62,w+.112,2.502,.09,'whiteGranite')
 for u in lin(-7.728,7.728,6):downlight(f,u,.114,10.173,.086)
 for s in [-1,1]:
  side=q.off(s*w/2,0,-s*pi/2)
  service_lane(side,d-.061,b,H,2,'sugarGrid',10,1 if s>0 else 0)
  side.box('侧墙檐带',0,.106,b+H-.452,d-.039,.211,.222,'ivoryGrid')
 rear=q.off(0,-d/2,pi)
 rear.box('后场墙',0,-.338,b,w-.071,.77,h-b,'sugarGrid')
 roofkit(q,w-.022,d-.018,h,'sugarGrid',.733)
 solar(Frame(g,616.47,-55.615),1.275,.27,h+.176,31.774,23.62,6)
 for x in (596.31,636.517):
  plantbox(Frame(g,x,-53.462),0,0,h+.121,3.265,11.91,2.048,'sugarGrid',True)
 for s in [-1,1]:
  for i in [0,1,2]:cooler(q,s*11.897,18.67-i*1.91,h+.123,'softPillar')
  for x in lin(-11,11,9):q.box('屋面桥架',x,16.99*s,h+.121,.142,.374,.277,'steelDull')
  q.box('屋面桥架',0,16.99*s,h+.318,22.95,.227,.197,'sheetZinc')
 two_porch(f,b)
 # Service blocks to the east and south. Do not imply these are public entries.
 wing(g,646.938,-57.885,13.917,30.422,2,4.314,.577,'old','sugarGrid',bays=3,front='SN',sides='E',air=.202)
 wing(g,612.071,-19.331,39.017,10.017,2,4.433,.318,'broad','sugarGrid',bays=7,air=.15)
 wing(g,638.202,-24.349,13.009,17.013,1,3.588,.41,'old','beige',bays=3,air=0,shade='lightroof')
 for x0 in (607.296,617.99,625.336):
  g['plant'].box(x0+2.02,-13.064,-.058,6.452,1.528,.103,'stepsGray')
  for j in range(3):cooler(Frame(g,x0,-13.547),j*2.02,.483,.043,'alloyLite',1.288)

def third(g):
 reset(g,'综合餐厅','校园全景 53 与校园航拍','球场一侧的三层餐厅。门厅上方为嵌空菱形、电子屏和石材门楣，雨篷两边设洗手池和侧向坡道。')
 w=45.573;d=29.662;H=4.564;b=.526;h=b+H*3
 f=Frame(g,611.942,119.971,pi/2);r=f.off(0,-d/2)
 f.box('body',0,-d/2,-.05,w-.98,d-1.028,h+.05,'creamGrid')
 f.footprint(0,-d/2,w,d)
 f.box('石材基座',0,-d/2,-.045,w+.044,d+.122,b+.061,'whiteGranite')
 roofkit(r,w,d,h,'creamGrid',.744)
 for s in [-1,1]:
  side=r.off(s*w/2,0,-s*pi/2)
  service_lane(side,d-.078,b,H,3,'creamGrid',6,1)
  q=f.off(15.783*s)
  for lev in range(3):
   t=b+lev*H
   opens=[]
   for j,x in enumerate([-3.071,3.071]):
    lo=t+.695
    opens.append((x,5.63,lo,lo+3.21))
    sash(q,x,-.112,lo,5.63,3.21,6,(.252,.737),'shop','steelBright',('ivoryVeil','blueVeil') if lev and j%2 else None,openAt=4 if lev==1 else -1)
    if not lev:
     for a in centers(x-2.81,x+2.81,32):q.box('防护窗栅',a,.12,lo,.028,.033,3.21,'steelDull')
     for z in (.82,2.42):q.box('防护窗栅',x,.139,lo+z,5.61,.032,.035,'alloyLite')
    for z in [.581,3.898]:
     q.box('框架与遮阳',x,.246,t+z,6.158,.894,.153,'gateSide')
     q.box('檐口滴线',x,.649,t+z-.025,6.145,.047,.028,'steelDull')
    if lev==2:
     q.box('框架与遮阳',x,.31,t+3.05,6.053,1.04,.179,'gateSide')
     for a in [-1.929,0,1.929]:
      q.box('框架与遮阳',x+a,.301,t+3.194,.181,.919,.801,'gateSide')
     if j==int(s>0):condense(q,x+1.303,.208,t-.174,1.12,-1)
   infill(q,0,14.001,t,t+H-.002,.018,.629,'creamGrid',opens)
  for x in [-6.276,0,6.276]:
   q.box('框架与遮阳',x,.221,b+.004,.33,1.007,H*3-.299,'gateSide')
  drain(q,s*6.579,.163,.39,h+.254,'steelDull')
  for j in range(2):
   u=-s*(4.441-j*2.04)
   for z in [.161,.878]:condense(q,u,.427,z,1.129)
  for u in [s*1.536,s*4.259]:vinepot(q,u,1.125,.041,.552,.413)
 rear=r.off(0,-d*.5,pi)
 rear.box('后厨墙面',0,-.393,b,w,.803,h-b,'creamGrid')
 # Windowed central portico. The glazed attic projects above the two classroom wings.
 C=18.79
 f.box('中央大厅',0,-1.876,.064,C,6.459,16.349,'creamGrid')
 f.box('中央檐口',0,-1.596,16.346,C+1.112,8.442,.566,'gateSide')
 f.box('屋面防水层',0,-1.597,16.91,C+.762,8.147,.074,'slabRoof')
 f.box('中央玻璃带',0,1.401,14.046,18.508,.184,2.232,'jadePane')
 for u in lin(-8.976,8.976,6):
  f.box('明框竖梃',u,1.876,b-.007,.361,1.164,15.967,'gateSide')
  f.box('明框竖梃',u,2.454,b+.091,.24,.055,15.683,'alloyLite')
 for lev in range(3):
  z=b+4.433*lev
  for j,u in enumerate(centers(-8.976,8.976,5)):
   if lev==0:continue
   if j==2:
    curtainwall(f,u,1.793,z,3.237,5.563 if lev==2 else 4.41,3,4,'jiLake','steelDull')
    continue
   sash(f,u,1.758,z+.548,3.341,3.521,4,(.14,.621),'jiSilver','steelBright',('redVeil','roseVeil') if lev==2 else None,openAt=0 if lev==1 and j in [0,4] else -1)
   f.box('中央腰墙',u,1.679,z-.402,3.357,.675,.944,'creamGrid')
   f.box('中央腰墙',u,1.779,z+4.061,3.35,.515,.299 if lev==1 else 1.417,'creamGrid')
   for a in lin(-1.543,1.543,16):f.box('窗下栏栅',u+a,1.945,z+.571,.018,.029,.461,'steelDull')
   f.box('窗下栏栅',u,1.947,z+1.031,3.31,.042,.041,'alloyLite')
   if lev==2 and j in [0,4]:condense(f,u+.514,2.,z-.459,1.129)
 for s in [-1,1]:
  curtainwall(f,s*6.922,1.686,b,4.323,4.11,4,3,'willowTint','steelDull')
  sink(f,s*7.006,2.515,b,3.816,5)
  nameplate(f,'洗手消毒处',s*7.012,1.777,b+2.175,2.691,.436,'signNavy','ivoryText')
  f.disc('圆柱面砖',s*4.461,4.378,b+.112,.412,3.853,'gateSide',36)
  f.disc('圆柱面砖',s*4.461,4.378,b,.442,.144,'pebble',36)
  notice(f,s*4.461,4.791,b+1.513,.571,.925,'signAqua','ivoryText',8)
 deck_steps(f.off(0,1.279),12.941,3.859,b,3,'stepsGray','whiteGranite',.389,side=False,plate='walkBlock')
 for s in [-1,1]:
  f.box('基座与台帮',s*7.795,2.424,-.056,2.799,2.186,b+.049,'whiteGranite')
  # ramps with thin tubular balustrades run parallel to the facade
  pts=[(s*6.457,.018),(s*10.296,.018),(s*10.296,.056),(s*6.457,b)]
  uprofile(f,'无障碍坡道',pts,3.393,1.689,'whiteGranite')
  for v in [3.481,5.006]:rail(f,(s*6.469,v),(s*10.244,v),(b,.067),.873,'steelBright',sparse=True)
 vestibule(f,0,1.856,b,7.183,2.797,8,'alloyDark','signNavy',.765,pairsAt=[2,4,6])
 nameplate(f,'不扎堆  不对面  分散就坐  专心吃  不讲话  不互相夹菜',0,1.916,b+2.98,7.93,.657,'bannerGarnet','ivoryText','hei',.076,'plain',.515)
 f.box('悬挑雨篷',0,3.166,4.246,13.43,4.11,.271,'flatPanel')
 f.box('石材饰面',0,3.151,4.484,13.619,4.253,1.114,'stepsGray')
 f.box('屋面收边',0,3.171,5.596,13.676,4.228,.063,'whiteGranite')
 for x in lin(-5.61,5.61,7):downlight(f,x,3.443,4.236)
 letters(f,'综合餐厅',0,5.291,5.047,1.931,.668,'metalGold','kai',.081,.746,'teaBronze')
 # White diamond folded around the square opening above the LED board.
 for s in [-1,1]:
  for t in [-1,1]:
   path=[(0,13.354+t*1.83),(s*1.857,13.354),(s*.479,13.354),(s*.479,13.354+t*.473),(0,13.354+t*.473)]
   uprofile(f,'菱形装饰',path,2.435,.366,'softPillar')
 for x in [-2.763,2.763]:
  f.box('电子屏支架',x,3.215,5.663,.144,.148,4.891,'alloyDark')
  for y in [6.12,9.143]:f.rod('电子屏支架',(x,3.24,y),(x,1.874,y+1.045),.07,'alloyDark',6)
 f.box('电子屏箱体',0,3.561,5.64,8.084,.632,5.372,'whiteGranite')
 f.box('电子屏箱体',0,3.896,5.99,7.534,.098,4.581,'dormant')
 for x in lin(-3.748,3.748,19):f.box('模组拼缝',x,3.948,6,.009,.011,4.555,'alloyDark')
 for y in lin(5.997,10.553,39):f.box('模组拼缝',0,3.951,y,7.53,.009,.011,'alloyDark')
 f.text('铁建系1881班   桥梁系2881班   捐建',-.886,3.894,10.784,4.569,.198,'signNavy','hei',.03)
 for j in range(6):cooler(Frame(g,619.472,113.583),j*2.046,0,h+.112,'alloyLite',1.253)
 for y in [134.496,105.305]:plantbox(Frame(g,632.214,y),0,0,h+.109,9.011,7.513,2.858,'creamGrid')
 wing(g,645.547,120.744,7.724,42.315,2,4.442,.417,'plain','sugarGrid',bays=2,air=.094)

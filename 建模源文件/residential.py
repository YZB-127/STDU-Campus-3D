"""Eastern living quarter. Six families of accommodation facades, two canteens and the dining hall."""
from building import *
palette("""
stucco dormPeach=E5BFA6 dormYellow=DDAE85 dormPowder=DCBAAF dormShell=E3DBCB dormGreen=AFB395 dormStucco=C38E74 dormBand=CA9884 dormCool=CDD1CB
stone dormPlinth=747675
metal baffle=1474AD entryBlue=245268
glass tinted=28657C
""")
def blue_door(f,num,z=.464,w=2.497,label=True):
 f.box('door',0,.214,.0,w+.526,.459,2.873+z,'iron')
 f.box('door',0,.477,z,w,.215,2.247,'entryBlue')
 for i in (-1,1):
  f.box('door',i*w*.25,.594,z+1.733,w*.467,.055,.421,'glassD')
  f.box('door',i*.161,.634,z+1.169,.04,.077,.42,'brass')
 f.box('door',0,.603,z,.063,.051,2.245,'navy')
 band(f,0,z+2.219,w,.418,4,'deep','navy',.416,0)
 if label:signbox(f,0,z+3.801,1.472,.656,'第 '+str(num)+' 栋','whitePaint','navy',v=.231)
 signbox(f,w/2+.63,z+1.571,.891,.822,'公寓','tealpaint','whitePaint',v=.179)
 f.box('door',0,.931,z+2.739,w+1.86,2.117,.441,'pale')
 f.box('door',0,.89,-.023,w+1.738,2.163,z+.023,'steps')
 stairs(f,w+1.738,1.948,z,round(z/.15),stringer=None)
 f.footprint(0,.99,w+1.955,2.428)
def lattice(f,t,length,h,z,k,posts=2):
 for u in lin(t-length*.5,t+length*.5,posts+1):
  f.box('roof',u,.41,z,.336,2.218,h,k)
 for j in (-.48,1.297):
  f.box('roof',t,j,z+h-.338,length+.376,.386,.346,k)
  f.box('roof',t,j,z+h*.522,length+.337,.206,.194,'cap')
 for u in centers(t-length*.5,t+length*.5,round(length/.796)):
  f.box('roof',u,.406,z+h-.159,.185,2.296,.237,'cap')
  if u<t:f.box('roof',u,1.336,z+.183,.193,.21,h-.296,'cap')
def balconydorm(code,number,x,y,w=64.177,d=13.491,n=6):
 wp='dormPeach' if number in (4,5)else 'dormPowder'
 with G(code,str(number)+' 号公寓 · 连排阳台',(x,y),'VR 06、07、50、60、62｜骑行｜屋面校正','南北凹阳台、蓝白构架、女儿墙、窗下空调与山墙入口。阳台开闭按拍摄时点。')as g:
  b=.461;H=3.289;z=b+H*n
  q=Frame(g,x,y);fs=faces(g,x,y,w,d)
  q.box('body',0,0,-.053,w,d,z+.051,'shell')
  q.box('wall',.0,.0,.0,w+.192,d+.205,1.106,'dormPlinth')
  q.footprint(0,0,w+.131,d+3.391)
  roof_flat(q,w,d,z,'felt',wp,.66)
  for dr in 'NS':
   f=fs[dr]
   count=16;cell=w/count
   for j,u in enumerate(centers(-w*.5,w*.5,count)):
    is_accent=j in (4,5,10,11);sg=1 if j%2==0 else -1
    railHt=.855 if j in [0,1,6,7,8,9,14,15] else 1.034
    for i in range(n):
     t=b+i*H
     if i==0:
      f.box('wall',u,.127,t+.063,cell,.28,H-.057,wp)
      f.box('wall',u,.214,-.03,cell,.253,1.157,'dormPlinth')
      window(f,u,t+.722,cell*.724,1.868,'old','alu',4,'cream',True,.237,detail=0)
      for v in lin(-1.27,1.27,9):f.box('frame',u+v,.446,t+.743,.037,.062,1.867,'iron')
      if rand.random()<.54:ac(f,u+sg*1.309,t+.069,sg,.478,True)
     else:
      window(f,u-.397*sg,t+.773,2.146,1.637,'old','alu',3,'cap',False,.03,.726,0)
      window(f,u+1.185*sg,t+.063,.798,2.268,'old','alu',1,'cap',False,.03,.763,0,shade='glassG')
      f.box('floor',u,.807,t-.144,cell+.029,1.896,.218,'shell')
      f.box('wall',u,1.642,t+.05,cell+.014,.169,railHt,wp)
      f.box('wall',u,1.637,t+.043+railHt,cell+.013,.237,.082,'cream')
      if is_accent:f.box('metal',u,1.764,t+.205,cell-.172,.046,.071,'whitePaint')
      ac(f,u+sg*1.057,t+.183,sg,1.717,True)
      if rand.random()<.238:
       f.box('rails',u-.497*sg,1.053,t+2.633,1.948,.056,.036,'lead')
       for a in [-.24,.276]:
        f.box('extra',u-.497*sg+a,1.064,t+1.418,.431,.056,1.148,rand.choice(['marble','blueStone','sand','teal','cream']))
   for j,t in enumerate(lin(-w*.5,w*.5,count+1)):
    post='baffle' if j in [4,6,10,12] else 'cream' if j in [2,3,13,14] else 'porcelain'
    fac=2.257 if post=='baffle' else 1.879
    f.box('wall',t,.789,b+H-.14,.24,1.889,z-b-H+.12,'shell' if j>0 and j<count else wp)
    if j in [2,3,4,6,10,12,13,14]:
     f.box('wall',t,fac-.254,.073,.294,.692,z+.466,post)
     f.box('wall',t,fac+.101,-.024,.328,.259,1.101,'dormPlinth')
    if j in [1,5,8,11,15]:
     f.disc('air',t,1.83,.427,.066,z+.337,'edge',8)
     for i in range(1,n):f.disc('air',t,1.83,i*H+.56,.091,.099,'alu',7)
   f.box('roof',0,.873,z-.184,w+.348,2.051,.234,'shell')
   f.box('roof',0,1.758,z,w+.33,.18,.451,wp)
   f.box('roof',0,1.711,z+.443,w+.37,.3,.097,'cap')
   for j in [3,5,11,13]:
    lattice(f,(j-8)*cell,2*cell,2.746 if j in (3,13)else 3.321,z+.06,'guard' if j in (3,13) else 'baffle',1)
   for t in (-7,7):lattice(f,t*cell,cell*1.58,1.724,z+.059,'cap',1)
   for t in lin(-7.793,7.693,10):f.box('roof',t,1.186,z+.119,.169,.241,1.252,'cap')
   f.box('roof',0,1.185,z+1.314,16.178,.312,.26,'cap')
  for side in ('W','E'):
   f=fs[side]
   f.box('wall',0,.083,-.02,d+.167,.314,z+.68,wp)
   f.box('wall',0,.248,-.028,d+.161,.19,1.029,'dormPlinth')
   for i in range(n+1):f.box('wall',0,.241,b+H*i-.039,d+3.339,.157,.16,'porcelain')
   for sig in (-1,1):
    f.box('wall',sig*(d/2-.358),.284,1.06,.167,.191,z-.47,'cream')
   for i in range(1,n):window(f,0,H*i+b+.923,1.317,1.375,'old','alu',2,'cream',True,.254,.776,1)
   blue_door(f.off(0,.287),number,b,2.978,False)
   signbox(f,0,b+5.242,1.397,.761,'第 '+str(number)+' 栋','white','china',v=.312)
   f.box('sign',-4.056,.313,1.423,1.511,.209,.904,'gun')
  for sx in [-1,1]:
   plant(q,sx*22.017,1.09,z+.162,5.721,4.36,1.366,'sand',False)
   for j in (-3.387,3.193):q.disc('plant',sx*21.837,j,z+.112,.179,.712,'lead',8)

def older_dorm(num,x,y,w,d,n=6):
 with G('E'+str(num).zfill(2),str(num)+' 号公寓',(x,y),'VR 49、53、64｜校园图与航拍','东西向公寓。窗带、楼门、外墙色和屋顶位置依影像估计。')as g:
  b=.751 if num==6 else .564;H=3.142
  wall='dormBand' if num in (6,13) else 'dormPowder'
  k=16 if w<68 else 20
  fs,z=wing(g,x,y,w,d,n,H,b,'living',wall,bays=k,endbays=2,front='',sides='WE',air=.267,glass='old',hp=.869,shade='felt',plinth='granite')
  center=Frame(g,x,y)
  for side in 'NS':
   f=fs[side];u0=w*.319*(1 if side=='N' else -1)
   if num in (6,13):
    for j in range(n):
     t=b+H*j
     f.box('wall',0,.057,t+.77,w+.13,.139,1.857,'dormShell' if j else 'ivory')
     for i,u in enumerate(centers(-w/2+.947,w/2-.947,k)):
      if j==0 and abs(u-u0)<2.329:continue
      window(f,u,t+.791,2.316,1.817,'old','alu',3,'cap',False,.113,.799,0)
      if rand.random()<.883 and j:
       ac(f,u+.331*(-1)**i,t+.177,1,.264,True)
      if not j:
       for a in lin(u-1.058,u+1.058,7):f.box('frame',a,.339,t+.792,.036,.049,1.88,'lead')
     f.box('wall',0,.14,t+.683,w+.09,.292,.087,'pink')
    for i,u in enumerate(lin(-w/2+.38,w/2-.38,9)):
     f.disc('air',u,.265,b,.063,H*n+.497,'lead',6)
    blue_door(f.off(u0,.112),num,b,2.017)
   else:
    s0=w/k
    for j in range(n):
     t=b+j*H
     f.box('wall',0,.054,t+.024,w+.113,.158,.162,'white')
     for i,u in enumerate(centers(-w/2,w/2,k)):
      if j==0 and abs(u-u0)<2.251:continue
      inset=(i%6 not in(0,5))
      window(f,u,t+.924,1.976,1.557,'old','alu',2,'cap',False,.029,.69,0)
      if j and inset:
       f.box('wall',u,1.146,t-.096,s0,.143,1.147,'dormPowder')
       f.box('wall',u,.699,t+H-.164,s0,1.496,.195,'pale')
       f.box('wall',u,1.231,t+1.047,s0,.194,.067,'white')
       for s in (-1,1):f.box('wall',u+s*s0/2,.579,t,.123,1.366,H,'shell')
       ac(f,u+(-1)**i*.731,t+.538,-1,1.161,True)
      elif j:
       ac(f,u-.585,t+.178,-1,.067,True)
    f.box('roof',0,.659,z-.162,w+.131,1.588,.254,'cap')
    blue_door(f.off(u0,.022),num,b)
  if num==14:
   for j in (-1,1):plant(center,j*21.26,-.232,z+.17,6.216,6.34,2.016,'beige')
  else:plant(center,.0,-.21,z+.173,9.137,6.528,2.676,'dormShell')
  if num in (6,13):solar(center,0,3.121,z+.225,w-3.88,6.271,2)
  for y0 in [-3.414,4.262]:
   center.box('plant',0,y0,z+.277,w-1.659,.153,.159,'edge')
   for t in lin(-w/2+.715,w/2-.722,8):center.disc('plant',t,y0,z+.116,.172,.703,'lead',8)

def folded_dorm(num,cx,cy):
 # Outline surveyed in plan. Number 9 has two bends on each side, 10/11 have projecting end galleries.
 nine=num==9
 with G('E'+str(num).zfill(2),str(num)+' 号公寓 · 折线楼',(cx,cy),'VR 01、42–44、61｜骑行导览图｜卫星轮廓','9 号中部后退形成入口广场。' if nine else '弯折翼楼、端头敞廊、青灰色窗间墙。10、11 栋位置参照骑行导览图。')as g:
  if nine:
   sp=[(-55.613,7.138),(-32.413,7.138),(-11.619,-4.794),(11.619,-4.794),(32.413,7.138),(55.613,7.138)]
   np1=[(-55.613,-5.929),(-35.45,-5.929),(-14.528,-17.929),(14.528,-17.929),(35.45,-5.929),(55.613,-5.929)]
   n=7;H=3.17;wp='dormShell'
  else:
   sp=[(-27.083,11.916),(-12.847,4.146),(12.847,4.146),(27.083,11.916)]
   np1=[(-33.712,-.351),(-16.339,-9.731),(16.339,-9.731),(33.712,-.351)]
   n=6;H=3.148;wp='dormBand'
  b=.637;z=H*n+b
  south=[(cx+u,cy+v)for u,v in sp];north=[(cx+u,cy+v)for u,v in np1[::-1]]
  p=south+north;g.occupy(p)
  g['body'].poly(p,-.108,z+.146,wp)
  g['roof'].poly(p,z+.076,.073,'felt')
  g['roof'].path(p,z-.361,.196,.274,'cap',True)
  g['roof'].path(p,z,.27,.79,wp,True)
  g['roof'].path(p,z+.786,.365,.122,'edge',True)
  g['wall'].path(p,.0,.147,.895,'granite',True)
  for P,is_south in [(south,True),(north,False)]:
   for j,(p0,p1) in enumerate(pairs(P,False)):
    q=edge(g,p0,p1)
    main=j==len(P)//2-1 and is_south
    cells=round(q.L/(3.25 if nine else 3.36))
    if main:cells=7
    for i in range(n):
     t=b+H*i
     q.box('wall',0,.048,t-.035,q.L+.051,.155,.159,'cream')
     if nine:q.box('wall',0,.075,t+H-.237,q.L,.177,.193,'clay')
     else:q.box('wall',0,.084,t+.819,q.L+.013,.183,1.796,'dormGreen')
     for ii,u in enumerate(centers(-q.L/2+.58,q.L/2-.58,cells)):
      if main and i==0 and abs(u)<(7.46 if nine else 3.796):continue
      w=1.639 if nine else 1.921
      window(q,u,t+.817,w,1.719,'window','alu',2,'cap',False,.154,.786,0)
      if i>0 and rand.random()<.967:ac(q,u-.515,t+.232,1,.271,True)
      if i==0:
       for a in lin(-w*.424,w*.424,6):q.box('frame',u+a,.348,t+.892,.033,.036,1.661,'iron')
    for u in [-q.L*.464,q.L*.464]:q.disc('air',u,.297,.175,.074,z-.131,'edge',7)
    if main:
     if nine:
      for s in [-1,1]:
       q.box('wall',s*5.079,.34,3.966,.676,.88,z-3.251,'dormPowder')
       q.box('wall',s*9.337,.184,.03,.323,.489,z+.523,'pale')
      entry(q,0,14.236,b,3.477,'',h=3.168,frame='vermilion',face='dormBand',doorW=8.453,col='square')
      for s in (-1,1):doors(q.off(5.516*s),1.778,b,2.661,.334,1)
      signbox(q,0,6.4,1.514,.74,'第 9 栋','white','china',v=.287)
      for s in (-1,1):
       q.box('door',s*7.757,2.018,.0,2.436,1.189,.523,'stone')
       g['bush'].ball(*q.at(7.757*s,2.015),1.193,1.13,.643,.831,'hedge',9,5,.112)
     else:blue_door(q.off(0,.218),num,b,2.621)
  # Rear lift enclosures
  for s in (-1,1):
   q=Frame(g,cx,cy)
   u=s*(10.415 if nine else 9.821)
   q.box('body',u,-(16.885 if nine else 9.473),-.041,8.118,6.538,z+.783,wp)
   q.footprint(u,-(16.885 if nine else 9.473),8.118,6.538)
   f=q.off(u,-(16.885 if nine else 9.473))
   roof_flat(f,8.118,6.538,z+.716,'asphalt','pale',.479)
   facade(f.off(0,-3.272,pi,8.086),n,H,b,'tiny',wp,2,air=0,glass='old')
   plant(q,u,-(12.083 if nine else 5.146),z+.143,6.021,4.425,2.123,wp)
   if nine:
    fs=Frame(g,cx+42.086*s,cy)
    plant(fs,0,0,z+.141,7.322,5.864,2.472,'beige')
    if s>0:
     fs.disc('plant',-2.07,1.353,z+2.756,1.563,2.441,'alu',22)
     fs.disc('plant',-2.07,1.353,z+5.171,1.631,.361,'edge',22,1.064)

  for sig in (-1,1):
   if sig==-1:q=edge(g,north[-1],south[0])
   else:q=edge(g,south[-1],north[0])
   if nine:facade(q,n,H,b,'tiny',wp,3,air=.122,glass='old')
   else:
    q.footprint(0,1.534,q.L+.103,3.136)
    for t in lin(-q.L/2+.362,q.L/2-.362,4):
     q.box('wall',t,2.564,.0,.351,.416,z,'cream')
    for i in range(n):
     ht=b+i*H
     q.box('floor',0,1.454,ht-.143,q.L+.091,3.114,.292,'cap')
     q.box('door',0,.071,ht,1.221,.188,2.496,'entryBlue')
     if i:
      q.box('wall',0,2.873,ht+.022,q.L+.08,.175,.96,'pink')
      q.box('wall',0,2.859,ht+.938,q.L+.121,.25,.118,'shell')
      for s in(-1,1):q.box('wall',s*q.L*.5,1.386,ht+.019,.214,2.87,1.052,'pink')
    q.box('roof',0,1.553,z,q.L+.271,3.594,.287,'cap')
    q.box('roof',0,1.623,z+.276,q.L+.087,3.199,.087,'felt')
    signbox(q,0,b+H+.517,1.576,.695,'第 '+str(num)+' 栋','white','navy',v=3.029)
    stairs(q,4.429,3.031,b,4,stringer=None)
def dorms():
 balconydorm('E04',4,537.26,58.169,63.066)
 balconydorm('E05',5,452.626,58.193,64.231)
 older_dorm(6,615.328,18.576,55.373,16.341,6)
 balconydorm('E07',7,537.038,17.719,63.383)
 balconydorm('E08',8,452.644,17.617,64.285)
 folded_dorm(9,494.731,-46.18)
 folded_dorm(10,533.69,-104.608)
 folded_dorm(11,454.146,-104.631)
 older_dorm(12,610.016,201.167,74.579,14.677,6)
 older_dorm(13,617.83,161.272,58.18,12.872,6)
 older_dorm(14,615.967,58.361,55.021,14.865,6)

def balcony_option():
 # Separate visualisation, off on opening. Only the existence of the 2026 procurement
 # is documented, not finish, pane division, progress or acceptance of the work.
 ZONES['V']='89  可选示意  |  公寓封窗  ·  非竣工实录'
 for ref in ['E04','E05','E07','E08']:
  rec=next(t for t in groups if t['code']==ref);x,y,z=rec['at']
  w=rec['footprints'][0][1][0]-rec['footprints'][0][0][0]-.131
  with G('V'+ref[1:],ref[1:]+' 号公寓 · 备选窗扇',(x,y),'2026 年阳台封闭改造采购公告','推定的分格形式，非实测。若需要封闭状态，在大纲视图显示该集合并开启渲染。',typ='可选示意')as g:
   g.info['bind']=ref
   for k in 'SN':
    f=faces(g,x,y,w,13.491)[k]
    for i in range(1,6):
     for j,u in enumerate(centers(-w*.5,w*.5,16)):
      low=1.093 if j in [0,1,6,7,8,9,14,15] else 1.272
      band(f,u,.461+i*3.289+low,w/16-.236,3.289-low-.127,4,'window','alu',1.448,.737)
def dining():
 with G('E15','第一食堂',(604.138,-95.95),'VR 45｜导览图｜航拍屋顶','北面服务区，首层入口、玻璃圆角、外走廊及木饰面门廊。')as g:
  q=Frame(g,585.082,-94.927,pi/2)
  b=1.524;H=4.419;N=4
  fac,z=wing(g,603.487,-94.916,27.652,36.818,N,H,b,'broad','dormPowder',pi/2,'N','WE',bays=6,endbays=8,endstyle='broad',glass='window',air=.158,shade='felt',hp=.79)
  f=fac['S']
  for i in range(N):
   for u in [-11.233,-7.651,-4.069,-.487,3.095,6.677,10.259]:
    if i==0 and abs(u)<7.888:continue
    band(f,u,b+H*i+.787,3.217,2.614,3,'window','alu',.029,.767)
    f.box('wall',u-1.736,.192,b+H*i,.319,.466,H,'pink')
  for j in (-1,1):q.box('wall',4.118*j,.406,b+4.318,.598,1.062,z-b-4.184,'porcelain')
  q.box('wall',0,.381,z-.86,8.454,1.211,1.079,'porcelain')
  q.box('wall',0,.336,b+2*H-.88,8.673,.87,.779,'porcelain')
  entry(q,0,16.42,b,4.278,'第一食堂',h=4.217,signH=1.048,signW=9.541,frame='board',face='pale',letter='red',col='hung',doorW=10.051)
  for s in [-1,1]:
   u=s*3.723
   q.box('door',u,3.734,b,.984,1.166,4.159,'timber')
   q.box('door',u,3.734,b+.062,1.079,1.245,.259,'granite')
   for j in range(4):q.box('door',u-.39+j*.256,4.343,b+.32,.033,.055,3.624,'board')
   for i in range(10):q.box('door',s*2.075,4.399+i*.34,b*(1-(i+1)/12)+.009,.692,.16,.017,'safety')
  for t in [-2.108,2.108]:
   q.rod('rails',(t,4.388,b+.897),(t,7.948,.892),.047,'inox')
   for i in range(6):q.disc('rails',t,4.423+i*.699,b*(1-i/5),.036,.885,'inox',8)
  # Curved glass bay near the service passage
  a=Frame(g,590.471,-105.062)
  for i in range(14):
   alpha=pi+pi/2*(i+.5)/14
   fl=a.off(0,0,alpha-pi/2).off(0,6.445)
   fl.box('body',0,-.711,.0,.76,1.531,z+.12,'cool')
   glasswall(fl,.747,.521,z-.473,1,14,'mint','mint',.099,'alu')
   for j in range(N):fl.box('wall',0,.233,b+H*j-.221,.801,.166,.247,'pale')
  a.disc('roof',0,0,z+.096,6.756,.344,'cap',35)
  a.disc('roof',0,0,z+.437,6.511,.173,'felt',35)
  plant(Frame(g,611.582,-98.821),0,0,z+.157,7.041,8.383,2.69,'sand')
  fs,h=wing(g,620.477,-120.743,66.912,13.715,4,3.543,.461,'broad','sand',bays=17,air=.252,shade='felt',plantroom=(23,-1.3,6.389,5.263,2.252,'pink'))
  solar(Frame(g,620.79,-120.968),-4.75,.0,h+.17,51.391,10.482,3)
  wing(g,644.562,-95.689,17.974,29.663,2,4.236,.424,'old','white',front='NS',sides='EW',bays=4,air=.093)
  # Elevated connector across the entrance to the rear yard
  upper,t=wing(g,607.647,-111.542,9.372,6.79,2,H,6.027,'broad','pale',front='',sides='EW',endstyle='broad',endbays=2,air=0,sourceZ=6.074,foot=False)

 with G('E16','第二食堂',(614.981,-55.452),'VR 46、49｜卫星屋顶｜骑行','轴线朝西，低矮浅色外墙和四柱长檐，东侧为配套房间。')as g:
  b=.606;H=4.386
  fs,z=wing(g,616.479,-55.619,29.251,46.919,2,H,b,'broad','porcelain',pi/2,'N','EW',bays=8,endbays=10,endstyle='broad',glass='window',air=.227,shade='felt',hp=1.138)
  q=fs['S'];coursing(q,b,z+.36,29.25,.795,.414,k='shade',thick=.012)
  glasswall(q,10.491,5.551,3.586,5,2,'window',v=.04,frame='inox')
  for s in (-1,1):
   q.box('wall',s*10.343,.236,5.19,9.47,.58,5.183,'porcelain')
   window(q,s*7.261,1.719,2.442,2.378,'deep','alu',3,'cap',False)
  q.box('wall',0,.303,9.465,29.32,.632,.882,'porcelain')
  entry(q,0,22.171,b,4.58,'第二食堂',h=4.31,signH=.949,signW=9.28,face='limestone',col='round',letter='red',doorW=7.139)
  for s in [-1,1]:
   q.disc('door',s*4.857,3.785,b,.449,4.443,'cap',24)
   signbox(q,s*2.887,3.547,3.317,.647,'第二餐厅','safety','wine',v=.57)
   for t in lin(-1,1,3):
    u=s*7.244+t*.728
    q.box('door',u,1.171,b+.714,.723,.747,.226,'alu')
    q.disc('door',u,.854,b+.821,.028,.552,'inox',7)
  for x in (595.514,636.941):plant(Frame(g,x,-53.32),0,.0,z+.122,3.176,12.323,2.798,'city')
  solar(Frame(g,616.67,-55.23),.0,0,z+.185,34.187,23.35,6)
  wing(g,646.938,-57.885,13.917,30.422,2,4.314,.577,'old','porcelain',bays=3,front='SN',sides='E',air=.168)
  wing(g,612.071,-19.331,39.017,10.017,2,4.433,.318,'broad','porcelain',bays=7,air=.15)
  wing(g,637.843,-24.349,13.726,17.013,1,3.588,.41,'old','beige',bays=3,air=0,shade='lightroof')
  for x0 in (607.296,617.99,625.336):
   for j in range(3):cooler(Frame(g,x0,-13.547),j*2.02,.483,.043,'alu',1.288)
 with G('E17','综合餐厅',(624.551,119.627),'VR 53｜校园图｜卫星屋面','球场东侧三层餐厅，入口大屏、白色菱形装饰、门厅圆柱与东侧后厨。')as g:
  fs,z=wing(g,626.773,119.971,45.573,29.662,3,4.501,.52,'bright','dormYellow',pi/2,'N','EW',bays=10,endbays=6,endstyle='broad',air=.195,hp=.749,shade='felt')
  q=fs['S']
  for s in (-1,1):
   for j in range(3):
    t=.553+4.5*j
    for u in (12.27,18.639):
     band(q,u*s,t+.633,5.722,3.29,5,'old','alu',.088,.724)
     for h in (.698,2.767,4.086):q.box('wall',u*s,.419,t+h,6.319,.93,.191,'cap')
     for v in [-1.881,1.881]:q.box('wall',u*s+v,.384,t,.176,.796,4.504,'cap')
     if rand.random()<.744:ac(q,u*s,t+.84,s,.743)
  q.box('body',0,-1.782,.362,18.56,6.48,16.297,'sand')
  q.box('roof',0,-1.846,16.628,19.71,7.637,.511,'limestone')
  q.box('roof',0,-1.846,17.128,19.078,6.871,.081,'felt')
  glasswall(q,17.816,.591,15.637,12,10,'mint',v=1.476,frame='alu')
  for u in lin(-8.739,8.739,7):q.box('wall',u,1.88,4.235,.337,.997,12.741,'cap')
  for t in (4.947,9.723,14.669):q.box('wall',0,1.779,t,18.029,.797,.78,'dormYellow')
  entry(q.off(0,1.771),0,14.348,.512,3.215,'综合餐厅',h=3.787,signH=.889,signW=7.003,frame='cap',face='stone',col='round',doorW=8.217,letter='brass')
  q.box('sign',0,4.151,5.323,8.398,.563,5.813,'pale')
  q.box('sign',0,4.442,5.726,7.977,.097,4.985,'basalt')
  for v in lin(5.941,10.498,28):q.box('sign',0,4.496,v,7.834,.021,.025,'iron')
  for a in [-1,1]:
   for h in [-1,1]:q.rod('sign',(0,2.731,12.738+1.723*h),(a*1.726,2.731,12.738),.348,'white',5)
  for i in range(6):cooler(Frame(g,623.301,113.583),i*2.046,0,z+.177,'alu',1.44)
  plant(Frame(g,632.667,134.496),.0,.0,z+.189,11.328,8.442,2.85,'city')
  plant(Frame(g,632.235,105.305),.0,.0,z+.163,8.224,7.538,2.876,'city')
  wing(g,645.366,120.744,7.724,42.315,2,4.442,.417,'plain','warm',bays=2,air=.094)

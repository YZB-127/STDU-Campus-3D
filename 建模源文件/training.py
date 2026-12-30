"""Western teaching facilities and the alternate open-air swimming pool precinct."""
from building import *
def training():
 with G('F01','工程训练与创新创业中心',(68.32,-158.71),'全景 03、26｜骑行导览图｜园区卫星底图','训练工场的双跨屋盖、北墙高窗、滑门与红色入口屏墙。')as g:
  for i,(x,y,w,d,b,H) in enumerate([(64.39,-161.83,34.17,16.46,.131,9.68),(73.128,-147.785,39.086,11.656,.204,10.92)]):
   f=Frame(g,x,y);f.box('body',0,0,-.038,w,d,H,'city' if i==0 else 'cool')
   f.footprint(0,0,w,d)
   vault(f.off(theta=pi/2),d+.82,w+.627,H,1.081,top='zinc' if not i else 'roofblue',n=10,m=21,rim='edge',frame=.071)
   for s in [-1,1]:
    q=f.off(0,s*d/2,0 if s>0 else pi,L=w)
    for t in lin(-w/2+.29,w/2-.29,8):q.box('wall',t,.253,b,.457,.48,H-.23,'pale')
    for t in centers(-w/2,w/2,7):band(q,t,H-3.063,w/7-.74,1.975,4,'old','iron')
    f.box('roof',0,s*d/2,H-.619,w+.276,.428,.74,'pale')
    if i==1 and s==1:
     for t in centers(-w/2,w/2,7):
      window(q,t,1.624,3.747,2.624,'deep','iron',3,sill=False)
      q.box('wall',t,.14,.0,w/7-.445,.236,.79,'granite')
    a=f.off(s*w/2,0,-s*pi/2,d)
    a.box('wall',0,.08,.0,d+.156,.165,.628,'granite')
    a.box('door',0,.153,.06,5.81,.352,5.72,'iron')
    a.box('door',0,.355,.086,5.592,.09,5.61,'slate')
    a.box('door',0,.419,.117,.09,.065,5.488,'gun')
    for j in range(18):a.box('door',0,.422,.26+j*.287,5.49,.045,.034,'lead')
    band(a,0,6.448,d-2.29,1.916,8,'deep')
    a.box('door',0,.772,5.286,6.997,1.66,.244,'edge')
  w,z=wing(g,88.596,-161.963,12.736,15.955,2,4.681,.418,'broad','warm',front='N',sides='E',bays=3,endbays=4,air=.22,shade='felt')
  # South-east entry marker
  f=Frame(g,97.213,-148.251,-pi/2)
  f.box('wall',0,.0,-.067,9.96,.761,3.417,'vermilion')
  f.box('wall',0,.0,3.351,10.083,.831,.316,'plum')
  f.footprint(0,0,10,.9)
  f.box('sign',-1.053,.459,.864,6.656,.128,2.132,'school')
  f.box('sign',-1.053,.531,1.038,6.4,.046,1.361,'pale')
  f.text('工程训练与创新创业中心',-1.053,.543,2.708,5.909,.383,'cap','hei')
  for j,t in enumerate(['创新创业','工程训练']):
   u=3.146+j*.742
   f.box('sign',u,.455,.726,.612,.161,2.349,'cap')
   for i,c in enumerate(t):f.text(c,u,.541,2.773-.558*i,.428,.436,'iron','kai')
 with G('F02','西北实验楼群 · 四实、六实与材料教学',(81.37,-90.192),'VR 03、19、20｜校园导览图｜旧版布局图','球场东侧的连体实验楼，端部高跨、浅色贴面及多组出入口。')as g:
  f,h=wing(g,86.67,-88.942,68.076,13.45,3,3.739,.612,'old','linen',pi/2,'SN','EW',bays=18,air=.281,endbays=3,shade='asphalt',skip={'N':lambda j,i,t:i==0 and min(abs(t-a)for a in [-23.2,-1.392,25.372])<3.993})
  for i,(name,u)in enumerate([('材料教学中心',25.372),('第四实验楼',-1.392),('第六实验楼',-23.2)]):
   q=f['N'];entry(q,u,8.21,.571,2.759,name if not i else '',h=3.119,frame='shell',face='linen',col='square',letter='brass',doorW=3.34,signH=.571)
   if i:signbox(q,u+2.337,2.15,1.32,.536,name,'pale','iron',v=.259)
  wing(g,70.791,-111.102,18.423,23.392,4,3.387,.414,'old','linen',front='SN',sides='W',bays=4,air=.13,shade='felt')
  for j in [-1,1]:plant(Frame(g,70.791,-111.102),j*5.711,.0,14+.1,4.146,9.649,1.924,'white',False)
  wing(g,74.435,-87.309,10.927,23.872,1,5.274,.427,'tiny','beige',front='S',sides='W',bays=3,air=0,hp=.425,shade='asphalt')
  # The pink mechanical building closes the southern end of the practice court.
  # Workshop exhaust pipes
  for i in range(8):
   x,y=84.71,-118.411+i*8.272
   g['plant'].disc(x,y,h+.098,.38,1.775,'lead',12)
   g['plant'].disc(x,y,h+1.816,.48,.387,'alu',12,.616)
  for i in (-14,-11,-8):cooler(Frame(g,89.94,-89.671),0,i,h+.136)
 with G('F03','机械工程学院 · 粉色实验楼',(56.963,-63.294),'VR 03、21｜骑行 02′17″｜2023 归档影像','球场之南的粉色楼。蓝灰色中央长窗、红色双圆柱、橙檐，北侧机房与分体空调。')as g:
  x=56.963;y=-63.294;w=45.153;d=14.521;n=6;b=.913;H=3.591
  fs,z=wing(g,x,y,w,d,n,H,b,'dorm','pink',front='SN',sides='W',bays=14,air=.354,glass='window',endbays=3,shade='felt',plinth='blueStone',skip={'S':lambda j,i,t:abs(t)<3.82})
  q=fs['S'];q.box('wall',0,.224,b+3.644,7.713,.731,z-b-3.55,'cool')
  for i in range(1,n):band(q,0,b+i*H+.53,7.32,2.415,6,'blue','alu',.598,.68)
  entry(q,0,10.35,b,2.99,'',h=3.61,frame='vermilion',face='amber',col='round',doorW=6.32)
  for s in (-1,1):
   q.disc('door',s*4.694,2.552,5.097,.106,.421,'brass',10)
   g['door'].ball(*q.at(s*4.694,2.552),5.735,.343,.343,.35,'lamp',12,6)
  for u in lin(-21,21,7):
   if abs(u)>4:q.disc('air',u,.311,1.36,.054,z-.968,'lead',7)
  plant(Frame(g,x,y),.0,-4.678,z+.154,7.732,4.55,2.524,'porcelain')
  for side in (-1,1):
   for a in (6.45,10.265,14.08,17.895,21.71):
    for t in lin(-1.326,1.326,12):
     q.box('rails',side*a+t,.234,b+.438,.024,.045,2.29,'iron')
  g['floor'].box(59.446,-42.362,-.081,48.797,26.69,.112,'pav')
  Frame(g,x,y).footprint(0,-7.559,7.96,1.21)

def legacy():
 ZONES['U']='88  旧馆对照 · 室外游泳场与原体育馆'
 # The southern low-rise lab visible across the old forecourt, opposite the pink wing.
 with G('U01','机械楼南配楼 · 旧院',(67.389,-21.131),'VR 21 反向｜Esri 归档影像','旧院南侧的三层配楼，按归档影像和旧实景近似还原。仅在旧馆对照场景显示。')as g:
  fs,z=wing(g,67.389,-21.131,54.847,15.418,3,3.681,.28,'old','pink',front='SN',sides='EW',bays=15,air=.258,glass='window',endbays=3,shade='felt',plinth='blueStone',hp=.487)
  q=fs['N']
  for i in range(3):
   band(q,18.233,1.828+3.681*i,2.11,1.842,3,'deep','lead',.224,.608)
  doors(q.off(14.017),3.146,.231,2.873,.18,2)
  for t in (-18,-7.46,0,7.47,20.):q.disc('air',t,.239,.075,.067,11.516,'lead',9)
  g['floor'].box(66.73,-18.65,-.12,55.468,23.902,.2,'hardpave')
 with G('U02','游泳教学场 · 围墙与东门',(66.48,5.483),'VR 03、14、18｜卫星局部','门头按实拍“游泳教学场”五字制作。旧全景名称作游泳教学馆，院内及泳道范围推定，单独成组。')as g:
  fs,z=wing(g,87.522,7.309,22.37,16.534,1,3.811,.582,'tiny','beige',a=-pi/2,front='',sides='EW',bays=10,air=0,hp=.498,shade='lightroof',plinth='graphite')
  f=fs['S'];coursing(f,.541,z-.193,f.L,.46,.414,k='putty',thick=.012)
  for a in lin(-10,10,11):
   if abs(a)>3.:window(f,a,2.572,.843,.838,'deep','iron',1,sill=False,transom=0)
  f.box('wall',0,.217,z-.164,23.069,.479,.844,'sand')
  entry(f,0,5.748,.753,1.304,'',h=3.391,frame='beige',face='sand',col='square',doorW=2.987)
  f.box('sign',0,1.045,4.559,6.071,.748,.604,'putty')
  f.text('游泳教学场',0,1.281,6.362,7.388,1.395,'brass','kai',.11)
  for t in [-3.523,-1.72,0,1.792,3.46]:
   f.rod('sign',(t,1.08,4.847),(t,1.08,7.075),.045,'lead')
   f.rod('sign',(t,1.08,6.927),(t,-.874,4.532),.046,'lead')
  for t in (5.821,6.9):f.box('sign',0,1.099,t,7.51,.084,.097,'lead')
  left=Frame(g,40.72,6.141,pi/2)
  for f,l in [(left,21.779),(Frame(g,59.995,16.933),39.143),(Frame(g,59.964,-4.532,pi),39.08)]:
   f.box('wall',0,0,.0,l,.351,2.877,'shell')
   f.box('wall',0,.0,.0,l,.434,.623,'schist')
   f.box('wall',0,.0,2.826,l+.221,.6,.17,'tan')
   for t in lin(-l/2,l/2,round(l/3.27)+1):f.box('wall',t,0,.0,.315,.59,3.05,'sand')
  g.occupy(rectpts(60.237,6.243,39.063,21.735))
  g['floor'].box(60.16,6.212,-.076,39.348,21.461,.158,'path')
  g['pool'].box(60.14,6.21,.082,34.58,15.186,.021,'pool')
  for t in lin(-1.171,13.601,7):
   g['pool'].box(60.14,t,.102,34.51,.162,.017,'tealpaint')
   for s in [-1,1]:g['pool'].box(60.14+s*16.122,t,.117,1.81,.136,.019,'whitePaint')
  for y in (.071,2.529,4.967,7.491,9.958,12.485):
   g['extra'].box(42.311,y,.075,.715,.64,.577,'whitePaint')
   g['extra'].box(42.311,y,.645,.768,.677,.088,'china')
  for t in [-2.541,14.532]:
   for x in lin(44.677,75.613,6):g['lamp'].disc(x,t,.084,.078,3.78,'edge',8);g['lamp'].box(x,t,3.844,.393,.397,.202,'lamp')
 with G('U03','体育教学馆',(73.741,44.51),'VR 03、14、18｜卫星屋面｜校内图','灰色四坡大屋盖，红色折边、三道长窗及南侧双圆柱门廊。')as g:
  w=46.743;d=43.992;x=73.59;y=44.377
  center=Frame(g,x,y);f=faces(g,x,y,w,d);h=13.48
  center.box('body',0,0,-.058,w,d,h+.058,'porcelain')
  center.footprint(0,0,w,d)
  center.box('wall',0,0,-.029,w+.161,d+.161,.747,'granite')
  for dr in 'NSWE':
   q=f[dr]
   for j,(z,H) in enumerate([(2.653,1.086),(5.582,1.057),(7.917,1.63)]):
    if dr=='S' and j<2:
     for sig in [-1,1]:
      band(q,sig*14.64,z,16.994,H,16,'deep','lead',.027,None,'glassG')
    else:band(q,0,z,q.L-.546,H,round(q.L/1.031),'window','lead',.031,None,'glassB' if j==2 else 'glassG')
    q.box('wall',0,.087,z-.087,q.L,.286,.139,'pale')
   q.box('wall',0,.027,9.583,q.L+.13,.122,.652,'edge')
   q.box('wall',0,.312,10.146,q.L+.703,.697,3.167,'wine')
   q.box('wall',0,.591,10.798,q.L+1.403,.499,2.635,'red')
   for t in lin(-q.L/2+.181,q.L/2-.128,round(q.L/.54)):q.box('wall',t,.847,10.839,.044,.067,2.487,'seal')
   q.box('roof',0,.397,h-.213,q.L+1.908,1.139,.306,'lead')
  roof_hip(center,w,d,h,3.261,'asphalt',.94,'granite',False)
  for s in (-1,1):
   for u in lin(-w/2+3.,w/2-3.,10):
    t=.855*(1-abs(u)/(w/2))
    a0=(u,y-d/2*s);p=center.p(u,-s*(d/2+.904),h+.237)
    p2=center.p(u*(1-.7*t),-s*(d/2+.904)*(1-t),h+.27+3.016*t)
    g['roof'].rod(p,p2,.041,'edge',5)
  f0=f['S']
  entry(f0,0,12.43,.721,4.711,'体育教学馆',h=4.402,frame='city',face='shell',col='round',doorW=5.899,letter='brass',signH=.959,signW=7.847)
  for t in (-5.271,5.271):f0.disc('door',t,4.108,.706,.466,4.441,'pale',22)
  for s in (-1,1):f0.box('door',s*5.623,2.08,5.211,.984,4.325,2.122,'shell')
  for dr in 'NEW':
   q=f[dr]
   for sig in [-1,1]:
    doors(q.off(sig*12.319),3.12,.141,2.831,.192,2)
    q.box('door',sig*12.319,.728,3.026,4.185,1.54,.296,'cap')
   for sig in [-1,1]:q.disc('air',sig*20.811,.243,.219,.121,10.313,'lead',8)
  # West-side lower ancillary hall
  fs,t=wing(g,45.066,43.229,37.624,10.305,2,3.965,.358,'old','linen',a=pi*.5,front='S',sides='WE',bays=9,air=.293,hp=.539,shade='felt')
  for q in (-1,1):plant(Frame(g,45.216,43.04+q*12.146),0,.0,t+.137,5.272,4.062,1.754,'warm')
  g['plant'].box(45.521,43.421,t+.517,.135,26.944,.161,'lead')

"""Central teaching tower, lecture halls and the key laboratory along the north road."""
from building import *
def tall_grid(f,w,n,z,N,H,lite=False):
 # Tall narrow sashes with inset panels above and below the transom.
 cell=w/n
 f.box('wall',0,.178,z-.29,w+1.58,.46,H*N+.98,'stone')
 f.box('frame',0,.426,z-.16,w+.05,.15,H*N+.18,'gun')
 for j,u in enumerate(centers(-w/2,w/2,n)):
  for i in range(N):
   t=z+i*H
   shade=rand.choice(['glassH','window','glassC','glassG','glassD','window','glassH']) if not lite else randglass('deep')
   f.box('glass',u,.52,t+.14,cell-.24,.069,H-.56,shade)
   if not lite:
    f.box('frame',u,.596,t+.16,.048,.127,H-.55,'iron')
    for ht in [.338,.767]:f.box('frame',u,.608,t+H*ht,cell-.18,.14,.057,'iron')
    if rand.random()<.24:
     f.box('glass',u+.136,.58,t+.48*H,(cell-.5)*.278,.033,H*.233,'curtain')
   else:f.box('frame',u,.587,t+H*.627,cell-.16,.082,.095,'black')
   if (j+i//2)%4!=0:f.box('wall',u,.717,t+H-.379,cell-.022,.487,.338,'limestone')
   else:f.box('wall',u,.572,t+H-.355,cell-.074,.24,.189,'slate')
 for j,u in enumerate(lin(-w/2,w/2,n+1)):
  f.box('wall',u,.711,z-.218,.295 if j%2 else .369,.717,H*N+.17,'limestone')
  if not j%2:f.box('wall',u-.056,1.08,z-.235,.052,.032,H*N+.248,'cap')
 for i in range(N+1):
  f.box('wall',0,.771,z+i*H-.12,w+.16,.742,.151,'cap')
 for sig in [-1,1]:
  f.box('wall',sig*(w/2+.32),.535,z-.53,.781,1.215,H*N+1.97,'limestone')
 f.box('wall',0,.651,z+N*H-.21,w+1.424,1.069,1.66,'limestone')
 coursing(f.off(0,1.181),z+N*H-.12,1.54,w+1.42,1,.8)
 f.box('wall',0,.659,z-.814,w+1.46,1.056,.785,'limestone')
def basehall():
 with G('B02','基础教学大楼 · 主塔与南裙楼',(360.1,34.9),'VR 01、04、05、06、36、38｜项目报道｜卫星轮廓','按地上十九层、建筑高度约八十一米控制。主楼两端竖翼、中间双层分带幕墙，南面六层裙楼、拱形采光顶与通透柱廊。') as g:
  g.info['height_ref']=81;g.info['floors']=19
  axis=360.1;y=25.4;w=77.54;d=22.68
  tower=Frame(g,axis,y);N=19;H=3.882;z=1.276;top=z+N*H
  fs,b=wing(g,axis,y,w,d,N,H,z,style='stone',wall='limestone',front='',sides='',hp=1.09,shade='felt')
  for direction in ('S','N'):
   front=fs[direction]
   for sig in (-1,1):
    u=15.893*sig;t=front.off(u,.0)
    start=5 if direction=='N' else 0
    tall_grid(t,20.94,10,z+start*H,N-start,H)
    if start:
     stair=t.off(0,.03)
     for i in range(4):
      for a in centers(-10.37,10.37,5):
       window(stair,a,z+i*H+.32,3.055,3.07,'window','iron',3,'limestone',False,detail=2)
     for a in centers(-10.37,10.37,5):window(stair,a,z+4*H+.58,1.82,2.98,'deep','iron',2,'cap',False,detail=1)
     for a in lin(-10.37,10.37,6):stair.box('wall',a,.261,z,.74,.69,5*H,'limestone')
    # Return strips linking the stone fins.
    for j in range(3):
     fx=sig*(28.17+3.79*j)
     for i in range(N-1):
      window(front,fx,z+H*i+.17,2.061,3.23,'deep','iron',2,'cap',False,detail=0)
     x=sig*(30.01+3.79*j)
     front.box('wall',x,.631,z-.269,2.16 if j!=2 else 2.39,1.613,(N-1)*H+1.42,'limestone')
     coursing(front.off(x,1.434),z-.15,H*(N-1)+.93,2.05,1.1,1)
   if direction=='S':
    glasswall(front,9.69,z,18*H,7,36,'blue',frame='grayblue')
    for i in range(0,19,2):
     front.box('wall',0,.304,z+H*i-.117,9.826,.783,1.063,'stone')
     front.box('wall',0,.715,z+H*i+.95,9.89,.167,.077,'cap')
    glasswall(front,9.6,z+H*18+.95,1.74,7,2,'deep',tone='glassB')
   else:
    glasswall(front,10.49,z,19*H,8,34,'deep',frame='iron')
    for i in range(1,18,2):front.box('wall',0,.247,z+H*i-.17,10.52,.603,.64,'cap')
  # Long comb-like fins on east and west blind ends.
  for side in ['E','W']:
   f=fs[side]
   coursing(f,z,top-z,w=d,pitch=1.15,rh=.97)
   for s in (-1,1):
    f.box('wall',s*9.84,.295,.84,3.164,.66,top,'limestone')
    coursing(f.off(s*9.84,.62),.986,top,3.116,1.08,.97)
    for i in range(N):
     t=z+H*i+1.821
     f.box('glass',s*8.43,.64,t,1.857,.19,.465,'glassG')
     f.box('frame',s*8.43,.753,t+.46,1.99,.48,.097,'cap')
   for i in range(N-1):f.box('wall',0,.081,z+H*i+1.72,14.699,.208,.397,'putty')
   for t in lin(-6.31,6.31,12):f.box('wall',t,.424,z+.1,.362,.848,H*(N-1)-.127,'cap')
   for j in [-1,1]:window(f,.58*j,top-3.17,.52,1.826,'deep','iron',1,sill=False)
   f.box('wall',0,.316,top-H,14.264,.853,.769,'limestone')
  # Rooftop services and two raised lift overruns.
  for s in (-1,1):
   tx=s*15.88
   plant(tower,tx,-2.61,top+.12,19.615,13.46,5.46,'stone')
   roof_flat(tower.off(tx,-2.61),19.615,13.46,top+5.847,'asphalt','cap',.066)
   plant(tower,s*30.266,-2.12,top+.153,5.8,8.1,2.86,'stone',False)
   for i in range(3):cooler(tower,tx+i*2.32-2.32,7.294,top+.176)
   for j in [-1,1]:finial(tower,36*s,9.416*j,top+.073,3.91)
   tower.box('plant',tx,.0,top+5.998,3.46,5.17,.234,'sky')
  for y0 in [-8.78,5.192]:
   tower.box('plant',0,y0,top+.253,52.9,.476,.428,'lead')
  for x in [-2,0,2]:cooler(tower,x,-5.98,top+.15)
  # Rear, north-facing entrance portal.
  f=fs['N']
  f.box('door',0,3.33,-.071,35.4,6.96,1.356,'steps')
  f.footprint(0,3.33,35.4,7)
  stairs(f,14.77,6.78,1.284,8)
  for s in (-1,1):
   u=s*10.35
   f.box('door',u,3.14,1.27,1.942,6.346,9.08,'limestone')
   coursing(f.off(u,6.31),1.31,8.91,1.91,.967,1.02)
   f.box('door',s*4.76,.711,z,1.03,1.658,8.53,'limestone')
   fence(f,s*14.412,6.715,1.279,6.59,.994,'inox')
   stairs(f.off(s*15.3),3.8,6.8,1.276,8)
  f.box('door',0,3.188,9.43,22.66,6.42,2.05,'limestone')
  coursing(f.off(0,6.397),9.43,2.011,22.63,1.068,1.039)
  f.box('door',0,2.34,11.49,17.78,4.77,.81,'cap')
  for u in (-7,-3.5,0,3.5,7):f.disc('lamp',u,4.5,9.36,.117,.075,'lamp',10)
  doors(f,6.913,z,3.119,.186,4,'deep')
  f.text('基础教学大楼',0,.249,5.183,4.597,.521,'brass','kai')
  podium(g,axis)

def podium(g,x):
 H=4.26;z=1.545;n=6;top=H*n+z
 for sig in [-1,1]:
  # Two 32 m projecting classroom wings around the lobby
  x0=x+24*sig
  fac,t=wing(g,x0,58.34,32,28.83,n,H,z,'stone','limestone',front='',sides='',hp=1.172)
  f=fac['S'];coursing(f,z-.37,top+.648,32,1,1.04)
  u=sig*4.47
  tall_grid(f.off(u),19.88,10,z+H,5,H)
  for a in centers(-9.94,9.94,5):window(f,u+a,z+1.03,3.23,2.933,'window','iron',3,'cap',True,detail=2)
  for a in lin(-9.94,9.94,6):f.box('wall',u+a,.739,.57,.344,1.351,5.283,'limestone')
  glasswall(f.off(-7.147*sig),2.326,z,top-z+.84,2,16,'deep',v=.203)
  glasswall(f.off(-9.546*sig),2.566,top-4.74,3.131,2,2,'deep',v=.157)
  for i in range(n):
   f.box('wall',-7.149*sig,.36,z+i*H-.055,2.387,.116,.49,'lead')
  # Side-corner glass with deep returns and backing panels.
  west=fac['E' if sig==1 else 'W'];coursing(west,.77,top,28.82)
  side_u=5.22*sig
  glasswall(west.off(side_u),2.99,z,H*6,2,16,'deep',v=.199)
  for i in range(n):
   band(west,-5.51*sig,z+i*H+.76,15.313,H*.653,11,'deep','iron',.027,.748)
   west.box('frame',-5.51*sig,.398,z+i*H+3.569,15.868,.896,.229,'cap')
   for j in range(2):window(west,(8.541+3.36*j)*sig,z+i*H+.95,2.312,2.77,'window','iron',2,'cap',False)
  for i in [-13.56,2.529]:west.box('wall',sig*i,.541,z-.25,.704,1.257,top-.48,'limestone')
  facade(fac['N'],n,H,z,'stone','limestone',6,air=.061)
  inside=fac['W' if sig==1 else 'E'];glasswall(inside,26.3,z,top-1.634,12,16,'window')
  # Roof services, shaded panels on the west wing.
  center=Frame(g,x0,58.34)
  if sig<0:solar(center,.02,2.647,top+.14,27.57,19.932,5)
  for j in range(3):
   a=-sig*(13.76-j*3.22);cooler(center,a,-11.87,top+.127,'alu',1.32)
   if sig>0:cooler(center,a,-6.87,top+.131,'alu',1.32)
  plant(center,-sig*12.5,-1.111,top+.12,3.31,5.98,1.447,'shell')
  finial(center,sig*13.64,13.15,top+.07,3.97)
 # Glazed neck between tower and podium.
 wing(g,x,40.36,16.693,7.348,6,H,z,'lab','stone',front='',sides='EW',shade='lightroof',hp=.42)
 hub,b=wing(g,x,54.34,16.03,20.825,n,H,z,'stone','slate',front='',sides='',shade='atrium',hp=.19)
 f=hub['S']
 glasswall(f,15.94,z,top-z-.222,11,17,'deep',v=.116,frame='iron')
 for s in (-1,1):
  q=f.off(s*6.349,3.413)
  q.box('body',0,-1.7,z,3.144,3.41,top-z-.28,'grayblue')
  glasswall(q,3.176,z,top-z-.322,3,17,'window',v=.029,frame='iron')
  glasswall(q.off(-1.57*s,-1.7,s*pi*.5),3.463,z,top-z-.322,3,17,'blue',frame='iron')
  q.box('roof',0,-1.601,top-.32,3.322,3.482,.25,'lead')
 for t in lin(z,top,7):
  f.box('wall',0,.325,t,9.61,.091,.345,'gun')
 for i in range(1,6):
  glasswall(f.off(0,.221),9.39,z+i*H+.42,1.019,7,1,'mint',tone='glassG',frame='inox')
 vault(f.off(0,-5.7),12.083,18.598,top+.433,1.94,n=20,m=13,frame=.089)
 for u in (-6.021,6.021):
  for v in [-14,-10,-4,.01,2.612]:f.disc('roof',u,v,top-.42,.111,1.02,'inox',8)
 # Entrance threshold, column heads and open square lantern overhang
 doors(f,6.4,z,3.47,.326,3,'deep')
 f.box('door',0,4,-.025,16.071,8.356,z+.025,'steps');stairs(f,16.04,8.159,z,10,.402)
 f.footprint(0,4,16.2,8.27)
 for x0 in (-4.394,-1.988,1.988,4.394):
  h=6.24 if abs(x0)>3 else 6.884
  for v in [3.793,7.384]:
   f.disc('door',x0,v,z,.472,.138,'lead',24)
   f.disc('door',x0,v,z+.133,.435,.207,'alu',24,.36)
   f.disc('door',x0,v,z+.317,.355,h-.23,'city',26)
   f.disc('door',x0,v,z+h-.08,.422,.181,'edge',24)
 f.box('door',0,3.391,z+5.055,10.836,6.814,.177,'skylight')
 for sig in (-1,1):
  f.box('door',sig*4.908,3.395,z+5.031,1.083,6.89,.772,'limestone')
  f.box('door',sig*2.583,3.966,z+6.771,1.364,8.03,.762,'limestone')
 for v in (6.695,1.995):
  f.box('door',0,v,z+5.027,10.914,.489,.789,'limestone')
 for v in (.29,2.89,5.195,7.88):f.box('door',0,v,z+6.806,6.587,.53,.698,'limestone')
 for t in lin(-4.63,4.63,13):f.box('door',t,3.313,z+5.238,.063,6.766,.087,'alu')
 for v in lin(.54,6.69,7):f.box('door',0,v,z+5.242,10.311,.089,.095,'inox')
 for sig in (-1,1):signbox(f,3.49*sig,2.343,.497,1.14,'入口' if sig==1 else '出口',v=.52)

def nationalab():
 with G('B03','国家重点实验室 · 科研楼',(262,-100),'VR 01、04、28｜本部航拍｜校园图','入口按全景拍摄时的标识复原。西侧蓝玻璃、吊杆式雨篷、消防梯与两道屋顶格栅。')as g:
  x0=261.89;y0=-100.76
  b=.59;H=4.88;top=b+3*H
  fs,T=wing(g,x0,y0,65.92,37.64,3,H,b,style='lab',wall='stone',front='N',sides='E',endstyle='old',bays=12,air=.08,hp=.82)
  f=fs['W'];coursing(f,.63,top,37.51,1.3,.96)
  m=f.off(2.8,.0)
  glasswall(m,18.414,b,top-1.797,15,9,'blue',v=.163,frame='iron',joint=.037,vthick=.044)
  for j,t in enumerate(lin(-9.24,9.24,4)):
   m.box('wall',t,.396,b,.69,.92,top-.59,'limestone' if j in (0,3)else 'champagne')
  for i in (1,2):
   m.box('wall',0,.377,b+4.45*i,18.56,.339,.529,'champagne')
  glasswall(f.off(-12),6.246,b+.79,top-2.042,4,9,'deep',frame='inox')
  f.box('wall',-12,.271,top-6.916,4.176,.762,7.968,'cap')
  f.box('frame',-12,.744,top-6.396,3.69,.241,7.409,'gun')
  for t in lin(top-6.376,top+.949,24):f.box('frame',-12,.897,t,3.606,.332,.143,'alu')
  for j,ch in enumerate('国家重点实验室'):
   f.text(ch,15.01,.134,top-1.79-j*1.455,1.16,1.17,'navy','hei',.081)
  for j,ch in enumerate('省部共建交通工程结构力学行为与系统安全'):
   f.text(ch,13.729,.085,top-1.496-j*.526,.457,.461,'navy','hei',.045)
  e=m.off(6.158,.23)
  doors(e,4.238,b,3.406,.5,2,'deep')
  e.box('door',0,1.546,.0,8.67,3.76,b,'steps');stairs(e,8.97,3.404,b,4,rail=False)
  e.footprint(0,1.337,9.4,4)
  e.box('door',0,1.93,b+4.128,9.31,3.826,.103,'skylight')
  for t in [-4.3,-2.19,.0,2.19,4.3]:
   e.box('door',t,1.89,b+3.996,.127,3.796,.152,'alu')
   e.rod('door',(t,.212,b+7.848),(t,3.217,b+4.24),.036,'inox')
  for v in [.49,1.944,3.384]:e.box('door',0,v,b+4.023,9.06,.089,.166,'alu')
  # Base of the south elevation
  q=fs['S']
  for sig in (-1,1):
   facade(q.off(sig*14.9,.041,L=28.4),3,H,b,'office','porcelain',7,glass='deep',air=.031)
  # Upper white research tower
  tx=265.019;ty=-91.982
  step=3.717;n=7
  tower=Frame(g,tx,ty);top2=top+n*step
  ft,top2=wing(g,tx,ty,55.391,21.32,n,step,top,'lab','pale',front='',sides='',shade='asphalt',hp=1.072,sourceZ=top-.12,plinth=None,foot=False)
  for s in 'NS':
   f=ft[s]
   coursing(f,top,step*n+1,55.4,.992,.939,.008,'slate',.036)
   for j in range(n):
    z=top+j*step
    f.box('wall',0,.072,z-.13,55.46,.186,.33,'slate')
    if s=='S':
     for x in centers(-26.22,26.22,7):
      band(f,x,z+.86,6.249,2.237,5,'window','iron',.06,.673)
      f.box('frame',x,.312,z+.744,6.53,.74,.129,'pale')
     for u in lin(-26.22,26.22,8):f.box('wall',u,.393,z,.726,.83,step+.032,'porcelain')
    else:
     for x in centers(-25.33,25.33,14):window(f,x,z+1.023,2.337,1.858,'old',detail=0)
  for s in 'WE':
   f=ft[s];coursing(f,top,step*n+1.04,f.L,.81,.913,k='slate',thick=.042)
   for i in range(n):
    z=top+i*step
    f.box('wall',0,.052,z+.08,21.33,.109,.361,'slate')
    window(f,-2.179,z+.86,1.486,1.936,'deep','iron',2,sill=False)
    window(f,.634,z+.86,2.766,1.936,'window','iron',3,sill=False)
  # Open external escape stairs, a distinctive red cage visible from the west.
  f=ft['W'].off(4.504)
  for u in (-1.126,1.126):
   for v in [.326,2.39]:f.box('metal',u,v,top,.127,.126,step*7+.35,'rust')
  for i in range(n):
   z=top+i*step
   for v0 in [0,1]:
    u=-.57 if not v0 else .57
    for j in range(9):
     v=.297+(j+.5)*.202 if not v0 else 2.134-(j+.5)*.202
     f.box('metal',u,v,z+(9*v0+j)*step/18,1.07,.228,.071,'rust')
    f.rod('metal',(u,.32 if not v0 else 2.235,z+v0*step*.5),(u,2.235 if not v0 else .32,z+(1+v0)*step*.5),.061,'rust',5)
   for v,dz in [(.363,0),(2.192,step*.5)]:
    f.box('metal',0,v,z+dz,2.46,.749,.141,'rust')
    f.box('metal',0,v+.343,z+dz+.92,2.46,.133,.111,'rust')
    for u in lin(-1.06,1.06,8):f.box('metal',u,v+.343,z+dz,.052,.071,.983,'rust')
  # White rooftop screens and terraces
  for c in [-24.09,21.423]:
   plant(tower,c,-1.96,top2+.143,6,12.286,3.412,'pale')
  for c in [-5.953,2.97,9.22]:tower.box('metal',0,c,top2+3.15,43.82,.398,.59,'alu')
  for t in lin(-20.763,18.594,17):
   tower.box('plant',t,1.636,top2+3.796,.36,16.61,.662,'porcelain')
   for v in [-6.27,9.35]:tower.box('plant',t,v,top2+.21,.321,.318,3.676,'alu')
  for k in range(9):cooler(tower,-17.973+k*4.022,-.567,top2+.25,'edge',1.13)
  plant(Frame(g,x0,y0),-.52,-13.357,top+.128,33.2,6.463,2.89,'cool')
  for i in range(6):cooler(Frame(g,x0,y0),-28.32,-13.992+i*2.17,top+.236,'edge',1.54)
  for s in (-1,1):
   f=Frame(g,tx,ty+s*10.36)
   for x in lin(-25,25,8):finial(f,x,0,top2+.47,1.737)

def services():
 with G('B04','学生综合服务大厅、浴室与开水房',(326,-98.9),'VR 01、40、41｜骑行示意图｜屋面轮廓','四边围合的建筑群，沿街底层为深色石材，屋顶有成组集热设施。')as g:
  H=3.51;b=.47;step=4.614;z=b+step;n=5
  def serviceside(x,y,w,d,k,exp,n=5):
   fs,T=wing(g,x,y,w,d,n,H,z,'stone','porcelain',k,'SN',exp,bays=int(w/3.37),endbays=3,endstyle='stone',shade='lightroof',air=.18,glass='old',plinth='basalt',hp=1.016)
   for f in [fs['S'],fs['N']]:
    coursing(f,z,n*H+.843,w,.85,1.19,.01,'slate')
    f.box('wall',0,.539,z-.92,w+.02,1.172,1.143,'pale')
    for u in centers(-w*.5+.89,w*.5-.89,int(w/3.37)):
     for j in range(n):
      if rand.random()<.26:f.box('air',u,.487,z+H*(j+1)-.046,1.36,1.118,.126,'pale')
   return fs,T
  fS,top=serviceside(321.24,-86.438,36.92,12.791,0,'W')
  fN,t=serviceside(326.46,-112.22,47.362,12.63,0,'EW')
  fW,_=serviceside(308.77,-99.383,13.15,11.98,pi/2,'')
  fE,h=serviceside(344.86,-92.986,25.84,10.38,pi/2,'E',4)
  g['wall'].box(342.56,-81.164,0,5.802,3.565,h+1.21,'basalt')
  glasswall(Frame(g,342.56,-79.392),3.46,3.02,14.38,3,8,'deep',v=.085,frame='inox')
  for x,y,w,d in [(319.86,-112.21,32.327,10.3),(308.8,-99.45,9.78,10.08),(321.5,-86.42,32.116,9.67)]:
   solar(Frame(g,x,y),0,0,top+.122,w,d,3)
  plant(Frame(g,342.25,-112.1),0,0,top+.161,8.35,8.063,3.28,'linen')
  for y in (-97.98,-95.69,-93.4,-91.11):cooler(Frame(g,345.34,y),0,0,h+.16,'alu',1.317)
  # South retail frontage
  f=fS['S'];f.box('door',0,1.368,-.071,37.493,2.857,b+.071,'steps')
  stairs(f,37.467,2.804,b,3,stringer=None);f.footprint(0,1.211,37.5,2.84)
  for j,tx in enumerate((-14.59,-7.307,0,7.307,14.59)):
   doors(f.off(tx),5.574,b,2.967,.153,3,'deep')
   f.box('door',tx,1.114,z-1.318,7.29,2.429,1.719,'silver' if j%2==1 else 'pale')
  f.text('学生综合服务大厅',-5.782,2.362,z-.426,13.644,1.005,'gun','hei',.115)
  f.text('24h 自助银行服务',6.127,2.365,z-.41,6.57,.65,'wine','hei')
  f.text('ICBC',14.03,2.36,z-.415,5.375,.78,'iron','hei')
  signbox(f,-.126,b+3.081,5.801,.892,'中国移动　5G',v=.349)
  signbox(f,7.327,b+3.081,5.739,.892,'自助银行服务','wine',v=.349)
  f=fE['N']
  f.text('开　水　房',2.52,1.161,z-.34,6.631,.737,'wine','hei')
  f.text('浴　室',-6.79,1.161,z-.33,4.38,.8,'wine','hei')
  for t in [-8.69,.4,4.89]:
   f.box('door',t,.525,3.19,3.303,1.256,.318,'basalt')
   doors(f.off(t),1.858,.113,2.741,.17,1,'old')
  for u in (-4.02,9.217):window(f,u,.869,2.799,2.398,'mint','iron',3)
  # Exposed core at the court side
  plant(Frame(g,335.17,-99.42),.11,.52,h+.03,6.815,8.241,4.93,'stone')
  g['body'].box(335.28,-98.9,0,6.99,8.92,h+.291,'putty')
  g.occupy(rectpts(335.28,-98.9,6.99,8.92))
 with G('B05','1 号公寓与配楼',(379.5,-105),'VR 01｜本部早期平面图｜卫星影像','北部宿舍与临街配楼，楼号参照旧图。')as g:
  fa,h=wing(g,379.441,-115.646,43.53,17.23,6,3.246,.52,'living','pink',bays=12,air=.689,glass='old',shade='felt',skip={'S':lambda j,i,t:i==0 and abs(t)<3.46},plantroom=(.21,-3.2,28.29,5.75,1.465,'clay'))
  entry(fa['S'],0,7.411,.56,2.586,'1 号公寓',h=2.518,signH=.587,face='shell',frame='cream',letter='red')
  fs,ht=wing(g,378.642,-90.69,35.01,16.72,2,3.678,.47,'office','porcelain',bays=9,shade='felt',air=.12,skip={'S':lambda j,i,t:i==0 and abs(t)<4.116})
  entry(fs['S'],0,10.49,.51,2.18,'',h=2.86,frame='shell',face='porcelain',col='square')
  plant(Frame(g,378,-90),0,0,ht+.14,10.37,7.232,2.75,'shell')
  for u in (-1,1):
   for j in range(7):g['roof'].box(378.65+u*(7.767+1.282*j),-86.39,ht+.741,.41,6.318,.36,'porcelain')
   for s in (-1,1):g['roof'].box(378.65+u*11.765,-86.39+s*3.091,ht+.08,10.17,.345,.744,'porcelain')
 with G('B06','实验附房与球场西北角',(256,-61.5),'VR 01、04｜卫星影像','低层通廊与东侧太阳能屋顶。较新卫星片中基教北广场已开放，保留开敞绿地。')as g:
  f,h=wing(g,245.72,-62.177,28.84,11.438,1,4.01,.387,'old','warm',bays=8,air=0,shade='asphalt',skip={'S':lambda j,i,t:abs(t)<2})
  doors(f['S'],3.02,.39,2.72)
  f,h=wing(g,275.675,-61.643,26.697,14.028,2,3.511,.437,'old','shell',bays=7,air=.078,pv=True,shade='asphalt')
  wing(g,281.478,-49.866,12.834,9.713,1,3.85,.474,'tiny','pale',bays=4,front='S',air=0,shade='asphalt',hp=.38)
  wing(g,311.687,-63.3,19.97,8.325,1,3.391,.246,'broad','beige',bays=4,air=0,shade='lightroof',hp=.42)

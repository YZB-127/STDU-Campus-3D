"""Library, science courts, civil engineering and construction laboratories."""
from building import *
def library():
 with G('C01','图书馆',(152,49.2),'VR 04、05、15｜航拍与老平面图｜骑行','南翼红色馆名墙，两步台阶，西侧书库及锯齿窗台，屋顶和内院采光带。')as g:
  B=1.028;H=4.217;N=4
  west,zw=wing(g,128.54,41.794,54.233,19.623,5,3.878,B,'library','sand',pi/2,'SN','EW',bays=11,endbays=4,endstyle='fins',glass='old',air=.161,hp=1.13,shade='felt')
  ss,z=wing(g,163.64,58.755,50.612,17.017,N,H,B,'library','sand',front='',sides='',bays=10,hp=1.99,shade='felt')
  f=ss['S'];f2=ss['N']
  for q in [f2]:
   facade(q,N,H,B,'library','sand',10,5.1,pad=3.53,air=.17,glass='old')
   for j in range(N):
    for p in centers(-21.784,21.784,10):
     q.box('wall',p,.121,B+j*H-.081,4.09,.298,1.04,'cool')
     q.box('wall',p,.122,B+j*H+3.397,4.03,.288,.806,'cool')
     for v in (-.971,.971):q.box('wall',p+v,.328,B+j*H+1.066,.181,.211,2.272,'alu')
   for j in range(4):
    for sig in (-1,1):
     for t in (1.13,2.534):window(q,sig*23.556,B+H*j+t,1.021,1.024,'window','alu',1,'cream',False,transom=0)
   for t in lin(-21.775,21.775,11):q.box('wall',t,.377,B-.11,.415,.508,H*N+.247,'pink')
  end=ss['E']
  for i in range(1,4):band(end,0,B+i*H+.97,4.631,1.967,4,'old')
  for s in [-1,1]:end.disc('wall',6.093*s,.184,.86,.083,z+.47,'lead',7)
  # Detailed reading-room elevation and entrance are supplied by scholars.library_front.
  # Deep stacks behind the south reading rooms, glazed ridge and rooftop plant.
  back,zb=wing(g,147.197,40.663,17.681,19.208,5,3.88,.78,'library','sand',front='N',sides='E',bays=4,endbays=4,endstyle='library',air=.108)
  for y in [20.927,58.804]:
   g['plant'].box(128.59,y,zw+.107,13.589,6.386,.094,'lead')
   plant(Frame(g,128.59,y),0,.0,zw+.193,13.427,6.27,2.286,'sand')
  plant(Frame(g,150.282,47.728),0,.0,zb+.15,8.764,3.346,2.746,'sand')
  plant(Frame(g,140,25.325),0,.0,zw+.15,5.407,4.378,2.318,'sand',False)
  g['body'].box(139.95,25.83,-.12,7.12,10.861,zw+.103,'sand')
  roof_flat(Frame(g,139.95,25.83),7.12,10.861,zw,'felt','sand')
  g.occupy(rectpts(139.95,25.83,7.12,10.861))
  # Glazing is seated on two raised curbs and cross bars sealed at each end.
  for x in (141.659,154.394):g['roof'].box(x,39.078,zb+.098,.184,10.036,.219,'lead')
  for y in (34.139,43.941):g['roof'].box(147.989,y,zb+.146,12.958,.15,.175,'alu')
  for i in range(7):g['roof'].box(147.989,34.77+i*1.416,zb+.18,12.731,1.315,.145,'skylight')
  for i in range(13):g['roof'].box(141.61+i*1.071,39.078,zb+.314,.077,10.011,.054,'alu')
  for xx in lin(142.61,151.48,4):cooler(Frame(g,xx,54.142),.0,.0,z+.143,'alu',1.111)
  # Raised connection to the east hall. Leave the passage clear at grade.
  col=Frame(g,193.531,53.14)
  col.box('roof',0,0,3.943,9.253,6.66,.441,'stone')
  col.box('roof',0,0,4.384,9.233,6.7,.122,'felt')
  for t in (-3.57,2.772):
   for y in (-2.77,2.77):col.box('wall',t,y,.0,.544,.531,4.02,'shell')
  col.footprint(0,0,9.24,6.67)
 with G('C02','计算机实验楼 · 图书馆东院',(184,29.065),'老平面图｜VR 04、05｜卫星影像','低层折角教学实验楼与东侧凸窗。')as g:
  fs,T=wing(g,179.217,28.435,38.244,12.121,4,3.781,.48,'office','warm',front='SN',sides='W',bays=9,endbays=3,glass='old',air=.315,hp=.78,skip={'S':lambda j,i,t:i==0 and abs(t)<2.56})
  entry(fs['S'],0,6.628,.518,2.261,'',h=2.835,frame='ivory',face='warm',col='square',doorW=3.445)
  fw,z=wing(g,203.479,38.147,31.559,10.638,4,3.781,.48,'broad','warm',a=pi/2,front='SN',sides='EW',bays=7,endbays=1,air=.298,glass='old',hp=.86,skip={'S':lambda j,i,t:t<-3.3})
  f=fw['E']
  for i in [1,2,3]:
   for j,(p,q) in enumerate(pairs([(-1.84,0),(-1.193,1.12),(1.193,1.12),(1.84,0)],False)):
    tr=edge(g,f.at(*p),f.at(*q));tr.box('wall',.0,-.037,i*3.78+.46,tr.L,.121,3.78,'stone')
    window(tr,0,1.304+3.78*i,tr.L-.13,2.04,'window','iron',2,'cap',False)
  f.poly('roof',[(-1.83,-.03),(-1.266,1.13),(1.266,1.13),(1.83,-.03)],z-.04,.463,'edge')
  plant(Frame(g,203,28.77),.0,0,T+.133,7.621,6.986,2.691,'warm')
  for j in range(3):cooler(Frame(g,203,35.38+j*3.09),.0,0,T+.17)
  wing(g,158.069,32.019,4.052,4.217,2,4.739,.286,'broad','warm',front='SN',sides='',bays=2,hp=.373)

def thirdlab():
 with G('C03','第三实验楼',(161.29,-25),'VR 04、05、22｜校园图｜屋顶航拍','平行双排实验楼，南侧主楼、西侧入口、北侧工房与成片太阳能设施。')as g:
  y0=-14.992;x0=161.119
  H=3.78;b=.43
  f,z=wing(g,x0,y0,79.677,14.875,4,H,b,'old','shell',front='N',sides='EW',endbays=3,bays=22,air=.255,shade='asphalt',plantroom=(31,1.251,9.057,6.1,2.44,'beige'))
  q=f['S']
  facade(q,4,H,b,'office','porcelain',18,4.35,.95,air=.202,skip=lambda j,i,t:i==0 and abs(t)<5.2,glass='old')
  entry(q,0,10.69,b,3.02,'第三实验楼',h=2.995,frame='beige',face='shell',col='square',letter='bronzeStone',doorW=6.184,signH=.583)
  for i in range(4):
   f['W'].box('wall',0,.06,H*i+b-.154,14.912,.177,.128,'shell')
  solar(Frame(g,x0,y0),-6.29,.02,z+.167,63.93,13.24,4)
  solar(Frame(g,x0,y0),32.379,-5.07,z+.167,12.98,3.407,1)
  f2,t=wing(g,160.823,-35.547,78.741,11.8,3,4.046,b,'old','city',bays=20,endbays=2,air=.144)
  solar(Frame(g,160.82,-35.54),.467,.21,t+.14,65.7,10.166,3)
  for j in [-1,1]:
   wing(g,160.76+j*34.16,-26.002,10.31,8.463,2,H,b,'broad','city',front='',sides='EW',endstyle='broad',endbays=2,air=0,shade='asphalt')
  plant(Frame(g,124.807,-35.137),0,.0,t+.138,5.43,6.737,2.448,'beige')
  for x in (132.84,143.79,177.27,188.41):g.obj('@bush',x,-5.1,.122,rand.random()*pi,1.26)
def observatory(f,z):
 f.disc('plant',0,0,z,1.958,1.889,'edge',26)
 f.disc('plant',0,0,z+1.811,2.011,.43,'alu',32)
 r=2.287;z0=z+2.235;m=f.g['plant']
 rings=[]
 for t in lin(.0,pi*.496,12):
  rings.append([f.p(cos(a)*r*cos(t),sin(a)*r*cos(t),z0+r*sin(t))for a in lin(0,TAU,33)[:-1]])
 m.tube(rings,'white')
 for t in lin(-pi*.485,pi*.485,17):
  a=(r+.038)*sin(t);h=z0+(r+.038)*cos(t)
  f.rod('plant',(a,-.238,h),(a,.238,h),.102,'lead',6)
 for s in [-1,1]:
  pp=[f.p((r+.041)*sin(t),s*.282,z0+(r+.041)*cos(t))for t in lin(-pi*.49,pi*.489,24)]
  for a,b in pairs(pp,False):m.rod(a,b,.093,'alu',6)
 for t in lin(0,TAU,33)[:-1]:
  ps=[f.p((r+.01)*cos(a)*cos(t),(r+.01)*cos(a)*sin(t),z0+(r+.01)*sin(a)) for a in lin(0,pi*.47,8)]
  for a,b in pairs(ps,False):m.rod(a,b,.023,'edge',5)
def mast(f,z,r=.8,h=10):
 m=f.g['metal']
 a=rectpts(0,0,r*2,r*2)
 for p,q in pairs(a):
  f.rod('metal',(*p,z),(*scale(p,.78),z+h),.077,'lead')
  def pz(p,i):return (*scale(p,1-.22*i/5),z+i*h/5)
  for j in range(5):
   f.rod('metal',pz(p,j),pz(q,j),.047,'alu')
   f.rod('metal',pz(p,j),pz(q,j+1),.039,'lead')
   f.rod('metal',pz(q,j),pz(p,j+1),.039,'lead')
  a0=mean(p,q);f.box('metal',*a0,z+.72*h,.274 if p[0]==q[0]else .94,.274 if p[0]!=q[0]else .94,h*.27,'pale')
  f.disc('metal',*p,z+.33*h,.136,.22*h,'alu',6)
 f.disc('metal',0,0,z+h-.131,r*1.6,.178,'edge',12)
 finial(f,0,0,z+h-.04,1.277)
def ninthlab():
 with G('C04','第九实验楼 · 詹天佑像后院落',(175.89,-89.1),'VR 03、04、23｜本部图｜骑行','西向开敞院落，银灰玻璃竖井、圆孔廊架、屋顶圆顶设备和两条低翼。')as g:
  H=3.989;b=.463;N=5
  # Main research block at the back of the court
  fs,t=wing(g,190.95,-89.127,75.947,20.368,N,H,b,'office','cool',a=pi/2,front='N',sides='EW',bays=20,endstyle='broad',air=.174,glass='old',shade='felt',hp=.821)
  q=fs['S']
  for u in [-9.29,9.29]:
   facade(q.off(u,L=12.231),3,H,b,'campus','cool',3,air=.318,glass='old')
   for v in centers(-5.319,5.319,6):window(q,u+v,b+3*H+.718,.916,2.225,'old','alu',1,'cap',False)
  for sig in (-1,1):
   y=-89.127+sig*16.204
   u=16.204*sig
   q.box('body',u,3.945,.0,3.924,8.656,t+4.412,'slate')
   q.box('wall',u+1.832*sig,4.686,.0,.683,7.986,t+5.395,'slate')
   q.box('roof',u,4.083,t+4.395,4.206,8.417,.251,'edge')
   glasswall(q.off(u,8.276),2.874,.519,t+3.012,3,18,'deep',frame='lead',joint=.092,vthick=.084)
   for v in (1,7.683):q.box('wall',u-1.92*sig,v,.0,.338,1.152,t+4.3,'granite')
   for j in range(5):
    q.box('wall',u,8.434,b+j*H-.148,2.743,.161,.236,'slate')
   q.footprint(u,4,4.32,8.85)
  glasswall(q,6.151,b,4.146*H,5,10,'blue',v=.132)
  q.box('wall',0,.283,b+3.991*H-.2,6.06,.331,.493,'edge')
  doors(q,5.826,b,3.169,.398,3,'deep')
  q.box('door',0,1.19,0,8.51,2.756,b,'steps');stairs(q,8.58,2.529,b,3,rail=False)
  q.footprint(0,1.161,8.7,3.09)
  glasswall(q,30.61,t-3.861,3.385,18,2,'window',tone='glassH',v=.138,frame='alu')
  # Open slot and round skylights over the portico
  for u in [-3.34,3.34]:
   q.box('wall',u,5.176,0,.706,10.84,20.766,'slate')
   for i in range(5):q.box('wall',u,10.588,i*H,.732,.089,.206,'graphite')
  deck=rect(-3.388,.08,3.388,10.819)
  for v in (2.71,8.078):deck=deck.difference(Point(0,v).buffer(2.156,quad_segs=18))
  from shapely.affinity import affine_transform
  g['roof'].surface(affine_transform(deck,[0,-1,1,0,q.x,q.y]),20.918,'edge',.435,'slate')
  for v in (2.71,8.078):
   p=q.at(0,v);g['roof'].rim(*p,20.754,2.21,.143,.216,'alu',42)
  for u in [-12.686,-7.901,7.901,12.686]:q.box('roof',u,4.918,20.64,.446,10.49,.507,'pale')
  for v in (1.94,8.24,10.199):q.box('roof',0,v,20.854,33.02,.516,.47,'cool')
  for sig in [-1,1]:
   # s<0 north wing, wide glazed return
   y=-89.155+sig*28.931
   side='S' if sig<0 else 'N'
   fa,z=wing(g,148.425,y,28.18,17.428,3,H,b,'old','cool',front='',sides='W',endbays=3,glass='old',air=.194,shade='felt',hp=.87)
   f=fa[side]
   for i in range(3):
    for t0 in centers(-11.23,11.23,3):
     band(f,t0,b+H*i+.64,6.924,H*.66,5,'window','alu',.015,.717)
     f.box('wall',t0,.158,b+H*i+.485,7.05,.482,.157,'cap')
    for u in lin(-11.23,11.23,4):f.box('wall',u,.329,b+H*i,.44,.751,H+.05,'pale')
   f.box('roof',0,.388,z-.467,28.34,.955,.369,'pale')
   other=fa['S' if side=='N' else 'N'];facade(other,3,H,b,'lab','cool',6,air=.183)
   for ex,ey,L in [(152.26,y,18.66)]:
    solar(Frame(g,ex,ey),0,0,z+.153,L,15.217,4)
   plant(Frame(g,140,y),0,-sig*4.033,z+.893,5.925,5.16,2.44,'pale')
  # Taller edge buildings encase two small roof courts.
  for s in (-1,1):
   f,z=wing(g,171.62,-89.144+s*28.908,18.325,17.258,5,H,b,'office','cool',front='SN',sides='W',bays=4,endbays=4,endstyle='plain',air=.153,glass='old',shade='felt')
   solar(Frame(g,171.62,-89.14+s*28.906),-.599,.13,t+.182,15.721,14.522,4)
  solar(Frame(g,191.27,-89.71),0,-.02,t+.222,17.337,39.131,10)
  observatory(Frame(g,173.43,-82.837),20.997)
  # A small rooftop on the south side of the central portico supports the instrument.
  q.box('roof',8.246,4.867,20.314,9.487,9.417,.68,'slate')
  plant(Frame(g,191,-120.49),0,0,t+.165,12.741,9.14,2.355,'slate')
  mast(Frame(g,172.991,-117.979),t+.35,.91,10.31)
  for y in [-110.51,-65.09]:
   plant(Frame(g,190.33,y),0,0,t+.105,6.982,5.733,1.516,'sky',False)
  g['body'].block(175.503,-73.66,199.264,-56.021,t-.676,t+.051,'cool')

def civil():
 with G('C05','土木工程学院 · 土木科研楼',(152,-154.038),'VR 03、24、27｜卫星西侧轮廓｜导览图','西山墙竖排院名，南面石材门廊、贯穿小通道，北侧大跨厂房。')as g:
  x=151.211;y=-154.633;w=64.54;d=27.389
  H=3.919;b=.946;z=b+H*5
  center=Frame(g,x,y)
  f=faces(g,x,y,w,d)
  for (a1,a2) in [(-32.27,5.713),(10.512,32.27)]:center.box('body',(a1+a2)/2,0,-.074,a2-a1,d,5.352,'silver')
  center.box('body',0,0,5.241,w,d,z-5.231,'silver')
  center.footprint(0,0,w,d)
  roof_flat(center,w,d,z,'asphalt','pale',.828)
  for s in 'NS':
   q=f[s];coursing(q,5.283,z-4.86,w,1.028,.981,k='slate')
   facade(q,4,H,b+H,'fine','silver',16,air=.196,glass='old')
   if s=='S':
    for t in [-23.139,21.964]:
     for u in [-5,-1.67,1.67,5]:window(q,u+t,b+.018,2.673,3.447,'deep',bars=3)
   else:
    for t in lin(-25,25,12):
     if abs(t+8.114)>4.34:window(q,t,b+.382,2.668,2.83,'deep',frame='iron',bars=3)
  for side in ['W','E']:
   q=f[side]
   coursing(q,.45,z,w=d,pitch=.948,rh=.983,k='slate',thick=.028)
   for i in range(4):
    for j,t in enumerate([-5.884,-2.872,.632,3.452,6.5]):
     window(q,t,b+H*(i+1)+1.047,1.867 if j in [2,3]else 1.347,1.973,'old','iron',2,'pale',False,detail=1)
     if j in (2,3)and rand.random()<.718:ac(q,t+.18,b+H*(i+1)+.198)
   for t in [-6.,.392,3.091]:window(q,t,.518,2.218,3.947,'window','iron',2,'cap',False)
   q.box('wall',0,.112,-.05,d,.278,.519,'granite')
  q=f['W']
  q.box('wall',10.448,.362,.095,6.84,.769,z+3.798,'silver')
  coursing(q.off(10.448,.739),.343,z+3.468,6.83,1,1.04,k='slate')
  for j,ch in enumerate('土木工程学院'):q.text(ch,10.446,.841,z-1.371-2.398*j,1.581,1.566,'red','kai',.112)
  entry(q,-8.205,4.935,.397,1.72,'',h=3.37,frame='pale',col='hung',doorW=2.379)
  # South header with an open drive-through next to the lobby doors
  q=f['S']
  for pos in [-10.667,5.115,11.225]:
   q.box('door',pos,2.449,.001,1.242,5.321,5.478,'stone')
  q.box('door',0,2.593,5.107,23.821,5.843,1.296,'limestone')
  q.text('土木工程学院',-5.765,5.533,5.763,8.59,.881,'brass','kai',.101)
  q.text('School of Civil Engineering',5.127,5.532,5.702,11.628,.62,'brass','song')
  doors(q.off(-3.54),11.614,b,3.559,.295,5,'deep')
  q.box('door',-2.83,2.038,.0,14.977,4.5,b,'steps')
  stairs(q.off(-2.84),14.563,4.147,b,6,.32)
  q.footprint(-2.829,2.5,15.54,5.588)
  q.box('floor',8.148,-10.48,-.148,4.827,33.771,.188,'graypav')
  for u in (5.76,10.438):
   for i in range(5):q.box('door',u,i*6.17-24,.075,.117,.295,5.209,'slate')
  for v in (-11.97,-5.12,1.717):q.box('door',8.13,v,4.728,4.967,.429,.562,'pale')
  fence(q,9.611,1.74,.113,1.299,2.82,'iron',1.477,.21)
  # Roof strip over the south laboratories
  center.box('body',0,9.61,z,w,8.171,3.644,'silver')
  roof_flat(center.off(0,9.61),w,8.174,z+3.644,'felt','pale',.31)
  for x0 in centers(-21,25,29):center.box('roof',x0,9.615,z+3.851,1.477,7.29,.289,'cool')
  vault(center.off(-1.33,-3.8,pi/2),4.271,31.695,z+.61,1.065,top='skylight',rim='inox',n=6,m=20)
  for u in [-5.81,-1.79]:center.box('plant',-1.335,u,z+.124,31.933,.24,.681,'pale')
  # Large-span workshop, narrow monitor roof and rear yard
  for x0,y0,W,D,height in [(144.56,-175.031,51.228,13.654,14.23),(194.35,-165.47,21.69,14.124,10.783)]:
   cc=Frame(g,x0,y0);cc.footprint(0,0,W,D)
   cc.box('body',0,0,-.067,W,D,height,'cool')
   vault(cc.off(0,0,pi/2),D+.49,W+.418,height,.882,top='zinc',n=8,m=17,frame=.049)
   for sig in (-1,1):
    f0=cc.off(sig*W/2,0,-sig*pi/2,D)
    coursing(f0,.272,height-.316,rh=1.221,k='slate')
    band(f0,0,height-3.177,D-2.38,1.944,6,'window','alu',.07,.65)
    f0.box('door',0,.219,.0,5.637,.488,5.669,'slate')
    for v in lin(.497,5.62,21):f0.box('door',0,.501,v,5.611,.094,.035,'pale')
   for i in range(9):cc.box('wall',-W*.46+W*.115*i,-D/2,.0,.338,.401,height,'edge')
   for u in centers(-W*.42,W*.42,7):
    band(cc.off(0,-D/2,pi),u,height-2.814,W*.105,1.47,3,'deep')
  tower=Frame(g,191.766,-149.87)
  tower.box('body',0,0,-.07,17.351,17.077,18.787,'silver')
  tower.footprint(0,0,17.36,17.08)
  roof_flat(tower,17.35,17.077,18.711,'asphalt','slate')
  for th in [0,-pi/2]:facade(tower.off(0,0,th).off(0,8.73,L=17.359),4,4.52,.58,'lab','silver',4,glass='old',air=.118)

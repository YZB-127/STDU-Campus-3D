"""Optional broader setting. The street to the east gate is the subject of this scene.
Surrounding blocks are approximate silhouettes along the route, not a cadastral map.
"""
from neighborhood import *
from fringe import enclosure
import siteplan as T,urban
r=Random(1217)
palette("""
stucco citrine=E7C48F browntile=985945 eastshop=EBC69D rowhite=F4F0DA estatelite=E3DCD0 estatehi=D1B987 towerbase=AB7D52 cinnamon=A47455 shopyellow=E5B14B
ground pavedtick=A9917A
metal skyawning=34549B shopred=933939 yellowc=F8BC4B estategate=2E3435
""")
EDGE=Polygon([(-117.77,-196.5),(-77.8,-374.3),(987.173,-374.3),(987.173,-138.82),(662.8,-138.82),(662.8,-196.5)])
p1='高德卫星屋面与校区导览图、骑行 07′54″–08′15″'
p2='沿街配景。低层住宅采用典型外立面，建筑用途、楼层及门窗经适当概括。'
p3='东门与外街视频，路标及高层建筑按相对位置推估，门面装修和商铺文字为概括示意。'
def northern():
 with G('N01','北部家属院 · 西区与中区',(129,-259),p1,p2,'街区')as g:
  data=[
   (-69.76,7.153,-219,6,'estate'),(49.221,99.193,-219.62,6,'estate3'),(117.162,142.178,-219.63,6,'estate4'),
   (155.741,194.32,-219.47,6,'estate4'),(201.951,262.193,-219.816,6,'estater'),(270.599,312.947,-219.282,6,'estate'),
   (319.917,343.407,-219.323,5,'estate4'),(351.472,372.534,-219.226,5,'estate2'),(382.82,404.31,-218.65,6,'estateg'),
   (-57.11,1.736,-259.628,6,'estate3'),(11.197,71.433,-259.266,6,'estate2'),(80.006,151.142,-259.564,6,'estate5'),
   (156.442,207.342,-259.332,6,'estate4'),(212.421,266.172,-259.341,6,'estate3'),(277.731,323.796,-259.216,6,'estateg'),
   (334.19,405.114,-259.683,6,'estate2'),(-48.558,1.641,-299.615,6,'estate'),(-33.637,.996,-342.285,6,'estate4'),
   (156.696,204.33,-290.149,6,'estateg'),(213.479,266.292,-289.883,6,'estate2'),(278.677,324.226,-285.291,6,'estate4'),
   (156.779,202.358,-321.669,6,'estate3'),(214.111,265.949,-320.818,6,'estate2'),(278.334,324.419,-315.079,6,'estate4'),
   (157.106,200.018,-346.396,5,'estate'),(277.121,324.691,-345.77,6,'estate4')]
  for x1,x2,y,h,k in data:housing(g,x1,x2,y,h,k,13.07,x1==334.19,0)
  # Longer U-shaped and slab blocks only indirectly visible from within the campus.
  housing(g,212.481,266.077,-344.022,11,'estateg',15.193,False,0)
  housing(g,14.462,110.38,-361.703,6,'estate2',12.11,True,0)
  utility(g,142.439,-312.916,66.71,13.538,3,'estate3','estateRoof',pi/2)
 with G('N02','红瓦住宅组团与沿线小院',(553,-302),p1,p2,'街区')as g:
  for y in (-244.781,-267.64,-293.91,-320.89,-348.33):
   housing(g,460.226,526.461,y,6,'estate3',12.432,True,0)
  for j,y in enumerate([-266.926,-291.616,-315.863,-339.209,-363.217]):
   for i,x in enumerate([553.305,595.273,628.45,653.11]):
    w=[22.61,21.381,17.04,16.42][i]
    housing(g,x-w*.5,x+w*.5,y,4 if i<2 else 3,'estate3'if (i+j)%2==0 else 'estate',11.39,True,0,units=2 if w>20 else 1)
   housing(g,676.392,717.533,y,6,'estate2'if j%2 else'citrine',12.013,True,0)
  housing(g,610.361,655.233,-244.429,6,'estateg',12.731,False,0)
  housing(g,669.257,745.066,-243.923,6,'estate2',14.182,True,0)
  for a,b in [(422.421,497.33),(511.946,560.227)]:
   housing(g,a,b,-217.91,6,'estate3',13.813,False,0)
 with G('N03','东门路 · 封窗阳台和生活小院',(681,-206),p1,p2,'街区')as g:
  housing(g,585.76,651.636,-219.995,6,'estate3',13.593)
  housing(g,668.62,715.336,-220.481,6,'estater',14.439)
  housing(g,719.311,749.621,-219.793,5,'estate',13.155)
  housing(g,669.544,715.731,-184.399,6,'estate4',13.384)
  housing(g,720.387,752.714,-184.573,5,'estate',13.725)
  housing(g,669.472,715.836,-151.853,6,'estate3',13.053)
  housing(g,720.832,752.558,-151.974,5,'estate2',13.207)
  utility(g,765.871,-174.097,45.813,12.37,4,'estate5','tile',pi/2)
  utility(g,780.019,-191.865,15.917,12.082,4,'estate4','tile')
  utility(g,780.132,-149.317,16.058,14.947,4,'estate4','tile')
  utility(g,738.279,-198.323,23.457,6.949,1,'salmon','felt')
  # House-front galleries, service line brackets and a low wall on the inner lane.
  enclosure(g,[(583.45,-198.941),(650.197,-198.941)],'inox','granite')
  enclosure(g,[(665.143,-210.997),(711.781,-210.997)],'iron','beige',True)
  enclosure(g,[(717.422,-211.443),(752.591,-211.443)],'iron','beige',True)
  for x in [574.927,625.227,662.365,716.164,753.726]:
   for z in (4.342,4.87):g['air'].rod((x,-211.196,z),(x,-199.252,z),.159,'slate',10)
   for y in (-211.196,-199.252):
    g['air'].disc(x,y,-.02,.106,5.086,'rust',9)
    g['air'].box(x,y,4.113,.348,.61,.127,'lead')
  for z in (4.342,4.87):
   g['air'].rod((574.927,-199.252,z),(753.726,-199.252,z),.197,'alu',10)
   g['air'].rod((574.927,-199.252,z),(574.927,-196.491,z),.197,'alu',10)
  for x in lin(584.318,742.919,12):
   g['air'].disc(x,-199.252,.013,.094,4.984,'rust',8)

def tower(g,x,y,w,d,n,k,m,angle=0):
 f=Frame(g,x,y,angle)
 step=3.037
 h=n*step+.648
 ds=courtyard(f,w,d,-.068,h+.068,k)
 f.box('wall',0,0,.01,w+.363,d+.363,5.921,m)
 for z in [5.971,h-6.732,h-.639]:f.box('wall',0,0,z,w+.682,d+.682,.311,'warm')
 roof_flat(f,w,d,h,'tile','shade',1.142,.373,False)
 num=round(w/6.296)
 for t in centers(-w*.5,w*.5,num//2):
  plant(f,t,-d*.184,h+.116,w/(num//2)*.519,d*.486,3.825,k,False)
 for name in 'SNWE':
  p=ds[name];q=p.L
  count=round(q/3.616)if name in 'NS' else 4
  for i,u in enumerate(centers(-q*.5,q*.5,count)):
   bay=q/count
   inset=name in 'NS'and (i%4 in [1,2])
   if inset:
    p.box('wall',u,.472,.157,bay-.216,1.239,h-.08,m if i%3==0 else k)
    p.box('roof',u,.453,h-.014,bay+.052,1.904,.827,'stone')
    p.footprint(u,.503,bay,1.281)
   else:
    p.box('wall',u-bay*.5,.06,1.062,.228,.403,h-1.021,m)
   v=1.104 if inset else .072
   for j in range(n):
    width=bay*(.866 if inset else .581) if name in 'NS'else bay*.39
    z=.461+j*step
    p.box('glass',u,v,z+.656,width,.192,1.903,r.choice(['window','glassG','glassD','glassD','glassH','glassE']))
    p.box('frame',u,v+.134,z+.676,.067,.111,1.883,'champagne')
    if inset:
     p.box('frame',u,v+.067,z+.563,width+.169,.436,.133,'stone')
     p.box('glass',u,v,z+.71,bay-.112,.114,.097,'lead')
    elif i%3==2:p.box('frame',u,v+.036,z+.311,width+.161,.354,.151,'shade')
def highrises():
 with G('N04','东街北侧 · 高层住宅背景',(821,-283),p1,'东门外环境，参照屋顶位移和自行车出门时的街墙。层数与用途采用概略值。','街区')as g:
  for x,y,w,d,h,k,m,a in [
   (766.662,-348.849,35.779,19.71,27,'estatelite','shade',.036),
   (764.76,-302.37,39.661,17.392,28,'estatelite','estate4',.011),
   (763.013,-266.28,42.016,16.752,7,'city','estate5',-.031),
   (772.393,-233.449,35.571,17.441,7,'estate2','estate5',-.043),
   (823.86,-357.113,31.555,19.148,29,'rowhite','estate4',.113),
   (822.53,-287.634,29.813,18.943,29,'rowhite','estate4',.011),
   (824.619,-235.625,30.531,17.433,26,'citrine','towerbase',.019),
   (886.734,-347.656,50.586,19.232,24,'estatehi','towerbase',.004),
   (886.369,-296.943,51.004,18.541,25,'estatehi','towerbase',0),
   (884.53,-236.253,51.643,18.89,25,'citrine','towerbase',.011)
  ]:tower(g,x,y,w,d,h,k,m,a)
def steelgate(g):
 x=794.515;y=-205.137;f=Frame(g,x,y,pi/2)
 # Steel portal, two open pedestrian leaves. Raised central readers and a blue canopy.
 for t in (-4.82,4.82):
  f.box('铁门',t,0,-.143,.244,.223,3.677,'estategate')
  f.box('铁门',t,0,-.132,.399,.491,.664,'granite')
 f.box('铁门',0,0,3.332,9.751,.198,.182,'estategate')
 for t in (-3.396,-1.882,.283,2.034,3.788):
  f.box('铁门',t,0,-.037,.127,.136,3.414,'estategate')
 for a,b,z in [(-4.775,-3.396,.132),(-3.396,-1.882,2.345),(-1.882,.283,.248),(.283,2.034,.175),(2.034,3.788,2.345),(3.788,4.774,.132)]:
  f.box('铁门',(a+b)/2,0,z,b-a,.088,.093,'estategate')
  f.box('铁门',(a+b)/2,0,z+.177,b-a,.065,.048,'estategate')
  for u in centers(a,b,max(1,round((b-a)/.184))):
   f.box('铁门',u,0,z,.043,.047,3.391-z,'estategate')
 for t,v in ((-3.461,.41),(-1.775,.427),(2.002,.448),(3.868,.421)):
  f.box('门岗',t,v,-.08,.294,.98,1.126,'inox')
  f.box('门岗',t,v,1.026,.317,1.016,.179,'gun')
  f.box('门岗',t,v+.141,1.203,.147,.191,.576,'lead')
  f.box('门岗',t,v+.286,1.56,.191,.123,.331,'black')
  f.box('门岗',t,v+.355,1.719,.102,.038,.081,'tealpaint')
 # blue marquee inside the lane
 p=f.off(-3.032,-1.839)
 for j in [-1,1]:
  for t in [-1,1]:p.disc('门岗',j*1.455,t*1.418,-.075,.034,2.306,'alu',6)
 p.box('门岗',0,0,2.24,3.061,3.028,.216,'skyawning')
 g['门岗'].tube([[p.p(x*s,y*s,z)for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]for z,s in [(2.442,1.558),(3.308,.138)]],'china')
 for v in [1,-1]:
  for e in lin(1.06,16.93,19):
   p=f.off(v*4.288,e,-pi/2)
   for t in [-1,1]:p.disc('门岗',.406*t,0,-.041,.021,.421,'white',6)
   for i in range(10):
    a=i*pi*.1;b=(i+1)*pi*.1
    p.rod('门岗',(.406*cos(a),0,.368+.291*sin(a)),(.406*cos(b),0,.368+.291*sin(b)),.024,'whitePaint',5)
 g.occupy(rectc(x,y,.653,9.912))
def streetshop(g,x1,x2,edgeY,sign,levels=2,depth=10,reverse=False,wall='cinnamon',awning='shopred',letters='white',lettersZ=3.565):
 x=(x1+x2)*.5;w=x2-x1
 h=levels*3.947+.423
 f=Frame(g,x,edgeY,pi if reverse else 0)
 fo=f.off(0,-depth/2)
 ds=courtyard(fo,w,depth,-.182,h+.182,wall)
 roof_flat(fo,w,depth,h,'asphalt','shade',.556,.16,False)
 f.box('wall',0,.05,.02,w,.256,.421,'schist')
 n=round(w/4.)
 for u in centers(-w/2,w/2,n):
  band(f,u,.164,w/n-.419,2.653,4,'old','lead',.132)
  f.box('door',u,.272,.012,w/n-.23,.984,.142,'steps')
  f.box('door',u,.337,1.051,w/n-.36,.043,.082,'rosegray')
  for t in range(1,levels):band(f,u,1.08+3.946*t,w/n-.404,2.222,3,'old','alu',.12)
 for u in lin(-w/2+.1,w/2-.1,n+1):f.box('wall',u,.216,.036,.334,.527,h-.063,wall)
 f.box('sign',0,.491,2.92,w-.097,.621,1.413,awning)
 f.box('sign',0,.613,2.828,w-.026,.926,.134,'alu')
 if sign:f.text(sign,0,.837,lettersZ,min(w-.473,1.39*len(sign)),.852,letters,'hei',.041)
 else:
  for i,u in enumerate(centers(-w/2,w/2,max(1,round(w/5.6)))):
   f.box('sign',u,.819,2.987,w/max(1,round(w/5.6))-.037,.119,1.276,r.choice(['wine','estateg','citrine','china','estate3','sky','lead']))
   f.box('sign',u,.914,3.139,w/max(1,round(w/5.6))-.18,.094,.091,'pale')
 for si in ['E','W','N']:
  q=ds[si]
  for u in centers(-q.L/2,q.L/2,round(q.L/4)):
   for j in range(levels):frontwindow(q,u,1.154+3.95*j,2.155,1.938,0,0)

def eastgate():
 with G('N05','东门 · 从秦沈道穿过家属院',(794,-205.013),p1,'参照骑行画面中的黑色铁门、门岗与蓝篷。位置按街路宽度及两侧建筑推定。','入口')as g:
  steelgate(g)
  for x in [783.201,806.491]:
   g['air'].rod((x,-213.61,5.19),(x,-199.043,5.19),.135,'lead',10)
   for y in [-213.61,-199.043]:g['air'].disc(x,y,-.08,.098,5.37,'lead',8)
  p=Frame(g,789.42,-199.649,pi)
  p.box('门岗',0,0,-.059,9.756,.342,2.7,'estate4')
  p.box('门岗',0,.214,2.689,9.77,.404,.158,'shade')
  p.box('门岗',0,.224,2.084,2.201,.153,.423,'red')
  p.text('消防通道',0,.309,2.284,1.744,.249,'white','hei',.015)
  g['分隔墩'].box(800.994,-205.129,-.052,.663,3.481,1.03,'china')
  g['分隔墩'].box(800.994,-205.129,.94,.77,3.56,.091,'white')
  g['分隔墩'].box(800.994,-205.129,.02,.641,3.724,.069,'black')
  for x in [784.94,780.511,776.234,772.791,769.14]:
   for y in [-201.451,-209.91]:
    g['分隔墩'].disc(x,y,-.069,.211,.738,'gun',8,.077)
    for z in [.117,.432]:g['分隔墩'].disc(x,y,z,.182-z*.196,.104,'yellow',8)
 with G('N06','胜利北街 · 门外沿街建筑与小店',(857.4,-207.44),p1,p3,'街区')as g:
  # A few legible street signs. All other shopfronts are anonymous.
  for a,b,n,k,flag in [(807,819,'便 民 超 市','blueStone','white'),(819.15,828,'药 房','teal','white'),(828.168,837.45,'川香肥肠面','red','white'),(837.521,846.264,'家 常 菜','wine','yellow'),(846.39,854.4,'文具图书','china','white')]:
   streetshop(g,a,b,-214.842,n,2,9.873,False,'skyawning',k,flag)
  streetshop(g,855.578,884.68,-215.462,'图文中心',2,9.57,False,'estatelite','white','wine')
  streetshop(g,884.741,911.414,-215.462,'便民服务',2,9.57,False,'estatelite','white','cinnamon')
  streetshop(g,911.516,939.543,-215.462,'',2,9.57,False,'estatelite','warm','cinnamon')
  # Vertical fins and a pale high gable above the commercial podium.
  g['body'].box(926.102,-234.52,-.131,29.153,22.49,22.816,'cool')
  g['body'].box(897.53,-222.99,8.183,83.823,8.892,14.459,'city')
  g.occupy(rect(911.523,-245.77,940.686,-225.13))
  for i in range(48):
   q=855.865+1.736*i
   g['wall'].box(q,-218.368,8.193,.371,.791,14.317,'pale')
   g['glass'].box(q,-218.557,9.11,1.741,.178,12.986,'silver')
  for z in [8.262,9.017,21.787,22.396]:
   g['wall'].box(897.377,-218.66,z,84.197,1.543,.258,'white')
  for a,b,n in [(797.284,810.774,'小 吃'),(810.878,827.433,'餐 厅'),(828,842.319,'生活服务')]:
   streetshop(g,a,b,-198.214,n,2,12.073,True,'browntile','cinnamon','creamline')
  streetshop(g,844.26,888.411,-196.419,'快 递 服 务',1,10.557,True,'estate2','greenframe','white')
  streetshop(g,891.214,921.282,-197.334,'',1,8.527,True,'estate3','sky','white')
  utility(g,911.603,-169.857,33.681,33.972,3,'estate3','estateRed')
  utility(g,825.623,-172.918,51.058,17.931,1,'estate4','tile')
  utility(g,866.54,-168.926,24.937,27.443,2,'estate3','roofblue')
  utility(g,840.528,-149.166,84.762,12.05,2,'estateg','asphalt')
  for x0,x1,yy in [(804.167,831.918,-212.712),(835.632,872.361,-213.275),(879.223,923.813,-213.087),(831.665,869.273,-200.71),(882.447,917.39,-200.827)]:
   for x in np.arange(x0,x1,.817):
    if r.random()<.838:g.obj('@bike',x,yy+r.uniform(-.22,.28),.011,r.uniform(1.217,1.556)+(pi if yy>-207 else 0),r.uniform(.909,1.044),'街边电动车')
  for x,y in [(811,-204),(818,-203.558),(829.38,-208.62),(896.291,-202.94),(916.161,-209.736),(949.161,-208.141),(933.229,-202.754)]:
   g.obj('@car',x,y,-.071,pi if y<-205 else 0,r.uniform(.946,1.046),'街边车辆')
  for x in (794.34,918.728):
   g['配景'].box(x,-199.344,.01,4.16,1.11,1.013,'teal')
   for v in [-1,0,1]:g['配景'].box(x+v*1.386,-199.39,1.022,1.358,1.212,.113,'gun')

lanes=[
 (5.618,[(575.407,-196.5),(575.448,-202.611),(578.217,-205.107),(665.047,-205.107),(713.715,-205.183),(794.624,-205.118)]),
 (8.392,[(794.506,-205.116),(817.653,-205.88),(843.882,-206.533),(894.224,-206.542),(966.721,-206.618)]),
 (4.128,[(491.364,-196.5),(491.364,-202.474),(576.173,-202.474)]),
 (4.457,[(493.273,-202.474),(413.525,-202.474),(409.493,-202.474),(267.327,-202.474),(215.421,-202.474),(109.184,-202.474),(28.163,-202.474),(-102.23,-202.474)]),
 (9.013,[(109.245,-196.5),(109.245,-240.613)]),
 (8.471,[(409.475,-196.5),(409.475,-243.254),(415.183,-256.744),(415.183,-274.514)]),
 (4.286,[(215.412,-196.5),(215.412,-202.474)]),
 (4.006,[(267.249,-196.5),(267.249,-239.061)]),
 (4.118,[(-102.958,-196.5),(-102.958,-202.785)]),(4.52,[(28.156,-196.5),(28.156,-238.224)]),
 (4.03,[(657.862,-196.5),(657.862,-205.107)]),(4.76,[(658.721,-168.877),(756.28,-168.877)]),
 (4.814,[(661.01,-205.112),(661.01,-232.109)]),(4.394,[(662.962,-205.111),(662.962,-168.869)]),
 (4.33,[(756.56,-206.217),(756.56,-141.52)]),(4.117,[(792.923,-204.86),(792.923,-141.532)]),
 (5.826,[(-87.415,-239.71),(149.98,-239.71),(269.878,-239.712),(409.468,-239.714),(448.82,-232.494),(531.763,-232.376),(606.173,-232.311),(666.24,-232.217)]),
 (4.573,[(153.714,-239.687),(153.714,-351.535)]),
 (4.096,[(270.691,-238.87),(270.691,-354.341)]),
 (3.771,[(329.112,-237.38),(329.112,-366.44)]),
 (4.479,[(-64.027,-274.715),(68.264,-274.71),(149.165,-275.244),(269.421,-275.583),(328.186,-273.569),(449.011,-273.937)]),
 (4.052,[(153.716,-306.939),(207.264,-306.939),(270.363,-301.448),(328.116,-302.055)]),
 (5.06,[(450.231,-237.188),(450.847,-368.344)]),
 (4.804,[(533.723,-231.621),(533.723,-366.011)]),
 (4.52,[(665.652,-232.188),(665.652,-369.893)]),
 (5.077,[(534.164,-256.35),(668.546,-256.35)]),
 (4.794,[(573.502,-256.35),(573.502,-366.01)]),
 (4.488,[(611.719,-256.35),(611.719,-366.253)]),
 (4.746,[(723.579,-256.193),(723.391,-367.608)]),
 (5.981,[(729.829,-326.276),(936.22,-326.276)]),
 (5.447,[(730.388,-282.271),(789.114,-282.417),(805.364,-261.341),(936.66,-258.631)]),
 (6.15,[(799.145,-205.537),(797.529,-269.162),(800.751,-363.517)]),
 (5.668,[(850.714,-225.177),(850.714,-373.125)]),
 (19.5,[(971.6,-375.14),(971.614,-137.36)])]
def marklane(g,a,b,z=-.069):
 m=g['mark']
 route=LineString([a,b])
 m.line(a,b,z,.123,.006,'oldyellow')
 for side in [-1,1]:
  l=route.offset_curve(side*2.795)
  for t in centers(0,1,max(1,round(l.length/.78))):
   p=l.interpolate(t,normalized=True)
   m.box(p.x,p.y,z+.064,.756,.184,.048,'jet' if round(t*l.length/.78-.5)%2 else 'oldyellow',faceang(a,b))
def substrate():
 global GARDENS,LOT,BARE,NEAR
 with G('N07','家属院及东门外的路网、底座',(294,-245),p1,'只延伸至家属区周围和临胜利北街的沿街界面。','场地')as g:
  slab(g,EDGE,-.552,True)
  allb=U([p for c,p in bounds if c.startswith('N')and c!='N05'])
  LOT=allb
  drive=U([strip(p,w)for w,p in lanes]).buffer(2.194,quad_segs=5).buffer(-2.194,quad_segs=5)
  for w,p in lanes:
   bad=strip(p,w).intersection(allb)
   if bad.area>.15:print('outer path',p[0],round(bad.area,2),[round(x,1)for x in bad.bounds])
  route=crisp(drive.intersection(EDGE).difference(allb.buffer(.284)))
  m=g['floor'];n=g['mark']
  m.surface(EDGE,-.156,'stonebeam',.573,'plinthSide')
  solid=EDGE.difference(route)
  BARE=route
  m.surface(solid,.001,'pav',.19,'joint')
  m.surface(route,-.072,'roadcamp',.114,'joint')
  m.surface(route.intersection(rect(577,-213.438,959,-201.787)),-.071,'roadnew')
  m.surface(route.intersection(rect(961.88,-380,982,-133)),-.064,'road',.011)
  walkstrip=crisp(route.buffer(2.117).intersection(solid).difference(allb))
  m.surface(walkstrip,.006,'rdfoot')
  linearP(m,route.boundary.intersection(EDGE.buffer(-.345)),-.11,.223,.138,'kerb')
  paving_grid(n,walkstrip.intersection(rect(559,-235,961,-146)),.008,1.169,'pavedtick',.018)
  marklane(g,(581.132,-205.107),(756.184,-205.182),-.065)
  marklane(g,(761.013,-205.182),(791.184,-205.11),-.065)
  n.line((809.648,-205.713),(844.66,-206.481),-.063,.154,.005,'oldyellow')
  n.line((844.66,-206.481),(953.007,-206.531),-.063,.154,.005,'oldyellow')
  for x in [601.491,666.153,741.221,779.136]:speedbump(n,x,-205.107,5.081,pi/2,-.068)
  n.box(971.615,-256.511,-.059,.168,235.419,.007,'oldyellow')
  for i in [-1,1]:
   n.box(971.613+9.324*i,-256.511,-.059,.127,235.412,.007,'oldwhite')
   for y in np.arange(-370.644,-142,9.343):
    n.box(971.614+4.555*i,y,-.058,.127,4.486,.007,'oldwhite')
    if r.random()<.322:g.obj('@car',971.61+7.04*i,y,-.062,-i*pi/2,r.uniform(.931,1.046),'街景')
  crosswalk(n,971.63,-220.78,18.93,0,-.043)
  pathA=union(rect(-43.32,-321.373,135,-318.231),rect(32.334,-351.23,35.835,-277.415),
   rect(123.514,-351.223,127.454,-277.181),rect(368.17,-370.117,371.942,-277.617),
   rect(330.084,-321.801,449.338,-318.737),circle(34.09,-319.51,8.9),circle(370,-320.159,8.187),
   strip(arc(370,-320.159,31.967,67)+[(401.967,-320.159)],2.084),
   strip(arc(34.09,-319.51,26.411,66)+[(60.501,-319.51)],2.036))
  m.surface(pathA.intersection(solid).difference(allb),.012,'warmstone')
  planter=crisp(roundoff(EDGE.buffer(-.64).difference(union(allb.buffer(2.864),route.buffer(2.17),pathA,rect(753,-215.12,980,-196.5),rect(663,-211.51,754,-199.281),rect(564.228,-211.46,665.868,-196.54),rect(77.718,-352.418,133.607,-281.571),rect(794,-224.72,950,-153.481))),.811),.051)
  for p in loops(planter):
   if p.area>3.23:turf(g,p,.098,r.choice(['park','grass','lawn','grass0','turf0','meadow']),p.area>16)
  GARDENS=planter;NEAR=EDGE.buffer(-.787).difference(union(allb.buffer(2.846),route.buffer(.955)))
  sh.prepare(GARDENS);sh.prepare(NEAR);sh.prepare(LOT)
  # Concrete playing area and a running path are visible in the tree cover to the north-west.
  ground=rect(80.468,-351.32,131.755,-281.723)
  m.surface(ground,.024,'hardpave',.081,'schist')
  for i in range(2):
   x=91.234+i*22.34
   m.box(x,-316.41,.023,16.71,31.534,.015,'turf1')
   n.path(rectpts(x,-316.41,14.791,28.458),.041,.078,.005,'whiteLine',True)
   n.rim(x,-316.41,.04,1.756,.081,.006,'whiteLine')
   n.line((x-7.433,-316.411),(x+7.433,-316.411),.041,.083,.005,'whiteLine')
   for t in [-1,1]:
    y=-316.41+14.942*t
    n.path(rectpts(x,y-3.231*t,5.03,5.047),.039,.072,.008,'whiteLine',True)
    n.box(x,y,.033,.14,.163,3.241,'teal')
    n.box(x,y-.38*t,3.025,1.71,.114,.908,'pale')

def details():
 with G('N08','街树、林下车辆与步道小品',(575,-213),p1,'远景配景，植物和车辆数量按构图调整。','配景')as g:
  avoid=union(rect(564.831,-212.436,582.669,-195.74),rect(752.111,-216.339,954.541,-195.481),rect(77,-352.418,133.8,-282.237))
  memory=defaultdict(list)
  def sapling(x,y,n,s,t=False):
   if not sh.contains_xy(NEAR,x,y) or sh.contains_xy(avoid,x,y):return
   i=int(x//8.);j=int(y//8.)
   dist0=4.982 if not t else 4.262
   if any((x-a)**2+(y-b)**2<dist0**2 for m in range(i-1,i+2)for v in range(j-1,j+2)for a,b in memory.get((m,v),[])):return
   scale=min(s,LOT.distance(Point(x,y))/3.6)
   if scale<.72:return
   memory[i,j].append((x,y))
   grass=sh.contains_xy(GARDENS,x,y)
   if t and not grass:turf(g,rectc(x,y,1.523,1.523),.058,'treedust')
   tree(g,x,y,.093 if grass else .05,scale,n,record=False)
  for i in [-1,1]:
   for x in np.arange(583.417,754.94,6.766):
    sapling(x,-205.11+i*4.271+r.uniform(-.178,.177),r.choice(['X01','X02','X03','X05','X13']),r.uniform(.842,1.139),True)
  tree(g,758.4,-211.527,.025,1.277,'X01',record=False)
  for x in [778.167,784.197,790.433]:
   tree(g,x,-211.738,.017,r.uniform(1.049,1.287),'X03',record=False)
  for w,ps in lanes:
   route=LineString(ps)
   for i in [-1,1]:
    line=route.offset_curve(i*(w*.5+1.489))
    for q in np.arange(3.99,line.length-2.,r.uniform(7.196,10.512)):
     p=line.interpolate(q)
     if r.random()>.813:continue
     sapling(p.x,p.y,r.choice(['X05','X03','X02','X04','X13','X06','X01','X02']),r.uniform(.8,1.22),True)
  for p in loops(GARDENS):
   if p.area<19.22:continue
   x0,y0,x1,y1=p.bounds
   for i,y in enumerate(np.arange(y0+1.361,y1-1.247,5.491)):
    for x in np.arange(x0+1.391+3.016*(i%2),x1-1.112,6.173):
     x+=r.uniform(-1.616,1.75);v=y+r.uniform(-1.82,1.221)
     if sh.contains_xy(GARDENS,x,v) and r.random()<.873:sapling(x,v,r.choice(['X02','X09','X01','X03','X06','X11','X04','X13','X05','X14','X02','X03']),r.uniform(.75,1.347))
  for x0,y0,x1,y1 in [(-69.117,-227.15,81.647,-227.15),(75.241,-247.192,225.589,-247.192),(333.718,-233.922,402.81,-233.922),(425.111,-229.295,530.217,-229.295),(633.48,-185.177,715.62,-185.177),(763.327,-265.72,874.562,-265.72),(832.393,-321.035,920.107,-321.035)]:
   for x in np.arange(x0,x1,6.316):
    if r.random()>.628:continue
    p=rectc(x,y0,4.712,2.25)
    if LOT.intersects(p)or GARDENS.intersects(p) or any(p.distance(Point(a,b))<.291 for z in memory.values()for a,b in z):continue
    g.obj('@car',x,y0,.005,pi if r.random()<.493 else 0,r.uniform(.933,.998),'林下小汽车')
  for x,y,v in [(684.211,-201.669,0),(693.517,-201.692,0),(749.114,-201.144,0),(758.366,-200.881,0),(762.641,-210.298,pi),(771.422,-210.558,pi),(623.169,-236.148,pi)]:
   p=rectc(x,y,4.788,2.32)
   if LOT.intersects(p) or any(p.distance(Point(a,b))<.32 for z in memory.values()for a,b in z):continue
   g.obj('@car',x,y,.005,v,.981,'街边汽车')
  for x,y in [(34.09,-319.51),(370,-320.159)]:
   turf(g,circle(x,y,4.671),.35,'grass0')
   for j in [-1,1]:
    bench(g,x+j*6.61,y,pi*.5*j,.014)
    tree(g,x,y+j*2,.39,.864,'X09',record=False)
  for x in np.arange(616.671,785,24.417):
   urban.lights(g,[(x,-209.696)],.003,6.161,pi*.5)
  urban.lights(g,[(959.02,y)for y in np.arange(-362.321,-140,36.414)],0,9.146,0)
  print('outer planting and cars',len(g.info['items']))
def populate():
 northern();highrises();eastgate();substrate();details()

"""Original illustration along the two west tracks. Local zero is the tip of the south cab.
Local u runs towards the north end of the train. The railhead is +1.990 m."""
from kit import *
from urban import LINKS
from bisect import bisect
palette("""
metal fastSilver=C9D2D5 fastBelt=8A9399 fastSkirt=626B71 fastChrome=E7E8E7 fastWheel=585D62 fastRoof=9DABAF
paint fastPearl=EEF2F4 fastRed=CD123B fastRed2=ED2243 fastEdge=171E27 fastRubber=1F272A
glass fastGlass=213341 fastJet=101B24 fastLight=426075
emit fastHead=FBF4CB fastTail=EB0927
""")
Z=1.990
# transverse section. Slight tumblehome, low skirt and compound crown
PROFILE=[(0,0),(.43,0),(.74,.009),(.842,.024),(.898,.049),(.943,.091),(.975,.159),(.991,.226),(.998,.284),(1.,.36),(.999,.557),(.995,.687),(.983,.765),(.964,.816),(.932,.856),(.892,.895),(.842,.926),(.767,.951),(.657,.97),(.51,.985),(.367,.994),(.2,.998),(0,1.)]
# u, half-width, bottom, crown plus roof
CAB=[(0,.129,1.177,1.273),(.066,.36,1.072,1.37),(.225,.632,.979,1.515),(.486,.845,.891,1.651),(.902,1.012,.81,1.843),(1.46,1.153,.731,2.052),(2.29,1.275,.652,2.341),(3.725,1.419,.595,2.805),(5.33,1.529,.622,3.302),(6.62,1.595,.677,3.616),(7.79,1.639,.716,3.815),(9.4,1.669,.747,3.943),(11.3,1.68,.765,4.016),(12.8,1.68,.765,4.034)]
def spline(t,pts):
 ii=min(len(pts)-2,max(bisect([p[0]for p in pts],t)-1,0))
 l,a,b,r=pts[max(0,ii-1)],pts[ii],pts[ii+1],pts[min(ii+2,len(pts)-1)]
 T=b[0]-a[0];w=min(1,max(0,(t-a[0])/T))
 def interp(k):
  u=(b[k]-l[k])/(b[0]-l[0]);v=(r[k]-a[k])/(r[0]-a[0])
  if a[k]==b[k]:return a[k]
  return a[k]+(b[k]-a[k])*w*w*(3-2*w)+T*w*(1-w)*(u*(1-w)-v*w)
 return tuple(interp(k)for k in range(1,len(pts[0])))
def lerp(x,pts):
 t=0
 while t<len(pts)-2 and pts[t+1][0]<x:t+=1
 (a,l),(b,r)=pts[t:t+2]
 return l+(r-l)*max(0,min(1,(x-a)/(b-a)))
def body(f,L,cab,idx):
 g=f.g;m=g['流线型车壳'];k=g['涂装与腰线'];w=g['动车组玻璃'];d=g['塞拉门与车号']
 lb=0 if cab else .236;ub=L-.236
 def sec(u):return spline(u,CAB) if cab and u<12.8 else CAB[-1][1:]
 def shape(u,x,y,off=0):
  a,b,c=sec(u)
  return f.p(u,x*(a+off),Z+b+(c-b)*y+off*(y-.5)*2)
 ts=[t for a,b in pairs(CAB,False)for t in lin(a[0],b[0],5)[:-1]]+[12.8,ub] if cab else [lb,ub]
 m.tube([[shape(t,x,y) for x,y in (PROFILE+[(-x,y)for x,y in PROFILE[-2:0:-1]])]for t in ts],'fastPearl')
 # narrow aligned strip along hull. End offsets avoid coplanar z-fighting
 def sidept(u,z,sg,exp):
  a,b,c=sec(u);eta=(z-b)/(c-b)
  return f.p(u,sg*(a*lerp(eta,[(y,x) for x,y in PROFILE[1:]])+exp),Z+z)
 def panel(sg,tb,key,exp=.013,mesh=k,n=2):
  for p,q in pairs(tb,False):
   nn=max(1,int(ceil(abs(q[0]-p[0])/(.203 if cab and p[0]<13. else 8.45))))
   prev=[]
   for h in lin(0,1,nn+1):
    a,b,c=[x*(1-h)+y*h for x,y in zip(p,q)]
    row=[sidept(a,z,sg,exp)for z in lin(b,c,n+1)]
    if prev:
     for j in range(n):
      vs=[prev[j],prev[j+1],row[j+1],row[j]]
      mesh.patch(vs[::sg],key)
    prev=row
 # curved roof windscreen, central red stroke and its paired split
 if cab:
  def roofpt(u,t,exp=.02):
   y=lerp(abs(t),PROFILE[11:][::-1])
   return shape(u,t,y,exp)
  def shield(ua,ub,w0,w1,skew,aft,exp,ink,mesh,mul=1):
   strips=[]
   for c in lin(-1,1,33):
    x=ua+skew*c*c;y=ub+aft*c*c
    strips.append([roofpt(x+(y-x)*a,c*(w0+(w1-w0)*a),exp)for a in lin(0,1,34)])
   for a,b in pairs(strips,False):
    for j in range(len(a)-1):mesh.patch([a[j],a[j+1],b[j+1],b[j]],ink)
  shield(1.401,8.52,.036,.207,0,.12,.016,'fastRed',k)
  shield(4.145,7.25,.617,.816,1.021,.88,.031,'fastJet',w)
  shield(4.354,7.02,.554,.77,1.082,.931,.043,'fastGlass',w)
  shield(4.248,7.225,.017,.015,.01,.01,.061,'fastEdge',k)
  for s in [-1,1]:
   f.rod('风挡雨刷',(5.04,s*.06,Z+3.239),(5.768,s*.628,Z+3.428),.019,'fastRubber')
   f.rod('风挡雨刷',(5.29,s*.564,Z+3.324),(6.21,s*.713,Z+3.536),.022,'fastRubber')
   panel(s,[(1.475,1.565,1.605),(1.813,1.505,1.735),(2.45,1.656,1.9),(3.3,1.975,2.035)],'fastJet',.02,w,4)
   panel(s,[(1.585,1.567,1.601),(1.863,1.561,1.655),(2.373,1.712,1.821),(2.991,1.902,1.957)],'fastHead'if idx==1 else'fastTail',.04,w,3)
   panel(s,[(.476,1.06,1.079),(1.102,.914,.948),(2.355,.889,.934),(3.504,.877,.916),(4.518,.75,.78)],'fastBelt',.023,k)
   panel(s,[(.742,1.254,1.27),(2.292,1.453,1.597),(4.645,1.61,2.117),(6.562,2.054,2.557),(8.197,2.571,2.759),(9.684,2.803,2.819)],'fastRed',.027,k,4)
   panel(s,[(1.293,1.296,1.317),(2.972,1.498,1.731),(5.946,1.637,1.96),(7.891,1.67,1.856),(9.987,1.724,1.789)],'fastRed',.037,k)
   panel(s,[(3.455,1.729,1.741),(5.562,1.789,2.375),(6.989,1.837,2.668),(8.439,1.845,2.756),(10.24,1.845,2.769),(ub,1.845,2.769)],'fastEdge',.032,w,4)
   panel(s,[(4.69,1.881,1.925),(5.327,1.893,2.185),(6.321,1.906,2.428),(6.426,1.921,2.41)],'fastGlass',.057,w,3)
   panel(s,[(6.607,1.935,2.49),(7.679,1.936,2.62),(8.114,1.936,2.613),(8.192,1.999,2.58)],'fastLight',.05,w,4)
   panel(s,[(2.368,1.376,1.395),(4.054,1.526,1.63),(6.482,1.614,1.722),(10.1,1.621,1.765),(ub,1.621,1.765)],'fastRed',.049,k)
   panel(s,[(5.218,.966,1.19),(8.789,.879,.988),(10.004,.787,.828),(ub,.789,.845)],'fastBelt',.018,k,2)
 # Equipment boxes and skirts
 for sg in [-1,1]:
  if not cab:
   panel(sg,[(lb,1.845,2.769),(ub,1.845,2.769)],'fastEdge',.032,w,3)
   panel(sg,[(lb,1.621,1.765),(ub,1.621,1.765)],'fastRed',.03,k)
   panel(sg,[(lb,.789,.845),(ub,.789,.845)],'fastBelt',.018)
  for x0,x1 in ([(10.12,L-5.342)]if cab else[(.226,1.19),(5.342,L-5.342),(L-1.19,ub)]):
   f.box('底部裙板',(x0+x1)*.5,sg*1.331,Z+.334,x1-x0,.348,.746,'fastBelt')
   for a,b in pairs(lin(x0,x1,max(2,ceil((x1-x0)/1.328))+1),False):
    f.box('底部裙板',(a+b)/2,sg*1.506,Z+.429,b-a-.024,.051,.433,'fastSilver')
  for j in range(5):
   f.box('底部裙板',L-6.63,sg*1.534,Z+.503+j*.045,.904,.015,.024,'fastSkirt')
  # Flush doors, number displays, oval lights and seat windows
  for u in ([11.301,ub-1.563] if cab else [lb+1.51,ub-1.51]):
   panel(sg,[(u-.542,1.162,3.335),(u+.542,1.162,3.335)],'fastEdge',.06,d,12)
   for a,b in [(1.211,1.594),(1.599,1.781),(1.782,1.84),(1.846,2.771),(2.773,3.275)]:
    panel(sg,[(u-.494,a,b),(u+.494,a,b)],'fastPearl' if a in (1.211,1.782,2.773)else'fastEdge'if a>1.8 else'fastRed',.073,d,4)
   for width,delta,ink,off in [(.286,.0,'fastRubber',.092),(.23,-.029,'fastLight',.106)]:
    panel(sg,[(u+width*t,2.391-sqrt(1-t*t)*width-delta,2.686+sqrt(1-t*t)*width+delta)for t in lin(-1,1,16)],ink,off,w,8)
   f.box('塞拉门与车号',u,sg*1.655,Z+1.064,1.169,.21,.068,'fastBelt')
   f.box('塞拉门与车号',u+(-1 if u>L*.6 else 1),sg*1.629,Z+2.91,.734,.085,.181,'fastJet')
   f.off(u+(-1 if u>L*.6 else 1),sg*1.69,pi if sg<0 else 0).text('%02d'%idx,0,0,Z+3.008,.175,.104,'lamp','hei',.018)
  for u in centers(13.551 if cab else 3.39,L-3.342,6 if cab else 11):
   for wi,hh,dd,ink in [(.729,.351,.049,'fastRubber'),(.674,.307,.069,'fastGlass' if int(u)%3 else 'fastLight')]:
    panel(sg,[(u-wi,2.295-hh+.105,2.295+hh-.105),(u-wi+.101,2.295-hh,2.295+hh),(u+wi-.101,2.295-hh,2.295+hh),(u+wi,2.295-hh+.105,2.295+hh-.105)],ink,dd,w)
  if cab:
   f.off(15.001,sg*1.678,0 if sg>0 else pi).text('复 兴 号',0,0,Z+3.051,2.042,.368,'fastJet','kai',.078)
   f.off(9.05,sg*1.693,0 if sg>0 else pi).text('CR400AF',0,0,Z+1.383,1.113,.156,'fastEdge','hei',.026)
 f.box('底部裙板',L*.5+(.7 if cab else 0),0,Z+.379,L-(10.243 if cab else 2.311),2.598,.534,'fastSkirt')
 for center in ([7.481,L-3.33]if cab else [3.33,L-3.33]):bogie(f,center)
 for center in ([17.224] if cab else [6.41,18.59]):
  if idx in (3,6)and center>12:continue
  f.box('车顶通风',center,0,Z+3.958,5.232,2.066,.134,'fastSilver')
  for t in [-1,1]:
   f.disc('车顶通风',center+1.184*t,0,Z+4.091,.543,.036,'fastBelt',24)
   f.disc('车顶通风',center+1.184*t,0,Z+4.126,.459,.009,'fastWheel',24)
   for y in lin(-.336,.336,7):
    f.box('车顶通风',center+1.184*t,y,Z+4.136,2*sqrt(.211-y*y),.036,.017,'fastChrome')
  for t in lin(-.36,.36,6):f.box('车顶通风',center+t,0,Z+4.092,.063,1.737,.026,'fastBelt')
 if idx in (3,6):pantograph(f.off(18.591,0,0 if idx==3 else pi),idx==3)

def bogie(f,u):
 f.box('轮对与转向架',u,0,Z+.657,3.357,2.026,.479,'fastRubber')
 for sg in [-1,1]:
  f.box('轮对与转向架',u,sg*1.082,Z+.374,2.736,.331,.237,'fastWheel')
  for x in [u-1.244,u+1.244]:
   if sg==1:f.rod('轮对与转向架',(x,-1.154,Z+.443),(x,1.154,Z+.443),.128,'fastWheel')
   for y,z,r,ink in [(.665,.805,.445,'fastSkirt'),(.651,.684,.47,'fastWheel'),(.808,.84,.316,'fastEdge'),(.839,.861,.242,'fastSkirt'),(1.161,1.291,.227,'fastSilver'),(1.29,1.323,.167,'fastWheel')]:
    f.rod('轮对与转向架',(x,y*sg,Z+.446),(x,z*sg,Z+.446),r,ink,24)
   for v in range(5):
    f.rod('轮对与转向架',(x,sg*1.322,Z+.445),(x+cos(v*TAU/5)*.126,sg*1.344,Z+.445+sin(v*TAU/5)*.125),.027,'fastSilver',6)
  for t in [-.493,.493]:
   for z in lin(.571,.983,6):f.disc('轮对与转向架',u+t,1.047*sg,Z+z,.165,.053,'fastBelt',10)
def pantograph(f,raised=True):
 k='受电弓与绝缘子'
 f.box(k,0,0,Z+3.943,5.451,2.235,.177,'fastBelt')
 for t in [-.762,.762]:
  for x in [-1.274,1.274]:
   for z in lin(4.112,4.341,5):f.disc(k,x,t,Z+z,.122,.043,'fastRubber',10)
  f.box(k,.0,t,Z+4.369,3.341,.089,.073,'fastSkirt')
 for x in [-1.112,1.112]:f.box(k,x,0,Z+4.373,.153,1.665,.076,'fastSkirt')
 lift=1 if raised else .16
 elbow=(1.183,0,Z+4.47+.466*lift);bar=(-1.082,0,Z+4.48+.786*lift)
 f.rod(k,(-1.211,0,Z+4.42),elbow,.076,'fastRed')
 for sign in [-1,1]:
  f.rod(k,plus(elbow,(0,.072*sign,0)),plus(bar,(0,sign*.524,0)),.036,'fastEdge')
  f.rod(k,(-1.234,sign*.322,Z+4.433),plus(elbow,(0,sign*.162,-.131)),.026,'fastEdge')
  f.rod(k,plus(bar,(-.207,sign*.493,.077)),plus(bar,(.207,sign*.493,.077)),.048,'fastSkirt')
  f.box(k,bar[0]+sign*.188,0,bar[2]+.101,.088,1.438,.049,'fastRubber')
  for sig in [-1,1]:
   f.rod(k,(bar[0]+sign*.188,sig*.717,bar[2]+.127),(bar[0]+sign*.188,sig*.975,bar[2]-.084),.023,'fastWheel')
 f.rod(k,plus(bar,(0,-.533,0)),plus(bar,(0,.533,0)),.043,'fastRed')
def express():
 a,b=LINKS[0];u=unit(sub(b,a));nose=walk(a,u,(175-a[1])/u[1])
 with G('L08','京广高铁 · 八辆编组动车组',(*nose,Z),'西区原作的无砟轨道，CR400AF 车型公开外形照片与参考尺寸','铁路场景配景，车次和运行时刻均为艺术设计。车头向南，局部坐标原点位于前端轨面。','配景')as g:
  f=Frame(g,*nose,faceang(a,b)+pi)
  body(f,27.525,True,1)
  for i in range(6):body(f.off(27.525+i*25),25.,False,i+2)
  body(f.off(205.05,0,pi),27.525,True,8)
  for x in lin(27.525,177.525,7):
   f.box('车端风挡',x,0,Z+.82,.513,3.126,3.044,'fastRubber')
   for tx in lin(-.214,.214,7):
    for y in (-1.561,1.561):f.box('车端风挡',x+tx,y,Z+.858,.046,.117,2.855,'fastSkirt')
    f.box('车端风挡',x+tx,0,Z+3.832,.046,3.111,.087,'fastSkirt')

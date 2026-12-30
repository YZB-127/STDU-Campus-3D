"""The residential strip along Dongyun Road and optional background to the eastern entrance."""
from gardenkit import *
import siteplan as T
palette("""
stucco estate=CDC6B3 estate2=DDC49C estate3=DDB9A6 estater=AD6F5D estate4=C0B8AD estate5=BFAE93 estateg=9AADA8
roof estateRoof=676563 estateRed=A65042 ridgeRed=BD6C5B estateB=8293A0
metal railgrey=858582 estatePipe=BE8A7C
""")
nr=Random(701)
def frontwindow(f,u,z,w,h=1.62,v=0,detail=1,c=None):
 f.box('glass',u,v+.052,z,w,.111,h,c or nr.choice(['window','curtain','glassD','glassG','glassE','curtain2','glassC']))
 f.box('frame',u,v+.138,z,w*.038,.105,h,'alu')
 f.box('frame',u,v+.118,z-.101,w+.22,.314,.094,'stone')
 if detail:
  f.box('frame',u,v+.141,z+h*.734,w,.08,.052,'alu')
  for x in [-.5,.5]:f.box('frame',u+w*x,v+.085,z-.012,.058,.157,h+.024,'alu')
def housing(g,x1,x2,y,floors=6,k='estate',d=12.3,hip=False,detail=1,a=0,units=None):
 w=x2-x1
 f=Frame(g,(x1+x2)/2,y,a)
 num=units or max(1,round(w/14.8))
 H=2.918 if not hip else 3.019
 h=floors*H+.621
 ds=courtyard(f,w,d,-.041,h+.041,k)
 f.box('wall',0,0,-.012,w+.221,d+.212,1.049,'block')
 f.box('wall',0,0,1.019,w+.258,d+.249,.146,'cap')
 f.box('wall',0,0,h-.754,w+.261,d+.265,.268,'cap')
 if hip:roof_hip(f,w,d,h,2.545,'estateRed',.384,'ridgeRed',False)
 else:roof_flat(f,w,d,h,'estateRoof' if k!='estateg'else'tile3','shade',.592,.27,False)
 step=w/num
 for i,u in enumerate(centers(-w/2,w/2,num)):
  q=ds['S'].off(u,0);p=ds['N'].off(-u,0)
  color=nr.choice(['oldbrick','estate3','estate2','estate','estater','estate4']) if not hip else 'estater'
  p.box('wall',0,.211,.162,2.897,.571,h-.158,color)
  p.box('wall',0,.287,h-.107,3.27,.765,.371,'cap')
  p.box('door',0,.526,.007,1.931,.31,2.326,'gun')
  p.box('door',0,1.021,2.561,3.182,2.154,.214,'stone')
  p.box('door',0,.56,.011,2.681,1.801,.122,'steps')
  for u0 in [-1,1]:
   p.box('door',u0*.466,.699,.516,.822,.078,1.689,'glassD')
  p.footprint(0,.935,3.24,2.123)
  for t in range(floors-1):frontwindow(p,0,2.924+t*H,1.416,1.95,.503,0)
  if not hip:
   f.box('plant',u,-d*.372,h+.08,3.531,3.03,1.548,k)
   f.box('plant',u,-d*.372,h+1.616,3.868,3.362,.173,'shade')
   for side in [-1,1]:
    f.box('plant',u+side*step*.358,0,h+.026,.817,.642,1.11,'jamb')
    f.box('plant',u+side*step*.358,0,h+1.136,1.018,.833,.104,'stone')
   if detail and nr.random()<.86:
    for t in [-.275,0,.275]:
     p0=f.off(u+step*t,2.738)
     p0.box('plant',0,0,h+.188,1.733,1.928,.332,'slate')
     p0.box('plant',0,0,h+.526,1.654,1.833,.042,'pv2')
     p0.rod('plant',(-.91,-.934,h+.77),(.91,-.934,h+.77),.205,'alu',8)
  for side in [-1,1]:
   vx=step*side*(.346 if i%3!=1 else .17)
   sx=step*side*(.142 if i%3!=1 else .361)
   ww=min(3.622,step*.228)
   q.box('wall',vx,.636,.392,ww,1.474,h-.739,color)
   q.footprint(vx,.64,ww,1.451)
   q.box('roof',vx,.742,h-.376,ww+.272,1.748,.236,'cap')
   if detail:
    q.disc('air',vx-side*(ww*.5+.131),.17,.086,.069,h-.154,'alu',7)
    q.disc('air',step*.475*side,.118,.16,.061,h-.376,'lead',7)
   for j in range(floors):
    z=.544+j*H
    frontwindow(q,sx,z+.904,step*.135,1.569,0,detail)
    frontwindow(p,step*side*.221,z+.956,step*.118,1.48,0,detail)
    frontwindow(p,step*side*.389,z+1.111,step*.103,1.328,0,0)
    # Projecting glazed, partly screened balconies with different post-installation glazing.
    q.box('wall',vx,.715,z+.006,ww+.168,1.76,.126,'pale')
    q.box('glass',vx,.751,z+.927,ww+.061,1.331,1.594,nr.choice(['glassD','glassH','glassE','glassG','curtain','glassF']))
    q.box('frame',vx,1.431,z+.818,ww+.158,.26,.102,'cap')
    for r in lin(-.462,.462,4 if detail else 3):
     q.box('frame',vx+ww*r,1.458,z+.906,.067,.103,1.651,'alu')
    if detail:
     q.box('frame',vx,1.466,z+2.086,ww+.08,.077,.068,'alu')
     if nr.random()<.56:ac(q,sx-side*step*.081,z+.213,-side,tiny=True)
     if nr.random()<.274:ac(p,step*.391*side,z+.332,tiny=True)
 for direction in ['W','E']:
  q=ds[direction]
  for j in range(floors):
   frontwindow(q,.31,j*H+1.631,1.416,1.41,0,detail)
   if k in ('estate2','estate4','estateg'):frontwindow(q,-d*.214,j*H+1.631,1.233,1.42,0,detail)
   q.box('wall',0,0,.509+j*H,d+.238,.212,.118,'sand' if not hip else 'warm')
def utility(g,x,y,w,d,levels=1,wall='beige',top='tile2',a=0,shop=False):
 h=3.418*levels+.193
 f=Frame(g,x,y,a)
 ds=courtyard(f,w,d,-.042,h+.042,wall)
 roof_flat(f,w,d,h,top,'stone',.366,.221,False)
 f.box('wall',0,0,0,w+.192,d+.191,.427,'schist')
 n=max(1,round(w/3.73))
 for si in 'SN':
  p=ds[si]
  for i,u in enumerate(centers(-w/2,w/2,n)):
   for j in range(levels):
    if si=='S' and j==0 and (i==n//2 or shop):
     band(p,u,.126,w/n*.851,2.241,3,'old','inox')
     p.box('door',u,.45,2.528,w/n,.976,.157,'lead')
     if shop:p.box('sign',u,.089,2.658,w/n-.03,.375,.846,nr.choice(['wine','beige','school','faceRed','white','guard']))
    else:frontwindow(p,u,.953+j*3.418,w/n*.619,1.679)
 for si in 'WE':
  p=ds[si]
  for j in range(levels):frontwindow(p,0,1.162+j*3.418,min(1.944,d*.456),1.633)
def families():
 src='北沿屋顶投影、校园全景及骑行 07′48″'
 note='与学校相邻的教工生活环境。楼高、窗格、阳台构造按街景推估。'
 with G('M01','西北教工住宅 · 两列',(-39,-168),src,note,'街区')as g:
  housing(g,-88.34,11.18,-184.11,6,'estate4',14.44,units=7)
  housing(g,-86.66,11.15,-151.62,6,'estate',13.67,units=7)
  utility(g,37.1,-153.97,12.537,14.18,1,'warm','roofblue')
 with G('M02','冬韵路北 · 住宅群',(305,-169),src,note,'街区')as g:
  for a,b,s,k in [(220.323,261.348,-151.958,'estate3'),(221.491,261.111,-184.372,'estate4'),(271.525,332.727,-152.229,'estate'),(338.563,398.621,-152.746,'estate'),(271.511,344.025,-184.162,'estate2'),(350.491,397.87,-184.021,'estate5')]:
   housing(g,a,b,s,6 if a>262 else 5,k,d=13.68)
 with G('M03','西康道东侧低层院落',(453,-155),src,'卫星图辨识的低层建筑和小院，暂不标具体用途。','街区')as g:
  utility(g,429.663,-146.251,21.719,10.502,3,'estate3','tile3')
  utility(g,468.94,-146.331,22.283,10.515,3,'estate','tile3')
  utility(g,459.351,-181.884,34.661,14.021,2,'sand','lightroof')
  utility(g,427.568,-182.237,17.419,14.413,2,'estate4','felt')
 with G('M04','秦沈道旁住宅与小店',(578.39,-168.696),src,note,'街区')as g:
  housing(g,500.54,560.31,-152.226,6,'estateg',14.611)
  housing(g,500.416,560.426,-184.391,6,'estater',13.775)
  housing(g,588.78,652.997,-153.59,6,'estate3',13.604)
  housing(g,588.112,652.122,-184.524,6,'estate',13.768)
  utility(g,584.014,-150.815,24.825,7.134,1,'peach','asphalt',pi/2,True)
  p=Frame(g,580.447,-150.815,pi/2)
  p.box('extra',-10.677,.254,2.671,3.424,.088,.813,'wine')
  p.text('便民服务',-10.677,.313,3.091,2.961,.486,'white','hei',.036)
  p.box('extra',-7.732,.491,.032,1.433,.947,2.273,'spring')
  p.box('extra',-7.732,.954,.301,1.237,.074,1.839,'white')
  # Pipe bridge and timber clad refuse station by the last bend.
  p=Frame(g,580.3,-178.83,pi/2)
  for i,c in enumerate(['china','greenframe','faceRed','gun','tealpaint','china']):
   x=(i-2.5)*1.471
   p.box('extra',x,.165,.112,1.074,.824,1.231,c)
   p.box('extra',x,.156,1.327,1.129,.881,.128,c)
   p.box('extra',x,.611,.56,.484,.079,.443,'white')
  p.box('extra',0,-.318,.005,9.37,.132,2.737,'sage')
  p.box('extra',0,.093,2.704,9.691,2.291,.142,'lead')
  g.occupy(rectc(580.3,-178.83,2.32,9.77))
  for x in (580.2,581.02):
   g['air'].rod((x,-196.5,4.912),(x,-136.8,4.912),.263,'inox',11)
   for y in [-194,-171.8,-165.31,-155.197,-138.061]:
    g['air'].disc(x,y,.025,.095,4.894,'rust',8)
    g['air'].box(x,y,4.429,1.166,.243,.244,'lead')
  g['mark'].line((574.613,-138.36),(575.408,-196.498),-.067,.136,.004,'oldyellow')
  speedbump(g['mark'],575.24,-190.71,5.02)

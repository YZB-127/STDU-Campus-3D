"""Outdoor sports courts. Reusable cast & cantilevered backboards in metre scale."""
import siteplan as T
from siteplan import *
palette("""
paint asphaltblue=2D61B2 asphaltdeep=23579F redEPDM=C04338 greenEPDM=167F68 safeyellow=E9C229 backRim=CE4124 courtborder=AF433E
metal courtframe=23605A padded=252C3B basketpaint=473045
glass goalboard=97B6BA
""")
def chain(f,L,h,z=.08,pitch=.166):
 g=f.g;t=g['围网']
 for x in lin(-L/2,L/2,ceil(L/2.9)+1):
  t.disc(*f.at(x),z,.048,h+.039,'courtframe',8)
  t.disc(*f.at(x),z-.034,.128,.16,'granite',8)
 for v in [h,.078]:f.box('围网',0,0,z+v-.025,L,.061,.045,'courtframe')
 # interlacing wire, each slanted span ends exactly at a rail
 for d in [-1,1]:
  for e in np.arange(-L/2-h+.09,L/2,pitch):
   a=max(-L/2,e);b=min(e+h-.11,L/2)
   if b-a<.048:continue
   j,k=f.p(d*a,0,z+.082+a-e),f.p(d*b,0,z+.082+b-e)
   t.rod(j,k,.0091,'courtframe',4)
def goalpost(f,both=False):
 # f.v faces inward onto the court, under the basket.
 arm=f.g['篮架及球网']
 def bx(u,v,z,w,d,h,c):f.box('篮架及球网',u,v,z,w,d,h,c)
 def rod(a,b,d,c):arm.rod(f.p(*a),f.p(*b),d,c,7)
 if both:
  bx(0,0,.036,.266,.268,4.02,'padded')
  bx(0,0,.038,.338,.366,.208,'iron')
 else:
  bx(0,-.865,.046,1.029,1.66,.519,'padded')
  bx(0,-.866,.564,.88,1.488,.23,'basketpaint')
  rod((0,-.913,.584),(0,-.207,3.315),.153,'padded')
  for i in [-1,1]:rod((i*.309,-1.419,.64),(i*.087,-.364,2.824),.066,'padded')
  bx(0,-.02,.836,.485,.35,1.28,'basketpaint')
 for sign in ([1,-1] if both else [1]):
  c=1.327*sign
  bx(0,sign*.542,3.207,.171,1.829,.177,'padded')
  for i in (-1,1):
   rod((0,-.32*sign,3.325),(.782*i,c,4.025),.047,'padded')
   bx(i*.899,c,2.982,.047,.092,1.067,'alu')
   bx(i*.288,c+.024*sign,3.127,.036,.059,.407,'whitePaint')
  for z in [2.999,4.026]:bx(0,c,z,1.827,.058,.049,'alu')
  for z in [3.129,3.514]:bx(0,c+.037*sign,z,.597,.046,.034,'whitePaint')
  bx(0,c,3.011,1.786,.037,1.021,'goalboard')
  bx(0,c+.104*sign,3.105,.148,.17,.075,'backRim')
  x,y=f.at(0,c+.437*sign)
  arm.rim(x,y,3.108,.242,.026,.023,'backRim',22)
  for j in range(10):
   th=TAU*j/10.
   for k in (-1,1):
    arm.rod((x+.235*cos(th),y+.235*sin(th),3.113),(x+.146*cos(th+.426*k),y+.146*sin(th+.426*k),2.726),.005,'creamline',4)
  arm.rim(x,y,2.93,.17,.011,.009,'creamline',14)
  arm.rim(x,y,2.73,.14,.011,.009,'backRim',14)
def paintcourt(f,total=28,wd=15,c='asphaltblue',post=True):
 n=f.g['标线、三分线与禁区']
 f.box('地胶',0,0,.03,wd,total,.018,c)
 for u in (-wd/2,wd/2):f.box('标线、三分线与禁区',u,0,.049,.073,total,.003,'whiteLine')
 f.box('标线、三分线与禁区',0,0,.049,wd,.077,.005,'whiteLine')
 n.rim(f.x,f.y,.052,1.797,.071,.004,'whiteLine',36)
 for d in [1,-1]:
  q=f.off(0,-d*total*.5,0 if d==1 else pi)
  q.box('地胶',0,2.882,.047,4.913,5.766,.006,'redEPDM')
  for t in [-1,1]:
   q.box('地胶',2.436*t,2.883,.049,.36,5.76,.007,'safeyellow')
   q.box('地胶',6.75*t,.78,.052,.072,1.56,.004,'whiteLine')
  q.box('地胶',0,5.763,.053,4.923,.068,.004,'whiteLine')
  q.box('地胶',0,0,.055,wd,.077,.004,'whiteLine')
  n.rim(*q.at(0,5.767),.057,1.787,.068,.004,'courtline',36)
  n.path([q.at(x,y)for x,y in arc(0,1.561,6.752,38,0,pi,False)],.055,.068,.0035,'whiteLine')
  n.path([q.at(x,y)for x,y in arc(0,1.561,1.234,18,0,pi,False)],.057,.077,.004,'courtline')
  if post:goalpost(q.off(0,-.157))

def badminton(f):
 g=f.g
 f.box('地胶',0,0,.035,6.1,13.4,.012,'greenEPDM')
 for u in [-3.03,-2.591,0,2.591,3.03]:
  if u==0:
   for j in [-1,1]:f.box('mark',u,j*4.319,.048,.049,4.74,.006,'whiteLine')
  else:f.box('mark',u,0,.048,.049,13.4,.006,'whiteLine')
 for v in (-6.69,-5.911,-1.98,1.98,5.911,6.69):f.box('mark',0,v,.048,6.114,.046,.006,'whiteLine')
 for u in [-3.361,3.361]:
  f.disc('rails',u,0,.048,.042,1.583,'china',9)
  f.disc('rails',u,0,.048,.165,.091,'navy',9)
 for u in lin(-3.32,3.32,63):f.box('球网',u,0,.875,.008,.008,.736,'gun')
 for z in lin(.898,1.59,8):f.box('球网',0,0,z,6.706,.008,.008,'gun')
 for z in [.857,1.586]:f.box('球网',0,0,z,6.717,.032,.044,'white')
def play():
 for j,(n,x,y) in enumerate([('基础教学大楼西北篮球场',280,-22.86),('春晖楼北篮球场',550.3,120.39),('综合餐厅西侧篮球场',593.72,117.74),('八零广场东羽毛球场',551.68,-14.1)]):
  with G('J0'+str(2+j),n,(x,y),'校方全景 48、52、53｜卫星图与骑行 07′14″','球场数量与布局依影像还原，细节尺寸按常用规格适配。','运动') as g:
   area=COURTS[j];g.occupy(area)
   g['地胶'].surface(area,.032,'redEPDM',.043,'courtborder')
   if j<2:
    for i,v in enumerate([-10.185,10.185]if j==0 else [-18.284,0,18.284]):
     paintcourt(Frame(g,x,y+v,pi/2),c='asphaltblue' if i%2 else 'asphaltdeep')
   elif j==2:
    for i in [-1,1]:
     paintcourt(Frame(g,x,y+i*13.79),25.838,14.84,'greenEPDM',False)
     goalpost(Frame(g,x,y+26.88*i,pi if i==1 else 0))
    goalpost(Frame(g,x,y),True)
   else:
    for i in [-13.137,-4.379,4.379,13.137]:badminton(Frame(g,x+i,y))
   if j==3:
    for a,b in [((533.648,-24.576),(569.534,-24.576)),((533.648,-3.635),(549.565,-3.635)),((553.651,-3.635),(569.534,-3.635)),((533.648,-3.635),(533.648,-24.576)),((569.534,-3.635),(569.534,-24.576))]:
     f=edge(g,a,b);chain(f,f.L,3.133)
   elif j==1:
    for v0,v1 in [(93.05,115.372),(118.65,147.39)]:fence(Frame(g,530.361,(v0+v1)*.5,pi/2),0,0,.017,v1-v0,1.94,'greenframe',2.2,.144)
   elif j==0:
    for a,b in [((263.451,-42.84),(263.451,-4.017)),((297.08,-42.84),(297.08,-25.416)),((297.08,-20.767),(297.08,-4.017))]:
     f=edge(g,a,b);chain(f,f.L,3.681)
   if j==2:
    for v in lin(92,144,14):
     g['rails'].disc(583.548,v,.003,.093,.624,'gun',10)
     for z in [.235,.445]:g['rails'].disc(583.548,v,z,.094,.079,'oldyellow',10)

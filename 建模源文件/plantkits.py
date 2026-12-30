"""Seeded, meter-scale, reusable trees. Organic branches with faceted leaf clusters and sprays.
Only 14 data-linked tree prototypes are stored irrespective of the number of plantings.
"""
from gardenkit import *
palette("""
leaf plane1=486435 plane2=617C41 plane3=7A934D plane4=95AA58 plane5=B79F3F
leaf ash1=41643A ash2=5C804D ash3=79954D ash4=93A454 ash5=AFB86B
leaf gingko1=8E782F gingko2=B59C32 gingko3=CEA934 gingko4=E3B539 gingko5=F0C648
leaf gold1=997535 gold2=C48432 gold3=D49636 gold4=EEAB41 gold5=F4CA5A
leaf oak1=805331 oak2=995A2F oak3=BF723A oak4=CC8B3B oak5=E9AA53
leaf cedar1=254538 cedar2=32573F cedar3=476F50 cedar4=60805B cedar5=708B62
leaf cedarB1=2A503A cedarB2=326044 cedarB3=42704B cedarB4=597F52 cedarB5=6C915D
leaf priv1=364F2C priv2=4E7139 priv3=6F9042 priv4=88A347 priv5=B7BD62
leaf willow1=536C33 willow2=69803E willow3=81964E willow4=9DA556 willow5=A0B763
leaf fir1=274430 fir2=35583A fir3=496E43 fir4=65884D fir5=86A558
""")
def color(family,n):return family+str(max(1,min(5,n)))
def ray(p,r,th,dh):return (p[0]+r*cos(th),p[1]+r*sin(th),p[2]+dh)
from spray import tuft as leafy
crownpoints=[]
def tuft(m,r,p,rad,coat,n,l,d):
 crownpoints.append((p,rad,coat))
 leafy(m,r,p,rad,coat,n,l,d)
def proxy(g,kind,coat,i,white):
 # Canopy hulls follow the same clustered branches as the individually modelled leaves.
 ar=Random(i+13017);m=g['视口简模']
 slim=kind==4;fir=kind in (3,4)
 base=4.21 if kind==1 else 2.875 if not fir else 1.393
 m.rod((0,0,-.053),(0,0,1.432),.273 if not fir else .201,'paleTrunk'if white else 'bark1',8,.193 if not fir else .154)
 m.rod((0,0,1.424),(0,0,base+.52),.192,'bark2',7,.137)
 if kind in (1,3,4):m.rod((0,0,base),(0,0,6.2 if slim else 10.21),.151,'bark2',7,.021)
 for j,(p,rad,family)in enumerate(crownpoints):
  x,y,z=p;rx,ry,rz=rad
  if fir and j%2==0:continue
  if (not fir and j%6==0)or fir and j%4==1:
   start=(0,0,max(base,p[2]-.921)if fir else base)
   mid=(x*.536,y*.49,start[2]+.33*(z-start[2]))
   m.rod(start,mid,.078 if fir else .119,'bark2',5,.068)
   m.rod(mid,(x,y,z),.066,'bark1',4,.019)
  k=ar.choice([2,3,3,4]) if z<7 else ar.choice([3,3,4,4,5])
  m.ball(x,y,z,rx*1.047,ry*1.073,rz*1.016,color(family,k),6 if not fir else 5,3,.141)
  if kind==5:
   az=atan2(y,x);end=max(1.373,z-ar.uniform(2.71,5.03))
   for a in [-.383,-.257,-.132,.123,.291,.456]:
    dx=cos(az+a);dy=sin(az+a);w=ar.uniform(.142,.361)
    x0=x+.312*dx;y0=y+.312*dy
    m.patch([(x0+w*dy,y0-w*dx,z+.085),(x0-w*dy,y0+w*dx,z-.084),(x0+.681*dx-.562*w*dy,y0+.681*dy+.562*w*dx,end),(x0+.71*dx+.33*w*dy,y0+.71*dy-.33*w*dx,end-.135)],color(family,ar.choice([2,3,3,4])))
 if i==11:np.frombuffer(m.v,'f')[:]*=.564
def trunk(m,r,h,rad,white=True,n=11):
 p0=(0,0,-.11);points=[p0,(0,0,.326),(.023,-.006,1.38),(.023,-.007,1.51),(r.uniform(-.12,.12),r.uniform(-.12,.12),h)]
 for j,(a,b) in enumerate(pairs(points,False)):
  m.rod(a,b,rad*[1.426,1.13,1.,1.005][j],'paleTrunk' if j<2 and white else 'bark2' if j!=2 else 'bark1',n,rad*[1.13,1.,1.,.732][j])
 for i in range(6):
  a=i*TAU/6+r.uniform(-.46,.46)
  m.rod((0,0,.234),ray((0,0,.445),r.uniform(1.827,2.871)*rad,a,-.476),rad*.656,'bark1' if not white else'paleTrunk',6,rad*.135)
 return points[-1]
def broadleaf(m,r,coat,kind=0,white=True):
 d=r.uniform
 K=kind;top=d(9.21,10.33)if K!=1 else d(11.25,11.85)
 base=trunk(m,r,d(2.531,3.616)if K!=1 else 4.58,d(.171,.261),white)
 if K==1:
  m.rod(base,(.02,.07,top-1.29),.156,'bark2',8,.038)
  m.rod(base,(-.14,.118,top-2.213),.086,'bark2',7,.026)
 count=10 if K!=1 else 11
 start=d(0,TAU)
 for i in range(count):
  t=i/(count-1);az=i*2.3999632+start+d(-.285,.285)
  R=(d(2.71,3.51) if K!=1 else d(1.771,2.252))*((1-t*t)**.44 if i<count-1 else .148)
  if K==2:R*=.826
  h=top-1.08-(1-t)*d(2.66,3.65)
  anchor=base if K!=1 else (0,0,base[2]+3.41*t)
  p1=ray(anchor,R*.311,az+d(-.442,.42),(h-anchor[2])*.414)
  p2=ray(p1,R*.334,az+d(-.4,.446),(h-p1[2])*.46)
  p3=ray(p2,R*.366,az,h-p2[2])
  m.rod(anchor,p1,.104,'bark1',7,.083);m.rod(p1,p2,.085,'bark2',7,.057)
  m.rod(p2,p3,.062,'bark1',6,.028)
  for j,q in enumerate([p1,p2,p3,p2]):
   ta=az+[-1.343,1.084,.148,-.597][j]+d(-.369,.37)
   end=ray(q,d(.587,1.076)if K!=1 else d(.27,.67),ta,1.132 if j==3 else d(-.086,1.191))
   elbow=ray(mean(q,end),d(.037,.221),ta+1.187,-.151)
   m.rod(q,elbow,.042,'bark1',6,.023)
   m.rod(elbow,end,.027,'bark2',5,.014)
   rr=d(.717,1.414)if K==0 else d(.877,1.247) if K==2 else d(.599,.941)
   z1=d(.832,1.272)*rr if K!=1 else d(1.072,1.632)
   tuft(m,r,end,(rr,d(.754,1.242)*rr,z1),coat,8,4,42 if K==0 else 33)
   if j%2:
    small=ray(end,rr*.79,ta,d(-.693,.386))
    m.rod(elbow,small,.018,'bark1',5,.009)
    tuft(m,r,small,(rr*.526,rr*.501,rr*.591),coat,6,3,17)

def cedar(m,r,coat='cedar',slim=False):
 d=r.uniform;h=d(10.43,12.06) if not slim else 6.871
 trunk(m,r,1.41,.176 if not slim else .11,False)
 m.rod((0,0,1.32),(0,0,h),.144,'trunk',9,.017)
 for j in range(13):
  t=j/13;z=(1.179 if not slim else .66)+t*(h-(1.179 if not slim else .66))
  count=(7 if j<8 else 5) if not slim else 4
  rr=((1-t)**.764)*(1.36 if slim else 3.357)
  for i in range(count):
   a=TAU*(i+j*.35+d(-.14,.14))/count
   R=rr*d(.788,1.269);base=(0,0,z+d(-.216,.216));tip=ray(base,R,a,d(.18,.387)if slim else d(-.91,.064))
   middle=ray(base,R*.531,a+d(-.149,.135),d(-.433,-.163)if not slim else .023)
   m.rod(base,middle,.044,'trunk',5,.023);m.rod(middle,tip,.023,'trunk',5,.007)
   for p0,sig in [(middle,1),(tip,-1)]:
    size=d(.458,.774)*(rr*.267+.681)
    rq=ray(p0,size*.252,a+sig*1.441,.08)
    if slim:tuft(m,r,rq,(size*.731,size*.723,size*.885),coat,6,3,8)
    else:tuft(m,r,rq,(size,size,size*.464),coat,7,3,13)
    for t0 in (.5,1.09):
     v=ray(p0,size*t0,a+sig*.97,-.142)
     a1=ray(v,size*.215,a+sig*2.474,-.032);a2=ray(v,size*.215,a-sig*1.416,-.067)
     m.patch([p0,a1,a2],color(coat,r.choice([2,3,4,4])))
     m.patch([a1,ray(v,size*.418,a+sig*.748,.09),a2],color(coat,r.choice([3,4,5])))
 tuft(m,r,(.039,.048,h-.336),(.321,.334,.719),coat,7,4,19)
def willow(m,r):
 d=r.uniform
 p=trunk(m,r,2.791,.331,True,13)
 for j in range(13):
  t=j/13.;a=2.39996*j;R=d(3.779,4.433)*(1-t**2)**.889
  elbow=ray(p,R*.49,a+d(-.241,.215),1.37+t*1.632);q=ray(p,R,a,2.96+t*3.731)
  m.rod(p,elbow,.148,'bark1',8,.072);m.rod(elbow,q,.083,'bark1',7,.032)
  for i in [-1,0,1]:
   b=a+i*.83+d(-.217,.215)
   end=ray(q,d(.315,1.292),b,d(-.522,.71))
   m.rod(elbow,end,.043,'bark2',5,.018)
   tuft(m,r,end,(1.01,1.013,.785),'willow',7,3,17)
   for l in range(10):
    az=b+d(-2.067,2.046)
    origin=ray(end,d(.415,1.511),az,d(-.232,.234))
    m.rod(end,origin,.014,'bark2',4,.008)
    length=min(d(2.283,4.657),origin[2]-1.956)
    last=origin
    for k in range(9):
     tt=(k+1)/9.;rad=.186*sqrt(1.128-tt)
     node=ray(origin,.26*sin(tt*pi)+tt*.412,az+sin(k*.601)*.44,-length*tt)
     a0=ray(last,rad,az+1.37,0);a1=ray(last,-rad,az+1.37,0)
     b0=ray(node,rad*.77,az+1.71,-.036);b1=ray(node,-rad*.77,az+1.71,-.033)
     m.patch([a0,a1,b1,b0],color('willow',r.choice([2,3,4,4,5])))
     m.patch([ray(last,rad*.91,az,.013),last,ray(node,-rad*1.077,az,-.159)],color('willow',r.choice([2,3,4])))
     last=node

def generateplants():
 state=rand.getstate()
 for i,(name,family,kind,white) in enumerate([
  ('法桐 A','plane',0,True),('法桐 B','ash',0,True),('国槐 A','priv',0,False),('国槐 B','plane',0,False),('白蜡','ash',2,True),('银杏 A','gingko',2,True),('银杏 B','gold',2,True),
  ('雪松 A','cedar',3,False),('雪松 B','cedarB',3,False),('侧柏','fir',4,False),('垂柳','willow',5,True),('小乔木','priv',2,False),('杨树','ash',1,True),('秋叶','oak',0,False)]):
  code='X'+str(i+1).zfill(2)
  with G(code,name,(0,0),typ='构件')as g:
   m=g['tree'];r=Random(2579+i*197);crownpoints.clear()
   if kind==5:willow(m,r)
   elif kind>=3:cedar(m,r,family,kind==4)
   else:broadleaf(m,r,family,kind,white)
   if i==11:
    a=np.frombuffer(m.v,'f').reshape(-1,3)
    a*=.564
   st=rand.getstate();proxy(g,kind,family,i,white);rand.setstate(st)
 rand.setstate(state)

"""Small site elements, hand-set plantings and reusable garden prototypes."""
from siteplan import *
import siteplan as T
palette("""
leaf jade=3B6445 pine=416748 forest=31503A deepPine=294838 yew=2F5B41 litpine=607C50 sunk=729348 sagegreen=91A650 tealeaf=64804D bay=829842 shadetree=506C3F grassleaf=74924B pear=9BA64B goldgreen=A7AB54 ginkgo=C2B842 yellowoak=DEA845 sunoak=F7C869 maple=BC623B fawn=C57945 burnt=AD4B2F flame=CE5430 oak=AF8436 amberleaf=DB973D mallow=B73941 honey=E7A139 snowleaf=B8B8A0 spring=8BA456 shoots=8C9C60 mustard=BC973A willow=7C974B willowlit=A5AF5D
leaf bosquet=566B38 bloom1=BE3A34 bloom2=CF3F2D bloom3=E25E32 bloom4=E89713 bloom5=BA4373 bloom6=EDD469
stone roughrock=AF9E77 roughrock2=9E8965 roughrock3=BBB093 roughrock4=7C715A redgranite=945644 pinkstone=AC7B66 rosy=CB9873 beigeclock=D1BCA4 oldbrick=BA7053 skyborder=80A8BE stela=976548 pedestal=5C4F45 jadegrey=495956 goldenrock=D0C097
ground granitepath=CAC5AE linep=B2AC99 tilep=BCB8A5 warmstone=BFA58F warmrose=AD816C redlinen=BC8064 bluestone=617378 gtile=BFBEAB palepink=C8AF9B graystep=A59F92 earthpath=B1A18B
water goldpool=657D57 fountain=3F6B67
metal copperwire=A89263 standard=39615F
wood bark1=6C5947 bark2=79634C skin1=98826B paleTrunk=CFC8B6
cast castbrown=644F40 castdark=423F34 metalface=97744D cloth=B88147
""")
sr=Random(1405)
planted=[]
reserved=[]
def reserve(x,y,r=1.21):reserved.append(circle(x,y,r,12))
def tree(g,x,y,z=.058,size=1.,name=None,tilt=0,ratio=1.,record=True):
 if name is None:name=sr.choice(['X01','X02','X03','X04','@tree'])
 t=sr.uniform(0,TAU)+tilt
 if record:planted.append((x,y,size,name))
 g.obj(name,x,y,z,t,[size*sr.uniform(.94,1.04),size*sr.uniform(.931,1.045),size*ratio],{'X06':'银杏','X07':'银杏','X08':'雪松','X09':'雪松','X10':'侧柏','X11':'垂柳','X12':'小乔木','X13':'杨树','X14':'秋叶'}.get(name,'庭荫树'))
def row(g,a,b,n,z=.068,rangeSize=(.83,1.12),names=('X01','X03','X02'),dx=.32):
 for t in lin(0,1,n):
  x,y=seg(a,b,t);tree(g,x+sr.uniform(-dx,dx),y+sr.uniform(-dx,dx),z,sr.uniform(*rangeSize),sr.choice(names))
def bushes(g,xy,n=7,r=1.24,z=.1,s=.68,flow=False):
 for j in range(n):
  x,y=walk(xy,vec(j*TAU/n+sr.uniform(-.24,.24)),r*sr.uniform(.66,1.11))
  g.obj('@flower' if flow else '@bush',x,y,z,sr.uniform(0,TAU),s*sr.uniform(.746,1.29),'花木')
def coppice(g,x,y,z=.124,size=1.14,c='hedge2'):
 m=g['bush'];h=sr.uniform(.79,.947)*size
 m.disc(x,y,z-.078,size*.067,h*.64,'bark',7)
 m.ball(x,y,z+h*.666,size*.677,size*.667,h*.631,c,10,5,.092)
 for i in range(10):
  t=i*TAU/10;q=sr.uniform(.358,.562)*size
  m.ball(x+cos(t)*q,y+sin(t)*q,z+h*sr.uniform(.41,.93),q*.517,q*.46,q*.612,sr.choice([c,c,'hedge2','privet']),6,3,.13)
def hedge(g,p,q,height=.61,width=.77,z=.088,k='hedge',style=0):
 l=dist(p,q)
 if l<.18:return
 a=faceang(p,q);n=max(1,ceil(l/.777));m=g['bush']
 m.line(p,q,z+.032,width*.945,height*.745,k)
 for t in centers(0,1,n):
  c=sr.choice([k,k,k,'privet','hedge2'] if style==0 else [k,k,k,'sage','bay']if style==1 else [k,k,'burnt','maple'])
  x,y=walk(seg(p,q,t),vec(a+pi/2),sr.uniform(-.081,.081)*width)
  m.ball(x,y,z+height*.571,width*.634,width*.631,height*sr.uniform(.492,.679),c,7,4,.109)
  t0=(sr.random()-.5)*width
  m.ball(x+t0*sin(a),y+t0*cos(a),z+height*.899,l/n*.443,width*.367,.184,c,6,3,.152)
def hedgepath(g,ps,h=.621,w=.775,z=.088,c='hedge',closed=False,style=0):
 for p,q in pairs(ps,closed):hedge(g,p,q,h,w,z,c,style)
def turf(g,shape,z=.082,c='grass',edging=True,side='kerb'):
 if shape.is_empty:return
 g['green'].surface(shape,z,c,z+.006,side)
 if edging:linearP(g['花池沿'],shape.boundary,z-.069,.127,.1,side,.065)
def bed(g,shape,z=.192,colorset='red',step=.55):
 m=g['bush']
 if shape.is_empty:return
 m.surface(shape,z+.028,'bosquet',.139,'earth')
 linearP(g['花池沿'],shape.boundary,z-.174,.146,.203,'stone')
 a,b,c,d=shape.bounds
 available=[];sh.prepare(shape)
 for ix,x in enumerate(np.arange(a+step*.53,c,step)):
  for y in np.arange(b+step*(.45+.45*(ix%2)),d,step):
   if not sh.contains_xy(shape,x,y):continue
   available.append((x,y))
 palette0={'red':('bloom1','bloom1','bloom2','bloom2','bloom3','bloom4'),'gold':('bloom4','bloom4','bloom6','honey'),'rose':('bloom5','bloom1','rose','bloom2'),'plum':('auburn','mallow','auburn','rose')}.get(colorset,('bloom2','flower','bloom1'))
 for x,y in available:
  t=sr.uniform(-.25,.25);j=step*.513
  m.ball(x,y,z+.159,j*1.17,j*1.103,j*.79,sr.choice(['hedge','shadetree','bay']),6,2,.158)
  for u in (t,t+2.11,t+4.202):
   r=step*sr.uniform(.128,.231)
   m.ball(x+cos(u)*j*.612,y+sin(u)*j*.616,z+.139+j*sr.uniform(.42,.855),r*1.186,r,r*.842,sr.choice(palette0),5,2,.121)

def lamp(g,x,y,z=.008,cnt=4,size=1.,c='standard',base='gun',a=pi/4):
 m=g['lamp']
 def d(t,r,h,k,j=None):m.disc(x,y,z+t*size,r*size,h*size,k,10,j*size if j else None)
 d(0,.259,.138,base);d(.129,.156,.339,c,.115);d(.425,.085,4.079,c,.064);d(4.386,.114,.194,'brass',.146)
 for i in range(cnt):
  t=i*TAU/cnt+a
  f=vec(t);p=walk((x,y),f,.721*size);q=walk((x,y),f,.565*size)
  m.rod((x,y,z+3.898*size),(*q,z+4.25*size),.028*size,c,6)
  m.rod((*q,z+4.25*size),(*p,z+4.522*size),.034*size,c,6)
  m.disc(*p,z+4.456*size,.084*size,.127*size,'brass',10,.132*size)
  m.ball(*p,z+4.703*size,.207*size,.207*size,.237*size,'lamp',10,6)
  m.disc(*p,z+4.846*size,.176*size,.156*size,'brass',10,.021*size)
 d(4.502,.083,.649,c)
 m.ball(x,y,z+5.133*size,.225*size,.225*size,.271*size,'lamp',12,5)
 d(5.318,.176,.159,'brass',.037)
 reserve(x,y,.574)
def boll(g,x,y,z=.016,r=.328):
 m=g['路桩'];m.disc(x,y,z,.78*r,.326*r,'granite',18)
 m.ball(x,y,z+r*1.161,r,r,r,'graystep',12,6,.005)
 reserve(x,y,r+.056)
def bench(g,x,y,a=0,z=.04,stone=False,L=2.382):
 f=Frame(g,x,y,a)
 for i in [-1,1]:f.box('bench',i*(L/2-.319),0,z,.218,.496,.398,'schist'if stone else 'iron')
 if stone:f.box('bench',0,0,z+.378,L,.633,.127,'limestone')
 else:
  for i in [-1,1]:f.rod('bench',(i*(L/2-.319),-.174,z+.201),(i*(L/2-.319),-.326,z+.88),.046,'gun',7)
  for s in [-.218,-.068,.08,.224]:f.box('wood',0,s,z+.39,L,.133,.073,'timber')
  for i in range(3):f.box('wood',0,-.201-i*.031,z+.55+.121*i,L,.064,.102,'board')
 reserved.append(rectc(x,y,L+.084,.839,a))
def paved(g,shape,p=.894,z=.017,k='granitepath',line='linep'):
 g['floor'].surface(shape,z,k,z+.009,'kerb')
 if p:paving_grid(g['板缝'],shape,z+.001,p,line,.017,thick=.002)
def graven(g,s,f,u,v,z,w,h,k='bloom',font='script'):f.text(s,u,v,z,w,h,k,font,.026)
def topwall(g,f,w,d,z,h,k='stela',part='碑体'):
 f.box(part,0,0,z,w,d,h,k)
 f.box(part,0,0,z-.016,w+.08,d+.08,.086,'granite')
 f.box(part,0,0,z+h-.018,w+.094,d+.094,.071,k)
def stones(g,x,y,r,n,c='roughrock'):
 for j in range(n):
  rr=sr.uniform(0,r);t=sr.uniform(0,TAU)
  h=sr.uniform(.213,.823)
  g['景石'].ball(x+rr*cos(t),y+rr*sin(t),.03,h,h*.616,h*.53,sr.choice([c,'roughrock2','roughrock3']),7,4,.3)

def slantlabel(g,s,p,xvec,yvec,out,w,h,k='iron',style='hei',dep=.016):
 g.text(s,*p,w,h,k,0,style,dep)
 g.info['labels'][-1]['basis']=[xvec,yvec,out]
def monument80(f):
 # The upper face is a tilted square. All of the embossing shares the same orthogonal basis.
 g=f.g;m=g['纪念方石'];b=g['浮雕']
 sn=.711;cs=sqrt(1-sn*sn)
 U=(*f.u,0);V=(*f.v,0);Z=(0,0,1)
 H=plus(scale(V,-sn),scale(Z,cs))
 N=plus(scale(V,cs),scale(Z,sn))
 O=f.p(0,.752,3.921)
 def pt(a,b,c=0):return plus(O,plus(scale(U,a),plus(scale(H,b),scale(N,c))))
 d=2.346
 m.tube([[pt(x,y,q)for x,y in [(-d,0),(0,d),(d,0),(0,-d)]]for q in (-3.321,0)],'beigeclock')
 # A continuous mitred metal edge avoids four coplanar bar ends at the corners.
 trim=[(-d,0),(0,d),(d,0),(0,-d),(-d,0)]
 m.tube([[pt(x*r,y*r,h)for r,h in [(1.008,-.021),(.987,-.021),(.987,.012),(1.008,.012)]]for x,y in trim],'bronzeStone',False)
 b.rod(pt(0,0),pt(0,0,.05),1.027,'bronzeStone',52)
 b.rod(pt(0,0,.04),pt(0,0,.078),1.006,'monument2',52)
 b.rod(pt(0,0,.074),pt(0,0,.087),.951,'bronze',52)
 for R,r in [(.917,.022),(.786,.012)]:
  for p,q in pairs(arc(0,0,R,50)):b.rod(pt(*p,.098),pt(*q,.098),r,'monument2',6)
 for sign in [-1,1]:
  for a,c in [((.5*sign,-.385),(-.552*sign,.441)),((-.422*sign,.492),(-.594*sign,.229)),((.121*sign,-.668),(.582*sign,-.325))]:
   b.rod(pt(*a,.115),pt(*c,.115),.047,'castdark',7)
  for j in range(4):
   b.rod(pt((.274+.105*j)*sign,-.04-.057*j,.106),pt((.559+.046*j)*sign,.071-.057*j,.106),.022,'monument',6)
 vs=[(.19 if i%2==0 else .089,pi/2+i*pi/5)for i in range(10)]
 m.tube([[pt(r*cos(a),.473+r*sin(a),z)for r,a in vs[::-1]]for z in [.107,.148]],'bloom')
 inscription='中国人民解放军铁道兵工程学院'
 for ch,angle in zip(inscription,lin(pi-.18,.18,len(inscription))):
  v=plus(scale(U,cos(angle)),scale(H,sin(angle)))
  u=plus(scale(U,sin(angle)),scale(H,-cos(angle)))
  slantlabel(g,ch,pt(1.296*cos(angle),1.296*sin(angle),.019),u,v,N,.202,.196,'pedestal','kai',.018)
 slantlabel(g,'（1950 — 1983）',pt(0,-1.341,.02),U,H,N,1.261,.142,'monument2','hei')
 f.box('碑座',0,0,.09,5.84,4.138,1.186,'jadegrey')
 f.box('碑座',0,0,1.264,5.939,4.237,.139,'basalt')
 f.footprint(0,0,6.28,4.59)
 f.box('碑座',0,2.155,.348,5.456,.342,1.528,'redgranite')
 f.text('铁 道 兵',0,2.348,1.112,3.846,.937,'bloom','script',.041)
 for sig in [-1,1]:
  q=f.off(sig*5.442,1.224,sig*(-.273))
  q.box('碑座',0,0,0,4.986,1.035,1.213,'jadegrey')
  q.box('碑座',0,.316,.347,3.764,.264,1.344,'pinkstone')
  q.box('碑座',0,.47,.367,3.584,.102,1.26,'redgranite')
  # Small copy can only be seen as lines in the public photographs.
  for j in range(6):q.box('铭文位置',0,.535,.61+.151*j,2.881 if j<5 else 1.227,.016,.027,'copper')
  q.footprint(0,0,4.986,1.08)

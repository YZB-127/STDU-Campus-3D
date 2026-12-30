"""Small posed and walking adult figures for architectural scale in the film only.
Forward is local +S, or Blender X. Each rigid mesh is drawn from its anatomical pivot.
The IK solution is sampled at 24 fps. Contact feet are stationary on a flat tread.
"""
from kit import *
from math import acos,asin
palette("""
cloth jacketMarine=2A5070 jacketLeaf=3C6E5E jacketCream=DECDB2 jacketRed=AB3935 jacketAmber=C77A33 jacketRose=AD737D jacketTan=A4866A jacketCyan=72A7AC jacketGray=ABADB0 jacketBlu=3B77A6
cloth denim=485D74 indigo=334252 twill=393E43 cottonLight=E7E4D5 cottonDark=373639 khaki=ACA18C canvas=565D57 sandbag=B99B75 rosebag=8C5247 tote=617E87 beanie=A32F34
cloth human1=D99B70 human2=C88C64 human3=BB8059 human4=DEA77F ear=AD7456 sole=D4D0C3 hairblack=272223 hairdrk=362D2A hairwarm=46332C skinlip=995F55
""")
# coat, trousers, hair, bag, height scale, step period, notes
sets=[
 ('jacketMarine','denim','hairblack','canvas',1.012,25,'short'),
 ('jacketCream','indigo','hairdrk','rosebag',.95,26,'ponytail'),
 ('jacketRed','indigo','hairblack','canvas',1.035,27,'cap'),
 ('jacketLeaf','khaki','hairdrk','indigo',.986,28,'short'),
 ('jacketGray','twill','hairblack','denim',1.052,26,'short'),
 ('jacketAmber','denim','hairwarm','sandbag',.956,27,'bun'),
 ('jacketBlu','twill','hairdrk','cottonDark',1.024,25,'cap'),
 ('jacketRose','cottonLight','hairblack','indigo',.931,27,'bob'),
 ('jacketCyan','twill','hairdrk','cottonLight',.977,24,'ponytail'),
 ('jacketTan','indigo','hairdrk','cottonDark',1.029,29,'short'),
 ('jacketMarine','khaki','hairblack','sandbag',.995,26,'short'),
 ('jacketCream','denim','hairblack','canvas',.959,25,'bob')]
# Length of femur, shin and full stride in metres in the rest space
UP=.451;LO=.458;SPAN=1.266;A=.094;HIP=.087
def gait(t):
 feet=[]
 for i in range(2):
  q=(t+.5*i)%1
  ang=0.
  if q<.575:
   # The stance pivot moves backwards at exactly the root's travel speed.
   p=.342-q*SPAN
   if q<.094:ang=-.143*(.5+.5*cos(pi*q/.094))
   if q>.478:ang=.346*(.5-.5*cos(pi*(q-.478)/.097))
   rise=0
  else:
   u=(q-.575)/.425
   p=.342-q*SPAN+SPAN*u*u*(3-2*u)
   ang=.346*(1-u)-.143*u+.348*sin(2*pi*u)*sin(pi*u)
   rise=.093*sin(pi*u)**2
  ankle=.094*cos(ang)+max(-.071*sin(ang),.181*sin(ang))+rise
  feet.append((p,ankle,ang,q))
 h=min([.947-.018*cos(4*pi*t)]+[z+sqrt((UP+LO-.003)**2-p*p)for p,z,_,_ in feet])
 pts={'身':((0,0,h),(.017*sin(2*pi*t),.037,.017*sin(2*pi*t)))}
 for j,(p,z,ang,q)in enumerate(feet):
  name='左'if j==0 else'右';s=1 if j==0 else -1
  dz=h-z;dist=hypot(p,dz)
  theta=atan2(p,dz)+acos(min(1.,(UP**2+dist**2-LO**2)/(2*UP*dist)))
  kx,kz=UP*sin(theta),h-UP*cos(theta)
  th2=atan2(p-kx,kz-z)
  assert abs(hypot(kx-p,kz-z)-LO)<.001
  pts[name+'股']=((0,s*HIP,h),(0,-theta,0))
  pts[name+'胫']=((kx,s*HIP,kz),(0,-th2,0))
  pts[name+'足']=((p,s*HIP,z),(0,ang,0))
  # Natural counter-swing. Palms stay close to the hips and shoulders are relaxed.
  shA=.286*cos(2*pi*(q-.057))+.051
  sh=(.014,s*.201,h+.483)
  el=(sh[0]-.302*sin(shA),s*.23,sh[2]-.302*cos(shA))
  pts[name+'上臂']=(sh,(s*.097,shA,0))
  pts[name+'下臂']=(el,(-s*.032,shA-.281+.057*sin(2*pi*q),0))
 return pts
def garment(m,spec,k,n=14):
 rows=[]
 for a in spec:
  z,w,d,y=a[:4];x=a[4]if len(a)>4 else 0
  rows.append([(x+w*cos(a),y+d*sin(a),z)for a in lin(0,TAU,n+1)[:-1]])
 m.tube(rows,k)
def person(i,style):
 coat,pants,hair,bag,ratio,steps,kind=style
 skin='human'+str((i+2)%4+1)
 tucked=kind in ('bun','bob','ponytail')
 heat='indigo' if coat in ('jacketGray','jacketCream')else 'cottonDark'
 with G('Y%02d'%i,'行人 · %02d'%i,(0,0),'原创场景配景','行走尺度模型。皮肤与服装均为简化实体。','动画构件')as g:
  g.info['period']=steps
  g.info['factor']=ratio
  g.info['stride']=SPAN
  g.info['cycle']=[gait(k/steps+((i*7)%steps)/steps)for k in range(steps+1)]
  m=g['身']
  garment(m,[(-.077,.114,.089,-.012),(-.052,.165,.126,-.012),(.004,.179,.132,-.018),(.112,.159,.109,0)],pants)
  garment(m,[(-.022,.183,.126,-.007),(.008,.201,.137,-.012),(.08,.192,.145,-.002),(.195,.172,.114,.008),(.288,.182,.124,.008),(.378,.199,.125,.014),(.444,.208,.123,.015),(.49,.196,.097,.004),(.521,.146,.085,.009),(.542,.068,.056,.017)],coat,16)
  garment(m,[(-.03,.18,.129,-.008),(-.009,.197,.136,-.008),(.007,.2,.139,-.01)],coat)
  # Neck, hood folded at back, placket and inset pockets
  garment(m,[(.496,.061,.06,.007),(.556,.057,.058,.019),(.637,.06,.059,.024)],skin,12)
  garment(m,[(.406,.143,.063,-.092),(.451,.165,.084,-.077),(.504,.139,.078,-.054),(.55,.111,.071,-.051),(.563,.082,.052,-.038)],coat)
  if i%4!=0:
   spec=[(0,.126,.034),(0,.123,.224),(0,.14,.367),(0,.121,.469),(0,.076,.527)]
   for a,b in pairs(spec,False):m.rod(a,b,.004,'sole',6)
   for s in [-1,1]:m.rod((s*.102,.114,.079),(s*.156,.075,.151),.006,heat,6)
  else:
   for z in (.354,.382):m.rod((-.153,.096,z),(.148,.096,z),.008,'cottonLight')
  # Facial planes. Non-portrait, original small architectural figures.
  garment(m,[(.568,.029,.035,.067),(.582,.06,.066,.058),(.617,.082,.092,.037),(.657,.089,.106,.023),(.718,.091,.107,.019),(.749,.081,.089,.015),(.787,.051,.072,.009),(.796,.027,.04,.023)],skin,16)
  for s in [-1,1]:
   m.ball(.086*s,.008,.656,.017,.018,.031,skin,10,5)
   m.ball(s*.036,.122,.674,.0117,.003,.004,hair,8,4)
   m.rod((.023*s,.123,.69),(.047*s,.114,.692),.0038,hair,7)
  m.ball(0,.126,.653,.012,.018,.021,skin,8,6)
  m.rod((-.014,.125,.617),(.014,.125,.617),.0026,'skinlip',6)
  # Vary the hair silhouette, including crown, ears and nape.
  m.ball(0,-.021,.714,.101,.104,.114,hair,14,8)
  m.ball(0,.036,.766,.101,.111,.063,hair,14,7)
  for s in [-1,1]:
   m.ball(s*.082,.036,.715,.019,.041,.058,hair,10,5)
   m.ball(s*.049,.1,.738+.014*s,.043,.032,.031,hair,10,5)
  if kind=='ponytail':
   m.rod((0,-.101,.727),(0,-.177,.657),.032,'beanie',10,.026)
   m.rod((0,-.149,.691),(0,-.204,.489),.038,hair,12,.022)
  elif kind=='bun':
   m.ball(0,-.108,.783,.059,.059,.05,hair,12,6)
  elif kind=='bob':
   m.ball(0,-.059,.638,.106,.089,.142,hair,12,6)
   for s in [-1,1]:m.ball(.089*s,.02,.642,.03,.069,.102,hair,12,6)
  elif kind=='cap':
   m.ball(0,.019,.785,.111,.133,.073,coat,14,7)
   m.ball(0,.126,.749,.088,.098,.011,coat,12,5)
  if i%5:
   garment(m,[(.047,.117,.048,-.177),(.068,.143,.074,-.178),(.219,.151,.094,-.188),(.364,.14,.087,-.174),(.427,.096,.042,-.166)],bag,12)
   garment(m,[(.094,.084,.031,-.25),(.119,.119,.041,-.251),(.208,.12,.041,-.251),(.23,.08,.03,-.254)],bag,12)
   m.rod((-.09,-.284,.21),(.09,-.284,.21),.005,'black',6)
   m.box(-.052,-.295,.148,.031,.009,.022,'cottonLight')
   for s in [-1,1]:
    a=[(s*x,y,z)for x,y,z in [(.091,-.194,.395),(.114,-.06,.543),(.12,.039,.523),(.129,.112,.43),(.143,.102,.314),(.187,.041,.229),(.169,-.085,.157),(.116,-.177,.091)]]
    for v,u in pairs(a,False):m.rod(v,u,.016,bag,8)
  shoe='cottonDark'if i%3 else 'cottonLight'
  for s,name in ((1,'左'),(-1,'右')):
   m=g[name+'股']
   garment(m,[(-.478,.049,.054,.012),(-.454,.077,.077,.004),(-.396,.074,.079,-.008),(-.302,.076,.086,.002),(-.186,.086,.102,.0),(-.073,.093,.109,-.013),(.006,.091,.104,-.019),(.059,.063,.076,.007)],pants,12)
   m=g[name+'胫']
   garment(m,[(-.451,.054,.056,.0),(-.402,.062,.062,.007),(-.377,.069,.067,.0),(-.331,.058,.061,.002),(-.206,.067,.08,-.009),(-.163,.072,.081,-.012),(-.061,.069,.077,-.012),(.01,.072,.072,.006),(.037,.059,.061,.004)],pants,12)
   m=g[name+'足']
   garment(m,[(-A,.053,.114,.053),(-.085,.061,.132,.057),(-.064,.063,.137,.057),(-.059,.06,.13,.054)],'sole',12)
   garment(m,[(-.061,.061,.132,.057),(-.035,.06,.127,.052),(-.02,.052,.091,.037),(.024,.044,.068,.004),(.049,.045,.061,.004)],shoe,12)
   for t in (0,1,2):m.rod((-.03,.069+t*.018,.012-.014*t),(.03,.069+t*.018,.012-.014*t),.004,'sole',6)
   m=g[name+'上臂']
   garment(m,[(-.322,.05,.058,.0),(-.29,.061,.066,0),(-.192,.066,.069,.01),(-.101,.077,.076,0),(-.014,.076,.081,0),(.028,.058,.059,.002),(.048,.032,.04,.003)],coat,11)
   m=g[name+'下臂']
   garment(m,[(-.266,.042,.044,0),(-.232,.047,.047,0),(-.185,.057,.052,-.003),(-.11,.055,.056,-.011),(-.015,.061,.064,-.005),(.023,.046,.051,.005)],coat,11)
   garment(m,[(-.368,.015,.025,.006),(-.343,.022,.039,.006),(-.302,.026,.048,.003),(-.272,.024,.033,0),(-.24,.031,.038,0)],skin,9)
   m.rod((s*.012,.038,-.288),(-s*.012,.049,-.332),.012,skin,6)
def actors():
 for i,style in enumerate(sets,1):person(i,style)

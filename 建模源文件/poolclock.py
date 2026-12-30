"""The clock between the garden and the poplar walk, facing along the pools.
Restored from the fixed garden view in panorama 16. The hands are static.
"""
from finekit import *
def taper(f,k,u,low,hi,a,b,d,e,p='钟塔'):
 f.g[p].tube([[f.p(x,y,z) for x,y in rectpts(u,0,w,t)]for z,w,t in [(low,a,d),(hi,b,e)]],k)
def dial(q,z):
 d='钟面与指针'
 q.box(d,0,.562,z-.891,1.784,.253,1.782,'alloyDark')
 q.box(d,0,.703,z-.864,1.733,.032,1.73,'clockDial')
 reveal(q,0,.724,z-.914,1.835,1.829,'steelBright',.068,.144,d)
 reveal(q,0,.756,z-.854,1.711,1.708,'alloyDark',.015,.059,d)
 def marker(a,r0,r1,w,v,t,k):
  line=lambda r,s:(r*sin(a)+s*cos(a),z+r*cos(a)-s*sin(a))
  uprofile(q,d,[line(r0,-w),line(r1,-w),line(r1,w),line(r0,w)],v,t,k)
 for i in range(60):
  a=i*pi/30
  if i%5==0:
   bold=i%15==0
   marker(a,.497 if bold else .564,.769,.073 if bold else .042,.724,.036,'footBlack')
  else:marker(a,.754,.785,.008,.721,.014,'steelDull')
 for a,length,wid,v,k in [(1.294*pi/6,.519,.044,.774,'alloyDark'),(24*pi/30,.699,.027,.786,'footBlack'),(6*pi/30,.754,.009,.807,'redEdge')]:
  marker(a,-.177,length,wid,v,.016,k)
  if wid>.02:marker(a,.088,length-.118,wid*.24,v+.017,.005,'steelDull')
 for r,v,k in [(.087,.764,'baseShale'),(.066,.811,'steelBright'),(.043,.842,'redGlaze')]:
  q.rod(d,(0,v,z),(0,v+.042,z),r,k,24)
 # Glass has a separate rim and four screw-mounts.
 q.box('钟面防护玻璃',0,.894,z-.837,1.678,.017,1.674,'clockPane')
 for a in [-1,1]:
  for b in [-1,1]:
   q.rod('表盘紧固件',(a*.872,.798,z+b*.857),(a*.872,.891,z+b*.857),.018,'steelDull',10)
  q.box('钟面侧框',a*.878,.82,z-.906,.085,.173,1.812,'steelBright')
  q.box('钟面侧框',0,.824,z+a*.877-.039,1.822,.174,.078,'steelBright')
def clock(g,x,y):
 f=Frame(g,x,y,-pi/2)
 g.info['desc']='沁园双池沿东西轴相接。世纪钟为两根变截面石柱托起的方形双面钟，配金属球、石座、顶架和双侧照明。中间小径、池壁、树阵和圆形广场保留。'
 base=.849;d='钟塔';m=g[d]
 # Slightly bowed fore-step following the stone apron.
 for i in range(6):
  h=.029+i*.1364;w=6.641-i*.349;yy=3.323-i*.276
  outline=[(-w,-yy),(w,-yy)]+[(u,yy+.889*(1-(u/w)**2))for u in lin(w,-w,25)]
  f.poly('台基与踏步',outline,h,.119,'pinkstone')
  f.poly('台基与踏步',[(x*1.003,y*1.015)for x,y in outline],h+.107,.031,'rosy')
  front=outline[2:]
  for j,(a,b)in enumerate(pairs(front,False)):
   if j%2:continue
   v=f.p(*a,h+.006)
   m.rod(v,f.p(*a,h+.108),.007,'mosaic',5)
 for s in [-1,1]:
  # Warm stone plinth, metal plaque sunk flush in its upper third.
  u=s*4.176
  f.box(d,u,0,base,1.248,1.467,.144,'pinkstone')
  taper(f,'beigeclock',u,base+.135,base+1.639,1.219,.906,1.314,1.008)
  for t in [.566,1.082]:
   f.box(d,u,0,base+t,1.245-t*.202,1.347-t*.203,.021,'bronzeStone')
  f.box(d,u,0,base+1.625,.957,1.058,.107,'pebble')
  f.box('钟塔铭板',u,.579,base+1.104,.648,.057,.301,'teaBronze')
  for j in range(5):f.box('钟塔铭板',u,.612,base+1.159+.041*j,.492-.017*(j%3),.009,.008,'metalGold')
  f.disc(d,u,0,base+1.714,.153,.088,'steelDull',16)
  m.ball(*f.p(u,0,base+1.99),.217,.217,.217,'mirrorBall',28,16)
  # Vertical taper ends at the level of the dial enclosure.
  def width(a):return 1.167-.25*min(1,a/5.71)
  for i in range(8):
   a=i*1.058;b=a+1.054
   def section(t,extend=0):
    w=width(t);depth=1.052-.104*min(1,t/5.71);u=s*(.238+w/2)
    return [f.p(x0,y0,base+t) for x0,y0 in rectpts(u,0,w+extend,depth+extend)]
   m.tube([section(a),section(b)],'beigeclock' if i<6 else 'cloudGrey')
   if i!=7:m.tube([section(b-.002,.009),section(b+.009,.009)],'steelDull' if i>4 else 'roughPink')
  for a in [-.365,.365]:
   f.rod('校钟顶架',(s*.519,a,base+8.431),(0,0,base+9.193),.043,'steelBright',10)
  f.box('校钟顶架',s*.704,0,base+8.456,.979,1.011,.076,'steelDull')
  f.rod('校钟顶架',(s*.794,0,base+8.516),(s*.943,.086,base+8.813),.03,'alloyDark',8)
  f.rod('校钟顶架',(s*.964,.021,base+8.721),(s*.964,.167,base+8.894),.135,'darkSill',12,.161)
  # Narrow vertical returns on all four corners.
  for a in [-1,1]:
   f.box('钟面侧框',s*1.121,a*.472,base+5.927,.093,.086,2.481,'steelDull')
  q=f.off(0,0,0 if s==1 else pi)
  dial(q,base+6.956)
 f.disc('校钟顶架',0,0,base+9.153,.035,.724,'steelBright',12)
 for j,t in enumerate(lin(5.449,6.766,7)):
  f.box(d,0,0,t,.518,.792,.062,'bronzeStone')
  f.box(d,0,.398,t+.012,.465,.026,.045,'steelBright')
 f.footprint(0,0,13.316,8.617)
 # Low inscribed stone at the start of the reflecting pools, recessed paving at both ends.
 q=f.off(0,18.015)
 q.box('沁园石牌',0,0,.033,1.081,.868,.36,'baseShale')
 q.box('沁园石牌',0,0,.38,.815,.286,.521,'stepsGray')
 q.text('沁 园',0,.151,.639,.588,.227,'alloyDark','kai',.019)
 for s in [-1,1]:
  for u in [3.157,8.781]:
   v=22.179 if s>0 else 41.966
   q=f.off(u,v,0 if s>0 else pi)
   q.box('池岸提示牌',0,.084,.358,.481,.041,.122,'bannerGarnet')
   # White text is represented by short strokes at this distance.
   q.box('池岸提示牌',0,.11,.419,.349,.017,.023,'whitePaint')
 f.box('钟前铺地',0,10.411,.008,6.168,12.622,.019,'gardenBrick')
 f.box('钟前铺地',0,18.844,.009,4.713,4.519,.019,'gardenBrick')
 f.box('钟前铺地',0,48.082,.009,2.131,10.847,.019,'gardenBrick')

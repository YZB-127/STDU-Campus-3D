"""Small construction details shared by the new landmarks.
Metres, a facade's u goes right, v points outdoors, z is always a bottom level.
"""
from building import *
from math import radians,tan
palette("""
tilework gardenBrick=AEA594 gateGrid=E3E1DC portRed=AA7462 springPink=E5CCC0 springPorcelain=E8D2C3 pearlPillar=D0CDCA chimneyEdge=B49D88 grayTessera=C7C6CA blushTessera=E8BFA7 snowTessera=EAE0D2 brickLiner=868488 roseGrid=E4BDAF ivoryGrid=E9E6DD sugarGrid=E9EBE4 creamGrid=E7CDA7 salmonGrid=E9C7AD travertine=E3D6BE beigeSlab=E9E1CD lintel=E1DFD6 sandBlock=CFB895 gateSide=EAE8DE slateBlock=8B8A81 sunBlock=EADAC0 skyTile=C6D2D7 dormGrid=E7DBCC grayBrick=928B81 oldRed=A4604B tanFin=D1B68B
soffit northPave=A3A19D flatPanel=EEECE0 slabRoof=9D988E walkBlock=BBBAB3 bluePave=AEA59A
windowpanes clockPane=D9E3EA springPane=427458 stairGlass=377866 stairSea=40958F hallBlue=447F85 jiBlue=35647C jiLake=568295 jiSilver=82939A jiSash=748894 jiReflect=B2BEB9 jadePane=317E78 willowTint=5C807C shop=7B9799 skygrey=547482 louvreSmoke=59686D clearSky=C5DADA milk=B1D7D9 doorsTint=ACC5C1 portTint=7797A5
patina mirrorBall=DBDFDE steelBright=D2D5D5 alloyLite=E7EAE6 alloyDark=384348 beryl=496775 teaBronze=887450 steelDull=929A9A sheetZinc=838D91 darkSill=414549 handles=DBBA78 warmRail=BC9F61
lettering haloGold=DEB253 monoRed=EB2836 redGlaze=CD2731 vermillion=AF2024 metalGold=D6B371 ivoryText=FFF2CD ochre=946722 redEdge=732727 brightLed=FF6641
mosaic springFan=B6A095
finish granite1=908674 granite2=8B8175 granite3=A69A86 granite4=988570 granite5=9D9589 granite6=837A68 pinkLip=C7AF99 copperEave=367768 inkPearl=696766 peachMat=D4866C peachLight=E8977A peachClay=D28167 peachWarm=F1A487 frost=E9E3CF baseShale=4C5257 fleck=B5AA99 grayCornice=BCB9B1 deck=AEA697 pebble=D1CCBF ivoryRock=ECE3D3 roughPink=C99A8B coolPillar=D6D2C8 softPillar=EAE8E1 whiteGranite=D0CCC8 salt=DFDFDA shadowGray=71777B stepsRose=C4ACA0 stepsGray=9D9D9B footBlack=393E44 stoneEdge=D4D0C3 inside=242C2E warmRoom=6E6A59 brassTile=C9A86C cloudGrey=CBD2CF matteGreen=366956
wood oakEdge=6D4027
woven boardOak1=AC6027 boardOak2=BC7031 boardOak3=925423 boardOak4=A95E2B boardOak5=BD7F3E cherry=7C4126
veil clockDial=F5F4F1 appleCurtain=8DBB45 leafCurtain=77B355 greenCurtain=629A51 seaCurtain=77A495 ivoryVeil=DDD7BB silverVeil=B3C0C2 blueVeil=5D7E92 roseVeil=A34852 redVeil=C06B75 sandVeil=BDA77E drapeStripe=B5AD91 paperShade=B3AA8A
paint noticeYellow=F3C24D noticeLime=C1EA4D kioskAqua=A5D7E1 porcelainInk=BE2133 noticeRed=B82B30 stairGold=F6B735 stairBlue=1281A9 signNavy=185B7E signAqua=5098A8 canopyBlue=276095 bannerGarnet=9A1D28 textBlack=211F20
screenled dormant=323637 ledAmber=E97E27 menuLight=ECA520
""")
def reset(g,name,source,desc):
 g.info.update(name=name,source=source,desc=desc,precision=True,labels=[],footprints=[],items=[])
 g.name=name;g.parts.clear()
 bounds[:]=[(c,p) for c,p in bounds if c!=g.code]
def shell(f,w,d,h,k,base=-.064,foot=True,part='body'):
 f.box(part,0,0,base,w,d,h-base,k)
 if foot:f.footprint(0,0,w,d)
 return faces(f.g,f.x,f.y,w,d,f.a)
def course(f,x0,x1,z0,z1,v0,v1,k,part='wall'):
 if x1-x0>.0004 and z1-z0>.0004 and v1-v0>.0004:
  f.box(part,(x0+x1)*.5,(v0+v1)*.5,z0,x1-x0,v1-v0,z1-z0,k)
def infill(f,u,w,z0,z1,v,depth,k,openings,part='陶砖墙身',sep=.001):
 # Non-overlapping piers and spandrels form voids, including opening returns.
 # Takes a row of disjoint (centre,width,sill,head).
 left=u-w*.5;right=u+w*.5
 for x,ww,sill,head in sorted(openings):
  l=x-ww/2;r=x+ww/2
  if l<left-.003 or r>right+.003:raise ValueError(('overlapping bays',f.g.code,l,left,r,right))
  course(f,left,l-sep,z0,z1,v-depth,v,k,part)
  course(f,l,r,max(-1e5,z0),sill,v-depth,v,k,part)
  course(f,l,r,head,z1,v-depth,v,k,part)
  left=r+sep
 course(f,left,right,z0,z1,v-depth,v,k,part)
def uprofile(f,part,pts,v,depth,k):
 # Extrude a vertical profile, in the facade's u,z plane, towards the viewer.
 if area(pts)>0:pts=pts[::-1]
 f.g[part].tube([[f.p(x,a,z) for x,z in pts]for a in (v,v+depth)],k)
def vprofile(f,part,pts,u,w,k):
 # Section viewed in the v,z plane, along +u.
 if area(pts)<0:pts=pts[::-1]
 f.g[part].tube([[f.p(a,x,z) for x,z in pts]for a in (u-w*.5,u+w*.5)],k)
def pbox(f,part,points,thick,axis,k):
 # A thin panel including its edge faces. Input winding follows the outward axis.
 vec0=cross(sub(points[1],points[0]),sub(points[2],points[1]))
 if dot(vec0,axis)<0:points=points[::-1]
 f.g[part].tube([[f.p(*plus(p,scale(axis,t)))for p in points]for t in (-thick/2,thick/2)],k)
def letters(f,s,u,v,z,pitch,h,k='redGlaze',style='li',depth=.082,width=None,back=None):
 for x,c in zip(centers(u-len(s)*pitch/2,u+len(s)*pitch/2,len(s)),s):
  if c==' ':continue
  if c in '一二三':h0=h*{'一':.216,'二':.622,'三':.763}[c]
  else:h0=h
  w=width or h*1.09
  if back:f.text(c,x,v+.022,z,w*1.018,h0*1.029,back,style,.048)
  f.text(c,x,v+depth*.5+(.037 if back else -.003),z,w,h0,k,style,depth)
def nameplate(f,s,u,v,z,w,h,base='signNavy',ink='ivoryText',font='hei',th=.075,style='board',scale=.73):
 f.box('标识底板',u,v+th*.48,z-h*.5,w,th,h,base)
 if style=='board':
  for y in [z-h*.5,z+h*.5]:f.box('标识压条',u,v+th*.6,y-.016,w+.065,th+.033,.033,'steelDull')
  for a in [-1,1]:f.box('标识压条',u+a*w/2,v+th*.56,z-h*.5,.024,th+.02,h,'steelDull')
 if s:f.text(s,u,v+th+.007,z,min(w*.89,len(s)*h*scale*1.23),h*scale,ink,font,.019)
def notice(f,u,v,z,w,h,base='stairBlue',accent='ivoryText',n=7):
 f.box('门厅配套',u,v+.01,z-h*.5,w,.03,h,base)
 f.box('公告栏',u,v+.033,z+h*.33,w*.81,.022,h*.086,accent)
 for i in range(n):
  ww=w*rand.uniform(.46,.84)
  f.box('公告栏',u-w*.414+ww/2,v+.031,z+h*(.174-i*.568/n),ww,.017,.012,accent)
def downlight(f,u,v,z,r=.116,p='灯具'):
 f.disc(p,u,v,z-.034,r,.04,'steelDull',16)
 f.disc(p,u,v,z-.035,r*.746,.009,'lamp',16)
def spots(f,w,v,z,n=7):
 for x in centers(-w/2,w/2,n):
  f.disc('门檐射灯',x,v,z-.061,.089,.067,'alloyDark',12)
  f.rod('门檐射灯',(x,v,z-.035),(x,v+.046,z-.161),.025,'alloyDark',9)
  f.rod('门檐射灯',(x,v+.022,z-.116),(x,v+.13,z-.239),.061,'black',12,.083)
  f.rod('门檐射灯',(x,v+.125,z-.231),(x,v+.141,z-.25),.065,'lamp',12)
def reveal(f,u,v,b,w,h,k='alloyDark',th=.061,dep=.115,part='铝合金外框'):
 for s in (-1,1):
  f.box(part,u+s*(w-th)/2,v,b,th,dep,h,k)
 for z in (b,b+h-th):f.box(part,u,v,z,w-2*th-.001,dep,th,k)
def drape(f,u,v,b,w,h,k,pleats=7,part='室内帘与卷帘',t=.035):
 # Accordion fabric, terminating against the dark return rather than on the glass.
 vs=lin(u-w/2,u+w/2,pleats*2+1)
 strip=[(x,v+t*(i%2)) for i,x in enumerate(vs)]
 f.poly(part,strip+[(x,y-.012) for x,y in strip[::-1]],b,h,k)
def opener(f,u,v,z,w,h,color='skygrey',trim='alloyDark',angle=.28):
 # Hinged at top. The edge of the leaf and its stays cast a real shadow.
 def q(x,depth):return (u+x,v+depth*sin(angle),z+h-depth*cos(angle))
 a=w*.5
 pbox(f,'外翻窗', [q(-a,0),q(a,0),q(a,h),q(-a,h)],.036,(0,cos(angle),sin(angle)),color)
 for s in [-1,1]:
  f.rod('外翻窗',q(s*a,0),q(s*a,h),.028,trim,6)
  f.rod('外翻窗',(u+s*(a-.039),v-.027,z+h*.38),q(s*(a-.039),h*.87),.012,'steelBright',6)
 for y in (0,h):f.rod('外翻窗',q(-a,y),q(a,y),.032,trim,6)
def sash(f,u,v,z,w,h,n=3,rows=(.715,),glass='skygrey',trim='alloyDark',curtain=None,split=None,openAt=-1,back='inside',deep=.26,part='分格窗扇',bar=.051,detail=1):
 # The exterior plane is v. The caller supplies the masonry returns.
 front=v+.032
 if back:
  f.box('窗洞内衬',u,v-deep,z-.024,w+.031,.057,h+.048,back)
  if f.g.code=='B02':
   # Dark horizontal return to the recessed window liner.
   f.box('窗洞内衬',u,v-deep*.49,z+.008,w-.027,deep+.052,.028,back)
 if curtain:
  col=rand.choice(['ivoryVeil','sandVeil','silverVeil']) if curtain==True else curtain
  if isinstance(col,tuple):col=rand.choice(col)
  w1=w*rand.uniform(.19,.65);w2=w*rand.uniform(.11,min(.31,.95-w1/w))
  for c,wd in [(u-w/2+w1/2,w1),(u+(w-w2)/2,w2)]:
   if detail:drape(f,c,v-deep*.619,z+.016,wd,h-.024,col,max(3,round(wd*5)),t=min(.042,deep*.16))
   else:f.box('室内帘与卷帘',c,v-deep*.618,z+.013,wd,.022,h-.029,col)
 reveal(f,u,front,z,w,h,trim,bar*1.15,.118,part)
 ax=[u-w*.5+bar*.6]+[u-w*.5+t*w for t in (split or lin(0,1,n+1)[1:-1])]+[u+w*.5-bar*.6]
 ay=[z+bar*.51]+[z+h*r for r in rows]+[z+h-bar*.51]
 for x in ax[1:-1]:f.box(part,x,front+.002,z+bar,bar,.101,h-bar*2,trim)
 for y in ay[1:-1]:f.box(part,u,front+.004,y-bar/2,w-2*bar,.104,bar,trim)
 # Continuous glass behind the transoms. The opening leaf replaces its fixed pane.
 if openAt<0:
  f.box('glass',u,v,z+bar*.49,w-bar,.038,h-bar,glass)
 else:
  for j,(a,c) in enumerate(pairs(ax,False)):
   if j==openAt:
    stop=ay[1]
    opener(f,(a+c)/2,front+.037,ay[0],c-a-.027,stop-ay[0],glass,trim,.255)
    if stop<ay[-1]:f.box('glass',(a+c)/2,v,stop,c-a-.013,.038,ay[-1]-stop,glass)
   else:f.box('glass',(a+c)/2,v,ay[0],c-a-.013,.038,ay[-1]-ay[0],glass)
def curtainwall(f,u,v,z,w,h,n,m,glass='jiBlue',trim='alloyDark',bar=.051,part='幕墙压板',back=True,opens=(),shift=0):
 # Panels are individual panes with a black perimeter joint and a capping profile.
 if back:f.box('幕墙内衬',u,v-.315,z-.009,w+.026,.098,h+.025,'inside')
 shades=[glass] if isinstance(glass,str) else glass
 for i,x in enumerate(centers(u-w/2,u+w/2,n)):
  for j,t in enumerate(centers(z,z+h,m)):
   col=shades[(j+shift)%len(shades)]
   if (i,j) in opens:opener(f,x,v+.105,t-h/m*.5,w/n-.043,h/m-.018,col,trim)
   else:f.box('glass',x,v,t-h/m*.5+.006,w/n-.009,.039,h/m-.012,col)
 for x in lin(u-w/2,u+w/2,n+1):
  f.box(part,x,v+.016,z,bar,.104,h,trim)
 for y in lin(z,z+h,m+1):
  f.box(part,u,v+.019,y-bar*.47,w+.005,.105,bar*.94,trim)
def vestibule(f,u,v,b,w,h,n=6,trim='alloyLite',ink='signNavy',top=.796,back=True,pairsAt=None,push=False):
 # Sliding entry with sidelights, shoe rails, pulls and safety band.
 if back:
  f.box('门厅内进',u,v-.619,b+.012,w+.027,.095,h+.036,'inside')
  for s in (-1,1):f.box('门厅内进',u+s*w/2,v-.345,b+.009,.073,.64,h-.017,'shadowGray')
  f.box('门厅内进',u,v-.348,b-.014,w,.733,.036,'stoneEdge')
  f.box('门厅内进',u,v-.294,b+h-.095,w,.66,.121,'warmRoom')
  for t in centers(u-w*.46,u+w*.46,max(2,n//2)):
   f.box('门厅内进',t,v-.563,b+.36,w/n,.039,.637,'warmRoom')
   f.box('门厅内进',t,v-.531,b+h*.69,.28,.085,.043,'lamp')
 sash(f,u,v,b,w,h,n,(top,) if top else (),'doorsTint',trim,back=None,bar=.082,part='门厅地弹门')
 pitch=w/n;H=h*(top or 1)
 pairsAt=list(range(1,n,2)) if pairsAt==None else pairsAt
 for j,x in enumerate(centers(u-w*.5,u+w*.5,n)):
  f.box('门厅地弹门',x,v+.067,b+.024,pitch-.081,.099,.123,trim)
  if ink:
   f.box('防撞腰贴',x,v+.024,b+1.03,pitch-.084,.011,.086,ink)
   for a in [-.18,.18]:f.box('防撞腰贴',x+a*pitch,v+.03,b+1.054,pitch*.147,.008,.03,'alloyLite')
  if push and (j in pairsAt or j+1 in pairsAt):
   f.box('门厅地弹门',x,v+.153,b+.888,pitch-.067,.049,.081,trim)
 for i in pairsAt:
  for s in [-1,1]:
   x=u-w/2+i*pitch+.125*s
   for y in [.69,1.396]:f.rod('门把与五金',(x,v+.024,b+y),(x,v+.151,b+y),.019,'steelBright',9)
   f.disc('门把与五金',x,v+.148,b+.641,.026,.812,'handles' if trim=='teaBronze' else 'steelBright',12)
   f.box('门把与五金',x+s*.139,v+.099,b+H-.14,.231,.084,.076,'steelDull')
 f.box('门厅地弹门',u,v+.119,b+.012,w+.107,.261,.046,'steelBright')
def rail(f,p,q,base,top=1.02,k='steelBright',pitch=.151,solid=False,sparse=False):
 # Rail follows an arbitrary slope. Top and bottom levels are on the nosing.
 L=dist(p,q)
 if L<.12:return
 z0,z1=(base,base) if isinstance(base,(int,float)) else base
 def point(t,z=0):return (*seg(p,q,t),z0+(z1-z0)*t+z)
 for y,r in [(top,.037),(top-.122,.016),(.136,.023)]:
  if sparse and y!=top:continue
  f.rod('扶手与栏杆',point(0,y),point(1,y),r,k,10)
 steps=max(1,round(L/1.222))
 for i in range(steps+1):
  t=i/steps;x,v,z=point(t)
  f.disc('扶手与栏杆',x,v,z-.114,.032,top+.126,k,9)
  f.disc('扶手与栏杆',x,v,z-.016,.063,.062,'steelDull',10)
  if i==steps or sparse:continue
  if solid:
   p1,p2=point(t+.035/steps),point(t+.965/steps);a=unit((p[1]-q[1],q[0]-p[0],0))
   pbox(f,'栏板玻璃',[plus(p1,(0,0,.153)),plus(p2,(0,0,.153)),plus(p2,(0,0,top-.135)),plus(p1,(0,0,top-.135))],.028,a,'milk')
  else:
   n=max(2,round(L/steps/pitch))
   for j in range(1,n):
    x,v,z=point((i+j/n)/steps)
    f.disc('扶手与栏杆',x,v,z+.129,.013,top-.244,k,6)
def deck_steps(f,w,depth,b,n,riseK='stepsGray',edgeK='pebble',step=.343,ground=.024,side=True,mid=(),warning=(),railsK='steelBright',rear=-.12,plate=None,foot=True,lateral=False):
 # n risers including the first edge of the landing.
 a=depth;R=(b-ground)/n;run=step*(n-1);W=w*.5
 if foot:f.footprint(0,(rear+a+run)/2,w,a+run-rear)
 f.box('基座与台帮',0,(rear+depth)/2,-.042,w,depth-rear-.004,b-.021,riseK)
 f.box('花岗岩踏步',0,(rear+depth)/2,b-.061,w+.012,depth-rear,.061,plate or 'walkBlock')
 for i in range(n):
  v=a+i*step;z=b-i*R
  if i:
   f.box('花岗岩踏步',0,v-step*.5,-.027,w,step-.002,z-.021,riseK)
   f.box('花岗岩踏步',0,v-step*.5,z-.052,w+.012,step-.003,.052,edgeK)
  f.box('踏步滴水边',0,v+.012,z-.046,w+.013,.054,.047,edgeK)
  f.box('踏步防滑条',0,v-.038,z+.0008,w-.022,.027,.004,'slate')
  f.box('踏步防滑条',0,v-.093,z+.0008,w-.022,.023,.004,'shadowGray')
  for u in centers(-W,W,max(2,round(w/1.9)))[1:]:
   f.box('踏步分缝',u,v+.006,z-R+.008,.009,.015,R-.059,'shadowGray')
  for u in warning:
   if i%2==0:
    c='stairBlue' if riseK=='stepsRose' else 'noticeRed'
    f.box('警示贴条',u,v+.012,z-R+.012,1.074,.015,R-.063,c)
    for j in range(13):f.box('警示贴条',u+(j-6)*.068,v+.021,z-R+.028,.038,.006,.027,'whitePaint')
   else:
    f.box('警示贴条',u,v+.009,z-R+.012,1.155,.018,R-.063,'footBlack')
    for j in range(7):
     x=u+(j-3)*.157;r=z-R+.014
     uprofile(f,'警示贴条',[(x-.05,r),(x+.029,r),(x+.09,z-.051),(x+.011,z-.051)],v+.019,.008,'stairGold')
 if side:
  for s in (-1,1):
   a0=s*(W-.101)
   rail(f,(a0,a-.03),(a0,a+run),(b,ground+R),1.03,railsK)
   if lateral:rail(f,(a0,.121),(a0,a-.11),b,1.03,railsK)
 for u in mid:
  rail(f,(u,a-.034),(u,a+run),(b,ground+R),.957,'steelBright',sparse=True)
 return a+run
def drain(f,u,v,z,top,k='alloyLite',r=.071):
 f.disc('排水立管',u,v,z,r,top-z,k,12)
 for y in lin(z+.18,top-.41,max(3,round((top-z)/2.9))):
  f.disc('落水管箍',u,v,y,r+.013,.089,'steelDull',12)
  f.box('落水管箍',u,v-.098,y+.016,.073,.194,.051,'steelDull')
 f.rod('排水立管',(u,v,z+.031),(u,v+.176,z-.127),r,k,10)
def condense(f,u,v,z,s=1,side=1,anchorage=None):
 q=f.off(u,v)
 def p(u,v,h):return (u*side*s,v*s,z+h*s)
 def box(u,v,b,w,d,h,k,part='空调室外机'):q.box(part,*p(u,v,b),w*s,d*s,h*s,k)
 for t in (-.317,.317):
  if f.g.code in {'D01','D02','E15'}:
   # Bracket legs continue behind the cladding into the masonry, including
   # cases where the condenser clears an openable window or a sill.
   reach=(anchorage if anchorage else .342 if f.g.code=='D01'else .254)/s
   box(t,(.528-reach)/2,-.068,.045,.528+reach,.072,'steelDull','钢托架')
   box(t,(.052-reach)/2,-.442,.048,.052+reach,.044,'steelDull','钢托架')
   box(t,.008,-.438,.058,.052,.389,'steelDull','钢托架')
  else:box(t,.257,-.068,.045,.542,.072,'steelDull','钢托架')
  q.rod('钢托架',p(t,.03,-.416),p(t,.462,-.053),.023*s,'steelDull',6)
 box(0,.271,0,.877,.414,.591,'salt')
 box(.231,.486,.127,.018,.022,.401,'steelDull')
 box(.344,.49,.417,.153,.029,.066,rand.choice(['canopyBlue','noticeRed','teal']))
 box(0,.277,.585,.919,.468,.032,'alloyLite')
 q.rod('风扇与网罩',p(-.118,.462,.301),p(-.118,.497,.301),.246*s,'darkSill',20)
 q.rod('风扇与网罩',p(-.118,.476,.301),p(-.118,.516,.301),.064*s,'steelDull',12)
 for i in range(4):
  a=i*pi/2
  q.rod('风扇与网罩',p(-.118+.032*cos(a),.505,.301+.032*sin(a)),p(-.118+.177*cos(a+.4),.503,.301+.177*sin(a+.4)),.036*s,'shadowGray',6,.06*s)
 for j in range(-5,6):
  w=2*sqrt(.231**2-(j*.042)**2)
  box(-.118,.526,.296+j*.042,w,.015,.011,'alloyLite','风扇与网罩')
 for k in range(2):
  q.rod('空调配管',p(.37,.31,.131+k*.133),p(.574,.291,.24+k*.147),.026*s,'softPillar',7)
  q.rod('空调配管',p(.574,.291,.24+k*.147),p(.666,-.03,.367+k*.148),.026*s,'softPillar',7)
def sink(f,u,v,b,w=3.95,n=5):
 # Stainless communal troughs, backsplash, supports, waste pipe and individual swan necks.
 f.box('洗手池',u,v,b+.618,w,.479,.147,'steelDull')
 f.box('洗手池',u,v-.232,b+.668,w+.012,.076,.447,'steelBright')
 f.box('洗手池',u,v-.025,b+.766,w-.107,.374,.015,'shadowGray')
 for x in [u-(w-.044)/2,u+(w-.044)/2]:
  f.box('洗手池',x,v,b+.695,.049,.508,.122,'steelBright')
 for x in lin(u-w/2+.052,u+w/2-.052,3):
  for y in [-.204,.205]:f.box('洗手池',x,v+y,b,.044,.052,.681,'steelBright')
 f.box('洗手池',u,v+.232,b+.733,w+.009,.06,.092,'steelBright')
 f.box('洗手池',u,v-.141,b+.156,w-.065,.058,.05,'steelDull')
 for x in centers(u-w/2,u+w/2,n):
  f.disc('水龙头',x,v-.112,b+.732,.024,.266,'steelBright',9)
  f.rod('水龙头',(x,v-.125,b+.981),(x,v+.059,b+.981),.021,'steelBright',8)
  f.disc('水龙头',x,v+.043,b+.923,.023,.059,'steelBright',8)
  f.box('水龙头',x,v-.108,b+1.002,.099,.054,.018,'china')
  f.box('水龙头',x,v-.187,b+1.047,.153,.043,.061,'signNavy')
  f.disc('排水管',x,v-.081,b+.158,.032,.468,'alloyLite',9)
 f.box('排水管',u,v-.081,b+.136,w,.073,.079,'alloyLite')
def drainbox(f,u,v,w=.719,d=.312,z=.037):
 f.box('排水篦子',u,v,z-.058,w+.067,d+.067,.063,'steelDull')
 f.box('排水篦子',u,v,z+.005,w,d,.011,'black')
 n=round(w/.049)
 for x in centers(u-w/2,u+w/2,n):f.box('排水篦子',x,v,z+.016,.02,d,.005,'steelDull')
def louver(f,u,v,z,w,h,n=6,mat='steelDull',part='通风百叶',deep=.084):
 f.box(part,u,v-.058,z+.009,w-.016,.056,h-.018,'inside')
 reveal(f,u,v,z,w,h,mat,.038,.094,part)
 for t in centers(z+.037,z+h-.032,n):
  f.box(part,u,v+.012,t-.013,w-.07,deep,.026,mat)
def blueawning(f,u,v,z,w,d=.914):
 for x in lin(u-w*.46,u+w*.46,max(3,round(w/1.42))):
  f.rod('遮阳篷支架',(x,v-.024,z-.661),(x,v+d-.039,z-.29),.024,'steelDull',7)
  f.rod('遮阳篷支架',(x,v-.024,z-.024),(x,v+d-.039,z-.29),.023,'steelBright',7)
 vprofile(f,'蓝布遮阳篷',[(v-.024,z),(v+d,z-.283),(v+d,z-.332),(v-.024,z-.041)],u,w,'canopyBlue')
 f.box('蓝布遮阳篷',u,v+d,z-.452,w-.011,.039,.173,'canopyBlue')
 for x in centers(u-w/2,u+w/2,round(w/.218)):
  f.rod('蓝布遮阳篷',(x,v-.004,z+.012),(x,v+d,z-.271),.008,'china',5)
  f.box('蓝布遮阳篷',x,v+d+.021,z-.447,.015,.01,.157,'navy')
def plantbox(f,x,y,z,w,d,h,k='sunBlock',grille=True):
 q=f.off(x,y)
 q.box('屋顶机房',0,0,z,w,d,h,k)
 q.box('屋面收边',0,0,z+h-.13,w+.233,d+.22,.156,'pebble')
 q.box('屋面收边',0,0,z+h+.026,w-.178,d-.16,.046,'sheetZinc')
 if grille:
  for s in [-1,1]:
   a=q.off(0,s*d/2,0 if s>0 else pi)
   for u in centers(-w*.36,w*.36,3):louver(a,u,.044,z+h*.29,w*.23,h*.447,max(6,round(h*3)))
 q.box('屋面检修口',w*.5+.043,0,z+.02,.087,min(d*.55,1.3),min(h*.88,2.16),'lead')
def roofkit(f,w,d,h,k='gateSide',hp=.842,part='屋面女儿墙',plantMat='slabRoof',lip=.123):
 f.box('roof',0,0,h-.153,w+.009,d+.009,.196,k)
 f.box('屋面防水层',0,0,h+.043,w-.134,d-.115,.065,plantMat)
 for s in [-1,1]:
  for x,y,a,b in [(0,s*(d-.271)/2,w,.271),(s*(w-.271)/2,0,.271,d-.545)]:
   f.box(part,x,y,h+.036,a,b,hp,k)
   f.box('屋面收边',x,y,h+.033+hp,a+lip,b+lip,.081,'pebble')
  for x,y,a,b in [(0,s*(d-.715)/2,w-.7,.156),(s*(w-.715)/2,0,.156,d-.88)]:
   f.box('泛水与压顶',x,y,h+.103,a,b,.19,'sheetZinc')
 for x in centers(-w*.47,w*.47,max(2,round(w/6.6))):
  f.box('屋面伸缩缝',x,0,h+.108,.047,d-.915,.018,'shadowGray')
 for y in centers(-d*.47,d*.47,max(2,round(d/5.21))):
  f.box('屋面伸缩缝',0,y,h+.11,w-.915,.046,.018,'steelDull')
def crownlight(f,u,v,z=0,h=3.62):
 for t,r,hh,k in [(0,.148,.33,'alloyDark'),(.29,.102,.096,'steelDull'),(.341,.056,h-.731,'alloyDark'),(h-.431,.132,.097,'alloyDark')]:
  f.disc('门前庭灯',u,v,z+t,r,hh,k,12)
 f.disc('门前庭灯',u,v,z+h-.36,.123,.343,'lamp',16,.283)
 f.disc('门前庭灯',u,v,z+h-.035,.302,.079,'darkSill',16,.231)
 f.disc('门前庭灯',u,v,z+h+.039,.222,.074,'alloyDark',16,.038)
 for i in [-1,1]:
  f.rod('门前庭灯',(u,v,z+h-.424),(u+i*.284,v,z+h-.015),.017,'darkSill',7)
def vinepot(f,u,v,b,r=.371,h=.506):
 f.disc('门厅花钵',u,v,b,r*.66,h-.035,'whiteGranite',16,r*.923)
 f.disc('门厅花钵',u,v,b+h-.072,r,.082,'stoneEdge',18)
 f.disc('门厅花钵',u,v,b+h+.008,r*.874,.017,'earth',18)
 for j in range(13):
  a=j*2.399;rr=r*rand.uniform(.55,1.42);zz=rand.uniform(.331,.74)
  end=(u+rr*cos(a),v+rr*sin(a),b+h+zz*.716)
  f.rod('盆栽枝叶',(u,v,b+h),end,.015,'sage',5)
  f.g['盆栽枝叶'].ball(*f.p(*end),.169,.175,.196,rand.choice(['myrtle','privet','hedge2','sage']),6,3,.23)

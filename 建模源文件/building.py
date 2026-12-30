"""Exterior construction system. All windows, mullions, ledges and roof plant are meshes."""
from kit import *
def window(f,u,z,w,h,kind='window',frame='alu',bars=2,trim='cap',sill=True,v=0,transom=.73,detail=1,shade=None):
 if w<.05 or h<.05:return
 # Dark return, then thin glazing separated from the wall. Two raised reveal lips at either side.
 k=shade or randglass(kind)
 f.box('frame',u,v+.028,z-.055,w+.116,.068,h+.11,'gun' if kind!='mint' else 'greenframe')
 f.box('glass',u,v+.066,z,w,.039,h,k)
 if detail>=1:
  for sig in (-1,1):
   f.box('frame',u+sig*(w-.036)/2,v+.102,z-.01,.069,.10,h+.02,frame)
  for y in [z,z+h]:f.box('frame',u,v+.101,y-.032,w+.09,.103,.064,frame)
 for x in lin(u-w/2,u+w/2,bars+1)[1:-1]:f.box('frame',x,v+.104,z,.046 if bars<4 else .061,.089,h,frame)
 if transom:f.box('frame',u,v+.11,z+h*transom-.022,w,.094,.046,frame)
 if sill:f.box('frame',u,v+.13,z-.141,w+.29,.32,.099,trim)
 if detail>=2:
  for sig in (-1,1):f.box('wall',u+sig*(w+.24)*.5,v+.099,z-.13,.123,.24,h+.3,trim)
  f.box('wall',u,v+.122,z+h+.035,w+.4,.28,.15,trim)
def ac(f,u,z,side=1,v=.0,tiny=False):
 # compressor mounted over the reveal
 if not tiny:
  for t in [-.32,.32]:f.box('air',u+t,v+.25,z-.065,.041,.54,.064,'lead')
 f.box('air',u,v+.27,z,.83,.415,.544,rand.choice(['cap','alu','porcelain','linen']))
 f.box('air',u-.093*side,v+.486,z+.064,.512,.018,.419,'lead')
 if tiny:
  for j in range(2):f.box('air',u-.093*side,v+.499,z+.19+j*.16,.5,.027,.042,'alu')
 else:
  f.rod('air',(u-.093*side,v+.489,z+.27),(u-.093*side,v+.513,z+.27),.191,'gun',12)
  for j in range(4):f.box('air',u-.093*side,v+.518,z+.13+j*.096,.50,.028,.028,'alu')
  f.box('air',u+.3*side,v+.488,z+.373,.107,.016,.063,'sky')
  f.rod('air',(u+.42*side,v+.34,z+.16),(u+.64*side,v+.13,z+.5),.047,'cream',6)
def band(f,u,z,w,h,n,kind='deep',frame='inox',v=0,transom=.75,tone=False,part='frame',end=True,glass='glass'):
 # Continuous curtain wall, each bay independently glazed.
 f.box(part,u,v+.018,z-.025,w+.018,.051,h+.05,'gun')
 for t in centers(u-w/2,u+w/2,n):
  k=(tone or randglass(kind))
  f.box(glass,t,v+.055,z,w/n-.027,.047,h,k)
 for t in lin(u-w/2,u+w/2,n+1)[0 if end else 1:n+1 if end else n]:
  f.box(part,t,v+.105,z-.004,.073,.116,h+.008,frame)
 if transom:f.box(part,u,v+.107,z+transom*h-.03,w,.125,.06,frame)
 for zt in (z,z+h):f.box(part,u,v+.1,zt-.043,w,.132,.086,frame)
def entry(f,u,w=9,rise=.64,over=3.4,name='',z=0,h=3.65,frame='cap',face='limestone',letter='brass',col='square',steps=True,doorW=None,glaze='deep',signH=.65,signW=None,base='steps',led=False):
 g=f.g;f=f.off(u,0)
 q=doorW if doorW else w*.63
 if steps:
  f.box('door',0,over/2-.17,z-.016,w+.45,over+.42,rise+.016,base)
  m=max(2,round(rise/.144))
  for i in range(m):f.box('door',0,over+.205+.34*i,z-.01,w+.45,.344,max(.01,rise*(1-(i+1)/(m+1)))+.01,base)
  for s in [-1,1]:
   if rise>.61:
    f.rod('door',(s*(w*.45),over,z+rise+.89),(s*(w*.45),over+.34*m,z+.94),.046,'inox')
    for ii in [0,.5,1]:f.disc('door',s*(w*.45),over+.34*m*ii,z+rise*(1-ii),.041,.94,'inox',8)
  f.footprint(0,(over+.34*m)/2,w+.4,over+.34*m)
 y0=z+rise
 f.box('door',0,.117,y0,q+.53,.34,h-.14,'basalt')
 n=max(2,int(round(q/2.05))*2)
 band(f,0,y0+.05,q,h-.23,n,glaze,'alu',.27,.79,part='door')
 for c in centers(-q/2,q/2,n//2):
  for s in [-1,1]:
   f.box('door',c+s*.114,.493,y0+.75,.035,.045,.63,'brass')
  f.box('door',c,.437,y0+.96,2*q/n-.13,.037,.086,'teal')
 for s in [-1,1]:
  x=s*(w/2-.57)
  if col=='round':
   f.disc('door',x,over-.58,y0,.297,h,frame,20);f.disc('door',x,over-.58,y0,.396,.23,'granite',20)
  elif col=='square':
   f.box('door',x,over-.58,y0,.64,.64,h,frame);f.box('door',x,over-.58,y0,.75,.75,.36,'granite')
  elif col=='slant':f.rod('door',(x,over-.56,y0),(x+s*.9,over-.33,y0+h),.28,frame,10)
  elif col=='hung':f.rod('door',(x,.22,y0+h+1.8),(x,over*.96,y0+h+.16),.057,'inox')
  f.box('door',x,.218,y0,.5,.52,h,frame)
 f.box('door',0,over*.5,y0+h-.14,w,over+.12,.24,'cap')
 f.box('door',0,over*.5,y0+h+.103,w+.16,over+.25,.63 if not name else max(signH+.37,.73),face)
 f.box('door',0,over+.147,y0+h+.091,w+.14,.089,.074,frame)
 if name:f.text(name,0,over+.18,y0+h+.1+max(signH+.37,.73)/2,min(w*.9,signW or len(name)*signH*1.48),signH,letter)
 if led:
  f.box('door',0,over+.16,y0+h-.533,w-.82,.164,.59,'gun');f.text(led,0,over+.25,y0+h-.243,min(w-1.0,len(led)*.5),.385,'signlight','hei',.02)
def roof_flat(f,w,d,z,k='felt',cop='cap',hp=.76,over=.17,seams=True):
 f.box('roof',0,0,z-.173,w+2*over,d+2*over,.221,cop)
 f.box('roof',0,0,z+.05,w-.12,d-.12,.07,k)
 if hp>.03:
  for s in [-1,1]:
   f.box('roof',0,s*(d-.22)*.5,z+.01,w,.22,hp,cop)
   f.box('roof',s*(w-.22)*.5,0,z+.01,.22,d-.44,hp,cop)
   f.box('roof',0,s*(d-.22)*.5,z+hp+.01,w+.12,.345,.088,'edge')
   f.box('roof',s*(w-.22)*.5,0,z+hp+.01,.345,d-.56,.088,'edge')
 if seams:
  for x in centers(-w*.5+.3,w*.5-.3,max(1,int(w/6))):f.box('roof',x,0,z+.126,.036,d-.56,.017,'edge')
  for y in centers(-d*.5+.3,d*.5-.3,max(1,int(d/5))):f.box('roof',0,y,z+.125,w-.56,.03,.015,'edge')
def roof_hip(f,w,d,z,rise,k='tile',over=.68,cap='ridges',rows=True):
 if w<d:f=f.off(theta=pi/2);w,d=d,w
 w=w+over*2;d=d+over*2
 f.box('roof',0,0,z-.25,w,d,.29,'cap')
 f.box('roof',0,0,z+.04,w+.22,d+.22,.18,cap)
 a=w/2;b=d/2;end=max(.03,a-b*.84)
 g=f.g['roof']
 for s in [-1,1]:
  v=[(-a*s,-b*s,z+.2),(a*s,-b*s,z+.2),(end*s,0,z+rise),(-end*s,0,z+rise)]
  g.patch([f.p(*p)for p in v],k)
  g.patch([f.p(a*s,-b*s,z+.2),f.p(a*s,b*s,z+.2),f.p(end*s,0,z+rise)],k)
  for j in [-1,1]:f.rod('roof',(s*a,j*b,z+.2),(s*end,0,z+rise),.124,cap,7)
  if rows:
   for t in lin(.05,.961,max(4,int(b/.56))):
    W=a*(1-t)+end*t;B=b*(1-t);zl=z+.218+t*(rise-.2)
    f.box('roof',0,B*s,zl,W*2,.064,.047,cap)
    f.box('roof',W*s,0,zl,.065,B*2,.048,cap)
 f.rod('roof',(-end,0,z+rise),(end,0,z+rise),.183,cap,8)
def plant(f,x,y,z,w=6,d=4,h=2.85,k='putty',vent=True):
 q=f.off(x,y)
 q.box('plant',0,0,z,w,d,h,k);q.box('plant',0,0,z+h,w+.38,d+.38,.22,'cap');q.box('plant',0,0,z+h+.21,w-.17,d-.17,.09,'felt')
 if vent:
  q.box('plant',0,d/2+.032,z+.33,w*.65,.071,h*.58,'gun')
  for a in lin(.41,h*.58+.25,7):q.box('plant',0,d/2+.12,z+a,w*.69,.165,.058,'inox')
  q.box('plant',w/2,.0,z+.1,.19,min(1.2,d-.34),min(h-.1,2.14),'lead')
def cooler(f,u,v,z,k='alu',s=1):
 f.box('plant',u,v,z,1.72*s,1.05*s,1.2*s,k)
 for x in [-.405,.405]:
  f.disc('plant',u+x*s,v,z+1.2*s,.339*s,.065*s,'gun',10)
  for r in [-.22,0,.22]:f.box('plant',u+x*s,v+r*s,z+1.27*s,.57*s,.036*s,.019*s,'inox')
 f.box('plant',u,v+.55*s,z+.19*s,1.51*s,.062*s,.69*s,'lead')
def solar(f,x,y,z,w,d,rows=3):
 if w<1 or d<1:return
 cnt=max(2,round(w/1.43))
 part=f.g['solar']
 for j,v in enumerate(centers(y-d/2,y+d/2,rows)):
  dp=d/rows*.9;lo=z+.28;hi=lo+min(.94,dp*.32)
  for sx in lin(x-w/2+.37,x+w/2-.37,int(w//5)+2):f.box('solar',sx,v-dp*.49,z,.093,.12,hi-z,'inox')
  for s,h in [(-1,hi),(1,lo)]:f.box('solar',x,v+s*dp/2,h-.058,w+.1,.098,.118,'alu')
  for u in centers(x-w/2,x+w/2,cnt):
   w0=w/cnt
   ps=[(u-w0*.5+.025,v-dp/2,hi),(u+w0*.5-.025,v-dp/2,hi),(u+w0*.5-.025,v+dp/2,lo),(u-w0*.5+.025,v+dp/2,lo)]
   part.tube([[f.p(px,py,pz+zz)for px,py,pz in ps]for zz in [-.058,0]],rand.choice(['pv','pv','pv2']))
   f.rod('solar',(u-w0*.5,v-dp/2,hi),(u-w0*.5,v+dp/2,lo),.029,'alu',5)
  f.box('solar',x,v,(lo+hi)/2,w,.04,.04,'inox')

def facade(f,N,step=3.6,base=.4,style='plain',wall='shell',bays=0,space=3.48,pad=.65,side=False,skip=None,air=None,glass=None,vertical=False,zoffset=.0,intensity=1,drain=True):
 if f.L<=pad*2+.7:return
 fancy=style in ('stone','fine','campus','library','lecture','dorm','bright')
 old=style in ('old','ochre','classic','office','dorm','living')
 rib=style in ('campus','library','lecture','fins','office','fine','bright')
 if not bays:bays=max(1,round((f.L-2*pad)/space))
 cell=(f.L-2*pad)/bays;g=f.g
 if air is None:air=.66 if style in ('dorm','living')else .24 if old else .09
 if side:air=air*.25
 if glass is None:glass='old' if old else ('blue' if style in ('lab','bright') else 'window')
 if style in ('old','classic','ochre'):trim='ivory' if wall in ('white','porcelain','cool','shell') else 'cream'
 elif style in ('library','lecture'):trim='cream' if style=='lecture' else 'sand'
 else:trim='cap' if wall!='white' else 'pale'
 frame='alu' if style not in ('campus','fine','classic','stone','fins') else 'iron'
 inset=.084 if style in ('library','lecture') else .0
 if style in ('classic','old','ochre','living','dorm','lab','office','stone'):
  for j in range(N+1):
   z=base+step*j
   f.box('wall',0,.069,z-.098,f.L+.029,.17,.15 if j not in (0,N) else .23,trim)
   if style in ('classic','dorm','office'):f.box('wall',0,.046,z-.13,f.L+.054,.117,.036,'jamb')
 if rib:
  for j,t in enumerate(lin(-f.L*.5+pad,f.L*.5-pad,bays+1)):
   w=.29 if style in ('library','lecture','fins') else .39
   f.box('wall',t,.19,base-.16,w,.484,step*N+.48,trim if j%3 or style!='office' else wall)
   if style in ('lecture','library','fins'):f.box('wall',t-.046,.414,base-.19,.061,.075,step*N+.7,'cap')
 if style in ('stone','fine','fins'):
  for t in lin(-f.L*.5+.068,f.L*.5-.068,2*bays+1):
   f.box('wall',t,.009,base,.022,.025,step*N,'jamb')
 for i in range(N):
  z=base+i*step+zoffset
  if style in ('stone','fine','fins','lab'):
   for l in (.025,.89):f.box('wall',0,.018,z+step*l,f.L,.043,.029,'jamb')
  for j,t in enumerate(centers(-f.L*.5+pad,f.L*.5-pad,bays)):
   if skip and skip(j,i,t):continue
   W=cell*(.53 if side else .66);H=step*.524;rise=.258*step;bars=2
   if style in ('broad','campus','office','bright','library','lecture','lab'):
    W=cell*(.83 if side else .935);bars=max(2,round(W/1.22));H=step*.54;rise=step*.258
   if style=='classic':W=cell*.448;H=step*.69;rise=step*.21
   if style=='old':W=cell*.558;H=step*.52
   if style in ('fine','fins','stone'):W=cell*(.69 if style=='stone' else .79);H=step*.74;rise=step*.179;bars=max(1,round(W/1.14))
   if style in ('dorm','living'):W=cell*(.64 if style=='dorm' else .61);bars=max(2,round(W/.86));H=step*.516
   if style=='tiny':W=cell*.44;H=step*.397
   if style=='lecture':
    W=cell-.31
    if i in (1,N-1):
     # old lecture block spandrel folds
     for u in [-.25,.25]:
      c=t+u*W
      f.poly('wall',[(c-W*.25,.02),(c+W*.25,.02),(c+W*.25,.136),(c,.37),(c-W*.25,.136)],z-.57,1.52,wall)
   glassTone=None
   if style in ('library','lecture','lab','bright','campus','office','broad'):
    band(f,t,z+rise,W,H,bars,glass,frame,inset,.72)
    f.box('frame',t,.174,z+rise-.116,W+.102,.369,.086,trim)
    if style=='library' or style=='lecture' and i==N-1:f.box('frame',t,.369,z+rise+H+.24,W+.1,.78,.152,trim)
   else:
    detail=1 if fancy or style in ('ochre','office')else 0
    window(f,t,z+rise,W,H,glass,frame,bars,trim,True,inset,.72 if style not in ('old','tiny','living') else .0,detail)
   if air and rand.random()<air and i>=int(style not in ('dorm','living')):
    sideac=1 if j%2==0 else -1
    if style in ('living','dorm','office','lab','lecture','library','bright','broad') or cell-W<1.65:
     ac(f,t+sideac*min(W*.277,.906),z+max(.095,rise-.793),sideac,v=.162 if style=='lecture' else .0,tiny=intensity<1)
    else:ac(f,t+sideac*(W*.5+.448),z+rise*.9,sideac,tiny=intensity<1)
 if drain and f.L>6:
  for u in [-(f.L/2-.36),f.L/2-.36]:
   f.disc('air',u,.19,base-.22,.066,step*N+.55,'edge',7)
   for i in range(N):f.disc('air',u,.19,base+i*step+.74,.084,.116,'lead',7)
def wing(g,x,y,w,d,N,step=3.6,base=.42,style='plain',wall='shell',a=0,front='SN',sides='WE',bays=0,endbays=0,endstyle='plain',air=None,glass=None,pad=.69,skip=None,roof='flat',shade='felt',hp=.79,plantroom=None,pv=False,plinth='granite',height=0,sourceZ=0,foot=True,fascia=True,space=None):
 f=Frame(g,x,y,a,w);z=base+N*step if not height else height
 if foot:f.footprint(0,0,w,d)
 f.box('body',0,0,sourceZ-.088,w,d,z-sourceZ+.088,wall)
 if base>sourceZ and plinth:f.box('wall',0,0,sourceZ-.036,w+.201,d+.201,base-sourceZ+.081,plinth)
 if fascia:f.box('wall',0,0,z-.54,w+.158,d+.158,.19,'cap')
 fs=faces(g,x,y,w,d,a)
 if roof=='flat':roof_flat(f,w,d,z,shade,wall,hp)
 if roof=='hip':roof_hip(f,w,d,z,hp,shade)
 if roof=='low':roof_flat(f,w,d,z,shade,wall,.25,seams=False)
 if plantroom:
  if isinstance(plantroom,tuple):plant(f,plantroom[0],plantroom[1],z+.12,*plantroom[2:])
  else:plant(f,.1*w,-.22*d,z+.12,min(7,w*.45),min(4.7,d*.45),2.66,wall)
 if pv:solar(f,0,.07*d,z+.128,w*.86,d*.67,max(1,round(d/5.4)))
 for dr in front:
  neg=skip.get(dr) if skip else None
  n=bays if isinstance(bays,int) else bays.get(dr,0)
  facade(fs[dr],N,step,base,style,wall,n,space or (5.11 if style in ('library','lecture') else 3.58),pad,False,neg,air,glass)
 for dr in sides:
  neg=skip.get(dr) if skip else None
  if isinstance(endbays,dict):nb=endbays.get(dr,0)
  else:nb=endbays
  facade(fs[dr],N,step,base,endstyle,wall,nb,4.36,max(pad,.83),True,neg,air,glass)
 return fs,z
def star(f,u,z,size,v=.2,k='faceRed'):
 # Folded five-pointed metal star
 ps=[f.p(u+cos(t*pi/5+pi/2)*r,v,z+sin(t*pi/5+pi/2)*r)for t in range(10)for r in [size*(.409 if t%2 else 1)]]
 peak=f.p(u,v+.2,z)
 for j,(a,b)in enumerate(pairs(ps)):f.g['sign'].patch([peak,b,a],k if j%2 else 'wine')
def signbox(f,u,z,w,h,text,k='school',fg='white',font='hei',v=.2):
 f.box('sign',u,v,z-h/2,w,.164,h,k)
 f.box('sign',u,v+.014,z+h/2,w+.09,.26,.086,'alu')
 f.text(text,u,v+.097,z,w*.87,h*.65,fg,font,.028)
def fence(f,u,v,z,L,H,k='iron',post=2.6,pitch=.172):
 for x in lin(u-L/2,u+L/2,round(L/post)+1):f.box('rails',x,v,z,.098,.105,H+.035,k)
 for a in [.11,H-.08]:f.box('rails',u,v,z+a,L,.075,.068,k)
 for x in centers(u-L/2,u+L/2,round(L/pitch)):f.box('rails',x,v,z+.11,.031,.03,H-.164,k)
def blade(f,u,z,w,h,text,k='brass',style='kai',v=.215):
 f.text(text,u,v,z,w,h,k,style,.062)

def coursing(f,z,h,w=None,pitch=1.02,rh=1.08,v=.008,k='jamb',thick=.018):
 w=w or f.L
 for u in centers(-w/2,w/2,max(1,round(w/pitch))):f.box('wall',u,v,z,thick,.022,h,k)
 for q in centers(z,z+h,max(1,round(h/rh))):f.box('wall',0,v+.003,q,w,.024,thick,k)
def stairs(f,w,first,rise,n,depth=.35,z=0,k='steps',stringer='cap',rail=True):
 for i in range(n):
  vz=z+rise*(1-i/n)
  f.box('door',0,first+depth*(i+.5),z-.039,w,depth+.008,vz-z+.039,k)
  f.box('door',0,first+depth*(i+1),vz-.061,w+.066,.071,.062,'edge')
 if stringer:
  for sig in (-1,1):
   u=sig*(w-.21)*.5
   f.rod('door',(u,first,rise+z+.15),(u,first+n*depth,z+.15),.193,stringer,6)
   if rail:
    for x in (.28,.84,1.012):f.rod('rails',(u,first,rise+z+x),(u,first+n*depth,z+x),.036,'inox')
    for i in range(n+1):f.disc('rails',u,first+i*depth,z+rise*(1-i/n),.03,.992,'inox',6)
 f.footprint(0,first+n*depth*.5,w+.2,n*depth)
def vault(f,w,d,z,h,part='roof',top='skylight',rim='alu',n=17,m=8,frame=.074,lattice=True):
 def pt(i,j,raiseZ=0):return f.p((i/n-.5)*w,(j/m-.5)*d,z+h*(1-(i/n*2-1)**2)+raiseZ)
 for j in range(m+1):
  if j in (0,m) or lattice:
   for i in range(n):
    f.g[part].rod(pt(i,j,.073),pt(i+1,j,.073),frame*1.45 if j in (0,m) else frame,rim,6)
    if j in (0,m):
     f.g[part].rod(pt(i,j,-.13),pt(i+1,j,-.13),frame*1.28,rim,6)
     f.g[part].rod(pt(i,j,-.13),pt(i+1,j,.08),frame*.65,rim,6)
  if j<m and top:
   for i in range(n):
    f.g[part].patch([pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)],top)
 for i in range(n+1):
  f.g[part].rod(pt(i,0,.05),pt(i,m,.05),frame*1.62 if i in (0,n)else frame*.8,rim,7)
def glasswall(f,w,z,h,nu,nz,kind='blue',tone=None,v=0,frame='iron',vthick=.067,joint=.053,part='glass'):
 # high-rise curtain glazing
 f.box(part,0,v+.016,z-.006,w+.035,.047,h+.012,'black')
 for j,zt in enumerate(centers(z,z+h,nz)):
  tone0=tone or randglass(kind)
  for i,x in enumerate(centers(-w*.5,w*.5,nu)):
   color=tone0 if tone or rand.random()<.78 else randglass(kind)
   f.box(part,x,v+.06,zt-h/nz*.5,w/nu-.014,.057,h/nz-.01,color)
 for x in lin(-w*.5,w*.5,nu+1):f.box('frame',x,v+.121,z,vthick,.122,h,frame)
 for t in lin(z,z+h,nz+1):f.box('frame',0,v+.104,t-.5*joint,w,.092,joint,frame)
def doors(f,w,z,h,v=.13,pairs=3,key='mint',frame='alu'):
 band(f,0,z,w,h,pairs*2,key,frame,v,.86)
 for c in centers(-w*.5,w*.5,pairs):
  for s in (-1,1):f.box('door',c+s*.091,v+.212,z+.7,.04,.079,.73,'brass')
  f.box('door',c,v+.182,z+.94,w/pairs-.072,.035,.094,'teal')
def finial(f,x,v,z,h,c='inox',r=.055):
 f.disc('metal',x,v,z,r*1.8,h*.29,c,8)
 f.disc('metal',x,v,z,r,h,c,7,r*.34)

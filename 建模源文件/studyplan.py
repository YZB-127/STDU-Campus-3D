"""30 seconds. Schedule for the architectural study, independently editable in Blender."""
import numpy as np
from math import sin,cos,pi,hypot,radians
from linework import read_models
FPS=24;SECONDS=30;END=FPS*SECONDS
def f(t):return max(1,min(END,1+round(FPS*t)))
def ease(x):
 x=min(1.,max(0.,x));return x*x*x*(10+x*(6*x-15))
# Smooth, non-overshooting cubic camera track. Time, campus E,S,Z, azimuth/elevation, image width in metres.
CAMERA=[
 (0.00,334,-22,0,0,89.95,1512),
 (1.79,334,-22,0,0,89.95,1485),
 (3.33,309,-13,0,-3,81,1379),
 (5.63,35,1,17,-19,48,641),
 (7.42,-13,16,24,-27.5,34.1,447),
 (8.84,27,126,12,-19,36.1,401),
 (10.81,142,182,11,-5.1,39.6,407),
 (12.67,176,100,10,3.4,48.3,468),
 (14.32,225,16,12,8.6,43.7,518),
 (16.71,346,10,25,19,34.1,447),
 (17.72,374,29,20,23,34.9,451),
 (19.79,465,114,15,30.9,40,538),
 (21.59,530,41,11,28.3,45,625),
 (23.42,605,-112,11,26,39,811),
 (25.67,405,-41,11,14.25,42,1322),
 (28.86,333,-21,11,4.1,39,1530),
 (30,333,-21,11,3.4,38.75,1536)]
def poses():
 # Piecewise cubic Hermite, shape-preserving slopes at extrema.
 q=np.array(CAMERA);x=q[:,0];Y=q[:,1:];h=np.diff(x)
 v=np.diff(Y,axis=0)/h[:,None];d=np.zeros_like(Y)
 for i in range(1,len(Y)-1):
  a,b=v[i-1],v[i];ok=a*b>0
  pa,pb=2*h[i]+h[i-1],h[i]+2*h[i-1]
  d[i,ok]=(pa+pb)/(pa/a[ok]+pb/b[ok])
 for j in range(1,END+1):
  t=(j-1)/FPS;i=max(0,min(len(h)-1,x.searchsorted(t)-1))
  w=(t-x[i])/h[i];e=w*w*(3-2*w)
  arr=Y[i]*(1-e)+Y[i+1]*e+h[i]*w*(1-w)*((1-w)*d[i]-w*d[i+1])
  E,S,Z,az,alt,width=map(float,arr);az=radians(az);alt=radians(alt)
  r=1740+width*.25
  pos=(S+r*cos(alt)*cos(az),E+r*cos(alt)*sin(az),Z+r*sin(alt))
  yield j,pos,(S,E,Z),width
PLAN={
 'W09':(3.4,1.04),'W06':(4.06,1.18),'W01':(4.51,2.61),'W10':(4.9,1.04),'W05':(5.29,2.27),'F03':(5.92,1.79),'F04':(6.162,2.12),'F05':(6.43,1.86),
 'G01':(8.34,1.21),'G02':(7.96,1.54),'G03':(7.6,1.42),'G04':(7.24,1.33),'G05':(7.94,1.24),'G06':(6.91,1.34),
 'A01':(8.52,1.37),'A02':(9.12,1.88),'A03':(8.64,1.75),'A04':(8.93,1.73),'A05':(9.71,1.93),
 'H01':(10.81,1.38),'C01':(11.43,1.72),'C02':(11.86,1.92),'C03':(12.32,1.87),
 'C04':(12.83,1.92),'C05':(12.58,1.9),'B01':(12.36,2.16),'B02':(14.09,2.99),'B03':(13.42,2.23),
 'B04':(14.89,1.86),'B05':(15.14,1.9),'B06':(13.15,1.43),
 'D01':(17.23,2.53),'D02':(17.69,1.59),'D05':(16.31,1.6),'D03':(15.99,1.47),'D04':(16.31,1.49),
 'L08':(6.18,1.38),'N05':(22.01,1.74),'N04':(21.52,2.98),'N06':(22.15,1.9),'N08':(23.36,1.58),
 'R03':(24.13,1.4),'R04':(24.43,1.45)
}
TITLES=[(0,'总图落笔'),(3.44,'西门与西操场'),(5.66,'十八栋和科技实验楼'),(7.6,'实训场'),(8.52,'南门、一教'),(10.81,'沁园与图书馆'),(13.42,'科研楼'),(14.11,'基础教学大楼'),(17.23,'春晖楼'),(19.78,'学生公寓'),(21.64,'东门路与家属区'),(24.5,'校园林荫'),(28.1,'校本部全景')]
def schedule(code,x,y):
 if code in PLAN:return PLAN[code]
 if code=='N07':return None
 k=code[0];i=int(code[1:3])
 if k=='F':return (7.02+.596*i,1.86)
 if k=='M':return (9.93+1.13*i,2.1)
 if k=='N':return (20.76+i*.414,2.14)
 if k=='D':return (15.42+.202*i,1.87)
 if k=='E':return (18.16+.123*i,1.91)
 if k=='H':return (8.34+.022*min(x,570)+.13*i,1.12)
 if k=='J'and i>=2:return (12.11+1.02*i,1.26)
 if code in ['K06','L06','L07']:return (19.51+.32*i,1.35)
 if code in ['R01','R02']:
  # Local tree groups fill from the western boundary to the northeast.
  return (22.96+min(3.74,max(0,(x+203)/1168*3.75))-.29*(y-87)/255,1.52)
 return None
def clusters(v,t):
 # Canonical positions join the split colour boundaries. An entire trunk and its crown
 # always get one time index, so no clipped fragments can appear over the final canopy.
 xyz=np.ascontiguousarray(v);_,p=np.unique(xyz.view('V12'),return_inverse=True)
 p=p.reshape(-1)
 faces=p[t];comp=np.arange(p.max()+1,dtype='i')
 for i in range(36):
  low=comp[faces].min(axis=1);before=comp.copy()
  for j in range(3):np.minimum.at(comp,faces[:,j],low)
  comp=comp[comp]
  if np.array_equal(before,comp):break
 assert np.all(comp[faces]==comp[faces[:,0]][:,None])
 _,which,ids,counts=np.unique(comp[faces[:,0]],return_index=True,return_inverse=True,return_counts=True)
 ids=ids.reshape(-1)
 mn=np.full((len(counts),3),np.inf);mx=-mn.copy()
 for j in range(3):
  pts=v[t[:,j]]
  np.minimum.at(mn,ids,pts);np.maximum.at(mx,ids,pts)
 centers=(mn+mx)*.5;order=np.argsort(which)
 trunk=(counts==12)&((mx[:,0]-mn[:,0])<.59)&((mx[:,2]-mn[:,2])<.59)
 left=order[:-1];right=order[1:];mask=trunk[left]&(~trunk[right])
 centers[left[mask]]=centers[right[mask]]
 group=np.floor((centers[:,0]+240)/64).astype('i')*4+np.clip(np.floor((centers[:,2]+378)/186).astype('i'),0,3)
 for k in sorted(set(group)):
  ix=np.flatnonzero(group[ids]==k)
  used,ind=np.unique(t[ix],return_inverse=True)
  yield int(k),used,ind.reshape(-1,3)
def packets():
 for key,title,v,t,col in read_models(colors=True):
  if key in ['R01','R02']:
   total=0
   for n,ids,tri in clusters(v,t):
    total+=len(tri)
    yield key,title+'  ·  '+str(n).zfill(2),v[ids],tri,col[ids]
   assert total==len(t)
  else:yield key,title,v,t,col
if __name__=='__main__':
 q=[(code,len(v),len(t))for code,title,v,t,col in packets()]
 print(len(q),len(set(c for c,_,_ in q)),sum(s for _,s,_ in q),sum(t for _,_,t in q))
 print('poses',len(list(poses())))

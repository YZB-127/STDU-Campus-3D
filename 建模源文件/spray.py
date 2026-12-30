"""Geometric leaf fans for the linked trees. The core is kept small to transmit sky light."""
from kit import *
def tuft(m,r,p,rad,coat,n=8,layers=4,drapes=31):
 x,y,z=p;rx,ry,rz=rad;draw=r.uniform;theta=draw(0,TAU)
 index0=len(m.v)//3;base=draw(.875,1.098)
 fir=coat in ('cedar','cedarB','fir')
 def col(i):return coat+str(max(1,min(5,i)))
 # Inside clusters are darker and substantially smaller than the leafy fringe.
 n,layers=7,4
 for j in range(layers+1):
  lat=(-.434+.881*j/layers)*pi
  for i in range(n):
   a=(i+.441*(j%2))*TAU/n+theta
   d=draw(.384,.79)*base
   m.v.extend((y+ry*d*cos(lat)*sin(a),x+rx*d*cos(lat)*cos(a),z+rz*sin(lat)*draw(.373,.719)))
 m.face(range(index0+n-1,index0-1,-1),col(1))
 for j in range(layers):
  for i in range(n):
   a=index0+j*n+i;b=index0+j*n+(i+1)%n
   c=1+int(1.78*(j+.3)/layers)+r.choice([0,0,1])
   m.face([a,b,a+n],col(c));m.face([b,b+n,a+n],col(c+1))
 m.face(range(index0+n*layers,index0+n*layers+n),col(3))
 # Slightly tilted fans overlap the folded inner crown and project out to finer leaves.
 count=round((1.897 if fir else 1.86)*drapes)
 for j in range(count):
  a=2.39996*j+theta+draw(-.33,.33);lat=draw(-1.232,1.37)
  direction=cos(lat);spread=draw(.541,1.095)*base
  ang=a+draw(-.35,.36);dx=cos(a)*rx*direction;dy=sin(a)*ry*direction;dz=rz*sin(lat)
  p0=(x+.31*dx,y+.31*dy,z+.369*dz);p1=(x+dx*spread,y+dy*spread,z+dz*spread)
  w=draw(.123,.231) if not fir else draw(.086,.175)
  if rx<.662:w*=.861
  b=draw(-1.11,.974)
  s=sin(a)*w*cos(b);c=cos(a)*w*cos(b);hh=sin(b)*w
  mix=r.choice([1,2,2,2,2,3])+round(sin(lat))
  m.patch([p0,(p1[0]+s,p1[1]-c,p1[2]+hh),(p1[0]-s,p1[1]+c,p1[2]-hh)],col(mix))
  for l in range(6 if not fir else 7):
   ratio=draw(.629,1.057);th=ang-1.51+l*.623+draw(-.32,.31)
   co=cos(th);si=sin(th)
   w0=draw(.061,.126) if not fir else draw(.039,.082)
   length=w0*draw(1.64,2.79) if not fir else w0*draw(3.41,5.364)
   h=draw(-.122,.183) if not fir else draw(-.095,.106)
   tilt=draw(-1.05,1.236);sinb=sin(tilt);sw=w0*cos(tilt)*si;cw=w0*cos(tilt)*co
   t0=(x+dx*spread*ratio,y+dy*spread*ratio,z+dz*spread*ratio)
   midX=t0[0]+co*length*.57;midY=t0[1]+si*length*.57;midZ=t0[2]+h*.731
   c0=mix+r.choice([0,0,1,1,1,2])
   m.patch([t0,(midX+sw,midY-cw,midZ-w0*sinb),(t0[0]+co*length,t0[1]+si*length,t0[2]+h),(midX-sw,midY+cw,midZ+w0*sinb)],col(c0))

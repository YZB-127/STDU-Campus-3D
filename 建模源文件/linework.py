"""Recover a compact architectural line plan from the offline GLB, in campus coordinates.
The exported points feed the interactive model sequence in the local viewer.
"""
from pathlib import Path
import sys,struct,json,mmap,collections,math
import numpy as np
root=Path(__file__).resolve().parent.parent;pub=root/'成果'
glb=pub/'铁大校本部_轻量版.glb'
def read_models(colors=False):
 with glb.open('rb')as fp:
  magic,ver,size,mlen,jmagic=struct.unpack('<4sIII4s',fp.read(20))
  assert magic==b'glTF' and ver==2 and jmagic==b'JSON'
  spec=json.loads(fp.read(mlen));start=fp.tell()+8
  data=mmap.mmap(fp.fileno(),0,access=mmap.ACCESS_READ)
  def mapping(index):
   a=spec['accessors'][index];view=spec['bufferViews'][a['bufferView']]
   dtype={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]
   count=a['count']
   off=start+view.get('byteOffset',0)+a.get('byteOffset',0)
   nc={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
   return np.frombuffer(data,dtype,count*nc,off).reshape((-1,max(3,nc)))
  for n in spec['nodes']:
   shape=spec['meshes'][n['mesh']]['primitives'][0]
   v=mapping(shape['attributes']['POSITION']);tri=mapping(shape['indices'])
   if colors:
    yield n['extras']['code'],n['extras']['title'],v,tri,mapping(shape['attributes']['COLOR_0'])
   else:yield n['extras']['code'],n['extras']['zone'],v,tri
def study(codes):
 for key,zone,v,t in read_models():
  if key not in codes:continue
  a=v[t];z=a[:,:,1];d=np.ptp(z,axis=1)
  vec=a[:,1]-a[:,0];vec2=a[:,2]-a[:,0]
  area=abs(vec[:,0]*vec2[:,2]-vec[:,2]*vec2[:,0])*.5
  sel=(area>.785)&(d<.03)
  heights=z[sel,0].round(2);count=collections.Counter()
  for h,x in zip(heights,area[sel]):count[float(h)]+=int(round(x))
  print(key,len(t),sel.sum(),[('%g'%h,int(n))for h,n in count.most_common(9)])
if __name__=='__main__'and '--stats'in sys.argv:study(sys.argv[2:])

def generate():
 import shapely as sh
 from shapely import Polygon
 out=[]
 def lines(key,p,ink,minor=7,eps=.37):
  # Suppress thin roof artifacts while preserving original courtyards and stair landings.
  if p.is_empty or p.area<minor:return
  if not p.is_valid:p=sh.make_valid(p)
  p=p.simplify(eps,preserve_topology=True)
  def rings(q):
   if q.geom_type=='Polygon':
    if q.area<minor:return
    for r in [q.exterior,*q.interiors]:
     if r.length<6 or Polygon(r).area<minor:continue
     a=np.array(r.coords).round(2).ravel().tolist()
     out.append([key,ink,a])
   elif hasattr(q,'geoms'):
    for v in q.geoms:rings(v)
  rings(p)
 def clean(tris,r=.24):
  if not len(tris):return Polygon()
  geom=sh.union_all(sh.polygons(tris),grid_size=.02)
  if r:geom=geom.buffer(r,join_style='mitre').buffer(-r,join_style='mitre')
  return geom
 manifest=json.loads((root/'工作'/'构件'/'manifest.json').read_text('utf8'))
 qs={g['code']:g for g in manifest['groups']}
 # Plan perimeter, followed by pavements, the pitched roofs and tree crowns.
 def edge(s):return -245.85-(s+146.08)*.14685-1.36
 lines('L01',Polygon([(edge(-196.5),-196.5),(662.8,-196.5),(662.8,329.5),(edge(329.5),329.5)]),0)
 lines('N07',Polygon([(-117.77,-196.5),(-77.8,-374.3),(987.173,-374.3),(987.173,-138.82),(662.8,-138.82),(662.8,-196.5)]),0)
 for key,zone,v,t in read_models():
  if key.startswith('R')or key in ('K01','K02','K04','K06','N08','L02','L01','L07'):continue
  g=qs.get(key,{})
  a=v[t];z=a[:,:,1];d=np.ptp(z,axis=1)
  vec=a[:,1]-a[:,0];vec2=a[:,2]-a[:,0]
  area=abs(vec[:,0]*vec2[:,2]-vec[:,2]*vec2[:,0])*.5
  flat=d<.037;level=z.mean(axis=1);xy=a[:,:,[0,2]].astype('float64')
  def draw(cond,color,r=.26,minor=6,eps=.38):
   sel=cond & (area>.032)
   if not np.any(sel):return
   p=clean(xy[sel],r)
   lines(key,p,color,minor,eps)
  if key=='J01':
   draw(flat&(level<-.054)&(level>-.086),1,.78,70,.6)
   draw(flat&(level>.001)&(level<.025),2,.72,80,.6)
  elif key=='N07':
   draw(flat&(level>-.125)&(level<.157)&(area>2),1,.79,50,.61)
  elif key=='W09':
   # The primary track, pitch and north practice courts come directly from the user's west model.
   # The track is a batch of thin, raised marks. Its measured arcs are reconstructed
   # from the outermost stripe above z=-.107 and the tangent points on either side.
   track=v[v[:,1].round(3)==-.107][:,[0,2]]
   xmin,ymin=track.min(0).astype('float64');xmax,ymax=track.max(0).astype('float64')
   axis=(xmax+xmin)*.5;cy=.5*(ymin+ymax);radius=.5*(xmax-xmin)
   center=sh.LineString([(axis,ymin+radius),(axis,ymax-radius)])
   for offset,color in [(0,4),(4.81,2),(9.68,3)]:lines(key,center.buffer(radius-offset,quad_segs=23),color,7,.13)
   lines(key,sh.Point(axis,cy).buffer(9.15,quad_segs=19),1,5,.18)
   for offset in (-1,1):
    y=cy+52.5*offset
    lines(key,sh.box(axis-20.1,y-16.5*offset,axis+20.1,y),2)
   out.append([key,2,[float(axis-33.99),float(cy),float(axis+33.99),float(cy)]])
   for h in (-.2,-.1,-.06,-.03,0,.01,.03,.06,.08,.1,.11,.12,.13):
    draw(flat&(np.abs(level-h)<.0051)&(area>1.3),1 if h<=0 else 2,.235,34,.3)
  elif key in ('W07','W08','L03','L04','L05','W02'):
   a0=flat&(area>5)
   draw(a0,1,.2,35)
   if key in ('L05','W08'):draw(a0&(level>1.03),3,.23,4)
   if key=='L04':draw(a0&(level>6.),4,.24,4)
   if key=='L03':draw(a0&(level>-.2),3,.23,24)
   if key=='W07':draw(a0&(level>-.15),3,.23,12)
  elif key=='K03':
   draw(flat&(area>.3)&(level>.03),2,.76,31,.532)
  elif key.startswith('J'):
   draw(flat&(area>1.9)&(level>.022),1,.18,9)
   draw(flat&(level>.04)&(level<.29),2,.19,8)
  elif key.startswith('H'):
   draw(flat&(area>.255)&(level>-.05),2,.38,9)
   draw((area>.098)&(level>.62),4,.42,6)
  elif key[0]in 'ABCDEFMWN' or key in ('G02','G03','G04','G05','G06','G01','L08'):
   if g.get('footprints') and key not in ['G01','G03','G04']:
    outlines=sh.union_all([sh.make_valid(Polygon(poly))for poly in g['footprints']],grid_size=.05)
    lines(key,outlines.buffer(.5,join_style='mitre').buffer(-.5,join_style='mitre'),4,8,.195)
   height=max(1.28,float(level.max())*.175)
   high=level>height
   draw(high&(area>.187),4,.43,10,.266)
   if key[0]not in 'MN':
    draw(flat&(level>max(1.33,float(level.max())*.762))&(area>1.04),3,.57,13,.383)
    if key in ['A01','A02','B02','B03','D01','C01','W01','W05','W06']:
     draw(flat&(level>.16)&(level<min(height,3.6))&(area>.36),2,.28,12,.387)
 # Thin edge seams in the turf, goal lines and forecourt.
 out.sort(key=lambda item:({0:0,1:1,2:2,3:4,4:3}[item[1]], min(item[2][::2]),min(item[2][1::2])))
 subset=[(k,i,[int(round(v*50))for v in a])for k,i,a in out]
 p=Path(__file__).resolve().parent/'导览'/'轮廓.json'
 p.write_text(json.dumps(subset,ensure_ascii=False,separators=(',',':')),'utf8')
 counts=collections.Counter(k for k,_,_ in subset)
 print('vector plan',p.stat().st_size,'bytes',len(counts),'groups',len(subset),'paths',sum(len(a)//2-1 for _,_,a in subset),'edges')
 print(counts.most_common(7))
if __name__=='__main__' and '--stats' not in sys.argv:generate()

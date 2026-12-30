"""Sky visibility on the portable landmarks. Uses only NumPy and Blender's BVH.
Cache is tied to the compacted positions, indices and base colours, so changing
the source mesh cannot carry an old lighting result into another building.
"""
from pathlib import Path
import numpy as np,hashlib,math,os,time
here=Path(__file__).resolve().parent
store=here.parent/'工作'/'导出缓存'/'楼体遮蔽'
def identity(key,geom):
 h=hashlib.sha256(Path(__file__).read_bytes())
 for a in geom:h.update(a.tobytes(order='C'))
 return store/(key+'_'+h.hexdigest()+'.npy')
def read(key,geom):
 f=identity(key,geom)
 if not f.exists():raise FileNotFoundError('请先用 Blender 执行 atlasmesh.py -- --tessellate。缺少 '+key+' 的顶点色。')
 c=np.load(f,allow_pickle=False)
 assert c.shape==geom[2].shape and c.dtype==np.uint8
 return c
def shade(key,geom,colors,palette):
 from mathutils import Vector
 from mathutils.bvhtree import BVHTree
 start=time.perf_counter()
 dst=identity(key,geom)
 if dst.is_file():return
 dst.parent.mkdir(exist_ok=True,parents=True)
 pos,tri,c=geom
 mesh=BVHTree.FromPolygons(pos.tolist(),tri.tolist(),all_triangles=True)
 a,b,d=pos[tri[:,0]],pos[tri[:,1]],pos[tri[:,2]]
 normals=np.cross(b-a,d-a)
 mag=np.linalg.norm(normals,axis=1)
 # Use surface area for the outward direction but reduce the weight of large spans.
 weight=np.maximum(mag,.000005)**-.36
 normals*=weight[:,None]
 ns=np.zeros_like(pos)
 for i in range(3):np.add.at(ns,tri[:,i],normals)
 ns/=np.maximum(1e-9,np.linalg.norm(ns,axis=1))[:,None]
 rays=[]
 # Low and high rings are offset so that bands and awnings both cast a soft shade.
 for n,t,phase in [(9,.068,.43),(8,.434,.115),(6,.797,.33),(3,1.235,.82)]:
  co,si=math.cos(t),math.sin(t)
  for i in range(n):
   a=phase+math.tau*i/n
   rays.append(Vector((co*math.sin(a),si,co*math.cos(a))))
 rays.append(Vector((0.,1.,0.)))
 cast=mesh.ray_cast
 direct=Vector((-.725,1.32,.61)).normalized()
 result=np.ones(len(pos),dtype='f')
 for i,(p,nrm) in enumerate(zip(pos,ns)):
  n=Vector(nrm)
  if n.length_squared<.4:continue
  origin=Vector(p)+n*.017
  vis=0.;weight=0.
  for dr in rays:
   k=n.dot(dr)
   if k<=.01:continue
   k=.165+.835*k
   weight+=k
   distance=cast(origin+dr*.009,dr,7.65)[3]
   if distance is not None:vis+=k*max(0.,1.-distance/7.65)**1.53
  if weight:
   # The campus model is reused under arbitrary lighting. Bake contact only,
   # retaining a large diffuse floor so that occluded objects remain readable.
   lost=vis/weight
   sun=max(0.,n.dot(direct))
   blocked=sun>.051 and cast(origin,direct,9.3)[3]!=None
   result[i]=max(.47,1.-.494*lost-(.11 if blocked else 0.))
 coded=lambda arr:(arr[...,0].astype('u4')<<16)+(arr[...,1].astype('u4')<<8)+arr[...,2].astype('u4')
 keys=coded(c);table={k:coded(v) for k,v in palette.items()}
 col=c.astype('f')
 sky=np.asarray([.56,.82,1.11],'f');street=np.asarray([.245,.379,.397],'f')
 y=pos[:,1]
 elevation=np.clip((y-.4)/max(6.,float(y.max())*.59),0.,1.)
 # Non-transmitting approximation for GLB panes. Sky tint at roof level and a
 # darker street reflection at the foot. The native project retains interior layers.
 for k,hx in table.items():
  if k not in colors:continue
  if colors[k][1] not in ('glass','windowpanes','lettering','screenled'):continue
  flag=keys==hx
  if not flag.any():continue
  if colors[k][1] in ('lettering','screenled'):
   result[flag]=.91+.09*result[flag];continue
  if k in ('clockPane','milk'):continue
  if k in ('doorsTint','shop','clearSky'):
   col[flag]=[10,23,26] if k=='shop'else [17,31,37]
   col[flag]*=1.+.134*(y[flag,None]-3.)/3.
  else:
   z=(.392+.608*elevation[flag,None])
   col[flag]*=street*(1-z)+sky*z
   if k in ('jiBlue','jiLake','jiSilver','jiSash','willowTint','skygrey','stairGlass'):
    col[flag]*=.76
   if k=='jadePane':col[flag]*=np.array([.85,1.54,1.055],dtype='f')
   if k=='springPane':col[flag]*=np.array([.92,1.35,.931],dtype='f')
 # A small ambient contribution on the lower surfaces avoids crushing dark glyphs.
 col=np.rint(col*result[:,None]).clip(0,255).astype('u1')
 assert np.isfinite(pos).all() and col.shape==c.shape
 tmp=dst.with_suffix('.part')
 with tmp.open('wb')as f:np.save(f,col,allow_pickle=False)
 os.replace(tmp,dst)
 print('Baked',key,len(col),'vertices, mean visibility',round(float(result.mean()),3),'time',round(time.perf_counter()-start,2),'s',flush=True)

"""Read only the user's modeled calligraphic title for the off-model miniature caption."""
from pathlib import Path
import bpy as b,json,numpy as np
here=Path(__file__).resolve().parent
o=next(o for o in b.data.objects if o.name.startswith('L  ·  题字'))
v=np.array([tuple(x.co)for x in o.data.vertices])
v=v[:,[0,2,1]];v[:,2]*=-1
fa=[list(p.vertices)for p in o.data.polygons]
edges=np.asarray([e.vertices[:] for e in o.data.edges])
x=v[:,0];mn,mx=min(x),max(x);pitch=(mx-mn)/7
xx=np.linspace(mn,mx,8)
for j in range(1,7):
 cand=np.linspace(xx[j]-.32*pitch,xx[j]+.32*pitch,105)
 lo=np.min(x[edges],axis=1);hi=np.max(x[edges],axis=1)
 cuts=[np.sum((lo<a)&(hi>a))*.2+abs(a-xx[j]) for a in cand]
 xx[j]=cand[np.argmin(cuts)]
glyphs=np.digitize(x,xx[1:-1])
for i in range(7):
 sel=glyphs==i
 if not np.any(sel):continue
 ctr=np.mean([x[sel].min(),x[sel].max()])
 x[sel]=(x[sel]-ctr)*.976+(i-3)*1.31
v=(v-(v.max(0)+v.min(0))*.5)/np.maximum(np.ptp(v,axis=0),.0001)
p=here/'校名笔画.json';p.write_text(json.dumps({'xyz':v.round(6).tolist(),'faces':fa},ensure_ascii=False,separators=(',',':')),'utf8')
print('title',o.name,len(v),len(fa),p.stat().st_size)

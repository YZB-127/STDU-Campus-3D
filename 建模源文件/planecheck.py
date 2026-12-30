"""Check front-facing coplanar overlaps in box-based façade parts."""
from pathlib import Path
import numpy as np
from collections import Counter,defaultdict
import sys,json,itertools
import shapely as sh
from shapely import Polygon
d=Path(__file__).resolve().parent.parent/'工作'/'构件'
specs=json.loads((d/'manifest.json').read_text('utf8'))
def gather(g,allow=None):
 vs=[];ids=[];ms=[]
 for mesh in g['meshes']:
  if allow is not None and mesh['id']not in allow:continue
  with np.load(d/mesh['file'])as q:
   sel=np.where(q['cnt']==4)[0]
   if not len(sel):continue
   points=q['v'][q['ind'][(q['cnt'].cumsum()[sel,None]-4)+np.arange(4)]];vs.append(points)
   ids.extend([(mesh['id'],int(i))for i in sel]);ms.extend(mesh['mats'][j]for j in q['mat'][sel])
 return np.concatenate(vs,axis=0).astype('d'),ids,ms
def contacts(vs,ids,ms,precision=.0001):
 n=np.cross(vs[:,1]-vs[:,0],vs[:,2]-vs[:,0]);ln=np.linalg.norm(n,axis=1);nn=n/np.maximum(ln[:,None],1.e-9)
 cent=vs.mean(1)
 dd=np.sum(nn*cent,axis=1)
 planes=np.column_stack([np.round(nn,4),np.rint(dd/precision)])
 uni,ix,ct=np.unique(planes,return_inverse=True,return_counts=True,axis=0)
 order=np.argsort(ix)
 low=vs.min(axis=1);hi=vs.max(axis=1)
 starts=ct.cumsum()-ct
 for t in np.where(ct>1)[0]:
  sub=order[starts[t]:starts[t]+ct[t]]
  axis=np.argmax(np.abs(uni[t,:3]));axes=[(axis+1)%3,(axis-1)%3];a,b=axes
  if len(sub)>80:
   shapes=sh.box(low[sub,a],low[sub,b],hi[sub,a],hi[sub,b])
   p,q=sh.STRtree(shapes).query(shapes)
   sel=p<q
   i=sub[p[sel]];j=sub[q[sel]]
  else:
   p,q=np.triu_indices(len(sub),k=1);i=sub[p];j=sub[q]
  take=(np.minimum(hi[i,a],hi[j,a])-np.maximum(low[i,a],low[j,a])>precision)&(np.minimum(hi[i,b],hi[j,b])-np.maximum(low[i,b],low[j,b])>precision)
  for ii,jj in zip(i[take],j[take]):
   ar0=Polygon(vs[ii][:,axes]);ar1=Polygon(vs[jj][:,axes])
   if not ar0.is_valid or not ar1.is_valid:continue
   a=ar0.intersection(ar1)
   if a.area<.000004:continue
   yield ii,jj,a.area,axis
if __name__=='__main__':
 args=sys.argv[1:] or ['A01','A02','H06']
 for g in specs['groups']:
  if g['code']not in args:continue
  if g['code']=='A02' and not 'all'in args:allow={'body','roof'}
  elif g['code']=='H06':allow={'纪念方石','浮雕','铭文位置','碑座'}
  else:allow=None
  vs,ids,ms=gather(g,allow);hits=list(contacts(vs,ids,ms))
  print(g['code'],len(hits),'overlaps of which',sum(ms[i]!=ms[j] for i,j,*_ in hits),'mixed')
  off=np.asarray(g['at'])[[1,0,2]];seen=Counter()
  for i,j,area,axis in hits:
   a,b=sorted([ids[i][0]+' '+ms[i],ids[j][0]+' '+ms[j]])
   k=(a,b,axis)
   seen[k]+=1
   if seen[k]<=1 and len(seen)<20:
    print(a,b,ids[i][1],ids[j][1],round(area,4),axis,*[(vs[idx].mean(0)+off).round(4).tolist()for idx in [i,j]])

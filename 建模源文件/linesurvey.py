import bpy as b
import numpy as np
for o in b.context.scene.objects:
 if o.type!='MESH' or not o.name.startswith(('V  ·  接触线','W  ·  接触线','S  ·  无砟','S  ·  高铁','V  ·  双侧','W  ·  跨线')):continue
 v=np.array([tuple(o.matrix_world@q.co) for q in o.data.vertices]);th=-.1767847 if not o.name.startswith('W') else -.14581
 t=v[:,0]*np.cos(th)+v[:,1]*np.sin(th)
 s=v[:,1]*np.cos(th)-v[:,0]*np.sin(th)
 v=np.stack((t,s,v[:,2]),axis=1)
 print(o.name, v.shape, np.round([v.min(axis=0),v.max(axis=0)],4))
 if '接触线'in o.name:
  for sel in [v[np.abs(v[:,0]-v[:,0].min())<.42],v[np.abs(v[:,0]-v[:,0].max())<.42]]:
   print('wire',np.unique(np.round(sel[:,1:],2),axis=0)[::4][:17])
  print('heights', np.unique(np.round(v[:,2],3),return_counts=True)[0][:14])
 else:
  from itertools import groupby
  a=sorted(v[:,0]);t=[]
  for x in a:
   if not t or x-t[-1][-1]>.073:t.append([])
   t[-1].append(x)
  print([round(float((a[-1]+a[0])/2),4)for a in t][:15])

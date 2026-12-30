import bpy as b
import numpy as np
for o in b.context.scene.objects:
 if o.name.startswith(('S  ·  钢轨','T  ·  钢轨')):
  v=np.array([(o.matrix_world@q.co)[:][::-1] for q in o.data.vertices]);th=-.1767 if 'S  ·' in o.name else -.1458
  t=v[:,2]*np.cos(th)+v[:,1]*np.sin(th)
  def mid(q):return np.round((v[q,:].max(0)+v[q,:].min(0))*.5,4)
  print(o.name,mid(t<min(t)+.1),mid(t>max(t)-.1),np.round([min(t),max(t)],4))

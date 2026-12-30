import bpy as b
from collections import Counter
import numpy as np
for sy in ['电动 ','小汽车  | ']:
 xx=[o for o in b.context.scene.objects if o.name.startswith(sy)]
 print(len(xx),'nm',len({(o.data,tuple(s.material for s in o.material_slots)) for o in xx}),Counter(o.parent is None for o in xx))
 print(Counter(len(o.modifiers)for o in xx));print('children',sum(len(o.children)for o in xx))
 for o in list({o.data:o for o in xx}.values())[::2]:
  print(o.name,o.data.name,len(o.data.vertices),np.round([np.min(o.bound_box,0),np.max(o.bound_box,0)],2).tolist(),[s.link[0]for s in o.material_slots][:9])

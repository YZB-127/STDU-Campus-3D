"""Test plan geometry and inter-building clearances in the campus grid, without Blender."""
from kit import *
d=json.loads((WORK/'manifest.json').read_text('utf8'))
regions={}
for g in d['groups']:
 if g['typ']!='建筑' or not g['footprints'] or g['code'].startswith('U'):continue
 regions[g['code']]=sh.union_all([sh.make_valid(Polygon(p))for p in g['footprints']])
print(len(regions),'building groups')
err=[]
for a,A in regions.items():
 for b,B in regions.items():
  if a>=b:continue
  if A.intersects(B):
   focus=A.intersection(B);center=focus.centroid
   if focus.area>.1:err.append((a,b,round(focus.area,2),round(center.x,2),round(center.y,2)))
print('cross-group overlap m², E, S',err)
if err:raise ValueError('请检查上列建筑占地交叠后再装配')

oldareas={k:v for k,v in regions.items() if k not in ('F04','F05')}
for g in d['groups']:
 if not g['code'].startswith('U') or not g['footprints']:continue
 a=sh.union_all([sh.make_valid(Polygon(p))for p in g['footprints']])
 for key,p in oldareas.items():
  if a.intersection(p).area>.1:raise ValueError(('旧馆占地',g['code'],key,a.intersection(p).area))
 oldareas[g['code']]=a
print('legacy groups and shared groups',len(oldareas), 'clear')

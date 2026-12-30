"""Portable coordinate and source table for the exported scene. Does not measure the real site."""
from pathlib import Path
import json,csv,sys,math
from spheres import stations
here=Path(__file__).resolve().parent;root=here.parent
work=root/'工作'/'核验';pub=root/'成果';tools=pub/'工具'
def read(n):return json.loads((work/n).read_text('utf-8'))
catalog=read('地点.json')
models={k['id']:k for k in read('网页模型.json')}
photos={q['id']:q for q in catalog['photos']}
ref=work/'参考入口.json'
if not ref.is_file():ref=here/'导览'/'参考入口.json'
reference=json.loads(ref.read_text('utf8')) if ref.is_file() else {}
cols=['地点编号','地点名称','分类','所在范围','导览定位 X · 向南 / m','导览定位 Y · 向东 / m','GLB 组范围 X / m','GLB 组范围 Y / m','GLB 组范围 Z / m','GLB 三角面','主要静态机位','其他静态机位','全景站点','影片段落','别名及检索词','复原说明','复原依据','相关外部资料','模型范围说明']
rows=[]
for p in catalog['places']:
 code=p['code'];model=models[code]
 dims=[round(model['max'][i]-model['min'][i],2)for i in (2,0,1)]
 x,y=round(p['at'][1],3),round(p['at'][0],3)
 assert all(d>=0 for d in dims)
 assert all(k in photos and code in photos[k]['links'] for k in p['shots'])
 refs=[q['url']for q in reference.get(code,[]) if q['url'].startswith('https://')]
 sphere=' '.join(s['id'] for s in stations if s['code']==code)
 film=' '.join(c['id']for c in catalog['chapters']if c['link']==code)
 rows.append([code,p['title'],p['group'],'东门与家属区'if p['ext']else '校本部',x,y,*dims,int(model['triangles']),p['shots'][0],' '.join(p['shots'][1:]),sphere,film,p['aliases'],p['note'],p['source'],' | '.join(refs),'按 Blender 坐标轴统计轻量版分组外接尺寸，含附属构件。仅供模型编辑，非实测。'])
assert len({row[0]for row in rows})==len(rows)==85
assert len([s for r in rows for s in r[12].split()])==len(stations)
for row in rows:
 assert len(row)==len(cols)
 assert not any(isinstance(v,str)and v.lstrip().startswith(('=','+','-','@','\t','\r')) for v in row)
tools.mkdir(parents=True,exist_ok=True)
file=tools/'校本部地点索引.csv'
with file.open('w',encoding='utf-8-sig',newline='')as fp:
 writer=csv.writer(fp);writer.writerow(cols);writer.writerows(rows)
with file.open('r',encoding='utf-8-sig',newline='')as fp:
 readback=list(csv.reader(fp))
 assert readback[0]==cols and len(readback)==len(rows)+1
 for out,data in zip(readback[1:],rows):assert out==list(map(str,data))
print('CSV PASS',len(rows),len(cols),'fields',len(stations),'panoramas',len(photos),'static',file.stat().st_size)

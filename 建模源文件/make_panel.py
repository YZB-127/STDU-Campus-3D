"""Bundle a self-contained, one-session Blender N-panel with the campus index."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent;root=here.parent
ref=json.loads((root/'工作/核验/地点.json').read_text('utf8'))
place={q['code']:{k:q[k] for k in ('title','aliases','group','shots','at','height','size','ext','view')} for q in ref['places']}
shot={q['id']:dict(title=q['name'],group=q['group'],links=q['links']) for q in ref['photos']}
take={q['id']:dict(title=q['name'],frame=1+round(q['start']*24),links=[q['link']]if q['link']else [])for q in ref['chapters']}
def index(title,data):
 return title+' = {\n'+''.join('    '+repr(k)+': '+repr(value)+',\n'for k,value in data.items())+'}\n'
text=(here/'取景台模板.py').read_text('utf8')
text=text.replace("PLACES,PHOTOS,TAKES = {},{},{}  # STDU_DATA","\n".join([index('PLACES',place),index('PHOTOS',shot),index('TAKES',take)]))
assert 'STDU_DATA' not in text
compile(text,'校园取景台.py','exec')
out=root/'成果'/'工具';out.mkdir(exist_ok=True,parents=True)
(out/'校园取景台.py').write_text(text,encoding='utf8')
print(len(place),len(shot),len(take),len(text))

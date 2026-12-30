"""Create a small PDF typography working set in tmp. Original local Noto OTF/TTF fonts are unchanged."""
from pathlib import Path
import json,hashlib,os,sys
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib.instancer import instantiateVariableFont
here=Path(__file__).resolve().parent;root=here.parent
work=root/'工作';out=root/'tmp'/'pdfs';out.mkdir(parents=True,exist_ok=True)
src=Path('C:/Windows/Fonts')
texts=[''.join(chr(j)for j in range(32,127)),' “ ” · ，。、《》「」‘’！……—（ ）＋×°−”“②', (work/'核验'/'地点.json').read_text('utf8')]
texts+=[p.read_text('utf-8') for p in here.glob('*.py')if p.stem not in ('bookfonts',)]
texts+=[p.read_text('utf-8') for p in (here/'导览').glob('*.html')]
letters=''.join(sorted(set(''.join(texts))))
for name,fn,weight in [('Song','NotoSerifSC-VF.ttf',705),('Text','NotoSansSC-VF.ttf',435),('Head','NotoSansSC-VF.ttf',650)]:
 cache=out/(name+'.ttf')
 record=cache.with_suffix('.hash')
 h=hashlib.sha256((name+str(weight)+letters).encode('utf8')).hexdigest()
 if cache.exists() and record.exists()and record.read_text('utf8')==h:continue
 f=TTFont(src/fn)
 opts=subset.Options()
 opts.layout_features=[];opts.hinting=False
 subs=subset.Subsetter(options=opts);subs.populate(text=letters);subs.subset(f)
 if 'fvar'in f:instantiateVariableFont(f,{'wght':weight},inplace=True,optimize=False)
 # Distinct PostScript names allow subset embed without collisions between weights.
 for key in list(f['name'].names):
  if key.nameID in [1,4,6]:key.string=('CampusSubset'+name).encode(key.getEncoding())
 f.save(cache)
 record.write_text(h,'utf8');print(name,len(f['glyf'].glyphs),cache.stat().st_size,flush=True)

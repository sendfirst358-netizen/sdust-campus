import re,os,zipfile,json
from pathlib import Path
path=Path('../outputs/SDUST-source.zip')
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for src in 'app.js walk.js nav.js foliage.js walkmap.png walkmap.py walktest.cjs navtest.mjs page.html build.cjs package.json package-lock.json pack.py validate.py test.cjs campus.py hero.py teach.py parks.py props.py plants.py save.py prep.py geo.py site.json make_source.py Notes.md REBUILD.md'.split():
  z.write(src,'work/'+src)
 for tex in sorted(Path('.').glob('????-tex-*.jpg')):
  z.write(tex,'work/'+tex.name)
 z.write('node_modules/three/LICENSE','THREE-LICENSE.txt')
 z.write('build-web.cjs','work/build-web.cjs')
 osm=re.sub(r' (?:uid|user|changeset|version|timestamp|visible)="[^"]*"','',Path('campus.osm').read_text(encoding='utf8'))
 osm=osm.replace('<?xml encoding="UTF-8"?>','<?xml version="1.0" encoding="UTF-8"?>').replace('<osm generator','<osm version="0.6" generator')
 z.writestr('work/campus.osm',osm)
 labels='山东科技大学579图书馆工程实训中心J1博学于文笃行于道0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
 labels+=''.join(b[-1] for b in json.load(open('site.json',encoding='utf8'))['blocks'])
 g=json.loads(Path('glyph.json').read_text())
 z.writestr('work/glyph.json',json.dumps({c:g[c]for c in g if c in labels}))
 z.writestr('outputs/',b'')
 z.write('REBUILD.md','README.md')
 z.write('Notes.md','说明.md')
with zipfile.ZipFile(path) as z:
 assert z.testzip() is None
 print(z.namelist(),path.stat().st_size)
 z.extractall('recheck')

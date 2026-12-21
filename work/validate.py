import json,struct,os,math,gzip,base64,hashlib,re,numpy as np
from pathlib import Path
dst=Path('../outputs')
html=(dst/'SDUST.html').read_text(encoding='utf-8')
assert not re.findall(r'(?:script|img)[^>]+src="https?:',html)
assert '@@' not in html[-2000:]
m=re.search(r'<script id="model" type="application/octet-stream">([A-Za-z0-9+/=]+)</script>',html)
raw=gzip.decompress(base64.b64decode(m[1]))
assert raw==(dst/'SDUST.glb').read_bytes()
magic,vers,size,l=struct.unpack('<4sIII',raw[:16])
assert magic==b'glTF' and size==len(raw) and vers==2
g=json.loads(raw[20:20+l]);b=memoryview(raw)[28+l:]
def view(k):
 a=g['accessors'][k];v=g['bufferViews'][a['bufferView']];p=v.get('byteOffset',0)+a.get('byteOffset',0)
 dtype={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
 w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
 return np.frombuffer(b,dtype,offset=p,count=w*a['count']).reshape(-1,w)
total=0;tri=0
for n in g['nodes']:
 mi=g['meshes'][n['mesh']]
 count=1
 if n.get('extensions'):
  tr=n['extensions']['EXT_mesh_gpu_instancing']['attributes']
  count=len(view(tr['TRANSLATION']))
  assert len(view(tr['ROTATION']))==len(view(tr['SCALE']))==count
 for p in mi['primitives']:
  v=view(p['attributes']['POSITION']);ids=view(p['indices'])
  assert ids.min()>=0 and ids.max()<len(v) and np.isfinite(v).all()
  assert len(view(p['attributes']['COLOR_0']))==len(view(p['attributes']['NORMAL']))==len(v)
  total+=count*len(ids)//3;tri+=len(ids)//3
print('GLB validated',len(g['meshes']),len(g['materials']),'base triangles',tri,'instanced',total)
print('compressed model, html',len(m[1]),len(html))
for n in ['SDUST.glb','SDUST.html','SDUST.blend']:print(n,(dst/n).stat().st_size,hashlib.sha256((dst/n).read_bytes()).hexdigest()[:12])

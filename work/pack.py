import struct,json,gzip,os,math,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from math import sin,cos
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f=open('base.glb','rb')
f.seek(12)
def read():
 l,t=struct.unpack('<II',f.read(8));return f.read(l)
j=json.loads(read());b=bytearray(read())
j['asset']['copyright']='© OpenStreetMap contributors, ODbL 1.0 | https://www.openstreetmap.org/copyright'
j['extensionsUsed']=j['extensionsRequired']=['EXT_mesh_gpu_instancing']
groups=json.load(open('instances.json'))
def acc(a):
 a=np.asarray(a,dtype='<f4');v=dict(buffer=0,byteLength=a.nbytes,byteOffset=len(b))
 b.extend(a.tobytes());d=dict(bufferView=len(j['bufferViews']),componentType=5126,count=len(a),type='VEC'+str(a.shape[1]))
 j['bufferViews'].append(v);j['accessors'].append(d);return len(j['accessors'])-1
inst={}
for k,g in groups.items():
 inst[k]=dict(TRANSLATION=acc([(x,z,-y)for x,y,z,a,s,h in g]),ROTATION=acc([(0,sin(a/2),0,cos(a/2))for x,y,z,a,s,h in g]),SCALE=acc([(s,h,s)for x,y,z,a,s,h in g]))
for node in j['nodes']:
 key=node['name'].split('_')[1]
 if key in inst:node['extensions']={'EXT_mesh_gpu_instancing':{'attributes':inst[key]}}
j['buffers'][0]['byteLength']=len(b)
def chunk(t,b):
 return struct.pack('<I4s',len(b),t)+b
p=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode()
p+=b' '*(-len(p)%4)
glb=struct.pack('<4sII',b'glTF',2,len(p)+len(b)+28)+chunk(b'JSON',p)+chunk(b'BIN\0',bytes(b))
open('../outputs/SDUST.glb','wb').write(glb)
open('model.gz','wb').write(gzip.compress(glb,compresslevel=5))
# Bake a textured contact-occlusion field from the modeled footprints
d=json.load(open('site.json',encoding='utf8'))
im=Image.new('L',(4096,2048));g=ImageDraw.Draw(im)
def pix(x,y):return ((x+2080)*1.25,(1210-y)*1.25)
for k,v in groups.items():
 if not k.startswith('tree'):continue
 for x,y,z,a,s,h in v:
  r=3.55*s if k!='tree6' else 1.6
  g.ellipse([pix(x-r,y+r),pix(x+r,y-r)],110)
for x,y,w,l,m,f,a,n in d['blocks']+[[x,y,w,l,0,0,a,0]for x,y,w,l,f,a in d['city']]+[[-8,304,229,28,0,0,0,0],[-2,440,151,76,0,0,-.045,0],[-1536,438,61,43,0,0,0,0]]:
 g.polygon([pix(x+u*cos(a)-v*sin(a),y+v*cos(a)+u*sin(a)) for u,v in [(-w/2,-l/2),(w/2,-l/2),(w/2,l/2),(-w/2,l/2)]],210)
v=np.asarray(im,dtype='f')
a=255-gaussian_filter(v,2)*.51-gaussian_filter(v,9)*.45
Image.fromarray(np.uint8(a)).save('occlusion.jpg',quality=93)
print(len(glb),os.stat('model.gz').st_size)

import os,sys,bpy,math,random,json,time
from math import sqrt,pi,sin,cos,atan2,hypot,exp
from mathutils import Vector
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict
S=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.name='SDUST · 青岛校区'
S.unit_settings.system='METRIC'
S.unit_settings.scale_length=1.0
bpy.context.preferences.filepaths.save_version=0
t0=time.time()
random.seed(41);rand=random.uniform
def log(*a): print('CAMPUS %.2f'%(time.time()-t0),*a,flush=True)
D=json.load(open('site.json',encoding='utf8'));glyph=json.load(open('glyph.json'))
def loadfile(n):exec(compile(open(n+'.py',encoding='utf8').read(),n+'.py','exec'),globals())
for path in ['hero','teach','parks','props']:loadfile(path)
mats={};data={};cm={}
def material(k):
 if k not in mats:
  m=bpy.data.materials.new('MAT_'+k);m.use_nodes=True
  ns=m.node_tree.nodes;b=next(n for n in ns if n.type=='BSDF_PRINCIPLED')
  attr=ns.new('ShaderNodeVertexColor');attr.layer_name='Col';attr.location=(-550,325)
  m.node_tree.links.new(attr.outputs[0],b.inputs['Base Color'])
  b.inputs['Roughness'].default_value={'glass':.23,'water':.16,'wall':.68}.get(k,.85)
  b.inputs['Metallic'].default_value={'glass':.34,'water':.21}.get(k,0)
  mats[k]=m
 return mats[k]
def collection(k):
 if k not in cm:
  cm[k]=bpy.data.collections.new('COL_'+k);S.collection.children.link(cm[k])
 return cm[k]
def trans(x=0,y=0,z=0,a=0,sx=1,sy=1,sz=1):
 global transform
 transform=(x,y,z,cos(a)*sx,sin(a)*sx,-sin(a)*sy,cos(a)*sy,sz)
trans()
def pos(x,y,z):
 X,Y,Z,a,b,c,d,h=transform
 return (X+a*x+c*y,Y+b*x+d*y,Z+z*h)
from functools import lru_cache
@lru_cache(None)
def shade(mat):
 co=tuple(bytes.fromhex(mat[-6:]))
 return mat[:-6] or 'wall',co
def mesh(pts,faces,mat,col=None):
 k,c=shade(mat)
 if k not in data:data[k]=[[],[],[]]
 vs,fs,cs=data[k]
 b=len(vs);vs.extend(pos(*p) for p in pts)
 fs.extend(tuple(b+i for i in f) for f in faces)
 if col is None: cs.extend([c]*len(pts))
 else:cs.extend(col)
def face(pts,mat):mesh(pts,[tuple(range(len(pts)))],mat)
cube=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,w,d,h,mat,a=0):
 if min(abs(w),abs(h),abs(d))<1e-6:return
 c=cos(a);s=sin(a);u=abs(w)/2;v=abs(d)/2;r=abs(h)/2
 p=[(x+dx*c-dy*s,y+dx*s+dy*c) for dx,dy in [(-u,-v),(u,-v),(u,v),(-u,v)]]
 mesh([(X,Y,Z)for Z in (z-r,z+r)for X,Y in p],cube,mat)
@lru_cache(None)
def circle(n):return [(cos(2*pi*i/n),sin(2*pi*i/n)) for i in range(n)]
@lru_cache(None)
def barrel(n):
 return [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
def cyl(x,y,z,r,h,mat,n=12,r2=None):
 mesh([(x+i*R,y+j*R,Z)for R,Z in [(r,z-h/2),(r if r2 is None else max(.001,r2),z+h/2)] for i,j in circle(n)],barrel(n),mat)
def beam(p1,p2,r,mat,n=6):
 A,B=Vector(p1),Vector(p2);v=(B-A).normalized()
 a=v.orthogonal().normalized();b=v.cross(a)
 mesh([tuple(o+(a*i+b*j)*r) for o in (A,B) for i,j in circle(n)],barrel(n),mat)
def label(text,x,y,z,width,height,mat,a=0):
 step=width/len(text)
 for i,ch in enumerate(text):
  for tri in glyph.get(ch,[]):
   face([(x+(i-(len(text)-1)/2+.91*u)*step*cos(a),y+(i-(len(text)-1)/2+.91*u)*step*sin(a),z+v*height) for u,v in tri],mat)
total=0
def flush(col,nm,smooth=False):
 global total
 objects=[]
 for k,(v,f,colr) in data.items():
  if not f:continue
  name='SM_'+nm+'_'+k
  me=bpy.data.meshes.new(name);me.from_pydata(v,[],f,shade_flat=not smooth);me.update()
  c=me.color_attributes.new(name='Col',type='BYTE_COLOR',domain='POINT')
  arr=np.empty((len(v),4),dtype=np.float32);arr[:,:3]=np.asarray(colr,dtype='f')/255;arr[:,3]=1
  c.data.foreach_set('color_srgb',arr.ravel())
  me.color_attributes.active_color=c
  ob=bpy.data.objects.new(name,me);collection(col).objects.link(ob);me.materials.append(material(k))
  total+=sum(len(x)-2 for x in f)
  objects.append(ob)
 data.clear();trans()
 return objects
def smooth(v):
 t=max(0,min(1,v));return t*t*(3-2*t)
def elev(x,y):
 # Mountain, ridge and high stadium terrace. Keep building lots level.
 r=hypot((x+897)/203,(y-234)/213)
 m=104*smooth(1-r*.87)*(1+.043*sin(.063*x+.019*y)+.035*sin(.092*y-.025*x))
 m+=45*smooth(1-hypot((x+1066)/144,(y-257)/194))
 m+=18*smooth(1-hypot((x+1223)/118,(y-226)/124))
 m+=15*smooth((-x-488)/74)*smooth((x+815)/101)*smooth((y-232)/95)*smooth((642-y)/108)
 u=smooth(max(0,(abs(x+300)-1600)/950,(abs(y-325)-1180)/840))
 return m+u*(52+35*sin(.005*x-.002*y)+37*cos(.004*y+.004*x)+18*sin(.017*y)*cos(.012*x)+10*sin(.03*x+.04*y))+(max(0,u-.62)*109)
def terrain(xs,ys):
 vs=[];fs=[];cols=[];nx=len(xs)
 for y in ys:
  for x in xs:
   z=elev(x,y);f=.055*sin(x*.042+y*.114)+.065*sin(y*.018-x*.021)+rand(-.06,.06)
   if z>20:base=(84,119,65)
   elif -1770<x<1110 and -168<y<950:base=(133,161,86)
   else:base=(128,149,97)
   cols.append([c*(1+f) for c in base])
   i=len(vs);vs.append((x,y,z))
   if x!=xs[0] and y!=ys[0]:fs.append([i-nx-1,i-nx,i,i-1])
 mesh(vs,fs,'grass698f48',cols)
xs=[*range(-5100,-2100,75),*range(-2100,-1280,20),*range(-1280,-460,7),*range(-460,1700,18),*range(1700,5001,75)]
ys=[*range(-4500,-500,80),*range(-500,-10,14),*range(-10,680,7),*range(680,1490,18),*range(1490,5091,75)]
terrain(xs,ys);flush('01 Terrain','山体与地貌',True)
# Break up triangles in steep areas to follow terrain
def surface(p,m,z):
 if max(x for x,y in p)<-460 and min(x for x,y in p)>-1440 and min(y for x,y in p)<750 and max(y for x,y in p)>-70 and len(p)==3:
  lens=[(hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]),i)for i in range(3)]
  L,i=max(lens)
  if L>10:
   u,v,w=p[i-1],p[i],p[(i+1)%3];mid=((u[0]+v[0])/2,(u[1]+v[1])/2)
   surface([u,mid,w],m,z);surface([mid,v,w],m,z);return
 face([(x,y,elev(x,y)+z) for x,y in p],m)
for m,z,p in D['ground']:surface(p,m,z)
flush('02 Site','水系与路网')
# Flush stone paving joins the main bridge to the J1 portico and library.
for x,y,width,length in [(-13.56,257.2,12,27.3),(-11.08,292,22,43.1),(-8.9,328,17.2,29.3),(-6.8,354.6,17,8.9)]:
 trans(x,y,.105,-.045)
 box(0,0,-.045,width,length,.124,'pavecdc7bc')
 for s in (-1,1):
  _quad(s*(width/2-.46),0,.39,length,.022,'8e8982')
flush('02 Site','中轴步道')
for x,y,a,w,d in D['lanes']:
 trans(x,y,elev(x,y)+.135,a);_quad(0,0,w,d,0,'eae7d6')
for x,y,a,w in D['crossings']:
 trans(x,y,elev(x,y)+.143,a)
 for j in range(-4,5):_quad(0,j*w/10,2.9,.33,0,'efece1')
flush('02 Site','标线')
log('site',total)
for nm,fn,x,y,a in [('正门',gate,-23,1,-.045),('泰山广场',plaza,-16.5,127,-.045),('J1',mainhall,-8.5,305,-.045),('图书信息中心',library,-2.3,439,-.045),('工程实训大楼',tower,-1536,438,0),('太和钟楼',clocktower,-373,607,-.04),('励志坊',arch,261,418,-.045),('名人园',fame,-309,440,-.045),('观书亭',pavilion,-743,305,.35),('乾惕亭',pavilion,-862,221,-.12)]:
 trans(x,y,elev(x,y)+.154,a)
 fn();flush('03 Landmarks',nm)
# Library forecourt and stepped stone bank
# Small plantings, round beds, bollards, and paving at the main landmarks
for x,y,w,d in [(-309,441,38,51),(261,418,27,8),(-373,608,22,23)]:
 trans(x,y,.136,-.045)
 box(0,0,-.15,w,d,.31,'paved8cfc1')
 for i in (-1,1):
  box(i*(w/2-.4),0,.046,.87,d,.22,'c3b598')
  for j in range(int(d/2)):
   cyl(i*(w/2-.4),-d/2+j*2+1,.57,1.12,.87,'66843f',8,.86)
trans(-16.5,127,.154,-.045)
for j in range(58):
 a=j*2*pi/58;r=11.45
 cyl(cos(a)*r,sin(a)*r-32,.69,.69,.28,'b9515a' if (j//6)%2 else 'e9b650',8,.49)
for k in (-1,1):
 for p in [-61,-5,57]:
  box(k*37,p,.65,1.37,21,.52,'567e37')
  for i in range(27):cyl(k*37+rand(-.4,.4),p-10+i*.78,.94,.41,.25,'cb6451' if p!=-5 else 'daa24d',7,.32)
trans(-4.4,382,.142,-.045)
for i in range(-14,15):_quad(i*5,0,.15,32,.004,'afaaa3')
for i in range(-3,4):_quad(0,i*5,147,.2,.007,'b4b3ab')
for s in [-1,1]:
 _quad(s*9,2,.93,39,.016,'817f7b')
 _quad(s*7.3,2,.28,39,.016,'817f7b')
for x,y,L,a in [(-16,229,30,-.045),(-266,747,98,-.81),(509,418,23,-.98),(525,424,26,-1.37),(535,403,49,-.055),(540,452,33,-.2),(-343,348,21,-.1),(401,362,20,0)]:
 trans(x,y,.13,a);w=10 if y==229 else 3.7
 box(0,0,.2,w,L,.36,'b3aaa1')
 for s in (-1,1):
  box(s*w*.49,0,.92,.13,L,.13,'e0d4c0')
  box(s*w*.49,0,.62,.095,L,.11,'aa9d8d')
  for j in range(0,int(L),5):box(s*w*.44,j-L/2,.03,.43,.43,.52,'806955')
  for j in range(int(L/2)):box(s*w*.49,2*j-L/2,.74,.24,.27,1.1,'bfb7a9')
for x,y,w,a in [(-266,829,36,.15),(500,463,46,.04),(-234,428,57,-.28),(-312,351,31,-.31)]:
 trans(x,y,.14,a)
 for s in (-1,1):
  for i in range(0,w,4):box(i-w/2,s*1.67,1.75,.29,.29,3.5,'937352')
  box(0,s*1.67,3.53,w,.22,.31,'71472f')
 for i in range(w):box(i-w/2,0,3.81,.24,4.6,.24,'ac9466')
# Aquatic leaves and reeds in shallow water at the wetland islands
for cx,cy,rad in [(503,413,8),(534,427,15),(542,452,6)]:
 for j in range(9):
  a=2*pi*j/9
  for u in range(14):
   r=rand(rad+.6,rad+5)
   x=cx+r*cos(a)+rand(-1.4,1.4);y=cy+r*sin(a)+rand(-1.4,1.4)
   trans(x,y,.118)
   cyl(0,0,rand(.01,.07),rand(.19,.61),.03,random.choice(['728b44','8da550','466f3a']),7)
   if u%3==1:
    for q in [-1,0,1]:
     beam((0,0,0),(.2*q,.25*q,rand(.76,1.4)),.04,'668443',4)
flush('03 Landmarks','桥与廊')
for i,(x,y,w,d,k) in enumerate(D['sports']):
 sx,sy=dict(gym=(54,36),track=(130,188),court=(18,32),volley=(13,22))[k]
 trans(x,y,elev(x,y)+.17,-.04 if x>-1000 else 0,1 if k=='track' and i<3 else w/sx,1 if k=='track' and i<3 else d/sy,1)
 if k=='track':track([2,0,1,2][i])
 else:globals()[k]()
 if i<7 or i%10==0:flush('04 Sports',k+str(i))
flush('04 Sports','球场')
log('hero',total)
def dorm(w,d,f,v,vil):
 h=3.19*f+.45
 c=['b96951','b9634b','ad5947','b36250'][v]
 white='e1d9c9';win='glass46606b'
 box(0,0,(h-1.4)/2,w,d,h+1.4,c)
 box(0,0,.57,w+.24,d+.27,1.14,'8e7e71')
 box(0,0,h,w+.75,d+.79,.42,white)
 box(0,0,h+.28,w-.5,d-.6,.24,'bbb9ae')
 for s in (-1,1):
  Y=s*(d/2+.1);n=round(w/3.5)
  box(0,Y,h+.4,w,.32,.85,white)
  for j in range(f):
   z=j*3.19+1.97
   box(0,Y,z,w-.5,.3,1.68,win)
   box(0,Y+s*.29,z-.93,w,.72,.35,white)
   if s<0:
    box(0,Y-.51,z-.52,w,.08,.1,white)
    if not vil and v%2==0:
     for k in range(0,n-1,4):box((k+1)*w/n-w/2,Y-.49,z-.41,.88,.66,.59,'bbc3b9')
   box(s*(w/2+.02),0,z,.25,d*.24,1.9,win)
  for j in range(n+1):
   x=(j/n-.5)*w
   box(x,Y+s*.21,h/2,.79,.68,h,c if j%4 else white)
   if s<0:box(x+w/n*.52 if j<n else x,Y-.31,h/2,.14,.24,h,white)
  for j in range(1 if w<45 else 2):
   X=0 if w<45 else (j-.5)*w*.52
   box(X,Y,h/2,3.73,1.66,h+.85,white)
   box(X,Y+s*.84,h/2,2.4,.32,h-.3,'glass324858')
   box(X,Y+s*.96,3.15,4.8,2.2,.27,'e2dccf')
   box(X,Y-s*2,h+.83,4.1,5.2,1.7,white)
 if vil:
  for s in (-1,1):
   face([(-w/2-.5,s*d*.53,h+.5),(w/2+.5,s*d*.53,h+.5),(w/2+.5,0,h+3),(-w/2-.5,0,h+3)],'be6947')
for idx,(x,y,w,d,k,f,a,n) in enumerate(D['blocks']):
 z=elev(x,y)+.08
 def wing(u,v,W,V,b=0,F=f):
  trans(x+u*cos(a)-v*sin(a),y+v*cos(a)+u*sin(a),z,a+b)
  academic(W,V,F,idx%4)
 trans(x,y,z,a)
 if k in ('villa','dorm'):dorm(w,d,f,idx%4,k=='villa')
 elif k in ('ring','comb'):
  for sign in (-1,1):
   wing(0,sign*(d-14)/2,w,14)
   if k=='ring' or sign==(1 if x>0 else -1):wing(sign*(w-14)/2,0,14,d-14)
  if k=='comb':wing(0,0,w*.93,12,0,f-1)
  elif w>80:wing(0,0,12,d-22,0,3)
 elif k=='fan':
  wing(0,-13,143,18)
  for s in (-1,1):wing(s*31,14,58,19,-s*.27,4)
  trans(x,y,z,a);cyl(0,0,9.4,21,18.8,'b96b51',24);cyl(0,0,19,21.4,.5,'d9d7c7',24)
 else:
  wing(0,0,w,d)
  if d>30:
   for sign in (-1,1):
    wing(sign*(w/2-7),-d*.1,15,d*.96,0,f+1)
  if n=='大学生活动中心':
   cyl(0,0,14,24,6,'glass528599',32);cyl(0,0,18,25,2,'90c1c5',32,12)
 if n:
  trans(x,y,z,a)
  W=min(14,len(n)*1.65);Y=-d/2-2.1
  box(0,Y,5.9,W+1,.22,2.32,'934d3d');label(n,0,Y-.14,5.89,W,1.54,'f4ebd3')
 flush('05 Residence' if k in ('dorm','villa') else '06 Academic',str(idx)+'_'+(n or k))
log('buildings',total)
for x,y,w,d,f,a in D['city']:
 trans(x,y,elev(x,y),a)
 H=f*3.9;box(0,0,H/2,w,d,H,'bdb9ad')
 box(0,0,H,w+.6,d+.4,.6,random.choice(['b0b3b0','95a3a3','aeaaa4','91aaa8','ada79d']))
 for i in range(f):box(0,0,i*3.85+2,w+.22,d+.21,1.18,'819597')
flush('07 Context','城市背景')
loadfile('props');loadfile('plants')
log('instances',total)
loadfile('save')

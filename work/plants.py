# Clustered, shaded leafy crowns using overlaid rounded lobes
import bmesh
def lobe(x,y,z,r,h,rgb):
 bm=bmesh.new()
 bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1)
 bm.verts.index_update()
 pts=[];cs=[]
 for v in bm.verts:
  u,v1,q=v.co;sc=rand(.84,1.24)
  pts.append((x+r*u*sc,y+r*v1*sc,z+h*q*sc))
  t=(.86+.32*q)*rand(.71,1.18)
  cs.append(tuple(min(255,c*t) for c in rgb))
 mesh(pts,[[v.index for v in f.verts]for f in bm.faces],'leaves507645',cs)
 bm.free()
def tree_model(i):
 if i<5:
  rgb=[(87,128,54),(105,141,57),(81,123,61),(125,150,58),(62,108,62)][i]
  wid=[1,.94,.97,.9,.7][i]
  cyl(0,0,2.15,.25,4.65,'leaves604632',6,.13)
  for j in range(7):
   a=j*.898+rand(-.23,.23);x,y=cos(a)*2.36*wid,sin(a)*2.36*wid
   z=rand(5.4,8.4)
   beam((0,0,2.35),(x,y,z),.097,'leaves594836',4)
   lobe(x,y,z,2.27*wid,rand(2.05,3.18),rgb)
  lobe(0,0,8.55,2.92*wid,2.7,tuple(c*1.075 for c in rgb))
 elif i==5:
  cyl(0,0,1.8,.22,4,'leaves655038',6,.1)
  for j in range(5):
   cyl(0,0,3.85+j*1.68,3.13-.41*j,4.85-.23*j,'leaves'+['315842','416343','446b45','537647','567b4d'][j],10,.28)
 else:
  for j in range(4):lobe(cos(j*1.57),sin(j*1.57),.83,1.31,1.22,(105,139,56))
groups=defaultdict(list)
def obstruct(x,y):
 return (499<x<545 and 382<y<465) or (-306<x<-228 and abs(y-747-(x+266)*.952)<3.4) or (-30<x<-13 and -230<y<-20)
for x,y,k,scale in D['trees']:
 if not obstruct(x,y):groups['tree'+str(k)].append((x,y,elev(x,y)-.17,rand(-pi,pi),scale,scale*rand(.85,1.19)))
for name,x,y,a,sc in D['inst']:
 if name=='lamp':
  if random.random()<.30:continue
  if abs(x+23)<36 and -12<y<12:continue
  a+=pi
 if name.startswith('car') and abs(x+23)<4.5 and -31<y<28:continue
 groups[name].append((x,y,elev(x,y)+.139,a,sc,sc))
# Shoreline planting
for i in range(240):
 x,y=random.choice([p[0] for m,z,p in D['ground'] if m.startswith('water')])
 if y<100 or x<-790 or -65<x<35 or obstruct(x,y):continue
 groups['tree6'].append((x,y,.03,rand(-pi,pi),rand(.41,.87),rand(.65,1.41)))
protos={}
for name in groups:
 if name.startswith('tree'):tree_model(int(name[-1]))
 elif name.startswith('car'):car(int(name[-1]))
 else:globals()[name]()
 protos[name]=flush('08 植被' if name.startswith('tree') else '09 街景',name,name.startswith('tree'))
json.dump(groups,open('instances.json','w'))

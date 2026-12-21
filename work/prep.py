from geo import *
import random,shapely as sh, numpy as np
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import affinity
from math import *
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
random.seed(921)
rand=random.uniform
def poly(i):return Polygon(ways[i][0]).buffer(0)
campus=poly(208)
def rot(x,y,w,d,a=-.045):
 return affinity.rotate(box(x-w/2,y-d/2,x+w/2,y+d/2),a,use_radians=True)
ground=[]; lanes=[]; crossings=[]; blocks=[]; inst=[]; halls=[]; city=[]
def add(m,geom,z):
 if geom.is_empty:return
 # Split large surfaces on either side of the hill into small triangles.
 if geom.geom_type=='Polygon' and len(geom.exterior.coords)==5 and not geom.interiors and geom.equals(geom.envelope):
  ground.append([m,z,list(geom.exterior.coords)[:4]])
 else:
  for tri in sh.constrained_delaunay_triangles(geom).geoms:
   p=list(tri.exterior.coords)[:3]
   if tri.area>0.00001:ground.append([m,z,p[::-1] if not tri.exterior.is_ccw else p])
def buffer(i,r):return LineString(i).buffer(r,quad_segs=3)
lake=poly(185).buffer(3).buffer(-3).simplify(.8)
pond=poly(412).buffer(3).buffer(-3).simplify(.6)
east=Polygon([(433,409),(445,395),(476,390),(508,402),(534,389),(588,381),(616,397),(653,392),(661,419),(641,458),(583,472),(551,460),(502,468),(480,452),(450,454)]).buffer(12).buffer(-8).difference(unary_union([Point(534,427).buffer(15),Point(503,413).buffer(8),Point(542,452).buffer(6)])).simplify(.85)
stream=buffer(ways[719][0][:-1]+ways[141][0],6.2)
wet=unary_union([lake,pond,east,stream,poly(648),poly(647),poly(466),poly(206).intersection(box(57,-125,1170,400)),buffer(ways[469][0],3.5),buffer(ways[467][0],3.6)])
roads=[]; paths=[]; greens=[]; lines=[]; lots=[]
for i,(pts,t) in enumerate(ways):
 h=t.get('highway','')
 if not h or h in ['steps','construction','proposed','cycleway'] or i in [60,597,157,155]:continue
 line=LineString(pts).intersection(box(-2050,-480,1630,1500))
 if line.is_empty:continue
 foot=h in ['path','footway','pedestrian','track']
 width= (3.7 if h=='pedestrian' else 2.4) if foot else 10 if h in ['primary','secondary','trunk'] else 7.8 if h in ['tertiary','residential'] or t.get('name')=='致远路' or i in [4,49,50,59,732,845,53] else 5.6
 if not foot and t.get('name')=='海天路':width=7.6
 if foot:paths.append(line.buffer(width/2,quad_segs=2));continue
 roads.append(line.buffer(width/2,quad_segs=3))
 if line.distance(campus)<80:
  lines.append((line,width))
for pts,w in [([(-49,-37),(-47,6),(-61,26)],8),([(3,-37),(4,6),(26,26)],8),([(-23,-30),(-23,29)],23),([(-144,346),(-84,326),(-44,318),(-10,315),(33,318),(76,329),(133,349)],7),([(-474,229),(-464,359)],6),([(-453,107),(-530,90),(-596,75),(-645,34),(-809,-41),(-995,-119),(-1277,-68),(-1475,-17),(-1542,19)],7),([(410,866),(417,580),(600,588),(605,492)],6),([(508,122),(501,334)],6),([(706,168),(700,329),(712,508),(950,485),(1020,421)],8),([(-118,382),(-83,360),(-5,346),(62,355),(120,374)],7.5),([(-1541,91),(-1240,91)],5)]:
 line=LineString(pts);roads.append(buffer(pts,w/2));lines.append((line,w))
for p in [[(-172,770),(-215,765),(-233,742),(-277,699),(-292,674)],[(-216,681),(-234,665),(-258,649)],[(-315,745),(-287,752),(-267,775),(-250,793)],[(414,406),(476,434),(521,424),(563,440),(638,443),(683,421)],[(539,517),(573,484),(624,470),(679,440)],[(53,97),(59,136),(129,146),(169,203)],[(111,265),(186,251),(260,248)],[(-344,306),(-221,300)],[(-153,236),(-152,80)],[(-537,344),(-678,321),(-706,296),(-759,285),(-781,237),(-814,185),(-879,140),(-920,166),(-885,193),(-863,223)]]:
 paths.append(buffer(p,1.7))
paths.extend([lake.buffer(7).difference(lake.buffer(3.9)),east.buffer(7).difference(east.buffer(3.4)),pond.buffer(5).difference(pond.buffer(2))])
for x,y,r in [(11,841,24),(12,680,29),(-375,606,16),(-331,552,13),(337,522,13),(-22,17,18)]:paths.append(Point(x,y).buffer(r))
road=unary_union(roads).simplify(.24)
paths+=[rot(261,413,11,48),rot(-309,440,24,55)]
walk=unary_union(paths+[road.buffer(2.15,quad_segs=2)]).simplify(.22)
walk=walk.difference(unary_union([lake,east,pond]).buffer(1.2))
for l,w in lines:
 if l.length<20:continue
 for d in range(8,int(l.length)-5,9):
  pt=l.interpolate(d);n=l.interpolate(d+2)
  if not(-1820<pt.x<1140 and -240<pt.y<1010):continue
  a=atan2(n.y-pt.y,n.x-pt.x)
  if w>=7: lanes.append((pt.x,pt.y,a,3.8,.17))
  if d==8 and w>7.3 and l.length>54:crossings.append((pt.x,pt.y,a,w))
  if d%36==8:
   inst.append(['lamp',pt.x+sin(a)*(w/2+.8),pt.y-cos(a)*(w/2+.8),a,1])
  if d%9==8 and random.random()<.072 and w>=6.5:inst.append(['car'+str(random.randrange(5)),pt.x+sin(a)*1.9,pt.y-cos(a)*1.9,a,1])
  if d%18==8 and -780<pt.x<665 and 4<pt.y<937:
   for k in [-1,1]:greens.append((pt.x+k*sin(a)*(w/2+3.4),pt.y-k*cos(a)*(w/2+3.4),1))
def block(x,y,w,d,mode,f=6,a=-.045,n=''):
 blocks.append([x,y,w,d,mode,f,a,n])
 m=rot(x,y,w,d,a)
 halls.append(m)
 if mode!='city':lots.append(m.buffer(4.1,join_style=2))
for i in [*range(313,332),*range(339,351),*range(351,365),*range(366,374),333,334,458,459,461,579,583,584,755,*range(756,765),760,833]:
 if i in (316,317) or len(ways[i][0])<3:continue
 po=poly(i);x,y=po.centroid.coords[0];t=ways[i][1]
 a=0 if x<-1200 else -.042
 u,v,j,k=affinity.rotate(po,-a,use_radians=True).bounds
 w,d=j-u,k-v
 n=t.get('name:zh',t.get('name',''))
 mode='dorm';f=6
 if i in [333,334,339,340,347,348,349,373,458,459,461,579,583,584,755,833,325]:
  f={334:3,347:3,458:3,373:4,579:5,583:8,584:5,833:12,461:3}.get(i,4)
  mode='public';n={334:'大学生活动中心',340:'校友之家',348:'生活服务中心',461:'校医院',583:'U创空间',833:'科技创新中心'}.get(i,n)
 if mode=='dorm':d=min(d*.89,23.4);w=w*.958;n=n if n.startswith('G') else ''
 block(x,y,w,d,mode,f,a,n)
for x,y,w,d,k,f,n in [(-280,171,88,82,'ring',6,'J6'),(-151,180,56,79,'comb',6,'J2'),(90,176,55,82,'comb',6,'J3'),(220,178,63,79,'comb',6,'J5'),(321,176,69,52,'ring',5,'J7'),(459,164,63,52,'ring',5,''),(444,90,65,45,'public',5,''),(325,231,65,21,'public',5,''),(461,230,52,21,'public',5,''),(400,307,145,59,'fan',5,'S1'),(226,78,60,70,'comb',5,''),(-161,48,78,54,'comb',5,''),(-290,24,94,43,'comb',4,'S2'),(-406,289,99,67,'ring',6,'J14'),(-277,283,111,34,'public',6,''),(-413,77,78,23,'public',5,''),(-415,27,84,24,'public',5,''),(-414,-16,76,20,'public',5,''),(108,63,71,34,'public',7,'行政楼'),(-462,473,41,23,'public',4,'')]:
 block(x,y,w,d,k,f,-.045,n)
# Residential terraces. Coordinates are roof centres digitised from the
# Qingdao orthophoto. Each row shares its long-axis slope and nominal span.
def _build_terraces():
 import geo
 roof_rows = [
  # Smaller blocks beside the old western workshops.
  (.23,50,[(342,868),(377,859),(412,851),(341,885),(360,901),(375,918),(384,936)]),
  (.23,45,[(438,961),(441,978),(450,995),(479,951),(483,968),(486,986)]),
  (.13,49,[(519,955),(522,972),(525,991),(528,1012),(531,1031)]),
  (.12,49,[(561,956),(563,975),(565,1005),(568,1034)]),
  (.12,36,[(595,956),(618,957),(638,969),(651,988),(651,1007),(643,1030)]),
  (.16,49,[(606,981),(609,1007),(608,1034)]),
  (.20,43,[(681,952),(693,974),(691,1002),(705,948),(718,985),(731,1013),(708,1024)]),
  # Narrow strip following the southern road below the wooded ridge.
  (.23,36,[(729,939),(753,935),(776,928),(799,921),(753,960),(783,947),(800,942),(788,965),(815,982)]),
  (.36,38,[(824,905),(846,887),(834,922),(855,904),(844,942),(867,932),(845,964),(873,952)]),
  # Paired clusters lying between the hillside path and the academic zone.
  (.08,45,[(916,769),(912,791),(902,810),(891,830),(890,851),(893,873)]),
  (.10,35,[(944,757),(967,754),(991,752),(952,777),(976,774),(1000,772),(939,808),(926,829)]),
  (.42,36,[(946,851),(967,838),(987,826),(1006,815)]),
  (.41,49,[(912,891),(943,879),(972,864),(1007,846)]),
  (.42,47,[(917,911),(950,897),(982,882),(1011,866)]),
  (.43,47,[(926,930),(957,919),(984,904),(1015,889)])
 ]
 fixed = unary_union(halls).buffer(2.8)
 reserved = unary_union([road.buffer(1.6),wet.buffer(2.1),fixed,
                         rot(-1462,172,127,172,0),rot(-866,224,18,18)])
 allowed=campus.buffer(-.9).difference(reserved)
 sh.prepare(allowed)
 previous=[]
 # Minimise small local adjustments required to reconcile the centreline map
 # and the imagery. A rejected footprint never moves to another hillside.
 choices=sorted((hypot(u,v)+.8*cut,u,v,cut)
                 for u in range(-16,17,2) for v in range(-16,17,2)
                 if hypot(u,v)<=16 for cut in (0,4,8))
 for slope,width,pts in roof_rows:
  angle=atan(slope)+geo.a
  for px,py in pts:
   cx,cy=geo.xy(120.094+px/50000,36.012-py/61792)
   near=[g for g in previous if g.distance(Point(cx,cy))<54]
   exclude=unary_union(near)
   sh.prepare(exclude)
   for _,dx,dy,cut in choices:
    w=width-cut
    if w<34:continue
    x,y=cx+dx,cy+dy
    footprint=rot(x,y,w,13.35,angle)
    if not allowed.contains(footprint) or exclude.intersects(footprint):continue
    block(x,y,w,13.35,'villa',5,angle)
    previous.append(footprint.buffer(3.2,join_style=2))
    break
_build_terraces()

for i,(p,t) in enumerate(ways):
 if 'building' not in t or len(p)<3:continue
 po=poly(i)
 if po.is_empty:continue
 x,y=po.centroid.coords[0]
 if -2110<x<1600 and -515<y<1530 and not campus.buffer(10).contains(po.centroid) and i not in range(696,703):
  u,v,j,k=po.bounds;city.append([x,y,j-u,k-v,int(t.get('building:levels',3)),0])
# Sports grounds and green exclusions
sports=[(-619,438,119,183,'track'),(265,646,129,177,'track'),(594,224,134,179,'track'),(-1462,172,121,165,'track'),(269,843,56,33,'gym'),(221,843,36,31,'gym'),(318,841,36,31,'gym')]
for x,y,n,t in [(-251,600,7,'court'),(-284,637,3,'court'),(266,755,7,'court'),(269,787,9,'volley'),(-211,810,5,'volley'),(-671,552,4,'court'),(-671,585,4,'court'),(-697,411,2,'court'),(-697,446,2,'court'),(-697,481,2,'court')]:
 for j in range(n):sports.append((x+(j-(n-1)/2)*(14 if t=='volley' else 18),y,14 if t=='volley' else 17.7,23 if t=='volley' else 31.6,t))
for x,y,w,d,t in sports:halls.append(rot(x,y,w+1,d+1,0 if x<-1000 else -.04))
for x,y,w,d in [(-23,0,95,30),(-17,127,108,176),(-8,304,253,56),(-2,429,161,142),(-1536,438,89,67),(-375,607,25,26),(-863,221,19,19),(262,406,40,51),(-309,435,41,61),(-740,308,14,14)]:
 halls.append(rot(x,y,w,d))
lots.extend([rot(-23,3,100,64),rot(-2,435,167,120),rot(-6,380,155,47),rot(-1536,438,89,67),poly(156).buffer(8),rot(-11,272,64,46),rot(-18,34,113,25)])
for x,y in [(-495,184),(147,132),(-103,59),(478,423),(-382,546),(-51,505),(-518,524),(-1449,350),(317,100),(146,317),(784,414),(-345,582)]:
 park=rot(x,y,15,69)
 if park.intersects(unary_union(halls)) or park.intersects(wet):continue
 lots.append(park)
 for j in range(18):
  Y=y+j*3.5-30
  lanes.append([x-3,Y,-.04,5,.13])
  if random.random()<.71:inst.append(['car'+str(random.randrange(5)),x-3,Y+1.8,-.04,1])
for x,y,w,d,mode,f,a,n in blocks:
 if mode in ('city','villa') or len(n)<1:continue
 for k in range(6):inst.append(['bike',x+4+k*.88,y-d/2-2,-1.25,1])
 if w>50:inst.append(['sign',x-9,y-d/2-2,0,1])
for ring in [lake,east,pond]:
 r=ring.buffer(8).exterior
 for i in range(0,int(r.length),36):
  x,y=r.interpolate(i).coords[0];xx,yy=r.interpolate(i+1).coords[0]
  inst.append(['bench',x,y,atan2(yy-y,xx-x),1])
lot=unary_union(lots).buffer(0)
# polygon partition to avoid coplanar surfaces
for m,g,z in [('pavecabfae',lot,.045),('paved5cfc1',walk.difference(road.buffer(.25)),.115),('d0c7af',road.buffer(.25,quad_segs=1).difference(road),.122),('road61686b',road,.105),('9f9278',wet.buffer(1.8).difference(wet),.078),('water4a9c9b',wet,.083)]:add(m,g,z)
for t,p,q in [('asphalt',road,0)]: pass
# Greenery distribution
building=unary_union(halls)
excl=unary_union([building.buffer(2.6),wet.buffer(1.2),lot.buffer(.6),walk.buffer(.8),rot(-10,242,23,396)]);sh.prepare(excl)
sh.prepare(campus)
trees=[]
for x,y,ty in greens:
 if not sh.contains_xy(excl,x,y) and sh.contains_xy(campus,x,y):trees.append((x,y,random.randrange(4),rand(.9,1.27)))
for j in range(40500):
 x=rand(-1740,1110);y=rand(-212,930)
 if not sh.contains_xy(campus,x,y) or sh.contains_xy(excl,x,y):continue
 if (x<-1300 or x>710) and random.random()<.76:continue
 forest=(-1240<x<-730 and -20<y<575) or 355<y<529
 if not forest and random.random()<.26:continue
 v=random.random()
 trees.append((x,y,(random.randrange(5) if v<.80 else 5 if v<.91 else 6),rand(.85,1.61) if forest else rand(.74,1.4)))
for s in (-1,1):
 for j in range(13):
  y=47+12.9*j;trees.append((-21+.045*y+s*46,y,j%4,rand(.83,1.1)))
for j in range(14):
 for x in [-39,-24,21,35]:
  y=347+3*j
  if j in (1,4,7,10):trees.append((x,y,j%4,.52))
for i in range(3250):
 x=rand(-2300,1600);y=rand(-385,1380)
 if not sh.contains_xy(campus,x,y) and not sh.contains_xy(excl,x,y) and (x<-750 or y<0 or x>780):trees.append((x,y,random.randrange(6),rand(.8,1.7)))
# Follow both banks with clusters of willow, ground cover and reeds
for body in [lake,east,pond,stream]:
 r=body.buffer(2.45).exterior
 for i in range(0,int(r.length),3):
  x,y=r.interpolate(i).coords[0]
  if not (-67<x<35 and 200<y<256) and not sh.contains_xy(road,x,y):trees.append((x,y,6,rand(.49,1.11)))
 r=body.buffer(10.4).exterior
 for j in range(0,int(r.length),6):
  x,y=r.interpolate(j).coords[0]
  if not sh.contains_xy(excl,x,y) and random.random()<.72:trees.append((x,y,random.choice([0,1,2,4]),rand(.67,1.07)))
for k in [-1,1]:
 for i in range(39):
  y=49+i*4.1;x=-22+.045*y+k*51
  trees.append((x,y,6,1.1))
 for j in range(34):
  x=-210+.045*(j-18)*7+k*9; y=66+j*6.5
  if abs(y-107)>8 and (x<-210 or abs(y-244)>6):trees.append((x,y,j%4,rand(.87,1.23)))
for i in range(1400):
 x,y=rand(-1010,950),rand(946,1460)
 if not sh.contains_xy(walk,x,y) and not any(abs(x-u)<w/2+1 and abs(y-v)<d/2+1 for u,v,w,d,*_ in city):trees.append((x,y,random.randrange(6),rand(.7,1.54)))
print('prep',len(ground),len(trees),len(inst),len(blocks),len(city))
json.dump(dict(ground=ground,trees=trees,inst=inst,blocks=blocks,city=city,sports=sports,lanes=lanes,crossings=crossings,outline=list(campus.exterior.coords)),open('site.json','w',encoding='utf8'),ensure_ascii=False)
# convert signage glyphs to geometry
import glob
chars=set(''.join(open(p,encoding='utf8').read() for p in ['hero.py','parks.py','teach.py','props.py'] if __import__('os').path.exists(p))+''.join(b[-1] for b in blocks)+'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ山东科技大学青岛校区砚湖泰山广场励志坊博学于文笃行于道工程实训中心图书馆惟真求新观书亭')
glyph={}
for c in chars:
 if not c.isalnum():continue
 tp=TextPath((0,0),c,size=100,prop=FontProperties(fname='c:/windows/fonts/'+('STXINGKA.TTF' if c in '山东科技大学' else 'simhei.ttf')))
 g=Polygon()
 for p in tp.to_polygons():
  if len(p)>3:g=g.symmetric_difference(Polygon(p).buffer(0))
 if g.is_empty:continue
 g=g.simplify(.52)
 X,Y,W,H=g.bounds
 glyph[c]=[[[round((x-X)/(W-X)-.5,5),round((y-Y)/(H-Y)-.5,5)] for x,y in list(t.exterior.coords)[:3][::-1]] for t in sh.constrained_delaunay_triangles(g).geoms]
json.dump(glyph,open('glyph.json','w'))

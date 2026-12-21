import sys
sys.path.insert(0,'libs')
import xml.etree.ElementTree as ET, math, json
from shapely.geometry import Polygon,LineString,Point
from PIL import Image,ImageDraw,ImageFont
a=math.radians(-13.7)
def xy(x,y):
 x=(float(x)-120.1198842)*90160;y=(float(y)-35.9994909)*110955
 return (round(x*math.cos(a)-y*math.sin(a),2),round(y*math.cos(a)+x*math.sin(a),2))
tree=ET.parse('campus.osm')
def props(e):return {v.get('k'):v.get('v') for v in e.iter('tag')}
nodes={e.get('id'):xy(e.get('lon'),e.get('lat')) for e in tree.iter('node')}
ways=[([nodes[n.get('ref')] for n in e.iter('nd')],props(e)) for e in tree.iter('way')]
if __name__=='__main__':
 im=Image.new('RGB',(1950,1720),'#f9f7ed');dr=ImageDraw.Draw(im);fo=ImageFont.truetype('c:/windows/fonts/msyh.ttc',12)
 def p(x,y):return (x+1250,1500-y)
 for x in range(-1250,710,50):
  for y in range(-200,1500,50):
   dr.line([p(x,-200),p(x,1500)],'#d9dbd7' if x%100==0 else '#efefec')
   dr.line([p(-1250,y),p(700,y)],'#d9dbd7' if y%100==0 else '#efefec')
 for i,(pts,t) in enumerate(ways):
  q=[p(*u) for u in pts];name=t.get('name:zh',t.get('name',''))
  if len(pts)<2:continue
  x,y=LineString(pts).centroid.coords[0];n=p(x,y)
  if t.get('amenity')=='university' or t.get('landuse')=='education':dr.line(q,'#e47851',4)
  elif 'building' in t or t.get('leisure') or t.get('natural') or t.get('landuse') in ['forest','grass'] or 'water' in t:
   dr.polygon(q, '#c3b6af' if 'building' in t else '#9ed1ea' if 'water' in t or t.get('natural')=='water' else '#c2e0c5','#9a9590')
   dr.text(n,str(i),'#402a36',fo,anchor='mm')
   if -1220<x<650 and -130<y<1480:print(i,name,round(x),round(y),*[round(v) for v in LineString(pts).bounds],t.get('leisure',t.get('building',t.get('natural'))),t.get('sport',''),t.get('building:levels',''))
  elif t.get('highway'):dr.line(q,'#868893',2 if t['highway'] in ['path','footway'] else 5)
  elif 'waterway' in t:dr.line(q,'#2984ee',5)
 for el in tree.iter('node'):
  t=props(el);name=t.get('name:zh',t.get('name',''));x,y=nodes[el.get('id')]
  if name and -1150<x<600 and -70<y<1480:
   print('node',name,round(x),round(y))
   dr.text(p(x,y),name,'#226db4',fo,anchor='mt')
 for x in range(-1200,700,100):
  for y in range(-200,1501,100):
   if x in [-1200,0,600]:dr.text(p(x,y),str(y),'#b92114',fo)
   if y in [0,700,1400]:dr.text(p(x,y),str(x),'#b92114',fo,anchor='lb')
 im.save('plan.png')

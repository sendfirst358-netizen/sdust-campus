"""Rasterise the campus footprint from the same survey coordinates used in the GLB."""
import json
from PIL import Image, ImageDraw
from math import sin, cos
d=json.load(open('site.json',encoding='utf8'))
img=Image.new('P',(2960,1200))
img.putpalette(bytes.fromhex('c5d6c1 b2d2af f6f3e9 e4e5d8 ffffff 75bbcb 9badaf 608795 9ec8a1 dba490 9ac49d b5d4ae 87b492 b2c5c1'))
pen=ImageDraw.Draw(img)
def pt(x,y):return round(x+1840),round(1030-y)
def rect(x,y,w,h,a,c):
    pen.polygon([pt(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v) for u,v in [(-w/2,-h/2),(-w/2,h/2),(w/2,h/2),(w/2,-h/2)]],c)
pen.polygon([pt(*p) for p in d['outline']],1)
for x,y,k,r in d['trees']:
    if k==6:continue
    u,v=pt(x,y)
    pen.ellipse((u-4*r,v-4*r,u+4*r,v+4*r),[8,10,11,12][k%4])
for m,z,P in d['ground']:
    if m.startswith(('water','pave','road')):
        pen.polygon([pt(*p) for p in P],5 if m.startswith('water') else 4 if m.startswith('road') else 3 if z<.07 else 2)
for x,y,w,h,k,f,a,n in d['blocks']:
    rect(x,y,w,h,a,6)
    if k in ['ring','comb']:rect(x,y,w-28,h-28,a,3)
for x,y,w,h,k in d['sports']:
    rect(x,y,w,h,-.04,9 if k=='track' else 13)
    if k=='track':pen.rounded_rectangle([pt(x-w*.3,y+h*.42),pt(x+w*.3,y-h*.42)],35,12)
for x,y,w,h in [(-16,127,108,174),(-16,229,10,30),(-373,607,22,23),(-309,440,30,38)]:rect(x,y,w,h,-.045,2)
for x,y,w,h in [(-23,1,85,10),(-2,439,150,80),(-373,607,7,7),(-1536,438,62,40),(-862,221,8,8),(261,418,19,3),(-743,305,8,8)]:rect(x,y,w,h,-.045,7)
for s in [-1,1]:
    for j in range(13):
        a=s*(j+.5)*.036
        rect(-8.5+260*sin(a),547-260*cos(a)-12*sin(a),10,19,a-.045,7)
    for y in (153,166,180):rect(-16+s*14+(y-127)*.045,y,4,4,0,7)
for x,y,a,w,h in [(-266,747,-.81,4,98),(509,418,-.98,4,23),(525,424,-1.37,4,26),(535,403,-.055,4,49),(540,452,-.2,4,33)]:rect(x,y,w,h,a,2)
rect(-23,4,21,16,-.045,4)
rect(-9,287,27,25,-.045,2)
img.save('walkmap.png',optimize=True)

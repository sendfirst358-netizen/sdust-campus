"""SDUST Qingdao · 运动场及人文景观。以米为单位，正面朝南。"""
import math as _m

def _quad(x,y,w,d,z,mat):
    u=w/2
    v=d/2
    face([(x-u,y-v,z),(x+u,y-v,z),(x+u,y+v,z),(x-u,y+v,z)],mat)

def _rect(x,y,w,d,z,mat='faf8ed',s=.13):
    for a in (-1,1):
        _quad(x+a*(w-s)*.5,y,s,d,z,mat)
        _quad(x,y+a*(d-s)*.5,w-s*2,s,z,mat)

def _ring(x,y,z,r,s,mat='faf8ed',a=0,b=360,n=36):
    def vertex(k,r):
        t=_m.radians(a+(b-a)*k/n)
        return (x+r*_m.cos(t),y+r*_m.sin(t),z)
    for j in range(n):
        if s>=r:
            face([(x,y,z),vertex(j,r),vertex(j+1,r)],mat)
        else:
            face([vertex(j,r-s),vertex(j,r),vertex(j+1,r),vertex(j+1,r-s)],mat)

def track(variant=0):
    # 400 m, 8 巷。弯道从直段切点连续过渡
    box(0,0,-.43,129.5,187.8,1.00,'bbb8ac')
    _quad(0,0,107,185,.097,'788f4b')
    _quad(0,0,98,84.4,.125,'bc5441')
    _quad(0,0,73,84.4,.16,'458a67')
    for t in (-1,1):
        y=t*42.2
        a=0 if t==1 else 180
        _ring(0,y,.125,49,49,'bc5441',a,a+180,44)
        _ring(0,y,.16,36.5,36.5,'458a67',a,a+180,44)
        for j in range(9):
            r=36.52+1.22*j
            _ring(0,y,.215,r+.075,.15,'faeee2',a,a+180,44)
            _quad(t*r,0,.15,84.4,.215,'faeee2')
            if j<8:
                theta=_m.radians(11.7*j+a)
                x1,y1=_m.cos(theta),_m.sin(theta)
                q=r+1.22
                face([(x1*r,y+y1*r,.222),(x1*q,y+y1*q,.222),(x1*q-y1*.16,y+y1*q+x1*.16,.222),(x1*r-y1*.16,y+y1*r+x1*.16,.222)],'faeee2')
        for x in (-41.4,41.4):
            _quad(x,y,9.85,.19,.236,'f9eee0')
            for j in range(8):
                _quad(x+(j-3.5)*1.22,y*.67,.38,.12,.24,'f2edda')
        # sideline extensions
        _quad(t*47.8,0,.24,104,.169,'ede2c9')
    for j in range(16):
        _quad(0,(j-7.5)*6.55,68,6.55,.186,('55975c','62a367')[j%2])
    _rect(0,0,68,104.8,.249,s=.21)
    _quad(0,0,67.8,.22,.25,'faf8ed')
    _ring(0,0,.25,9.15,.22,n=48)
    _ring(0,0,.25,.36,.36,n=10)
    for t in (-1,1):
        _rect(0,t*44.15,40.32,16.5,.25,s=.2)
        _rect(0,t*49.65,18.32,5.5,.25,s=.2)
        _ring(0,t*41.4,.25,.33,.33,n=8)
        a=37 if t<0 else 217
        _ring(0,t*41.4,.25,9.15,.2,'faf8ed',a,a+106,18)
        for h in (-1,1):
            box(h*3.66,t*52.5,1.43,.13,.13,2.48,'f5f6f0')
            beam((h*3.66,t*52.5,2.6),(h*3.66,t*54.1,.22),.056,'f4f4ed')
            box(h*33.8,t*52.2,.96,.08,.08,1.5,'ffffff')
            box(h*33.6,t*52.2,1.54,.45,.035,.33,'ffb550')
        box(0,t*52.5,2.63,7.46,.14,.14,'f5f6f0')
        box(0,t*54.1,.24,7.46,.14,.14,'f5f6f0')
        for i in range(-7,8):
            beam((i*.46,t*52.5,2.60),(i*.46,t*54.1,.26),.019,'b3cec0',4)
    # 观众席，分段色带与通道
    for t in (-1,1):
        east=t>0
        if variant==2 or (east and variant!=1):continue
        nrow=6 if east else 11
        box(t*56,0,.52,13.2,96,.92,'8e9088')
        for j in range(nrow):
            h=1.05+j*.48
            x=t*(50.3+j*.98)
            box(x,0,h/2,1.01,94,h,'c6c6bc')
            for m in range(5):
                col=('e4b63f','55a1bc','f6f3e8','5099c8','d3a748')[m]
                box(x,18.8*(m-2),h+.145,.75,17.3,.295,col)
        box(t*(50+j*.98),0,h+.61,.15,94,.92,'edeae0')
        if not east and variant==0:
            for y in range(-13,14,9):
                box(-61.4,y,5.7,.67,.59,11.4,'e8e3d8')
                beam((-61.4,y,8),(-51,y,11.7),.175,'cad1ca')
            for k in range(4):
                box(-60.5+k*3.65,0,11.22+.25*k,3.74,31,.39,'e0e3de')
            box(-54.8,0,12.19,14.79,30,.14,'e3e7e3')
            for y in range(-15,16,3):
                box(-54.8,y,12.32,14.79,.12,.16,'a6b1b0')
    for t in (-1,1):
        if variant==2:continue
        for y in (-58,58):
            x=t*55
            cyl(x,y,10.6,.39,21,'818f92',8,.19)
            box(x,y,21.82,.62,4.75,2.73,'5a6c73')
            for m in range(3):
                for k in range(5):
                    box(x-.32*t,y+(k-2)*.89,21.82+.8*(m-1),.12,.67,.6,'fff5d1')

def court():
    # FIBA 半圆、禁区及玻璃篮板
    white='fff3df'
    box(0,0,-.21,17.94,31.92,.60,'b46551')
    _quad(0,0,15,28,.12,'3a8063')
    _rect(0,0,15,28,.2,white,.115)
    _quad(0,0,15,.125,.2,white)
    _ring(0,0,.2,1.86,.12,white,n=20)
    for t in (-1,1):
        _quad(0,t*11.08,4.93,5.83,.135,'b86956')
        _rect(0,t*11.08,4.93,5.83,.184,white,.11)
        _ring(0,t*8.17,.18,1.85,.115,white,n=18)
        a=12 if t<0 else 192
        _ring(0,t*12.42,.21,6.8,.12,white,a,a+156,18)
        for i in (-1,1):
            _quad(i*6.59,t*12.51,.12,3,.23,white)
        box(0,t*15.1,1.6,.22,.22,3.16,'33677a')
        box(0,t*14.0,3.21,.16,2.4,.17,'33677a')
        box(0,t*12.83,3.57,1.83,.075,1.1,'d8e4dc')
        box(0,t*12.77,3.28,.64,.08,.41,'c45e37')
        _ring(0,t*12.49,3.1,.263,.068,'f28635',n=10)

def volley():
    box(0,0,-.21,12.95,21.95,.60,'c46757')
    _quad(0,0,9,18,.123,'425e81')
    _rect(0,0,9,18,.174,'fffbeb',.115)
    for x in (-5.2,5.2):
        box(x,0,1.38,.13,.13,2.64,'34647c')
    for y in (-3,0,3):
        _quad(0,y,9,.12,.174,'fffbeb')
    for k in range(5):
        box(0,0,1.53+k*.245,10.39,.025,.063 if k==4 else .022,'fffcee' if k==4 else '6b706a')

def gym():
    brick='9d503d'
    stone='ece4d5'
    box(0,0,5,52,33,10.2,brick)
    for t in (-1,1):
        box(0,t*16.53,6,51.8,.16,5.65,'glass42677c')
        box(0,t*16.62,9,52,.5,.24,stone)
        box(0,t*16.62,5.87,52,.4,.175,stone)
        box(0,t*16.62,3.1,52,.5,.21,stone)
        for k in range(-8,9):
            box(3.03*k,t*16.75,6.1,.35,.5,6.12,stone)
            box(3.03*k,t*16.7,1.54,2.31,.28,2.84,'glass305667')
        for k in range(-5,6):
            box(t*25.91,3.1*k,6.22,.66,.51,9.15,stone)
            box(t*26.02,3.1*k+1.45,7.41,.14,2.41,3.92,'glass52798b')
        box(t*26.1,0,9.45,.58,32.97,.28,stone)
    box(0,-17.18,3.19,15.1,1.63,.37,stone)
    for x in range(-6,7,3):
        box(x,-17.44,1.55,.2,.22,3.1,stone)
    for i in range(14):
        x=i*3.85-26.95
        X=x+3.85
        h=lambda u: 14.2-4.14*(u/26.95)**2
        for t in (-1,1):
            y=t*17.23
            p=[(x,y,9.93),(X,y,9.93),(X,y,h(X)),(x,y,h(x))]
            face(p if t<0 else p[::-1],'d2d9d8')
        face([(x,-17.23,h(x)),(X,-17.23,h(X)),(X,17.23,h(X)),(x,17.23,h(x))],'94b0bd' if i not in (4,9) else '658995')
        box(x,0,h(x),.21,34.7,.25,'ced7d5')
def _helical(x,y,turn):
    # 时乘六龙：柱础、叠涩、盘龙与柱头
    stone='aa8473'
    box(x,y,.43,4.6,4.6,.63,'b7a394')
    box(x,y,.99,3.51,3.51,.51,'c4b5a7')
    cyl(x,y,1.44,1.54,.52,'ae8c79',12,1.21)
    cyl(x,y,6.18,1.04,9.2,stone,16,.87)
    for z,r in [(1.84,1.2),(2.11,1.13),(10.54,1.08),(10.91,1.31),(11.51,1.16)]:
        cyl(x,y,z,r,.24,'d1afa0',12,r-.08)
    cyl(x,y,11.24,.95,.74,stone,12,.85)
    cyl(x,y,11.92,.93,.71,'bc9988',12,.49)
    cyl(x,y,12.5,.45,.6,'bf9982',8,.14)
    last=None
    for j in range(18):
        t=j*.67+turn
        p=(x+(1.02-j*.007)*_m.cos(t),y+(1.02-j*.007)*_m.sin(t),2.35+.441*j)
        if last:beam(last,p,.16 if j<4 else .225,'d2ac94',5)
        last=p
    cyl(p[0],p[1],p[2],.37,.65,'cba68e',6,.26)

def _bronzeding(x,y):
    box(x,y,.52,3.08,3.08,.88,'aea49c')
    box(x,y,1.05,3.47,3.47,.21,'ded8c7')
    for t in (-1,1):
        for s in (-1,1):
            box(x+t*.56,y+s*.5,1.6,.22,.23,1,'554b37')
        for j in (-1,1):
            box(x+t*.7,y+j*.25,3.04,.14,.14,.68,'736646')
        box(x+t*.7,y,3.41,.14,.7,.15,'6d5e3f')
    box(x,y,2.26,1.8,1.65,1.11,'66573f')
    box(x,y,2.81,2,1.87,.11,'8d7851')
    box(x,y,2.89,1.71,1.57,.06,'372f25')

def plaza():
    # 规划绿岛范围依照校园广场图，108 × 174
    box(0,0,-.66,108,174,1.68,'pavecdc6b9')
    for i in range(-8,9):
        _quad(6*i,0,.21,174,.204,'b4ab9d')
    for i in range(-14,15):
        _quad(0,6*i,108,.19,.211,'b7ae9f')
    for s in (-1,1):
        _quad(s*7.72,0,.79,174,.22,'b49783')
        _quad(s*8.39,0,.22,174,.222,'906e61')
        _quad(0,38+s*5,108,.64,.228,'b09687')
        _quad(0,-32+s*5,108,.64,.228,'b09687')
        for q,(x,y,w,d) in enumerate(((43,-62,21,43),(21.5,-74,23,19),(43,1,21,43),(23,14,20,21),(28,27,17,12),(28,58,19,24),(18,67,17,13),(40,77,16,19))):
            box(x*s,y,.265+q*.004,w,d,.18,'c5b59a')
            box(x*s,y,.38+q*.008,w-.68,d-.68,.15,('grass7c984d' if d>20 else 'grass879d50'))
        for y in (-71,-51,-11,10,59,77):
            for x,r in [(41,2.46),(45,2.21),(48,1.73)]:
                cyl(x*s,y,.78,r,1.1,'577a37' if y!=59 else '6c873a',8,r*.66)
        for y in (-56,-46,-14,-4,53,68):
            box(31*s,y,.47,.8,4,.37,'916c45')
            for a in (-1,1):
                box(31*s,y+a*1.7,.29,.7,.32,.37,'6b6259')
        for y in (-71,-26,28,79):
            cyl(48*s,y,3.53,.14,6.4,'485050',7,.091)
            cyl(48*s,y,6.81,.91,.19,'555a51',10)
            cyl(48*s,y,6.57,.38,.34,'fff1cc',10,.71)
        for v in (-1,1):
            P=[(s*x,-32+v*y) for x,y in ((7,20),(19.7,7.3),(25,7.3),(25,25),(7,25))]
            if s*v<0:P.reverse()
            for j in range(5):
                x,y=P[j]
                u,w=P[(j+1)%5]
                face([(s*19,-32+v*19,.42),(x,y,.42),(u,w,.42)],'789241')
                beam((x,y,.57),(u,w,.57),.41,'65833f',6)
        for j in range(3):
            _helical(s*14.0,26+13.4*j,(1-s)*1.1+j*.91)
        _bronzeding(6*s,80)
    _ring(0,-32,.231,15.28,.73,'a98b78',n=64)
    cyl(0,-32,.335,13.4,.29,'b19f8d',56)
    cyl(0,-32,.458,13.04,.14,'809443',56)
    _ring(0,-32,.55,12.4,.89,'647f3d',n=56)
    _ring(0,-32,.564,11.48,.47,'c08556',n=56)

def clocktower():
    # 钟楼广场，四向表盘与独立刻度
    stone='e0d4bd'
    brick='9e523d'
    trim='b8af9a'
    for j in range(4):
        box(0,0,.09+j*.18,16-1.28*j,16-1.28*j,.18,stone)
    for s in (-1,1):
        for t in (-1,1):
            box(s*2.13,t*2.13,5.81,1.21,1.21,10.2,brick)
            box(s*2.13,t*2.13,1.65,1.56,1.56,1.89,trim)
            box(s*2.13,t*2.13,2.67,1.76,1.76,.28,stone)
            box(s*2.13,t*2.13,9.77,1.54,1.54,.34,stone)
            box(s*2.56,t*2.56,13.1,.46,.46,4.89,stone)
    box(0,0,7.65,4.21,4.21,6.25,'62463f')
    box(0,0,10.38,6.22,6.22,.5,stone)
    box(0,0,12.88,5.33,5.33,4.74,brick)
    box(0,0,15.13,6.14,6.14,.52,stone)
    box(0,0,15.6,6.62,6.62,.32,trim)
    for j in range(4):
        a=j*_m.pi/2
        def loc(u,h,d):
            return (u*_m.cos(a)+d*_m.sin(a),u*_m.sin(a)-d*_m.cos(a),h+12.87)
        for k in range(7):
            box(*loc(0,-7.02+.52*k,2.2),3.01,.21,.067,trim,a)
        for r,d,c in [(1.92,2.71,'655c4f'),(1.79,2.79,'f6f0dc')]:
            for k in range(32):
                u,v=k*_m.pi/16,(k+1)*_m.pi/16
                face([loc(0,0,d), loc(r*_m.cos(u),r*_m.sin(u),d),loc(r*_m.cos(v),r*_m.sin(v),d)],c)
        for k in range(12):
            u=k*_m.pi/6
            beam(loc(1.45*_m.cos(u),1.45*_m.sin(u),2.81),loc(1.69*_m.cos(u),1.69*_m.sin(u),2.81),.049,'604e41',4)
        beam(loc(0,0,2.84),loc(-.87,.58,2.84),.087,'362f2b')
        beam(loc(0,0,2.85),loc(1.12,.77,2.85),.071,'362f2b')
        face([loc(-3.21,2.89,3.21),loc(3.21,2.89,3.21),(0,0,18.7)],'576e6f')
        beam(loc(-3.21,2.89,3.21),(0,0,18.7),.11,'87918c')
    cyl(0,0,18.88,.25,.93,'b69863',8,.036)

def arch():
    # 石质三间牌坊
    stone='d8cebb'
    dark='ac9d8c'
    for s in (-1,1):
        for x,h in ((3.25,8.8),(7.35,6.33)):
            box(x*s,0,.21,1.85,3.45,.42,dark)
            box(x*s,0,1.13,1.09,2.93,1.5,stone)
            box(x*s,0,h/2,.84,.93,h,stone)
            box(x*s,0,h-.32,1.2,1.06,.24,dark)
            cyl(x*s,0,h+.295,.42,.75,stone,8,.125)
            for t in (-1,1):
                cyl(x*s,1.04*t,1.86,.37,.49,dark,10,.25)
        for x,w,h in [(0,7.8,7.18),(5.55,5.08,5.19)]:
            if s<0 and x==0: continue
            x*=s
            box(x,0,h,w,.74,1.46,stone)
            box(x,0,h-.78,w,.98,.22,dark)
            box(x,0,h-1.18,w,.71,.62,'c2b6a5')
            for j in range(-4,5):
                box(x+w*j/10,0,h+.78,.25,1.43,.29,dark)
            for k in range(4):
                box(x,0,h+.98+k*.139,w+.58-.31*k,2.52-.62*k,.17,'b5ab9e')
            for t in (-1,1):
                for v in (-1,1):
                    beam((x+t*(w*.5-1.29),v*.82,h+1.19),(x+t*(w*.5+.38),v*1.13,h+1.55),.12,stone)
                beam((x+t*(w*.5-.65),0,h-2.72),(x+t*(w*.5-1.87),0,h-1.46),.198,dark)
    for s,txt in [(-1,'博学于文'),(1,'笃行于道')]:
        box(0,s*.393,7.15,4.7,.09,1.27,dark)
        box(0,s*.44,7.15,4.45,.08,1.13,'e7ddcb')
        label(txt,0,s*.495,7.17,3.88,.93,'80442f',0 if s<0 else _m.pi)

def pavilion():
    # 石亭的攒尖顶，檐口逐级起翘
    stone='d1cdc1'
    for j in range(3):
        cyl(0,0,.12+j*.22,4-.33*j,.24,stone,12)
    def p(i,r,z):
        a=i*_m.pi/3
        return (r*_m.cos(a),r*_m.sin(a),z)
    for k in range(6):
        x,y,_=p(k,2.43,0)
        cyl(x,y,2.09,.178,3.02,stone,10)
        cyl(x,y,.85,.27,.47,'bfb9aa',8)
        cyl(x,y,3.46,.27,.36,'bfb9aa',8)
        if k not in (1,4):
            for z in (1,1.34):
                beam(p(k,2.43,z),p(k+1,2.43,z),.09,stone)
        beam(p(k,2.43,3.47),p(k+1,2.43,3.47),.17,stone)
        for r1,r2,z1,z2 in [(4,2.62,4.06,4.11),(2.62,1.31,4.11,4.65),(1.31,.19,4.65,5.59)]:
            def q(i,r,z):
                X,Y,_=p(k,r,z)
                u,v,_=p(k+1,r,z)
                return X*(1-i)+u*i, Y*(1-i)+v*i,z-4*i*(1-i)*.46*(r/4)**2
            for j in range(6):
                a=j/6
                b=(j+1)/6
                face([q(a,r1,z1),q(b,r1,z1),q(b,r2,z2),q(a,r2,z2)],'707c79')
                beam(q(a,r1,z1),q(a,r2,z2),.032,'87918c',4)
            beam(p(k,r1,z1),p(k,r2,z2),.095,'abb3a9')
        beam(p(k,4,4.06),p(k,4.25,4.31),.094,'b7b8a9')
    cyl(0,0,5.83,.31,.54,stone,10,.13)
    cyl(0,0,1.02,.2,.74,stone,8)
    cyl(0,0,1.42,.83,.17,stone,12)

def fame():
    box(0,0,-.13,30,38,.4,'879c58')
    box(0,0,.075,13,38,.121,'cec4b4')
    for s in (-1,1):
        box(s*12.3,0,.29,1,36,.66,'4e773d')
        for j in range(5):
            y=(j-2)*7.32
            x=s*8
            m='5b5945' if j%2 else '524d3e'
            box(x,y,.21,3,3,.32,'bbaf9f')
            box(x,y,1.03,1.63,1.63,1.4,'928173')
            box(x,y,1.77,1.95,1.95,.19,'c5b9ad')
            box(x-s*.83,y,1.13,.04,.72,.31,'af9862')
            for i in (-1,1):
                beam((x+i*.06,y+.21*i,1.91),(x,y+.12*i,2.9),.142,m)
                beam((x,y+.34*i,3.53),(x-.23*s,y+.38*i,3.05),.103,m)
                beam((x-.23*s,y+.38*i,3.05),(x-.43*s,y+.14*i,3.2+.13*i),.097,m)
            cyl(x,y,3.11,.27,.9,m,8,.395)
            cyl(x,y,3.6,.14,.27,m,7)
            cyl(x-.03*s,y,3.89,.168,.39,m,8,.25)
            cyl(x-.03*s,y,4.16,.25,.17,m,8,.111)
            box(x-.23*s,y,3.91,.095,.1,.13,m)

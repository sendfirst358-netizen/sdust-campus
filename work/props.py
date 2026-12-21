"""Street furniture. Coordinates in metres, wheels and legs on local z=0."""

def car(i):
    from math import sin,cos,tau
    paint=['edece5','688699','c5c8c5','434a54','a34638'][i%5]
    asphalt,chrome,glass,trim='272933','b1b8b7','glass395466','363f46'
    tall=i%5 in (1,3)
    dz=.16 if tall else 0
    # Swept body. Stations are x, lower/upper half width, sill and hood level.
    def strip(seq,cols):
        loops=[[(x,-w,z),(x,w,z),(x,v,t),(x,-v,t)] for x,w,v,z,t in seq]
        face(loops[0][::-1],cols[0][1])
        face(loops[-1],cols[-1][1])
        for a,b,(roof,side) in zip(loops,loops[1:],cols):
            for j,m in enumerate((asphalt,side,roof,side)):
                k=(j+1)%4
                face([a[j],a[k],b[k],b[j]],m)
    strip([(-2.23,.77,.77,.31,.85+dz),(-2.05,.86,.86,.26,.92+dz),
           (-1.39,.87,.87,.24,.96+dz),(.91,.87,.86,.24,.92+dz),
           (2.05,.86,.81,.26,.8+dz),(2.25,.75,.74,.33,.73+dz)],
          [(paint,paint)]*5)
    xrear=-1.89 if tall else -1.49
    xroof=-1.48 if tall else -.87
    strip([(xrear,.81,.809,.9+dz,.94+dz),(xroof,.829,.69,.90+dz,1.45+dz),
           (.38,.829,.69,.90+dz,1.46+dz),(1.06,.806,.805,.89+dz,.925+dz)],
           [(glass,glass),(paint,glass),(glass,glass)])
    for side in (-1,1):
        y=side*.86
        for x in [-1.41,1.45]:
            beam((x,y-.105,.34),(x,y+.105,.34),.338,asphalt,8)
            beam((x,side*.963,.34),(x,side*.976,.34),.201,chrome,6)
            cap=[(x+a,side*.979,.34+b) for a,b in ((-.069,-.069),(.069,-.069),(.069,.069),(-.069,.069))]
            face(cap if side<0 else cap[::-1],trim)
        for x,rx,c in [(xrear,xroof,paint),(-.21,-.21,trim),(1.06,.38,paint)]:
            beam((x,side*.826,.936+dz),(rx,side*.697,1.46+dz),.047,c,4)
        for x in (-.87,-.04):
            box(x,y,.82+dz,.2,.055,.047,chrome)
        box(0,y,.32,2.19,.09,.10,trim)
        box(.82,side*.931,.98+dz,.23,.22,.13,paint)
        box(2.208,side*.591,.651+dz,.14,.34,.14,'fff8d8')
        box(-2.21,side*.62,.726+dz,.09,.31,.185,'c83029')
    box(2.253,0,.528+dz,.025,.762,.235,trim)
    box(2.274,0,.5+dz,.027,.43,.139,'245982')
    box(-2.25,0,.536+dz,.047,.43,.139,'245982')


def bike():
    from math import sin,cos,tau
    rubber,metal,paint='292c32','939a99','f3ad26'
    # Profiled rims, a simple set of spokes and front basket.
    for x in [-.547,.547]:
        def v(i,r=.329,y=0):
            a=tau*i/14
            return x+r*cos(a),y,.329+r*sin(a)
        for i in range(14):
            face([v(i,.329,-.025),v(i,.329,.025),v(i+1,.329,.025),v(i+1,.329,-.025)],rubber)
            for s in (-1,1):
                loop=[v(i,.329,.025*s),v(i+1,.329,.025*s),v(i+1,.287,.025*s),v(i,.287,.025*s)]
                face(loop if s<0 else loop[::-1],rubber)
            if not i%2:
                face([v(i,.0),v(i-.12,.297),v(i+.12,.297)],metal)
                face([v(i,.0),v(i+.12,.297),v(i-.12,.297)],metal)
        beam((x,-.077,.329),(x,.077,.329),.054,paint,5)
    hub=(-.547,0,.329)
    head=(.37,0,.845)
    crank=(-.133,0,.293)
    saddle=(-.232,0,.827)
    for a,b,r,c in [(hub,saddle,.023,paint),(hub,crank,.029,metal),(saddle,crank,.034,paint),
                    (crank,head,.052,paint),((.547,0,.329),head,.034,paint),(head,(.302,0,1.071),.026,metal),
                    ((.302,-.296,1.071),(.302,.296,1.071),.023,rubber),
                    ((-.232,0,.827),(-.25,0,.916),.027,metal)]:
        beam(a,b,r,c,5)
    box(-.256,0,.929,.245,.147,.068,rubber)
    box(.569,0,.806,.30,.356,.171,'475969')
    box(.569,0,.896,.32,.366,.04,paint)
    box(.569,0,.921,.28,.326,.015,'263849')


def bench():
    wood,edge,metal='af7041','ce965f','3a454a'
    for s in [-1,1]:
        x=.77*s
        for y in [-.209,.209]:
            box(x,y,.197,.091,.084,.394,metal)
            box(x,y,.043,.139,.124,.086,'58605e')
        box(x,0,.396,.093,.615,.089,metal)
        beam((x,.209,.357),(x,.31,.908),.057,metal,5)
        box(x,-.145,.536,.068,.082,.281,metal)
        box(x,.064,.672,.071,.513,.051,metal)
    for i in range(5):
        box(0,-.251+i*.12,.448,1.956,.098,.045,(wood,edge)[i%2])
    for i in range(3):
        box(0,.209+i*.023,.606+i*.12,1.956,.051,.105,(edge,wood)[i%2])


def lamp():
    iron,alum='48545e','a5abad'
    cyl(0,0,.14,.25,.28,'8a908b',8,.196)
    cyl(0,0,.61,.158,.69,iron,8,.131)
    cyl(0,0,3.81,.097,5.92,alum,8,.065)
    beam((0,0,6.67),(0,-1.2,6.98),.058,alum,6)
    box(0,-1.367,6.979,.34,.765,.145,iron)
    box(0,-1.391,6.886,.301,.653,.054,'fff5d4')


def sign():
    iron,cream='47545a','f5f2e4'
    cyl(0,0,.139,.19,.278,'b1b8b0',8,.179)
    cyl(0,0,1.485,.064,2.62,iron,8)
    cyl(0,0,2.86,.097,.143,'8c9790',8,.023)
    for i,s in enumerate([-1,1]):
        z=2.53-.426*i
        x=.552*s
        box(x,0,z,1.483,.096,.35,'1d5c77')
        box(x,-.054,z+.152,1.421,.022,.016,cream)
        box(x,-.054,z-.152,1.421,.022,.016,cream)
        box(s*1.02,-.056,z,.253,.012,.044,cream)
        v=[(s*1.061,-.067,z+.101),(s*1.192,-.067,z),(s*1.061,-.067,z-.101)]
        face(v[::-1] if s>0 else v,cream)
        for j in range(3):
            box(s*(.292+j*.17),-.059,z+.046,.115,.019,.082,'cbdedc')
        box(s*.493,-.059,z-.061,.62,.015,.029,'88adbb')

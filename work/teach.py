"""Teaching buildings, Qingdao campus. Coordinates in metres along campus axes.

The long J1 facade is based on the school yearbook's south elevation,
the library oblique aerial and OpenStreetMap way 510567644.
"""


def mainhall():
    from math import sin, cos
    red, tile, deep = 'ab5543', 'b8624d', '803b33'
    white, stone, grey = 'f2e9d8', 'd9cbb9', '9c9b90'
    dark, steel = '344655', 'a8b4b8'
    panes = ('glass416174','glass395563','glass4a6779','glass577384')
    # The entrance is a through-passage four storeys high. The two teaching
    # floors above it rest on the paired red-brick stair and lift towers.
    level = 4.08
    Y = -17.4
    box(0,Y,20.58,29.12,18.9,9.88,red)
    box(0,Y,15.59,29.33,19.1,.46,dark)
    box(0,Y,25.53,29.14,19.18,.32,white)
    box(0,Y,25.74,29.07,18.66,.15,'b2b2a8')
    # Crossbeams in the shaded soffit, and the lit recesses of the passage.
    for i in range(-3,4):
        box(0,Y+i*2.95,15.31,29.17,.42,.5,'807972')
        for q in (-1,1):
            box(9*q,Y+i*2.95,15.055,.87,.45,.12,'fee9be')
    for side in (-1,1):
        f = Y+side*9.45
        box(0,f+side*.08,15.97,29.26,.48,.44,white)
        for i in range(2):
            z=18.43+i*level
            for j in range(-3,4):
                x=j*4.14
                box(x,f+side*.09,z,3.49,.33,2.36,deep)
                box(x,f+side*.22,z,3.23,.22,2.16,panes[(i+3*j)%4])
                box(x,f+side*.38,z+.47,3.23,.13,.096,steel)
                for k in (-1,0,1):
                    box(x+.81*k,f+side*.36,z,.105,.13,2.13,steel)
            box(0,f+side*.25,z-1.19,29.1,.58,.19,white)
        box(0,f+side*.26,24.77,29.23,.68,.46,white)
        box(0,f+side*.28,25.87,29.23,.63,.52,stone)
    for side in (-1,1):
        x=side*19.3
        box(x,Y,16.55,9.9,23.86,33.1,red)
        box(x,Y,1.03,10.06,24.07,2.06,'88776b')
        box(x,Y,33.19,10.15,24.12,.32,white)
        box(x,Y,33.4,9.53,23.27,.16,'b9b6ad')
        box(x,Y+3,33.94,4.6,6.7,1.18,'965347')
        box(x,Y+3,34.61,4.96,7.08,.28,stone)
        for fwd in (-1,1):
            wall = Y+fwd*11.93
            def front(u,p,z,w,d,h,m):
                box(x+u,wall+fwd*p,z,w,d,h,m)
            front(0,.11,15.44,4.45,.26,27.16,'glass274558')
            for u in (-2.3,2.3):
                front(u,.32,15.71,.32,.82,27.98,tile)
            for u in (-1.03,0,1.03):
                front(u,.28,15.42,.087,.18,27.18,steel)
            for i in range(14):
                front(0,.29,2.34+i*2.04,4.37,.22,.11,steel)
            for i in (1,2,3,4,5,6,7):
                front(0,.4,.12+i*level,9.88,.22,.14,stone)
            front(0,.15,29.03,4.9,.6,.3,stone)
            front(0,.26,2.09,5.2,.38,3.7,'glass203847')
            for u in (-2.34,-1.17,0,1.17,2.34):
                front(u,.55,2.15,.14,.21,3.39,steel)
            front(0,.65,3.25,5.14,.19,.16,steel)
            front(0,1.54,4.25,7.55,3.4,.48,white)
            front(0,1.55,4.57,7.32,3.37,.19,grey)
            # Bronze pull handles, push plates and privacy strip on the doors.
            front(0,.63,.75,5.03,.095,.19,'7d837d')
            front(0,.63,1.89,5.03,.022,.116,'96b6b0')
            front(0,3.24,4.05,7.55,.09,.086,'928c81')
            for j in (-1.17,1.17):
                for k in (-1,1):
                    front(j+.164*k,.72,1.81,.037,.048,.684,'d8c6a8')
                    for z in (1.51,2.11):
                        front(j+.164*k,.60,z,.036,.24,.04,'b3a183')
            for j in (-3.31,3.31):
                front(j,1.64,3.94,.312,.322,.163,'726a5c')
                front(j,1.64,3.851,.294,.304,.031,'fff3cd')
            for n in range(4):
                h=.64-n*.15
                front(0,1+n*.48,h*.5,7.56,2.12+n*.47,h,stone)
                front(0,1.991+n*.715,h+.005,7.38,.054,.014,'877972')
        # Gallery-facing doors, stone plinths and corner returns.
        for i in (-1,0,1):
            box(side*14.31,Y+i*6.2,2.1,.24,4.8,4.2,'glass334b59')
            box(side*14.22,Y+i*6.2,4.36,.52,5.08,.26,stone)
            box(side*14.13,Y+i*6.2,2.79,.16,4.82,.144,'66727b')
            box(side*14.12,Y+i*6.2,.109,.16,4.82,.218,'767a76')
            box(side*14.16,Y+i*6.2,1.23,.069,4.82,.13,'a4b3ad')
            for j in (-1,0,1):
                box(side*14.16,Y+i*6.2+j*1.22,2.24,.18,.13,3.85,steel)
            for j in (-1,1):
                v=Y+i*6.2+j*.172
                box(side*14.035,v,1.17,.033,.041,.72,'c7b993')
                for z in (.853,1.49):
                    box(side*14.111,v,z,.15,.041,.033,'9b916e')
                box(side*14.16,Y+i*6.2+j*2.36,2.12,.19,.116,4.24,grey)
        # Corridor returns viewed close up from the central passage.
        for j in (-1,1):
            for i in range(3):
                box(side*14.212,Y+10.4*j,.51+.57*i,.088,2.97,.033,'6c635d')
            box(side*14.199,Y+10.43*j,2.65,.124,1.31,.77,'455665')
            label('J1',side*14.122,Y+10.43*j,2.65,.742,.461,'fff5e1',-side*1.5707963)
            for v in (2.98,9.09):
                box(side*14.18,Y+v*j,3.54,.25,.25,.46,'525653')
                box(side*14.039,Y+v*j,3.54,.078,.205,.39,'ffedca')
        # Insulated expansion joints along the reveals of the upper floors.
        for z in (5.66,9.74,13.82):
            for j in range(-2,3):
                box(side*14.288,Y+j*4.52,z,.211,3.34,2.04,'glass314960')
                box(side*14.17,Y+j*4.52,z-1.028,.28,3.68,.121,stone)
                box(side*14.15,Y+j*4.52,z+.432,.17,3.31,.091,steel)
                box(side*14.15,Y+j*4.52,z,.17,.116,2,steel)
        for i in range(1,8):
            box(x,Y,level*i,10.2,23.93,.15,stone)
        box(x,Y-12.48,6.18,2.8,.7,1.23,'16466e')
        label('J1',x,Y-12.89,6.18,1.46,.87,'f8edda')

    # Curved masonry wings. t measures setback from the curved south facade.
    R = 267.
    def pt(s,t,z):
        a=s/R
        return ((R-t)*sin(a),R-28.42-(R-t)*cos(a),z)
    def part(s,t,z,w,d,h,m):
        box(*pt(s,t,z),w*(R-t)/R,d,h,m,s/R)
    def arc(s,t,z,w,d,h,m):
        # Full-depth sections follow radial joints, without the triangular
        # cracks that appear between rotated rectangular buildings.
        lower=[pt(s+x*w/2,t+y*d/2,z-h/2) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        upper=[(x,y,Z+h) for x,y,Z in lower]
        face(lower[::-1],m)
        face(upper,m)
        for j in range(4):
            k=(j+1)%4
            face([lower[j],lower[k],upper[k],upper[j]],m)
    bay=6.38
    for side in (-1,1):
        for i in range(16):
            s=side*(23.60+(i+.5)*bay)
            dep=22.22 if i<9 else 17.35
            plaster=i in (2,3,4,5,7,8,9,10,11,12,13,14)
            stair=i in (6,15)
            # Six levels. Pale middle storeys and strong brick end stops.
            arc(s,dep/2,12.4,bay,dep,24.8,red)
            arc(s,dep/2,.74,bay,dep+.36,1.48,'887569')
            if plaster:
                part(s,0,9.99,bay+.026,.27,13.13,white)
                part(s,dep,11.16,bay+.013,.23,15.57,stone)
            arc(s,dep/2,24.91,bay,dep+.58,.48,white)
            arc(s,dep/2,25.21,bay,dep-.81,.18,'b9b8ac')
            for t in (.07,dep-.07):
                part(s,t,25.47,bay+.05,.56,.83,red)
                part(s,t,25.97,bay+.07,.74,.18,white)
            if i in (0,2,6,9,15):
                part(s,dep/2,25.75,.32,dep,.95,stone)
            if stair:
                # Projecting brick staircase bay with a vertical slot window.
                part(s,-.31,13.42,bay-.12,1.66,26.84,tile)
                part(s,-1.2,12.82,3.63,.26,23.1,'glass344e60')
                for j in (-1,0,1):
                    part(s+j*.89,-1.39,12.77,.12,.18,22.91,steel)
                for j in range(11):
                    part(s,-1.39,2.41+j*2.09,3.71,.26,.18,stone)
                part(s,3.9,26.1,bay-.14,9.8,3.15,red)
                part(s,3.92,27.8,bay+.35,10.46,.37,stone)
                part(s,3.92,28.02,bay-.35,9.93,.16,grey)
                part(s,-1.29,25.1,bay,.35,.52,white)
                part(s,-1.53,4.23,bay+.4,4.94,.5,white)
                for j in range(5):
                    h=.82-.15*j
                    part(s,-2.61-j*.38,.5*h,bay+1,3.39,h,stone)
            else:
                for j in range(6):
                    z=2.42+level*j
                    # Wide classroom window, transom, four equal casements.
                    tint=panes[(i*19+(j*3 if side>0 else j))%4]
                    part(s,-.16,z,5.39,.29,2.44,deep if j>3 or not plaster else '91877b')
                    part(s,-.29,z,5.05,.17,2.19,tint)
                    for r in (-1,0,1):
                        part(s+r*1.26,-.43,z,.112,.104,2.21,steel)
                    part(s,-.46,z+.49,5.12,.13,.104,steel)
                    part(s,-.39,z-1.23,5.46,.57,.18,white)
                    if j in (3,4):
                        part(s,-.37,z+1.58,bay+.012,.63,.3,stone if j==3 else white)
                if i in (1,5,9,13):
                    part(s+side*bay/2,-.21,12.55,.47,1.05,25.1,tile)
                if i in (1,14):
                    part(s+side*bay*.5,-.49,13.24,.24,1.41,26.49,white)
            # North corridor overlooks the rose garden.
            for j in range(6):
                z=2.47+level*j
                part(s,dep+.17,z,4.93,.25,2.25,panes[(i+j)%4])
                for k in (-.8,.8):
                    part(s+k,dep+.35,z,.15,.23,2.24,steel)
                part(s,dep+.34,z-1.13,5.28,.41,.2,white)
            if i%3==1:
                part(s+bay/2,dep+.21,12.3,.34,.72,24.61,red)
            if i%4==2:
                part(s,dep-4.1,25.88,3.02,2.66,1.23,'d6d5c9')
                for j in (-.69,.69):
                    cyl(*pt(s+j,dep-4.1,26.51),.51,.17,'64737a',8)
            if i%2==1:
                part(s,dep*.51,25.78,1.28,1.41,.97,grey)
                part(s,dep*.51,26.32,1.61,1.76,.18,stone)
        # Stepped end walls with pale horizontal bands. A short projecting
        # glazed corridor completes the arc at each end.
        for j in range(6):
            h=.54+level*j
            part(side*125.77,8.41,h,.49,16.77,.26,stone)
            for t in (4.45,9.2):
                part(side*125.77,t,h+1.89,.27,2.87,2.29,panes[j%3])
                part(side*125.98,t,h+1.89,.24,.15,2.29,steel)
        s=side*132.15
        arc(s,14.8,12.51,13.15,5.04,25.02,red)
        arc(s,14.8,25.25,13.58,5.71,.55,white)
        arc(s,14.8,25.59,12.83,5.14,.19,grey)
        for t,sgn in [(12.28,-1),(17.32,1)]:
            for j in range(6):
                z=2.5+level*j
                part(s,t+sgn*.14,z,11.36,.32,2.24,panes[j%4])
                part(s,t+sgn*.26,z-1.11,13.1,.47,.19,white)
            for j in range(-3,4):
                part(s+j*1.64,t+sgn*.33,12.66,.19,.22,22.88,stone)
        part(side*138.77,14.8,13.64,.4,5.78,27.28,tile)
        part(side*138.77,14.8,27.43,.61,6.11,.32,white)


def academic(w,d,floors,variant):
    """Straight academic wing, with the principal elevation on the long edge."""
    v=int(variant)%4
    floors=max(1,int(floors))
    brick=('a65543','b35b47','a95042','a65b4b')[v]
    red,white,sill='994638','f0e6d4','d5c8b6'
    glazing=('glass375367','glass426074','glass4d6977')
    h=4.03
    H=h*floors+.68
    # Use the long side for classrooms. World rotation handled by the caller.
    def b(x,y,z,dx,dy,dz,col):
        if w>=d:
            box(x,y,z,dx,dy,dz,col)
        else:
            box(-y,x,z,dy,dx,dz,col)
    W,D=max(w,d),min(w,d)
    n=max(1,min(17,round(W/6.38)))
    bay=W/n
    b(0,0,H*.5,W,D,H,brick)
    b(0,0,.59,W+.17,D+.24,1.18,'8f7970')
    b(0,0,H-.14,W+.47,D+.47,.43,white)
    b(0,0,H+.16,W-.37,D-.49,.24,('c7c4b8','bcbdb3','c9c7bc','c2beb5')[v])
    for s in (-1,1):
        b(0,s*(D*.5-.13),H+.36,W,.34,.86,brick)
        b(0,s*(D*.5-.13),H+.84,W+.1,.51,.18,white)
        b(s*(W*.5-.13),0,H+.36,.35,D,.85,brick)
        b(s*(W*.5-.13),0,H+.84,.52,D+.11,.18,white)
    if W<6 or D<5:
        return
    for sign in (-1,1):
        y=sign*D*.5
        def p(x,depth,z,width,thickness,height,col):
            b(x,y+sign*depth,z,width,thickness,height,col)
        if v==2:
            p(0,.03,H*.42,W*.9,.25,H*.6,white)
        # Horizontal glazed rows separated by brick piers give a complete
        # rhythm of individual classrooms without duplicating every sash.
        for i in range(floors):
            z=2.52+h*i
            p(0,.16,z,W-1.42,.27,2.25,glazing[(i+v)%3])
            p(0,.47,z-1.11,W-1.33,.39,.24,white)
            p(0,.32,z+.49,W-1.44,.15,.11,'9babae')
            if i:
                wall=white if v==2 and i <= floors*.68 else brick
                p(0,.42,z-2.02,W-1.33,.18,1.74,wall)
            if v in (0,3) or i%2==1:
                p(0,.46,z-1.82,W+.13,.29,.18,sill)
        for j in range(n):
            x=(j+.5)*bay-W*.5
            for q in (-1,0,1):
                p(x+q*bay*.203,.36,H*.5+.59,.11,.16,H-1.86,'a4a8a2')
            if j:
                p(x-bay*.5,.32,H*.5,min(1.19,bay*.22),.55,H-.18,white if v==2 else brick)
            if j%4==1:
                p(x-bay*.5,.46,H*.52,.31,.81,H*1.04,white if v in (0,3) else red)
        for x in (-W*.5+.36,W*.5-.36):
            p(x,.29,H*.5,.82,.71,H,brick)
            p(x,.68,H*.5,.17,.13,H,white)
        # Roof stair penthouse lines up with the tall glazed stairwell.
        if W>18 and D>7:
            x=0 if v%2==0 else W*.24
            p(x,.55,H*.5+1.08,6.89,1.44,H+2.16,red)
            p(x,1.27,H*.5,3.86,.29,H-.23,'glass304d5e')
            for j in (-1,0,1):
                p(x+.96*j,1.49,H*.5,.1,.21,H-.2,'a8b4b8')
            for j in range(floors):
                p(x,1.49,h*j+.45,4.18,.32,.19,white)
            p(x,-2.24,H+1.31,6.88,6.87,2.03,brick)
            p(x,-2.16,H+2.44,7.22,7.39,.31,white)
            p(x,-2.14,H+2.66,6.62,6.96,.16,'bab9ae')
            p(x,1.49,1.92,4.98,.39,3.84,'glass263e4b')
            for k in (-2,-1,0,1,2):
                p(x+k*1.17,1.71,2.16,.14,.17,3.22,'a8b4b8')
            p(x,1.75,3.18,4.96,.21,.13,'a8b4b8')
            p(x,2.23,4.14,7.76,3.14,.48,white)
            for j in range(3):
                p(x,1.91+.49*j,.31-.08*j,7.78,2.52,.62-.16*j,sill)
        for i in range(floors):
            z=2.49+i*h
            b(sign*(W*.5+.11),0,z,.26,D*.55,2.13,glazing[(i+1)%3])
            b(sign*(W*.5+.23),0,z-1.08,.37,D*.57,.22,white)
        for j in (-1,0,1):
            b(sign*(W*.5+.26),D*.138*j,H*.5,.46,.27 if j else .83,H,brick)
        if D>12:
            b(sign*(W*.5+.3),D*.33,H*.5,.61,.37,H+.84,white)
    if D>9:
        for j in range(min(4,round(W/13))):
            x=-W*.39+j*3.67
            b(x,0,H+.79,2.67,2.15,1.08,'dfdad0')
            b(x,0,H+1.37,2.28,1.85,.11,'6c7b7e')
            b(x,0,H+1.46,.17,1.84,.12,'c5c4bb')

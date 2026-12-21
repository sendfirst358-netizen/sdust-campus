"""SDUST Qingdao landmark geometry. Local +Y north, z0 finished grade."""


def cast_letters(text,x,y,z,width,height,ang,depth,front,edge):
    # Extrude only contour edges of the triangulated type. The raised letters
    # cast a real shadow on the stone and stay legible in grazing views.
    from math import cos,sin
    step=width/len(text)
    for i,ch in enumerate(text):
        def pt(p,d):
            u=(i-(len(text)-1)/2+.91*p[0])*step
            return x+u*cos(ang)+d*sin(ang), y+u*sin(ang)-d*cos(ang), z+p[1]*height
        border={}
        for tri in glyph.get(ch,[]):
            face([pt(p,depth) for p in tri],front)
            for j in (0,1,2):
                a,b=tuple(tri[j-1]),tuple(tri[j])
                if (b,a) in border:del border[b,a]
                else:border[a,b]=1
        for a,b in border:
            face([pt(a,0),pt(b,0),pt(b,depth),pt(a,depth)],edge)


def gate():
    from math import sin, cos, tau
    # Clad portal on a shallow concave arc. Coordinates along the arc are metres.
    def part(s,t,z,w,d,h,col):
        x,y=xy(s,t)
        box(x,y,z,w,d,h,col,-s/125)
    # y positive into campus, in the centre of the chord.
    def xy(s,t=0):
        return ((125-t)*sin(s/125), (125-t)*cos(s/125)-121.3)
    # Butt-jointed radial courses avoid protruding corners of rectangular
    # panels. All surfaces share the same 125 m centre of curvature.
    def course(s,t,z,w,d,h,col):
        # Increasing t goes toward the street (local -Y).
        mesh([(*xy(s+ds*w/2,t+dt*d/2),z+dz*h/2) for dz in (-1,1)
              for ds,dt in [(-1,1),(1,1),(1,-1),(-1,-1)]],cube,col)
    stone,granite,sand,buff,sill,iron='d4ac91','d9b197','ce9f85','e4d6c2','8c7a6e','465257'
    for i in range(34):
        s=(i-16.5)*2.5
        course(s,0,12.31,2.50,10.15,4.70,'9d7862')
        course(s,0,14.88,2.49,10.54,.44,buff)
        course(s,0,14.641,2.50,10.56,.065,'76645d')
        course(s,0,9.84,2.50,9.7,.26,sill)
        course(s,0,9.694,2.50,9.58,.045,'645951')
        for side in (1,-1):
            t=side*5.16
            for j in range(6):
                course(s,t,10.36+.78*j,2.483,.19,.756,
                     (granite,stone,stone,stone,granite,sand)[(j+int((i*7+j)%13==1))%6])
        # Inset lighting under the granite soffit.
        if abs(s)<13 or 19<abs(s)<31:
            for t in (-3.3,3.3):
                part(s,t,9.63,.58,.43,.15,iron)
                part(s,t,9.55,.49,.33,.027,'fff4d7')
    # Exposed structural ribs under the lintel.
    for i in range(-16,17):
        part(i*2.5,0,9.57,.34,9.72,.33,'b1a494')
    for t in (-4.8,4.8):
        for i in range(-12,13):
            course(i*2.5,t,9.55,2.5,.29,.44,buff)
            course(i*2.5,t,9.34,2.5,.35,.07,'81796f')
    for sign in (-1,1):
        for p,w,n in [(15.7,5.4,3),(37.1,10.8,5)]:
            s=sign*p
            course(s,0,4.95,w-.04,9.32,9.86,buff)
            course(s,0,.57,w+.22,10.32,1.2,'c6bba8')
            course(s,0,.135,w+.27,10.39,.27,'a0998d')
            course(s,0,1.18,w+.37,10.51,.16,'63544c')
            course(s,0,1.32,w+.14,10.4,.13,buff)
            for j in range(1,12):
                course(s,0,1.35+.782*j,w-.012,9.37,.022,'b1a493')
            for k in range(n):
                v=s+(k-(n-1)/2)*w/n
                for side in (-1,1):
                    t=side*4.88
                    strip=w/n-.38
                    course(v,t,5.68,strip,.725,8.63,stone)
                    for j in range(1,11):
                        course(v,side*5.247,1.35+.782*j,strip,.018,.025,'a7816d')
        # The reference frontage has open vehicle lanes on both sides.
        # Recess the two watch rooms into the outside piers, facing the road.
        s=sign*31.05
        part(s,-2,2.97,2.81,6.45,5.96,'glass25333f')
        for z,d,h,m in ((.39,6.74,.79,'aca7a0'),(3.28,7.1,.62,buff),(6.1,7.7,.64,buff),(6.45,7.86,.12,sill)):
            part(s,-2,z,3.36,d,h,m)
        for j in range(-3,4):
            part(s-sign*1.46,j-2,3,.17,.068,5.39,iron)
        for i in (-1,0,1):
            part(s+i,-2,3,.09,6.65,5.37,iron)
        for h in (1.12,2.59,3.81,5.37):
            part(s,-2,h,3,6.73,.076,'8f999b')
        part(s,1.62,3.39,3.25,.19,.75,'183d63')
        label('山东科技大学',*xy(s,1.75),3.39,2.74,.405,'f4f3e7',-s/125)
        if sign>0:
            part(14,5.294,2.43,.72,.095,.53,'ede7d6')
            part(14,5.35,2.43,.68,.04,.494,'215085')
            label('579',*xy(14,5.39),2.43,.47,.261,'fff5e7',-14/125)
        # Folded telescopic barriers, with wheels and a drive housing.
        for i in range(11):
            q=sign*(10.92+i*.172)
            part(q,1,.88,.062,.18,1.57,'505862')
            part(q,1,1.68,.092,.23,.066,'c5ced0')
            if i%2==0:
                beam((*xy(q,.85),.117),(*xy(q,1.16),.117),.122,'292d30',10)
                beam((*xy(q,1.15),.117),(*xy(q,1.18),.117),.067,'b9bdbe',10)
            if i<9:
                for k in (0,1):
                    t=1.11+.05*k
                    beam((*xy(q+sign*k*.344,t),.28),(*xy(q+sign*(1-k)*.344,t),1.48),.029,'adb8b9')
        part(sign*10.69,1,.84,.38,.45,1.59,'333f47')
        part(sign*10.69,1.24,1.34,.31,.035,.35,'a13933')
        for t in (-6,3):
            q=sign*22.19
            part(q,t,.55,.37,.43,1.15,'2d5278')
            part(q,t,1.15,.39,.46,.08,'eeece4')
            part(q+sign*.23,t,2.45,.10,.12,3.06,'eeece4')
            for j in range(5):part(q+sign*.23,t,1.12+.61*j,.12,.13,.22,'b94036')
        for i in range(4):
            q=sign*(19.29+.82*i)
            part(q,1.4,.54,.185,1.86,1.04,'a0adb0')
            part(q,1.4,1.09,.21,1.9,.078,'29475c')
            part(q,2.11,1.27,.19,.21,.31,'39424b')
            part(q,2.227,1.295,.123,.026,.174,'7ccfc6')
        # Red security parasols and thin steel railings on the outer lanes.
        x,y=xy(sign*31.33,8.78)
        cyl(x,y,.095,.49,.19,'827f79')
        cyl(x,y,1.28,.036,2.54,'d2d6d5')
        cyl(x,y,2.49,1.82,.54,'ba1937',12,.16)
        cyl(x,y,2.167,1.82,.11,'9b2036',12)
        for j in range(12):
            a=tau*j/12
            beam((x,y,2.63),(x+1.79*cos(a),y+1.79*sin(a),2.20),.017,'bf9592',4)
        for u in (21.95,29.48):
            for j in range(6):
                x,y=xy(sign*u,5+j*1.9)
                cyl(x,y,.46,.038,.92,'8e999b',8)
                cyl(x,y,.074,.085,.147,'61686b',8)
            for h in (.38,.89):
                beam((*xy(sign*u,5),h),(*xy(sign*u,14.5),h),.034,'bfc6c2')
        # Round silk lanterns with narrow gold caps and suspended tassels.
        for p in (4.4,9.3,20.6,25.6):
            x,y=xy(p*sign,4.30)
            for z,r,h,r2,c in [(9.29,.029,.8,.029,iron),(8.95,.29,.1,.29,'f1b85d'),(8.78,.65,.24,.27,'bd1321'),(8.56,.749,.20,.65,'ce1728'),(8.38,.74,.16,.749,'c30c1a'),(8.22,.64,.16,.74,'a30919'),(8.05,.27,.18,.64,'91111a'),(7.94,.28,.07,.28,'edb254')]:
                cyl(x,y,z,r,h,c,20,r2)
            for i in range(-2,3):
                cyl(x+.083*i,y,7.70,.044,.43-.037*abs(i),'f4ba58',6,.022)
    for i,ch in enumerate('山东科技大学'):
        s=(i-2.5)*3.0
        cast_letters(ch,*xy(s,5.205),12.25,2.35,2.72,-s/125,.207,'e4b365','765032')


def library():
    # Based on the three elevations and the built facade of the library.
    # Stone trim, warm terracotta brise-soleil, inset cool blue glazing.
    white,cream,sand='f3e6d2','e8d6bc','c3ad94'
    # Adjust projected depth to match the nearly square tower footprint.
    def xyz(x,y,z):
        return (x if abs(x)<35 else (35+(abs(x)-35)*.90)*(1 if x>0 else -1),
                y*1.26 if y<0 else y*1.07,z)
    def box(x,y,z,w,d,h,m):
        a,b,_=xyz(x-w/2,y-d/2,z)
        c,e,_=xyz(x+w/2,y+d/2,z)
        globals()['box']((a+c)*.5,(b+e)*.5,z,c-a,e-b,h,m)
    def beam(p1,p2,r,m):
        globals()['beam'](xyz(*p1),xyz(*p2),r,m)
    def cyl(x,y,z,*args):
        globals()['cyl'](*xyz(x,y,z),*args)
    red,rust,iron,mull='914438','713e37','3e4f58','a8b3af'
    glass,sky,shadow='glass517188','glass7595a6','glass344d61'
    def panel(side,q,u,z,w,h,d,m,turn=False):
        if turn:
            box(side*q,u,z,d,w,h,m)
        else:
            box(u,side*q,z,w,d,h,m)
    # Alternating horizontal fretwork over a continuous curtain wall.
    def weave(side,q,u,z,w,h,nx,ny,turn=False):
        def add(q,u,z,w,h,d,m):
            panel(side,q,u,z,w,h,d,m,turn)
        add(q,u,z,w+.18,h+.18,.42,glass)
        for i in range(nx):
            add(q+.27,u-w/2+(i+.5)*w/nx,z,.11,h,.19,mull)
        dx,dz=w/nx,h/ny
        for j in range(ny+1):
            add(q+.50,u,z-h*.5+j*dz,w,.17*dz,.45,rust)
            if j==ny:break
            for i in range(nx):
                add(q+.48,u-w*.5+(i+(.24 if j%2==0 else .76))*dx,z-h*.5+(j+.5)*dz,
                    dx*.32,dz*.91,.53,red if (i+j)%4 else 'a25a46')
    def rim(x,y,z,w,d):
        box(x,y,z,w,d,.31,'acaca2')
        for s in [-1,1]:
            box(x+s*(w-.34)*.5,y,z+.47,.34,d,.95,cream)
            box(x,y+s*(d-.34)*.5,z+.47,w-.67,.34,.95,cream)
    # Central volume rises out of a three-level east/west podium.
    box(0,0,34.42,67.6,50.2,68.84,glass)
    box(0,0,1.77,68.3,50.7,3.54,sand)
    for side in [-1,1]:
        for i in range(14):
            panel(side,25.18,0,3.17+4.91*i,68.2,.68,.31,shadow)
            panel(side,25.34,0,3.56+4.91*i,68.2,.12,.28,mull)
            panel(side,33.89,0,3.17+4.91*i,50.2,.68,.31,shadow,True)
            panel(side,34.10,0,3.56+4.91*i,50.2,.12,.26,mull,True)
        for i in range(-9,10):
            panel(side,25.4,i*1.6,36.25,.13,64,.24,iron)
        for f in [-1,1]:
            panel(side,25.8,f*32.76,35,2.96,70,1.94,cream)
            panel(side,25.67,f*15.69,37.20,2.56,65.6,1.56,cream)
            for i in range(13):
                panel(side,25.94,f*(17.26+1.132*i),38.51,.34,59.8,1.6,white)
                panel(side,26.03,f*(17.82+1.132*i),38.51,.74,59.55,.18,'glass526979')
            for j in range(12):
                panel(side,26.19,f*23.9,9.0+4.91*j,14.58,.36,.12,'9aa095')
            panel(side,25.87,f*23.85,8.28,15.34,2.02,1.67,cream)
        panel(side,25.98,0,69.12,68.55,1.76,1.65,cream)
        # North and south screens with a deep bronze return on each reveal.
        weave(side,26.02,0,41.28,17.74,44.2,9,18)
        for f in [-1,1]:
            panel(side,26.45,9.88*f,41.22,2.07,48.38,2.87,red)
            panel(side,26.94,8.92*f,41.25,.22,44.1,2.18,rust)
            panel(side,26.4,0,41.22+f*23.21,17.8,2.03,2.85,red)
        # East/west screened gallery windows and secondary openings.
        for i in range(-19,20):
            l=10.4 if abs(i)<10 else 49.3
            panel(side,34.6,i*1.19,68.54-l*.5,.36,l,1.17,'b9ad96',True)
            panel(side,34.32,i*1.19+.595,68.54-l*.5,.83,l,.13,'glass405969',True)
        for f in [-1,1]:
            panel(side,34.66,24.95*f,35,3.6,70,2.53,cream,True)
            panel(side,35.33,10.51*f,37.15,3.5,37.9,2.34,red,True)
            for k in range(17):
                panel(side,36.54,f*(10.54+(-1)**k*.69),20+k*2.08,1.48,1.23,.19,shadow,True)
        panel(side,35.44,0,56.52,24.53,4,2.15,rust,True)
        panel(side,34.41,0,69.16,52.9,1.68,2.92,cream,True)
        for i in range(-6,7):
            panel(side,34.41,i*1.38,36.42,.16,36.2,.48,mull,True)
        # South and north projecting entries.
        for f in [-1,1]:
            panel(side,26.95,16.4*f,10.12,2.82,13.72,4.12,cream if side<0 else red)
        panel(side,27.09,0,15.49,35.72,3.12,4.62,cream if side<0 else red)
        panel(side,26.63,0,9.85,29.9,8.04,.29,shadow)
        for i in range(-8,9):
            panel(side,26.92,i*1.73,9.85,.12,8.13,.28,'8a877c')
        for z in (8.89,11.33,13.69):
            panel(side,26.97,0,z,29.96,.19,.43,'827769')
        # A shadow line under the entry lintel and recessed stone panel joints.
        panel(side,29.31,0,13.97,35.68,.146,.23,'b7a28c')
        for i in range(-9,10):
            panel(side,29.41,i*1.82,15.52,.017,2.97,.036,'a8937e')
        for i in range(3):
            panel(side,29.41,0,14.72+i*.79,35.68,.018,.028,'b39e86')
        panel(side,28.24,0,9.07,24,.19,3.12,glass)
        panel(side,29.83,0,9.07,24.14,.235,.094,'51605e')
        panel(side,26.16,0,2.594,31.5,5.19,2.42,sand)
        for j in range(-6,7):
            panel(side,28.42,j*1.72,9.26,.098,.15,2.81,mull)
            if j%2==0:
                beam((j*1.72,side*29.38,9.27),(j*1.72,side*26.96,11.34),.021,'8e9790')
        for j in range(-5,6):
            x=j*2.09
            panel(side,27.12,x,6.98,2.09,3.54,.20,'glass263738')
            panel(side,27.27,x,6.55,.068,2.69,.11,'645e52')
            for z,h in ((5.30,.18),(7.89,.125),(8.68,.105)):
                panel(side,27.26,x,z,2.09,h,.157,'655f52')
            for f in (-1,1):
                panel(side,27.26,x+f*1.004,6.97,.067,3.50,.13,'716959')
                panel(side,27.234,x+f*.51,6.42,.954,.092,.019,'779994')
                panel(side,27.37,x+f*.123,6.44,.04,.691,.049,'cea873')
                for z in (6.136,6.743):
                    panel(side,27.30,x+f*.123,z,.039,.039,.161,'b0946a')
        for f in [-1,1]:
            panel(side,27.11,f*13.21,7.01,3.32,3.56,.21,'glass3c5260')
            for z in (5.33,6.42,7.9,8.67):
                panel(side,27.27,f*13.21,z,3.32,.106,.16,'8a877c')
            for j in range(2):
                panel(side,27.28,f*(11.55+j*1.68),7.01,.12,3.54,.19,'8a877c')
            for j in range(12):
                panel(side,29.025,f*16.38,3.764+.81*j,2.78,.021,.041,'b19e87')
        # Segment the stair into three short flights with flush landings.
        # The total rise is still 5.21 m and its toe still reaches 50.3 m.
        start=27.32
        for j in range(27):
            h=(27-j)*.193
            d=1.31 if j==0 else 1.11 if j%9==0 else .38
            w=31+.13*j
            panel(side,start+.5*d,0,h*.5,w,h,d+.009,'c8bfb3' if j%5 else 'b5ad9f')
            panel(side,start+d+.01,0,h-.026,w+.017,.042,.023,'e2d9ca')
            panel(side,start+d-.062,0,h+.002,w-.08,.005,.047,'8e8981')
            for u in (-2,-1,1,2):
                panel(side,start+.5*d,u*5.3,h+.002,.019,.005,d-.013,'948f86')
            start+=d
        for f in [-1,1]:
            for j in range(3):
                h=1.8*(3-j)
                panel(side,28.89+j*4.06,25.71*f,h*.5,16.6,h,4.071,'b9ac96')
                panel(side,28.89+j*4.06,25.71*f,h+.09,16.72,.21,4.11,white)
                panel(side,28.89+j*4.06,25.71*f,h+.23,14.1,.11,2.73,'554e39')
                for k in range(17):
                    x=f*(19.3+k*.797)
                    y=side*(28.89+j*4.06+.44*(-1)**k)
                    r=.74+.09*sin(k*2.21+j)
                    cyl(x,y,h+.447,r,.48,'leaves495728',8,r*.85)
                    cyl(x,y,h+.834,r*.88,.34+.13*sin(k*1.7+j*3),
                        ('leaves758138','leaves80843a','leaves728340','leaves616f32')[(k+3*j)%4],8,r*.46)
                    panel(side,30.934+j*4.06,(17.9+.97*k)*f,h-.706,.017,1.41,.038,'978778')
            # Graduated stainless steel handrails follow the tread edges.
            for j in range(3):
                q=28.59+4.15*j
                x=14.67+.57*j
                z=6.15-1.737*j
                for dz in (0,-.479):
                    beam((x*f,side*(q-1.1),z+dz),(x*f,side*q,z+dz),.037,'a4a49a')
                    beam((x*f,side*q,z+dz),((x+.57)*f,side*(q+3.05),z+dz-1.737),.037,'a4a49a')
                for k in range(4):
                    cyl(f*(x+.19*k),side*(q+1.015*k),z-.55-.579*k,.034,1.1,'9f978c',8)
        # East and west wings. Paired return faces frame a glazed central bay.
        x=side*57.62
        box(x,0,2.41,40.65,66.04,4.82,glass)
        box(side*36.21,0,9.2,9.62,66.71,18.4,shadow)
        box(side*37.3,0,10.08,3.24,69.44,20.16,'b75637')
        box(x,0,12.20,42.43,67.49,15.07,cream)
        for f in [-1,1]:
            weave(f,33.86,side*61.81,12.22,29.42,12.83,13,9)
            for z in (.32,3.26,4.27):
                panel(f,33.32,side*58.1,z,38.8,.115,.41,'738181')
            for z in range(1,20):
                panel(f,34.738,side*37.3,z,3.22,.02,.044,'8f3823')
            for i in range(4):
                panel(f,33.755,side*(40.03+1.88*i),12.17,.021,14.94,.036,'b5a18e')
            for j in range(14):
                panel(f,33.755,side*42.93,5.14+j,7.83,.024,.036,'b5a18e')
            for i in range(17):
                panel(f,33.21,side*(39.1+2.35*i),2.35,.23,4.71,.47,mull)
            weave(side,78.94,f*21.44,12.53,19.58,12.29,10,8,True)
            for i in range(14):
                panel(side,78.09,f*(.72+2.36*i),2.38,.28,4.78,.54,mull,True)
        panel(side,79.55,0,9.64,20.44,17.18,.29,glass,True)
        panel(side,81,0,11.47,20.47,1.24,4.83,cream,True)
        for j in range(6):
            h=1.36-.2*j
            panel(side,79.37+j*.54,0,h*.5,21.16,h,.56,'d7cec1',True)
        for f in [-1,1]:
            panel(side,79.44,f*10.26,9.24,.84,18.45,1.44,cream,True)
        for i in range(-5,6):
            panel(side,79.85,i*1.81,9.52,.15,17.14,.28,mull,True)
        rim(x,0,19.77,42.58,67.52)
        box(x,0,20.05,38.6,63.81,.21,'919756')
        box(x,1.4,20.16,39.72,13.08,.25,'cec5ae')
        for f in [-1,1]:
            box(x,f*17.56,20.29,15.82,9.19,.35,sky)
            for j in range(-5,6):
                box(x+1.42*j,f*17.56,20.56,.14,9.25,.21,'dddac7')
    cast_letters('图 书 馆',*xyz(0,-29.36,15.50),10.24,1.82,0,.194,'b85c34','70371f')
    rim(0,0,69.04,68.2,51.3)
    box(0,0,69.37,64.12,47.42,.33,'a5a291')
    box(0,0,69.62,37.1,13.84,.28,sky)
    for j in range(-12,13):
        box(j*1.49,0,69.88,.17,14,.21,'dad5c7')
    for k in [-1,1]:
        for j in [-1,1]:
            box(17.6*j,15.69*k,69.61,22.1,10.64,.42,'7f915a')
        for i in range(-3,4):
            box(26.28*k,i*2.18,69.78,3.5,1.83,.97,'dadbd3')
            for l in [-1,1]:
                cyl(26.28*k+l*.79,i*2.18,70.31,.68,.12,'69767b',10)


def tower():
    # Engineering training building. 23 levels, official roof datum 93.9 m.
    red,brick,sand,rust='b36652','a35240','d48664','813e33'
    white,rail,glass,shadow='efe9db','a2afb1','glass49758f','glass2f485e'
    # Workshop levels and inset glazed entrance.
    box(0,0,11.82,62,40,23.64,brick)
    box(0,0,1.04,62.52,40.42,2.08,'756c67')
    box(0,0,23.75,62.21,40.26,.43,'a29e96')
    for f in [-1,1]:
        box(f*30.96,0,23.94,.46,40.16,1.17,red)
        box(0,20*f,23.92,61.67,.48,1.24,red)
        for s in [-1,1]:
            x=s*22.44
            for u,w in [(x,5.42),(s*15.18,4.25)]:
                box(u,20.14*f,11.79,w,.41,20.8,shadow)
                for j in range(-1,2):
                    box(u+j*w*.331,20.43*f,11.79,.15,.27,20.8,rail)
                for j in range(5):
                    z=1.68+j*4.17
                    box(u,20.52*f,z,w,.32,.63,white if abs(u)>20 else rust)
                    box(u,20.53*f,z+2.88,w,.29,.11,rail)
            for j in range(5):
                z=1.66+j*4.16
                box(f*31.15,s*10,z+1.95,.24,14.7,3.12,glass)
                box(f*31.36,s*10,z+.26,.31,15.02,.35,white)
                for i in range(-3,4):
                    box(f*31.39,s*10+i*2.04,z+1.98,.31,.21,3.25,rail)
        box(0,20.18*f,11.45,21.29,.55,21.7,shadow)
        for i in range(-7,8):
            col=red if i%3==0 else rail
            box(i*1.45,20.59*f,11.34,.43 if i%3==0 else .13,.41,21.45,col)
        for j in range(1,6):
            box(0,20.68*f,4.11*j,21.36,.24,.51,rust)
        box(0,22.26*f,5.1,22.04,4.64,.41,white)
        for i in range(-5,6):
            box(i*1.8,f*22.42,5.42,1.67,3.39,.24,glass)
        for j in range(7):
            h=1.14-j*.15
            box(0,f*(20.66+j*.48),h/2,23.13,.49,h,'d7cbbd')
        for s in [-1,1]:
            cyl(s*9.88,23.87*f,2.69,.3,5.03,white)
        # Expressed vertical perimeter frame clad in red brick.
        box(f*25.67,0,57.97,2.31,29.01,67.96,brick)
        box(0,14.46*f,91.71,53.47,1.02,2.09,red)
        for s in [-1,1]:
            box(25.71*s,14.79*f,57.99,1.92,1.25,68.25,red)
            box(20.19*s,15.81*f,58.82,3.56,2.98,69.84,brick)
            box(23.01*s,14.35*f,56.15,4.08,1.43,64.06,shadow)
            box(23.21*s,15.13*f,56.29,.23,.29,64.43,rail)
        # The tower's pale transverse grid stops at the three-storey crown.
        for j in range(19):
            z=23.94+3.69*j
            box(0,14.46*f,z,49.53,.31,.87,shadow)
            box(0,15.03*f,z,37.44,.94,.63 if j<=14 else .18,white if j<=14 else rail)
            box(0,14.71*f,z+2.6,37.34,.45,.12,rail)
        for i in range(-12,13):
            x=i*1.51
            box(x,14.59*f,56.99,.13,.56,66.12,'96a9af')
            if i%2==0 and abs(i)>=4:
                box(x,15.16*f,49.86,.47,1.14,52.22,white)
            elif i in (-3,3):
                box(x,15.22*f,57.11,.57,1.22,66.43,white)
                for j in range(1,15):
                    box(0,f*15.53,23.94+j*3.69+.21*i,8.76,.31,.16,white)
        box(0,15.86*f,91.39,43.76,2.89,5.02,brick)
        box(0,17.39*f,91.22,36.78,.29,.26,rust)
        for j in range(-3,4):
            box(f*26.92,3.1*j,56.92,.28,2.34,64.28,glass)
            box(f*27.13,3.1*j,56.98,.31,.14,64.2,rail)
        for j in range(19):
            box(f*27.16,0,24.16+3.69*j,.36,22.18,.67,red)
            box(f*27.28,0,24.68+3.69*j,.32,22.22,.22,sand)
    box(0,0,56.91,49.73,28.74,66.11,glass)
    box(0,0,90.46,51.2,29.66,1.37,'b1ac9e')
    box(0,3,92.44,16.65,11.33,2.92,red)
    box(0,3,93.86,17.08,11.55,.16,'ece3d7')
    for s in [-1,1]:
        box(25.68*s,0,92.14,2.36,29.27,1.23,brick)
        for j in range(-2,3):
            box(s*15.9,j*3.54,91.98,5.3,2.74,1.75,'d5d8d1')
            for f in [-1,1]:
                cyl(15.9*s+1.28*f,j*3.54,92.88,1.06,.15,'586774',12)
    label('工程实训中心',0,-20.61,22.87,12.35,1.25,'e9cf98')

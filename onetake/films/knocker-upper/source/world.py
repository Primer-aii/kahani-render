"""An East London terrace before dawn, around 1930, and the places the story jumps to."""
from rig import *
from math import hypot,radians
CREAM='FFF0D2';RED='E5483A';NAVY='2B3158';GOLD='F2B233';STEEL='8E9BB0';GREEN='2F6B4A'
FZ=-2.;UP=3.2;WY=4.85;HX=[-12.,-8.,-4.,0.,4.,8.,12.];RI,DI,CI=3,4,2
DOCK=V(-30,0,3);CLK=V(-20.5,0,4.5);CHAIR=V(25,0,4.5)
BR=['A8543C','96483A','B5654A','A04A3C','B87050','8E4438','AC5C44'];DC=['2F6B4A','2B4E8C','C8422E','1E8A80','7A3A6A','B8812F','2F3E5C']
def frz(b):return {k:np.asarray(v,'d') for k,v in b.data.items() if len(v)}
def stamp(b,F,o=(0,0,0),R=None,s=1.):
    R=np.eye(3) if R is None else R;o=np.asarray(o,'d')
    for k,A in F.items():
        A=A.copy();A[:,:3]=(A[:,:3]*s)@R.T+o;A[:,3:6]*=s
        for j in(6,9,12):A[:,j:j+3]=A[:,j:j+3]@R.T
        b.data[k].extend(map(tuple,A))
def bricks(b,x0,x1,y0,y1,z,c,n,sd,dz=.03):
    for q in range(n):b.b(x0+(x1-x0)*hsh(sd+q),y0+(y1-y0)*hsh(sd+q+77),z+dz,.36,.14,.05,dim(c,.80+.40*hsh(sd+q+5)),WOOD)
def front_up(i):
    """the upstairs front, with its window: it can swing open. origin at its left edge, y=0 at the bedroom floor"""
    b=Batch();c=BR[i];w=4.;y=WY-UP
    b.b(.56,1.5,0,1.12,3.,.16,c,WOOD);b.b(w-.56,1.5,0,1.12,3.,.16,c,WOOD);b.b(w/2,.38,0,1.80,.76,.16,c,WOOD);b.b(w/2,2.76,0,1.80,.48,.16,c,WOOD)
    bricks(b,.25,1.0,.2,2.8,.06,c,7,i*40);bricks(b,w-1.,w-.25,.2,2.8,.06,c,7,i*40+20)
    b.b(w/2,2.60,.08,2.1,.20,.16,CREAM,WOOD);b.b(w/2,.74,.16,2.1,.14,.40,CREAM,WOOD)
    for s in(-1,1):b.b(w/2+s*.86,y,.06,.14,1.72,.14,CREAM,WOOD)
    b.b(w/2,2.48,.06,1.8,.12,.14,CREAM,WOOD)
    b.b(w/2,.42,.24,1.84,.46,.50,'5A3A2A',WOOD)
    for q in range(8):b.ball(w/2-.78+q*.222,.68,.36,.26,.22,.24,['E86A7A','F2C45A','7FAF6A','E8A0B8'][(q+i)%4],CLOTH)
    return frz(b)
FU=[front_up(i) for i in range(7)]
def glass(b,i,on,o=(0,0,0),R=None):
    """the sash: dark, or lit from inside"""
    q=Batch();y=WY-UP;c=mix(color('27345E'),color('FFD98C'),on);q.b(2.,y,-.03,1.62,1.66,.03,tuple(c),.10+1.0*on);q.b(2.,y+.05,.0,1.62,.07,.06,CREAM);q.b(2.,y,.0,.06,1.66,.05,CREAM)
    for s in(-1,1):
        for k in range(3):q.ball(2+s*(.72-.05*k),y+.1,-.0+.01*k,.16,1.5,.05,'E8C8C0' if i%2 else 'BFD8D0',CLOTH)
    stamp(b,frz(q),o,R)
def house(b,i,x,face=1,room=False):
    c=BR[i%7];dc=DC[i%7];w=4.
    b.b(x,1.6,FZ-3.05,w-.03,3.2,6.,c,WOOD);b.b(x,.22,FZ-.02,w,.44,.18,'6A4A44',WOOD);b.b(x,3.16,FZ+.04,w,.16,.20,CREAM,WOOD)
    bricks(b,x-1.8,x+1.8,.6,3.0,FZ-.06,c,16,i*30)
    # door and parlour window
    b.b(x-1.05,1.32,FZ+.0,1.24,2.62,.14,CREAM,WOOD);b.b(x-1.05,2.44,FZ+.09,.94,.26,.03,'27345E',.1);b.b(x-1.05,.10,FZ+.34,1.3,.20,.60,'B8B0A4',WOOD)
    b.b(x+.80,1.66,FZ+.02,1.5,1.7,.12,CREAM,WOOD);b.b(x+.80,1.66,FZ+.09,1.26,1.46,.03,'27345E',.12);b.b(x+.8,1.70,FZ+.12,1.26,.06,.04,CREAM);b.b(x+.8,1.66,FZ+.12,.06,1.46,.04,CREAM);b.b(x+.8,.74,FZ+.18,1.7,.13,.36,CREAM,WOOD)
    if room:                                 # a real bedroom behind
        b.b(x,UP-.03,FZ-1.75,w-.03,.12,3.4,'A87848',WOOD);b.b(x,UP+1.5,FZ-3.45,w,3.1,.12,'8FB8C8' if i==RI else 'C8A86A',CLOTH)
        for s in(-1,1):b.b(x+s*(w/2-.05),UP+1.5,FZ-1.75,.10,3.1,3.4,'7FA8BC' if i==RI else 'B8965A',CLOTH)
        for q in range(7):b.b(x-1.7+q*.57,UP+1.5,FZ-3.37,.10,3.0,.02,'A8CCD8' if i==RI else 'D8BC82',CLOTH)
        b.b(x,UP+2.98,FZ-1.75,w,.10,3.4,'E8DCC8',WOOD)
    else:b.b(x,UP+1.45,FZ-3.2,w-.03,3.1,5.7,c,WOOD)
    b.b(x,6.30,FZ+.10,w+.02,.24,.50,CREAM,WOOD)
    for q in range(6):b.b(x,6.5+q*.27,FZ-.25-q*.46,w,.20,.60,['4A4458','564E62'][q%2],WOOD,ax=-.35)
    b.b(x,7.0,FZ-3.6,w,1.4,3.,'4A4458',WOOD);b.b(x+1.5,8.2,FZ-2.6,.8,1.9,.9,dim(c,.9),WOOD)
    for s in(-.2,.2):b.cyl(x+1.5+s,9.35,FZ-2.6,.24,.5,.24,'C8703C',WOOD)
def door(d,i,x,kick=0.):
    with d.pose(x-1.05,0,FZ+.05,yaw=.03*kick,az=.02*kick):
        d.b(0,1.16,.03,.98,2.10,.08,DC[i],WOOD);d.b(0,1.66,.08,.66,.72,.03,dim(DC[i],.8),WOOD);d.b(0,.66,.08,.66,.72,.03,dim(DC[i],.8),WOOD);d.ball(.36,1.14,.11,.10,.10,.10,GOLD,METAL);d.put('ring',0,1.72,.14,.22,.22,.8,GOLD,METAL)
def lamp(b,x,z,on=1.):
    b.cyl(x,1.7,z,.12,3.4,.12,'2A3040',METAL);b.cyl(x,.2,z,.34,.4,.34,'2A3040',METAL);b.b(x,3.05,z,.70,.07,.07,'2A3040',METAL);b.put('taper',x,3.68,z,.42,.56,.42,'FFE2A0',.3+1.7*on,az=pi);b.cone(x,4.08,z,.54,.26,.54,'2A3040',METAL);b.ball(x,4.24,z,.12,.12,.12,'2A3040',METAL)
LAMPS=[(-10.,1.4),(-2.,1.4),(6.,1.4),(13.,1.4)]
def alarm(b,x,y,z,k=1.,col=RED,hr=6.,mn=0.,ring=0.,t=0.,yaw=0.,az=0.):
    """a wind-up alarm clock standing on y"""
    j=ring*.06*sin(t*62)
    with b.pose(x,y+ring*.05*abs(sin(t*31)),z,yaw=yaw,az=az+j,scale=k):
        b.cyl(0,.62,0,1.06,.40,1.06,GOLD,METAL,ax=pi/2);b.put('ring',0,.62,.19,1.14,1.14,1.3,col,METAL);b.put('ring',0,.62,-.15,1.14,1.14,1.3,col,METAL);b.put('@clockf',0,.62,.206,.94,.94,.004,'FFFFFF')
        for a,l,w in((hr/12*2*pi,.24,.055),(mn/60*2*pi,.36,.04)):rod(b,(0,.62,.235),(l*sin(a),.62+l*cos(a),.235),w,'25304A',0)
        b.ball(0,.62,.24,.08,.08,.05,'25304A')
        for s in(-1,1):
            rod(b,(s*.30,.22,0),(s*.44,.0,0),.11,GOLD,METAL);rod(b,(s*.26,1.08,0),(s*.32,1.18,0),.05,GOLD,METAL);b.put('dome',s*.34,1.16,0,.46,.46,.46,GOLD,METAL,az=-s*.5)
        rod(b,(0,1.12,0),(.10*sin(t*62)*ring,1.34,0),.05,'25304A',METAL);b.ball(.10*sin(t*62)*ring,1.36,0,.14,.12,.12,'25304A',METAL)
def static():
    b=Batch();r=np.random.default_rng(8)
    b.cyl(0,-.10,0,320,.20,320,'5E5A66',0);b.b(0,.05,FZ+.85,29.,.16,1.7,'A8A2A0',WOOD);b.b(0,.07,FZ+1.74,29.,.20,.14,'C8C2BC',WOOD)
    for i in range(19):b.b(-14+i*1.55,.135,FZ+.85,.03,.02,1.6,'8A8488')
    for i in range(520):                      # cobbles where the camera goes
        x=-14.6+.62*(i%48)+.3*((i//48)%2);z=.25+.60*(i//48);b.ball(x,-.01,z,.56,.16,.52,['6E6A78','7A7684','645F6E','837E8A'][(i*7+i//48)%4],0)
    for i,x in enumerate(HX):house(b,i,x,room=i in(RI,DI))
    with b.pose(0,0,13.,yaw=pi):              # the other side of the street
        for i,x in enumerate(HX):
            house(b,(i+3)%7,x);stamp(b,FU[(i+3)%7],*_loc(b,x-2,UP,FZ));q=Batch();glass(q,i,0.);stamp(b,frz(q),*_loc(b,x-2,UP,FZ))
    for x,z in LAMPS:lamp(b,x,z,0.)
    b.b(-13.2,1.55,1.5,.12,3.1,.12,'2A3040',METAL);b.b(-13.2,2.75,1.57,2.5,1.20,.10,'FFFDF6',METAL);b.put('@plate',-13.2,2.75,1.63,2.4,1.10,.004,'FFFFFF')
    # the docks
    o=DOCK
    for s in(-1,1):b.b(o[0]+s*3.1,2.,o[2]-2,2.6,4.,1.2,'8E4438',WOOD);b.b(o[0]+s*1.95,2.3,o[2]-1.9,.7,4.6,1.5,'A8543C',WOOD);b.b(o[0]+s*1.95,4.7,o[2]-1.9,.95,.26,1.75,CREAM,WOOD);b.ball(o[0]+s*1.95,5.1,o[2]-1.9,.6,.6,.6,'FFE2A0',1.3)
    b.b(o[0],5.35,o[2]-1.9,4.9,.95,.24,NAVY,METAL);b.put('@dock',o[0],5.35,o[2]-1.77,4.6,.86,.004,'FFFFFF')
    b.b(o[0]-.5,3.4,o[2]-14,7.,6.8,3.,'7A4038',WOOD);b.cyl(o[0]+6.5,5,o[2]-16,1.4,10,1.4,'8E4438',WOOD)
    b.b(o[0]+1.,1.6,o[2]-9,11.,2.2,2.6,'2B3158',METAL);b.b(o[0]+1.,3.,o[2]-9,5.,1.4,2.2,'FFF0D2',WOOD);b.cyl(o[0]+1.,4.8,o[2]-9,1.,2.6,1.,RED,METAL)
    for q in range(5):b.b(o[0]-3.5+q*.9,.5+.95*(q%2==0)*0,o[2]-3.8,.8,.95,.8,'B07A48',WOOD)
    for s in(-4.5,7.5):rod(b,(o[0]+s,0,o[2]-7),(o[0]+s,8.5,o[2]-7),.34,'3A4258',METAL);rod(b,(o[0]+s,8.3,o[2]-7),(o[0]+s+4.,10.2,o[2]-7),.24,'3A4258',METAL);rod(b,(o[0]+s+3.9,10.1,o[2]-7),(o[0]+s+3.9,6.5,o[2]-7),.05,'22283A');b.b(o[0]+s+3.9,6.2,o[2]-7,.8,.6,.8,'B07A48',WOOD)
    # a stand for the clock, and Mary's own room
    b.cyl(*CLK+V(0,.35,0),2.3,.7,2.3,'7A3A6A',WOOD);b.cyl(*CLK+V(0,.72,0),2.5,.10,2.5,GOLD,METAL)
    for i in range(9):a=-1.2+i*.3;b.b(CLK[0]+3.4*sin(a),2.2,CLK[2]-3.4*cos(a),1.1,4.4,.12,['8E3048','7A2840'][i%2],CLOTH,yaw=-a)
    o=CHAIR;b.b(o[0],.03,o[2]-.3,6.,.08,4.6,'8A5A3A',WOOD);b.cyl(o[0],.09,o[2]+.2,3.6,.04,2.8,'B8434A',CLOTH);b.cyl(o[0],.11,o[2]+.2,3.1,.04,2.4,'E8C27A',CLOTH);b.b(o[0],2.,o[2]-2.4,6.,4.,.14,'5A7A6A',CLOTH)
    for q in range(10):b.b(o[0]-2.8+q*.62,2.,o[2]-2.31,.12,3.9,.02,'6F9080',CLOTH)
    b.b(o[0]+1.55,2.45,o[2]-2.28,1.5,1.7,.10,CREAM,WOOD);b.b(o[0]-1.9,.62,o[2]-.3,.8,1.1,.8,'7A4A30',WOOD)
    for i in range(44):
        a=r.uniform(0,2*pi);q=r.uniform(42,74);x,z=q*sin(a),q*cos(a);h=5+4*hsh(i);b.b(x,h/2,z,5.,h,4.,['6A4038','5A4A58','7A5040'][i%3],WOOD,yaw=a)
        if i%4==0:b.cyl(x+2,h/2+5,z,1.3,h+10,1.3,'7A4038',WOOD)
    return b.freeze(True)
def _loc(b,x,y,z):return b.world(x,y,z),b.r
def terrace(d,t,lit,opn):
    """lit(i) 0..1 per window; opn(i) 0..1 swings the upstairs front away like a doll's house"""
    for i,x in enumerate(HX):
        k=opn(i) if i in(RI,DI) else 0.;a=1.95*k
        if i==DI:R=rot(a);e=V(x+2,UP,FZ);o=e+R@V(-4.,0,0)       # hinged on its right
        else:R=rot(-a);o=V(x-2,UP,FZ)
        stamp(d,FU[i],o,R);glass(d,i,lit(i),o,R)
def bed(d,x,dale):
    """bed along x, pillow at the left; returns nothing"""
    y=UP+.04;z=FZ-1.75;c='6FA8D8' if dale else 'F2C45A'
    d.b(x-.1,y+.34,z,2.7,.22,1.30,'7A4A30',WOOD);d.b(x-1.48,y+.72,z,.14,1.4,1.42,'8A5634',WOOD);d.b(x+1.28,y+.52,z,.14,.96,1.42,'8A5634',WOOD);d.b(x-.1,y+.54,z,2.6,.24,1.22,'FFF6E8',CLOTH)
    d.ball(x-1.10,y+.76,z,.62,.30,1.10,'FFFDF6',CLOTH)
    return y,z,c
def cover(d,x,dale,br=0.,low=0.):
    y,z=UP+.04,FZ-1.75;c='5B8AC8' if dale else 'F2B84A'
    d.ball(x+.42,y+.74+.02*br,z+.02,1.85,.66-.12*low+.05*br,1.36,c,CLOTH);d.b(x+.45,y+.56,z+.60,1.66,.42,.14,c,CLOTH)
    for q in range(5):d.ball(x-.30+q*.36,y+.99+.02*br-.05*low-.05*abs(q-1.6),z+.32,.18,.05,.18,'FFF6E8',CLOTH)
def sixpence(b,c,k,yaw,az=0.):
    with b.pose(*c,yaw=yaw,az=az):b.cyl(0,0,0,k,.07*k,k,'C8D0DC',METAL,ax=pi/2);b.put('@coin',0,0,.039*k,.95*k,.95*k,.003,'FFFFFF');b.put('@coin',0,0,-.039*k,.95*k,.95*k,.003,'FFFFFF',yaw=pi)

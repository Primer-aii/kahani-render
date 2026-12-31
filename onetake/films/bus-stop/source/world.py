"""Linden House, its bus stop, and everywhere the search goes."""
from rig import *
from math import hypot,radians
CREAM='FFF0D2';TEAL='1E8A80';RED='E5483A';NAVY='2B3158';GOLD='F2B233';STEEL='8E9BB0';GREEN='1E8A4C';YEL='F7C621'
S=V(3.0,0,.8);DZ=-5.6
DREAM=V(-15,3.0,6);ROOM=V(-13,0,15);PARK=V(17,0,16);BRIDGE=V(28,0,9);STAT=V(40,0,17);MEM=V(3.35,6.6,.6);EU=V(-34,0,-34)
def tree(b,x,z,k,col='5CA34E',y=0.,snow=0.):
    rod(b,(x,y,z),(x,y+1.6*k,z),.30*k,'7A4E30',WOOD,r2=.2*k)
    for i in range(6):
        a=i*2.4;q=(x+.55*k*cos(a)*(i>0),y+2.0*k+.32*k*(i%3),z+.5*k*sin(a)*(i>0));b.ball(*q,1.35*k,1.15*k,1.3*k,dim(col,.92+.05*(i%4)),CLOTH)
        if snow:b.ball(q[0],q[1]+.34*k,q[2],1.05*k,.55*k,1.*k,'F2F7FF',CLOTH)
def lamp(b,x,z,on=1.):
    b.cyl(x,1.5,z,.10,3.,.10,NAVY,METAL);b.cyl(x,.10,z,.30,.2,.30,NAVY,METAL);b.ball(x,3.1,z,.42,.46,.42,'FFE2A0',.35+1.7*on);b.cone(x,3.42,z,.5,.22,.5,NAVY,METAL)
def window(b,x,y,z,w=1.,h=1.15,on=1.):
    b.b(x,y,z,w+.2,h+.2,.10,CREAM,WOOD);b.b(x,y,z+.06,w,h,.05,'FFD98C',.55+.5*on);b.b(x,y,z+.10,.07,h,.05,CREAM);b.b(x,y,z+.10,w,.07,.05,CREAM);b.b(x,y-h/2-.16,z+.16,w+.35,.10,.30,CREAM,WOOD)
    for i in range(4):b.ball(x-w*.36+i*w*.24,y-h/2-.02,z+.22,.22,.20,.18,['FF7A8A','FFD27A','FF9CB8'][i%3],CLOTH)
def static():
    b=Batch();r=np.random.default_rng(4)
    b.cyl(0,-.10,0,300,.20,300,'7DB257',0);b.b(0,.0,7.0,260,.03,4.6,'5B5F72',0);b.b(0,.03,4.45,260,.10,.5,'CFC6B8',0)
    for i in range(40):b.b(-60+i*3.4,.022,7.0,1.5,.01,.14,CREAM,0)
    b.b(0,.012,-.6,1.7,.03,9.6,'E3C9A0',0);b.b(2.2,.014,1.9,5.,.03,1.4,'E3C9A0',0)
    # Linden House
    b.b(0,3.1,-8.4,13,6.2,5,'EFC79E',WOOD);b.b(0,.35,-5.86,13.1,.7,.12,'B98A62',WOOD);b.b(0,3.25,-5.85,13.1,.16,.14,CREAM,WOOD)
    for i in range(27):b.ball(-6.7+i*.515,6.35,-5.6,.56,.36,.5,'B5533C',CLOTH)
    for q in range(6):b.b(0,6.6+q*.34,-6.0-q*.42,13.6-q*1.1,.36,.7,['B5533C','C2603F'][q%2],WOOD)
    b.b(0,6.4,-9,12,2.2,4,'B5533C',WOOD)
    for x in(-5.2,-3.5,3.5,5.2,-1.75,0,1.75):window(b,x,4.55,-5.88)
    for x in(3.4,5.1,-4.9):window(b,x,1.85,-5.88)
    b.b(0,3.62,-5.70,5.6,.72,.14,TEAL,WOOD);b.put('@home',0,3.62,-5.61,5.3,.60,.004,'FFFFFF')
    # porch
    for x in(-1.35,1.35):b.cyl(x,1.45,-4.6,.20,2.9,.20,CREAM,WOOD)
    b.b(0,2.98,-5.1,3.3,.20,1.6,CREAM,WOOD);b.b(0,.08,-5.0,3.2,.16,1.6,'D9B98C',WOOD);b.b(0,1.35,-5.88,1.7,2.7,.10,CREAM,WOOD)
    for x in(-6.9,-4,2.4,4.2,6.7):
        for k in range(3):b.ball(x+.5*k-.4,.42,-5.2,.85,.80,.7,['4E9A4A','5CAF56'][k%2],CLOTH);b.ball(x+.5*k-.4,.78,-4.95,.16,.16,.14,['FF7A8A','FFF3E0','FFD27A'][k],CLOTH)
    for x,z,k in((-8.6,-4,1.5),(9,-4.6,1.7),(-11.5,-1,1.2),(11.8,-1.5,1.4)):tree(b,x,z,k)
    for i in range(48):
        a=r.uniform(0,2*pi);q=r.uniform(46,85);u=(q*sin(a),q*cos(a),r.uniform(2.2,4.2),['4E8F56','5C9F5E','437F52'][i%3]);(u[0]<8 and u[1]<8) or tree(b,*u)
    for i in range(14):a=i*pi/7;b.ball(sin(a)*125,0,cos(a)*125,75,r.uniform(16,34),44,'6FA98A',0,yaw=a)
    for i in range(22):       # houses across town
        a=.6+i*.285;q=30+8*hsh(i);x,z=q*sin(a),q*cos(a)
        if hypot(x-PARK[0],z-PARK[2])<9 or hypot(x-STAT[0],z-STAT[2])<13 or hypot(x-BRIDGE[0],z-BRIDGE[2])<10 or hypot(x-EU[0],z-EU[2])<20 or hypot(x-ROOM[0],z-ROOM[2])<9:continue
        with b.pose(x,0,z,yaw=a+pi):
            c=['E98A6A','8FC0B8','F0C36A','C58AB0'][i%4];b.b(0,1.7,0,3.6,3.4,3.2,c,WOOD)
            for s_ in(-1,1):rod(b,(s_*2.0,3.3,0),(0,5.2,0),1.2,'8A4238',WOOD);window(b,s_*.95,1.9,1.62,.8,.95)
    for x in(-8.6,8.4):lamp(b,x,3.6,.3)
    return b.freeze(True)
def busstop(b,T,t,snow=0.,drop=0.,shelter=True,pole=True):
    """origin on the bench, facing +z"""
    if shelter:
        for s_ in(-1,1):b.b(s_*1.25,1.2,-.62,.09,2.4,.09,GREEN,METAL);b.b(s_*1.25,1.2,.35,.09,2.4,.09,GREEN,METAL)
        b.b(0,2.45,-.12,2.9,.14,1.6,GREEN,METAL);b.b(0,2.36,.66,2.9,.22,.05,YEL,METAL);b.b(0,1.35,-.64,2.4,1.5,.03,'BFE6EA',.18)
        for y in(.62,2.12):b.b(0,y,-.62,2.5,.07,.07,GREEN,METAL)
        for i in range(3):b.b(0,.44,-.22+i*.19,2.1,.07,.16,'C98A50',WOOD)
        for i in range(2):b.b(0,.72+i*.22,-.42,2.1,.15,.06,'C98A50',WOOD)
        for s_ in(-1,1):b.b(s_*.85,.21,-.05,.10,.42,.42,NAVY,METAL)
        if snow:
            for i in range(9):b.ball(-1.28+i*.32,2.55,-.12,.62,.26*snow,1.55,'F6FAFF',CLOTH)
    if pole:
        with T.pose(-1.72,-drop,.42):
            T.cyl(0,1.15,-.05,.085,2.3,.085,STEEL,METAL);T.cyl(0,2.72,-.02,.94,.05,.94,'E8ECF0',METAL,ax=pi/2);T.put('@hsign',0,2.72,.03,.92,.92,.004,'FFFFFF')
            T.b(0,1.98,.03,.52,.34,.05,GREEN,METAL);T.put('@bus',0,1.98,.062,.46,.28,.003,'FFFFFF')
            if snow:T.ball(0,3.19,0,.5,.20*snow,.2,'F6FAFF',CLOTH)
def snowground(b,k):
    if k<=0:return
    L=lambda a,c:''.join('%02X'%int(round(int(a[i:i+2],16)*(1-min(1,k*1.15))+int(c[i:i+2],16)*min(1,k*1.15))) for i in(0,2,4))      # it whitens and melts, it never pops
    b.cyl(0,-.085+.015*k,0,300,.20,300,L('7DB257','E6EEFA'),0);b.b(0,.035,7.0,260,.03,4.2,L('5B5F72','C9D3E6'),0)
    for i in range(30):b.ball(-9+18*hsh(i),.0,-4.+7*hsh(i+40),1.6+hsh(i),.16*k,1.,'F2F7FF',0)
    for x in(-6.9,-4,2.4,4.2,6.7):
        for q in range(3):b.ball(x+.5*q-.4,.80,-5.15,.70,.34*k,.6,'F6FAFF',CLOTH)
    for i in range(20):b.ball(-6.6+i*.69,6.55,-5.55,.9,.34*k,.7,'F6FAFF',CLOTH)
    for i in range(6):b.ball(-1.4+i*.56,3.10,-4.95,.8,.26*k,1.5,'F6FAFF',CLOTH)
def snowfall(b,t,at,k):
    n=int(150*k)
    for i in range(n):
        u=(t*(.16+.10*hsh(i))+hsh(i+7))%1;x=at[0]-5.5+11*hsh(i+200)+.35*sin(t*1.3+i);z=at[2]-5+7.*hsh(i+400);b.ball(x,at[1]+4.2-7*u,z,*(3*[.035+.035*hsh(i+600)]),'FFFFFF',.9)
def door(b,T,op=0.,locks=0.,t=0.):
    with T.pose(-.70,.16,DZ-.2,yaw=-1.75*op):
        T.b(.70,1.18,0,1.40,2.36,.12,'C2603F',WOOD)
        for y in(.62,1.72):T.b(.70,y,.07,1.0,.82,.03,'A84E32',WOOD)
        T.ball(1.24,1.12,.12,.12,.12,.12,GOLD,METAL)
        L=[(.35,1.95,.30),(1.02,2.02,.26),(.70,1.45,.44),(.30,1.05,.30),(1.05,.72,.32),(.55,.52,.28),(.95,1.72,.24)]
        for i,(x,y,k) in enumerate(L):
            q=locks-i
            if q>0:
                g=min(1,q)*(1+.4*max(0,1-abs(q-1)));k*=g
                with T.pose(x,y,.16,az=.12*sin(i*3)+.06*sin(t*30)*max(0,2-q)*(q<2)):T.put('ring',0,k*.55,0,k*.95,k*1.1,k*1.0,STEEL,METAL);T.b(0,0,0,k,k*.82,k*.34,GOLD,METAL);T.ball(0,.02*k,k*.18,k*.22,k*.22,.02,'3A2A10');T.b(0,-.14*k,k*.18,k*.09,k*.22,.02,'3A2A10')
        if locks>1:
            for s_ in(-1,1):
                for i in range(11):u=(i+.5)/11;T.put('ring',.08+1.24*u,1.18+s_*(.95-1.9*u),.115,.17,.12,.4,STEEL,METAL,az=-s_*.95,ax=.5*(i%2))
    b.b(0,1.3,DZ-.27,1.42,2.4,.03,'FFC86A',.9*max(op,.15))
def bay(b):
    """bay window beside the door"""
    x,z=-2.75,DZ+.10
    b.b(x,1.85,z-.30,1.75,1.75,.05,'FFC86A',.85)
    for s_ in(-1,1):b.b(x+s_*.95,1.85,z,.14,2.0,.7,CREAM,WOOD)
    b.b(x,2.90,z,2.2,.18,.9,CREAM,WOOD);b.b(x,.90,z,2.2,.20,.9,CREAM,WOOD);b.b(x,.40,z-.05,1.9,.8,.6,'E0B78C',WOOD)
def bars(b,k):
    x,z=-2.75,DZ+.52
    for i in range(5):b.cyl(x-.72+i*.36,1.92+1.9*(1-k),z,.05,1.85,.05,STEEL,METAL)
def dream(b,t,k):
    """a golden cottage from long ago"""
    with b.pose(*DREAM,yaw=.35,scale=k):
        for i in range(20):a=i*2.4;q=2.8*sqrt(i/20);b.ball(q*cos(a),-.45+.12*sin(t+i),q*sin(a)*.7,1.7,.9,1.4,'FFE9C2',.35)
        b.b(0,1.1,0,2.6,2.2,2.,'FFD9A0',.25)
        for i in range(8):b.b(0,2.28+i*.17,0,2.5-i*.31,.18,1.9,'FFD9A0',.25)
        for s_ in(-1,1):b.b(s_*.80,2.90,0,2.25,.20,2.6,'D9663F',.12,az=-s_*.74)
        for i in range(12):a=i*2.4;b.ball(1.8*sqrt(i)*cos(a),1.8+1.5*sqrt(i)*sin(a),-4.5,4.2,3.6,1.,['FFE3AE','FFD28A','FFEBC6'][i%3],.62)
        b.b(0,3.72,0,.5,.18,2.5,'C95432',.12);b.b(.75,3.4,-.2,.36,1.1,.36,'B5764A',.1);b.b(0,.72,1.02,.62,1.42,.06,'8A4B2A',.1);b.ball(.2,.7,1.08,.08,.08,.05,GOLD,1.)
        for s_ in(-1,1):b.b(s_*.85,1.25,1.02,.58,.68,.05,CREAM,.3);b.b(s_*.85,1.25,1.05,.48,.58,.04,'FFF3B0',1.8)
        for i in range(5):u=(t*.25+i/5)%1;b.ball(.75+.3*sin(u*5+i),4.0+1.5*u,-.2,.22+.4*u,.22+.4*u,.3,'FFF6E4',.5*(1-u)+.1)
        for i in range(9):b.cyl(-2.4+i*.6,.28,1.75,.08,.6,.08,CREAM,.2);
        b.b(0,.36,1.75,5.,.07,.05,CREAM,.2);tree(b,-2.3,-.3,.95,'F2B84A')
        for i in range(16):u=(t*.2+hsh(i))%1;b.ball(-3+6*hsh(i+3),3.6*u,-1+3*hsh(i+6),.06,.06,.06,'FFE9A0',2.)
def police(b,T,x,dirn,t):
    with b.pose(x,0,6.6),T.pose(x,0,6.6):
        T.b(0,.62,0,3.0,.62,1.45,'F4F4F0',METAL);T.b(0,.62,.0,3.02,.24,1.47,'2B4E8C',METAL);T.ball(-.05*dirn,1.12,0,1.9,1.05,1.36,'F4F4F0',METAL);b.put('@police',0,.62,.745,1.5,.24,.003,'FFFFFF')
        for s_ in(-1,1):
            b.b(-.05*dirn+s_*.40,1.24,.56,.66,.46,.24,'26304A',METAL)
            for q in(-.95,.95):T.cyl(q,.32,s_*.68,.62,.24,.62,'1B1824',0,ax=pi/2);b.cyl(q,.32,s_*.82,.28,.02,.28,STEEL,METAL,ax=pi/2)
        T.b(0,1.68,0,.9,.10,.30,NAVY,METAL);on=sin(t*22)>0
        b.ball(-.26,1.80,0,.32,.26,.30,'3A8CFF',2.6 if on else .3);b.ball(.26,1.80,0,.32,.26,.30,'3A8CFF',.3 if on else 2.6);b.ball(1.5*dirn,.70,.42,.10,.22,.24,'FFF3C0',2.);return b.world(-.05*dirn+.05,1.2,.45)
def room(b,t,k):
    with b.pose(*ROOM):
        b.b(0,-.02,0,6.4,.10,5.4,'A9683C',WOOD)
        for i in range(8):b.b(-2.8+i*.8,.035,0,.76,.02,5.4,['B0703F','A4633A'][i%2],WOOD)
        b.b(0,2.0,-2.5,6.4,4.0,.14,'8FB6C9',0);b.b(-3.1,2.0,0,.14,4.,5.2,'7FA6BC',0)
        for i in range(12):b.b(-2.9+i*.53,2.0,-2.42,.05,4.,.02,'A3C6D6',0)
        # open window, curtains flying
        b.b(1.35,2.2,-2.41,1.5,1.7,.06,CREAM,WOOD);b.b(1.35,2.2,-2.37,1.3,1.5,.04,'1B2A5A',.55)
        for s_ in(-1,1):b.b(1.35+s_*.98,2.2,-2.05,.06,1.55,.78,CREAM,WOOD,yaw=-s_*.35)
        for s_ in(-1,1):
            for i in range(5):y=3.05-i*.38;f=.24*(i/4)**1.2*(1+.5*sin(t*6+i));b.ball(1.35+s_*(.72+.05*sin(t*5+i)),y,-2.25+f*2.,.34,.48,.14,'F6E3EA',CLOTH,ax=-.4)
        for i in range(26):u=(t*.7+hsh(i))%1;b.ball(1.35-.6+1.2*hsh(i+3)+.8*sin(i)*u,2.6-1.9*u,-2.3+2.4*u,.055,.055,.055,'FFFFFF',1.1)
        # bed, blanket thrown back
        b.b(-1.2,.32,-.9,1.9,.34,2.9,'7A4E30',WOOD);b.b(-1.2,.90,-2.3,2.0,1.4,.14,'8A5834',WOOD);b.ball(-1.2,.60,-.85,1.85,.46,2.8,CREAM,CLOTH);b.ball(-1.2,.86,-1.78,1.2,.34,.62,'FFFFFF',CLOTH);b.ball(-1.2,.90,-1.75,.5,.14,.34,'E4E8F0',CLOTH)
        for i in range(9):a=i*2.4;b.ball(-.75+.42*cos(a),.78+.05*(i%3),.10+.38*sin(a),.9,.40,.8,['C8553D','D96A4C'][i%2],CLOTH)
        b.b(-2.55,.4,-1.7,.62,.8,.62,'8A5834',WOOD);b.ball(-2.55,1.12,-1.7,.5,.42,.5,'FFE2A0',1.9);b.cyl(-2.55,.88,-1.7,.10,.26,.10,GOLD,METAL)
        for s_ in(-1,1):b.ball(.35+s_*.14,.10,.75,.18,.12,.36,'B5533C',CLOTH,yaw=.2*s_)
        b.b(-.2,2.5,-2.40,.9,.9,.06,GOLD,WOOD);b.put('@p2',-.2,2.5,-2.36,.74,.74,.003,'FFFFFF')
def park(b,t):
    with b.pose(*PARK):
        for s_ in(-1,1):
            for q in(-1,1):rod(b,(s_*1.7,0,q*.8),(s_*1.7,2.7,0),.12,RED,METAL)
        rod(b,(-1.8,2.7,0),(1.8,2.7,0),.12,RED,METAL)
        for i,x in enumerate((-.75,.75)):
            a=.45*sin(t*2.4+i*1.2);e=V(x,2.7-2.05*cos(a),2.05*sin(a))
            for s_ in(-1,1):rod(b,(x+s_*.24,2.7,0),e+V(s_*.24,0,0),.03,STEEL,METAL,caps=False)
            b.b(*e,.62,.07,.28,YEL,WOOD,ax=-a);b.ball(e[0],e[1]+.06,e[2],.55,.10,.26,'F6FAFF',CLOTH)
        with b.pose(3.4,0,-1.):
            rod(b,(0,2.0,0),(1.9,.25,1.2),.5,'3A8CFF',METAL);b.b(-.3,1.0,-.2,.8,2.,.8,YEL,METAL)
        for x,z,k in((-3.8,-2.2,1.3),(-5.4,.5,1.1),(5.8,-2.6,1.4),(1,-4.4,1.5),(-2.,-4.6,1.2)):tree(b,x,z,k,'46745C',snow=1)
        lamp(b,-2.6,-.8)
def bridge(b,t):
    with b.pose(*BRIDGE):
        b.b(0,.06,0,9,.06,7,'9CC4E8',METAL)
        for i in range(12):b.b(-4+8*hsh(i),.10,-3+6*hsh(i+9),1.2*hsh(i+4)+.3,.01,.03,'E6F2FF',0,yaw=hsh(i)*3)
        for i in range(17):a=pi*i/16;x,y=3.4*cos(a),1.5*sin(a);b.b(x,y+.18,-.2,.78,.44,1.9,['A9A2B8','968FA8','B8B0C4'][i%3],WOOD,az=a+pi/2)
        for i in range(15):x=-3.2+i*.457;y=1.5*sqrt(max(0,1-(x/3.6)**2))+.55;b.b(x,y+.18,.70,.36,.55,.22,['B8B0C4','A9A2B8'][i%2],WOOD);b.ball(x,y+.50,.70,.5,.18,.34,'F6FAFF',CLOTH)
        for s_ in(-1,1):b.ball(s_*4.8,.2,-.2,3.,1.4,4.,'E6EEFA',CLOTH);lamp(b,s_*3.7,.9)
        for x,z,k in((-5.5,-3,1.5),(5.6,-3.4,1.6),(0,-5.4,1.4)):tree(b,x,z,k,'46745C',snow=1)
def station(b,T,t,go):
    with b.pose(*STAT),T.pose(*STAT):
        b.b(0,.35,0,14,.7,3.4,'9A93A6',WOOD);b.b(0,.72,1.55,14,.05,.26,YEL,0);b.b(0,.9,-1.62,14,.10,.10,GREEN,METAL)
        for i in range(5):b.cyl(-5.6+i*2.8,2.2,.7,.16,3.,.16,GREEN,METAL)
        b.b(0,3.75,-.2,14,.16,3.2,'5B3A4A',WOOD);b.b(0,3.62,1.4,14,.30,.08,CREAM,WOOD)
        for i in range(24):b.ball(-6.8+i*.59,3.92,-.1,.9,.26,3.1,'F6FAFF',CLOTH)
        T.cyl(1.5,3.0,.8,.92,.16,.92,CREAM,METAL,ax=pi/2);b.cyl(1.5,3.0,.90,.78,.02,.78,'FFF8E4',.7,ax=pi/2);b.b(1.5,3.12,.93,.05,.28,.02,NAVY);b.b(1.5+.09*sin(t),3.0,.93,.24,.05,.02,NAVY,az=-t*2)
        b.b(-1.6,3.12,.85,1.9,.5,.08,NAVY,METAL);b.put('@station',-1.6,3.12,.90,1.8,.42,.003,'FFFFFF')
        X=go*11
        for c in range(3):
            x=-5+c*5.1+X
            b.b(x,1.75,-3.1,4.9,2.3,1.9,'B02333',METAL);b.b(x,2.98,-3.1,4.7,.3,1.7,'F2F7FF',METAL);b.b(x,1.15,-2.13,4.9,.16,.04,CREAM,METAL)
            for q in range(4):b.b(x-1.7+q*1.13,2.05,-2.12,.84,.80,.05,'FFD98C',1.25)
            for q in range(4):b.cyl(x-1.8+q*1.2,.45,-2.3,.7,.2,.7,'1B1824',METAL,ax=pi/2)
def memory(b,T,t,ev):
    """a wall of picture frames: newest at the top, oldest at the bottom"""
    NEW0,NEW1,OLD,BLD,SGN,PATH,HOMEK=ev
    with b.pose(*MEM),T.pose(*MEM):
        for i in range(46):a=i*2.4;q=3.9*sqrt(i/46);b.ball(q*cos(a),q*sin(a)*1.15,-1.5-.3*hsh(i),2.2,2.,1.2,['3B3F86','34387A','454A96'][i%3],.22)
        for i in range(26):b.ball(-2.6+5.2*hsh(i),-3+6*((hsh(i+5)+t*.03)%1),-.7,.045,.045,.04,'FFE9A0',1.6)
        for r_ in range(6):
            for c in range(5):
                i=r_*5+c;x=(c-2)*.80;y=-1.75+r_*.78;old=r_<2;a=0.;z=0.;k=1.;g=1.;k0=[3,8,2,6,3,2,8,1,3,6,5,7,0,4,7,4,5,7,3,5,7,4,5,3,4,5,7,4,3,7][i]
                if i==12:                                   # this building
                    q=t-BLD
                    if q>0:x+=.25*q;y-=2.2*q*q;a=1.7*q;z=.3
                    g=1-.65*ramp(t,BLD-.45,BLD)
                    z+=.55*ramp(t,NEW1+.1,NEW1+.6);k=1+.35*ramp(t,NEW1+.1,NEW1+.6)
                elif i==7:                                  # the sign
                    q=ramp(t,SGN-.35,SGN+.15);z=1.15*q;k=1+.75*q;y+=.55*q;x*=1-q
                    if t>PATH-.1:q=ramp(t,PATH-.1,PATH+.25);x-=.62*q;k-=.75*q
                elif not old:
                    f=NEW0+(NEW1-NEW0)*((5-r_)*5+(c*3)%5)/22;q=t-f;g=1-.75*ramp(t,f-.25,f+.1)
                    if q>0:x+=(hsh(i)-.5)*1.2*q;y-=2.4*q*q;z=.25+.5*hsh(i+3)*q;a=(hsh(i+9)-.5)*5*q
                    if q>1.7:continue
                w=.10+.9*g;hot=old*ramp(t,OLD,OLD+.3)*(1-.6*ramp(t,BLD-.6,BLD-.3))
                a+=.025*sin(t*2+i);col=tuple(mix(color('5A6FB8' if not old and i!=12 else 'C98A2E'),color('FFD25A'),hot))
                if i==7:col='FFD25A'
                with T.pose(x,y,z,az=a,scale=k):
                    T.b(0,0,0,.68,.68,.10,col,METAL if old else 0);T.put('@p%d'%k0,0,0,.056,.54,.54,.003,tuple(np.ones(3)*w))
                    if hot>0 and i!=7:b.ball(x,y,z-.10,.96*k,.96*k,.06,'FFC93A',.9*hot)
        if t>PATH-.05:
            n=int(9*ramp(t,PATH,HOMEK))
            for i in range(n):b.ball(-.20+i*.062,-.42+.05*sin(i*.9),1.25,.045,.045,.045,'FFE9A0',2.)
            h=ramp(t,HOMEK-.15,HOMEK+.12)*(1+.2*spring(t-HOMEK,3,6))
            if h>.02:
                with T.pose(.66,-.66,1.2,scale=.36*h):
                    T.b(0,.6,0,1.5,1.2,1.1,'FFD9A0',.3);T.b(0,.45,.57,.36,.84,.04,'8A4B2A');[T.b(s_*.5,.75,.57,.32,.36,.04,'FFF3B0',1.8) for s_ in(-1,1)]
                    for q in range(5):
                        for s_ in(-1,1):T.b(s_*(.86-q*.18),1.2+q*.17,0,.24,.15,1.35,'D9663F',.2)
                b.ball(.66,-.40,.85,.95*h,.95*h,.1,'FFC93A',.75)
def europe(b,T,C,t,t0):
    with b.pose(*EU),T.pose(*EU),C.pose(*EU):
        P=[(-3.6,1.2),(-1.2,2.2),(1.8,1.6),(4.2,.2),(-5.4,-1.4),(-2.2,-.8),(.6,-.4),(2.8,-1.9),(5.6,-2.6),(-4.0,-3.9),(-.8,-3.2),(1.6,-4.6),(4.0,-5.2)]
        H=lambda x,z:2.0*exp(-((x+1)**2+(z+2.5)**2)/22)+1.1*exp(-((x-4.4)**2+(z+3.4)**2)/9)+1.1*exp(-((x+5)**2+(z+3.4)**2)/8)+.22*sin(x*1.1)*sin(z*.9)
        for i in range(17):
            for j in range(12):x=-8+i;z=-7.6+j;y=H(x,z);b.ball(x,y-1.35,z,2.9,2.8,2.9,['86BE5E','7DB257','92C868'][(i+2*j)%3],CLOTH)
        for i in range(26):x=-7.5+15*hsh(i);z=-7+9*hsh(i+33);tree(b,x,z,.30+.2*hsh(i+5),['4E8F56','5CA34E'][i%2],H(x,z)-.05)
        for n,(x,z) in enumerate(P):
            k=ramp(t,t0+n*.11,t0+n*.11+.16)*(1+.35*spring(t-t0-n*.11-.12,3.,6.))
            if k<.03:continue
            y=H(x,z)-.02
            with b.pose(x,y,z,yaw=.3*sin(n*2),scale=.52*k),T.pose(x,y,z,yaw=.3*sin(n*2),scale=.52*k):busstop(b,T,t)
            if n<8:
                with C.pose(x,y,z,yaw=.3*sin(n*2),scale=.52*k):extra(C,n+60,.35,.05,0,t,0.,0.,0.,-.08,old=True);extra(C,n+80,-.45,.15,.4,t)
        with b.pose(-6.2,H(-6.2,-.2)-.1,-.2):
            b.cone(0,.8,0,.9,1.7,.9,CREAM,WOOD);b.ball(0,1.7,0,.6,.5,.6,RED,CLOTH)
            for i in range(4):a=t*1.6+i*pi/2;rod(b,(0,1.6,.36),(1.1*cos(a),1.6+1.1*sin(a),.36),.05,'7A4E30',WOOD);b.b(.62*cos(a+.12),1.6+.62*sin(a+.12),.36,.9,.22,.02,CREAM,CLOTH,az=a)
        with b.pose(6.6,H(6.6,.8)-.1,.8):
            for i in range(5):b.cyl(0,.25+i*.45,0,.62-i*.06,.46,.62-i*.06,RED if i%2 else CREAM,WOOD)
            b.ball(0,2.6,0,.36,.36,.36,'FFE9A0',2.);b.cone(0,2.9,0,.55,.3,.55,RED)
        with b.pose(-.2,H(-.2,-5.9)-.1,-5.9):b.b(0,.8,0,1.2,1.6,1.6,CREAM,WOOD);b.b(-.75,1.3,0,.6,2.6,.6,CREAM,WOOD);b.cone(-.75,3.2,0,.8,1.3,.8,'B5533C',WOOD)

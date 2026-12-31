"""A county fair at night, the Convincer ride, the belt reel, a very steep hill and a small wedding."""
from rig import *
from math import hypot,radians,tan
YEL='FFC41F';TEAL='1FA39B';RED='E5483A';CREAM='FFF0D2';NAVY='2B3158';ORG='F2862B';GOLD='F2B233';STEEL='8E9BB0'
SLOPE=radians(11);X0=-4.6;WALL=1.50
def slY(x):return .46-x*tan(SLOPE)
REEL=V(-.16,.50,.60)                     # reel centre in the sled frame
def bulb(b,x,y,z,k=1.,c='FFD98C',g=2.2):b.ball(x,y,z,.13*k,.15*k,.13*k,c,g)
def strand(b,p,q,sag,n,seed=0,k=1.):
    p,q=np.asarray(p,'d'),np.asarray(q,'d');f=lambda u:p+(q-p)*u-V(0,4*sag*u*(1-u),0)
    for i in range(n):
        a,c=f(i/n),f((i+1)/n);rod(b,a,c,.022,'2A2438',0,caps=False)
        if i:bulb(b,a[0],a[1]-.07,a[2],k,['FFD98C','FF8A6B','8FE0D6','FFD98C'][(i+seed)%4],2.0)
def tent(b,x,z,r,h,c1,c2,yaw=0.,open_=True):
    with b.pose(x,0,z,yaw=yaw):
        n=24
        for i in range(n):
            a=i*2*pi/n;c=c1 if i%2 else c2;s,k=sin(a),cos(a)
            if not(open_ and abs(i-0)<2 or open_ and i>n-2):b.b(s*r,h/2,k*r,2*pi*r/n*1.04,h,.12,c,CLOTH,yaw=a)
            rod(b,(s*r*1.08,h,k*r*1.08),(s*.10,h+r*.95,k*.10),2*pi*r/n*1.35,c,CLOTH,r2=.1);b.ball(s*r*1.10,h-.10,k*r*1.10,2*pi*r/n*1.1,.42,.22,c,CLOTH,yaw=a)
        b.cyl(0,h*.5,0,r*1.7,h*.9,r*1.7,'FFB55A',.75);b.cyl(0,h+r*1.1,0,.08,r*.5,.08,GOLD,METAL);b.b(.30,h+r*1.25,0,.55,.28,.03,c1,CLOTH)
def stall(b,x,z,yaw,c,k):
    with b.pose(x,0,z,yaw=yaw):
        b.b(0,.55,0,2.9,1.1,1.0,dim(c,.8),WOOD);b.b(0,1.14,.05,3.1,.10,1.2,CREAM,WOOD);b.b(0,1.9,-1.2,2.9,3.0,.1,'FFC26B',.95)
        for s in(-1,1):b.b(s*1.42,1.6,.45,.12,3.2,.12,CREAM,WOOD);b.b(s*1.42,1.6,-1.1,.12,3.2,.12,CREAM,WOOD)
        for i in range(8):b.b(-1.32+i*.377,3.05,.15,.36,.10,2.5,c if i%2 else CREAM,CLOTH,ax=.22);b.ball(-1.32+i*.377,2.72,1.36,.37,.40,.10,c if i%2 else CREAM,CLOTH)
        for i in range(5):
            q=-1.1+i*.55
            if k==0:b.ball(q,1.42,.1,.42,.44,.40,['FF9CB8','8FD8E8','FFD27A'][i%3],CLOTH);b.cone(q,1.24,.1,.10,.3,.10,CREAM)
            if k==1:b.cyl(q,1.36,.1,.22,.36,.22,RED if i%2 else CREAM,CLOTH);b.ball(q,1.58,.1,.30,.20,.30,'FFF2C4',CLOTH)
            if k==2:b.ball(q,1.38,.1,.36,.40,.30,['9A6A3A','C98B52'][i%2],CLOTH);b.ball(q,1.66,.12,.28,.27,.26,['9A6A3A','C98B52'][i%2],CLOTH)
        for i in range(7):bulb(b,-1.35+i*.45,3.0,1.45,.8)
def static():
    b=Batch();r=np.random.default_rng(5)
    b.cyl(0,-.10,0,300,.20,300,'5C5A3C',0);b.cyl(-2,-.085,-3,34,.20,34,'A9785A',0);b.cyl(-2,-.07,-3,33,.18,33,'B5835F',0)
    for i in range(170):
        a=r.uniform(0,2*pi);q=16*sqrt(r.uniform(0,1));x,z=-2+q*sin(a),-3+q*cos(a);b.b(x,.012,z,r.uniform(.12,.45),.012,.03,['E2B45C','C98F4E','8E5F46'][i%3],0,yaw=r.uniform(0,3))
    # ---- the ride
    th=tan(SLOPE);L=7.4;cx=(-6.6+.75)/2;rl=hypot(7.35,7.35*th)
    for s in(-1,1):
        b.b(cx,slY(cx)-.30,s*.42,rl,.10,.12,STEEL,METAL,az=-SLOPE);b.b(cx,slY(cx)-.44,s*.42,rl,.20,.16,RED,WOOD,az=-SLOPE)
        for i in range(14):x=-6.2+i*.5;bulb(b,x,slY(x)-.44,s*.42+s*.13,.75,'FFE2A0',2.2)
    for i in range(17):x=-6.4+i*.44;b.b(x,slY(x)-.40,0,.14,.08,.86,'8A4B2A',WOOD,az=-SLOPE)
    for i in range(6):
        x=-6.3+i*1.25;h=slY(x)-.5
        if h>.1:
            for s in(-1,1):b.b(x,h/2,s*.42,.14,h,.14,CREAM,WOOD)
            if i<4:
                rod(b,(x,.05,.42),(x+1.25,slY(x+1.25)-.56,.42),.07,CREAM,WOOD)
    # crash wall
    b.b(WALL+.30,1.65,0,.34,3.3,3.3,'7A3E28',WOOD)
    for i in range(4):
        for j in range(4):b.ball(WALL+.12,.42+i*.80,-1.2+j*.80,.30,.88,.88,CREAM if (i+j)%2 else 'F4D9A8',CLOTH)
    b.b(WALL+.02,1.86,0,.06,2.1,2.1,CREAM,CLOTH);b.put('@target',WALL-.05,1.86,0,2.1,2.1,.004,'FFFFFF',0,yaw=-pi/2)
    for s in(-1,1):b.cyl(WALL-.42,.30,s*.42,.26,.34,.26,'2A2438',0,az=pi/2);b.b(WALL+.02,.30,s*.42,.5,.3,.3,STEEL,METAL);rod(b,(WALL+.4,2.6,s*1.4),(WALL+1.7,0,s*1.4),.16,'7A3E28',WOOD)
    for i in range(9):bulb(b,WALL+.30,3.38,-1.55+i*.3875,1.)
    # platform and steps for Rosie
    b.b(-4.5,.92,-1.72,3.6,.14,1.5,'B9753F',WOOD)
    for i in range(12):b.b(-6.15+i*.3,1.005,-1.72,.27,.04,1.52,['C98A50','B87842','D0935A'][i%3],WOOD)
    for x in(-6.2,-4.5,-2.8):
        for z in(-1.05,-2.4):b.b(x,.45,z,.14,.9,.14,CREAM,WOOD)
        rod(b,(x,1,-2.42),(x,1.85,-2.42),.07,TEAL,METAL);b.ball(x,1.9,-2.42,.13,.13,.13,GOLD,METAL)
    rod(b,(-6.2,1.8,-2.42),(-2.8,1.8,-2.42),.06,TEAL,METAL)
    for i in range(4):b.b(-2.55+i*.26,.80-i*.2,-1.72,.28,.10,1.1,'B9753F',WOOD)
    # sign
    for x in(-5.2,.4):b.b(x,2.6,-3.1,.24,5.2,.24,CREAM,WOOD);b.ball(x,5.35,-3.1,.36,.36,.36,GOLD,METAL)
    b.b(-2.4,4.55,-3.1,6.1,1.75,.22,'7A1F3B',WOOD);b.put('@sign',-2.4,4.55,-2.96,5.8,1.5,.004,'FFFFFF')
    for i in range(20):
        u=i/19
        for y in(3.72,5.38):bulb(b,-5.35+5.9*u,y,-2.94,1.05,'FFE2A0' if i%2 else 'FF9A7A',2.4)
    b.put('fat',.95,3.35,-2.95,1.5,1.5,.25,RED,METAL);b.put('@five',.95,3.35,-2.86,1.36,1.36,.004,'FFFFFF');b.b(.95,1.4,-3.05,.14,2.8,.14,CREAM,WOOD)
    # fairground
    tent(b,9.5,-17,4.2,3.4,RED,CREAM);tent(b,-14.5,-13,3.0,2.8,TEAL,CREAM,.4);tent(b,1.5,-20,2.8,2.7,'F2A63A',CREAM)
    for i,(x,z,y,c) in enumerate(((-9.6,-8.2,.55,RED),(-5.4,-9.8,.15,TEAL),(-1.2,-10.2,0.,'E98A2C'),(3.0,-9.9,-.12,'9B4F9E'),(7.2,-8.7,-.4,TEAL))):stall(b,x,z,y,c,i%3)
    P=[(-11,5.2,-4.5),(-6,6.0,-6.5),(-.4,6.2,-7),(5,6.,-6.3),(10,5.2,-4.6)]
    for p in P:b.cyl(p[0],p[1]/2,p[2],.13,p[1],.13,CREAM,WOOD)
    for i,(p,q) in enumerate(zip(P,P[1:])):strand(b,p,q,.7,13,i)
    for i,(p,q) in enumerate(((P[0],(-9,5.5,-14)),(P[2],(1,6,-15)),(P[4],(12,5.5,-13)),((-14,5.2,5),P[0]))):strand(b,p,q,.8,13,i+2)
    for i in range(70):       # far trees and hills
        a=r.uniform(0,2*pi);d=r.uniform(50,85);h=r.uniform(5,10);x,z=sin(a)*d,cos(a)*d;b.ball(x,h*.45,z,h*1.1,h,h,['2A3A4A','33424E','243246'][i%3],0)
    for i in range(12):a=i*pi/6+.2;b.ball(sin(a)*115,0,cos(a)*115,70,r.uniform(20,38),40,'3A3A66',0,yaw=a)
    wedding_static(b)
    return b.freeze(True)
def wheel(b,t):
    """ferris wheel"""
    with b.pose(-7.,8.6,-24):
        for z in(-.8,.8):
            for s in(-1,1):rod(b,(0,0,z),(s*3.4,-8.6,z*1.6),.28,CREAM,METAL)
        b.cyl(0,0,0,1.,2.1,1.,GOLD,METAL,ax=pi/2);n=12;a0=t*.16
        for i in range(n):
            a=a0+i*2*pi/n;c=a0+(i+1)*2*pi/n;p,q=V(7.2*cos(a),7.2*sin(a),0),V(7.2*cos(c),7.2*sin(c),0)
            for z in(-.7,.7):
                rod(b,V(0,0,z),p+V(0,0,z),.09,TEAL,METAL,caps=False)
                for k in range(3):rod(b,V(7.2*cos(a+k*.1745),7.2*sin(a+k*.1745),z),V(7.2*cos(a+(k+1)*.1745),7.2*sin(a+(k+1)*.1745),z),.13,RED,METAL,caps=False)
                for k in range(3):bulb(b,7.2*cos(a+k*.1745),7.2*sin(a+k*.1745),z*1.25,1.9,['FFD98C','FF8A6B','8FE0D6'][(i+k+int(t*2))%3],2.4)
            col=[RED,'F2A63A',TEAL,'9B4F9E'][i%4];b.ball(p[0],p[1]-.75,0,1.35,1.0,1.2,col,METAL);b.ball(p[0],p[1]+.35,0,1.6,.5,1.4,CREAM,CLOTH);b.cyl(p[0],p[1]-.2,0,.08,1.3,.08,GOLD,METAL)
HX,HZ=36.,-9.;HT=radians(23)
def hill_static(b):
    with b.pose(HX,3.4,HZ,az=-HT):
        b.b(0,-3.2,-1.4,21,6,8.6,'4E7A3C',0);b.b(0,-.18,0,21,.10,3.4,'55506A',0)
        for i in range(9):b.b(-9.4+i*2.3,-.12,0,1.1,.03,.12,'FFE08A',0)
        for s in(-1,1):b.b(0,-.12,s*1.85,21,.20,.34,'C9B8A8',0)
    b.b(HX-6.5,2.2,HZ-1.4,7.,4.8,8.6,'4E7A3C',0)       # the hill meets the ground
    b.ball(HX-9.6,0,HZ-1.4,10.5,14.2,12.,'4E7A3C',0);b.ball(HX-12.6,0,HZ-.2,8.5,7.,11.,'568442',0);b.ball(HX-8.2,0,HZ+2.4,9.,6.4,6.,'568442',0);b.ball(HX-2.5,0,HZ+3.,10.,3.6,4.6,'4E7A3C',0)
    for i in range(14):a_=2.4*i;b.ball(HX-12.2+3.6*cos(a_)*hsh(i+500),2.9-1.2*hsh(i+500),HZ+3.6+1.2*hsh(i+510),1.1,.9,.9,['3F7A3E','5C9A4C'][i%2],CLOTH)
    for i in range(26):      # hedge, bushes and flowers on the near bank
        u=-9.6+i*.77;x=HX+u*cos(HT);y=3.4-u*sin(HT);b.ball(x,y-.05,HZ+2.35,.86,.62+.2*hsh(i),.62,['3F7A3E','4F8E46'][i%2],CLOTH);b.ball(x+.2,y+.24,HZ+2.62,.13,.13,.10,['FF9CB8','FFF3E0','FFD27A'][i%3],CLOTH)
    for i in range(34):
        u=-9+18*hsh(i+400);dn=.5+4.*hsh(i+440);y=3.4-u*tan(HT)-dn
        if y>.2:b.ball(HX+u,y,HZ+2.92,.5+.6*hsh(i),.34+.3*hsh(i+3),.30,['3F7A3E','5C9A4C','467F40'][i%3],CLOTH)
    y=3.4-2.6*tan(HT);b.cyl(HX+2.6,y+.9,HZ+2.1,.09,2.2,.09,STEEL,METAL);b.b(HX+2.6,y+2.1,HZ+2.12,1.0,1.0,.07,'FFC41F',METAL,az=pi/4);b.put('@steep',HX+2.6,y+2.1,HZ+2.18,1.05,1.05,.002,'FFFFFF')
    for i,(u,c) in enumerate(((-6.8,'E98A6A'),(-2.6,'8FC0B8'),(1.8,'F0C36A'),(6.2,'C58AB0'))):
        x=HX+u;y=3.4-u*tan(HT);z=HZ-5
        b.b(x,y+1.4,z,3.0,5.4,3,c,0);
        for s in(-1,1):rod(b,(x+s*1.75,y+4.0,z),(x,y+5.7,z),.5,'5A3550',WOOD);b.b(x+s*.7,y+2.6,z+1.52,.72,.9,.06,'FFC86A',1.4);b.b(x+s*.7,y+2.6,z+1.56,.06,.9,.04,CREAM);b.b(x+s*.7,y+2.6,z+1.56,.72,.06,.04,CREAM)
        b.b(x,y+4.4,z+.2,2.4,1.4,2.6,c,0);b.b(x,y+1.0,z+1.52,.8,1.5,.06,'5A3550',WOOD)
    for u in(-4.7,4.):
        x=HX+u;y=3.4-u*tan(HT);b.cyl(x,y+1.6,HZ-2.3,.12,3.4,.12,NAVY,METAL);b.ball(x,y+3.45,HZ-2.3,.42,.46,.42,'FFD98C',2.6)
WX,WZ=15.,10.
def wedding_static(b):
    with b.pose(WX,0,WZ):
        b.cyl(0,.06,0,6.6,.14,6.6,'C98A50',WOOD);b.cyl(0,.135,0,6.2,.03,6.2,'E9C08A',WOOD)
        b.b(0,.16,1.2,1.3,.03,4.4,RED,CLOTH)
        n=22
        for i in range(n):
            a0,a1=pi*i/n,pi*(i+1)/n;f=lambda a:V(1.75*cos(a),1.9+1.45*sin(a),-.75)
            rod(b,f(a0),f(a1),.16,CREAM,WOOD,caps=False)
            for k in range(2):q=f(a0+.07*k)+V(.10*(hsh(i+k*50)-.5),.10*(hsh(i*3+k)-.5),.12);b.ball(*q,.28,.28,.22,['FF9CB8','FFF3E0','F0647A','FFD27A'][(i*2+k)%4],CLOTH)
            if i%2:bulb(b,*(f(a0)+V(0,0,.28)),1.,'FFE2A0',2.4)
        for s in(-1,1):
            b.b(s*1.75,1.0,-.75,.16,1.9,.16,CREAM,WOOD)
            for i in range(6):b.ball(s*1.75+.1*(hsh(i)-.5),.35+i*.28,-.63,.24,.24,.20,['FF9CB8','4E8A4A','FFF3E0'][i%3],CLOTH)
        for s in(-1,1):
            b.cyl(s*3.6,2.1,-1.8,.13,4.2,.13,CREAM,WOOD)
        strand(b,(-3.6,4.2,-1.8),(3.6,4.2,-1.8),.5,12);strand(b,(-3.6,4.2,-1.8),(-6.5,4.6,-6),.4,8,1);strand(b,(3.6,4.2,-1.8),(7.,4.6,-6),.4,8,2)
# ------------------------------------------------------------------ belt and reel
def ribbon(b,P,w,nrm,feed=0.,col=YEL,th=.022,tick=True):
    """webbing along P; nrm = outward normal per point (or one for all). feed slides the stitches"""
    P=[np.asarray(p,'d') for p in P];s=0.;N_=nrm if isinstance(nrm,list) else [nrm]*len(P)
    for i,(a,c) in enumerate(zip(P,P[1:])):
        d=c-a;L=np.linalg.norm(d)
        if L<1e-5:continue
        x=d/L;n=np.asarray(N_[i],'d')+N_[min(i+1,len(P)-1)];n=unit(n-x*(n@x));z=np.cross(x,n);R=np.stack([x,n,z],1);m=(a+c)/2
        b.put('cube',*m,L+.012,th,w,col,CLOTH,R=R)
        for e in(-1,1):b.put('cube',*(m+z*e*w*.36+n*th*.35),L+.012,th*.6,w*.10,'E8892A',CLOTH,R=R)
        if tick:
            k0=int(np.ceil((s-feed)/.085));k=k0
            while k*.085+feed<s+L:
                q=k*.085+feed-s;b.put('cube',*(a+x*q+n*th*.4),.016,th*.7,w*.42,'E8892A',CLOTH,R=R);k+=1
        s+=L
def spline(K,n=6):
    K=[np.asarray(k,'d') for k in K];K=[2*K[0]-K[1]]+K+[2*K[-1]-K[-2]];o=[]
    for i in range(1,len(K)-2):
        for j in range(n):u=j/n;a,b,c,d=K[i-1:i+3];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return o+[K[-2]]
ROLL=.115
THP=atan2(.0096-.16,.055)+.085;TOOTH=2*pi/16
def wheel_locked(a):                     # nearest wheel angle, turning clockwise, whose tooth meets the pawl
    return a-((a-THP)%TOOTH)
LMAX=.100
def lever(bx):return float(np.arcsin(BK*bx*bx/(.21+max(bx,0))))
def reel(b,T,ang,bx,door=0.,hot=0.,wheelhot=0.,levhot=0.,lev=None,back=True):
    """xy plane, +z to the camera. ang wheel angle; bx ball offset in its cup"""
    if back:
        b.b(0,.07,-.13,.56,.64,.05,'252A4C',METAL)
        for s in(-1,1):b.b(s*.285,.07,-.05,.035,.66,.20,'4C568C',METAL)
        b.b(0,-.255,-.05,.60,.035,.20,'4C568C',METAL);b.b(.09,.395,-.05,.42,.035,.20,'4C568C',METAL)
        for x,y in((-.24,-.21),(.24,-.21),(.24,.35)):b.ball(x,y,-.095,.04,.04,.03,GOLD,METAL)
    with b.pose(0,.16,-.065,az=ang):
        b.cyl(0,0,0,2*ROLL,.075,2*ROLL,YEL,CLOTH,ax=pi/2);b.cyl(0,0,.041,2*ROLL*.8,.004,2*ROLL*.8,'E8892A',CLOTH,ax=pi/2)
    wc=tuple(mix(color('F2A62A'),color('FFE27A'),wheelhot));
    with T.pose(0,.16,.0,az=ang):
        T.put('ratchet',0,0,0,1,1,1,wc,METAL)
        T.cyl(0,0,.028,.10,.03,.10,'B5642A',METAL,ax=pi/2);T.cyl(0,0,.046,.045,.03,.045,CREAM,METAL,ax=pi/2)
        for i in range(5):a=i*2*pi/5;T.cyl(.088*cos(a),.088*sin(a),.021,.042,.006,.042,'9A5420',0,ax=pi/2)
    a=lever(bx) if lev is None else lev;lc=tuple(mix(color(RED),color('FF8A5A'),levhot))
    with T.pose(-.21,-.060,.0,az=a):
        rod(T,(0,0,0),(.33,0,0),.026,lc,METAL);T.cyl(0,0,.0,.055,.075,.055,'C9D3E2',METAL,ax=pi/2);T.cyl(0,0,.04,.022,.02,.022,NAVY,METAL,ax=pi/2)
        T.b(.265,.012,0,.026,.040,.036,lc,METAL);T.put('taper',.265,.024,0,.026,.022,.036,lc,METAL)
        T.ball(.335,.0,0,.045,.045,.045,lc,METAL)
    T.put('cup',0,-.116,0,1,1,1,tuple(mix(color('27B0A6'),color('8CF0E2'),hot*.4)),METAL)
    T.ball(bx,-.116+BK*bx*bx+.002,0,.084,.084,.084,tuple(mix(color('C4D0E0'),color('FFFFFF'),.5+.5*hot)),METAL)
    b.ball(bx-.014,-.116+BK*bx*bx+.018,.036,.016,.014,.008,'FFFFFF',1.6)
    if door<2.5:
        with T.pose(-.29,0,.075,yaw=-door):
            T.put('door',.29,0,0,1,1,1,'5B66A6',METAL);T.put('ring',.29,-.112,.014,.215,.215,.10,GOLD,METAL)
            T.put('@reel',.29,.20,.02,.42,.21,.002,'FFFFFF')
            for x,y in((.05,.33),(.53,.33),(.53,-.19),(.05,-.19)):T.ball(x,y,.018,.035,.035,.02,GOLD,METAL)
def sled(b,t,roll):
    """carriage frame, seat, belt post (sled frame; +x is downhill)"""
    b.b(0,-.02,0,1.90,.14,1.0,ORG,METAL);b.b(0,-.02,.51,1.7,.07,.02,CREAM,METAL)
    for s in(-1,1):
        for x in(-.7,.7):
            w=-x*tan(SLOPE);b.b(x,-.10+w*.5,s*.42,.12,.22+abs(w),.10,STEEL,METAL)
            with b.pose(x,-.17+w,s*.42):b.cyl(0,0,0,.20,.13,.20,NAVY,METAL,ax=pi/2);b.b(.05*cos(roll),.05*sin(roll),s*.07,.03,.03,.02,GOLD,METAL)
    b.b(.98,-.02,0,.10,.24,1.06,'2A2438',0)
    # bucket seat
    b.ball(.04,.27,0,.86,.36,.80,TEAL,CLOTH);b.b(-.0,.13,0,.74,.22,.66,'14776F',CLOTH);b.ball(-.40,.72,0,.30,1.15,.80,TEAL,CLOTH,az=.10);b.ball(-.31,.72,0,.20,.90,.52,CREAM,CLOTH,az=.10)
    for s in(-1,1):b.ball(-.26,.62,s*.36,.34,.80,.16,TEAL,CLOTH,az=.10)
    # post and guide loop
    rod(b,(-.55,0,.42),(-.55,1.42,.42),.085,STEEL,METAL);rod(b,(-.55,1.42,.42),(-.45,1.42,.44),.06,STEEL,METAL);b.put('ring',DR[0],DR[1],DR[2],.24,.17,.4,'D4DCE8',METAL,yaw=.5)
    b.b(REEL[0]-.26,.12,.52,.10,.36,.10,STEEL,METAL);b.b(REEL[0]+.2,.12,.52,.10,.36,.10,STEEL,METAL)
DR=V(-.44,1.38,.46)
TR=lambda y:np.interp(y,[-.05,.03,.14,.34,.52,.64,.72],[.30,.325,.317,.258,.212,.167,.10])
def chest(side,slack=0.,bulk=.028,n=14,pull=0.):
    """webbing path over the torso, shoulder to opposite hip, in the torso frame"""
    P,N_=[],[]
    for i in range(n+1):
        u=i/n;y=.655-.60*u;x=side*(.165-.44*u);R=TR(y)+.004;x=float(np.clip(x,-R*.96,R*.96));z=sqrt(max(1e-4,R*R-x*x))/1.22
        k=slack*sin(pi*min(1,u*1.02))**1.2;nn=unit(V(x,0.10,z*1.5));q=V(x,y,z)+nn*(bulk+.0)+V(side*.10*k,.10*k,k);P.append(q);N_.append(nn)
    return P,N_
def belt(T,side,slack,feed,store,yaw=True):
    """returns the 'over' callback: draws chest and lap webbing, stores the world end points"""
    def over(b):
        P,N_=chest(side,slack);R=b.r;W_=[b.world(*p) for p in P];ribbon_w(T,W_,[R@n for n in N_],feed);store['top']=W_[0];store['bot']=W_[-1];store['mid']=P[6]
        L=[];M=[]
        for i in range(11):a=-1.35+2.7*i/10;L.append(b.world(.345*sin(a),.045+.02*abs(sin(a)),.345*cos(a)/1.12+.02));M.append(R@V(sin(a),.2,cos(a)))
        ribbon_w(T,L,M,0.);store['lap']=(L[0],L[-1]);q=L[-1 if side<0 else 0];T.b(*(q+R@V(0,.0,.03)),.10,.13,.12,'3A3050',METAL,yaw=0);T.b(*(q+R@V(0,.03,.09)),.05,.05,.02,RED,METAL)
    return over
def ribbon_w(T,W_,N_,feed,w=.115):
    o,r,s=T.o,T.r,T.s;T.o,T.r,T.s=V(0,0,0),rot(),1.
    try:ribbon(T,W_,w,N_,feed)
    finally:T.o,T.r,T.s=o,r,s
def lights(b,n):
    """starting lights beside the ramp: n = how many are lit"""
    with b.pose(-2.9,1.0,-1.25):
        rod(b,(0,0,0),(0,1.9,0),.09,CREAM,METAL);b.b(0,1.75,0,.42,1.36,.26,NAVY,METAL)
        for i,c in enumerate((RED,'FFC41F','3CC96A')):
            on=n>i;b.ball(0,2.18-i*.43,.13,.32,.32,.18,c if on else dim(c,.28),1.12 if on else 0);b.put('ring',0,2.18-i*.43,.13,.40,.40,.3,'4C568C',METAL)
def leverpost(b,k):
    """release lever Rosie pulls: k 0..1"""
    with b.pose(-4.02,1.02,-1.02):
        b.b(0,.12,0,.34,.24,.30,NAVY,METAL)
        with b.pose(0,.2,0,az=.5-1.15*k):rod(b,(0,0,0),(0,.62,0),.06,STEEL,METAL);b.ball(0,.68,0,.17,.17,.17,RED,METAL)
        return b.world(sin(-(.5-1.15*k))*.66,.2+cos(.5-1.15*k)*.66,0)
def melon(b,x,y,z,az=0.,shades=True,k=1.):
    with b.pose(x,y,z,az=az,scale=k):
        b.put('melon',0,0,0,1,1,1,'2F7D3A',RIND);rod(b,(-.38,.02,0),(-.46,.10,0),.04,'8A6A3A',WOOD)
        if shades:
            for s in(-1,1):b.ball(.27,.07,s*.115,.10,.15,.19,'17131F',METAL);b.ball(.315,.10,s*.115-.02,.02,.04,.05,'FFFFFF',1.2)
            rod(b,(.31,.08,-.05),(.31,.08,.05),.03,'17131F',METAL)
def splat(b,v):
    """v seconds since the melon met the wall"""
    if v<0:return
    k=1-exp(-v*22);y0=1.86
    for i in range(26):
        a=i*2.4;r=(.15+.85*hsh(i))*k*.78;dr=.10*min(v,3.)*hsh(i+7);s=(.40-.26*hsh(i))*(.4+.6*k)
        b.ball(WALL-.075,y0+r*cos(a)-dr,r*sin(a),.05,s*(1.+.5*hsh(i+2)),s,['E8364A','F0526A','D92A40'][i%3],METAL)
    for i in range(16):
        a=i*2.0+1;r=(.2+.7*hsh(i+30))*k*.75;b.ball(WALL-.115,y0+r*cos(a)-.09*min(v,3.)*hsh(i+7),r*sin(a),.02,.065,.04,'1E1418',METAL,ax=a)
    for i in range(12):      # rind shards
        vy=2.2+2.6*hsh(i+60);vx=-(.7+2.4*hsh(i+70));vz=(hsh(i+80)-.5)*4;h=y0;tf=(vy+sqrt(vy*vy+2*9.8*h))/9.8;q=min(v,tf);p=V(WALL-.2+vx*q,max(.06,h+vy*q-4.9*q*q),vz*q)
        with b.pose(*p,yaw=i*1.3+q*4,ax=q*9*hsh(i)):b.ball(0,0,0,.34,.10,.22,'2F7D3A',METAL);b.ball(0,.035,0,.31,.10,.20,'F4F2D0',CLOTH);b.ball(0,.06,0,.28,.10,.18,'F0526A',METAL)
    if v<.6:
        for i in range(40):
            a=i*2.4;sp=1.5+3.5*hsh(i+90);p=V(WALL-.15-sp*.8*v*hsh(i+5),y0+sp*cos(a)*v-4.9*v*v,sp*sin(a)*v);b.ball(*p,.07*(1-v),.07*(1-v),.07*(1-v),'F0526A',METAL)
    # sunglasses hang on
    with b.pose(WALL-.16,y0-.05-.10*ramp(v,.5,1.6),0,az=.25*sin(v*9)*exp(-v*2),ax=.35*ramp(v,.3,.6)):
        for s in(-1,1):b.ball(0,0,s*.13,.05,.17,.21,'17131F',METAL)
        rod(b,(0,.02,-.05),(0,.02,.05),.03,'17131F',METAL)
def car(b,T,t):
    """parked nose-down on the hill: road frame"""
    b.b(0,.42,0,2.7,.46,1.35,'E5483A',METAL)
    for x,w in((1.0,.9),(-1.05,.8)):b.ball(x,.62,0,w,.62,1.32,'E5483A',METAL)
    b.b(0,.30,.69,2.3,.08,.03,CREAM,METAL)
    for x in(-.88,.88):
        for s in(-1,1):b.cyl(x,.28,s*.62,.60,.22,.60,'221C2C',0,ax=pi/2);b.cyl(x,.28,s*.74,.30,.03,.30,'D4DCE8',METAL,ax=pi/2)
        b.ball(x,.50,0,.86,.60,1.46,'D13C30',METAL)
    for s in(-1,1):b.ball(1.42,.62,s*.42,.14,.24,.24,'FFE9B0',1.8);rod(b,(.55,.70,s*.60),(.28,1.50,s*.52),.06,CREAM,METAL)
    rod(b,(.28,1.50,-.52),(.28,1.50,.52),.06,CREAM,METAL);b.ball(-.52,.92,0,.24,.80,1.0,CREAM,CLOTH);b.ball(-.15,.62,0,.8,.24,1.0,CREAM,CLOTH)
    rod(b,(.50,.80,0),(.36,.98,0),.05,NAVY);b.put('ring',.33,1.0,0,.42,.42,.6,NAVY,0,yaw=pi/2)
    rod(b,(-.62,.6,.56),(-.62,1.62,.56),.07,CREAM,METAL)
CROWD=[]
def _crowd():
    i=0
    for z,n in((-4.7,15),(-5.7,16),(-6.8,17)):
        for j in range(n):
            x=-8.6+j*(16.2/n)+.4*hsh(i+3)+(.3 if z==-5.7 else 0);i+=1;CROWD.append((i,x,z+.3*hsh(i*3),.12*(-2-x)*.5))
    for x,z in((3.4,-2.2),(4.2,-1.),(4.6,.6),(-9.0,-2.8),(-9.8,-1.),(-10.,.8)):i+=1;CROWD.append((i,x,z,atan2(-2-x,-z)))
    for j,(x,z) in enumerate(((-2.7,-2.6),(-1.7,-3.),(1.7,-3.),(2.7,-2.6),(3.5,-1.4),(-3.5,-1.4))):i+=1;CROWD.append((200+j,WX+x,WZ+z,atan2(-x,-z)*.6))
_crowd()

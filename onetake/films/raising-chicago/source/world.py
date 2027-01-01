"""Lake Street, Chicago, 1860: a row of shops over a pit full of screws, and the slice of ground that explains why."""
from rig import *
from math import hypot,radians
CREAM='FFF0D2';RED='E5483A';NAVY='2B3158';GOLD='F2B233';STEEL='8E9BB0';IRON='4A5268';MUD='8A6446';GREEN='7FA03A'
PIT=-2.3;BASE=.35;LF=1.70;WID=4.4;CX=[-8.8+4.4*i for i in range(5)];FZ=-1.6;EDGE=-.4;TR=1.1
DIO=V(27,0,2);CHO=V(-12.5,0,5.2);G0=2.0;G1=3.55;DW=V(0,BASE+4.15,FZ+.16)
WALL=['C4604A','D9B98C','B8503C','E0A070','9C5A6A'];TRIM=['F2DDB8','6F8AA0','FFF0D2','7A4A30','F2DDB8']
COLS=[-10.34+1.1*i for i in range(19)];ROWS=[-1.0,-3.3,-5.6]
def frz(b):return {k:np.asarray(v,'d') for k,v in b.data.items() if len(v)}
def stamp(b,F,o=(0,0,0),R=None,s=1.):
    R=np.eye(3) if R is None else R;o=np.asarray(o,'d')
    for k,A in F.items():
        A=A.copy();A[:,:3]=(A[:,:3]*s)@R.T+o;A[:,3:6]*=s
        for j in(6,9,12):A[:,j:j+3]=A[:,j:j+3]@R.T
        b.data[k].extend(map(tuple,A))
def window(b,x,y,z,w=1.15,h=1.5,tr=CREAM,on=.9,sill=True):
    b.b(x,y,z,w+.24,h+.24,.12,tr,WOOD);b.b(x,y,z+.065,w,h,.04,'FFD98C',on);b.b(x,y,z+.10,.07,h,.05,tr);b.b(x,y+.08,z+.10,w,.07,.05,tr)
    b.b(x,y+h/2+.22,z+.08,w+.42,.16,.26,tr,WOOD)
    if sill:b.b(x,y-h/2-.14,z+.16,w+.42,.13,.36,tr,WOOD)
def shop(i):
    """one narrow building; y=0 is its floor and pavement"""
    b=Batch();c,tr=WALL[i],TRIM[i];z=FZ
    b.b(0,5.5,z-3.05,WID-.04,11.,6.,c,WOOD);b.b(0,-.17,z-2.6,WID,.32,7.2,'7A5236',WOOD);b.b(0,-.02,z+.60,WID-.03,.10,1.24,'D8C8A8',WOOD)
    for q in range(4):b.b(-1.65+q*1.1,.032,z+.60,.03,.02,1.2,'A8946F')
    for s in(-1,1):b.b(s*(WID/2-.16),5.4,z+.06,.30,10.8,.22,dim(c,.84),WOOD);b.b(s*(WID/2-.16),.35,z+.10,.38,.7,.28,tr,WOOD)
    for q in range(24):                       # a few proud bricks
        x=-1.7+3.4*hsh(i*50+q);y=3.9+6.2*hsh(i*90+q);b.b(x,y,z-.03,.34,.13,.10,dim(c,.82+.34*hsh(q)),WOOD)
    # shopfront
    b.b(0,3.42,z+.12,WID-.1,.66,.26,tr,WOOD);b.put('@s%d'%i,0,3.42,z+.262,2.9,.52,.004,'FFFFFF')
    dx=0 if i==2 else -1.25 if i%2 else 1.25
    for x in((-1.38,1.38) if i==2 else ((.72,) if dx<0 else (-.72,))):
        w=1.15 if i==2 else 2.3;b.b(x,1.62,z+.06,w+.16,2.2,.12,tr,WOOD);b.b(x,1.68,z+.13,w,1.9,.03,'FFD98C',.75);b.b(x,1.68,z+.15,.06,1.9,.04,tr);b.b(x,.33,z+.10,w+.2,.5,.16,dim(tr,.7),WOOD)
        for q in range(3):
            X=x+(q-1)*w*.30
            if i==2:b.cyl(X,.98,z+.24,.20,.20,.20,['2B2230','6B3A22','25304A'][q],CLOTH);b.cyl(X,.88,z+.24,.32,.03,.30,['2B2230','6B3A22','25304A'][q],CLOTH)
            else:b.ball(X,.90,z+.22,.26,.34,.16,[RED,GOLD,'5B8AC0'][(q+i)%3],CLOTH)
    if i!=2:b.b(dx,1.36,z+.05,1.1,2.72,.10,tr,WOOD);b.b(dx,1.32,z+.11,.92,2.5,.06,dim(c,.66),WOOD);b.ball(dx+.3,1.25,z+.17,.09,.09,.09,GOLD,METAL);b.b(dx,1.9,z+.15,.6,.8,.02,'FFD98C',.7)
    else:b.b(0,1.38,z+.02,1.44,2.76,.10,tr,WOOD)
    if i==2:
        b.b(0,4.0,z+.25,1.95,.50,.56,'7A4A30',WOOD)
        for q in range(9):b.ball(-.86+q*.215,4.28,z+.40,.26,.22,.22,['FF7A8A','FFD27A','FF9CB8','6FAF5A'][q%4],CLOTH)
    for q in range(9):                        # striped awning
        b.b(-1.92+q*.48,2.92,z+.50,.48,.06,1.02,[RED,'FFF6E4'][q%2] if i in(0,3) else ['2F7F8A','FFF6E4'][q%2] if i==2 else ['5A6AA8','FFF6E4'][q%2],CLOTH,ax=.42);b.ball(-1.92+q*.48,2.70,z+.97,.48,.24,.10,[RED,'FFF6E4'][q%2] if i in(0,3) else ['2F7F8A','FFF6E4'][q%2] if i==2 else ['5A6AA8','FFF6E4'][q%2],CLOTH)
    for f,y in enumerate((5.15,7.45,9.55)):
        for x in((0,) if (i==2 and f==0) else (-1.02,1.02)):window(b,x,y,z+.02,1.75 if (i==2 and f==0) else 1.12,1.75 if f==0 else 1.45,tr)
        b.b(0,y+1.22 if f<2 else 10.55,z+.05,WID-.1,.12,.2,tr,WOOD)
    b.b(0,10.95,z+.16,WID,.34,.62,tr,WOOD);b.b(0,11.25,z+.24,WID+.06,.26,.86,dim(tr,.9),WOOD)
    for q in range(7):b.b(-1.8+q*.6,10.66,z+.24,.20,.26,.36,dim(tr,.8),WOOD)
    b.b(.9 if i%2 else -.9,12.0,z-2,.7,1.5,.7,dim(c,.8),WOOD)
    return frz(b)
SH=[shop(i) for i in range(5)]
def jackF():
    """the fixed part: timber crib and iron nut"""
    b=Batch()
    for q in(-1,1):b.b(0,.11,q*.20,.78,.22,.24,'B07A48',WOOD);b.b(q*.20,.33,0,.24,.22,.78,'9A6638',WOOD)
    b.cone(0,.68,0,.62,.52,.62,RED,METAL);b.cyl(0,.90,0,.34,.16,.34,'B5322A',METAL);return frz(b)
def screwF():
    """the turning part: capstan head, bar hole, thread"""
    b=Batch();b.cyl(0,1.08,0,.30,.24,.30,IRON,METAL);b.cyl(0,1.9,0,.17,3.2,.17,STEEL,METAL)
    for i in range(26):b.put('ring',0,1.28+i*.085,0,.27,.27,.62,'C6D0DE',METAL,ax=pi/2+.16)
    return frz(b)
JF,SF=jackF(),screwF()
def jack(d,T,x,z,ang,L,bar=True,glow=0.,k=1.,floor=PIT,top=None,phi=0.,near=True):
    """floor to beam; the thread climbs as it turns. phi swings the bar, which points at the man behind (-z)"""
    stamp(d,JF,(x,floor,z),None,k);top=BASE-.33+L if top is None else top
    h=top-(floor+.98*k);A=rot(ang);o=V(x,floor,z);lift=(ang/(2*pi)%1)*.085
    for q,v in SF.items():
        v=v.copy()
        if q=='ring':
            if not near:v=v[::3]
            v[:,1]+=lift;v=v[v[:,1]<.98+h/k-.10]
        elif q=='cyl':v[1,1]=.98+h/k/2;v[1,4]=h/k
        stamp(d,{q:v},o,A,k)
    d.cyl(x,top-.05*k,z,.46*k,.10*k,.46*k,IRON,METAL)
    if bar:n=V(-sin(phi),0,-cos(phi));c=V(x,floor+1.08*k,z);rod(T if near else d,c-n*.24*k,c+n*1.02*k,.085*k,'D9A25A',WOOD)
    if glow>0:d.put('ring',x,floor+.84*k,z,.78*k*(.7+.3*glow),.78*k*(.7+.3*glow),.7,'FFC93A',.55*glow,ax=pi/2);d.cyl(x,floor+1.08*k,z,.34*k,.26*k,.34*k,'FFC93A',.45*glow)
def worker(b,i,x,z,t,phi,y=PIT,yaw=0.,look=0.):
    """a jack man, hands on his bar; the jack stands .95 in front of him"""
    r=[hsh(i*11+j) for j in range(8)];col=['3F6E9A','A8453A','4C7A5C','8A6AA0','C08A3A','4A5A80'][int(r[0]*6)];sk=['F2BC94','E0A074','C07F52','8E5A3A','F6C8A4'][int(r[1]*5)]
    H=.96+.10*r[2];br=.02*sin(t*3+i)
    with b.pose(x,y+br,z,yaw=yaw,scale=H):
        for s in(-1,1):b.cyl(s*.13,.27,0,.16,.54,.16,'39405E',CLOTH);b.put('shoe',s*.14,0,.03,1.1,1.1,1.1,'3A241A',0)
        with b.pose(0,.5,0,ax=.14+.05*cos(phi*2),yaw=-.25*sin(phi)):
            b.put('torso',0,0,0,1.05,1.,1.05,'F2E6CC' if r[3]>.5 else col,CLOTH)
            for s in(-1,1):
                rod(b,(s*.13,.62,.10),(s*.14,.16,.28),.05,'5B3420',CLOTH,caps=False)
                h=V(-.80*sin(phi)+s*.09+.10*sin(phi),.52,1.22-.84*cos(phi));rod(b,(s*.20,.56,.02),(s*.34,.40,.30),.12,'F2E6CC' if r[3]>.5 else col,CLOTH);rod(b,(s*.34,.40,.30),h,.09,sk,SKIN);b.ball(*h,.16,.15,.16,sk,SKIN)
            with b.pose(0,1.08,.03,ax=look,yaw=.12*sin(t*.9+i)):
                b.ball(0,0,0,.72,.72,.68,sk,SKIN)
                for s in(-1,1):b.ball(s*.125,.05,.31,.15,.19,.08,'FFFDF4',.1);b.ball(s*.125,.05+.03*(look<0),.352,.06,.08,.03,'1B1014');b.ball(s*.36,-.02,0,.10,.15,.08,sk,SKIN)
                b.ball(0,-.03,.36,.12,.11,.13,dim(sk,.90),SKIN)
                if r[4]>.45:rod(b,(-.13,-.13,.325),(0,-.10,.36),.07,'4A2A1A',CLOTH);rod(b,(.13,-.13,.325),(0,-.10,.36),.07,'4A2A1A',CLOTH)
                else:rod(b,(-.08,-.16,.315),(.08,-.16,.315),.028,'3A1418')
                hc=['5A4636','39466E','7A3A34','4C5A44'][int(r[5]*4)];b.ball(0,.20,-.04,.78,.44,.72,hc,CLOTH);b.ball(0,.17,.33,.50,.07,.36,dim(hc,.8),CLOTH)
def house(i):
    """small town houses that rise one by one"""
    b=Batch();c=['D88A5A','7FA8A0','D9B060','B87A98','8FA8C8'][i%5];h=3.6+1.9*hsh(i+5);w=3.6
    b.b(0,h/2,0,w,h,3.4,c,WOOD);b.b(0,.12,1.9,w,.24,.6,'D8C8A8',WOOD)
    for s in(-1,1):b.b(s*1.02,h+.62,0,2.72,.20,3.9,'7A4038',WOOD,az=-s*.66)
    b.b(0,h+.45,0,1.9,1.0,3.3,c,WOOD);b.b(0,1.1,1.72,.9,2.,.08,dim(c,.55),WOOD)
    for s in(-1,1):
        for y in((1.6,3.6) if h>4.4 else (1.6,)):window(b,s*1.15,y,1.72,.66,.95,CREAM,.7)
    return frz(b)
HO=[house(i) for i in range(10)]
TOWN=[(-15.2,-5.0,0.),(-19.6,-5.2,0.),(-24.0,-4.8,0.),(-28.4,-5.,0.),(15.2,-5.0,0.),(19.6,-5.2,0.),(24.0,-9.5,0.),(28.4,-9.5,0.),(32.8,-9.5,0.),(-33,-4.,0.),
      (-14,16,pi),(-9.4,16.4,pi),(-4.8,16,pi),(-.2,16.4,pi),(4.4,16,pi),(9.,16.4,pi),(13.6,16,pi),(-18.6,16.4,pi),
      (-16,-19,0.),(-10,-20,0.),(-4,-19,0.),(2,-20,0.),(8,-19,0.),(14,-20,0.)]
def town(d,t,f):
    """f(i) -> lift 0..1 of house i"""
    for i,(x,z,a) in enumerate(TOWN):
        k=f(i);y=1.9*k;stamp(d,HO[i%10],(x,y,z),rot(a))
        if k>.01:d.b(x,y/2-.05,z,3.5,y+.1,3.3,'A8483A',WOOD)
def puddle(b,x,z,w,h,c='6E7F34'):b.cyl(x,.012,z,w+.25,.03,h+.2,'5E432E',0);b.cyl(x,.022,z,w,.03,h,c,.12)
PUD=[(3.4,4.2,3.4,1.7),(-1.6,5.6,2.2,1.1),(7.4,5.4,2.6,1.3),(-7.6,5.8,2.4,1.0),(-15.6,7.4,2.6,1.2),(11.6,3.4,2.2,1.0),(-25,3.2,2.2,1.),(.6,8.6,3.,1.2)]
def static():
    b=Batch();r=np.random.default_rng(5);X=11.3;Z=-8.6
    b.b(0,-.25,TR+45,180,.5,90,MUD,0);b.b(0,-.25,Z-45,180,.5,90,'93734C',0)
    for s in(-1,1):b.b(s*(X+40),-.25,(TR+Z)/2,80,.5,TR-Z,MUD,0)
    b.b(0,PIT-.1,(TR+Z)/2,2*X,.2,TR-Z,'6B4A34',0);b.b(0,PIT/2-.1,TR+.06,2*X,-PIT,.12,'7A5438',WOOD);b.b(0,PIT/2-.1,Z-.06,2*X,-PIT,.12,'5A3E2C',WOOD)
    for s in(-1,1):b.b(s*(X+.06),PIT/2-.1,(TR+Z)/2,.12,-PIT,TR-Z,'6B4A34',WOOD)
    for i in range(60):x=-X+2*X*hsh(i);b.ball(x,PIT+.02,TR-.25-.3*hsh(i+9),.3+.3*hsh(i+3),.2,.3,'7A5A40',0)
    for i in range(12):b.b(-10.4+i*1.9,.10,TR+.18,1.7,.16,.28,'B07A48',WOOD,yaw=.03*(i%3-1))
    for x,z,w,h in PUD:puddle(b,x,z,w,h)
    for i in range(80):                       # wheel ruts and clods
        x=-34+68*hsh(i+20);z=2.4+6.5*hsh(i+120);b.ball(x,.0,z,.5+.5*hsh(i),.16,.24,['7A5638','97704C'][i%2],0)
    for s in(3.6,5.0):
        for i in range(36):b.ball(-36+i*2.,.0,s+.12*sin(i),2.1,.06,.22,'6B4A30',0)
    # signpost
    for s in(-1,1):b.cyl(-6.2+s*.85,1.35,2.7,.13,2.9,.13,'7A4E30',WOOD)
    b.b(-6.2,2.25,2.76,2.3,1.42,.12,'B5763E',WOOD);b.put('@chi',-6.2,2.25,2.828,2.16,1.30,.004,'FFFFFF')
    # lake and flat horizon
    b.cyl(95,.03,-20,90,.05,160,'5E9CC0',.05)
    for i in range(70):
        a=r.uniform(0,2*pi);q=r.uniform(48,80);x,z=q*sin(a),q*cos(a)
        if x>40:continue
        b.b(x,1.6+hsh(i),z,3.+2*hsh(i+4),3.2+2*hsh(i),3.,['A8785A','8A8F9A','B89A70'][i%3],WOOD,yaw=a);b.b(x,3.6+2*hsh(i),z,3.4+2*hsh(i+4),.5,3.4,'6A4440',WOOD,yaw=a)
    # the slice of ground, kept apart
    o=DIO;b.b(o[0]-1.,1.0,o[2]-.5,6.4,2.,3.,'7A5438',0);b.b(o[0]-1.,1.96,o[2]-.5,6.44,.12,3.04,'97704C',0)
    for i in range(46):x=-4.1+6.2*hsh(i);y=.15+1.6*hsh(i+60);b.ball(o[0]+x,y,o[2]+1.0,.16+.24*hsh(i+8),.10+.12*hsh(i+9),.05,['5E3E28','9A7450','6A6A70'][i%3],0)
    for q in range(5):b.b(o[0]-1.,.35+q*.34,o[2]+1.002,6.38,.03,.01,'6A4630',0)
    b.b(o[0]+3.5,.25,o[2]-.5,2.6,.5,3.,'5E4632',0);b.b(o[0]+4.86,1.0,o[2]-.5,.16,2.,3.,'7A5438',0)
    return b.freeze(True)
def row(d,L,tilt=0.):
    """the whole row, L above where it started; tilt>0 is the accident: the left end goes up too fast"""
    for i in range(5):
        if tilt>0 and i<2:
            p=V(CX[1]+WID/2,BASE+L,0);R=rot(0,0,-.105*tilt);stamp(d,SH[i],p+R@V(CX[i]-p[0]-.10*tilt,0,0),R)
        else:stamp(d,SH[i],(CX[i],BASE+L,0))
def crack(d,T,L,k):
    x0=CX[1]+WID/2;P=[(x0+.30*(-1)**j*(.4+hsh(j)),BASE+L+.3+j*.95,FZ+.185) for j in range(12)];n=int(11*lim(k))
    for a,b_ in zip(P[:n],P[1:n+1]):rod(d,a,b_,.13,'1B0E14',0);rod(d,b_,V(*b_)+V(.45*(-1)**int(a[1]*3),.30,0),.05,'1B0E14',0)
def gable(d,T,t,op,L):
    """Dale's own front door"""
    with T.pose(-.62,BASE+L,FZ+.10,yaw=-1.85*op):
        T.b(.62,1.32,0,1.22,2.6,.09,'1E6E66',WOOD);T.b(.62,1.95,.05,.86,1.0,.03,'FFD98C',.7);T.b(.62,.62,.055,.84,.76,.03,'175850',WOOD);T.ball(1.10,1.18,.10,.11,.11,.11,GOLD,METAL)
        T.b(.62,1.95,.075,.66,.36,.02,'FFF6E0',0);T.put('@open',.62,1.95,.088,.62,.33,.003,'FFFFFF')
    d.b(0,1.32+BASE+L,FZ+.075,1.24,2.6,.02,'FFC86A',.9*max(op,.25))
def foundation(d,L,k):
    """new brick wall under the front, and the pit filled back in"""
    if k<=0:return
    h=(BASE-.33+L-PIT)*k;d.b(0,PIT+h/2,EDGE-.35,22.0,h,.5,'A8483A',WOOD)
    for j in range(int(h/.24)):
        for i in range(24):
            if (i*7+j*3)%5<2:d.b(-10.8+i*.94+.4*(j%2),PIT+.12+j*.24,EDGE-.09,.42,.15,.03,['C2604A','8E3A30','D07A5A'][(i+j)%3],WOOD)
    f=(-PIT)*min(1,k*1.25);d.b(0,PIT+f/2-.02,(EDGE+TR)/2+.05,22.6,f,TR-EDGE+.3,'7F5B3E',0)
# --------------------------------------------------- the slice: why pipes cannot go down here
def trough(d,a,b,w=.50):
    a,b=V(*a),V(*b);rod(d,a,b,w,'C8693C',WOOD,caps=False);n=V(0,0,.13);rod(d,a+n,b+n,w*.72,'2E1810',0,caps=False)
    for u in(0,.33,.66,1.):p=mix(a,b,u);v=unit(b-a);rod(d,p-v*.05,p+v*.05,w*1.16,'A84E2A',WOOD,caps=False);rod(d,p-v*.06+n*1.12,p+v*.06+n*1.12,w*.72,'2E1810',0,caps=False)
def slice_(d,T,C,t,E):
    """E: SL slope, DG dig, BK backflow, TOPP pipes land, ROAD new street, UP shop lift (times)"""
    o=DIO;X=lambda x,y,z=1.0:o+V(x,y,z);q=ramp(t,E['DG'],E['DG']+.55);s=ramp(t,E['SL'],E['SL']+.35);gone=ramp(t,E['TOPP']-.45,E['TOPP']-.1)
    wl=1.62+.03*sin(t*3);d.b(o[0]+3.5,(wl+.5)/2,o[2]-.5,2.58,wl-.5,2.98,'4E97C0',.10);d.b(o[0]+3.5,wl,o[2]-.5,2.56,.04,2.96,'8CC8E0',.25)
    for i in range(7):d.ball(o[0]+2.5+.34*i,wl+.02+.02*sin(t*4+i),o[2]+.95,.34,.07,.08,'D8F0FA',.3)
    flow=lambda a,b,t0,n,back=0.:[(lambda u:d.ball(*(mix(a,b,u)+V(0,-.03+.05*hsh(i),.33)),*(3*[.13+.08*hsh(i+2)]),['8FA03A','6E7F34','A8863A'][i%3],.15))(((t-t0)*.9+i/n)%1) for i in range(n) if t>t0]
    if gone<1:
        dy=-3*gone;a=X(-1.3,1.45-.10*q+dy);b=X(2.25,1.40-.55*s-.12*q+dy);trough(d,a,b)
        k=ramp(t,E['BK'],E['BK']+.6)
        if t>E['SL']+.1 and k<.05:flow(a,b,E['SL']+.1,13)
        if k>0 and gone<.05:
            e=mix(b,a,k);rod(d,b+V(0,0,.25),e+V(0,0,.25),.34,'4E97C0',.2);[d.ball(*(mix(b,e,hsh(i))+V(0,.1*sin(t*9+i),.40)),.10,.10,.08,'D8F0FA',.3) for i in range(9)]
        d.cyl(*X(-1.3,1.78+dy*.3,.9),.42,.5,.36,'C8693C',WOOD)
        g=ramp(t,E['BK']+.45,E['BK']+.6)*(1-ramp(t,E['TOPP']-.9,E['TOPP']-.5))
        if g>0:                                # the gush
            for i in range(34):u=(t*1.7+hsh(i))%1;v=3.4*hsh(i+5)-1.7;d.ball(*X(-1.3+v*u*.8,2.0+g*(1.7+2.2*hsh(i+13))*(u*2.-1.9*u*u),.9+.5*(hsh(i+8)-.5)*u),*(3*[.16+.14*hsh(i+2)]),['6E7F34','4E97C0','8FA03A'][i%3],.15)
    A,B=X(-1.35,2.86),X(2.45,2.36);n=4
    for i in range(n):                         # lengths of pipe drop in, one after another
        c=E['TOPP']+.10*i;u=lim((t-c+.28)/.28);
        if u>0:h=3.0*(1-u*u)+.10*max(0,spring(t-c,5,9))*(t>c);trough(d,mix(A,B,i/n)+V(0,h,0),mix(A,B,(i+1)/n)+V(0,h,0))
    if t>E['TOPP']+.45:flow(A,B,E['TOPP']+.45,16);[d.ball(*X(2.5+.10*sin(i*3),2.3-.66*((t*2+i/6)%1),1.25),.16,.20,.16,['8FA03A','6E7F34'][i%2],.15) for i in range(6)]
    for i in range(5):
        c=E['ROAD']+.09*i;u=lim((t-c+.26)/.26)
        if u>0:
            h=3.2*(1-u*u);x=o[0]-1.05+.74*i;d.b(x,(G0+G1-.16)/2+h,o[2]-.5,.74,G1-.16-G0,3.,['8A6446','7F5B3E'][i%2],0)
            for j in range(6):d.b(x,G1-.08+h,o[2]-1.75+j*.5,.70,.16,.46,['A8A49C','8E8C88','BDB8AC'][(i+j)%3],WOOD)
    # Dale's little shop
    up=ramp(t,E['UP'],E['UP']+.40)+.06*spring(t-E['UP']-.40,4,7)*(t>E['UP']+.4);y=G0+.06+(G1-G0)*up
    if up>.01:
        for x in(-3.9,-2.4):jack(d,T,o[0]+x,o[2]+.75,(t-E['UP'])*9*(t<E['UP']+.5),0,False,k=.42,floor=G0,top=max(y-.14,G0+.55))
        d.b(o[0]-3.0,(G0+y)/2-.05,o[2]-.8,2.0,y-G0,1.8,'A8483A',WOOD)
    with d.pose(o[0]-3.1,y,o[2]-.5):
        d.b(0,-.06,.05,2.3,.14,2.9,'7A5236',WOOD);d.b(0,1.45,-.15,2.0,2.9,2.3,WALL[2],WOOD);d.b(0,3.0,-.10,2.3,.28,2.6,CREAM,WOOD);d.b(0,2.45,1.03,1.8,.44,.10,'1E6E66',WOOD);d.put('@s2',0,2.45,1.085,1.66,.36,.003,'FFFFFF')
        window(d,0,1.25,1.02,1.15,1.15,CREAM,.8);d.b(1.02,1.1,.35,.06,2.1,1.0,'1E6E66',WOOD);d.b(1.35,-.06,.55,.72,.14,1.3,'7A5236',WOOD)
    return y

def ruler(d,T,L,tag):
    d.b(1.98,.0,-.14,.13,5.7,.10,'7A4E30',WOOD);d.put('@rule',2.03,1.25,-.07,.42,3.2,.004,'FFFFFF');d.b(2.03,1.25,-.10,.48,3.26,.05,'5A3A22',WOOD)
    y=BASE-.02+L;T.b(1.62,y,-.12,.34,.07,.07,RED,METAL);T.put('taper',1.84,y,-.05,.10,.16,.05,RED,METAL,az=-pi/2)
    if tag>.01:
        with T.pose(1.15,y+.42,.10,scale=tag,az=.05):T.b(0,0,0,1.02,.48,.06,RED,WOOD);T.put('@ft',0,0,.034,.98,.44,.003,'FFFFFF')
def stairs(d,x,L):
    n=9;H=BASE+L-.02
    for i in range(n):u=(i+.5)/n;d.b(x,H*(1-u)-.04,EDGE+.05+2.2*u,1.15,.10,.30,'C98A50',WOOD)
    for s in(-1,1):rod(d,(x+s*.56,H-.05,EDGE),(x+s*.56,.05,EDGE+2.3),.11,'9A6638',WOOD);rod(d,(x+s*.56,H+.85,EDGE+.1),(x+s*.56,.95,EDGE+2.3),.07,'9A6638',WOOD);[d.cyl(x+s*.56,H*(1-u)+.45,EDGE+.1+2.2*u,.06,.95,.06,'9A6638',WOOD) for u in(0,.5,1)]
def topper(b,x,y,z,az=0.,col='2B2230',k=1.):
    with b.pose(x,y,z,az=az,scale=k):b.cyl(0,.03,0,.92,.05,.86,col,CLOTH);b.cyl(0,.30,0,.60,.52,.58,col,CLOTH);b.cyl(0,.12,0,.62,.12,.60,RED,CLOTH)

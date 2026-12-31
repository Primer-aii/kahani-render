"""The New York Crystal Palace, rebuilt as a storybook rotunda, with Otis' hoist at its centre."""
from rig import *
from math import hypot
P0=9.0;SA=13.5/24*2*pi;SD=27.;BEAM=16.2;RX=1.56;PITCH=.17;NB=24;R1=13.
IRON='1D5A60';TEAL='2A8184';GOLD='E8A634';CREAM='F3E2BE';OAK='A5642F';DARK='2A2030'
def lampglobe(b,x,y,z,k=1.):
    b.ball(x,y,z,.42*k,.46*k,.42*k,'FFD98C',2.6);b.cyl(x,y-.27*k,z,.24*k,.10*k,.24*k,GOLD,METAL);b.cone(x,y+.30*k,z,.20*k,.2*k,.2*k,GOLD,METAL)
def barrel(b,x,y,z,k=1.,yaw=0):
    with b.pose(x,y,z,yaw=yaw,scale=k):
        b.ball(0,.36,0,.62,1.10,.62,'9A5A2A',WOOD);b.cyl(0,.36,0,.60,.62,.60,'9A5A2A',WOOD)
        for v in(.10,.36,.62):b.cyl(0,v,0,.625 if v!=.36 else .65,.055,.625 if v!=.36 else .65,'4B4A57',METAL)
        b.cyl(0,.70,0,.52,.04,.52,'B9793F',WOOD)
def crate(b,x,y,z,w,h,d,yaw=0,ax=0,az=0,col='B9783E',mark=False):
    with b.pose(x,y,z,yaw=yaw,ax=ax,az=az):
        b.b(0,h/2,0,w*.94,h*.94,d*.94,col,WOOD);e=.09*min(w,h)+.02
        for s in(-1,1):
            for u in(-1,1):b.b(s*(w-e)/2,h/2,u*(d-e)/2,e,h,e,dim(col,.78),WOOD);b.b(0,h/2+s*(h-e)/2,u*(d-e)/2,w,e,e,dim(col,.80),WOOD);b.b(u*(w-e)/2,h/2+s*(h-e)/2,0,e,e,d,dim(col,.80),WOOD)
        b.b(0,h/2,d*.47,hypot(w,h)*.82,e*.8,.03,dim(col,.85),WOOD,az=atan2(h,w))
        if mark:b.put('@frag',0,h*.5,d*.49+.03,w*.72,h*.32,.004,'FFFFFF')
from math import hypot
def mast(b,x,top,face,teeth=True):
    """guide post; face=+1/-1 is the direction the ratchet teeth point"""
    b.b(x,top/2,0,.26,top,.30,'8E4F26',WOOD)
    for y in np.arange(.3,top,2.4):b.b(x,y,0,.32,.14,.36,'34424E',METAL)
    if teeth:b.q(x+face*.145,top/2+.1,0,.035,top-.6,.17,'5A6472',METAL)
def teethrow(b,x,y0,y1,face):
    for i in range(int(y0/PITCH),int(y1/PITCH)):b.put('tooth',x+face*.21,(i+.5)*PITCH,0,.10,PITCH*.94,.17,'8C98A8',METAL,yaw=0 if face>0 else pi)
def static():
    b=Batch();r=np.random.default_rng(5)
    b.cyl(0,-.10,0,46,.20,46,'C98F6A',FLOOR);b.cyl(0,-.34,0,230,.20,230,'7A5E62',0)
    for rad,c in((3.55,'8E1F2B'),(3.42,'F0B040'),(3.34,'A6283A')):b.cyl(0,.004+(3.6-rad)*.03,0,rad*2,.012,rad*2,c,CLOTH)
    # hoist: masts, beams, braces, winch
    for s in(-1,1):
        mast(b,s*RX,BEAM+.4,-s);teethrow(b,s*RX,7.2,12.6,-s)
        for y in(0.6,):b.b(s*RX,y,.0,.5,1.2,.55,'34424E',METAL)
        for u in(-1,1):rod(b,(s*RX,3.2,u*.1),(s*(RX+1.15),0,u*1.0),.15,'7A4322',WOOD);rod(b,(s*RX,BEAM-.9,0),(s*(RX-.75),BEAM+.1,0),.13,'7A4322',WOOD)
    b.b(0,BEAM+.32,0,3.7,.34,.42,'8E4F26',WOOD);b.b(0,BEAM+.56,0,3.95,.10,.55,'34424E',METAL)
    for u in(-1,1):b.b(0,BEAM-.10,u*.13,.12,.5,.05,'34424E',METAL)
    b.put('fat',0,BEAM-.22,0,.62,.62,.34,GOLD,METAL);b.cyl(0,BEAM-.22,0,.14,.36,.14,'34424E',METAL,ax=pi/2)
    # Gus' catwalk
    b.b(-.55,12.02,-1.18,2.7,.12,1.05,'A8683A',WOOD)
    for i in range(9):b.b(-1.8+i*.31,12.09,-1.18,.28,.05,1.07,['B97845','AA6A39','C08150'][i%3],WOOD)
    for x in(-1.85,.75):
        rod(b,(x,12,-1.65),(x,13.0,-1.65),.07,IRON,METAL);b.ball(x,13.05,-1.65,.12,.12,.12,GOLD,METAL)
        rod(b,(x*.75,11.95,-.75),(s*0+(-RX if x<0 else RX),10.9,-.12),.09,'34424E',METAL)
    rod(b,(-1.85,12.95,-1.65),(.75,12.95,-1.65),.06,IRON,METAL);rod(b,(-1.85,12.5,-1.65),(.75,12.5,-1.65),.04,IRON,METAL)
    lampglobe(b,1.05,13.35,-1.55,.8);rod(b,(1.05,12,-1.55),(1.05,13.1,-1.55),.07,IRON,METAL)
    # rotunda
    for i in range(NB):
        a=i*2*pi/NB;ca,sa=cos(a),sin(a)
        with b.pose(sa*R1,0,ca*R1,yaw=a):       # local +z points outward
            w=2*pi*R1/NB
            for lv,(y0,h) in enumerate(((0,5),(5,5),(10,5))):
                b.cyl(0,y0+h/2,0,.34-.04*lv,h,.34-.04*lv,TEAL if lv%2==0 else IRON,METAL)
                for v,q in((.16,.56),(.36,.46),(h-.72,.50),(h-.52,.62)):b.cyl(0,y0+v,0,q-.05*lv,.16,q-.05*lv,GOLD if v<.3 or v>h-.6 else CREAM,METAL)
                # arch to next bay
                for j in range(8):
                    u0,u1=j/8,(j+1)/8;f=lambda u:(u*w,y0+h-.95+.75*sin(pi*u)**.6,0)
                    rod(b,f(u0),f(u1),.10,CREAM,METAL,caps=False)
                rod(b,(.1,y0+h-1.3,0),(.75,y0+h-.35,0),.07,TEAL,METAL);rod(b,(w-.1,y0+h-1.3,0),(w-.75,y0+h-.35,0),.07,TEAL,METAL)
                b.b(w/2,y0+h+.02,0,w*1.02,.34,.55,IRON,METAL);b.b(w/2,y0+h+.02,-.30,w*1.02,.12,.06,GOLD,METAL);b.b(w/2,y0+h+.12,1.8,w*1.18,.14,3.6,'8C5A3A',WOOD)
                if lv<2:     # gallery rail
                    b.b(w/2,y0+h+1.18,-.12,w*1.0,.09,.12,GOLD,METAL)
                    for j in range(9):b.cyl((j+.5)*w/9,y0+h+.68,-.12,.055,.95,.055,CREAM,METAL)
                    for j in range(2):
                        if i!=13 and hsh(i*5+j+lv*50)>.35:extra(b,900+i*4+j+lv*200,(j+.55)*w/2,.42,pi,0.,0.,0.,-.35,y0+h+.18)
            lampglobe(b,0,3.1,-.48);b.b(0,2.85,-.30,.07,.07,.42,GOLD,METAL)
            lampglobe(b,0,8.0,-.42,.85);b.b(0,7.78,-.26,.06,.06,.38,GOLD,METAL)
            if i%2==0:b.put('@banner',w/2,6.75,-.38,1.25,3.3,.12,'FFFFFF',0,yaw=pi)
            else:
                for j in range(5):     # swag
                    u0,u1=j/5,(j+1)/5;f=lambda u:(u*w,9.72-.95*sin(pi*u),-.36);rod(b,f(u0),f(u1),.20,'B02333' if j%2 else 'F0D9A8',CLOTH)
            # ground floor back wall with warm showcases
            b.b(w/2,2.4,3.6,w*1.3,4.9,.2,'5E2436',WOOD)
            b.b(w/2,2.35,3.46,w*.86,3.1,.08,'FFB24A' if i%3 else 'F58F43',1.05)
            for j in(-1,0,1):b.b(w/2+j*w*.28,2.35,3.38,.09,3.2,.08,'6A3520',WOOD)
            b.b(w/2,2.35,3.38,w*.9,.09,.08,'6A3520',WOOD);b.b(w/2,.5,3.0,w*.9,1.0,.8,'7B3E24',WOOD)
            k=i%4
            if k==0:b.cyl(w/2,1.6,2.9,.7,1.2,.7,'3C6E8A',METAL);b.ball(w/2,2.3,2.9,.75,.5,.75,GOLD,METAL)
            if k==1:b.put('fat',w/2,1.9,2.9,1.7,1.7,.5,'B5482F',METAL);b.cyl(w/2,1.9,2.9,.3,.4,.3,GOLD,METAL,ax=pi/2)
            if k==2:b.ball(w/2,1.7,2.9,.9,1.4,.9,'E9DCC4');b.ball(w/2,2.6,2.9,.55,.6,.55,'E9DCC4')
            if k==3:
                for j in(-1,0,1):b.cyl(w/2+j*.55,1.5,2.9,.34,.9+.3*(j==0),.34,'7C4A9A' if j else '3E8E6A',METAL)
            # window grid on upper floors: the city shows through
            for y0 in((5,10) if i!=13 else (10,)):
                for j in range(1,5):b.b(j*w/4,y0+2.6,3.5,.07,4.8,.07,IRON,METAL)
                for v in(1.1,2.3,3.5):b.b(w/2,y0+v,3.5,w*1.2,.07,.07,IRON,METAL)
            # dome ribs
            for j in range(8):
                f=lambda u:(0,15.2+9.5*sin(u*pi/2),-(1-cos(u*pi/2))*(R1-1.6));rod(b,f(j/8),f((j+1)/8),.22-.012*j,CREAM if i%2 else TEAL,METAL,caps=False)
    for u in(.18,.36,.54,.72,.88):       # dome hoops
        rr=R1-(1-cos(u*pi/2))*(R1-1.6);y=15.2+9.5*sin(u*pi/2)
        for i in range(NB*2):
            a,c=i*pi/NB,(i+1)*pi/NB;rod(b,(sin(a)*rr,y,cos(a)*rr),(sin(c)*rr,y,cos(c)*rr),.11,TEAL,METAL,caps=False)
    b.cyl(0,24.8,0,3.4,.4,3.4,GOLD,METAL)
    # low 1850s roofline outside
    for i in range(110):
        a=r.uniform(0,2*pi);d=r.uniform(30,62);h=r.uniform(4,9.5)
        if abs(a-SA)<.42 and d<40:continue
        b.b(sin(a)*d,h/2,cos(a)*d,r.uniform(4,7),h,r.uniform(4,7),['8A5A4E','74505C','9A6A52','5E4A66'][i%4],0,yaw=a)
        if i%2:b.cyl(sin(a)*d,h+.5,cos(a)*d,.8,1.4,.8,'5E3A44')
    # E. V. Haughwout style store on Broadway
    with b.pose(sin(SA)*SD,0,cos(SA)*SD,yaw=SA+pi):
        for x in(-1,1):
            b.b(x*3.6,8.5,-2.4,4.2,17,4.4,'D8C6A2',0)
            for fl in range(5):
                y=fl*3.4
                for j in(-1,0,1):
                    X=x*3.6+j*1.28;b.b(X,y+1.75,-.18,.86,2.1,.08,'FFB95A',1.35);b.cyl(X,y+2.8,-.20,.86,.10,.86,'FFB95A',1.3,ax=pi/2);b.b(X,y+1.75,-.12,.05,2.1,.05,'7A4A2C')
                    b.cyl(X-.64,y+1.75,.02,.20,2.9,.20,'F1E3C4')
                b.cyl(x*3.6+1.92,y+1.75,.02,.20,2.9,.20,'F1E3C4');b.b(x*3.6,y+3.35,.02,4.4,.28,.55,'BFA77E');b.b(x*3.6,y+.12,.02,4.3,.24,.42,'CDB78F')
            for z in(.12,-1.9):b.b(x*1.42,8.5,z,.16,17,.16,'2A8184',METAL)
        b.b(0,17.3,-1.8,12,.7,4.6,'BFA77E');b.b(0,17.0,.4,12.4,.25,.7,'EAD9B4');b.b(0,8.5,-2.6,2.9,17,.2,'4A2A3A')
        for fl in range(5):b.b(0,fl*3.4+.02,-1.0,2.7,.12,3.0,'8C5A3A',WOOD) if False else None
        for fl in range(5):b.b(0,fl*3.4+3.35,.25,2.8,.16,.2,GOLD,METAL)
        b.put('@broad',0,16.0,.52,5.4,1.35,.02,'FFFFFF')
    # freight around the ring
    for x,z,k in((2.55,-1.7,1.),(-2.6,-1.9,1.1),(-2.2,-2.9,.9)):barrel(b,x,.02,z,k)
    crate(b,2.75,.02,-2.9,1.1,.9,.9,.3,mark=True);crate(b,2.7,.92,-2.9,.7,.6,.6,-.2);crate(b,-3.6,.02,-2.6,1.,.8,.9,.2)
    # brass stanchions
    for i in range(20):
        a=i*pi/10+.1
        if -1.2<atan2(sin(a),cos(a))<-.55:continue
        b.cyl(3.45*sin(a),.5,3.45*cos(a),.07,1.,.07,GOLD,METAL);b.ball(3.45*sin(a),1.04,3.45*cos(a),.15,.15,.15,GOLD,METAL);b.cyl(3.45*sin(a),.03,3.45*cos(a),.32,.06,.32,GOLD,METAL)
    # second, ordinary hoist (no safety)
    with b.pose(6.1,0,-1.6,yaw=-.45):
        for s in(-1,1):b.b(s*1.05,6,0,.22,12,.26,'74503A',WOOD);rod(b,(s*1.05,2.4,0),(s*1.75,0,.0),.13,'5E3E2C',WOOD)
        b.b(0,11.9,0,2.6,.3,.36,'74503A',WOOD);b.put('fat',0,11.55,0,.5,.5,.3,'8C98A8',METAL)
    return b.freeze(True)
# Barnaby stands on a small crate at the front left
BX,BZ,BY=-2.75,2.35,.52
def cab(b,t,h):
    with b.pose(sin(SA)*SD,0,cos(SA)*SD,yaw=SA+pi):
        b.b(0,h-.08,-.9,2.5,.16,1.9,'8E4F26',WOOD);b.b(0,h+2.55,-.9,2.5,.16,1.9,'8E4F26',WOOD);b.b(0,h+1.25,-1.8,2.5,2.5,.08,'FFC76A',1.15)
        for s in(-1,1):b.b(s*1.2,h+1.25,.0,.10,2.6,.10,GOLD,METAL)
        b.b(0,h+.95,.02,2.4,.06,.06,GOLD,METAL);rod(b,(0,h+2.6,-.9),(0,17,-.9),.08,'D9B374')
        for i,x in((411,-.72),(420,.02),(433,.72)):extra(b,i,x,-.62+.1*(i%2),0.,t*1.6,-1.,.0,.05,h)
def skyline(b,g):
    """towers rising behind Broadway; g(i) is 0..1.1 growth for tower i"""
    r=np.random.default_rng(11)
    for i in range(64):
        a=SA+r.uniform(-1.0,1.0);d=r.uniform(38,82);h=r.uniform(16,44)*(1.15-.35*abs(a-SA));w=r.uniform(5,8.5);k=g(i)
        c=['6A5A86','7C5F78','54608C','8A6A78'][i%4]
        if k<=.01:continue
        H=h*k
        with b.pose(sin(a)*d,0,cos(a)*d,yaw=SA+pi):
            b.b(0,H/2,0,w,H,w,c,CITY);b.b(0,H*.5+H*.12,0,w*.72,H*1.24,w*.72,dim(c,1.08),CITY);b.b(0,H*1.24,0,w*.5,.8,w*.5,GOLD)
            if i%3==0:b.cone(0,H*1.24+3*k,0,w*.42,6*k,w*.42,GOLD,METAL)
CROWD=[]
def _crowd():
    i=0
    for r in(4.5,5.5,6.6,7.8,9.1):
        n=int(2*pi*r/1.02)
        for j in range(n):
            a=(j+.5*(int(r)%2)+.35*hsh(i+3))*2*pi/n;x,z=r*sin(a)+.2*hsh(i),r*cos(a)+.2*hsh(i*3);i+=1
            if hypot(x-6.1,z+1.6)<2.35 or hypot(x-BX,z-BZ)<1.35:continue
            # keep a lane for the camera in front of Barnaby and beside the crash
            if hypot(x+1.5,z-5.0)<1.7 or hypot(x-5.1,z-1.9)<1.9 or hypot(x-3.6,z-3.9)<1.25:continue
            CROWD.append((i,x,z,atan2(-x,-z)))
_crowd()
def crowd(b,t,eye,mood,arms,look):
    for i,x,z,y in CROWD:
        d=hypot(x-eye[0],z-eye[2])
        if d<.8:continue
        extra(b,i,x,z,y,t,mood,arms,look)
def platform(b,P,otis=None):
    """moving platform: deck at P. Returns nothing; uprights carry the crosshead."""
    with b.pose(0,P,0):
        b.b(0,-.13,0,2.42,.16,1.9,'6E3E22',WOOD)
        for i in range(8):b.b(-1.05+i*.30,-.03,0,.285,.06,1.94,['C98A50','B87842','D0935A','BC7D48'][i%4],WOOD)
        for u in(-1,1):b.b(0,-.10,u*.97,2.5,.20,.08,'34424E',METAL)
        for s in(-1,1):
            b.b(s*1.16,1.36,0,.15,2.80,.20,'A5642F',WOOD)
            for y in(.18,2.55):b.b(s*1.17,y,0,.22,.22,.28,'34424E',METAL)
            rod(b,(s*1.10,.95,0),(s*.98,.02,.78),.06,'34424E',METAL);rod(b,(s*1.10,.95,0),(s*.98,.02,-.78),.06,'34424E',METAL)
        b.b(0,2.76,0,2.56,.22,.30,'A5642F',WOOD);b.b(0,2.76,.165,2.2,.10,.02,GOLD,METAL)
HEAD=2.98            # spring seat height above the deck
def mechanism(b,P,bent,kick,hot=0.,hook_hot=0.,d_=None):
    d_=d_ or b
    """wagon spring + two pawls. bent=1: rope tension holds the bow up; kick 0..1: pawls out"""
    y0=P+HEAD;rise=.40*bent+.035
    half=1.02-.13*bent                              # ends draw in as the bow lifts
    sc=tuple(mix(color('7F9BC4'),color('FFC24A'),hot*.8))
    for l in range(5):                              # leaves, shortest on top
        L=half*(1-.17*l);N=26
        f=lambda u:(u*L,y0+.10+rise*(1-(u*L/half)**2)+.047*l,0)
        for j in range(N):
            a,c=f(-1+2*j/N),f(-1+2*(j+1)/N);m=(np.array(a)+c)/2;d=np.array(c)-a
            d_.q(*m,np.linalg.norm(d)+.016,.038,.20,dim(sc,1-.16*(l%2)),METAL,az=atan2(d[1],d[0]))
    yc=y0+.10+rise+.12
    b.b(0,yc,0,.16,.34,.25,'8A5A1E',METAL);b.b(0,yc,.13,.09,.09,.02,GOLD,METAL);b.put('ring',0,yc+.27,0,.30,.34,.55,GOLD,METAL)
    for s in(-1,1):                                 # clevis, link and hook
        ex=s*half;out=.215*kick
        b.ball(ex,y0+.12,0,.13,.13,.25,'34424E',METAL)
        px=s*(.90+out);R=rot(0 if s>0 else pi)
        rod(b,(ex,y0+.12,0),(px,y0+.02,0),.075,'34424E',METAL)
        b.b(s*1.00,y0-.055,0,.36,.05,.26,'34424E',METAL)
        hc=tuple(mix(color('D0452E'),color('FFB43A'),hook_hot))
        b.put('pawl',px,y0+.035,0,1.15,1.15,1.6,hc,METAL,R=R)
    return yc+.44
def rope(b,p,q,r=.075,sag=0.,n=None,col='D9B374',wob=0.,t=0.):
    """three-strand laid rope"""
    p=np.asarray(p,'d');q=np.asarray(q,'d');L=np.linalg.norm(q-p);n=n or max(2,int(L/.075));C=[]
    for i in range(n+1):
        u=i/n;C.append(p+(q-p)*u+V(wob*sin(u*9+t*20)*sin(pi*u),-sag*4*u*(1-u),wob*.6*cos(u*7+t*17)*sin(pi*u)))
    for s in range(3):
        f=lambda i:C[i]+V(cos(i*.75+s*2.0944),0,sin(i*.75+s*2.0944))*r*.30
        for i in range(n):rod(b,f(i),f(i+1),r*.66,dim(col,(1.08,.94,.80)[s]),0,caps=False)
def fray(b,p,dirn,open_,col='E8C78C'):
    for i in range(9):
        a=i*2.4;v=V(cos(a)*open_,dirn,sin(a)*open_);q=np.asarray(p)+unit(v)*(.10+.08*hsh(i));rod(b,p,q,.022,col,0,r2=.012)
def axe(b,hand,R):
    with b.pose(*hand,R=R):
        rod(b,(0,-.30,0),(0,.86,0),.062,'C58A4C',WOOD);b.ball(0,-.32,0,.09,.09,.09,'8A5426',WOOD);b.put('axehead',0,.78,0,1.15,1.15,1.15,'C9D4E2',METAL);b.cyl(0,.78,0,.10,.2,.10,'8E2B24',METAL)
def arrow(b,p,d,L,col='FFD03A',k=1.):
    p=np.asarray(p,'d');d=unit(d);rod(b,p,p+d*L*.6,.10*k,col,1.5);q=p+d*L*.8;h=V(0,0,1);x=unit(np.cross(d,h));b.put('cone',*q,.30*k,L*.45,.30*k,col,1.5,R=np.stack([x,d,np.cross(x,d)],1))

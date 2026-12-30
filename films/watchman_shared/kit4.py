"""props and people for parts 4 and 5"""
from kit3 import *
def cast4():
    P=cast3();P['mom']=Toon('mom',hair='ponytail',hair_col='#b5562a',top='sweater',top_col='#2f9e8f',trim='#f3e3c0',bottom='jeans',shoe='#e5383b',shoe_col='#a82a2c',lash=True);P['momb']=Toon('momb',hair='ponytail',hair_col='#b5562a',top='sweater',top_col='#2f9e8f',trim='#f3e3c0',bottom='jeans',shoe='#fff6ec',shoe_col='#e58fb1',lash=True)
    P['sales']=Toon('sales',size=1.0,hair='side',hair_col='#e0a54a',top='suit',top_col='#3fa9d8',inner='#ffffff',trim='#24407f',bottom='suit',bottom_col='#3fa9d8',shoe='#24407f');return P
def ANDH(k=0.,**q):
    """the whole city without electricity: no window, no lamp. k = 0..1 a little light left"""
    L=look('raat',**{'expo':1.62,'k1':0.,'mul':(.60,.64,.96),**q});L['kind']='andhera';L['em']=(.10+k,)*3;return L
def ANDHG(**q):
    """a room without electricity"""
    L=look('ghar_raat',**{'expo':1.60,'k1':.16,'mul':(.62,.66,1.0),**q});L['kind']='andhera';L['em']=(.10,)*3;return L
def tala(red=False,off=False):
    """CraneLock: smooth white plate with a round light and a small eye; back at the origin, looks toward -y"""
    T=Thing();c_='#8a8fa8' if off else '#ff3040' if red else '#38b6ff';e=0. if off else 1.8;T.box(0,-.03,-.19,.21,.06,.38,'#f4f7ff',bevel=.05);T.tube([(math.cos(a)*.066,-.066,.055+math.sin(a)*.066) for a in np.linspace(0,2*PI,28)],.014,c_,8,em=e) if True else None;T.cyl(0,-.062,.055,.045,.02,'#12182e',axis='y',n=24);T.ball(0,-.078,.055,.018,c_,sub=2,em=e);T.box(0,-.062,-.12,.11,.012,.022,c_,bevel=.004,em=e);T.box(0,-.062,-.075,.07,.012,.012,'#cfd6e2',bevel=.003);return T
def purana_tala(shards=False):
    """the old brass keyhole plate, looks toward -y"""
    T=Thing();T.box(0,-.015,-.14,.15,.03,.28,'#d9a441',bevel=.03);T.cyl(0,-.034,.02,.030,.012,'#1a1030',axis='y',n=20);T.box(0,-.036,-.055,.026,.012,.08,'#1a1030',bevel=.004);[T.ball(0,-.034,z,.013,'#8a6420',sub=2) for z in(.105,-.108)];return T
def plastic(L):
    T=Thing();[T.box(x,y,z,.07,.012,.10,'#f4f7ff',bevel=.004,rz=a) for x,y,z,a in L];return T.at() if L else None
class Pani:
    """flood water: a dark moving surface at height z over x0..x1, y0..y1"""
    def __init__(s,x0=-14,x1=14,y0=-7,y1=4.9,nx=46,ny=22,col='#28468a',crest='#a9c8f2'):s.a=(x0,x1,y0,y1,nx,ny);s.c=col;s.k=crest
    def at(s,t,z,amp=.035,flow=1.6):
        x0,x1,y0,y1,nx,ny=s.a;X=np.linspace(x0,x1,nx+1);Y=np.linspace(y0,y1,ny+1);h=lambda x,y:z+amp*(math.sin(x*1.9-t*flow*2.1+y*.7)+.6*math.sin(y*2.7+t*2.3+x*.6)+.4*math.sin((x+y)*3.3-t*3.1))
        T=Thing();G=[[(x,y,h(x,y)) for y in Y] for x in X]
        P=[G[i][j] for i in range(nx+1) for j in range(ny+1)];F=[]
        for i in range(nx):
            for j in range(ny):k=i*(ny+1)+j;F+=[[k,k+ny+1,k+ny+2],[k,k+ny+2,k+1]]
        T.add(P,F,s.c)
        r=np.random.default_rng(5)
        for i in range(190):
            x=(r.uniform(x0,x1)+t*flow-x0)%(x1-x0)+x0;y=r.uniform(y0,y1);w=r.uniform(.25,1.1);k=.5+.5*math.sin(t*3+i*1.7)
            if k<.25:continue
            z_=h(x,y)+.012;T.add([(x-w/2*k,y,z_),(x,y-.030,h(x,y)+.014),(x+w/2*k,y,z_),(x,y+.030,h(x,y)+.014)],[[0,1,2],[0,2,3]],s.k,em=.25)
        return T.at()
def toaster(up=0.):
    T=Thing();T.box(0,0,.02,.42,.26,.28,'#cfd6e2',bevel=.07);T.box(0,0,0,.44,.28,.05,'#33304a',bevel=.02);[T.box(0,q*.055,.295,.30,.035,.008,'#1a1030',bevel=0) for q in(-1,1)];T.box(.225,0,.16-.09*(1-up),.05,.05,.035,'#33304a',bevel=.01);[T.box(0,q*.055,.12+.24*up,.25,.028,.20,'#d99a52',bevel=.03) for q in(-1,1)];[T.ball(q*.055,-.128,.17,.018,'#33304a',sub=2) for q in(-1,1)];return T
def boot(col='#e5383b'):
    T=Thing();T.box(0,-.05,0,.13,.30,.05,'#a82a2c',bevel=.02);T.ball(0,-.13,.08,.085,col,sub=3,sq=(.85,1.2,.85));T.cyl(0,.04,.05,.080,.30,col,n=20,bevel=.02);T.cyl(0,.04,.33,.086,.03,'#a82a2c',n=20);return T
def chabi_daant():
    """a brass key with a bite mark in its round handle"""
    T=Thing();c_='#d9a566';T.tube([(math.cos(a)*.11,0,.11+math.sin(a)*.11) for a in np.linspace(1.35,2*PI+.35,24)],.034,c_,9);T.cyl(0,0,-.62,.024,.62,c_,n=14);[T.box(.055,0,-.62+z,w,.035,.045,c_,bevel=.006) for z,w in((0,.10),(.075,.07))];return T
def taraaq(t,p,n=26,v=2.6,seed=3,col=('#9fc4f0','#dff0ff','#6f9fe0')):
    """burst of water drops from p toward -y"""
    r=np.random.default_rng(seed);L=[]
    for i in range(n*3):
        a=(t*1.4+i/(n*3))%1.;th=r.uniform(-.75,.75);up=r.uniform(-.1,1.);q=v*r.uniform(.7,1.2);x=p[0]+math.sin(th)*q*a;y=p[1]-math.cos(th)*q*a;z=p[2]+up*1.3*a-2.6*a*a
        if z>.02:L.append(((x,y,z),(.05+.05*(i%3),)*3,(0,0,.3*i)))
    return tukde(L,col)
def phuwara(t,p,k=1.,n=11):
    """thick jets of water shooting out of a crack toward the camera"""
    T=Thing();r=np.random.default_rng(4);C_=('#7fb2ee','#a9cff7','#5f96dc','#dff0ff')
    for i in range(n):
        th=(i/(n-1)-.5)*1.9+.06*math.sin(t*9+i);up=.55+.55*math.sin(i*2.3)+.10*math.sin(t*13+i*1.7);v=(1.7+.5*math.sin(i*1.9))*k;P=[]
        for j in range(9):
            a=j/8*.85;z=p[2]+up*1.5*a*k-3.1*a*a;P.append((p[0]+math.sin(th)*v*a,p[1]-math.cos(th)*v*a,max(z,.03)))
        T.tube(P,.035+.030*(i%3)/2,C_[i%4],7,em=.12)
        for j in range(4):
            a=((t*1.7+i*.13+j*.25)%1.)*.9;z=p[2]+up*1.6*a*k-3.0*a*a;T.ball(p[0]+math.sin(th*1.1)*v*1.08*a,p[1]-math.cos(th*1.1)*v*1.08*a,max(z,.05),.030+.02*(j%2),C_[(i+j)%4],sub=1,em=.15)
    for i in range(16):T.ball(p[0]+math.sin(i*2.4)*1.3*(i/16)**.5*1.2,p[1]-1.1-.9*abs(math.cos(i*1.7)),.05+.05*abs(math.sin(t*11+i)),.10+.05*(i%3),'#dff0ff',sub=2,sq=(1.3,1.,.5),em=.1)
    return T.at()
def chhinte(t,p,k=1.,n=16,seed=2):
    """splash: round drops thrown up from p"""
    if t<0 or t>.75:return None
    T=Thing();r=np.random.default_rng(seed);C_=('#a9c8f2','#dff0ff','#7fb2ee')
    for i in range(n):
        a=r.uniform(0,6.28);v=r.uniform(.5,1.5)*k;z=p[2]+r.uniform(1.2,2.6)*k*t-4.9*t*t
        if z>p[2]-.02:T.ball(p[0]+math.cos(a)*v*t,p[1]+math.sin(a)*v*t*.6,z,r.uniform(.020,.05)*k**.5,C_[i%3],sub=1,em=.12)
    return T.at() if T.V else None
def sheesha(im,k=.10):
    """seen through a glass door: slanted shine and a dark frame"""
    H,W=im.shape[:2];f=W/1920;yy,xx=np.mgrid[0:H,0:W].astype('f4');u=(xx+yy*.55)/f;m=np.zeros((H,W),'f4')
    for a,w in((420,120),(600,40),(1480,190),(1720,46)):m+=np.clip(1-np.abs(u-a)/w,0,1)**.35
    q=im.astype('f4');q=q+(255-q)*(m*k)[...,None]*np.array([.75,.88,1.]);b=int(46*f);q=q.clip(0,255).astype(np.uint8)
    for a,c_ in((b,(30,40,86)),(max(2,b//5),(120,138,196))):cv2.rectangle(q,(0,0),(W-1,H-1),c_,a*2 if a==b else a) if a==b else cv2.rectangle(q,(b,b),(W-1-b,H-1-b),c_,a)
    return q
def crane_card(W=640,H=292):
    im=np.zeros((H,W,3),np.uint8);im[:]=(20,34,74);[cv2.circle(im,(W//2-190,H//2),int(q),c_,k,cv2.LINE_AA) for q,c_,k in((92,(56,182,255),14),(46,(56,182,255),-1),(20,(255,255,255),-1))];likho_(im,'CraneLock',W/2+95,H*.42,70);likho_(im,'NO KEY. NO FEAR.',W/2+95,H*.70,28,(111,216,255));return im
class Base4(Base3):
    def people(s):
        super().people();s.tb=tala();s.tr=tala(True);s.to=tala(off=True);s.pt=purana_tala();s.pani=Pani();s.kq=chabi_daant();s.boots=boot();return cast4()
    def gate(s,p,o=0.,col='#c8643c',nob=True):
        """like before; nob=False: a door leaf without the round handle (there is a keyhole plate instead)"""
        if nob:return super().gate(p,o,col)
        kk=col+'x'
        if kk not in s.gates:
            b0=Thing.ball
            try:Thing.ball=lambda *a,**q:None;s.gates[kk]=gate_door(col)
            finally:Thing.ball=b0
        return super().gate(p,o,kk)
    def lock(s,p,o=0.,red=False,k=1.,off=False):
        """lock on the leaf of the door at p (closed door), at the handle"""
        z=p[2] if len(p)>2 else 0.;return (s.tr if red else s.to if off else s.tb).at((p[0]-.36,p[1]-.10,z+1.00),k=k)
    def lp(s,p):z=p[2] if len(p)>2 else 0.;return np.array([p[0]-.36,p[1]-.18,z+1.055])
    def chamak(s,im,q,red=False,r=170,k=.9):x,y=s.px(q);return G(im,x,y,r,(1.,.12,.18) if red else (.15,.65,1.),k)

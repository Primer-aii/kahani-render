"""props and people for parts 3 to 5"""
from kit2 import *
BLUE='#2f4f9e'
def cast3():
    P=cast2();P['chiefp']=Toon('chiefp',size=1.02,hair='chhote',hair_col='#6b5a4a',top='shirt',top_col='#ff8fa3',pattern='dhari_khadi',pat_col='#ffffff',bottom='pyjama',bottom_col='#ff8fa3',mooch='chhoti',hat='cap',hat_col='#22366e',wide=1.18)
    P['cop1']=Toon('cop1',size=1.0,hair='chhote',hair_col='#2a1a3e',top='jacket',top_col=BLUE,inner='#cfe0ff',trim='#ffcf3a',bottom='suit',bottom_col='#22366e',hat='cap',hat_col='#22366e',badge='#ffcf3a')
    P['cop2']=Toon('cop2',size=1.04,hair='ponytail',hair_col='#7a3a14',top='jacket',top_col=BLUE,inner='#cfe0ff',trim='#ffcf3a',bottom='suit',bottom_col='#22366e',hat='cap',hat_col='#22366e',badge='#ffcf3a',lash=True)
    P['kid2c']=Toon('kid2c',size=.84,hair='bowl',hair_col='#7a3a14',top='coat',top_col='#a98a6a',trim='#6b4a30',inner='#ffffff',bottom='shorts',bottom_col='#2c3a86',wide=1.25)
    P['tylerp']=Toon('tylerp',size=.88,hair='spiky',hair_col='#f2c14e',top='shirt',top_col='#3f6fc4',pattern='rocket',pat_col='#ffffff',trim='#ffffff',bottom='pyjama',bottom_col='#3f6fc4',shoe='#ff8a2a',shoe_col='#d96a12');return P
def gaari(col='#ffffff',police=True):
    """a car, 3.3 m long along x, front toward -x, foot at the origin"""
    T=Thing();c2='#2f4f9e' if police else col;T.box(0,0,.30,3.3,1.45,.52,col,bevel=.14);T.box(.18,0,.78,1.85,1.26,.62,col,bevel=.20);T.box(.18,-.60,.88,1.55,.10,.42,'#8fc3e6',bevel=.05);T.box(.18,.60,.88,1.55,.10,.42,'#8fc3e6',bevel=.05);T.box(-.72,0,.88,.10,1.05,.40,'#8fc3e6',bevel=.04);T.box(1.08,0,.88,.10,1.05,.40,'#8fc3e6',bevel=.04);T.box(.18,-.655,.86,.08,.03,.46,col,bevel=.01)
    if police:T.box(.15,-.73,.42,1.9,.03,.26,c2,bevel=.01);T.box(.15,.73,.42,1.9,.03,.26,c2,bevel=.01);T.box(.18,0,1.38,.22,.92,.05,'#33304a',bevel=.015)
    [(T.cyl(a,b*.70,.30,.29,.18,'#33304a',axis='y',n=26,bevel=.03),T.cyl(a,b*.79,.30,.15,.03,'#cfd6e2',axis='y',n=20)) for a in(-1.02,1.02) for b in(-1,1)];[T.ball(-1.62,b*.48,.60,.12,'#fff1c9',sub=3,sq=(.5,1,1),em=.8) for b in(-1,1)];[T.box(1.63,b*.50,.55,.05,.22,.12,'#e5383b',bevel=.02,em=.4) for b in(-1,1)];T.box(-1.66,0,.34,.08,1.3,.12,'#8d98ad',bevel=.03);T.box(1.66,0,.34,.08,1.3,.12,'#8d98ad',bevel=.03);[T.box(q,-.735,.70,.16,.03,.035,'#33304a',bevel=.01) for q in(-.18,.66)];return T
def batti(t):
    """flashing lights on the roof of the police car"""
    a=int(t*5)%2;T=Thing();T.box(.18,-.26,1.43,.20,.36,.13,'#ff3b4e' if a else '#8a2a3a',bevel=.04,em=1.6 if a else .1);T.box(.18,.26,1.43,.20,.36,.13,'#5a4fae' if a else '#4f8dff',bevel=.04,em=.1 if a else 1.6);return T
def pahiya():
    """wheelchair, seat z=.40, faces -y, foot at the origin"""
    T=Thing();c_='#33405e';T.box(0,.02,.36,.52,.48,.06,'#8e5fc0','cloth',.02);T.box(0,.26,.42,.52,.06,.55,'#8e5fc0','cloth',.02)
    for q in(-1,1):T.tube([(q*.32,.12+.30*math.cos(a),.31+.30*math.sin(a)) for a in np.linspace(0,2*PI,26)],.024,c_,7);T.cyl(q*.32,.12,.31,.05,.04,'#cfd6e2',axis='x',n=14);[T.tube([(q*.32,.12,.31),(q*.32,.12+.30*math.cos(a),.31+.30*math.sin(a))],.007,'#cfd6e2',4) for a in np.arange(8)*PI/4];T.cyl(q*.24,-.36,.09,.09,.04,c_,axis='x',n=18);T.tube([(q*.27,.26,.95),(q*.27,.40,.97)],.022,c_,7);T.tube([(q*.28,.22,.62),(q*.28,-.22,.62),(q*.26,-.34,.20)],.018,'#cfd6e2',7);T.box(q*.13,-.44,.09,.20,.20,.025,c_,bevel=.008)
    return T
def cam3(lal=True):
    """security camera on an arm; the arm is fixed at the origin (wall behind at +y), looks toward -y"""
    T=Thing();T.cyl(0,-.02,0,.07,.04,'#cfd4e4',axis='y',n=18);T.tube([(0,0,0),(0,-.12,-.02),(0,-.16,-.10)],.022,'#cfd4e4',7);return T
def cam3s(lal=True):
    """its turning head, centre at the origin"""
    T=Thing();T.box(0,-.02,-.075,.17,.36,.15,'#ffffff',bevel=.04);T.box(0,-.05,.07,.20,.42,.025,'#cfd4e4',bevel=.01);T.cyl(0,-.215,0,.062,.05,'#33304a',axis='y',n=22);T.cyl(0,-.245,0,.040,.012,'#5fb4ff',axis='y',n=20,em=.5);T.ball(.055,-.205,-.05,.020,'#ff3b4e' if lal else '#6a2434',sub=2,em=2.2 if lal else .05);return T
def seerhi(h=2.0):
    T=Thing();c_='#e0a765';[T.box(q*.20,0,0,.055,.05,h,c_,'wood',.012) for q in(-1,1)];[T.box(0,0,.22+i*.26,.40,.04,.045,'#c98a4a','wood',.01) for i in range(int((h-.2)/.26))];return T
def shaadi_cake(k=4):
    """wedding cake, four floors, foot at the origin, 2.6 m high"""
    T=Thing();R=(.52,.42,.32,.22);z=0.;T.cyl(0,0,0,.60,.05,'#cfd6e2',n=30);z=.05
    for i in range(k):
        r=R[i];T.cyl(0,0,z,r,.52,'#fff6ec',n=34,bevel=.05);n=int(r*30);[T.ball(math.cos(a)*r,math.sin(a)*r,z+.50,.055,'#ff9fb8',sub=2) for a in np.linspace(0,2*PI,n,endpoint=False)];[T.ball(math.cos(a)*(r+.005),math.sin(a)*(r+.005),z+.24,.035,('#ff6f91','#ffd23a')[j%2],sub=2) for j,a in enumerate(np.linspace(0,2*PI,max(8,n//2),endpoint=False))];z+=.55
    T.lathe(-.07,0,z,[(.055,0),(.02,.14)],'#ffffff',n=12);T.ball(-.07,0,z+.17,.045,'#fdf8ff',sub=2);T.lathe(.06,0,z,[(.045,0),(.04,.13)],'#33304a',n=12);T.ball(.06,0,z+.17,.045,'#fdf8ff',sub=2);return T
def fon():
    """old desk telephone, foot at the origin, faces -y"""
    T=Thing();c_='#e5383b';T.box(0,0,0,.30,.26,.09,c_,bevel=.04);T.lathe(0,.02,.08,[(.12,0),(.07,.08)],c_,n=20);T.cyl(0,-.075,.085,.075,.02,'#fffdf4',n=22);[T.ball(.048*math.cos(a),-.075+.048*math.sin(a),.107,.010,'#33304a',sub=1) for a in np.arange(9)*.7];return T
def reciever():
    T=Thing();c_='#c22c30';T.tube([(-.14,0,0),(-.07,0,.035),(.07,0,.035),(.14,0,0)],.028,c_,8);[T.ball(q*.15,0,-.012,.050,c_,sub=3,sq=(1,1,.7)) for q in(-1,1)];return T
def chabi_cake(col='#ff9fb8'):
    """the key of the bakery: a little wedding cake as its handle"""
    T=Thing();[T.cyl(0,0,z,r,.09,c_,n=22,bevel=.012) for z,r,c_ in((0,.13,'#fff6ec'),(.09,.095,col),(.18,.06,'#fff6ec'))];T.ball(0,0,.29,.03,'#e5383b',sub=2);T.cyl(0,0,-.62,.022,.62,'#ffcf3a',n=14);[T.box(.055,0,-.62+z,w,.035,.045,'#ffcf3a',bevel=.006) for z,w in((0,.10),(.075,.07))];return T
def chabi_zang():
    """the first key: small, rusty"""
    T=Thing();c_='#a8603a';T.tube([(math.cos(a)*.10,0,.10+math.sin(a)*.10) for a in np.linspace(0,2*PI,22)],.026,c_,8);T.cyl(0,0,-.34,.022,.35,c_,n=12);[T.box(.05,0,-.34+z,w,.035,.045,c_,bevel=.004) for z,w in((0,.09),(.08,.05))];r=np.random.default_rng(3);[T.ball(r.uniform(-.02,.02),-.018,r.uniform(-.30,.0),.014,'#7a3f22',sub=1) for _ in range(7)];[T.ball(math.cos(a)*.10,-.02,.10+math.sin(a)*.10,.013,'#d08a50',sub=1) for a in(.6,2.,3.4,5.)];return T
def torchu(c,r):
    """tiny flashlight, a child's size, yellow"""
    c.save();c.scale(.62,.62);torch(c,r);c.restore()
def torch3(k=1.):
    """small yellow flashlight as an object, points toward +x"""
    T=Thing();T.cyl(0,0,0,.032*k,.20*k,'#ffc21a',axis='x',n=18,bevel=.006);T.cyl(.12*k,0,0,.050*k,.06*k,'#ff9f1c',axis='x',n=18);T.cyl(.155*k,0,0,.043*k,.012,'#fff6c9',axis='x',n=18,em=1.6);T.box(0,0,.030*k,.05*k,.022*k,.012*k,'#e5383b',bevel=.004);return T
def takhti(text,W=560,H=130,bg=(34,54,110),col=(255,255,255)):
    im=np.full((H,W,3),bg,np.uint8);cv2.rectangle(im,(5,5),(W-6,H-6),(255,207,58),6,cv2.LINE_AA);likho_(im,text,W/2,H/2,H*.46,col);return im
def din_card(n,W=420,H=420):
    """a leaf of the calendar"""
    im=np.full((H,W,3),(255,253,244),np.uint8);im[:100]=(214,40,60);likho_(im,'DAY',W/2,52,56);likho_(im,str(n),W/2,H*.62,190,(52,42,96),thick=26);cv2.rectangle(im,(0,0),(W-1,H-1),(52,42,96),10);return im
class Base3(Base2):
    def people(s):
        super().people();s.kc=chabi_cake();s.kz=chabi_zang();s.car=gaari();s.car2=gaari('#ffb84d',False);s.wc=pahiya();s.cb=cam3();s.ch=cam3s(True);s.ch0=cam3s(False);s.ldr=seerhi();s.cake=shaadi_cake();s.fone=fon();s.rcv=reciever();s.tch=torch3();s.deko=career();s.cork=cork();s._bt={};return cast3()
    def gari(s,p,h=0.,t=None,which=None):
        """police car at p; t = flashing lights"""
        o=[(which or s.car).at((p[0],p[1],p[2] if len(p)>2 else 0.),Rz(h))]
        if t is not None:
            k=int(t*5)%2
            if k not in s._bt:s._bt[k]=batti(k/5+.01)
            o.append(s._bt[k].at((p[0],p[1],p[2] if len(p)>2 else 0.),Rz(h)))
        return o
    def kam(s,p,yaw=0.,pitch=-.35,lal=True,wall=0.,k=1.):
        """security camera at wall point p; yaw turns its head"""
        return [s.cb.at(p,Rz(wall),k),(s.ch if lal else s.ch0).at((p[0]+.16*k*math.sin(wall),p[1]-.16*k*math.cos(wall),p[2]-.16*k),Rz(wall+yaw)@Rx(-pitch),k)]

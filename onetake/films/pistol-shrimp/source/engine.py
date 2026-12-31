"""All Safe - renderer. Extends the OneTake kit's ModernGL pipeline with smooth sculpted
meshes, ink outlines, material shading, depth of field and more practical lights.
Y up, metres, seconds. The camera comes from Blender (see render.py)."""
import collections, numpy as np, moderngl as gl
from math import sin,cos,pi,tan,sqrt,atan2,exp,floor
from functools import lru_cache
from contextlib import contextmanager
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw,ImageFilter
HERE=Path(__file__).resolve().parent
V=lambda *a:np.array(a,'d')
def unit(v):return np.asarray(v)/(np.linalg.norm(v)+1e-9)
def lim(f):return max(0.,min(1.,f))
def smooth(t):t=lim(t);return t*t*(3-2*t)
def ramp(t,a,b):return smooth((t-a)/(b-a))
def mix(a,b,t):return np.asarray(a,'d')*(1-t)+np.asarray(b,'d')*t
def bump(t,c,w):return exp(-((t-c)/w)**2)
def spring(t,f=3.2,d=5.):return 0. if t<0 else exp(-d*t)*cos(2*pi*f*t)
def hsh(i):
    x=sin(i*127.1+311.7)*43758.5453;return x-floor(x)
@lru_cache(4096)
def rot(ay=0,ax=0,az=0):
    a,b,c,d,e,f=cos(ay),sin(ay),cos(ax),sin(ax),cos(az),sin(az)
    return V((a*e+b*d*f,-a*f+b*d*e,b*c),(c*f,c*e,-d),(-b*e+a*d*f,b*f+a*d*e,a*c))
@lru_cache(None)
def color(h):
    return tuple(i/255 for i in bytes.fromhex(h)) if isinstance(h,str) else tuple(h)
def dim(h,k):
    c=color(h);return tuple(min(1.,x*k) for x in c)
WOOD,CLOTH,METAL,SKIN,FLOOR,CITY,STRIPE,RIND=-1.,-2.,-3.,-4.,-5.,-6.,-7.,-8.
class Batch:
    def __init__(self):
        self.data=collections.defaultdict(list);self.o=V(0,0,0);self.r=rot();self.s=1.
    @contextmanager
    def pose(self,x=0,y=0,z=0,yaw=0,ax=0,az=0,scale=1,R=None):
        a,b,c=self.o,self.r,self.s
        self.o=a+b@V(x*c,y*c,z*c);self.r=b@(rot(yaw,ax,az) if R is None else R);self.s=c*scale
        try:yield
        finally:self.o,self.r,self.s=a,b,c
    def world(self,x,y,z):return self.o+self.r@(V(x,y,z)*self.s)
    def put(self,k,x,y,z,w,h,d,col,m=0,yaw=0,ax=0,az=0,R=None):
        r,s=self.r,self.s;p=self.o+r@V(x*s,y*s,z*s)
        if R is not None:r=r@R
        elif yaw or ax or az:r=r@rot(yaw,ax,az)
        self.data[k].append((*p,w*s,h*s,d*s,*r[:,0],*r[:,1],*r[:,2],*color(col),m))
    def b(self,*a,**k):self.put('box',*a,**k)
    def q(self,*a,**k):self.put('cube',*a,**k)
    def ball(self,*a,**k):self.put('ball',*a,**k)
    def cyl(self,*a,**k):self.put('cyl',*a,**k)
    def cone(self,*a,**k):self.put('cone',*a,**k)
    def freeze(self,lod=False):
        L={'ball':'ballL','cyl':'cylL','torso':'torsoL'} if lod else {}
        return {L.get(k,k):np.asarray(v,'f') for k,v in self.data.items() if len(v)}
def rod(b,a,z,r,col,m=0,r2=None,caps=True):
    """Capsule between two points; tapered when r2 is given (diameters)."""
    a=np.asarray(a,'d');z=np.asarray(z,'d');v=z-a;L=np.linalg.norm(v)
    if L<1e-6:return
    y=v/L;h=V(0,0,1) if abs(y[2])<.9 else V(1,0,0);x=unit(np.cross(y,h));R=np.stack([x,y,np.cross(x,y)],1)
    b.put('cyl' if r2 is None else 'taper',*((a+z)/2),r,L,r,col,m,R=R)
    if caps:
        b.put('ball',*a,r,r,r,col,m)
        e=r if r2 is None else r*.62;b.put('ball',*z,e,e,e,col,m)
# ---------------------------------------------------------------- meshes
def ell(P,c,r):
    q=(P-np.array(c))/np.array(r);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,ra,rb=None):
    a=np.array(a);b=np.array(b);rb=ra if rb is None else rb
    t=np.clip(((P-a)@(b-a))/((b-a)@(b-a)),0,1)[...,None]
    return np.linalg.norm(P-a-t*(b-a),axis=-1)-(ra+(rb-ra)*t[...,0])
def lathe(P,prof):
    """Solid of revolution about y. prof: [(y,radius)...]"""
    r=np.linalg.norm(P[...,[0,2]],axis=-1);y=P[...,1];ys,rs=zip(*prof)
    d=r-np.interp(y,ys,rs);return np.maximum(np.maximum(d*.8,ys[0]-y),y-ys[-1])
SCULPT={}
def sculpt(name,lo,hi,n=54):
    def deco(f):SCULPT[name]=(f,np.array(lo,'d'),np.array(hi,'d'),n);return f
    return deco
@sculpt('torso',(-.36,-.05,-.30),(.36,.76,.30))
def _(P):   # pear-shaped coat body
    Q=P*np.array([1,1,1.22]);return lathe(Q,[(-.02,.285),(.03,.315),(.14,.305),(.34,.245),(.52,.20),(.64,.155),(.71,.09)])-.012
@sculpt('beard',(-.46,-.62,-.2),(.46,.2,.52),66)
def _(P):   # Otis: spade beard, wrapping the jaw
    d=ell(P,(0,-.19,.13),(.375,.25,.29));d=smin(d,cap(P,(0,-.28,.26),(0,-.50,.24),.17,.045),.09)
    for s in(-1,1):
        d=smin(d,cap(P,(s*.36,.05,.04),(s*.31,-.17,.12),.055,.09),.05);d=smin(d,cap(P,(s*.13,-.28,.26),(s*.075,-.46,.25),.09,.03),.04)
    d=d+.012*np.sin(P[...,0]*46+P[...,1]*6)
    face=np.minimum(ell(P,(0,.12,.42),(.31,.215,.30)),ell(P,(0,-.085,.44),(.165,.085,.2)))
    return np.maximum(d,-face)
@sculpt('hairO',(-.56,-.22,-.56),(.58,.64,.55),66)
def _(P):   # Otis: swept wave and forelock
    d=np.maximum(ell(P,(0,.02,-.05),(.462,.455,.44)),-(P[...,1]-.13-.62*P[...,2]))
    for i in range(6):
        a=-.33+i*.115;d=smin(d,cap(P,(a,.31-.25*max(0,a-.1),.20),(a+.10,.43-.45*max(0,a),-.04),.08,.085),.05)
    d=smin(d,cap(P,(-.12,.40,.20),(.16,.50,.27),.10,.075),.05);d=smin(d,cap(P,(.16,.50,.27),(.29,.41,.33),.07,.03),.03)
    d=smin(d,cap(P,(.29,.41,.33),(.22,.35,.37),.032,.018),.015)
    return d+.008*np.sin(P[...,0]*30+P[...,2]*24)
@sculpt('stacheB',(-.40,-.12,-.05),(.40,.2,.13),70)
def _(P):   # Barnaby: waxed curls
    d=np.full(P.shape[:-1],9.)
    pts=[(.0,-.01),(.09,.004),(.18,-.035),(.265,-.03),(.325,.03),(.325,.095),(.275,.115),(.25,.08)]
    rr=[.036,.045,.035,.027,.021,.018,.015,.012]
    for s in(-1,1):
        for (a,b),(c,e),r,q in zip(pts,pts[1:],rr,rr[1:]):d=smin(d,cap(P,(s*a,b,.05-.12*a),(s*c,e,.05-.12*c),r,q),.012)
    return d
@sculpt('tuft',(-.2,-.05,-.2),(.2,.3,.2),40)
def _(P):
    d=np.full(P.shape[:-1],9.)
    for a,h in((-.09,.15),(-.02,.23),(.06,.17)):d=np.minimum(d,cap(P,(a*.3,0,0),(a*1.5,h,.03),.026,.009))
    return d
SCULPT['torsoL']=(SCULPT['torso'][0],SCULPT['torso'][1],SCULPT['torso'][2],20)
def hat(P):
    d=lathe(P,[(.03,.292),(.12,.272),(.30,.268),(.46,.30),(.485,.305)])
    r=np.linalg.norm(P[...,[0,2]],axis=-1);curl=.05*(np.clip(np.abs(P[...,0])/.45,0,1))**2
    return smin(d,np.maximum(np.abs(P[...,1]-.03-curl)-.02,r-.45),.02)
@sculpt('tophat',(-.5,-.03,-.5),(.5,.54,.5),72)
def _(P):return hat(P)
@sculpt('bitten',(-.5,-.03,-.5),(.5,.54,.5),84)
def _(P):
    d=hat(P)
    r=np.linalg.norm(P[...,[0,2]],axis=-1);d=np.maximum(d,-np.maximum(r-.228,np.abs(P[...,1]-.20)-.235))
    for x,y,q in((-.30,.47,.11),(-.16,.52,.12),(-.01,.50,.13),(.13,.55,.10),(-.33,.31,.075)):
        w=np.hypot(P[...,0]-x,P[...,1]-y)-q-.008*np.cos(6*np.arctan2(P[...,1]-y,P[...,0]-x));d=np.maximum(d,-w)
    for x,z,q in((.40,.30,.10),(.27,.41,.09)):d=np.maximum(d,np.maximum(-(np.hypot(P[...,0]-x,P[...,2]-z)-q),-9))
    return d
@sculpt('flatcap',(-.5,-.08,-.5),(.5,.36,.64),62)
def _(P):
    d=np.maximum(ell(P,(0,.04,-.02),(.475,.25,.475)),-P[...,1]);d=smin(d,ell(P,(0,.10,.10),(.40,.17,.42)),.05)
    d=smin(d,np.maximum(ell(P,(0,-.005,.36),(.30,.045,.25)),-P[...,2]+.1),.02);return smin(d,ell(P,(0,.30,-.02),(.05,.035,.05)),.015)
@sculpt('hairG',(-.52,-.3,-.52),(.52,.3,.45),56)
def _(P):   # Gus: ginger mop under the cap
    d=np.maximum(ell(P,(0,0,-.05),(.455,.42,.43)),P[...,2]-.12)
    for i in range(9):
        a=pi*.02+i*pi*.96/8;d=smin(d,cap(P,(.40*cos(a),.02,-.40*sin(a)+.08),(.47*cos(a),-.2-.05*(i%2),-.43*sin(a)+.08),.075,.02),.03)
    for s in(-1,1):d=smin(d,cap(P,(s*.36,.16,.16),(s*.43,-.03,.17),.07,.02),.03)
    return d
@sculpt('fringe',(-.52,-.34,-.54),(.52,.2,.3),56)
def _(P):   # Barnaby: horseshoe of hair around a bald crown
    d=np.maximum.reduce([ell(P,(0,0,-.04),(.475,.45,.455)),P[...,2]-.06,P[...,1]-.10,-.26-P[...,1]])
    for i in range(7):
        a=pi*(.04+i*.92/6);d=smin(d,cap(P,(.43*cos(a),-.1,-.42*sin(a)),(.47*cos(a),-.27,-.46*sin(a)),.06,.02),.04)
    return d
@sculpt('hairD',(-.56,-.62,-.62),(.56,.70,.60),70)
def _(P):   # Dale: tall quiff in front, mullet behind
    d=np.maximum(ell(P,(0,.02,-.05),(.462,.455,.44)),-(P[...,1]-.15-.62*P[...,2]))
    for i in range(5):
        a=-.26+i*.13;d=smin(d,cap(P,(a,.40,.25),(a*.8,.60-.5*abs(a),.24),.09,.10),.05);d=smin(d,cap(P,(a*.8,.60-.5*abs(a),.24),(a*.7,.46,-.14),.10,.09),.05)
    d=smin(d,cap(P,(0,.58,.27),(.17,.50,.38),.07,.03),.04)
    for i in range(7):
        a=pi*(.10+i*.8/6);d=smin(d,cap(P,(.40*cos(a),-.05,-.40*sin(a)),(.42*cos(a),-.44-.07*(i%2),-.40*sin(a)-.05),.085,.028),.04)
    return d+.008*np.sin(P[...,0]*34+P[...,1]*8)
@sculpt('hairR',(-.74,-.66,-.76),(.74,.84,.56),78)
def _(P):   # Rosie: cloud of curls
    d=np.maximum(ell(P,(0,.04,-.08),(.50,.50,.47)),-(P[...,1]-.17-.55*P[...,2]))
    for i in range(46):
        h=i/45;y=.62-1.0*h;a=i*2.4;r=.53*np.sqrt(max(0.,1-((y-.05)/.62)**2));x=r*cos(a);z=-.08+r*sin(a)
        if z>.10 and y<.47:continue
        d=smin(d,ell(P,(x,y,z),(.155,.15,.155)),.02)
    return d
@sculpt('melon',(-.42,-.32,-.32),(.42,.32,.32),48)
def _(P):return ell(P,(0,0,0),(.38,.28,.28))
BK=5.2;BR=.042                      # ball path y=BK*x*x, ball radius
@sculpt('cup',(-.16,-.10,-.06),(.16,.09,.06),90)
def _(P):   # the cradle: exactly the shape a ball of radius BR sweeps
    x,y,z=P[...,0],P[...,1],P[...,2];d=np.full(x.shape,9.)
    for q in np.linspace(-.16,.16,50):d=np.minimum(d,np.sqrt((x-q)**2+(y-BK*q*q)**2+(z*.55)**2))
    top=BK*x*x;return np.maximum.reduce([np.where(y>top,.02,BR-d),-.085-y,np.abs(x)-.145,np.abs(z)-.050,y-.035])
@sculpt('ratchet',(-.20,-.20,-.03),(.20,.20,.03),120)
def _(P):   # sixteen saw teeth, steep face leading clockwise
    r=np.hypot(P[...,0],P[...,1]);f=(np.arctan2(P[...,1],P[...,0])/(2*pi/16))%1;o=.150+.036*(1-f)*np.clip(f/.06,0,1);return np.maximum((r-o)*.75,np.abs(P[...,2])-.020)
@sculpt('door',(-.29,-.26,-.03),(.29,.40,.03),90)
def _(P):
    x,y=P[...,0],P[...,1];q=np.maximum(np.abs(x)-.20,0);w=np.maximum(np.abs(y-.07)-.24,0);d=np.hypot(q,w)-.07;h=.088-np.hypot(x,y+.112);return np.maximum.reduce([d,h,np.abs(P[...,2])-.016])
@sculpt('palm',(-.50,-.36,-.26),(.96,.40,.26),110)
def _(P):   # big claw, fixed half: socket opens upward, groove runs to the tip
    d=ell(P,(-.02,-.02,0),(.44,.31,.235));d=smin(d,cap(P,(.20,-.10,0),(.62,-.07,0),.175,.115),.10);d=smin(d,cap(P,(.62,-.07,0),(.88,.07,0),.10,.028),.06)
    x,y,z=P[...,0],P[...,1],P[...,2];so=cap(P,(.42,-.07,0),(.42,.5,0),.088);gr=cap(P,(.42,.02,0),(1.1,.10,0),.036);cut=np.maximum.reduce([.13-x,.055+.9*np.maximum(0,.25-x)-y])
    return -smin(smin(-d,so,.02),smin(gr,cut,.01),.015)
@sculpt('dactyl',(-.12,-.26,-.18),(.82,.26,.18),96)
def _(P):   # moving half, hinge at the origin; the plug hangs under it
    d=smin(cap(P,(0,0,0),(.32,.085,0),.105,.112),cap(P,(.32,.085,0),(.58,.05,0),.112,.075),.05);d=smin(d,cap(P,(.58,.05,0),(.75,-.05,0),.07,.022),.04)
    return smin(d,cap(P,(.27,.02,0),(.27,-.165,0),.080,.070),.018)
@sculpt('cowboy',(-.62,-.12,-.62),(.62,.42,.62),84)
def _(P):
    x,y,z=P[...,0],P[...,1],P[...,2];r=np.hypot(x,z*1.05);brim=np.maximum(np.abs(y-.42*x*x-.0)*.8-.020,r-.55)
    cr=lathe(P,[(-.02,.30),(.10,.285),(.26,.235),(.34,.17)]);dent=ell(P,(0,.40,0),(.07,.13,.26));return smin(brim,np.maximum(cr,-dent),.03)
@sculpt('shell',(-.95,-.52,-.62),(.95,.56,.64),84)
def _(P):   # Carl's wide body
    d=ell(P,(0,0,0),(.86,.44,.54));
    for i in range(5):a=-.62+i*.31;d=smin(d,ell(P,(a,.36-.32*abs(a)**1.6,.20),(.12,.10,.10)),.05)
    for s_ in(-1,1):d=smin(d,cap(P,(s_*.70,.06,.10),(s_*.90,.20,.14),.10,.02),.05)
    return d
@sculpt('pincer',(-.36,-.34,-.24),(.80,.44,.24),84)
def _(P):
    d=ell(P,(0,0,0),(.33,.27,.20));d=smin(d,cap(P,(.18,-.09,0),(.50,-.12,0),.13,.08),.07);d=smin(d,cap(P,(.50,-.12,0),(.70,.03,0),.08,.02),.05)
    d=smin(d,cap(P,(.12,.12,0),(.40,.27,0),.13,.09),.07);return smin(d,cap(P,(.40,.27,0),(.69,.13,0),.09,.02),.05)
@sculpt('mitt',(-.12,-.13,-.12),(.17,.13,.12),40)
def _(P):
    d=ell(P,(0,0,0),(.082,.095,.075));d=smin(d,cap(P,(.045,-.01,.02),(.115,.045,.035),.034,.03),.02)
    for i in range(3):d=smin(d,cap(P,(-.045+i*.042,.045,.02),(-.05+i*.045,.085,.035),.03,.026),.012)
    return d
@sculpt('point',(-.12,-.13,-.12),(.17,.29,.12),44)
def _(P):
    d=ell(P,(0,0,0),(.082,.09,.075));d=smin(d,cap(P,(.045,-.01,.02),(.10,.03,.05),.034,.03),.02)
    return smin(d,cap(P,(-.02,.05,.02),(-.02,.235,.02),.034,.027),.02)
@sculpt('thumb',(-.12,-.13,-.12),(.17,.27,.12),44)
def _(P):
    d=ell(P,(0,0,0),(.09,.08,.08));d=smin(d,cap(P,(0,.05,0),(.015,.20,-.01),.04,.034),.02)
    for i in range(3):d=smin(d,cap(P,(-.05,-.045+i*.045,.05),(.05,-.045+i*.045,.075),.026,.026),.01)
    return d
@sculpt('shoe',(-.12,-.02,-.12),(.12,.16,.26),40)
def _(P):
    d=ell(P,(0,.045,.10),(.095,.075,.145));d=smin(d,ell(P,(0,.07,0),(.075,.085,.085)),.04);return np.maximum(d,.0-P[...,1])
@sculpt('axehead',(-.05,-.2,-.05),(.05,.2,.36),60)
def _(P):
    z=P[...,2];half=np.interp(z,[-.05,.08,.30],[.055,.055,.17]);thick=np.interp(z,[-.05,.05,.30],[.036,.034,.004])
    edge=.30-.9*P[...,1]**2
    return np.maximum.reduce([np.abs(P[...,1])-half,(np.abs(P[...,0])-thick),z-edge,-.05-z])
@sculpt('pawl',(-.05,-.17,-.07),(.27,.12,.07),60)
def _(P):   # cast iron hook, tip points +x
    d=cap(P*np.array([1,1,.8]),(0,0,0),(.13,.0,0),.05,.045);x,y=P[...,0],P[...,1]
    wedge=np.maximum.reduce([x-.25,-.10-y+0*x,(y+.0)-.055+(x-.12)*1.1,.10-x,np.abs(P[...,2])-.05])
    return smin(d,wedge,.02)
@lru_cache(None)
def mesh(k):
    """rows: x y z nx ny nz, unit bounding box, outward winding"""
    T=[]
    def grid(f,nu,nv,wrap=True):
        G=[[f(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)]
        for i in range(nu):
            for j in range(nv):
                a,b,c,d=G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]
                for t in((a,b,c),(a,c,d)):T.append(t)
    if k[0]=='@':
        rows=[]
        def pt(i,j):x=i/16-.5;y=j/10-.5;return (x,y,.5-4*x*x*.5-.0*y,0,0,1)
        for j in range(10):
            for i in range(16):
                a,b,c,d=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1);rows+=[a,b,c,a,c,d]
        return np.array(rows,'f')
    if k in('box','cube'):
        rows=[]
        for i in range(3):
            for s in(-1,1):
                n=np.eye(3)[i]*s;u=np.roll(n,1);v=np.roll(n,2)
                for a,b in[(1,1),(-1,1),(-1,-1),(1,1),(-1,-1),(1,-1)]:rows.append((*((n+u*a+v*b)*.5),*n))
                if k=='cube':continue
                for j in(-1,1):
                    for f,g in[(1,n),(-1,n),(-1,j*u),(1,n),(-1,j*u),(1,j*u)]:rows.append((*((n+j*u+f*v)*.5),*g))
        if k=='box':
            for i in(-1,1):
                for j in(-1,1):
                    for l in(-1,1):
                        for n in np.diag([i,j,l]):rows.append((i*.5,j*.5,l*.5,*n))
        A=np.array(rows,'d').reshape(-1,3,6)
    elif k in SCULPT:
        from skimage.measure import marching_cubes
        f,lo,hi,n=SCULPT[k];st=(hi-lo).max()/n;dims=np.ceil((hi-lo)/st).astype(int)+1
        ax=[lo[i]+st*np.arange(dims[i]) for i in range(3)];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1);D=f(P)
        D[0]=D[-1]=1;D[:,0]=D[:,-1]=1;D[:,:,0]=D[:,:,-1]=1
        v,fa,_,_=marching_cubes(D,0.,spacing=(st,)*3);v=v+lo;e=st*.6
        g=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],1);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
        A=np.concatenate([v[fa],g[fa]],2)
    else:
        if k[:3]=='lid':     # upper eyelid: ellipsoid cap above a cut plane, lid0 open .. lid12 shut
            c0=1-2*int(k[3:])/12;h0=np.arcsin(np.clip(c0,-.999,.999))
            def f(u,v):
                a=u*2*pi;h=h0+v*(pi/2-h0);p=(cos(a)*cos(h)*.5,sin(h)*.5,sin(a)*cos(h)*.5);return (*p,*(2*q for q in p))
            grid(f,24,10);r=cos(h0)/2;y=sin(h0)/2
            for i in range(24):
                a,b=i*pi/12,(i+1)*pi/12;T.append(((0,y,0,0,-1,0),(cos(a)*r,y,sin(a)*r,0,-1,0),(cos(b)*r,y,sin(b)*r,0,-1,0)))
        elif k in('ball','dome','ballL'):
            def f(u,v):
                a=u*2*pi;h=(v-.5)*pi if k!='dome' else v*pi/2;p=(cos(a)*cos(h)*.5,sin(h)*.5,sin(a)*cos(h)*.5);return (*p,*(2*q for q in p))
            grid(f,16 if k=='ballL' else 28,dict(ball=18,ballL=10,dome=9)[k])
            if k=='dome':
                for i in range(28):
                    a,b=i*pi/14,(i+1)*pi/14;T.append(((0,0,0,0,-1,0),(cos(a)/2,0,sin(a)/2,0,-1,0),(cos(b)/2,0,sin(b)/2,0,-1,0)))
        elif k in('cyl','cylL','cone','taper','hex'):
            n=6 if k=='hex' else 12 if k=='cylL' else 22;r1={'cone':.001,'taper':.31}.get(k,.5)
            for i in range(n):
                a,b=i*2*pi/n,(i+1)*2*pi/n;ny=(.5-r1)
                p=[(cos(a)*.5,-.5,sin(a)*.5),(cos(b)*.5,-.5,sin(b)*.5),(cos(b)*r1,.5,sin(b)*r1),(cos(a)*r1,.5,sin(a)*r1)]
                m=(a+b)/2;N=[(cos(q),ny,sin(q)) for q in((m,)*4 if k=='hex' else (a,b,b,a))]
                q=[(*x,*unit(y)) for x,y in zip(p,N)];T+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
                for y,r in((-.5,.5),(.5,r1)):
                    s=np.sign(y);T.append(((0,y,0,0,s,0),(cos(a)*r,y,sin(a)*r,0,s,0),(cos(b)*r,y,sin(b)*r,0,s,0)))
        elif k in('ring','fat','hoop'):
            R,r=(.45,.05) if k=='ring' else (.488,.012) if k=='hoop' else (.36,.14)
            grid(lambda u,v:((R+r*cos(v*2*pi))*cos(u*2*pi),(R+r*cos(v*2*pi))*sin(u*2*pi),r*sin(v*2*pi),cos(v*2*pi)*cos(u*2*pi),cos(v*2*pi)*sin(u*2*pi),sin(v*2*pi)),30 if k!='hoop' else 60,10)
        elif k=='tooth':   # saw tooth, ledge on top, juts toward +x
            pts=[(-.5,-.5),(.5,.5),(-.5,.5)]
            for i in range(3):
                a,b=pts[i],pts[(i+1)%3];n=(b[1]-a[1],-(b[0]-a[0]),0);q=[(*a,-.5,*n),(*b,-.5,*n),(*b,.5,*n),(*a,.5,*n)];T+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
            for z in(-.5,.5):T.append(tuple((*p,z,0,0,2*z) for p in pts))
        A=np.array(T,'d')
    fn=np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]);ok=np.linalg.norm(fn,axis=1)>1e-10;A=A[ok];fn=fn[ok]
    bad=(fn*A[:,:,3:].sum(1)).sum(1)<0;A[bad]=A[bad][:,[0,2,1]]
    return A.reshape(-1,6).astype('f')
# ---------------------------------------------------------------- shaders
vs=r'''#version 330
invariant gl_Position;
in vec3 in_p,in_n,ori,sz,X,Y,Z;in vec4 tint;
uniform mat4 vp,sunVP;uniform int bevel,hull;uniform float ink;uniform vec3 eye;
out vec3 wp,N,coord,lc;out vec4 cc;
void main(){
 mat3 R=mat3(X,Y,Z);float b=bevel==1?min(.03,.12*min(sz.x,min(sz.y,sz.z))):0.;
 vec3 s=sz-2.*b,off=vec3(0.);
 if(ink>0.){float w=min(.016,ink*distance(ori,eye));if(hull==1)off=normalize(in_n)*w;else s+=2.*w;}
 wp=ori+R*(in_p*s+b*in_n+off);
 N=normalize(R*(bevel==1?in_n:in_n/max(sz,vec3(1e-4))));cc=tint;coord=in_p;
 lc=(sunVP*vec4(wp,1.)).xyz*.5+.5;gl_Position=vp*vec4(wp,1.);
}'''
fs=r'''#version 330
in vec3 wp,N,coord,lc;in vec4 cc;
uniform sampler2D atlas;uniform int art;uniform float ink;
uniform float clock;uniform vec3 eye,key,amb,sun,fog;uniform vec3 LP[7],LC[7];uniform float mist;
uniform sampler2DShadow shadowTex;out vec4 px;
float h1(vec2 v){return fract(sin(dot(v,vec2(127.1,311.7)))*43758.5453);}
vec3 lamp(vec3 pos,vec3 col,vec3 n){vec3 l=pos-wp;float r2=dot(l,l)+.05;return col*(.22+.78*max(0.,dot(normalize(l),n)))/(1.+.38*r2);}
void main(){
 if(ink>0.){px=vec4(vec3(.055,.03,.05)+cc.rgb*.05,0.);return;}
 vec3 n=normalize(N),v=eye-wp;float dist=length(v);v/=dist;if(dot(n,v)<-.02)n=-n;
 float m=cc.w,glow=max(0.,m),ndl=dot(n,sun),nd=max(ndl,0.),shadow=1.;
 vec3 base=cc.rgb;float alphaGlow=0.;
#ifdef ART
 if(art>0){vec4 t=texture(atlas,vec2(coord.x+.5,.5-coord.y));if(t.a<.5)discard;base=t.rgb/max(t.a,.01)*cc.rgb;m=0.;glow=0.;}
#endif
 if(max(abs(lc.x-.5),abs(lc.y-.5))<.499&&lc.z<1.){
  vec3 c=lc-vec3(0,0,.0004+.0009*(1.-nd));vec2 e=vec2(.00065,0.);
  shadow=.25*(texture(shadowTex,c+e.xxy)+texture(shadowTex,c-e.xxy)+texture(shadowTex,c+e.xyy)+texture(shadowTex,c-e.xyy));}
 float spec=.05,gloss=22.;
 if(m<-.5&&m>-1.5){vec3 q=abs(n.y)>.7?wp.xzy:(abs(n.x)>.7?wp.zyx:wp);float g=sin(q.y*95.+3.*sin(q.x*2.3)+h1(floor(q.xy*vec2(.7,3.)))*6.);base*=1.+.05*g+.05*sin(q.y*23.+2.*sin(q.x*3.1));}
 if(m<-1.5&&m>-2.5)base*=1.+.03*sin(wp.x*190.)*sin(wp.y*170.);
 if(m<-2.5&&m>-3.5){spec=.55;gloss=34.;base*=.92+.16*smoothstep(-.4,1.,n.y);}
 if(m<-3.5&&m>-4.5){spec=.07;gloss=12.;}
 if(m<-4.5&&m>-5.5){float a=atan(wp.x,wp.z),r=length(wp.xz);vec2 t=vec2(a*24./6.2832,r*.9);vec2 f=fract(t);
  float ck=mod(floor(t.x)+floor(t.y),2.);base*=mix(.74,1.12,ck)*(.95+.1*h1(floor(t)));float gr=min(min(f.x,1.-f.x)*r*.26,min(f.y,1.-f.y)*1.1);base*=mix(.55,1.,smoothstep(.0,.045,gr));spec=.22;gloss=40.;}
 if(m<-7.5){float a=atan(coord.y,coord.z)*3.2+.5*sin(coord.x*22.);base=mix(base,vec3(.45,.72,.22),smoothstep(.25,.6,abs(fract(a)-.5)*2.));}
 else if(m<-6.5)base=mix(base,vec3(.93,.86,.74),step(.5,fract(coord.y*8.5+.1)));
 else if(m<-5.5){vec2 g=(abs(n.x)>.5?wp.zy:wp.xy)*vec2(1.15,.9);vec2 f=fract(g);float w=step(.24,f.x)*step(f.x,.76)*step(.2,f.y)*step(f.y,.8)*step(abs(n.y),.5);
  float on=step(.42,h1(floor(g)));alphaGlow=w*on;base=mix(base,mix(vec3(.15,.17,.3),vec3(1.,.72,.33),on),w);}
 vec3 L=amb*(.80+.20*n.y)+key*(smoothstep(-.12,.75,ndl))*(.12+.88*shadow);
 {vec2 q=wp.xz*.9+vec2(wp.y*.35);float c1=0.;vec2 w=q;for(int i=0;i<3;i++){w+=vec2(sin(w.y*1.7+clock*.9+float(i)),cos(w.x*1.5-clock*.7+float(i)*2.));c1+=.012/abs(sin(w.x+w.y*.6+float(i)));}L+=vec3(.40,.62,.52)*min(c1*3.2,1.1)*smoothstep(.0,.8,n.y)*(.25+.75*shadow);}
 for(int i=0;i<7;i++)L+=lamp(LP[i],LC[i],n);
 if(cc.w<-3.5&&cc.w>-4.5)L+=vec3(.16,.045,.02)*smoothstep(.55,.0,abs(ndl-.15));
 vec3 col=base*L;
 float fr=pow(1.-clamp(dot(n,v),0.,1.),3.);
 col+=smoothstep(.25,.95,fr)*vec3(.30,.15,.06)*max(0.,-n.x)+fr*(.05+max(n.y,0.)*.12)*vec3(.45,.85,1.);
 vec3 h=normalize(sun+v);col+=spec*key*pow(max(0.,dot(n,h)),gloss)*(.2+.8*shadow);
 if(spec>.3){vec3 h2=normalize(normalize(LP[1]-wp)+v);col+=.35*vec3(1.,.72,.4)*pow(max(0.,dot(n,h2)),28.);}
 col=mix(col,base*(1.+max(0.,glow-1.)*.45),clamp(glow,0.,1.));
 col=mix(col,base*1.15,alphaGlow*.9);
 col=mix(col,fog*(.75+.5*clamp(wp.y/22.,0.,1.)),1.-exp(-mist*max(0.,dist-2.)));
 float mx=max(col.r,max(col.g,col.b));if(mx>.72&&glow<.9){float nm=.72+.27*(1.-exp(-(mx-.72)/.62));vec3 k=col*nm/mx;col=mix(k,vec3(nm),clamp((mx-1.)*.16,0.,.3));}
 px=vec4(col,max(max(0.,glow-.83),alphaGlow*.25));
}'''
quadvs='''#version 330
out vec2 uv;void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}'''
skyfs='''#version 330
in vec2 uv;out vec4 px;uniform mat4 inv;uniform vec3 eye;uniform float t;
float h(vec2 v){vec3 p=fract(v.xyx*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float noise(vec2 v){vec2 f=fract(v),b=floor(v);f=f*f*(3.-2.*f);return mix(mix(h(b),h(b+vec2(1,0)),f.x),mix(h(b+vec2(0,1)),h(b+1.),f.x),f.y);}
void main(){vec4 w=inv*vec4(uv*2.-1.,1.,1.);vec3 d=normalize(w.xyz/w.w-eye);float e=clamp(d.y,-.1,1.);
 vec3 c=mix(vec3(.02,.20,.34),vec3(.05,.50,.60),smoothstep(-.1,.35,e));c=mix(c,vec3(.55,.95,.90),smoothstep(.35,1.,e));
 float a=atan(d.x,d.z);float r=noise(vec2(a*7.+t*.05,t*.12))*.6+noise(vec2(a*17.-t*.08,3.))*.4;c+=smoothstep(.45,.9,r)*vec3(.16,.34,.30)*smoothstep(-.02,.7,e);
 px=vec4(c*.92,0.);}'''
postfs=r'''#version 330
in vec2 uv;uniform sampler2D pic,caption,Zbuf;uniform vec2 csize;uniform float capy,flash,fade,focus,dof,motion,freeze;uniform mat4 shutter;out vec4 px;
float lz(float d){return .05/(1.000225-d);}
void main(){
 vec2 u=vec2(uv.x,1.-uv.y),p=1./vec2(textureSize(pic,0));
 vec3 c=textureLod(pic,u,0).rgb;vec3 l=vec3(.27,.59,.14);
 vec3 n=textureLod(pic,u+vec2(0,p.y),0).rgb,s=textureLod(pic,u-vec2(0,p.y),0).rgb,w=textureLod(pic,u-vec2(p.x,0),0).rgb,e=textureLod(pic,u+vec2(p.x,0),0).rgb;
 vec2 gd=vec2(dot(n-s,l),dot(w-e,l));
 if(length(gd)>.07){vec2 q=normalize(gd)*p*.6;c=mix(c,.5*(textureLod(pic,u+q,0).rgb+textureLod(pic,u-q,0).rgb),.7);}
 float fd=textureLod(Zbuf,u,0).r,z=lz(min(fd,.9999));
 if(fd<.99985){
  float occ=0.;vec2 ray=vec2(.75,.66);
  for(int i=0;i<10;i++){vec2 o=ray*vec2(1.778,1.)*(float(i)+2.)*.0042;float a=textureLod(Zbuf,u+o,0).r,r=textureLod(Zbuf,u-o,0).r;
   float dl=(fd-a)/(1.000225-a),dr=(fd-r)/(1.000225-r),ww=float(i+2)*.0045;
   occ+=max(0.,(dl/max(ww,abs(dl)))*(1.-smoothstep(.014,.115,abs(dl)))+(dr/max(ww,abs(dr)))*(1.-smoothstep(.014,.115,abs(dr))));ray=mat2(-.739,.674,-.674,-.739)*ray;}
  c*=1.-min(.42,.066*occ);
  float edge=0.;for(int i=0;i<8;i++){vec2 r=vec2(cos(float(i)*.7854),sin(float(i)*.7854));float z2=textureLod(Zbuf,u+r*vec2(.0016,.0009),0.).r;edge=max(edge,smoothstep(.03,.10,abs(z2-fd)/max(.00001,1.000225-fd)));}
  c=mix(c,vec3(.07,.045,.085),edge*.62*(1.-smoothstep(5.,16.,z)));
 }
 float coc=dof*smoothstep(1.55,5.,z/focus);
 if(coc>.02){vec3 a=vec3(0);float W=0.;for(int i=0;i<12;i++){float g=float(i)*2.4,r=sqrt((float(i)+.5)/12.);vec2 o=vec2(cos(g),sin(g)*.5625)*r*.0085*coc;float zz=lz(min(textureLod(Zbuf,u+o,0).r,.9999));float k=smoothstep(1.2,1.6,zz/focus)+.001;a+=k*textureLod(pic,u+o,1.6*coc).rgb;W+=k;}c=mix(c,a/W,min(1.,coc*1.6));}
 vec4 a=textureLod(pic,u,3.5),b=textureLod(pic,u,5.5);c+=a.rgb*a.a*.6+b.a*b.rgb*.9+max(a.rgb-.82,0.)*.2;
 if(motion>.001){vec4 q=shutter*vec4(u*2.-1.,fd*2.-1.,1.);vec2 sp=(u-(q.xy/max(.1,q.w)*.5+.5));sp=sp*min(1.,.20/max(.00001,length(sp)))*.27;
  float am=motion*smoothstep(.0008,.007,length(sp));if(am>.01){vec3 a2=vec3(0);float jt=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5;for(int i=-6;i<=6;i++)a2+=textureLod(pic,clamp(u+sp*(float(i)+jt)/6.,.001,.999),.4).rgb;c=mix(c,a2/13.,am*.92);}}
 vec2 vv=uv-.5;c*=1.05-.42*dot(vv,vv);
 c=mix(vec3(dot(l,c)),c,mix(1.12,.80,freeze));c=mix(c,c*vec3(.80,.97,1.18),freeze*.75);c*=1.-freeze*.9*dot(vv,vv);
 c=c*(1.+.10*c)/(1.+.10*c*c);c+=.012*(fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5);
 c=clamp(c*fade+flash*vec3(1.,.95,.85),0.,1.);
 if(csize.y>.001){vec2 tc=(uv-vec2(.5,capy))/csize+.5;if(max(abs(tc.x-.5),abs(tc.y-.5))<.499){vec4 wd=textureLod(caption,tc,log2(float(textureSize(caption,0).x)*p.x/csize.x));c=mix(c,wd.rgb,wd.a);}}
 px=vec4(c,1.);}'''
def writeM(p,k,m):
    if k in p:p[k].write(np.ascontiguousarray(np.asarray(m).T,'f').tobytes())
def setu(p,k,v):
    if k in p:p[k].value=v
def view(eye,at):
    z=unit(np.asarray(eye)-at);x=unit(np.cross((0.,1.,0.),z));y=np.cross(z,x);q=np.eye(4);q[:3,:3]=[x,y,z];q[:3,3]=-q[:3,:3]@eye;return q
class Engine:
    def __init__(s,width,art,height=None):
        s.W=width;s.H=height or width*16//9;s.ctx=c=gl.create_standalone_context(require=330,backend='egl')
        s.p=c.program(vertex_shader=vs,fragment_shader=fs);s.pa=c.program(vertex_shader=vs,fragment_shader=fs.replace('#version 330','#version 330\n#define ART'));s.sh=c.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
        s.sky=c.program(vertex_shader=quadvs,fragment_shader=skyfs);s.post=c.program(vertex_shader=quadvs,fragment_shader=postfs)
        s.skyva=c.vertex_array(s.sky,[]);s.postva=c.vertex_array(s.post,[]);s.art={}
        for k,im in art.items():
            im=im.convert('RGBA');a=np.asarray(im).astype('f');a[...,:3]*=a[...,3:]/255;z=c.texture(im.size,4,a.astype('u1').tobytes());z.build_mipmaps();z.repeat_x=z.repeat_y=False;s.art[k]=z
        s.geo={};s.va={}
        size=(s.W,s.H);s.pic=c.texture(size,4,dtype='f1');s.depth=c.depth_texture(size);s.depth.compare_func='';s.depth.repeat_x=s.depth.repeat_y=False;s.pic.repeat_x=s.pic.repeat_y=False
        s.scene=c.framebuffer([s.pic],s.depth);s.result=c.simple_framebuffer(size,components=4)
        s.shadow=c.depth_texture((2048,2048));s.shadow.repeat_x=s.shadow.repeat_y=False;s.sf=c.framebuffer(depth_attachment=s.shadow)
        [(setu(q,'atlas',4),setu(q,'shadowTex',1)) for q in(s.p,s.pa)];setu(s.post,'Zbuf',3);setu(s.post,'pic',0);setu(s.post,'caption',2);s.word=None;s.ctex=None;s.prev=None
    def bind(s,slot,data):
        out={}
        for k,a in data.items():
            if k not in s.geo:s.geo[k]=s.ctx.buffer(mesh(k))
            q=(slot,k);a=np.ascontiguousarray(a,'f')
            if q not in s.va or s.va[q][3]<a.nbytes:
                cap=max(a.nbytes*2,76*64);ib=s.ctx.buffer(reserve=cap,dynamic=True)
                s.va[q]=[ib]+[s.ctx.vertex_array(p,[(s.geo[k],'3f 3f','in_p','in_n'),(ib,'3f 3f 3f 3f 3f 4f /i','ori','sz','X','Y','Z','tint')],skip_errors=True) for p in((s.pa if k[0]=='@' else s.p),s.sh)]+[cap]
            s.va[q][0].write(a);out[k]=len(a)
        return out
    def title(s,w):
        if not w or s.word==w:return
        s.word=w;f=ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),96);x,y,r,b=f.getbbox(w);im=Image.new('RGBA',(r-x+88,b-y+88));d=ImageDraw.Draw(im)
        d.text((44-x,53-y),w,font=f,fill='black',stroke_width=14,stroke_fill='black');im=im.filter(ImageFilter.GaussianBlur(6));d=ImageDraw.Draw(im)
        d.text((44-x,42-y),w,font=f,fill='#FFFFFF',stroke_width=11,stroke_fill='#080808')
        if s.ctex:s.ctex.release()
        s.ctex=s.ctx.texture(im.size,4,im.tobytes());s.ctex.build_mipmaps()
    def render(s,fixed,dyn,toon,cam,st,t,word='',scale=0.):
        """fixed: dict uploaded once per object id. dyn: props. toon: inked objects."""
        c=s.ctx;p=s.p
        eye,at,fov=cam;eye=np.asarray(eye,'d');at=np.asarray(at,'d');f=1/tan(fov*pi/360);asp=s.H/s.W;b=st.get('bank',0.)
        B=np.eye(4);B[:3,:3]=rot(0,0,-b)
        vp=V((f*asp,0,0,0),(0,f,0,0),(0,0,-1.00045,-.10002),(0,0,-1,0))@B@view(eye,at)
        sun=unit(V(*st['sun']));rad=st['rad'];ce=np.asarray(st.get('center',at),'d');sm=np.diag([1/rad,1/rad,-1/60,1.]);sm[2,3]=-1;sv=sm@view(ce+sun*60,ce)
        def cull(data,M,persp):
            o={}
            for k,a in data.items():
                r=(np.linalg.norm(a[:,3:6],axis=1)*.5 if k not in SCULPT else a[:,3:6].max(1)*1.05)+.05;q=a[:,:3]@M[:3,:3].T+M[:3,3]
                if persp:
                    w=a[:,:3]@M[3,:3]+M[3,3];ok=(w>-r)&(abs(q[:,0])<w+r*nx)&(abs(q[:,1])<w+r*ny)
                else:ok=(abs(q[:,0])<1+r/rad)&(abs(q[:,1])<1+r/rad)
                if ok.any():
                    a=a[ok];o[k]=a[np.argsort(w[ok] if persp else q[ok,2])] if persp else a
            return o
        nx=sqrt((f*asp)**2+1);ny=sqrt(f*f+1)
        src=(('toon',toon),('dyn',dyn),('fixed',fixed));shg=[(g+'S',s.bind(g+'S',cull({k:a for k,a in q.items() if k[0]!='@'},sv,False))) for g,q in src];groups=[(g,s.bind(g,cull(q,vp,True))) for g,q in src]
        s.sf.use();s.sf.clear(depth=1);c.enable(gl.DEPTH_TEST);c.disable(gl.CULL_FACE);writeM(s.sh,'vp',sv);setu(s.sh,'ink',0.);c.polygon_offset=(1.,1.)
        for g,cn in shg:
            for k,m in cn.items():
                setu(s.sh,'bevel',int(k=='box'));s.va[g,k][2].render(instances=m)
        c.polygon_offset=(0,0);s.shadow.use(1);s.scene.use();s.scene.clear(depth=1);c.disable(gl.DEPTH_TEST)
        writeM(s.sky,'inv',np.linalg.inv(vp));setu(s.sky,'eye',tuple(eye));setu(s.sky,'t',t);s.skyva.render(vertices=3);c.enable(gl.DEPTH_TEST)
        for p in(s.p,s.pa):
            writeM(p,'vp',vp);writeM(p,'sunVP',sv);setu(p,'eye',tuple(eye));setu(p,'sun',tuple(sun))
            for k in('amb','key','mist','fog'):setu(p,k,st[k])
            setu(p,'clock',t)
            ls=(st['lamps']+[((0,0,0),(0,0,0))]*7)[:7];p['LP'].value=[tuple(map(float,q[0])) for q in ls];p['LC'].value=[tuple(map(float,q[1])) for q in ls]
        c.enable(gl.DEPTH_TEST);setu(s.sh,'ink',0.);writeM(s.sh,'vp',vp);writeM(s.sh,'sunVP',sv);setu(s.sh,'eye',tuple(eye))
        for g,cn in groups:
            for k,m in cn.items():
                if k[0]!='@':setu(s.sh,'bevel',int(k=='box'));s.va[g,k][2].render(instances=m)
        c.depth_func='<='
        for ink in(0.,st.get('ink',.0021)):
            setu(s.p,'ink',ink);setu(s.pa,'ink',0.)
            if ink:c.enable(gl.CULL_FACE);c.cull_face='front'
            for g,cn in groups:
                if ink and g!='toon':continue
                for k,m in cn.items():
                    if ink and (k[0]=='@' or k=='dome'):continue
                    p=s.pa if k[0]=='@' else s.p;setu(p,'art',1);setu(p,'bevel',int(k=='box' and not ink));setu(p,'hull',int(k in SCULPT))
                    if k[0]=='@':s.art[k].use(4)
                    s.va[g,k][1].render(instances=m)
        c.depth_func='<';c.disable(gl.CULL_FACE);s.result.use();c.disable(gl.DEPTH_TEST);s.pic.build_mipmaps(max_level=6);s.pic.use(0);s.depth.use(3);s.title(word);size=(0.,0.)
        if word:
            w,h=s.ctex.size;sc=min(1.,980/w)*scale;size=(w/1080*sc,h/1920*sc);s.ctex.use(2)
        q=s.post
        for k,v in dict(csize=size,capy=st.get('capy',.71),flash=st.get('flash',0.),fade=st.get('fade',1.),focus=float(np.linalg.norm(at-eye)),dof=st.get('dof',.8),motion=st.get('motion',1.),freeze=st.get('freeze',0.)).items():setu(q,k,v)
        writeM(q,'shutter',(vp if s.prev is None else s.prev)@np.linalg.inv(vp));s.prev=vp;s.postva.render(vertices=3)
        return s.result.read(components=4)

"""props and people for part 5"""
from kit4 import *
from engine.render import project
import copy as _copy
def odha(T,col):
    """the same person with a warm blanket around the shoulders"""
    q=_copy.copy(T);q.acc=tuple(T.acc)+('kambal',);q.kcol=col;return q
def cast5():
    P=cast4();old=dict(size=1.04,hair='side',hair_col='#5a3524',bottom='suit',bottom_col='#4d5f78',mooch='badi',mooch_col='#5a3524',shoe='#5f3d22',wide=1.05)
    P['dadn']=Toon('dadn',top='coat',top_col='#9a6b3f',trim='#5f3d22',inner='#f3e3c0',**old);P['dadc']=Toon('dadc',top='sweater',top_col='#f3e3c0',trim='#c9b48c',hat='hat',hat_col='#5f3d22',**old)
    P['novakg']=Toon('novakg',size=.95,hair='ganja',hair_col='#cfcade',age='boodha',top='tshirt',top_col='#eef1f7',trim='#9fb4d0',bottom='pyjama',bottom_col='#9fb4d0',mooch='badi',mooch_col='#cfcade',glasses='#ff7a1f')
    P['rose2']=Toon('rose2',size=.88,hair='juda',hair_col='#d9d2ea',age='boodha',top='shirt',top_col='#8fe0b8',bottom='skirt',bottom_col='#4d6f8a',lash=True);P['bell2']=Toon('bell2',size=.90,hair='bowl',hair_col='#c3b2d2',age='boodha',top='shirt',top_col='#ffd9a0',acc=('apron',),bottom='skirt',bottom_col='#8a5a3c',lash=True);P['amma']=Toon('amma',hair='lambe',hair_col='#1f1a33',top='tshirt',top_col='#57b5a0',bottom='pyjama',bottom_col='#e58fb1',lash=True);P['cranec']=Toon('cranec',size=1.08,hair='side',hair_col='#1f1a33',top='coat',top_col='#9a6b3f',trim='#5f3d22',inner='#ffffff',bottom='suit',bottom_col='#2b3350',shoe='#1f1a33')
    P['momp']=Toon('momp',size=1.,hair='ponytail',hair_col='#b5562a',top='coat',top_col='#2f9e8f',trim='#f3e3c0',inner='#f3e3c0',bottom='jeans',lash=True,wide=1.38);P['momp2']=Toon('momp2',size=1.,hair='ponytail',hair_col='#b5562a',top='sweater',top_col='#2f9e8f',trim='#f3e3c0',bottom='jeans',lash=True,wide=1.1)
    P['tyler6']=Toon('tyler6',size=.62,hair='spiky',hair_col='#f2c14e',top='jersey',top_col='#e5383b',trim='#ffffff',bottom='shorts',bottom_col='#33304a')
    for n,b,c_ in(('leomk','leom','#3f8fae'),('mayak','maya','#e5a53c'),('tylerk','tylerp','#c8643c'),('novakk','novak','#7a5bb0'),('fisherk','fisher','#57936b'),('mum2k','mum2','#3f6fc4'),('teacherk','teacher','#8a6bc0'),('momk','mom','#d9704a')):P[n]=odha(P[b],c_)
    return P
def mombatti(c,r):
    """a burning candle in the hand"""
    ink=(.135,.02,.40);c.set_line_join(1);c.rectangle(.6*r,-.42*r,3.0*r,.84*r);c.set_source_rgb(1.,.97,.90);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.18*r);c.stroke();c.move_to(3.7*r,0);c.curve_to(4.2*r,-.75*r,4.9*r,-.45*r,5.9*r,0);c.curve_to(4.9*r,.45*r,4.2*r,.75*r,3.7*r,0);c.set_source_rgb(1.,.72,.12);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.14*r);c.stroke();c.arc(4.4*r,0,.28*r,0,7);c.set_source_rgb(1,1,.8);c.fill()
def topi3():
    """dad's hat as an object, brim at the origin"""
    T=Thing();c_='#5f3d22';T.cyl(0,0,0,.30,.025,c_,n=40,bevel=.01);T.cyl(0,0,.02,.185,.17,c_,n=36,r2=.165,bevel=.03);T.cyl(0,0,.025,.190,.045,'#3f2716',n=36);return T
def chadar_rassi(n=5,L=.62):
    """bedsheets knotted into a rope, top at the origin, hangs down"""
    T=Thing();C_=('#fff6ec','#ff9fb8','#8fc3e6','#ffe08a','#bfe6b0')
    for i in range(n):z=-i*L;T.tube([(0,0,z),(.03*(-1)**i,-.02,z-L*.5),(0,0,z-L)],.070,C_[i%5],10,'cloth');T.ball(0,0,z-L,.095,C_[(i+1)%5],sub=3,sq=(1,1,.8))
    return T
def kot():
    """dad's coat, held up by the shoulders; the origin is the middle of the collar"""
    T=Thing();c_='#9a6b3f';d_='#5f3d22'
    for i in range(6):w=.50+.035*i;T.box(0,0,-.16-.14*i,w,.10,.16,c_,'cloth',.03)
    T.box(0,-.055,-.86,.12,.015,.84,'#f3e3c0','cloth',.004);[T.tube([(q*.24,0,-.06),(q*.36,-.02,-.30),(q*.38,-.03,-.56)],.085,c_,10,'cloth') for q in(-1,1)];[T.tube([(q*.38,-.03,-.52),(q*.38,-.03,-.60)],.092,d_,10,'cloth') for q in(-1,1)];[T.box(q*.10,-.07,-.20,.13,.04,.20,d_,'cloth',.015,ry=q*.35) for q in(-1,1)];return T
def lehar(v,y0=4.3):
    """the water that rushes out of the door: a low wide wave with a white edge, v = seconds since the door opened"""
    T=Thing();f=3.6*(1-math.exp(-1.5*v));h=math.exp(-.38*v);C_=('#4a86dc','#5f9be8','#7db4f2');n=9
    for j in range(n):
        u=j/(n-1);y=y0-f*u;w=.52+1.15*f*u*.55;z=h*(1.05*(1-u)+.38*u)+.06*S_(v*9+j*1.3);T.ball(.06*S_(j*2.1+v*5),y,.18,1.,C_[j%3],sub=4,sq=(w,.34+.12*f*u,max(z,.12)),rough=.03)
    r=np.random.default_rng(3);w=.52+1.15*f*.55
    for i in range(34):a=PI+PI*i/33;T.ball(math.cos(a)*w*1.02+r.uniform(-.05,.05),y0-f+math.sin(a)*.42*(1+.3*f)+.05*S_(v*11+i),.30+.26*h*abs(S_(i*1.7+v*7)),r.uniform(.05,.11)*(.5+.5*h),'#e4f0ff',sub=2)
    return T.at()
class Base5(Base4):
    def people(s):
        super().people();s.kot=kot();s.topi=topi3();s.rassi=chadar_rassi();return cast5()
    def shehr(s,back=False):
        """places of the lights in the city's windows (seen from the tower toward +y; back: toward -y)"""
        k='_sh%d'%back
        if not hasattr(s,k):
            r=np.random.default_rng(12);L=[]
            for gy in range(1,7):
                for gx in range(-6,7):
                    y=gy*9.4*(-1 if back else 1);g2=-gy if back else gy;x=gx*8.6+(g2%2)*1.8
                    if not 9<math.hypot(x,y)<58:continue
                    for f in range(2 if math.hypot(x,y)<34 else 3):
                        for j in range(3):L.append((x+(j-1)*1.9+r.uniform(-.2,.2),y+(.22 if back else -.22),1.5+f*(2.75 if math.hypot(x,y)<34 else 2.3)+r.uniform(-.1,.2)))
            r.shuffle(L);setattr(s,k,[tuple(q) for q in L])
        return getattr(s,k)
    def _contact(s,im,C,act,dep,L):
        s.dep=dep;return super()._contact(im,C,act,dep,L)
    def batiyan(s,im,k,pulse=1.,big=1.,al=None):
        """k = 0..1 share of the city that is shining, pulse = how bright now (al: every window its own beat, seconds)"""
        L=s.shehr()+s.shehr(True);r=np.random.default_rng(4);U=r.random(len(L));H,W=im.shape[:2];f=W/1920;q=im.astype('f4')/255;D=s.dep
        if pulse<=.02 or k<=0:return im
        for i,p in enumerate(L):
            if U[i]>k:continue
            x,y,z=project(s.C,p)
            if z<2 or not(-40<x<W+40 and -40<y<H+40):continue
            xi,yi=int(min(max(x,0),W-1)),int(min(max(y,0),H-1))
            if D is not None and D.shape[:2]==(H,W) and 1/max(D[yi,xi],1e-4)<z-1.6:continue
            pu=pulse if al is None else pulse*(.35+.65*max(0.,math.sin(al*5+U[i]*40)))
            r_=min(max(1900/z,16),110)*f*big;x0,x1,y0,y1=int(max(0,x-r_)),int(min(W,x+r_+1)),int(max(0,y-r_)),int(min(H,y+r_+1))
            if x1-x0<2 or y1-y0<2:continue
            yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r_;g=(np.clip(1-d,0,1)**2.4+1.4*np.clip(1-d*3.4,0,1))*pu;c_=((1.,.86,.52),(1.,.93,.75),(.85,.95,1.))[i%3];q[y0:y1,x0:x1]=1-(1-q[y0:y1,x0:x1])*(1-np.clip(g[...,None]*np.array(c_,'f4'),0,1))
        return (q*255).clip(0,255).astype(np.uint8)
def dhadkan(t,T0,L=.38,rest=0.):
    """1 at every moment in T0, dying away; rest = light between the flashes"""
    return max([rest]+[1-(1-rest)*(t-a)/L for a in T0 if 0<=t-a<L])

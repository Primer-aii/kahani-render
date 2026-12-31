import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('pizza_shared','watchman_shared')]
from pz import *
import pscript
at,wt,_L=setup_p(_D);LINES=pscript.lines(2);NAAM='pizza-2'
PLANTS={};NIYAM=dict(shot=(1.,3.2),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
SH=[('a1',0.),('a2',wt('n1','dough',1,-.10)),('b1',at('g1',-.12)),('c1',at('n2',-.12)),('c2',wt('n2','you',2,-.12)),('c3',wt('n2','you',3,-.15)),('c4',wt('n2','you',4,-.15)),('c5',wt('n2','you',5,-.12)),('d1',at('pilot',-.20)),('d2',wt('pilot','we',1,-.12)),
 ('e1',at('n3',-.15)),('e1b',wt('n3','right',1,-.12)),('e2',wt('n3','by',1,-.15)),('e3',wt('n3','a',1,-.12)),('e4',wt('n3','a',2,-.12)),('f1',at('n4',-.12)),('g1_',at('n5',-.20)),('g2_',wt('n5','and',1,-.12)),('g3_',wt('n5',"you're",2,-.12)),('g4_',wt('n5','this',1,-.12)),
 ('h1',at('n6',-.15)),('h2',wt('n6','the',2,-.15)),('h3',wt('n6','and',1,-.12)),('i1',at('k1',-.12)),('i2',wt('k1',"it's",1,-.12)),('j1',at('n7',-.15)),('j2',wt('n7','they',1,-.12)),('j3',wt('n7',"he's",1,-.12)),('j4',wt('n7','he',1,-.12)),
 ('k1_',at('r1',-.12)),('k2_',at('n8',-.12)),('k2b',wt('n8',"she's",1,-.12)),('k3_',at('k2',-.12)),('k4_',at('r2',-.12)),('k5_',at('k3',-.12)),('k5b',wt('k3','i',2,-.10)),('k6_',at('r3',-.12)),('l1',at('n9',-.15)),('l2',wt('n9',"it's",1,-.12)),
 ('m1',at('n10',-.15)),('m2',wt('n10','she',1,-.12)),('m3',wt('n10','she',2,-.12)),('m4',at('r4',-.12)),('m5',at('k4',-.12)),('o1',at('n11',-.15)),('o2',wt('n11','a',1,-.12)),('o2b',wt('n11','mister',1,-.12)),('o3',wt('n11','he',1,-.12)),
 ('p1',at('d1',-.12)),('p2',wt('d1','starting',1,-.12)),('p3',at('g2',-.12)),('q1',at('n12',-.12)),('q1b',wt('n12','you',1,-.12)),('q2',at('n13',-.20)),('q3',wt('n13','it',2,-.15)),('q4',wt('n13','and',1,-.12)),('r1',at('n14',-.15)),('r2',wt('n14',"there's",1,-.12)),('r3',wt('n14','grandpa',1,-.12)),('s1',at('n15',-.15)),
 ('t1',at('n16',-.15)),('t2',wt('n16','thousands',1,-.12)),('t3',wt('n16','and',1,-.12)),('u1',at('k5',-.15)),('u1b',wt('k5','day',2,-.15)),('u2',at('r5',-.15)),('u2b',wt('r5','day',1,-.12)),
 ('v1',at('n17',-.15)),('v2',wt('n17','he',1,-.12)),('v3',wt('n17','not',1,-.15)),('v4',wt('n17','he',2,-.12)),('v5',wt('n17','not',2,-.15)),('v6',wt('n17','three',1,-.12)),('v7',wt('n17','not',3,-.15)),
 ('w1',at('k6',-.20)),('w2',at('g3',-.15)),('w3',at('k7',-.15)),('w4',wt('k7','i',1,-.12)),('x1',at('n18',-.15)),('x2',wt('n18','he',3,-.15)),('x3',wt('n18','and',1,-.15)),('x4',wt('n18','you',3,-.12)),('y1',at('d2',-.25))]
END_=round(_L['d2'][1]+.75,2)
HOLE=(-.35,-.35)
class Kahani(PB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.fn=fon()
        T=Thing();r=np.random.default_rng(5);T.cyl(0,0,0,.52,.03,'#8fc8ff',n=26,em=1.0)
        for i,a in enumerate(np.linspace(0,2*PI,22,endpoint=False)):T.box(math.cos(a)*.52,math.sin(a)*.52,-.03,r.uniform(.12,.26),.10,.05,'#a8713f','wood',.01,rz=a+r.uniform(-.4,.4))
        s.chhed=T                                                  # hole in the ceiling with sky in it
        T=Thing();T.box(0,0,0,1.10,.06,2.10,'#2f7dc0','wood',.02);[T.box(q*.26,-.035,z,.40,.02,.75,'#2668a3',bevel=.015) for q in(-1,1) for z in(.22,1.12)];s.pat=roshan(T,.25)
        T=Thing();T.box(0,0,0,.10,.05,.03,'#ffcf3a',bevel=.01);T.ball(.06,0,.015,.04,'#ffcf3a',sub=3);s.handle=roshan(T,.4)
        T=Thing()
        for i in range(9):
            x=-2.8+i*.70;c_=('#2f7de0','#3f8fea')[i%2];T.box(x,0,0,.68,.42,1.95,c_,bevel=.03);[T.box(x,-.215,1.55+j*.07,.34,.012,.025,'#1f58a8',bevel=0) for j in range(4)];T.box(x+.22,-.22,.98,.05,.03,.14,'#cfd6e2',bevel=.01);T.box(x,-.216,1.38,.18,.01,.08,'#ffffff',bevel=0)
        s.lock=roshan(T,.28)
        T=Thing();T.cyl(0,0,0,2.6,.42,'#eaf6fb',n=48,bevel=.05);T.cyl(0,0,.30,2.42,.13,'#46b7ee',n=48);[T.tube([(math.cos(a)*R+q*.0,math.sin(a)*R*.9,.44) for a in np.linspace(a0,a0+1.1,9)],.014,'#e4f7ff',5) for R,a0,q in((.8,.4,0),(1.3,2.2,0),(1.9,3.9,0),(1.6,5.2,0),(2.1,1.0,0))];s.pool=roshan(T,.25)
        T=Thing();T.box(0,1.6,-1.3,5.,.1,1.05,'#3b4366',bevel=.03);T.box(0,1.5,-.32,5.,.3,.12,'#2b3350',bevel=.04);[T.box(q*1.35,1.6,-.3,.12,.12,1.5,'#4a5578',bevel=.03) for q in(-1,1)];T.box(0,1.6,1.05,5.,.4,.5,'#3b4366',bevel=.05);[T.cyl(-1.9+i*.38,1.33,-.62-.22*(i%2),.085,.03,('#8fe0b8','#ffd23a','#ff8fa3')[i%3],axis='y',n=16,em=.8) for i in range(11)];s.cock=T
        T=Thing();T.box(0,0,0,9.,.05,6.,'#ffd9a0',bevel=0,em=1.);s.upar=T
        T=Thing();T.box(0,0,0,.62,.44,.02,'#3f6fc4',bevel=.01);T.box(0,0,.02,.58,.41,.012,'#fffdf4',bevel=0);[T.tube([(-.24+j*.10,.16-.055*i,.036),(-.24+j*.10,.125-.055*i,.036)],.004,'#4a4668',4) for i in range(4) for j in range(5)];s.nb=roshan(T,.4)
        s.jet=jahaz();return P
    # ---------------------------------------------------------------- throwing dough
    PN=(.0,-.30)
    def fl(s,p,r,a,tilt=.18):return s.ro.at(p,Rz(a)@Rx(tilt*S_(a))@Ry(tilt*C(a)),r)
    def ch(s):return [s.chhed.at((-.05,-.35,3.27))]
    def rn(s,t,up=1.44,w=.34,q=None):return {**(q or khada(t)),'hL':dict(p=(-w,.10,up),hand='open',dir=(-.1,.1,1),z='top'),'hR':dict(p=(w,.10,up),hand='open',dir=(.1,.1,1),z='top')}
    def tip(s,n,q,p,h=PI,sd='R'):return s.T[n].bones(q,p,h)['a'+sd][2]
    RAIL=staticmethod(lambda c,col:(np.abs(c[:,0]-3.48)<.05)&(c[:,2]>.02+.86*(c[:,1]-.30))&(c[:,2]>.06))
    def girah(s,p,h,k=1.):
        """the apron's bow at the back of the waist and the neck strap"""
        if not hasattr(s,'_gi'):
            T=Thing();g_='#2f9e4f';T.tube([(-.17,.03,0),(0,0,0),(.17,.03,0)],.014,g_,7);T.ball(0,-.01,0,.026,g_,sub=2)
            for q in(-1,1):T.tube([(0,0,0),(q*.06,-.03,.035),(q*.085,-.03,0),(q*.05,-.03,-.03),(0,0,0)],.013,g_,7);T.tube([(0,0,0),(q*.03,-.03,-.09),(q*.045,-.03,-.17)],.011,g_,6)
            s._gi=roshan(T,.4)
        return s._gi.at(own(p,h,0,-.17*k,.66*k),Rz(h),k)
    def a1(s,t,T,W,H):
        p=s.PN;q1={**khada(t),'head':(0,.05,0),'hR':dict(p=(.62,.10,1.10),hand='point',dir=(0,.1,1),z='top')};return s.pi(t,W,H,[(0,((-1.0,-3.0,1.05),(.05,-.2,1.12),54,.05))],[('gino',{**haath_baandh(t),'head':(.3,0,0)},face('khush',eyes='dot',look=(-.6,0),mouth='smirk'),(1.05,.0),PI),('n11h',{**khada(t),'head':(0,.05,0),'hR':dict(p=(.62,.10,1.10),hand='point',dir=(0,.1,1),z='top')},face('khush',eyes='dot',look=(-.6,-.6),mouth='smile'),p,PI)],[s.fl(tuple(s.tip('n11h',q1,p)+[0,-.02,.10]),.27,t*11)])
    def a2(s,t,T,W,H):
        u1,sp,dn=[wt('n1',q)-s.t0 for q in('up','spins','down')];p=s.PN
        if t<sp-.1:z=1.52+1.03*S_(PI*.5*min(max((t-u1+.35)/.6,0),1))
        else:z=2.55-1.03*inn(min(max((t-dn+.25)/.45,0),1),2)
        g=z<1.56;return s.pi(t,W,H,[(0,((.9,-3.3,.75),(.05,-.2,1.55),62,-.05)),(sp-.1,((-.5,-2.6,.9),(-.02,-.3,2.0),60,.08)),(dn-.35,((.35,-2.6,1.15),(0,-.25,1.25),54,-.04))],[('n11h',{**s.rn(t,1.44 if not g else 1.46),'head':(0,.24 if not g else .02,0)},face('khush',eyes='dot',look=(0,-.7 if not g else 0),mouth='o' if not g else 'smile',k=.4),p,PI)]+([('gino',{**haath_baandh(t),'head':(.3,.1,0)},face('khush',eyes='dot',look=(-.5,-.3),mouth='smirk'),(1.15,.1),PI)] if not(sp-.1<t<dn-.35) else []),[s.fl((-.0,-.36,z),.36,t*13)],free=sp-.1<t<dn-.35)
    def b1(s,t,T,W,H):m=s.m('g1');p=(1.0,.0);return s.pi(t,W,H,[(0,((.65,-2.0,1.35),(.98,0,1.36),44,.03))],[('gino',{**haath_baandh(t),'head':(.15,.02,.05*m)},face('ghamand',eyes='dot',look=(-.4,0),**talk(m,'smirk')),p,PI)])
    def c1(s,t,T,W,H):
        w=wt('n2','throw')-s.t0;v=max(t-w-.05,0);z=1.52+9.*v;hit=t>w+.27;r=fling(18,(-.05,-.35,3.2),max(t-w-.27,0),3,(.6,2.),(-.6,1.),(.05,.15));im=s.pi(t,W,H,[(0,((.7,-3.4,.55),(.0,-.2,1.75),66,.05))],[('n11h',{**s.rn(t,1.46 if t<w-.05 else 1.56),'hip':(0,0,-.14 if t<w-.05 else .05),'head':(0,.24,0)},face('gussa',eyes='dot',look=(0,-.7),mouth='grit'),s.PN,PI)],([s.fl((0,-.36,min(z,3.4)),.36,t*15)] if z<3.4 else [])+(s.ch()+[tukde(r,('#ffe9c0','#a8713f'))] if hit else []),shake_=.10*math.exp(-6*max(t-w-.27,0))*hit);return im
    def dono(s,t,W,H,L,keys,nq=None,gq=None,nf=None,props=(),n='n11h',gn='gino',np_=(-.42,-.35),gp=(.55,-.25)):
        up=lambda q:face('normal',eyes='dot',look=(.05,-.75),mouth='o',k=.25,blink=blink(t+q));return s.pi(t,W,H,keys,[(gn,{**khada(t),'head':(0,.26,0),**(gq or {})},up(1.),gp,PI),(n,{**khada(t),'head':(0,.26,0),**(nq or {})},nf or up(.3),np_,PI)],s.ch()+list(props),L=L)
    def c2(s,t,T,W,H):return s.dono(t,W,H,'ghar_din',[(0,((.1,-3.0,.85),(.08,-.3,1.20),50,.03))])
    def c3(s,t,T,W,H):return s.dono(t,W,H,'ghar_din',[(0,((.1,-2.8,.80),(.08,-.3,1.18),50,-.03))],gq=haath_baandh(t)|{'head':(0,.26,0)},nq={**kamar(t),'head':(0,.26,0)})
    TB=(-3.2,-.35)
    def c4(s,t,T,W,H):
        x,y=s.TB;return s.pi(t,W,H,[(0,((x+1.5,-2.8,1.15),(x+.25,y+.2,.95),50,.04))],[('gino',{**haath_baandh(t),'head':(0,.26,0)},face('normal',eyes='dot',look=(.05,-.75),mouth='line'),(x+1.05,.45),PI),('n11h',{**likho(t),'head':(0,.20,0),'hR':dict(p=(.14+.04*S_(t*11),.50,.86),hand='hold',dir=(-.4,.7,-.2),z='top',over=cheez('kalam')),'hL':dict(p=(-.20,.50,.84),hand='flat',dir=(.7,.6,0),z='top'),'desk':1},face('normal',eyes='dot',look=(.1,-.75),mouth='line'),(x,.46),PI)],[s.nb.at((x,y+.02,.625),Rz(.0),.8)]+s.ch(),L='ghar_shaam')
    def c5(s,t,T,W,H):
        x,y=s.TB;k=.5+.5*S_(t*7);return s.pi(t,W,H,[(0,((x+1.3,-2.6,1.10),(x+.25,y+.2,.98),50,-.04))],[('gino',{**khada(t),'head':(0,.26,0),'hR':dict(p=(.10,.32,1.0+.06*k),hand='hold',dir=(-.3,.3,.8),z='top',over=slice_)},face('normal',eyes='dot',look=(.05,-.75),mouth='talk',k=.3+.4*k),(x+1.0,.45),PI),('n11h',{**baitha(t),'head':(0,.22,0),'hR':dict(p=(.10,.34,.74+.06*k),hand='hold',dir=(-.3,.3,.8),z='top',over=slice_),'desk':1},face('normal',eyes='dot',look=(.1,-.75),mouth='talk',k=.3+.4*k),(x,.46),PI)],[s.pz.at((x,y,.63),k=.32)]+s.ch(),L='ghar_raat')
    # ---------------------------------------------------------------- the pilot
    def d1(s,t,T,W,H):
        m=s.m('pilot');z0=30.;p=(0,0,z0-1.15);return s.go(t,W,H,'maidan','din',[(0,((-.25,-2.0,z0+.30),(.02,0,z0+.22),52,.03))],[('pil',{**khada(t),'head':(.25,.02,.05*m),'hL':dict(p=(-.15,.36,1.00),hand='fist',dir=(.2,.2,1),z='top',over=cheez('mic'))},face('hairan',eyes='dot',look=(.4,0),**talk(m,'line')),p,PI)],[s.cock.at((0,0,z0))],free=True)
    def d2(s,t,T,W,H):
        z0=30.;w=wt('pilot','passed')-s.t0;x=lerp(-9,9,min(max((t-w+.55)/1.5,0),1));return s.go(t,W,H,'maidan','din',[(0,((1.5,-9.5,z0-.8),(0,0,z0+.4),60,-.05))],[],[s.jet.at((0+.25*t,1.5,z0+.1*S_(t*2)),Rx(.03)@Rz(.08),7.),s.fl((x,-1.6,z0+1.6+.3*S_(t*3)),1.05,t*14,.3)],free=True)
    # ---------------------------------------------------------------- it comes back
    def e1(s,t,T,W,H):
        w=wt('n3','bedtime')-s.t0;z=max(1.85,3.3-3.2*max(t-w+.10,0));return s.pi(t,W,H,[(0,((-.8,-3.0,1.0),(-.02,-.2,1.60),62,.05))],[('gino',{**khada(t),'head':(.2,.18,0)},face('neend',eyes='half',mouth='o',k=.5),(1.05,-.10),PI),('n11p',{**khada(t),'head':(0,.03,0)},face('thaka',eyes='half',mouth='flat'),(0,-.35),PI)],s.ch()+([s.fl((0,-.45,z),.36,t*13)] if t>w-.10 else []),L='ghar_raat')
    def e1b(s,t,T,W,H):
        u=min(t/.12,1);z=lerp(1.75,.90,u);return s.pi(t,W,H,[(0,((.35,-2.4,1.0),(.02,-.3,1.05),48,-.04))],[('n11p',{**khada(t),'head':(0,.02,0),'hL':dict(p=(-.34,.42,.98),hand='flat',dir=(.4,.8,.2),z='top'),'hR':dict(p=(.34,.42,.98),hand='flat',dir=(-.4,.8,.2),z='top')},face('neend',eyes='closed',mouth='smile'),(0,-.35),PI)],s.ch()+[s.fl((0,-.64,z),.32,.5+t*(.6 if u>=1 else 12),.05)],L='ghar_raat',shake_=.03*math.exp(-8*t))
    def e2(s,t,T,W,H):
        m=0;p=(-.35,-.35);z=1.3+.5*abs(S_(t*3.2));return s.pi(t,W,H,[(0,((.6,-2.9,1.05),(-.02,-.3,1.18),54,.05))],[('gino',{**khada(t),'head':(.2,-.12,0),'hR':dict(p=(.14,.36,.86),hand='hold',dir=(-.2,.2,1),z='top',over=ghadi)},face('hairan',eyes='dot',look=(-.2,.6),mouth='o',k=.4),(.75,-.15),PI),('n11h',{**kamar(t),'head':(0,.12,0),'hR':dict(p=(.58,.12,1.06),hand='flat',dir=(0,.2,1),z='top')},face('ghamand',eyes='dot',look=(-.4,-.3),mouth='smirk'),p,PI)],[s.fl((p[0]-.62,-.45,z*.85),.26,t*11)]+s.ch())
    def e3(s,t,T,W,H):
        w=wt('n3','one')-s.t0;z=1.50+min(max((t-.15)*5,0),1.9);return neem(s.pi(t,W,H,[(0,((-.5,-3.2,.70),(0,-.2,1.55),62,-.06))],[('n11h',{**s.rn(t,1.44),'head':(0,.22,0)},face('khush',eyes='dot',look=(0,-.6),mouth='smile'),s.PN,PI)],[s.fl((0,-.36,z),.34,t*13)]+s.ch()),'1 MIN',1530,250,380,t-w+.05,(47,158,79)) if t>w-.05 else s.pi(t,W,H,[(0,((-.5,-3.2,.70),(0,-.2,1.55),62,-.06))],[('n11h',{**s.rn(t,1.44),'head':(0,.22,0)},face('khush',eyes='dot',look=(0,-.6),mouth='smile'),s.PN,PI)],[s.fl((0,-.36,z),.34,t*13)]+s.ch())
    def e4(s,t,T,W,H):
        w=wt('n3','bedtime',2)-s.t0;im=s.go(t,W,H,'maidan','din',[(0,((-1.2,-9.,1.6),(-2.2,2.,8.0),66,.08))],[],[s.fl((-2.0,2.,3.+6.2*t),1.0,t*14,.35),s.fl((0,2.,-9),.1,0)],free=True);return neem(im,'BEDTIME',960,860,560,t-w+.05,(52,34,96)) if t>w-.05 else im
    def f1(s,t,T,W,H):
        w=wt('n4',"isn't")-s.t0;p=(.85,-.10);k=.5+.5*S_(t*6);qn={**khada(t),'hR':dict(p=(.58,.12,1.08),hand='point',dir=(0,.1,1),z='top'),'head':(0,.03,0)};return s.pi(t,W,H,[(0,((-.3,-3.1,1.10),(.05,-.2,1.18),53,.04)),(w-.25,((.55,-2.0,1.35),(.84,-.1,1.38),44,-.04))],[('gino',{**khada(t),'head':(-.40,.12,.05*S_(t*3)),'hL':dict(p=(-.12,-.18,.70),hand='rest'),'hR':dict(p=(.12,-.18,.70),hand='rest')},face('normal',eyes='dot',look=(.7,-.6),mouth='o',k=.3+.12*k),p,PI),('n11h',{**khada(t),'hR':dict(p=(.58,.12,1.08),hand='point',dir=(0,.1,1),z='top'),'head':(0,.03,0)},face('khush',eyes='dot',mouth='smile'),(-.40,-.30),PI)],[s.fl(tuple(s.tip('n11h',qn,(-.40,-.30))+[0,-.02,.10]),.27,t*11)]+s.ch())
    # ---------------------------------------------------------------- the new school
    def sy(s,t,W,H,keys,A,props=(),**k):return s.go(t,W,H,'schoolyard','din',keys,A,list(props),**k)
    def bheer(s,t,ex=()):return [(n,{**khada(t+i),'head':(.15*S_(t+i),0,0)},face('khush',eyes='dot',blink=blink(t+i)),p,h) for i,(n,p,h) in enumerate((('kid1',(-2.6,2.2),PI+.5),('kid2',(-1.9,2.5),PI-.5),('kid3',(2.4,2.3),PI+.3))) if n not in ex]
    def g1_(s,t,T,W,H):return s.sy(t,W,H,[(0,((-.8,-5.2,.75),(.1,2.2,2.6),62,.05))],[('n15',{**khada(t),'head':(0,.18,0),'hL':dict(p=(-.17,.18,.96),hand='fist',dir=(.2,.2,1),z='top'),'hR':dict(p=(.17,.18,.96),hand='fist',dir=(-.2,.2,1),z='top')},face('dara'),(-.05,-1.4),0.)]+s.bheer(t))
    def g2_(s,t,T,W,H):return s.sy(t,W,H,[(0,((.5,-3.9,1.25),(.02,-1.4,1.20),46,.04))],[('n15',{**dar(t*.35),'head':(.25*S_(t*2.4),.02,0)},face('dara',eyes='dot',look=(.5*S_(t*2.4),0),mouth='wavy'),(0,-1.4),PI)]+s.bheer(t))
    def g3_(s,t,T,W,H):return s.sy(t,W,H,[(0,((-.7,-3.6,1.05),(-.15,-1.1,1.18),50,-.05))],[('cap',{**kamar(t),'head':(.2,-.05,0)},face('ghamand',eyes='half',look=(.4,.4),mouth='smirk'),(-1.35,-.3),PI-.2),('n15',{**khada(t),'hip':(0,0,-.05),'lean':-.05,'head':(.35,-.05,.05),'hL':dict(p=(-.13,.24,.90),hand='fist',dir=(.3,.2,.6),z='top'),'hR':dict(p=(.13,.24,.90),hand='fist',dir=(-.3,.2,.6),z='top')},face('dukhi',eyes='dot',look=(-.5,-.3),mouth='wavy'),(.15,-1.2),PI)])
    def g4_(s,t,T,W,H):
        r=.42;j=.012*S_(t*38);im=s.pi(t,W,H,[(0,((-.9,-3.3,.90),(.0,-.2,1.15),58,.05))],[('gino',{**khada(t),'hR':dict(p=(.05,.30,.98),hand='hold',dir=(-.4,.3,.6),z='top',over=cheez('kalam')),'hL':dict(p=(-.13,.32,.92),hand='hold',dir=(.3,.2,1),z='top',over=cheez('kagaz')),'head':(.1,-.15,0)},face('khush',eyes='dot',look=(-.3,.6),mouth='smirk'),(1.45,.15),PI),('n15h',{**khada(t),'hip':(j,0,-.06),'side':-.05,'hR':dict(p=(.66,.08,1.10+j),hand='flat',dir=(1,.1,.1),z='top'),'hL':dict(p=(-.25,.16,.74),hand='fist',dir=(1,.2,-.2),z='top')},face('normal',eyes='dot',mouth='grit',sweat=.5+.2*S_(t*3)),(.18,-.30),PI)],[s.dough((-.52,-.40,1.10*.92+.02),r,Rz(t*.3))]+s.ch());return ginti(im,3645,3645,t)
    KX=4.40;DY=.95
    def cl(s,t,W,H,keys,A,props=(),**k):return s.go(t,W,H,'kaksha','ghar_din',keys,A,list(props),**k)
    def h1(s,t,T,W,H):
        w=wt('n6','knock')-s.t0;w2=wt('n6','politely')-s.t0;kn=-abs(S_((t-w+.05)*10))*((w-.05<t<w+.89) or (w2-.05<t<w2+.58));return s.go(t,W,H,'rahdari','ghar_din',[(0,((-1.35,-.95,1.30),(.16,.80,1.10),50,.04))],[('n15',{**khada(t),'head':(.1,.05,0),'hR':dict(p=(.10,(.44+.16*kn),1.10),hand='fist',dir=(0,.8,.5),z='top')},face('normal',eyes='dot',look=(-.4,0),mouth='wavy'),(.36,.66),.80)],[s.pat.at((0,1.14,0))])
    def class_(s,t,f=None):
        S0=(('kid1',(-.34,.30)),('kid2',(.34,.30)),('kid3',(2.16,.30)));return [(n,{**baithe(t+i),'head':(-.5,0,0)},f or face('hairan',eyes='wide',look=(.6,0)),p,PI) for i,(n,p) in enumerate(S0)]
    def drk(s,a2=0.):
        """doorway of the class (right wall) with the corridor and a second door behind it"""
        if not hasattr(s,'_dk'):
            T=Thing();T.box(0,0,0,.02,1.30,2.2,'#f6e3b8',bevel=0,em=.75);[T.box(-.06,q*.68,0,.16,.12,2.28,'#ffffff',bevel=.02) for q in(-1,1)];T.box(-.06,0,2.18,.16,1.48,.14,'#ffffff',bevel=.02);s._dk=T;U=Thing();U.box(0,0,0,.02,1.02,2.05,'#1a1030',bevel=0);s._dk2=U
        L=[s._dk.at((s.KX,s.DY,0)),s._dk2.at((s.KX-.015,s.DY,0))];return L
    def pat2(s,o,x,k=1.):
        """a door leaf in the wall x, falls by the angle o toward -x"""
        return s.pat.at((x,s.DY,0),Rz(-PI/2)@Rx(o),k)
    def h2(s,t,T,W,H):
        w=wt('n6','falls')-s.t0;o=float(inn(min(max((t-w+.15)/.30,0),1),2))*1.53;hit=w+.15;X=s.KX-.10;return s.cl(t,W,H,[(0,((.6,-2.6,1.45),(3.6,.9,1.0),56,.05))],([('n15',{**khada(t),'hR':dict(p=(.20,.36,1.10),hand='fist',dir=(0,.8,.5),z='top')},face('hairan',look=(.2,.2)),(X-.30,s.DY+.22),PI*.5+.35)] if o>.85 else [])+[('teacher',{**khada(t),'head':(-.5,0,0)},face('hairan',look=(.6,0)),(.9,2.3),PI)],s.drk()+[s.pat2(0,X+.045,.90),s.pat2(o,X-.05)]+([dhund([((X-.4-.25*i,s.DY+(-1)**i*.5,.10),.16*math.exp(-3*(t-hit))) for i in range(8)],'#f4ead8',.4)] if hit<t<hit+1 else []),hide=KONA,shake_=.09*math.exp(-6*max(t-hit,0))*(t>hit),free=True)
    def h3(s,t,T,W,H):
        w=wt('n6','behind')-s.t0;o=-float(inn(min(max((t-w+.20)/.32,0),1),2))*1.50;hit=w+.12;X=s.KX-.10;return s.cl(t,W,H,[(0,((2.05,.05,1.40),(4.1,.95,1.22),50,-.04))],[('n15',{**khada(t),'hip':(0,0,.05*S_(PI*min(max((t-hit)/.2,0),1))),'head':(.30 if t>hit else 0,0,0)},face('hairan',eyes='wide',look=(.6 if t>hit else 0,0),mouth='wavy' if t<hit else 'o'),(X-.30,s.DY+.22),PI*.5+.35)],s.drk()+[s.pat2(o,X+.045,.90),s.pat2(1.53,X-.05)],hide=KONA,shake_=.07*math.exp(-6*max(t-hit,0))*(t>hit),free=True)
    def i1(s,t,T,W,H):m=s.m('k1');X=s.KX-.10;q=(X-.42,s.DY);h=PI*.5+.42;return s.cl(t,W,H,[(0,((2.35,-.45,1.25),(3.85,.92,1.22),46,.04))],[('n15',{**khada(t),'lean':.06,'head':(0,-.02,.08*m),'hL':dict(p=(-.36,.30,1.00),hand='fist',dir=(.2,.4,.8),z='top')},face('sharm',eyes='dot',look=(-.2,.1),**talk(m,'wavy')),q,h)],s.drk()+[s.pat2(1.53,X-.05),s.knob().at(own(q,h,-.33,.30,1.00),Rz(.4)@Rx(.5),.85)],hide=KONA)
    def i2(s,t,T,W,H):return s.cl(t,W,H,[(0,((2.6,-2.3,1.35),(.3,.6,1.05),54,-.04))],s.class_(t)+[],[s.crk().at()])
    def knob(s):
        if not hasattr(s,'_kn'):T=Thing();T.cyl(0,0,-.10,.022,.16,'#b9c0cf',n=12);T.ball(0,0,.09,.062,'#ffcf3a',sub=4);T.cyl(0,0,-.12,.055,.03,'#b9c0cf',n=20);s._kn=T
        return s._kn
    def crk(s):
        if not hasattr(s,'_ck'):s._ck=cork()
        return s._ck
    # ---------------------------------------------------------------- the captain
    def j1(s,t,T,W,H):
        w=wt('n7','five')-s.t0;gone=t>w+.05;u=float(E3((t-w+.45)/.35));p=(.36,-1.0);c0=(-.38,-.95);M_=np.array([-.03,-1.30,1.30]);fly=max(t-w-.05,0);A=[('n15',{**khada(t),'head':(.2 if not gone else .3,0,0),'hR':dict(world=tuple(lerp(np.array([.30,-1.25,.85]),M_+[.07,0,0],u)),hand='open',dir=(.1,.3,1),z='top') if not gone else dict(p=(.44,.14,1.10),hand='open',dir=(.4,.2,1),z='top')},face('khush',eyes='dot',look=(-.5,0),mouth='smile') if not gone else face('hairan',eyes='dot',look=(-.7,-.2),mouth='o'),p,PI+.35)]
        if not gone:A.append(('cap',{**khada(t),'head':(-.2,0,0),'hL':dict(world=tuple(lerp(np.array([-.34,-1.2,.85]),M_-[.07,0,0],u)),hand='open',dir=(-.1,.3,1),z='top')},face('hasna',eyes='dot',look=(.5,0)),c0,PI-.35))
        elif fly<.6:A.append(('cap',{**udo(t,-9*fly),'air':1},face('hairan',mouth='shout'),(c0[0]-13*fly,-.6,.6+4*fly),PI-.35))
        im=s.sy(t,W,H,[(0,((.5,-4.4,1.2),(.0,-1.0,1.22),52,.04)),(w-.55,((-.1,-3.7,1.25),(.0,-1.0,1.30),50,-.05))],A+s.bheer(t),shake_=.08*math.exp(-6*max(t-w-.05,0))*gone);return s.pop3(im,(-.02,-1.2,1.40),t-w,460) if t>w else im
    def pl(s,t,W,H,keys,A,props=(),**k):return s.sy(t,W,H,keys,A,[s.pool.at((0,.4,0))]+list(props),**k)
    def j2(s,t,T,W,H):
        w=wt('n7','swimming')-s.t0;v=t-w;L=[chhinte(v-d,(q,.0,.45),2.2,26,i) for i,(d,q) in enumerate(((0,0),(.08,.4),(.14,-.4))) if v>d];fl=[]
        if v<0:fl=[('cap',{**udo(t,3*t),'air':1},face('hairan',mouth='shout'),(3.2+v*-0+(-v)*9,.0,1.0+(-v)*4),PI)] if v>-.5 else []
        x=0. if v>=0 else None;fl=[('cap',{**udo(t,3*t),'air':1},face('hairan',mouth='shout'),((-v)*8,.0,.5+(-v)*5),PI)] if -.5<v<0 else []
        return s.pl(t,W,H,[(0,((1.6,-5.2,1.9),(0,.3,.95),56,.05))],fl,[q for q in L if q],shake_=.05*math.exp(-5*max(v,0))*(v>0),free=True)
    PLH=lambda s:None
    def j3(s,t,T,W,H):
        u=float(back(min(t/.3,1)));return s.pl(t,W,H,[(0,((.5,-2.9,1.25),(.0,.0,.95),48,-.04))],[('cap',{**khada(t),'side':.05*S_(t*5),'hL':dict(p=(-.36,.18,1.10),hand='thumb',dir=(0,.1,1),z='top'),'hR':dict(p=(.36,.18,1.10),hand='thumb',dir=(0,.1,1),z='top')},face('hasna',eyes='happy'),(0,.0,-.35-.6*(1-u)),PI)],[chhinte(t,(.0,-.1,.45),1.2,14)] if t<.7 else [])
    def j4(s,t,T,W,H):
        h=abs(S_(t*6));p=(-.35,-1.1);return s.sy(t,W,H,[(0,((.4,-3.9,1.15),(.02,-1.0,1.22),50,.04))],[('cap',{**khada(t),'air':h>.2,'hip':(0,0,.10*h),'hR':dict(p=(.38,.14,1.28),hand='open',dir=(.2,.2,1),z='top'),'head':(-.2,0,0)},face('chamak',eyes='star',mouth='open',k=1.),(-.55,-.95,.10*h),PI-.3),('n15',{**khada(t),'lean':-.08,'head':(.25,0,0)},face('hairan',eyes='dot',look=(-.6,-.2),mouth='wavy'),(.55,-1.05),PI)]+s.bheer(t),[chhinte((t*1.6)%.7,(-.55,-1.1,1.0),.6,8,int(t*2))])
    # ---------------------------------------------------------------- ruby at the lockers
    def lo(s,t,W,H,keys,A,props=(),**k):return s.go(t,W,H,'rahdari','ghar_din',keys,A,[s.lock.at((0,.98,0))]+list(props),**k)
    RP=(-.55,-.05);NP=(.55,.25)
    def k1_(s,t,T,W,H):
        m=s.m('r1');u=E3(t/.35);return s.lo(t,W,H,[(0,((.35,-2.5,1.25),(-.08,.0,1.22),50,.04))],[('ruby',{**haath_baandh(t),'head':(-.25,0,.05*m)},face('normal',eyes='dot',look=(.5,0),brow=(.04,.05),**talk(m,'line')),(lerp(-1.5,s.RP[0],u),s.RP[1]),PI-.15),('n15',{**khada(t),'head':(.3,0,0)},face('hairan',eyes='dot',look=(-.5,0),mouth='o',k=.4),s.NP,PI)])
    def k2_(s,t,T,W,H):return s.lo(t,W,H,[(0,((-.25,-1.55,1.28),(-.54,0,1.27),42,-.03))],[('ruby',{**haath_baandh(t),'head':(-.15,.02,.04)},face('ghamand',eyes='dot',brow=(.02,.05),brow2=(.12,-.25),look=(.3,0),mouth='smirk'),s.RP,PI)])
    def k2b(s,t,T,W,H):return s.lo(t,W,H,[(0,((-1.9,-2.6,1.35),(-.2,.1,1.12),54,.05))],[('ruby',{**haath_baandh(t),'head':(-.3,.02,0)},face('ghamand',eyes='dot',brow2=(.12,-.25),look=(.5,0),mouth='line'),s.RP,PI),('n15',{**khada(t),'head':(.3,-.05,0)},face('dara',eyes='dot',look=(-.4,.2),mouth='wavy'),s.NP,PI),('kid2',chal(t*1.1),face('khush',eyes='dot'),(2.6-.9*t,.62),PI*.5)])
    def lean_(s,t,b):
        """leans on a locker; b = how deep it is bent"""
        return {**khada(t),'side':-.22-.10*b,'hip':(.10,0,0),'hL':dict(p=(-.52-.10*b,.02,1.16),hand='flat',dir=(-.6,.1,.8),z='top'),'fR':dict(p=(.02,.02,0)),'fL':dict(p=(.16,-.02,0))}
    def dent(s,b):
        if b<.02:return None
        T=Thing();T.ball(0,0,0,.30,'#1f58a8',sub=4,sq=(.8,.25,1.),em=.15);[T.tube([(math.cos(a)*.22,-.05,math.sin(a)*.28),(math.cos(a)*.40,-.02,math.sin(a)*.50)],.012,'#17407c',5) for a in np.arange(8)*PI/4+.2];return T.at((1.10,.74,1.08),k=max(b,.05))
    def k3_(s,t,T,W,H):
        m=s.m('k2');b=float(back(min(max((t-.45)/.18,0),1)));return s.lo(t,W,H,[(0,((.25,-2.2,1.20),(.62,.25,1.14),46,-.04))],[('n15',{**s.lean_(t,b),'head':(.2,0,.05*m)},face('normal',eyes='dot',look=(-.4,0),**talk(m,'line')),(.45,.38),PI)],[s.dent(b)])
    def k4_(s,t,T,W,H):
        m=s.m('r2');return s.lo(t,W,H,[(0,((.05,-1.75,1.30),(-.50,0,1.25),44,.03))],[('ruby',{**haath_baandh(t),'head':(-.35,-.03,.03*m)},face('bore',eyes='half',look=(.6,.2),**talk(m,'flat')),s.RP,PI)],[s.dent(1.)])
    def k5_(s,t,T,W,H):
        m=s.m('k3');u=E3(t/.25);return s.lo(t,W,H,[(0,((.95,-1.9,1.20),(.55,.2,1.20),46,-.04))],[('n15',{**khada(t),'headoff':(0,0,-.02*u),'head':(.1,0,.10*S_(t*2)),'hL':dict(p=(-.47,.22,.74+.14*u),hand='open',dir=(-.8,.4,.5),z='top'),'hR':dict(p=(.47,.22,.74+.14*u),hand='open',dir=(.8,.4,.5),z='top')},face('normal',eyes='dot',look=(-.4,-.2),brow=(.1,-.3),**talk(m,'line')),(.55,.22),PI)],[s.dent(1.)])
    def k5b(s,t,T,W,H):m=s.m('k3');return s.lo(t,W,H,[(0,((-.6,-2.5,1.15),(.05,.1,1.18),50,.04))],[('ruby',{**haath_baandh(t),'head':(-.3,.02,0)},face('ghamand',eyes='dot',brow2=(.12,-.25),look=(.5,0),mouth='line'),s.RP,PI),('n15',{**khada(t),'head':(.25,0,.06*m),'hL':dict(p=(-.46,.22,.88+.02*S_(t*4)),hand='open',dir=(-.8,.4,.5),z='top'),'hR':dict(p=(.46,.22,.88+.02*S_(t*4)),hand='open',dir=(.8,.4,.5),z='top')},face('khush',eyes='dot',look=(-.5,0),**talk(m,'smile')),s.NP,PI)],[s.dent(1.)])
    def k6_(s,t,T,W,H):
        m=s.m('r3');return s.lo(t,W,H,[(0,((-.45,-1.5,1.25),(-.54,0,1.27),40,.025))],[('ruby',{**khada(t),'head':(-.05,.02,.06)},face('soch',eyes='dot',look=(.35,-.05),brow=(.02,.10),brow2=(.14,-.25),**talk(m,'side')),s.RP,PI)])
    # ---------------------------------------------------------------- friday evening
    EV='ghar_shaam'
    def l1(s,t,T,W,H):
        u=E3(t/.95);u2=E3((t-.22)/.95);m=0;pn=(lerp(3.28,2.05,u),lerp(2.55,1.72,u));pr=(lerp(3.32,2.92,u2),lerp(2.60,1.85,u2));return s.pi(t,W,H,[(0,((.9,-2.4,1.35),(2.6,2.1,1.12),52,.05))],[('ruby',{**chal(t*1.3,.7 if t<1.1 else .0),'head':(.3,0,0)},face('hairan',eyes='wide',look=(-.4,-.2),mouth='o',k=.4),pr,PI-.55),('n15h',{**(haath_hilao(t,'R') if t>.9 else chal(t*1.3,.7))},face('khush',eyes='dot',mouth='smile'),pn,PI-.75 if t<.9 else PI-.1)],L=s.EV,o=1.35)
    def l2(s,t,T,W,H):
        a=wt('n9','three')-s.t0;e=_L['n9'][1]-s.t0-.45;u=min(max((t-a)/(e-a),0),1);n=int(3600+49*float(E3(u)));im=s.pi(t,W,H,[(0,((-1.0,-1.2,1.30),(-2.5,2.4,1.12),46,-.05))],[],[s.dough((-2.55,2.45,.86),.37)],L=s.EV,free=True);return ginti(im,n,n,t,1330,330,1.45)
    DC=(-.05,.98,.74)
    def dg(s,r=.36,p=None,**k):return s.dough(p or s.DC,r,**k)
    def ru(s,t,q,f,p,h=PI):return ('ruby',q,f,p,h)
    def m1(s,t,T,W,H):
        w=wt('n10','move')-s.t0;j=.012*S_(t*36)*(t>w);p=(-.80,.98);im=s.pi(t,W,H,[(0,((-.15,-2.0,1.30),(-.10,1.1,1.05),54,.05))],[('gino',{**khada(t),'head':(.25,-.04,0),'hL':dict(p=(-.06,.40,1.00),hand='fist',dir=(.4,.2,1),z='top'),'hR':dict(p=(.05+.03*S_(t*9),.40,1.14),hand='fist',dir=(-.7,.3,.2),z='top')},face('khush',eyes='dot',look=(-.5,.1),mouth='smile'),(1.05,1.72),PI),('ruby',{**khada(t),'lean':.10,'head':(-.2,0,0),'hL':dict(p=(-.10,.36,.96+j),hand='flat',dir=(.4,.8,.2),z='top'),'hR':dict(p=(.14,.36,.96-j),hand='flat',dir=(.1,.8,.2),z='top')},face('khush',eyes='dot',look=(.5,.2),mouth='smile') if t<w+.45 else face('hairan',eyes='dot',look=(.5,.2),mouth='line'),(-.95,1.55),PI*1.5-.40)],[s.dg(),s.glas_().at((1.0,1.28,1.12),k=1.1)],L=s.EV);return im
    def glas_(s):
        if not hasattr(s,'_gl'):T=Thing();T.cyl(0,0,0,.045,.13,'#cfeeff',n=20,bevel=.006);T.cyl(0,0,.125,.046,.008,'#ffffff',n=20);s._gl=roshan(T,.6)
        return s._gl
    def m2(s,t,T,W,H):j=.016*S_(t*40);return s.pi(t,W,H,[(0,((-1.0,-1.35,1.25),(-.45,1.2,1.10),50,-.06))],[('ruby',{**dhakka(t),'hL':dict(p=(-.15,.52,1.00+j),hand='stop',dir=(0,.4,1),z='top'),'hR':dict(p=(.15,.52,.96-j),hand='stop',dir=(0,.4,1),z='top'),'lean':.42},face('dard',mouth='grit',sweat=1),(-.88,1.50),PI*1.5-.25)],[s.dg()],L=s.EV)
    def m3(s,t,T,W,H):
        j=.02*S_(t*34);p=(-.90,1.0,.74);return s.pi(t,W,H,[(0,((-.9,-2.4,1.35),(-.40,1.0,1.10),52,.06))],[('n15h',{**khada(t),'head':(.25,-.04,0)},face('normal',eyes='dot',look=(-.5,.1),mouth='line',blink=blink(t+2)),(1.0,1.70),PI),('ruby',{**khada(t),'hip':(0,-.05,-.50),'lean':-.42+j,'fL':dict(p=(-.10,.56+.03*S_(t*7),.30),pitch=-1.2),'fR':dict(p=(.10,.56+.03*S_(t*7),.18),pitch=-1.2),'hL':dict(p=(-.28,-.22,.08),hand='flat',dir=(0,-1,0),z='top'),'hR':dict(p=(.28,-.22,.08),hand='flat',dir=(0,-1,0),z='top')},face('dard',mouth='grit',sweat=1),p,PI*1.5+.12)],[s.dg(p=(.02,.98,.74))],L=s.EV)
    def m4(s,t,T,W,H):
        m=s.m('r4');w=wt('r4',"what's")-s.t0;b=.5+.5*S_(t*8);return s.pi(t,W,H,[(0,((-.35,-1.8,.95),(-.55,-.1,.72),46,.04))],[('ruby',{**zameen(t),'lean':-.12+.04*b,'head':(-.2,.12,.12)},face('thaka',eyes='dot',look=(.4,-.4),**talk(m,'open' if t<.3 else 'wavy')),(-.55,.02),PI)],L=s.EV)
    def m5(s,t,T,W,H):
        m=s.m('k4');a=.10*S_(t*8);return s.pi(t,W,H,[(0,((.45,-1.55,1.35),(-.12,1.4,1.12),53,-.04))],[('n15h',{**khada(t),'head':(.15,0,.06*m),'hR':dict(p=(.66,.22,1.04),hand='flat',dir=(.8,.3,.2),z='top'),'hL':dict(p=(-.13+a,.62,.80),hand='flat',dir=(.4,.8,-.1),z='top')},face('khush',eyes='dot',look=(-.2,.2),**talk(m,'smile')),(.05,1.68),PI)],[s.dg(p=(-.68,1.45,1.00),r=.40),s.rag().at((.17-a*.92,1.08,.745))],L=s.EV)
    def rag(s):
        if not hasattr(s,'_rg'):T=Thing();T.box(0,0,0,.22,.16,.03,'#8fd0ff','cloth',.012);s._rg=roshan(T,.5)
        return s._rg
    # ---------------------------------------------------------------- mister dibble
    DP=(3.32,2.05)
    def dq(s,t,**k):return {**khada(t),'hL':dict(p=(-.02,.30,.84),hand='hold',dir=(.0,.2,1),z='top',over=takht),**k}
    def o1(s,t,T,W,H):
        w=wt('n11','rings')-s.t0;o=1.35*float(E3((t-w+.1)/.35));return s.pi(t,W,H,[(0,((1.4,-1.0,1.35),(3.1,2.6,1.15),50,.05))],[('dib',s.dq(t),face('normal',eyes='dot',mouth='flat'),(3.32,2.45),PI)] if o>.05 else [],[],L=s.EV,o=o)
    def o2(s,t,T,W,H):
        w=wt('n11','clipboard')-s.t0;return s.pi(t,W,H,[(0,((2.6,-1.6,1.25),(3.25,2.0,.95),46,-.04)),(w-.35,((3.1,.35,1.15),(3.32,2.05,1.05),44,.04))],[('dib',s.dq(t,head=(.2*S_(t*1.5),0,0)),face('normal',eyes='dot',mouth='flat'),s.DP,PI)],L=s.EV,o=1.35)
    def o2b(s,t,T,W,H):
        w=wt('n11','city')-s.t0;return s.pi(t,W,H,[(0,((3.0,.25,1.30),(3.30,2.05,1.20),42,-.03))],[('dib',s.dq(t,**{'head':(0,.05,0),'hR':dict(p=lerp((.29,.06,.70),(.42,.12,1.40),E3((t-w+.3)/.3)),hand='hold',dir=(-.5,.1,.9),z='top')}),face('ghamand',eyes='dot',mouth='flat'),s.DP,PI)],L=s.EV,o=1.35)
    def o3(s,t,T,W,H):
        a=[.0]+[wt('n11',q)-s.t0-.12 for q in('elevators','ducks')];k=sum(min(max((t-q)/.18,0),1) for q in a);I=[]
        for i in range(3):
            if t<a[i]:I.append(None);continue
            v=t-a[i]
            if i==0:im=s.scene('ghar',((.95,-1.5,1.30),(1.0,1.2,1.12),50,.03),'ghar_din',[('dib',{**khada(t),'lean':.10,'head':(0,-.10,0),'hL':dict(p=(-.02,.30,.76),hand='hold',dir=(0,.2,1),z='top',over=takht),'hR':dict(p=(.22,.34,1.14),hand='hold',dir=(-.1,.4,1),z='top',over=cheez('magnifier'))},face('soch',eyes='dot',look=(.2,.4),mouth='flat'),(1.0,1.1),PI)],props=[],W=W,H=H)
            elif i==1:im=s.scene('rahdari',((0,-2.5,1.25),(0,.4,1.14),50,-.03),'ghar_din',[('dib',{**khada(t),'hip':(0,0,.03*abs(S_(v*9))),'hL':dict(p=(-.02,.30,.76),hand='hold',dir=(0,.2,1),z='top',over=takht)},face('normal',eyes='dot',look=(0,-.6),mouth='flat'),(0,.3,.12*S_(v*3)),PI)],props=[s.lift().at((0,.55,0))],W=W,H=H)
            else:im=s.scene('schoolyard',((-.12,-3.4,.75),(-.10,-.3,.74),46,.03),'din',[('dib',{**khada(t),'hip':(0,0,-.34),'lean':.35,'head':(.1,-.05,0),'hR':dict(world=(-.30,-.72,.62),hand='hold',dir=(0,.2,-1),z='top',over=cheez('magnifier')),'hL':dict(p=(-.22,.26,.50),hand='hold',dir=(0,.2,1),z='top',over=takht)},face('hairan',eyes='wide',look=(-.4,.5),mouth='line'),(.10,-.20),PI)],props=[s.dk_.at((-.34,-.72,0),Rz(.5+.2*S_(t*9)),1.35)],W=W,H=H)
            I.append(im)
        return split3(I,W,H,k)
    def lift(s):
        if not hasattr(s,'_lf'):
            T=Thing();T.box(0,.12,0,1.5,.06,2.5,'#6b7089',bevel=.0);[T.box(q*.80,-.02,0,.14,.30,2.5,'#cfd6e2',bevel=.03) for q in(-1,1)];T.box(0,-.02,2.36,1.74,.30,.30,'#cfd6e2',bevel=.03);T.box(0,-.18,2.44,.30,.02,.14,'#1a1030',bevel=0);T.ball(0,-.20,2.51,.045,'#ff5a4a',sub=2,em=1.5);T.box(.45,.06,.9,.14,.04,.40,'#e8ecf4',bevel=.02);[T.ball(.45,.03,1.0+i*.09,.025,'#ffd23a',sub=2,em=.9) for i in range(4)];s._lf=roshan(T,.3)
        return s._lf
    def p1(s,t,T,W,H):
        m=s.m('d1');sn=t<.45;return s.pi(t,W,H,[(0,((.55,-1.9,1.25),(.98,.0,1.18),46,.04))],[('dib',s.dq(t,**{'head':(0,.14*sn*abs(S_(t*14)),.04*m),'hR':dict(p=(.32,.26,1.02),hand='point',dir=(.2,.3,1),z='top')}),face('normal',eyes='dot',brow=(-.02,.15),**talk(m,'flat')),(1.0,.05),PI)],L=s.EV)
    def p2(s,t,T,W,H):
        w=wt('d1','that')-s.t0;m=s.m('d1');return s.pi(t,W,H,[(0,((1.7,-1.5,1.30),(.55,.5,1.08),50,-.05)),(w-.15,((.35,-.75,1.15),(-.02,1.0,.98),42,.05))],[('dib',s.dq(t,**{'head':(.4,-.04,0),'hR':dict(p=(.54,.20,1.02),hand='point',dir=(.9,.4,-.05),z='top')}),face('normal',eyes='dot',look=(-.5,.1),brow=(-.02,.15),**talk(m,'flat')),(1.0,.05),PI)] if t<w-.15 else [],[s.dg(p=(-.05,.98,.74))],L=s.EV)
    def p3(s,t,T,W,H):
        m=s.m('g2');v=max(t-.25,0);p=(.45,1.70);z=1.02-4.9*v*v;hit=z<.76;q=own(p,PI,-.05,.42,0);D=fling(14,(q[0],q[1],.80),max(v-.23,0),2,(.5,1.8),(.6,2.0),(.02,.06),floor=.76);return s.pi(t,W,H,[(0,((.35,-.75,1.35),(.42,1.6,1.26),46,.04))],[('gino',{**khada(t),'hL':dict(p=(-.32,.30,1.14),hand='stop',dir=(-.2,.6,1),z='top'),'hR':dict(p=(.32,.30,1.14),hand='stop',dir=(.2,.6,1),z='top'),'head':(0,.02,.06*m)},face('hairan',eyes='wide',look=(.3,.2),**talk(m,'shout')),p,PI)],[s.glas_().at((q[0],q[1],max(z,.75)),Rx(v*4)) if not hit else tukde(D,('#cfeeff','#ffffff'))],L=s.EV)
    TZ=(.0,.92,.74)
    def q1(s,t,T,W,H):
        u=E3((t-.1)/.7);q=lerp((-.62,1.40,1.06),(-.40,1.22,.94),u);return s.pi(t,W,H,[(0,((-.55,-1.9,1.45),(.10,1.2,1.15),52,.03))],[('dib',s.dq(t,**{'head':(-.2,-.05,0)}),face('ghamand',eyes='dot',look=(.4,.2),mouth='flat'),(-1.20,1.62),PI*1.5-.60),('ruby',{**khada(t+1),'head':(-.3,0,0)},face('hairan',eyes='wide',look=(.5,.1),mouth='line'),(1.95,1.80),PI),('gino',{**khada(t),'hL':dict(p=(-.14,.30,1.10),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.14,.30,1.10),hand='fist',dir=(-.3,.3,1),z='top')},face('dara',eyes='wide',look=(-.5,.3)),(1.15,1.72),PI),('n15h',{**khada(t),'head':(0,-.08,0),'hR':dict(world=(q[0]-.05,q[1]-.02,q[2]-.01),hand='flat',dir=(.4,.6,.2),z='top')},face('khush',eyes='dot',look=(0,.3),mouth='smile'),(.10,1.68),PI)],[s.dg(p=tuple(q),r=.27),s.tz.at(s.TZ)],L=s.EV)
    def q1b(s,t,T,W,H):
        w=wt('n12','put')-s.t0;e=wt('n12','scale')-s.t0;u=min(max((t-w)/(e-w+.15),0),1);z=lerp(.94,.90,E3(u));return s.pi(t,W,H,[(0,((.40,-1.35,1.70),(-.05,1.2,1.06),48,-.04))],[('n15h',{**khada(t),'head':(0,-.12,0),'hR':dict(world=(-.27-.40*(1-E3(u)),1.18,z+.08),hand='flat',dir=(.5,.4,.1),z='top'),'hL':dict(world=(.27-.40*(1-E3(u)),1.18,z+.08),hand='flat',dir=(-.5,.4,.1),z='top')},face('khush',eyes='dot',look=(0,.4),mouth='line'),(.0,1.72),PI)],[s.dg(p=(-.40*(1-E3(u)),1.22-.27*E3(u),z),r=.27),s.tz.at(s.TZ)],L=s.EV)
    def q2(s,t,T,W,H):
        w=wt('n13','scale')-s.t0-.12;u=float(inn(min(max((t-w)/.10,0),1),1));z=lerp(.92,.745,u);tz=s.tz.at((0,0,0));v,a=tz;v=v.copy();v[:,:,2]*=1-.93*u;v[:,:,:2]*=1+.35*u;v[:,:,:3]+=np.array(s.TZ);im=s.pi(t,W,H,[(0,((.65,-.75,1.15),(-.12,1.05,.96),48,.05))],[('dib',{**khada(t),'hL':dict(p=(-.02,.30,.76),hand='hold',dir=(0,.2,1),z='top',over=takht)},face('hairan',look=(.4,.3)) if t>w else face('normal',eyes='dot',look=(.4,.2),mouth='flat'),(-.85,1.75),PI*1.5-.55)],[s.dg(p=(0,.95,z),r=.27),(v,a),tukde(fling(16,(0,.9,.78),max(t-w,0),2,(.5,2.),(.6,2.4),(.02,.06)),('#8fd0ff','#ffffff')) if t>w else None],L=s.EV,shake_=.08*math.exp(-6*max(t-w,0))*(t>w));return s.pop3(im,(0,.8,.86),t-w,380)
    def tod(s,z):
        """broken hole in the top of the counter"""
        if not hasattr(s,'_td'):
            T=Thing();T.cyl(0,0,0,.40,.006,'#2a1530',n=24);r=np.random.default_rng(4);[T.box(math.cos(a)*.40,math.sin(a)*.40,-.0,r.uniform(.10,.2),.07,.03,'#fff6e6','wood',.006,rz=a+r.uniform(-.5,.5),ry=r.uniform(-.5,.2)) for a in np.linspace(0,2*PI,16,endpoint=False)];s._td=T
        return s._td.at((0,.93,z))
    def q3(s,t,T,W,H):
        w=wt('n13','counter')-s.t0-.14;u=min(max((t-w)/.14,0),1);z=.745-.75*inn(u,2);b=t>w;D=fling(30,(0,.8,.80),max(t-w,0),6,(.8,3.),(1.,3.4),(.05,.16));im=s.pi(t,W,H,[(0,((-.9,-1.6,1.20),(0,.95,.90),52,-.06))],[('ruby',chaunk(t) if b else khada(t),face('hairan',eyes='wide',look=(-.4,.4),mouth='o'),(1.70,1.85),PI),('gino',sir_pakad(t),face('hairan',eyes='wide',look=(-.3,.5),mouth='shout'),(.95,1.72),PI),('n15h',{**chaunk(t if b else 9.)} if b else khada(t),face('hairan',look=(0,.6)),(-.1,1.85),PI)],[s.dg(p=(0,.95,z),r=.27) if z>.35 else None]+([s.tod(.744),tukde(D,('#fff6e6','#e5533d','#ffc21a'))] if b else []),L=s.EV,shake_=.12*math.exp(-5*max(t-w,0))*b);return s.pop3(im,(0,.6,.8),t-w,480)
    TH='ghar_raat'
    def te(s,t,W,H,keys,A,props=(),L=None,up=None,**k):return s.go(t,W,H,'tehkhana',L or look('ghar_raat',expo=2.25,k1=2.1,mul=(.97,.92,.92)),keys,A,[up or s.upar.at((-1.2,2.,2.4+1.3))]+list(props),**k)
    CR=(-1.2,.35)
    def q4(s,t,T,W,H):
        w=wt('n13','floor')-s.t0-.10;u=min(max((t-w+.16)/.16,0),1);z=lerp(4.2,.0,inn(u,1.5));b=t>w;D=fling(24,(-1.2,.35,3.3),max(t-w+.20,0),3,(.3,1.6),(-1.,.6),(.05,.18));L=[s.dg(p=(*s.CR,max(z,-.02)),r=.36)] if t>w-.16 else [];cv=[s.dhakkan_()] if t<w-.20 else [];return s.te(t,W,H,[(0,((.9,-3.2,1.3),(-1.0,.5,1.72),70,.06))],[],cv+L+([s.gd.at((*s.CR,.0),k=.62),dhund(dust((*s.CR,.1),t-w,16,.30,spread=1.5),'#d9c8b0',.35)] if b else [])+([tukde(D,('#a07a55','#6b4a30'))] if t>w-.20 else []),shake_=.16*math.exp(-4.5*max(t-w,0))*b,free=True)
    def dhakkan_(s):
        if not hasattr(s,'_dk'):T=Thing();T.box(-1.45,.60,3.36,1.30,1.40,.06,'#7a4c2c','wood',.0);s._dk=T.at()
        return s._dk
    def r1(s,t,T,W,H):
        A=[];P_=(('dib',-1.42,.98),('gino',-1.08,.42),('ruby',-1.94,.32),('n15h',-1.56,.12))
        for i,(n,x,dz) in enumerate(P_):
            u=float(back(min(max((t+.05-.07*i)/.25,0),1)));A.append((n,{**khada(t+i),'air':1,'lean':.3,'head':(0,-.30,0)},face('hairan',eyes='wide' if i!=3 else 'dot',look=(0,.5),mouth='o' if n!='gino' else 'wavy'),(x,1.70+1.6*(1-u),3.22+dz),PI))
        return s.te(t,W,H,[(0,((-1.15,-1.7,.55),(-1.17,1.1,3.35),50,.03))],A,[dhund([((-1.2+.5*S_(i*2.3),.5+.4*S_(i*1.1),3.2-((t*.5+i*.23)%1.)*2.4),.03) for i in range(9)],'#ffe9c0',.6)],free=True,up=s.upar.at((-1.2,3.4,6.),Rx(PI/2)))
    def r2(s,t,T,W,H):
        a=-.5+.35*t;return s.te(t,W,H,[(0,((3.0*S_(.55+.12*t),-3.3,1.5),(-.7,1.2,1.35),62,.04))],[],[s.dg(p=(*s.CR,-.03),r=.36),s.gd.at((*s.CR,0),k=.62)]+[dhund([((-1.2+.5*S_(i*2.3),.4+.4*S_(i*1.1),3.2-((t*.25+i*.13)%1.)*3),.022) for i in range(14)],'#ffe9c0',.7)],free=True)
    def r3(s,t,T,W,H):
        m=0;p=(.55,-.10);k=.5+.5*S_(t*6);return s.pi(t,W,H,[(0,((.15,-2.0,1.30),(.40,-.1,1.30),48,-.04))],[('gino',{**khada(t),'head':(-.45,.08,.05),'hL':dict(p=(-.26,.14,1.36),hand='flat',dir=(.4,.1,1),z='top')},face('dara',eyes='dot',look=(.7,-.4),mouth='wavy'),p,PI),('dib',{**s.dq(t),'head':(-.35,.08,0)},face('bore',eyes='half',look=(.6,-.3),mouth='flat'),(-.55,-.15),PI)],L=s.EV)
    def s1(s,t,T,W,H):return s.te(t,W,H,[(0,((-2.9,-2.9,1.25),(.2,2.2,1.45),64,-.05))],[],[s.dg(p=(*s.CR,-.03),r=.36),s.gd.at((*s.CR,0),k=.62)],free=True)
    # ---------------------------------------------------------------- the lids
    def lid(s,a,b=None,c_=None):
        k=('_l',a,b,c_)
        if k not in s.cache:s.cache[k]=lid_card(a,b,c_)
        return s.cache[k]
    def par(s,im,tex,x,z,w=.56,y=2.62,rot=0.,shade=1.):
        c0,s0=math.cos(rot),math.sin(rot);q=lambda a,b:(x+a*c0-b*s0,y,z+a*s0+b*c0);h=w/2;return chipka(s,im,tex,[q(-h,h),q(h,h),q(h,-h),q(-h,-h)],shade)
    def t1(s,t,T,W,H):
        x=lerp(2.6,1.3,min(t/1.6,1));w=.8 if t<1.6 else 0.;return s.te(t,W,H,[(0,((-1.6,-3.0,1.35),(1.0,.8,1.20),56,.05))],[('ruby',{**chal(t*1.2+.3,w),'head':(-.3+.4*S_(t*1.5),.10,0)},face('hairan',eyes='wide',look=(.3*S_(t*2),-.3),mouth='o',k=.5),(x+.75,.35),PI*.5+.7),('n15h',{**chal(t*1.2,w),'head':(-.2+.4*S_(t*1.3),.10,0)},face('hairan',eyes='wide',look=(-.3*S_(t*2),-.3),mouth='o',k=.5),(x,.05),PI*.5+.8)],[])
    def t2(s,t,T,W,H):
        a=-.9+.55*t;return s.te(t,W,H,[(0,((.1,-2.4,1.0),(3.4*S_(a),2.2*C(a)+.2,1.75),66,.05))],[('n15h',{**khada(t),'head':(-a*.8,.20,0)},face('hairan'),(.0,-.75),2*PI)],[],free=True)
    def t3(s,t,T,W,H):
        w=wt('n16','number')-s.t0;z0=1.45;L=((212,-.62),(213,.0),(214,.62));u=E3((t)/max(T,.1));im=s.te(t,W,H,[(0,((-.75,.55,1.45),(-.25,2.6,1.45),56,-.03)),(w-.15,((.12,1.25,1.45),(.02,2.6,1.45),46,.03))],[],[],free=True)
        for i,(n,x) in enumerate(L):im=s.par(im,s.lid(f'DAY {n}',f'{n} LB','NOT YET' if False else None),x,z0+.02*(-1)**i,rot=.03*(-1)**i)
        return im
    def u1(s,t,T,W,H):
        m=s.m('k5');im=s.te(t,W,H,[(0,((-1.0,.55,1.35),(-.30,2.3,1.38),52,.04))],[('n15h',{**khada(t),'head':(.10,.02,.04*m),'hR':dict(p=(.18,.50,1.30),hand='point',dir=(0,1,.1),z='top')},face('hairan',eyes='dot',look=(.6,-.1),**talk(m,'line')),(-.62,1.85),PI*1.5-.30)],[]);
        return s.par(im,s.lid('DAY 1','1 LB'),.52,1.45,.60)
    def u1b(s,t,T,W,H):
        im=s.te(t,W,H,[(0,((.55,.65,1.42),(.62,2.6,1.45),48,-.04))],[],[],free=True)
        for n,x in((29,.0),(30,.64),(31,1.28)):im=s.par(im,s.lid(f'DAY {n}',f'{n} LB'),x,1.45,.60,rot=.02*(-1)**n)
        return im
    def u2(s,t,T,W,H):
        m=s.m('r5');p=(1.45,1.35);im=s.te(t,W,H,[(0,((.9,-.75,1.30),(1.42,1.3,1.26),46,.04))],[('ruby',{**khada(t),'head':(0,-.10,0),'hL':dict(p=(-.26,.34,.96),hand='fist',dir=(.2,.2,1),z='top'),'hR':dict(p=(.26,.34,.96),hand='fist',dir=(-.2,.2,1),z='top')},face('hairan',eyes='wide',look=(0,.5),mouth='o'),p,PI)],[]);return im
    def u2b(s,t,T,W,H):
        m=s.m('r5');p=(1.45,1.35);w=wt('r5','forty-nine')-s.t0 if any(q[0]=='r5' and q[1].startswith('forty') for q in[]) else 1.0;im=s.te(t,W,H,[(0,((1.35,-.75,1.25),(1.44,1.3,1.10),48,-.03))],[('ruby',{**khada(t),'head':(-.3,-.02,.04*m),'hL':dict(p=(-.37,.36,.80),hand='fist',dir=(.2,.2,1),z='top'),'hR':dict(p=(.37,.36,.80),hand='fist',dir=(-.2,.2,1),z='top')},face('hairan',eyes='wide',look=(.4,.1),**talk(m,'o')),p,PI)],[])
        return s.par(im,s.lid('DAY 3,649','3,649 LB'),p[0]+.0,.79,.46,p[1]-.36)
    def dikh(s,t,W,H,n,x,z,keys,big=.62):
        im=s.te(t,W,H,keys,[],[],free=True)
        for i,(q,dx,dz) in enumerate(((n-1,-.66,0),(n,0,0),(n+1,.66,0),(n-37,-.33,.66),(n+38,.33,.66),(n-61,-.33,-.66),(n+60,.33,-.66))):im=s.par(im,s.lid(f'DAY {q:,}',f'{q:,} LB','NOT YET'),x+dx,z+dz,big,rot=.025*(-1)**i)
        return im
    def v1(s,t,T,W,H):return s.dikh(t,W,H,820,.0,1.55,[(0,((.45,.35,1.55),(.0,2.6,1.50),50,.05))])
    def v2(s,t,T,W,H):m=S_(t*5);return s.pi(t,W,H,[(0,((2.9,-.1,.70),(2.2,2.4,1.25),52,-.05))],[('n5h',{**ishara((.25,.6,.9),'R',t,.95),'head':(0,.24,0)},face('khush',eyes='dot',look=(0,-.6),mouth='o'),(2.05,1.75),2*PI-.45)],[],L=look('ghar_shaam',sat=.75,vig=.45))
    def v3(s,t,T,W,H):return s.dikh(t,W,H,41,.0,1.45,[(0,((.05,1.15,1.35),(.0,2.6,1.38),44,.02))])
    def v4(s,t,T,W,H):return s.pi(t,W,H,[(0,((1.5,.05,.95),(2.2,2.4,1.45),52,.05))],[('n11h',{**ishara((.10,.6,.9),'R',t,.95),'head':(0,.22,0)},face('khush'),(2.25,1.80),2*PI-.10)],[],L=look('ghar_shaam',sat=.75,vig=.45))
    def v5(s,t,T,W,H):return s.dikh(t,W,H,2190,.0,1.45,[(0,((-.05,1.05,1.35),(.0,2.6,1.38),44,-.02))])
    def v6(s,t,T,W,H):u=float(E3(t/max(T,.1)));return s.dikh(t,W,H,2920,.0,1.55,[(0,((.1,lerp(1.0,-3.2,u),1.5),(.0,2.6,1.55),58,.0))])
    def v7(s,t,T,W,H):
        im=s.te(t,W,H,[(0,((0,.95,1.45),(0,2.6,1.45),44,0))],[],[],free=True);return s.par(im,s.lid('DAY 3,649','3,649 LB','NOT YET'),0,1.45,.76+.03*t)
    # ---------------------------------------------------------------- it was never the weather
    NW=(.35,.55);GS=(3.62,1.35,.88)
    def w1(s,t,T,W,H):m=s.m('k6');u=E3(t/.4);return s.te(t,W,H,[(0,((.75,-1.45,1.30),(.36,.5,1.25),44,.03))],[('n15h',{**khada(t),'head':(-.10*(1-u),-.04,.03*m)},face('dukhi',eyes='dot',look=(.4,-.1),**talk(m,'frown')),s.NW,PI+.9*(1-u)-.15)],[])
    def w2(s,t,T,W,H):
        m=s.m('g3');w=.55;u=E3(t/.7);gp=s.GS;top=own(gp,PI*.5+.55,.44,.14,1.34);ch=own(gp,PI*.5+.55,.02,.36,.86);q=top+(ch-top)*u+0;h=PI*.5+.55;return s.te(t,W,H,[(0,((1.55,-1.35,1.55),(3.45,1.2,2.05),48,-.04))],[('ginon',{**khada(t),'head':(0,-.12*u,.02),'hR':dict(world=tuple(q+[-.05,-.12,.03]),hand='fist',dir=(.4,-.3,.3),z='top'),'hL':dict(p=(-.27,.05,.68))},face('dukhi',eyes='dot',look=(-.3,.4),**talk(m,'line')),gp,h)],[s.th.at(q,Rx(.5*u),.92)],hide=s.RAIL)
    def w3(s,t,T,W,H):m=s.m('k7');return s.te(t,W,H,[(0,((-.25,-1.75,1.25),(.34,.5,1.16),48,.04))],[('n15h',{**bol(t,.6),'head':(-.2,0,.05*m)},face('dukhi',eyes='dot',look=(.5,-.2),**talk(m,'frown')),s.NW,PI-.2)],[])
    def w4(s,t,T,W,H):m=s.m('k7');return s.te(t,W,H,[(0,((.45,-.95,1.30),(.36,.5,1.26),40,-.02))],[('n15h',{**khada(t),'head':(-.05,-.06,.03*m)},face('rona',eyes='cry',look=(.2,0),mouth='talk' if m>.08 else 'wavy',k=m),s.NW,PI)],[])
    def x1(s,t,T,W,H):
        o=wt('n18','mouth')-s.t0;c0=wt('n18','closes')-s.t0;k=(o-.2<t<c0+.05);gp=s.GS;return s.te(t,W,H,[(0,((2.2,-.35,1.95),(3.55,1.3,2.18),44,.03))],[('ginon',{**khada(t),'head':(0,-.02 if k else -.10,0),'hR':dict(p=(.19,.36,.84),hand='fist',dir=(-.4,.3,.3),z='top'),'hL':dict(p=(-.19,.36,.84),hand='fist',dir=(.4,.3,.3),z='top')},face('dukhi',eyes='dot',look=(-.4,.2) if k else (-.2,.6),mouth='o' if k else 'line',k=.5),gp,PI*.5+.55)],[s.th.at(own(gp,PI*.5+.55,.0,.42,.84),Rz(.3)@Rx(.35),.90)],hide=s.RAIL)
    def x2(s,t,T,W,H):
        j=.012*S_(t*31);gp=s.GS;h=PI*.5+.75;return s.te(t,W,H,[(0,((2.35,-.05,1.95),(3.45,1.2,1.90),50,-.04))],[('ginon',{**khada(t),'head':(0,-.55,0),'hL':dict(p=(-.15,.42,.86+j),hand='open',dir=(.1,.8,.6),z='top'),'hR':dict(p=(.15,.42,.86-j),hand='open',dir=(-.1,.8,.6),z='top')},face('dukhi',eyes='dot',look=(0,.7),mouth='line'),gp,h)],[],hide=s.RAIL)
    def x3(s,t,T,W,H):
        x=lerp(-.2,2.6,t/max(T,.1));return s.te(t,W,H,[(0,((-1.9,-2.8,1.35),(1.3,.6,1.15),58,.05))],[('ginon',{**khada(t),'head':(.2,-.15,0)},face('dukhi',eyes='dot',look=(-.3,.4),mouth='line'),s.GS,PI*.5+.5),('ruby',{**khada(t),'head':(-.4,0,0)},face('dukhi',eyes='dot',look=(.5,0),mouth='line'),(-.55,1.3),PI*1.5+.6),('n15h',{**chal(t*1.7,1.),'head':(0,-.18,0)},face('dukhi',eyes='dot',look=(0,.5),mouth='frown'),(x,.0),PI*1.5+.12)],[])
    def x4(s,t,T,W,H):
        y=lerp(1.2,2.62,min(t/1.4,1));w=wt('n18','apron')-s.t0;gone=t>1.38;return s.pi(t,W,H,[(0,((2.3,-1.7,1.25),(3.25,2.3,1.10),50,-.04))],[('n15h',{**chal(t*1.6,.9),'head':(0,-.18,0)},face('dukhi'),(3.32+.20*min(t/1.2,1),y),2*PI-.05)] if not gone else [],[s.girah((3.32+.20*min(t/1.2,1),y),2*PI-.05,.95)] if not gone else [],L=s.EV,o=1.35 if not gone else 1.35*(1-float(E3((t-1.42)/.4)))+.12*S_((t-1.42)*7)*math.exp(-2*(t-1.42)))
    def y1(s,t,T,W,H):
        m=s.m('d2');w=wt('d2','tomatoes')-s.t0;return s.te(t,W,H,[(0,((-.9,-2.6,1.10),(-.85,.3,1.00),50,.02)),(w-.12,((-.75,-1.45,1.10),(-.85,.3,1.10),42,-.02))],[('dib',s.dq(t,**{'hL':dict(p=(-.02,.30,.72),hand='hold',dir=(.0,.2,1),z='top',over=takht),'head':(.15*S_(t*2.2),.0,0),'hR':dict(p=(.12+.02*S_(t*20)*(t>w+.4),.40,.88),hand='hold',dir=(-.3,.4,.8),z='top',over=cheez('kalam'))}),face('normal',eyes='dot',look=(.4*S_(t*2.2),-.1),**talk(m,'flat')),(-.85,.25),PI)],[s.dg(p=(-2.1,.9,-.03),r=.36)])
def slice_(c,r):
    """a slice of pizza in the hand"""
    ink=(.135,.02,.40);c.set_line_join(1);P=lambda q,co:(c.new_path(),c.move_to(q[0][0]*r,q[0][1]*r),[c.line_to(x*r,y*r) for x,y in q[1:]],c.close_path(),c.set_source_rgb(*co),c.fill_preserve(),c.set_source_rgb(*ink),c.set_line_width(.18*r),c.stroke())
    P([(-.6,-2.2),(-.6,2.2),(4.6,0)],(1.,.84,.34));P([(-1.4,-2.4),(-1.4,2.4),(-.4,2.4),(-.4,-2.4)],(.87,.61,.28))
    for x,y in((.6,-.8),(.7,.9),(2.2,.1)):c.new_path();c.arc(x*r,y*r,.55*r,0,7);c.set_source_rgb(.84,.26,.23);c.fill()

MUSIC=dict(raag='khamaj',sa=52,tempo=112,seed='pizza2',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(2,1),(0,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.1,fade_out=.9)
def music(M):
    A=at;w=wt;M.bed('samjhao',0,A('n2')-.2,.50,.65);M.bed('masti',A('n2'),A('pilot')-.4,.40,.55);M.bed('jeet',A('pilot')-.2,A('n3')-.2,.45,.60);M.bed('masti',A('n3'),A('n4')-.2,.50,.70);M.bed('rahasya',A('n4'),A('n5')-.2,.35,.45);M.bed('udaas',A('n5'),A('n6')-.2,.35,.50);M.hit(w('n6','falls')-.03,.55);M.bed('masti',A('n6'),A('r1')-.2,.45,.70);M.bed('rahasya',A('r1'),A('n9')-.2,.35,.50)
    M.bed('masti',A('n9'),A('r4')-.2,.45,.65);M.bed('rahasya',A('r4'),A('n11')-.2,.30,.40);M.bed('jung',A('n11'),A('d1')-.2,.40,.60);M.bed('tanav',A('d1'),w('n13','floor')-.15,.45,.85);M.hit(w('n13','floor')-.02,.65);M.bed('rahasya',A('n14'),A('n16')-.2,.35,.55);M.bed('dar',A('n16'),A('k5')-.2,.35,.60);M.bed('rahasya',A('k5'),A('n17')-.2,.35,.50);M.bed('udaas',A('n17'),A('k6')-.2,.45,.80);M.motif('musicbox',A('k6'),2,.7,48,A('g3')+1.,2);M.bed('udaas',A('k7'),e2-.1,.40,.70);M.hit(A('d2')-.05,.30)
e2=_L['n18'][1]+.6
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1]
    A_('whoosh-fast-soft',w('n1','goes')-.10,.40);[A_('swish-medium',w('n1','spins')+.22*i,.24) for i in range(3)];A_('squish-1',w('n1','down')-.03,.42);A_('whoosh-slow-soft',a('n2')+.6,.34);[A_('clock_tick-1',w('n2','wait')+.42*i,.28) for i in range(4)];A_('pencil-1',w('n2','homework')-.4,.28);A_('dishes-1',w('n2','dinner')-.05,.34)
    A_.amb('wind-2',a('pilot')-.3,e('pilot'),.20);A_('whoosh-fast-soft',w('pilot','passed')-.15,.48);A_('whoosh-slow-soft',a('n3')-.1,.26);A_('squish-1',w('n3','right')+.05,.46);A_('click1',w('n3','second')-.05,.36);[A_('clock_tick-1',w('n3','can')+.4*i,.24) for i in range(4)];[A_('whoosh-fast-soft',w('n3','throw')-.1,.28),A_('whoosh-slow-soft',w('n3','big')-.1,.36)]
    A_.amb('crowd-1',a('n5'),w('n5','this')-.1,.08);A_('bell-1',a('n5')+.10,.24);A_('heartbeat-1',w('n5','nervous')-.05,.40);A_('heartbeat-1',w('n5','weak')-.05,.38);A_('creak2',w('n5','dough')-.05,.30);A_('drip-1',w('n5','sweat')-.03,.30)
    [A_('impactWood_light_00%d'%i,w('n6','knock')+.15*i,.42) for i in range(3)];A_('creak3',w('n6','falls')-.35,.40);A_('impactWood_heavy_000',w('n6','falls')+.28,.75);A_('impact-deep-soft',w('n6','falls')+.28,.50);A_('impactWood_heavy_001',w('n6','behind')+.10,.66)
    A_('applause-1',w('n7','high')+.35,.16);A_('impactSoft_medium_000',w('n7','high')+.30,.60);A_('whoosh-fast-soft',w('n7','find')-.35,.48);A_('splash-1',w('n7','swimming')+.10,.62);A_.amb('bubbles-1',w('n7','swimming')+.3,w('n7','again'),.12);A_('pop-1',a('r1')-.06,.22);A_('swish-medium',a('n8')-.1,.18);A_('sting-minimal-short',a('r3')-.35,.22)
    A_('doorOpen_000',a('n9')+.2,.30);A_('props-shop-bell',a('n9')+.25,.32);A_('click2',w('n9','day')-.04,.32);A_('scratch_001',w('n10','move')-.05,.28);A_('scratch_002',w('n10','tries')-.05,.34);A_('creak1',w('n10','pushes')-.05,.42);A_('creak2',w('n10','feet')-.05,.34);A_('pop-1',a('r4')-.05,.20);[A_('click1',w('k4',q)-.05,.26) for q in('flour','water','salt')]
    A_('props-shop-bell',w('n11','rings')-.10,.60);A_('doorOpen_001',w('n11','small')-.25,.34);A_('impactWood_light_001',w('n11','clipboard')-.05,.40);A_('swish-hard',w('n11','kitchens')-.10,.26);A_('chime-1',w('n11','elevators')-.05,.22);A_('duck-1',w('n11','ducks')-.02,.50);A_('pencil-1',w('d1','weighed')-.05,.26);A_('impact-deep-soft',w('d1','that')-.05,.44)
    A_('porcelain-1',w('n12','little')-.05,.36);A_('impactMetal_heavy_000',w('n13','scale')-.04,.62);A_('debris' if False else 'metalClick',w('n13','scale')+.08,.40);A_('impactWood_heavy_000',w('n13','counter')-.04,.80);A_('creak3',w('n13','counter')+.1,.36);A_('impactWood_heavy_001',w('n13','floor')-.04,.95);A_('impact-deep-soft',w('n13','floor')-.02,.80);A_.debris(w('n13','floor')+.15,.22,26)
    A_('creak2',a('n14')+.2,.26);A_.amb('wind-1',a('n14'),e2,.09,0,80,900);A_('drip-1',a('n15')-.1,.22);A_('impact-deep-soft',w('n16','thousands')-.05,.50);A_('whoosh-slow-soft',w('n16','covering')-.15,.32);[A_('click2',w('n16','number')+.12*i,.22,0,.8) for i in range(3)];[A_('page_turn-1',a('k5')+q,.30) for q in(.1,1.9)];A_('page_turn-1',a('r5')+.3,.34);A_('impact-deep-soft',a('r5')+1.9,.40)
    [A_('impactSoft_medium_00%d'%(i%2),w('n17','yet',i)-.12,.36+.04*i,0,.85) for i in(1,2,3)];[A_('page_turn-1',w('n17','he',i)-.04,.24) for i in(1,2)];[A_('click2',w('n17','thousand')+.09*i,.18,(i%3-1)*.4,.8) for i in range(9)];A_('impact-deep-soft',w('n17','yet',3)-.08,.55)
    A_('heartbeat-1',a('k6')-.4,.34);A_('footstep_wood_001',a('g3')-.4,.30);A_('page_turn-1',a('g3')+.45,.20);A_('heartbeat-1',a('k7')-.25,.30);A_('cloth1',w('n18','looks')-.05,.20);[A_('footstep_wood_00%d'%(i%3),w('n18','walk')-.1+.34*i,.36-.02*i) for i in range(7)];A_('doorClose_001',e('n18')-.25,.48);A_('drip-2',a('d2')-.75,.32);A_('pencil-1',a('d2')-.35,.26)

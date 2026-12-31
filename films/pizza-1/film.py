import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('pizza_shared','watchman_shared')]
from pz import *
import pscript
at,wt,_L=setup_p(_D);LINES=pscript.lines(1);NAAM='pizza-1'
PLANTS={};NIYAM=dict(shot=(1.,3.2),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
SH=[('a1',0.),('a2',wt('n1','training',1,-.10)),('a3',wt('n1','with',1,-.12)),('b1',at('n2',-.15)),('b2',wt('n2','grandpa',1,-.12)),('b2b',wt('n2','with',1,-.12)),('b3',wt('n2','and',1,-.12)),
 ('c1',at('nurse',-.12)),('c2',at('n3',-.12)),('c3',wt('n3','she',2,-.15)),('c4',wt('n3','she',3,-.12)),('c5',wt('n3','she',4,-.15)),('d1',at('n4',-.12)),('d1b',wt('n4','and',1,-.15)),('d2',at('n5',-.15)),('d3',wt('n5','he',1,-.12)),('d4',wt('n5','then',1,-.12)),('e1',at('g1',-.15)),
 ('f1',at('n6',-.15)),('f2',wt('n6','the',2,-.15)),('f3',at('n7',-.12)),('f4',wt('n7','only',1,-.12)),('g1_',at('k1',-.10)),('g2_',at('g2',-.12)),('g3_',at('k2',-.10)),('g4_',at('g3',-.12)),('g5_',wt('g3','and',1,-.10)),
 ('h1',at('n8',-.12)),('h2',wt('n8','he',2,-.12)),('h3',at('g4',-.12)),('h4',wt('g4','and',1,-.12)),('i1',at('n9',-.12)),('i2',wt('n9','today',1,-.12)),('i3',wt('n9','he',1,-.12)),
 ('j1',at('n10',-.15)),('j2',wt('n10','you',1,-.12)),('j3',wt('n10','and',1,-.10)),('j4',at('k3',-.15)),('j5',at('g5',-.12)),('l1',at('n11',-.12)),('l2',wt('n11','you',2,-.12)),('l3',wt('n11','pepperoni',1,-.12)),('l4',wt('n11','he',1,-.12)),
 ('m1',at('n12',-.15)),('m2',wt('n12','you',1,-.12)),('m3',wt('n12','you',2,-.12)),('m4',wt('n12','you',3,-.12)),('m5',wt('n12','nothing',1,-.12)),('m6',at('g6',-.25)),('n1_',at('n13',-.15)),('n2_',wt('n13','day',2,-.12)),('n3_',wt('n13','and',1,-.12)),('n4_',wt('n13','he',1,-.12)),
 ('o1',at('n14',-.15)),('o2',wt('n14','twelve',1,-.12)),('o3',wt('n14','with',1,-.12)),('p1',at('n15',-.12)),('p2',wt('n15','you',1,-.12)),('p3',wt('n15','and',1,-.12)),('p4',wt('n15','on',1,-.12)),('q1',at('g7',-.12)),('q2',wt('g7','walk',1,-.12)),
 ('r1',at('n16',-.12)),('r2',wt('n16','it',2,-.12)),('r3',wt('n16','it',3,-.12)),('r4',wt('n16','and',1,-.12)),('s1',at('n17',-.15)),('s2',wt('n17','every',1,-.12)),('s3',wt('n17','go',1,-.12)),('s4',at('n18',-.12)),('s5',wt('n18','okay',1,-.12)),('s6',at('k4',-.12)),
 ('t1',at('n19',-.15)),('t2',wt('n19','missis',1,-.15)),('t3',wt('n19','the',2,-.12)),('t4',wt('n19','the',3,-.12)),('u1',at('g8',-.15)),('u2',wt('g8','so',1,-.12)),('v1',at('n20',-.12)),('v2',wt('n20','ten',1,-.12)),('v3',wt('n20','two',1,-.12)),('v4',wt('n20','and',1,-.12)),('w1',at('kow',-.12)),('w2',at('k5',-.10)),('w3',at('g9',-.15))]
END_=round(_L['g9'][1]+.55,2)
G0=(1.05,.02);HB=(-.10,.70,.72)
STOOL=None
class Kahani(PB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();T=Thing();T.cyl(0,0,.26,.20,.05,'#e8b26a','wood',n=24);[T.tube([(math.cos(a)*.13,math.sin(a)*.13,.27),(math.cos(a)*.19,math.sin(a)*.19,0)],.022,'#a8713f',7) for a in np.arange(4)*PI/2+.4];s.stool=T
        T=Thing();T.lathe(0,0,0,[(.022,0),(.030,.03),(.026,.06),(.0,.065)],'#ffffff',n=14);[T.lathe(q*.013,0,-.045,[(.003,0),(.012,.05)],'#fff6e6',n=8) for q in(-1,1)];s.daant=roshan(T,.45)
        T=Thing();T.cyl(0,0,0,.045,.13,'#cfeeff',n=20,bevel=.006);T.cyl(0,0,.125,.046,.008,'#ffffff',n=20);s.glas=roshan(T,.6)
        s.frz=Thing();s.frz.cyl(0,0,0,.95,.10,'#bfe4f7',n=40,bevel=.03);s.frz.cyl(0,0,.09,.80,.03,'#e4f6ff',n=36);[s.frz.cyl(math.cos(i*2.4)*.45*((i+.5)/7)**.5*1.3,math.sin(i*2.4)*.45*((i+.5)/7)**.5*1.3,.11,.12,.02,'#9f8fc0',n=16) for i in range(7)];r=np.random.default_rng(3);[s.frz.lathe(math.cos(a)*.93,math.sin(a)*.93,-.0,[(.0,-.02-r.uniform(.12,.34)),(.05,.0)],'#e4f6ff',n=7) for a in np.linspace(0,2*PI,20,endpoint=False)]
        return P
    # ---------------------------------------------------------------- hook
    def a1(s,t,T,W,H):
        r=.60;j=.02*S_(t*9);p=(-1.02,-.40);return s.pi(t,W,H,[(0,((.5,-4.3,1.5),(.0,.0,.85),56,.05)),(1.05,((-.55,-2.5,.70),(-.62,-.3,.66),56,-.05))],[('gino',{**haath_baandh(t),'head':(.22,-.10,0)},face('khush',eyes='dot',look=(-.6,.5),mouth='smirk'),(1.62,.10),PI),('n6h',{**dhakka(t),'hL':dict(p=(-.16,.42,.86+j),hand='stop',dir=(0,.4,1),z='top'),'hR':dict(p=(.16,.42,.86-j),hand='stop',dir=(0,.4,1),z='top')},face('dard',mouth='grit'),p,PI*1.5+.10)],[s.dough((0,-.35,0),r,Ry(.02*S_(t*9)))])
    def a2(s,t,T,W,H):
        r=.38;p=(0,-.3);w=wt('n1','whole')-s.t0;return s.pi(t,W,H,[(0,((-.9,-3.3,.85),(.05,-.1,1.12),58,-.06)),(w-.1,((-.1,-2.7,.75),(-.05,-.2,1.12),58,.06))],[('gino',{**khada(t),'hR':dict(p=(.05,.30,.98),hand='hold',dir=(-.4,.3,.6),z='top',over=cheez('kalam')),'hL':dict(p=(-.13,.32,.92),hand='hold',dir=(.3,.2,1),z='top',over=cheez('kagaz')),'head':(.1,-.18,0)},face('shaitan',look=(-.3,.6),mouth='smirk'),(1.05,.0),PI),('n11h',{**khada(t),'hR':dict(p=(.60,.06,1.20),hand='flat',dir=(1,.1,.1),z='top'),'hL':dict(p=(-.24,.08,.76),hand='fist',dir=(1,.2,-.2))},face('khush',eyes='dot',look=(.2,0),mouth='smile'),p,PI)],[s.dough((-.62,-.35,1.20*.80+.03),r,Rz(t*.8))])
    def a3(s,t,T,W,H):
        w=wt('n1','pizza')-s.t0;p=(.1,.1);u=back((t-w+.12)/.3) if t>w-.12 else 0;im=s.pi(t,W,H,[(0,((0,-1.95,1.40),(.05,.1,1.28),52,.04)),(w-.1,((.05,-2.0,1.50),(.05,.1,1.20),52,-.03))],[('gino',{**khada(t),'head':(0,.03,.06),'hL':dict(p=(-.36,.44,1.04),hand='flat',dir=(.6,.5,0),z='top'),'hR':dict(p=(.36,.44,1.04),hand='flat',dir=(-.6,.5,0),z='top')},face('khush',eyes=('dot','happy') if t>w+.1 else 'dot',mouth='smirk'),p,PI)],[s.pz.at((p[0],p[1]-.50,1.10),Rx(.62-.25*(1-min(u,1)))@Rz(t*.5),.36*max(.05,u))] if u>.05 else []);return s.pop3(im,(p[0],p[1]-.5,1.1),t-w,520)
    # ---------------------------------------------------------------- hospital
    BP=(.12,.62,.70)
    def hos(s,t,W,H,keys,A,props=(),o=0.,**k):
        D=(3.42,.92);R=Rz(-PI/2);L=[s.gates.setdefault('hd',gate_door('#9fd0e8'))[0].at((3.40,.40,0),R),s.gates['hd'][1].at((3.36,-.08,0),R@Rz(-o))];return s.go(t,W,H,'hospital','ghar_din',keys,A,L+list(props),**k)
    def baby(s,t,f=None,q=None,hR=None):
        z={**zameen(t),'hip':(0,0,-.50),'head':(0,.03,.04*S_(t*1.7)),'hL':dict(p=(-.26,.16,.40),hand='rest'),'hR':hR or dict(p=(.62,.10,.56),hand='flat',dir=(1,.2,.25),z='top')};return ('n0',{**z,**(q or {})},f or face('khush',eyes='dot',blink=blink(t+.7),mouth='smile'),s.BP,PI)
    def bd(s,t=0.,p=None,k=.105):return s.dough(p if p is not None else (s.BP[0]-.32,s.BP[1]-.06,.985),k)
    def b1(s,t,T,W,H):return s.hos(t,W,H,[(0,((-.9,-1.5,1.55),(.10,.62,.98),46,.05))],[s.baby(t,face('normal',eyes='dot',look=(.4*S_(t*2),0),mouth='o',k=.4),hR=dict(p=(.27,.16,.42),hand='rest'))])
    def b2(s,t,T,W,H):
        x=2.95-1.35*E3(t/1.1);w=chal(t*1.3,.8 if x>1.62 else 0);h=PI*.5+.35;hh=PI*.5+.75;return s.nose(s.hos(t,W,H,[(0,((-.4,-3.0,1.55),(1.6,.3,1.05),56,.05))],[('gino',{**w,'head':(-.25,-.03,0),'hL':dict(p=(-.16,.40,.90),hand='flat',dir=(.4,.8,.1),z='top')},face('khush',eyes='dot',look=(-.4,.1),mouth='smile'),(x,-.10),PI*.5+.75),s.baby(t,face('khush',eyes='dot',look=(-.6,-.3),mouth='smile'),hR=dict(p=(.27,.16,.42),hand='rest'))],[s.dough(tuple(own((x,-.10),hh,-.17,.46,1.00)),.10)],o=1.35),'gino',1.) if x<2.7 else s.hos(t,W,H,[(0,((-.4,-3.0,1.55),(1.6,.3,1.05),56,.05))],[('gino',{**w,'head':(-.25,-.03,0),'hL':dict(p=(-.16,.40,.90),hand='flat',dir=(.4,.8,.1),z='top')},face('khush',eyes='dot',look=(-.4,.1),mouth='smile'),(x,-.10),hh),s.baby(t,face('khush',eyes='dot',look=(-.6,-.3),mouth='smile'),hR=dict(p=(.27,.16,.42),hand='rest'))],[s.dough(tuple(own((x,-.10),hh,-.17,.46,1.00)),.10)],o=1.35)
    def b2b(s,t,T,W,H):p=(1.35,-.10);return s.nose(s.hos(t,W,H,[(0,((.95,-2.35,1.45),(1.32,-.1,1.28),46,-.04))],[('gino',{**khada(t),'hR':dict(p=(.13,.36,.96),hand='flat',dir=(1,.3,.1),z='top'),'hL':dict(p=(-.05,.38,.94),hand='flat',dir=(1,.3,.1),z='top')},face('pyaar',eyes='dot',look=(-.2,.1),mouth='smile'),p,PI)],[s.dough((p[0]-.05,p[1]-.40,1.13),.105)],o=0.),'gino')
    def b3(s,t,T,W,H):
        w=wt('n2','dough')-s.t0;u=1. if t>=w+.14 else 0.;a=np.array([.60,.04,1.02]);b=np.array([s.BP[0]-.32,s.BP[1]-.06,.985]);q=lerp(a,b,u)+np.array([0,-.30,-.26])*S_(PI*u);p=(.98,-.06);im=s.hos(t,W,H,[(0,((-.75,-1.95,1.50),(.42,.4,1.18),50,.04)),(w+.15,((-.45,-.85,1.28),(.10,.62,1.02),44,-.05))],[('gino',{**khada(t),'lean':.18,'head':(-.2,-.12,0),'hL':dict(world=(.63,.03,1.02) if u<1 else (.75,.0,1.0),hand='open',dir=(-.8,.3,-.1),z='top')},face('khush',eyes='dot',look=(-.5,.4),mouth='smile'),p,PI*.5+.62),s.baby(t,face('hairan',eyes='wide',look=(-.4,-.2),mouth='o') if u<.95 else face('khush',eyes='dot',mouth='smile'))],[s.bd(p=tuple(q))]);return s.nose(im,'gino') if t<w+.05 else im
    NP=(1.28,.42)
    def c1(s,t,T,W,H):
        m=s.m('nurse');w=wt('nurse','sir')-s.t0;p=(-1.10,.10);return s.hos(t,W,H,[(0,((-.30,-2.1,1.35),(-.85,.1,1.30),46,.04)),(w-.1,((.2,-3.0,1.4),(-.15,.2,1.15),52,-.04))],[('nurse',{**bol(t,.8),'head':(.15 if t>w else -.35,.04,.06*m)},face('khush',eyes='happy' if t<w else 'dot',look=(-.5 if t>w else .4,0),**talk(m,'smile')),p,PI-.2),('gino',{**khada(t),'head':(.3,0,0)},face('normal',eyes='dot',look=(.5,0),mouth='line'),(1.45,.05),PI+.2),s.baby(t)],[s.bd()])
    def khich(s,t,W,H,keys,q,f,p,h,A=(),**k):return s.hos(t,W,H,keys,[('nurse',q,f,p,h),s.baby(t*1.2,face('normal',eyes='dot',look=(-.4,0),mouth='line',blink=blink(t+1.1)))]+list(A),[s.bd()],**k)
    def tug(s,t,two,k=1.,lean=-.18):
        b=np.array([s.BP[0]-.32,s.BP[1]-.06,1.06]);j=.012*S_(t*37)*k;q={**khada(t),'lean':lean,'head':(0,-.05,j*3),'hip':(j,-.05,-.05)};q['hL']=dict(world=tuple(b+[-.10,-.02,.02+j]),hand='fist',dir=(1,0,.1),z='top')
        if two:q['hR']=dict(world=tuple(b+[-.04,-.09,-.04-j]),hand='fist',dir=(1,0,.1),z='top')
        return q
    def c2(s,t,T,W,H):
        w=wt('n3','take')-s.t0;p=(-.80,.16);return s.khich(t,W,H,[(0,((-.25,-2.0,1.35),(-.30,.35,1.12),48,.04))],s.tug(t,False,min(1,max(0,(t-w)*4)),-.02),face('khush',eyes='dot',look=(-.6,.3),mouth='smile') if t<w+.25 else face('hairan',look=(-.6,.3),mouth='o'),p,PI*1.5+.42)
    def c3(s,t,T,W,H):return s.khich(t,W,H,[(0,((.55,-1.55,1.2),(-.38,.35,1.10),48,-.06))],s.tug(t,False,1,-.10),face('dard',mouth='grit'),(-.70,.16),PI*1.5+.42)
    def c4(s,t,T,W,H):return s.khich(t,W,H,[(0,((.15,-1.9,1.05),(-.48,.35,1.14),50,.07))],s.tug(t,True,1.4,-.18),face('dard',mouth='grit',sweat=1),(-.58,.14),PI*1.5+.36)
    def c5(s,t,T,W,H):
        u=E3((t-.10)/.25);q=s.tug(t,True,2.,-.20);q['fR']=dict(world=None,p=(.10,.12+.34*u,.62*u),pitch=.9*u);q['fR'].pop('world');q['hip']=(0,-.14,-.02);return s.khich(t,W,H,[(0,((.3,-2.9,1.15),(-.35,.35,.95),54,-.05))],q,face('gussa',mouth='grit',sweat=1),(-.62,.10),PI*1.5+.30,[('gino',{**haath_baandh(t),'head':(.3,0,0)},face('ghamand',eyes='dot',look=(.6,.1),mouth='smirk'),(1.55,.30),PI)])
    def d1(s,t,T,W,H):return s.hos(t,W,H,[(0,((-.35,-1.05,1.22),(.06,.62,1.02),42,.04))],[s.baby(t,face('khush',eyes='dot',blink=blink(t+2.2),mouth='smile'),{'head':(0,.03,.05)})],[s.bd()])
    def d1b(s,t,T,W,H):u=E3((t-.1)/.3)*(1-E3((t-1.0)/.3));return s.hos(t,W,H,[(0,((.18,-.75,1.10),(.10,.62,1.05),40,-.03))],[s.baby(t,face('neend',eyes='closed' if u>.2 else 'half',mouth='o',k=.25+1.0*u),{'head':(0,.04+.16*u,.03)})],[s.bd()])
    def d2(s,t,T,W,H):p=(1.05,-.02);return s.nose(s.hos(t,W,H,[(0,((.55,-1.65,1.50),(1.02,0,1.50),40,.04))],[('gino',{**khada(t),'head':(.12,-.06,0)},face('normal',eyes='dot',look=(.5,.3),mouth='flat'),p,PI)],[]),'gino')
    def d3(s,t,T,W,H):
        w=wt('n5','tiny')-s.t0;im=s.hos(t,W,H,[(0,((.95,-1.6,1.55),(.35,.5,1.05),46,-.04)),(w-.12,((-.30,-.30,1.16),(-.02,.50,1.00),40,.03))],[s.baby(t,face('khush',eyes='dot',look=(-.5,-.4),mouth='smile'))]+([('gino',{**khada(t),'lean':.10,'head':(-.1,-.15,0)},face('normal',eyes='dot',look=(-.4,.5),mouth='flat'),(1.05,.05),PI*.5+.7)] if t<w-.1 else []),[s.bd()]);return s.nose(im,'gino') if t<w-.1 else im
    def d4(s,t,T,W,H):
        w=wt('n5','flour')-s.t0;u=E3((t-w+.45)/.4)*(1-E3((t-w-.35)/.35));n=s.nz();q=lerp(np.array([.9,-.2,1.35]),n+[.285,-.06,-.055],u);im=s.hos(t,W,H,[(0,((-.10,-.80,1.16),(.12,.62,1.08),40,-.03))],[('gino',{**khada(t),'lean':.25,'hL':dict(world=tuple(q),hand='point',dir=(-.45,1,.0),z='top'),'aage':.6},face('khush'),(.66,.14),PI*.5+.45),s.baby(t,face('khush',eyes='wide' if u>.7 else 'dot',look=(0,.1),mouth='o' if u>.7 else 'smile',k=.5))],[s.bd()]);im=s.nose(im,'n0',1.,t-w) if t>w else im;return s.pop3(im,s.nz(),t-w,170)
    def nz(s):J=s.T['n0'].bones(s.baby(0.)[1],s.BP,PI);return J['head']+np.array([0,-J['kh']*1.0,-.01])
    def naak(s,t):T=Thing();T.ball(0,0,0,.022,'#ffffff',sub=3,sq=(1.2,.5,1.),em=.3);return T.at(s.nz())
    def e1(s,t,T,W,H):
        m=s.m('g1');p=(2.95,.15);return s.nose(s.hos(t,W,H,[(0,((1.1,-1.6,1.35),(2.75,.2,1.40),48,.05))],[('gino',{**haath_hilao(t*.6,'R'),'head':(.3,.02,.05*m)},face('pyaar',eyes='dot',look=(.5,.1),**talk(m,'smile')),p,PI*.5+1.0)],o=1.35),'gino')
    # ---------------------------------------------------------------- five years later
    NJ=(1.72,1.95)
    def f1(s,t,T,W,H):
        w=wt('n6','one')-s.t0;return s.pi(t,W,H,[(0,((-3.0,-3.4,2.3),(.8,1.4,.95),60,.06)),(w-.35,((3.2,.10,1.15),(2.0,2.2,1.10),50,-.05))],[('n5',{**khada(t),'head':(.0,.22,0),'hL':dict(p=(-.10,.24,.82),hand='fist',dir=(.4,.2,.8),z='top'),'hR':dict(p=(.10,.24,.82),hand='fist',dir=(-.4,.2,.8),z='top')},face('chamak',eyes='dot',look=(.2,-.6),mouth='o',k=.5),(2.05,1.95),PI*2-.75 if t>=w-.35 else PI*2-.5),('gino',gun(t),face('khush',eyes='dot',look=(0,.4)),(0,1.62),PI)],[s.dough((0,1.0,.74),.17)])
    def f2(s,t,T,W,H):
        k=1+.03*S_(t*3);im=s.pi(t,W,H,[(0,((1.75,1.10,.95),(2.32,2.8,1.66),46,.07))],[],free=True);x,y=s.px((2.35,2.7,1.6));im=G(im,x,y,900,(1.,.86,.45),.45*k);return FX.sparkle(im,*s.px((2.60,2.6,1.86)),150*abs(S_(t*3))+20,1.,t)
    def f3(s,t,T,W,H):
        w=wt('n7','gino')-s.t0 if False else 1.0;return s.pi(t,W,H,[(0,((3.6,-3.6,1.5),(1.2,1.8,1.25),58,-.05))],[('gino',gun(t+1),face('khush',eyes='dot',look=(0,.4)),(0,1.62),PI),('bibi',{**baitha(t),'head':(.3,0,0)},face('khush',eyes='dot'),(-3.2,.46),PI),('n5',{**khada(t),'head':(0,.2,0)},face('khush'),(1.9,1.9),2*PI-.5)],[s.dough((0,1.0,.74),.17),s.pz.at((-3.2,-.35,.63),k=.30)])
    def f4(s,t,T,W,H):
        u=E3((t-.2)/.5);j=.03*S_(t*11);z=.10*u;return s.pi(t,W,H,[(0,((3.0,.35,.55),(2.18,2.5,1.28),52,.06))],[('n5',{**khada(t),'hip':(0,0,z),'fL':dict(p=(-.09,0,z*.8),pitch=.6*u),'fR':dict(p=(.09,0,z*.8),pitch=.6*u),'head':(0,.24,0),'hR':dict(p=(.36,.20,1.42+z+j),hand='open',dir=(0,.2,1),z='top'),'hL':dict(p=(-.36,.20,1.38+z-j),hand='open',dir=(0,.2,1),z='top')},face('khush'),(2.32,2.28),2*PI-.12)])
    NF=(-.62,.05)
    def g1_(s,t,T,W,H):m=s.m('k1');p=(1.55,1.75);return s.pi(t,W,H,[(0,((1.15,-.05,.95),(1.62,1.8,.90),44,.04))],[('n5',{**ishara((.62,-.45,.85),'L',t,.9),'head':(-.1,.05,.08*m)},face('khush',eyes='dot',**talk(m,'smile')),p,PI)])
    def g2_(s,t,T,W,H):m=s.m('g2');return s.pi(t,W,H,[(0,((-.45,-.9,1.35),(-.02,1.6,1.42),44,-.04))],[('gino',{**gun(t),'head':(-.25,-.02,.04*m)},face('khush',eyes='dot',look=(.4,.2),**talk(m,'smirk')),(0,1.62),PI)],[s.dough((0,1.0,.74),.17)])
    def g3_(s,t,T,W,H):
        m=s.m('k2');u=E3(t/.28);p=(.62,1.66,.31*u);return s.pi(t,W,H,[(0,((.95,-.75,1.10),(.50,1.6,1.10),46,.05))],[('gino',{**gun(t),'head':(-.3,0,0)},face('khush',eyes='dot',look=(.6,.3)),(-.30,1.66),PI),('n5',{**khada(t),'hL':dict(p=(-.17,.36,.74),hand='flat',dir=(.3,.8,0),z='top'),'hR':dict(p=(.17,.36,.74),hand='flat',dir=(-.3,.8,0),z='top'),'head':(.3,.08,.06*m)},face('khush',eyes='wide',look=(-.5,-.3),**talk(m,'o')),p,PI)],[s.dough((-.30,1.0,.74),.17),s.stool.at((.62,1.66,0))])
    def g4_(s,t,T,W,H):m=s.m('g3');return s.pi(t,W,H,[(0,((-1.0,-.35,1.25),(-.24,1.66,1.42),44,-.04))],[('gino',{**gun(0),'head':(-.28,-.02,.03*m)},face('normal',eyes='dot',look=(.6,.3),**talk(m,'line')),(-.30,1.66),PI)],[s.dough((-.30,1.0,.74),.17)])
    def g5_(s,t,T,W,H):
        m=s.m('g3');return s.pi(t,W,H,[(0,((.18,-1.5,1.30),(.16,1.6,1.15),48,.04))],[('gino',{**khada(t),'head':(-.35,-.05,0),'hL':dict(p=(-.20,.30,1.04+.03*m),hand='point',dir=(-.2,.3,1),z='top')},face('khush',eyes='dot',look=(.6,.3),**talk(m,'smile')),(-.30,1.66),PI),('n5',{**khada(t),'hL':dict(p=(-.17,.36,.74),hand='flat',dir=(.3,.8,0),z='top'),'hR':dict(p=(.17,.36,.74),hand='flat',dir=(-.3,.8,0),z='top'),'head':(.35,.08,0)},face('chamak',eyes='dot',look=(-.6,-.3),mouth='smile'),(.62,1.66,.31),PI)],[s.dough((-.30,1.0,.74),.17),s.stool.at((.62,1.66,0))])
    # ---------------------------------------------------------------- day one
    def h1(s,t,T,W,H):
        w=wt('n8','ties')-s.t0;p=(-.05,-.35);j=.03*S_(t*14)*(t>w);im=s.pi(t,W,H,[(0,((-.7,-3.0,1.0),(.0,-.2,.85),50,.05)),(w-.15,((1.3,-2.5,1.0),(.05,-.15,.98),48,-.05))],[('gino',{**khada(t),'hip':(0,-.12,-.26),'lean':.22,'head':(0,-.2,0),'hL':dict(p=(-.10+j,.42,.62),hand='fist',dir=(.7,.3,0),z='top'),'hR':dict(p=(.10-j,.42,.62),hand='fist',dir=(-.7,.3,0),z='top')},face('khush',eyes='dot',look=(0,.6)),(p[0]+.05,p[1]+.55),PI),('n5a',{**khada(t),'side':j,'hL':dict(p=(-.32,.02,.76),hand='rest'),'hR':dict(p=(.32,.02,.76),hand='rest')},face('chamak',eyes='dot',mouth='smile'),p,PI)],[]);return ginti(im,1,1,t)
    def h2(s,t,T,W,H):
        w=wt('n8','hat')-s.t0;u=min(max((t-w+.35)/.30,0),1);p=(-.05,-.35);on=u>=1;L=[];z0=1.42
        if not on:L=[s.th.at((p[0],p[1]-.02,lerp(1.24,.98,inn(u,2))),k=.98)]
        q={**khada(t),'head':(0,-.02+.16*(on)*math.exp(-6*max(t-w,0)),0)};f=face('khush',eyes='dot',look=(0,-.7),mouth='smile') if not on else face('khush',eyes='squeeze' if t<w+.35 else 'happy',mouth='smile' if t<w+.35 else 'open')
        return s.pi(t,W,H,[(0,((.45,-2.55,1.0),(-.02,-.1,.98),50,.04)),(w+.02,((-.25,-1.75,.80),(-.05,-.35,.80),46,-.04))],[('gino',{**khada(t),'hip':(0,-.1,-.22),'lean':.12,'head':(0,-.15,0),**({'hR':dict(world=(p[0]+.19,p[1]-.02,lerp(1.27,1.0,inn(u,2))),hand='hold',dir=(-.3,.3,-.6),z='top'),'hL':dict(world=(p[0]-.19,p[1]-.02,lerp(1.27,1.0,inn(u,2))),hand='hold',dir=(.3,.3,-.6),z='top')} if not on else {})},face('khush',eyes='dot',look=(0,.6)),(p[0]+.05,p[1]+.46),PI),('n5h' if on else 'n5a',q,f,p,PI)],L,free=t>w+.02)
    def h3(s,t,T,W,H):
        m=s.m('g4');w=wt('g4','never')-s.t0;r2=wt('g4','apron')-s.t0;p=(.25,-.1);return s.pi(t,W,H,[(0,c(p,-10,2.0,1.35,1.42,44,.04)),(w-.12,c(p,14,1.65,1.4,1.46,42,-.04))],[('gino',{**khada(t),'head':(0,-.04,.05*m),'hR':dict(p=(.30,.30,1.20+.02*m),hand='peace' if t<w else 'point',dir=(0,.2,1) if t<w else (-.1,.4,1),z='top')},face('gussa',eyes='dot',brow=(-.04,.22),**talk(m,'flat')),p,PI)])
    def h4(s,t,T,W,H):
        m=s.m('g4');w=wt('g4','practice')-s.t0;p=(-1.55,1.85);return s.pi(t,W,H,[(0,((-.75,-.75,1.35),(-1.75,2.0,1.25),50,-.05)),(w-.12,((-2.0,.95,1.12),(-2.52,2.5,1.00),42,.05))],[('gino',{**ishara((.95,-.25,-.25),'R',t,1.),'head':(.25,0,.05*m)},face('gussa',eyes='dot',brow=(-.04,.22),**talk(m,'flat')),p,PI)] if t<w-.12 else [],[s.dough((-2.55,2.40,.86),.13)])
    def sh(s,r=.13,**k):return s.dough((-2.55,2.42,.86),r,**k)
    def i1(s,t,T,W,H):return s.pi(t,W,H,[(0,((-1.1,-.6,1.75),(-2.45,2.5,1.15),50,.05))],[],[s.sh()],free=True)
    def i2(s,t,T,W,H):
        w=wt('n9','tomorrow')-s.t0;d=t>w;im=s.pi(t,W,H,[(0,((-2.75,.90,1.05),(-2.35,2.5,1.05),44,-.03))],[],[s.sh(.13 if not d else .137)],free=True);im=FX.flash(im,max(0,.5-abs(t-w)*4)) if abs(t-w)<.13 else im;return ginti(im,2 if d else 1,2 if d else 1,(t-w) if d else t,1330,420,1.35)
    def i3(s,t,T,W,H):p=(-1.35,1.75);k=.5+.5*S_(t*6);return s.pi(t,W,H,[(0,((-1.0,-.55,1.40),(-1.45,1.8,1.42),44,.04))],[('gino',{**khada(t),'head':(.35,.14,.06*S_(t*3)),'hL':dict(p=(-.12,-.18,.70),hand='rest'),'hR':dict(p=(.12,-.18,.70),hand='rest'),'side':.05*S_(t*3)},face('normal',eyes='dot',look=(-.7,-.7),mouth='o',k=.30+.12*k),p,PI)],[s.sh()])
    # ---------------------------------------------------------------- day thirty
    def j1(s,t,T,W,H):p=(-2.15,1.75);return ginti(s.pi(t,W,H,[(0,((-1.0,-.85,1.35),(-2.3,2.2,1.0),52,-.05))],[('n5h',{**khada(t),'head':(-.2,.12,0),'hR':dict(p=(.23,.04,.74),hand='fist'),'hL':dict(p=(-.23,.04,.74),hand='fist')},face('ghamand',eyes='dot',mouth='smirk'),p,2*PI-3.6)],[s.sh(.17)]),30,30,t)
    def j2(s,t,T,W,H):
        w=wt('n10','off')-s.t0;u=E3((t-w+.1)/.35);p=(-2.45,1.84,.30);j=.012*S_(t*40);q=np.array([-2.55,2.36-.20*u,.86-.02*u]);return s.pi(t,W,H,[(0,((-3.9,.35,1.05),(-2.5,2.1,.92),52,.06))],[('n5h',{**kheench(t),'lean':-.30,'hL':dict(world=tuple(q+[-.17,-.08,.12+j]),hand='flat',dir=(0,1,0),z='top'),'hR':dict(world=tuple(q+[.17,-.08,.12-j]),hand='flat',dir=(0,1,0),z='top')},face('gussa',eyes='squeeze',mouth='grit'),p,2*PI-.25)],[s.dough(tuple(q),.17),s.stool.at((-2.45,1.84,0))])
    UT=(-3.2,-.35)
    def j3(s,t,T,W,H):
        w=wt('n10','under')-s.t0;fl=t>w;x,y=s.UT
        if not fl:
            u=inn(min(t/max(w,.1),1),1.6);q=np.array([lerp(-2.45,-2.68,u),lerp(1.55,.35,u),lerp(.70,.05,u)]);p=(q[0]+.02,q[1]+.34);return s.pi(t,W,H,[(0,((-1.0,-1.2,1.0),(-2.5,1.0,.65),54,-.05))],[('n5h',{**khada(t),'lean':.75,'hip':(0,.0,-.12),'head':(0,.25,0),'hL':dict(world=tuple(q+[-.19,-.05,.12]),hand='fist',z='top'),'hR':dict(world=tuple(q+[.19,-.05,.12]),hand='fist',z='top'),'fR':dict(p=(.1,-.25,.12),pitch=.8)},face('hairan',mouth='shout',k=1),p,PI)],[s.dough(tuple(q),.17),s.gd.at((0,0,-9))])
        v=t-w;return s.pi(t,W,H,[(0,((-2.5,-2.75,.85),(x+.05,y-.1,.34),46,.04))],[('n5a',{**khada(t),'hip':(0,0,-.78),'lean':.95,'fL':dict(p=(-.10,-.45,.0)),'fR':dict(p=(.10,-.45,.0)),'head':(0,.62,.06*S_(v*20)*math.exp(-4*v)),'hL':dict(p=(-.26,.36,.06),hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.26,.36,.06),hand='flat',dir=(-.2,1,0),z='top')},face('dard'),(x-.30,y+.02),PI)],[s.dough((x+.34,y-.20,.10*max(0,S_(v*12))*math.exp(-3*v)),.19),s.th.at((x-.75,y+.45,.02),Rz(.5),.9),s.blow(v,(x,y,.1),10,.16)],shake_=.05*math.exp(-6*v))
    def j4(s,t,T,W,H):
        m=s.m('k3');x,y=s.UT;return s.pi(t,W,H,[(0,((x-.05,y-1.95,.30),(x-.08,y-.2,.36),46,-.04))],[('n5a',{**khada(t),'hip':(0,0,-.78),'lean':.95,'fL':dict(p=(-.10,-.45,.0)),'fR':dict(p=(.10,-.45,.0)),'head':(0,.70,.06*m),'hL':dict(p=(-.22,.36,.06),hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.22,.36,.06),hand='flat',dir=(-.2,1,0),z='top')},face('thaka',eyes='dot',look=(.2,-.3),**talk(m,'wavy')),(x-.30,y+.02),PI)],[s.dough((x+.34,y-.20,0),.19),s.th.at((x-.75,y+.45,.02),Rz(.5),.9)],free=True)
    def j5(s,t,T,W,H):
        m=s.m('g5');w=wt('g5',"it's")-s.t0;a=.05*S_(t*9);p=(-.55,1.62);q=own(p,PI,-.02,.40,1.02);return s.pi(t,W,H,[(0,c(p,14,1.95,1.35,1.44,42,.03))],[('gino',{**khada(t),'head':(.30 if t<w-.2 else .05,.03 if t<w else .10,.04*m),'hL':dict(p=(-.06,.40,1.02),hand='fist',dir=(.4,.2,1),z='top'),'hR':dict(p=(.06+a*.6,.40,1.13),hand='fist',dir=(-.7,.3,.2),z='top')},face('normal',eyes='dot',look=(.5,-.6) if t<w else (-.6,-.7),**talk(m,'line')),p,PI)],[s.glas.at((p[0]+.05,p[1]-.44,1.10),Ry(.1*S_(t*9)),1.15)])
    def l1(s,t,T,W,H):
        w=wt('n11','bite')-s.t0;u=E3((t-w+.35)/.3);p=(.35,1.66,.31);h=PI;q=own(p,h,0,.20+.03*(1-u),.47+.27*u);return s.pi(t,W,H,[(0,((.80,-.45,1.15),(.34,1.6,1.08),42,-.04))],[('n5h',{**khada(t),'head':(0,-.08*u,.05),'hL':dict(world=tuple(q+[.15,-.03,-.01]),hand='hold',dir=(-.4,.3,.6),z='top'),'hR':dict(world=tuple(q+[-.15,-.03,-.01]),hand='hold',dir=(.4,.3,.6),z='top')},face('shaitan' if t<w else 'dard',eyes='dot' if t<w else 'squeeze',look=(.6*S_(t*4),0),mouth='open' if u<.9 else 'grit',k=.9),p,h)],[s.dough(tuple(q-[0,.03,.05]),.10),s.stool.at((.35,1.66,0))])
    def l2(s,t,T,W,H):
        w=wt('n11','tooth')-s.t0-.30;v=max(t-w,0);z=.80+max(0,.30-4.8*v*v) if v<.25 else .80+max(0,.10*S_((v-.25)*13))*math.exp(-4*(v-.25));p=(.35,1.66,.31);return s.pi(t,W,H,[(0,((.02,-.45,1.10),(.31,1.3,1.03),44,.05))],[('n5h',{**khada(t),'head':(0,-.22,0),'hL':dict(p=(-.30,.26,.80),hand='flat',dir=(-.4,.4,1),z='top'),'hR':dict(p=(.30,.26,.80),hand='flat',dir=(.4,.4,1),z='top')},face('hairan',eyes='wide',look=(-.1,.8),mouth='o',k=.8),p,PI)],[s.daant.at((.31,1.22,z),Ry(v*9 if v<.25 else .9)@Rx(.4),.55),s.dough((.70,1.12,.745),.10),s.stool.at((.35,1.66,0))],free=True)
    def l3(s,t,T,W,H):
        w=wt('n11','eats')-s.t0;u=E3((t-w+.18)/.40);bow=E3((t-w+.62)/.32)*(1-E3((t-w-.30)/.28));p=(-.35,-.55);g=s.dog(p,PI-.5,t,1.25,pitch=.60*bow);return s.pi(t,W,H,[(0,((.75,-3.6,.75),(-.35,-.6,.46),44,-.05)),(w-.35,((-1.15,-3.0,.55),(-.45,-.6,.46),44,.05))],[],g+([s.dough((-.62,-1.08,.0),.12*(1-.9*u))] if u<.95 else []),free=True)
    def l4(s,t,T,W,H):p=(-.35,-.55);return s.pi(t,W,H,[(0,((-.95,-3.1,.65),(-.36,-.55,.50),42,.03))],[],s.dog(p,PI+.25,t*1.4,1.25,hop=.07*abs(S_(t*7)),fold=.45*abs(S_(t*7)))+[],free=True)
    # ---------------------------------------------------------------- day four hundred
    CP=(0.,.98,.74)
    def cd(s,r=.20,fl=1.,R=np.eye(3)):return s.dough(s.CP,r,R,fl)
    def m1(s,t,T,W,H):return ginti(s.pi(t,W,H,[(0,((-1.5,-1.35,1.55),(0,1.3,1.08),52,.05))],[('gino',{**ishara((-.8,.55,-.75),'L',t,.8),'head':(-.3,-.05,0)},face('khush',eyes='dot',look=(.6,.5),mouth='smirk'),(-.85,1.66),PI),('n6h',{**khada(t),'head':(.1,-.10,0),'hL':dict(p=(-.2,.05,.74),hand='fist'),'hR':dict(p=(.2,.05,.74),hand='fist')},face('ghamand',eyes='dot',look=(0,.5)),(.25,1.66,.31),PI)],[s.cd(.27),s.stool.at((.25,1.66,0))]),400,400,t)
    def m2(s,t,T,W,H):j=.012*S_(t*42);return s.pi(t,W,H,[(0,((.95,-.35,1.15),(.02,1.35,1.08),46,-.05))],[('n6h',{**gun(0),'lean':.30,'hL':dict(p=(-.17,.50,1.20+j),hand='flat',dir=(.1,1,-.2),z='top'),'hR':dict(p=(.17,.50,1.20-j),hand='flat',dir=(-.1,1,-.2),z='top'),'head':(j*4,-.05,0)},face('dard',mouth='grit',sweat=1),(0,1.66,.31),PI)],[s.cd(.27),s.stool.at((0,1.66,0))])
    def m3(s,t,T,W,H):j=.02*S_(t*20);return s.pi(t,W,H,[(0,((-1.25,-.35,1.25),(.0,1.2,1.10),48,.06))],[('n6h',{**khada(t),'lean':.95,'hip':(0,.30,.12),'head':(.1,.35,.25),'hL':dict(p=(-.34,.62,.80),hand='open',dir=(-.6,.3,-.4),z='top'),'hR':dict(p=(.34,.62,.80),hand='open',dir=(.6,.3,-.4),z='top'),'fL':dict(p=(-.12,-.1+j,.10),pitch=.5),'fR':dict(p=(.12,-.1-j,.14),pitch=.5)},face('dard',eyes='squeeze',mouth='wavy'),(0,1.52,.31),PI)],[s.cd(.27)])
    def m4(s,t,T,W,H):
        w=wt('n12','jump')-s.t0;v=max(t-w+.18,0)*2.4;z=abs(S_(v*2.2))*.42;k=1-.18*max(0,1-z*6);p=(0,1.0,.74+.40*k+z);return s.pi(t,W,H,[(0,((.55,-2.0,1.05),(.0,1.0,1.62),60,-.05))],[('n6h',{**khada(t),'air':1,'aage':.32,'squash':1+.12*(z-.15),'hL':dict(p=(-.36,.05,1.10+z*.5),hand='open',dir=(-.6,0,.7),z='top'),'hR':dict(p=(.36,.05,1.10+z*.5),hand='open',dir=(.6,0,.7),z='top')},face('gussa',eyes='squeeze',mouth='grit') if z<.2 else face('hairan',mouth='shout',k=.8),p,PI)],[s.cd(.27*(1+.04*(1-k)*5))])
    def m5(s,t,T,W,H):return s.pi(t,W,H,[(0,((.20,-.55,1.10),(.10,1.4,1.06),46,.02))],[('n6h',{**khada(t),'lean':.10,'side':-.10,'head':(-.15,-.12,.22),'hL':dict(p=(-.25,.40,.80),hand='flat',dir=(.2,1,0),z='top')},face('thaka',eyes='half',look=(-.4,.3),mouth='flat'),(.52,1.62,.31),PI)],[s.cd(.27),s.stool.at((.52,1.62,0))])
    def m6(s,t,T,W,H):
        w=wt('g6','this')-s.t0;m=s.m('g6');u=float(out((t-w)/.10,2));im=s.pi(t,W,H,[(0,((-.95,-.85,1.35),(-.15,1.35,1.18),48,-.04)),(w-.10,((-.45,-1.05,1.30),(.12,1.35,1.08),52,.05))],[('gino',{**khada(t),'lean':.16,'head':(0,-.12,.03*m),'hR':dict(world=(0.,1.02,1.22-.36*u),hand='fist',dir=(0,.1,-1),z='top')},face('khush',eyes='dot',look=(0,.4),**talk(m,'smirk')),(-.12,1.66),PI),('n6h',{**khada(t),'head':(.3,-.1,0),'hip':(0,0,.05*S_(PI*min(max((t-w)/.25,0),1)))},face('hairan',look=(-.6,.2)) if t>w else face('thaka',eyes='half',look=(-.4,.1),mouth='flat'),(.80,1.62,.31),PI)],[s.cd(.27,1-.80*u),s.stool.at((.80,1.62,0)),s.blow(t-w,(0,.98,.80),12,.13)],shake_=.09*math.exp(-7*max(t-w,0))*(t>w));return s.pop3(im,(0,.7,.85),t-w,420)
    def n1_(s,t,T,W,H):
        w=wt('n13','both')-s.t0;u=float(out((t-w)/.12,2));z=1.30-.42*u;return ginti(s.pi(t,W,H,[(0,((.85,-.75,1.25),(.0,1.35,1.12),46,-.05))],[('n6h',{**khada(t),'lean':.18*u,'head':(0,-.1,0),'hL':dict(world=(.14,1.02,z),hand='flat',dir=(-.2,.7,-.3),z='top'),'hR':dict(world=(-.14,1.02,z),hand='flat',dir=(.2,.7,-.3),z='top')},face('gussa',eyes='dot',mouth='grit') if u<.5 else face('khush',eyes='dot',mouth='smile'),(0,1.66,.31),PI)],[s.cd(.30,1-.76*u),s.stool.at((0,1.66,0)),s.blow(t-w,(0,.98,.80),12,.13)],shake_=.06*math.exp(-7*max(t-w,0))*(t>w)),700,700,t)
    def n2_(s,t,T,W,H):
        w=wt('n13','one',2)-s.t0;u=float(out((t-w)/.10,2));z=1.34-.46*u;return ginti(s.pi(t,W,H,[(0,((-.85,-.75,1.25),(.0,1.35,1.14),46,.05))],[('n8h',{**khada(t),'lean':.08*u,'head':(.1,0,0),'hR':dict(world=(-.04,1.02,z),hand='flat',dir=(.2,.7,-.3),z='top'),'hL':dict(p=(-.24,.05,.74),hand='fist',dir=(1,.2,-.2))},face('ghamand',eyes='dot',look=(.1,0),mouth='smirk'),(0,1.66,.34),PI)],[s.cd(.34,1-.76*u),s.stool.at((0,1.66,.03)),s.blow(t-w,(0,.98,.80),12,.14)],shake_=.08*math.exp(-7*max(t-w,0))*(t>w)),1000,1000,t)
    def n3_(s,t,T,W,H):
        w=wt('n13','nose')-s.t0;p=(-.10,-.35);u=E3((t-w+.45)/.4)*(1-E3((t-w-.25)/.3));J=s.T['n8h'].bones(khada(0.),p,PI);n=J['head']+np.array([0,-J['kh'],0]);q=lerp(np.array([.42,-.62,.86]),n+[.05,-.06,0],u);im=s.pi(t,W,H,[(0,((-.65,-2.6,1.15),(.18,-.3,1.06),48,.04))],[('gino',{**khada(t),'hip':(0,0,-.26),'lean':.10,'head':(.2,-.1,0),'hR':dict(world=tuple(q),hand='point',dir=(-.9,.1,0),z='top'),'aage':.6},face('pyaar',eyes='dot',look=(-.5,.3),mouth='smile'),(.62,-.15),PI-.25),('n8h',{**khada(0.),'hL':dict(p=(-.27,.05,.68)),'hR':dict(p=(.27,.05,.68))},face('khush',eyes='dot' if u<.7 else 'squeeze',look=(.3,-.1),mouth='smile'),p,PI)],[]);im=s.nose(im,'n8h',1.,t-w) if t>w else im;return s.pop3(im,n,t-w,200)
    def n4_(s,t,T,W,H):
        p=(-.10,-.35);J=s.T['n8h'].bones(khada(0.),p,PI);n=J['head']+np.array([0,-J['kh'],0]);return s.nose(s.pi(t,W,H,[(0,((.10,-2.6,1.10),(.16,-.3,1.04),48,-.03))],[('gino',{**khada(t),'hip':(0,0,-.26),'head':(.25,-.05,.04*S_(t*2)),'hR':dict(p=(.26,.12,1.02),hand='rest',dir=(.6,.2,-.2),z='top')},face('pyaar',eyes='dot',look=(-.5,.4),mouth='smile'),(.42,-.10),PI),('n8h',{**khada(0.)},face('hasna',eyes='happy'),p,PI)],[]),'n8h')
    # ---------------------------------------------------------------- the boxes
    GU=(('chacha',-3.9),('bibi',-1.3),('bhai',1.3),('lili',3.9))
    def guests(s,t,f=None,q=None,only=None):return [(n,{**baithe(t+i),'head':(.10*S_(t+i),0,0),**((q or {}).get(n,{}))},(f or face('khush',eyes='dot',blink=blink(t+i))),(x,2.0),PI) for i,(n,x) in enumerate(s.GU) if only is None or n in only]
    def kh(s,t,W,H,keys,A,props=(),**k):return s.go(t,W,H,'khana','ghar_din',keys,A,list(props),**k)
    def dh(s,ph,lean=0.,k=.85,front=False):
        g=dict(hL=dict(p=(-.40,.34,.66),hand='hold',dir=(.35,.9,.1),z='top'),hR=dict(p=(.40,.34,.66),hand='hold',dir=(-.35,.9,.1),z='top')) if front else {};return {**chal(ph,k),'lean':.02,'side':lean,'hL':dict(p=(-.17,.42,.555),hand='flat',dir=(.2,1,.0),z='mid'),'hR':dict(p=(.17,.42,.555),hand='flat',dir=(-.2,1,.0),z='mid'),**g}
    def carry(s,t,x,y=-.35,h=PI*1.5,n=12,lean=0.,k=.80,who='n8h',ph=None,f=None,side=0.):
        """nico with the tower of boxes, walks along x"""
        q=s.dh(ph if ph is not None else t*1.5,side,front=abs(math.sin(h))<.5);z=s.T[who].size;b=own((x,y),h,0,(.52 if abs(math.sin(h))>.5 else .42)*z,.60*z+.02);return (who,q,f or face('khush',eyes='dot',look=(.2,-.2),mouth='line'),(x,y),h),s.tower(b,n,lean,h-PI*1.5,k)
    def o1(s,t,T,W,H):x=-2.6+1.15*t;a,b=s.carry(t,x);return ginti(s.kh(t,W,H,[(0,((-1.2,-3.9,1.35),(-1.0,.3,1.05),58,.04))],[a]+s.guests(t),b),1096,1096,t)
    def o2(s,t,T,W,H):x=-1.0+1.0*t;a,b=s.carry(t+2,x);return s.kh(t,W,H,[(0,((x*.4+.1,-2.7,.80),(x*.6+.05,.0,1.25),56,-.06))],[a]+s.guests(t,only=('bibi','bhai')),b)
    def o3(s,t,T,W,H):x=.0+.8*t;a,b=s.carry(t+4,x,f=face('dara',eyes='dot',look=(.2,.6),mouth='wavy'));a_=t*3.4;dx=x+.05+.62*C(a_);y=-.35+.40*S_(a_);vx,vy=.8-2.1*S_(a_),1.36*C(a_);return s.kh(t,W,H,[(0,((x+.75,-3.0,.55),(x+.10,-.35,.62),56,.06))],[a]+s.guests(t,only=('bhai','bibi')),b+s.dog((dx,y),math.atan2(-vx,vy),t*1.5,.72,run=1.),free=True)
    def p1(s,t,T,W,H):
        w=wt('n15','left')-s.t0;l=-.45*float(E3((t-w+.35)/.5));a,b=s.carry(t*.3,.9,lean=l,ph=0.,f=face('dara',eyes='wide',look=(-.2,-.7),mouth='wavy'),h=PI,n=12);return s.kh(t,W,H,[(0,((.5,-3.3,.85),(.85,-.2,.95),54,.04))],[a]+s.guests(t,face('normal',eyes='dot',look=(-.2,.2),mouth='o'),only=('bhai','bibi')),b)
    def p2(s,t,T,W,H):
        l=-.45+1.75*float(E3((t-.05)/.6));a,b=s.carry(t*.3,.9,lean=l,ph=0.,f=face('dard',mouth='grit'),h=PI,n=12,side=.18*float(E3(t/.5)));return s.kh(t,W,H,[(0,((1.3,-3.0,.95),(1.0,-.2,1.05),54,-.08))],[a]+s.guests(t,face('hairan',look=(0,.2)),only=('bhai','lili','bibi')),b)
    def p3(s,t,T,W,H):
        r=np.random.default_rng(4);L=[]
        for i in range(12):
            v0=r.uniform(-3.6,3.2);a0=np.array([.05+(.75 if v0>0 else -.65)+.03*i*(1 if v0>0 else -1),-.6,.55+.06*i]);v=np.array([v0,r.uniform(.6,2.2),r.uniform(2.2,4.6)]);q=a0+v*t+np.array([0,0,-4.6*t*t]);q[2]=max(q[2],.03);L.append((s.pz.at(q,Rz(t*4+i)@Rx(t*3*(i%3-1)),.27) if i%2 else s.db_.at(q,Rz(t*5+i)@Rx(t*4*(i%3-1)),.8)))
        return s.kh(t,W,H,[(0,((.2,-4.0,1.5),(.0,.8,1.15),62,.07))],[('n8h',{**chaunk(t)},face('hairan',mouth='shout',k=1),(.05,-.40),PI)]+s.guests(t,face('hairan',look=(0,-.5),mouth='shout'),{n:{'hL':dict(p=(-.30,.20,1.15),hand='stop',dir=(-.3,.3,1),z='top'),'hR':dict(p=(.30,.20,1.15),hand='stop',dir=(.3,.3,1),z='top')} for n,_ in s.GU}),L+(s.sarp(s.guests(t,face('hairan',look=(0,-.5),mouth='shout'))) if t>.55 else []))
    def sarp(s,A,t=0.):
        """a pizza on every head"""
        L=[]
        for i,a in enumerate(A):
            T_=s.T[a[0]];J=T_.bones(a[1],a[3],a[4]);L.append(s.pz.at(J['head']+np.array([.02*(-1)**i,-.03,J['kh']*(.92 if T_.hair not in('curly','afro') else 1.12)]),Rz(i)@Rx(.16*(-1)**i)@Ry(.14*(-1)**i),.36))
        return L
    def p4(s,t,T,W,H):
        A=s.guests(t*.6,face('bore',eyes='half',look=(0,0),mouth='flat'));w=.62;return s.kh(t,W,H,[(0,((-2.9,-1.7,1.35),(-2.6,1.9,1.12),62,.04)),(.70,((2.9,-1.7,1.35),(2.6,1.9,1.12),62,-.04))],A[:2] if t<.7 else A[2:],s.sarp(A[:2] if t<.7 else A[2:]))
    def q1(s,t,T,W,H):
        m=s.m('g7');p=(.35,-.45);return s.kh(t,W,H,[(0,((-.15,-2.6,1.05),(.60,-.4,1.12),48,.04))],[('gino',{**khada(t),'hip':(0,0,-.10),'head':(.35,-.08,.03*m),'hR':dict(p=(.40,.24,.86),hand='flat',dir=(.7,.3,-.2),z='top')},face('pyaar',eyes='dot',look=(-.5,.4),**talk(m,'smile')),(1.0,-.30),PI),('n8h',{**khada(t),'head':(-.2,-.18,.05)},face('dukhi',eyes='dot',look=(.4,.2),mouth='frown'),p,PI)],[s.db_.at((-.7,-.2,.0),Rz(.4)),s.pz.at((-1.2,-.6,.01),k=.27)])
    def q2(s,t,T,W,H):
        m=s.m('g7');return s.kh(t,W,H,[(0,((.55,-2.1,1.30),(.95,-.3,1.38),44,-.04))],[('gino',{**khada(t),'side':.13*S_(t*3.2),'hip':(.06*S_(t*3.2),0,-.02),'head':(.2,0,-.10*S_(t*3.2)),'hL':dict(p=(-.30,.28,1.0+.10*S_(t*3.2)),hand='flat',dir=(-.8,.4,0),z='top'),'hR':dict(p=(.30,.28,1.0-.10*S_(t*3.2)),hand='flat',dir=(.8,.4,0),z='top')},face('khush',eyes='dot',look=(-.4,.1),**talk(m,'smile')),(.95,-.30),PI)])
    def naach_(s,t,W,H,x,ln,y=-.45,keys=None,A=None):
        """walks with the wobble; ln = lean -1..1 and the step to the same side"""
        a,b=s.carry(t,x,y,PI,12,.42*ln,ph=t*1.1,side=-.16*ln,f=face('khush',eyes='dot',look=(-.2*ln,-.2),mouth='smile'));return s.kh(t,W,H,keys,[a]+(A or s.guests(t,face('khush',eyes='dot',mouth='smile'),{n:{'side':.10*S_(t*4+i)} for i,(n,_) in enumerate(s.GU)})),b)
    def dance(s,T_):
        """lean and x at film time T_: left and right exactly on the spoken words"""
        L=[(wt('n16','left',1),1.),(wt('n16','right',1),-1.),(wt('n16','dancing'),1.),(wt('n16','nothing'),-.5),(wt('n16','falls'),0.)];S1=[(wt('n16','left',2),1.),(wt('n16','right',2),-1.),(wt('n16','dancing')+.35,1.),(wt('n16','nothing')+.3,0.)]
        l=0.;x=0.
        for a,b in L:u=float(E3((T_-a+.10)/.32));l=l*(1-u)+b*u
        pv=0.
        for a,b in S1:u=float(E3((T_-a+.10)/.40));x=x*(1-u)+b*u
        q_=(l*(1-.75*0),x);return tuple(-x for x in q_)
    def r1(s,t,T,W,H):l,x=s.dance(s.now);return s.naach_(t,W,H,x*1.0,l-x*.6 if abs(l-x)>.05 else l*.4,keys=[(0,((-.1,-3.7,1.0),(.1,.1,1.02),56,.03))])
    def r2(s,t,T,W,H):l,x=s.dance(s.now);return s.naach_(t+2,W,H,x*1.0,l-x*.6 if abs(l-x)>.05 else l*.4,keys=[(0,((.25,-3.9,.80),(-.08,.1,1.02),62,-.05))])
    def r3(s,t,T,W,H):
        x=.9*S_(t*3.4-1.2);l=-.8*C(t*3.4-1.2);return s.naach_(t*2+4,W,H,x,l,keys=[(0,((-1.4,-3.2,1.55),(0,.1,1.05),58,.07))],A=s.guests(t,face('hasna',eyes='happy'),{n:{**baithe(t,claps=t+i*.1),'side':.10*S_(t*4+i)} for i,(n,_) in enumerate(s.GU)}))
    def r4(s,t,T,W,H):
        w=wt('n16','falls')-s.t0;a,b=s.carry(0.,0.,-.45,PI,12,.10*math.exp(-3*t)*S_(t*8),ph=.25,f=face('ghamand',eyes='dot',mouth='smirk') if t>w-.2 else face('dara',eyes='wide',look=(0,-.7),mouth='line'));im=s.kh(t,W,H,[(0,((2.6,-1.55,1.10),(.02,-.55,.98),46,-.04))],[a]+s.guests(t,face('hasna',eyes='happy'),{n:baithe(t,claps=t+i*.1) for i,(n,_) in enumerate(s.GU)}),b);return im
    # ---------------------------------------------------------------- subscribe
    SP=(.75,-.20)
    def s1(s,t,T,W,H):
        w=wt('n17','want')-s.t0;p=s.SP;k=t>w+.2 and t<w+.65;return s.kh(t,W,H,[(0,((.55,-2.5,1.35),(.70,-.2,1.38),46,.03)),(w-.10,((.72,-1.55,1.42),(.74,-.2,1.46),42,-.03))],[('gino',{**khada(t),'lean':.10,'head':(0,.03,.05),'hR':dict(p=(.42+.04*S_(t*11),.20,1.12),hand='open',dir=(.25*S_(t*11),.2,1),z='top') if t<w else dict(p=(.40,.26,.98),hand='open',dir=(.4,.5,.7),z='top')},face('khush',eyes=('dot','happy') if k else 'dot',look=(0,0),mouth='smile'),p,PI)])
    def subb(s,im,k=1.,y=905,x=960):
        if not hasattr(s,'_sb'):s._sb=botan()
        return nishan(im,s._sb,x,y,560*k)
    def s2(s,t,T,W,H):
        w=wt('n17','one')-s.t0;u=E3((t-w+.3)/.5);p=(.95,-.15);a,b=s.carry(0.,-.55,-.45,PI,12 if u<1 else 13,.03*S_(t*3),ph=.25,f=face('khush',eyes='dot',look=(.2,0)));top=np.array([-.55,-.74,.45+12*.061]);q=lerp(own(p,PI,.40,.46,1.00),top,u)+np.array([0,0,.35*S_(PI*u)]);ck=wt('n17','subscribes')-s.t0;im=s.kh(t,W,H,[(0,((.1,-3.9,1.15),(.12,-.3,1.00),55,.04))],[('gino',{**khada(t),'head':(.3,0,0),'hR':dict(world=tuple(q+[.12,.05,-.04]) if u<.95 else tuple(own(p,PI,.36,.12,.84)),hand='flat',dir=(-.6,.4,.3),z='top')},face('khush',eyes='dot',look=(-.6,.1),mouth='smile'),p,PI),a]+s.guests(t),b+([s.db_.at(q,Rz(.1),.8)] if u<1 else []));pr=.90 if 0<t-ck<.14 else 1.;return FX.pop(s.subb(im,pr*float(back(min(t/.25,1)))),960,905,t-ck,380,3) if t>ck else s.subb(im,pr*float(back(min(t/.25,1))))
    def s3(s,t,T,W,H):
        p=s.SP;im=s.kh(t,W,H,[(0,((.72,-1.7,1.40),(.74,-.2,1.42),42,.03))],[('gino',{**khada(t),'lean':.12,'head':(0,.04,.08*S_(t*4)),'hL':dict(p=(-.26,.30,1.06),hand='point',dir=(.1,.4,-1),z='top')},face('khush',eyes='wide',look=(0,.2),mouth='grin'),p,PI)]);return s.subb(im,1+.05*S_(t*9))
    def s4(s,t,T,W,H):
        a1_,a2_,a3_=[wt('n18',q)-s.t0 for q in('one','ten','fifty')];n=13+(t>a1_)+int(9*min(max((t-a2_)/.35,0),1))+int(30*min(max((t-a3_)/.45,0),1));u=float(E3((t-a3_+.15)/.5));a,b=s.carry(0.,-.2,-.45,PI,n,.05*S_(t*5),ph=.25,f=face('hairan',look=(0,-.8),mouth='o'));fly=[]
        for q,m_ in((a1_,1),(a2_,5),(a3_,9)):
            for i in range(m_):
                v=(t-q-i*.045+.22)/.22
                if 0<v<1:fly.append(s.db_.at(lerp(np.array([1.9+.3*(i%3),-.9,2.0+.2*i]),np.array([-.2,-.75,.5+n*.061]),v),Rz(v*5)@Rx(v*4),.8))
        im=s.kh(t,W,H,[(0,((.55,-3.1,1.0),(-.1,-.3,1.25),54,.04)),(a3_-.12,((.75,-3.6,.45),(-.15,-.3,1.95),62,-.06))],[a]+s.guests(t)+s.guests(t,face('hairan',look=(0,-.6)),only=('bibi',)),b+fly,shake_=.03*math.exp(-6*max(t-a3_,0))*(t>a3_),free=t>a3_-.12);v=1+(t>a1_)*0
        return neem(im,'+1' if t<a2_ else '+10' if t<a3_ else '+50',1560,250,240,t-(a1_ if t<a2_ else a2_ if t<a3_ else a3_),(47,158,79)) if t>a1_ else im
    def s5(s,t,T,W,H):
        w=.35;a,b=s.carry(0.,-.2,-.45,PI,56,.03*S_(t*9),ph=.25,f=face('hairan',look=(0,-.8),mouth='shout'));r=np.random.default_rng(5);v=max(t-.1,0);D=fling(26,(-.2,-.6,3.3),v,3,(.6,2.2),(-.5,1.2),(.06,.20));return s.kh(t,W,H,[(0,((.95,-3.7,.35),(-.15,-.3,2.15),64,.06))],[a,('gino',{**khada(t),'hL':dict(p=(-.38,.2,1.25),hand='stop',dir=(-.3,.4,1),z='top'),'hR':dict(p=(.38,.2,1.25),hand='stop',dir=(.3,.4,1),z='top')},face('hairan',mouth='shout',k=1,look=(.3,-.6)),(1.05,-.20),PI)],b+[tukde(D,('#ffe9c0','#e0c090','#a8713f')),s.gd.at((-.2,-.55,3.385),Rx(PI),.55)],shake_=.10*math.exp(-4*v),free=True)
    def s6(s,t,T,W,H):
        m=s.m('k4');p=(-.05,-.45);return s.kh(t,W,H,[(0,((.25,-1.95,.80),(-.05,-.4,1.10),46,-.04))],[('n8h',{**khada(t),'head':(.0,.14,.05*m),'hR':dict(p=(.32,.16,1.02),hand='flat',dir=(.7,.3,.3),z='top')},face('normal',eyes='dot',look=(.2,-.7),**talk(m,'o')),p,PI)],[barish(t,170,box=(-1.0,.9,-.85,.5),z=3.3),s.db_.at((-.8,.2,0),Rz(.3),.8)]+[s.db_.at((-.8,.2,.06),Rz(.5),.8)])
    # ---------------------------------------------------------------- the hill
    KD=(2.87,4.02)
    def t1(s,t,T,W,H):
        x=.9+1.35*t;up=E3((x-2.35)/.9);p=(min(x,3.28),1.75+.95*up);h=PI*1.5-.28+(PI*.5+.1)*up;q={**chal(t*1.7,.9),'hL':dict(p=(-.16,.46,.74),hand='flat',dir=(.5,.8,.1),z='top'),'hR':dict(p=(.16,.46,.74),hand='flat',dir=(-.5,.8,.1),z='top')};b=own(p,h,0,.52,.64);return s.pi(t,W,H,[(0,((1.2,-1.9,1.2),(2.2,1.9,1.05),54,.05))],[('n9h',q,face('ghamand',eyes='dot',mouth='smirk'),p,h)],[s.db_.at(b,Rz(h),.75)],o=1.3)
    def pah(s,t,W,H,keys,A,props=(),L='din',**k):return s.go(t,W,H,'haveli',L,keys,A,s.gate((0,4.50,.24),k.pop('o',0.),'#e5383b')+list(props),**k)
    def t2(s,t,T,W,H):
        u=t/max(T,.1);return s.go(t,W,H,'sadak','din',[(0,((-2.2,-7.0,1.0),(1.4,3.2,2.3),60,-.17)),(1.25,((-1.0,-7.2,1.2),(1.0,3.2,1.9),62,-.20))],[('n9h',{**chal(t*1.2,.8),'lean':.22,'hL':dict(p=(-.16,.46,.74),hand='flat',dir=(.5,.8,.1),z='top'),'hR':dict(p=(.16,.46,.74),hand='flat',dir=(-.5,.8,.1),z='top')},face('thaka',eyes='dot',mouth='wavy',sweat=1),(-1.6+.75*t,-1.2),PI*1.5-.35)],[s.db_.at(own((-1.6+.75*t,-1.2),PI*1.5-.35,0,.52,.64),Rz(-.35),.80)],free=True)
    def t3(s,t,T,W,H):
        x,y=s.KD;p=(x+.80,y-1.05);j=.02*S_(t*30);im=s.go(t,W,H,'padosi','shaam',[(0,((x-.5,-.3,1.15),(x+.38,y-.8,1.0),50,-.05))],[('n9h',{**khada(t),'lean':.30+.04*S_(t*7),'hip':(j,0,-.06),'head':(0,-.05,0),'hL':dict(p=(-.16,.42,.80),hand='flat',dir=(.5,.8,.1),z='top'),'hR':dict(p=(.16,.42,.80),hand='flat',dir=(-.5,.8,.1),z='top'),'desk':1},face('thaka',eyes='half',mouth='open',k=.5+.3*S_(t*7),sweat=1),p,PI*.5-.10),('kow',{**khada(t),'head':(-.35,-.05,0)},face('normal',eyes='dot',look=(.6,.2),mouth='line'),(x-.05,y-.40),PI+.25)],s.gate(s.KD,1.35,'#8e5fc0')+[s.db_.at(own(p,PI*.5-.10,0,.42,.70),Rz(.1),.8),barish(t,90,True,(x-2.5,x+2.5,.6,3.4))]);return neem(im,'60 MIN',300,140,300,t,(52,34,96))
    def t4(s,t,T,W,H):
        x,y=s.KD;kn=wt('n19','frozen')-s.t0;a=.05*max(0,S_((t-kn+.25)*16))*(t>kn-.3);p=(x-.05,y-1.15);im=s.go(t,W,H,'padosi','shaam',[(0,((x+.65,.95,1.30),(x+.02,y-1.1,1.12),46,.05))],[('kow',{**khada(t),'head':(0,-.18,0),'hL':dict(p=(-.34,.44,.98),hand='hold',dir=(.5,.7,.1),z='top'),'hR':dict(p=(.02,.46,1.20-a),hand='fist',dir=(0,.4,-1),z='top')},face('hairan',eyes='wide',look=(0,.6),mouth='o'),p,PI)],s.gate(s.KD,1.35,'#8e5fc0')+[s.frz.at((p[0]+.02,p[1]-.42,.92),Rx(.30),.30),barish(t,70,True,(x-2.5,x+2.5,.4,3.4))]);return s.pop3(im,(p[0],p[1]-.45,1.02),t-kn,210,4)
    def u1(s,t,T,W,H):
        m=s.m('g8');p=(.55,.02);return s.pi(t,W,H,[(0,((-.35,-2.6,1.25),(.24,-.1,1.10),48,-.04))],[('gino',{**khada(t),'hip':(0,0,-.24),'head':(.45,-.06,.03*m),'hR':dict(p=(.36,.30,.84),hand='flat',dir=(.7,.4,-.1),z='top')},face('normal',eyes='dot',look=(-.6,.4),**talk(m,'line')),p,PI),('n9h',{**khada(t),'head':(-.50,.06,0)},face('dukhi',eyes='dot',look=(.6,-.3),mouth='line'),(-.12,-.25),PI)])
    def u2(s,t,T,W,H):
        m=s.m('g8');w=wt('g8','never')-s.t0;u=E3((t-.1)/.4);p=(.55,.02);n=(-.12,-.25);q=lerp(own(p,PI,.10,.45,.95),own(n,PI,0,.32,.64),u);return s.pi(t,W,H,[(0,((.60,-2.6,1.10),(.20,-.15,1.02),48,.04))],[('gino',{**khada(t),'hip':(0,0,-.24),'lean':.10,'head':(.45,-.06,.03*m),'hR':dict(world=tuple(q+[.22,.0,-.01]),hand='flat',dir=(-.8,.3,0),z='top') if t<.75 else dict(p=(.29,.10,.70))},face('khush',eyes='dot',look=(-.6,.4),**talk(m,'smile')),p,PI),('n9h',{**hold2(t,.80,.36,.18),'desk':0,'head':(-.45 if t<w else -.1,.0,0)},face('khush',eyes='dot',look=(.5,-.2)) if t<w else face('gussa',eyes='dot',mouth='smirk'),n,PI)],[s.db_.at(q,k=.75)])
    def dau(s,t,W,H,x0,v,az,lbl,hr=1.,L='din',sp=0.):
        x=x0+v*t;p=(x,-.6);h=PI*1.5-.38;b=own(p,h,.0,.54,.76);im=s.go(t,W,H,'sadak',L,[(0,((x+az,-4.3,.75),(x+.35,-.2,1.0),54,-.17))],[('n9h',{**bhaag(t*(1.7+.35*v*.3),hr),'hL':dict(p=(-.15,.48,.88),hand='flat',dir=(.5,.8,.1),z='top'),'hR':dict(p=(.15,.48,.88),hand='flat',dir=(-.5,.8,.1),z='top')},face('gussa',eyes='dot',mouth='grit') if v<9 else face('khush',eyes='dot',mouth='smile'),p,h)],[s.db_.at(b,Rz(-.38),.75)]+([dhund([((x-.45-.30*i,-.6+.06*(-1)**i,.10+.03*i),.055+.028*i+.02*S_(t*20+i)) for i in range(5)],'#f4efe6',.35)] if v>4 else []),free=True)
        if sp:im=FXM.bgblur(im,s.dep,0.,int(W*sp),3.2,4.6) if False else FX.streaks(im,W/2,H*.5,-1,0,26,int(t*30),(300,1100),420,(1,1,1),.35,4)
        return neem(im,lbl,300,140,300,t,(52,34,96))
    def v1(s,t,T,W,H):return s.dau(t,W,H,-7.,2.6,-1.2,'30 MIN')
    def v2(s,t,T,W,H):return s.dau(t,W,H,-6.,6.,-1.6,'10 MIN',1.1)
    def v3(s,t,T,W,H):return s.dau(t,W,H,-10.,15.,-2.0,'2 MIN',1.25,sp=.02)
    KP=(1.42,1.05)
    def ghr(s,t,W,H,keys,A,props=(),**k):return s.go(t,W,H,'novak_ghar','ghar_shaam',keys,A,list(props),**k)
    def v4(s,t,T,W,H):
        w=wt('n20','picks')-s.t0;u=E3((t-w+.1)/.4);p=(.30,1.35);base=(.75,2.05,.72);return s.ghr(t,W,H,[(0,((-1.3,-2.2,1.35),(.5,1.6,1.05),52,.05)),(w-.12,((.0,-.45,1.25),(.42,1.5,1.18),46,-.04))],[('kow',{**khada(t),'head':(-.2,-.05,0),'hL':dict(p=(-.32,.30,lerp(.95,1.20,u)),hand='hold',dir=(-.2,.2,1),z='top',**(dict(over=dibbi) if t>w+.05 else {}))},face('khush',eyes='dot',look=(.4,.2)),p,PI)],[s.fon_().at(base,k=1.2)])
    def fon_(s):
        if not hasattr(s,'_fn'):s._fn=fon()
        return s._fn
    def w1(s,t,T,W,H):
        m=s.m('kow');b=wt('kow','a')-s.t0;p=(.30,1.35);ring=t>b+.02;return s.ghr(t,W,H,[(0,((.35,-.55,1.30),(.33,1.35,1.22),42,.03))],[('kow',{**khada(t),'head':(-.55 if ring else -.05,.02,.05*m),'hL':dict(p=(-.33,.16,1.19),hand='hold',dir=(-.15,.1,1),z='top',over=dibbi),'hR':dict(p=(.29,.10,.70),hand='rest')},face('khush',eyes='wide' if ring else 'dot',look=(.6 if ring else .1,0),**talk(m,'smile' if not ring else 'o')),p,PI)],[s.fon_().at((.75,2.05,.72),k=1.2)])
    def w2(s,t,T,W,H):
        """at the open door: nico hands the hot pizza to mrs kowalski"""
        m=s.m('k5');w=wt('k5','careful')-s.t0;x,y=s.KD;p=(x+.80,y-1.05);h=PI*.5-.10;n=s.T['n9h'].size;b=own(p,h,0,.50,.66);st=[((b[0]+.04*S_(t*5+i),b[1]-.05,b[2]+.12+((t*.5+i*.2)%.7)*.6),.030+.035*((t*.5+i*.2)%.7)) for i in range(5)]
        return s.go(t,W,H,'padosi','shaam',[(0,((x-.55,-.2,1.15),(x+.38,y-.8,1.0),50,.04)),(w-.1,((x-.15,.55,1.15),(x+.55,y-.95,1.04),46,-.03))],[('n9h',{**khada(t),'head':(.10,.02,.05*m),'hL':dict(p=(-.16,.46,.74),hand='flat',dir=(.3,.9,.1),z='top'),'hR':dict(p=(.16,.46,.74),hand='flat',dir=(-.3,.9,.1),z='top')},face('khush',eyes='dot',**talk(m,'smile')),p,h),('kow',{**khada(t+1),'head':(-.35,-.05,0),'hL':dict(p=(-.30,.22,1.02),hand='open',dir=(-.3,.4,1),z='top')},face('hairan',eyes='wide',look=(.6,.2),mouth='o'),(x-.05,y-.40),PI+.25)],[s.db_.at(b,Rz(h),.80)]+s.gate(s.KD,1.35,'#8e5fc0'))
    def w3(s,t,T,W,H):
        m=s.m('g9');p=(-.25,1.64);return s.pi(t,W,H,[(0,((.25,-1.0,1.45),(-.18,1.6,1.22),46,.03))],[('gino',{**khada(t),'lean':.10,'head':(.02,-.16,.05*m),'hL':dict(p=(-.33,.14,1.23),hand='hold',dir=(-.15,.1,1),z='top',over=dibbi),'hR':dict(p=(.10+.02*S_(t*14),.44,.84),hand='hold',dir=(-.5,.5,.3),z='top',over=cheez('kalam'))},face('normal',eyes='dot',look=(-.1,.6),**talk(m,'line')),p,PI)],[s.nb_().at((-.30,1.10,.745),Rz(.1),.55)])
    def nb_(s):
        if not hasattr(s,'_nb'):T=Thing();T.box(0,0,0,.62,.44,.02,'#3f6fc4',bevel=.01);T.box(0,0,.02,.58,.41,.012,'#fffdf4',bevel=0);s._nb=T
        return s._nb

MUSIC=dict(raag='khamaj',sa=52,tempo=112,seed='pizza1',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(2,1),(0,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.2,fade_out=.9)
def music(M):
    A=at;w=wt;M.bed('masti',0,A('n2')-.2,.55,.75);M.hit(w('n1','pizza')-.03,.5);M.bed('pyaar',A('n2'),A('n3')-.2,.35,.50);M.bed('masti',A('n3'),A('n5')-.2,.40,.65);M.bed('pyaar',A('n5'),A('n6')-.2,.35,.55);M.motif('musicbox',w('n5','then')-.05,2,.6,52,A('n6')-.2,2)
    M.bed('jeet',A('n6'),A('k1')-.2,.40,.65);M.bed('pyaar',A('k1'),A('n8')-.2,.35,.50);M.bed('masti',A('n8'),A('n10')-.2,.45,.65);M.bed('rahasya',A('n10'),A('n11')-.2,.35,.50);M.bed('masti',A('n11'),A('n12')-.2,.45,.60);M.bed('samjhao',A('n12'),A('n13')-.2,.45,.65);M.bed('jeet',A('n13'),A('n14')-.2,.50,.80)
    M.bed('masti',A('n14'),A('n15')-.1,.55,.80);M.bed('tanav',A('n15'),A('g7')-.2,.50,.80);M.bed('masti',A('g7'),A('n17')-.2,.45,.80);M.bed('masti',A('n17'),A('n18')-.1,.40,.55);M.bed('jeet',A('n18'),A('k4')-.3,.50,.90);M.bed('rahasya',A('k4'),A('n19')-.2,.30,.40);M.bed('samjhao',A('n19'),A('g8')-.2,.45,.60);M.bed('pyaar',A('g8'),A('n20')-.2,.35,.50);M.bed('jung',A('n20'),w('n20','and')-.1,.55,.85);M.bed('masti',w('n20','and'),A('g9')-.1,.40,.55);M.hit(A('g9')-.03,.35)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];n1=len
    A_('impact-deep-soft',.45,.26);A_('whoosh-slow-soft',w('n1','with')-.15,.30);A_('shimmer-short-sparkle',w('n1','pizza')-.03,.40)
    A_.amb('bird-1',a('n2'),e('g1'),.05);A_('doorOpen_000',a('n2')+.9,.30);A_('squish-1',w('n2','puts')+.25,.42);A_('pop-1',w('n2','little')-.05,.24);A_('cloth-1',a('n3')-.05,.28);A_('scratch_001',w('n3','pulls',1)-.05,.28);A_('scratch_002',w('n3','pulls',2)-.05,.34);A_('creak1',w('n3','foot')-.05,.36);A_('creak2',w('n3','bed')-.05,.28)
    A_('swish-medium',w('n4','one')-.10,.20);A_('shimmer-short-soft',w('n5','tiny')-.05,.20);A_('pop-2',w('n5','dot')-.05,.42);A_('shimmer-short-sparkle',w('n5','nose')-.05,.26)
    A_('whoosh-slow-soft',a('n6')-.12,.30);A_('shimmer-short-sparkle',w('n6','red')-.03,.42);A_('doorOpen_001',a('n7')+.10,.26);A_('props-shop-bell',a('n7')+.20,.30);A_('swish-medium',a('g2')-.1,.16);A_('impact-deep-soft',w('g3','time')-.03,.24)
    A_('cloth2',w('n8','ties')-.05,.36);A_('page_turn-1',w('n8','paper')-.05,.32);[A_('pop-1',w('g4',q)-.05,.28) for q in('two','and')];A_('sting-minimal-short',w('g4','eat')-.05,.22);A_('impactWood_light_000',a('n9')+.6,.28)
    for i,q in enumerate(('one','two')):A_('click2',w('n9',q)-.04,.34,0,1.+.1*i);A_('impactSoft_medium_00%d'%i,w('n9',q),.34)
    A_('sting-minimal-short',a('n10')-.05,.24);A_('scratch_001',w('n10','pull')-.05,.34);A_('impactWood_heavy_000',w('n10','under')+.05,.70);A_('impact-deep-soft',w('n10','under')+.05,.44);A_('squish-1',w('n10','under')+.12,.36);A_('impactWood_light_002',w('n10','table'),.26);A_('footstep_wood_000',a('k3')-.05,.18)
    A_('click1',w('n11','bite')+.05,.36);A_('metalClick',w('n11','tooth')-.05,.40);A_('bell-1',w('n11','tooth')+.05,.18,0,1.6);A_('dog-1',w('n11','pepperoni')+.10,.34);A_('eat-1',w('n11','eats')-.05,.44)
    A_('squish-1',w('n12','push')-.03,.40);A_('creak1',w('n12','lean')-.05,.34);A_('squish-1',w('n12','jump')+.20,.46,0,.8);A_('impactSoft_medium_001',w('n12','jump')+.20,.40);A_('impact-deep-soft',a('g6')+.10,.55);A_('squish-1',a('g6')+.12,.50);A_('impactWood_medium_000',a('g6')+.12,.42)
    [A_('click2',w('n13',q,j)-.04,.30) for q,j in(('day',1),('day',2))];A_('squish-1',w('n13','both'),.36);A_('squish-1',w('n13','with',2),.42);A_('pop-2',w('n13','dot')-.03,.38);A_('shimmer-short-sparkle',w('n13','nose')-.03,.32)
    A_('whoosh-fast-soft',a('n14')-.10,.24);[A_('plastic-1',w('n14','carry')+.12*i,.26,0,.9+.06*i) for i in range(4)];[A_('footstep_wood_00%d'%(i%3),w('n14','twelve')+.27*i,.26) for i in range(12)];A_('dog-1',w('n14','pepperoni')-.05,.30)
    A_('creak2',w('n15','leans')-.05,.42);A_('creak3',w('n15','pull')-.05,.40);A_('whoosh-fast-soft',w('n15','everybody')-.15,.40);[A_('impactSoft_medium_00%d'%(i%2),w('n15','everybody')+.25+.13*i,.30,(i%3-1)*.5) for i in range(5)];[A_('squish-1',w('n15','their')+.16*i,.40,(i-1)*.4,.9+.1*i) for i in range(3)]
    A_('swish-medium',w('g7','walk')-.05,.22);[A_('creak1',w('n16','leans',i)-.05,.28,0,1.1) for i in(1,2)];[A_('footstep_wood_00%d'%i,w('n16','step',i),.40) for i in(1,2)];[A_('footstep_wood_00%d'%(i%3),w('n16','looks')+.28*i,.28) for i in range(9)];A_('shimmer-short-sparkle',w('n16','nothing')-.05,.30)
    A_('pop-1',a('n17')-.05,.30);A_('click1',w('n17','subscribes')-.05,.50);A_('bell-1',w('n17','subscribes')+.12,.24);A_('plastic-1',w('n17','box')-.05,.44);A_('impactWood_light_000',w('n17','box')+.05,.28);A_('click1',w('n17','try')-.03,.34)
    [A_('plastic-2',w('n18',q)-.03,.40+.05*i) for i,q in enumerate(('one','ten','fifty'))];[A_('plastic-1',w('n18','fifty')+.07*i,.24,(i%3-1)*.4,1.+.04*i) for i in range(12)];A_('creak3',w('n18','stop',1),.44);A_('impactWood_heavy_001',e('n18')+.05,.56)
    A_.amb('rain-1',a('k4')-.3,e('k4')+.4,.24);[A_('drip-1',a('k4')+.35*i,.26) for i in range(5)];A_('whoosh-slow-soft',a('n19')-.12,.28);A_.amb('wind-1',a('n19'),e('n19'),.12);[A_('footstep_concrete_00%d'%(i%3),w('n19','lives')+.30*i,.20) for i in range(9)];[A_('clock_tick-1',w('n19','hour')-.6+.3*i,.26) for i in range(3)];A_('impactGlass_medium_000',w('n19','frozen')-.05,.40)
    [A_('whoosh-fast-soft',w('n20',q,1)-.12,.34,0,1.+.12*i) for i,q in enumerate(('thirty','ten','two'))];[A_('footstep_concrete_00%d'%(i%3),a('n20')+.17*i,.22) for i in range(18)];A_('click2',w('n20','phone')-.05,.36);A_('doorOpen_000',a('k5')-.25,.34);A_('bell-1',a('k5')-.15,.22);A_('hiss-1',w('k5','hot')-.05,.20)

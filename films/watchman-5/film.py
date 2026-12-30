import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(_D),'watchman_shared'))
from kit5 import *
import script
at,wt,_L=setup_lines(_D);LINES=script.lines(5);NAAM='watchman-5'
PLANTS={'first key':('n16','dad6'),'gate':('n19','leo7'),'plane':('leo8','leo9'),'flash':('n1','n24')};NIYAM=dict(shot=(1.,2.9),lamba=6.2,raftar=(125,240),sfx_min=48,sfx_shuru=5)
C5=[wt('n7','click',i) for i in(1,2,3,4,5)]
SH=[('a1',0.),('a2',wt('n1','way',1,-.12)),('a3',wt('n1','one',1,-.20)),('a4',at('leo1',-.10)),('b1',at('n2',-.12)),('b2',wt('n2','then',2,-.12)),('b3',wt('n2','then',3,-.12)),('b4',wt('n2','then',4,-.12)),('b5',wt('n2','candles',1,-.15)),('b6',wt('n2','one',2,-.18)),('b7',wt('n2','the',4,-.12) if False else wt('n2','whole',1,-.30)),
 ('c1',at('n3',-.12)),('c2',wt('n3','three',1,-.12)),('c3',wt('n3','and',2,-.12)),('c4',wt('n3',"i'm",1,-.12)),('d1',at('n4',-.12)),('d2',wt('n4','he',1,-.12)),('e1',at('n5',-.12)),('e2',wt('n5',"he's",1,-.12)),('f1',at('novak1',-.08)),('f2',wt('novak1','never',1,-.10)),
 ('g1',at('n6',-.12)),('g2',wt('n6','they',1,-.12)),('g3',wt('n6','and',1,-.12)),('g4',wt('n6','the',2,-.12)),('g5',wt('n6','your',1,-.12)),('g6',wt('n6','and',2,-.10)),('g7',wt('n6','lets',1,-.22)),
 ('h1',at('leo2',-.10)),('h2',wt('leo2','green',1,-.10)),('h3',at('man1',-.10)),('h4',at('leo3',-.06)),('h5',wt('leo3','family',1,-.08)),('h6',at('woman1',-.08)),('h7',at('leo4',-.08)),('h8',at('maya1',-.08)),
 ('i1',at('n7',-.12)),('i2',wt('n7','the',2,-.12)),('i3',wt('n7','and',1,-.12)),('i4',wt('n7','you',2,-.12)),('i5',C5[0]-.22),('j1',at('n8',-.12)),('j2',wt('n8','but',1,-.12)),('j3',wt('n8','could',1,-.12)),
 ('k1',at('n9',-.12)),('k2',wt('n9',"it's",1,-.10)),('k3',wt('n9',"he's",1,-.12)),('k4',wt('n9','and',2,-.12)),('k5',at('tyler1',-.10)),('l1',at('n10',-.12)),('l2',wt('n10','the',2,-.10)),('l3',wt('n10','behind',1,-.12)),('l4',wt('n10','mister',1,-.12)),('l5',wt('n10','he',1,-.12)),('l6',wt('n10','and',1,-.10)),
 ('m1',at('n11',-.12)),('m2',wt('n11','he',1,-.12)),('m3',at('dad1',-.10)),('o1',at('n12',-.12)),('o2',at('tyler2',-.10)),('o3',wt('tyler2','when',1,-.10)),('o4',at('n13',-.12)),('o5',at('tyler3',-.08)),
 ('p1',at('n14',-.12)),('p2',wt('n14','the',1,-.10)),('p3',wt('n14','tyler',1,-.12)),('p4',wt('n14','and',2,-.12)),('p5',wt('n14','who',1,-.10)),('p6',wt('n14','looks',1,-.12)),('p7',wt('n14','as',1,-.10)),('q1',at('crane1',-.10)),('q2',wt('crane1','nobody',1,-.12)),('q3',at('n15',-.12)),('q4',at('dad2',-.10)),('q5',wt('dad2','they',1,-.12)),
 ('r1',at('n16',-.12)),('r2',wt('n16',"everybody's",1,-.12)),('r3',wt('n16','eating',1,-.12)),('r4',wt('n16','somebody',1,-.15)),('r5',wt('n16','your',1,-.12)),('r6',wt('n16','and',1,-.12)),('r7',wt('n16','the',4,-.12) if False else wt('n16','small',1,-.20)),('r8',at('dad3',-.10)),('r9',at('leo5',-.08)),
 ('s1',at('dad4',-.10)),('s2',wt('dad4','it',1,-.12)),('s3',wt('dad4','your',1,-.10)),('s4',wt('dad4','so',1,-.10)),('s5',wt('dad4','nobody',1,-.10)),('s6',wt('dad4','eleven',2,-.12)),('t1',at('n17',-.12)),('t2',wt('n17','has',1,-.10)),('t3',at('bell1',-.10)),('t4',at('dad5',-.10)),('t5',wt('dad5','between',1,-.12)),('t6',wt('dad5','at',1,-.10)),
 ('u1',at('n18',-.12)),('u2',wt('n18','every',1,-.12)),('v1',at('dad6',-.10)),('v2',wt('dad6','so',1,-.10)),('v3',wt('dad6','and',1,-.12)),('v4',wt('dad6','in',1,-.14)),('v5',at('leo6',-.10)),('v6',at('dad7',-.10)),('v7',wt('dad7','i',1,-.10)),
 ('w1',at('n19',-.25)),('w2',wt('n19','one',1,-.12)),('w3',wt('n19','you',2,-.12)),('w4',wt('n19','and',1,-.12)),('w5',wt('n19','and',2,-.10)),('w6',at('leo7',-.10)),('x1',at('n20',-.15)),('x2',wt('n20','if',1,-.10)),('x3',wt('n20','you',1,-.12)),('x4',at('leo8',-.10)),('x5',wt('leo8',"he's",1,-.10)),
 ('y1',at('n21',-.12)),('y2',wt('n21','tyler',1,-.12)),('y3',at('tyler4',-.10)),('y4',wt('tyler4','where',1,-.10)),('z1',at('n22',-.12)),('z2',wt('n22','you',2,-.12)),('z3',wt('n22','the',2,-.12)),('z4',wt('n22','somebody',1,-.12)),('z5',wt('n22','it',1,-.12)),('z6',at('leo9',-.12)),
 ('A1',at('n23',.42)),('A2',wt('n23',"it's",1,-.12)),('A3',wt('n23','you',2,-.12)),('A4',wt('n23','he',1,-.12)),('A5',wt('n23','three',1,-.12)),('A6',wt('n23','he',2,-.12)),('A7',wt('n23','he',3,-.12)),('A8',at('dad8',-.15)),('A9',at('dad9',-.12)),('B1',at('n24',-.15)),('B2',wt('n24','and',1,-.12)),('B3',wt('n24','one',1,-.18)),('B4',at('mom1',-.12)),('B5',at('mom1')+2.05)]
END_=round(_L['mom1'][1]+2.6,2)
CHESS=lambda c_,col:(np.abs(c_[:,0])<1.7)&(c_[:,1]>-.3)&(c_[:,1]<1.5)&(c_[:,2]>.03)&(c_[:,2]<1.2)
BENCH=lambda c_,col:(np.asarray(col)[:,1]<np.asarray(col)[:,0]*1.12)&(c_[:,0]>-7.35)&(c_[:,0]<-4.6)&(c_[:,1]>2.0)&(c_[:,1]<3.98)&(c_[:,2]>.09)&(c_[:,2]<1.15)
KH2=lambda c_,col:KHAMBA(c_,col)|((np.abs(c_[:,1]+3.2)<.3)&(c_[:,2]>.04))
KHAMBA=lambda c_,col:((np.abs(c_[:,1]-9.2)<1.3)&(c_[:,2]>.05))|((c_[:,1]>9.3)&(c_[:,1]<13.2)&(np.abs(c_[:,0])<3.4))
MEZHATA=lambda c_,col:(c_[:,0]>1.2)&(c_[:,0]<3.2)&(c_[:,1]<.85)&(c_[:,2]>.03)&(c_[:,2]<1.25)
N14=lambda **k:NIGHT(**{'expo':1.40,**k})
RAAT5=lambda **k:NIGHT(**{'expo':1.62,**k})
DIN='ghar_din'
P3=lambda q:[wt(*a)-.02 for a in q]
def barish_up(t,n,x,y,z0,h):
    """snow in the air high above the ground, around (x,y), from z0 up"""
    r=np.random.default_rng(1);L=[]
    for i in range(n):
        a,b,p=r.uniform(x-5,x+5),r.uniform(y-3.5,y+3.5),r.uniform(0,h);zz=(p-1.1*t)%h;L.append(((a+.25*S_(t*1.5+i),b,z0+zz),(.034,.034,.034),(0,0,.1*i)))
    return tukde(L,('#ffffff','#eaf2ff'))
def H_(side,p,d=(0,1,.2),hand='hold',**k):return {'h'+side:dict(p=p,hand=hand,dir=d,z='top',**k)}
UPR=lambda q=0.,o=torch:H_('R',(.36,.24,1.20+q),(-.15,.3,1),over=o)
NV=(-8.47,-18.58,4.40)
def gathri(c,r):
    """a new-born baby in a blue blanket, lies along the hand"""
    ink=(.135,.02,.40)
    def el(x,y,a,b,co,w=.30):
        c.save();c.translate(x*r,y*r);c.scale(a*r,b*r);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(w*r);c.stroke()
    el(3.6,0,6.0,3.0,(.56,.81,1.));el(8.4,0,3.9,3.7,(.56,.81,1.));el(8.7,0,3.0,2.9,(.985,.965,1.))
    c.set_source_rgb(*ink);c.set_line_width(.30*r)
    for y in(-1.15,1.15):c.new_path();c.arc(8.9*r,y*r,.62*r,PI/2,PI*1.5);c.stroke()
    c.new_path();c.arc(8.0*r,0,.55*r,PI/2,PI*1.5);c.stroke();c.new_path();c.arc(11.9*r,.2*r,.55*r,-2.2,2.0);c.stroke();c.set_source_rgba(1.,.55,.60,.55)
    for y in(-1.75,1.75):c.new_path();c.arc(8.05*r,y*r,.50*r,0,7);c.fill()
class Kahani(Base5):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    GH=(-4.35,4.90,.12);PS=(7.72,4.84,.12);HV=(0,4.50,.24);MD=(-7.13,4.02);HT=(.0,2.60,0.);CG=(0,4.42,0.)
    LR=(-.42,-1.35,14.71);DR_=(.52,-1.22,14.71)
    def barf(s,t,x=0.,y=0.,n=120,z=5.):
        r_=np.random.default_rng(1);L=[];e=getattr(s,'_eye',None);s._eye=None
        for i in range(int(n*1.5)):a,b,p=r_.uniform(x-5.5,x+5.5),r_.uniform(y+.2,y+5.2),r_.uniform(0,z);(e is not None and abs(a-e[0])<2. and b-e[1]<1.7) or L.append(((a+.25*S_(t*1.5+i),b,(p-1.1*t)%z),(.032,)*3,(0,0,.1*i)))
        return tukde(L,('#ffffff','#eaf2ff'))
    def ey(s,keys,t):s._eye=[k for k in keys if t>=k[0]-1e-6 or k is keys[0]][-1][1][0]
    def zam(s,x0,x1,y0,y1,z=.0,seed=3):
        k=f'_z{x0}{y0}'
        if not hasattr(s,k):
            T=Thing();r=np.random.default_rng(seed)
            for i in range(26):x,y=r.uniform(x0,x1),r.uniform(y0,y1);T.ball(x,y,-.02,r.uniform(.4,.9),'#eef4ff',sub=3,sq=(1.3,.8,.12),rough=.03)
            setattr(s,k,T)
        return getattr(s,k).at((0,0,z))
    def jhonpri(s):
        """the fisherman's hut on the pier"""
        if not hasattr(s,'_jh'):
            T=Thing();T.box(0,.60,0,3.4,1.0,2.7,'#4f86b8','wood',.02);[T.box(-1.6+i*.29,.085,0,.03,.02,2.7,'#3f6f9c',bevel=0) for i in range(12)];T.box(0,.45,2.7,3.9,1.7,.14,'#c9523a','tile',.03);T.box(1.15,.07,1.0,.62,.06,.75,'#ffffff',bevel=.02);T.box(1.15,.04,1.06,.50,.03,.63,'#24407f',bevel=0);[T.tube([(q,.02,2.1),(q+.02,.02,1.35)],.02,'#cbb08a',6) for q in(-1.35,-1.15)];T.ball(-1.25,.0,1.30,.13,'#e5533d',sub=3);T.box(-1.25,-.0,1.28,.27,.27,.05,'#ffffff',bevel=.01);s._jh=T
        return s._jh.at((0,2.62,0))
    # ---------------------------------------------------------------- one flash
    def chhat(s,t,W,H,keys,A,k=0.,pulse=0.,al=None,L=None,n=110,**q):
        """on the roof of the tower, the city below; k share of windows shining"""
        return s.go(t,W,H,'minar_top',L or ANDH(expo=1.72),keys,A,[barish_up(t*1.6,n,0,1.6,14.7,3.4)]+list(q.pop('ex',())),under=(lambda im:s.batiyan(im,k,pulse,al=al)) if k>0 else None,**q)
    def leoR(s,t,q=None,f=None,h=PI,p=None):return ('leom',{**khada(t),**H_('R',(.17,.32,.92),(-.1,.5,.8),over=torch),**(q or {})},f or face('dukhi',eyes='dot',look=(.2,.1),mouth='line'),p or s.LR,h)
    def dadR(s,t,q=None,f=None,h=PI,n='dad',p=None):return (n,{**khada(t+1),**(q or {})},f or face('dukhi',eyes='dot',look=(.1,.2),mouth='line'),p or s.DR_,h)
    def a1(s,t,T,W,H):return s.chhat(t,W,H,[(0,((.05,-3.75,15.55),(.05,-1.3,15.72),52,.03))],[s.leoR(t,{'head':(0,-.10,0)}),s.dadR(t,{'head':(0,-.10,0)})])
    KH=(2.0,-9.62,4.30)          # the third-floor window of old Novak, seen from the roof
    def a2(s,t,T,W,H):
        u=float(E3(min(t/max(T-.3,.1),1)));K=np.array(s.nov());e0=np.array([-1.6,2.6,18.2]);l=lerp(np.array([0.,-14.,9.]),K,u);return s.go(t,W,H,'minar_top',ANDH(expo=1.55),[(0,(tuple(e0+(K-e0)*.30*u),tuple(l),lerp(60,26,u),.05*(1-u)))],[s.leoR(t,h=PI),s.dadR(t,h=PI)] if u<.25 else [],[barish_up(t*1.4,120,1.5,-5.,11,7)],free=True)
    def nov(s):
        return NV
    def ek(s,im,k,r=300):
        x,y=s.px(s.nov());return FX.sparkle(G(G(im,x,y,r*2.2,(1.,.86,.55),.7*k),x,y,r*.6,(1.,.97,.85),1.3*k),x,y,r*1.1*k+1,1.,.3) if k>.03 else im
    def a3(s,t,T,W,H):
        T0=[wt('n1',q)-s.t0-.02 for q in('one','two','three')];K=np.array(s.nov());e0=np.array([-1.6,2.6,18.2]);e=e0+(K-e0)*.42;return s.ek(s.go(t,W,H,'minar_top',ANDH(expo=1.50),[(0,(tuple(e),tuple(K+[0,0,-.3]),30,-.04))],[],[barish_up(t*1.4,90,K[0]*.6,-6.,6,7)],free=True),dhadkan(t,T0,.42))
    def a4(s,t,T,W,H):m=s.m('leo1');return s.chhat(t,W,H,[(0,((-.15,-2.75,15.85),(-.40,-1.35,15.86),42,-.04))],[s.leoR(t,{'head':(0,.02,.05*m)},face('chamak',eyes='dot',look=(0,-.1),**talk(m,'smile')))])
    # ---------------------------------------------------------------- the whole city answers
    def b1(s,t,T,W,H):
        k=dhadkan(t,[.35,.72,1.09,1.60],.30);p=(-.2,1.2);im=s.go(t,W,H,'bandar',ANDH(expo=1.60+.2*k),[(0,((1.9,-2.2,1.3),(-.1,1.7,1.35),54,.05))],[('fisher',{**khada(t),'head':(0,.08,0),**H_('R',(.34,.26,1.42),(-.1,.2,1),over=torch)},face('khush',eyes='dot',mouth='smile'),p,PI)],[s.jhonpri(),s.barf(t,0,-.6,110)]);x,y=s.px(own(p,PI,.36,.42,1.72));return G(G(im,x,y,900,k=.95*k),x,y,240,(1,1,.9),1.2*k)
    def b2(s,t,T,W,H):
        T0=[.30,.68,1.06,1.50];k=dhadkan(t,T0,.30);w=(k>.12);im=s.go(t,W,H,'haveli',NIGHT(expo=1.50) if w else ANDH(expo=1.55),[(0,((-3.4,-6.4,1.1),(.0,4.4,3.0),64,-.06))],[],s.gate(s.HV,0,'#3b4366')+[s.barf(t,0,-3.2,140,7.)],free=True);x,y=s.px((0,4.4,4.7));return G(im,x,y,1200,(1.,.86,.55),.45*k)
    def b3(s,t,T,W,H):
        n=min(max(int(t/.09),0),10);return s.go(t,W,H,'minar_top',ANDH(expo=1.52),[(0,((3.,-3.0,18.5),(-4.,26.,4.),58,.05))],[],[barish_up(t*1.4,120,-1.,4.,14,7)],free=True,under=lambda im:s.batiyan(im,.20*min(t/.55,1)+.02,1.,1.5))
    def b4(s,t,T,W,H):return s.go(t,W,H,'minar_top',ANDH(expo=1.52),[(0,((-8.,-13.,25.),(2.,16.,4.),64,-.05))],[],[barish_up(t*1.4,140,-5.,-4.,16,9)],free=True,under=lambda im:s.batiyan(im,.06+.55*float(out(t/.9)),1.,1.15,al=t))
    def b5(s,t,T,W,H):
        a=(0.,wt('n2','phones')-s.t0-.10,wt('n2','bicycle')-s.t0-.10);k=sum(min(max((t-q)/.18,0),1) for q in a);I=[]
        for i,(n,pl,ex,o,r) in enumerate((('rose','ghar',{},mombatti,300),('teacher','kamra',{},cheez('phone'),330),('kid1','bazaar',{},torch,330))):
            if t<a[i]:continue
            q={**khada(t+i),'head':(0,.03,0),**(H_('R',(.10,.34,1.02),(0,.2,1),over=o) if i<2 else H_('R',(.10,.40,.96),(0,1,.3),over=o)),**ex};p=(0,-.55);im=s.scene(pl,((.0,-2.75,1.18),(.0,-.5,1.14),42,.03*(-1)**i),ANDHG(expo=1.85) if i<2 else ANDH(expo=1.7),[(n,q,face('khush',eyes='dot',mouth='smile'),p,PI)],props=[],W=W,H=H);x,y=s.px(own(p,PI,.10,.42,1.24 if i<2 else 1.02));I.append(G(im,x,y,820,(1.,.80,.45) if i==0 else (.65,.85,1.) if i==1 else (1.,.93,.7),.85+.08*S_(t*13)))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def b6(s,t,T,W,H):
        T0=[wt('n2',q,j)-s.t0-.02 for q,j in(('one',2),('two',1),('three',1))];k=dhadkan(t,T0,.40);im=s.go(t,W,H,'minar_top',ANDH(expo=1.45+.35*k),[(0,((.2,-10.,22.5),(0.,22.,4.),66,.0))],[],[barish_up(t*1.2,130,0,-2.,15,8)],free=True,under=lambda im:s.batiyan(im,.95,.12+.95*k,1.0+.35*k));return G(im,960,430,1500,(1.,.84,.5),.30*k)
    def b7(s,t,T,W,H):
        T0=[0.1+.42*i for i in range(9)];k=dhadkan(t,T0,.40);return s.go(t,W,H,'minar_top',ANDH(expo=1.60),[(0,((.10,1.75,16.55),(.05,-3.5,14.75),68,.03))],[s.leoR(t,{'head':(0,.05,0),'hR':dict(p=(.36,.22,1.25),hand='hold',dir=(-.1,.5,1),z='top',over=torch)}),s.dadR(t)],[barish_up(t*1.4,120,0,-5.2,13,7)],free=True,under=lambda im:s.batiyan(im,.95,.25+.85*k,1.1+.3*k))
    def jyoti(s,im,k,x=960,y=900,r=1300):return G(im,x,y,r,(1.,.80,.46),k)
    def c1(s,t,T,W,H):
        k=dhadkan(t,[.42*i for i in range(9)],.42);im=s.chhat(t,W,H,[(0,((-.95,-3.3,17.0),(.05,-1.2,15.80),50,.05))],[s.leoR(t,{'head':(-.25*S_(t*1.4),.03,0)},face('hairan',eyes='wide',look=(.3*S_(t*1.4),-.1),mouth='smile')),s.dadR(t,{'head':(.0,.0,0)},face('hairan',eyes='dot',look=(-.1,0),mouth='o'))],.95,.3+.7*k);return s.jyoti(im,.22+.30*k)
    def c2(s,t,T,W,H):
        a=-1.0+.34*t;R=30;return s.go(t,W,H,'minar_top',ANDH(expo=1.55),[(0,((R*math.sin(a),-R*math.cos(a),29.),(0,0,8.),62,.05))],[('leom',khada(t),face('normal'),s.LR,PI),('dad',khada(t),face('normal'),s.DR_,PI)],[],free=True,under=lambda im:s.batiyan(im,1.,1.,1.15,al=t))
    def c3(s,t,T,W,H):
        a=(0.,.42,.84);k=sum(min(max((t-q)/.18,0),1) for q in a);I=[]
        for i,(n,pl,ex) in enumerate((('bell','bakery',{}),('mum2','ghar',{'baal':khare_baal(s.now)}),('kid2','kamra',{}))):
            if t<a[i]:continue
            p=(0,-.55);im=s.scene(pl,((.0,-2.45,1.22),(.0,-.5,1.18 if i<2 else 1.05),40,.03*(-1)**i),ANDHG(expo=1.85),[(n,{**khada(t+i),'head':(0,.03,.05*S_(t*2+i)),**H_('R',(.12,.34,.98),(0,.2,1),over=mombatti),**ex},face('khush',eyes='happy' if i!=1 else 'dot',mouth='smile'),p,PI)],props=[],W=W,H=H);x,y=s.px(own(p,PI,.12,.42,1.24));I.append(G(im,x,y,900,(1.,.80,.45),.85+.08*S_(t*11+i)))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def c4(s,t,T,W,H):
        k=dhadkan(t,[wt('n3',"i'm")-s.t0],.7);im=s.chhat(t,W,H,[(0,((.62,-2.65,16.75),(.52,-1.2,16.0),42,-.04))],[s.dadR(t,{'head':(0,.0,.02)},face('dukhi',eyes='cry',look=(0,0),mouth='smile'))],.95,.4+.6*k);return s.jyoti(im,.35+.35*k)
    def d1(s,t,T,W,H):
        im=s.chhat(t,W,H,[(0,((.05,-3.2,16.8),(.10,-1.3,15.86),50,.04))],[s.leoR(t,{'head':(-.45,.10,0)},face('pyaar',eyes='dot',look=(.5,-.4),mouth='smile')),s.dadR(t,{'head':(0,-.04,0)},face('dukhi',eyes='cry',mouth='wavy'))],.95,.7,al=t);return s.jyoti(im,.40)
    def d2(s,t,T,W,H):
        w=wt('n4','takes')-s.t0;u=float(E3((t-w+.10)/.55));p=s.DR_;top=own(p,PI,.0,.02,1.62);ch=own(p,PI,.02,.38,.84);R=top+(ch-top)*u+np.array([.22,-.12,.05])*math.sin(PI*u);n='dad' if u<.06 else 'dadn';Hn=dict(world=tuple(R+[-.22,-.05,.02]),hand='fist',dir=(.6,-.3,.1),z='top')
        im=s.chhat(t,W,H,[(0,((.15,-3.7,16.5),(.45,-1.25,15.72),48,.04))],[(n,{**khada(t),'head':(0,-.10*u,0),'hR':Hn},face('dukhi',eyes='cry' if t<w else 'closed',mouth='smile'),p,PI)],.95,.7,al=t,ex=[s.topi.at(R,Rx(1.15*u),1-.15*u)] if u>=.06 else []);return s.jyoti(im,.42)
    # ---------------------------------------------------------------- the good old wooden door
    LV=.40
    def e1(s,t,T,W,H):
        w=wt('n5','kicks')-s.t0;o=1.45*float(back(min(max((t-w)/.16,0),1)));k=float(E3((t-w+.18)/.16))*(1-float(E3((t-w-.25)/.3)));x,y=s.HD;s._eye=(x+(1. if t>w-.1 else -1.6),.7);p=(x-.02,y-.10);A=[('novakg',{**khada(t),'kat':0,'lean':-.18*k,'fR':dict(p=(.13,.10+.62*k,.02+.62*k),pitch=.3*k),'hL':dict(p=(-.42,.10,1.0),hand='fist',dir=(-.5,.2,.6),z='top'),'hR':dict(p=(.42,.10,1.0),hand='fist',dir=(.5,.2,.6),z='top')},face('gussa',eyes='dot',mouth='grit'),p,PI)] if o>.35 else []
        im=s.go(t,W,H,'padosi',ANDH(expo=1.78),[(0,((x-1.6,-.6,1.15),(x-.05,3.8,1.18),56,.05)),(w-.10,((x+1.0,.7,.95),(x-.05,3.8,1.10),54,-.06))],A,s.gate(s.HD,o,'#8a5a3c')+[s.pani.at(t,.30,.05,2.6),s.barf(t*1.4,x,-.4,90)]+([chhinte(t-w,(x,y-.5,.35),1.6,34)] if 0<t-w<.9 else []),shake_=.10*math.exp(-7*max(t-w,0))*(t>w));return FX.pop(im,*s.px((x,y-.2,.9)),t-w,560,3) if t>w else im
    def e2(s,t,T,W,H):
        w=wt('n5','goggles')-s.t0;x,y=s.HD;s._eye=(x,1.2);p=(x-.05,y-.95);im=s.go(t,W,H,'padosi',ANDH(expo=1.85),[(0,((x+.35,1.15,1.15),(x-.03,3.1,1.22),50,.05)),(w-.45,((x-.20,1.75,1.28),(x-.05,3.1,1.34),44,-.05))],[('novakg',{**khada(t),'head':(.12*S_(t*2.2),.04,0),**({} if t<w-.3 else H_('R',(.20,.26,1.36),(-.5,.2,.4),'fist'))},face('ghamand',eyes='dot',mouth='smirk'),p,PI)],s.gate(s.HD,1.35,'#8a5a3c')+[s.pani.at(t,.30,.05,2.6),s.barf(t*1.4,x,-.4,70)],free=True);return FX.sparkle(im,*[a+b for a,b in zip(s.px((x-.20,p[1]-.3,1.42)),(0,0))],170*math.exp(-3*max(t-w,0))+1,1.,t*2) if t>w else im
    def f1(s,t,T,W,H):
        m=s.m('novak1');x,y=s.HD;s._eye=(x,1.2);p=(x-.05,y-1.15);return s.go(t,W,H,'padosi',ANDH(expo=1.85),[(0,((x+.55,.95,.85),(x-.05,3.0,1.18),52,.06))],[('novakg',{**khada(t),'lean':.12,'head':(0,.04,.06*m),**H_('R',(.36,.34,1.10+.06*m),(.1,.5,1),'point')},face('gussa',eyes='dot',**talk(m,'flat')),p,PI)],s.gate(s.HD,1.35,'#8a5a3c')+[s.pani.at(t,.30,.05,2.6),s.barf(t*1.4,x,-.4,70)])
    def f2(s,t,T,W,H):
        m=s.m('novak1');x,y=s.HD;s._eye=(x,1.2);p=(x-.05,y-1.15);w=wt('novak1','toaster')-s.t0;fl=.38;bx=x+.95-.5*t;im=s.go(t,W,H,'padosi',ANDH(expo=1.85),[(0,((x-.35,1.15,1.15),(x+.02,3.0,1.20),46,-.05)),(w-.12,((x-.75,.75,1.10),(x-.32,2.9,.80),56,.04))],[('novakg',{**khada(t),'lean':.10,'head':(.25 if t>w-.1 else 0,-.02,.06*m),**({'hL':dict(p=(-.36,.30,1.08+.05*m),hand='open',dir=(-.3,.4,.9),z='top')} if t<w-.1 else H_('R',(.42,.30,.90),(.5,.6,-.35),'point'))},face('gussa',eyes='dot',look=(0,0) if t<w-.1 else (-.4,.5),**talk(m,'flat')),p,PI)],s.gate(s.HD,1.35,'#8a5a3c')+[s.pani.at(t,.30,.05,2.6),s.barf(t*1.4,x,-.4,60),toaster(.0).at((x-.98+.10*t,2.55,.36+.03*S_(t*5)),Rz(.5+.3*t)@Ry(.12*S_(t*4)),1.15)]);return im
    # ---------------------------------------------------------------- everybody to the tower
    def jhool(s,t,x,y,z,kind=0,k=1.):
        """hangs on a rope at (x,y), feet at z"""
        a=.06*S_(t*4+x);return {**khada(t),'air':1,'hL':dict(world=(x-.03,y-.03,z+1.30*k),hand='fist',dir=(0,0,1),z='top'),'hR':dict(world=(x+.03,y-.03,z+1.05*k),hand='fist',dir=(0,0,1),z='top'),'fL':dict(p=(-.10,.16+a,.18),pitch=-.5),'fR':dict(p=(.10,.12-a,.06),pitch=-.5)}
    def g1(s,t,T,W,H):
        x,y,z=s.WIN;u=float(E3((t-.25)/.8));p=(x+.27,y-.55,3.62-.35*u);q=s.jhool(t,x,y-.62,p[2],k=.92);return s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((x-2.0,-.2,2.6),(x-.05,4.8,3.95),52,.06))],[('teacher',{**q,'lean':.10},face('dara' if u<.5 else 'khush',eyes='dot',mouth='grit' if u<.5 else 'grin'),p,PI)],[s.rassi.at((x,y-.62,4.05)),s.barf(t*1.3,x,1.2,130,7.)],free=True)
    def g2(s,t,T,W,H):
        x,y,z=s.WIN;v=3.1-1.9*t;zz=max(v,.45);X2=-1.35;z2=max(1.9-1.3*t,.30);return s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((.2,-1.7,1.35),(.0,4.6,2.05),58,-.06))],[('kid2',{**s.jhool(t,x,y-1.45,zz,k=.84)},face('khush',eyes='happy',mouth='shout',k=.7),(x+.25,y-1.41,zz),PI),('kid1',{**s.jhool(t+.5,X2,y-.62,z2,k=.84)},face('khush',eyes='happy',mouth='grin'),(X2+.25,y-.58,z2),PI)],[s.rassi.at((x,y-1.45,4.05)),s.rassi.at((X2,y-.62,3.6)),s.pani.at(t,s.LV,.04,2.4),s.barf(t*1.3,0,1.,130,6.)],free=True)
    def g3(s,t,T,W,H):
        v=2.0;x0=-3.0+v*t;h=PI*1.5-.12;A=[]
        for i,(n,dx,y) in enumerate((('fisher',1.9,1.5),('novakg',.9,.6),('mum2',-.15,1.6),('kid2',-1.0,.7),('chief',-2.0,1.4),('kid1',2.9,.8))):
            q=bhaag(t*2.2+i*.37,1.)
            if n in('fisher','chief'):q.update(H_('R',(.30,.46,1.0),(.05,1,0),over=torch))
            if n=='mum2':q['baal']=khare_baal(s.now)
            A.append((n,q,face('khush' if i%2 else 'normal',eyes='dot',mouth='open' if i%2 else 'grin',k=.5),(x0+dx,y,0.),h))
        return s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((x0*.7+.8,-4.3,1.25),(x0*.9+.6,1.,1.0),62,.05))],A,[s.pani.at(t,.22,.05,2.8),s.barf(t*1.5,0,-.2,120)]+[chhinte((t*2.2+i*.4)%.7,(x0+d,.4+.2*i,.22),1.,10,i) for i,d in enumerate((.9,-.9,2.9))],free=True)
    def pm(s,t,z=.34):
        if not hasattr(s,'_pm'):s._pm=Pani(-16,16,-8,16,46,34)
        return s._pm.at(t,z,.04,2.2)
    def chauki(s):
        """stone step at the foot of the tower"""
        if not hasattr(s,'_ck'):T=Thing();T.box(0,6.85,0,3.9,1.7,.30,'#a8927c','concrete',.04);T.box(0,7.0,.30,3.3,1.5,.24,'#c9b48c','concrete',.04);s._ck=T
        return s._ck.at()
    LC=(-.62,6.72,.54);DC=(.52,6.80,.54)
    def bheer(s,t,L=((-3.4,5.0),(-2.35,4.35),(-1.2,4.9),(1.3,4.7),(2.45,4.3),(3.5,5.0),(-.1,4.1),(.75,3.75)),N=('chief','rose','kid2','novakg','mum2','teacher','kid1','fisher'),h=0.,q=None):
        A=[]
        for i,(p,n) in enumerate(zip(L,N)):
            a={**khada(t+i),'head':(0,.08,0)}
            if q:a.update(q(i,n))
            if n=='mum2':a['baal']=khare_baal(s.now)
            A.append((n,a,face('khush',eyes='dot'),(*p,0.),h+.12*S_(i*2.1)))
        return A
    def neeche(s,t,W,H,keys,A,ex=(),glow=.42,**k):
        """at the foot of the clock tower"""
        s.ey(keys,t);im=s.go(t,W,H,'maidan',ANDH(expo=k.pop('expo',1.78)),keys,A,s.tow()+[s.chauki(),s.pm(t),s.barf(t*1.3,0,k.pop('by',2.2),120)]+list(ex),hide=KHAMBA,**k);x,y=s.px((0,5.6,1.4));return G(im,x,y,1200,(1.,.82,.5),glow)
    def g4(s,t,T,W,H):
        A=[('leom',{**khada(t)},face('normal'),s.LC,PI),('dad',khada(t+1),face('normal'),s.DC,PI)];run=lambda i,n:bhaag(t*2.1+i*.3,.9);L=[(x*(1.25-.10*t),y-2.6+1.3*t) for x,y in((-3.4,5.0),(-2.35,4.35),(-1.2,4.9),(1.3,4.7),(2.45,4.3),(3.5,5.0),(-.1,4.1),(.75,3.75))];return s.neeche(t,W,H,[(0,((-2.8,-4.6,1.9),(.0,8.,4.2),64,-.05))],A+s.bheer(t,L,q=run),expo=1.62,free=True,by=-1.)
    def g5(s,t,T,W,H):
        w=wt('n6','opens')-s.t0;u=float(E3((t-w+.05)/.35));R=own(s.DC,PI,.0,.50,1.12);return s.neeche(t,W,H,[(0,((.10,4.0,1.95),(.50,6.8,1.78),46,.05)),(w-.15,((.75,4.4,1.85),(.52,6.6,1.72),44,-.05))],[('dad',{**khada(t),'kat':1,'head':(0,-.16,0),'hL':dict(p=(-.13-.07*u,.42,1.10),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.13+.07*u,.42,1.10-.02*u),hand='fist',dir=(-.3,.2,1),z='top')},face('soch',eyes='dot',look=(0,.6),mouth='line'),s.DC,PI)],[s.ring.at(R,Ry(.10*S_(t*7)+.35*u),1.15)],free=True)
    def g6(s,t,T,W,H):
        im=s.neeche(t,W,H,[(0,((-.55,4.35,1.95),(.30,6.8,1.92),46,.04)),(1.35,((.75,5.0,2.0),(.52,6.8,2.02),40,-.03))],[('dad',{**khada(t),'head':(.0,-.02,0),'hL':dict(p=(-.14,.38,.98),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.14,.38,.98),hand='fist',dir=(-.3,.2,1),z='top')},face('dukhi',eyes='closed' if .5<t<1.2 else 'dot',look=(0,.2),mouth='line' if t<1.2 else 'smile'),s.DC,PI),('leom',{**khada(t+1),'head':(-.40,.06,0)},face('khush',eyes='dot',look=(.5,-.4),mouth='smile'),s.LC,PI)],[s.ring.at(own(s.DC,PI,.0,.46,1.04),Ry(.10*S_(t*4)),1.4)]);return im
    def chabiyan(s,L):
        """keys in the air: (pos, turn, size, which)"""
        K=(s.kw,s.kd,s.kr,s.kn2,s.kw);return [K[i%5].at(p,Rz(a)@Ry(a*1.7),k) for i,(p,a,k) in enumerate(L)]
    def people(s):P=super().people();s.kn2=chabi('#cfd6e2');s.k6=chabi('#6fd8ff');s.taal2=suiyan(2,0);s.plane=jahaz();s.desk=Thing();return P
    def tow2(s,x=0.,y=10.):return [s.minar.at((x,y,0)),s.taal2.at((x,y,0))]
    def g7(s,t,T,W,H):
        w=.22;v=max(t-w,0);r=np.random.default_rng(5);L=[];O=own(s.DC,PI,0,.45,1.5)
        for i in range(34):a=r.uniform(PI*1.02,PI*1.98);sp=r.uniform(.5,2.4);up=r.uniform(2.4,4.8);L.append((O+np.array([math.cos(a)*sp*v*1.3,math.sin(a)*sp*v,max(up*v-3.6*v*v,-1.)]),i+v*5,.42))
        u=float(back(min(v/.22,1)));A=[('dad',{**khada(t),'head':(0,.12*u,0),'hL':dict(p=(-.14-.34*u,.34,1.0+.42*u),hand='open',dir=(-.4*u,.3,1),z='top'),'hR':dict(p=(.14+.34*u,.34,1.0+.42*u),hand='open',dir=(.4*u,.3,1),z='top')},face('khush',eyes='dot' if v<.2 else 'happy',look=(0,-.4),mouth='grin'),s.DC,PI),('leom',{**khada(t+1),'head':(0,.12,0),'hL':dict(p=(-.34,.24,1.2),hand='open',dir=(-.3,.2,1),z='top')},face('chamak',eyes='dot',look=(.3,-.6),mouth='o'),s.LC,PI)]
        im=s.neeche(t,W,H,[(0,((-.9,2.6,1.35),(.05,6.6,1.95),58,.06))],A+s.bheer(t,((-2.3,4.5),(2.3,4.4)),('kid2','novakg')),s.chabiyan(L) if v>0 else [s.ring.at(O-[0,0,.42],Ry(0),1.4)],free=True);x,y=s.px(O);return FX.sparkle(im,x,y-330,250*math.exp(-3*v)+1,1.,t) if v>0 else im
    # ---------------------------------------------------------------- twelve hundred and four
    def pukar(s,t,m,k,W,H,keys,thing,sc=.95,f=None,ex=()):
        """Leo shouts a number, key high in his hand"""
        P=own(s.LC,PI,.36,.13,1.06+.03*S_(t*7));return s.neeche(t,W,H,keys,[('leom',{**khada(t),'lean':.05,'head':(.06*k,.06,.06*m),**H_('R',(.42,.24,1.22+.03*S_(t*7)),(.0,.2,1),'fist'),'hL':dict(p=(-.15,.24,1.12),hand='open',dir=(.1,.5,1),z='top')},f or face('khush',eyes='dot',**(dict(mouth='shout',k=.4+.6*m) if m>.1 else dict(mouth='grin'))),s.LC,PI)],[thing.at(P+[0,-.03,.16],Rz(.2*S_(t*5))@Ry(.15*S_(t*6)),sc)]+list(ex))
    def h1(s,t,T,W,H):return s.pukar(t,s.m('leo2'),1,W,H,[(0,((-.25,4.15,1.55),(-.55,6.7,1.76),50,.06))],s.kn2,.62)
    def h2(s,t,T,W,H):
        D=(0,1.10);w=wt('leo2','two')-s.t0;j=lambda i:abs(S_(t*13+i));im=s.go(t,W,H,'rahdari',ANDHG(expo=1.80),[(0,((.95,-2.0,1.25),(.0,.75,1.12),54,-.05))],[(n,{**khada(t+i),'head':((.35,-.35)[i],0,.04*S_(t*7+i)),'hL':dict(p=(-.15,.22,1.02+.05*j(i)),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.15,.22,1.02+.05*j(i)),hand='fist',dir=(-.3,.2,1),z='top')},face('dara',eyes='dot',look=((.4,-.4)[i],0),mouth='o' if i else 'wavy'),((-.62,.40),(.55,.42))[i],PI) for i,n in enumerate(('rose','rose2'))],s.gate(D,0,'#3f9e5a')+[s.lock(D,red=True,k=1.2)]);return s.chamak(im,s.lp(D),True,r=300,k=.9)
    def h3(s,t,T,W,H):
        k=min(t/.30,1);p=(1.25,4.9,.0+.35*math.sin(PI*min(max((t-.05)/.5,0),1)));P=own(p,PI*.0+PI,.40,.20,1.78);a=np.array([-.6,6.4,2.7]);q=a+(P-a)*k;q[2]+=.5*math.sin(PI*k);im=s.neeche(t,W,H,[(0,((1.0,2.45,1.15),(1.10,5.,1.58),52,-.06))],[('fisher',{**khada(t),'air':1,'head':(-.1,.12,0),**H_('R',(.40,.16,1.52),(.1,.1,1),'fist' if k>=1 else 'open')},face('khush',eyes='happy',mouth='shout',k=.8),p,PI)],[s.kn2.at(q+[0,0,.05],Ry(t*14 if k<1 else 0),.55)],free=True);return FX.pop(im,*s.px(P+[0,0,.1]),t-.30,360) if t>.30 else im
    def h4(s,t,T,W,H):return s.pukar(t+.3,s.m('leo3'),-1,W,H,[(0,((-1.05,4.3,1.90),(-.58,6.7,1.95),46,-.05))],s.kd,.9)
    def h5(s,t,T,W,H):
        D=(0,1.10);p=(-.05,.40);j=abs(S_(t*12));im=s.go(t,W,H,'rahdari',ANDHG(expo=1.80),[(0,((-.75,-1.85,1.20),(-.02,.7,1.10),52,.05))],[('amma',{**khada(t),'head':(-.10,.0,.03*S_(t*8)),'hL':dict(p=(-.22,.38,.84),hand='flat',dir=(.5,.6,0),z='top'),'hR':dict(p=(.22,.38,.84),hand='flat',dir=(-.5,.6,0),z='top')},face('dara',eyes='wide',look=(0,.2),mouth='wavy'),p,PI)]+[('baby',{**khada(t+i),'kat':1,'head':(0,.05,.10*S_(t*9+i))},face('rona' if i else 'khush',eyes='cry' if i else 'happy',mouth='open' if i else 'smile',k=.8),tuple(own(p,PI,(-.25,.25)[i],.42,.44)),PI) for i in(0,1)],s.gate(D,0,'#e0a54a')+[s.lock(D,red=True,k=1.2)]);return s.chamak(im,s.lp(D),True,r=300,k=.9)
    def h6(s,t,T,W,H):
        k=min(t/.28,1);p=(-1.6,4.7,0.);P=own(p,PI,.36,.24,1.62);a=np.array([-.6,6.4,2.7]);q=a+(P-a)*k;q[2]+=.4*math.sin(PI*k);im=s.neeche(t,W,H,[(0,((-1.25,2.35,1.25),(-1.55,4.9,1.42),50,.06))],[('news',{**khada(t),'head':(-.1,.08,0),**H_('R',(.36,.20,1.36),(.1,.1,1),'fist' if k>=1 else 'open')},face('khush',eyes='dot',mouth='shout',k=.7),p,PI)],[s.kd.at(q+[0,0,.05],Ry(t*14 if k<1 else 0),.95)],free=True);return FX.pop(im,*s.px(P+[0,0,.1]),t-.28,340) if t>.28 else im
    def h7(s,t,T,W,H):
        m=s.m('leo4');w=wt('leo4',"that's")-s.t0;return s.pukar(t,m,1,W,H,[(0,((-.10,4.45,1.75),(-.52,6.7,1.80),46,.06)),(w-.06,((-.95,4.5,1.88),(-.62,6.7,1.95),42,-.04))],s.kr,.60,face('hasna' if t>w else 'khush',eyes='happy' if t>w else 'dot',**talk(m,'grin')))
    def h8(s,t,T,W,H):
        m=s.m('maya1');p=(-1.75,6.55,.30);P=own(p,PI,.30,.13,.88);return s.neeche(t,W,H,[(0,((-1.25,4.05,1.35),(-1.42,6.5,1.22),50,.05))],[('maya',{**khada(t),'head':(-.10,.0,.06*m),**H_('R',(.36,.26,1.0),(.1,.2,1),'fist'),'hL':dict(p=(-.38,.18,1.02),hand='open',dir=(-.5,.2,.8),z='top')},face('hairan',eyes='wide',look=(.4,.1),**talk(m,'o')),p,PI)],[s.kr.at(P+[0,-.02,.14],Ry(.1*S_(t*6)),.52),s.cat.at((-1.02,6.35,.54),Rz(.35),1.)])
    # ---------------------------------------------------------------- the most beautiful sound
    def i1(s,t,T,W,H):
        m=.5+.5*S_(t*17);return s.neeche(t,W,H,[(0,((2.6,1.6,1.25),(-.2,6.5,1.55),58,-.06))],[('leom',{**khada(t),'lean':.05,'head':(.2*S_(t*3),.06,.05*m),**H_('R',(.40,.20,1.32),(.2,.2,1),'point'),'hL':dict(p=(-.15,.24,1.12),hand='open',dir=(.1,.5,1),z='top')},face('khush',eyes='dot',mouth='shout',k=.4+.5*m),s.LC,PI),('dad',{**khada(t+1),'head':(.2,.0,0),'hL':dict(p=(-.24,.44,1.0),hand='open',dir=(0,1,.2),z='top')},face('khush',eyes='happy',mouth='grin'),s.DC,PI)]+s.bheer(t,((-2.3,4.6),(-1.3,4.1),(1.5,4.7),(2.5,4.4),(.3,3.9)),('chief','kid2','novakg','mum2','kid1'),q=lambda i,n:H_('R',(.34,.20,1.35+.08*S_(t*9+i)),(.1,.2,1),'open')),s.chabiyan([(np.array([-.3+.9*i-.4,5.8-.4*i%2,2.3+.35*S_(t*5+i)]),t*6+i,.40) for i in range(3)]),free=True)
    def i2(s,t,T,W,H):
        X=[-4.6,-2.3,0.,2.3,4.6];D=.52;j=min(int(t/D),3);k=t/D-j;k=min(k,1);x=X[j]+(X[j+1]-X[j])*float(E3(k));z=1.86+.42*math.sin(PI*k);N=('fisher','mum2','cop2','novakg','teacher');A=[]
        for i,n in enumerate(N):
            near=abs(x-X[i])<.55;q={**khada(t+i),'head':((-1 if x>X[i] else 1)*min(abs(x-X[i])*.4,.7),.05,0),**H_('R' if x>X[i] else 'L',((.36 if x>X[i] else -.36),.22,1.36 if near else 1.05),((.4 if x>X[i] else -.4),.2,1),'open')}
            if n=='mum2':q['baal']=khare_baal(s.now)
            A.append((n,q,face('khush',eyes='dot' if near else 'happy',mouth='grin'),(X[i],1.6+.25*(i%2),0.),PI))
        P=np.array([x,1.15,z]);im=s.go(t,W,H,'sadak',ANDH(expo=1.82),[(0,((x*.86+.3,-2.6,1.35),(x,1.6,1.42),54,.05))],A,[s.kw.at(P+[0,0,.1],Ry(t*11),.62),s.pani.at(t,.22,.04,2.4),s.barf(t*1.3,x,-1.4,100)],free=True);a,b=s.px(P);im=FX.sparkle(im,a,b,100,1.,t*3);return FX.streaks(im,a-200,b,-1,.02,5,int(t*15),(160,420),40,a=.55,w=4)
    def i3(s,t,T,W,H):
        a=.55-.28*t;R=26;return s.go(t,W,H,'minar_top',ANDH(expo=1.55),[(0,((R*math.sin(a),-R*math.cos(a),25.),(0,4.,5.),64,-.05))],[],[barish_up(t*1.4,120,R*math.sin(a)*.6,-R*math.cos(a)*.6,15,8)],free=True,under=lambda im:s.batiyan(im,.75+.10*t,1.,1.1,al=t))
    def i4(s,t,T,W,H):
        w=wt('n7','beautiful')-s.t0;return s.neeche(t,W,H,[(0,((-.95,4.4,1.75),(-.60,6.7,1.78),46,.04)),(w-.1,((-.35,5.0,1.86),(-.62,6.7,1.86),38,-.03))],[('leom',{**khada(t),'head':(-.12,.08,.08),**H_('R',(.25,.06,1.18),(-.4,.1,1),'open')},face('khush',eyes='closed',mouth='smile'),s.LC,PI)],glow=.55)
    KOL=(('#3f9e5a','kn2'),('#c8643c','kd'),('#3f8fae','kr'),('#8e5fc0','kw'),('#e0a54a','kn2'))
    def i5(s,t,T,W,H):
        c_=[q-s.t0 for q in C5];j=max([i for i,q in enumerate(c_) if t>=q-.20] or [0]);v=t-c_[j];col,kn=s.KOL[j];p=s.GH;q=np.array([p[0]-.36,p[1]-.09,p[2]+1.0]);u=float(E3((v+.10)/.12));o=.55*float(E3((v-.02)/.28));sd=(-1)**j;K_=getattr(s,kn)
        im=s.go(max(v+.2,0),W,H,'sadak',ANDH(expo=1.85),[(0,((q[0]+.55*sd,q[1]-1.75,1.32),(q[0]+.12,q[1],1.13),46,.05*sd))],[(('teacher','fisher','news','novakg','mom')[j],{**khada(t),'kat':1,'hR' if sd>0 else 'hL':dict(world=(q[0]-.03*sd,q[1]-.40,q[2]+.02),hand='hold',dir=(.3*sd,.95,.0),z='top')},face('normal'),(q[0]-.50*sd,q[1]-.56,.12),-PI*.14*sd)],s.gate(p,o,col,False)+([s.pt.at(q,k=1.25),K_.at((q[0],q[1]-.27,q[2]+.03),Rx(PI/2)@Rz(PI/2*u),.60)] if o<.12 else [s.ujala_().at((p[0],p[1]-.02,p[2]))]),free=True);x,y=s.px(q)
        im=G(im,x,y,700,(1.,.84,.52),.35+.5*min(o*2,1));return FX.pop(im,x,y,v,420,j+1) if v>=0 else im
    def ujala_(s):
        if not hasattr(s,'_uj'):T=Thing();T.box(0,.02,.02,.96,.01,2.03,'#ffdca0',bevel=0,em=.65);s._uj=T
        return s._uj
    # ---------------------------------------------------------------- one each
    DN=9;DM=4
    def darwaze(s,o):
        """a whole wall of doors, o(i,j) = how far each is open"""
        if not hasattr(s,'_dw'):
            F=Thing();F.box(0,7.4,0,15.5,.5,11.2,'#4a4f86','plaster',0);C_=('#c8643c','#3f8fae','#3f9e5a','#e0a54a','#8e5fc0','#e5533d','#5f8f6a','#d1597f');s._dl={}
            for j in range(s.DM):
                z=j*2.7;F.box(0,6.75,z-.16,15.4,.95,.16,'#cfd4e4',bevel=.02)
                for i in range(s.DN):x=(i-4)*1.65;F.box(x,7.12,z,1.02,.06,2.06,'#ffdca0',bevel=0,em=.62);[F.box(x+q*.55,7.08,z,.10,.16,2.14,'#f7ead0',bevel=.015) for q in(-1,1)];F.box(x,7.08,z+2.06,1.2,.16,.12,'#f7ead0',bevel=.015)
            for k,c_ in enumerate(C_):L=Thing();L.box(-.49,0,0,.98,.07,2.04,c_,bevel=.015);[L.box(-.49,-.045,.2+.95*q,.70,.03,.75,_dk(c_),bevel=.02) for q in(0,1)];L.ball(-.86,-.08,1.0,.055,'#ffcf3a',sub=2);s._dl[k]=L
            s._dw=F
        P=[s._dw.at()]
        for j in range(s.DM):
            for i in range(s.DN):P.append(s._dl[(i*3+j*5)%8].at(((i-4)*1.65+.49,7.02,j*2.7),Rz(o(i,j))))
        return P
    LOG=('fisher','rose','kid2','novakg','mum2','teacher','bell','cop2','news','maya','kid1','chief','tylerp','cop1','mom')
    def j1(s,t,T,W,H):
        im=s.go(t,W,H,'maidan',ANDH(expo=1.60),[(0,((.8,-4.6-.5*t,1.2),(.0,6.5,4.1),66,.03))],[('dad',{**khada(t),'head':(0,.16,0)},face('normal'),(0.,4.4),0.)],s.darwaze(lambda i,j:0.)+[s.barf(t,0,-1.6,110,8.)],free=True,hide=KH2);x,y=s.px((0,4.4,1.));return G(im,x,y,620,(1.,.85,.55),.6)
    def log(s,t,rows,q=None,h=0.):
        A=[]
        for j in range(rows):
            for i in range(s.DN):
                n=s.LOG[(i+j*4)%len(s.LOG)];a={**khada(t+i+j),**(q(i,j) if q else {})}
                if n=='mum2':a['baal']=khare_baal(s.now)
                A.append((n,a,face('khush',eyes='happy',mouth='grin'),((i-4)*1.65+.06,6.52,j*2.7),h))
        return A
    def j2(s,t,T,W,H):return s.go(t,W,H,'maidan',ANDH(expo=1.65),[(0,((-4.4,-5.4,3.6),(.2,6.6,4.3),64,-.05))],s.log(t,s.DM,lambda i,j:H_('L',(-.20,.34,1.0),(0,1,.1),'fist')),s.darwaze(lambda i,j:0.)+[s.barf(t,0,-2.6,110,8.)],free=True,hide=KH2)
    def j3(s,t,T,W,H):
        w=wt('n8','each')-s.t0;o=lambda i,j:1.45*float(back(min(max((t-(.10+.045*i+.09*j))/.25,0),1)));u=min(max((t-.3)/.5,0),1);im=s.go(t,W,H,'maidan',ANDH(expo=1.70+.2*u),[(0,((3.4,-5.6,3.0),(-.1,6.6,4.4),64,.05))],s.log(t,s.DM,lambda i,j:{'hL':dict(p=(-.38,.12,1.45+.06*S_(t*9+i)),hand='open',dir=(-.2,0,1),z='top'),'hR':dict(p=(.38,.12,1.45-.06*S_(t*9+i)),hand='open',dir=(.2,0,1),z='top')} if t>.5 else {},h=PI if t>.5 else 0.),s.darwaze(o)+[s.barf(t,0,-2.6,100,8.)],free=True,hide=KH2);return G(im,960,440,1500,(1.,.84,.5),.42*u)
    # ---------------------------------------------------------------- Tyler
    TK=(-1.40,6.62,.54)
    def boond(s,t,p,n=16):
        r=np.random.default_rng(6);h=.70;return tukde([((p[0]+r.uniform(-.26,.26),p[1]-.10+r.uniform(-.12,.10),p[2]+(r.uniform(0,h)-1.8*t)%h),(.015,.015,.026),(0,0,i)) for i in range(n)],('#8fc3ff','#cfe6ff'))
    def tyl(s,t,q=None,f=None,h=PI*1.5-.35,p=None):return ('tylerp',{**khada(t),**(q or {})},f or face('dukhi',eyes='dot',look=(.4,-.1),mouth='wavy'),p or s.TK,h)
    def k1(s,t,T,W,H):
        w=wt('n9','pulls')-s.t0;j=.05*S_(t*13)*(w<t<w+.8);a=np.array(own(s.LC,PI,-.30,.06,.78))+[-j-.02,-.06,0];return s.neeche(t,W,H,[(0,((-.35,3.4,1.45),(-.95,6.6,1.52),52,.05))],[('leom',{**khada(t),'side':-.04+j,'head':(.55*float(E3((t-w-.15)/.25)),0,0),**H_('R',(.34,.20,1.10),(.1,.2,1),'point')},face('khush' if t<w+.2 else 'hairan',eyes='dot',look=(0,0) if t<w+.2 else (-.5,0),mouth='grin' if t<w+.2 else 'o'),s.LC,PI),s.tyl(t,{'lean':.06,'kat':1,'hR':dict(world=tuple(a),hand='fist',dir=(1,0,0),z='top')})],[s.boond(t,s.TK)])
    def k2(s,t,T,W,H):return s.neeche(t,W,H,[(0,((-1.10,4.7,1.72),(-1.50,6.6,1.78),42,-.05))],[s.tyl(t,{'side':.02*S_(t*23),'head':(0,-.04,0)},face('dukhi',eyes='cry',look=(.2,-.1),mouth='wavy'),PI-.15)],[s.boond(t,s.TK)])
    def k3(s,t,T,W,H):
        w=wt('n9','rocket')-s.t0;return s.neeche(t,W,H,[(0,((-2.15,3.35,1.05),(-1.55,6.6,1.32),50,.05)),(w-.12,((-1.05,3.6,1.20),(-1.46,6.6,1.36),46,-.05))],[s.tyl(t,{'side':.025*S_(t*27),'hL':dict(p=(-.10,.24,.92),hand='fist',dir=(.7,.1,.2),z='top'),'hR':dict(p=(.10,.26,.86),hand='fist',dir=(-.7,.1,.2),z='top')},face('dukhi',eyes='dot',look=(.2,-.1),mouth='grit'),PI-.1)],[s.boond(t,s.TK,26)],free=True)
    def k4(s,t,T,W,H):
        A=[s.tyl(t,{'head':(0,.02,0)},face('gussa',eyes='dot',look=(0,0),mouth='flat'),PI,(-.95,5.35,0.)),('kid1',{**khada(t+1),'head':(.25,0,0)},face('hairan',eyes='dot',look=(-.4,0),mouth='o'),(.15,6.45,.54),PI),('kid2',{**khada(t+2),'head':(-.25,0,0)},face('hairan',eyes='dot',look=(.4,0),mouth='o'),(-1.95,6.45,.30),PI),('chief',{**khada(t+3),'head':(.2,-.05,0)},face('hairan',eyes='dot',look=(-.4,.2),mouth='line'),(.95,6.55,.54),PI)];return s.neeche(t,W,H,[(0,((-.65,3.0,1.10),(-.85,5.6,1.22),52,.05))],A,[s.boond(t,(-.95,5.35,0.))])
    def k5(s,t,T,W,H):m=s.m('tyler1');return s.neeche(t,W,H,[(0,((-1.30,5.05,1.72),(-1.50,6.6,1.76),40,.04))],[s.tyl(t,{'side':.015*S_(t*25),'head':(-.05,-.02,.05*m)},face('rona',eyes='cry',brow=(.06,-.3),**talk(m,'wavy')),PI-.1)],[s.boond(t,s.TK)])
    # ---------------------------------------------------------------- the camera building
    def cam_b(s,t,W,H,keys,A=(),o=0.,red=True,lv=.34,ex=(),L=None,glow=.42,**k):
        s.ey(keys,t);rl=red and o<.05;im=s.go(t,W,H,'camghar',L or ANDH(expo=k.pop('expo',1.75)),keys,list(A),s.gate(s.CG,o,'#4a5f9a')+([s.lock(s.CG,red=True,k=1.25)] if rl else [])+[s.pani.at(t,lv,.05,2.4),s.barf(t*1.4,0,k.pop('by',-1.),110)]+list(ex),under=(lambda q:s.chamak(q,s.lp(s.CG),True,r=240,k=.9)) if rl else None,**k)
        if A and L is None:x,y=s.px((0,2.4,1.1));im=G(im,x,y,1300,(1.,.82,.52),glow)
        return im
    def l1(s,t,T,W,H):return s.cam_b(t,W,H,[(0,((-3.6,-7.6,1.1),(.2,4.4,4.1),66,.06))],expo=1.60,free=True)
    def l2(s,t,T,W,H):return s.cam_b(t,W,H,[(0,((-7.5,-9.5,9.5),(.8,2.5,.9),62,-.06))],expo=1.60,free=True,lv=.30+.10*t,ex=[chhinte((t*1.6+i*.3)%.7,(q*6.6,-1.+i,.45),1.4,16,i) for i,q in enumerate((-1,1,-1,1))])
    def dead(s,im,on=0.):
        """the twelve screens, dead"""
        k=np.zeros((90,160,3),np.uint8);k[:]=(16,20,40);cv2.line(k,(20,86),(90,4),(30,36,62),10,cv2.LINE_AA)
        for z in(3.09,2.02,.95):
            for x in(-2.85,-.95,.95,2.85):im=chipka(s,im,k,[(x-.86,2.85,z+.475),(x+.86,2.85,z+.475),(x+.86,2.85,max(z-.475,1.03)),(x-.86,2.85,max(z-.475,1.03))],1.)
        return im
    def p2k(s,t,z=.98):
        if not hasattr(s,'_pk'):s._pk=Pani(-4.7,4.7,-6.4,2.95,30,24)
        return s._pk.at(t,z,.035,2.2)
    KP=(.25,1.35)
    def andar(s,t,W,H,keys,q,f,p=None,h=PI,z=.98,**k):return s.go(t,W,H,'kontrol',ANDHG(expo=1.75),keys,[('crane',{**khada(t),**q},f,p or s.KP,h)] if f else [],[s.p2k(t,z)],under=s.dead,**k)
    def l3(s,t,T,W,H):
        w=wt('n10','dead')-s.t0;return s.andar(t,W,H,[(0,((-3.3,-4.6,2.3),(.3,2.0,1.75),62,.05)),(w-.45,((1.9,-2.6,1.75),(.15,2.2,1.85),58,-.05))],{'head':(.3*S_(t*2),.02,0),'hL':dict(p=(-.44,.14,1.05),hand='open',dir=(-.8,.2,.2),z='top'),'hR':dict(p=(.44,.14,1.05),hand='open',dir=(.8,.2,.2),z='top')},face('dara',eyes='wide',mouth='wavy'),free=True)
    def l4(s,t,T,W,H):
        w=wt('n10','chest')-s.t0;return s.andar(t,W,H,[(0,((-.35,-1.6,1.55),(.2,1.4,1.35),48,.05)),(w-.25,((.55,-1.25,1.55),(.25,1.35,1.26),48,-.04))],{'side':.03*S_(t*3),'head':(.25*S_(t*1.7),.02,0),'hL':dict(p=(-.44,.20,1.12+.04*S_(t*5)),hand='open',dir=(-.8,.3,.3),z='top'),'hR':dict(p=(.44,.20,1.12-.04*S_(t*5)),hand='open',dir=(.8,.3,.3),z='top')},face('dara',eyes='wide' if t<w else 'dot',look=(.3*S_(t*1.7),.2),mouth='wavy'))
    def l5(s,t,T,W,H):
        q=s.lp(s.CG);im=s.cam_b(t,W,H,[(0,((.35,2.25,1.45),(-.22,4.3,1.12),46,.05)),(1.05,((-.55,2.95,1.10),(-.34,4.3,1.05),40,-.05))],free=True,by=.2);return s.chamak(im,q,True,r=520,k=.7+.25*S_(t*6))
    def l6(s,t,T,W,H):
        z=abs(S_(t*3));w=wt('n10','wrong')-s.t0;im=s.andar(t,W,H,[(0,((-.45,-3.7,1.35),(.0,-.6,1.28),46,.04)),(w-.10,((.10,-2.95,1.40),(.0,-.6,1.42),40,-.04))],{'lean':.08,'head':(0,.0,0),'hL':dict(p=(-.27,.42,1.16),hand='flat',dir=(0,.3,1),z='top'),'hR':dict(p=(.27,.42,1.20),hand='flat',dir=(0,.3,1),z='top')},face('dara',eyes='wide',look=(0,.1),mouth='open' if t<w else 'wavy',k=.4),p=(0,-.60));x,y=s.px((-.75,-1.1,1.0));return sheesha(G(im,x,y,700,(1.,.12,.18),.45),.20)
    # ---------------------------------------------------------------- he never gave me a key
    DP5=(.55,2.35);LP5=(-.35,2.45);TP5=(-1.25,2.65)
    def teen(s,t,dq=None,df=None,lq=None,lf=None,tq_=None,tf=None,who='dlt',dn='dad'):
        A=[(dn,{**khada(t),**(dq or {})},df or face('dukhi',eyes='dot',mouth='line'),s.DP5,PI),('leom',{**khada(t+1),**(lq or {})},lf or face('normal',eyes='dot',look=(.4,-.2),mouth='line'),s.LP5,PI),('tylerp',{**khada(t+2),**(tq_ or {})},tf or face('dukhi',eyes='dot',look=(.4,-.2),mouth='wavy'),s.TP5,PI)];return [a for a,n in zip(A,'dlt') if n in who]
    def m1(s,t,T,W,H):
        w=wt('n11','once')-s.t0;R=own(s.DP5,PI,.0,.46,1.02);return s.cam_b(t,W,H,[(0,((-.55,-1.4,1.25),(.10,2.3,1.12),52,.05)),(w-.10,((.85,.35,1.25),(.55,2.2,1.10),44,-.05))],s.teen(t,{'kat':0,'head':(.06*S_(t*9),-.18,0),'hL':dict(p=(-.15,.40,1.02),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.15,.42,.96+.05*S_(t*15)),hand='hold',dir=(-.4,.3,.6),z='top')},face('soch',eyes='dot',look=(.2*S_(t*9),.7),mouth='line'),{'head':(-.4,-.08,0)},None,{'head':(-.35,-.04,0)}),ex=[s.ring.at(R,Ry(.45*S_(t*8)),1.35)],by=-2.)
    def m2(s,t,T,W,H):
        u=float(E3((t-.15)/.35));return s.cam_b(t,W,H,[(0,((.35,.05,1.35),(.52,2.3,1.38),42,.03))],s.teen(t,{'head':(.30*u,-.18+.20*u,0),'hL':dict(p=(-.15,.40,.98),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.15,.40,.98),hand='fist',dir=(-.3,.3,1),z='top')},face('dukhi',eyes='dot',look=(-.2*u,.6-.6*u),mouth='line'),who='d'),ex=[s.ring.at(own(s.DP5,PI,.0,.46,1.02),Ry(.3*S_(t*5)),1.35)],by=-2.)
    def m3(s,t,T,W,H):m=s.m('dad1');return s.cam_b(t,W,H,[(0,((-.35,-.55,1.30),(.20,2.3,1.30),46,-.04))],s.teen(t,{'head':(.35,-.06,.05*m)},face('dukhi',eyes='dot',look=(-.4,.2),**talk(m,'wavy')),{'head':(-.35,.06,0)},face('dara',eyes='dot',look=(.4,-.3),mouth='o'),who='dl'),ex=[s.belt(s.DP5,PI,t)],by=-2.)
    def o1(s,t,T,W,H):
        w=wt('n12','hand')-s.t0;k=float(E3((t-w)/.35));return s.cam_b(t,W,H,[(0,((-1.65,.15,.98),(-1.22,2.6,.86),46,.05))],s.teen(t,tq_={'head':(-.05,-.14*k,0),'hR':dict(p=(lerp(.30,.17,k),lerp(.10,.16,k),lerp(.80,.68-.02*S_(t*9),k)),hand='fist',dir=(-.3,.2,-1),z='top')},tf=face('dukhi',eyes='dot',look=(.2,.6*k),mouth='line'),who='t'),by=-2.)
    def tkey(s,t,W,H,keys,q,f,z=.90,sc=.40,**k):
        P=own(s.TP5,PI,.10,.42,z);return s.cam_b(t,W,H,keys,s.teen(t,tq_={'hR':dict(p=(.13,.36,z),hand='flat',dir=(-.3,.6,.4),z='top'),**q},tf=f,who='t'),ex=[s.k6.at(P+[0,-.05,.11],Rz(.15)@Ry(.5+.05*S_(t*3)),sc)],by=-2.,**k)
    def o2(s,t,T,W,H):
        m=s.m('tyler2');im=s.tkey(t,W,H,[(0,((-1.0,.35,1.28),(-1.20,2.6,1.14),46,-.05))],{'head':(-.10,-.02,.05*m)},face('dukhi',eyes='dot',look=(.3,-.2),**talk(m,'wavy')));x,y=s.px(own(s.TP5,PI,.10,.42,.94));return FX.sparkle(im,x,y,150,1.,t*2)
    def o3(s,t,T,W,H):
        m=s.m('tyler2');w=wt('tyler2','so')-s.t0;C_=(.55,2.2);Y=(-.35,2.05);P=np.array([.06,1.86,.52]);k=float(E3((t-w+.4)/.5));G_=P+np.array([-.22,0,-.02])*k;return s.cam_b(t,W,H,[(0,((-1.1,-1.35,1.05),(.10,2.1,.98),52,.05)),(w-.1,((.55,-.9,.95),(.08,2.1,.92),48,-.05))],[('crane',s.ghut(t,1.,{'head':(.25,-.06,0),'hL':dict(world=tuple(P+[.10,0,-.02]),hand='fist',dir=(-1,-.2,0),z='top')}),face('khush',eyes='happy',mouth='smile'),C_,PI/2+.75),('tyler6',{**khada(t),'head':(-.35,.08,0),'hL':dict(world=tuple(P+[-.30,.0,-.12]),hand='open',dir=(1,0,.5),z='top'),'hR':dict(world=tuple(P+[-.20,-.03,-.14]),hand='open',dir=(1,0,.5),z='top')},face('chamak',eyes='dot',look=(.5,-.3),mouth='grin'),Y,PI*1.5-.70)],lv=-1.,red=False,L=look('subah',mul=(1.05,.96,.86)),ex=[s.k6.at(G_+[0,-.05,.08],Rz(.1)@Ry(.4),.38)],by=-30.)
    def ghut(s,t,k=1.,q=None):
        """on one knee"""
        a=khada(t);b={**khada(t),'hip':(0,0,-.28),'fL':dict(p=(-.12,.20,0),pole=(-.1,1,.2)),'fR':dict(p=(.12,-.30,.03),pitch=-.7,pole=(.1,1,-.3))};o=blend(a,b,k) if k<.999 else b;return {**{x:y for x,y in o.items() if y is not None},**(q or {})}
    def o4(s,t,T,W,H):return s.tkey(t,W,H,[(0,((-1.00,.85,1.22),(-1.18,2.4,1.10),46,.04))],{'kat':1,'head':(-.05,-.20,0)},face('dukhi',eyes='dot',look=(.1,.8),mouth='line'),free=True)
    def o5(s,t,T,W,H):m=s.m('tyler3');return s.tkey(t,W,H,[(0,((-1.55,.85,1.18),(-1.24,2.6,1.18),42,-.04))],{'head':(.05,-.12,.05*m)},face('rona',eyes='cry',look=(.1,.5),brow=(.06,-.3),**talk(m,'wavy')),z=.74)
    # ---------------------------------------------------------------- click
    def p1(s,t,T,W,H):
        w=.12;q=np.array([s.CG[0]-.36,s.CG[1]-.09,.72]);u=float(E3((t-w+.10)/.14));im=s.cam_b(t,W,H,[(0,((-.85,2.55,1.05),(-.32,4.3,.86),42,.05))],[('tylerp',{**khada(t),'kat':1,'hR':dict(world=(q[0]+.10,q[1]-.34,q[2]+.03),hand='hold',dir=(-.4,.9,0),z='top')},face('normal'),(.42,3.25),PI*.18)],red=t<w,ex=[s.pt.at(q,k=1.2),s.k6.at((q[0],q[1]-.26,q[2]+.03),Rx(PI/2)@Rz(PI/2*u),.55)]+([s.lock(s.CG,k=1.25,off=True)] if t>=w else []),free=True,by=.2);return FX.pop(im,*s.px(q),t-w,420) if t>w else im
    def p2(s,t,T,W,H):
        a=wt('n14','opens')-s.t0-.10;b=wt('n14','rushes')-s.t0-.10;c_=wt('n14','so')-s.t0;o=1.35*float(out(max(t-a,0)/.25));v=max(t-a,0);u=min(max((t-c_+.25)/.9,0),1);A=[]
        if u>0:y=4.6-1.9*float(out(u));z=.35*math.sin(PI*min(u*1.15,1));A=[('crane',{**khada(t),'air':1,'lean':.42*u+.1,'hL':dict(p=(-.42,.40,1.30+.08*S_(t*15)),hand='open',dir=(-.5,.6,.6),z='top'),'hR':dict(p=(.42,.40,1.30-.08*S_(t*15)),hand='open',dir=(.5,.6,.6),z='top'),'fL':dict(p=(-.14,-.25,.12),pitch=-.7),'fR':dict(p=(.14,-.40,.20),pitch=-.7)},face('dara',eyes='squeeze',mouth='shout',k=.8),(.05,y,z),PI)]
        ex=[lehar(v)] if t>a+.04 else [];ex+=[chhinte((v*1.4+i*.23)%.75,(.5*(i-1),3.3-.5*i,.4),1.,22,i) for i in range(4)] if v>.05 else [];im=s.cam_b(t,W,H,[(0,((1.7,-.5,1.15),(.0,4.2,1.05),54,.05)),(c_-.28,((-1.7,-1.6,1.10),(.0,3.6,1.05),54,-.06))],A,o=o,red=False,lv=.34+.12*min(v,1),ex=ex,free=True,shake_=.07*min(v*4,1)*math.exp(-1.3*v),by=-1.8);return im
    CK=(.35,2.55);TC=(-.38,2.40)
    def baap(s,t,W,H,keys,cq,cf,tq_,tf,cn='crane',ex=(),A=(),hc=PI/2+.55,ht=PI*1.5-.50,**k):
        """Crane on his knee in the water, Tyler holds him"""
        return s.cam_b(t,W,H,keys,[(cn,s.ghut(t,1.,cq),cf,s.CK,hc),('tylerp',{**khada(t),**tq_},tf,s.TC,ht)]+list(A),o=1.35,red=False,lv=k.pop('lv',.16),ex=[s.boond(t,(*s.CK,0.)),*ex],by=-2.,**k)
    def p3(s,t,T,W,H):
        u=float(E3(t/.35));cq={'lean':.25*(1-u)+.10,'head':(.20,-.10,0),'hL':dict(world=(s.TC[0]+.12,s.TC[1]-.12,.98),hand='fist',dir=(-1,0,0),z='top')};return s.baap(t,W,H,[(0,((.95,-.75,1.0),(.0,2.5,.92),50,.06))],cq,face('dard',eyes='squeeze',mouth='open',k=.5),{'side':.05*(1-u)*S_(t*19),'lean':-.05,'head':(-.25,-.02,0),'hL':dict(world=(s.CK[0]-.20,s.CK[1]-.20,.78),hand='fist',dir=(1,0,.2),z='top'),'hR':dict(world=(s.CK[0]-.24,s.CK[1]-.05,.70),hand='fist',dir=(1,0,.2),z='top')},face('gussa',eyes='dot',mouth='grit'),lv=.28,shake_=.05*math.exp(-5*t))
    def p4(s,t,T,W,H):return s.baap(t,W,H,[(0,((.05,.45,1.10),(.33,2.5,1.12),42,-.05))],{'head':(.05,-.16,.05)},face('dukhi',eyes='dot',look=(-.2,.3),mouth='wavy'),{},face('normal'),free=False)
    def p5(s,t,T,W,H):
        def tx(i):
            nm,pl=(('fisher','bandar'),('rose','ghar'),('teacher','bazaar'),('novak','novak_ghar'),('kid2','kamra'),('bell','bakery'))[i];return s.tasveer(f'cc{i}',lambda:cctv(s.scene(pl,((1.2,-3.4,2.6),(0,.2,.8),46,0.),'ghar_raat' if pl not in('bandar','bazaar') else NIGHT(),[(nm,khada(i),face('normal'),(0,.0),PI+.3)],props=[],W=480,H=270),i*7.,f'CAM {i*7+3:02d}'))
        L=[tx(i) for i in range(6)]
        def u(im):
            n=0
            for z in(3.09,2.02,.95):
                for x in(-2.85,-.95,.95,2.85):im=chipka(s,im,L[(n*5+n//4)%6],[(x-.86,2.85,z+.475),(x+.86,2.85,z+.475),(x+.86,2.85,z-.475),(x-.86,2.85,z-.475)],1.05);n+=1
            return im
        return s.go(t,W,H,'kontrol',GR(expo=1.35),[(0,((1.6,-3.0,1.75),(-.1,2.2,1.95),56,.05))],[('crane',{**khada(t),'head':(.15*S_(t),.08,0)},face('normal'),(-.55,-.2),.05)],[],under=u,free=True)
    def p6(s,t,T,W,H):return s.baap(t,W,H,[(0,((-.55,-.55,1.02),(.02,2.5,.98),46,.05))],{'head':(.10+.25*float(E3(t/.4)),-.02,0),'hL':dict(world=(s.TC[0]+.10,s.TC[1]-.12,.76),hand='flat',dir=(-1,0,.1),z='top')},face('hairan',eyes='dot',look=(-.4,-.1),mouth='line'),{'head':(-.30,-.06,0),'hL':dict(world=(s.CK[0]-.18,s.CK[1]-.20,.72),hand='flat',dir=(1,0,.1),z='top')},face('dukhi',eyes='cry',look=(.4,.2),mouth='wavy'))
    def p7(s,t,T,W,H):
        w=wt('n14','first')-s.t0;return s.baap(t,W,H,[(0,((-.28,.55,1.12),(.30,2.5,1.14),40,.04)),(w-.15,((.15,.45,1.12),(-.10,2.45,1.12),44,-.04))],{'head':(.32,.0,0)},face('hairan' if t<w else 'pyaar',eyes='wide' if t<w-.5 else 'dot',look=(-.45,-.05),mouth='o' if t<w else 'wavy'),{'head':(-.32,-.05,0)},face('dukhi',eyes='cry',look=(.45,.1),mouth='smile'))
    def q1(s,t,T,W,H):
        m=s.m('crane1');w=wt('crane1','if')-s.t0;return s.baap(t,W,H,[(0,((-.10,.55,1.10),(.33,2.5,1.10),42,.04)),(w-.1,((.65,.35,1.0),(.25,2.5,1.05),44,-.05))],{'head':(.12,-.10,.05*m),'hR':dict(p=(.34,.26,.84+.04*m),hand='open',dir=(.3,.5,.6),z='top')},face('dukhi',eyes='dot',look=(-.1,.4),**talk(m,'wavy')),{'head':(-.3,-.08,0)},face('dukhi',eyes='dot',look=(.4,.2),mouth='line'))
    def q2(s,t,T,W,H):m=s.m('crane1');return s.baap(t,W,H,[(0,((.10,1.0,1.10),(.32,2.5,1.14),38,.03))],{'head':(.15,-.02,.05*m)},face('rona',eyes='cry',look=(-.3,0),brow=(.06,-.3),**talk(m,'wavy')),{},face('dukhi'))
    DK=(1.24,2.92)
    def dadc_(s,t,q=None,f=None,h=PI+.25,p=None):return ('dadc',{**khada(t+1),**(q or {})},f or face('khush',eyes='dot',look=(-.3,.4),mouth='smile'),p or s.DK,h)
    def q3(s,t,T,W,H):
        w=wt('n15','around')-s.t0;u=float(E3((t-w+.55)/.5));on=t>=w-.05;a=np.array(s.CK);C0=np.array([.98,2.50,1.24]);C1=np.array([a[0]+.06,a[1]+.10,1.16]);R=C0+(C1-C0)*u+np.array([0,0,.16])*math.sin(PI*u);z=.98;hl=(a[0]-.10,a[1]+.02,z) if on else tuple(R+[-.20,.02,-.04]);hr=(a[0]+.26,a[1]+.06,z) if on else tuple(R+[.20,.02,-.04]);return s.baap(t,W,H,[(0,((-.75,-.9,1.18),(.40,2.6,1.12),52,-.05))],{'head':(-.15,.02,0)},face('hairan',eyes='dot',look=(.3,-.3),mouth='o') if t<w+.3 else face('pyaar',eyes='dot',look=(.3,-.3),mouth='wavy'),{'head':(-.3,.05,0)},face('khush',eyes='dot',look=(.4,-.2),mouth='smile'),cn='cranec' if on else 'crane',ex=[] if on else [s.kot.at(R,Rz(.15),1.0)],A=[s.dadc_(t,{'lean':.12,'head':(.15,-.12,0),'hL':dict(world=hr if False else hl,hand='flat' if on else 'fist',dir=(-.4,-.6,-.2),z='top'),'hR':dict(world=hl if False else hr,hand='flat' if on else 'fist',dir=(-.2,-.6,-.2),z='top')},h=PI-.45,p=(1.06,2.84))])
    def q4(s,t,T,W,H):
        m=s.m('dad2');w=wt('dad2','watch')-s.t0;return s.baap(t,W,H,[(0,((.05,.05,1.05),(.62,2.8,1.22),46,.04)),(w-.12,((1.15,.65,1.25),(.90,3.0,1.36),42,-.04))],{'head':(-.25,.10,0)},face('hairan',eyes='dot',look=(.4,-.4),mouth='line'),{},face('normal',eyes='dot',look=(.4,-.4)),cn='cranec',A=[s.dadc_(t,{'head':(.22,-.10,.05*m),'hL':dict(p=(-.30,.28,.98),hand='open',dir=(-.2,.6,.6),z='top')},face('pyaar',eyes='dot',look=(-.3,.4),**talk(m,'smile')))])
    def q5(s,t,T,W,H):
        m=s.m('dad2');return s.baap(t,W,H,[(0,((-2.3,-1.9,1.35),(.15,3.2,1.18),52,.05))],{'head':(-.25,.10,0)},face('pyaar',eyes='dot',look=(.4,-.4),mouth='smile'),{'head':(-.3,.10,0)},face('khush',eyes='dot',look=(.4,-.4),mouth='smile'),cn='cranec',A=[s.dadc_(t,{'head':(.15,-.02,.05*m),'hR':dict(p=(.42,.02,1.10),hand='open',dir=(.6,-.6,.5),z='top')},face('pyaar',eyes='dot',look=(-.3,.3),**talk(m,'smile'))),('leom',{**khada(t+2),'head':(-.15,.05,0)},face('khush',eyes='happy',mouth='smile'),(-1.15,2.85),PI*1.5-.6)],ex=[s.ujala_().at((0,4.55,0))])
    # ---------------------------------------------------------------- four in the morning
    LB=(-.42,.05);DB=(.52,.08)
    def banch(s):
        if not hasattr(s,'_bn'):T=Thing();T.box(.05,.10,.27,2.1,.42,.07,'#c98a4a','wood',.02);[T.box(.05+q*.85,.10,0,.09,.34,.27,'#a8713f','wood',.015) for q in(-1,1)];s._bn=T
        return s._bn.at()
    def tukda(s):
        """a slice of wedding cake on a plate"""
        if not hasattr(s,'_tk'):T=Thing();T.cyl(0,0,0,.15,.018,'#ffffff',n=26);T.box(0,0,.02,.17,.11,.075,'#fff6ec',bevel=.015);T.box(0,0,.045,.175,.115,.018,'#ff9fb8',bevel=.004);T.box(0,0,.095,.17,.11,.03,'#ff9fb8',bevel=.012);T.ball(.03,0,.145,.028,'#e5383b',sub=2);s._tk=T
        return s._tk
    def betha(s,t,q=None):a={**baitha(t,.34),'desk':0};return {**a,**(q or {})}
    BK=dict(expo=1.42,mul=(1.08,.94,.82))
    def nan(s,t,W,H,keys,A,ex=(),bench=True,cake=True,**k):
        """in the bakery at four in the morning"""
        im=s.go(t,W,H,'bakery',GR(**s.BK),keys,A,([s.banch()] if bench else [])+([s.cake.at((-1.75,.42,.67),k=.62)] if cake else [])+[aag(t*.7)]+list(ex),**k);return im
    def leoB(s,t,q=None,f=None):return ('leomk',s.betha(t,q),f or face('khush',eyes='dot',look=(.3,0),mouth='smile'),s.LB,PI)
    def dadB(s,t,q=None,f=None):return ('dadc',s.betha(t+1,q),f or face('khush',eyes='dot',look=(-.3,.2),mouth='smile'),s.DB,PI)
    def plate(s,q=None):return dict(hL=dict(p=(-.13,.36,.72),hand='flat',dir=(.4,.8,.2),z='top'),**(q or {}))
    def r1(s,t,T,W,H):
        w=wt('n16','the',1)-s.t0
        return s.go(t,W,H,'sadak',NIGHT(expo=1.42),[(0,((-3.8,-4.8,1.5),(.6,4.6,2.1),62,.05))],[],s.gate(s.GH,1.1,'#8a4a3c')+s.gate(s.PS,1.1,'#2f4f9e')+[s.zam(-6,6,2.9,4.4,.14),s.barf(t*.6,0,.8,120),s.to.at((-1.9,-1.1,.02),Rx(-PI/2)@Rz(.5),1.2),s.to.at((1.2,.3,.02),Rx(-PI/2)@Rz(2.),1.2),s.rassi.at((s.WIN[0],s.WIN[1]-.35,4.0))],free=True)
    def r2(s,t,T,W,H):
        A=[('fisherk',(-2.55,1.25)),('mayak',(-1.45,1.30)),('mum2k',(-.62,1.38)),('teacherk',(.55,1.42)),('novakk',(1.30,1.25)),('tylerk',(.98,.55)),('leomk',(-.42,.30)),('momk',(2.75,1.35)),('cranec',(1.75,1.35))];o=[]
        for i,(n,p) in enumerate(A):
            q={**khada(t+i*.7),'head':(.25*S_(i*2.3),.0,.04*S_(t*2+i)),'hR':dict(p=(.13,.34,.86+.03*S_(t*3+i)),hand='hold',dir=(-.2,.4,1),z='top',over=cheez('cup',('#ff6b35','#3f8fae','#e5a53c')[i%3]))}
            if n=='mum2k':q['baal']=khare_baal(s.now)
            if n=='leomk':q=s.betha(t)
            o.append((n,q,face('khush',eyes='happy' if i%3 else 'dot',mouth='smile'),p if n!='leomk' else s.LB,PI))
        return s.nan(t,W,H,[(0,((-1.7,-3.4,1.75),(.10,1.,.98),60,.05))],o,free=True)
    def r3(s,t,T,W,H):
        A=[];ex=[]
        for i,(n,p) in enumerate((('novakk',(-.70,.55)),('fisherk',(.10,.80)),('mayak',(.85,.45)))):
            b=max(0,S_(t*6+i*2.1));q={**khada(t+i),'head':(.2*(1-i),-.05-.06*b,0),'hL':dict(p=(-.12,.36,.92),hand='flat',dir=(.4,.8,.2),z='top'),'hR':dict(p=(.14-.06*b,.32,.98+.16*b),hand='fist',dir=(-.4,.1,.8),z='top')};A.append((n,q,face('khush',eyes='happy',mouth='open' if b>.5 else 'smile',k=.5),p,PI));ex.append(s.tukda().at(own(p,PI,-.12,.46,.95*(1. if i!=2 else .92)),Rz(.4*i),1.05))
        return s.nan(t,W,H,[(0,((.95,-1.9,1.35),(.08,.7,1.12),52,-.05))],A,ex,bench=False)
    def r4(s,t,T,W,H):
        w=wt('n16','explain')-s.t0;p=(-.72,.45);return s.nan(t,W,H,[(0,((-.75,-1.7,1.45),(-1.15,.5,1.30),50,.05)),(w,((-.55,-1.0,1.45),(-.75,.45,1.40),42,-.04))],[('chief',{**khada(t),'head':(.25 if t<w else 0,.0,0),**s.plate2()},face('khush',eyes='happy',mouth='grin') if t<w+.1 else face('sharm',eyes='dot',look=(.6*S_(t*4),0),mouth='wavy'),p,PI),('teacherk',{**khada(t+1),'head':(.3,0,0)},face('khush',eyes='dot',look=(-.5,0),mouth='smile'),(.15,.75),PI)],[s.tukda().at(own(p,PI,-.12,.50,.98),Rz(.4),1.2)],bench=False)
    def plate2(s):return dict(hL=dict(p=(-.12,.38,.92),hand='flat',dir=(.4,.8,.2),z='top'),hR=dict(p=(.16,.34,1.02),hand='fist',dir=(-.4,.1,.8),z='top'))
    def r5(s,t,T,W,H):
        u=float(E3(min(max((t-.10)/.7,0),1)));a=khada(t);b=s.betha(t+1);o=blend(a,b,u) if u<.999 else b;o={k:v for k,v in o.items() if v is not None};return s.nan(t,W,H,[(0,((-.75,-2.6,1.10),(.08,.1,.80),52,.05))],[s.leoB(t,{'head':(-.45*u,.10,0)},face('khush',eyes='dot',look=(.5,-.3),mouth='smile')),('dadc',{**o,'head':(.25,-.08,0)},face('khush',eyes='dot',look=(-.4,.3),mouth='smile'),(s.DB[0],s.DB[1]),PI)],free=False)
    def chabi1(s,P,k=.62,R=None):return s.kz.at(P,R if R is not None else Rz(.2)@Ry(1.45),k)
    def r6(s,t,T,W,H):
        w=wt('n16','puts')-s.t0;u=float(E3((t-w+.1)/.4));P=np.array([.02,-.36,.66]);a=P+np.array([.28,-.02,.22])*(1-u);return s.nan(t,W,H,[(0,((-.10,-2.3,1.12),(.05,.05,1.02),56,-.05)),(w+.35,((.10,-1.85,1.20),(.08,-.05,1.02),56,.05))],[s.leoB(t,{'head':(-.25,-.14,0),'hL':dict(world=tuple(P+[-.03,.04,-.06]),hand='flat',dir=(1,-.2,.1),z='top')},face('hairan',eyes='dot',look=(.3,.6),mouth='o')),s.dadB(t,{'head':(.25,-.16,0),'hR':dict(world=tuple(a+[.10,.06,.05]),hand='fist',dir=(-1,-.1,-.3),z='top')},face('pyaar',eyes='dot',look=(-.3,.6),mouth='smile'))],[s.chabi1(a+np.array([0,-.06,.03]),.50)],free=True)
    def r7(s,t,T,W,H):
        P=np.array([-.05,-.38,.72]);im=s.nan(t,W,H,[(0,((-.02,-1.55,1.05),(-.09,-.3,.74),36,.05)),(wt('n16','rusty')-s.t0-.15,((.05,-1.30,.98),(-.09,-.36,.74),33,-.05))],[s.leoB(t,{'kat':1,'hL':dict(world=tuple(P+[-.05,.07,-.09]),hand='flat',dir=(1,-.2,.1),z='top'),'hR':dict(world=tuple(P+[-.14,.08,-.11]),hand='flat',dir=(1,-.1,.1),z='top')},face('normal'))],[s.chabi1(P+np.array([.0,-.05,.02]),.50)],free=True);x,y=s.px(P);return FX.sparkle(im,x+40,y-50,130,1.,t*1.5)
    def r8(s,t,T,W,H):m=s.m('dad3');return s.nan(t,W,H,[(0,((.16,-1.75,1.04),(.12,.05,.98),50,.04))],[s.leoB(t,{'head':(-.45,.10,0)},face('chamak',eyes='dot',look=(.5,-.3),mouth='smile')),s.dadB(t,{'head':(.35,-.08,.04*m)},face('pyaar',eyes='dot',look=(-.4,.3),**talk(m,'smile')))])
    def r9(s,t,T,W,H):m=s.m('leo5');return s.nan(t,W,H,[(0,((-.30,-1.15,.98),(-.41,.05,.96),42,-.04))],[s.leoB(t,{'head':(-.25,.06,.05*m)},face('normal',eyes='dot',look=(.4,-.4),**talk(m,'smile')))])
    # ---------------------------------------------------------------- ten years ago, tonight
    def s1(s,t,T,W,H):m=s.m('dad4');return s.nan(t,W,H,[(0,((.65,-1.25,1.10),(.51,.08,1.10),42,.04))],[s.dadB(t,{'head':(.15,-.06,.04*m)},face('soch',eyes='dot',look=(-.2,.1),**talk(m,'line')))])
    PUR=dict(mul=(.86,.80,1.05))
    def pur(s,im):
        """memory: soft bright edge"""
        H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W];d=np.clip((np.hypot((xx/W-.5)*1.15,(yy/H-.5)*1.15)-.40)/.32,0,1)[...,None]**1.5;return (im*(1-d*.55)+np.array([214,205,240])*d*.55).astype(np.uint8)
    CR=(-1.6,1.1)
    def s2(s,t,T,W,H):return s.pur(s.go(t,W,H,'sadak',NIGHT(expo=1.35),[(0,((1.9,-4.6,1.4),(-.6,1.8,1.25),60,.05))],[('dad',{**khada(t),'head':(-.4,-.02,0),'hL':dict(p=(-.42,.12,1.05),hand='open',dir=(-.6,.2,.6),z='top'),'hR':dict(p=(.42,.12,1.05),hand='open',dir=(.6,.2,.6),z='top')},face('dara',eyes='dot',mouth='o'),(-3.75,.75),PI*1.5+.5)],s.gari(s.CR,0.,None,s.car2)+[dhuan((-2.7,1.1,.95),t),s.zam(-7,7,-2.2,2.2,.0,5),s.zam(-6,6,2.9,4.4,.14),s.barf(t*1.4,0,-.6,190)],free=True))
    def s3(s,t,T,W,H):
        w=wt('dad4','car')-s.t0;return s.pur(s.go(t,W,H,'sadak',NIGHT(expo=1.38),[(0,((1.35,-2.6,1.25),(.55,.75,1.12),50,-.05)),(w-.10,((-3.9,-2.5,1.35),(-1.7,1.0,1.0),54,.06))],[('momp',{**khada(t),'lean':.08,'head':(.05,-.05,.05*S_(t*5)),'hL':dict(p=(-.12,.34,.74),hand='flat',dir=(.8,.2,.1),z='top'),'hR':dict(p=(.14,.34,.62),hand='flat',dir=(-.8,.2,.1),z='top')},face('dard',eyes='squeeze' if S_(t*4)>0 else 'dot',mouth='grit'),(.35,.70),PI),('dad',{**khada(t+1),'head':(.4 if t<w else -.1,-.05,0),'hL':dict(p=(-.40,.24,.98),hand='open',dir=(-.8,.3,.3),z='top')},face('dara',eyes='dot',look=(-.4,.2),mouth='wavy'),(1.15,.95) if t<w else (-3.0,.35),PI if t<w else PI*1.5+.4)],s.gari(s.CR,0.,None,s.car2)+[dhuan((-2.7,1.0,.95),t*1.4,14),s.zam(-7,7,-2.2,2.2,.0,5),s.barf(t*1.4,0,-.8,170)]))
    def dastak(s,t,W,H,p,col,keys,**k):
        """dad knocks at a door, ten years ago"""
        j=abs(S_(t*13));z=p[2] if len(p)>2 else 0.;return s.pur(s.go(t,W,H,k.pop('place','sadak'),k.pop('L',NIGHT(expo=1.38)),keys,[('dad',{**khada(t),'lean':.06,'hL':dict(world=(p[0]-.16,p[1]-.20-.12*j,z+1.16),hand='fist',dir=(.3,1,.3),z='top')},face('dara',eyes='dot',mouth='o'),(p[0]-.68,p[1]-.66,z),PI*1.5-.35)],s.gate(p,0,col)+[s.barf(t*1.4,p[0],p[1]-4.2,120)],**k))
    def s4(s,t,T,W,H):x,y,z=s.GH;return s.dastak(t,W,H,(-2.2,4.90,.12),'#3f8fae',[(0,((-3.7,1.3,1.35),(-2.45,4.2,1.30),52,.05))])
    DW=(((-6.6,4.90,.12),'#8e5fc0','sadak'),((2.87,4.02),'#c8643c','padosi'),((7.72,4.84,.12),'#e0a54a','sadak'),((0,4.50,.24),'#3b4366','haveli'),((-4.35,4.90,.12),'#5f8f6a','sadak'),((-7.13,4.02),'#d1597f','padosi'))
    def s5(s,t,T,W,H):
        a=wt('dad4','eleven',1)-s.t0
        D=(T-.0)/len(s.DW);i=min(int(t/D),len(s.DW)-1);p,c_,pl=s.DW[i];v=t-i*D;q=(-1)**i;y=p[1];z=p[2] if len(p)>2 else 0.;s._eye=(p[0]+1.35*q,y-3.0);im=s.dastak(v+i,W,H,p,c_,[(0,((p[0]+1.35*q,y-3.3,z+1.25),(p[0]-.15,y-.6,z+1.18),52,.06*q))],place=pl,L=NIGHT(expo=1.38) if pl!='haveli' else ANDH(expo=1.45),hide=BENCH if pl=='padosi' else (lambda c_,col:(c_[:,1]<4.6)&(c_[:,1]>2.6)&(c_[:,2]>.14)&(c_[:,0]<-5.2)&(c_[:,2]<2.)) if i==0 else None);n=i*2+1;return im
    def s6(s,t,T,W,H):m=s.m('dad4');return s.nan(t,W,H,[(0,((.30,-1.05,1.12),(.50,.08,1.14),39,-.03))],[s.dadB(t,{'head':(.10,-.08,.04*m)},face('dukhi',eyes='dot',look=(-.1,.1),**talk(m,'line')))])
    # ---------------------------------------------------------------- the twelfth door
    BL=(2.05,1.08)
    def bellC(s,t,W,H,keys,cut,f,q=None,A=(),**k):
        z=1.02-.10*cut;return s.nan(t,W,H,keys,[('bell',{**khada(t),'hR':dict(p=(.16,.40,z),hand='hold',dir=(-.3,.6,-.5),z='top',over=cheez('danda')) if False else dict(p=(.32,.38,z),hand='fist',dir=(-.2,.6,-.6),z='top'),'hL':dict(p=(-.22,.34,.94),hand='flat',dir=(.3,.6,0),z='top'),**(q or {})},f,s.BL,PI)]+list(A),[s.cake.at((1.50,.42,.80),k=.40),s.chhuri().at(own(s.BL,PI,.29,.365,z*.9-.05),Rx(.5))],bench=False,**k)
    def chhuri(s):
        if not hasattr(s,'_ch'):T=Thing();T.box(0,0,.0,.035,.05,.13,'#5a3524',bevel=.01);T.box(0,0,-.30,.012,.06,.30,'#e8ecf4',bevel=.004);s._ch=T
        return s._ch
    def t1(s,t,T,W,H):return s.bellC(t,W,H,[(0,((2.9,-2.0,1.5),(1.85,.8,1.22),52,-.05))],abs(S_(t*7)),face('khush',eyes='dot',look=(0,.5),mouth='smile'),{'head':(0,-.10,0)})
    def t2(s,t,T,W,H):
        w=wt('n17','stopped')-s.t0;return s.bellC(t,W,H,[(0,((2.55,-1.1,1.38),(1.92,1.0,1.24),48,.05))],abs(S_(t*7)) if t<w else 0.,face('khush',eyes='dot',look=(0,.5),mouth='smile') if t<w else face('dukhi',eyes='dot',look=(-.2,0),mouth='line'),{'head':(.0 if t<w else .15,-.10+.10*(t>w),0)})
    def t3(s,t,T,W,H):m=s.m('bell1');return s.bellC(t,W,H,[(0,((2.35,-.65,1.30),(2.05,1.05,1.24),40,.03))],0.,face('pyaar',eyes='dot',look=(-.2,0),**talk(m,'smile')),{'head':(.12,.0,.04*m),'hR':dict(p=(.10,.241,.90),hand='flat',dir=(-.7,.2,.3),z='top'),'hL':dict(p=(-.12,.24,.86),hand='flat',dir=(.7,.2,.3),z='top')})
    def t4(s,t,T,W,H):
        m=s.m('dad5');return s.nan(t,W,H,[(0,((-.85,-2.3,1.10),(.10,.10,.92),52,-.05))],[s.leoB(t,{'head':(-.45,.10,0)},face('hairan',eyes='wide',look=(.5,-.3),mouth='o')),s.dadB(t,{'head':(.30,-.06,.04*m),'hL':dict(p=(-.42,.20,.82),hand='point',dir=(-.3,.6,-.8),z='top')},face('khush',eyes='dot',look=(-.4,.3),**talk(m,'smile')))])
    def janam(s,t,W,H,keys,who='mdb',ex=(),dq=None,**k):
        """the night Leo was born: mom on flour sacks before the oven, with the baby"""
        MP=(-.42,1.05);A=[('momp2',{**baitha(t,.30),'desk':0,'head':(-.10,-.20,0),'hL':dict(p=(.16,.36,.62),hand='flat',dir=(-1,.05,.22),z='top',over=gathri),'hR':dict(p=(.16,.34,.52),hand='flat',dir=(-.9,.2,.1),z='top')},face('pyaar',eyes='dot',look=(-.2,.7),mouth='smile'),MP,PI),('leo0',{**khada(t),'kat':1,'head':(.1,.05,.05*S_(t*3))},face('neend',mouth='smile'),tuple(own(MP,PI,.03,.36,.34)),PI),('dad',s.ghut(t,1.,{'head':(.45,-.14,0),**(dq or {})}),face('rona',eyes='cry',look=(-.4,.3),mouth='smile'),(.62,1.0),PI-.0),('bell2',{**khada(t+1),'head':(.25,-.10,0),'hL':dict(p=(-.13,.24,.88),hand='flat',dir=(.7,.2,.3),z='top'),'hR':dict(p=(.13,.24,.84),hand='flat',dir=(-.7,.2,.3),z='top')},face('khush',eyes='happy',mouth='smile'),(1.42,1.20),PI+.1)];A=[a for a,n in zip(A,'mldb') if n in who and n!='l']
        b=Thing();b.ball(-.42,1.25,.14,.36,'#efe2c6',sub=3,sq=(1.5,.9,.62));b.ball(-1.15,1.45,.28,.32,'#efe2c6',sub=3,sq=(1.,.9,1.1));return s.pur(s.go(t,W,H,'bakery',GR(expo=1.40,mul=(1.10,.92,.78)),keys,A,[b.at(),aag(t*.7)]+list(ex),**k))
    def t5(s,t,T,W,H):return s.janam(t,W,H,[(0,((-1.2,-1.9,1.25),(.28,1.1,.88),54,.05))],hide=lambda c_,col:(c_[:,0]<-.6)&(c_[:,1]<.85)&(c_[:,2]>.03)&(c_[:,2]<1.3)&(c_[:,0]>-3.2))
    def al2(s,p,k=1.,h=0.):
        if not hasattr(s,'_a2'):s._a2=alarm(2,0)
        return s._a2.at(p,Rz(h),k)
    def t6(s,t,T,W,H):return s.pur(s.go(t,W,H,'bakery',GR(expo=1.42,mul=(1.10,.92,.78)),[(0,((1.55,-1.25,1.32),(1.35,.35,.98),40,-.05))],[],[s.al2((1.40,.10,.80),1.5,.05),aag(t*.7)],free=True))
    def u1(s,t,T,W,H):return s.go(t,W,H,'kamra',GR(expo=1.05),[(0,((-.80,-.10,1.05),(-1.58,1.9,.78),54,.05))],[('leo',{**zameen(t),'head':(.10,.12,.14)},face('neend',mouth='smile'),(-2.10,1.80,.17),PI-.12)],[s.quilt(),s.ghari(2,0)])
    def u2(s,t,T,W,H):
        a=(0.,wt('n18','night')-s.t0,wt('n18','ten')-s.t0-.1);k=sum(min(max((t-q)/.18,0),1) for q in a);I=[]
        for i,(pl,p,L,ex) in enumerate((('sadak',(0,.6),NIGHT(expo=1.38),lambda:[s.barf(t*1.4,0,-1.6,110)]),('bazaar',(0,.0),NIGHT(expo=1.38,mul=(.8,.85,1.)),lambda:[barish(t,70)]),('padosi',(-2.4,1.4),NIGHT(expo=1.55,mul=(1.05,1.,.9)),lambda:[]))):
            if t<a[i]:continue
            q=(p[0],p[1]);h=PI-.15+.15*i;tq=dict(p=(.30,.42,.96),hand='hold',dir=(.05,1,-.1),z='top',over=torch);im=s.scene(pl,((q[0]+.2,q[1]-3.1,1.25),(q[0],q[1],1.10),42,.03*(-1)**i),L,[('dad',{**chal(t*1.1+i*.4,.9),'hR':tq,'head':(.1*(i-1),0,0)},face('normal',eyes='dot',mouth='smile'),q,h)],props=[s.belt(q,h,t*2)]+ex(),W=W,H=H,hide=CHESS if pl=='padosi' else None);x,y=s.px(own(q,h,.32,.66,.95));I.append(G(im,x,y,520,k=.9))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def deta(s,t,W,H,keys,k,**q):
        """old Missis Bell, ten years younger, gives him the first key"""
        a=np.array([.42,.55,1.02]);P=a+np.array([-.10-.25*k,0,-.02]);return s.pur(s.go(t,W,H,'bakery',GR(expo=1.40,mul=(1.10,.92,.78)),keys,[('dad',{**khada(t),'head':(-.40,-.08,0),'hL':dict(world=tuple(P+[-.12,.04,-.10]),hand='flat',dir=(1,-.1,.2),z='top')},face('hairan',eyes='dot',look=(.4,.3),mouth='o'),(-.42,.95),PI-.35),('bell2',{**khada(t+1),'head':(.40,.06,0),'hR':dict(world=tuple(P+[.13,.03,-.02+.06*k]),hand='fist' if k<.9 else 'open',dir=(-1,-.1,-.1),z='top')},face('pyaar',eyes='dot',look=(-.4,-.2),mouth='smile'),(.88,.85),PI+.35)],[s.chabi1(P+[0,-.05,.02],.62),aag(t*.7)],**q))
    def v1(s,t,T,W,H):return s.deta(t,W,H,[(0,((-.45,-1.6,1.25),(.22,.8,1.12),50,.05))],float(E3((t-.5)/.4)))
    def v2(s,t,T,W,H):
        p=(.30,.40);R=own(p,PI,.0,.46,1.06);im=s.pur(s.go(t,W,H,'bakery',GR(expo=1.40,mul=(1.10,.92,.78)),[(0,((-.05,-1.75,1.18),(.30,.2,1.10),62,-.05))],[('dad',{**khada(t),'head':(0,-.18,0),'hL':dict(p=(-.13,.42,1.02),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.13,.42,.90),hand='fist',dir=(-.3,.3,1),z='top')},face('pyaar',eyes='dot',look=(0,.6),mouth='smile'),p,PI)],[s.khali().at(R),s.chabi1(R+np.array([.0,-.05,-.40]),.55,Rz(.1)@Ry(.12*S_(t*5))),aag(t*.7)],free=True));return im
    def khali(s):
        """the ring when it was new: empty"""
        if not hasattr(s,'_kh'):T=Thing();T.tube([(math.sin(a)*.17,0,-.17+math.cos(a)*.17) for a in np.linspace(0,2*PI,30)],.015,'#e8ecf4',7);s._kh=T
        return s._kh
    def v3(s,t,T,W,H):
        p=(.10,.55);b=.012*S_(t*3);return s.pur(s.go(t,W,H,'bakery',GR(expo=1.40,mul=(1.10,.92,.78)),[(0,((-.45,-1.75,1.30),(.06,.4,1.14),46,.05))],[('dad',{**khada(t),'head':(.05,-.22,.06),'hL':dict(p=(.17,.36,.88+b),hand='flat',dir=(-1,.05,.22),z='top',over=gathri),'hR':dict(p=(.24,.30,.78+b),hand='flat',dir=(-.9,.3,.1))},face('pyaar',eyes='dot',look=(0,.7),mouth='smile'),p,PI)],[aag(t*.7)]))
    def v4(s,t,T,W,H):
        m=s.m('dad6');w=wt('dad6','ever')-s.t0;return s.nan(t,W,H,[(0,((.80,-1.30,1.05),(.48,.08,1.08),46,-.04)),(w-.1,((.12,-1.85,1.05),(.14,.05,1.0),50,.04))],([] if t<w-.1 else [s.leoB(t,{'head':(-.45,.10,0)},face('pyaar',eyes='dot',look=(.5,-.3),mouth='smile'))])+[s.dadB(t,{'head':(.10 if t<w else .30,-.05,.04*m),'hR':dict(p=(.32,.26,.80+.04*m),hand='open',dir=(.4,.5,.6),z='top')},face('khush',eyes='dot',look=(-.1,.1) if t<w else (-.4,.2),**talk(m,'smile')))])
    def v5(s,t,T,W,H):m=s.m('leo6');return s.nan(t,W,H,[(0,((-.05,-1.2,.96),(-.40,.05,.95),42,.03))],[s.leoB(t,{'head':(-.30,.08,.05*m),'hL':dict(p=(-.10,.24,.58),hand='fist',dir=(.4,.3,.8),z='top'),'hR':dict(p=(.10,.24,.56),hand='fist',dir=(-.4,.3,.8),z='top')},face('dukhi',eyes='dot',look=(.4,-.4),**talk(m,'wavy')))])
    def v6(s,t,T,W,H):m=s.m('dad7');return s.nan(t,W,H,[(0,((.30,-1.15,1.12),(.50,.08,1.12),41,-.04))],[s.dadB(t,{'head':(.20+.16*S_(t*9)*(t<.9),-.08,.03*m)},face('khush',eyes='dot',look=(-.4,.3),**talk(m,'smile')))])
    def v7(s,t,T,W,H):
        m=s.m('dad7');u=float(E3((t-.25)/.45));A=np.array(s.LB);return s.nan(t,W,H,[(0,((-.25,-1.95,1.05),(.04,.1,.90),50,.05))],[('leomk',s.betha(t,{'side':-.10*u,'head':(-.20*(1-u),.02,-.22*u)}),face('khush',eyes='closed' if u>.6 else 'dot',mouth='smile'),(s.LB[0]+.20*u,s.LB[1]),PI),('dadc',s.betha(t+1,{'side':.05*u,'head':(.30,-.12,.10*u),'hR':dict(world=(A[0]+.02,A[1]-.10,.80),hand='flat',dir=(-.8,-.3,-.1),z='top') if u>.2 else dict(p=(.26,.24,.62))}),face('pyaar',eyes='dot' if u<.8 else 'closed',look=(-.4,.4),**talk(m,'smile')),s.DB,PI)])
    # ---------------------------------------------------------------- the view from the gate
    DIN2='subah'
    def raste(s,t,W,H,keys,lx,dx,lq,lf,dq,df,lh,dh,ly=2.95,dy=3.35,ex=(),**k):
        L=(lx,ly,.12 if ly>2.7 else 0.);D=(dx,dy,.12 if dy>2.7 else 0.);return s.go(t,W,H,'sadak',s.DIN2,keys,[('dad',dq,df,D,dh),('leob',lq,lf,L,lh)],[s.belt(D,dh,t*2)]+list(ex),**k)
    def w1(s,t,T,W,H):
        x=-1.75+.80*t;h=PI*1.5-.35;return s.raste(t,W,H,[(0,((x*.55+.9,-2.4,1.25),(x*.8+.35,3.1,1.12),54,.05))],x+.55,x-.35,{**chal(t*1.1,.8),'head':(.25,.04,0)},face('khush',eyes='dot',look=(-.3,-.2),mouth='smile'),{**chal(t*.95,.8),'head':(-.20,-.04,0)},face('khush',eyes='dot',look=(.3,.2),mouth='smile'),h,h)
    def w2(s,t,T,W,H):
        w=wt('n19','stops')-s.t0;x=-.6+.9*min(t,w);h=PI*1.5-.45;st=t<w;return s.raste(t,W,H,[(0,((1.9,-.9,1.20),(.25,3.2,1.12),52,-.05)),(w-.12,((.55,.75,1.25),(x-.10,3.3,1.24),46,.05))],x+.75,x,{**(chal(t*1.1,.8) if st else khada(t)),'head':(0,.03,0)},face('normal',eyes='dot',mouth='smile'),{**(chal(t*.95,.8) if st else khada(t)),'head':(-.10,-.05*(not st),0)},face('khush',eyes='dot',mouth='smile') if st else face('sharm',eyes='dot',look=(.3,.2),mouth='line'),h,h)
    def w3(s,t,T,W,H):
        x=.9+1.0*t;return s.raste(t,W,H,[(0,((3.6,.2,1.10),(1.2,3.2,1.10),54,.05))],x,.15,{**chal(t*1.1,.9),'head':(0,.0,0)},face('normal',eyes='dot',look=(-.2,.2),mouth='line'),{**khada(t),'head':(-.15,-.03,0),'hL':dict(p=(-.44,.10,1.18+.02*S_(t*7)),hand='open',dir=(-.2+.2*S_(t*7),0,1),z='top')},face('khush',eyes='dot',look=(.3,.1),mouth='smile'),PI*1.5-.50,PI*1.5-.55)
    def w4(s,t,T,W,H):
        x=1.95-1.05*min(t,1.15);return s.raste(t,W,H,[(0,((-1.5,-.2,1.15),(.75,3.2,1.12),54,-.05))],x,.10,{**chal(t*1.5,.9),'head':(0,.05,0)},face('khush',eyes='dot',look=(-.2,-.2),mouth='smile'),{**khada(t),'head':(-.40,-.05,0)},face('hairan',eyes='dot',look=(.5,.2),mouth='o'),PI/2+.45,PI*1.5-.75)
    LH=(.72,3.05,.12);DH=(.10,3.30,.12)
    def haath(s,t,k=1.):
        """where the two hands meet"""
        return np.array([.415,2.95,.12+.70])
    def w5(s,t,T,W,H):
        u=float(E3((t-.15)/.35));M=s.haath(t);return s.raste(t,W,H,[(0,((.30,.35,1.12),(.42,3.1,1.24),50,.04))],s.LH[0],s.DH[0],{**khada(t),'head':(.40,.10,0),'hR':dict(world=tuple(M+np.array([.18,0,.02])*(1-u)+np.array([.03,-.03,.02])),hand='fist',dir=(-1,0,0),z='top')},face('khush',eyes='dot',look=(-.4,-.4),mouth='smile'),{**khada(t+1),'head':(-.35,-.18,0),'hL':dict(world=tuple(M+np.array([-.14,.02,-.02])*(1-u)+np.array([-.04,.02,.0])),hand='open' if u<.8 else 'fist',dir=(1,0,0),z='top')},face('hairan',eyes='dot',look=(.3,.6),mouth='o'),PI,PI,free=True)
    def w6(s,t,T,W,H):
        m=s.m('leo7');w=wt('leo7','the')-s.t0;M=s.haath(t)+[.03*S_(t*6),0,0];return s.raste(t,W,H,[(0,((1.05,.85,1.10),(.62,3.05,1.12),46,-.04)),(w-.1,((-.75,.55,1.25),(.40,3.15,1.18),50,.05))],s.LH[0],s.DH[0],{**khada(t),'head':(.35,.08,.05*m),'hR':dict(world=tuple(M+[.03,-.03,.02]),hand='fist',dir=(-1,0,0),z='top'),'hL':dict(p=(-.40,.16,1.02),hand='point',dir=(-.9,.1,.3),z='top')},face('khush',eyes='dot',look=(-.4,-.4),**talk(m,'grin')),{**khada(t+1),'head':(-.35,-.10,0),'hL':dict(world=tuple(M+[-.04,.02,0]),hand='fist',dir=(1,0,0),z='top')},face('dukhi' if t<w else 'khush',eyes='cry' if t<w else 'happy',look=(.3,.4),mouth='smile'),PI,PI)
    # ---------------------------------------------------------------- in class
    LS=(-2.84,.30)
    S0=(('tyler',(-.34,.30)),('kid1',(.34,.30)),('maya',(-2.16,.30)),('leo',(-2.84,.30)),('kid2',(-2.16,1.50)))
    def klas(s,t,f=None,g=None,no=(),khade=0.):
        f=f or {};g=g or {};o=[]
        for i,(n,p) in enumerate(s.S0):
            if n in no:continue
            b={**baitha(t+i*.7,mez=.62)}
            if khade>0:
                b.pop('desk',None);a=khada(t+i);u=min(max(khade*1.6-.12*i,0),1);b=blend(b,a,u) if u<.999 else a;b={k:v for k,v in b.items() if v is not None}
            o.append((n,{**b,**g.get(n,{})},f.get(n,face('normal',blink=blink(t+i))),p,PI))
        return o
    def x1(s,t,T,W,H):
        w=wt('n20','asks')-s.t0;p=(-.6,2.35);return s.go(t,W,H,'kaksha',DIN,[(0,((.75,-.85,1.45),(-.45,2.5,1.30),54,.05))],[('teacher',{**khada(t),'head':(.10*S_(t*1.7),-.03,0),'hL':dict(p=(-.38,.26,1.05),hand='open',dir=(-.4,.6,.6),z='top'),'hR':dict(p=(.16,.26,.92),hand='fist',dir=(-.4,.2,.8),z='top')},face('khush',eyes='dot',mouth='talk',k=.35+.35*abs(S_(t*9))),p,PI)],[s.deko.at()],hide=AAGE)
    def x2(s,t,T,W,H):
        w=wt('n20','parents')-s.t0;return s.go(t,W,H,'kaksha',DIN,[(0,((1.9,-3.1,1.55),(-1.1,.6,1.02),58,-.05)),(w-.3,((-2.2,-1.5,1.05),(-2.75,.3,1.0),46,.05))],s.klas(t,dict(leo=face('soch',eyes='dot',look=(.2,-.2),mouth='line') if t<w else face('chamak',eyes='dot',look=(.1,-.2),mouth='smile'),maya=face('normal',eyes='dot',look=(-.4,0)),tyler=face('normal',eyes='dot',look=(-.4,0)))),[s.cork.at()])
    def x3(s,t,T,W,H):
        w=wt('n20','stand')-s.t0;k=float(E3((t-w+.10)/.5));a=s.klas(t,dict(maya=face('khush',eyes='dot',look=(-.4,-.4),mouth='smile')),no=('leo','tyler','kid1','kid2'));b={**baitha(t,mez=.62)};b.pop('desk',None);q=blend(b,khada(t),k) if k<.999 else khada(t);return s.go(t,W,H,'kaksha',DIN,[(0,((-1.75,-2.3,1.0),(-2.72,.3,1.08),52,.06)),(wt('n20','no')-s.t0-.1,((-3.2,-1.75,1.02),(-2.78,.3,1.14),50,-.05))],[('leo',{**{e:f for e,f in q.items() if f is not None},'head':(0,.03,0)},face('normal',eyes='dot',mouth='smile'),s.LS,PI)]+a,[s.cork.at()])
    def leoK(s,t,m,q=None,f=None):return ('leo',{**khada(t),'head':(0,.03,.05*m),'hL':dict(p=(-.27,.10,.70),hand='fist',dir=(-.1,.3,-1)),'hR':dict(p=(.27,.10,.70),hand='fist',dir=(.1,.3,-1)),**(q or {})},f or face('khush',eyes='dot',**talk(m,'smile')),s.LS,PI)
    def x4(s,t,T,W,H):return s.go(t,W,H,'kaksha',DIN,[(0,((-2.45,-1.55,1.12),(-2.80,.3,1.16),44,.04))],[s.leoK(t,s.m('leo8'))]+s.klas(t,dict(maya=face('khush',eyes='dot',look=(-.4,-.4),mouth='smile')),no=('leo','tyler','kid1','kid2')),[s.cork.at()])
    def x5(s,t,T,W,H):m=s.m('leo8');return s.go(t,W,H,'kaksha',DIN,[(0,((-2.95,-1.05,1.12),(-2.84,.3,1.22),40,-.04))],[s.leoK(t,m,{'head':(0,.06,.05*m)},face('ghamand',eyes='dot',**talk(m,'smile')))],[s.cork.at()])
    def y1(s,t,T,W,H):
        w=wt('n21','stands')-s.t0;k=float(min(max((t-w+.15)/.7,0),1));F=lambda i:face('khush',eyes='happy' if i%2 else 'dot',look=(-.4,0),mouth='grin');return s.go(t,W,H,'kaksha',DIN,[(0,((1.6,-3.3,1.35),(-1.2,.6,1.12),58,.06))],s.klas(t,dict(tyler=F(0),kid1=F(1),maya=F(1),kid2=F(1)),no=('leo',),khade=max(k,.001))+[s.leoK(t,0,{'head':(-.35,.03,0)},face('hairan',eyes='wide',look=(.5,0),mouth='smile'))],[s.cork.at()])
    TS=(-.34,.30)
    def tylK(s,t,m,q=None,f=None):return ('tyler',{**khada(t),'head':(.10,.02,.05*m),'hR':dict(p=(.32,.08,1.42),hand='point',dir=(.05,0,1),z='top'),**(q or {})},f or face('khush',eyes='dot',look=(-.3,0),**talk(m,'smile')),s.TS,PI)
    def y2(s,t,T,W,H):
        k=float(back(min(max((t-.35)/.25,0),1)));return s.go(t,W,H,'kaksha',DIN,[(0,((.75,-2.1,1.15),(-.15,.4,1.22),50,-.05))],[s.tylK(t,0,{'hR':dict(p=(.32,lerp(.20,.08,k),lerp(.80,1.44,k)),hand='point' if k>.5 else 'fist',dir=(.05,0,1),z='top')},face('normal',eyes='dot',look=(-.3,0),mouth='line')),('kid1',{**khada(t+1),'head':(.3,0,0)},face('hairan',eyes='dot',look=(-.5,-.1),mouth='o'),(.34,.30),PI)],[s.cork.at()])
    def y3(s,t,T,W,H):return s.go(t,W,H,'kaksha',DIN,[(0,((-.65,-1.35,1.15),(-.36,.3,1.26),44,.04))],[s.tylK(t,s.m('tyler4'),None,face('normal',eyes='dot',look=(-.2,0),**talk(s.m('tyler4'),'line')))],[s.cork.at()])
    def y4(s,t,T,W,H):
        m=s.m('tyler4');w=wt('tyler4','plane')-s.t0;return s.go(t,W,H,'kaksha',DIN,[(0,((-.15,-1.05,1.18),(-.35,.3,1.24),40,-.04))],[s.tylK(t,m,{'head':(.05,.02,.07*m)},face('shaitan' if t>w-.1 else 'khush',eyes='dot',look=(-.2,0),**talk(m,'grin')))],[s.cork.at()])
    # ---------------------------------------------------------------- the old clock tower
    def z1(s,t,T,W,H):return s.go(t,W,H,'kaksha',DIN,[(0,((-2.60,-1.15,1.12),(-2.83,.3,1.18),42,.04))],[s.leoK(t,0,None,face('khush',eyes='dot' if t<.5 else 'happy',look=(.3,0),mouth='line' if t<.25 else 'grin'))],[s.cork.at()])
    def z2(s,t,T,W,H):
        u=float(E3((t-.15)/.35));return s.go(t,W,H,'kaksha',DIN,[(0,((-1.7,-1.55,1.25),(-2.95,.6,1.32),52,-.05))],[s.leoK(t,0,{'head':(-.70*u,.20*u,0)},face('khush',eyes='dot',look=(.5*u,-.5*u),mouth='smile')),('maya',{**khada(t+1),'head':(.2,0,0)},face('khush',eyes='happy',mouth='smile'),(-2.16,.30),PI)],[s.cork.at()])
    def z3(s,t,T,W,H):return s.pur(s.go(t,W,H,'maidan','din',[(0,((-3.4,-7.6,1.2),(.2,9.,8.3),64,.05))],[],s.tow(),free=True,hide=KH2))
    def z4(s,t,T,W,H):
        w=wt('n22','fixed')-s.t0;p=(.95,7.62,11.35);j=.07*S_(t*13);im=s.go(t,W,H,'maidan',NIGHT(expo=1.62),[(0,((-1.9,2.6,12.2),(.35,7.8,12.5),52,.05))],[('dad',{**khada(t),'lean':.12,'kat':0,'head':(.35,.05,0),'hL':dict(world=(.30,7.66,12.62+j),hand='hold',dir=(-.6,.6,.3),z='top'),'hR':dict(world=(1.45,7.70,12.55),hand='fist',dir=(0,1,.2),z='top')},face('normal',eyes='dot',mouth='tongue'),p,.45)],[s.minar.at((0,10.,0)),suiyan(9+.0,20).at((0,10.,0)) if t<w else s.taal2.at((0,10.,0)),s.jhoola().at((.95,7.62,11.30)),s.barf(t*.8,-.5,3.6,70,15.)],free=True,hide=KHAMBA);x,y=s.px((.30,7.6,12.7));im=G(im,x,y,520,(1.,.88,.58),.5);return FX.pop(im,x,y,t-w,300) if t>w else im
    def jhoola(s):
        """window cleaner's seat on two ropes"""
        if not hasattr(s,'_jo'):T=Thing();T.box(0,0,-.06,1.15,.55,.07,'#c98a4a','wood',.02);[T.tube([(q*.55,0,0),(q*.55,.25,4.0)],.022,'#e8d3a0',6) for q in(-1,1)];s._jo=T
        return s._jo
    def z5(s,t,T,W,H):
        w=wt('n22','two')-s.t0;im=s.go(t,W,H,'maidan','din',[(0,((-2.2,-1.5,8.6),(0,8.,12.6),44,-.05)),(w-.15,((.5,2.2,11.6),(0,8.,12.7),36,.04))],[],s.tow2(),free=True,hide=KHAMBA);x,y=s.px((.55,7.7,13.6));return FX.sparkle(im,x,y,300*math.exp(-1.5*max(t-w,0))+1,1.,t) if t>w else im
    def z6(s,t,T,W,H):
        w=_L['leo9'][1]+.03-s.t0
        if t<w:m=s.m('leo9');return s.go(t,W,H,'kaksha',DIN,[(0,((-2.95,-.95,1.14),(-2.84,.3,1.22),38,-.03))],[s.leoK(t,m,{'head':(0,.05,.05*m)},face('shaitan',eyes='dot',look=(0,0),**talk(m,'smirk')))],[s.cork.at()])
        v=t-w;return s.go(v,W,H,'maidan','din',[(0,((-5.0,-.4,18.6),(.1,10.,15.1),44,.05))],[],s.tow2()+[s.plane.at((0,10.,15.24),Rz(-2.3),3.6)],free=True,hide=KHAMBA)
    # ---------------------------------------------------------------- which one is ours
    RT=NIGHT(expo=1.66)
    def ghk(s):return np.array([s.GH[0]-.36,s.GH[1]-.08,s.GH[2]+1.0])
    def raat(s,t,W,H,keys,A,ex=(),L=None,snow=90,sx=0.,sy=.6,**k):s.ey(keys,t);return s.go(t,W,H,'sadak',L or s.RT,keys,A,[s.zam(-6,6,2.9,4.4,.14),s.barf(t*.7,sx,sy,snow)]+list(ex),**k)
    def A1(s,t,T,W,H):
        x=2.6-.85*t;h=PI/2+.30;M=np.array([x+.42,1.35,.70]);return s.raat(t,W,H,[(0,((x*.6-1.3,-3.4,1.30),(x*.9+.2,1.6,1.10),56,.05))],[('dad',{**chal(t*.85,.7),'hR':dict(world=tuple(M+[-.03,.03,0]),hand='fist',dir=(.7,-.3,-.3),z='top')} if False else {**chal(t*.85,.7),'head':(.10,-.05,0)},face('khush',eyes='dot',mouth='smile'),(x,1.6,0.),h),('leo',{**chal(t*1.0+.3,.7),'head':(-.15,.05,0)},face('khush',eyes='dot',mouth='smile'),(x+.85,1.35,0.),h)],[s.belt((x,1.6,0.),h,t*2)])
    def A2(s,t,T,W,H):
        w=wt('n23','both')-s.t0;x=.4-.35*t;u=math.sin(PI*min(max((t-w+.1)/.95,0),1));return s.raat(t,W,H,[(0,((x-.55,-.85,1.18),(x+.38,1.6,1.16),50,-.05))],[('dad',{**chal(t*.7,.4),'head':(-.05,-.10+.18*u,.05)},face('thaka',eyes='squeeze' if u>.3 else 'half',mouth='open' if u>.3 else 'line',k=u),(x,1.7,0.),PI-.05),('leo',{**chal(t*.75+.3,.4),'head':(.10,-.06,.10),**({'hL':dict(p=(-.10,.28,1.05),hand='flat',dir=(.6,.1,.6),z='top')} if False else {})},face('thaka',eyes='half',mouth='wavy'),(x+.85,1.5,0.),PI+.05)],[s.belt((x,1.7,0.),PI-.05,t*2)])
    DD=(-4.62,3.62,.12);LD=(-3.72,3.50,.12)
    def dar(s,t,W,H,keys,dq,df,lq=None,lf=None,dh=.30,lh=PI*.5+.6,who='dl',o=0.,ex=(),belt=True,**k):
        """at their own front door"""
        A=[('dad',{**khada(t),**dq},df,s.DD,dh),('leo',{**khada(t+1),**(lq or {})},lf or face('normal',eyes='dot',look=(-.4,-.2),mouth='line'),s.LD,lh)];return s.raat(t,W,H,keys,[a for a,n in zip(A,'dl') if n in who],s.gate(s.GH,o,'#8a4a3c',o>.1)+([s.pt.at(s.ghk(),k=1.2)] if o<.05 else [])+([s.belt(s.DD,dh,t)] if belt else [])+list(ex),sx=-4.,**k)
    def A3(s,t,T,W,H):
        x=-3.0;u=float(E3(min(t/.9,1)));q=chal(t*1.1,.7) if t<.8 else khada(t);D=(lerp(-3.4,s.DD[0],u),lerp(2.2,s.DD[1],u),.12);L=(lerp(-2.5,s.LD[0],u),lerp(2.0,s.LD[1],u),.12);im=s.raat(t,W,H,[(0,((-2.3,-.9,1.35),(-4.0,4.3,1.35),54,.05))],[('dad',q,face('normal'),D,.35),('leo',q,face('normal'),L,.30)],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(s.ghk(),k=1.2),s.belt(D,.35,t)],sx=-4.);x,y=s.px((s.GH[0],s.GH[1]-.2,2.3));return G(im,x,y,700,(1.,.82,.5),.35)
    def A4(s,t,T,W,H):
        w=wt('n23','hand')-s.t0;p=(-4.10,3.55,.12);k=float(E3((t-w+.15)/.35));R=own(p,PI,.23*1.04,.25*1.04,.86);return s.raat(t,W,H,[(0,((-4.75,.95,1.18),(-4.12,3.5,1.22),52,-.05))],[('dad',{**khada(t),'head':(-.10,-.16,0),'hR':dict(world=tuple(own(p,PI,.26+.14*(1-k),.36,.84-.12*(1-k))),hand='fist',dir=(-.3,.4,-.4),z='top')},face('thaka',eyes='half',look=(-.2,.6),mouth='line'),p,PI)],[s.ring.at(R,Ry(.12*S_(t*5)),1.1)]+s.gate(s.GH,0,'#8a4a3c',False),sx=-4.,free=True)
    def A5(s,t,T,W,H):
        w=wt('n23','keys')-s.t0;p=(-4.10,3.55,.12);R=own(p,PI,.0,.50,.96);im=s.raat(t,W,H,[(0,((-4.35,1.35,1.15),(-4.12,3.2,1.12),60,.06)),(w-.1,((-3.85,1.55,1.10),(-4.11,3.2,.80),46,-.06))],[('dad',{**khada(t),'kat':1,'head':(0,-.2,0),'hL':dict(p=(-.13,.44,.90),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.13,.44,.90),hand='fist',dir=(-.3,.2,1),z='top')},face('normal'),p,PI)],[s.ring.at(R,Rz(.35*S_(t*1.8))@Ry(.15*S_(t*4)),1.30)],sx=-4.,free=True);return im
    def koshish(s,t,W,H,th,c_,sd,fail,**k):
        """a key at the old keyhole that does not fit"""
        q=s.ghk();i=float(E3((t-.05)/.22));j=.10*S_(t*34)*(fail<t<fail+.45);b=.10*float(E3((t-fail-.45)/.2));im=s.go(t,W,H,'sadak',NIGHT(expo=1.70),[(0,((q[0]-.80*sd,q[1]-1.10,1.36),(q[0]+.02*sd,q[1]-.20,1.14),44,.05*sd))],[('dad',{**khada(t),'kat':1,'hL' if sd>0 else 'hR':dict(world=(q[0]+.13*sd,q[1]-.50+.15*i-b,q[2]+.0),hand='hold',dir=(-.3*sd,.95,0),z='top')},face('normal'),(q[0]+.50*sd,q[1]-.56,.12),PI*.22*sd)],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(q,k=1.3),th.at((q[0],q[1]-.42+.15*i-b,q[2]+.035),Rx(PI/2)@Rz(PI/2+j*2),.62),s.barf(t*.7,-4,2.4,40)],free=True,shake_=.0);x,y=s.px(q);return G(im,x,y,420,(1.,.84,.52),.35)
    def A6(s,t,T,W,H):return s.koshish(t,W,H,s.kw,0,1,.35)
    def A7(s,t,T,W,H):return s.koshish(t,W,H,s.kr,0,-1,.35)
    def A8(s,t,T,W,H):
        m=s.m('dad8');n=s.m('leo10');w=at('leo10')-s.t0-.12;P=(-4.55,3.55,.12);L=(-3.62,3.45,.12);tf=t<w;return s.raat(t,W,H,[(0,((-3.75,.75,1.25),(-4.15,3.5,1.28),50,-.04)),(w,((-3.95,1.55,1.02),(-3.66,3.45,1.14),42,.04))],[('dad',{**khada(t),'head':(-.45 if tf else -.4,-.10,.04*m),'hL':dict(p=(-.13,.42,1.02),hand='fist',dir=(.3,.2,1),z='top')},face('sharm',eyes='dot',look=(.5,.3),**talk(m,'line')),P,PI),('leo',{**khada(t+1),'head':(.40,.08,.05*n)},face('thaka' if tf else 'normal',eyes='half' if tf else 'dot',look=(-.4,-.3),**talk(n,'line')),L,PI)],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(s.ghk(),k=1.2),s.ring.at(own(P,PI,-.13,.46,1.06),Ry(.1*S_(t*5)),1.35)],sx=-4.)
    def A9(s,t,T,W,H):
        m=s.m('dad9');w=wt('dad9',"ours")-s.t0+.35;P=(-4.55,3.55,.12);L=(-3.62,3.45,.12);return s.raat(t,W,H,[(0,((-4.75,1.25,1.35),(-4.52,3.5,1.42),42,.04)),(w,((-3.85,.65,1.20),(-4.12,3.5,1.24),50,-.04))],[('dad',{**khada(t),'head':(-.25,-.05,.05*m),'hL':dict(p=(-.13,.42,1.05),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.40,.24,1.02),hand='open',dir=(.6,.3,.6),z='top')},face('sharm',eyes='dot',look=(.4,.2),**talk(m,'wavy')),P,PI),('leo',{**khada(t+1),'head':(.40,.08,0)},face('khush',eyes='half',look=(-.4,-.3),mouth='smirk'),L,PI)],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(s.ghk(),k=1.2),s.ring.at(own(P,PI,-.13,.46,1.09),Ry(.12*S_(t*7)),1.35)],sx=-4.)
    def B1(s,t,T,W,H):
        w=wt('n24','mom')-s.t0-.15;P=(-4.95,3.72,.12);L=(-3.72,3.60,.12)
        if t<w:return s.raat(t,W,H,[(0,((-4.15,.75,1.25),(-4.33,3.9,1.24),52,.04))],[('dad',{**khada(t),'head':(-.55,-.02,.10)},face('hairan',eyes='dot',look=(.6,0),mouth='o'),P,PI-.35),('leo',{**khada(t+1),'head':(.55,.02,-.10)},face('hairan',eyes='dot',look=(-.6,0),mouth='o'),L,PI+.35)],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(s.ghk(),k=1.2),s.belt(P,PI-.35,t)],sx=-4.)
        D=(0,1.10);v=t-w;j=abs(S_(t*11));return s.go(v,W,H,'rahdari',GR(expo=1.40),[(0,((.60,-1.85,1.25),(-.02,.65,1.15),50,-.05))],[('mom',{**khada(t),'lean':.06*j,'side':.02*S_(t*22),'head':(-.10,-.04,.06*S_(t*11)),'hL':dict(p=(-.06,.26,1.12),hand='flat',dir=(.6,.1,.5),z='top'),'hR':dict(p=(.14,.24,.72),hand='flat',dir=(-.8,.2,.1),z='top')},face('hasna',eyes='happy',mouth='grin'),(-.05,.55),PI)],s.gate(D,0,'#8a4a3c'))
    def khid(s):
        """their window, lit"""
        if not hasattr(s,'_kd'):T=Thing();T.box(0,0,0,1.0,.02,1.15,'#ffd98a',bevel=0,em=1.2);T.box(0,-.02,0,.05,.02,1.15,'#fff6ea',bevel=0);T.box(0,-.02,.56,1.0,.02,.05,'#fff6ea',bevel=0);s._kd=T
        return s._kd
    def ghar2(s,t,W,H,keys,k,A=(),**q):
        x,y,z=s.WIN;im=s.go(t,W,H,'sadak',ANDH(expo=1.62),keys,list(A),[s.zam(-6,6,2.9,4.4,.14),s.barf(t*.7,x-1.,.8,130,7.)]+([s.khid().at((x,y-.09,z-.57))] if k>.25 else [])+list(q.pop('ex',())),free=True,**q)
        if k>0:a,b=s.px((x,y-.2,z));im=G(im,a,b,1100,(1.,.84,.52),.8*k);im=G(im,a,b,330,(1.,.97,.86),.9*k)
        return im
    def B2(s,t,T,W,H):
        w=wt('n24','light')-s.t0;x,y,z=s.WIN;k=.85*float(E3((t-w)/.10));A=[('dad',{**khada(t),'head':(-.2,.25,0)},face('normal'),(x-1.15,1.5,0.),-.25),('leo',{**khada(t+1),'head':(-.1,.25,0)},face('normal'),(x-.30,1.35,0.),-.10)];return s.ghar2(t,W,H,[(0,((x-1.6,-2.9,1.35),(x-.25,4.8,3.1),58,.05))],k,A)
    def B3(s,t,T,W,H):
        T0=P3([('n24','one',1),('n24','two',1),('n24','three',1)]);k=dhadkan(t,[q-s.t0 for q in T0],.42);x,y,z=s.WIN;im=s.ghar2(t,W,H,[(0,((x-.9,.2,2.6),(x,4.9,4.25),46,-.05))],k);a,b=s.px((x,y-.2,z));return FX.sparkle(im,a,b,420*k+1,1.,.4) if k>.05 else im
    def B4(s,t,T,W,H):
        m=s.m('mom1');w=wt('mom1','you')-s.t0;x,y,z=s.GH;MP=(x+.02,y-.28,.12);P=own(MP,PI,.32,.30,1.24);A=[('mom',{**khada(t),'head':(-.05,.0,.05*m),'hR':dict(p=(.32,.24,1.10),hand='fist',dir=(.1,.2,1),z='top'),**({'hL':dict(p=(-.14,.10,.80),hand='fist',dir=(.5,.1,.1))} if t>w else {'hL':dict(p=(-.32,.26,1.02),hand='hold',dir=(-.1,1,.1),z='top',over=torch)})},face('khush',eyes='happy' if t<w else 'dot',look=(0,.1),**talk(m,'smirk' if t>w else 'smile')),MP,PI)]
        im=s.raat(t,W,H,[(0,((x-.95,.85,1.35),(x,y-.4,1.32),50,.05)),(w-.10,((x+.45,1.75,1.30),(x-.02,y-.4,1.32),42,-.04))],A,s.gate(s.GH,1.35,'#8a4a3c')+[s.ujala_().at((x,y-.02,z)),s.kd2().at(P+[0,-.04,-.02],Ry(.25*S_(t*5)),.60)],sx=-4.);a,b=s.px((x,y-.3,1.2));return G(im,a,b,1100,(1.,.84,.52),.28)
    def kd2(s):
        if not hasattr(s,'_k2'):s._k2=chabi('#57b53a')
        return s._k2
    def B5(s,t,T,W,H):
        x,y,z=s.GH;u=float(E3(t/.5));A=[('mom',{**khada(t),'head':(-.35,-.05,0),'hL':dict(p=(-.34,.30,.92),hand='flat',dir=(-.2,.7,0),z='top'),'hR':dict(p=(.36,.26,1.02),hand='flat',dir=(.4,.6,.2),z='top')},face('khush',eyes='happy',mouth='grin'),(x+.05,y-.45,.12),PI),('dad',{**khada(t+1),'head':(-.35,-.10,.05),'hL':dict(p=(-.28,.30,1.02),hand='open',dir=(-.6,.5,.3),z='top')},face('sharm',eyes='happy',mouth='grin'),(x-.72,y-1.15,.12),PI-.55),('leo',{**khada(t+2),'head':(.25,.10,0),'hR':dict(p=(.26,.30,.86),hand='open',dir=(.5,.6,.3),z='top')},face('hasna',eyes='happy',mouth='grin'),(x+.66,y-1.10,.12),PI+.55)]
        im=s.raat(t,W,H,[(0,((x+.7,-.4,1.45),(x,y-.6,1.18),50,-.03))],A,s.gate(s.GH,1.35,'#8a4a3c')+[s.ujala_().at((x,y-.02,z)),s.belt((x-.72,y-1.15,.12),PI-.55,t)],sx=-4.,snow=130);a,b=s.px((x,y-.3,1.2));im=G(im,a,b,1200,(1.,.84,.52),.30);k=float(E3((t-(T-.75))/.70));return (im*(1-k)).astype(np.uint8) if k>0 else im

MUSIC=dict(raag='khamaj',sa=50,tempo=104,seed='watchman5',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(2,1),(0,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.5,fade_out=1.6)
def music(M):
    A=at;w=wt;M.bed('udaas',0,w('n1','one')-.1,.30,.45);M.motif('musicbox',w('n1','one')-.05,2,.6,52,A('n2')-.2,2);M.bed('pyaar',A('n2'),w('n2','candles')-.1,.35,.65);M.bed('jeet',w('n2','candles'),A('n3')-.1,.45,.80);M.hit(w('n2','one',2)-.03,.30);M.bed('jeet',A('n3'),A('n4')-.1,.50,.75);M.bed('pyaar',A('n4'),A('n5')-.2,.35,.50)
    M.hit(w('n5','kicks')-.02,.45);M.bed('masti',A('n5'),A('n6')-.2,.50,.60);M.bed('jung',A('n6'),w('n6','and',2)-.1,.45,.75);M.bed('jeet',w('n6','and',2),A('leo2')-.1,.45,.75);M.hit(w('n6','lets')-.02,.40);M.bed('masti',A('leo2'),A('n7')-.1,.50,.70);M.bed('jeet',A('n7'),w('n7','the',3)-.1,.55,.80);M.bed('pyaar',w('n7','the',3),C5[0]-.35,.25,.35,False)
    M.bed('jeet',A('n8'),A('n9')-.2,.50,.95);M.bed('udaas',A('n9'),A('n10')-.2,.35,.50);M.bed('tanav',A('n10'),A('n11')-.2,.45,.80);M.bed('rahasya',A('n11'),A('tyler2')-.2,.35,.55);M.bed('udaas',A('tyler2'),A('n14')-.2,.35,.50);M.hit(A('n14')-.02,.35);M.bed('jung',A('n14')+.3,w('n14','and',2)-.1,.55,.85);M.bed('pyaar',w('n14','and',2),A('crane1')-.2,.35,.60);M.bed('udaas',A('crane1'),A('n15')-.2,.30,.45);M.bed('pyaar',A('n15'),A('n16')-.2,.40,.65)
    M.bed('masti',A('n16'),w('n16','your')-.1,.35,.50);M.bed('pyaar',w('n16','your'),A('dad4')-.2,.35,.50);M.motif('musicbox',w('n16','small')-.1,2,.45,52,A('dad3')-.2,2);M.bed('udaas',A('dad4'),A('n17')-.2,.35,.65);M.bed('rahasya',A('n17'),A('dad5')-.2,.25,.40,False);M.bed('pyaar',A('dad5'),A('n18')-.2,.40,.60);M.motif('musicbox',A('n18'),2,.55,52,A('dad6')-.2,2);M.bed('pyaar',A('dad6'),A('leo6')-.2,.35,.60);M.bed('pyaar',A('dad7'),A('n19')-.3,.45,.70)
    M.bed('masti',A('n19')-.1,w('n19','and',1)-.1,.35,.50);M.bed('pyaar',w('n19','and',1),A('n20')-.2,.40,.70);M.bed('masti',A('n20'),A('leo8')-.2,.35,.45);M.bed('jeet',A('leo8'),A('tyler4')-.2,.40,.75);M.bed('masti',A('tyler4'),A('n23')-.4,.40,.55);M.bed('udaas',A('n23'),w('n23','you',3)-.1 if False else w('n23','he',1)-.1,.25,.40);M.bed('masti',w('n23','he',1),A('dad8')-.2,.30,.40);M.bed('masti',A('dad9')+.9,A('n24')-.1,.30,.30);M.bed('pyaar',A('n24'),w('n24','one')-.1,.35,.55);M.motif('musicbox',w('n24','one')-.05,2,.6,52,A('mom1')-.1,2);M.bed('jeet',A('mom1')+.2,END_-.2,.40,.85)
def sound(A_):
    a=at;w=wt;st=lambda L,v=.22:[A_(f'footstep_concrete_00{i%4}',x,v) for i,x in enumerate(L)]
    A_.amb('wind-2',0.,a('n5'),.13,0,90,1500);A_('whoosh-slow-soft',w('n1','way')-.1,.30)
    for q in('one','two','three'):A_('shimmer-short-sparkle',w('n1',q)-.03,.40)
    [A_('click1',a('n2')+x,.32) for x in(.23,.60,.97)];A_.amb('ocean_wave-1',a('n2'),w('n2','then',2)-.1,.10);[A_('click1',w('n2','then',2)+x,.30,0,.85) for x in(.18,.56,.94)];A_('whoosh-slow-soft',w('n2','then',4)-.1,.26)
    for q,p in(('candles',.9),('phones',1.),('bicycle',1.1)):A_('shimmer-short-soft',w('n2',q),.16,0,p)
    for i,(q,j) in enumerate((('one',2),('two',1),('three',1))):A_('shimmer-short-sparkle',w('n2',q,j)-.03,.38,0,.95+.05*i);A_('impact-deep-soft',w('n2',q,j)-.03,.24)
    A_('whoosh-slow-soft',w('n3','three')-.1,.28);A_('heartbeat-1',w('n3',"i'm")-.1,.34);A_('cloth-1',w('n4','takes')-.05,.28)
    A_.amb('ocean_wave-1',a('n5'),a('n14')-.1,.09);A_('impactWood_heavy_000' if False else 'impactWood_light_001',w('n5','kicks')-.03,.55);A_('doorOpen_001',w('n5','kicks'),.42);A_('squish-1',w('n5','kicks')+.10,.34);A_('shimmer-short-sparkle',w('n5','goggles')-.03,.24);A_('metalClick',w('novak1','toaster')-.05,.26)
    A_('cloth-1',w('n6','climb')-.05,.24);A_('whoosh-fast-soft',w('n6','slide')-.1,.30);A_('cloth2',w('n6','slide'),.22);A_('squish-1',w('n6','bedsheets')+.25,.26);st([w('n6','and',1)+.30*i for i in range(6)],.24);A_('chain-1',w('n6','opens')-.10,.36);A_('metalClick',w('n6','opens')+.05,.34);A_('whoosh-slow-soft',w('n6','lets')-.12,.32);A_('chain-2',w('n6','lets')+.02,.46);[A_('chain-1',w('n6','lets')+.18+.17*i,.28,0,1.05+.08*i) for i in range(4)]
    A_('swish-hard',a('man1')-.05,.24);A_('metalClick',a('man1')+.20,.44);A_('chain-1',a('leo3')-.02,.24);A_('swish-hard',a('woman1')-.05,.24);A_('metalClick',a('woman1')+.18,.44,0,1.1);A_('chain-1',a('leo4')-.05,.24);A_('pop-1',a('maya1')-.05,.24)
    [A_('metalClick',w('n7','the',2)+.36+.52*i,.30,0,1.+.06*i) for i in range(4)];A_('whoosh-slow-soft',w('n7','and')-.1,.24)
    for i,q in enumerate(C5):A_('unlock-1',q-.03,.62,0,.90+.07*i);A_('doorOpen_000',q+.06,.22)
    A_('impact-deep-soft',a('n8')-.05,.28);A_('whoosh-fast-soft',w('n8','but')-.10,.24);[A_('unlock-1',w('n8','could')+.10+.16*i,.28,i%2-.5,.9+.05*(i%5)) for i in range(5)];[A_('doorOpen_000',w('n8','could')+.2+.2*i,.22) for i in range(3)]
    A_('cloth-1',w('n9','pulls')-.03,.30);A_('squish-1',w('n9','soaking')-.05,.30);A_('heartbeat-1',a('tyler1')-.05,.30);A_('impact-deep-soft',a('n10')-.05,.32);A_('whoosh-slow-soft',w('n10','the',2)-.1,.22);A_.amb('ocean_wave-1',w('n10','behind')-.1,w('n10','he')-.1,.14);A_('click2',w('n10','dead')-.05,.24,0,.6);A_('sting-tech-short',w('n10','best')-.05,.26,0,.7);[A_('impactGlass_light_00%d'%(i%3),w('n10','and')+.25+.45*i,.26) for i in range(3)]
    A_('chain-2',a('n11')+.02,.32);[A_('chain-1',w('n11',q)-.05,.38) for q in('once','twice')];A_('cloth-1',w('n12','hand')-.05,.24);A_('shimmer-short-sparkle',a('tyler2')-.02,.22);A_('whoosh-slow-soft',w('tyler2','when')-.12,.20);A_('chain-1',w('tyler2','so')-.3,.20,0,1.3);A_('heartbeat-1',a('n13')-.05,.26)
    A_('unlock-1',a('n14')-.01,.66);A_('click2',a('n14')+.05,.30,0,.6);A_('doorOpen_001',w('n14','opens')-.10,.46);A_('hiss-1',w('n14','rushes')-.10,.50);A_.amb('ocean_wave-1',w('n14','opens'),w('n14','and',2)+.3,.30);A_('squish-1',w('n14','so')-.05,.40);A_('impactSoft_medium_000',w('n14','catches')-.05,.40);A_('sting-tech-short',w('n14','who')-.05,.14);A_('heartbeat-1',w('n14','looks')-.05,.32);A_('heartbeat-1',w('n14','first')-.05,.32);A_('cloth2',w('n15','puts')+.05,.34);
    A_.amb('wind-1',a('n16'),w('n16',"everybody's")-.1,.07,0,80,900);A_.amb('fire-1',w('n16',"everybody's"),a('n19')-.4,.05) if False else None;A_('click2',w('n16','eating')+.2,.14);A_('pop-1',w('n16','explain')-.05,.18);A_('impactWood_light_000',w('n16','sits')+.35,.26);A_('chain-1',w('n16','puts')+.15,.26);A_('shimmer-short-soft',w('n16','small')-.05,.24)
    A_.amb('wind-2',w('dad4','it')-.1,w('dad4','eleven',2)-.1,.16,0,90,1500);A_('whoosh-slow-soft',w('dad4','it')-.15,.20);A_('hiss-1',w('dad4','broke')-.1,.24);[A_('impactWood_light_00%d'%(i%3),w('dad4','so')+.15+.24*i,.42) for i in range(4)];[A_('impactWood_light_00%d'%(i%3),w('dad4','nobody')+.10+.36*i,.36) for i in range(7)]
    [A_('scratch_001',a('n17')+.1+.42*i,.16) for i in range(3)];A_('metalClick',w('n17','stopped')-.03,.22);A_('whoosh-slow-soft',w('dad5','between')-.12,.18);A_.amb('clock_tick-1',w('dad5','at')-.1,w('n18','every')-.1,.20);A_('chain-1',w('dad6','key')-.05,.30);A_('chain-2',w('dad6','so')+.1,.20);A_('heartbeat-1',w('dad6','looked')-.05,.28);A_('cloth-1',w('dad7','i')+.25,.28)
    A_.amb('bird-1',a('n19')-.2,a('n20')-.1,.06);st([a('n19')-.05+.42*i for i in range(9) if a('n19')+.33*i<w('n19','stops')],.16);st([w('n19','you',2)+.27*i for i in range(4)],.18);st([w('n19','and',1)+.22*i for i in range(5)],.20);A_('impactSoft_medium_001',w('n19','hand')-.05,.26);
    A_('footstep_wood_000' if False else 'impactWood_light_000',w('n20','stand')+.05,.22);[A_('impactWood_light_00%d'%(i%3),w('n21','stands')-.05+.12*i,.24) for i in range(5)];A_('cloth-1',w('n21','raises')-.05,.20);A_('pop-1',w('tyler4','plane')-.05,.20);A_('whoosh-slow-soft',w('n22','look')-.1,.18);[A_('metalClick',w('n22','fixed')-.2+.18*i,.26,0,.85) for i in range(3)];A_('unlock-1',w('n22','fixed')+.0,.34,0,.7);A_('shimmer-short-sparkle',w('n22','two')-.05,.32);A_('impact-deep-soft',w('n22','two')-.03,.22);A_('sting-tech-short' if False else 'pop-1',a('leo9')-.05,.18);A_('shimmer-short-soft',_L['leo9'][1]+.12,.28)
    A_.amb('wind-1',a('n23')-.2,END_,.08,0,80,900);st([a('n23')+.45*i for i in range(5)],.18);st([w('n23','you',2)+.36*i for i in range(3)],.20);A_('chain-1',w('n23','ring')-.05,.32);A_('chain-2',w('n23','keys')-.05,.36);[(A_('metalClick',w('n23','tries',i)+.10,.34),A_('scratch_001',w('n23','tries',i)+.35,.28)) for i in(1,2)];A_('chain-1',a('dad9')-.05,.16)
    A_('click1',w('n24','light')-.05,.38)
    for q in('one','two','three'):A_('click1',w('n24',q)-.03,.42);A_('shimmer-short-sparkle',w('n24',q)-.02,.32)
    A_('doorOpen_001',a('mom1')-.15,.34);A_('chain-1',w('mom1','you')-.05,.26);A_('impactSoft_medium_000',END_-2.2,.20)

def _dk(c_,k=.82):h=c_.lstrip('#');return '#'+''.join('%02x'%int(int(h[i:i+2],16)*k) for i in(0,2,4))

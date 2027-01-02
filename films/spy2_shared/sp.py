"""Spy film: cast, props and helpers shared by the three parts."""
import os,sys
sys.path[:0]=[os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),q) for q in('town_shared','pizza_shared','watchman_shared')]
from tw import *
import tw as _tw, engine.toon as _tn
# ------------------------------------------------------------------ black mask under the eyes
_cur=[None];_h0=_tn.Toon.head_;_e0=_tn.draw_eye
def _head(s,p,T):
    _cur[0]=getattr(s,'nakab',None)
    try:_h0(s,p,T)
    finally:_cur[0]=None
def _eye2(p,kind,sg,R,look,lash,blink=0.,o=1.):
    if _cur[0]:
        c=p.c;sg_=sg;c.save();c.set_source_rgb(.10,.09,.18);c.save();c.scale(.45*R,.37*R);c.arc(0,0,1,0,7);c.restore();c.fill();c.rectangle(min(0,sg_*1.5*R),-.15*R,1.5*R,.27*R);c.fill();c.rectangle(min(0,-sg_*.40*R),-.21*R,.40*R,.36*R);c.fill()
        c.save();c.scale(.235*R,.245*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.985,.97,1.);c.fill();c.restore()
    _e0(p,kind,sg,R,look,lash,blink,o)
def _ulat(fn):
    """a head that hangs upside down (pose 'ulta'): drawn upright, then turned in the picture"""
    def g(s,p,T):
        if not T['q'].get('ulta'):return fn(s,p,T)
        J=T['J'];rv=T['rv'];B=np.array([rv(e) for e in np.eye(3)]).T;r,u,_=B@(J['Rh']@np.array([0,0,1.]));th=math.atan2(r,u);c_,s_=math.cos(th),math.sin(th);old=J['Rh'];J['Rh']=B.T@np.array([[c_,-s_,0],[s_,c_,0],[0,0,1.]])@B@old;y_,_,a_=rv(J['Rh']@np.array([0,1.,0]));hy=math.atan2(y_,a_);f=dict(T['f']);lx,ly=f.get('look',(0,0));f['look']=(lx*c_+ly*s_,-lx*s_+ly*c_);T2={**T,'hyaw':hy,'hback':math.cos(hy)<-.25,'f':f};x,y=T['hc'];p.c.save();p.c.translate(x,y);p.c.rotate(th);p.c.translate(-x,-y)
        try:fn(s,p,T2)
        finally:p.c.restore();J['Rh']=old
    return g
_tn.Toon.head_=_ulat(_head);_tn.Toon.hair_back=_ulat(_tn.Toon.hair_back);_tn.draw_eye=_eye2
MK='#2b2b4f'
def scast():
    P=dict(b4=Toon('b4',size=.60,head=1.30),b9=Toon('b9',size=.65,head=1.26),b12=Toon('b12',size=.70,head=1.20))
    M=dict(size=.98,hair='bob',hair_col='#8a2f45',lash=True);D_=dict(size=1.07,hair='side',hair_col='#5a3524',glasses='#33304a',wide=1.06)
    P['mom']=Toon('mom',top='jacket',top_col='#2f9e8f',inner='#fff6ec',trim='#ffffff',bottom='skirt',bottom_col='#4a4668',shoe='#8a4a2c',**M);P['momP']=Toon('momP',top='shirt',top_col='#ff9fb8',pattern='bindi',pat_col='#ffffff',bottom='pyjama',bottom_col='#ff9fb8',**M)
    P['dad']=Toon('dad',top='sweater',top_col='#3f8f5a',trim='#fff1d6',bottom='suit',bottom_col='#5a4a66',shoe='#5a3524',**D_);P['dadP']=Toon('dadP',top='shirt',top_col='#8fc0ff',pattern='dhari_khadi',pat_col='#ffffff',bottom='pyjama',bottom_col='#8fc0ff',**D_)
    for n,q,c,tr in(('mom',M,MK,'#b06ae0'),('dad',D_,'#3d4266','#cfd6e2')):
        for z in('S','M'):P[n+z]=Toon(n+z,top='sweater',top_col=c,trim=tr,bottom='suit',bottom_col=c,shoe='#1f1d3a',shoe_col=tr,**q);P[n+z].nakab=z=='M'
    P['dadM'].glasses='#dfe6f5'
    P['dot']=Toon('dot',size=.90,hair='juda',hair_col='#efeaf8',age='boodha',top='sweater',top_col='#9a6bd0',trim='#ffffff',bottom='skirt',bottom_col='#5a4a8a',glasses='#33304a',shoe='#ff9fb8',lash=True)
    P['vel']=Toon('vel',size=1.08,hair='side',hair_col='#1f1830',top='suit',top_col='#7a3fc0',inner='#ffd23a',trim='#2a1a3e',bottom='suit',bottom_col='#7a3fc0',mooch='chhoti',mooch_col='#1f1830',shoe='#1a1030',wide=1.04);P['velg']=Toon('velg',**{**dict(size=1.08,hair='side',hair_col='#1f1830',top='suit',top_col='#7a3fc0',inner='#ffd23a',trim='#2a1a3e',bottom='suit',bottom_col='#7a3fc0',mooch='chhoti',mooch_col='#1f1830',shoe='#1a1030',wide=1.04),'glasses':'#ffcf3a'});P['vel'].glasses='#ffcf3a';P['velg'].glasses=None
    P['doc']=Toon('doc',size=1.,hair='juda',hair_col='#7a3a14',top='tshirt',top_col='#7fd6cf',trim='#ffffff',bottom='suit',bottom_col='#7fd6cf',hat='topi',hat_col='#ffffff',lash=True)
    return P
# ------------------------------------------------------------------ things
def kursi():
    """armchair, seat z .36, looks toward -y, foot at the origin"""
    T=Thing();c_='#e0703a';d='#c45a2a';T.box(0,0,.10,.92,.80,.24,c_,'cloth',.07);T.box(0,.34,.25,.92,.24,1.0,c_,'cloth',.11);[T.box(q*.48,-.02,.10,.20,.84,.56,d,'cloth',.08) for q in(-1,1)];T.box(0,-.06,.30,.72,.66,.12,'#ef8a52','cloth',.05);[T.cyl(a*.40,b*.32,0,.04,.11,'#5a3524',n=12) for a in(-1,1) for b in(-1,1)];return roshan(T,.20)
def bunai():
    """knitting: a red piece on two needles, centre at the origin, front toward -y"""
    T=Thing();T.box(0,0,-.24,.30,.03,.24,'#e5383b','cloth',.02);[T.box(0,-.018,-.22+i*.055,.30,.006,.014,'#ff8f8f',bevel=0) for i in range(4)];[T.tube([(-q*.10,-.02,.0),(q*.26,-.05,.13)],.011,'#ffcf3a',6) for q in(-1,1)];[T.ball(q*.26,-.05,.13,.022,'#ffcf3a',sub=2) for q in(-1,1)];return roshan(T,.3)
def oon():T=Thing();T.ball(0,0,.12,.12,'#e5383b',sub=4);[T.tube([(math.cos(a)*.122*math.cos(b),math.sin(a)*.122*math.cos(b)*math.cos(c_)-.122*math.sin(b)*math.sin(c_),.12+.122*math.sin(b)*math.cos(c_)+math.sin(a)*.122*math.cos(b)*math.sin(c_)) for a in np.linspace(0,2*PI,26)],.007,'#ff8f8f',4) for b in(-.5,0,.5) for c_ in(.5,1.6)];return roshan(T,.3)
def chusni3():
    """pacifier, shield in the x-z plane, ring toward -y"""
    T=Thing();T.cyl(0,0,0,.075,.02,'#4fb5ff',axis='y',n=26,bevel=.006);T.cyl(0,-.018,0,.034,.02,'#ffffff',axis='y',n=18);T.ball(0,.045,0,.032,'#ffe0b0',sub=3,sq=(1,1.3,1));T.tube([(math.cos(a)*.042,-.045,-.022+math.sin(a)*.042) for a in np.linspace(0,2*PI,22)],.010,'#ffd23a',7);return roshan(T,.4)
def pack():
    """jet pack, back plate at y 0, sits behind a person who looks toward -y; centre at the origin"""
    T=Thing();T.box(0,.08,-.20,.20,.12,.40,'#8d98ad',bevel=.03)
    for q in(-1,1):T.cyl(q*.19,.11,-.24,.105,.46,'#e5383b',n=24,bevel=.03);T.ball(q*.19,.11,.22,.105,'#ffffff',sub=3);T.lathe(q*.19,.11,-.36,[(.10,0),(.06,.13)],'#55516e',n=18);T.cyl(q*.19,.11,.02,.109,.05,'#ffd23a',n=24)
    return roshan(T,.25)
def lapta():
    """rolled carpet 1.5 long along x, r .17, centre at the origin"""
    T=Thing();T.cyl(0,0,0,.17,1.5,'#c22f45',axis='x',n=28,bevel=.02);[T.cyl(a,0,0,.174,.06,'#ffcf3a',axis='x',n=28) for a in(-.62,0,.62)];[T.cyl(q*.752-.005,0,0,R,.01,c_,axis='x',n=24) for q in(-1,1) for R,c_ in((.14,'#ffe0a8'),(.105,'#c22f45'),(.07,'#ffe0a8'),(.035,'#c22f45'))];return roshan(T,.2)
def qalin():
    """flat carpet 1.5 x 1.9"""
    T=Thing();T.box(0,0,0,1.5,1.9,.025,'#c22f45','cloth',.005);T.box(0,0,.02,1.3,1.7,.012,'#ffcf3a','cloth',0);T.box(0,0,.027,1.2,1.6,.012,'#a8243a','cloth',0);[T.cyl(0,y,.036,.20,.008,'#ffcf3a',n=4) for y in(-.5,0,.5)];[T.box(x*.72/6.,s_*.99,.004,.05,.09,.01,'#ffe0a8',bevel=0) for x in range(-6,7) for s_ in(-1,1)];return roshan(T,.2)
def kitab_rassi(khuli=True):
    """library book. open: lies in the hands, a coil of rope in the hole"""
    T=Thing()
    if khuli:
        T.box(0,0,0,.62,.40,.02,'#2f5fb8',bevel=.006);[T.box(q*.15,0,.015,.285,.37,.06,'#fff6e0',bevel=.012) for q in(-1,1)];T.box(.15,0,.072,.20,.26,.008,'#4a3a3a',bevel=0);[T.tube([(.15+math.cos(a)*(.085-.008*i),math.sin(a)*(.10-.008*i),.085+.018*i) for a in np.linspace(0,2*PI,22)],.016,'#e8c98a',7) for i in range(3)]
    else:T.box(0,0,0,.30,.09,.40,'#2f5fb8',bevel=.01);T.box(.012,0,.012,.285,.07,.376,'#fff6e0',bevel=0);T.box(0,-.048,.26,.18,.006,.05,'#ffcf3a',bevel=0)
    return roshan(T,.3)
def rassi(a,b,r=.016,n=12,dheel=0.,col='#e8c98a'):
    a,b=np.asarray(a,float),np.asarray(b,float);T=Thing();T.tube([a+(b-a)*u-np.array([0,0,dheel*4*u*(1-u)]) for u in np.linspace(0,1,n)],r,col,7);return roshan(T,.25).at()
def tijori(o=0.):
    """small safe .62 wide, foot at the origin, front toward -y; the door turns by o"""
    T=Thing();c_='#5a6a8a';T.box(0,0,0,.62,.50,.66,c_,bevel=.03)
    if o:T.box(0,-.235,.06,.50,.05,.54,'#1d1b33',bevel=0)
    D=Thing();D.box(-.26,-.02,0,.52,.05,.56,'#7f8fb0',bevel=.02);D.cyl(-.26,-.06,.30,.125,.03,'#e9eef8',axis='y',n=30,bevel=.006);D.cyl(-.26,-.085,.30,.06,.04,'#33304a',axis='y',n=22,bevel=.006);[D.box(-.26+math.sin(a)*.10,-.078,.295+math.cos(a)*.10,.008,.006,.018,'#33304a',bevel=0) for a in np.arange(12)*PI/6];D.box(-.44,-.07,.24,.03,.05,.14,'#ffcf3a',bevel=.01);return roshan(T,.22),roshan(D,.25)
RG=('#e5383b','#2f7de0','#ffd23a','#7bc950','#b06ae0')
def chhalla(i,k=1.):
    """ring no i of the baby toy, flat"""
    T=Thing();R=(.125-.017*i)*k;T.tube([(math.cos(a)*R,math.sin(a)*R,.034*k) for a in np.linspace(0,2*PI,34)],.036*k,RG[i],12);return roshan(T,.35)
def khamba():T=Thing();T.cyl(0,0,0,.17,.035,'#fff1d6',n=34,bevel=.012);T.cyl(0,0,.03,.030,.40,'#fff1d6',n=16);T.ball(0,0,.44,.045,'#ff8a2a',sub=3);return roshan(T,.3)
def parachute():
    """a parachute hung over a rail like a curtain: 1.7 wide, hangs from the origin down 2.1, with cords"""
    T=Thing();n=34
    for i in range(n-1):
        q=lambda j:(-.85+1.7*j/(n-1),-.06*math.sin(j*1.35));(x0,y0),(x1,y1)=q(i),q(i+1);T.quads([(x0,y0,0),(x1,y1,0),(x1*1.06,y1*1.6,-1.72-.07*math.sin((i+1)*.95)),(x0*1.06,y0*1.6,-1.72-.07*math.sin(i*.95))],[(0,1,2,3),(3,2,1,0)],('#ffffff','#ff5a4a')[(i//4)%2],'cloth')
    [T.tube([(x*1.06,0,-1.70),(x*.5,-.06,-2.12)],.008,'#e8c98a',5) for x in(-.8,-.45,0,.45,.8)];return roshan(T,.28)
def kela():
    """the banana that is a phone, .34 long, lies along x, lifted ends"""
    T=Thing();P=[(x,0,2.5*x*x) for x in np.linspace(-.17,.17,15)];T.tube(P,.036,'#ffd23a',12);T.ball(-.175,0,.078,.022,'#6b4a2c',sub=2);T.tube([(.165,0,.066),(.20,0,.105)],.014,'#8a6a2c',7);return roshan(T,.4)
def joota3():
    """dad's big shoe, toe toward -y, foot at the origin"""
    T=Thing();T.box(0,0,0,.155,.40,.045,'#2a1f2e',bevel=.02);T.ball(0,-.09,.085,.085,'#8a4a2c',sub=4,sq=(.88,1.35,.80));T.box(0,.08,.04,.145,.20,.14,'#8a4a2c',bevel=.045);T.cyl(0,.09,.165,.058,.02,'#3a2233',n=20);[T.tube([(-.05,-.02-.045*i,.158-.014*i),(.05,-.02-.045*i,.158-.014*i)],.008,'#fff1d6',5) for i in range(3)];return roshan(T,.3)
def jeb_phone(col='#33304a'):T=Thing();T.box(0,0,0,.13,.022,.25,col,bevel=.012);T.box(0,-.012,.03,.11,.006,.19,'#8fe0ff',bevel=0,em=.5);return roshan(T,.3)
def nakab3():
    """the mask as an object, .34 wide, front toward -y"""
    T=Thing();n=22
    for q in(-1,1):T.tube([(q*.082+math.cos(a)*.062,0,math.sin(a)*.052) for a in np.linspace(0,2*PI,n)],.026,'#1c1a30',9);T.tube([(q*.15,0,.0),(q*.22,.03,.01),(q*.27,.07,-.02)],.013,'#1c1a30',6)
    return roshan(T,.16)
def heera():
    """the diamond, point down, 1 = radius of the girdle"""
    T=Thing();n=8;A=np.arange(n)*2*PI/n;G_=[(math.cos(a),math.sin(a),.0) for a in A];U=[(math.cos(a+PI/n)*.58,math.sin(a+PI/n)*.58,.42) for a in A];C_=('#bdf3ff','#7fdcff','#e8fbff','#5cc8f5')
    for i in range(n):j=(i+1)%n;T.add([G_[i],G_[j],(0,0,-1.05)],[[0,2,1],[0,1,2]],C_[i%4]);T.add([G_[i],G_[j],U[i]],[[0,1,2],[0,2,1]],C_[(i+1)%4]);T.add([U[i],G_[j],U[j]],[[0,1,2],[0,2,1]],C_[(i+2)%4]);T.add([U[i],U[j],(0,0,.42)],[[0,1,2],[0,2,1]],'#f4feff')
    a=list(T.done());a[5]=np.maximum(a[5],.55);T._a=tuple(a);return T
def tota():
    """parrot, foot at the origin, looks toward -y, .34 high"""
    T=Thing();g='#3fbf4a';T.ball(0,0,.13,.085,g,sub=4,sq=(.95,1.,1.35));T.ball(0,-.055,.12,.060,'#ffe14a',sub=3,sq=(.9,.7,1.3));T.ball(0,-.02,.285,.078,g,sub=4);T.ball(0,-.100,.272,.034,'#ff8a2a',sub=3,sq=(.8,1.2,1.1));T.ball(0,-.122,.248,.020,'#e5601a',sub=2,sq=(.7,.8,1.3))
    for q in(-1,1):T.ball(q*.036,-.082,.305,.022,'#ffffff',sub=3);T.ball(q*.038,-.100,.306,.011,'#1a1030',sub=2);T.ball(q*.088,.02,.14,.055,'#2f8fe0',sub=3,sq=(.35,.9,1.5));T.tube([(q*.03,-.03,.03),(q*.03,-.06,0)],.010,'#ff8a2a',5)
    T.tube([(0,.05,.07),(0,.13,-.06),(0,.16,-.17)],.026,'#e5383b',8);[T.tube([(a*.02,0,.35),(a*.05,.03,.42)],.012,'#ffd23a',6) for a in(-1,0,1)];return roshan(T,.35)
def thaila_(H_=True):
    """dad's big black bag 1.0 x .46 x .44, foot at the origin, open top"""
    T=Thing();c_='#2e2c46';T.box(0,0,0,1.,.46,.06,c_,bevel=.03);[T.box(0,q*.215,0,1.,.05,.44,c_,'cloth',.02) for q in(-1,1)];[T.box(q*.485,0,0,.05,.44,.44,c_,'cloth',.02) for q in(-1,1)];T.box(0,-.245,.07,.50,.02,.22,'#45426a',bevel=.01);T.box(0,0,.40,.90,.36,.01,'#15132a',bevel=0);[T.tube([(-.25,y,.40),(-.22,y,.60),(.22,y,.60),(.25,y,.40)] if H_ else [(-.25,y*1.1,.40),(-.24,y*1.55,.42),(-.20,y*1.65,.22),(.20,y*1.65,.22),(.24,y*1.55,.42),(.25,y*1.1,.40)],.022,'#8d98ad',7) for y in(-.20,.20)];return roshan(T,.18)
def zip_(k=1.):
    """closed part of the zipper lid of the bag, k = 0..1 share from the left"""
    T=Thing();w=.94*max(k,.02);T.box(-.47+w/2,0,.425,w,.44,.03,'#34314f','cloth',.01);T.box(-.47+w/2,0,.452,w,.035,.008,'#ffcf3a',bevel=0);T.box(-.47+w,0,.452,.05,.05,.03,'#ffe08a',bevel=.008);return roshan(T,.22)
def dial():
    """big dial of the steel door: radius .34, front toward -y"""
    T=Thing();T.cyl(0,0,0,.36,.06,'#55607a',axis='y',n=40,bevel=.01);T.cyl(0,-.04,0,.33,.04,'#f4f6ff',axis='y',n=40,bevel=.008);[T.box(math.sin(a)*.275,-.066,math.cos(a)*.275-.02,.012 if i%5 else .022,.008,.04,'#33304a',bevel=0) for i,a in enumerate(np.arange(20)*PI/10)];return roshan(T,.3)
def knob():
    T=Thing();T.cyl(0,-.07,0,.17,.07,'#33304a',axis='y',n=30,bevel=.02);T.box(0,-.115,-.15,.05,.05,.30,'#8d98ad',bevel=.015);T.lathe(0,-.11,.13,[(.028,0),(0,.07)],'#e5383b',n=10);return roshan(T,.3)
def lever3():
    """lever, pivot at the origin, stands up .62, red ball"""
    T=Thing();T.tube([(0,0,0),(0,0,.56)],.028,'#cfd6e2',10);T.ball(0,0,.60,.075,'#e5383b',sub=4);return roshan(T,.35)
BXW,BXD,BXH=1.9,1.3,2.2
def dabba_kaanch():
    """steel frame of the glass box, 1.9 x 1.3 x 2.2, foot at the origin"""
    T=Thing();c_='#cfd9f5';[T.box(a*BXW/2,b*BXD/2,0,.06,.06,BXH,c_,bevel=.012) for a in(-1,1) for b in(-1,1)]
    for z in(0,BXH-.06):[T.box(0,b*BXD/2,z,BXW,.06,.06,c_,bevel=.012) for b in(-1,1)];[T.box(a*BXW/2,0,z,.06,BXD,.06,c_,bevel=.012) for a in(-1,1)]
    T.box(0,0,0,BXW,BXD,.05,'#8d98c8',bevel=.01);T.box(0,0,BXH-.03,BXW,BXD,.05,'#8d98c8',bevel=.01);T.cyl(0,0,BXH,.16,.16,'#ffcf3a',n=22,bevel=.03);return roshan(T,.3)
def choonch(c,r):pass
TH=36.;TW_=9.
def minar_kaanch(a=0,b=12):
    """glass skin of the tower between floors a and b (12 pieces of 3 m)"""
    T=Thing()
    for i in range(a,b):
        for q in range(4):
            R=Rz(q*PI/2);P=lambda x,y,z:tuple(R@np.array([x,y,z]));z=i*3.
            T.quads([P(-TW_/2,-TW_/2,z+.16),P(TW_/2,-TW_/2,z+.16),P(TW_/2,-TW_/2,z+2.9),P(-TW_/2,-TW_/2,z+2.9)],[(0,1,2,3)],('#6fb8f0','#7fc4f7')[i%2])
            for k in range(6):
                x=-TW_/2+.75+k*1.5
                if (i*5+k*3+q)%4<2:T.quads([P(x-.62,-TW_/2-.03,z+.4),P(x+.62,-TW_/2-.03,z+.4),P(x+.62,-TW_/2-.03,z+2.6),P(x-.62,-TW_/2-.03,z+2.6)],[(0,1,2,3)],'#ffe6a0',em=.9)
                else:T.quads([P(x-.5,-TW_/2-.02,z+.5),P(x-.2,-TW_/2-.02,z+.5),P(x+.4,-TW_/2-.02,z+2.5),P(x+.1,-TW_/2-.02,z+2.5)],[(0,1,2,3)],'#a8dcff')
    return roshan(T,.18)
def dhancha():
    """steel frame that is left when the glass is gone; flat roof at z 36"""
    T=Thing();c_='#8d98c8'
    for a in(-1,0,1):
        for b in(-1,0,1):(a or b) and T.box(a*(TW_/2-.25),b*(TW_/2-.25),0,.34,.34,TH-.2,c_,bevel=.02)
    [T.box(0,0,i*3.-.02,TW_-.1,TW_-.1,.18,'#6a74a8',bevel=.01) for i in range(12)];T.box(0,0,0,2.4,2.4,TH-.2,'#4a5288',bevel=.03);T.box(0,0,TH-.30,TW_+.3,TW_+.3,.30,'#aab4d6',bevel=.05);T.box(0,0,TH,TW_-.6,TW_-.6,.012,'#8a94c0','paver',0);return roshan(T,.16)
def bazoo():
    """steel arm: from the hub at the origin along +y 1 long (scaled), used as tube"""
    return None
def tukron(t,P0,n=60,seed=1,col=('#dff4ff','#a8dcff','#ffffff'),v=3.2,g=7.,s_=.09,box=(1,1,1)):
    """glass crumbs, t from the bang"""
    if t<=0:return None
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=r.uniform(0,6.28);e=r.uniform(-.2,1.1);w=v*r.uniform(.4,1.2);q=np.asarray(P0,float)+np.array([r.uniform(-1,1)*box[0],r.uniform(-1,1)*box[1],r.uniform(-1,1)*box[2]]);p=q+np.array([math.cos(a)*w*t,math.sin(a)*w*t*.8,math.sin(e)*w*t-g*t*t*.5]);z=s_*r.uniform(.5,1.4);L.append((p,(z,z,z*.35),(a+t*6,e+t*5,t*4)))
    q=tukde(L,col);q[1][:,3]=.55;return q
# ------------------------------------------------------------------ drawn on faces
def _on(T,az,el):r,u,d=T['rv'](T['rx'](az,el));return T['hc'][0]+r*T['HR'],T['hc'][1]-u*T['HR'],d
def chusni(p,T):
    """pacifier in the mouth"""
    c=p.c;R=T['HR'];x,y,d=_on(T,0,-.44)
    if d<.15:return
    k=max(.35,d)**.7;c.save();c.translate(x,y);c.scale(k,1)
    c.save();c.scale(.27*R,.20*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.31,.71,1.);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw);c.stroke()
    c.save();c.translate(0,.10*R);c.scale(.125*R,.125*R);c.arc(0,0,1,0,7);c.restore();c.set_line_width(p.lw*.7+.060*R);c.set_source_rgb(*p.ink);c.stroke_preserve();c.set_line_width(.055*R);c.set_source_rgb(1,.82,.23);c.stroke()
    c.arc(0,0,.085*R,0,7);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.8);c.stroke();c.restore()
def daraar2(p,T):
    """broken glasses"""
    c=p.c;R=T['HR'];c.save();c.set_line_cap(1);c.set_source_rgb(*p.ink);c.set_line_width(max(p.lw*.6,.022*R))
    for sg in(-1,1):
        x,y,d=_on(T,sg*.40,-.02)
        if d<.1:continue
        for a,l in((.4,.19),(1.5,.17),(2.7,.20),(3.9,.18),(5.2,.19)):c.move_to(x,y);c.line_to(x+math.cos(a+.3)*l*.55*R,y+math.sin(a+.3)*l*.55*R);c.line_to(x+math.cos(a)*l*1.1*R,y+math.sin(a)*l*1.1*R)
        c.stroke()
    c.restore()
def pudding(p,T):
    c=p.c;R=T['HR'];x,y,d=_on(T,.95,-.06)
    for a,b,r in((0,0,.13),(.06,.12,.085),(-.03,-.10,.07)):c.arc(x+a*R,y+b*R,r*R,0,7);c.set_source_rgb(.55,.30,.16);c.fill()
    c.arc(x-.04*R,y-.04*R,.035*R,0,7);c.set_source_rgb(.80,.52,.34);c.fill()
def saath(*F):
    def f(p,T):[q(p,T) for q in F]
    return f
# ------------------------------------------------------------------ pictures
def deewar_card(k=1.,W=1100,H=620):
    """crayon drawing: owl, fox, heart; k = share drawn"""
    im=np.zeros((H,W,3),np.uint8);r=np.random.default_rng(4)
    def L(P,col,w=15):
        P=np.array(P,float);P=P+r.normal(0,3.,P.shape);cv2.polylines(im,[P.round().astype(np.int32)],False,col,w,cv2.LINE_AA)
    el=lambda x,y,a,b,n=30:[(x+math.cos(q)*a,y+math.sin(q)*b) for q in np.linspace(0,2*PI*1.03,n)]
    O=(150,90,210);F_=(255,130,40);S=[(el(210,330,125,165),O),(el(165,265,42,42),O),(el(255,265,42,42),O),([(195,310),(212,345),(229,310)],(255,200,40)),([(110,205),(130,150),(165,178)],O),([(310,205),(290,150),(255,178)],O),(el(850,360,140,140),F_),([(740,270),(735,165),(815,222)],F_),([(890,222),(965,165),(958,270)],F_),(el(805,335,13,18),(60,40,90)),(el(895,335,13,18),(60,40,90)),(el(850,400,18,12),(60,40,90)),([(990,430),(1060,400),(1050,300),(1010,330)],F_),
       ([(530,420),(430,300),(450,215),(510,215),(532,265),(560,215),(625,218),(640,300),(530,420)],(235,50,70)),([(500,280),(530,370),(575,270),(535,330),(480,300)],(235,50,70))]
    for i,(P,c_) in enumerate(S):
        u=min(max(k*len(S)-i,0),1)
        if u>0:L(P[:max(2,int(len(P)*u))],c_)
    return im
def shaadi_card(pic,W=700,H=820):
    im=np.full((H,W,3),(255,207,90),np.uint8);cv2.rectangle(im,(18,18),(W-19,H-19),(214,160,40),8);h,w=640,600;q=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA);im[50:50+h,50:50+w]=q;likho_(im,'6 YEARS',W/2,752,74,(122,63,20));return im
# ------------------------------------------------------------------ poses
def ghutno(ph,k=1.,up=.0):
    """crawls on hands and knees; moves along his heading; ph = steps"""
    a=math.sin(ph*2*PI);b=math.cos(ph*2*PI);return dict(hip=(0,-.16,-.30),lean=1.25,head=(0,.74+up,0),hL=dict(p=(-.17,.46+.10*a*k,.05+.05*max(b,0)*k),hand='flat',dir=(0,1,-.1),pole=(-1,-.2,.3)),hR=dict(p=(.17,.46-.10*a*k,.05+.05*max(-b,0)*k),hand='flat',dir=(0,1,-.1),pole=(1,-.2,.3)),fL=dict(p=(-.12,-.46-.08*a*k,.02),pitch=-1.2,pole=(-.1,.3,-1)),fR=dict(p=(.12,-.46+.08*a*k,.02),pitch=-1.2,pole=(.1,.3,-1)),string=.05*a)
def ulta(t=0.,s=0.):
    """hangs head down on a rope"""
    return {**khada(t,s),'air':1,'fL':dict(p=(-.06,0,.02)),'fR':dict(p=(.06,-.03,.03))}
def chhatri_(t):return {**khada(t),'air':1,'hL':dict(p=(-.14,.05,1.52),hand='fist',dir=(0,0,1),z='top'),'hR':dict(p=(.14,.05,1.52),hand='fist',dir=(0,0,1),z='top'),'fL':dict(p=(-.10,.06,.10)),'fR':dict(p=(.10,-.05,.05))}
def raengna(t,ph=0.):return {**bhaag(ph),'lean':.28}
def dono(z=.86,f=.34,w=.16,q=None,t=0.,hand='hold'):return {**(q or khada(t)),'hL':dict(p=(-w,f,z),hand=hand,dir=(.5,.6,.3),z='top'),'hR':dict(p=(w,f,z),hand=hand,dir=(-.5,.6,.3),z='top')}
def jhuko(t,z=.62,f=.34,w=.14,lean=.30,**k):return {**khada(t),'lean':lean,'hL':dict(p=(-w,f,z),hand='open',dir=(.2,1,.0),z='top'),'hR':dict(p=(w,f,z),hand='open',dir=(-.2,1,.0),z='top'),**k}
def chup(t,side='R'):
    """finger on the lips"""
    sg=1 if side=='R' else -1;return {**khada(t),'h'+side:dict(p=(.04*sg,.30,1.10),hand='point',dir=(-.12*sg,.05,1),z='top')}
def kaan(t):
    """fingers in the ears"""
    return {**khada(t),'hL':dict(p=(-.455,.0,-.05),**{'from':'head'},hand='point',dir=(1,0,.12),z='top',pole=(-1,.1,-.3)),'hR':dict(p=(.455,.0,-.05),**{'from':'head'},hand='point',dir=(-1,0,.12),z='top',pole=(1,.1,-.3))}
# ------------------------------------------------------------------ base
from nazar import Nazar
class SB(Nazar,TB):
    CR=(0.,.55);KU=(1.45,1.15)
    def people(s):
        PB.people(s);s.bp=None;s.cr=palna();roshan(s.cr,.18);s.ak=kursi();s.bu=bunai();s.oo=oon();s.ch3=chusni3();s.pk=pack();s.lp_=lapta();s.ql=qalin();s.kr=kitab_rassi();s.kr0=kitab_rassi(False);s.tj0,s.tjd=tijori(0.);s.tj1,_=tijori(1.);s.chl=[chhalla(i) for i in range(5)];s.km3=khamba();s.par=parachute();s.kel=kela();s.jt=joota3();s.fo=jeb_phone();s.nk=nakab3();s.hr=heera();s.tt=tota();s.bg_=thaila_();s.bgo=thaila_(False);s.zp={};s.dl=dial();s.kb3=knob();s.lv=lever3();s.bx=dabba_kaanch();s.bk2=patti();s._tas={};s.dk_=roshan(duck(),.45);return scast()
    # ------------------------------------------------ actors
    def baby(s,t,f=None,q=None,p=None,h=PI,n='b4',pac=True,z=.42,ex=None):
        """sits in the crib (p None) or anywhere"""
        p=p or (s.CR[0],s.CR[1]+.02,z);q=dict(q) if (q or {}).get('hip') is not None and q['hip'][2]>-.2 else {**zameen(t),**(q or {})};F=[x for x in(chusni if pac else None,ex) if x]
        if F:q['extra']=saath(*F)
        return (n,q,f or face('normal',blink=blink(t)),p,h)
    def palna_(s,p=None,h=0.,k=1.):p=p or s.CR;return s.cr.at((p[0],p[1],0),Rz(h)@np.diag([1.22,1.12,1.]),k)
    def dadi(s,t,p=None,h=PI,f=None,q=None,jage=False,bun=True,sir=0.):
        """grandma in her chair: actors, props"""
        p=p or s.KU;R=Rz(h-PI);br=.5+.5*S_(t*1.6);P=np.array([p[0],p[1],0.]);A={**baitha(t,.44),'head':(-.10,-.22-.05*br,.16) if not jage else (0,0,0),'hL':dict(p=(-.13,.30,.62),hand='hold',dir=(.5,.6,.3),z='top'),'hR':dict(p=(.13,.30,.62),hand='hold',dir=(-.5,.6,.3),z='top'),**(q or {})}
        pr=[s.ak.at(P,R)]+([s.bu.at(P+R@np.array([0,-.40,.60]),R@Rz(.0))] if bun else [])+[s.oo.at(P+R@np.array([.62,-.45,0]))]
        return [('dot',A,f or (face('neend',mouth='o',k=.25+.35*br) if not jage else face('normal')),(p[0]-.0,p[1]-.06*math.cos(h-PI),.04),h)],pr
    # ------------------------------------------------ places
    def bc(s,t,W,H,keys,A,ex=(),L='ghar_raat',cr=True,**k):
        if L=='ghar_raat':L=look('ghar_raat',mul=(1.,.95,1.),expo=1.34)
        return s.go(t,W,H,'baccha',L,keys,A,([s.palna_()] if cr else [])+list(ex),**k)
    def gl_(s,t,W,H,keys,A,ex=(),L='ghar_raat',**k):
        if L=='ghar_raat':L=look('ghar_raat',mul=(1.,.95,.98),expo=1.30)
        return s.go(t,W,H,'gali',L,keys,A,list(ex),**k)
    def hs(s,t,W,H,keys,A,ex=(),**k):return s.go(t,W,H,'hospital','ghar_din',keys,A,list(ex),**k)
    def tr_(s,t,W,H,keys,A,ex=(),L=None,d=True,**k):
        """the glass hall"""
        L=L or look('ghar_raat',mul=(.95,.93,1.02),expo=1.22);return s.go(t,W,H,'tower',L,keys,A,([s.hr.at((0,1.75,1.05+.245),Rz(t*.8),.235)] if d else [])+list(ex),**k)
    def sh_(s,t,W,H,keys,A,ex=(),L='raat',**k):
        if L=='raat':L=look('raat',expo=1.34,mul=(.88,.84,1.0))
        return s.go(t,W,H,'sheher',L,keys,A,list(ex),**k)
    def zipper(s,k):
        k=round(k*20)/20
        if k not in s.zp:s.zp[k]=zip_(k)
        return s.zp[k]
    def bag(s,p,h=0.,z=0.,k=None,R=None):
        """dad's bag; k: closed share of the zipper"""
        p=(p[0],p[1],(p[2] if len(p)>2 else 0.)+z);R=R if R is not None else Rz(h);return [(s.bg_ if k else s.bgo).at(p,R)]+([s.zipper(k).at(p,R)] if k else [])
    def rings(s,p,n=5,k=1.,skip=()):return [s.km3.at(p,k=k)]+[s.chl[i].at((p[0],p[1],p[2]+(.035+.062*i)*k),k=k) for i in range(n) if i not in skip]
    def safe(s,p,o=0.,h=0.,k=1.,a=0.):
        R=Rz(h);p=np.asarray(p,float);return [(s.tj1 if o>.02 else s.tj0).at(p,R,k),s.tjd.at(p+R@np.array([.26,-.25,.05])*k,R@Rz(o),k),s.kb3.at(p+R@(np.array([.26,-.25,.05])+Rz(o)@np.array([-.26,-.075,.30]))*k,R@Rz(o)@Ry(a),.33*k)]
    def jet(s,p,h=PI,t=0.,on=True,z=.90):
        """jet pack on the back of a person at p"""
        q=own(p,h,0,-.13,z);L=[s.pk.at(q,Rz(h-PI))]
        if on:
            T=Thing()
            for a in(-1,1):b=own(p,h,a*.19,-.24,z-.36);T.ball(*(b-[0,0,.10+.03*S_(t*40+a)]),.085,'#ffb52e',sub=3,sq=(.8,.8,1.9),em=1.4);T.ball(*(b-[0,0,.06]),.055,'#fff6c0',sub=3,sq=(.8,.8,1.7),em=1.6)
            L.append(T.at())
        return L
    def bird(s,p,h=0.,t=0.,m=0.,k=1.):return s.tt.at(p,Rz(h)@Rx(-.20*m)@Ry(.12*S_(t*3)),k*(1+.05*m))
    def kaanch(s,im,Q,a=.16,col=(190,228,255),shine=True):
        """pane of glass, Q = 4 corners in 3D"""
        if min(s.dz_(q) for q in Q)<.1:return im
        H,W=im.shape[:2];f=W/1920;P=np.array([s.px(q) for q in Q])*f;m=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m,P.round().astype(np.int32),255,cv2.LINE_AA);al=(m.astype('f4')/255)[...,None]*a;im=im*(1-al)+np.array(col,'f4')*al
        if shine:
            o=np.zeros((H,W),np.uint8)
            for u0,u1 in((.12,.24),(.29,.34)):
                lp=lambda u,v:(P[0]*(1-u)+P[1]*u)*(1-v)+(P[3]*(1-u)+P[2]*u)*v;cv2.fillConvexPoly(o,np.array([lp(u0+.18,0),lp(u1+.18,0),lp(u1,1),lp(u0,1)]).round().astype(np.int32),255,cv2.LINE_AA)
            al=(o.astype('f4')/255)[...,None]*.20;im=im*(1-al)+255*al
        return im.clip(0,255).astype(np.uint8)
    def box(s,im,p,a=.15):
        """glass of the box, the side that looks at the camera"""
        x,y,z=p;w,d,h=BXW/2,BXD/2,BXH;e=np.asarray(s.C['eye'],float)
        im=s.kaanch(im,[(x-w,y-d,z+h),(x+w,y-d,z+h),(x+w,y-d,z+.05),(x-w,y-d,z+.05)],a) if e[1]<y-d else im
        for q in(-1,1):
            if (e[0]-(x+q*w))*q>0:im=s.kaanch(im,[(x+q*w,y-d*q,z+h),(x+q*w,y+d*q,z+h),(x+q*w,y+d*q,z+.05),(x+q*w,y-d*q,z+.05)],a,shine=False)
        return im
    def frame(s,i,W,H):
        im=super().frame(i,W,H);return im
def patti():return None
def setup_s(D):return setup_lines(D)

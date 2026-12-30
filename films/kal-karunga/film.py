from engine.studio import *
from engine import fx as FXM
import json,os
from lines import LINES
NAAM='kal-karunga'
PLANTS={'kagaz':('n6','n25'),'laal':('n7','n24'),'kal':('g3','g9'),'papa':('n1','p1')}
NIYAM=dict(shot=(1.,2.7),jumla=9,raftar=(125,235),sfx_min=40,sfx_shuru=4,khamoshi=3.)
PI=math.pi
_L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'awaaz.json')))['lines']
def at(q,o=0.):return _L[q][0]+o
BH=.36
# ------------------------------------------------------------------ props
def baksa(col,band):
    T=Thing();T.box(0,0,0,.50,.46,BH*.97,col,'flat',.02);T.box(0,0,BH*.30,.506,.466,BH*.20,band,'flat',.004);T.box(0,0,BH*.95,.12,.47,.012,band,'flat',.002);return T
def parcha():
    """the old letter: a child's drawing of a fair, a small boy and his grandmother"""
    T=Thing();T.box(0,0,-.75,1.15,.02,1.5,'#fbf0d2',bevel=.004,em=.30);y=-.018;I='#3f6fc4';ci=lambda cx,cz,r,n=22,w=0.:[(cx+math.cos(a)*r*(1+w*math.sin(5*a)),y,cz+math.sin(a)*r*(1+w*math.cos(4*a))) for a in np.linspace(0,2*PI,n)]
    T.tube(ci(.20,.30,.26,26,.04),.012,'#e5383b',6)
    for i in range(6):a=i*PI/3+.2;T.tube([(.20,y,.30),(.20+math.cos(a)*.25,y,.30+math.sin(a)*.25)],.008,'#e5383b',5);T.ball(.20+math.cos(a)*.27,y,.30+math.sin(a)*.27,.045,('#ffc21a','#3f9fe0','#57b53a')[i%3],sub=2,sq=(1,.3,1))
    T.tube([(.20,y,.30),(.05,y,-.10)],.011,'#e5383b',5);T.tube([(.20,y,.30),(.36,y,-.10)],.011,'#e5383b',5)
    for cx,cz,h,c in((-.30,-.28,.085,'#ff8a1c'),(-.06,-.20,.105,'#8e5fc0')):
        T.tube(ci(cx,cz,h,18,.05),.011,I,6);T.tube([(cx,y,cz-h),(cx+.01,y,cz-h-.20)],.014,c,6);T.tube([(cx-.09,y,cz-h-.10),(cx,y,cz-h-.05),(cx+.10,y,cz-h-.09)],.012,c,6);T.tube([(cx+.01,y,cz-h-.20),(cx-.06,y,cz-h-.33)],.011,I,5);T.tube([(cx+.01,y,cz-h-.20),(cx+.08,y,cz-h-.33)],.011,I,5)
        [T.ball(cx+q*h*.38,y,cz+.02,.013,I,sub=2) for q in(-1,1)];T.tube([(cx-h*.4,y,cz-h*.35),(cx,y,cz-h*.6),(cx+h*.4,y,cz-h*.35)],.008,I,5)
    T.ball(-.06,y,-.075,.035,I,sub=2,sq=(1,.3,1));T.tube([(-.42,y,.52),(-.37,y,.60),(-.30,y,.55),(-.23,y,.60),(-.18,y,.52),(-.30,y,.36),(-.42,y,.52)],.013,'#ff5d8f',6)
    for z,b in((-.63,.34),(-.69,.18)):T.tube([(-.45+i*.05,y,z+.014*math.sin(i*2.1)) for i in range(int((b+.45)/.05))],.007,I,5)
    return T
def kawwa():
    T=Thing();c='#2f2a48';T.ball(0,0,.20,.15,c,sub=3,sq=(1.35,1,1));T.ball(.18,-.02,.38,.105,c,sub=3);T.lathe(.27,-.02,.38,[(.035,0),(.03,.02),(0,.13)],'#ff9f1c',n=10,m=None) if False else T.tube([(.26,-.02,.38),(.40,-.02,.355)],.030,'#ff9f1c',8);T.tube([(-.15,0,.22),(-.38,0,.30)],.055,c,8)
    for q in(-1,1):T.ball(.215,-.02-.0+q*.07-.0,.415,.030,'#ffffff',sub=2)
    T.ball(.225,-.115,.415,.016,'#120a30',sub=2);return T
def ghonsla():
    T=Thing();T.lathe(0,0,0,[(.16,0),(.30,.08),(.34,.20),(.29,.22),(.22,.10)],'#9a6a3a','wood',20);[T.tube([(math.cos(a)*.32,math.sin(a)*.32,.16),(math.cos(a+.7)*.38,math.sin(a+.7)*.38,.23)],.014,'#7a4f28',5) for a in np.arange(0,6.2,.52)];[T.ball(q*.09,-.02,.17,.075,'#dff3ff',sub=2,sq=(1,1,1.25)) for q in(-1,1)];return T
def jhoola(R=2.7):
    """big wheel, centre at the origin, turns around y"""
    T=Thing()
    for y in(-.32,.32):
        T.tube([(math.cos(a)*R,y,math.sin(a)*R) for a in np.linspace(0,2*PI,41)],.055,'#e5383b',7);T.tube([(math.cos(a)*R*.62,y,math.sin(a)*R*.62) for a in np.linspace(0,2*PI,31)],.035,'#ffc21a',6)
        [T.tube([(0,y,0),(math.cos(a)*R,y,math.sin(a)*R)],.035,'#ffffff',6) for a in np.arange(10)*2*PI/10]
        [T.ball(math.cos(a)*R,y*1.2,math.sin(a)*R,.075,('#ffe45c','#ffffff')[i%2],sub=2,em=.9) for i,a in enumerate(np.arange(20)*2*PI/20)]
    T.ball(0,0,0,.22,'#ffc21a',sub=3);return T
def dibbi(col):
    T=Thing();T.box(0,0,-.75,.78,.52,.40,col,bevel=.06);T.box(0,0,-.05,.90,.62,.07,'#ffffff',bevel=.03);[T.tube([(q*.34,0,-.40),(q*.34,0,.0)],.02,'#ffffff',6) for q in(-1,1)];return T
def tangen(h):
    T=Thing();[T.tube([(0,y,0),(q*1.5,y*1.6,-h)],.075,'#3f6fc4',8) for q in(-1,1) for y in(-.5,.5)];return T
def takht(col='#ff5d8f'):
    """seat of the big wheel for close shots"""
    T=Thing();T.box(0,.34,.0,1.75,.10,.95,col,bevel=.05);T.box(0,.05,.22,1.70,.60,.10,'#ffc21a',bevel=.03);T.box(0,-.30,0,1.75,.07,.44,col,bevel=.04);[T.tube([(q*.86,.05,.1),(q*.86,.05,2.3)],.035,'#ffffff',7) for q in(-1,1)];return T
def gubbare(cols=('#e5383b','#ffc21a','#3f9fe0','#57b53a','#ff5d8f')):
    T=Thing()
    for i,c in enumerate(cols):a=i*1.26;p=(math.cos(a)*.24,math.sin(a)*.16,1.95+.16*(i%3));T.ball(*p,.20,c,sub=3,sq=(1,1,1.2));T.tube([(0,0,.9),(p[0]*.8,p[1]*.8,1.72+.16*(i%3))],.006,'#ffffff',4)
    return T
def badli(L):
    T=Thing();[T.ball(*p,q,'#ffffff',sub=4,sq=(1.15,1,.85)) for p,q in L];return T.at()
def jalebi(c,r):
    """orange spiral sweet in the hand"""
    P=[((2.7+math.cos(a)*(.15+.15*a))*r,math.sin(a)*(.15+.15*a)*r) for a in np.linspace(0,12.,70)]
    for w,col in((.80,(.135,.02,.40)),(.52,(1.,.55,.08))):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(r*w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def chaand():T=Thing();T.ball(0,0,0,6,'#fff6cf',sub=4,em=.8);[T.ball(6*x*.93,-5.2,6*z*.93,r,'#ecdca0',sub=3,sq=(1,.25,1),em=.6) for x,z,r in((-.30,.25,1.1),(.30,-.1,.8),(-.05,-.42,.65),(.22,.45,.5))];return T
def pankha():
    T=Thing();T.cyl(0,0,.05,.13,.12,'#ffffff',n=20);[T.box(math.cos(a)*.52,math.sin(a)*.52,.08,.80,.19,.02,'#c98a4a','wood',.006,rz=a) for a in np.arange(3)*2*PI/3];T.tube([(0,0,.15),(0,0,.62)],.025,'#ffffff',7);return T
def stool():T=Thing();T.box(0,0,.30,.52,.46,.07,'#e0914a','wood',.02);[T.box(a*.19,b*.17,0,.06,.06,.30,'#c98a4a','wood',.01) for a in(-1,1) for b in(-1,1)];return T
# ------------------------------------------------------------------ camera
def c(p,az,d,h=1.15,z=1.25,fov=48,roll=0.):
    """camera at distance d from point p, az = angle to the side (+ right), h its height, z where it looks"""
    a=math.radians(az);return((p[0]+d*math.sin(a),p[1]-d*math.cos(a),h),(p[0],p[1],z),fov,roll)
SWING=.17
O=(0,0)
SHOTS=[('a1',at('n1')-.25),('a2',at('n1',2.55)),('a3',at('n2',-.08)),('b1',at('n3',-.12)),('b2',at('m1',-.06)),('b3',at('g1',-.08)),('b4',at('n4',-.10)),('b5',at('g2',-.05)),('b6',at('n5',-.06)),
 ('d1',at('n6',-.15)),('d2',at('d1',-.06)),('d3',at('g3',-.08)),('d4',at('n7',-.10)),
 ('e1',at('n8',-.15)),('e2',at('t1',-.05)),('e3',at('g4',-.07)),('e4',at('n9',-.10)),('e5',at('r1',-.08)),('e6',at('g5',-.07)),('e7',at('n10',-.08)),
 ('f0',at('nk',-.15)),('f1',at('n12',-.10)),('f2',at('nb',-.10)),('h1',at('n14',-.10)),('h2',at('c1',-.06)),('h3',at('n15',-.12)),('h4',at('n16',-.08)),
 ('i1',at('n17',-.30)),('i2',at('g6',-.06)),('i3',at('n18',-.08)),('i4',at('n18',1.45)),('i5',at('n19',-.08)),('i6',at('g7',-.10)),
 ('j1',at('n20',-.10)),('j2',at('n21',-.08)),('j3',at('n22',-.08)),('j4',at('n23',-.10)),('k1',at('n24',-.25)),('k2',at('g8',-.10)),('k3',at('n25',-.12)),('k4',at('g9',-.08)),('k4b',at('g9',2.2)),
 ('k5',at('n26',-.18)),('k6',at('n26',1.75)),('k7',at('d2',-.15)),('k7b',at('d2',2.0)),('k8',at('g10',-.10)),('k9',at('n28',-.10)),
 ('l1',at('n29',-.18)),('l2',at('nj',-.10)),('l3',at('d3',-.12)),('l4',at('g11',-.06)),('m1',at('n30',-.25)),('m2',at('m2',-.06)),('m3',at('p1',-.07)),('m4',at('p1',1.13)),('m5',at('n31',.62))]
END_=120.
class Kahani(Film):
    cuts=[(n,round(SHOTS[i+1][1] if i+1<len(SHOTS) else END_,3)) for i,(n,_) in enumerate(SHOTS)];END=END_
    def people(s):
        s.bx=[baksa(a,b) for a,b in(('#d9a566','#f3e3c0'),('#cf9450','#3f9fe0'),('#e0b47c','#57b53a'),('#c98a4a','#ffc21a'))];s.lal=baksa('#e5383b','#ffe45c')
        s.khat=parcha();s.crow=kawwa();s.nest=ghonsla();s.wheel=jhoola();s.cab=[dibbi(q) for q in('#ff8a1c','#3f9fe0','#57b53a','#ff5d8f','#8e5fc0')];s.leg=tangen(3.6);s.seat=takht();s.gub=gubbare();s.moon=chaand();s.fan=pankha();s.stool=stool();s.ball=gend(.13);s.toy=[dibba(.24,.24,.24,q,'#ffffff') for q in('#e5383b','#3f9fe0','#57b53a')];s.basket=Thing();s.basket.lathe(0,0,0,[(.24,0),(.33,.42),(.36,.42),(.34,.38)],'#3f9fe0','wood',24)
        kid=dict(top='school',top_col='#ffffff',trim='#e5383b')
        return dict(golu=Toon('golu',size=.88),chotu=Toon('chotu',size=.62),
            maa=Toon('maa',hair='juda',hair_col='#7a3f1c',top='saree',top_col='#1f8a7a',inner='#d1335b',trim='#ffcf3a',lash=True,acc=('bindi','choodi')),
            dadi=Toon('dadi',size=.92,hair='juda',hair_col='#cbc5df',age='boodha',top='saree',top_col='#8e5fc0',inner='#ffd9a0',trim='#ffe9f4',bottom_col='#7a4bb0',glasses='#7a3f1c',lash=True,acc=('choodi',)),
            papa=Toon('papa',size=1.04,hair='side',hair_col='#2a1a3e',top='shirt',top_col='#4a90d9',pattern='check',pat_col='#2f6cb0',bottom='suit',bottom_col='#4a4668',mooch='badi',wide=1.08),
            sir=Toon('sir',hair='ganja',hair_col='#8d86a0',top='sweater',top_col='#c8503c',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='chhoti',glasses='#33304a',shoe='#4a4668'),
            pinky=Toon('pinky',size=.88,hair='choti',bottom='skirt',bottom_col='#2c3a86',lash=True,**kid),raju=Toon('raju',size=.88,hair='spiky',hair_col='#7a3a14',bottom='shorts',bottom_col='#2c3a86',**kid),
            chacha=Toon('chacha',hair='chhote',hair_col='#2a1a3e',top='kurta',top_col='#f3e3c0',bottom='pyjama',bottom_col='#ffffff',mooch='chhoti',wide=1.15,hat='topi'),
            bhai=Toon('bhai',size=.96,hair='curly',hair_col='#3a1f14',top='jersey',top_col='#57b53a',trim='#ffffff',bottom='shorts',bottom_col='#33304a'))
    # ---- keyed camera
    def view(s,keys,t):
        i=max([j for j,k in enumerate(keys) if t>=k[0]-1e-6] or [0]);A=lambda k,u:(np.array(k[1][0],float)+(np.array(k[1][1],float)-np.array(k[1][0],float))*min(.20,.060*u),np.array(k[1][1],float),k[1][2],k[1][3]);a=A(keys[i],t-keys[i][0])
        if i==0:return a,0.,0.,0.
        u=(t-keys[i][0])/SWING
        if u>=1:return a,0.,0.,0.
        o=A(keys[i-1],keys[i][0]-keys[i-1][0]);k=float(E3(u));m=tuple(x+(y-x)*k for x,y in zip(o,a));d0,d1=o[1]-o[0],a[1]-a[0];tr=abs((math.atan2(d1[0],d1[1])-math.atan2(d0[0],d0[1])+PI)%(2*PI)-PI);return m,math.sin(PI*u),tr*1.1+abs(a[0][0]-o[0][0])*.15,np.linalg.norm(d0)/np.linalg.norm(d1)-1
    def go(s,t,W,H,place,light,keys,actors,props=(),shake_=0.,**k):
        cm,mv,w,z=s.view(keys,t);cm=(cm[0]+shake(max(t-.0,0),shake_) if shake_ else cm[0],*cm[1:])
        im=s.scene(place,cm,light,actors,props=[p for p in props if p is not None],W=W,H=H,**k)
        if mv>.02:
            if w>.05:im=FXM.lineblur(im,0.,W*min(.08,.05*w+.01)*mv)
            if abs(z)>.12:im=FXM.zoomblur(im,W*.5,H*.45,min(.09,abs(z)*.07)*mv)
        return im
    # ---- the tower. base = top of the head, n boxes, last one lands at time td
    def tower(s,base,n,t=9.,td=None,lean=0.,red=1,sway=.02,ph=0.,wob=6.,start=0):
        o=[];b=np.array(base,float);H=max(n*BH,.1);hit=0. if td is None or t<td else .06*math.exp(-9*(t-td))*math.cos(30*(t-td))
        for i in range(start,n):
            h=i*BH;q=h/max(H,1.5);x=lean*q*q*H*.5+sway*h*.35*S(t*wob*.4+ph+q*2.);a=-lean*q*1.0;z=h*math.cos(min(abs(lean)*q*.55,1.2))*(1-hit);j=((i*7919)%13-6)/6.
            if td is not None and i==n-1 and t<td:
                f=(td-t)
                if f>.42:continue
                z+=26*f*f+3*f;a+=f*3
            o.append((s.lal if i==red else s.bx[(i*5+i//3)%4]).at(b+[x+.02*j*(i>0),-.015*j,z],Ry(-a) @ Rz(.16*j)))
        return o
    TOP=1.475
    def hitpose(s,t,td,q,k=.22):
        h=t-td
        if h<0:return q
        q=dict(q);q['squash']=q.get('squash',1.)*(1-k*math.exp(-8*h)*math.cos(24*h));return q
    def drop(s,t,td):return s.TOP-(0 if t<td else .30*math.exp(-8*(t-td))*math.cos(24*(t-td)))
    # ================================================================= hook
    def a1(s,t,T,W,H):
        q={**khada(t),'side':.05*S(t*5),'head':(.08*S(t*4),0,.04*S(t*5)),'hL':dict(p=(-.36,.05,1.02+.03*S(t*6)),hand='open',dir=(-1,0,.4)),'hR':dict(p=(.36,.05,1.02-.03*S(t*6)),hand='open',dir=(1,0,.4))}
        return s.go(t,W,H,'sadak','din',[(0,c(O,14,1.75,1.05,1.30,50,.04)),(.75,c(O,-24,5.2,.5,2.6,62,-.08)),(1.65,c(O,10,3.0,5.6,1.8,60,.05))],[('golu',q,face('dara',sweat=.2+t*.25,look=(.3*S(t*3),-.8)),O,PI),('chacha',{**chaunk(t),'head':(0,.35,0)},face('hairan',look=(0,-1)),(-2.3,1.9),PI-.6),('pinky',{**khada(t),'head':(0,.4,0)},face('hairan',mouth='o',look=(0,-1)),(2.1,1.6),PI+.6)],s.tower((0,0,s.TOP),11,t,sway=.05))
    def a2(s,t,T,W,H):
        td=2.05;q=s.hitpose(t,td,{**khada(t),'hR':dict(p=(.40,.10,1.16+.03*S(t*7)),hand='open',dir=(.4,.1,1),z='top')} if t<td else khada(t))
        f=face('ghamand',mouth='smirk') if t<td-.35 else face('normal',look=(0,-1),mouth='o') if t<td else face('dard',eyes='squeeze',mouth='wavy') if t<td+.4 else face('dukhi',look=(0,-1))
        return FX.pop(s.go(t,W,H,'sadak','din',[(0,c(O,-28,2.5,1.3,1.15,50,-.03)),(.95,c(O,18,1.75,1.2,1.32,48,.04)),(td-.30,c(O,-8,3.1,.75,1.45,56,-.05))],[('golu',q,f,O,PI+.1)],s.tower((0,0,s.drop(t,td)),1,t,td,red=-1)+([dhool(dust((0,0,0),t-td,14,.22))] if t>td else []),shake_=.10 if t>td else 0),*s.px((0,0,1.6)),t-td,420)
    def a3(s,t,T,W,H):
        w=S(t*9);q={**khada(t),'lean':.10*S(t*4.5),'side':.10*w,'head':(.1*w,0,.10*w),'hL':dict(p=(-.27,.12,1.42),hand='flat',dir=(.4,.1,1),z='top'),'hR':dict(p=(.27,.12,1.42),hand='flat',dir=(-.4,.1,1),z='top')}
        r=1.5;return s.go(t,W,H,'sadak','din',[(0,c(O,30,2.7,1.0,1.35,52,.05)),(1.0,c(O,-32,2.3,1.35,1.4,50,-.06)),(2.15,c((.35,0),4,3.4,.8,1.35,54,0))],[('golu',q,face('dard',eyes='squeeze',mouth='grit',laal=.5),(.08*w*.3,0),PI),*([('raju',{**kheench(t),'lean':-.25+.08*S(t*8)},face('dard',mouth='grit'),(1.05,.05),muh((1.05,.05),(0,0),.85))] if t>1.9 else [])],[s.bx[0].at((.10*w*1.2,.0,s.TOP-.01),Ry(.10*w)@Rz(.2*w))])
    # ================================================================= Monday
    def kachra(s,k=1.):return [s.ball.at((-.75,-.55,.13)),s.toy[0].at((1.05,-.35,0),Rz(.5)),s.toy[1].at((.95,.45,0),Rz(1.1)),s.toy[2].at((-.35,.65,0),Rz(.2))]
    def b1(s,t,T,W,H):
        x=-1.0+.45*E3(t/1.1);return s.go(t,W,H,'kamra','ghar_din',[(0,((2.4,-3.4,1.7),(.1,.1,.8),60,.05)),(.95,((1.4,-2.7,1.2),(-.2,-.1,.95),54,-.03))],[('golu',{**zameen(t),**{'hR':dict(p=(.12,.36,.62),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('phone')),'hL':dict(p=(-.12,.36,.60),hand='hold',dir=(.3,.3,1),z='top')},'head':(0,-.15,0)},face('khush',eyes='dot',look=(0,.8)),(.35,-.35),PI-.1),('maa',{**(chal(t*.95) if t<1.1 else kamar(t))},face('gussa'),(x-.15,.75),PI-.5+.35)],s.kachra())
    def b2(s,t,T,W,H):
        m=s.mouth(s.now,'m1');p=(-.70,.75);return s.go(t,W,H,'kamra','ghar_din',[(0,c(p,20,2.2,1.2,1.32,50,.05)),(.72,c(p,-6,1.75,1.15,1.35,48,-.05))],[('maa',{**ishara((.5,.7,-.3),'L',t),'lean':.08+.05*m,'head':(-.1,-.05,.07*m)},face('gussa',mouth='shout' if m>.10 else 'frown',k=.3+.6*m),p,PI+.15)],s.kachra(),main='maa')
    def b3(s,t,T,W,H):
        m=s.mouth(s.now,'g1');q={**zameen(t),'head':(0,.05,.08*m),'hR':dict(p=(.38,.20,.88+.04*S(t*9)),hand='open',dir=(.3,.2,1),z='top'),'hL':dict(p=(-.12,.36,.58),hand='hold',dir=(.3,.3,1),z='top',over=cheez('phone'))}
        return s.go(t,W,H,'kamra','ghar_din',[(0,c((.35,-.35),-22,2.0,1.0,.80,50,-.04)),(.55,c((.35,-.35),12,1.55,.9,.84,48,.05))],[('golu',q,face('ghamand',mouth='talk' if m>.08 else 'smirk',k=m),(.35,-.35),PI)],s.kachra())
    def b4(s,t,T,W,H):
        td=.42;q=s.hitpose(t,td,{**khada(t),'hR':dict(p=(.14,.34,.95),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('phone'))});f=face('khush',eyes='dot',look=(0,.8)) if t<td else face('dard',eyes='spiral',mouth='wavy')
        return FX.pop(s.go(t,W,H,'kamra','ghar_din',[(0,c((.3,-.2),6,3.0,1.0,1.30,54,0)),(td+.02,c((.3,-.2),-16,2.1,.8,1.45,52,-.08))],[('golu',q,f,(.3,-.2),PI)],s.kachra()+s.tower((.3,-.2,s.drop(t,td)),1,t,td)+([dhool(dust((.3,-.2,0),t-td,14,.2))] if t>td else []),shake_=.12 if t>td else 0),*s.px((.3,-.2,1.6)),t-td,460,2)
    def b5(s,t,T,W,H):
        m=s.mouth(s.now,'g2');q={**khada(t),'head':(.12*S(t*6),.12,0),'hL':dict(p=(-.34,.18,1.05),hand='open',dir=(-.4,.2,1),z='top'),'hR':dict(p=(.34,.18,1.05),hand='open',dir=(.4,.2,1),z='top')};return s.go(t,W,H,'kamra','ghar_din',[(0,c((.3,-.2),14,1.65,.95,1.42,50,.06))],[('golu',q,face('hairan',look=(0,-1),mouth='talk' if m>.08 else 'o',k=max(m,.3)),(.3,-.2),PI)],s.tower((.3,-.2,s.TOP),1,t))
    def b6(s,t,T,W,H):
        p=(.3,-.2)
        if t<.95:w=S(t*20);q={**khada(t),'lean':.12*w,'hL':dict(p=(-.27,.10,1.42),hand='flat',dir=(.4,.1,1),z='top'),'hR':dict(p=(.27,.10,1.42),hand='flat',dir=(-.4,.1,1),z='top')};f=face('dard',eyes='squeeze',mouth='grit',laal=.6);hd=PI;b=(.3,-.2,s.TOP)
        elif t<1.75:w=S(t*26);q={**naach(t*1.6),'side':.16*w};f=face('dard',eyes='spiral',mouth='wavy');hd=PI;b=(.3+.10*w,-.2,s.TOP-.02)
        else:q={**kamar(t),'head':(0,.03,0)};f=face('bore');hd=PI;b=(.3,-.2,s.TOP)
        return s.go(t,W,H,'kamra','ghar_din',[(0,c(p,-26,2.4,1.0,1.35,52,-.05)),(.93,c(p,26,2.7,1.5,1.3,54,.07)),(1.73,c(p,0,1.9,1.15,1.40,50,0))],[('golu',q,f,p,hd)],s.tower(b,1,t))
    # ================================================================= grandma and the letter
    DG=(-.45,-.1);DD=(.75,.05)
    def kag(s,p=(.02,.34,.98),kk=None):return dict(p=p,hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz'))
    def d1(s,t,T,W,H):
        x=2.1-1.35*E3(t/1.9);mv=t<1.9;q={**(chal(t*.75,.7) if mv else khada(t)),'lean':.14,'hR':s.kag((.10,.36,1.0))};return s.go(t,W,H,'ghar','ghar_din',[(0,((-1.6,-3.3,1.5),(.7,.1,1.05),56,-.04)),(1.05,((1.9,-2.6,1.1),(.55,0,1.05),54,.05)),(2.0,c((.70,.05),-10,1.9,1.05,1.20,50,0))],[('dadi',q,face('khush',eyes='dot',look=(-.5,0),blink=blink(t+1.6)),(x,.05),PI-.75),('golu',{**khada(t),'head':(-.45,0,0),'hL':dict(p=(-.12,.34,.95),hand='hold',dir=(.3,.3,1),z='top',over=cheez('phone'))},face('bore',look=(0,.6)),s.DG,PI+.35)],s.tower((*s.DG,s.TOP),1,t))
    def d2(s,t,T,W,H):
        m=s.mouth(s.now,'d1');p=s.DD;return s.go(t,W,H,'ghar','ghar_din',[(0,c(p,-24,2.0,1.1,1.24,50,-.03)),(.80,c(p,-4,1.8,1.05,1.24,48,.03))],[('dadi',{**khada(t),'lean':.10,'head':(.10,0,.05*m),'hR':s.kag((.16,.40,.98+.02*S(t*3))),'hL':dict(p=(-.14,.38,.92),hand='flat',dir=(.4,.3,.6),z='top')},face('pyaar',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,look=(-.4,.1)),p,PI-.30)],main='dadi')
    def d3(s,t,T,W,H):
        m=s.mouth(s.now,'g3');p=s.DG;return s.go(t,W,H,'ghar','ghar_din',[(0,((1.55,-1.7,1.35),(-.2,0,1.22),52,.05)),(.58,c(p,10,1.75,1.05,1.42,50,-.05))],[('golu',{**khada(t),'head':(-.10,-.05,.05*m),'hR':dict(p=(.40,.16,1.08+.04*S(t*10)),hand='open',dir=(.3,.2,1),z='top'),'hL':dict(p=(-.12,.34,.92),hand='hold',dir=(.3,.3,1),z='top',over=cheez('phone'))},face('bore',mouth='talk' if m>.08 else 'flat',k=m,look=(0,.7)),p,PI+.12),('dadi',{**khada(t),'lean':.10,'hR':s.kag((.10,.38,.96))},face('normal',look=(-.6,0)),s.DD,PI-.75)],s.tower((*p,s.TOP),1,t))
    def d4(s,t,T,W,H):
        td=.42;p=s.DG;q=s.hitpose(t,td,khada(t));f=face('bore',look=(0,.6)) if t<td else face('dard',eyes='squeeze',mouth='grit') if t<1.1 else face('hairan',look=(0,-1),mouth='o');d=E3((t-.6)/.5)
        return s.go(t,W,H,'ghar','ghar_din',[(0,c(p,8,3.1,1.1,1.45,56,0)),(td,c(p,-20,2.2,.8,1.65,54,-.07)),(1.42,c(p,8,1.45,1.75,1.98,46,.04))],[('golu',q,f,p,PI),('dadi',{**khada(t),'lean':.12+.05*d,'head':(.0,-.25*d,0),'hR':s.kag((.08,.32,.90-.10*d))},face('dukhi',look=(-.4,.5)),(1.05,.15),PI-.4)],s.tower((*p,s.drop(t,td)),2,t,td),shake_=.10 if td<t<1.2 else 0)
    # ================================================================= school
    KG=(-.34,.30);KT=1.255
    def klass(s,t,gq,gf,rq=None,rf=None):return [('golu',{**baitha(t,mez=.62),**gq},gf,s.KG,PI),('raju',{**baitha(t+1,mez=.62),**(rq or {})},rf or face('normal',blink=blink(t+1)),(.40,.30),PI),('pinky',baitha(t+2,mez=.62),face('khush',eyes='dot',look=(.5,0)),(-2.16,.30),PI)]
    def e1(s,t,T,W,H):return s.go(t,W,H,'kaksha','ghar_din',[(0,((-3.2,-3.3,2.1),(.2,1.4,1.2),62,-.05)),(.85,((1.6,-2.5,1.35),(-.35,.6,1.35),54,.04))],s.klass(t,{},face('normal',look=(.5,-.3)))+[('sir',{**chal(t*.8,.5),'head':(-.3,0,0)},face('bore'),(-2.3+.7*t,2.4),PI/2+PI+.5)],s.tower((*s.KG,s.KT),2,t))
    def e2(s,t,T,W,H):
        m=s.mouth(s.now,'t1');p=(-1.1,2.4);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,22,2.0,1.2,1.32,50,.06)),(.50,c(p,-4,1.65,1.12,1.33,46,-.05))],[('sir',{**ishara((.4,.8,0),'R',t),'lean':.08,'head':(0,-.03,.05*m)},face('gussa',mouth='talk' if m>.08 else 'frown',k=m),p,PI-.12)],main='sir')
    def e3(s,t,T,W,H):
        m=s.mouth(s.now,'g4');return s.go(t,W,H,'kaksha','ghar_din',[(0,((.7,-1.7,1.2),(-.20,.3,1.28),50,.04)),(.62,c(s.KG,-14,1.70,1.0,1.14,50,-.05))],s.klass(t,{'head':(0,.04,.08*m),'hR':dict(p=(.38,.16,.98+.03*S(t*8)),hand='open',dir=(.3,.2,1),z='top')},face('ghamand',look=(.4*S(t*3),0),mouth='talk' if m>.08 else 'grin',k=m,sweat=.2+t*.2),{'head':(.4,0,0)},face('bore',look=(-.5,0))),s.tower((*s.KG,s.KT),2,t))
    def sitdrop(s,t,td):return s.KT-(0 if t<td else .22*math.exp(-8*(t-td))*math.cos(24*(t-td)))
    def e4(s,t,T,W,H):
        td=.28;return s.go(t,W,H,'kaksha','ghar_din',[(0,c(s.KG,10,2.6,.95,1.50,58,-.06))],s.klass(t,s.hitpose(t,td,{},.16),face('dard',eyes='squeeze',mouth='grit') if t>td else face('ghamand'),{'head':(.5,.1,0)},face('hairan',look=(-.5,-.5))),s.tower((*s.KG,s.sitdrop(t,td)),3,t,td),shake_=.10 if t>td else 0)
    def e5(s,t,T,W,H):
        m=s.mouth(s.now,'r1');p=(.40,.30);return s.go(t,W,H,'kaksha','ghar_din',[(0,((-.55,-1.55,1.15),(.30,.3,1.10),50,-.04)),(.78,c(p,14,1.5,1.0,1.10,48,.05))],s.klass(t,{'head':(-.4,0,0)},face('bore',look=(.6,0)),{'head':(.35,0,.06*m),'hR':dict(p=(.34,.26,.98),hand='flat',dir=(.3,.4,.5),z='top')},face('gussa',mouth='talk' if m>.08 else 'frown',k=m,look=(-.4,0))),s.tower((*s.KG,s.KT),3,t))
    def e6(s,t,T,W,H):
        m=s.mouth(s.now,'g5');return s.go(t,W,H,'kaksha','ghar_din',[(0,c(s.KG,24,1.7,1.0,1.14,50,.05))],s.klass(t,{'head':(-.2,.04,.08*m)},face('ghamand',mouth='talk' if m>.08 else 'smirk',k=m,look=(.5,0)),{'head':(.5,0,0)},face('gussa',look=(-.5,0))),s.tower((*s.KG,s.KT),3,t))
    def e7(s,t,T,W,H):
        td=.30;hs=lambda ph:{'side':.10*S(t*11+ph),'head':(0,.18,.10*S(t*9+ph))};A=s.klass(t,s.hitpose(t,td,{},.16),face('dard',eyes='spiral',mouth='wavy') if t<1.3 else face('sharm',mouth='wavy'),hs(0),face('hasna'));A[2]=('pinky',{**baitha(t+2,mez=.62),**hs(1)},face('hasna'),(-2.16,.30),PI)
        return s.go(t,W,H,'kaksha','ghar_din',[(0,c(s.KG,-10,2.6,.9,1.55,60,.05)),(.92,((.6,-3.3,1.5),(-.55,.5,1.35),58,-.04)),(1.62,((.95,-1.6,1.1),(.25,.3,1.20),50,.06))],A+[('sir',{**khada(t),'head':(0,.1,0)},face('hairan'),(1.0,2.4),PI)],s.tower((*s.KG,s.sitdrop(t,td)),4,t,td),shake_=.10 if td<t<.9 else 0)
    # ================================================================= it grows
    def f0(s,t,T,W,H):
        D=[at('nk',a)-s.t0 for a in(1.05,1.55,2.05)];n=4+sum(t>=d-.42 for d in D);last=[d for d in D if t>=d-.42];td=last[-1] if last else None;p=(.2,-.2);q=s.hitpose(t,td,kamar(t),.14) if td and t>td else kamar(t)
        K=[(0,c(p,20,3.3,.9,1.8,60,.04)),(D[0]-.1,c(p,-28,3.0,.6,2.0,62,-.08)),(D[1]-.1,c(p,24,2.8,.6,2.1,62,.08)),(D[2]-.1,c(p,0,3.2,.5,2.0,64,-.03))]
        return s.go(t,W,H,'maidan','din',K,[('golu',q,face('ghamand') if td is None or t<td-.1 else face('dard',eyes='squeeze',mouth='grit'),p,PI)],s.tower((*p,s.drop(t,td) if td else s.TOP),n,t,td,sway=.03),shake_=.08 if td and t>td else 0)
    def f1(s,t,T,W,H):
        p=(.3,-.1);k=.10*S(t*5);return s.go(t,W,H,'kamra','ghar_din',[(0,((2.2,-3.2,.5),(.3,0,1.6),62,.06)),(1.15,((-1.2,-2.3,.45),(.3,-.1,1.55),60,-.08)),(1.95,c(p,6,1.6,.95,1.05,50,0))],[('golu',{**baitha(t,z=.20),'lean':.0,'head':(0,-.1,k*.4),'hL':dict(p=(-.30,.20,.60),hand='flat'),'hR':dict(p=(.30,.20,.60),hand='flat')},face('thaka',mouth='wavy',sweat=.3+t*.2,bags=1),p,PI),('maa',{**khada(t),'head':(0,.3,0),'hR':dict(p=(.16,.24,1.18),hand='flat',dir=(-.6,.1,1),z='top')},face('hairan',look=(.3,-.8)),(-1.0,.7),PI-.4)],s.tower((*p,1.145),8,t,sway=.0)+[s.bx[i%3].at((.3+math.cos(i*2.1)*.55,-.1+.25*math.sin(i*2.1),2.60),Rz(i)) for i in range(4)])
    def f2(s,t,T,W,H):
        p=(.1,-.2);A=t<1.05;q={**khada(t),'side':.07*S(t*1.8),'head':(.05,-.30,.12*S(t*1.8)),'lean':.08} if A else {**khada(t),'hR':dict(p=(.25,.22,1.18+.05*S(t*14)),hand='hold',dir=(-.4,.2,1),z='top',over=cheez('bottle')),'hL':dict(p=(-.30,.1,1.0),hand='open',dir=(-.4,0,1))}
        return s.go(t,W,H,'maidan','raat' if A else 'din',[(0,c(p,18,2.7,1.0,1.40,54,.05)),(1.05,c(p,-16,2.6,.8,1.55,56,-.06)),(1.75,c(p,8,4.6,.5,2.4,62,.04))],[('golu',q,face('neend',mouth='o',k=.4) if A else face('dukhi',look=(0,-1),mouth='wavy'),p,PI)],s.tower((*p,s.TOP-.02),12,t,sway=.05,wob=4)+([dhool([((p[0]+.45*math.cos(i*1.9+t),p[1]-.2+.2*math.sin(i*2.3),.75+.55*((i*.37+t*.4)%1)),.05+.03*(i%3)) for i in range(12)],'#dff6ff')] if not A else []))
    def log(s,t,up=.4):
        return [('chacha',{**khada(t),'head':(-.1,up,0),'hL':dict(p=(-.12,.24,1.18),hand='flat',dir=(.6,.1,1),z='top')},face('hairan',look=(.2,-1)),(-1.75,1.25),PI-.6),('pinky',{**ishara((-.2,.4,1),'R',t),'head':(0,up,0)},face('hairan',mouth='o',look=(0,-1)),(1.75,1.1),PI+.6),('bhai',{**khada(t+1),'head':(.1,up,0),'hR':dict(p=(.20,.34,1.15),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('phone'))},face('hasna',eyes='wide'),(2.7,1.7),PI+.7),('raju',{**chaunk(t),'head':(0,up,0)},face('hairan',look=(0,-1)),(-2.75,1.8),PI-.7)]
    def h1(s,t,T,W,H):
        x=-.5+.42*t;return s.go(t,W,H,'sadak','din',[(0,((-3.8,-4.6,1.0),(-.3,.4,2.0),62,-.06)),(1.10,((2.9,-3.2,3.6),(.2,.6,1.4),58,.07))],[('golu',{**chal(t*.7,.7),'side':.05*S(t*4)},face('sharm',mouth='wavy',look=(.4*S(t*4),.3)),(x,0),PI+.6)]+s.log(t),s.tower((x,0,s.TOP),16,t,sway=.06))
    def h2(s,t,T,W,H):
        m=s.mouth(s.now,'c1');p=(-1.75,1.25);return s.go(t,W,H,'sadak','din',[(0,c(p,16,1.9,1.15,1.40,50,.05)),(.85,c(p,-12,1.6,.95,1.38,48,-.06))],[('chacha',{**khada(t),'head':(-.1,.12,.06*m),'hL':dict(p=(-.40,.2,1.05+.04*S(t*7)),hand='open',dir=(-.4,.2,1),z='top'),'hR':dict(p=(.40,.2,1.02),hand='open',dir=(.4,.2,1),z='top')},face('hasna',eyes='happy',mouth='talk' if m>.08 else 'grin',k=m),p,PI-.1),('raju',khada(t),face('hasna'),(-2.85,1.9),PI-.6)],main='chacha')
    def h3(s,t,T,W,H):
        z=lerp(1.0,14.5,E3(t/2.2));return s.go(0,W,H,'sadak','din',[(0,((1.7+1.0*t,-6.2,z),(0,.2,z+lerp(1.4,.2,t/T)),58,.07*S(t*1.6)))],[('golu',{**khada(t),'side':.03*S(t*4)},face('thaka'),O,PI)]+s.log(t),s.tower((0,0,s.TOP),46,t,sway=.018)+[badli([((-1.6+.25*t+i*.62,-.8-.2*(i%2),13.4+.22*S(i*2.2)),.55+.14*(i%3)) for i in range(5)]+[((1.5-.2*t+i*.6,.9,10.6+.2*S(i*3.)),.5+.12*(i%2)) for i in range(5)])])
    def h4(s,t,T,W,H):
        zt=1.475+46*BH;b=S(t*8)*(t>.9);return s.go(t,W,H,'sadak','din',[(0,((.6,-3.3,zt+1.4),(0,0,zt+.1),52,-.05)),(.95,((-.7,-1.75,zt+.45),(.05,0,zt+.35),50,.06))],[],s.tower((0,0,s.TOP),46,0.,sway=0.,start=34)+[s.nest.at((0,0,zt)),s.crow.at((.02,-.02,zt+.10+.03*abs(b)),Rz(-.35+.25*S(t*3))@Ry(.12*b))]+[badli([((-2.2+i*.7,.9,zt-1.2+.2*S(i*2.)),.55) for i in range(8)])])
    # ================================================================= the wind
    def hawa(s,im,t,k=1.):
        for i in range(3):im=FX.streaks(im,960+300*S(i*2.+t),220+300*i,1,.06*S(t*3+i),8,int(t*15)+i*7,(200,620),240,a=.45*k,w=5)
        return im
    def patte(s,t):return [tukde([((-4+((i*.93+t*(4.5+i%3))%8),-1.2+.33*(i%7),.5+.36*(i%8)+.2*S(t*5+i)),(.12,.07,.02),(i+t*7,t*5,i)) for i in range(16)],('#7bc950','#ffb52e','#d9772f'))]
    def i1(s,t,T,W,H):
        k=E3(t/1.4);return s.hawa(s.go(t,W,H,'sadak','badal',[(0,((-2.6,-4.4,.6),(.1,.1,2.3),62,.05)),(.95,((2.2,-3.2,.6),(.1,0,2.0),62,-.09))],[('golu',{**khada(t),'side':.12*k,'hL':dict(p=(-.42,.1,1.1+.05*S(t*9)),hand='open',dir=(-1,0,.4)),'hR':dict(p=(.42,.1,1.1-.05*S(t*9)),hand='open',dir=(1,0,.4)),'string':2*k},face('dara',look=(-.6,-.4),sweat=.3),O,PI)],s.tower((.03,0,s.TOP),20,t,lean=.28*k,sway=.07,wob=8)+s.patte(t)),t,k)
    def i2(s,t,T,W,H):
        m=s.mouth(s.now,'g6');return s.hawa(s.go(t,W,H,'sadak','badal',[(0,c(O,-18,1.9,.8,1.32,52,-.09)),(.42,c(O,18,1.7,.9,1.34,52,.09)),(.84,c(O,0,1.45,1.0,1.30,50,-.04))],[('golu',{**khada(t),'side':.14*S(t*7),'head':(.1*S(t*8),0,.1*S(t*7)),'hL':dict(p=(-.40,.16,1.12+.08*S(t*14)),hand='open',dir=(-.6,0,1),z='top'),'hR':dict(p=(.40,.16,1.12-.08*S(t*14)),hand='open',dir=(.6,0,1),z='top')},face('hairan',mouth='shout',k=.35+.65*m,pupil=.7,sweat=.2+t*.4),O,PI)],s.tower((.02,0,s.TOP),20,t,lean=.35,sway=.07,wob=8)),t,.8)
    G3=(-1.5,0);D3=(1.75,.3)
    def i3(s,t,T,W,H):
        k=.35+.40*E3(t/1.4);return s.hawa(s.go(t,W,H,'sadak','badal',[(0,((.2,-7.4,1.0),(.2,0,3.1),64,.05)),(.80,((-3.6,-4.0,.45),(.1,.1,2.8),66,-.10))],[('golu',{**khada(t),'side':.16,'lean':-.05,'hL':dict(p=(-.45,.05,1.2),hand='open',dir=(-1,0,.5)),'hR':dict(p=(.45,.05,1.0),hand='open',dir=(1,0,.5))},face('dara',look=(.6,-.5)),s.G3,PI-.2),('dadi',{**khada(t),'lean':.1,'hR':s.kag((.10,.34,.95))},face('normal',look=(0,.5)),s.D3,PI+.2)],s.tower((s.G3[0]+.05,0,s.TOP),20,t,lean=k,sway=.05,wob=9)+s.patte(t)),t)
    def i4(s,t,T,W,H):
        p=s.D3;u=E3((t-.55)/.3);return s.hawa(s.go(t,W,H,'sadak','badal',[(0,c(p,-14,1.9,1.0,1.18,50,.05)),(.82,((1.75,.75,5.8),(1.75,.25,1.0),50,.12))],[('dadi',{**khada(t),'lean':.08*(1-u),'head':(0,.45*u,0),'hR':s.kag((.10,.34,.95-.05*u))},face('normal',look=(0,.6)) if u<.5 else face('hairan',look=(0,-1),mouth='o'),p,PI)],([] if t<.80 else [s.bx[i%4].at((1.2+.32*i*(-1)**i*.6,.25+.1*i,3.4+.36*i-1.0*(t-.8)),Rz(i)@Ry(.5)) for i in range(2)])+s.patte(t)),t,.7)
    def i5(s,t,T,W,H):
        return s.go(t,W,H,'sadak','badal',[(0,c(O,0,1.35,1.18,1.24,44,.03)),(.72,c(O,0,1.16,1.20,1.25,44,-.03))],[('golu',{**khada(t),'side':.03*S(t*12)},face('dara',look=(.8,0)) if t<.62 else face('gussa',look=(0,0),mouth='flat'),O,PI)],s.tower((0,0,s.TOP),6,t))
    def i6(s,t,T,W,H):
        m=s.mouth(s.now,'g7');r=max(t-1.02,0);x=3.9*r
        q={**khada(t),'hR':dict(p=(.26,.22,1.36),hand='fist',dir=(0,.1,1),z='top'),'head':(0,.08,.05*m),'lean':.06} if r==0 else bhaag(t*2.1);im=s.go(t,W,H,'sadak','din',[(0,c(O,-12,1.8,.75,1.32,52,-.06)),(.52,c(O,10,1.45,.9,1.30,50,.05)),(1.02,((1.9,-4.2,.8),(1.1,0,1.9),62,.06))],[('golu',q,face('gussa',mouth='shout' if m>.08 else 'grit',k=.3+.7*m),(x,0),PI if r==0 else PI*1.5-.5)],s.tower((x+.05*(r>0),0,s.TOP),16,t,lean=-.25*E3(r/.3),sway=.04,wob=9));return FX.speedlines(im,960,430,.5*math.exp(-3*t),int(t*15)) if r==0 else im
    # ================================================================= doing it now
    def ude(s,base,t,t0,box,dx=1.):
        """a finished job: its box shoots off"""
        u=t-t0
        if u<0:return [box.at(base)]
        return [box.at(np.array(base)+[dx*3.2*u,-.3*u,5.5*u-2.2*u*u],Ry(9*u*dx)@Rz(4*u))]
    def j1(s,t,T,W,H):
        t0=at('n20',.95)-s.t0;p=(-.2,-.1);w=S(t*16);thr=[]
        for i,(o,a) in enumerate(zip((s.ball,*s.toy),(.05,.2,.35,.5))):
            u=min(max((t-a)/.42,0),1);A0=np.array([(-.9,-.55,.13),(.55,-.6,.1),(.2,.6,0),(-.75,.6,0)][i]);B0=np.array((1.15,.1,.25+.06*i));q=A0+(B0-A0)*u;q[2]+=1.3*math.sin(PI*u);thr.append(o.at(q,Ry(u*7)))
        q={**khada(t),'lean':.12,'hL':dict(p=(-.30,.32,.95+.18*w),hand='open',dir=(-.2,.5,.6),z='top'),'hR':dict(p=(.30,.32,.95-.18*w),hand='open',dir=(.2,.5,.6),z='top')} if t<t0-.1 else khushi(t-t0)
        return FX.pop(s.go(t,W,H,'kamra','ghar_din',[(0,((2.2,-3.2,1.6),(.2,0,1.0),60,.07)),(.52,c((.3,0),-22,2.6,.9,1.35,56,-.07)),(t0-.05,c(p,8,2.9,.7,1.9,60,.05))],[('golu',q,face('gussa',mouth='grit',sweat=.3+t*.2) if t<t0-.1 else face('hasna'),p,PI)],[s.basket.at((1.15,.1,0))]+thr+s.tower((*p,s.TOP-.05),3,t)+s.ude((p[0],p[1],s.TOP-.05+3*BH),t,t0,s.bx[2],1.)),*s.px((*p,2.6)),t-t0,320)
    def j2(s,t,T,W,H):
        t0=at('n21',.95)-s.t0;k=E3((t-.2)/.35);kt=cheez('kitaab');A=s.klass(t,{'head':(-.45,0,0),'hL':dict(p=(-.42,.24,.96),hand='hold',dir=(-.2,.3,1),z='top',**({'over':kt} if t<.62 else {}))},face('khush',look=(.5,0)),{'head':(.45,0,0),'hR':dict(p=(.30,.26,.98),hand='hold',dir=(-.1,.3,1),z='top',**({'over':kt} if t>=.62 else {}))},face('hairan',look=(-.4,.3)) if t<.8 else face('hasna'))
        return FX.pop(s.go(t,W,H,'kaksha','ghar_din',[(0,((.05,-1.5,1.15),(.02,.3,1.08),50,-.05)),(.60,((.9,-2.4,1.2),(.0,.3,1.25),54,.06)),(t0-.05,c(s.KG,-10,2.7,.85,1.75,60,-.05))],A,s.tower((*s.KG,s.KT),2,t)+s.ude((*s.KG,s.KT+2*BH),t,t0,s.bx[1],-1.)),*s.px((*s.KG,2.1)),t-t0,320)
    def j3(s,t,T,W,H):
        t0=at('n22',.95)-s.t0;G=(-.55,2.2);D=(.75,2.3);return FX.pop(s.go(t,W,H,'kaksha','ghar_din',[(0,((-.2,-.4,1.3),(.1,2.2,1.2),52,.05)),(.55,c(D,-12,1.7,1.1,1.32,48,-.05)),(t0-.05,((.5,-.9,.9),(.0,2.2,1.60),58,.05))],[('golu',{**khada(t),'hL':dict(p=(-.30,.34,1.02),hand='hold',dir=(-.1,.3,1),z='top',over=cheez('kagaz')),'head':(-.35,0,0)},face('khush',look=(.4,0)),G,PI-.45+.9),('sir',{**khada(t),'hR':dict(p=(.32,.30,1.08),hand='thumb',dir=(.2,.2,.4),z='top',flip=1)} if t>.6 else {**khada(t),'head':(.3,-.1,0)},face('hairan') if t<.6 else face('hasna'),D,PI-.35)],s.tower((*G,s.TOP),2,t)+s.ude((*G,s.TOP+2*BH),t,t0,s.bx[3],-1.)),*s.px((*G,2.2)),t-t0,320)
    def j4(s,t,T,W,H):
        n0=16;L=[];p=(.0,0);b=1.475
        for i in range(n0):
            tb=.15+(n0-1-i)*.125
            if i==1 or t<tb or i==0 and t<tb:L.append((s.lal if i==1 else s.bx[(i*5+i//3)%4]).at((0,0,b+(i if i!=1 or t<.15+(n0-1)*.125 else 0)*BH)))
            else:u=t-tb;a=i*2.4;L.append(s.bx[(i*5+i//3)%4].at((math.cos(a)*4.5*u,math.sin(a)*2.0*u,b+i*BH+6*u-2.5*u*u),Ry(8*u)@Rz(5*u)))
        return s.go(t,W,H,'sadak','din',[(0,((-2.6,-5.0,.6),(0,0,3.6),66,-.07)),(.85,((3.0,-4.0,.6),(0,0,2.9),64,.08)),(1.70,((-.9,-2.9,.7),(0,0,1.7),56,-.03))],[('golu',{**khada(t),'hL':dict(p=(-.40,.05,1.35),hand='open',dir=(-.5,0,1)),'hR':dict(p=(.40,.05,1.35),hand='open',dir=(.5,0,1)),'head':(0,.25,0)},face('hasna',look=(0,-1)),O,PI)]+s.log(t)[:2],L)
    # ================================================================= the letter
    P1=(-.30,-.15);P2=(.85,.05)
    def baithi(s,t,**k):return {**baitha(t,z=.34),**k}
    def ek(s,p,t,z=None):return [s.lal.at((*p,z or s.TOP),Rz(.08))]
    def k1(s,t,T,W,H):return s.go(t,W,H,'ghar','ghar_shaam',[(0,c(s.P1,-12,3.0,1.2,1.35,54,0)),(1.05,c(s.P1,10,1.85,1.25,1.42,50,.04))],[('golu',{**khada(t),'head':(0,.10,.0),'hL':dict(p=(-.24,.10,.74),hand='rest'),'hR':dict(p=(.24,.10,.74),hand='rest')},face('soch',look=(0,-1),blink=blink(t+2)),s.P1,PI)],s.ek(s.P1,t))
    def k2(s,t,T,W,H):
        m=s.mouth(s.now,'g8');A=[('dadi',s.baithi(t,hR=dict(p=(.10,.36,.78),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz')),head=(.35,.05,0)),face('normal',look=(-.6,-.2)) if t<1.1 else face('hairan',look=(-.6,-.2),mouth='o'),s.P2,PI-.45),('golu',{**khada(t),'lean':.08,'head':(-.25,-.05,.04*m),'hL':dict(p=(-.30,.36,.98),hand='flat',dir=(-.2,.6,.4),z='top')},face('dukhi',eyes='dot',mouth='talk' if m>.08 else 'line',k=m,look=(.5,.2)),s.P1,PI+.35)]
        return s.go(t,W,H,'ghar','ghar_shaam',[(0,((-.9,-2.6,1.25),(.25,0,1.15),52,-.03)),(1.12,c(s.P1,14,1.65,1.1,1.36,48,.03))],A,[s.stool.at((*s.P2,0))]+s.ek(s.P1,t))
    def k3(s,t,T,W,H):return s.go(t,W,H,'ghar','ghar_shaam',[(0,((-.35,-3.6,1.40),(0,-1.4,1.28),48,-.06)),(.85,((.30,-2.75,1.55),(.12,-1.4,1.50),44,.04)),(1.65,((-.20,-2.60,1.05),(-.14,-1.4,.98),44,-.03))],[],[s.khat.at((0,-1.4,1.30),Rz(.05*S(t*1.5))@Rx(-.08)@Ry(.03*S(t*2)))])
    def k4(s,t,T,W,H):
        m=s.mouth(s.now,'g9');return s.go(t,W,H,'ghar','ghar_shaam',[(0,c(s.P1,-10,1.6,1.15,1.34,48,0))],[('golu',{**khada(t),'head':(0,-.10,.03*m),'hR':dict(p=(.10,.36,.90),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz')),'hL':dict(p=(-.14,.34,.86),hand='hold',dir=(.3,.3,1),z='top')},face('normal',look=(.3*S(t*2.4),.7),mouth='talk' if m>.08 else 'line',k=m,brow=(.05,-.15)),s.P1,PI)],s.ek(s.P1,t))
    def k4b(s,t,T,W,H):
        m=s.mouth(s.now,'g9');return s.go(t,W,H,'ghar','ghar_shaam',[(0,((.95,-2.4,1.15),(.30,0,1.12),50,.03))],[('golu',{**khada(t),'head':(0,-.12,.03*m),'hR':dict(p=(.10,.36,.90),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz')),'hL':dict(p=(-.14,.34,.86),hand='hold',dir=(.3,.3,1),z='top')},face('dukhi',look=(.2,.8),mouth='talk' if m>.08 else 'wavy',k=m),s.P1,PI+.2),('dadi',s.baithi(t,head=(.35,.08,0)),face('pyaar',eyes='dot',mouth='smile',look=(-.6,-.2),blink=blink(t+2.2)),s.P2,PI-.45)],[s.stool.at((*s.P2,0))]+s.ek(s.P1,t))
    def k5(s,t,T,W,H):
        return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.10,.98,.86),expo=1.12),[(0,((1.0,-2.7,1.45),(.2,-.1,.72),52,.03)),(1.05,((-.30,-3.30,2.10),(.22,-.40,.52),56,-.03))],[('chotu',{**zameen(t),'hR':dict(p=(.14,.42,.36+.02*S(t*14)),hand='hold',dir=(0,.3,1),z='top',over=cheez('kalam')),'hL':dict(p=(-.16,.40,.30),hand='flat'),'head':(.05*S(t*5),-.18,0)},face('khush',mouth='tongue',eyes='dot',look=(0,.8)),(-.1,-.35),PI),('dadi',{**s.baithi(t,z=.34),'lean':.18,'head':(.25,-.10,0)},face('hasna',eyes='happy'),(.75,.25),PI-.35)],[s.stool.at((.75,.25,0)),s.khat.at((-.08,-1.02,.05),Rx(-PI/2+.02),.36)])
    def k6(s,t,T,W,H):return s.go(t,W,H,'ghar','ghar_shaam',[(0,c(s.P1,8,1.5,1.1,1.28,46,0))],[('golu',{**khada(t),'hR':dict(p=(.12,.34,.80),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz'))},face('hairan',pupil=.8,mouth='o',k=.4,look=(.0,.2)),s.P1,PI)],s.ek(s.P1,t))
    def k7(s,t,T,W,H):
        m=s.mouth(s.now,'d2');return s.go(t,W,H,'ghar','ghar_shaam',[(0,c(s.P2,-14,1.9,1.0,1.06,48,0))],[('dadi',s.baithi(t,head=(.18,.02,.04*S(t*1.5))),face('pyaar',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,look=(-.5,-.1),brow=(.05,-.25),blink=blink(t+1.7)),s.P2,PI-.2)],[s.stool.at((*s.P2,0))],main='dadi')
    def k7b(s,t,T,W,H):
        m=s.mouth(s.now,'d2');return s.go(t,W,H,'ghar','ghar_shaam',[(0,((-.95,-2.35,1.1),(.2,-.05,1.12),50,-.02)),(.62,c(s.P1,6,1.4,1.1,1.28,46,0))],[('golu',{**khada(t),'head':(-.2,-.10,0),'hR':dict(p=(.12,.34,.80),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kagaz'))},face('rona',mouth='wavy',look=(.4,.2),t=t),s.P1,PI+.25),('dadi',s.baithi(t,head=(.35,.05,0)),face('pyaar',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,look=(-.6,-.2)),s.P2,PI-.45)],[s.stool.at((*s.P2,0))]+s.ek(s.P1,t))
    def k8(s,t,T,W,H):
        m=s.mouth(s.now,'g10');u=E3((t-1.15)/.3);return s.go(t,W,H,'ghar','ghar_shaam',[(0,c(s.P1,-10,1.7,1.0,1.36,50,-.05)),(1.05,((.35,-2.7,1.1),(.25,0,1.18),54,.05))],[('golu',{**khada(t),'head':(-.25,.05,.06*m),'lean':.05,'hR':dict(p=(.26,.16,1.36),hand='fist' if t<1.1 else 'open',dir=(0,.1,1),z='top'),'hL':dict(p=(-.36,.30,.95),hand='flat',dir=(-.4,.5,.3),z='top')},face('khush',eyes='dot',mouth='shout' if m>.10 else 'smile',k=.3+.7*m,look=(.4,0)),s.P1,PI+.25),('dadi',{**(s.baithi(t) if u<.5 else khushi(t*.6)),'head':(.3,.05,0)},face('hairan',look=(-.5,-.2),mouth='o') if u<.5 else face('hasna',eyes='happy'),s.P2,PI-.4)],[s.stool.at((*s.P2,0))]+s.ek(s.P1,t))
    def k9(s,t,T,W,H):
        t0=at('n28',1.30)-s.t0;u=t-t0;p=s.P1;sh=.02*S(t*40)*(t>t0-.5);b=(p[0]+sh,p[1],s.TOP);pr=[s.stool.at((*s.P2,0))]
        if u<0:pr.append(s.lal.at(b,Rz(.08+sh),1+.12*E3((t-t0+.5)/.5)))
        else:pr+=[tukde([(q,z*np.array([1.5,1.5,.5]),a) for q,z,a in fling(120,(b[0],b[1],b[2]+.2),u,3,(.4,2.4),(1.2,4.2),(.04,.085),g=3.2,drag=1.2)],('#ff5d8f','#ffc21a','#ff8a1c','#ffffff','#ff9fc0'))]
        im=s.go(t,W,H,'ghar',look('ghar_shaam',expo=1.02+.12*(u>0)),[(0,c(p,-14,2.2,1.2,1.55,52,-.04)),(.90,c(p,12,1.8,1.35,1.65,50,.05)),(t0+.02,((.2,-3.1,1.2),(.25,0,1.35),56,0))],[('golu',{**khada(t),'head':(0,.18,0)} if u<0 else {**khushi(u),'head':(0,.2,0)},face('hairan',look=(0,-1)) if u<0 else face('hasna'),p,PI),('dadi',{**taali(t),'head':(.1,.2,0)},face('hasna',eyes='happy'),s.P2,PI-.2)],pr);return FX.pop(im,*s.px((p[0],p[1],1.65)),u,560,2)
    # ================================================================= the fair
    WC=(1.9,4.6,3.75)
    def mela(s,t,a0=0.):
        a=t*.7+a0;x,y,z=s.WC;P=[s.wheel.at(s.WC,Ry(-a)),s.leg.at(s.WC)]
        for i in range(10):b=a+i*2*PI/10;P.append(s.cab[i%5].at((x+2.7*math.cos(b),y,z+2.7*math.sin(b)),Ry(.10*S(t*3+i))))
        return P+[s.gub.at((-2.7,.9+.0,.0),Rz(t*.3)),s.gub.at((5.0,1.4,.1))]
    def l1(s,t,T,W,H):
        x=-.4;return s.go(t,W,H,'maidan','shaam',[(0,((-3.6,-5.0,1.0),(1.0,3.0,3.0),64,-.06)),(1.10,((1.5,-3.0,.9),(-.1,.4,1.35),56,.05))],[('golu',{**khushi(t),'hL':dict(p=(-.36,.10,.95),hand='flat',dir=(-1,.2,.1))},face('hasna'),(x-.45,0),PI+.1),('dadi',{**khushi(t+.35),'head':(0,.08,.06*S(t*6))},face('hasna',eyes='happy'),(x+.55,.1),PI-.1),('raju',{**haath_hilao(t)},face('khush'),(-2.7,1.5),PI-.5),('pinky',khushi(t+.7),face('chamak'),(3.0,1.7),PI+.4)],s.mela(t))
    def seat_(s,t):return np.array([.9*S(t*.55),0.,7.4+1.0*S(t*.8+.6)])
    def sair(s,t,gf,df,keys,W,H,gq={},dq={},extra=[]):
        p=s.seat_(s.now-at('nj'));K=[(k[0],((k[1][0][0]+p[0],k[1][0][1],k[1][0][2]+p[2]),(k[1][1][0]+p[0],k[1][1][1],k[1][1][2]+p[2]),k[1][2],k[1][3])) for k in keys]
        return s.go(t,W,H,'maidan','shaam',K,[('golu',{**baitha(t,z=.32),**gq,'air':1},gf,(p[0]-.42,.0,p[2]),PI),('dadi',{**baitha(t+1,z=.32),**dq,'air':1},df,(p[0]+.42,.0,p[2]),PI)],[s.seat.at(p,Ry(.05*S(t*2)))]+extra)
    def l2(s,t,T,W,H):
        j=dict(p=(.26,.30,.98+.03*S(t*8)),hand='hold',dir=(-.2,.3,1),z='top',over=jalebi);return s.sair(t,face('hasna') if t<.8 else face('khush',eyes='happy',mouth='open',k=.6),face('hasna',eyes='happy'),[(0,((1.6,-3.6,.5),(0,0,1.0),58,.08)),(.62,c(O,-20,2.6,1.4,.98,54,-.07)),(1.45,((.75,-1.75,1.0),(.05,0,1.0),52,.06))],W,H,{'hL':dict(p=(-.34,.05,1.3),hand='open',dir=(-.4,0,1)),'hR':j,'head':(0,.1,.08*S(t*7))},{'hL':dict(p=(-.32,.05,1.30+.05*S(t*7)),hand='open',dir=(-.4,0,1)),'hR':dict(p=(.32,.05,1.30-.05*S(t*7)),hand='open',dir=(.4,0,1)),'head':(0,.12,.08*S(t*6))})
    def l3(s,t,T,W,H):
        m=s.mouth(s.now,'d3');return s.sair(t,face('khush',look=(.5,0)),face('pyaar',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,look=(-.5,0)),[(0,((.05,-1.95,1.1),(.32,0,1.08),50,.03))],W,H,{'head':(-.4,0,0)},{'head':(.4,0,.04*m)})
    def l4(s,t,T,W,H):
        m=s.mouth(s.now,'g11');h=E3((t-.85)/.35);return s.sair(t,face('hasna',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,look=(.5,0)) if h<.5 else face('khush'),face('hasna',eyes='happy'),[(0,((-.2,-1.6,1.05),(-.36,0,1.02),48,-.03)),(.78,((.0,-2.6,1.1),(0,0,1.0),54,0)),(1.42,((-1.5,-6.5,1.3),(0,0,.8),58,.03))],W,H,{'head':(-.4*(1-h),0,-.16*h),'side':.22*h},{'head':(.4*(1-h),0,.14*h),'side':-.16*h})
    # ================================================================= last joke
    MP=(.55,.0);MM=(-.70,.1)
    def ghar3(s,t,pp,pf,mp,mf):return [('papa',pp,pf,s.MP,PI-.12),('maa',mp,mf,s.MM,PI-.45+.9)]
    def pk(s):return [s.fan.at((-.05,.4,2.28),Rz(.4)@Ry(.24))]
    def paper(s):return dict(hR=dict(p=(.20,.36,1.0),hand='hold',dir=(-.1,.3,1),z='top',over=cheez('kagaz')),hL=dict(p=(-.16,.36,.98),hand='hold',dir=(.1,.3,1),z='top'))
    def m1(s,t,T,W,H):return s.go(t,W,H,'ghar','ghar_raat',[(0,((-.9,-2.6,1.0),(-.05,.4,2.15),54,.08)),(.85,((1.7,-3.2,1.35),(-.05,.1,1.25),58,-.04))],s.ghar3(t,{**khada(t),**s.paper(),'head':(0,-.12,0)},face('bore',look=(0,.7)),{**kamar(t),'head':(-.25,0,0)},face('ghamand',mouth='flat',look=(.5,0))),s.pk())
    def m2(s,t,T,W,H):
        m=s.mouth(s.now,'m2');return s.go(t,W,H,'ghar','ghar_raat',[(0,c(s.MM,16,1.8,1.15,1.34,48,.05)),(.80,((.4,-1.7,1.0),(-.45,.2,1.62),56,-.05))],[('maa',{**ishara((-.25,.3,1),'L',t),'head':(-.1,.0,.06*m)},face('gussa',mouth='talk' if m>.08 else 'frown',k=m,look=(.4,0)),s.MM,PI+.2)],s.pk())
    def m3(s,t,T,W,H):
        m=s.mouth(s.now,'p1');return s.go(t,W,H,'ghar','ghar_raat',[(0,c(s.MP,-14,1.8,1.2,1.42,48,-.04)),(.55,c(s.MP,8,1.5,1.15,1.44,46,.05))],[('papa',{**khada(t),**s.paper(),'head':(0,.02,.05*m)},face('ghamand',mouth='talk' if m>.08 else 'smirk',k=m,look=(-.3,0)),s.MP,PI)],main='papa')
    def m4(s,t,T,W,H):
        td=.62;pt=1.475*1.04/.88;b=pt-(0 if t<td else .30*math.exp(-8*(t-td))*math.cos(24*(t-td)));u=E3((t-.18)/.25);p=(.45,.0)
        return FX.pop(s.go(t,W,H,'ghar','ghar_raat',[(0,((.3,-3.0,1.2),(.25,0,1.25),56,0)),(td,((-.2,-2.5,.8),(.25,0,1.55),58,-.08))],[('papa',s.hitpose(t,td,{**khada(t),**s.paper()}),face('ghamand') if t<.2 else face('normal',look=(0,-1),mouth='o') if t<td else face('dard',eyes='spiral',mouth='wavy'),p,PI),('golu',{**khada(t),'head':(-.3,.15,0)},face('hairan',look=(.4,-.6),mouth='o') if t<td+.3 else face('hasna'),(-.62,-.25),PI+.4)],s.tower((*p,b),1,t,td,red=-1)+([dhool(dust((*p,0),t-td,14,.2))] if t>td else []),shake_=.12 if t>td else 0),*s.px((*p,1.8)),t-td,460,2)
    def m5(s,t,T,W,H):
        k=E3((t-.60)/1.5);n=int(6+80*k);p=(0,.0);pt=1.74;zt=pt+n*BH;ez=lerp(1.1,24.,k)
        return s.go(0,W,H,'sadak','raat',[(0,((lerp(-1.2,-8.5,k)+.45*max(t-1.6,0),lerp(-3.4,-14.,k),ez),(lerp(0,.8,k),lerp(0,6,k),lerp(1.55,27.5,k)),lerp(54,60,k),.06*(1-k)))],[('papa',{**khada(t),'hL':dict(p=(-.34,.18,1.05),hand='open',dir=(-.4,.2,1),z='top'),'hR':dict(p=(.34,.18,1.05),hand='open',dir=(.4,.2,1),z='top')},face('dukhi',look=(0,-1),mouth='wavy'),p,PI),('maa',{**kamar(t),'head':(0,.35,0)},face('bore',look=(.4,-.6)),(-1.15,.3),PI-.4),('golu',{**khushi(t)},face('hasna'),(1.1,.2),PI+.4)],s.tower((*p,pt),n,t,sway=.004,red=-1)+[s.moon.at((4.5,9,31.))])
MUSIC=dict(raag='khamaj',sa=50,tempo=116,seed=NAAM,motif=[(0,.5),(2,.5),(4,.5),(7,.5),(4,1),(2,.5),(0,1)])
MIX=dict(sangeet=-14,asar=-15,fade_in=1.,fade_out=1.6)
def music(M):
    A=at;M.bed('jung',0,A('n2'),.35,.6,False);M.hit(A('n1',4.55),.5);M.bed('masti',A('n2'),A('n6')-.2,.45,.7);M.bed('samjhao',A('n6')-.1,A('n7')-.2,.35,.5);M.hit(A('n7',.32),.55);M.bed('masti',A('n8')-.1,A('nk')-.2,.45,.75)
    M.bed('samjhao',A('nk')-.1,A('n14')-.2,.45,.65);M.bed('masti',A('n14'),A('n15')-.1,.5,.7);M.bed('jeet',A('n15'),A('n17')-.4,.35,.55,False);M.bed('tanav',A('n17')-.2,A('n19')-.1,.45,.95);M.hit(A('g7'),.55);M.bed('jung',A('g7'),A('n24')-.4,.5,.85)
    M.bed('raat',A('n24')-.2,A('n25')-.2,.35,.45);M.bed('udaas',A('n25')-.1,A('g10')-.25,.40,.70);M.motif('bansuri',A('n26'),2,.6,58,A('d2'),2);M.bed('pyaar',A('g10'),A('n29')-.2,.5,.8);M.bed('jeet',A('n29')-.1,A('n30')-.4,.55,.85);M.bed('samjhao',A('n30')-.2,A('p1',1.),.35,.5,False);M.hit(A('p1',1.75),.55);M.bed('masti',A('n31')+.4,119.2,.6,.9)
def sound(A_):
    a=at;gir=lambda t,g=.55:(A_('impactWood_medium_002',t,g),A_.sub(t,70,42,.35,3,.22))
    A_.amb('bird-1',0,a('n3')-.1,.04,.4);gir(a('n1',4.60));gir(a('n4',.32));gir(a('n7',.32),.6);gir(a('n9',.18));gir(a('n10',.22))
    A_.amb('crowd-1',a('n8')-.1,a('nk')-.2,.035,0,200,2400);A_('laugh-1',a('n10',1.0),.18,.2)
    [gir(a('nk',q),.42) for q in(1.05,1.55,2.05)];A_.amb('crickets-1',a('nb'),a('nb',1.),.06)
    A_.amb('crowd-1',a('n14'),a('n15'),.045,0,200,2400);A_('crow-1',a('n16',.95),.28,.1);A_.amb('wind-2',a('n17')-.3,a('g7'),.16,0,90,1600);A_.heart(a('n18',1.4),a('g7')-.1,90,130,.30)
    [A_('pop-1',a(q,.95),.42,0,1.) for q in('n20','n21','n22')];[A_('pop-1',a('n23',.2+i*.5),.24,(-.3,.3)[i%2],1.+.1*i) for i in range(4)]
    A_.amb('clock_tick-1' if False else 'crickets-1',a('n24'),a('g10'),.02);A_('page_turn-1',a('n25',.05),.25);A_('chime-1',a('n28',1.32),.30);A_.amb('crowd-1',a('n29')-.1,a('n30')-.3,.05,0,200,2600)
    A_('impactWood_medium_002',a('p1',1.75),.6);A_.sub(a('p1',1.75),70,42,.4,3,.25);A_.whoosh(a('n31',1.0),1.3,200,1900,.75,.28)

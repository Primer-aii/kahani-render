"""Town film: cast, props and helpers shared by the three parts."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'pizza_shared'))
from pz import *
import pz as _pz
from sets import parts as PT
BR='#e2a62c';BR2='#b57d17';GP='#7a4fc0';GD='#4d3a94'
LOG=dict(
 c0=dict(hair='bowl',hair_col='#7a3a14',top='shirt',top_col='#57b5a0',bottom='skirt',bottom_col='#33405e',lash=True),c1=dict(size=1.02,hair='curly',hair_col='#2a1a3e',top='sweater',top_col='#ffc21a',trim='#ffffff'),
 c2=dict(size=.98,hair='lambe',hair_col='#3a1f14',top='tshirt',top_col='#ff8fa3',bottom='skirt',bottom_col='#4a4668',lash=True),c3=dict(size=1.04,hair='ganja',hair_col='#8d86a0',top='jacket',top_col='#7a5bb0',inner='#ffffff',mooch='badi',mooch_col='#8d86a0'),
 c4=dict(size=.88,hair='afro',hair_col='#efeaf8',age='boodha',top='sweater',top_col='#4f7fc4',trim='#ffffff',bottom='skirt',bottom_col='#5a4a8a',glasses='#33304a',lash=True),c5=dict(size=1.05,hair='spiky',hair_col='#f2c14e',top='tshirt',top_col='#e5533d',trim='#ffffff',wide=1.15),
 c6=dict(size=.99,hair='ponytail',hair_col='#c8643c',top='tshirt',top_col='#7bc950',trim='#ffffff',lash=True),c7=dict(size=.60,head=1.1,hair='choti',hair_col='#c8643c',top='frock',top_col='#ffd23a',lash=True),
 c8=dict(size=1.,hair='chhote',hair_col='#2a1a3e',top='shirt',top_col='#8fd0ff',bottom='suit',bottom_col='#33405e',glasses='#33304a'),c9=dict(size=.64,head=1.1,hair='bowl',hair_col='#4a2c1a',top='tshirt',top_col='#2f9e8f',bottom='shorts',bottom_col='#33405e'))
KH=dict(
 mayor=dict(size=.98,hair='ganja',hair_col='#8d86a0',top='suit',top_col='#6b3fa0',inner='#ffffff',trim='#ffcf3a',bottom='suit',bottom_col='#6b3fa0',mooch='badi',mooch_col='#b9b0c9',wide=1.34,shoe='#33304a',age='boodha'),
 barber=dict(size=1.04,hair='side',hair_col='#2a1a3e',top='shirt',top_col='#ffffff',trim='#e5383b',acc=('apron',),bottom='suit',bottom_col='#33304a',mooch='chhoti',mooch_col='#2a1a3e',wide=.94),
 goal=dict(size=1.10,hair='curly',hair_col='#c8643c',top='jersey',top_col='#2f9e4f',trim='#ffffff',bottom='shorts',bottom_col='#22366e',wide=1.12),
 dent=dict(size=.96,hair='juda',hair_col='#33304a',top='shirt',top_col='#eafaff',trim='#6fc3c9',bottom='suit',bottom_col='#6fc3c9',glasses='#e5383b',lash=True),
 baker=dict(size=1.0,hair='chhote',hair_col='#8a4a22',top='shirt',top_col='#fff1dc',trim='#c98a4a',acc=('apron',),bottom='suit',bottom_col='#5a4a66',mooch='badi',mooch_col='#8a4a22',wide=1.36))
PY=('#8fd0ff','#ffb3c1','#c9e08a','#ffd98a','#c9b6f0')
def tcast():
    P={}
    for a,sz,hd in((5,.62,1.10),(6,.66,1.08),(7,.69,1.07),(8,.72,1.06),(9,.76,1.04),(15,.92,1.)):P[f'k{a}']=Toon(f'k{a}',size=sz,head=hd)
    P['nana']=Toon('nana',size=.92,hair='juda',hair_col='#efeaf8',age='boodha',top='shirt',top_col='#2f8f9e',trim='#8a5a3c',acc=('apron',),bottom='suit',bottom_col='#33405e',shoe='#8a4a2c',glasses='#33304a',lash=True)
    P['mia']=Toon('mia',size=.90,hair='curly',hair_col='#2a1a3e',top='jacket',top_col='#d1335b',inner='#fff1d6',trim='#ffffff',bottom='jeans',bottom_col='#3a3560',lash=True,skin='#c98f63')
    P['baron']=Toon('baron',size=1.14,hair='side',hair_col='#2a1a3e',top='suit',top_col='#8a1f3a',inner='#ffcf3a',trim='#2a1a3e',bottom='suit',bottom_col='#2a2340',mooch='badi',mooch_col='#2a1a3e',hat='hat',hat_col='#2a2340',wide=1.42,shoe='#1a1030')
    for i,(n,k) in enumerate({**LOG,**KH}.items()):
        k=dict(k);P[n]=Toon(n,**k)
        if n=='mayor':P[n]=Toon(n,hat='hat',hat_col='#6b3fa0',**k)
        if n=='goal':P[n]=Toon(n,hat='cap',hat_col='#e5383b',**k)
        if n=='baker':P[n]=Toon(n,hat='topi',hat_col='#ffffff',**k)
        P[n+'H']=Toon(n+'H',hat='helmet',hat_col=('#e5383b','#2f7de0','#ffc21a','#2f9e8f','#ff8a2a')[i%5],**k)
        q={**k,'top':'shirt','top_col':PY[i%5],'pattern':'dhari_khadi','pat_col':'#ffffff','bottom':'pyjama','bottom_col':PY[i%5]};q.pop('acc',None);P[n+'P']=Toon(n+'P',hat='helmet',hat_col=('#e5383b','#2f7de0','#ffc21a','#2f9e8f','#ff8a2a')[i%5],**q)
    return P
B10=('c0','c1','c2','c3','c4','c5','c6','c8','c7','c9')
# ------------------------------------------------------------------ things
def bada_paich(k=1.,naya=False):
    """the big brass bolt, stands on its head: head down at the origin, shaft up, .42 high"""
    T=Thing();a,b,d=(('#ffd75a','#fff0a0','#d99a1c') if naya else ('#e2a62c','#f6cf6a','#a8741a'));T.cyl(0,0,0,.135*k,.10*k,a,n=6,bevel=.012);T.cyl(0,0,.10*k,.155*k,.022*k,b,n=30,bevel=.006);T.cyl(0,0,.12*k,.070*k,.30*k,a,n=22,bevel=.01);[T.cyl(0,0,(.19+.030*i)*k,.079*k,.014*k,d,n=22) for i in range(8)];return roshan(T,.38)
def almari():
    """the big blue cupboard without doors: 1.5 wide, .7 deep, 2.1 high, open toward -y; foot at the origin"""
    T=Thing();c_='#2f7de0';d='#1f5db0';T.box(0,.33,0,1.5,.05,2.1,d,bevel=.01);[T.box(q*.73,0,0,.06,.70,2.1,c_,bevel=.015) for q in(-1,1)];T.box(0,0,0,1.5,.70,.09,c_,bevel=.02);T.box(0,0,2.04,1.60,.78,.10,c_,bevel=.03);T.box(0,0,2.14,1.4,.6,.06,'#ffcf3a',bevel=.02);return T
def palla(sg=1):
    """leaf of the cupboard; the hinge is the origin, it runs toward -sg*x; front toward -y"""
    T=Thing();T.box(-sg*.36,0,.10,.72,.05,1.93,'#3f8df0',bevel=.02);[T.box(-sg*.36,-.03,z,.50,.02,h,'#66a8ff',bevel=.015) for z,h in((.24,.70),(1.10,.76))];T.ball(-sg*.65,-.06,1.02,.035,'#ffcf3a',sub=3);return T
def fawara():
    """fountain, r 1.25"""
    T=Thing();T.lathe(0,0,0,[(1.25,0),(1.32,.10),(1.25,.48),(1.12,.50),(1.10,.34),(0,.34)],'#d9cdbd',n=40);T.cyl(0,0,.35,1.10,.04,'#6fc6f5',n=40,em=.2);T.cyl(0,0,.36,.17,.80,'#cbbfae',n=18);T.lathe(0,0,1.12,[(.10,0),(.58,.16),(.56,.20),(0,.16)],'#d9cdbd',n=30);T.cyl(0,0,1.28,.50,.02,'#6fc6f5',n=30,em=.2);T.cyl(0,0,1.28,.08,.32,'#cbbfae',n=14);T.ball(0,0,1.66,.12,BR,sub=3);return T
def bakery3():
    """the bakery as one thing, 4.6 wide, front toward -y at y=0"""
    T=Thing();PT.house(T,0,0.,0,4.6,4.,1,'#ffcf8a','#e5533d','#e0592f',seed=2,shop='#e5533d',balcony=False);T.box(0,-.50,3.0,2.7,.10,.62,'#8a4a2c','wood',.04);return T
def malba():
    """rubble of the clock tower, about 6 wide, with the clock face on top"""
    T=Thing();r=np.random.default_rng(5)
    for i in range(46):a=r.uniform(0,6.28);q=2.9*r.random()**.6;h=(1-q/3.1)*1.9;s_=r.uniform(.35,.95);T.box(math.cos(a)*q,math.sin(a)*q*.7,max(0,h*r.uniform(.3,1.)),s_,s_*.8,s_*.7,('#d9b48a','#c9a47a','#e6c69c','#a8927c')[i%4],'plaster',.05,rz=r.uniform(0,3),rx=r.uniform(-.5,.5),ry=r.uniform(-.5,.5))
    f=Thing();f.cyl(0,0,0,1.42,.14,'#8a5a3c',axis='y',n=36);f.cyl(0,-.06,0,1.26,.08,'#fff6dc',axis='y',n=36,em=.1);[f.box(math.sin(i*PI/6)*1.05,-.10,math.cos(i*PI/6)*1.05-.04,.09,.03,.09,'#33304a',bevel=0) for i in range(12)];f.tube([(0,-.12,0),(.5,-.12,.35)],.06,'#33304a',6);f.tube([(0,-.12,0),(-.2,-.12,.85)],.045,'#33304a',6)
    return T,f
def lambi_mez(n=1,col='#ffffff'):
    """party table 3.2 long along x, .85 deep, top z .99"""
    T=Thing();T.box(0,0,.95,3.2,.85,.05,col,'cloth',.02);T.box(0,-.42,.86,3.2,.02,.11,'#ff8fa3','cloth',0);[T.box(a*1.45,b*.34,0,.09,.09,.95,'#a8713f','wood',.015) for a in(-1,1) for b in(-1,1)]
    for i in range(5):x=-1.25+i*.62;T.cyl(x,-.18,1.0,.13,.02,'#fff8ee',n=22);T.cyl(x+.2,.15,1.0,.045,.12,('#e5383b','#2f7de0','#ffc21a','#7bc950','#ff8a2a')[i],n=14);T.ball(x,-.18,1.05,.055,('#ff9f43','#ff8fa3','#c98a4a')[i%3],sub=3)
    return T
def kek(n=9):
    """birthday cake with n candles, foot at the origin, .42 high; candles separate"""
    T=Thing();T.cyl(0,0,0,.36,.03,'#ffffff',n=34);T.cyl(0,0,.03,.31,.18,'#ff9fc0',n=34,bevel=.02);T.cyl(0,0,.21,.22,.13,'#fff6e6',n=30,bevel=.02);[T.ball(math.cos(i*PI/6)*.30,math.sin(i*PI/6)*.30,.21,.035,'#ffffff',sub=2) for i in range(12)];[T.cyl(math.cos(i*2*PI/n)*.16,math.sin(i*2*PI/n)*.16,.34,.014,.11,('#e5383b','#2f7de0','#ffc21a')[i%3],n=8) for i in range(n)];return roshan(T,.3)
def lau(p,n=9,t=0.,k=1.):
    """flames of the cake at p"""
    T=Thing();[T.ball(p[0]+math.cos(i*2*PI/n)*.16,p[1]+math.sin(i*2*PI/n)*.16,p[2]+.485,.026*k,'#ffd23a',sub=2,sq=(.8,.8,1.7+.3*S_(t*19+i)),em=1.6) for i in range(n)];return T.at() if k>.05 else None
def kitaab(): 
    """the thick book, closed: .52 wide, .70 high, .20 thick, stands, cover toward -y, centre at the origin"""
    T=Thing();T.box(0,0,-.34,.49,.17,.68,'#fff6e0',bevel=.005);[T.box(0,y,-.35,.52,.022,.70,'#b8262c',bevel=.008) for y in(-.095,.095)];T.box(-.262,0,-.35,.022,.21,.70,'#8f1c22',bevel=.006);return roshan(T,.25)
def kitaab_khuli():
    """open book lying, .95 wide, .62 deep, pages up at z .07"""
    T=Thing();T.box(0,0,0,1.0,.66,.02,'#b8262c',bevel=.006);[T.box(q*.235,0,.02,.45,.60,.045,'#fff6e0',bevel=.012) for q in(-1,1)];return roshan(T,.25)
def katora_soup():
    """pot of soup with a lid, .34 wide; origin = middle of the bottom"""
    T=Thing();T.lathe(0,0,0,[(.14,0),(.17,.03),(.175,.20)],'#e5533d',n=28);T.cyl(0,0,.20,.185,.018,'#c93f2c',n=28,bevel=.005);T.cyl(0,0,.21,.13,.03,'#e5533d',n=24,bevel=.01);T.ball(0,0,.26,.032,'#ffcf3a',sub=2);[T.tube([(q*.17,0,.15),(q*.235,0,.15),(q*.235,0,.11),(q*.17,0,.11)],.014,'#33304a',6) for q in(-1,1)];return roshan(T,.3)
def dibba(col='#d9a566',tape='#f0cf96',lbl=None):
    """moving box .62 cube, foot at the origin"""
    T=Thing();T.box(0,0,0,.66,.56,.50,col,'wood',.012);T.box(0,0,.502,.12,.565,.006,tape,bevel=0);T.box(0,-.283,.32,.12,.006,.18,tape,bevel=0);return T
def basta():
    """travel bag .62 wide, .40 high, foot at the origin"""
    T=Thing();T.box(0,0,0,.62,.34,.38,'#2f9e8f',bevel=.09);T.box(0,-.175,.05,.36,.03,.20,'#23796d',bevel=.02);T.box(0,0,.375,.44,.05,.02,'#ffcf3a',bevel=.005);[T.tube([(-.15,y,.34),(-.13,y,.50),(.13,y,.50),(.15,y,.34)],.020,'#8a5a3c',7) for y in(-.07,.07)];[T.box(q*.20,-.172,0,.05,.012,.38,'#8a5a3c',bevel=.003) for q in(-1,1)];return roshan(T,.28)
def mirch():
    """pepper mill .34 high"""
    T=Thing();T.lathe(0,0,0,[(.075,0),(.075,.04),(.045,.12),(.060,.20),(.05,.22),(.065,.25),(.055,.31),(.0,.33)],'#8a4a2c',n=20);T.ball(0,0,.345,.022,'#cfd6e2',sub=2);return roshan(T,.25)
def guldasta(cols=('#ff5a7a','#ffd23a','#b06ae0')):
    """bunch of flowers, held at the origin, .5 high"""
    T=Thing();r=np.random.default_rng(3);T.lathe(0,0,-.10,[(.03,0),(.13,.26)],'#fff6e6',n=16)
    for i in range(11):a=i*2.4;q=.17*((i+.5)/11)**.5;x,y,z=math.cos(a)*q,math.sin(a)*q,.26+.05*r.random();T.tube([(0,0,0),(x,y,z)],.008,'#3f9e3a',4);[T.ball(x+math.cos(b)*.032,y+math.sin(b)*.032,z,.026,cols[i%3],sub=2) for b in np.arange(5)*1.257];T.ball(x,y,z+.012,.02,'#fff1a8',sub=2)
    return roshan(T,.3)
def bori():
    """sack of pepper, foot at the origin"""
    T=Thing();T.ball(0,0,.30,.30,'#c9a878',sub=4,sq=(.95,.85,1.05),rough=.04);T.cyl(0,0,.54,.10,.10,'#c9a878',n=16);T.cyl(0,0,.56,.115,.035,'#8a5a3c',n=16);return T
def baulti():
    T=Thing();T.lathe(0,0,0,[(.13,0),(.17,.30),(.155,.30),(.12,.02)],'#e5383b',n=24);T.cyl(0,0,.27,.155,.01,'#ff8fa3',n=20);return T
def kursi_nai():
    """barber's chair, seat z .50, looks toward -y"""
    T=Thing();T.cyl(0,0,0,.34,.06,'#8d98ad',n=30,bevel=.02);T.cyl(0,0,.05,.07,.36,'#cfd6e2',n=16);T.box(0,-.02,.40,.62,.60,.11,'#c22f45',bevel=.05);T.box(0,.27,.50,.60,.11,.66,'#c22f45',bevel=.05);[T.box(q*.35,-.02,.66,.09,.50,.07,'#e9e2f0',bevel=.03) for q in(-1,1)];[T.cyl(q*.35,-.18,.46,.022,.2,'#cfd6e2',n=10) for q in(-1,1)];T.box(0,-.44,.14,.44,.16,.05,'#8d98ad',bevel=.02);return T
def telescope():
    """on a tripod, looks toward -y, eye piece at (0,.42,1.22)"""
    T=Thing();[T.tube([(0,0,1.10),(math.cos(a)*.42,math.sin(a)*.42,0)],.022,'#8a5a3c',7) for a in(PI/2,PI*7/6,PI*11/6)];
    for y0,y1,q in((.40,.10,.055),(.10,-.35,.075),(-.35,-.72,.10)):T.tube([(0,y0,1.22+(y0*-.10)),(0,y1,1.22+(y1*-.10))],q,('#cfa03a','#7a4bb0','#cfa03a')[int(q*100)%3],18)
    return T
def gate_goal():
    T=Thing();[T.cyl(q*1.7,0,0,.06,2.1,'#ffffff',n=14) for q in(-1,1)];T.tube([(-1.7,0,2.08),(1.7,0,2.08)],.06,'#ffffff',10);return T
def gaind(r=.16):
    T=Thing();T.ball(0,0,0,r,'#ffffff',sub=4)
    for v in((0,0,1),(.89,0,.45),(.28,.85,.45),(-.72,.53,.45),(-.72,-.53,.45),(.28,-.85,.45),(0,0,-1),(-.89,0,-.45),(-.28,-.85,-.45),(.72,-.53,-.45),(.72,.53,-.45),(-.28,.85,-.45)):T.ball(v[0]*r*.86,v[1]*r*.86,v[2]*r*.86,r*.34,'#33304a',sub=2,sq=(1,1,1))
    return T
def truck():
    """moving truck 5 long, looks toward -x, foot at the origin"""
    T=Thing();T.box(.75,0,.55,3.5,1.9,2.0,'#ffffff',bevel=.06);T.box(.75,-.96,1.1,3.3,.02,.5,'#2f9e8f',bevel=0);T.box(.75,.96,1.1,3.3,.02,.5,'#2f9e8f',bevel=0);T.box(-1.75,0,.45,1.35,1.8,1.5,'#2f9e8f',bevel=.16);T.box(-2.0,-.905,1.18,.72,.02,.55,'#bfe4ff',bevel=.02);T.box(-2.41,0,1.18,.05,1.5,.55,'#bfe4ff',bevel=.02);T.box(-.2,0,.42,4.6,1.7,.18,'#33304a',bevel=.03);T.box(-2.48,0,.42,.14,1.8,.20,'#cfd6e2',bevel=.05);[T.ball(-2.44,q*.62,.78,.10,'#fff3a8',sub=2,em=.6) for q in(-1,1)]
    [T.cyl(x,y-.13,.40,.40,.26,'#33304a',axis='y',n=26,bevel=.05) for x in(-1.65,1.65) for y in(-.86,.86)];[T.cyl(x,y,.40,.19,.04,'#cfd6e2',axis='y',n=18) for x in(-1.65,1.65) for y in(-1.02,.98)];return T
def pankh():
    """sails of the mill, hub at the origin, plane x-z"""
    T=Thing();T.cyl(0,-.12,0,.24,.24,'#8a5a3c',axis='y',n=20)
    for i in range(4):
        R=Ry(i*PI/2+.3);P=lambda x,z:tuple(R@np.array([x,0,z]));T.tube([P(0,0),P(0,2.7)],.055,'#8a5a3c',7);T.quads([P(.05,.6),P(.72,.6),P(.72,2.6),P(.05,2.6)],[(0,1,2,3),(3,2,1,0)],'#fff1dc','cloth');[T.tube([P(.0,z),P(.74,z)],.025,'#a8713f',5) for z in(.6,1.1,1.6,2.1,2.6)];T.tube([P(.73,.6),P(.73,2.6)],.025,'#a8713f',5)
    return T
def chakka(R=1.1,w=.7):
    T=Thing();T.cyl(-w/2,0,0,R,w,'#3a3450',axis='x',n=34,bevel=.10);[T.cyl(q*(w/2+.02)-(.03 if q>0 else .03),0,0,R*.55,.06,BR,axis='x',n=26) for q in(-1,1)]
    for q in(-1,1):[T.ball(q*(w/2+.06),math.cos(a)*R*.38,math.sin(a)*R*.38,.07,GD,sub=2) for a in np.arange(6)*PI/3]
    [T.box(0,math.cos(a)*R,math.sin(a)*R-.07,w*1.02,.16,.14,'#2a2440',bevel=.03) for a in np.arange(14)*2*PI/14];return T
GF=-4.05
def gobbler():
    """the machine: 6 wide, 8 deep, 9 high; looks toward -y, origin on the ground in the middle; the pipe starts at (0,-4.1,2.5); balcony floor z 4.36, y -5.1..-4.1; wheels separate"""
    T=Thing();B=T.box;B(0,0,1.0,5.6,8.,4.6,GP,bevel=.30);B(0,0,.75,4.6,7.4,.5,GD,bevel=.1);[B(0,y,.95,5.75,.28,4.75,BR,bevel=.08) for y in(-3.4,0,3.4)];B(0,.6,5.6,4.6,5.6,1.5,GD,bevel=.22);B(0,.6,7.05,5.0,6.0,.22,BR,bevel=.06)
    [T.ball(a*2.72,y,z,.09,'#ffe08a',sub=2) for a in(-1,1) for y in(-3.4,0,3.4) for z in(1.5,2.4,3.3,4.2,5.1)];[T.ball(x,GF-.02,z,.08,'#ffe08a',sub=2) for x in(-2.5,2.5) for z in(1.5,3.6,5.1)]
    T.cyl(0,GF-.35,2.5,1.05,.45,BR,axis='y',n=36,bevel=.06);T.cyl(0,GF-.42,2.5,.82,.10,'#2a1a3e',axis='y',n=30)
    for q in(-1,1):T.cyl(q*1.92,GF-.28,2.2,.80,.36,BR,axis='y',n=36,bevel=.05);T.cyl(q*1.92,GF-.45,2.2,.64,.10,'#fffbe0',axis='y',n=32,em=1.6);T.tube([(q*2.62,GF-.18,3.35),(q*1.15,GF-.18,2.95)],.10,'#2a1a3e',8)
    # teeth
    B(0,GF-.05,.70,4.8,.5,.34,BR,bevel=.06);[T.lathe(-2.1+i*.6,GF-.24,.66,[(0,-.0),(.17,.36)],'#fff6e6',n=8) for i in range(8)]
    B(0,GF-.55,4.24,3.2,1.1,.12,BR,bevel=.03);[T.tube([(x,GF-1.05,4.36),(x,GF-1.05,5.12)],.04,BR,7) for x in np.linspace(-1.55,1.55,8)];T.tube([(-1.55,GF-.1,5.12),(-1.55,GF-1.05,5.12),(1.55,GF-1.05,5.12),(1.55,GF-.1,5.12)],.055,BR,8);[T.tube([(q*1.3,GF-.95,4.26),(q*1.3,GF-.02,3.55)],.06,BR2,7) for q in(-1,1)]
    B(0,-2.24,5.75,1.5,.06,1.2,'#2a1a3e',bevel=.02);[B(q*1.6,-2.24,6.0,.9,.06,.7,'#ffe08a',bevel=.02,em=.7) for q in(-1,1)]
    for i,(x,y,h) in enumerate(((-1.5,1.9,1.9),(0,2.6,2.6),(1.5,1.9,1.9))):T.cyl(x,y,7.2,.34,h,'#cf4a5a',n=22);T.cyl(x,y,7.2+h-.1,.44,.24,BR,n=22,bevel=.04)
    for q in(-1,1):
        T.tube([(q*2.85,-2.6,4.9),(q*3.15,-1.4,4.9),(q*3.15,1.6,3.6),(q*2.85,2.6,3.6)],.16,'#cf4a5a',10);[B(q*2.83,y,3.4,.06,1.0,.8,'#ffe08a',bevel=.03,em=.6) for y in(-1.75,1.75)]
    B(0,GF+.0,5.52,2.9,.10,.62,'#2a1a3e',bevel=.03);return roshan(T,.22)
def dher():
    """what is left of the machine: a heap 7 wide, 2 high, flat top at (0,-.4,1.72)"""
    T=Thing();r=np.random.default_rng(8)
    for i in range(44):a=r.uniform(0,6.28);q=3.5*r.random()**.55;h=max(0,(1-q/3.7))*1.5;w=r.uniform(.5,1.5);T.box(math.cos(a)*q,math.sin(a)*q*.75+.3,h*r.uniform(.4,1.)-.05,w,w*r.uniform(.4,.9),r.uniform(.12,.4),(GP,GD,BR,'#cf4a5a',GP)[i%5],bevel=.04,rz=r.uniform(0,3),rx=r.uniform(-.6,.6),ry=r.uniform(-.6,.6))
    T.box(0,-.4,1.42,1.7,1.3,.30,GP,bevel=.06,rz=.2);T.tube([(-3.4,-.6,.5),(-2.4,-1.4,.7),(-1.2,-1.5,.45),(-.2,-1.9,.35)],.42,'#cf4a5a',16);[T.cyl(q*2.5,-1.7+.5*q,.80,.66,.22,BR,axis='y',n=28,bevel=.04) for q in(1,)];T.cyl(2.5,-1.24,.80,.55,.05,'#fff6c0',axis='y',n=26);[T.cyl(1.3+i*.3,-2.1-i*.2,.0,.30,.12,BR,n=12) for i in range(2)];return roshan(T,.18)
# ------------------------------------------------------------------ pictures
def takhta(d,W=1000,H=330):
    """the sign on the town hall"""
    im=np.full((H,W,3),(250,246,236),np.uint8);cv2.rectangle(im,(0,0),(W-1,H-1),(52,34,96),22);cv2.rectangle(im,(22,22),(W-23,120),(214,40,60),-1);likho_(im,'DAYS SINCE THE LAST SNEEZE',W/2,71,46);likho_(im,d if isinstance(d,str) else f'{d:,}',W/2,214,120,(52,34,96));return im
def kitab_card(W=520,H=700):
    im=np.full((H,W,3),(196,44,50),np.uint8);cv2.rectangle(im,(26,26),(W-27,H-27),(255,214,110),6);likho_(im,'HOW TO',W/2,110,64,(255,240,214));likho_(im,'LIVE NEAR',W/2,200,58,(255,240,214));likho_(im,'MIKU',W/2,318,118,(255,214,110));cv2.circle(im,(W//2,500),92,(238,232,252),-1,cv2.LINE_AA);cv2.circle(im,(W//2,500),92,(40,20,90),6,cv2.LINE_AA)
    for q in(-1,1):cv2.ellipse(im,(W//2+q*32,496),(11,17),0,0,360,(40,20,90),-1,cv2.LINE_AA)
    cv2.ellipse(im,(W//2,532),(18,9),0,0,180,(40,20,90),6,cv2.LINE_AA);likho_(im,'400 PAGES',W/2,640,34,(255,240,214));return im
def panna(no,a,b='',c_='',W=700,H=900,icon=None):
    """one page of the book"""
    im=np.full((H,W,3),(255,248,230),np.uint8);[cv2.line(im,(70,y),(W-60,y),(226,212,186),2,cv2.LINE_AA) for y in range(620,H-60,52)];cv2.line(im,(70,150),(W-60,150),(214,40,60),5,cv2.LINE_AA);likho_(im,f'PAGE {no}',W/2,92,62,(214,40,60))
    for i,q in enumerate((a,b,c_)):q and likho_(im,q,W/2,250+i*118,min(84,int(900/max(len(q),1))),(52,34,96))
    return im
def photo_card(pic,W=760,H=860):
    im=np.full((H,W,3),(255,252,244),np.uint8);h,w=560,680;q=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA).astype('f4');g=q.mean(2,keepdims=True);q=(g*.55+q*.45)*np.array([1.05,.97,.84]);im[40:40+h,40:40+w]=q.clip(0,255).astype(np.uint8);likho_(im,'HE DID THIS.',W/2,690,66,(52,34,96));likho_(im,'RUN.',W/2,792,84,(214,40,60));return im
def niyam_card(L,W=1150,H=440):
    """chalk on the board; L=[(text, share written)]"""
    im=np.full((H,W,3),(35,105,78),np.uint8)
    for i,(t,k) in enumerate(L):
        if k<=0:continue
        q=im.copy();likho_(q,t,60,85+i*132,66,(248,246,232),'l');x=int(60+(W-60)*min(k,1));im[:,:x]=q[:,:x]
    return im
# ------------------------------------------------------------------ poses
_blend0=blend
def blend(a,b,k):return _blend0({'string':0.,'skirt':0.,**a},{'string':0.,'skirt':0.,**b},k)
def jhuk(t=0.,s=0.):
    """down on the ground in two seconds: crouched, hands on the helmet"""
    j=.006*S_(t*50+s);return dict(hip=(j,-.06,-.40),lean=.95,head=(0,-.05,j*3),hL=dict(p=(-.20,.05,.30),**{'from':'head'},hand='flat',dir=(.8,.2,.3),z='top',pole=(-1,.4,.2)),hR=dict(p=(.20,.05,.30),**{'from':'head'},hand='flat',dir=(-.8,.2,.3),z='top',pole=(1,.4,.2)),fL=dict(p=(-.14,.10,0)),fR=dict(p=(.14,-.06,0)),string=0.)
def neeche(t=0.,s=0.):
    """small, under the table"""
    q=jhuk(t,s);q['hip']=(q['hip'][0],-.02,-.50);q['lean']=.80;q['fL']=dict(p=(-.17,.22,0));q['fR']=dict(p=(.17,.18,0));return q
def aiskareem(col=(1.,.62,.78)):
    def f(c,r):
        ink=(.135,.02,.40);c.set_line_join(1);c.new_path();c.move_to(-1.6*r,0);c.line_to(1.9*r,-1.0*r);c.line_to(1.9*r,1.0*r);c.close_path();c.set_source_rgb(.93,.68,.36);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.2*r);c.stroke()
        for x,q,co in((2.5,1.15,col),(3.9,.95,(1.,.96,.86))):c.new_path();c.arc(x*r,0,q*r,0,7);c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.stroke()
        c.new_path();c.arc(5.0*r,0,.34*r,0,7);c.set_source_rgb(.9,.2,.25);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.14*r);c.stroke()
    return f
def kainchi(o=.35):
    def f(c,r):
        ink=(.135,.02,.40);c.set_line_cap(1)
        for q in(-1,1):
            a=q*o*.5;x,y=math.cos(a),math.sin(a)
            for w,co in((.75,ink),(.42,(.86,.90,.96))):c.new_path();c.move_to(1.*r,0);c.line_to((1.+4.2*x)*r,4.2*y*r);c.set_source_rgb(*co);c.set_line_width(w*r);c.stroke()
            for w,co in((.75,ink),(.42,(.9,.22,.25))):c.new_path();c.arc((-.5)*r,-q*.95*r,.75*r,0,7);c.set_source_rgb(*co);c.set_line_width(w*r);c.stroke()
    return f
def bhompu(c,r):
    """loudspeaker, opening toward the fingers"""
    ink=(.135,.02,.40);c.set_line_join(1);c.new_path();c.move_to(.4*r,-.9*r);c.line_to(4.8*r,-2.5*r);c.line_to(4.8*r,2.5*r);c.line_to(.4*r,.9*r);c.close_path();c.set_source_rgb(1.,.81,.23);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.22*r);c.stroke();c.save();c.translate(4.8*r,0);c.scale(.6*r,2.5*r);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.9,.22,.25);c.fill_preserve();c.set_source_rgb(*ink);c.stroke()
def dhakkan(c,r):
    """stopwatch"""
    ghadi(c,r)
def girna(u,t=0.,s=0.):
    """0 stands .. 1 is down"""
    return khada(t,s) if u<=0 else jhuk(t,s) if u>=1 else blend(khada(t,s),jhuk(t,s),E3(u))
def saans(k,t=0.):
    """breathes in before a sneeze, k 0..1"""
    return {**khada(t),'lean':-.16*k,'head':(0,.24*k,.02*S_(t*20)*k),'hip':(0,0,.02*k),'hL':dict(p=(-.24,.16,.80+.08*k),hand='open',dir=(-.4,.4,.4)),'hR':dict(p=(.24,.16,.80+.08*k),hand='open',dir=(.4,.4,.4))}
def chheenk(t,k=1.):
    """the sneeze itself, t from the bang"""
    a=math.exp(-3.2*max(t,0))*k;return {**khada(t),'lean':.42*a,'head':(0,-.30*a,0),'hip':(0,-.05*a,-.10*a),'hL':dict(p=(-.30,-.04,.80),hand='fist',dir=(-.3,-.5,-.4)),'hR':dict(p=(.30,-.04,.80),hand='fist',dir=(.3,-.5,-.4)),'squash':1-.10*a}
def ck(t,T0,k=1.,pre=.45):
    """breath and sneeze around T0"""
    return saans(E3((t-T0+pre)/pre),t) if t<T0 else chheenk(t-T0,k)
def cf(t,T0,after=None,k=1.):
    """face for it"""
    return face('hairan',eyes='half',mouth='o',k=.7+.5*min(max(t-T0+.5,0)*2,1)) if t<T0 else face('dard',mouth='shout',k=k) if t<T0+.32 else (after or face('normal',eyes='dot',mouth='o',k=.3))
def pate(z=.62):
    """hidden in the machine: slides on the seat"""
    return {**zameen(0.)}
def tali(t,s=0.):return taali(t+s*.37)
JM=dict(p=(.16,.40,1.10))
KHUTE=lambda c_,col:(c_[:,1]<-6.15)&(c_[:,1]>-6.65)&(c_[:,2]>.02)&(c_[:,2]<1.5)&(np.abs(c_[:,0])<14)          # posts at the edge of the square, when the camera stands between them
def todo(SH,END,L,mx=3.9,skip=()):
    """a scene longer than mx gets a second, closer camera at a word near its middle"""
    W=[w[2] for w in _json_words(L)];o=[]
    for i,(n,a) in enumerate(SH):
        b=SH[i+1][1] if i+1<len(SH) else END;o.append((n,a))
        if b-a>mx and n not in skip:
            m=min([w-.10 for w in W if a+1.5<w-.10<b-1.3] or [(a+b)/2],key=lambda q:abs(q-(a+b)/2));o.append((n+'__b',round(m,3)));TB.ADHA[n+'__b']=(n,a)
    return o
def _json_words(D):
    import json;return json.load(open(D+'/awaaz.json'))['words']
class TB(PB):
    ADHA={};_hf=False
    def __getattr__(s,n):
        if n.endswith('__b') and n in TB.ADHA:
            base,a=TB.ADHA[n]
            def f(t,T,W,H):
                k=s.t0;s.t0=a;s._hf=True
                try:return getattr(s,base)(t+k-a,T,W,H)
                finally:s.t0=k;s._hf=False
            return f
        raise AttributeError(n)
    def go(s,t,W,H,place,L,keys,*a,**k):
        if s._hf:
            (e,l,f,r)=keys[-1][1];e,l=np.asarray(e,float),np.asarray(l,float);keys=[(0,(tuple(e+(l-e)*.16+np.array([.35,0,.05])*np.linalg.norm(l-e)*.12),tuple(l),f*.84,-r))]
        return super().go(t,W,H,place,L,keys,*a,**k)
    FN=(-3.6,3.2,0);BN=(3.6,3.7,0);TWP=(0,13.5,0);BK=(-9.2,7.0,0);SG=(8.6,7.02,3.02)
    def people(s):
        super().people();s.minar=minar();s.taal=suiyan(9,20);s.bp=bada_paich();s.bpn=bada_paich(naya=True);s.al=almari();s.pl=palla(-1);s.pr=palla(1);s.fw=fawara();s.bn=Thing();PT.bench(s.bn,0,0,0.);s.bk=bakery3();s.mb,s.mf=malba();s.mz2=lambi_mez();s.kk=kek();s.kb_=kitaab();s.ko=kitaab_khuli();s.sp=katora_soup();s.dbb=dibba();s.mr=mirch();s.gl=guldasta();s.br=bori();s.bal=baulti();s.kn=kursi_nai();s.tl_=telescope();s.gd2=gaind();s.trk=truck();s.pkh=pankh();s.gb=gobbler();s.ck_=chakka();s.dh=dher();s.nbd=Thing();s.nbd.box(0,.04,0,3.5,.10,1.16,'#33226a',bevel=.03)
        s.cts=[cat_(q) for q in('#8d93a8','#e09a4a','#4a4668','#f3f0fa')];s.sl=s.gates;[roshan(a,.25) for a in s.cts];roshan(s.trk,.2);roshan(s.gd2,.4);s._pr={};return tcast()
    def fit(s,cm,actors,W,H):
        """a trembling head must not shake the camera"""
        A=[]
        for a in actors:
            q=a[1]
            if 'headoff' in q or 'hip' in q:
                q=dict(q)
                if 'headoff' in q:q['headoff']=(0.,*q['headoff'][1:])
                if 'hip' in q and abs(q['hip'][0])<.03:q['hip']=(0.,*q['hip'][1:])
                q['head']=(q.get('head',(0,0,0))[0],q.get('head',(0,0,0))[1],0.)
            A.append((a[0],q,*a[2:]))
        return super().fit(cm,A,W,H)
    # ---------------------------------------------------------- the square
    def sq(s,t,W,H,keys,A,props=(),L='din',tw=None,sign=None,fw=True,bn=True,bk=True,under=None,**k):
        """tw: None, 'up', ('fall',angle), 'malba', 'new'"""
        P=[]
        if fw:P.append(s.fw.at(s.FN))
        if bn:P.append(s.bn.at(s.BN))
        if bk:P.append(s.bk.at(s.BK))
        if tw in('up','new'):P+=[s.minar.at(s.TWP),s.taal.at(s.TWP)]
        elif isinstance(tw,tuple):P+=[s.minar.at(s.TWP,Rx(-tw[1])),s.taal.at(s.TWP,Rx(-tw[1]))]
        elif tw=='malba':P+=[s.mb.at(s.TWP),s.mf.at((.7,12.2,1.55),Ry(.35)@Rx(.35))]
        u=under
        if sign is not None:
            P.append(s.nbd.at((s.SG[0],s.SG[1],s.SG[2])));tx=s.tasveer(('sg',str(sign)),lambda:takhta(sign));x,y,z=s.SG;q=[(x-1.70,y-.03,z+1.12),(x+1.70,y-.03,z+1.12),(x+1.70,y-.03,z+.04),(x-1.70,y-.03,z+.04)]
            def u(im,u0=under):
                C_=s.C;f=np.asarray(C_['eye'],float)
                if f[1]>y-.3 or min(s.dz_(p) for p in q)<.3:return u0(im) if u0 else im
                im=chipka(s,im,tx,q);return u0(im) if u0 else im
        if 'hide' not in k and any(q[1][0][1]<-5.0 for q in keys):k['hide']=KHUTE
        return s.go(t,W,H,'chowk',L,keys,A,P+list(props),under=u,**k)
    def dz_(s,p):M=s.C['M'];return float(M[2,:3]@np.asarray(p,float)+M[2,3])
    def al_(s,p,o=0.,h=0.,ol=None):
        """cupboard at p, right leaf open by o, left by ol"""
        R=Rz(h);p=np.array([p[0],p[1],p[2] if len(p)>2 else 0.],float);return [s.al.at(p,R),s.pr.at(p+R@np.array([.72,-.36,0]),R@Rz(o)),s.pl.at(p+R@np.array([-.72,-.36,0]),R@Rz(-(ol or 0.)))]
    # ---------------------------------------------------------- the machine
    GP0=(0,7.2)
    def gob(s,p=None,h=0.,t=0.,roll=0.,sq=1.,tilt=0.,lift=0.):
        """p on the ground, h: 0 looks toward -y; roll: wheel angle; sq: squeezed flat"""
        p=np.array([*(p or s.GP0),0.],float)[:3];R=Rz(h)@Ry(tilt)@np.diag([1+.25*(1-sq),1+.15*(1-sq),sq]);j=np.array([0,0,.025*S_(t*31)+lift]);L=[s.gb.at(p+j,R)]
        for x in(-3.05,3.05):
            for y in(-2.7,0,2.7):L.append(s.ck_.at(p+Rz(h)@np.array([x*(1+.35*(1-sq)),y,1.1*max(sq,.55)]),Rz(h)@Rx(-roll) if sq==1 else Rz(h)@Ry(.7*(1-sq))))
        return L
    def gp(s,q,p=None,h=0.):p=p or s.GP0;return np.array([p[0],p[1],0.])+Rz(h)@np.asarray(q,float)
    def nali(s,tip,d=None,p=None,h=0.,t=0.,r=.62,bend=1.7,base=(0,GF-.4,2.5)):
        """the giant pipe from the front of the machine to tip; d = direction the opening looks to"""
        a=s.gp(base,p,h);b=np.asarray(tip,float);f=Rz(h)@np.array([0,-1.,0]);d=nz(np.asarray(d if d is not None else (b-a),float));L=np.linalg.norm(b-a);w=np.array([.10*S_(t*3.1),0,.08*S_(t*2.3)])*min(L,3)*.5
        U=np.linspace(0,1,22);p1=a+f*L*.38+w+[0,0,bend*.35];p2=b-d*L*.38+w*.6;Q=[((1-u)**3)*a+3*u*(1-u)**2*p1+3*u*u*(1-u)*p2+u**3*b for u in U];T=Thing();T.tube(Q[:-1],r,'#cf4a5a',18)
        for i in range(2,21,2):
            v=nz(Q[i+1 if i<21 else i]-Q[i-1]);T.tube([Q[i]-v*.05,Q[i]+v*.05],r*1.10,BR,18)
        e=nz(np.cross(d,(0,0,1)) if abs(d[2])<.95 else np.array([1.,0,0]));g=np.cross(e,d);T.tube([Q[-1]-d*.35,Q[-1]],r*1.12,BR,20);T.tube([b+(e*math.cos(x)+g*math.sin(x))*r*1.12 for x in np.linspace(0,2*PI,30)],r*.17,BR,8);T.tube([b-d*.02,b+d*.015],r*1.0,'#1d1233',20);T.tube([b+d*.012,b+d*.02],r*.62,'#0d0820',20);return roshan(T,.22).at()
    def hawa(s,im,p,t,k=1.,r=700,seed=1):
        """air rushing into the opening at p"""
        x,y=s.px(p);return FX.speedlines(im,x,y,.5*k,seed+int(t*12),30,r)
    def gard(s,p,t,n=16,R=3.,r=.9,col='#e6d6bd',e=.85):
        """dust cloud growing from p, t from the bang"""
        if not 0<t<2.6:return None
        q=1-math.exp(-3.2*t);return dhund([((p[0]+math.cos(i*2.4)*R*q*(.35+.65*(i%5)/4),p[1]+math.sin(i*2.4)*R*.5*q,p[2]+R*.16*(i%4)*q+.25*r),r*(.45+.55*q)*(1-.4*t/2.6)*(.7+.1*(i%4))) for i in range(n)],col,e)
    def log_(s,L,P0,f=None,q=None,h=PI,t=0.,sfx=''):
        """a group: L names, P0 places; f and q may be functions of the number"""
        o=[]
        for i,(n,p) in enumerate(zip(L,P0)):o.append((n+sfx,(q(i) if callable(q) else q or khada(t,i)),(f(i) if callable(f) else f or face('normal')),p,h(i) if callable(h) else h))
        return o
    def tex(s,im,tx,c_,w,h,R=np.eye(3)):
        """flat picture on a rectangle with the centre c_, R turns it (front toward -y)"""
        c_=np.asarray(c_,float);Q=[c_+R@np.array(v) for v in((-w/2,0,h/2),(w/2,0,h/2),(w/2,0,-h/2),(-w/2,0,-h/2))];return im if min(s.dz_(q) for q in Q)<.12 or float((np.asarray(s.C['eye'],float)-c_)@(R@np.array([0,-1.,0])))<.05 else chipka(s,im,tx,Q)
    def naak_lal(s,im,name,k=1.):
        """the red nose of a cold, drawn on the face itself"""
        T_=s.T[name];J,R,hc=T_.J,T_.HR,T_.hcx;fw=s.C['M'][2,:3].astype(float);rt=nz(np.cross(fw,(0,0,1)));up=np.cross(rt,fw);v=J['Rh']@V(0,math.cos(-.17),math.sin(-.17));H,W=im.shape[:2]
        if float(v@fw)>.15 or not 3<R<4*W:return im
        x,y=hc[0]+float(v@rt)*R,hc[1]-float(v@up)*R;sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(sf);c.translate(x,y);c.scale(R*.095*k,R*.075*k);[(c.new_path(),c.arc(a,b,r,0,7),c.set_source_rgb(*q),c.fill()) for a,b,r,q in((0,0,1.,(.96,.42,.50)),(-.3,-.35,.30,(1.,.80,.84)))];sf.flush();A=np.ndarray((H,W,4),np.uint8,sf.get_data()).astype('f4');al=A[...,3:]/255;return (im*(1-al)+A[...,2::-1]).clip(0,255).astype(np.uint8)
    def chalk_(s,im,text,c_,w,h,W=900,H=300,size=170):
        """chalk words on a board, without a background"""
        m=np.zeros((H,W,3),np.uint8);likho_(m,text,W/2,H/2,size,(255,255,255));a=s.tex(np.zeros_like(im),m,c_,w,h).astype('f4')/255*.95;return (im*(1-a)+np.array([248,246,232])*a).astype(np.uint8)
    def boo(s,p,R=np.eye(3),k=1.):return s.kb_.at(p,R,k)
    def ped(s,t,p=(-2.6,2.30,5.6)):return s.pkh.at(p,Ry(t*.5))
    def chakki_gate(s,o=0.):return s.gate((-2.6,2.33),o,'#8a4a2c')
def setup_t(D):return setup_lines(D)

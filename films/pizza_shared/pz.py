"""Pizza film: cast, props and helpers shared by the three parts."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'watchman_shared'))
from kit5 import *
import kit5 as _k5
RED='#e5383b'
def pcast():
    P=dict(n0=Toon('n0',size=.46,head=1.22,top='sweater',top_col='#8fd0ff',trim='#ffffff',bottom='pyjama',bottom_col='#8fd0ff'))
    for a,sz,hd in((5,.62,1.10),(6,.66,1.08),(8,.72,1.06),(9,.76,1.04),(11,.80,1.02),(15,.92,1.)):
        P[f'n{a}']=Toon(f'n{a}',size=sz,head=hd);P[f'n{a}a']=Toon(f'n{a}a',size=sz,head=hd,trim='#2f9e4f',acc=('apron',));P[f'n{a}h']=Toon(f'n{a}h',size=sz,head=hd,trim='#2f9e4f',acc=('apron',),hat='topi',hat_col='#ffffff')
    P['n15t']=Toon('n15t',size=.92,hat='topi',hat_col='#ffffff')
    P['n15j']=Toon('n15j',size=.92,top='jacket',top_col=RED,inner='#ff9f1c',trim='#ffffff')
    P['n11p']=Toon('n11p',size=.80,head=1.02,top='shirt',top_col='#ffb84d',pattern='dhari_khadi',pat_col='#ffffff',bottom='pyjama',bottom_col='#ffb84d')
    G_=dict(size=1.08,hair='side',hair_col='#e6e0f0',age='boodha',bottom='suit',bottom_col='#4d5f78',mooch='badi',mooch_col='#d3cce2',shoe='#5f3d22',wide=1.12)
    P['gino']=Toon('gino',top='shirt',top_col='#fff6ec',trim=RED,acc=('apron',),hat='topi',hat_col='#ffffff',**G_);P['ginon']=Toon('ginon',top='shirt',top_col='#fff6ec',trim=RED,acc=('apron',),**G_)
    P['ginoc']=Toon('ginoc',top='shirt',top_col='#fff6ec',trim=RED,**G_)
    P['ginoy']=Toon('ginoy',size=1.10,hair='side',hair_col='#2a1a3e',top='jersey',top_col=RED,trim='#ffffff',bottom='suit',bottom_col='#33304a',mooch='badi',mooch_col='#2a1a3e',wide=1.28)
    P['ruby']=Toon('ruby',size=.90,hair='ponytail',hair_col='#c23b22',top='jacket',top_col='#2f9e6f',inner='#fff1d6',trim='#ffffff',bottom='jeans',bottom_col='#33405e',lash=True)
    P['dib']=Toon('dib',size=.88,hair='side',hair_col='#5a4632',top='suit',top_col='#a07a4a',inner='#ffffff',trim='#5a3524',bottom='suit',bottom_col='#a07a4a',shoe='#5a3524',mooch='chhoti',mooch_col='#5a4632',hat='hat',hat_col='#6b4a30',glasses='#33304a')
    P['nurse']=Toon('nurse',size=1.,hair='juda',hair_col='#7a3a14',top='tshirt',top_col='#7fd6cf',trim='#ffffff',bottom='suit',bottom_col='#7fd6cf',hat='topi',hat_col='#ffffff',lash=True)
    P['kow']=Toon('kow',size=.88,hair='afro',hair_col='#efeaf8',age='boodha',top='sweater',top_col='#9a6bd0',trim='#ffffff',bottom='skirt',bottom_col='#5a4a8a',glasses='#e5383b',lash=True)
    P['pil']=Toon('pil',hair='chhote',hair_col='#5a3524',top='shirt',top_col='#ffffff',trim='#33405e',bottom='suit',bottom_col='#22366e',mooch='chhoti',hat='cap',hat_col='#22366e')
    P['cap']=Toon('cap',size=1.06,hair='spiky',hair_col='#f2c14e',top='jersey',top_col='#2f6fe0',trim='#ffffff',bottom='shorts',bottom_col='#ffffff',wide=1.28)
    P['bibi']=Toon('bibi',hair='bowl',hair_col='#7a3a14',top='shirt',top_col='#57b5a0',bottom='skirt',bottom_col='#33405e',lash=True);P['bhai']=Toon('bhai',size=1.02,hair='curly',hair_col='#2a1a3e',top='sweater',top_col='#ffc21a',trim='#ffffff',bottom='jeans');P['chacha']=Toon('chacha',size=1.02,hair='ganja',hair_col='#8d86a0',top='jacket',top_col='#7a5bb0',inner='#ffffff',mooch='badi',mooch_col='#8d86a0');P['lili']=Toon('lili',size=.98,hair='lambe',hair_col='#3a1f14',top='tshirt',top_col='#ff8fa3',bottom='skirt',bottom_col='#4a4668',lash=True)
    P['tw1']=Toon('tw1',size=.56,head=1.1,hair='choti',hair_col='#c8643c',top='frock',top_col='#ffd23a',lash=True);P['tw2']=Toon('tw2',size=.56,head=1.1,hair='bowl',hair_col='#c8643c',top='tshirt',top_col='#7bc950',bottom='shorts',bottom_col='#33405e')
    P['tuba']=Toon('tuba',size=1.02,hair='chhote',hair_col='#33304a',top='jacket',top_col='#d1335b',inner='#ffffff',trim='#ffcf3a',bottom='suit',bottom_col='#33304a',hat='cap',hat_col='#d1335b',wide=1.15,badge='#ffcf3a')
    for i,(cl,hr,hc_) in enumerate((('#2f9e8f','curly','#7a3a14'),('#7a5bb0','chhote','#2a1a3e'),('#2f7de0','ponytail','#f2c14e'))):P[f'run{i}']=Toon(f'run{i}',size=.98+.03*i,hair=hr,hair_col=hc_,top='tshirt',top_col=cl,trim='#ffffff',acc=('apron',),hat='topi',hat_col='#ffffff',lash=i==2)
    sc=dict(top='school',top_col='#ffffff',trim='#2f7dc0')
    P['kid1']=Toon('kid1',size=.90,hair='choti',lash=True,bottom='skirt',bottom_col='#2c3a86',**sc);P['kid2']=Toon('kid2',size=.92,hair='bowl',hair_col='#7a3a14',bottom='suit',bottom_col='#2c3a86',**sc);P['kid3']=Toon('kid3',size=.92,hair='curly',hair_col='#2a1a3e',top='sweater',top_col='#ff6f91',trim='#ffffff');P['teacher']=Toon('teacher',hair='juda',hair_col='#4a3a66',top='shirt',top_col='#ff8fa3',bottom='skirt',bottom_col='#4a4668',lash=True,glasses='#33304a')
    return P
# ------------------------------------------------------------------ dough, pizza, boxes
def aata():
    """practice dough, 1 = radius; sits on the origin"""
    T=Thing();T.ball(0,0,.74,1.,'#f3dfb4',sub=5,sq=(1.04,1.04,.76),rough=.035,f=1.6);r=np.random.default_rng(2)
    for i in range(16):a=r.uniform(0,6.28);e=r.uniform(.25,1.2);T.ball(math.cos(a)*math.cos(e)*1.02,math.sin(a)*math.cos(e)*1.02,.74+.745*math.sin(e),r.uniform(.05,.12),'#fffaf0',sub=2,sq=(1,1,.35))
    return T
def roti():
    """flat dough, radius 1"""
    T=Thing();T.cyl(0,0,0,.95,.07,'#f3dfb4',n=40,bevel=.02);T.tube([(math.cos(a)*.93,math.sin(a)*.93,.055) for a in np.linspace(0,2*PI,41)],.065,'#f8e9c6',9);r=np.random.default_rng(3);[T.cyl(r.uniform(-.6,.6),r.uniform(-.6,.6),.068,r.uniform(.05,.11),.004,'#fffaf0',n=12) for _ in range(9)];return T
def pizza(seed=2):
    """radius 1"""
    T=Thing();T.cyl(0,0,0,.95,.05,'#e0a75a',n=44,bevel=.01);T.cyl(0,0,.045,.86,.02,'#e5533d',n=40);T.cyl(0,0,.060,.81,.02,'#ffd257',n=40);T.tube([(math.cos(a)*.92,math.sin(a)*.92,.055) for a in np.linspace(0,2*PI,45)],.085,'#dd9b48',9);r=np.random.default_rng(seed)
    for i in range(9):a=i*2.4;q=.20+.55*((i+.5)/9)**.6;T.cyl(math.cos(a)*q,math.sin(a)*q,.076,.125,.018,'#d6433b',n=20,bevel=.005);T.cyl(math.cos(a)*q,math.sin(a)*q,.092,.095,.004,'#e8604f',n=18)
    [T.ball(r.uniform(-.55,.55),r.uniform(-.55,.55),.085,.045,'#3f9e3a',sub=2,sq=(1.3,.8,.4)) for _ in range(9)];[T.box(0,0,.079,1.62,.018,.004,'#d9a53a',bevel=0,rz=i*PI/4) for i in range(4)];return T
def dabba(khula=False):
    """pizza box .56 wide, .075 high"""
    T=Thing();c_='#e8c795';T.box(0,0,0,.56,.56,.075,c_,bevel=.008);T.box(0,-.282,.045,.565,.006,.012,'#b98a55',bevel=0);T.cyl(0,0,.075,.17,.004,RED,n=28);T.cyl(0,0,.079,.125,.003,'#fff6e6',n=24);T.cyl(0,0,.081,.085,.003,'#2f9e4f',n=20);T.box(0,-.283,.012,.20,.006,.030,RED,bevel=0);return T
def kot_lal():
    """the red delivery jacket, held up by the collar at the origin; front toward -y"""
    T=Thing();c_=RED;d_='#b8262c';w_='#ffffff'
    for i in range(5):w=.52+.018*i;T.box(0,0,-.17-.135*i,w,.13,.16,c_,'cloth',.035)
    T.box(0,-.068,-.70,.022,.012,.62,'#ffcf3a',bevel=.003);T.box(0,0,-.745,.60,.14,.06,w_,'cloth',.02)
    for q in(-1,1):T.tube([(q*.24,0,-.08),(q*.37,-.02,-.34),(q*.39,-.03,-.60)],.088,c_,10,'cloth');T.tube([(q*.39,-.03,-.585),(q*.39,-.03,-.65)],.092,w_,10,'cloth');T.box(q*.15,-.072,-.58,.15,.012,.13,d_,'cloth',.01);T.tube([(q*.285,-.05,-.12),(q*.40,-.10,-.34),(q*.42,-.11,-.56)],.018,w_,6)
    T.tube([(-.13,-.02,-.02),(0,.05,.01),(.13,-.02,-.02)],.05,d_,8,'cloth');T.cyl(.15,-.078,-.27,.060,.012,w_,axis='y',n=22);T.cyl(.15,-.086,-.27,.042,.008,'#2f9e4f',axis='y',n=20);return T
# ------------------------------------------------------------------ the dog
def kutta():
    """Pepperoni: small brown dog, foot at the origin, looks toward -y"""
    T=Thing();c_='#c9763a';w_='#fff1dc';d_='#8a4a22'
    T.ball(0,.10,.25,.19,c_,sub=4,sq=(.92,1.35,.86));T.ball(0,-.10,.22,.13,w_,sub=3,sq=(.9,.7,1.));T.ball(0,-.17,.50,.185,c_,sub=4,sq=(1.02,.95,.95));T.ball(0,-.315,.445,.095,w_,sub=3,sq=(1.1,1.05,.78));T.ball(0,-.415,.480,.036,'#1a1030',sub=3,sq=(1.25,.8,.85))
    for q in(-1,1):
        T.ball(q*.185,-.13,.50,.085,d_,sub=3,sq=(.45,.85,1.55));T.ball(q*.075,-.325,.555,.030,'#1a1030',sub=3,sq=(.8,.5,1.15));T.ball(q*.068,-.342,.566,.009,'#ffffff',sub=2)
    T.ball(0,-.18,.66,.07,w_,sub=3,sq=(.6,1.4,.5));T.tube([(math.cos(a)*.125,-.115+math.sin(a)*.115,.345) for a in np.linspace(0,2*PI,22)],.022,RED,8);T.ball(0,-.245,.325,.030,'#ffcf3a',sub=2);T.tube([(-.035,-.395,.405),(0,-.405,.395),(.035,-.395,.405)],.007,'#1a1030',5);return T
def taang():
    """one dog leg, hip at the origin, hangs down .20, paw toward -y"""
    T=Thing();T.ball(0,0,-.01,.066,'#c9763a',sub=3,sq=(.8,1.05,1.));T.cyl(0,0,-.17,.048,.17,'#c9763a',n=14,bevel=.01);T.ball(0,-.03,-.165,.058,'#fff1dc',sub=3,sq=(.95,1.25,.62));return T
def dum():
    """tail, root at the origin"""
    T=Thing();T.tube([(0,0,0),(0,.07,.09),(0,.07,.19),(0,.02,.27)],.032,'#c9763a',9);T.ball(0,.015,.28,.038,'#fff1dc',sub=2);return T
# ------------------------------------------------------------------ the big wheel
WR=6.2;CP=4.46;CB=12;CCOL=('#e5383b','#ffc21a','#2f7de0','#2f9e8f','#ff8a2a','#8e5fc0')
def pahiya_bara(ys=(-.62,.62)):
    """rim, spokes, bulbs; centre at the origin, plane x-z, 1.5 deep"""
    T=Thing();A=np.linspace(0,2*PI,73)
    for y in ys:
        for R,w,c_ in((WR,.115,'#ffffff'),(WR*.72,.07,'#ffd23a')):T.tube([(math.cos(a)*R,y,math.sin(a)*R) for a in A],w,c_,8)
        for i in range(CB):
            a=(i+.5)*2*PI/CB;b=a+PI/CB;T.tube([(math.cos(a)*.5,y,math.sin(a)*.5),(math.cos(a)*WR,y,math.sin(a)*WR)],.065,(RED,'#ffffff')[i%2],7);T.tube([(math.cos(a)*WR*.72,y,math.sin(a)*WR*.72),(math.cos(b)*WR,y,math.sin(b)*WR)],.035,'#ffffff',6);[T.ball(math.cos(a)*q[0],y+.10,math.sin(a)*q[0],q[1],q[2],sub=2,em=q[3]) for q in((WR,.13,'#fff1a8',.7),(WR*.72,.10,'#ff9fb8',.5)) if y>0]
        T.cyl(0,y-.12,0,.85,.24,RED,axis='y',n=36,bevel=.04);T.cyl(0,y+(-.14 if y<0 else .14),0,.55,.08,'#ffd23a',axis='y',n=30,bevel=.02)
    T.cyl(0,-.9,0,.18,1.8,'#cfd6e2',axis='y',n=16);[T.tube([(math.cos(a)*WR,-.62,math.sin(a)*WR),(math.cos(a)*WR,.62,math.sin(a)*WR)],.05,'#cfd6e2',7) for a in (np.arange(CB))*2*PI/CB];return T
def cabin(col):
    """open gondola, hangs from the origin; floor at z -1.62; people stand at y .02, floor -1.55 -> seat"""
    T=Thing();T.box(0,0,-1.62,1.20,1.0,.10,col,bevel=.04);T.box(0,-.48,-1.55,1.20,.07,.46,col,bevel=.03);T.box(0,.48,-1.55,1.20,.07,.46,col,bevel=.03);[T.box(q*.57,0,-1.55,.07,1.0,.46,col,bevel=.03) for q in(-1,1)];T.box(0,-.525,-1.36,1.02,.02,.10,'#ffffff',bevel=0);[T.tube([(a*.54,b*.44,-1.15),(a*.54,b*.44,-.22)],.028,'#ffffff',7) for a in(-1,1) for b in(-1,1)];T.lathe(0,0,-.26,[(.80,0),(.70,.06),(.12,.32),(.0,.34)],col,n=16);T.tube([(0,-.6,0),(0,.6,0)],.045,'#cfd6e2',8);return T
def tikau():
    """the two legs of the stand; hub at the origin"""
    T=Thing();H_=WR+.9
    for y in(-1.15,1.15):[T.tube([(0,y,.1),(q*3.6,y*1.5,-H_)],.17,'#2f7de0',10) for q in(-1,1)];T.tube([(-1.9,y*1.27,-H_*.53),(1.9,y*1.27,-H_*.53)],.10,'#2f7de0',8);T.ball(0,y,.05,.34,'#ffd23a',sub=3)
    return T
def paich(k=1.):
    """a bolt"""
    T=Thing();T.cyl(0,0,.0,.05*k,.62*k,'#cfd6e2',axis='x',n=18);T.cyl(-.07*k,0,0,.105*k,.09*k,'#9fa8bd',axis='x',n=6);[T.cyl(.22*k+.05*i*k,0,0,.056*k,.018*k,'#8d98ad',axis='x',n=16) for i in range(8)];return T
def gaddha():
    """crater, radius 1, flat on the ground: raised dirt ring and dark inside"""
    T=Thing();T.cyl(0,0,.002,.80,.02,'#3a2233',n=30);r=np.random.default_rng(3);[T.ball(math.cos(a)*r.uniform(.84,.98),math.sin(a)*r.uniform(.84,.98),.04,r.uniform(.12,.20),('#a9743f','#8f5f33','#c08a50')[i%3],sub=2,sq=(1,1,.7),rough=.1) for i,a in enumerate(np.linspace(0,2*PI,30,endpoint=False))];return T
def daraar(n=9,seed=2,R=1.):
    """cracks in the ground"""
    T=Thing();r=np.random.default_rng(seed)
    for i in range(n):
        a=i*2*PI/n+r.uniform(-.2,.2);p=np.zeros(2);q=[(0,0,.012)]
        for j in range(5):a+=r.uniform(-.5,.5);p=p+np.array([math.cos(a),math.sin(a)])*R*r.uniform(.16,.26);q.append((*p,.012))
        T.tube(q,.018*R**.5,'#4a3040',4)
    return T
def topi_kagaz():
    """paper hat as an object"""
    T=Thing();n=26;P=lambda a,k,z:(math.cos(a)*.21*k,math.sin(a)*.14*k,z)
    for i in range(n):a,b=i*2*PI/n,(i+1)*2*PI/n;h=lambda u:.19+.03*math.cos(2*u);T.quads([P(a,1,0),P(b,1,0),P(b,1.05,h(b)),P(a,1.05,h(a))],[(0,1,2,3),(3,2,1,0)],'#ffffff')
    T.tube([P(a,1.01,.012) for a in np.linspace(0,2*PI,30)],.008,'#cfc8e0',6);return T
def apron3():
    """apron as an object, top edge at the origin, hangs down; front toward -y"""
    T=Thing();T.box(0,0,-.22,.24,.02,.22,'#2f9e4f','cloth',.008);T.box(0,0,-.66,.42,.022,.46,'#2f9e4f','cloth',.008);T.box(0,-.014,-.50,.20,.012,.12,'#268544','cloth',.004);[T.tube([(q*.21,0,-.24),(q*.38,.03,-.30),(q*.44,.02,-.44)],.012,'#2f9e4f',6) for q in(-1,1)];T.tube([(-.10,0,0),(0,.03,.13),(.10,0,0)],.012,'#2f9e4f',6);return T
def tarazu():
    """small kitchen scale"""
    T=Thing();T.box(0,0,0,.30,.26,.12,'#8fd0ff',bevel=.03);T.cyl(0,-.13,.065,.045,.012,'#ffffff',axis='y',n=20);T.cyl(0,0,.12,.025,.03,'#cfd6e2',n=12);T.cyl(0,0,.15,.17,.02,'#ffffff',n=28,bevel=.005);return T
def duck():
    T=Thing();T.ball(0,0,.14,.14,'#ffd23a',sub=4,sq=(.95,1.3,.85));T.ball(0,-.12,.31,.095,'#ffd23a',sub=3);T.ball(0,-.225,.295,.045,'#ff8a2a',sub=3,sq=(1.3,1.1,.45));[T.ball(q*.045,-.195,.335,.016,'#1a1030',sub=2) for q in(-1,1)];T.ball(0,.17,.20,.06,'#ffd23a',sub=3,sq=(.8,1.2,.8));return T
def takht(c,r):
    """clipboard in the hand"""
    ink=(.135,.02,.40);c.set_line_join(1)
    def R(x,y,w,h,co):c.rectangle(x*r,y*r,w*r,h*r);c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.18*r);c.stroke()
    R(-1.0,-3.1,7.6,6.2,(.62,.40,.22));R(-.4,-2.5,6.2,5.0,(1.,.99,.95));R(5.6,-1.1,1.1,2.2,(.75,.79,.88));c.set_line_width(.16*r);c.set_source_rgb(.6,.55,.75)
    for i in range(4):c.move_to((.7+i*1.15)*r,-1.8*r);c.line_to((.7+i*1.15)*r,1.7*r);c.stroke()
    c.set_line_cap(1)
    for w,co in((1.15,ink),(.85,(.95,.92,1.))):c.set_source_rgb(*co);c.set_line_width(w*r);c.move_to(-1.5*r,.9*r);c.line_to(.6*r,.35*r);c.stroke()
def ghadi(c,r):
    """stopwatch"""
    ink=(.135,.02,.40);c.rectangle(3.5*r,-.35*r,.9*r,.7*r);c.set_source_rgb(.8,.84,.9);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.16*r);c.stroke()
    for q,co in((1.75,(.85,.88,.94)),(1.3,(1,1,1))):c.new_path();c.arc(1.9*r,0,q*r,0,7);c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.16*r);c.stroke()
    c.set_source_rgb(.9,.22,.23);c.set_line_width(.24*r);c.move_to(1.9*r,0);c.line_to(2.9*r,.35*r);c.stroke()
def dibbi(c,r):
    """phone receiver"""
    ink=(.135,.02,.40);c.set_line_cap(1)
    for w,co in((1.3,ink),(1.0,(.90,.22,.23))):
        c.set_source_rgb(*co);c.set_line_width(w*r);c.move_to(-1.9*r,0);c.line_to(1.9*r,0);c.stroke()
        for q in(-1,1):c.arc(q*2.*r,.5*r,(.95 if w>1.1 else .78)*r,0,7);c.fill()
def bakri(col='#ffffff'):
    """goat, foot at the origin, looks toward -y"""
    T=Thing();h_='#c9b48c';T.ball(0,.12,.50,.24,col,sub=4,sq=(.85,1.4,.85));T.ball(0,-.32,.80,.14,col,sub=3,sq=(.9,1.25,1.));T.tube([(0,-.12,.60),(0,-.25,.74)],.10,col,10);T.ball(0,-.46,.75,.07,'#ffd9d0',sub=3,sq=(1,.8,.8));T.lathe(0,-.42,.54,[(.0,0),(.045,.12)],'#e8e0ea',n=10)
    for q in(-1,1):
        T.tube([(q*.05,-.28,.92),(q*.07,-.20,1.03),(q*.08,-.10,1.06)],.024,h_,7);T.ball(q*.15,-.27,.84,.06,col,sub=3,sq=(1.4,.6,.5));T.ball(q*.075,-.435,.835,.022,'#1a1030',sub=2);T.ball(q*.071,-.452,.843,.007,'#ffffff',sub=1)
        for y in(-.10,.34):T.cyl(q*.11,y,.06,.040,.34,col,n=12);T.cyl(q*.11,y,0,.045,.07,'#4a3a4a',n=12)
    T.ball(0,.44,.62,.06,col,sub=2);T.cyl(0,-.22,.66,.115,.03,'#e5383b',n=18);return T
def ghaas_gola():
    """round haystack bale, lies on its side, r .62"""
    T=Thing();T.cyl(0,-.5,.62,.62,1.0,'#f0c24a',axis='y',n=36,bevel=.04);[T.tube([(math.cos(a)*R,-.505,.62+math.sin(a)*R) for a in np.linspace(0,2*PI,30)],.020,'#c9962c',5) for R in(.50,.34,.18)];[T.tube([(math.cos(a)*.625,y,.62+math.sin(a)*.625) for a in np.linspace(0,2*PI,34)],.014,'#c9962c',5) for y in(-.25,.25)];return T
def haathi():
    """elephant, foot at the origin, looks toward -x"""
    T=Thing();c_='#9aa3c4';d_='#7f88ad';T.ball(.25,0,1.15,.75,c_,sub=4,sq=(1.35,.95,.95));T.ball(-.85,0,1.55,.50,c_,sub=4)
    for y in(-1,1):
        [T.cyl(x,y*.36,0,.20,.75,c_,n=18,bevel=.04) for x in(-.25,.85)];T.ball(-.70,y*.52,1.55,.42,d_,sub=4,sq=(.8,.22,1.05));T.ball(-1.22,y*.24,1.70,.05,'#1a1030',sub=2);T.lathe(-1.18,y*.22,1.12,[(.0,-.0),(.045,.18)],'#fff6e6',n=10)
    T.tube([(-1.22,0,1.45),(-1.48,0,1.15),(-1.55,0,.80),(-1.75,0,.62)],.12,c_,10);T.tube([(1.25,0,1.35),(1.42,0,1.05)],.03,d_,6);return T
def mezpar():
    """judge's table, 1.3 wide, top z .74, white cloth with a red edge"""
    T=Thing();T.box(0,0,.70,1.3,.70,.04,'#ffffff','cloth',.01);T.box(0,-.345,.28,1.3,.012,.44,'#ffffff','cloth',0);[T.box(q*.645,0,.28,.012,.70,.44,'#ffffff','cloth',0) for q in(-1,1)];T.box(0,-.353,.28,1.3,.006,.06,RED,bevel=0);[T.box(a*.58,b*.28,0,.06,.06,.70,'#a8713f','wood',.01) for a in(-1,1) for b in(-1,1)];return T
def khoonti():
    """coat stand with a crossbar; the jacket hangs at (0,-.05,1.60)"""
    T=Thing();T.cyl(0,0,0,.30,.05,'#a8713f','wood',n=26);T.cyl(0,0,.04,.030,1.72,'#a8713f','wood',n=12);T.ball(0,0,1.78,.05,'#ffcf3a',sub=3);T.tube([(-.24,0,1.52),(0,0,1.60),(.24,0,1.52)],.022,'#a8713f',8);return T
def buddhi():
    """pink cotton candy cart, the pink cloud's centre at z 1.55"""
    T=Thing();T.box(0,0,.35,1.2,.7,.55,'#ff9fd0',bevel=.05);T.box(0,0,.88,1.3,.8,.06,'#ffffff',bevel=.02);T.cyl(0,0,.94,.45,.14,'#cfd6e2',n=30,bevel=.02);[T.ball(.30*math.cos(i*2.1),.22*math.sin(i*2.1),1.36+.16*S_(i*1.7),.30,('#ffb3da','#ff9fd0','#ffc6e4')[i%3],sub=3,rough=.10) for i in range(8)];[T.cyl(q*.45,-.37,.22,.22,.06,'#ffffff',axis='y',n=24) for q in(-1,1)];return T
def tuba3():
    T=Thing();c_='#ffcf3a';T.lathe(0,0,.62,[(.07,0),(.10,.18),(.20,.34),(.36,.44)],c_,n=24);T.tube([(0,0,.64),(0,0,.12),(.12,0,0),(.26,0,.12),(.26,0,.45),(.15,0,.55),(.05,-.02,.42),(-.12,-.10,.55)],.055,c_,10);return T
# ------------------------------------------------------------------ pictures on the screen
def lid_card(a,b,c_=None,W=600,H=600,red=False):
    """lid of a pizza box: day, number, two words"""
    im=np.full((H,W,3),(232,199,149),np.uint8);cv2.rectangle(im,(18,18),(W-19,H-19),(246,224,184),-1);cv2.rectangle(im,(18,18),(W-19,H-19),(185,138,85),5);r=np.random.default_rng(1)
    for q in range(5):cv2.circle(im,(int(r.uniform(60,W-60)),int(r.uniform(60,H-60))),int(r.uniform(14,34)),(240,212,166),-1,cv2.LINE_AA)
    I=(62,46,110);F_=cv2.FONT_HERSHEY_SIMPLEX
    def tx(t,y,h,col,th):
        sc=h/22.;w=cv2.getTextSize(t,F_,sc,th)[0][0];k=min(1,(W-90)/w);w*=k;cv2.putText(im,t,(int((W-w)/2),int(y+h*.36*k)),F_,sc*k,col,max(2,int(th*k)),cv2.LINE_AA)
    tx(a,140,66,I,13);b and tx(b,300 if c_ else 350,120,I,24);c_ and tx(c_,480 if b else 360,92 if b else 170,(214,40,60),17 if b else 34);return im
def ginti(im,day,lb,t=9.,x=1640,y=150,k=1.):
    """little counter card on the picture: day and weight"""
    u=float(back(t/.25)) if t<.25 else 1.;tex=np.full((190,520,3),(255,250,238),np.uint8);cv2.rectangle(tex,(0,0),(520,66),(214,40,60),-1);likho_(tex,f'DAY {day:,}',260,36,44);likho_(tex,f'{lb:,} LB',260,128,82,(52,34,96));return nishan(im,tex,x,y,max(20,360*k*u))
def neem(im,text,x,y,w,t=9.,bg=(214,40,60),col=(255,255,255),H=120):
    """small flat label"""
    W=int(60+len(text)*52);tex=np.full((H,W,3),bg,np.uint8);likho_(tex,text,W/2,H/2,62,col);u=float(back(t/.22)) if t<.22 else 1.;return nishan(im,tex,x,y,max(20,w*u))
def dhund(L,col='#ffffff',e=.55):
    """soft bright puffs"""
    q=puff(L,col)
    if q is not None:q[1][:,3]=e
    return q
def baithe(t,z=.32,claps=None):
    """a guest on a chair; claps = time: claps the hands in front of the chest"""
    q=baitha(t,z)
    if claps is not None:k=abs(S_(claps*9));q.update(hL=dict(p=(-.03-.12*k,.32,.70),hand='flat',dir=(.2,.4,1),z='top'),hR=dict(p=(.03+.12*k,.32,.70),hand='flat',dir=(-.2,.4,1),z='top'))
    return q
def roshan(T,e=.4):
    """the same thing with an own soft light, so that it stays bright indoors"""
    a=list(T.done());a[5]=np.maximum(a[5],e);T._a=tuple(a);return T
def barish(t,n=60,snow=False,box=(-4,4,-1.1,2),z=4.2,seed=1):
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        x,y,p=r.uniform(box[0],box[1]),r.uniform(box[2],box[3]),r.uniform(0,z);v=1.1 if snow else 7.;zz=(p-v*t)%z;L.append(((x+(.25*S_(t*1.5+i) if snow else 0),y,zz),(.040,.040,.040) if snow else (.006,.006,.20),(.4*i,.3*i,.1*i) if snow else (0,0,.1*i)))
    q=tukde(L,('#ffffff','#eaf2ff') if snow else ('#bfe0ff','#dcefff'));q[1][:,3]=.7;return q
# ------------------------------------------------------------------ base
class PB(Base5):
    AP=None
    def people(s):
        s.gates={};s._bt={};s.ring=None;s.kapra=kapra()
        s.aa=aata();s.ro=roti();s.pz=pizza();s.db_=dabba();s.jk=kot_lal();s.ku=kutta();s.du=dum();s.tg=taang();s.wh=pahiya_bara();s.whb=pahiya_bara((.62,));s.pas=False;s.cbn=[cabin(q) for q in CCOL];s.tk=tikau();s.pc_=paich();s.gd=gaddha();s.dr_=daraar();s.th=topi_kagaz();s.ap=apron3();s.tz=tarazu();s.dk_=duck();s.tb_=tuba3();s.gt=bakri();s.gt2=bakri('#c98a5a');s.hay=ghaas_gola();s.mz=mezpar();s.kh_=khoonti();s.cc=buddhi()
        [roshan(a,e) for a,e in((s.aa,.42),(s.ro,.42),(s.pz,.36),(s.db_,.30),(s.jk,.28),(s.ku,.32),(s.du,.32),(s.tg,.32),(s.th,.45),(s.ap,.40),(s.tz,.35),(s.dk_,.4),(s.tb_,.3),(s.wh,.25),(s.pc_,.3))];[roshan(a,.25) for a in s.cbn]
        s.shoe=joota();return pcast()
    def dough(s,p,r,R=np.eye(3),flat=1.):
        """ball of dough, foot at p"""
        if flat==1.:return s.aa.at(p,R,r)
        v,a=s.aa.at((0,0,0),R,r);v=v.copy();v[:,:,2]*=flat;v[:,:,:2]*=1+.75*(1-flat);v[:,:,:3]+=np.asarray(p,float);return v,a
    def dog(s,p,h=PI,t=0.,k=1.,hop=0.,pitch=0.,run=0.,fold=0.,ph=None):
        """h like the people: PI looks toward -y. run 0..1: legs gallop; fold 0..1: legs drawn up in a jump; pitch turns the body about the front paws, the paws stay on the ground"""
        a_=(ph if ph is not None else t*3.2)*2*PI;bob=.035*run*abs(S_(a_))*k;hop=hop+bob
        R=Rz(h-PI)@Rx(pitch);p=np.array([p[0],p[1],(p[2] if len(p)>2 else 0)+hop],float);R0=Rz(h-PI);L=[s.ku.at(p,R,k),s.du.at(p+R@np.array([0,.33,.33])*k,R@Ry(.6*S_(t*16)),k)]
        for i,(x,y) in enumerate(((-.095,-.08),(.095,-.08),(-.095,.27),(.095,.27))):
            f=y<0;q=run*(.85*S_(a_+(0 if f else 2.6)+(.35 if x>0 else 0)))+fold*(-.95 if f else .95);hip=p+R@np.array([x,y,.205])*k;sc=min(max((hip[2]-p[2]-.005)/(.215*k),.45),2.) if run==0 and fold==0 and pitch else 1.;L.append(s.tg.at(hip,R0@Rx(q)@np.diag([1.,1.,sc]),k*(1-.10*fold)))
        return L
    def tower(s,p,n,lean=0.,h=0.,k=1.,phase=0.):
        """n pizza boxes on each other, foot at p; lean bends the tower toward +x"""
        L=[]
        for i in range(n):u=i/max(n,1);L.append(s.db_.at((p[0]+lean*u*u*n*.075*k*2.2+.012*S_(i*2.3+phase),p[1],p[2]+i*.076*k),Rz(h+.10*S_(i*1.7))@Ry(lean*u*.9),k))
        return L
    def wheel(s,c_,a,lean=0.,piv=None,cab=True,skip=()):
        """big wheel, hub at c_, turned by a (positive: rolls toward +x), the whole thing leaning by lean around piv. returns props"""
        c_=s.hub(c_,lean,piv);L=[(s.whb if s.pas else s.wh).at(c_,Ry(a+lean))]
        if cab:
            for i in range(CB):
                if i not in skip:L.append(s.cbn[i%6].at(s.cpos(c_,a+lean,i),Ry(.10*S_(s.now*3+i))))
        return L
    def hub(s,c_,lean=0.,piv=None):
        c_=np.asarray(c_,float)
        if not lean:return c_
        p=np.asarray(piv if piv is not None else (c_[0],c_[1],c_[2]-WR),float);return p+Ry(lean)@(c_-p)
    def cpos(s,c_,a,i):b=i*2*PI/CB-a;return np.array([c_[0]+math.cos(b)*CP,c_[1],c_[2]+math.sin(b)*CP])
    WHO={0:('gino',),2:('tw1','bibi','tw2'),4:('chacha',),6:('tuba',),8:('bhai','lili'),10:('kid3',)}
    def log(s,c_,a,lean=0.,piv=None,f=None,only=None,g=None):
        """the people in the cabins"""
        c_=s.hub(c_,lean,piv);L=[];t=s.now
        for i,W_ in s.WHO.items():
            if only is not None and i not in only:continue
            p=s.cpos(c_,a+lean,i)
            for j,n in enumerate(W_):
                x=(j-(len(W_)-1)/2)*(.34 if len(W_)==2 else .36);q={**baitha(t+j),'air':1,'fL':dict(p=(-.10,.10,.36)),'fR':dict(p=(.10,.10,.36)),'hL':dict(p=(-.30,.22,.86 if s.T[n].size>.7 else .9),hand='open',dir=(-.3,.3,1),z='top'),'hR':dict(p=(.30,.22,.86 if s.T[n].size>.7 else .9),hand='open',dir=(.3,.3,1),z='top')};L.append((n,{**q,**((g or {}).get(n,{}))},(f or {}).get(n,face('hairan',mouth='shout',k=.9)),(p[0]+x,p[1]-.05,p[2]-1.55+(.30 if s.T[n].size<.7 else -.24 if n=='gino' else 0)),PI))
        return L
    def kutta_c(s,c_,a,lean=0.,piv=None):
        p=s.cpos(s.hub(c_,lean,piv),a+lean,0);return s.dog((p[0]+.30,p[1]+.06,p[2]-1.50),PI,s.now,.9)
    def pop3(s,im,p,t,r=320,seed=2):return FX.pop(im,*s.px(p),t,r,seed) if 0<=t<.6 else im
    # -------------------------------------------------------------- the pizzeria
    DW=(3.83,2.93);JH=(2.35,2.80,1.92)
    def std(s,o=0.,jk=True,hole=False):
        """door and red jacket of the pizzeria"""
        L=s.gate(s.DW,o,'#2f9e4f')
        if jk:L.append(s.jk.at(s.JH,k=1.12))
        return L
    def pi(s,t,W,H,keys,A,props=(),L='ghar_din',o=0.,jk=True,**k):return s.go(t,W,H,'pizzeria',L,keys,A,s.std(o,jk)+list(props),**k)
    def nose(s,im,name,k=1.,pop=9.):
        """dot of flour on the nose, drawn on the face itself"""
        T_=s.T[name];J,R,hc=T_.J,T_.HR,T_.hcx;fw=s.C['M'][2,:3].astype(float);rt=nz(np.cross(fw,(0,0,1)));up=np.cross(rt,fw);v=J['Rh']@V(0,math.cos(-.17),math.sin(-.17));H,W=im.shape[:2]
        if float(v@fw)>.15 or not 3<R<4*W:return im
        x,y=hc[0]+float(v@rt)*R,hc[1]-float(v@up)*R;sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(sf);q=float(back(min(pop/.2,1)))*k;c.save();c.translate(x,y);c.scale(R*.125*q,R*.100*q);[(c.new_path(),c.arc(a,b,r,0,7),c.set_source_rgb(.72,.66,.84),c.fill()) for a,b,r in((0,0,1.18),(-.7,.35,.62),(.75,.25,.6))];[(c.new_path(),c.arc(a,b,r,0,7),c.set_source_rgb(1,1,1),c.fill()) for a,b,r in((0,0,1.),(-.7,.35,.46),(.75,.25,.44))];c.restore();sf.flush();A=np.ndarray((H,W,4),np.uint8,sf.get_data()).astype('f4');al=A[...,3:]/255;return (im*(1-al)+A[...,2::-1]).clip(0,255).astype(np.uint8)
    def blow(s,t,p,n=8,r=.10):return dhund([(np.asarray(p)+[math.cos(i*2.4)*t*(.5+.1*i),math.sin(i*2.4)*t*.4,t*.35*(i%3)],r*math.exp(-3*t)*(1-.05*i)) for i in range(n)],'#fffaf0') if 0<t<1.2 else None
def gun(t,k=1.,z=.80,f=.50,w=.10):
    """kneads the dough on the counter"""
    a=.05*S_(t*7)*k;return {**khada(t),'lean':.10+.05*S_(t*7)*k,'hL':dict(p=(-w,f+a,z),hand='flat',dir=(.4,.6,0),z='top'),'hR':dict(p=(w,f-a*.6,z),hand='flat',dir=(-.4,.6,0),z='top'),'desk':1}
def hold2(t,z=.80,f=.36,w=.20,q=None):
    """both arms around something in front"""
    return {**(q or khada(t)),'hL':dict(p=(-w,f,z),hand='flat',dir=(.6,.5,.1),z='top'),'hR':dict(p=(w,f,z),hand='flat',dir=(-.6,.5,.1),z='top'),'desk':1}
def tray(t,q=None,z=1.32,side='R',x=.30,f=.06):
    """one flat hand up, carries something above the shoulder"""
    return {**(q or khada(t)),'h'+side:dict(p=(x if side=='R' else -x,f,z),hand='flat',dir=(1 if side=='R' else -1,.1,.05),z='top')}
setup_p=lambda D:setup_lines(D)

import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('spy_shared','town_shared','pizza_shared','watchman_shared')]
from sp import *
import importlib.util as _iu;_sp=_iu.spec_from_file_location('spy_script',os.path.join(os.path.dirname(_D),'spy_shared','script.py'));script=_iu.module_from_spec(_sp);_sp.loader.exec_module(script)
at,wt,_L=setup_t(_D);LINES=script.lines(3);NAAM='spy-3'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','sixty')),('a3',W_('n1','you')),('a4',W_('n1','the',3)),('b1',at('n2',-.15)),('b2',W_('n2','you')),('b3',at('k1',-.15)),
 ('c1',at('n3',-.15)),('c2',W_('n3',"it's",1)),('c3',W_('n3','behind')),('c4',W_('n3',"it's",2)),('c5',W_('n3',"they've")),('c6',W_('n3','and')),('c7',at('m1',-.15)),('c8',at('d1',-.15)),
 ('d1_',at('n4',-.15)),('d2_',W_('n4','she',1)),('d3_',W_('n4','she',2)),('d4_',W_('n4','he',2)),('d5_',W_('n4','they',1)),('d6_',W_('n4','they',2)),('d7_',W_('n4','they',3)),('d8_',W_('n4','and')),('d9_',W_('n4','they',4)),
 ('e1',at('n5',-.15)),('e2',W_('n5','two')),('e3',W_('n5','six')),('e4',at('m2',-.15)),('e5',at('d2',-.15)),('f1',at('n6',-.15)),('f2',W_('n6','and',1)),('f3',W_('n6','nose')),('f4',W_('n6','and',2)),
 ('g1_',at('n7',-.15)),('g2_',W_('n7','then')),('g3_',W_('n7','six')),('g4_',W_('n7','and')),('g5_',_L['n7'][1]+.12),('h1',at('m3',-.15)),('h2',at('d3',-.15)),('h3',at('n8',-.15)),('h4',W_('n8','and')),('h5',at('n9',-.15)),('h6',W_('n9','you',2)),('h7',_L['n9'][1]+.15),
 ('i1',at('n10',-.2)),('i2',W_('n10','sixty')),('i3',W_('n10','nobody')),('i4',at('d4',-.35)),('i5',at('m4',-.25)),('i6',at('d5',-.15)),('i7',at('m5',-.2)),('i8',at('d6',-.15)),('i9',at('m6',-.15)),
 ('j1',at('n11',-.2)),('j2',W_('n11','very')),('j3',at('p1',-.2)),('j4',at('n12',-.15)),('j5',W_('n12',"he's",2)),('j6',W_('n12','and')),('j7',at('v1',-.15)),('j8',W_('v1','the',1)),('j9',W_('v1','and',2)),('j0',_L['v1'][1]+.1),
 ('k1_',at('n13',-.15)),('k2_',W_('n13','mom')),('k3_',W_('n13','and',2)),('l1',at('n14',-.15)),('l2',W_('n14',"mom's")),('l3',W_('n14','and',1)),('l4',W_('n14','and',2)),('l5',W_('n14','on')),('l6',W_('n14','over')),('l7',at('v2',-.2)),
 ('m1_',at('n15',-.15)),('m2_',W_('n15',"there's")),('m3_',W_('n15','and')),('m4_',at('v3',-.15)),('n1_',at('n16',-.15)),('n2_',W_('n16','and',1)),('n3_',at('m7',-.15)),
 ('o1',at('n17',-.15)),('o2',W_('n17','you',2)),('o3',W_('n17','you',3)),('o4',W_('n17','red')),('o5',W_('n17','blue')),('o6',at('v4',-.15)),('o7',at('n18',-.1)),
 ('p1_',at('n19',-.1)),('p2_',W_('n19','you')),('p3_',W_('n19','the',3)),('p4_',W_('n19','and',1)),('p5_',W_('n19','and',2)),('q1',at('v5',-.2)),('q2',W_('v5',"that's")),('q3',W_('v5','nothing')),('r1',at('n20',-.2)),('r2',W_('n20','mom',2)),('r3',W_('n20','and')),('r4',at('d7',-.15)),
 ('s1',at('n21',-.15)),('s2',W_('n21','you',2)),('s3',W_('n21',"it's",2)),('s4',W_('n21','and')),('s5',at('w2',-.35)),('s6',at('w2',.55)),
 ('t1',at('n22',-.12)),('t2',W_('n22','then',1)),('t3',W_('n22','then',2)),('t4',W_('n22','then',3)),('t5',W_('n22','one',1)),('t6',W_('n22','and',1)),('t7',W_('n22','holding')),('t8',W_('n22','so')),('t9',at('p2',-.2)),
 ('u1',at('n23',-.15)),('u2',W_('n23','dad')),('u3',W_('n23','they',1)),('v1_',at('n24',-.2)),('v2_',W_('n24','and',2)),('v3_',at('m8',-.2)),('v4_',at('d8',-.2)),('v5_',W_('d8','i',1)),('v6_',at('m9',-.15)),('w1_',at('n25',-.15)),('w2_',W_('n25','they')),
 ('x1',at('n26',-.2)),('x2',W_('n26',"there's")),('x3',W_('n26','and')),('x4',W_('n26',"they're",1)),('x5',W_('n26',"they're",2)),('x6',W_('n26','and',2)),
 ('y1',at('n27',-.2)),('y2',W_('n27',"mom's")),('y3',W_('n27',"dad's")),('y4',W_('n27',"it's")),('z1',at('n28',-.2)),('z2',at('n29',-.15)),('z3',W_('n29','she',1)),('z4',W_('n29','she',3)),('z5',W_('n29','and')),
 ('A1',at('g1',-.15)),('A2',W_('g1','i')),('A3',W_('g1','yes')),('A4',W_('g1','the',3)),('A5',at('k2',-.55))]
END_=264.52
SH=todo(SH,END_,_D,3.7)
PED=lambda c_,col:(np.abs(c_[:,0])<.56)&(np.abs(c_[:,1]-1.75)<.56)&(c_[:,2]>.012)&(c_[:,2]<1.2)
C=dict(**{'from':'chest'})
def brush(c,r):
    ink=(.135,.02,.40);c.rectangle(-1.2*r,-.3*r,6.2*r,.6*r);c.set_source_rgb(.31,.71,1.);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.16*r);c.stroke();c.rectangle(3.6*r,-1.15*r,1.5*r,.9*r);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ink);c.stroke()
class Kahani(SB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.mn_=minar_kaanch();s.mnf=[minar_kaanch(i,i+1) for i in range(12)];s.dh_=dhancha()
        T=Thing();T.box(0,0,0,1.75,.10,2.40,'#b9c3d6',bevel=.04);T.box(0,-.055,.14,1.5,.03,2.1,'#a3afc8',bevel=.03);[T.ball(a*.76,-.06,.25+j*.47,.045,'#7a849c',sub=2) for a in(-1,1) for j in range(5)];s.patl=Thing();s.patl=roshan(T,.16)
        T=Thing();T.box(0,0,0,1.5,.85,.30,'#5a639c',bevel=.05);T.box(0,-.44,.10,1.2,.02,.10,'#ffcf3a',bevel=0);s.chb=roshan(T,.16)
        T=Thing();T.box(0,2.4,.0,2.5,5.4,.045,'#15132e',bevel=0);[T.box(q*1.25,2.4,.0,.10,5.4,.07,'#ffcf3a',bevel=.01) for q in(-1,1)];[T.box(q*.6,2.4,.03,.08,5.4,.05,'#8d98c8',bevel=.01) for q in(-1,1)];s.ptr=roshan(T,.22)
        T=Thing();n=9
        for i in range(n):[T.tube([(-.8+i*.2,0,-.8+j*.2),(-.8+i*.2,0,-.6+j*.2)],.012,'#fff1d6',5) for j in range(n-1)];[T.tube([(-.8+j*.2,0,-.8+i*.2),(-.6+j*.2,0,-.8+i*.2)],.012,'#fff1d6',5) for j in range(n-1)]
        [T.ball(a*.8,0,b*.8,.045,'#8d98ad',sub=2) for a in(-1,0,1) for b in(-1,0,1) if a or b];s.jaal=roshan(T,.35)
        T=Thing();T.box(0,0,0,.28,.014,.18,'#8fd0ff',bevel=.006);T.box(-.07,-.009,.05,.09,.004,.09,'#ffffff',bevel=0);[T.box(.05,-.009,.04+.04*i,.11,.004,.012,'#33405e',bevel=0) for i in range(3)];s.crd=roshan(T,.4)
        T=Thing();T.tube([(0,0,.20),(0,0,.0),(.08,0,-.08),(.16,0,-.03),(.17,0,.05)],.024,'#cfd6e2',9);T.tube([(0,0,.0),(-.08,0,-.08),(-.16,0,-.03),(-.17,0,.05)],.024,'#cfd6e2',9);s.hk3=roshan(T,.35)
        T=Thing();T.tube([(0,0,.10),(0,0,-.02),(0,-.03,-.10),(0,-.12,-.12)],.045,'#ffffff',10,'cloth');T.tube([(0,0,.10),(0,0,.13)],.05,'#e5383b',10,'cloth');T.tube([(0,0,.03),(0,0,.055)],.047,'#e5383b',10,'cloth');s.mz_=roshan(T,.3)
        T=Thing();T.lathe(0,0,0,[(.405,-.27),(.362,-.17),(.338,-.05),(.325,.08),(.275,.20),(.17,.295),(.08,.328),(0,.335)],'#ffffff',n=40);T.lathe(0,0,0,[(.412,-.285),(.392,-.235)],'#ff5f7e',n=40);[T.ball(math.cos(a)*r,math.sin(a)*r,z,.030,'#ff8fa3',sub=2) for a,r,z in[(a0+.3*j,r0,z0) for j,(r0,z0) in enumerate(((.325,-.10),(.300,.08),(.205,.245))) for a0 in np.linspace(0,2*PI,(13,10,6)[j],endpoint=False)]];s.rus=roshan(T,.35)
        T=Thing();T.cyl(0,0,0,.055,.085,'#ffffff',n=20,bevel=.01);T.cyl(0,0,.075,.046,.006,'#a8713f',n=18);T.tube([(.05,0,.065),(.085,0,.05),(.05,0,.02)],.010,'#ffffff',6);T.cyl(0,0,-.012,.10,.012,'#ffb3c1',n=24);s.pya=roshan(T,.35)
        T=Thing();T.box(0,0,0,1.7,.95,.10,'#c8643c','cloth',.05);T.box(0,-.48,-.38,1.7,.05,.46,'#c8643c','cloth',.02);[T.ball(-.7+i*.28,-.30+.25*(i%2),.105,.05,'#ffd23a',sub=2,sq=(1,1,.25)) for i in range(6)];s.kmb=roshan(T,.15);return P
    # ------------------------------------------------ the hall
    BP=(-3.15,-2.50);MID=(0.,.30)
    def hall(s,t,W,H,keys,A,ex=(),leaf=0.,bag=True,plat=True,track=False,hr=True,gl=False,**k):
        """the glass hall; leaf: opening of the steel door; track: the floor is open, the pedestal is gone"""
        P=list(ex)+[s.patl.at((5.475,4.80,0),Rz(-leaf)@np.eye(3)) if False else s.patl.at(tuple(np.array([5.475,4.80,0])+Rz(leaf)@np.array([-.875,0,0])),Rz(leaf))]
        if leaf<.02:P+=[s.dl.at((4.6,4.72,1.02))]+([s.kb3.at((4.6,4.72,1.02),Ry(s.da))])
        if plat:P.append(s.chb.at((*s.BP,0)))
        if bag:P+=s.bag((*s.BP,.30))
        if track:k.setdefault('hide',PED);P.append(s.ptr.at((0,0,0)));hr=False
        return s.tr_(t,W,H,keys,A,P,d=hr,**k)
    da=0.
    def msk(s,t,f=None,q=None,p=None,h=PI):
        return s.baby(t,f,{'aage':-.34,**(q or {})},p or (s.BP[0],s.BP[1]+.02,.43),h,'b12',True)
    def a1(s,t,T,W,H):
        u=E3(t/2.6);im=s.sh_(t,W,H,[(0,((-16+5*u,-44+8*u,13+14*u),(0,0,20+4*u),58,-.03))],[],[s.dh_.at(),s.mn_.at()],free=True);return im
    def a2(s,t,T,W,H):
        z=3+29*min(t/T,1)**1.1;return s.sh_(t,W,H,[(0,((7.5,-15.5,z-1),(0,-4.,z+2.2),62,.06))],[],[s.dh_.at(),s.mn_.at()],free=True)
    def a3(s,t,T,W,H):
        w=wt('n1','head')-s.t0;u=float(back(min(max((t-w+.1)/.28,0),1)));return s.hall(t,W,H,[(0,((-2.85,-4.75,1.25),(-3.15,-2.5,.92),46,.03))],[s.msk(t,face('normal',eyes='dot',look=(.8*E3((t-w-.4)/.3),0)),{'hip':(0,zameen(0.)['hip'][1],zameen(0.)['hip'][2]-.60*(1-u)),'head':(-.3*E3((t-w-.4)/.3),0,0)})] if u>.05 else [],free=True)
    def a4(s,t,T,W,H):
        im=s.hall(t,W,H,[(0,((-.9+.3*t/T,-4.6+1.2*E3(t/T),1.5),(0,1.75,1.25),52-8*E3(t/T),-.03))],[]);x,y=s.px((0,1.75,1.45));return FX.sparkle(im,x+20,y-20,120+40*S_(t*4),.9)
    def b1(s,t,T,W,H):u=t/T;return s.hall(t,W,H,[(0,((-3.6+2.2*u,-5.2,.62),(.6+1.2*u,.5,.10),60,-.04))],[])
    def b2(s,t,T,W,H):return s.hall(t,W,H,[(0,((.55,-2.9,.55),(-.02,-.9,.06),40,.06))],[],free=True) if t<.9 else s.lal(t,W,H)
    def lal(s,t,W,H):
        k=.5+.5*S_(t*13);im=s.hall(t,W,H,[(0,((-2.55,-4.6,1.25),(-3.15,-2.5,.98),44,-.04))],[s.msk(t,face('dara',eyes='wide'))],free=True);a=.20*k;return (im*(1-a)+np.array([255,30,50])*a).astype(np.uint8)
    def b3(s,t,T,W,H):
        w=wt('k1','ducks')-s.t0;return s.hall(t,W,H,[(0,((-3.05,-4.15,1.12),(-3.15,-2.5,1.02),42,.04))],[s.msk(t,face('ghamand',eyes='half') if t>w-.1 else face('soch',eyes='dot',look=(.5,.5),mouth='line'))],free=True)
    # ------------------------------------------------ the two of them
    def rp(s,x,y,z):return rassi((x,y,4.9),(x,y,z),.022)
    def mo(s,t,p,q=None,f=None,h=PI,n='momM'):return (n,{**khada(t),'air':1,**(q or {})},f or face('ghamand',eyes='dot'),p,h)
    def do(s,t,p,q=None,f=None,h=PI,n='dadM'):return (n,{**khada(t+1),'air':1,'fL':dict(p=(-.10,-.06,.06)),'fR':dict(p=(.10,-.12,.12)),**(q or {})},f or face('ghamand',eyes='dot'),p,h)
    LT={'hL':dict(p=(.02,.16,1.52),hand='fist',dir=(0,0,1),z='top'),'hR':dict(p=(.30,.06,1.20),hand='fist',dir=(0,0,1)),'fL':dict(p=(-.08,.05,.10)),'fR':dict(p=(.10,-.10,.20))}
    def rl(s,p,h,z=4.9):b=own(p,h,.31,.07,1.0);return rassi((b[0],b[1],z),(b[0],b[1],p[2]+.35),.020)
    RQ={'hR':dict(p=(.31,.08,1.50),hand='fist',dir=(0,0,1),z='top'),'hL':dict(p=(.20,.18,1.05),hand='fist',dir=(.3,0,1),z='top'),'fL':dict(p=(-.08,.05,.10)),'fR':dict(p=(.10,-.10,.20))}
    def c1(s,t,T,W,H):
        u=E3(t/1.2);return s.hall(t,W,H,[(0,((-1.9,-3.4,1.1),(-.9,.2,2.7),62,.05))],[],[rassi((-.9,.3,4.9),(-.9,.3,4.6-3.3*u),.024)])
    def c2(s,t,T,W,H):
        z=3.0-1.5*E3(t/.7);p=(-.9,.3,z);return s.hall(t,W,H,[(0,((-.6,-3.3,1.9),(-.9,.3,2.35),54,-.04))],[s.mo(t,p,s.RQ)],[s.rl(p,PI)])
    def c3(s,t,T,W,H):
        z=1.25-.0*t;p=(-2.2+.05*S_(t*3),-.4,.95+.10*S_(t*4));on=t<wt('n3','off')-s.t0;return s.hall(t,W,H,[(0,((-3.3,-4.9,1.35),(-2.5,-1.4,1.42),60,.04))],[s.msk(t,face('hairan',eyes='wide',look=(.3,-.3)),{'head':(-.2,.1,0)}),s.do(t,(-1.9,-.9,.75),{**kamar(t)},h=PI-.2)],s.jet((-1.9,-.9,.75),PI-.2,t,on),free=True)
    def c4(s,t,T,W,H):return s.hall(t,W,H,[(0,((-1.3,-3.2,1.9),(-1.55,-.7,2.05),48,-.04))],[s.do(t,(-1.5,-.7,.95+.06*S_(t*4)),{**kamar(t),'head':(0,.05,0)},h=PI-.1)],s.jet((-1.5,-.7,.95+.06*S_(t*4)),PI-.1,t,True)+[])
    PM=(-1.35,.3,.62);PD=(1.35,.3,.62)
    def aam(s,t,W,H,keys,mq=None,dq=None,mf=None,df=None,hm=PI+1.0,hd=PI-1.0,ex=(),pm=None,pd=None,jet=True,rope=True,**k):
        """face to face, both off the floor"""
        pm=pm or s.PM;pd=pd or s.PD;pd=(pd[0],pd[1],pd[2]+.05*S_(t*4));return s.hall(t,W,H,keys,[s.mo(t,pm,{**s.RQ,**(mq or {})},mf,hm),s.do(t,pd,dq,df,hd)],([s.rl(pm,hm)] if rope else [])+(s.jet(pd,hd,t) if jet else [])+list(ex),**k)
    def c5(s,t,T,W,H):return s.aam(t,W,H,[(0,((0,-4.2,1.5),(0,.4,1.75),58,.02))],hm=PI+.15,hd=PI-.15,mf=face('ghamand',eyes='dot',mouth='line'),df=face('ghamand',eyes='dot',mouth='line'))
    def c6(s,t,T,W,H):
        u=E3((t-.35)/.15);return s.aam(t,W,H,[(0,((0,-3.5,1.7),(0,.3,1.82),60,-.03))],{'head':(-.25*u,0,0)},{'head':(.25*u,0,0)},face('hairan',eyes='wide',look=(.6*u,0),mouth='o',k=.4),face('hairan',eyes='wide',look=(-.6*u,0),mouth='o',k=.4),hm=PI+.15+.75*u,hd=PI-.15-.75*u)
    def c7(s,t,T,W,H):m=s.m('m1');return s.aam(t,W,H,[(0,((-.55,-2.0,1.85),(-1.15,.3,1.95),44,.05))],{'head':(0,-.05,.05*m)},None,face('gussa',eyes='dot',**talk(m)),hm=PI+.6)
    def c8(s,t,T,W,H):m=s.m('d1');return s.aam(t,W,H,[(0,((.55,-2.0,1.85),(1.15,.3,2.0),44,-.05))],None,{'head':(0,-.05,.05*m),**kamar(t)},None,face('gussa',eyes='dot',**talk(m)),hd=PI-.6)
    def d1_(s,t,T,W,H):
        u=min(t/.75,1);P=np.array([1.0,.2,1.7])*(1-u)+np.array([-.75,.2,1.7])*u;return s.aam(t,W,H,[(0,((.5,-3.6,1.6),(.0,.3,1.72),56,.05))],None,{'hL':dict(p=(-.12,.46,1.0),hand='open',dir=(.1,1,.1),z='top'),'hR':dict(p=(.16,.46,1.05),hand='open',dir=(-.1,1,.1),z='top'),'lean':.2},face('hairan',eyes='wide',mouth='line'),face('gussa',eyes='dot',mouth='grit'),ex=[s.jaal.at(P,Rz(PI/2+.5)@Ry(t*3),.35+.75*u)])
    def d2_(s,t,T,W,H):
        w=.55;k=max(t-w,0);h=PI+1.0;q={**s.RQ,'hR':dict(p=(.31,.08,1.50),hand='fist',dir=(0,0,1),z='top'),'hL':dict(p=(-.10+.35*E3((t-w+.12)/.2),.44,1.32-.55*E3((t-w+.12)/.2)),hand='hold',dir=(0,1,.1),z='top')};cp=own(s.PM,h,(-.10+.35*E3((t-w+.12)/.2)),.56,1.32-.55*E3((t-w+.12)/.2));R=Rz(h-PI)
        J=[s.jaal.at(own(s.PM,h,0,.78,1.15),Rz(h-PI),1.)] if t<w else [s.jaal.at(own(s.PM,h,q_*(.45+.9*k),.78,1.15-1.6*k*k),Rz(h-PI)@Ry(q_*k*2)@np.diag([.5,1,1]),1.) for q_ in(-1,1)];return s.hall(t,W,H,[(0,((.35,-2.7,1.75),(-1.0,.3,1.80),50,-.05))],[s.mo(t,s.PM,q,face('ghamand',eyes='dot',mouth='smirk'),h)],[s.rl(s.PM,h),s.crd.at(cp,R@Ry(.5),1.1)]+J)
    def d3_(s,t,T,W,H):
        u=min(max((t-.2)/.55,0),1);a=own(s.PM,PI+1.,-.1,.5,1.15);P=a*(1-u)+np.array([.55,.2,1.75])*u+[0,0,.25*S_(PI*u)];return s.aam(t,W,H,[(0,((-.45,-3.5,1.5),(.0,.3,1.78),56,.05))],{'hL':dict(p=(-.15,.48,1.12),hand='open',dir=(.1,1,.1),z='top')},None,face('gussa',eyes='dot',mouth='grit'),face('hairan',eyes='wide',mouth='o',k=.4),ex=[rassi(a,P,.016,dheel=.12),s.hk3.at(P,Rz(PI/2)@Ry(t*9),1.2)])
    def d4_(s,t,T,W,H):
        u=E3((t-.15)/.5);p=s.PD;h=PI-1.;B=own((p[0],p[1],p[2]+.05*S_(t*4)),h,0,.50,.95);return s.aam(t,W,H,[(0,((-.35,-2.9,1.7),(1.0,.3,1.72),50,-.05))],None,{'hL':dict(p=(-.34,.44,.92),hand='flat',dir=(.3,1,.1),z='top'),'hR':dict(p=(.34,.44,.92),hand='flat',dir=(-.3,1,.1),z='top')},None,face('ghamand',eyes='dot',mouth='grin'),hd=h,ex=[s.lp_.at(B,Rz(h-PI)@Rx(-t*14),.62+.06*u),s.hk3.at(B+[0,-.05,.05+.25*(1-u)],Ry(t*14),.8*(1-u)+.02)])
    def ud(s,t,W,H,keys,a,r=1.5,z=1.0,sp=3.2,ex=()):
        """they whirl around each other"""
        th=a+sp*t;c_=np.array([0,.6]);pm=(c_[0]+r*math.cos(th),c_[1]+.55*r*math.sin(th),z+.35*S_(t*5));pd=(c_[0]-r*math.cos(th),c_[1]-.55*r*math.sin(th),z+.35*C_(t*5));hm=PI+(1.1 if pm[0]<pd[0] else -1.1);hd=PI+(1.1 if pd[0]<pm[0] else -1.1);KQ=lambda sd:{'lean':-.25,'fR':dict(p=(.14,.62,.62),pitch=.4),'fL':dict(p=(-.10,-.05,.10)),'hL':dict(p=(-.40,.1,1.0),hand='fist'),'hR':dict(p=(.40,.1,1.0),hand='fist')};P2={'lean':.25,'hR':dict(p=(.14,.52,1.02),hand='fist',dir=(0,1,0),z='top'),'hL':dict(p=(-.2,.2,.98),hand='fist',dir=(0,1,.3),z='top')};k=S_(t*7)>0
        return s.hall(t,W,H,keys,[s.mo(t,pm,KQ(1) if k else P2,face('gussa',eyes='dot',mouth='grit'),hm),s.do(t,pd,P2 if k else KQ(1),face('gussa',eyes='dot',mouth='grit'),hd)],s.jet(pd,hd,t)+list(ex))
    def d5_(s,t,T,W,H):return s.ud(t,W,H,[(0,((0,-4.6,1.7),(0,.6,1.95),62,.06))],2.8,1.7,1.0,3.4)
    def d6_(s,t,T,W,H):
        sp=t*9;im=s.ud(t,W,H,[(0,((.4,-3.9,1.6),(0,.6,1.95),58,-.07))],.3,1.3,1.1,7.);return im
    def d7_(s,t,T,W,H):
        u=t/T;L=[(-5.0,1.2),(4.6,2.2),(-3.4,2.3)];v=min(u*2,1.999);i=int(v);f=E3(v-i);a,b=np.array(L[i]),np.array(L[i+1]);p=a*(1-f)+b*f;pm=(p[0],.9,p[1]-.3+.3*S_(PI*f));pd=(-p[0]*.9,1.2,p[1]+.1-.2*S_(PI*f));d=1 if b[0]>a[0] else -1;G=lambda dr:{'lean':.55,'fL':dict(p=(-.14,-.30,.30)),'fR':dict(p=(.14,-.38,.40)),'hL':dict(p=(-.3,.4,1.1),hand='open',dir=(0,1,.2)),'hR':dict(p=(.3,.4,1.1),hand='open',dir=(0,1,.2))};im=s.hall(t,W,H,[(0,((0,-5.0,2.0),(0,1.,2.35),66,.03))],[s.mo(t,pm,G(d),face('gussa',eyes='dot',mouth='grit'),PI+1.25*d),s.do(t,pd,G(-d),face('gussa',eyes='dot',mouth='grit'),PI-1.25*d)],s.jet(pd,PI-1.25*d,t));return im
    def d8_(s,t,T,W,H):return s.hall(t,W,H,[(0,((-2.95,-4.3,1.15),(-3.12,-2.5,1.04),44,.04))],[s.msk(t,face('chamak',eyes='dot',look=(.9*S_(t*6),-.3)),{'head':(-.35*S_(t*6),.08,0)})],free=True)
    def d9_(s,t,T,W,H):
        u=E3((t-.35)/.18)-E3((t-1.3)/.2);q={'side':.55*u,'lean':-.10*u,'head':(0,0,.25*u),'hL':dict(p=(-.34,.1,.92),hand='open'),'hR':dict(p=(.34,.1,.92),hand='open')};return s.aam(t,W,H,[(0,((0,-3.7,1.6),(0,.3,1.78),56,.02))],q,q,face('hairan',eyes='wide',mouth='o',k=.3),face('hairan',eyes='wide',mouth='o',k=.3),hm=PI+.25,hd=PI-.25)
    # ------------------------------------------------ the kitchen memory
    def kich(s,t,W,H,keys,mq=None,dq=None,mf=None,df=None,ex=()):
        """both at the sink in the morning; the same dodge"""
        return s.go(t,W,H,'ghar',look('sapna',expo=1.05) if False else 'ghar_din',keys,[('momP',{**khada(t),**(mq or {})},mf or face('khush',eyes='dot'),(-.30,1.45),PI-.25),('dadP',{**khada(t+1),**(dq or {})},df or face('khush',eyes='dot'),(.85,1.45),PI+.25)],list(ex))
    def e1(s,t,T,W,H):
        u=S_(t*5.2);q={'side':.42*u,'head':(0,0,.16*u),'hR':dict(p=(.10,.30,1.10),hand='hold',dir=(-.8,.1,.3),z='top',over=brush)};return s.kich(t,W,H,[(0,((.25,-2.3,1.45),(.27,1.4,1.20),54,.02))],q,q,face('normal',eyes='half',mouth='grit'),face('normal',eyes='half',mouth='grit'))
    def e2(s,t,T,W,H):
        u=E3((t-.1)/.25)-2*E3((t-.55)/.25)+E3((t-1.0)/.2);q={'side':.5*u,'head':(0,0,.2*u)};return s.kich(t,W,H,[(0,((-.25,-1.6,1.45),(.27,1.45,1.28),50,-.04))],{**q,'hL':dict(p=(-.3,.3,1.0),hand='open',dir=(0,1,.4))},{**q,'hR':dict(p=(.3,.3,1.0),hand='open',dir=(0,1,.4))},face('gussa',eyes='dot',mouth='line'),face('gussa',eyes='dot',mouth='line'))
    def e3(s,t,T,W,H):return s.kich(t,W,H,[(0,((.5,-1.3,1.45),(.27,1.45,1.30),48,.04))],{'head':(-.5,0,0),'side':-.14},{'head':(.5,0,0),'side':.14},face('khush',eyes='happy',blush=1),face('khush',eyes='happy',blush=1))
    def e4(s,t,T,W,H):m=s.m('m2');return s.aam(t,W,H,[(0,((-.5,-1.9,1.85),(-1.05,.3,1.95),44,.05))],{'head':(0,0,.05*m)},None,face('ghamand',eyes='dot',**talk(m,'smirk')),hm=PI+.6)
    def e5(s,t,T,W,H):m=s.m('d2');return s.aam(t,W,H,[(0,((.5,-1.9,1.85),(1.05,.3,2.0),44,-.05))],None,{'head':(0,0,.05*m),**kamar(t)},None,face('ghamand',eyes='dot',**talk(m,'smirk')),hd=PI-.6)
    def f1(s,t,T,W,H):return s.aam(t,W,H,[(0,((-.75,-1.45,1.9),(-1.15,.3,1.98),40,-.04))],{'head':(0,0,.10)},None,face('soch',eyes='dot',look=(.3,-.1),mouth='side'),hm=PI+.35)
    # ------------------------------------------------ upside down
    UM=(-.40,.30,.52);UD=(.42,.30,.52);gap=1.
    def ult(s,t,mf=None,df=None,hm=PI+1.15,hd=PI-1.15,mn='momM',dn='dadM',jh=0.,mq=None,dq=None):
        """both head down in one rope, heads at z about 1.0"""
        sw=.05*S_(t*1.7)+jh;g=s.gap;B={'ulta':True,'air':1,'roll':PI+sw*.5,'pivot':(0,0,.95),'hL':dict(p=(-.20,.16,.80),hand='fist'),'hR':dict(p=(.20,.16,.80),hand='fist'),'fL':dict(p=(-.07,0,.02)),'fR':dict(p=(.07,-.02,.04))};A=[(mn,{**khada(t),**B,**(mq or {})},mf or face('gussa',eyes='dot',mouth='grit'),(s.UM[0]*g+sw,s.UM[1],s.UM[2]),hm),(dn,{**khada(t+1),**B,**(dq or {})},df or face('gussa',eyes='dot',mouth='grit'),(s.UD[0]*g+sw,s.UD[1]+.04,s.UD[2]-.02),hd)]
        T=Thing()
        for i in range(5):T.tube([(sw+math.cos(a)*(.20+.40*g),.30+math.sin(a)*.27,1.66+.085*i+.025*S_(a*2+i)) for a in np.linspace(0,2*PI,30)],.030,'#e8c98a',7)
        for x in(-.40*g,.42*g):T.tube([(sw+x+math.cos(a)*.15,.30+math.sin(a)*.14,2.36) for a in np.linspace(0,2*PI,18)],.026,'#e8c98a',7)
        T.tube([(sw-.40*g,.30,2.38),(sw,.30,2.95),(0,.30,4.9)],.026,'#e8c98a',8);T.tube([(sw+.42*g,.30,2.38),(sw,.30,2.95)],.026,'#e8c98a',8);return A,[roshan(T,.25).at()]
    def f2(s,t,T,W,H):
        A,P=s.ult(t,face('dara',eyes='squeeze',mouth='grit') if t<.5 else None,face('dara',eyes='squeeze',mouth='grit') if t<.5 else None,jh=.35*math.exp(-2*t)*S_(t*8));return s.hall(t,W,H,[(0,((.5,-4.1,1.8),(0,.3,1.62),58,.03))],A,P)
    def f3(s,t,T,W,H):A,P=s.ult(t);return s.hall(t,W,H,[(0,((.0,-1.75,1.05),(.0,.3,1.02),44,-.03))],A,P,free=True)
    def f4(s,t,T,W,H):A,P=s.ult(t,jh=.05*S_(t*9));return s.hall(t,W,H,[(0,((-.9,-3.0,.7),(0,.3,1.42),56,.05))],A,P,free=True)
    # ------------------------------------------------ the crossing
    def rn(s,t,W,H,x,keys,f=None,v=2.6,y=-.05,A=(),ex=(),up=0.,h=PI*1.5,**k):return s.hall(t,W,H,keys,[('b12',{**ghutno(t*v,1.,up),'extra':chusni},f or face('gussa',eyes='dot'),(x,y),h)]+list(A),ex,free=True,**k)
    LN=-1.45
    def g1_(s,t,T,W,H):
        u=t/T;p=(-3.0+.6*u,s.LN);return s.rn(t,W,H,p[0],[(0,((-1.45,-3.3,.62),(-2.55,-1.4,.50),52,.04))],y=s.LN,bag=True,h=PI+1.25)
    def g2_(s,t,T,W,H):x=-2.3+.55*t;return s.rn(t,W,H,x,[(0,((x+.75,-3.45,.55),(x+.18,s.LN,.47),46,-.05))],y=s.LN,v=2.4)
    def g3_(s,t,T,W,H):
        u=min(t/T,1);x=-1.4+1.9*u;A,P=s.ult(t);im=s.rn(t,W,H,x,[(0,((x+.2,-4.3,2.3),(x*.75,-.6,.55),50,.03))],y=s.LN,v=3.6,A=A,ex=P);return im
    BS=(0.,-.34)
    def kh(s,t,f=None,q=None,pac=True,p=None,h=PI):return s.baby(t,f,{**khada(t),**(q or {})},p or (*s.BS,0),h,'b12',pac)
    def ult_(s,*a,**k):
        s.gap=1.45
        try:return s.ult(*a,**k)
        finally:s.gap=1.
    def g4_(s,t,T,W,H):
        u=E3((t-.05)/.35);A,P=s.ult_(t,face('hairan',eyes='wide',mouth='line'),face('hairan',eyes='wide',mouth='line'));q=blend({**ghutno(0.),'string':0.},{**khada(t),'string':0.},u) if u<1 else khada(t);return s.hall(t,W,H,[(0,((.15,-3.7,1.15),(0,.0,1.02),54,-.02))],A+[('b12',{**q,'extra':chusni},face('normal',eyes='dot'),(*s.BS,0),PI)],P)
    def g5_(s,t,T,W,H):return s.trio(t,W,H,[(0,((0,-2.4,1.1),(0,-.1,.98),48,.03))],face('normal',eyes='dot',look=(.9*S_(t*5),0)),{'head':(-.25*S_(t*5),0,0)})
    def trio(s,t,W,H,keys,bf,bq=None,mf=None,df=None,pac=True,mn='momM',dn='dadM',ex=(),hm=PI+.75,hd=PI-.75,**k):
        A,P=s.ult_(t,mf or face('hairan',eyes='wide',look=(.3,0),mouth='o',k=.3),df or face('hairan',eyes='wide',look=(-.3,0),mouth='o',k=.3),hm,hd,mn,dn);return s.hall(t,W,H,keys,A+[s.kh(t,bf,bq,pac)],P+list(ex),free=True,**k)
    def h1(s,t,T,W,H):m=s.m('m3');return s.trio(t,W,H,[(0,((-.50,-1.95,1.08),(-.40,.15,1.04),44,-.05))],face('normal',eyes='dot',look=(-.6,0)),{'head':(.4,0,0)},face('hairan',eyes='wide',look=(.3,.2),**talk(m,'line')),hm=PI+.45)
    def h2(s,t,T,W,H):m=s.m('d3');return s.trio(t,W,H,[(0,((.50,-1.95,1.08),(.40,.15,1.04),44,.05))],face('normal',eyes='dot',look=(.6,0)),{'head':(-.4,0,0)},None,face('hairan',eyes='wide',look=(-.3,.2),**talk(m,'line')),hd=PI-.45)
    def h3(s,t,T,W,H):return s.trio(t,W,H,[(0,((0,-2.7,1.25),(0,.1,1.08),52,-.02))],face('normal',eyes='dot',look=(-.7+1.4*(t>1.1),0)),{'head':(.35-.7*E3((t-1.)/.2),0,0)},hm=PI+.35,hd=PI-.35)
    def h4(s,t,T,W,H):return s.trio(t,W,H,[(0,((.1,-1.75,1.05),(0,-.35,1.00),40,.04))],face('khush',eyes='dot' if t<.5 else 'happy'),{'head':(0,.03,0)})
    def utar(s,t,W,H,sd,w,keys,done=False):
        """the baby pulls the mask off; sd -1: mom (left), +1: dad"""
        u=E3((t-w)/.20);hp=np.array([sd*.50,.0,1.02]);P=hp*(1-u)+np.array([sd*.36,-.66,.55])*u;on=u<.3;mn='momM' if (on if sd<0 else False) else 'momS';dn='dadM' if (on if sd>0 else True) else 'dadS';hn='hR' if sd<0 else 'hL';nf=face('hairan',eyes='wide',look=(-.3*sd,.2),mouth='o',k=.5)
        return s.trio(t,W,H,keys,face('hasna') if u>.5 else face('chamak',eyes='dot',look=(.6*sd,0),mouth='line'),{'head':(-.35*sd,0,0),hn:dict(world=tuple(P+[0,-.03,0]),hand='fist',dir=(.5*sd,.6,.3),z='top')},nf if sd<0 or True else None,nf,pac=False,mn=mn,dn=dn,ex=[s.nk.at(P,Rz(0)@Ry(u*1.2*sd),1.3)] if u>=.3 else [],hm=PI+.35,hd=PI-.35)
    def h5(s,t,T,W,H):return s.utar(t,W,H,-1,wt('n9','pull')-s.t0+.05,[(0,((.25,-2.2,1.08),(-.16,.0,1.00),44,.04))])
    def h6(s,t,T,W,H):return s.utar(t,W,H,1,wt('n9','pull',2)-s.t0+.05,[(0,((-.25,-2.2,1.08),(.16,.0,1.00),44,-.04))])
    def khu(s,t,W,H,keys,bf,bq=None,mf=None,df=None,**k):return s.trio(t,W,H,keys,bf,bq,mf,df,False,'momS','dadS',**k)
    HW=lambda s:face('hairan',eyes='wide',mouth='line')
    def h7(s,t,T,W,H):return s.khu(t,W,H,[(0,((0,-2.1,1.02),(0,-.1,1.00),46,-.02))],face('hasna'),{'head':(0,.06,.08*S_(t*9)),'hL':dict(p=(-.34,.1,1.10+.06*S_(t*14)),hand='open',dir=(-.2,0,1)),'hR':dict(p=(.34,.1,1.10-.06*S_(t*14)),hand='open',dir=(.2,0,1))},s.HW(),s.HW(),hm=PI+.35,hd=PI-.35)
    def i1(s,t,T,W,H):return s.khu(t,W,H,[(0,((0,-3.3,1.3),(0,.1,1.15),54,.02))],face('khush',eyes='dot',look=(.6*S_(t*2.5),0)),{'head':(-.25*S_(t*2.5),0,0)},face('hairan',eyes='wide',look=(.5,0),mouth='line'),face('hairan',eyes='wide',look=(-.5,0),mouth='line'))
    def i2(s,t,T,W,H):
        u=t/T;return s.sh_(t,W,H,[(0,((9-3*u,-26-6*u,31+2*u),(0,0,30),56,-.03))],[],[s.dh_.at(),s.mn_.at()],free=True)
    def i3(s,t,T,W,H):return s.khu(t,W,H,[(0,((0,-1.75-.1*t,1.06),(0,.3,1.04),46,.0))],face('normal',eyes='dot',mouth='line'),{'hip':(0,0,-.62),'fL':dict(p=(-.14,.1,0)),'fR':dict(p=(.14,.1,0))} if False else None,face('hairan',eyes='wide',look=(.6,0),mouth='line',blink=1. if .8<t<.92 else 0),face('hairan',eyes='wide',look=(-.6,0),mouth='line',blink=1. if 1.1<t<1.22 else 0))
    def i4(s,t,T,W,H):m=s.m('d4');return s.khu(t,W,H,[(0,((.55,-1.75,1.08),(.46,.2,1.04),42,.04))],face('khush',mouth='grin',look=(.6,0)),{'head':(-.4,0,0)},s.HW(),face('sharm',eyes='dot',look=(-.5,.1),**talk(m,'wavy')),hd=PI-.5)
    def i5(s,t,T,W,H):m=s.m('m4');return s.khu(t,W,H,[(0,((-.50,-2.0,1.06),(-.36,.2,1.04),46,-.05))],face('normal',eyes='dot',look=(-.6,0)),{'head':(.4,0,0)},face('gussa',eyes='dot',look=(.4,0),**talk(m,'shout')),s.HW(),hm=PI+.6)
    def i6(s,t,T,W,H):m=s.m('d5');return s.khu(t,W,H,[(0,((.50,-2.0,1.06),(.36,.2,1.04),46,.05))],face('normal',eyes='dot',look=(.6,0)),{'head':(-.4,0,0)},s.HW(),face('gussa',eyes='dot',look=(-.4,0),**talk(m,'shout')),hd=PI-.6)
    def i7(s,t,T,W,H):m=s.m('m5');return s.khu(t,W,H,[(0,((-.66,-1.6,1.06),(-.50,.25,1.05),42,.03))],face('dukhi',eyes='dot',look=(-.6,0)),{'head':(.4,0,0)},face('dukhi',eyes='dot',look=(.4,0),**talk(m,'frown')),s.HW(),hm=PI+.6)
    def i8(s,t,T,W,H):m=s.m('d6');return s.khu(t,W,H,[(0,((.66,-1.6,1.06),(.50,.25,1.05),42,-.03))],face('normal',eyes='dot',look=(.6,0)),{'head':(-.4,0,0)},None,face('dukhi',eyes='dot',look=(-.4,0),**talk(m,'frown')),hd=PI-.6)
    def i9(s,t,T,W,H):m=s.m('m6');return s.khu(t,W,H,[(0,((.0,-2.3,1.05),(0,.1,1.02),48,.02))],face('khush',eyes='happy'),None,face('dukhi',eyes='dot',look=(.4,0),**talk(m,'smile')),face('khush',eyes='dot',look=(-.4,0),mouth='smile'),hm=PI+.6,hd=PI-.6)
    # ------------------------------------------------ Mister Velvet
    VP=(3.0,.95)
    def vl(s,t,q=None,f=None,p=None,h=PI-.35,n='vel',bm=0.,fl=True):
        p=p or s.VP;A=(n,{**khada(t),**(q or {})},f or face('ghamand',eyes='dot',mouth='smirk'),p,h);z=1.08;return [A],[s.bird(own(p,h,-.235*z,-.02,1.035*z),h-PI,t,bm,1.05)]
    def clap(s,t):k=abs(S_(t*3.4));return dict(hL=dict(p=(-.03-.16*k,.38,.98),hand='flat',dir=(.2,.5,1),z='top'),hR=dict(p=(.03+.16*k,.38,.98),hand='flat',dir=(-.2,.5,1),z='top'))
    def j1(s,t,T,W,H):return s.khu(t,W,H,[(0,((-.6,-2.9,1.2),(.25,.1,1.08),52,-.04))],face('hairan',eyes='wide',look=(.9,0),mouth='o',k=.3),{'head':(-.7,0,0)},face('hairan',eyes='dot',look=(.8,0),mouth='line'),face('hairan',eyes='dot',look=(.8,0),mouth='line'),hm=PI+.9,hd=PI+.5)
    def vv(s,t,W,H,keys,q=None,f=None,bm=0.,L=None,ex=(),p=None,h=PI-.35,**k):A,P=s.vl(t,q,f,p,h,bm=bm);return s.hall(t,W,H,keys,A,P+list(ex),L=L,**k)
    DK=lambda s:look('ghar_raat',mul=(.32,.28,.50),expo=.62)
    def j2(s,t,T,W,H):return s.vv(t,W,H,[(0,((2.7,-1.3,1.05),(2.95,.9,1.10),44,.04))],s.clap(t),None,0.,s.DK())
    def j3(s,t,T,W,H):m=s.m('p1');P=own(s.VP,PI-.35,-.25,-.02,1.25);return s.vv(t,W,H,[(0,((3.35,-.55,1.55),(3.18,.9,1.42),40,-.05))],None,face('ghamand',eyes='dot',look=(.5,0)),m)
    def fono(s,t,k=1.):
        """two phones in his right hand, like a fan"""
        return {'hR':dict(p=(.30,.34,1.02+.02*S_(t*5)),hand='hold',dir=(0,.2,1),z='top')}
    def fn3(s,h=PI-.35,p=None,z=1.02):p=p or s.VP;b=own(p,h,.30*1.08,.38*1.08,(z+.03)*1.08);return [s.fo.at(b,Rz(h-PI)@Ry(a),1.15) for a in(-.28,.34)]
    def j4(s,t,T,W,H):return s.vv(t,W,H,[(0,((2.5,-2.6,.75),(2.95,.9,1.12),54,.05))],kamar(t))
    def j5(s,t,T,W,H):return s.vv(t,W,H,[(0,((3.6,-.9,1.45),(3.05,.9,1.36),44,.04))],{'head':(-.25,0,0)},face('ghamand',eyes='dot',look=(.5,-.1),mouth='smirk'))
    def j6(s,t,T,W,H):u=E3((t-wt('n12','two')+s.t0+.2)/.2);return s.vv(t,W,H,[(0,((2.45,-1.1,1.25),(2.85,.9,1.28),44,-.04))],s.fono(t) if u>.2 else None,None,ex=s.fn3() if u>.2 else ())
    def j7(s,t,T,W,H):
        m=s.m('v1');return s.vv(t,W,H,[(0,((2.9,-1.3,1.35),(2.92,.9,1.34),46,.03))],{**s.fono(t),'head':(.0,0,.05*m),'hL':dict(p=(-.22,.30,.92),hand='flat',dir=(.9,.3,.3),z='top')},face('ghamand',eyes='dot',**talk(m,'smirk')),ex=s.fn3())
    def sab(s,t,W,H,keys,vq=None,vf=None,bf=None,mf=None,df=None,bq=None,bm=0.,hr=True,**k):
        """everybody in the hall: the two in the rope, the baby, Velvet"""
        A,P=s.vl(t,vq,vf,None,PI-.5,bm=bm);B,Q=s.ult_(t,mf or face('hairan',eyes='dot',look=(.7,0),mouth='line'),df or face('hairan',eyes='dot',look=(.7,0),mouth='line'),PI+.9,PI+.6,'momS','dadS');return s.hall(t,W,H,keys,A+B+[s.kh(t,bf or face('hairan',eyes='dot',look=(.8,0),mouth='line'),{'head':(-.6,0,0),**(bq or {})},False)],P+Q,hr=hr,**k)
    def j8(s,t,T,W,H):m=s.m('v1');return s.sab(t,W,H,[(0,((1.0,-4.6,1.5),(1.45,.5,1.25),62,-.02))],{'hR':dict(p=(.42,.34,.96),hand='open',dir=(.4,.8,.2),z='top'),'hL':dict(p=(-.30,.12,.80),hand='open'),'head':(0,0,.05*m)},face('ghamand',eyes='dot',look=(-.5,0),**talk(m,'grin')))
    def j9(s,t,T,W,H):
        m=s.m('v1');im=s.vv(t,W,H,[(0,((-1.1,-1.8,1.35),(1.25,1.3,1.32),54,.04))],{'hR':dict(p=(.20,.50,1.00),hand='open',dir=(0,1,.1),z='top'),'head':(0,-.05,.05*m)},face('ghamand',eyes='dot',look=(-.5,.2),**talk(m,'grin')),p=(1.45,1.75),h=PI-.95);x,y=s.px((0,1.75,1.45));return FX.sparkle(im,x+20,y-20,120+30*S_(t*5),.9)
    def j0(s,t,T,W,H):
        u=E3((t-.1)/.35);P=np.array([0,1.75,1.295])*(1-u)+np.array([.72,1.25,1.42])*u;return s.vv(t,W,H,[(0,((.4,-1.5,1.45),(1.05,1.4,1.38),48,-.04))],{'hR':dict(world=tuple(P-[-.05,.02,.22]),hand='hold',dir=(-.3,.1,1),z='top')},face('shaitan',mouth='grin'),p=(1.35,1.60),h=PI-.55,ex=[s.hr.at(P,Rz(t*2),.235)],hr=False)
    VP2=(2.35,.15)
    def k1_(s,t,T,W,H):
        w=wt('n13','rope')-s.t0;k=E3((t-w+.15)/.15);A,P=s.vl(t,{'hL' if False else 'hR':dict(world=(.95,.12,1.72),hand='hold',dir=(-1,.1,.1),z='top',over=kainchi(.5*(1-k)+.02)),'head':(.0,.12,0)},face('shaitan',mouth='grin',look=(-.5,-.4)),(1.42,.15),PI-.6);B,Q=s.ult_(t,s.HW(),s.HW(),PI+.9,PI+.6,'momS','dadS');return s.hall(t,W,H,[(0,((.45,-3.3,1.65),(.40,.2,1.50),54,.04))],B+A,P+Q,hr=False)
    BX0=(0.,.35)
    def gir(s,t,p,n,h,u,sg=1):
        """tumbles down"""
        return (n,{**khada(t),'ulta':True,'air':1,'roll':sg*PI*(1-u),'pivot':(0,0,.95*(1-u)+.4*u)} if u<1 else {**zameen(t),'aage':.85},face('dard'),p,h)
    def k2_(s,t,T,W,H):
        u=inn(min(t/.42,1),1.6);k=t-.42;A=[s.gir(t,(-.55-.5*S_(PI*u),.35,.52*(1-u)),'momS',PI+.3,u,-1),s.gir(t,(.57+.5*S_(PI*u),.38,.52*(1-u)),'dadS',PI-.3,u)];im=s.hall(t,W,H,[(0,((-.3,-3.5,1.15),(0,.3,.75),54,-.04))],A,[s.gard((0,.3,0),k,10,1.2,.16,'#cfd6f5',.3) if k>0 else None],hr=False,shake_=.05*(0<k<.3));return im
    def bax(s,t,W,H,keys,y=.35,z=0.,mq=None,dq=None,mf=None,df=None,mn='momS',dn='dadS',A=(),ex=(),x=0.,inside=True,gl=True,track=False,hm=PI+.2,hd=PI-.2,arm=None,**k):
        """the glass box at (x,y,z) with the two in it"""
        B=[(mn,{**khada(t),**(mq or {})},mf or face('dara'),(x-.43,y+.05,z+.05),hm),(dn,{**khada(t+1),**(dq or {})},df or face('dara'),(x+.43,y+.05,z+.05),hd)] if inside else [];im=s.hall(t,W,H,keys,B+list(A),[s.bx.at((x,y,z))]+list(ex)+(s.baz(y,z) if arm else []),track=track,hr=False,**k);return s.box(im,(x,y,z)) if gl else im
    def baz(s,y,z):
        """the steel arm from the building to the lid of the box"""
        T=Thing();a=np.array([0,4.4,4.35]);b=np.array([0,y,z+BXH+.12]);m=np.array([0,(a[1]+b[1])/2,max(a[2],b[2])+.25]);T.tube([a,m],.13,'#cfd6e2',12);T.tube([m,b+[0,0,.35]],.11,'#cfd6e2',12);T.tube([b+[0,0,.35],b],.06,'#ffcf3a',10);[T.ball(*q,.19,'#ffcf3a',sub=3) for q in(a,m)];return [roshan(T,.25).at()]
    def k3_(s,t,T,W,H):
        w=1.05;u=inn(min(t/w,1),2.2);z=4.6*(1-u);k=t-w;im=s.bax(t,W,H,[(0,((.5,-4.3,1.4),(.15,.35,1.45),60,.04))],.35,z,{**zameen(t)} if t<w-.25 else {'hL':dict(p=(-.3,.2,1.2),hand='open',dir=(0,0,1)),'hR':dict(p=(.3,.2,1.2),hand='open',dir=(0,0,1))},{**zameen(t)} if t<w-.25 else {'hL':dict(p=(-.3,.2,1.2),hand='open',dir=(0,0,1)),'hR':dict(p=(.3,.2,1.2),hand='open',dir=(0,0,1))},face('hairan',eyes='wide',look=(0,-.8)),face('hairan',eyes='wide',look=(0,-.8)),inside=True,ex=[s.gard((0,.35,0),k,12,1.7,.16,'#cfd6f5',.3) if k>0 else None],shake_=.07*(0<k<.35)) if False else s.kgir(t,W,H,u,z,k)
        return im
    def kgir(s,t,W,H,u,z,k):
        st=k>-.3;q={'hL':dict(p=(-.26,.1,1.45),hand='open',dir=(0,0,1)),'hR':dict(p=(.26,.1,1.45),hand='open',dir=(0,0,1))};B=[('momS',{**khada(t),**q} if k<0 else khada(t),face('hairan',eyes='wide',look=(0,-.8),mouth='o',k=.6) if k<0 else face('dara'),(-.43,.40,.05*(k>0)),PI+.2),('dadS',{**khada(t+1),**q} if k<0 else khada(t+1),face('hairan',eyes='wide',look=(0,-.8),mouth='o',k=.6) if k<0 else face('dara'),(.43,.40,.05*(k>0)),PI-.2)];im=s.hall(t,W,H,[(0,((.5,-4.3,1.4),(.15,.35,1.45),60,.04))],B,[s.bx.at((0,.35,z)),s.gard((0,.35,0),k,12,1.7,.16,'#cfd6f5',.3) if k>0 else None],hr=False,shake_=.07*(0<k<.35));return s.box(im,(0,.35,z))
    def l1(s,t,T,W,H):
        w=wt('n14','kicks')-s.t0+.1;k=E3((t-w+.15)/.12)-E3((t-w-.15)/.25);return s.bax(t,W,H,[(0,((.9,-2.6,1.25),(.2,.35,1.15),52,-.04))],dq={'lean':-.22*k,'fR':dict(p=(.14,.50*k,.10+.55*k),pitch=.5*k),'hL':dict(p=(-.3,.1,.9),hand='fist'),'hR':dict(p=(.3,.1,.9),hand='fist')},df=face('gussa',eyes='dot',mouth='grit'),hd=PI-.35,shake_=.03*(0<t-w<.2))
    def l2(s,t,T,W,H):
        w=wt('n14','hook')-s.t0;k=abs(S_((t-w+.1)*9))*(t>w-.2);return s.bax(t,W,H,[(0,((-.9,-2.6,1.25),(-.2,.35,1.15),52,.04))],mq={'hL':dict(p=(-.20,.36+.08*k,1.02),hand='hold',dir=(0,1,.2),z='top')},mf=face('gussa',eyes='dot',mouth='grit'),hm=PI+.30,ex=[s.hk3.at(own((-.43,.40,.05),PI+.30,-.20,.44+.08*k,1.06),Rx(-PI/2+.3),.8)])
    def l3(s,t,T,W,H):
        w=wt('n14','slide')-s.t0;u=E3((t-w)/1.0);return s.bax(t,W,H,[(0,((2.3,-4.6,1.9),(.2,1.2,.95),60,.03))],.35+1.9*u,0,{**dar(t)},{**dar(t+1)},track=t>.35)
    def l4(s,t,T,W,H):u=t/T;return s.bax(t,W,H,[(0,((-2.5,-2.6,1.7),(0,3.9,1.5),58,-.04))],2.3+4.2*E3(u),0,{'hL':dict(p=(-.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top'),'hR':dict(p=(.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top')},{'hL':dict(p=(-.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top'),'hR':dict(p=(.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top')},face('gusse_me_chillana',eyes='squeeze'),face('gusse_me_chillana',eyes='squeeze'),track=True,arm=True)
    def bahar(s,t,W,H,keys,mf=None,df=None,mq=None,dq=None,mn='momS',dn='dadS',sw=.06,tower=True,**k):
        """the box on its arm, outside, high over the city"""
        y=-8.4;z=31.5;x=sw*S_(t*1.9);im=s.sh_(t,W,H,keys,[(mn,{**khada(t),**(mq or {})},mf or face('dara'),(x-.43,y+.05,z+.05),PI+.2),(dn,{**khada(t+1),**(dq or {})},df or face('dara'),(x+.43,y+.05,z+.05),PI-.2)],([s.dh_.at(),s.mn_.at()] if tower else [])+[s.bx.at((x,y,z))]+s.baz2(x,y,z),**k);return s.box(im,(x,y,z))
    def baz2(s,x,y,z):
        T=Thing();a=np.array([0,-4.5,34.9]);m=np.array([0,-6.6,35.7]);b=np.array([x,y,z+BXH+.12]);T.tube([a,m],.17,'#cfd6e2',12);T.tube([m,[x,y,z+BXH+1.2]],.14,'#cfd6e2',12);T.tube([[x,y,z+BXH+1.2],b],.06,'#ffcf3a',10);[T.ball(*q,.25,'#ffcf3a',sub=3) for q in(a,m)];return [roshan(T,.25).at()]
    def l5(s,t,T,W,H):return s.bahar(t,W,H,[(0,((8.5,-17.5,34.0),(.2,-7.2,33.2),50,.03))],free=True)
    def l6(s,t,T,W,H):u=t/T;return s.bahar(t,W,H,[(0,((-2.3+.4*u,-15.5-3*u,38.5+2*u),(0,-7.5,28.5),60,-.05))],face('dara',look=(0,.7)),face('dara',look=(0,.7)),free=True)
    def l7(s,t,T,W,H):
        m=s.m('v2');A,P=s.vl(t,{'hL':dict(p=(-.30,.34,1.0),hand='point',dir=(-.1,.2,1),z='top'),'head':(0,0,.05*m)},face('ghamand',eyes='dot',**talk(m,'grin')),(2.35,.6),PI-.2);return s.hall(t,W,H,[(0,((2.0,-1.9,1.2),(2.25,.6,1.30),48,.04))],A,P,hr=False,track=True)
    # ------------------------------------------------ one person left
    SB_=(.70,-.76)
    def mj(s,t,f=None,q=None,sock=True,p=None,h=PI,pac=True):
        p=p or (*s.SB_,0);q={**khada(t),**({'hR':dict(p=(.22,.26,.84),hand='hold',dir=(0,.4,1),z='top')} if sock else {}),**(q or {})};return s.baby(t,f,q,p,h,'b12',pac),([s.mz_.at(own(p,h,.22*.7,.33*.7,1.08*.7),Rz(h-PI),1.25)] if sock else [])
    def m1_(s,t,T,W,H):
        u=E3((t-.1)/.3);return s.vv(t,W,H,[(0,((2.15,-1.0,.55),(2.30,.6,1.35),50,.05))],{'head':(.2,-.45*u,0),'lean':.15*u},face('ghamand',eyes='dot',look=(-.3,.8*u),mouth='smirk') if t<.6 else face('hairan',eyes='dot',look=(-.3,.8),mouth='line'),p=(2.35,.6),h=PI-.25,hr=False,track=True,free=True)
    def m2_(s,t,T,W,H):
        A,P=s.vl(t,{'head':(.3,-.4,0)},face('hairan',eyes='dot',look=(-.5,.7),mouth='line'),(2.45,-.6),PI-1.0);B,Q=s.mj(t,face('normal',eyes='dot',look=(.6,-.5)),{'head':(-.4,.2,0)},False);return s.hall(t,W,H,[(0,((1.0,-5.0,2.3),(1.5,-.4,.85),56,-.02))],A+[B],P+Q,hr=False,track=True)
    def m3_(s,t,T,W,H):A,P=s.mj(t,face('normal',eyes='dot',look=(-.4,.5),blink=blink(t+2.)),{'head':(.15,-.10,0)});return s.hall(t,W,H,[(0,((.60,-2.7,.90),(.70,-.76,.78),44,.03))],[A],P,hr=False,track=True)
    def m4_(s,t,T,W,H):
        m=s.m('v3');A,P=s.vl(t,{'lean':.42,'head':(.1,-.05,.05*m),**{k:v for k,v in kamar(t).items() if k in('hL','hR')}},face('hasna',**talk(m,'open')),(2.05,-.75),PI-1.15);B,Q=s.mj(t,face('normal',eyes='dot',look=(.6,-.4)),{'head':(-.5,.18,0)});return s.hall(t,W,H,[(0,((.95,-3.3,1.05),(1.45,-.8,1.05),50,-.04))],A+[B],P+Q,hr=False,track=True)
    DB=(3.92,4.30)
    def dv(s,t,W,H,keys,f=None,q=None,p=None,h=PI+1.15,leaf=0.,A=(),ex=(),pac=True,**k):
        """at the steel door"""
        p=p or s.DB;return s.hall(t,W,H,keys,[s.baby(t,f,{**khada(t),**(q or {})},(p[0],p[1],0),h,'b12',pac)]+list(A),ex,hr=False,track=True,leaf=leaf,**k)
    def n1_(s,t,T,W,H):u=E3(t/T);return s.dv(t,W,H,[(0,((2.2+.6*u,-.6+1.0*u,1.35),(4.05,4.6,1.08),48,.03))],face('normal',eyes='dot',look=(.5,-.3)),{'head':(-.2,.1,0),**chal(t*1.4)} if t<.9 else {'head':(-.2,.12,0)},(2.5+1.2*min(t/.9,1),3.3+.7*min(t/.9,1)),PI+1.9)
    def n2_(s,t,T,W,H):s.da=.5*S_(t*2);return s.dv(t,W,H,[(0,((4.35,2.7,1.20),(4.6,4.75,1.02),40,-.04))],p=(9,9))
    def n3_(s,t,T,W,H):
        m=s.m('m7');hit={'hL':dict(p=(-.32,.34,1.15+.04*S_(t*18)),hand='fist',dir=(0,.3,1),z='top'),'hR':dict(p=(.32,.34,1.15-.04*S_(t*18)),hand='fist',dir=(0,.3,1),z='top'),'head':(0,0,.05*m)};w=wt('m7','like')-s.t0
        if t<w-.1:return s.bahar(t,W,H,[(0,((.1,-12.4,32.9),(-.15,-8.4,32.85),46,.04))],face('gusse_me_chillana',eyes='dot',**talk(m,'shout')),face('dara'),hit,{'hL':dict(p=(-.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top')})
        R=[s.km3.at((-.55,-.95,1.55),k=1.)] if False else [];A,P=s.mj(t,face('chamak',eyes='dot'),None,False);return s.hall(t,W,H,[(0,((.65,-2.1,.98),(.70,-.76,.92),42,-.04))],[A],P,hr=False,track=True)
    def kn(s,t,hd=None,a=0.):
        """ear at the door, one hand at the knob"""
        return {'hL':dict(world=(4.44,4.60,1.00),hand='fist',dir=(.8,.6,0),z='back'),'hR':dict(p=(.26,.10,.66),hand='fist'),'side':-.12 if False else 0.,'head':(hd if hd is not None else 0.,0,.0)}
    def o1(s,t,T,W,H):u=E3((t-.2)/.4);s.da=0.;return s.dv(t,W,H,[(0,((2.75,1.9,1.15),(4.15,4.5,1.0),46,.04))],face('soch',eyes='dot',look=(.4,0),mouth='line'),{**s.kn(t),'head':(-.05,0,0)},(3.92,4.0+.38*u))
    def o2(s,t,T,W,H):return s.dv(t,W,H,[(0,((3.0,2.35,1.05),(3.98,4.35,.98),40,-.04))],face('khush' if False else 'shant',eyes='closed' if t>.3 else 'half',mouth='line'),s.kn(t),(3.92,4.38))
    def o3(s,t,T,W,H):return s.dv(t,W,H,[(0,((3.35,3.05,1.02),(3.98,4.36,.98),42,.04))],face('shant',eyes='closed',mouth='line'),s.kn(t),(3.92,4.38))
    def clk(s,t,T,W,H,ln,n,a0,a1,i,keys,lw=1):
        """turns the dial to a click; the matching ring of the toy pops up"""
        w=wt(ln,'click',n)-s.t0;s.da=a0+(a1-a0)*E3((t-(w-.55))/.50);im=s.dv(t,W,H,keys,face('shant',eyes='closed',mouth='line'),s.kn(t),(3.92,4.38));x,y=s.px((4.6,4.60,1.02))
        if 0<=t-w<.4:im=FX.pop(im,x,y,t-w,330)
        u=min(max((t+.02)/.2,0),1)
        if u>0:s.rng(im,i,u)
        return s.rng(im,i,u)
    def rng(s,im,i,u):
        """ring of the toy as a thought"""
        H,W=im.shape[:2];f=W/1920;r=int(118*f*float(back(u)));c_=(int(330*f),int(250*f));o=im.copy();col=tuple(int(RG[i][q:q+2],16) for q in(1,3,5));cv2.circle(o,c_,int(r*1.55),(255,250,240),-1,cv2.LINE_AA);im=cv2.addWeighted(o,.88,im,.12,0);cv2.circle(im,c_,int(r*1.55),(40,20,90),max(2,int(7*f)),cv2.LINE_AA);cv2.ellipse(im,c_,(r,int(r*.72)),0,0,360,(40,20,90),max(3,int(62*f)),cv2.LINE_AA);cv2.ellipse(im,c_,(r,int(r*.72)),0,0,360,col,max(2,int(48*f)),cv2.LINE_AA);cv2.ellipse(im,(c_[0]-int(8*f),c_[1]-int(8*f)),(r,int(r*.72)),0,200,262,(255,255,255),max(2,int(10*f)),cv2.LINE_AA);return im
    def o4(s,t,T,W,H):return s.clk(t,T,W,H,'n17',1,0.,2.1,0,[(0,((3.9,2.5,1.20),(4.38,4.6,1.03),40,.05))])
    def o5(s,t,T,W,H):return s.clk(t,T,W,H,'n17',2,2.1,-1.2,1,[(0,((4.75,2.45,1.10),(4.34,4.6,1.03),42,-.05))])
    def o6(s,t,T,W,H):m=s.m('v4');A,P=s.vl(t,{'lean':.12,'head':(0,0,.05*m),'hR':dict(p=(.34,.42,1.0),hand='point',dir=(.4,1,.1),z='top')},face('hairan',eyes='wide',look=(.5,0),**talk(m,'o')),(2.0,1.2),PI+.5);return s.hall(t,W,H,[(0,((2.25,-.9,1.35),(2.1,1.1,1.38),44,.04))],A,P,hr=False,track=True)
    def o7(s,t,T,W,H):return s.clk(t,T,W,H,'n18',1,-1.2,1.6,2,[(0,((4.1,2.9,1.05),(4.40,4.6,1.03),38,.04))])
    LV=(4.6,4.72,.64)
    def lever(s,a):return [s.lv.at(s.LV,Rx(a),1.)]
    def khl(s,t,W,H,keys,a,f=None,q=None,leaf=1.9,p=(4.55,3.98),A=(),ex=(),h=PI*2-.45,**k):
        """the door is open; a = angle of the lever, 0 up .. 1.1 pulled toward him"""
        B=np.array(s.LV)+Rx(a)@np.array([0,0,.50]);return s.dv(t,W,H,keys,f or face('dard',eyes='squeeze',mouth='grit',sweat=1),{'hL':dict(world=tuple(B+[-.05,-.02,0]),hand='fist',dir=(.4,1,.2),z='top'),'hR':dict(world=tuple(B+[.05,-.02,-.10]),hand='fist',dir=(-.4,1,.2),z='top'),'lean':-.18-.25*(a/1.1),**(q or {})},p,h,leaf,A,s.lever(a)+list(ex),False if False else True,**k)
    def p1_(s,t,T,W,H):u=E3((t-.15)/.6);return s.dv(t,W,H,[(0,((3.1,1.2,1.35),(4.55,4.5,1.15),52,-.04))],face('chamak',eyes='dot',look=(.6,0)),{'head':(-.2,0,0)},(3.55,3.75),PI+1.7,1.9*u+.02,(),s.lever(0.))
    def p2_(s,t,T,W,H):
        w=wt('n19','pull')-s.t0;u=E3((t-w)/.55);return s.khl(t,W,H,[(0,((3.0,2.3,1.15),(4.45,4.3,.85),48,.04))],1.15*u,p=(4.55,4.12-.25*u),h=PI*2+.75)
    def p3_(s,t,T,W,H):k=math.exp(-5*max(t-.25,0))*(t>.25);return s.bahar(t,W,H,[(0,((3.5,-14.5,34.0),(.1,-8.0,33.3),48,-.04))],face('hairan',eyes='wide',mouth='o',k=.4),face('hairan',eyes='wide',mouth='o',k=.4),sw=.02+.10*k,free=True,shake_=.04*(.25<t<.5))
    def p4_(s,t,T,W,H):
        u=min(t/(T-.1),1);return s.bax(t,W,H,[(0,((-2.3,-3.3,1.6),(0,3.2,1.5),60,.04))],6.8-4.4*E3(u),0,None,None,face('khush',eyes='dot',mouth='grin'),face('khush',eyes='dot',mouth='grin'),track=True,arm=True)
    BX1=(0.,1.0)
    def p5_(s,t,T,W,H):
        w=.75;u=E3(t/w);z=.45*(1-u);return s.bax(t,W,H,[(0,((1.2,-3.9,1.3),(.1,1.0,1.15),54,-.03))],1.0,z,{'hL':dict(p=(-.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top'),'hR':dict(p=(.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top')},{'hL':dict(p=(-.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top'),'hR':dict(p=(.3,.3,1.1),hand='flat',dir=(0,.2,1),z='top')},face('khush',eyes='happy'),face('khush',eyes='happy'),track=True,arm=True)
    V3=(2.7,.35)
    def vn(s,t,W,H,keys,q,f,**k):A,P=s.vl(t,q,f,s.V3,PI-.25);return s.hall(t,W,H,keys,A,P,hr=False,track=True,leaf=1.9,**k)
    def q1(s,t,T,W,H):m=s.m('v5');return s.vn(t,W,H,[(0,((2.9,-2.0,1.35),(2.68,.35,1.36),44,.04))],{'hip':(.0,0,.0),'head':(0,0,.05*m),'hL':dict(p=(-.34,.26,1.0),hand='stop',dir=(-.2,.3,1),z='top'),'hR':dict(p=(.34,.26,1.0),hand='stop',dir=(.2,.3,1),z='top')},face('dara',eyes='dot',sweat=1,**talk(m,'wavy')))
    def q2(s,t,T,W,H):
        m=s.m('v5');A,P=s.vl(t,{'head':(.1,0,.05*m),'hR':dict(p=(.36,.40,1.05),hand='flat',dir=(.3,1,.2),z='top')},face('ghamand',eyes='dot',sweat=1,look=(-.5,0),**talk(m,'grin')),(1.55,.35),PI-.9);return s.bax(t,W,H,[(0,((.2,-3.1,1.4),(.75,.8,1.25),54,-.04))],1.0,0,{'head':(-.3,0,0)},{'head':(-.4,0,0)},face('soch',eyes='dot',look=(.5,0),mouth='line'),face('soch',eyes='dot',look=(.5,0),mouth='line'),track=True,arm=True,A=A,ex=P,leaf=1.9)
    def q3(s,t,T,W,H):m=s.m('v5');return s.vn(t,W,H,[(0,((2.6,-1.35,1.45),(2.68,.35,1.42),42,-.04))],{'head':(0,.05,.05*m),'hL':dict(p=(-.38,.10,1.30),hand='open',dir=(-.3,0,1)),'hR':dict(p=(.38,.10,1.30),hand='open',dir=(.3,0,1))},face('hasna',eyes='dot',sweat=1,**talk(m,'open')))
    def bx2(s,t,W,H,keys,mq,dq,mf,df,hm=PI+.2,hd=PI-.2,**k):return s.bax(t,W,H,keys,1.0,0,mq,dq,mf,df,track=True,arm=True,leaf=1.9,hm=hm,hd=hd,**k)
    def r1(s,t,T,W,H):
        w=wt('n20','dad')-s.t0;u=E3((t-w)/.15);return s.bx2(t,W,H,[(0,((.45,-1.5,1.45),(.15,1.0,1.38),46,.04))],None,{'head':(.5*u,0,0)},face('normal',eyes='dot',mouth='line'),face('ghamand',eyes='dot',look=(-.6*u,0),mouth='smirk'),hd=PI-.2-.3*u)
    def r2(s,t,T,W,H):return s.bx2(t,W,H,[(0,((-.45,-1.5,1.45),(-.05,1.0,1.36),46,-.04))],{'head':(-.5,0,0)},{'head':(.5,0,0)},face('ghamand',eyes='dot',look=(.6,0),mouth='smirk'),face('ghamand',eyes='dot',look=(-.6,0),mouth='smirk'),PI+.5,PI-.5)
    def r3(s,t,T,W,H):
        w=wt('n20','put')-s.t0;u=E3((t-w)/.25);K=kaan(t);a=blend({**khada(t)},K,u) if 0<u<1 else (K if u>=1 else khada(t));return s.bx2(t,W,H,[(0,((.0,-2.0,1.4),(.0,1.0,1.28),48,.02))],a,a,face('khush',eyes='happy' if u>.5 else 'dot'),face('khush',eyes='happy' if u>.5 else 'dot'))
    def r4(s,t,T,W,H):m=s.m('d7');return s.bx2(t,W,H,[(0,((.55,-1.05,1.45),(.40,1.0,1.42),42,-.03))],kaan(t),{**kaan(t),'head':(0,0,.05*m)},face('khush',eyes='happy'),face('khush',eyes='dot',**talk(m,'grin')))
    B2=(.0,-1.15)
    def akl(s,t,W,H,keys,f,q=None,pac=True,ex=(),sh=0.,**k):return s.hall(t,W,H,keys,[s.baby(t,f,{**khada(t),**(q or {})},(*s.B2,0),PI,'b12',pac)],ex,hr=False,track=True,leaf=1.9,shake_=sh,**k)
    def s1(s,t,T,W,H):u=E3((t-.2)/.25);return s.akl(t,W,H,[(0,((-.25,-2.9,1.02),(0,-1.15,.96),44,.04))],face('ghamand',eyes='half',look=(.9*u,-.2)),{'head':(-.55*u,.05,0)})
    def s2(s,t,T,W,H):u=t/T;return s.hall(t,W,H,[(0,((-.5+.9*u,-3.5,1.0),(-.7+1.5*u,2.,2.45),70,.03))],[('b12',{**khada(t),'head':(.3-.6*u,.35,0)},face('normal'),(.0,-1.3),PI*2)],hr=False,track=True,leaf=1.9)
    def s3(s,t,T,W,H):return s.akl(t,W,H,[(0,((.05,-2.35,1.0),(0,-1.15,.97),42,-.04))],face('shaitan',mouth='smirk') if False else face('ghamand',eyes='half',look=(0,0)),{'head':(0,-.03,.06)})
    def s4(s,t,T,W,H):
        w=wt('n21','take')-s.t0;u=E3((t-w)/.35);P=np.array([0,-1.50,.86])*(1-u)+np.array([-.26,-1.48,.66])*u;on=t<w+.03;return s.akl(t,W,H,[(0,((.1,-2.55,.98),(0,-1.15,.92),44,.04))],face('normal',eyes='dot') if on else face('hairan',eyes='half',mouth='o',k=.5),{'hR':dict(world=tuple(P+[0,0,-.02]),hand='hold',dir=(.3,.3,1),z='top')} if t>w-.3 else None,on,[] if on else [s.ch3.at(tuple(P+[0,-.02,.02]),np.eye(3),1.3)])
    def chl_(s,t,W,H,keys,k=1.,**q):
        im=s.akl(t,W,H,keys,face('rona',eyes='squeeze',mouth='shout',k=2.1+.12*S_(t*34)),{'head':(0,.20,.03*S_(t*26)),'hL':dict(p=(-.30,-.05,.70),hand='fist',dir=(-.2,-.3,-1)),'hR':dict(p=(.30,-.05,.70),hand='fist',dir=(.2,-.3,-1)),'lean':-.10},False,[],.05*k,**q);x,y=s.px((*s.B2,.95));im=FX.speedlines(im,x,y,.65*k,1+int(t*14),60,430)
        for i in range(3):
            r=((t*1.5+i/3)%1.)
            cv2.circle(im,(int(x*W/1920),int(y*W/1920)),int((260+1100*r)*W/1920),(255,250,235),max(1,int(16*(1-r)*W/1920)),cv2.LINE_AA) if r<.95 else None
        return im
    def s5(s,t,T,W,H):
        w=.33
        if t<w:return s.akl(t,W,H,[(0,((0,-2.15,.95),(0,-1.15,.97),42,0))],face('hairan',eyes='squeeze',mouth='o',k=.9),{'lean':-.18,'head':(0,.22,0),'hL':dict(p=(-.3,.1,.9),hand='open'),'hR':dict(p=(.3,.1,.9),hand='open')},False)
        return s.chl_(t-w,W,H,[(0,((0,-2.35,.85),(0,-1.15,.97),46,.04))])
    def s6(s,t,T,W,H):return s.chl_(t,W,H,[(0,((.1,-3.9,1.1),(0,-.2,1.12),54,-.04))])
    # ------------------------------------------------ everything made of glass
    def t1(s,t,T,W,H):
        w=wt('n22','box')-s.t0+.05;k=t-w;gone=k>0;im=s.bax(t,W,H,[(0,((.5,-2.9,1.4),(0,1.0,1.18),52,.04))],1.0,0,kaan(t),kaan(t+1),face('khush',eyes='squeeze',mouth='grin'),face('khush',eyes='squeeze',mouth='grin'),track=True,arm=True,leaf=1.9,gl=not gone,ex=[tukron(k,(0,.45,1.15),110,3,box=(.9,.1,1.)),tukron(k,(0,1.0,1.2),60,5,box=(.95,.6,1.))] if gone else (),shake_=.05*(0<k<.3));return FX.flash(im,max(0,1-k/.12)) if 0<=k<.12 else im
    def t2(s,t,T,W,H):
        w=wt('n22','lamps')-s.t0;k=t-w
        if not hasattr(s,'_lp'):T_=Thing();T_.tube([(0,0,.0),(0,0,.9)],.02,'#33304a',6);T_.lathe(0,0,-.30,[(.34,0),(.28,.14),(.06,.30)],'#e9eef8',n=26);s._lp=roshan(T_,.3);B=Thing();B.ball(0,0,-.28,.17,'#fff3c4',sub=3,em=1.4);s._bl=B
        ex=[]
        for i,x in enumerate((-2.4,0,2.4)):
            kk=k-.14*i;ex.append(s._lp.at((x,.8,3.7),Ry(.15*S_(t*12)*(kk>0))));ex+=[s._bl.at((x,.8,3.7))] if kk<0 else [tukron(kk,(x,.8,3.4),34,7+i,('#fff6d0','#ffffff'),2.4)]
        return s.hall(t,W,H,[(0,((.4,-3.6,1.5),(.1,.8,2.95),62,-.05))],[],ex,hr=False,track=True,leaf=1.9,L=look('ghar_raat',mul=(.95,.93,1.02),expo=1.22 if k<.3 else .95))
    def t3(s,t,T,W,H):
        w=wt('n22','glasses')-s.t0;k=t-w;A,P=s.vl(t,{'head':(0,.03,.03*S_(t*30)),'hL':dict(p=(-.30,.02,.0),**{'from':'head'},hand='flat',dir=(.2,0,1)),'hR':dict(p=(.30,.02,.0),**{'from':'head'},hand='flat',dir=(-.2,0,1))},face('dara',eyes='wide',mouth='grit') if k<0 else face('hairan',eyes='wide',mouth='o',k=.5),s.V3,PI-.1,'vel' if k<0 else 'velg');return s.hall(t,W,H,[(0,((2.7,-.95,1.55),(2.70,.35,1.50),42,.04))],A,P+([tukron(k,own(s.V3,PI-.1,0,.34,1.50),30,11,('#ffe9a0','#dff4ff'),1.9,s_=.05,box=(.2,.03,.05))] if k>0 else []),hr=False,track=True,leaf=1.9)
    def popc(s,t,t0,dt_):
        """floors burst one after the other from the top; t0 = first, dt_ = step. gives props"""
        P=[s.dh_.at()]
        for i in range(12):
            k=t-t0-dt_*(11-i)
            if k<0:P.append(s.mnf[i].at())
            elif k<1.5:P+=[tukron(k,(0,-4.6,i*3+1.5),70,20+i,v=7.,g=9.,s_=.30,box=(4.2,.3,1.2)),tukron(k,(4.6,0,i*3+1.5),40,40+i,v=7.,g=9.,s_=.30,box=(.3,4.2,1.2))]
        return P
    def t4(s,t,T,W,H):
        im=s.sh_(t,W,H,[(0,((13,-35,30),(0,0,24),58,.03))],[],s.popc(t,.45,.24),free=True);return im
    def t5(s,t,T,W,H):
        a=wt('n22','one')-wt('n22','then',3);u=t/T;return s.sh_(t,W,H,[(0,((-9+2*u,-25,18-6*u),(0,0,15-6*u),62,-.05))],[],s.popc(t+a,.45,.24),free=True)
    RF=(1.0,.2,36.)
    def chht(s,t,W,H,keys,A,ex=(),**k):return s.sh_(t,W,H,keys,A,[s.dh_.at()]+list(ex),**k)
    def heera_h(s,t,p,h,k=None):
        """he holds the diamond up; k: time since it broke"""
        P=own(p,h,.10,.42,1.16)
        if k is None or k<0:return [s.hr.at(P,Rz(t*.6),.22)]
        return [tukron(k,P,240,31,('#ffe7a8','#ffd37a','#fff4d6'),.45,3.2,.022,(.13,.10,.10))]
    HQ={'hL':dict(p=(-.06,.34,.88),hand='hold',dir=(.4,.3,1),z='top'),'hR':dict(p=(.24,.34,.88),hand='hold',dir=(-.4,.3,1),z='top')}
    def vr(s,t,q=None,f=None,h=PI,bm=0.,p=None):return s.vl(t,q,f or face('hairan',eyes='wide',mouth='line'),p or s.RF,h,'velg',bm)
    def t6(s,t,T,W,H):
        u=E3((t-.2)/3.2);A,P=s.vr(t,s.HQ);e=(1.5-.2*u,-10.5+5.9*u,38.9-1.3*u);return s.chht(t,W,H,[(0,(e,(.9,0,36.4+.55*u),50,.02))],A,P+s.heera_h(t,s.RF,PI),free=True)
    def t7(s,t,T,W,H):A,P=s.vr(t,{**s.HQ,'head':(0,-.18,0)},face('khush',eyes='dot',look=(0,.6),mouth='grin'));im=s.chht(t,W,H,[(0,((.7,-2.7,37.3),(1.0,.2,37.28),46,-.04))],A,P+s.heera_h(t,s.RF,PI));x,y=s.px(own(s.RF,PI,.10,.42,1.25));return FX.sparkle(im,x+20,y-20,110,.9)
    def t8(s,t,T,W,H):
        w=wt('n22','sand')-s.t0-.05;k=t-w;A,P=s.vr(t,{**s.HQ,'head':(0,-.20,0)},face('hairan',eyes='wide',look=(0,.7),mouth='o',k=.5) if k<.5 else face('dukhi',eyes='dot',look=(0,.6),mouth='wavy'));return s.chht(t,W,H,[(0,((1.15,-2.1,37.35),(1.05,.2,37.25),44,.04))],A,P+s.heera_h(t,s.RF,PI,k))
    def t9(s,t,T,W,H):m=s.m('p2');A,P=s.vr(t,{**s.HQ,'head':(-.2,-.1,0)},face('dukhi',eyes='dot',look=(.5,.2),mouth='wavy'),bm=m);return s.chht(t,W,H,[(0,((1.45,-1.35,37.55),(1.20,.2,37.45),42,-.04))],A,P)
    PK=(0.,.3,36.)
    def pkd(s,t,W,H,keys,um,ud,A=(),free=False):
        V,P=s.vl(t,{'hL':dict(p=(-.36,.05,.72),hand='fist'),'hR':dict(p=(.36,.05,.72),hand='fist'),'lean':-.05},face('dara',eyes='wide',look=(.6*(um>.9 and ud<.5)*-1,0),mouth='wavy'),s.PK,PI,'velg');mp=(-1.9+1.15*um,.25,36.);dp=(1.9-1.10*ud,.25,36.);h=dict(z='top');B=[('momS',{**(chal(t*1.7) if um<1 else khada(t)),**({'hL':dict(p=(-.38,.24,.86),hand='fist',dir=(-1,.2,0),z='top')} if um>.9 else {})},face('ghamand',eyes='dot',mouth='smirk'),mp,PI+(1.2 if um<1 else .25)),('dadS',{**(chal(t*1.7+.4) if ud<1 else khada(t)),**({'hR':dict(p=(.38,.24,.86),hand='fist',dir=(1,.2,0),z='top')} if ud>.9 else {})},face('ghamand',eyes='dot',mouth='smirk'),dp,PI-(1.2 if ud<1 else .25))];return s.chht(t,W,H,keys,V+B+list(A),P,free=free)
    def u1(s,t,T,W,H):return s.pkd(t,W,H,[(0,((-.9,-3.6,37.2),(-.45,.2,37.02),54,.04))],E3(t/.7),0.)
    def u2(s,t,T,W,H):return s.pkd(t,W,H,[(0,((.9,-3.6,37.2),(.45,.2,37.05),54,-.04))],1.,E3(t/.7))
    def u3(s,t,T,W,H):return s.pkd(t,W,H,[(0,((-.30,-3.5,37.15),(-.28,.2,36.98),58,.02))],1.,1.,[s.baby(t,face('ghamand',eyes='happy',mouth='grin'),{**khada(t),**{k:v for k,v in kamar(t).items() if k in('hL','hR')}},(-1.45,-.30,36.),PI-.25,'b12',False)])
    def tn3(s,t,W,H,keys,mf,df,bf=None,mq=None,dq=None,bq=None,hm=PI+.7,hd=PI-.7,free=False,**k):return s.chht(t,W,H,keys,[('momS',{**khada(t),**(mq or {})},mf,(-.72,.1,36.),hm),('dadS',{**khada(t+1),**(dq or {})},df,(.74,.1,36.),hd),s.baby(t,bf or face('khush',eyes='dot'),{**khada(t),'string':.5*S_(t*3),**(bq or {})},(0.,-.25,36.),PI,'b12',False)],free=free,**k)
    def v1_(s,t,T,W,H):u=t/T;return s.tn3(t,W,H,[(0,((3.0-1.0*u,-8.6+1.5*u,39.2-.4*u),(0,0,36.5),48,.02))],face('normal'),face('normal'),free=True)
    def v2_(s,t,T,W,H):return s.tn3(t,W,H,[(0,((.3,-4.2,36.9),(0,0,36.98),54,-.02))],face('sharm',eyes='dot',look=(.4,.3)),face('sharm',eyes='dot',look=(-.4,.3)),face('normal',eyes='dot',look=(.8*S_(t*2.4),-.4)),None,{'hR':dict(p=(.14,-.05,1.40),hand='flat',dir=(-.5,0,1))},{'head':(-.3*S_(t*2.4),.18,0)})
    def v3_(s,t,T,W,H):m=s.m('m8');return s.tn3(t,W,H,[(0,((.35,-2.1,37.35),(-.45,.05,37.2),46,.04))],face('khush',eyes='dot',look=(.4,0),**talk(m,'smile')),face('khush',eyes='dot',look=(-.4,0)),face('normal',eyes='dot',look=(-.5,-.4)),{'head':(0,0,.05*m)},None,{'head':(.4,.15,0)})
    def v4_(s,t,T,W,H):m=s.m('d8');return s.tn3(t,W,H,[(0,((-.35,-2.1,37.35),(.45,.05,37.22),46,-.04))],face('khush'),face('sharm',eyes='dot',look=(-.4,0),**talk(m,'smile')),face('normal',eyes='dot',look=(.5,-.4)),None,{'head':(0,0,.05*m),'hR':dict(p=(.14,-.05,1.40),hand='flat',dir=(-.5,0,1))},{'head':(-.4,.15,0)})
    def v5_(s,t,T,W,H):m=s.m('d8');return s.tn3(t,W,H,[(0,((.45,-1.6,37.4),(.70,.05,37.38),42,.03))],face('khush'),face('khush',eyes='dot',look=(-.3,0),**talk(m,'grin')),None,None,{'head':(0,-.04,.06*m),'hL':dict(p=(-.28,.28,.92),hand='open',dir=(-.3,.5,.6),z='top'),'hR':dict(p=(.28,.28,.92),hand='open',dir=(.3,.5,.6),z='top')},hd=PI-.35)
    def v6_(s,t,T,W,H):m=s.m('m9');return s.tn3(t,W,H,[(0,((.05,-2.5,37.25),(-.10,.05,37.08),50,-.03))],face('khush',eyes='cry',**talk(m,'open')),face('khush',eyes='happy',blush=1),face('khush',eyes='happy'),{'head':(0,0,.06*m),'hL':dict(p=(-.12,.30,.92),hand='flat',dir=(.7,.1,.5),z='top')})
    # ------------------------------------------------ home
    def w1_(s,t,T,W,H):
        u=t/T;L=look('raat',expo=1.40,mul=(.92,.88,1.02));z=3.4+.12*S_(t*3);x=-1.6+2.6*u;F=lambda i:{**khada(t,i),'air':1,'lean':.35,'fL':dict(p=(-.1,-.25,.14)),'fR':dict(p=(.1,-.32,.20))};d=(x+.45,3.2,z);return s.go(t,W,H,'sadak',L,[(0,((.2,-1.7,2.5),(.1,3.,4.15),58,-.03))],[('momS',{**F(0),'hL':dict(p=(-.10,.30,.84),hand='flat',dir=(.7,.5,.2),z='top'),'hR':dict(p=(.15,.30,.80),hand='flat',dir=(-.7,.5,.2),z='top')},face('khush',eyes='happy'),(x-.42,3.1,z+.05),PI+.5),('dadS',{**F(1),'hR':dict(p=(.44,.05,1.0),hand='flat',dir=(1,0,.2))},face('khush',eyes='dot',mouth='grin'),d,PI+.45),s.baby(t,face('khush',mouth='grin'),{**zameen(t),'air':1},(x-.30,2.72,z+.48),PI+.3,'b12',False)],s.jet(d,PI+.45,t))
    def w2_(s,t,T,W,H):
        u=E3(t/.5);y=2.95-.0*u;a=-2.5;return s.bc(t,W,H,[(0,((-1.5,-1.5,1.35),(-2.45,2.5,1.35),48,.03))],[('momS',{**khada(t),'air':1,'hL':dict(p=(-.36,.14,1.0),hand='fist'),'head':(-.2,0,.12)},face('khush',eyes='happy'),(a-.34,2.95,.14),PI+.15),('dadS',{**khada(t+1),'air':1,'hR':dict(p=(.36,.14,1.0),hand='fist'),'head':(.2,0,-.12)},face('khush',eyes='happy',mouth='grin'),(a+.28,3.0,.02),PI-.15),s.baby(t,face('hasna'),{**zameen(t),'air':1,'hL':dict(p=(-.3,.1,.12),**{'from':'chest'},hand='open',dir=(-.3,0,1)),'hR':dict(p=(.3,.1,.12),**{'from':'chest'},hand='open',dir=(.3,0,1))},(a,2.50,.70),PI,'b12',False)])
    def bt(s,t,W,H,keys,A,ex=(),gr=True,L=None,**k):
        B,P=s.dadi(t,(2.3,.95),PI-.35);return s.go(t,W,H,'baithak',L or look('ghar_shaam',expo=1.16),keys,A+(B if gr else []),list(ex)+(P if gr else []),**k)
    NP=(0.1,-.35)
    def chp(s,t,q=None,k=0.):
        """the baby under the napkin; k = lifted"""
        A=s.baby(t,face('hasna'),q,(*s.NP,0),PI,'b12',False);J=s.T['b12'].bones(A[1],A[3],A[4]);c_=J['head'];return A,[s.rus.at((c_[0]+.01*S_(t*14),c_[1]-.0,c_[2]+.03+.55*k),Rz(.1*S_(t*3)),s.T['b12'].size*.31*1.20/.31*1.08)]
    def x1(s,t,T,W,H):
        A,P=s.chp(t);return s.bt(t,W,H,[(0,((.3,-3.4,1.35),(.3,.3,.90),58,.02))],[('mom',{**khada(t),'head':(-.3,-.2,0)},face('khush',eyes='happy'),(-1.15,.5),PI+.3),('dad',{**khada(t+1),**kamar(t),'head':(.2,-.2,0)},face('khush',mouth='grin'),(1.25,.5),PI-.3),s.baby(t,face('khush',mouth='grin'),None,(*s.NP,0),PI,'b12',False)])
    def x2(s,t,T,W,H):A,P=s.chp(t,{'head':(0,0,.10*S_(t*5))});return s.bt(t,W,H,[(0,((.25,-2.1,.80),(.1,-.3,.60),44,-.03))],[A],P)
    def dhu(s,t,W,H,keys,mp,mq,mf,dp,dq,df,mh=PI,dh=PI,ex=(),**k):A,P=s.chp(t,{'head':(0,0,.08*S_(t*6))});return s.bt(t,W,H,keys,[('mom',{**khada(t),**mq},mf,mp,mh),('dad',{**khada(t+1),**dq},df,dp,dh),A],P+list(ex),**k)
    def x3(s,t,T,W,H):return s.dhu(t,W,H,[(0,((.1,-3.3,1.25),(0,.2,.90),58,.02))],(-1.2+.1*S_(t*2),.55),{**soch(t),'head':(.8*S_(t*2.2),0,0)},face('soch',look=(-.8*S_(t*2.2),0)),(1.3,.55),{'hR':dict(p=(.18,.22,1.42),hand='flat',dir=(-1,.1,0),z='top'),'head':(.8*S_(t*2.2+1),0,0)},face('soch',look=(-.8*S_(t*2.2+1),0),mouth='o',k=.3))
    def x4(s,t,T,W,H):
        u=E3((t-.1)/.3);return s.dhu(t,W,H,[(0,((-.2,-3.5,1.3),(-.5,.5,.85),60,-.03))],(-2.4,.62),{'lean':.6,'hip':(0,-.05,-.22),'head':(0,.3,0),'hL':dict(p=(-.25,.50,.45),hand='flat',dir=(0,1,0),z='top'),'hR':dict(p=(.25,.50,.45),hand='flat',dir=(0,1,0),z='top')},face('soch'),(.95,1.15),{'lean':.5,'hip':(0,-.05,-.25),'head':(0,.2,0),'hL':dict(p=(-.25,.45,.5),hand='flat',dir=(0,1,0)),'hR':dict(p=(.25,.45,.5),hand='flat',dir=(0,1,0))},face('soch'),PI*2+.3,PI*2+.6)
    def x5(s,t,T,W,H):return s.dhu(t,W,H,[(0,((.1,-2.6,1.15),(.05,.1,.80),52,.03))],(-.75,.35),{'hL':dict(p=(-.38,.18,1.05),hand='open',dir=(-.5,.1,.5)),'hR':dict(p=(.38,.18,1.05),hand='open',dir=(.5,.1,.5)),'head':(-.5,0,0)},face('hairan',eyes='dot',look=(.6,-.2),mouth='o',k=.3),(.95,.35),{'hL':dict(p=(-.38,.18,1.05),hand='open',dir=(-.5,.1,.5)),'hR':dict(p=(.38,.18,1.05),hand='open',dir=(.5,.1,.5)),'head':(.5,0,0)},face('hairan',eyes='dot',look=(-.6,-.2),mouth='o',k=.3))
    def x6(s,t,T,W,H):
        u=E3((t-.55)/.2);A,P=s.chp(t,{'hL':dict(p=(-.28,.1,.05+.25*u),**{'from':'chest'},hand='fist',dir=(.2,0,1)),'hR':dict(p=(.28,.1,.05+.25*u),**{'from':'chest'},hand='fist',dir=(-.2,0,1))},u*.9);return s.bt(t,W,H,[(0,((-.1,-1.95,.85),(.08,-.3,.68),46,-.03))],[('mom',{**zameen(t)},face('hasna') if t>.7 else face('khush',eyes='happy'),(-.75,.35,0),PI+.4),('dad',{**zameen(t+1)},face('hasna') if t>.7 else face('khush',eyes='happy'),(.95,.35,0),PI-.4),A],P if u<.98 else [])
    # ------------------------------------------------ the night
    def y1(s,t,T,W,H):
        A,P=s.dadi(t);return s.bc(t,W,H,[(0,((-.4,-3.3,1.5),(.5,.8,.98),58,.02))],A+[s.baby(t,face('normal',eyes='dot',blink=blink(t+1.5)),None,None,PI,'b9')],P)
    def sofa_(s,t,W,H,keys,**k):
        br=.03*S_(t*1.6);A=[('momP',{**baitha(t,.54),'head':(-.15,-.14-br,-.30),'side':.12,'air':1},face('neend',mouth='o',k=.25+.2*S_(t*1.6)),(-3.02,1.62,.0),PI+.05),('dadP',{**baitha(t+1,.54),'head':(.15,-.14-br,.30),'side':-.12,'air':1},face('neend',mouth='o',k=.3+.2*S_(t*1.6+1)),(-2.38,1.64,.0),PI-.05)];return s.go(t,W,H,'baithak',look('ghar_raat',mul=(1.,.95,.98),expo=1.3),keys,A,[s.kmb.at((-2.70,1.18,.66))],**k)
    def y2(s,t,T,W,H):return s.sofa_(t,W,H,[(0,((-2.5,-.3,1.35),(-2.85,1.6,1.20),46,.04))])
    def y3(s,t,T,W,H):return s.sofa_(t,W,H,[(0,((-2.3,-1.4,1.45),(-2.70,1.6,1.05),52,-.03))])
    def y4(s,t,T,W,H):return s.bc(t,W,H,[(0,((.1,-1.25,1.1),(0,.55,.96),44,.03))],[s.baby(t,face('khush',eyes='closed' if t>.9 else 'dot',mouth='smile'),{'head':(0,-.03,.05)},None,PI,'b9',True)])
    KG=(1.45,1.15)
    def gdn(s,t,W,H,keys,f,q=None,jage=True,bun=True,ex=(),bf=None,bq=None,bb=True,**k):
        A,P=s.dadi(t,s.KG,PI-.15,f,q,jage,bun);return s.bc(t,W,H,keys,A+([s.baby(t,bf or face('normal',eyes='dot',look=(.6,0)),bq or {'head':(-.5,0,0)},None,PI,'b9',True)] if bb else []),P+list(ex),**k)
    def z1(s,t,T,W,H):
        w=wt('n28','stops')-s.t0;return s.gdn(t,W,H,[(0,((.2,-2.3,1.2),(.75,.9,1.00),52,-.03))],face('neend',mouth='o',k=.3+.25*S_(t*3)) if t<w else face('neend',eyes='closed',mouth='line'),None,False,bf=face('normal',eyes='closed' if t<w+.1 else 'wide',look=(.7,0)),bq={'head':(-.1-.5*(t>w+.15),0,0)})
    HQ0={'head':(.0,-.02,0)}
    def z2(s,t,T,W,H):w=wt('n29','opens')-s.t0;return s.gdn(t,W,H,[(0,((1.35,-.60,1.35),(1.45,1.08,1.24),40,.04))],face('normal',eyes=('dot','closed') if t>w else 'closed',mouth='line'),s.HQ0,bb=False)
    def z3(s,t,T,W,H):
        a=wt('n29','left')-s.t0;b=wt('n29','right')-s.t0;u=-E3((t-a+.15)/.15)+2*E3((t-b+.15)/.15);return s.gdn(t,W,H,[(0,((1.5,-.95,1.35),(1.45,1.08,1.22),42,-.03))],face('soch',eyes='dot',look=(.9*u,0),mouth='line'),{'head':(-.55*u,0,0)},bb=False)
    def z4(s,t,T,W,H):
        u=E3((t-.25)/.5);P=own(s.KG,PI-.15,-.05,.42,.62);return s.gdn(t,W,H,[(0,((.9,-1.7,1.3),(1.25,1.0,.95),48,.04))],face('ghamand',eyes='dot',mouth='line'),{'head':(.1,-.15,0),'hL':dict(p=(-.13-.30*u,.30+.05*u,.62-.12*u),hand='hold',dir=(.2,.8,-.2),z='top'),'hR':dict(p=(.13-.45*u,.30+.05*u,.62-.12*u),hand='hold',dir=(-.2,.8,-.2),z='top')},True,False,[s.bu.at(own(s.KG,PI-.15,-.50*u,.44,.62-.16*u),Rz(-.15)@Rx(-.9*u))],bb=False)
    def cup(s,t,W,H,keys,f,q=None,m=0.,**k):
        P=own(s.KG,PI-.15,.06,.40,.98-.06);return s.gdn(t,W,H,keys,f,{'head':(0,-.06,.05*m),'hR':dict(p=(.13,.36,1.02),hand='hold',dir=(-.5,.3,.5),z='top'),'hL':dict(p=(-.14,.24,.60),hand='flat',dir=(.6,.5,.1),z='top'),**(q or {})},True,False,[s.pya.at(P,Rz(PI+.3),1.15)],**k)
    def z5(s,t,T,W,H):return s.cup(t,W,H,[(0,((.55,-1.9,1.25),(.95,.95,1.02),50,-.03))],face('ghamand',eyes='half',look=(0,.3),mouth='line'),bf=face('hairan',eyes='wide',look=(.7,0)),bq={'head':(-.6,0,0)})
    def A1(s,t,T,W,H):m=s.m('g1');return s.cup(t,W,H,[(0,((1.15,-.75,1.35),(1.43,1.08,1.20),42,.04))],face('normal',eyes='dot',**talk(m)),None,m,bb=False)
    def A2(s,t,T,W,H):m=s.m('g1');return s.cup(t,W,H,[(0,((1.75,-1.0,1.25),(1.43,1.05,1.14),44,-.04))],face('ghamand',eyes='dot',**talk(m,'smirk')),{'hL':dict(p=(-.30,.34,.92),hand='hold',dir=(0,.3,1),z='top')},m,bb=False)
    def A3(s,t,T,W,H):m=s.m('g1');return s.cup(t,W,H,[(0,((.45,-2.0,1.2),(.80,.9,1.02),52,.03))],face('normal',eyes='dot',**talk(m)),None,m,bf=face('hairan',eyes='wide',look=(.7,0)),bq={'head':(-.6,0,0)})
    def A4(s,t,T,W,H):m=s.m('g1');return s.cup(t,W,H,[(0,((1.25,-.25,1.38),(1.42,1.08,1.28),38,-.04))],face('ghamand',eyes='dot',look=(-.5,0),**talk(m,'smirk')),{'head':(.35,-.02,.05*m)},m,bb=False)
    def A5(s,t,T,W,H):
        w=at('k2')-s.t0;u=E3((t-w+.35)/.2);return s.bc(t,W,H,[(0,((0,-1.05-.05*t,1.05),(0,.55,1.02),42,.0))],[s.baby(t,face('hairan',eyes='wide',look=(.7*(1-u),0)) if t<w-.1 else face('bore',eyes='half',look=(0,0)),{'head':(-.55*(1-u),0,0)},None,PI,'b9',True)])
C_=math.cos
MUSIC=dict(raag='khamaj',sa=52,tempo=118,seed='spybaby',motif=[(0,.5),(0,.5),(3,.5),(4,.5),(0,.5),(6,.5),(4,1)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.05,fade_out=.9)
def music(M):
    A=at;w=wt;M.hit(.02,.7);M.bed('tanav',0,w('n1','the',3)-.1,.50,.75);M.bed('rahasya',w('n1','the',3),A('n2')-.2,.40,.60);M.bed('tanav',A('n2'),A('k1')-.2,.45,.70);M.bed('rahasya',A('n3'),w('n3','and',1)-.1,.45,.80);M.hit(w('n3','both',2),.6);M.bed('jung',A('n4')-.1,A('n5')-.15,.65,1.);M.bed('pyaar',A('n5'),A('m2')-.1,.45,.60);M.bed('rahasya',A('n6'),w('n6','and',1)-.1,.35,.40);M.bed('masti',w('n6','and',1),A('n7')-.2,.45,.65)
    M.bed('tanav',A('n7'),w('n7','and')-.1,.50,.90);M.bed('masti',w('n7','and'),A('m3')-.1,.45,.45);M.bed('rahasya',A('n8'),w('n8','and')-.1,.35,.50);M.bed('masti',A('n9'),A('n10')-.3,.50,.65);M.hit(A('n10'),.5);M.bed('dar',A('n10'),A('d4')-.3,.25,.35,False);M.bed('pyaar',A('m5')-.3,A('n11')-.2,.40,.65);M.bed('dar',A('n11'),A('p1')-.1,.35,.50);M.bed('rahasya',A('n12'),A('v1')-.2,.50,.65);M.bed('tanav',A('v1'),A('n13')-.2,.40,.70)
    M.bed('jung',A('n13'),A('n14')-.1,.55,.80);M.hit(w('n13','top')-.05,.8);M.bed('tanav',A('n14'),A('v2')-.1,.55,.95);M.hit(w('v2','lets'),.5);M.bed('rahasya',A('n15'),A('v3')-.1,.35,.50);M.bed('tanav',A('n16'),A('n17')-.2,.50,.75);M.bed('tanav',A('n17'),A('n19')-.1,.35,.85);M.bed('jeet',A('n19'),A('v5')-.2,.55,.85);M.bed('masti',A('v5'),A('n20')-.1,.40,.55);M.bed('rahasya',A('n20'),A('n21')-.2,.40,.55);M.bed('tanav',A('n21'),A('w2')-.35,.40,.95)
    M.hit(A('w2'),.9);M.bed('jung',A('n22'),w('n22','and',1)-.25,.60,1.);M.bed('masti',w('n22',"there's")-.1,A('p2')-.1,.35,.50);M.bed('jeet',A('n23'),A('n24')-.2,.55,.80);M.bed('pyaar',A('m8')-.2,A('n25')-.2,.35,.65);M.bed('jeet',A('n25'),A('n26')-.3,.45,.65);M.bed('pyaar',A('n26'),A('n27')-.3,.50,.80);M.bed('raat',A('n27'),A('n28')-.1,.40,.50);M.bed('dar',A('n29'),A('g1')-.1,.35,.50);M.bed('rahasya',A('g1'),A('k2')-.3,.45,.75);M.hit(END_-.35,.7)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];st=lambda t0,n,d,g=.24,s='concrete':[A_(f'footstep_{s}_00{i%3}',t0+d*i,g) for i in range(n)]
    A_('bell-1',.05,.34);A_.amb('wind-2',0,w('n1','you'),.14);A_('whoosh-slow-medium',w('n1','sixty')-.1,.34);A_('pop-1',w('n1','head')-.05,.46);A_('shimmer-long-sparkle',w('n1','diamond')-.1,.34);A_('whoosh-slow-soft',a('n2')-.1,.26);A_('click1',w('n2','little')-.05,.34);A_('click2',w('n2','two')-.05,.34);A_('click1',w('n2','touch')-.02,.60);A_('alarm-1',w('n2','touch')+.12,.26,cut=1.2);A_('duck-1',w('k1','ducks')+.45,.34)
    A_('props-zip',w('n3','rope')-.05,.40);A_('whoosh-medium-soft',w('n3',"it's",1)-.25,.38);A_('generator-1',w('n3','behind')-.05,.24,cut=1.5);A_('hiss-1',w('n3','off')-.03,.48);A_('cloth2',w('n3','masks')-.1,.26);A_('sting-bold-short',w('n3','both',2)-.03,.38);A_('swish-medium',w('n3','both',2)+.1,.34);A_('sting-tech-short',a('m1')-.1,.20);A_('owl-1',e('d1')+.0,.26)
    A_('whoosh-fast-hard',w('n4','throws',1)-.05,.50);A_('cloth1',w('n4','net')-.03,.50);[A_('scissors-1',w('n4','cuts')-.03+.12*i,.48) for i in range(2)];A_('foley-card-slide',w('n4','library')-.05,.50);A_('whip-1',w('n4','throws',2)-.03,.55);A_('chain-1',w('n4','hook')-.05,.30);A_('foley-fabric-slide',w('n4','rolls')-.03,.55);A_('impactMetal_medium_000',w('n4','carpet')-.03,.36);A_('whoosh-1',w('n4','fly')-.05,.50,-.5);A_('whoosh-2',w('n4','spin')-.05,.50,.5);A_('impactPunch_medium_000',w('n4','fly')+.25,.40);A_('impactPunch_medium_001',w('n4','spin')+.2,.40);[A_('spring-%d'%(1+i%2),w('n4','bounce')+.28*i,.46,(-1)**i*.6) for i in range(3)];A_('impactSoft_heavy_000',w('n4','walls')-.03,.50);A_('applause-1',w('n4','best')-.05,.18);A_('swish-hard',w('n4','dodge')-.03,.48);A_('swish-hard',w('n4','same')-.03,.40)
    A_('reverse-whoosh-short-soft',a('n5')-.4,.34);A_.amb('bird-1',a('n5'),a('m2')-.1,.06);[A_('foley-plastic-slide',a('n5')+.2+.3*i,.40) for i in range(4)];A_('water_flow-1',w('n5','one'),.20,cut=1.2);A_('whoosh-fast-soft',a('m2')-.15,.30);A_('crickets-2',a('n6')+.5,.14);A_('whip-1',w('n6','and',1)+.05,.50);A_('spring-1',w('n6','rope')-.05,.46);A_('creak2',w('n6','upside')-.05,.38);A_('squish-1',w('n6','nose')-.03,.36);A_('creak1',w('n6',"nobody's"),.34)
    A_('foley-fabric-touch',a('n7')-.05,.40);[A_('footstep_carpet_00%d'%(i%4),w('n7','crawl')+.22*i,.40) for i in range(18)];A_('heartbeat-1',w('n7','fingers')-.05,.40);A_('heartbeat-1',w('n7','knees')-.05,.40);[A_('clock_tick-1',w('n7','six')-.05+.2*i,.44) for i in range(4)];A_('pop-2',w('n7','stand')-.03,.50);A_('sting-playful-short',w('n7','hoodie')-.03,.30);A_('gasp-1',a('m3')-.25,.30);A_('gasp-2',a('d3')-.25,.30);A_('creak1',w('n8','upside')-.05,.32);A_('shimmer-short-soft',w('n8','and')-.05,.28);[A_('pop-1',w('n9','pull',i)+.05,.58) for i in(1,2)];[A_('cloth4',w('n9','pull',i)-.03,.44) for i in(1,2)]
    A_('impact-deep-soft',a('n10')-.05,.44);A_.amb('wind-1',w('n10','sixty'),w('n10','nobody'),.20);[A_('heartbeat-2',w('n10','nobody')-.05+.55*i,.48) for i in range(2)];A_('sting-playful-short',e('d4')-.05,.28);A_('creak2',a('m4')-.05,.30);A_('creak3',a('d5')-.05,.30);A_('sting-warm-short',a('m6')-.15,.24)
    [A_('clap-%d'%(1+i%2),w('n11','somebody')+.62*i,.60,0,1,rv=.2,big=.4) for i in range(5)];A_('wing_flap-1',a('p1')-.15,.44);st(a('n12')-.1,3,.42,.36);A_('swish-soft',w('n12','parrot')-.05,.24);A_('phone_ring-1',w('n12','phones')-.05,.26,cut=.6);A_('sting-minimal-short',w('v1','boss',2)-.05,.26);A_('shimmer-medium-sparkle',w('v1','diamond')-.05,.36)
    A_('scissors-2',w('n13','cuts')+.08,.66);A_('whoosh-fast-medium',w('n13','fall')-.25,.44);A_('impactSoft_heavy_000',w('n13','fall')+.05,.58);A_('reverse-whoosh-medium-strong',w('n13','box')-.55,.36);A_('impactGlass_heavy_000',w('n13','top')-.05,.55);A_('cinematic-slam-big',w('n13','top')-.05,.50)
    A_('impactGlass_medium_000',w('n14','kicks')+.02,.60);A_('impactGlass_light_000',w('n14','hook')-.05,.52);A_('impactGlass_light_001',w('n14','hook')+.2,.44);A_('generator-2',w('n14','opens')-.1,.24,cut=3.5);A_('cinematic-metal-big',w('n14','opens')-.05,.44);A_('sawing-1',w('n14','slide')-.1,.14);A_('gate-1',w('n14','window')-.3,.34);A_('impactMetal_heavy_000',w('n14','arm')-.05,.44);A_.amb('wind-3',w('n14','window'),a('v2')-.1,.26);[A_('clock_tick-1',a('v2')+.35*i,.38) for i in range(5)];A_('impactMetal_medium_001',w('v2','lets')+.1,.38)
    A_('swish-soft',w('n15','looks')-.05,.30);A_('pop-1',w('n15',"he's")-.03,.34);A_('squish-2',w('n15','sock')-.03,.34);A_('laugh-1',e('v3')-.05,.18);st(a('n16'),5,.24,.26);A_('impactMetal_heavy_001',w('n16','steel')-.05,.34);[A_('clock_tick-2',w('n16','dial')+.17*i,.42) for i in range(8)];A_('impactGlass_light_000',a('m7')-.05,.36);A_('ding-1',w('m7','rings',2)-.05,.36)
    A_('foley-fabric-touch',w('n17','ear')-.03,.30);A_('heartbeat-1',w('n17','listen')-.1,.46);A_('heartbeat-1',w('n17','listen')+.6,.46)
    for l,i,k in(('n17',1,1.),('n17',2,1.12),('n18',1,1.26)):[A_('clock_tick-2',w(l,'click',i)-.50+.10*j,.40) for j in range(4)];A_('metalClick',w(l,'click',i)-.03,.75);A_('ding-1',w(l,'click',i)+.03,.34,0,k)
    A_('unlock-1',a('n19')-.15,.55);A_('gate-2',w('n19','opens')-.05,.44);A_('lever-1',w('n19','lever')-.1,.62);A_('impactMetal_heavy_002' if False else 'impactMetal_heavy_000',w('n19','stops')-.03,.55);A_('hiss-2',w('n19','stops')+.1,.30);A_('generator-1',w('n19','brings')-.05,.20,cut=2.5);A_('chime-2',w('n19','gently')-.1,.34);A_('foley-glass-touch',w('n19','down')-.03,.55);A_('foley-glass-touch',w('v5','strongest')-.05,.50);A_('foley-glass-touch',w('v5','strongest')+.2,.50);A_('swish-soft',w('n20','looks')-.03,.24,.4);A_('swish-soft',w('n20','looks',2)-.03,.24,-.4);A_('squish-1',w('n20','ears')-.05,.30)
    A_('foley-glass-slide',w('n21','tower')-.1,.36);A_('shimmer-medium-bright',w('n21','glass')-.05,.34);A_('pop-2',w('n21','take')+.15,.62);A_('breath-3',a('w2')-.42,.55);A_('whoosh-slow-hard',a('w2')-.05,.50);A_('bass-rumble-medium',a('w2'),.40);A_('foley-glass-slide',a('w2')+.6,.40)
    A_('impactGlass_heavy_000',w('n22','box')-.05,.75);A_.shards(w('n22','box')-.03,.50);[A_('impactGlass_medium_00%d'%(i%2),w('n22','lamps')-.02+.14*i,.60,(i-1)*.6) for i in range(3)];A_.shards(w('n22','lamps'),.30);A_('impactGlass_light_001',w('n22','glasses')-.03,.66);A_('pop-1',w('n22','glasses')+.02,.34);[A_('impactGlass_%s_00%d'%(('heavy','medium')[i%2],i%2),w('n22','then',3)+.45+.24*i,.55+.01*i,(i%3-1)*.4) for i in range(12)];[A_.shards(w('n22','then',3)+.45+.72*i,.30) for i in range(4)];[A_('pop-%d'%(1+i%2),w('n22','popcorn')-.1+.10*i,.34) for i in range(6)]
    A_('wind-1',w('n22','stops')+.0,.34);A_('shimmer-short-sparkle',w('n22','diamond')-.05,.34);A_('ding-2',w('n22','glass')-.05,.30);A_('sprinkle-1',w('n22','sand')-.08,.66);A_('wing_flap-2',a('p2')-.1,.34);st(a('n23'),3,.25,.30);A_('metalLatch',w('n23','left')+.2,.50);A_('metalLatch',w('n23','right')+.2,.50);A_('sting-bright-short',w('n23','same')-.05,.28)
    A_.amb('wind-2',a('n24')-.1,a('n25')-.1,.24);A_('sting-warm-short',a('m8')-.2,.20);A_('sting-warm-long',a('m9')-.15,.20);A_('whoosh-slow-medium',a('n25')-.1,.36);A_('lighter-1',a('n25')+.1,.24);A_('creak2',w('n25','window')-.1,.34);A_('laugh-2',e('n25')-.05,.20)
    A_('campfire-1',a('n26'),.16);A_('cloth1',w('n26','napkin')-.05,.44);A_('swish-soft',w('n26','looking')-.05,.26);st(w('n26','looking'),6,.28,.22,'wood');A_('foley-wood-slide',w('n26','bad')-.05,.34);A_('crickets-2',w('n26',"can't")-.1,.20);A_('pop-1',a('n27')-1.05,.55);A_('laugh-1',a('n27')-.95,.26)
    A_.amb('crickets-1',a('n27'),END_,.12);A_('clock_tick-1',a('n27')+.2,.34);A_('clock_tick-1',a('n27')+.7,.34);A_('snore-1',a('n27')+1.6,.26);A_('snore-2',w('n27',"dad's")-.05,.16);A_('snore-1',a('n28')-1.0,.34);A_('impact-deep-soft',w('n28','stops')+.1,.40)
    A_('ding-1',w('n29','opens')-.02,.34);A_('swish-soft',w('n29','left')-.1,.30,-.5);A_('swish-soft',w('n29','right')-.1,.30,.5);A_('foley-wood-touch',w('n29','down')+.1,.55);A_('porcelain-1',w('n29','teacup')-.3,.50);A_('sting-tech-short',a('g1')-.15,.24);A_('zipper-1',w('g1','zipper')-.05,.36);A_('sting-minimal-short',w('g1','ready')-.05,.30);A_('pop-2',a('k2')-.4,.34)

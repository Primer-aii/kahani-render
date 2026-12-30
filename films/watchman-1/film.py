import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(_D),'watchman_shared'))
from dadkit import *
import script
at,wt,_L=setup_lines(_D);LINES=script.lines(1);NAAM='watchman-1'
PLANTS={'pilot':('leo1','dad2'),'flash':('n18','n19'),'key':('n10','n25')};NIYAM=dict(shot=(1.,2.9),lamba=6.2,raftar=(125,240),sfx_min=40,sfx_shuru=4)
O=(0,0)
SH=[('a1',0.),('a2',at('leo1',-.06)),('a3',at('n2',-.08)),('a4',wt('n2','even',1,-.05)),('a5',wt('n2','right',1,-.12)),('a6',at('n3',-.08)),('a7',wt('n3','ring',1,-.30)),('a8',at('dad1',-.08)),('a9',at('n4',-.12)),('a10',wt('n4','class',1,-.12)),('a11',wt('n4','tyler',1,-.08)),
 ('a12',at('tyler1',-.08)),('a13',at('n5',-.18)),('a14',wt('n5','then',1,-.10)),('a15',at('dad2',-.08)),('a16',at('n6',-.15)),('a17',wt('n6','holds',1,-.15)),
 ('b1',at('n7',-.18)),('b2',wt('n7','tower',2,-.15)),('b3',wt('n7','guards',1,-.15)),('b4',at('n8',-.12)),('b5',at('n9',-.10)),('b6',wt('n9','rain',1,-.10)),('b7',wt('n9','snow',1,-.06)),('b8',wt('n9','christmas',1,-.06)),('b9',at('n10',-.12)),('b10',at('n11',-.10)),
 ('c1',at('n12',-.12)),('c1b',wt('n12','other',1,-.10)),('c1c',wt('n12','you',2,-.10)),('c2',wt('n12','by',1,-.12)),('c3',at('teach1',-.08)),('c4',at('leo2',-.08)),('c5',at('n13',-.12)),('c6',wt('n13','tiny',1,-.15)),('c7',wt('n13','one',3,-.12)),
 ('d1',at('n14',-.15)),('d2',wt('n14','every',1,-.10)),('d3',at('dad3',-.08)),('d4',at('n15',-.10)),('d5',at('dad4',-.10)),
 ('e1',at('n16',-.12)),('e2',wt('n16','monday',1,-.08)),('e3',wt('n16','tuesday',1,-.08)),('e4',wt('n16','wednesday',1,-.08)),('e5',at('leo3',-.08)),('e6',at('dad5',-.08)),('e7',at('n17',-.10)),
 ('f1',at('n18',-.15)),('f2',wt('n18','every',1,-.10)),('f3',wt('n18','three',1,-.25)),('f4',at('n19',-.12)),('f5',wt('n19','and',1,-.12)),('g1',at('n20',-.15)),('g2',wt('n20','and',1,-.10)),
 ('g3',at('n21',-.12)),('g4',at('leo4',-.08)),('g5',at('n22',-.12)),('g6',at('dad6',-.10)),('g7',at('n23',-.12)),('g8',wt('n23','still',1,-.25)),
 ('h1',at('n24',-.20)),('h2',wt('n24','drops',1,-.10)),('h3',at('n25',-.12)),('h4',wt('n25','because',1,-.10)),('h5',at('n26',-.10)),('h6',at('leo5',-.10)),('h7',at('n27',-.12)),('h8',wt('n27','so',1,-.10)),('h9',wt('n27','you',1,-.12)),('h10',wt('n27','and',1,-.15))]
END_=round(_L['n27'][1]+.45,2)
class Kahani(Base):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.door=darwaza('#c8643c');s.kn=chabi('#cfd6e2','neel');s.kd=chabi('#d9a566','dak');s.kb=chabi('#ffc21a','bat');s.kw=chabi('#e0b84a');s.tag=parchi();s.bowl=katora();s.fish=macchli();s.hole=Thing();s.hole.cyl(0,0,.004,.62,.012,'#1a1030',n=30);s.hole.tube([(math.cos(a)*(.64+.05*S_(a*7)),math.sin(a)*(.64+.05*S_(a*7)),.02) for a in np.linspace(0,2*PI,40)],.035,'#8a5a3c',6)
        s.deko=career();s.gali=Thing();s.gali.box(-.06,0,.02,.02,1.15,2.18,'#fff1cf',bevel=0,em=.35);s.gali.box(-.075,.2,.02,.02,.5,1.2,'#9fd3e8',bevel=0,em=.2);s.plane=jahaz();s.bird=kabootar();s.umb=chhatri();s.tree=ped();s.rays=[sooraj(a,b) for a,b in(('#ffb21f','#ffe7a3'),('#ff8a4d','#ffc79c'),('#3fcf8e','#a4f0c8'))];s.note=likhai(['Thank you','for tonight.']);s.pen=Thing();s.pen.tube([(-.09,0,0),(.09,0,0)],.012,'#e5383b',7);s.cake=Thing();[s.cake.cyl(0,0,.17*i,.30-.07*i,.16,'#fff6f2' if i%2==0 else '#ffb3c9',n=26,bevel=.02) for i in range(4)];s.cake.ball(0,0,.72,.05,'#e5383b',sub=3)
        s.nb=Thing();s.nb.box(0,0,0,.62,.44,.02,'#3f6fc4',bevel=.01);s.nb.box(0,0,.02,.58,.41,.012,'#fffdf4',bevel=0);[s.nb.tube([(-.24+j*.10,.16-.055*i,.036),(-.24+j*.10,.125-.055*i,.036)],.004,'#4a4668',4) for i in range(6) for j in range(5) if (i,j)<(5,3)];s.nb.box(0,0,.033,.008,.41,.004,'#cfc4a8',bevel=0);return P
    # ---------------------------------------------------------------- classroom
    LB=(-.55,2.30);DP=(3.35,1.10);DO=(4.28,.95)
    def bachche(s,t,f=None,g=None):
        f=f or {};g=g or {};S0=[('tyler',(-.34,.30)),('kid1',(.34,.30)),('maya',(-2.16,.30)),('kid2',(2.16,.30))];return [(n,{**baitha(t+i*.7,mez=.62),**g.get(n,{})},f.get(n,face('normal',blink=blink(t+i))),p,PI) for i,(n,p) in enumerate(S0)]
    def dr(s):return [s.door.at((4.22,s.DO[1],0),Rz(-PI/2)),s.deko.at()]
    def a1(s,t,T,W,H):
        p=s.LB;j=.02*S_(t*13);return s.go(t,W,H,'kaksha','ghar_din',[(0,((2.9,-2.0,2.3),(.2,2.4,1.3),62,.09)),(.34,((.15,-.35,1.15),(-.05,2.4,1.22),52,-.04)),(1.85,c(p,-14,1.7,1.05,1.14,48,.05))],[('leo',{**khada(t),'side':.03*S_(t*5),'head':(.10*S_(t*3),0,.05*S_(t*4)),'hL':dict(p=(-.16,.24,.88+j),hand='fist',dir=(.6,.2,.5),z='top'),'hR':dict(p=(.16,.24,.88-j),hand='fist',dir=(-.6,.2,.5),z='top')},face('normal',eyes='dot',look=(.6*S_(t*2.4),0),mouth='wavy',sweat=.2+t*.2,brow=(.06,-.3)),p,PI)],[s.deko.at(),s.plane.at((2.5,2.05,.86),Rz(.5),.8)],hide=AAGE)
    def a2(s,t,T,W,H):
        m=s.m('leo1');p=s.LB;w=wt('leo1','pilot')-s.t0;u=out((t-w+.1)/.2);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,16,1.95,1.12,1.10,46,-.05))],[('leo',{**khada(t),'head':(0,.08,.07*m),'hR':dict(p=(lerp(.30,.37,u),.16,lerp(.8,1.24,u)),hand='flat',dir=(-.75,.1,.65),z='top'),'hL':dict(p=(-.24,.10,.74),hand='fist',dir=(1,.2,-.2))},face('ghamand',brow=(.05,.1),sweat=.5,**talk(m,'smirk')),p,PI)],[s.deko.at(),s.plane.at((2.5,2.05,.86),Rz(.5),.8)],hide=AAGE)
    def a3(s,t,T,W,H):return s.go(t,W,H,'kaksha','ghar_din',[(0,((.2,-3.4,1.6),(0,.4,1.0),58,0)),(.62,((-1.2,-1.7,1.15),(-.6,.3,1.0),52,-.04))],s.bachche(t,{k:face('hairan',mouth='o',look=(0,0)) for k in('tyler','kid1','maya','kid2')}),[s.deko.at()])
    def a4(s,t,T,W,H):
        p=(1.15,2.35);h=PI-.1;t1=wt('n2','pen')-s.t0+.10;d=max(t-t1,0);z=max(1.02-4.9*d*d,.03);w=own(p,h,.25,.36,0);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-14,2.0,1.15,1.28,50,.03)),(t1-.05,c(p,-8,2.7,.75,.98,54,-.05))],[('teacher',{**khada(t),'head':(.35,0,.05),'hR':dict(p=(.25,.30,1.0),hand='hold' if d==0 else 'open',dir=(-.2,.3,1),z='top')},face('hairan',look=(-.7,0),mouth='o'),p,h)],[s.pen.at((w[0],w[1]-.06,z),Ry(-.9+d*9),1.2),s.deko.at()],hide=AAGE)
    def a5(s,t,T,W,H):
        w=wt('n2','opens')-s.t0-.10;o=out((t-w)/.30)*1.35;D=(3.95,.95);return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.4,-1.2,1.3),(4.1,.95,1.15),52,.05)),(w+.10,((1.75,.15,.80),(3.95,.95,1.30),54,-.06))],[('dad',{**khada(t),'head':(0,-.05,0)},face('khush',eyes='dot',blink=blink(t+1.8)),D,PI/2+.35)] if t>w+.06 else [],[s.door.at((4.22,.95,0),Rz(-PI/2)) if t<w else s.door.at((4.22-.62*S_(o)*.9,.95+.62-.62*C(o)*.2,0),Rz(-PI/2+o)),s.gali.at((4.40,.95,0)) if t>w else None,s.deko.at(),s.belt(D,PI/2+.35,t) if t>w+.06 else None],hide=KONA)
    def a6(s,t,T,W,H):
        p=s.DP;h=PI+.05;w=wt('n3','broken')-s.t0;fl=(t>w) and (int(t*11)%3>0);u=out((t-w+.1)/.2);im=s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]-.9,p[1]-1.9,.70),(p[0],p[1],.80),50,-.05)),(w-.08,((p[0]-.75,p[1]-1.9,1.15),(p[0]-.18,p[1]-.1,1.22),46,.05))],[('dad',{**khada(t),'kat':1,'head':(.25*u,-.06*u,0),'hR':dict(p=(lerp(.34,.42,u),.22,lerp(.75,1.12,u)),hand='hold',dir=(.10,.1,1),z='top',over=torch)},face('khush',eyes='dot',look=(-.6*u,.1)),p,h)],s.dr()+[s.belt(p,h,t)],hide=KONA,free=t<w);x,y=s.px(own(p,h,.44,.26,1.42));return G(im,x,y,360,k=1.) if fl else im
    def a7(s,t,T,W,H):
        p=s.DP;h=PI+.10;w=wt('n3','losing')-s.t0;q=own(p,h,.24,.26,.62);return s.go(t,W,H,'kaksha','ghar_din',[(0,((q[0]-.25,q[1]-1.35,.95),(q[0]+.02,q[1],.66),46,.04)),(w-.45,c(p,8,2.7,.85,1.05,54,-.05))],[('dad',s.pant(t) if t>w-.35 else {**khada(t),'hR':dict(p=(.40,.02,.80),hand='rest')},face('khush',eyes='dot') if t<w else face('sharm',mouth='wavy',look=(0,.8)),p,h)],s.dr()+[s.belt(p,h,t,1.12,sw=.16)],hide=KONA,free=t<w-.45)
    def a8(s,t,T,W,H):
        m=s.m('dad1');p=(2.0,1.75);h=PI+.05;return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,14,2.3,1.2,1.30,50,.03)),(.95,c(p,-8,1.75,1.15,1.40,48,-.03))],[('dad',{**khada(t),'head':(.12,-.05,.04*m),'hR':dict(p=(.26,.36,1.0+.03*S_(t*5)),hand='hold',dir=(0,.3,1),z='top',over=lunch)},face('pyaar',eyes='dot',look=(-.5,.1),**talk(m,'smile')),p,h)],[s.belt(p,h,t),s.deko.at()],hide=AAGE)
    def a9(s,t,T,W,H):
        p=(2.0,1.75);w=wt('n4','the')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-26,1.9,1.05,1.34,50,-.04))],[('dad',{**khada(t),'head':(.5*S_(t*2.5),-.05,0),'hR':dict(p=(.26,.36,.95),hand='hold',dir=(0,.3,1),z='top',over=lunch)},face('khush',eyes='dot',look=(.6*S_(t*2.5),0)),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a10(s,t,T,W,H):
        a=lambda n:face('hairan',look=(-.1,-.05),blink=blink(t*2+n));return s.go(t,W,H,'kaksha','ghar_din',[(0,((2.7,-2.4,1.5),(-.2,.5,1.0),58,.06)),(.62,((-3.1,-1.6,1.1),(-.4,.35,1.0),54,-.05))],s.bachche(t,dict(tyler=face('shaitan',mouth='smirk'),kid1=a(0),maya=face('dukhi'),kid2=a(1.3))),[s.deko.at()])
    def a11(s,t,T,W,H):
        u=out(t/.25);return s.go(t,W,H,'kaksha','ghar_din',[(0,c((-.34,.30),12,1.9,1.0,1.20,50,.05))],s.bachche(t,dict(tyler=face('shaitan',mouth='smirk'),kid1=face('khush',look=(-.6,0))),dict(tyler={'hR':dict(p=(.40,.06,lerp(.8,1.34,u)),hand='open',dir=(.1,0,1),z='top')},kid1={'head':(.5,0,0)})),[s.deko.at()])
    def a12(s,t,T,W,H):
        m=s.m('tyler1');return s.go(t,W,H,'kaksha','ghar_din',[(0,c((-.34,.30),-14,1.5,1.0,1.10,48,-.04)),(.72,((.9,-2.0,1.2),(-.05,.35,1.05),52,.05))],s.bachche(t,dict(tyler=face('ghamand',**talk(m,'smirk')),kid1=face('hasna'),kid2=face('hasna'),maya=face('gussa',look=(.6,0))),dict(tyler={'head':(0,.06,.08*m)},kid1={'side':.08*S_(t*12)})),[s.deko.at()])
    def a13(s,t,T,W,H):
        w1=wt('n5','one')-s.t0;w2=wt('n5','two')-s.t0;p=(1.0,2.0);q=s.LB;return s.go(t,W,H,'kaksha','ghar_din',[(0,((.25,-.5,1.25),(.25,2.1,1.1),52,0)),(w1-.12,c(q,16,1.35,1.05,1.14,46,-.03)),(w2-.12,c(p,-10,1.4,1.2,1.42,46,.03))],[('dad',{**khada(t),'head':(.35,-.08,0)},face('normal',look=(-.6,.2),blink=blink(t+1.2)),p,PI),('leo',{**khada(t),'head':(-.35,.12,0),'hL':dict(p=(-.12,.26,.86),hand='fist',dir=(.6,.2,.5),z='top'),'hR':dict(p=(.12,.26,.86),hand='fist',dir=(-.6,.2,.5),z='top')},face('dukhi',look=(.6,-.3),sweat=.3+t*.15,mouth='wavy'),q,PI+.1)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a14(s,t,T,W,H):
        w=wt('n5','zips')-s.t0;u=E3((t-w+.05)/.40);p=(1.0,2.0);return s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]+.25,p[1]-2.0,1.05),(p[0],p[1],lerp(.95,1.34,u)),46,.03))],[('dadz' if t>w+.22 else 'dad',{**khada(t),'kat':1,'hR':dict(p=(.05,.26,lerp(.66,.98,u)),hand='fist',dir=(-.3,.2,1),z='top'),'hL':dict(p=(-.14,.22,.68),hand='fist',dir=(.5,.2,0),z='top')},face('ghamand',look=(0,0),mouth='flat'),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE,free=True)
    def a15(s,t,T,W,H):
        m=s.m('dad2');p=(1.0,2.0);w=wt('dad2','and')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]-1.1,p[1]-3.0,.95),(p[0]+.35,p[1],1.30),52,-.06)),(w-.08,c(p,20,2.35,1.05,1.40,48,.04))],[('dadz',{**kamar(t),'head':(0,.03,.04*m)},face('ghamand',eyes='half',**talk(m,'smirk')),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a16(s,t,T,W,H):
        w=wt('n6','gives')-s.t0;u=E3(t/.5);p=(.75,2.0);q=s.LB;k=t>w+.12 and t<w+.62;return s.go(t,W,H,'kaksha','ghar_din',[(0,((.1,-.2,1.35),(.1,2.1,1.05),52,.04)),(w-.05,c(p,-6,1.45,1.2,1.42,46,-.04))],[('dadz',{**khada(t),'lean':.18*u*(1-E3((t-.9)/.3)),'head':(.35,-.05,.06*k),'hR':dict(p=(.40,.34,lerp(1.,.92,u)),hand='hold',dir=(.2,.3,1),z='top',over=lunch)},face('khush',eyes=('dot','happy') if k else 'dot',look=(-.5,.1),mouth='smirk'),p,PI),('leo',{**khada(t),'head':(-.35,.1,0)},face('hairan',look=(.6,-.3)) if t<w else face('khush',eyes='dot',look=(.6,-.3)),q,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a17(s,t,T,W,H):
        x=1.2+1.15*t;h=PI*1.5+.05;return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.6,-1.2,1.0),(2.1,1.5,.95),56,.04)),(1.15,((2.0,-1.5,1.5),(3.2,1.4,.95),52,-.04))],[('dadz',{**s.pant(t,chal(t*.95,.8))},face('khush',eyes='dot',look=(0,.3)),(x,1.45),h-.45)],s.dr()+[s.belt((x,1.45),h-.45,t*2,sw=.25)],hide=KONA)
    # ---------------------------------------------------------------- the tower, two mysteries
    TW=(0,10.)
    def tow(s,h=9,m=20):return [s.minar.at((*s.TW,0)),s.taal.at((*s.TW,0))]
    def b1(s,t,T,W,H):p=(-.6,4.2);return s.go(t,W,H,'maidan','shaam',[(0,((5.2,-5.0,.8),(0,8.,7.6),62,-.07)),(1.55,((1.3,.9,.9),(-.35,4.4,1.60),56,.05))],[('dad',{**khada(t),'hR':dict(p=(.36,.14,1.40),hand='flat',dir=(-.75,.1,.6),z='top')},face('ghamand',eyes='dot',mouth='flat'),p,PI)],s.tow()+[s.belt(p,PI,t)])
    def b2(s,t,T,W,H):w=wt('n7','twenty')-s.t0;return s.go(t,W,H,'maidan','shaam',[(0,((4.2,1.5,2.2),(0,8.4,6.4),58,.06)),(w-.25,((-2.3,3.6,.5),(0,8.4,10.5),60,-.09))],[],s.tow()+[dhool([((-1.2+i*.9,7.4,.05+.02*S_(t+i)),.16) for i in range(4)],'#b9a88c')])
    def b3(s,t,T,W,H):
        w=wt('n7',"doesn't")-s.t0;j=.05*S_(t*18)*math.exp(-3*max(t-w,0))*(t>w);u=t-w-.05;bd=np.array([.62,s.TW[1]-2.35,12.46])+(np.array([1.9*u,-.6*u,1.6*u+.5*u*u]) if u>0 else [0,0,0]);web=Thing();[web.tube([(.95+q*.02,s.TW[1]-2.16,13.75-q*.10),(1.30-abs(q-3)*.02,s.TW[1]-2.16,13.20+q*.02)],.006,'#e8ecf4',4) for q in range(6)]
        return s.go(t,W,H,'maidan','shaam',[(0,((-1.7,3.4,11.4),(0,7.9,12.7),54,.05)),(w-.05,((1.5,4.2,12.4),(.25,7.9,12.75),52,-.06))],[],[s.minar.at((*s.TW,0)),s.taal.at((*s.TW,0),Ry(j)),s.bird.at(bd,Rz(.25*S_(t*5))@Ry(-.5*(u>0)+.12*S_(t*9)),1.7),web.at()])
    def b4(s,t,T,W,H):
        p=(.2,-.2);w=wt('n8','two')-s.t0;return s.go(t,W,H,'kamra','ghar_din',[(0,c(p,18,2.3,1.0,1.10,52,.05)),(w-.05,c(p,-12,1.5,.95,1.12,48,-.05))],[('leo',{**khada(t),'head':(0,.03,.06*S_(t*2)),'hR':dict(p=(.32,.24,1.14),hand='peace',dir=(.1,.1,1),z='top')},face('soch' if t<w else 'ghamand',look=(0,0),mouth='flat'),p,PI)])
    HD=(0,4.2,.12)
    def rat(s,t,W,H,keys,sky='raat',extra=(),x0=-1.5,v=1.5,hat=None,f=None,rn=False):
        x=x0+v*t;h=PI*1.5-.55;q=chal(t*1.05,.9) if not rn else bhaag(t*1.6);q={**q,'hR':dict(p=(.30,.32,.92),hand='hold',dir=(.0,.7,.6),z='top',over=torch)};im=s.go(t,W,H,'sadak',sky,keys,[('dad',q,f or face('normal'),(x,0),h)],[s.belt((x,0),h,t*2,sw=.22),*extra]);a,b=s.px(own((x,0),h,.30,.60,1.12));return G(im,a,b,420,k=.8)
    def b5(s,t,T,W,H):
        w=wt('n9','two')-s.t0;p=(-2.10,1.62,.50)
        if t<w+.60:
            u=E3((t-w)/.18);return s.go(t,W,H,'kamra_bade',GR(),[(0,((-.2,-2.0,1.7),(-1.9,1.4,1.0),54,.05)),(w-.02,((-1.2,-.7,1.35),(-2.05,1.5,1.22),50,-.05))],[('dadp',{**zameen(t),'head':(0,lerp(-.30,.02,u),.14*(1-u))},face('neend',mouth='o',k=.4+.3*S_(t*3)) if u<.5 else face('normal',eyes='wide',pupil=.9,mouth='flat'),p,PI-.25)],[s.quilt('#c8643c')],shake_=0)
        t-=w+.60;x=-1.5+1.45*t;h=PI*1.5-.55;q={**chal(t*1.05,.9),'hR':dict(p=(.42,.30,.98),hand='hold',dir=(.2,.8,.35),z='top',over=torch)};im=s.go(t,W,H,'sadak',NIGHT(),[(0,((-3.4,-4.8,.9),(-.9,.3,1.25),58,-.06)),(.85,((1.6,-2.9,1.0),(-.1,0,1.15),54,.05))],[('dad',q,face('normal',look=(.4,0)),(x,0),h)],[s.belt((x,0),h,t*2,sw=.22)]);return G(im,*s.px(own((x,0),h,.46,.70,1.16)),420,k=.8)
    def quilt(s,col='#5f7fb8'):
        k='_q'+col
        if not hasattr(s,k):q=Thing();q.box(0,0,0,1.44,1.05,.24,col,'cloth',.10);q.box(0,.50,.17,1.45,.20,.09,'#ffffff','cloth',.04);setattr(s,k,q)
        return getattr(s,k).at((-2.1,.86,.50))
    def b6(s,t,T,W,H):
        x=-.8+1.1*t;h=PI*1.5-.5;q={**chal(t*1.3,.9),'lean':.25,'hR':dict(p=(.26,.32,1.02),hand='fist',dir=(0,.3,1),z='top')};u=own((x,0),h,.26,.40,.86);im=s.go(t,W,H,'bazaar',NIGHT(),[(0,((1.5,-4.0,.8),(.15,.2,1.55),62,.07))],[('dad',q,face('dard',eyes='squeeze',mouth='grit'),(x,0),h)],[s.belt((x,0),h,t*2,sw=.3),s.umb.at(u,Ry(-.35+.12*S_(t*14))),barish(t,150,box=(-5,5,-1.4,2.6))]);return FX.streaks(im,1100,300,-1,.5,16,int(t*15),(160,420),420,a=.35,w=4)
    def b7(s,t,T,W,H):
        p=(-2.2,-.3);h=PI-.35;sn=puff([((p[0]+.02,p[1]-.02,2.04),.20),((p[0]-.16,p[1]-.03,1.99),.13),((p[0]+.19,p[1]-.03,1.99),.13)]);bh=puff([((-6+i*.75,-1.9+.35*S_(i*2.1),-.12),.36+.10*S_(i*3.3)) for i in range(17)]+[((-6.2+i*1.0,1.3+.3*S_(i*1.7),-.16),.40) for i in range(12)],'#f4f8ff');return s.go(t,W,H,'padosi',NIGHT(),[(0,((-3.2,-3.6,1.15),(-2.0,0,1.25),54,-.06))],[('dad',{**chal(t*.8,.6),'lean':.18,'hL':dict(p=(-.15,.22,1.0),hand='fist',dir=(.6,.1,.3),z='top'),'hR':dict(p=(.15,.22,.92),hand='fist',dir=(-.6,.1,.3),z='top')},face('normal',mouth='wavy',brow=(.05,-.3),blush=1),p,h)],[s.belt(p,h,t),sn,bh,barish(t,170,True,box=(-6,3,-2.4,3))])
    def b8(s,t,T,W,H):
        L=[]
        for i in range(30):x=-5.0+i*.34;L.append(((x,1.7,2.85+.28*abs(S_(i*.62))),.055))
        G_=Thing();[G_.ball(*p,r,('#ff4d5e','#ffd23a','#4dd08a','#6fb7ff')[(i+int(t*4))%4],sub=2,em=.9) for i,(p,r) in enumerate(L)];w=wt('n9','it',1)-s.t0;p=(-.35,.0);h=PI+.25;return s.go(t,W,H,'sadak',NIGHT(),[(0,((-1.9,-4.4,1.2),(.3,.6,1.45),58,.05)),(max(w-.05,.55),((.9,-2.6,1.1),(-.1,.1,1.30),52,-.05))],[('dads',{**khada(t),'hL':dict(p=(-.40,.16,1.18+.05*S_(t*9)),hand='open',dir=(-.3,.2,1),z='top')},face('khush',eyes='happy'),p,h)],[s.belt(p,h,t),s.tree.at((1.15,.9,0)),barish(t+3,110,True,box=(-4,4,-1.6,2.5)),G_.at(),puff([((-4+i*.7,1.9+.2*S_(i*2.),-.1),.30) for i in range(12)],'#f4f8ff')])
    # ---------------------------------------------------------------- one more key
    TB=(-1.4,-.12,.62)
    def b9(s,t,T,W,H):
        w=wt('n10','one')-s.t0;x,y,z=-1.30,-.02,.655;kx,ky=x+.52,y-.02;b=1+.30*math.exp(-6*max(t-w,0))*math.cos(max(t-w,0)*24)*(t>w)
        im=s.go(t,W,H,'ghar','subah' if False else 'ghar_din',[(0,((.4,-2.7,1.8),(-1.1,.25,.85),54,.05)),(w-.20,((-1.0,-1.65,1.62),(-1.0,.22,.82),50,-.05))],[('leo',{**khada(t),'lean':.10,'head':(.0,-.12,0),'hL':dict(p=(-.22,.32,.74),hand='flat',dir=(.4,.5,0),z='top')},face('khush' if t<w else 'hairan',eyes='dot' if t<w else 'wide',look=(0,.6)),(-1.0,.88),PI)],[s.ring.at((x,y+.17,z),Rx(-PI/2+.04),1.25),s.kw.at((kx,ky,z+.02+max(0,(w-t))*6),Rx(-PI/2)@Ry(.5),.42*b) if t>w-.25 else None],hide=MEZ);return FX.pop(im,*s.px((kx,ky-.05,z+.03)),t-w,260)
    def b10(s,t,T,W,H):
        w=wt('n11','since')-s.t0;p=(-.3,-.3)
        if t<w:
            d=int(t/.34);v=t-d*.34;K=[(.25,-1.25,1.35),(-2.6,-1.05,1.15),(-1.2,-1.75,1.75),(.1,-1.6,1.0),(-2.2,-1.7,1.5),(-1.3,-1.2,1.2)][d%6];return s.go(v+.2,W,H,'ghar',('subah','din','shaam')[d%3] and ('ghar_din','ghar_shaam',GR())[d%3],[(0,(K,(-1.3,.0,.70),46,.06*(-1)**d))],[],[s.ring.at((-1.3,.16,.655),Rx(-PI/2+.04),1.05+.10*d),*[s.kw.at((-1.75+.17*i,-.24+.05*(i%2),.68),Rx(-PI/2)@Ry(.4*i),.30) for i in range(d+1)]],hide=MEZ)
        return s.go(t-w,W,H,'kamra_bade',look('sapna',expo=1.12),[(0,((.75,-2.5,1.0),(.25,-.1,.72),50,.03))],[('leo5',{**zameen(t),'hL':dict(p=(-.22,.30,.55+.03*S_(t*9)),hand='open',dir=(0,.4,1),z='top'),'hR':dict(p=(.22,.30,.55-.03*S_(t*9)),hand='open',dir=(0,.4,1),z='top'),'head':(0,.05,.1*S_(t*4))},face('hasna'),(-.05,-.2),PI-.2),('dadp',{**zameen(t+1),'head':(.35,-.12,0),'hR':dict(p=(.30,.34,.72),hand='fist',dir=(0,.4,.6),z='top')},face('pyaar',eyes='happy',mouth='smile'),(.85,.05),PI-.35)],[s.ring.at((.42,-.40,.80),Ry(.35*S_(t*5)),.9)])
    # ---------------------------------------------------------------- learning to count
    def c1(s,t,T,W,H):
        p=(-.35,.0);d=(.40,.25);return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.08,.98,.88),expo=1.1),[(0,((-1.5,-2.9,1.2),(.1,.1,1.0),54,.04)),(1.15,((-.25,-2.35,1.0),(.02,.1,1.08),52,-.05))],[('dad',{**khada(t),'head':(.3,-.18,0)},face('khush',eyes='happy',look=(-.4,.5)),d,PI-.1),('leo5',{**ishara((-.75,.35,.05),'L',t),'head':(-.40,.03+.04*S_(t*8),0)},face('khush',eyes='dot',look=(.7,.1),mouth='talk',k=.3+.3*S_(t*9)),p,PI+.35)],[s.belt(d,PI-.1,t,1.15,sw=.14)],free=t>1.1)
    def c1b(s,t,T,W,H):
        p=(.45,-.25);B=[((-.45,-.35),0,'#e5383b'),((-.45,-.35),1,'#3f9fe0'),((-.45,-.35),2,'#ffc21a'),((-.12,-.62),0,'#57b53a'),((-.12,-.62),1,'#ff8fa3')];T_=Thing()
        for (x,y),i,c_ in B:T_.box(x+.02*S_(i*3),y,.27*i,.26,.26,.26,c_,bevel=.03)
        return s.go(t,W,H,'kamra','ghar_din',[(0,((-1.3,-2.6,.75),(.0,-.3,.62),50,-.05))],[('kid2',{**zameen(t),'hR':dict(p=(.36,.40,.62+.03*S_(t*8)),hand='hold',dir=(.2,.4,.6),z='top'),'head':(.35,-.05,0)},face('hasna'),p,PI+.35)],[T_.at(),s.basket() if False else None])
    def c1c(s,t,T,W,H):
        d=(.30,.30);p=(-.42,-.05);return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.08,.98,.88),expo=1.1),[(0,((1.10,-2.15,1.30),(-.02,.1,1.10),54,.05))],[('dad',{**khada(t),'head':(.35,-.25,0)},face('khush',eyes='happy'),d,PI-.1),('leo5',{**khada(t),'head':(-.35,.02,.05*S_(t*5)),'hL':dict(p=(-.34,.20,.98+.03*S_(t*10)),hand='open',dir=(-.8,.2,.4),z='top')},face('chamak',mouth='o'),p,PI+.35)],[s.belt(d,PI-.1,t*1.6,1.35,sw=.22)],free=True)
    def c2(s,t,T,W,H):
        p=(-.4,2.3);w=wt('n12','one')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.5,-.2,1.3),(.1,2.3,.95),54,-.05)),(w-.15,c(p,10,1.35,.80,.86,48,.05))],[('leo5',{**bol(t*1.3),'head':(.1*S_(t*4),.04,.06*S_(t*6))},face('khush',eyes='dot',mouth='talk',k=.4+.4*S_(t*13)),p,PI),('teacher',{**khada(t),'lean':.10,'head':(.3,-.15,0)},face('khush',eyes='dot',look=(-.6,.5)) if t<w else face('hairan',look=(-.6,.5),mouth='o'),(.75,2.45),PI)],[s.deko.at()],hide=AAGE)
    def c3(s,t,T,W,H):
        m=s.m('teach1');p=(.75,2.45);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-10,1.6,1.15,1.32,48,.04))],[('teacher',{**taali(t),'head':(.12,-.05,.06*m)},face('chamak',**talk(m,'smile')),p,PI)],[s.deko.at()],hide=AAGE)
    def c4(s,t,T,W,H):
        m=s.m('leo2');p=(-.4,2.3);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-8,1.05,.80,.88,46,-.04))],[('leo5',{**khada(t),'head':(0,.05,.05*m)},face('normal',eyes='dot',**talk(m,'flat')),p,PI)],[s.deko.at()],hide=AAGE)
    def keyshot(s,t,W,H,k,sc=1.,ph=0.,b=0,dz=.0):
        p=np.array([0.,-1.4,1.46+dz]);pop=1+.35*math.exp(-7*t)*math.cos(t*22);R_=Thing()
        return s.go(t,W,H,'ghar','ghar_din',[(0,((-.45,-2.9,1.22),(0,-1.4,1.22),42,.05)),(.80,((.40,-2.6,1.30),(0,-1.4,1.24),42,-.06))],[],[k.at(p,Rz(.6*S_(t*1.9+ph))@Ry(.10*S_(t*2.3)),sc*pop),s.rays[b].at((0,-.95,1.25),Ry(t*.25))])
    def c5(s,t,T,W,H):
        w=wt('n13','the')-s.t0
        if t<w-.05:return s.go(t,W,H,'ghar','ghar_din',[(0,c((-.2,-.4),12,1.7,.95,1.1,50,.04))],[('leo',{**khada(t),'hR':dict(p=(.26,.30,1.02),hand='point',dir=(.1,.2,1),z='top')},face('ghamand',eyes='dot'),(-.2,-.4),PI)],[s.ring.at((-.62,-.75,1.30),Ry(.15*S_(t*4)),1.2)])
        return s.keyshot(t-w,W,H,s.kn,.55,0.,0,-.13)
    def c6(s,t,T,W,H):return s.keyshot(t,W,H,s.kd,.95,1.,1,-.13)
    def c7(s,t,T,W,H):
        w=wt('n13','nobody')-s.t0
        if t<w-.05:return s.keyshot(t,W,H,s.kb,.62,.4,2,-.13)
        p=(.1,-.1);return s.go(t-w,W,H,'ghar','ghar_din',[(0,((-.3,-2.4,1.2),(.1,0,1.22),50,-.04))],[('dad',{**khada(t),'head':(.4,0,0)},face('sharm',look=(-.7,-.2),mouth='wavy',sweat=.4),(.45,.0),PI),('leo',{**khada(t),'head':(-.3,.12,0)},face('soch',look=(.5,-.4)),(-.45,-.1),PI+.2)],[s.belt((.45,.0),PI,t)])
    # ---------------------------------------------------------------- subscribe gag
    def d1(s,t,T,W,H):
        p=(-.2,-.5);w=wt('n14','want')-s.t0;return s.go(t,W,H,'ghar','ghar_din',[(0,c(p,16,2.4,1.1,1.05,52,.05)),(w-.1,c(p,-4,1.25,1.05,1.12,46,-.04))],[('leo',{**khada(t),'lean':.10,'hR':dict(p=(.30,.36,1.06+.03*S_(t*8)),hand='point',dir=(-.1,1,.15) if t<w else (.1,.1,1),z='top')},face('shaitan',eyes='dot',mouth='smirk') if t>w else face('khush',eyes='dot'),p,PI)])
    DK=(1.35,.55)
    def d2(s,t,T,W,H):
        w=wt('n14','go')-s.t0;p=s.DK;return s.go(t,W,H,'ghar','ghar_din',[(0,((-1.0,-2.6,1.3),(.7,.3,1.05),56,-.05)),(w-.1,c((-.45,-.7),10,1.3,1.05,1.12,48,.05))],[('dad',{**khada(t),'hR':dict(p=(.22,.32,1.08),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('cup'))},face('khush',eyes='dot',blink=blink(t+1)),p,PI-.1),('leo',{**khada(t),'head':(-.2 if t<w else 0,0,0),'hL':dict(p=(-.36,.18,1.02),hand='thumb' if t<w else 'point',dir=(-.8,.1,.4) if t<w else (0,1,-.35),z='top',**({'flip':-1} if t<w else {}))},face('shaitan',eyes='dot',mouth='smirk'),(-.45,-.7),PI+.05)],[s.belt(p,PI-.1,t)])
    def girti(s,t,n,p,rate=9.):
        o=[];r=np.random.default_rng(3)
        for i in range(n):
            t0=i/rate;u=t-t0;a=(s.kn,s.kw,s.kd,s.kw)[i%4]
            if 0<=u<.42:o.append(a.at((p[0]-.24+r.uniform(-.05,.05),p[1]-.3,.95+5.*(.42-u)),Ry(u*9+i),.42))
        return o
    def d3(s,t,T,W,H):
        m=s.m('dad3');p=s.DK;w=wt('dad3','did')-s.t0;k=1+min(max(t-.2,0)*.35,1.);d=.07*E3((t-w)/1.0);return s.go(t,W,H,'ghar','ghar_din',[(0,c(p,-10,1.9,1.05,1.20,50,.04)),(1.05,((p[0]-.5,p[1]-1.5,.6),(p[0]-.1,p[1],.95),52,-.06)),(w+.1,c(p,10,1.8,1.1,1.25,50,.06))],[('dad',{**khada(t),'hip':(0,0,-d),'side':.10*E3((t-w)/.6),'head':(.15,-.12,.05*m)},face('soch',look=(-.3,.7),**talk(m)) if t<w else face('hairan',look=(-.3,.6),**talk(m,'o')),p,PI)],[s.belt(p,PI,t,k,sw=.2,z=.86-d*.8)]+s.girti(t,int(T*7),p,7.))
    FR=(2.42,1.55)
    def d4(s,t,T,W,H):
        w=wt('n15',"he's")-s.t0;k=1.9+.7*min(t/2.,1);p=s.FR if t>w-.2 else s.DK;st=wt('n15','okay')-s.t0
        if t<w-.2:return s.go(t,W,H,'ghar','ghar_din',[(0,((p[0]-1.2,p[1]-2.6,.8),(p[0]-.1,p[1],1.05),56,-.08)),(st-.1,c((-.45,-.7),6,1.25,1.0,1.1,48,.07))],[('dad',{**s.pant(t*2),'side':.12*S_(t*9),'lean':.2,'hip':(0,0,-.10)},face('hairan',mouth='shout',k=.6,sweat=.4),p,PI),('leo',{**khada(t),'hL':dict(p=(-.34,.28,1.08),hand='stop',dir=(0,.3,1),z='top'),'hR':dict(p=(.34,.28,1.08),hand='stop',dir=(0,.3,1),z='top')} if t>st-.15 else khada(t),face('hairan',mouth='shout',k=.7),(-.45,-.7),PI)],[s.belt(p,PI,t*2,k,sw=.35,z=.80)]+s.girti(t,40,p,13.),shake_=.04)
        return s.go(t-w+.2,W,H,'ghar','ghar_din',[(0,((.6,-1.6,1.0),(2.4,1.5,1.0),54,.10))],[('dad',{**khada(t),'side':-.30,'lean':.12,'hip':(0,0,-.08),'hL':dict(p=(-.44,.10,1.24),hand='flat',dir=(-.3,.3,1),z='top'),'hR':dict(p=(-.20,.26,1.0),hand='flat',dir=(-.5,.3,.6),z='top')},face('dard',eyes='squeeze',mouth='grit',laal=.4),p,PI)],[s.belt(p,PI,t*2,2.5,sw=.2,z=.78)],shake_=.03)
    def d5(s,t,T,W,H):
        m=s.m('dad4');p=(.62,.10);up=E3((t-.10)/.35);q=(p[0]+.02,p[1]+.02,lerp(-2.2,-.80,up));return s.go(t,W,H,'ghar','ghar_din',[(0,((.0,-3.0,2.5),(.30,.1,.45),52,.04)),(1.05,((-.75,-2.1,1.05),(.25,.05,.72),52,-.05))],[('dad',{**khada(t),'air':1,'head':(.30,.10,.05*m),'hL':dict(p=(-.42,.12,1.12),hand='flat',dir=(-1,.2,0),z='top'),'hR':dict(p=(.42,.12,1.12),hand='flat',dir=(1,.2,0),z='top')},face('hairan',look=(-.6,-.3),**talk(m,'flat')),q,PI-.1),('leo',{**khada(t),'lean':.20,'head':(-.30,-.18,0)},face('hairan',look=(.5,.6),mouth='o') if t<1.5 else face('sharm',look=(.4,.6),mouth='wavy'),(-.60,.10),PI+.35)],[s.hole.at((*p,0)),puff([((p[0]+.62*C(i*.9),p[1]+.62*S_(i*.9),.06+.30*((i*.2+t*.5)%1)),.10*(1-((i*.2+t*.5)%1))) for i in range(9)],'#e9dcc8')])
    # ---------------------------------------------------------------- smells
    def aaya(s,t,W,H,keys,q,f,pr,hz=PI):
        p=(.35,.0);return s.go(t,W,H,'ghar','ghar_din',keys,[('dad',{**khada(t),**q},f,p,hz),('leo',{**khada(t),'head':(-.3,.08,0),'hL':dict(p=(-.06,.27,1.02),hand='fist',dir=(.5,.2,.4),z='top')},face('soch',look=(.6,-.3),mouth='wavy'),(-.62,-.1),PI+.25)],[s.belt(p,hz,t)]+pr)
    def e1(s,t,T,W,H):return s.go(t,W,H,'ghar','ghar_din',[(0,((-2.0,-3.0,1.4),(.5,.4,1.0),58,.05)),(1.35,((1.7,-2.2,1.1),(.2,.2,1.05),54,-.05))],[('dad',{**(chal(t*.8,.8) if t<1.6 else khada(t)),'lean':.10},face('thaka',bags=1),(1.9-.85*min(t,1.6),.2),PI-.5),('leo',{**khada(t),'head':(-.3,.05,0)},face('normal',look=(.6,-.2)),(-.62,-.1),PI+.25)],[s.belt((1.9-.85*min(t,1.6),.2),PI-.5,t)])
    def e2(s,t,T,W,H):
        p=(.35,0);L=[]
        for i in range(16):
            u=(i*.137+t*.55)%1.;sg=(-1,1)[i%2];L.append(((p[0]+sg*(.20+.30*u+.06*S_(i*2.+t*2)),p[1]+.10,1.15+1.15*u),.05+.11*u*(1-u)*2.6))
        return s.aaya(t,W,H,[(0,c(p,-14,2.5,1.1,1.36,54,.05))],{},face('thaka',bags=1,mouth='wavy',laal=.12),[puff(L,'#a8a3b5')])
    def e3(s,t,T,W,H):
        p=(.35,0);return s.aaya(t,W,H,[(0,c(p,24,2.25,1.15,1.46,54,-.05))],{},face('bore',mouth='flat'),[s.fish.at((p[0]-.02,p[1]-.04,1.95+.02*abs(S_(t*14))),Rz(.15)@Ry(.10*S_(t*14)),.95),s.fish.at((p[0]+.36,p[1]-.34,1.02),Ry(1.2+.2*S_(t*12)),.8),s.fish.at((p[0]-.36,p[1]-.34,.98),Ry(1.9-.2*S_(t*11)),.65)])
    def e4(s,t,T,W,H):
        p=(.35,0);cr=puff([((p[0]-.30,p[1]-.30,1.66),.07),((p[0]+.26,p[1]-.34,1.52),.05),((p[0]-.12,p[1]-.36,1.14),.06),((p[0]+.18,p[1]-.34,1.02),.05)],'#fff6f2');return s.aaya(t,W,H,[(0,c(p,-20,3.3,1.0,1.55,54,.04)),(.85,((p[0]-.5,p[1]-2.3,1.50),(p[0],p[1],1.72),50,-.04))],{},face('khush',eyes='happy',mouth='tongue'),[s.cake.at((p[0]+.02,p[1]-.05,1.94),Ry(.08+.04*S_(t*5)),.66),cr])
    SE=(-.98,.84)
    def khana(s,t,W,H,keys,dq,df,lf,ex=()):
        D=s.SE;return s.go(t,W,H,'ghar','ghar_shaam',keys,[('dad',{**baitha(t,mez=.62),**dq},df,D,PI),('leo',{**baitha(t+1,mez=.62),'head':(-.4,.05,0)},lf,(-1.84,.84),PI)],[s.bowl.at((D[0],D[1]-.52,.62),k=1.1),s.bowl.at((-1.84,.32,.62)),*ex],hide=MEZ)
    def e5(s,t,T,W,H):
        m=s.m('leo3');return s.khana(t,W,H,[(0,((-2.0,-1.75,1.50),(-1.5,.8,1.02),50,.04))],{'head':(0,-.25,.05*S_(t*2))},face('neend',mouth='line',bags=1),face('soch',look=(.6,0),**talk(m)))
    def e6(s,t,T,W,H):
        m=s.m('dad5');return s.khana(t,W,H,[(0,((-.55,-1.55,1.35),(-1.0,.84,1.12),46,-.03))],{'head':(.15,-.12-.10*E3(t/1.4),.05*S_(t*2)),'lean':.10},face('thaka',eyes='half',bags=1,look=(-.3,.2),**talk(m,'smile')),face('soch',look=(.6,0)))
    def e7(s,t,T,W,H):
        w=wt('n17','soup')-s.t0;u=inn((t-w+.32)/.32,2.2);D=s.SE;z=t-w;ex=[tukde(fling(26,(D[0],D[1]-.52,.74),z,2,(.4,1.6),(1.2,2.8),(.03,.06)),('#ff9f43','#ffb867'))] if 0<z<.9 else [];return s.khana(t,W,H,[(0,((-1.75,-2.1,1.65),(-1.3,.6,.92),52,.04))],{'lean':.10+.95*u,'head':(0,-.25*(1-u)-.2,0)},face('neend',mouth='line',bags=1),face('normal',look=(.6,0)) if z<.05 else face('bore',look=(.6,.3)),ex)
    # ---------------------------------------------------------------- three flashes
    def flash(s,im,x,y,t,T0,r=520,k=1.1):
        for a in T0:
            u=t-a
            if 0<=u<.26:im=G(im,x,y,r,k=k*(1-u/.34))
        return im
    def f1(s,t,T,W,H):
        w=wt('n18','you',3)-s.t0;p=(-.5,0);d=(.35,.1);L=look('subah',expo=1.1);return s.go(t,W,H,'sadak',L,[(0,((-2.4,-4.0,1.0),(-.1,0,1.0),56,-.04)),(w-.1,((.75,-2.7,.95),(-.12,.05,1.05),52,.05))],[('dad',{**kamar(t),'head':(.25,-.12,0)},face('khush',eyes='happy'),d,PI),('leo5',{**kamar(t),'head':(-.2,.12,0)},face('ghamand',eyes='happy' if t<w else 'dot',look=(.2,-.2),mouth='smile'),p,PI)],[s.belt(d,PI,t)])
    WIN=(0,5.0,4.35)
    def f2(s,t,T,W,H):
        x=-1.0+.75*t;p=(min(x,.6),0);im=s.go(t,W,H,'sadak',NIGHT(),[(0,((-3.4,-4.6,.8),(-.3,.6,1.8),60,-.06)),(1.35,((1.7,-3.0,1.0),(.4,0,1.35),54,.05))],[('dad',{**(chal(t*.9,.8) if x<.6 else khada(t)),'head':(0,.15*(x>.6),0),'hR':dict(p=(.32,.28,1.05),hand='hold',dir=(.0,.4,1),z='top',over=torch)},face('khush',eyes='dot',look=(.2,-.5)),p,PI-.35 if x<.6 else PI-.1)],[s.belt(p,PI-.1,t)]);return im
    def f3(s,t,T,W,H):
        T0=[wt('n18','three')-s.t0+.10+.42*i for i in range(3)];w=wt('n18','it',1)-s.t0;p=(.4,.2);h=PI-.1
        if t<w-.05:
            im=s.go(t,W,H,'sadak',NIGHT(),[(0,c(p,-6,2.4,.8,1.40,52,.04))],[('dad',{**khada(t),'head':(0,.22,0),'hR':dict(p=(.32,.26,1.34),hand='hold',dir=(-.1,.3,1),z='top',over=torch)},face('pyaar',eyes='dot',look=(.1,-.8)),p,h)],[s.belt(p,h,t)]);return s.flash(im,*s.px(own(p,h,.31,.36,1.72)),t,T0,900,1.25)
        q=(.72,1.75);im=s.go(t-w,W,H,'kamra',GR(),[(0,((-.75,-.25,1.10),(.45,1.95,1.12),52,-.04))],[('leo5',{**khada(t),'head':(.45,.14,0),'hR':dict(p=(.20,.30,1.0),hand='flat',dir=(0,.5,1),z='top')},face('pyaar',eyes='dot',look=(-.5,-.4)),q,PI/2+.75)]);return s.flash(im,*s.px((.25,2.6,1.75)),t-w,(.05,.40,.75),1300,.9)
    BD=(-2.10,1.62,.50)
    def f4(s,t,T,W,H):
        w=wt('n19','so')-s.t0;u=E3((t-w)/.25);im=s.go(t,W,H,'kamra',GR(),[(0,((-.8,-1.4,1.5),(-2.05,1.5,.98),50,.04)),(w-.1,((-1.65,-.55,1.1),(-2.08,1.55,1.0),46,-.04))],[('leo5',{**zameen(t),'head':(-.45*u*S_(max(t-w,0)*3),-.05,.12*(1-u))},face('neend') if t<w else face('shaitan',eyes='dot',look=(.6,0),mouth='smirk'),s.BD,PI-.3)],[s.quilt()]);return im
    def f5(s,t,T,W,H):
        a=wt('n19','three')-s.t0;T0=[a+.42*i for i in range(3)];q=(.30,1.70)
        if t<a-.10:return s.go(t,W,H,'kamra',GR(),[(0,((1.9,.0,1.15),(.35,1.9,1.0),52,.05))],[('leo5',{**khada(t),'head':(.2,.10,0),'hR':dict(p=(.16,.34,1.02),hand='hold',dir=(0,1,.3),z='top',over=torch)},face('khush',eyes='dot',look=(-.4,-.3)),q,PI/2+.35)])
        im=s.go(t-a+.10,W,H,'padosi',NIGHT(),[(0,((-6.5,-1.9,1.05),(-5.1,3.4,2.75),58,-.05))],[('dad',{**khada(t),'head':(0,.30,0),'hR':dict(p=(.40,.10,1.40),hand='open',dir=(.2,.1,1),z='top')},face('khush'),(-5.5,1.0),0.)],[s.belt((-5.5,1.0),0.,t)]);return s.flash(im,1130,300,t,T0,760,1.35)
    # ---------------------------------------------------------------- nine
    def g1(s,t,T,W,H):p=(0,-.6);return s.go(t,W,H,'schoolyard','din',[(0,((-3.4,-6.4,1.7),(0,1.4,1.7),60,-.05)),(1.15,c(p,10,2.0,1.0,1.05,50,.04))],[('leob',{**khada(t),'head':(0,-.05,0)},face('normal',look=(.3*S_(t*3),0)),p,PI),('kid1',khada(t),face('khush'),(2.0,1.2),PI+.3),('kid2',khada(t+1),face('hasna'),(2.8,1.5),PI+.6)])
    def g2(s,t,T,W,H):
        p=(0,-.2);A=[]
        for i,(n,a) in enumerate((('tyler',-1.05),('kid1',1.0),('kid2',1.55))):
            q=(a,-.55+.5*(i==2));A.append((n,{**ishara((-.85 if a<0 else .85,.45,.0),'L' if a<0 else 'R',t+i),'lean':.10,'head':(-.4 if a<0 else .4,0,.05*S_(t*7+i))},face('hasna' if i else 'shaitan',look=(.6 if a<0 else -.6,.1),mouth='talk',k=.4+.4*S_(t*11+i*2)),q,PI+(.5 if a<0 else -.5)))
        return s.go(t,W,H,'schoolyard','din',[(0,((0,-3.4,1.5),(0,0,1.0),56,.06)),(1.15,c(p,-4,1.5,1.25,1.05,50,-.07))],[('leob',{**khada(t),'head':(0,-.22,0),'hL':dict(p=(-.16,.22,.80),hand='fist'),'hR':dict(p=(.16,.22,.80),hand='fist')},face('sharm',mouth='wavy',look=(0,.6),laal=.2),p,PI)]+A)
    def g3(s,t,T,W,H):
        w=wt('n21','you')-s.t0;x=-1.6+1.0*min(t,w);h=PI*1.5-.5;q=chal(t*.95,.8) if t<w else khada(t);d=(x+.85*0+.62,.35);return s.go(t,W,H,'sadak','subah',[(0,((-3.2,-4.4,1.2),(-.4,.2,1.0),58,.05)),(w-.1,((1.2,-2.6,.9),(.1,.1,.95),52,-.05))],[('dad',{**(chal(t*.85,.8) if t<w+.15 else khada(t)),'head':(0 if t<w else .5,0,0)},face('khush',eyes='dot',look=(0 if t<w else -.6,.1)),(min(d[0]+.0,1.2),.35),h),('leob',{**q,'head':(0,-.1 if t>w else 0,0)},face('normal',look=(.2,.4)) if t<w else face('dukhi',look=(.2,.7),mouth='line'),(x-.2,-.15),h)],[s.belt((d[0],.35),h,t*2)])
    LX=(-.35,-.15);DX=(.62,.15)
    def ruke(s,t,W,H,keys,lq,lf,dq,df):return s.go(t,W,H,'sadak','subah',keys,[('dad',{**khada(t),**dq},df,s.DX,PI-.30),('leob',{**khada(t),**lq},lf,s.LX,PI+.30)],[s.belt(s.DX,PI-.30,t)])
    def g4(s,t,T,W,H):
        m=s.m('leo4');w=wt('leo4','you',2)-s.t0;return s.ruke(t,W,H,[(0,c(s.LX,14,1.6,1.0,1.06,48,.03)),(w-.1,((.1,-2.4,1.15),(.15,0,1.12),52,-.03))],{'head':(-.1,-.10,.04*m)},face('dukhi',look=(.3,.5),**talk(m)),{'head':(.35,-.12,0)},face('normal',look=(-.5,.4),blink=blink(t+1.5)))
    def g5(s,t,T,W,H):
        a=wt('n22','he',2)-s.t0;b=wt('n22','and')-s.t0;f=face('normal',look=(.9,-.1)) if t<a else face('normal',look=(0,.9)) if t<b else face('pyaar',eyes='dot',look=(-.4,.3));q={'head':(-.55,.03,0)} if t<a else {'head':(0,-.28,0)} if t<b else {'head':(.30,-.08,0)};return s.ruke(t,W,H,[(0,c(s.DX,-10,1.75,1.2,1.40,48,.0)),(a-.08,((s.DX[0]-.2,s.DX[1]-1.7,1.0),(s.DX[0],s.DX[1],1.15),50,.03)),(b-.08,c(s.DX,-14,1.45,1.2,1.42,46,-.02))],{},face('dukhi'),q,f)
    def g6(s,t,T,W,H):
        m=s.m('dad6');return s.ruke(t,W,H,[(0,((-1.5,-2.5,1.05),(.25,0,1.15),50,-.03)),(1.15,((-.9,-2.2,1.15),(.75,.1,1.36),46,.03))],{'head':(-.35,.12,0)},face('hairan',look=(.5,-.4),mouth='line'),{'head':(.32,-.10,.04*m),'hR':dict(p=(lerp(.47,.36,E3((t-1.0)/.3)),lerp(-.05,.10,E3((t-1.0)/.3)),lerp(1.63,.80,E3((t-1.0)/.3))),hand='hold',dir=(-.5,.2,.7),z='top')},face('pyaar',eyes='dot',look=(-.5,.3),**talk(m,'smile')))
    def g7(s,t,T,W,H):
        w=wt('n23','turned')-s.t0;p=(0,-1.2);u=E3((t-w)/.3);return s.go(t,W,H,'schoolyard','subah',[(0,((-2.6,-5.6,1.3),(0,.5,1.4),58,.05)),(w-.05,c(p,12,1.7,1.0,1.06,48,-.04))],[('leob',{**(chal(t*.9,.8) if t<w-.1 else khada(t)),'head':(0,.04,0)},face('normal' if u<.5 else 'dukhi',look=(0,0) if u<.5 else (.1,-.1)),(0,p[1]+(-.9+.9*min(t/max(w-.1,.1),1))*-1*0+0),PI*u if False else (0. if u<.5 else PI))],[])
    def g8(s,t,T,W,H):
        w=wt('n23','holding')-s.t0;p=(.8,.2);q={**s.pant(t),'hL':dict(p=(-.40,.05,1.44+.05*S_(t*9)),hand='open',dir=(-.1+.4*S_(t*9),0,1),z='top')};return s.go(t,W,H,'sadak','subah',[(0,((-4.6,-6.8,1.5),(.5,.3,1.2),44,-.03)),(w-.10,((.1,-2.6,1.0),(.75,.2,1.10),52,.04))],[('dad',q,face('khush',eyes='happy',mouth='smile'),p,PI-.05)],[s.belt(p,PI-.05,t,1.1,sw=.16)])
    # ---------------------------------------------------------------- the wet key
    def h1(s,t,T,W,H):
        x=1.9-.95*min(t,1.5);return s.go(t,W,H,'ghar',GR(),[(0,((-2.2,-2.9,1.3),(.3,.3,1.0),58,-.05)),(1.25,((.2,-2.3,1.0),(.5,.2,1.1),52,.05))],[('dad',{**(chal(t*.8,.8) if t<1.5 else khada(t)),'lean':.08},face('thaka',bags=1),(x,.1),PI-.5),('leo',{**khada(t),'head':(-.35,.05,0)},face('normal',look=(.6,-.2)),(-.40,.15),PI+.2)],[s.belt((x,.1),PI-.5,t*2)])
    def h2(s,t,T,W,H):
        td=.38;z=.66+max(0,td-t)*4.2;w=wt('n24','key',1)-s.t0;u=t-w;y=.12;K=[];n=1+int(max(0,min(u,1.6))*14)
        if u>-.1:K=[s.kw.at((-.62,-.14,.68),Rx(-PI/2)@Ry(-.3),.46)]
        im=s.go(t,W,H,'ghar',GR(),[(0,((.1,-2.2,1.55),(-1.05,.35,.92),52,.05)),(w-.10,((-1.75,-1.25,1.55),(-1.0,.12,.68),48,-.05)),(w+1.55,((-.25,-1.05,1.25),(-.70,-.05,.66),42,.05))],[('leo',{**khada(t),'lean':.10,'head':(0,-.18,0)},face('hairan' if .3<t<1.2 else 'normal',look=(0,.6)),(-1.05,.88),PI)],[s.ring.at((-1.25,y+.12,z),Rx(-PI/2+.04),1.35),*K],shake_=.05*math.exp(-6*(t-td)) if t>td else 0,hide=MEZ);return FX.pop(im,*s.px((-1.25,y,.66)),t-td,420,2)
    def h3(s,t,T,W,H):
        w=wt('n25','and',1)-s.t0;q=(-1.05,.88);return s.go(t,W,H,'ghar',GR(),[(0,((-.55,-1.0,1.65),(-1.05,.25,.70),46,.04)),(w-.05,((-1.5,-1.1,1.05),(-1.05,.88,1.10),46,-.03))],[('leo',{**khada(t),'lean':.12,'head':(0,-.18 if t<w else -.06,0),'hR':dict(p=(.14,.46,.80+.01*S_(t*14)*(t<w)),hand='hold',dir=(-.3,.5,.6),z='top',over=cheez('kalam'))},face('normal',look=(0,.8)) if t<w else face('hairan',look=(-.2,.7),mouth='line'),q,PI)],[s.nb.at((-1.05,.20,.625),Rz(.06)),s.ring.at((-1.85,.18,.66),Rx(-PI/2+.04),1.0),s.kw.at((-.60,.05,.66),Rx(-PI/2)@Ry(-.3),.46)],hide=MEZ)
    def tagpic(s,im,p,a,k):
        cx,cz=math.cos(a),math.sin(a);f=lambda x,z:p+np.array([(x*cx+z*cz)*k,-.03,(-x*cz+z*cx)*k]);return chipka(s,im,s.note,[f(-.27,.0),f(.27,.0),f(.27,-.31),f(-.27,-.31)],.86)
    def h4(s,t,T,W,H):
        w=wt('n25','and',2)-s.t0;p=np.array([-1.15,-1.35,1.40]);r=[];a=.10*S_(t*1.9)
        for i in range(3):u=(t*.9+i*.35)%1.05;r.append(((p[0]+.03*i-.02,p[1]-.02,p[2]-.46-u*u*1.2),.018*(1-.3*u)))
        im=s.go(t,W,H,'ghar',GR(),[(0,((-1.55,-3.05,1.35),(-1.12,-1.35,1.25),42,.05)),(w-.05,((-.85,-2.95,1.36),(-.98,-1.35,1.25),42,-.05))],[],[s.kw.at(p,Rz(.30*S_(t*1.4))@Ry(.06*S_(t*2.2)),.68),puff(r,'#8fd0ff'),puff([((p[0]+x,p[1]-.028,p[2]+z),.014) for x,z in((.01,-.12),(-.015,-.25),(.02,-.35),(.07,.10),(-.06,.05))],'#bfe6ff')],hide=MEZ)
        if t>w-.08:im=s.tagpic(im,p+[.20,-.05,-.02],a+.08,.72*out((t-w+.10)/.22));x,y=s.px(p+[0,-.03,.02])
        return im
    def h5(s,t,T,W,H):
        p=np.array([-1.0,-1.35,1.44]);im=s.go(t,W,H,'ghar',GR(),[(0,((-1.10,-2.35,1.28),(-1.0,-1.35,1.27),40,-.03))],[('leo',{**khada(t),'head':(.0,-.05,0)},face('hairan',look=(0,.3),mouth='line'),(-.50,.88),PI)],[s.kw.at(p+[-.40,.02,.05],Ry(.5),.5)],hide=MEZ,free=True);return s.tagpic(im,p,.05+.03*S_(t*1.7),1.12)
    def h6(s,t,T,W,H):
        m=s.m('leo5');p=(-1.05,.88);return s.go(t,W,H,'ghar',GR(),[(0,c(p,-6,1.25,1.0,1.10,46,.02))],[('leo',{**khada(t),'head':(0,-.06,0),'hR':dict(p=(.24,.34,.96),hand='hold',dir=(-.1,.3,1),z='top',over=cheez('kagaz')),'hL':dict(p=(-.24,.32,.92),hand='hold',dir=(.1,.3,1),z='top',over=cheez('chabi'))},face('soch',look=(-.3,.6),**talk(m)),p,PI)],hide=MEZ)
    def h7(s,t,T,W,H):
        w=wt('n27','but')-s.t0
        if t<w-.05:p=(-1.05,.88);return s.go(t,W,H,'ghar',GR(),[(0,c(p,8,1.15,1.0,1.10,44,.04))],[('leo',{**khada(t),'head':(0,0,.05)},face('hairan',look=(0,0),mouth='line'),p,PI)])
        return s.go(t-w,W,H,'maidan',NIGHT(),[(0,((-4.5,-3.0,.7),(0,8.5,7.0),62,-.06)),(1.2,((2.6,2.0,.6),(0,8.4,3.2),58,.06))],[],s.tow())
    def h8(s,t,T,W,H):p=(.2,-.2);return s.go(t,W,H,'kamra',GR(),[(0,c(p,-16,1.7,1.0,1.10,48,.04))],[('leo',{**soch(t),'head':(.1,.04,.05)},face('soch',look=(.5*S_(t*2),-.4)),p,PI)])
    def h9(s,t,T,W,H):
        a=wt('n27','in')-s.t0;p=(.2,-.2)
        if t<a-.05:
            if not hasattr(s,'_g'):s._g=Thing();s._g.cyl(0,0,0,.42,.06,'#ff9f43',axis='y',n=36);s._g.cyl(0,-.035,0,.36,.03,'#fffdf4',axis='y',n=36);[s._g.box(math.sin(i*PI/6)*.30,-.06,math.cos(i*PI/6)*.30-.012,.022,.01,.03,'#33304a',bevel=0) for i in range(12)];s._gh=suiyan(11,0,0.,-.075)
            return s.go(t,W,H,'kamra',GR(),[(0,((-.2,-.8,1.9),(.0,1.2,1.95),44,.05))],[],[s._g.at((0,1.2,1.95)),s._gh.at((0,1.2,1.95),k=.33) if False else s._hand(11,0,(0,1.115,1.95))])
        return s.go(t-a,W,H,'kamra',GR(),[(0,c(p,12,2.2,.9,1.05,50,-.04)),(1.15,c(p,-6,1.35,1.0,1.10,46,.03))],[('leo',{**khada(t),'head':(0,.05,0)},face('soch',look=(.2,-.5),mouth='flat'),p,PI)])
    def _hand(s,h,m,p):
        T=Thing();[T.tube([(p[0],p[1]-.008*i,p[2]),(p[0]+math.sin(a)*L,p[1]-.008*i,p[2]+math.cos(a)*L)],r,'#33304a',6) for i,(a,L,r) in enumerate((((h%12+m/60)*PI/6,.18,.017),(m*PI/30,.27,.012)))];return T.at()
    def h10(s,t,T,W,H):
        w=wt('n27','not')-s.t0;im=s.go(t,W,H,'kamra',GR(),[(0,((-.9,-1.3,1.35),(-2.05,1.5,1.05),50,.05)),(w-.25,((-1.85,-.10,1.12),(-2.08,1.55,1.10),40,-.02))],[('leo',{**zameen(t),'head':(0,-.02,0)},face('gussa',eyes='wide',pupil=.95,brow=(.03,.12),mouth='flat',look=(0,0)),s.BD,PI-.15)],[s.quilt()]);k=E3((t-(T-.35))/.33);return (im*(1-k)).astype(np.uint8) if k>0 else im
MUSIC=dict(raag='khamaj',sa=50,tempo=114,seed='watchman',motif=[(0,.5),(4,.5),(2,.5),(4,.5),(7,1),(4,.5),(2,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=1.2,fade_out=1.2)
def music(M):
    A=at;M.bed('masti',0,A('n2')-.1,.40,.6);M.bed('samjhao',A('n2'),A('dad1'),.30,.45);M.bed('masti',A('dad1'),A('n5')-.2,.45,.6);M.bed('samjhao',A('n5')+.3,A('dad2')-.1,.25,.35,False);M.bed('masti',A('dad2'),A('n7')-.3,.55,.75)
    M.bed('rahasya',A('n7'),A('n12')-.2,.40,.65);M.bed('masti',A('n12'),A('n14')-.2,.45,.65);M.bed('masti',A('n14'),A('dad4'),.55,.85);M.bed('samjhao',A('n16'),A('n17')+1.7,.40,.55);M.bed('pyaar',A('n18'),A('n20')-.2,.45,.65);M.motif('musicbox',A('n18')+6,2,.6,55,A('n20')-.3,2)
    M.bed('samjhao',A('n20'),A('n21')-.2,.35,.45,False);M.bed('udaas',A('n21'),A('n24')-.3,.40,.60);M.bed('rahasya',A('n24'),END_-.2,.40,.80);M.hit(wt('n24','drops')+.28,.4)
def sound(A_):
    a=at;A_.amb('crowd-1',0,a('n2'),.03,0,200,2400);A_('creak1',wt('n2','door')+.0,.30,.4);A_('impactMetal_light_001',wt('n2','pen')+.55,.18);A_('impactMetal_light_002',wt('n3','keys')-.1,.26,.2);A_('zipper-1',wt('n5','zips')+.05,.35)
    A_.amb('wind-1',a('n7')-.1,a('n8')-.1,.07,0,80,1000);A_.amb('rain-1',wt('n9','rain')-.1,wt('n9','snow')-.05,.14);A_.amb('wind-2',wt('n9','snow')-.05,a('n10')-.1,.10,0,90,1400);A_('impactMetal_light_001',wt('n10','one')+.05,.35)
    for i in range(6):A_('impactMetal_light_002',a('dad3',.25+i*.42),.20,(-.2,.2)[i%2],1.+.05*i)
    A_('impactWood_heavy_001',a('dad4',-.12),.55);A_('splash-1',wt('n17','soup')+.02,.45);A_.amb('crickets-1',wt('n18','every'),a('n20')-.1,.04);A_.amb('bird-1',a('n20'),a('n24')-.2,.04,.4)
    A_('impactMetal_medium_001',wt('n24','drops')+.28,.5);A_('drip-1',wt('n25','wet'),.35);A_('drip-2',wt('n25','wet')+.45,.28);A_.amb('crickets-1',a('n27'),END_,.05);A_.amb('clock_tick-1',wt('n27','look'),END_,.14)
    A_('impactWood_heavy_000',wt('n24','drops')+.24,.35);A_('metalClick',wt('n3','broken')-.05,.30);A_('laugh-1',a('tyler1',.75),.16,.2,1.25);A_('cloth-1',wt('n5','then')+.1,.18)
    A_('wing_flap-1',wt('n7',"doesn't")-.02,.30);A_('snore-1',a('n9')-.05,.22);A_('bell-1',wt('n9','christmas',1),.13)
    for i in range(6):A_('metalClick',a('n11')-.10+i*.34,.13,(-.2,.2)[i%2],1.+.06*i)
    A_('pop-1',wt('n13','one',1)+.0,.18);A_('pop-1',wt('n13','tiny',1)-.12,.18,0,1.15);A_('pop-1',wt('n13','one',3)-.10,.18,0,1.3)
    for i in range(3):A_('metalClick',wt('n18','three')-.15+.42*i,.22);A_('metalClick',wt('n19','three')+.42*i,.22,0,1.15)
    A_('page_turn-1',wt('n25','notebook')-.05,.28);A_('clock_tick-1',wt('n27','look')+.1,.10)

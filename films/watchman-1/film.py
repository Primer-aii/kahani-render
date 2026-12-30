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
 ('h0',at('n24',-.20)),('h1',wt('n24','he',1,-.12)),('h2',wt('n24','drops',1,-.10)),('h3',at('n25',-.12)),('h4',wt('n25','because',1,-.10)),('h5',at('n26',-.10)),('h6',at('leo5',-.10)),('h7',at('n27',-.12)),('h8',wt('n27','so',1,-.10)),('h9',wt('n27','you',1,-.12)),('h10',wt('n27','and',1,-.15))]
END_=round(_L['n27'][1]+.44,2)
class Kahani(Base):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.door=darwaza('#c8643c');s.kn=chabi('#cfd6e2','neel');s.kd=chabi('#d9a566','dak');s.kb=chabi('#ffc21a','bat');s.kw=chabi('#ffd257');s.tag=parchi();s.bowl=katora();s.fish=macchli();s.hole=Thing();s.hole.cyl(0,0,.004,.62,.012,'#1a1030',n=30);s.hole.tube([(math.cos(a)*(.64+.05*S_(a*7)),math.sin(a)*(.64+.05*S_(a*7)),.02) for a in np.linspace(0,2*PI,40)],.035,'#8a5a3c',6)
        s.deko=career();s.cork=cork();s.alarm=alarm();s.palna=palna();s.jeans=patloon();s.sub=botan();s.desk=Thing();s.desk.box(0,0,.58,1.15,.50,.05,'#e8b26a','wood',.02);[s.desk.box(a*.50,b*.18,0,.06,.06,.58,'#4a6a8a',bevel=.01) for a in(-1,1) for b in(-1,1)];s.dabba=Thing();s.dabba.box(0,0,0,.34,.17,.24,'#e5383b',bevel=.04);s.dabba.box(0,0,.20,.35,.18,.07,'#ffc21a',bevel=.03);s.dabba.tube([(-.07,0,.27),(-.05,0,.33),(.05,0,.33),(.07,0,.27)],.014,'#33304a',6);s.post=Thing();s.post.cyl(0,0,0,.17,.62,'#e5383b',n=28);s.post.ball(0,0,.62,.175,'#e5383b',sub=4,sq=(1,1,.55));s.post.box(0,-.165,.46,.20,.03,.035,'#33304a',bevel=.004);s.post.box(0,-.168,.24,.17,.02,.13,'#fff6dc',bevel=.01);s.fatak=Thing();[s.fatak.box(q*1.15,0,0,.34,.34,1.75,'#d9825b','plaster',.03) for q in(-1,1)];[s.fatak.box(q*1.15,0,1.75,.44,.44,.12,'#fff1d6',bevel=.03) for q in(-1,1)];[s.fatak.ball(q*1.15,0,1.98,.14,'#fff1d6',sub=3) for q in(-1,1)];s.gali=Thing();s.gali.box(-.06,0,.02,.02,1.15,2.18,'#fff1cf',bevel=0,em=.35);s.gali.box(-.075,.2,.02,.02,.5,1.2,'#9fd3e8',bevel=0,em=.2);s.plane=jahaz();s.bird=kabootar();s.umb=chhatri(False);s.tree=ped();s.rays=[sooraj(a,b,em=.42) for a,b in(('#ffb21f','#ffe7a3'),('#ff8a4d','#ffc79c'),('#3fcf8e','#a4f0c8'))];s.note=likhai(['Thank you','for tonight.']);s.pen=Thing();s.pen.tube([(-.09,0,0),(.07,0,0)],.012,'#ffc21a',7);s.pen.tube([(.07,0,0),(.105,0,0)],.007,'#fff0d0',6);s.pen.tube([(-.11,0,0),(-.09,0,0)],.013,'#ff8fa3',7);s.kr=chabi('#ff5a6e');s.kat=aadha();s.cake=Thing();[s.cake.cyl(0,0,.17*i,.30-.07*i,.16,'#ffffff' if i%2==0 else '#ff9fbd',n=26,bevel=.02,em=.28) for i in range(4)];s.cake.ball(0,0,.72,.05,'#e5383b',sub=3)
        s.nb=Thing();s.nb.box(0,0,0,.62,.44,.02,'#3f6fc4',bevel=.01);s.nb.box(0,0,.02,.58,.41,.012,'#fffdf4',bevel=0);[s.nb.tube([(-.24+j*.10,.16-.055*i,.036),(-.24+j*.10,.125-.055*i,.036)],.004,'#4a4668',4) for i in range(6) for j in range(5) if (i,j)<(5,3)];s.nb.box(0,0,.033,.008,.41,.004,'#cfc4a8',bevel=0);return P
    # ---------------------------------------------------------------- classroom
    LB=(-.55,2.30);DP=(3.35,1.10);DO=(4.28,.95)
    def bachche(s,t,f=None,g=None):
        f=f or {};g=g or {};S0=[('tyler',(-.34,.30)),('kid1',(.34,.30)),('maya',(-2.16,.30)),('kid2',(2.16,.30))];return [(n,{**baitha(t+i*.7,mez=.62),**g.get(n,{})},f.get(n,face('normal',blink=blink(t+i))),p,PI) for i,(n,p) in enumerate(S0)]
    def dr(s):return [s.door.at((4.22,s.DO[1],0),Rz(-PI/2)),s.deko.at()]
    def a1(s,t,T,W,H):
        p=s.LB;j=.02*S_(t*13);return s.go(t,W,H,'kaksha','ghar_din',[(0,((2.9,-2.0,2.3),(.2,2.4,1.3),62,.09)),(.34,((.15,-.35,1.15),(-.05,2.4,1.22),52,-.04)),(1.85,c(p,-14,1.7,1.05,1.14,48,.05))],[('leo',{**khada(t),'side':.03*S_(t*5),'head':(.10*S_(t*3),0,.05*S_(t*4)),'hL':dict(p=(-.16,.24,.88+j),hand='fist',dir=(.6,.2,.5),z='top'),'hR':dict(p=(.16,.24,.88-j),hand='fist',dir=(-.6,.2,.5),z='top')},face('normal',eyes='dot',look=(.6*S_(t*2.4),0),mouth='wavy',sweat=.3+.12*S_(t*2),brow=(.06,-.3)),p,PI)],[s.deko.at()],hide=AAGE)
    def a2(s,t,T,W,H):
        m=s.m('leo1');p=s.LB;w=wt('leo1','pilot')-s.t0;u=out((t-w+.1)/.2);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,16,1.95,1.12,1.10,46,-.05))],[('leo',{**khada(t),'head':(0,.08,.07*m),'hR':dict(p=(lerp(.30,.37,u),.16,lerp(.8,1.24,u)),hand='flat',dir=(-.75,.1,.65),z='top'),'hL':dict(p=(-.24,.10,.74),hand='fist',dir=(1,.2,-.2))},face('ghamand',brow=(.05,.1),sweat=.5,**talk(m,'smirk')),p,PI)],[s.deko.at()],hide=AAGE)
    def a3(s,t,T,W,H):return s.go(t,W,H,'kaksha','ghar_din',[(0,((.2,-3.4,1.6),(0,.4,1.0),58,0)),(.62,((-1.2,-1.7,1.15),(-.6,.3,1.0),52,-.04))],s.bachche(t,{k:face('hairan',mouth='o',look=(0,0)) for k in('tyler','kid1','maya','kid2')}),[s.cork.at()])
    def a4(s,t,T,W,H):
        p=(1.62,2.40);h=PI-.05;t1=wt('n2','down')-s.t0+.02;u=E3((t-t1+.10)/.38);L=dict(p=(lerp(-.20,-.46,u),.30,lerp(1.08,.80,u)),hand='hold' if u<.98 else 'open',dir=(-.5,.3,1.-1.1*u),z='top')
        if u<.98:L['over']=cheez('kalam')
        return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-14,2.0,1.15,1.28,50,.03)),(t1-.22,((1.15,-.35,1.35),(1.88,2.2,1.05),52,-.05))],[('teacher',{**khada(t),'head':(-.3*u,-.12*u,.05),'hL':L},face('hairan',look=(-.6*(1-u)+.4*u,.3*u),mouth='o'),p,h)],[s.pen.at((2.22,2.05,.665),Rz(.2),1.3) if u>=.98 else None,s.deko.at()],hide=AAGE)
    def a5(s,t,T,W,H):
        w=wt('n2','opens')-s.t0-.10;o=out((t-w)/.30)*1.35;D=(3.95,.95);return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.4,-1.2,1.3),(4.1,.95,1.15),52,.05)),(w+.10,((1.75,.15,.80),(3.95,.95,1.30),54,-.06))],[('dad',{**khada(t),'head':(0,-.05,0)},face('khush',eyes='dot',blink=blink(t+1.8)),D,PI/2+.35)] if t>w+.06 else [],[s.door.at((4.22,.95,0),Rz(-PI/2)) if t<w else s.door.at((4.22-.62*S_(o)*.9,.95+.62-.62*C(o)*.2,0),Rz(-PI/2+o)),s.gali.at((4.40,.95,0)) if t>w else None,s.deko.at(),s.belt(D,PI/2+.35,t) if t>w+.06 else None],hide=KONA)
    def a6(s,t,T,W,H):
        p=s.DP;h=PI+.05;w=wt('n3','broken')-s.t0;v=t-w;fl=v>.05 and (v<.12 or .24<v<.34 or .50<v<.62);u=out((v+.15)/.2);im=s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]-.55,p[1]-1.35,.78),(p[0],p[1],.66),46,-.05)),(w-.12,((p[0]-.75,p[1]-1.9,1.15),(p[0]-.18,p[1]-.1,1.22),46,.05))],[('dad',{**khada(t),'kat':1,'head':(.25*u,-.02*u,0),'hR':dict(p=(lerp(.34,.44,u),.22,lerp(.75,1.10,u)+.03*S_(t*30)*(v>.62)),hand='hold',dir=(.10,.1,1),z='top',over=torch)},face('khush',eyes='dot',look=(-.6*u,.1)),p,h)],s.dr()+[s.belt(p,h,t)],hide=KONA,free=t<w-.12);q=own(p,h,.46,.24,1.30);return roshni(im,s.px(q),s.px(q+[-.10,0,.9]),70,300,.95) if fl else im
    def a7(s,t,T,W,H):
        p=s.DP;h=PI+.10;w=wt('n3','pants')-s.t0;l=wt('n3','losing')-s.t0;q=own(p,h,.24,.26,.62);dn=.05*abs(S_((t-w)*5.2))*(t>w);return s.go(t,W,H,'kaksha','ghar_din',[(0,((q[0]-.25,q[1]-1.35,.95),(q[0]+.02,q[1],.66),46,.04)),(w-.25,((p[0]-1.05,p[1]-3.1,.75),(p[0]-.05,p[1],.90),56,-.05)),(l-.05,c(p,-14,3.0,.95,.98,56,.05))],[('dad',{**s.pant(t*2.2),'hip':(0,0,-dn),'side':.10*S_((t-w)*5.2),'lean':.10,'kat':1} if t>w-.30 else {**khada(t),'kat':1,'hR':dict(p=(.40,.02,.80),hand='rest')},face('hairan',look=(-.2,.9),mouth='o') if t<l else face('sharm',mouth='wavy',look=(0,.8)),p,h)],s.dr()+[s.belt(p,h,t*1.4,1.15,sw=.24,z=.86-dn*1.4)],hide=KONA,free=t<l-.05)
    def a8(s,t,T,W,H):
        m=s.m('dad1');p=(2.0,1.75);h=PI+.05;return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,14,2.3,1.2,1.30,50,.03)),(.95,c(p,-10,2.45,1.15,1.16,48,-.03))],[('dad',{**khada(t),'head':(.12,-.05,.04*m),'hR':dict(p=(.47,.20,1.08+.03*S_(t*5)),hand='fist',dir=(0,.1,1),z='top',over=lunch)},face('pyaar',eyes='dot',look=(-.5,.1),**talk(m,'smile')),p,h)],[s.belt(p,h,t),s.deko.at()],hide=AAGE)
    def a9(s,t,T,W,H):
        p=(2.0,1.75);w=wt('n4','the')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-34,3.0,1.0,1.12,50,-.04))],[('dad',{**khada(t),'head':(.5*S_(t*2.5),-.05,0),'hR':dict(p=(.47,.20,1.08),hand='fist',dir=(0,.1,1),z='top',over=lunch)},face('khush',eyes='dot',look=(.6*S_(t*2.5),0)),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a10(s,t,T,W,H):
        a=lambda n:face('hairan',look=(-.1,-.05),blink=blink(t*2+n));return s.go(t,W,H,'kaksha','ghar_din',[(0,((2.7,-2.4,1.5),(-.2,.5,1.0),58,.06)),(.62,((-3.1,-1.6,1.1),(-.4,.35,1.0),54,-.05))],s.bachche(t,dict(tyler=face('shaitan',mouth='smirk'),kid1=a(0),maya=face('dukhi'),kid2=a(1.3))),[s.cork.at()])
    def a11(s,t,T,W,H):
        u=out((t-wt('n4','raises')+s.t0+.12)/.25);return s.go(t,W,H,'kaksha','ghar_din',[(0,c((-.34,.30),12,1.9,1.0,1.20,50,.05))],s.bachche(t,dict(tyler=face('shaitan',mouth='smirk'),kid1=face('khush',look=(-.6,0))),dict(tyler={'hR':dict(p=(.40,.06,lerp(.8,1.34,u)),hand='open',dir=(.1,0,1),z='top')},kid1={'head':(.5,0,0)})),[s.cork.at()])
    def a12(s,t,T,W,H):
        m=s.m('tyler1');return s.go(t,W,H,'kaksha','ghar_din',[(0,c((-.34,.30),-14,1.5,1.0,1.10,48,-.04)),(.72,((.9,-2.0,1.2),(-.05,.35,1.05),52,.05))],s.bachche(t,dict(tyler=face('ghamand',**talk(m,'smirk')),kid1=face('hasna'),kid2=face('hasna'),maya=face('gussa',look=(.6,0))),dict(tyler={'head':(0,.06,.08*m)},kid1={'side':.08*S_(t*12)})),[s.cork.at()])
    def a13(s,t,T,W,H):
        w1=wt('n5','one')-s.t0;w2=wt('n5','two')-s.t0;p=(1.0,2.0);q=s.LB;return s.go(t,W,H,'kaksha','ghar_din',[(0,((.25,-.5,1.25),(.25,2.1,1.1),52,0)),(w1-.12,c(q,16,1.35,1.05,1.14,46,-.03)),(w2-.12,c(p,-10,1.4,1.2,1.42,46,.03))],[('dad',{**khada(t),'head':(.35,-.08,0),'hR':dict(p=(.36,.24,.84),hand='fist',dir=(0,.1,1),z='top',over=lunch)},face('normal',look=(-.6,.2),blink=blink(t+1.2)),p,PI),('leo',{**khada(t),'head':(-.35,.12,0),'hL':dict(p=(-.12,.26,.86),hand='fist',dir=(.6,.2,.5),z='top'),'hR':dict(p=(.12,.26,.86),hand='fist',dir=(-.6,.2,.5),z='top')},face('dukhi',look=(.6,-.3),sweat=.3+.12*S_(t*2),mouth='wavy'),q,PI+.1)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a14(s,t,T,W,H):
        w=wt('n5','zips')-s.t0;u=E3((t-w+.05)/.40);p=(1.0,2.0);return s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]+.25,p[1]-2.0,1.05),(p[0],p[1],lerp(.70,1.34,u)),46,.03))],[('dadz' if t>w+.22 else 'dad',{**khada(t),'kat':1,'hR':dict(p=(.05,.26,lerp(.66,.98,u)),hand='fist',dir=(-.3,.2,1),z='top'),'hL':dict(p=(-.14,.22,.68),hand='fist',dir=(.5,.2,0),z='top')},face('ghamand',look=(0,0),mouth='flat'),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE,free=True)
    def a15(s,t,T,W,H):
        m=s.m('dad2');p=(1.0,2.0);w=wt('dad2','and')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,((p[0]-1.1,p[1]-3.0,.95),(p[0]+.35,p[1],1.30),52,-.06)),(w-.08,c(p,20,2.35,1.05,1.40,48,.04))],[('dadz',{**kamar(t),'head':(0,.03,.04*m),'hR':dict(p=(.42,.20,.98+.02*m),hand='fist',dir=(0,.1,1),z='top',over=lunch)},face('ghamand',eyes='half',**talk(m,'smirk')),p,PI)],[s.belt(p,PI,t),s.deko.at()],hide=AAGE)
    def a16(s,t,T,W,H):
        w=wt('n6','gives')-s.t0;d=wt('n6','desk')-s.t0;u=E3((t-d+.55)/.45);k=t>w+.12 and t<w+.62;on=t>d;p=(.62,2.05);q=s.LB;D=(.08,1.55);R=dict(p=(lerp(.34,.42,u),lerp(.34,.44,u),lerp(1.12,.90,u)),hand='open' if on else 'fist',dir=(0,.1,1),z='top')
        if not on:R['over']=lunch
        elif t>d+.25:R=dict(p=(.27,.10,.70))
        return s.go(t,W,H,'kaksha','ghar_din',[(0,((-.35,-.95,1.45),(.06,2.0,.98),52,.04)),(w-.05,c(p,-6,1.6,1.2,1.42,46,-.04))],[('dadz',{**khada(t),'lean':.14*u*(1-E3((t-d-.2)/.3)),'head':(.35,-.05,.06*k),'hR':R},face('khush',eyes=('dot','happy') if k else 'dot',look=(-.5,.1),mouth='smirk'),p,PI),('leo',{**khada(t),'head':(-.35,.05,0)},face('hairan',look=(.6,.2)) if t<w else face('khush',eyes='dot',look=(.6,-.3)),q,PI)],[s.belt(p,PI,t),s.deko.at(),s.desk.at((*D,0)),s.dabba.at((D[0]+.10,D[1],.63),Rz(.05),.80) if on else None],hide=AAGE)
    def a17(s,t,T,W,H):
        x=1.15+1.0*t;h=PI*1.5+.05;return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.6,-1.2,1.0),(2.1,1.5,.95),56,.04)),(1.15,((1.7,-1.7,1.3),(3.25,1.3,1.0),54,-.04))],[('dadz',{**s.pant(t,chal(t*.95,.8))},face('khush',eyes='dot',look=(0,.3)),(x,1.0),h-.45)],[s.door.at((4.22-.62*S_(1.35)*.9,.95+.62-.62*C(1.35)*.2,0),Rz(-PI/2+1.35)),s.gali.at((4.40,.95,0)),s.deko.at(),s.belt((x,1.0),h-.45,t*2,sw=.25)],hide=KONA)
    # ---------------------------------------------------------------- the tower, two mysteries
    TW=(0,10.)
    def tow(s,h=9,m=20):return [s.minar.at((*s.TW,0)),s.taal.at((*s.TW,0))]
    def b1(s,t,T,W,H):
        w=wt('n7','old')-s.t0;p=(-.6,4.2);return s.go(t,W,H,'maidan','shaam',[(0,((1.1,1.2,1.0),(-.45,4.3,1.35),54,.05)),(wt('n7',"he's")-s.t0-.10,((.45,2.55,1.15),(-.52,4.2,1.42),46,-.04)),(w-.12,((4.4,-6.4,.7),(-.1,8.,7.4),62,-.07))],[('dad',{**khada(t),'head':(.12*S_(t*1.4),.0,0),'hR':dict(p=(.47,.10,1.47),hand='flat',dir=(-.75,.1,.6),z='top')},face('ghamand',eyes='dot',mouth='flat'),p,PI)],s.tow()+[s.belt(p,PI,t)],hide=KHAMBA if t>w-.12 else None)
    def b2(s,t,T,W,H):w=wt('n7','twenty')-s.t0;return s.go(t,W,H,'maidan','shaam',[(0,((4.2,1.5,2.2),(0,8.4,6.4),58,.06)),(w-.25,((-2.3,3.6,.5),(0,8.4,10.5),60,-.09))],[],s.tow()+[dhool([((-1.2+i*.9,7.4,.05+.02*S_(t+i)),.16) for i in range(4)],'#b9a88c')])
    def b3(s,t,T,W,H):
        w=wt('n7',"doesn't")-s.t0;j=.05*S_(t*18)*math.exp(-3*max(t-w,0))*(t>w);u=t-w-.05;bd=np.array([.60,s.TW[1]-2.24,12.40])+(np.array([1.9*u,-.6*u,1.6*u+.5*u*u]) if u>0 else [0,0,0]);web=Thing();[web.tube([(.95+q*.02,s.TW[1]-2.16,13.75-q*.10),(1.30-abs(q-3)*.02,s.TW[1]-2.16,13.20+q*.02)],.006,'#e8ecf4',4) for q in range(6)]
        return s.go(t,W,H,'maidan','shaam',[(0,((-1.7,3.4,11.4),(0,7.9,12.7),54,.05)),(w-.05,((1.5,4.2,12.4),(.25,7.9,12.75),52,-.06))],[],[s.minar.at((*s.TW,0)),s.taal.at((*s.TW,0),Ry(j)),s.bird.at(bd,Rz(.25*S_(t*5))@Ry(-.5*(u>0)+.12*S_(t*9)),1.7),web.at()])
    def b4(s,t,T,W,H):
        p=(.2,-.2);w=wt('n8','two')-s.t0;return s.go(t,W,H,'kamra','ghar_din',[(0,c(p,18,2.3,1.0,1.10,52,.05)),(w-.05,c(p,-12,1.5,.95,1.12,48,-.05))],[('leo',{**khada(t),'head':(0,.03,.06*S_(t*2)),'hR':dict(p=(.32,.24,1.14),hand='peace',dir=(.1,.1,1),z='top')},face('soch' if t<w else 'ghamand',look=(0,0),mouth='flat'),p,PI)])
    HD=(0,4.2,.12)
    def rat(s,t,W,H,keys,sky='raat',extra=(),x0=-1.5,v=1.5,hat=None,f=None,rn=False):
        x=x0+v*t;h=PI*1.5-.55;q=chal(t*1.05,.9) if not rn else bhaag(t*1.6);q={**q,'hR':dict(p=(.30,.32,.92),hand='hold',dir=(.0,.7,.6),z='top',over=torch)};im=s.go(t,W,H,'sadak',sky,keys,[('dad',q,f or face('normal'),(x,0),h)],[s.belt((x,0),h,t*2,sw=.22),*extra]);a,b=s.px(own((x,0),h,.30,.60,1.12));return G(im,a,b,420,k=.8)
    def b5(s,t,T,W,H):
        w=wt('n9','two')-s.t0;g=wt('n9','out')-s.t0;l=wt('n9','leaves')-s.t0
        if t<l-.10:
            u=E3((t-w)/.18);ck=s.ghari(2)
            if t<g-.15:p=(-2.10,1.62,.50);return s.go(t,W,H,'kamra_bade',GR(),[(0,((-.1,-1.9,1.6),(-1.75,1.4,.95),54,.05)),(w-.02,((-1.2,-.7,1.35),(-2.05,1.5,1.22),50,-.05))],[('dadp',{**zameen(t),'head':(0,lerp(-.30,.02,u),.14*(1-u))},face('neend',mouth='o',k=.4+.3*S_(t*3)) if u<.5 else face('hairan',mouth='flat'),p,PI-.25)],[s.quilt('#c8643c'),ck])
            v=t-g+.15;p=(-.95,.75);return s.go(v,W,H,'kamra_bade',GR(),[(0,((.4,-2.1,1.1),(-1.0,.8,1.05),54,.05))],[('dadp',{**khada(t),'side':.08*S_(v*5),'hip':(0,0,-.25*(1-E3(v/.35))),'hL':dict(p=(-.34,.05,1.42+.05*S_(v*6)),hand='fist',dir=(.2,0,1),z='top'),'hR':dict(p=(.20,.22,.95),hand='fist',dir=(-.4,.2,.7),z='top')},face('neend',mouth='open',k=.9),p,PI-.35)],[s.quilt('#c8643c'),ck])
        t-=l-.10;x=-1.15+1.0*t;h=PI*1.5-.42;y=2.7;q={**chal(t*1.05,.9),'hR':dict(p=(.30,.44,.92),hand='hold',dir=(.05,1,-.12),z='top',over=torch)};im=s.go(t,W,H,'sadak',NIGHT(),[(0,((-1.9,-1.9,1.0),(-.3,2.8,1.15),58,-.05))],[('dad',q,face('normal',look=(.4,.1)),(x,y),h)],[s.belt((x,y),h,t*2,sw=.22)]);return roshni(im,s.px(own((x,y),h,.31,.62,.90)),s.px(own((x,y),h,.36,2.6,.10)),40,420,.8)
    def quilt(s,col='#5f7fb8'):
        k='_q'+col
        if not hasattr(s,k):q=Thing();q.box(0,0,0,1.44,1.05,.24,col,'cloth',.10);q.box(0,.50,.17,1.45,.20,.09,'#ffffff','cloth',.04);setattr(s,k,q)
        return getattr(s,k).at((-2.1,.86,.50))
    def b6(s,t,T,W,H):
        x=-.8+1.1*t;h=PI*1.5-.5;q={**chal(t*1.3,.9),'lean':.12,'hR':dict(p=(.06,.56,.98),hand='fist',dir=(0,.2,1),z='top')};u=own((x,0),h,.04,.72,.92);im=s.go(t,W,H,'bazaar',NIGHT(),[(0,((1.3,-3.9,1.0),(.05,.2,1.42),60,.07))],[('dad',q,face('dard',eyes='squeeze',mouth='grit'),(x,0),h)],[s.belt((x,0),h,t*2,sw=.3),s.umb.at(u,Ry(-.34+.05*S_(t*14))),barish(t,150,box=(-5,5,-1.4,2.6))]);return FX.streaks(im,1100,300,-1,.5,16,int(t*15),(160,420),420,a=.35,w=4)
    def b7(s,t,T,W,H):
        p=(-2.2,-.3);h=PI-.35;sn=Thing();sn.ball(p[0]+.01,p[1]-.02,1.85,.20,'#ffffff',sub=4,sq=(1.15,1,.42),em=.30);sn=sn.at();bh=puff([((-6+i*.75,-1.9+.35*S_(i*2.1),-.12),.36+.10*S_(i*3.3)) for i in range(17)]+[((-6.2+i*1.0,1.3+.3*S_(i*1.7),-.16),.40) for i in range(12)],'#f4f8ff');return s.go(t,W,H,'padosi',NIGHT(),[(0,((-3.2,-3.6,1.15),(-2.0,0,1.25),54,-.06))],[('dad',{**chal(t*.8,.6),'lean':.18,'hL':dict(p=(-.15,.22,1.0),hand='fist',dir=(.6,.1,.3),z='top'),'hR':dict(p=(.15,.22,.92),hand='fist',dir=(-.6,.1,.3),z='top')},face('normal',mouth='wavy',brow=(.05,-.3),blush=1),p,h)],[s.belt(p,h,t),sn,bh,barish(t,170,True,box=(-6,3,-2.4,3))])
    def b8(s,t,T,W,H):
        L=[]
        for i in range(30):x=-5.0+i*.34;L.append(((x,1.7,2.85+.28*abs(S_(i*.62))),.055))
        G_=Thing();[G_.ball(*p,r,('#ff4d5e','#ffd23a','#4dd08a','#6fb7ff')[(i+int(t*4))%4],sub=2,em=.9) for i,(p,r) in enumerate(L)];w=wt('n9','it',1)-s.t0;p=(-.35,.0);h=PI+.25;return s.go(t,W,H,'sadak',NIGHT(),[(0,((-1.9,-4.4,1.2),(.3,.6,1.45),58,.05)),(max(w-.05,.55),((.9,-2.6,1.1),(-.1,.1,1.30),52,-.05))],[('dads',{**khada(t),'hL':dict(p=(-.40,.16,1.18+.05*S_(t*9)),hand='open',dir=(-.3,.2,1),z='top')},face('khush',eyes='happy'),p,h)],[s.belt(p,h,t),s.tree.at((1.15,.9,0)),barish(t+3,110,True,box=(-4,4,-1.6,2.5)),G_.at(),puff([((-4+i*.7,1.9+.2*S_(i*2.),-.1),.30) for i in range(12)],'#f4f8ff')])
    # ---------------------------------------------------------------- one more key
    TB=(-1.4,-.12,.62)
    def b9(s,t,T,W,H):
        w=wt('n10','one')-s.t0;v=t-w;u=E3(v/.30);a=np.array([-.80,-.10,1.35]);b=np.array([-1.20,.30,.71]);q=a+(b-a)*u;im=s.go(t,W,H,'ghar','ghar_din',[(0,((.3,-2.6,1.75),(-1.15,.35,.95),54,.05)),(w-.12,((-1.02,-1.02,1.55),(-1.28,.16,.66),46,-.05))],[('leo',{**khada(t),'desk':1,'lean':.10,'head':(.0,-.12,0),'hL':dict(p=(-.22,.32,.78),hand='flat',dir=(.4,.5,0),z='top')},face('khush',eyes='dot',look=(0,.6)),(-1.0,.95),PI)] if t<w-.03 else [],[s.ring.at((-1.42,.36,.70),Rx(-PI/2+.05),.98),s.kw.at(q,Rx(-PI/2*u)@Ry(.5+3*(1-u)),.42) if v>-.12 else None],hide=MEZ);return FX.pop(im,*s.px(b),v-.28,300)
    def b10(s,t,T,W,H):
        w=wt('n11','since')-s.t0
        if t<w-.05:
            d=int(t/.40);v=t-d*.40;K=[(-.55,-1.0,1.45),(-2.2,-.95,1.35),(-1.25,-1.25,1.85),(-.45,-1.05,1.15),(-2.1,-1.1,1.6),(-1.3,-.9,1.35)][d%6];return s.go(v+.2,W,H,'ghar','ghar_din',[(0,(K,(-1.35,.16,.68),46,.06*(-1)**d))],[],[s.ring.at((-1.42,.36,.70),Rx(-PI/2+.05),.98),*[s.kw.at((-1.90+.16*i,-.08+.05*(i%2),.70),Rx(-PI/2)@Ry(.3*(-1)**i),.32) for i in range(d+1)]],hide=MEZ)
        return s.go(t-w,W,H,'kamra_bade',look('sapna',expo=1.12),[(0,((.35,-2.7,1.35),(.38,.1,1.02),52,.04))],[('leo0',{**zameen(t),'hL':dict(p=(-.24,.26,.74+.04*S_(t*9)),hand='open',dir=(-.2,.3,1),z='top'),'hR':dict(p=(.24,.26,.74-.04*S_(t*9)),hand='open',dir=(.2,.3,1),z='top'),'head':(-.15,.16,.1*S_(t*4))},face('hasna'),(-.05,.12,.42),PI),('dadp',{**khada(t),'lean':.10,'head':(.45,-.18,0),'hR':dict(p=(.36,.34,1.12),hand='fist',dir=(.3,.4,.3),z='top')},face('pyaar',eyes='happy',mouth='smile'),(.92,.30),PI+.25)],[s.palna.at((-.05,.10,0)),s.ring.at(own((.92,.30),PI+.25,.38,.36,1.25),Ry(.25*S_(t*6)),.62)])
    # ---------------------------------------------------------------- learning to count
    def c1(s,t,T,W,H):
        p=(-.35,.0);d=(.40,.25);return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.08,.98,.88),expo=1.1),[(0,((-1.5,-2.9,1.2),(.1,.1,1.0),54,.04)),(1.15,((-.25,-2.35,1.0),(.02,.1,1.08),52,-.05))],[('dad',{**khada(t),'head':(.3,-.18,0)},face('khush',eyes='happy',look=(-.4,.5)),d,PI-.1),('leo5',{**ishara((-.75,.35,.05),'L',t),'head':(-.40,.03+.04*S_(t*8),0)},face('khush',eyes='dot',look=(.7,.1),mouth='talk',k=.3+.3*S_(t*9)),p,PI+.35)],[s.belt(d,PI-.1,t,1.15,sw=.14)],free=t>1.1)
    def c1b(s,t,T,W,H):
        O=np.array([-2.6,-.6]);p=tuple(O+[.45,-.25]);B=[((-.45,-.35),0,'#e5383b'),((-.45,-.35),1,'#3f9fe0'),((-.45,-.35),2,'#ffc21a'),((-.12,-.62),0,'#57b53a'),((-.12,-.62),1,'#ff8fa3')];T_=Thing()
        for (x,y),i,c_ in B:T_.box(O[0]+x+.02*S_(i*3),O[1]+y,.27*i,.26,.26,.26,c_,bevel=.03)
        return s.go(t,W,H,'padosi','subah',[(0,((O[0]-1.2,O[1]-2.6,.80),(O[0],O[1]-.3,.66),50,-.05))],[('kid2',{**zameen(t),'hR':dict(p=(.36,.40,.62+.03*S_(t*8)),hand='hold',dir=(.2,.4,.6),z='top'),'head':(.35,-.05,0)},face('hasna'),p,PI+.35)],[T_.at()])
    def c1c(s,t,T,W,H):
        d=(.30,.30);p=(-.42,-.05);return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.08,.98,.88),expo=1.1),[(0,((1.10,-2.15,1.30),(-.02,.1,1.10),54,.05))],[('dad',{**khada(t),'head':(.35,-.25,0)},face('khush',eyes='happy'),d,PI-.1),('leo5',{**khada(t),'head':(-.35,.02,.05*S_(t*5)),'hL':dict(p=(-.34,.20,.98+.03*S_(t*10)),hand='open',dir=(-.8,.2,.4),z='top')},face('chamak',mouth='o'),p,PI+.35)],[s.belt(d,PI-.1,t*1.6,1.35,sw=.22)],free=True)
    def c2(s,t,T,W,H):
        p=(-.4,2.3);w=wt('n12','one')-s.t0;return s.go(t,W,H,'kaksha','ghar_din',[(0,((1.5,-.2,1.3),(.1,2.3,.95),54,-.05)),(w-.15,c(p,10,1.35,.80,.86,48,.05))],[('leo5',{**bol(t*1.3),'head':(.1*S_(t*4),.04,.06*S_(t*6))},face('khush',eyes='dot',mouth='talk',k=.4+.4*S_(t*13)),p,PI),('teacher',{**khada(t),'lean':.10,'head':(.3,-.15,0)},face('khush',eyes='dot',look=(-.6,.5)) if t<w else face('hairan',look=(-.6,.5),mouth='o'),(.75,2.45),PI)],[s.deko.at()],hide=AAGE)
    def c3(s,t,T,W,H):
        m=s.m('teach1');p=(.75,2.45);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-10,1.6,1.15,1.32,48,.04))],[('teacher',{**taali(t),'head':(.12,-.05,.06*m)},face('chamak',**talk(m,'smile')),p,PI)],[s.deko.at()],hide=AAGE)
    def c4(s,t,T,W,H):
        m=s.m('leo2');p=(-.4,2.3);return s.go(t,W,H,'kaksha','ghar_din',[(0,c(p,-8,1.05,.80,.88,46,-.04))],[('leo5',{**khada(t),'head':(0,.05,.05*m)},face('normal',eyes='dot',**talk(m,'flat')),p,PI)],[s.deko.at()],hide=AAGE)
    def keyshot(s,t,W,H,k,sc=1.,ph=0.,b=0,dz=.0,ex=(),x=0.):
        p=np.array([x,-1.4,1.46+dz]);pop=1+.35*math.exp(-7*t)*math.cos(t*22)
        return s.go(t,W,H,'ghar','ghar_din',[(0,((-.45,-2.9,1.22),(0,-1.4,1.22),42,.05)),(.80,((.40,-2.75,1.30),(0,-1.4,1.22),42,-.06))],[],[k.at(p,Rz(.45*S_(t*1.9+ph))@Ry(.10*S_(t*2.3)),sc*pop),s.rays[b].at((0,-.75,1.25),Ry(t*.25)),*ex],hide=PEHLE)
    def c5(s,t,T,W,H):
        w=wt('n13','the')-s.t0;p=(-.2,-.4)
        if t<w-.05:return s.go(t,W,H,'ghar','ghar_din',[(0,c((-.38,-.4),12,2.05,1.0,1.06,50,.04))],[('leo',{**khada(t),'head':(.2,0,.04*S_(t*3)),'hR':dict(p=(.46,.24,1.36),hand='fist',dir=(.2,.2,1),z='top')},face('ghamand',eyes='dot',look=(-.4,.1)),p,PI)],[s.ring.at(own(p,PI,.39,.24,1.22),Ry(.15*S_(t*4)),.95)])
        return s.keyshot(t-w,W,H,s.kn,.55,0.,0,-.13)
    def c6(s,t,T,W,H):return s.keyshot(t,W,H,s.kd,.62,1.,1,-.24,[s.post.at((-.42,-1.25,.80),Rz(.15),.95)],x=.26)
    def c7(s,t,T,W,H):
        w=wt('n13','nobody')-s.t0
        if t<w-.05:return s.keyshot(t,W,H,s.kb,.58,-.2,2,-.22)
        p=(.1,-.1);return s.go(t-w,W,H,'ghar','ghar_din',[(0,((-.3,-2.4,1.2),(.1,0,1.22),50,-.04))],[('dad',{**khada(t),'head':(.4,0,0)},face('sharm',look=(-.7,-.2),mouth='wavy'),(.45,.0),PI),('leo',{**khada(t),'head':(-.3,.12,0)},face('soch',look=(.5,-.4)),(-.45,-.1),PI+.2)],[s.belt((.45,.0),PI,t)])
    # ---------------------------------------------------------------- subscribe gag
    def d1(s,t,T,W,H):
        p=(-.1,-.5);w=wt('n14','want')-s.t0;return s.go(t,W,H,'ghar','ghar_din',[(0,((-.1,-2.75,1.12),(-.1,-.5,1.05),52,.05)),(w-.1,((-.75,-1.95,.95),(-.1,-.5,1.08),50,-.06))],[('leo',{**khada(t),'lean':.12,'hR':dict(p=(.13,.46,1.0+.03*S_(t*8)),hand='point',dir=(-.02,1,.10),z='top')} if t<w else {**khada(t),'lean':.14,'hR':dict(p=(.42,.24,1.02),hand='open',dir=(.4,.4,.8),z='top')},face('khush',eyes='dot',look=(0,0)) if t<w else face('shaitan',eyes='dot',look=(0,0),mouth='smirk'),p,PI if t<w else PI-.15)])
    DK=(1.35,.55)
    def d2(s,t,T,W,H):
        w=wt('n14','go')-s.t0;b=wt('n14','subscribes')-s.t0;o=wt('n14','one')-s.t0;p=s.DK;L=(-.45,-.7)
        if t<o-.08:
            k=out((t-b+.15)/.25);pr=1-.16*max(0,1-abs(t-b-.42)/.10);im=s.go(t,W,H,'ghar','ghar_din',[(0,((-1.0,-2.6,1.3),(.7,.3,1.05),56,-.05))],[('dad',{**khada(t),'head':(.12*S_(t*2),0,0)},face('khush',eyes='dot',blink=blink(t+1)),p,PI-.1),('leo',{**khada(t),'head':(-.2,0,0),'hL':dict(p=(-.36,.18,1.02),hand='thumb',dir=(-.8,.1,.4),z='top',flip=-1)},face('shaitan',eyes='dot',mouth='smirk'),L,PI+.05)],[s.belt(p,PI-.1,t)])
            if k>.02:im=nishan(im,s.sub,1655,150,500*k*pr)
            return im
        if t<w-.10:
            v=t-(wt('n14','key')-s.t0);u=E3((v+.18)/.22);q=own(p,PI-.1,.24,.27,.62);a=q+[-.75,-.2,.75];e=q+[-.02,-.07,-.17];im=s.go(t-o,W,H,'ghar','ghar_din',[(0,((q[0]-.35,q[1]-1.25,.92),(q[0],q[1],.68),46,.06))],[('dad',{**khada(t),'kat':1},face('khush',eyes='dot'),p,PI-.1)],[s.belt(p,PI-.1,t,1.1,sw=.10+.25*math.exp(-3*max(v,0))*(v>0)),s.kr.at(a+(e-a)*u,Ry(6*(1-u)+.12*S_(t*9)),.46)],free=True);return FX.pop(im,*s.px(e),v-.03,380)
        return s.go(t-w+.1,W,H,'ghar','ghar_din',[(0,((-1.55,-1.95,.80),(-.40,-.7,1.02),52,.07))],[('leo',{**khada(t),'lean':.10,'hR':dict(p=(.38,.30,.92+.05*S_(t*9)),hand='point',dir=(.05,.25,-1),z='top')},face('shaitan',eyes='dot',look=(-.1,.3),mouth='smirk'),L,PI-.35)],hide=MEZ)
    def girti(s,t,n,p,rate=9.):
        o=[];r=np.random.default_rng(3)
        for i in range(n):
            t0=i/rate;u=t-t0;a=(s.kn,s.kw,s.kd,s.kw)[i%4]
            if 0<=u<.42:o.append(a.at((p[0]-.66+r.uniform(-.06,.06)+.36*u,p[1]-.3,.95+5.*(.42-u)),Ry(u*9+i),.42))
        return o
    def d3(s,t,T,W,H):
        m=s.m('dad3');p=s.DK;w=wt('dad3','did')-s.t0;k=1+min(max(t-.2,0)*.35,1.);d=.07*E3((t-w)/1.0);return s.go(t,W,H,'ghar','ghar_din',[(0,c(p,-10,1.9,1.05,1.20,50,.04)),(1.05,((p[0]-1.0,p[1]-2.2,1.15),(p[0]-.1,p[1],1.05),52,-.06)),(w+.1,c(p,10,1.8,1.1,1.25,50,.06))],[('dad',{**khada(t),'hip':(0,0,-d),'side':.10*E3((t-w)/.6),'head':(.15,-.10,.05*m)},face('soch',look=(-.3,.7),**talk(m)) if t<w else face('hairan',look=(-.3,.6),**talk(m,'o')),p,PI)],[s.belt(p,PI,t,k,sw=.2,z=.86-d*.8)]+s.girti(t,int(T*7),p,7.))
    FR=(2.42,1.55)
    def d4(s,t,T,W,H):
        w=wt('n15',"he's")-s.t0;k=1.9+.7*min(t/2.,1);p=s.FR if t>w-.2 else s.DK;st=wt('n15','okay')-s.t0
        if t<w-.2:return s.go(t,W,H,'ghar','ghar_din',[(0,((p[0]-1.2,p[1]-2.6,1.15),(p[0]-.1,p[1],1.0),56,-.08)),(st-.1,c((-.45,-.7),6,1.25,1.0,1.1,48,.07))],[('dad',{**s.pant(t*2),'side':.12*S_(t*9),'lean':.2,'hip':(0,0,-.10)},face('hairan',mouth='shout',k=.6,sweat=.4),p,PI),('leo',{**khada(t),'hL':dict(p=(-.34,.28,1.08),hand='stop',dir=(0,.3,1),z='top'),'hR':dict(p=(.34,.28,1.08),hand='stop',dir=(0,.3,1),z='top')} if t>st-.15 else khada(t),face('hairan',mouth='shout',k=.7),(-.45,-.7),PI)],[s.belt(p,PI,t*2,k,sw=.35,z=.80)]+s.girti(t,40,p,13.),shake_=.04)
        return s.go(t-w+.2,W,H,'ghar','ghar_din',[(0,((1.0,-1.7,1.15),(2.62,1.5,1.0),54,.10))],[('dad',{**khada(t),'side':-.16+.03*S_(t*20),'lean':.05,'hip':(.06,0,-.10),'head':(-.25,-.05,.18),'hL':dict(p=(-.52,.16,1.22),hand='fist',dir=(-.5,.2,1),z='top'),'hR':dict(p=(-.34,.30,.74),hand='fist',dir=(-1,.2,.3),z='top')},face('dard',eyes='squeeze',mouth='grit',laal=.4),p,PI)],[s.belt(p,PI,t*2,2.5,sw=.2,z=.78)],shake_=.03)
    def d5(s,t,T,W,H):
        m=s.m('dad4');p=(.95,.05);up=E3((t+.12)/.28);q=(p[0]+.02,p[1]+.02,lerp(-2.0,-.80,up));jw=wt('dad4','pants')-s.t0-.25;ju=E3((t-jw)/.25);f1=face('hairan',look=(-.6,-.3),**talk(m,'flat'));return s.go(t,W,H,'ghar','ghar_din',[(0,((.25,-3.0,2.4),(.60,.05,.50),52,.04)),(1.05,((-.45,-2.3,1.2),(.55,.0,.66),54,-.05))],[('dad',{**khada(t),'air':1,'head':(.30,.02,.05*m),'hL':dict(p=(-.42,.12,1.12),hand='flat',dir=(-1,.2,0),z='top'),'hR':dict(p=(lerp(.42,.58,ju),lerp(.12,.30,ju),lerp(1.12,1.66,ju)),hand='flat' if ju<.3 else 'fist',dir=(1-ju,.2,ju),z='top')},f1,q,PI-.1),('leo',{**khada(t),'lean':.16,'head':(-.30,-.14,0)},face('hairan',look=(.5,.6),mouth='o') if t<1.5 else face('sharm',look=(.4,.6),mouth='wavy'),(-.08,.15),PI+.35)],[s.hole.at((*p,0)),s.jeans.at(own(q,PI-.1,.62,.20,1.68),Ry(.10*S_(t*8)),.95) if ju>.3 else None,puff([((p[0]+.62*C(i*.9),p[1]+.62*S_(i*.9),.06+.30*((i*.2+t*.5)%1)),.08*(1-((i*.2+t*.5)%1))) for i in range(9)],'#fff3e0')])
    # ---------------------------------------------------------------- smells
    def aaya(s,t,W,H,keys,q,f,pr,hz=PI):
        p=(.35,.0);return s.go(t,W,H,'ghar','ghar_din',keys,[('dad',{**khada(t),**q},f,p,hz),('leo',{**khada(t),'head':(-.3,.08,0),'hL':dict(p=(-.06,.27,1.02),hand='fist',dir=(.5,.2,.4),z='top')},face('soch',look=(.6,-.3),mouth='wavy'),(-.62,-.1),PI+.25)],[s.belt(p,hz,t)]+pr)
    def e1(s,t,T,W,H):
        x=2.35-.95*min(t,1.7);return s.go(t,W,H,'ghar','ghar_din',[(0,((-2.0,-3.0,1.4),(.6,.4,1.0),58,.05)),(1.55,((1.9,-2.3,1.1),(.15,.2,1.08),54,-.05))],[('dad',{**(chal(t*.8,.8) if t<1.7 else khada(t)),'lean':.10},face('thaka',bags=1),(x,.2),PI-.5),('leo',{**khada(t),'head':(-.3,.05+.10*S_(t*9)*(t>2.0),0)},face('normal',look=(.6,-.2)) if t<1.9 else face('soch',eyes='closed' if t<2.5 else 'dot',look=(.6,-.3),mouth='wavy'),(-.62,-.1),PI+.25)],[s.belt((x,.2),PI-.5,t)])
    def e2(s,t,T,W,H):
        p=(.35,0);L=[]
        for i in range(16):
            u=(i*.137+t*.55)%1.;sg=(-1,1)[i%2];L.append(((p[0]+sg*(.20+.30*u+.06*S_(i*2.+t*2)),p[1]+.10,1.15+1.15*u),.05+.11*u*(1-u)*2.6))
        return s.aaya(t,W,H,[(0,c(p,-14,2.5,1.1,1.36,54,.05))],{},face('thaka',bags=1,mouth='wavy',laal=.12),[puff(L,'#a8a3b5')])
    def e3(s,t,T,W,H):
        p=(.35,0);return s.aaya(t,W,H,[(0,c(p,24,2.25,1.15,1.46,54,-.05))],{},face('bore',mouth='flat'),[s.fish.at((p[0]-.02,p[1]-.04,1.95+.02*abs(S_(t*14))),Rz(.15)@Ry(.10*S_(t*14)),.95),s.fish.at((p[0]+.40,p[1]-.34,1.0),Ry(1.35+.12*S_(t*12)),.8),s.fish.at((p[0]-.40,p[1]-.34,.96),Ry(1.9-.2*S_(t*11)),.65)])
    def e4(s,t,T,W,H):
        p=(.35,0);cr=puff([((p[0]-.30,p[1]-.30,1.685),.06),((p[0]-.21,p[1]-.33,1.68),.045),((p[0]+.29,p[1]-.30,1.685),.055)],'#fff6f2');return s.aaya(t,W,H,[(0,c(p,-20,3.3,1.0,1.55,54,.04)),(.85,((p[0]-.5,p[1]-2.7,1.55),(p[0],p[1],1.78),50,-.04))],{},face('khush',eyes='happy',mouth='tongue'),[s.cake.at((p[0]+.02,p[1]-.05,1.85),Ry(.06+.03*S_(t*5)),.62)])
    SE=(-.98,.84)
    def khana(s,t,W,H,keys,dq,df,lf,ex=()):
        D=s.SE;sir=dq.get('sir',0);DP=(D[0],D[1]-.24*sir);return s.go(t,W,H,'ghar','ghar_shaam',keys,[('dad',{**baitha(t,mez=.62),'hL':dict(p=(-.41,.32,.70),hand='flat',dir=(.4,.8,0),z='top'),'hR':dict(p=(.37,.32,.70),hand='flat',dir=(-.4,.8,0),z='top'),**{k:v for k,v in dq.items() if k!='sir'}},df,DP,PI),('leo',{**baitha(t+1,mez=.62),'hL':dict(p=(-.30,.34,.70),hand='flat',dir=(.4,.8,0),z='top'),'hR':dict(p=(.30,.34,.70),hand='flat',dir=(-.4,.8,0),z='top'),'head':(-.4,.05,0)},lf,(-1.84,.84),PI)],[s.bowl.at((D[0],D[1]-.62,.645),k=1.15),s.bowl.at((-1.84,.22,.645)),*ex],hide=MEZ)
    def e5(s,t,T,W,H):
        m=s.m('leo3');return s.khana(t,W,H,[(0,((-2.0,-1.75,1.95),(-1.45,.7,.95),50,.04))],{'head':(0,-.25,.05*S_(t*2))},face('neend',mouth='line',bags=1),face('soch',look=(.6,0),**talk(m)))
    def e6(s,t,T,W,H):
        m=s.m('dad5');return s.khana(t,W,H,[(0,((-.55,-1.55,1.35),(-1.0,.84,1.12),46,-.03))],{'head':(.15,-.12-.10*E3(t/1.4),.05*S_(t*2)),'lean':.10},face('thaka',eyes='half',bags=1,look=(-.3,.2),**talk(m,'smile')),face('soch',look=(.6,0)))
    def e7(s,t,T,W,H):
        w=wt('n17','soup')-s.t0;u=inn((t-w+.32)/.32,2.2);D=s.SE;z=t-w;ex=[tukde(fling(26,(D[0],D[1]-.62,.76),z,2,(.4,1.6),(1.2,2.8),(.03,.06)),('#ff9f43','#ffb867'))] if 0<z<.9 else [];return s.khana(t,W,H,[(0,((-1.75,-2.0,2.05),(-1.35,.55,.86),52,.04))],{**({} if u<.3 else dict(desk=0,hL=dict(p=(-.30,.02,.42),hand='rest'),hR=dict(p=(.30,.02,.42),hand='rest'))),'sir':u,'lean':.10+.72*u,'head':(0,-.25-.20*u,.10*u),'headoff':(0,.10*u,-.16*u)},face('neend',mouth='line',bags=1),face('normal',look=(.6,0)) if z<.05 else face('bore',look=(.6,.3)),ex)
    # ---------------------------------------------------------------- three flashes
    def ghari(s,h=11):
        if not hasattr(s,'_gh'):s._gh={}
        if h not in s._gh:s._gh[h]=alarm(h)
        return s._gh[h].at((-1.12,1.98,.50),Rz(.18),1.0)
    U=np.array([0,3.1,.12])
    def fut(s,keys):return [(k,(np.array(a[0],float)+s.U,np.array(a[1],float)+s.U,*a[2:])) for k,a in keys]
    def flash(s,im,x,y,t,T0,r=520,k=1.1):
        for a in T0:
            u=t-a
            if 0<=u<.26:im=G(im,x,y,r,k=k*(1-u/.34))
        return im
    def f1(s,t,T,W,H):
        w=wt('n18','you',3)-s.t0;a=wt('n18','best')-s.t0;p=(-.5,0);d=(.35,.1);L=look('subah',expo=1.1);PP=lambda q:(q[0],q[1]+3.1,.12);j=max(0,S_((t-a)*7))*.10*(a<t<w);im=s.go(t,W,H,'sadak',L,s.fut([(0,((-2.4,-3.6,1.0),(-.1,0,1.0),54,-.04)),(w-.1,((-.95,-2.1,.80),(-.50,0,.66),44,.05))]),([('dad',{**kamar(t),'head':(.25,-.12,0),**({} if t<a else dict(hL=dict(p=(-.40,.08,1.36+.04*S_(t*9)),hand='open',dir=(-.3,.1,1),z='top')))},face('khush',eyes='happy'),PP(d),PI)] if t<w else [])+[('leo5',{**kamar(t),'air':1,'hip':(0,0,j),'head':(-.2,.10,0),**({} if t<w else dict(hL=dict(p=(-.30,.12,.80+.05*S_(t*8)),hand='fist',dir=(-.6,.2,0),z='top'),hR=dict(p=(.30,.12,.80-.05*S_(t*8)),hand='fist',dir=(.6,.2,0),z='top')))},face('ghamand',eyes='happy' if t<w else 'dot',look=(.2,-.2),mouth='smile'),PP(p),PI)],[s.belt(PP(d),PI,t)] if t<w else []);return im
    WIN=(1.12,5.0,4.50)
    def f2(s,t,T,W,H):
        w=wt('n18','point')-s.t0;x=min(-1.3+.75*t,-.55);u=E3((t-w+.10)/.30);p=(x,2.4);h=PI-.35*(1-u)+.30*u;q={**(chal(t*.9,.8) if x<-.56 else khada(t)),'head':(-.25*u,-.06*u,0),'hL':dict(p=(lerp(-.32,-.46,u),.26,lerp(1.0,1.42,u)),hand='hold',dir=(-.35*u,.35,1) if u>.3 else (0,1,-.1),z='top',over=torch)};im=s.go(t,W,H,'sadak',NIGHT(),[(0,((-3.4,-2.6,.8),(-.5,2.6,1.6),58,-.06)),(w-.12,((1.5,-1.5,1.35),(-.25,3.6,2.25),62,.05))],[('dad',q,face('khush',eyes='dot',look=(.4,-.7*u)),p,h)],[s.belt(p,h,t)])
        if u>.3:im=G(im,*s.px(s.WIN),520,k=.8*u);im=roshni(im,s.px(own(p,h,-.51,.34,1.60)),s.px(s.WIN),34,230,.85*u)
        else:im=roshni(im,s.px(own(p,h,-.32,.5,1.0)),s.px(own(p,h,-.4,2.0,.1)),34,330,.7*(1-u*3))
        return im
    def f3(s,t,T,W,H):
        T0=[wt('n18','three')-s.t0+.10+.42*i for i in range(3)];w=wt('n18','it',1)-s.t0;p=(-.55,2.4);h=PI+.25
        if t<w-.05:
            im=s.go(t,W,H,'sadak',NIGHT(),[(0,((.55,-.75,1.35),(.05,3.4,2.30),62,-.04))],[('dad',{**khada(t),'head':(-.25,-.07,0),'hL':dict(p=(-.46,.26,1.42),hand='hold',dir=(-.35,.35,1),z='top',over=torch)},face('pyaar',eyes='dot',look=(.1,-.7)),p,h)],[s.belt(p,h,t)]);k=max([0]+[1-(t-a)/.30 for a in T0 if 0<=t-a<.30])
            if k>0:P1=s.px(s.WIN);im=roshni(im,s.px(own(p,h,-.51,.34,1.60)),P1,36,260,1.3*k);im=G(im,*P1,680,k=1.3*k)
            return im
        q=(.72,1.75);im=s.go(t-w,W,H,'kamra',GR(),[(0,((-.75,-.25,1.10),(.45,1.95,1.12),52,-.04))],[('leo5',{**khada(t),'head':(.45,.04,0),'hR':dict(p=(.20,.30,1.0),hand='flat',dir=(0,.5,1),z='top')},face('pyaar',eyes='dot',look=(-.5,-.4)),q,PI/2+.75)]);return s.flash(im,*s.px((.25,2.6,1.75)),t-w,(.05,.40,.75),1300,.9)
    BD=(-2.10,1.62,.50)
    def f4(s,t,T,W,H):
        w=wt('n19','so')-s.t0;a=wt('n19','until')-s.t0
        if t>a-.05:
            v=t-a+.05;u=E3((v-.30)/.35);p=(-.55,2.4+.5*max(0,v-.5));h=PI*.62-PI*.62*u*.0-u*1.1;return s.go(v,W,H,'sadak',NIGHT(),[(0,((.9,-1.2,1.0),(-.45,2.6,1.35),54,-.05))],[('dad',{**(khada(t) if u<.9 else chal(v*1.0,.8)),'head':(0,0,0),'hR':dict(p=(.30,.36,.92),hand='hold',dir=(0,1,-.1),z='top',over=torch)},face('khush',eyes='dot'),(p[0]-.55*max(0,v-.6)*0,2.4),PI-.45+1.5*u)],[s.belt((p[0],2.4),PI-.45+1.5*u,t)])
        if t<w-.05:return s.go(t,W,H,'kamra',GR(),[(0,((-1.0,-.35,1.75),(-2.02,1.55,.80),46,.04))],[('leo5',{**zameen(t),'head':(-.10,.12,.20)},face('neend',mouth='smile') if t<.75 or t>1.15 else face('shaitan',eyes=('closed','dot'),look=(.5,0),mouth='smirk'),(-2.10,1.78,.20),PI-.3)],[s.quilt(),s.ghari()])
        u=E3((t-w+.05)/.25);return s.go(t-w,W,H,'kamra',GR(),[(0,((-1.55,-.85,1.1),(-2.02,1.55,1.0),48,-.04))],[('leo5',{**zameen(t),'head':(-.45*u,-.05,0)},face('shaitan',eyes='dot',look=(.6,0),mouth='smirk'),(*s.BD[:2],lerp(.10,.50,u)),PI-.3)],[s.quilt(),s.ghari()])
    def f5(s,t,T,W,H):
        a=wt('n19','three')-s.t0;fl=wt('n19','flashed')-s.t0;T0=[a+.42*i for i in range(3)];q=(.42,1.78);h=-.35
        if t<a-.10:
            im=s.go(t,W,H,'kamra',GR(),[(0,((1.95,.55,1.15),(.36,2.1,1.12),54,.05))],[('leo5',{**khada(t),'head':(.0,.12,0),'hL':dict(p=(-.14,.38,1.06),hand='hold',dir=(0,1,.5),z='top',over=torch)},face('khush',eyes='dot',look=(.2,-.2)),q,h)]);k=max(0,1-(t-fl)/.75) if t>fl else 0
            if k>0:P1=s.px((.28,2.62,1.62));im=roshni(im,s.px(own(q,h,-.14,.60,1.16)),P1,40,300,1.2*k);im=G(im,*P1,700,k=1.1*k)
            return im
        p=(-.55,1.7);im=s.go(t-a+.10,W,H,'sadak',NIGHT(),[(0,((.75,-1.9,.95),(-.25,3.4,2.25),62,-.05))],[('dad',{**khada(t),'head':(-.20,-.04,.05),'hL':dict(p=(-.26,.24,.98),hand='flat',dir=(.6,.2,.4),z='top')},face('khush',eyes='happy' if t>a+.35 else 'dot',look=(.5,-.2)),p,PI-.10)],[s.belt(p,PI-.10,t)]);return s.flash(im,*s.px(s.WIN),t,T0,900,1.5)
    # ---------------------------------------------------------------- nine
    def g1(s,t,T,W,H):p=(0,-.6);return s.go(t,W,H,'schoolyard','din',[(0,((-3.4,-6.4,1.7),(0,1.4,1.7),60,-.05)),(1.15,c(p,10,2.0,1.0,1.05,50,.04))],[('leob',{**khada(t),'head':(0,-.05,0)},face('normal',look=(.3*S_(t*3),0)),p,PI),('kid1',khada(t),face('khush'),(2.0,1.2),PI+.3),('kid2',khada(t+1),face('hasna'),(2.8,1.5),PI+.6)])
    def g2(s,t,T,W,H):
        p=(0,-.2);A=[]
        for i,(n,a) in enumerate((('tyler',-1.05),('kid1',1.0),('kid2',1.55))):
            q=(a,-.55+.5*(i==2));A.append((n,{**ishara((-.85 if a<0 else .85,.45,.0),'L' if a<0 else 'R',t+i),'lean':.10,'head':(-.4 if a<0 else .4,0,.05*S_(t*7+i))},face('hasna' if i else 'shaitan',look=(.6 if a<0 else -.6,.1),mouth='talk',k=.4+.4*S_(t*11+i*2)),q,PI+(.5 if a<0 else -.5)))
        return s.go(t,W,H,'schoolyard','din',[(0,((0,-3.4,1.5),(0,0,1.0),56,.06)),(1.15,c(p,-4,1.5,1.25,1.05,50,-.07))],[('leob',{**khada(t),'head':(0,-.22,0),'hL':dict(p=(-.16,.22,.80),hand='fist'),'hR':dict(p=(.16,.22,.80),hand='fist')},face('sharm',mouth='wavy',look=(0,.6),laal=.2),p,PI)]+A)
    def g3(s,t,T,W,H):
        w=wt('n21','you')-s.t0;x=-1.6+1.0*min(t,w);h=PI*1.5-.5;q=chal(t*.95,.8) if t<w else khada(t);PP=lambda q:(q[0],q[1]+3.1,.12);d=PP((min(x+.62,1.2),.35));return s.go(t,W,H,'sadak','subah',s.fut([(0,((-3.2,-4.0,1.2),(-.4,.2,1.0),56,.05)),(w-.1,((1.0,-2.9,.95),(.25,.1,1.02),54,-.05))]),[('dad',{**(chal(t*.85,.8) if t<w+.15 else khada(t)),'head':(0 if t<w else .5,0,0)},face('khush',eyes='dot',look=(0 if t<w else -.8,.3)),d,h),('leob',{**q,'head':(0,-.1 if t>w else 0,0)},face('normal',look=(.2,.4)) if t<w else face('dukhi',look=(.2,.7),mouth='line'),PP((x-.2,-.15)),h)],[s.belt(d,h,t*2)])
    LX=(-.35,-.15);DX=(.62,.15)
    def ruke(s,t,W,H,keys,lq,lf,dq,df,akela=False):return s.go(t,W,H,'sadak','subah',s.fut(keys),([] if akela else [('dad',{**khada(t),**dq},df,(s.DX[0],s.DX[1]+3.1,.12),PI-.30)])+[('leob',{**khada(t),**lq},lf,(s.LX[0],s.LX[1]+3.1,.12),PI+.30)],[] if akela else [s.belt((s.DX[0],s.DX[1]+3.1,.12),PI-.30,t)])
    def g4(s,t,T,W,H):
        m=s.m('leo4');w=wt('leo4','you',2)-s.t0;return s.ruke(t,W,H,[(0,c((s.LX[0]-.12,s.LX[1]),-20,1.6,1.0,1.06,46,.03)),(w-.1,((.1,-2.4,1.15),(.15,0,1.12),52,-.03))],{'head':(-.1,-.10,.04*m)},face('dukhi',look=(.3,.5),**talk(m)),{'head':(.35,-.12,0)},face('normal',look=(-.5,.4),blink=blink(t+1.5)),akela=t<w-.1)
    def g5(s,t,T,W,H):
        a=wt('n22','he',2)-s.t0;b=wt('n22','and')-s.t0
        if t<a-.06:return s.go(t,W,H,'schoolyard','subah',[(0,((-1.2,-7.4,1.5),(.1,0,1.55),52,.03))],[('kid1',chal(t*1.0,.8),face('khush'),(-.45,.6+.7*t),0.),('maya',chal(t*1.0+.4,.8),face('khush'),(.50,-.2+.7*t),0.)],[s.fatak.at((0,-2.2,0))])
        f=face('normal',look=(0,.9)) if t<b else face('pyaar',eyes='dot',look=(-.4,.3));q={'head':(0,-.26,0),'hL':dict(p=(-.13,.24,.86),hand='flat',dir=(.7,.2,.2),z='top')} if t<b else {'head':(.30,-.04,0)};return s.ruke(t,W,H,[(0,((s.DX[0]-.6,s.DX[1]-2.7,1.0),(s.DX[0],s.DX[1],.98),52,.03)),(b-.08,c(s.DX,-14,1.6,1.2,1.42,46,-.02))],{},face('dukhi'),q,f)
    def g6(s,t,T,W,H):
        m=s.m('dad6');u=E3(t/.3);return s.ruke(t,W,H,[(0,((-1.5,-2.5,1.05),(.25,0,1.15),50,-.03)),(1.15,((-.9,-2.2,1.15),(.75,.1,1.36),46,.03))],{'head':(-.35,.08,0)},face('hairan',look=(.5,-.4),mouth='line'),{'head':(.32,-.06,.04*m),'hL':dict(p=(-.44,.20,lerp(.80,1.20,u)),hand='thumb',dir=(-.1,.2,1),z='top')},face('pyaar',eyes='dot',look=(-.5,.3),**talk(m,'smile')))
    def g7(s,t,T,W,H):
        w=wt('n23','turned')-s.t0;p=(0,-1.2);u=E3((t-w)/.3);return s.go(t,W,H,'schoolyard','subah',[(0,((-.95,-5.9,1.3),(.1,.5,1.4),56,.05)),(w-.05,c(p,12,1.7,1.0,1.06,48,-.04))],[('leob',{**(chal(t*.9,.8) if t<w-.1 else khada(t)),'head':(0,.04,0)},face('normal' if u<.5 else 'dukhi',look=(0,0) if u<.5 else (.1,-.1)),(0,p[1]+(-.9+.9*min(t/max(w-.1,.1),1))*-1*0+0),PI*u if False else (0. if u<.5 else PI))],[s.fatak.at((0,.55,0))])
    def g8(s,t,T,W,H):
        w=wt('n23','holding')-s.t0;p=(.8,3.3,.12);q={**s.pant(t),'hL':dict(p=(-.48,.04,1.34+.05*S_(t*9)),hand='open',dir=(-.35+.35*S_(t*9),0,1),z='top')};return s.go(t,W,H,'sadak','subah',[(0,((-4.4,-4.6,1.5),(.5,3.3,1.3),42,-.03)),(w-.10,((.0,.05,.95),(.75,3.3,1.05),56,.04))],[('dad',q,face('khush',eyes='happy',mouth='smile'),p,PI-.05)],[s.belt(p,PI-.05,t,1.1,sw=.16)])
    # ---------------------------------------------------------------- the wet key
    def h0(s,t,T,W,H):
        x=-2.1+1.25*t;h=PI*1.5-.30;q={**bhaag(t*1.7,.85),'hR':dict(p=(.20,.56,1.02+.03*S_(t*11)),hand='hold',dir=(0,1,-.1),z='top',over=torch)};im=s.go(t,W,H,'bazaar',NIGHT(expo=1.36),[(0,((.4,-4.3,1.1),(-.35,.3,1.15),56,.06))],[('dad',q,face('hairan',eyes='dot',mouth='flat',look=(.4,0)),(x,.2),h)],[s.belt((x,.2),h,t*3,sw=.3)]);return FX.streaks(im,960,420,1,0,10,int(t*15),(260,700),420,a=.25,w=4)
    def h1(s,t,T,W,H):
        x=1.95-1.05*min(t,1.4);h=PI-.5;return s.go(t,W,H,'ghar',GR(),[(0,((2.5,-2.6,1.75),(.1,.3,.95),56,-.05))],[('dad',{**(chal(t*.8,.8) if t<1.4 else khada(t)),'lean':.08},face('thaka',bags=1),(x,.25),PI*.62),('leo',{**khada(t),'head':(-.35,.05,0)},face('normal',look=(.6,-.2)),(-1.42,.95),PI+.35)],[s.belt((x,.25),PI*.62,t*2)],hide=MEZ)
    def h2(s,t,T,W,H):
        td=.42;w=wt('n24','key',1)-s.t0;D=(-.10,.62);a=np.array([-.62,.30,1.12]);b=np.array([-1.42,.36,.70]);v=(t-.12)/(td-.12);k=min(max(v,0),1);q=a+(b-a)*k;q[2]=a[2]+(b[2]-a[2])*k*k
        if t<w-.10:
            im=s.go(t,W,H,'ghar',GR(),[(0,((.1,-2.7,1.6),(-.80,.40,1.02),56,.05))],[('dad',{**khada(t),'lean':.10*(1-E3((t-.6)/.4)),'head':(.35,-.10,0),'hR':dict(p=(lerp(lerp(.30,.44,k),.28,E3((t-.75)/.35)),lerp(.36,.04,E3((t-.75)/.35)),lerp(lerp(1.12,1.0,k),.66,E3((t-.75)/.35))),hand='fist' if t<.12 else 'open',dir=(.3,.7,.1) if t<.95 else (0,.1,-1),z='top')},face('thaka',bags=1),D,PI-.35),('leo',{**khada(t),'lean':.08,'head':(0,-.12,0)},face('hairan' if .3<t<1.2 else 'normal',look=(0,.6)),(-1.42,.95),PI)],[s.ring.at(q,Rx((-PI/2+.05)*k),.98)],shake_=.05*math.exp(-6*(t-td)) if t>td else 0,hide=MEZ);return FX.pop(im,*s.px((-1.42,.10,.70)),t-td,420,2)
        z=t-w+.10;im=s.go(z,W,H,'ghar',GR(),[(0,((-1.70,-1.15,1.75),(-1.18,.10,.66),48,-.05)),(1.60,((-.75,-1.05,1.35),(-1.12,-.08,.68),40,.05))],[],[s.ring.at((-1.42,.36,.70),Rx(-PI/2+.05),.98),s.kw.at((-1.10,-.16,.70),Rx(-PI/2)@Rz(.0)@Ry(-1.35),.50)],hide=MEZ);return FX.pop(im,*s.px((-1.10,-.10,.72)),z-.12,300)
    def h3(s,t,T,W,H):
        w=wt('n25','and',1)-s.t0;q=(-1.25,.72);wr=t<w+.15;im=s.go(t,W,H,'ghar',GR(),[(0,((-.55,-1.85,1.55),(-1.22,.45,.90),50,.04)),(w-.05,((-1.75,-1.3,1.25),(-1.22,.70,1.05),48,-.03))],[('leo',{**khada(t),'desk':1,'lean':.04,'head':(-.12,-.13 if wr else -.05,0),'hR':dict(p=(.10+.05*S_(t*11)*wr,.46,.82+.012*S_(t*23)*wr),hand='hold',dir=(-.3,.6,-.2),z='top',over=cheez('kalam')),'hL':dict(p=(-.22,.40,.80),hand='flat',dir=(.5,.7,0),z='top')},face('normal',look=(0,.8)) if wr else face('hairan',look=(.5,.6),mouth='o'),q,PI)],[s.nb.at((-1.25,.12,.65),Rz(.04)),s.kw.at((-.80,-.02,.70),Rx(-PI/2)@Ry(-.3),.42),s.ring.at((-1.88,.40,.70),Rx(-PI/2+.05),.80)],hide=MEZ);return im
    def tagpic(s,im,p,a,k,tex=None,sh=.92):
        cx,cz=math.cos(a),math.sin(a);f=lambda x,z:p+np.array([(x*cx+z*cz)*k,-.03,(-x*cz+z*cx)*k]);return chipka(s,im,s.note if tex is None else tex,[f(-.27,.0),f(.27,.0),f(.27,-.31),f(-.27,-.31)],sh)
    def h4(s,t,T,W,H):
        w=wt('n25','little')-s.t0;p=(-.15,-.35);sw=.10*S_(t*1.9);k0=own(p,PI,.47,.42,1.03);r=[];on=t>w-.30
        if not hasattr(s,'khali'):s.khali=likhai([])
        for i in range(5):u=(t*.8+i*.21)%1.05;r.append(((k0[0]+.014*((i%3)-1),k0[1]-.03,k0[2]-.40-u*u*.9),.019*(1-.3*u)))
        e=k0+[.15,-.03,-.10];wet=puff([((k0[0]+x,k0[1]-.032,k0[2]+z),q) for x,z,q in((.012,-.08,.013),(-.012,-.17,.012),(.012,-.25,.014),(.055,.05,.013),(-.055,.10,.012),(.03,-.36,.013),(.0,.14,.012))],'#bfe9ff')
        props=[s.kw.at(k0,Ry(sw*.5),.62),puff(r,'#8fd6ff'),wet]
        if on:st=Thing();st.tube([k0+[.05,-.02,.02],k0+[.11,-.03,-.03],e],.0045,'#c98a4a',5);props.append(st.at())
        im=s.go(t,W,H,'ghar',look('ghar_raat',expo=1.32),[(0,((-.95,-2.45,1.0),(-.38,-.75,.98),44,.05)),(w-.30,((-.20,-2.45,1.08),(-.28,-.7,1.02),44,-.05))],[('leo',{**khada(t),'kat':1,'head':(.18,-.06,0),'hR':dict(p=(.52,.36,1.13),hand='fist',dir=(.15,.2,1),z='top'),'hL':dict(p=(-.24,.10,.74),hand='fist',dir=(1,.2,-.2))},face('hairan',look=(-.5,.5),mouth='line' if t<w else 'o'),p,PI)],props,hide=MEZ,free=True)
        return s.tagpic(im,e+[0,-.02,.0],sw+.10,.44,s.khali) if on else im
    def h5(s,t,T,W,H):
        if not hasattr(s,'khali'):s.khali=likhai([])
        p=np.array([-1.0,-1.35,1.44]);u=E3(t/.22);im=s.go(t,W,H,'ghar',GR(),[(0,((-1.10,-2.35,1.28),(-1.0,-1.35,1.27),40,-.03))],[],[s.kw.at(p+[-.40,.02,.05],Ry(.5),.5)],hide=MEZ,free=True);a=.05+.05*S_(t*1.7);f=lambda x,z:p+np.array([(x*abs(math.cos(PI*u))*math.cos(a)+z*math.sin(a))*(1.0+.05*t),-.03,(-x*math.sin(a)+z*math.cos(a))*(1.0+.05*t)]);return chipka(s,im,s.note if u>.5 else s.khali,[f(-.27,.0),f(.27,.0),f(.27,-.31),f(-.27,-.31)],.95)
    def h6(s,t,T,W,H):
        m=s.m('leo5');p=(-.15,-.35);im=s.go(t,W,H,'ghar',GR(),[(0,((-.45,-2.35,1.12),(-.12,-.35,1.06),48,.02))],[('leo',{**khada(t),'head':(.12,-.05,0),'hR':dict(p=(.36,.30,.94),hand='hold',dir=(-.1,.3,1),z='top')},face('soch',look=(-.5,.5),**talk(m)),p,PI)],[]);return s.tagpic(im,own(p,PI,.47,.42,1.10),-.12+.03*S_(t*3),.80)
    def h7(s,t,T,W,H):
        w=wt('n27','but')-s.t0
        if t<w-.05:p=(-1.05,.88);return s.go(t,W,H,'ghar',GR(),[(0,c((-.15,-.35),16,1.25,1.0,1.10,44,.04))],[('leo',{**khada(t),'head':(-.2,0,.05)},face('hairan',look=(.3,-.2),mouth='line'),(-.15,-.35),PI)])
        return s.go(t-w,W,H,'maidan',NIGHT(),[(0,((-4.5,-6.2,.7),(0,8.5,8.2),62,-.06)),(1.2,((2.6,1.2,.6),(0,8.4,3.4),60,.06))],[],s.tow(),hide=KHAMBA)
    def h8(s,t,T,W,H):p=(.2,-.2);return s.go(t,W,H,'kamra',GR(),[(0,c(p,-16,1.7,1.0,1.10,48,.04))],[('leo',{**soch(t),'hL':dict(p=(-.28,.28,.98),hand='hold',dir=(-.1,.2,1),z='top',over=cheez('chabi')),'head':(.1,.04,.05)},face('soch',look=(.5*S_(t*2),-.4)),p,PI)])
    def h9(s,t,T,W,H):
        a=wt('n27','in')-s.t0;p=(-.35,.75)
        if t<a-.05:return s.go(t,W,H,'kamra',GR(),[(0,((-.75,.75,.92),(-1.10,1.98,.72),40,.05))],[],[s.ghari()])
        return s.go(t-a,W,H,'kamra',GR(),[(0,((.55,-1.15,1.15),(-.55,.95,1.02),52,-.04)),(1.10,((-.75,-.65,1.0),(-.36,.75,1.08),46,.03))],[('leo',{**khada(t),'head':(.30,-.04,0),'hL':dict(p=(-.22,.26,.92),hand='hold',dir=(-.1,.2,1),z='top',over=cheez('chabi'))},face('soch',look=(-.6,.3),mouth='flat') if t-a<1.1 else face('gussa',eyes='dot',brow=(.0,.16),look=(-.3,.1),mouth='flat'),p,PI)],[s.ghari()])
    def h10(s,t,T,W,H):
        w=wt('n27','not')-s.t0;u=E3((t-w+.15)/.2);im=s.go(t,W,H,'kamra',GR(),[(0,((-.9,-1.3,1.35),(-2.0,1.5,1.0),52,.05)),(w-.25,((-1.75,-.25,1.05),(-2.06,1.55,1.06),44,-.02))],[('leo',{**zameen(t),'head':(0,.02,0),'hR':dict(p=(.40,.30,.50),hand='hold',dir=(.45,.1,1),z='top',over=torch)},face('gussa',eyes='dot',brow=(.03,.14),mouth='flat' if u<.5 else 'smirk',look=(0,0)),s.BD,PI-.15)],[s.quilt(),s.ghari()]);im=roshni(im,s.px(own(s.BD,PI-.15,.40,.28,.47)),s.px(own(s.BD,PI-.15,.95,.30,1.55)),36,300,.7*u)
        k=E3((t-(T-.35))/.33);return (im*(1-k)).astype(np.uint8) if k>0 else im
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

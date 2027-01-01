import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('town_shared','pizza_shared','watchman_shared')]
from tw import *
import script
at,wt,_L=setup_t(_D);LINES=script.lines(3);NAAM='town-3'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','he',2)),('a3',W_('n1','and')),('a4',W_('n1','it',1)),('a5',W_('n1','it',2)),('a6',W_('n1','it',3)),('a7',at('b1',-.12)),('a8',W_('b1',"don't")),
 ('c1',at('n2',-.12)),('c2',W_('n2','the',3)),('c3',W_('n2','and')),('d1',at('n3',-.12)),('d2',W_('n3','in',1)),('d3',W_('n3','and',2)),('d4',W_('n3','the',2)),('d5',W_('n3','the',3)),('d6',W_('n3','and',3)),
 ('e1',at('y1',-.12)),('e2',at('k1',-.12)),('e3',at('m1',-.12)),('f1',at('n4',-.12)),('f2',W_('n4','but')),('f3',W_('n4','and')),('g1',at('n5',-.12)),('g2',W_('n5','right')),('g3',W_('n5',"it's")),('g4',W_('n5','and')),
 ('h1',at('b2',-.12)),('h2',at('k2',-.12)),('h3',at('n6',-.12)),('i1',at('n7',-.12)),('i2',W_('n7','in')),('i3',at('b3',-.12)),('i4',at('k4',-.12)),
 ('j1',at('n8',-.12)),('j2',W_('n8','the',2)),('j3',W_('n8','and')),('j4',W_('n8',"it's")),('j5',at('k5',-.12)),('j6',at('n9',-.12)),('k1',at('b4',-.12)),
 ('l1',at('n10',-.12)),('l2',W_('n10',"you're",2)),('l3',W_('n10','and',2)),('l4',W_('n10','your')),('l5',W_('n10','but')),('m1',at('n11',-.12)),('m2',W_('n11',"it's")),('m3',at('s1',-.12)),
 ('n1_',at('n12',-.12)),('n2_',W_('n12','then',2)),('n3_',W_('n12','then',3)),('n4_',W_('n12','nobody')),('o1',at('y2',-.12)),('p1',at('n13',-.12)),('p2',W_('n13','they')),('p3',W_('n13','the',1)),('p4',W_('n13','but')),('p5',W_('n13','the',3)),
 ('q1',at('n14',-.12)),('q2',W_('n14','he',1)),('q3',W_('n14','he',2)),('q4',W_('n14','he',3)),('r1',at('b5',-.12)),('r2',at('m2',-.12)),('r3',at('n15',-.12)),('r4',W_('n15','not',1)),('r5',W_('n15','and')),('r6',at('k6',-.12)),
 ('s1',at('n16',-.12)),('s2',W_('n16','he',1)),('s3',W_('n16','but')),('t1',at('n17',-.12)),('t2',W_('n17','and')),('u1',at('g1',-.12)),('u2',at('n18',-.12)),('u3',W_('n18','you',2)),('u4',W_('n18','you',3)),('u5',W_('n18',"you're")),('v1',at('k7',-.12)),
 ('v2',at('n19',-.12)),('v3',W_('n19','in')),('w1',at('n20',-.12)),('w2',W_('n20','then')),('w3',at('b6',-.12)),('w4',at('n21',-.12)),('x1',at('n22',-.12)),('x2',W_('n22','she')),('x3',at('g2',-.12)),
 ('y1',at('n23',-.12)),('y2',W_('n23','the',1)),('y3',W_('n23','he',1)),('y4',W_('n23','he',3)),('z1',at('y3',-.12)),('z2',at('k8',-.12)),('z3',at('n24',-.12)),('z4',at('k9',-.12)),('z5',at('n25',-.12)),('z6',W_('n25','and',2)),
 ('A1',at('n26',-.12)),('A2',W_('n26','you',2)),('A3',W_('n26','you',3)),('A4',W_('n26','and',2)),('A5',at('m3',-.20)),('A6',at('n27',-.12)),('B1',at('k10',-.12)),('B2',at('g3',-.12)),('B3',W_('g3','every',2)),
 ('F1',at('n28',-.12)),('F2',W_('n28','and',1)),('F3',W_('n28','and',2)),('F4',W_('n28','the',3)),('F5',W_('n28','and',3)),('G1',at('k11',-.45)),('G2',at('n29',-.12)),('G3',W_('n29','and')),
 ('E1',at('n30',-.12)),('E2',W_('n30','but')),('E3',W_('n30','slowly')),('E4',W_('n30','and',2)),('E5',at('g4',-.12))]
END_=round(_L['g4'][1]+2.1,2)
SH=todo(SH,END_,_D)
ALLP=('mayorP','barberP','goalP','dentP','c0P','c1P','c2P','c5P','c4P','c8P','c6P','bakerP')
TIP0=(1.5,-.2,1.5)
class Kahani(TB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.min_=Thing();PT.house(s.min_,0,0,0,4.,3.6,2,'#ffcf8a','#e5533d','#e0592f',seed=3,balcony=False);s.min2=Thing();PT.house(s.min2,0,0,0,3.4,3.6,1,'#9fd0e8','#2f7de0','#e0592f',seed=5,balcony=False);s._pr1=None
        s.patta=Thing();s.patta.ball(0,0,0,.09,'#57b53a',sub=3,sq=(1.5,.75,.18));s.patta.tube([(-.14,0,0),(.13,0,.012)],.008,'#2f7a2a',5);roshan(s.patta,.3);s.gl2=gate_goal()
        T=Thing();s._pj=[('#e5383b','#ffd23a'),('#ff8fa3','#ffffff'),('#b06ae0','#ffd23a')];s.gls=[guldasta(q) for q in(('#ff5a7a','#ffd23a','#b06ae0'),('#ff9f43','#ffffff','#e5383b'))];return P
    # ------------------------------------------------------------- Baron Grubb
    BB=(0,2.60,4.36)
    def gs(s,t,W,H,keys,A,ex=(),tip=TIP0,d=(.1,-1,-.35),roll=0.,pipe=True,fw=False,bn=False,bk=False,L='din',gob=True,sign=None,**k):
        P=(s.gob(t=t,roll=roll) if gob else [])+([s.nali(tip,d,t=t)] if pipe and gob else [])+([dhuan((q,9.2,9.2),t,6) for q in(-1.5,1.5)] if gob else []);return s.sq(t,W,H,keys,A,P+list(ex),fw=fw,bn=bn,bk=bk,L=L,sign=sign,**k)
    def bar(s,t,q=None,f=None,p=None,h=PI):return ('baron',{**khada(t),**(q or {})},f or face('shaitan'),p or s.BB,h)
    def a1(s,t,T,W,H):
        w=wt('n1','grubb')-s.t0;im=s.gs(t,W,H,[(0,((-.9,-1.6,4.7),(.05,2.6,5.35),46,-.05))],[s.bar(t,kamar(t),face('shaitan',mouth='grin'))]);return neem(im,'BARON GRUBB',500,890,620,t-w,bg=(138,31,58))
    def a2(s,t,T,W,H):
        w=wt('n1','whole')-s.t0;p=(0,-.4);h=PI;u=E3((t-w+.1)/.3);return s.sq(t,W,H,[(0,((.35,-3.6,1.5),(.02,-.4,1.22),46,.04))],[s.bar(t,{'hL':dict(p=(-.20,.40,.72),hand='flat',dir=(.4,.8,.1),z='top'),'hR':dict(p=(.20,.40,.72),hand='flat',dir=(-.4,.8,.1),z='top'),'head':(0,-.14,0)},face('shaitan',look=(0,.5),mouth='grin'),p,h)],[s.min_.at((-.15,-1.0,.86),k=.062),s.min2.at((.17,-1.0,.86),k=.062)],fw=True)
    def a3(s,t,T,W,H):return s.gs(t,W,H,[(0,((3.9,-6.4,.8),(-.1,5.4,3.9),66,.06))],[],fw=True,bn=True,bk=True,roll=-t*1.5)
    def kha(s,t,W,H,th,P0,cam,w,k0=1.,tip=None,A=(),ex=(),**k):
        """the pipe eats th: from P0 into the opening"""
        u=inn((t-w)/.42,1.8);tp=np.asarray(tip,float);P0=np.asarray(P0,float);p=P0*(1-u)+(tp+np.array([0,0,-.3*k0*(1-u)]))*u+[0,0,.5*S_(PI*u)];g=k0*(1-.90*u);j=.05*S_(t*40)*(t<w)*min(t*3,1);pr=[th.at(p+[j,0,abs(j)],Rz(u*1.3)@Ry(.9*u+j),g)] if u<1 else [];d=nz(P0+[0,0,.4]-tp) if u<.99 else nz(P0+[0,0,.8]-tp);im=s.gs(t,W,H,cam,list(A),pr+list(ex),tip=tuple(tp+d*(.12*S_(t*22) if t<w else 0)),d=d,**k);im=s.hawa(im,tp,t,1. if u<1 else 0,1000);return im
    def a4(s,t,T,W,H):return s.kha(t,W,H,s.bn,s.BN,[(0,((5.8,-3.4,1.5),(2.7,3.0,1.5),56,.04))],wt('n1','bench')-s.t0-.1,tip=(2.1,1.0,1.9),fw=True,bk=True)
    def a5(s,t,T,W,H):return s.kha(t,W,H,s.fw,s.FN,[(0,((-6.3,-3.3,1.5),(-2.7,3.0,1.5),56,-.04))],wt('n1','fountain')-s.t0-.1,tip=(-1.9,.8,2.3),bk=True,ex=[s.gard((-3.6,3.2,.3),t-.55,7,1.0,.2,'#cfeaff')])
    def a6(s,t,T,W,H):
        w=wt('n1','window')-s.t0-.05;u=inn((t-w)/.42,1.8);j=.04*S_(t*36);A=[] if u>.05 else [('baker',{**haath_hilao(t),'air':1},face('khush',eyes='wide',mouth='grin',sweat=1),(s.BK[0]+1.15,s.BK[1]-.55,.55+abs(j)),PI)]
        return s.kha(t,W,H,s.bk,s.BK,[(0,((-3.6,-3.9,1.9),(-6.6,5.6,2.1),62,-.04))],w,tip=(-4.4,2.6,2.7),A=A)
    def a7(s,t,T,W,H):m=s.m('b1');return s.gs(t,W,H,[(0,((1.2,-2.4,3.6),(.05,2.6,5.35),46,.04))],[s.bar(t,{'hL':dict(p=(-.26,.12,.84),hand='open',dir=(-.8,.2,.3)),'hR':dict(p=(.05,.36,1.06),hand='hold',dir=(-.10,1,.08),z='top',over=bhompu),'head':(0,.05,.03*m)},face('khush',eyes='happy',**talk(m,'grin')))]) if False else s.bol_(t,W,H,m,0)
    def bol_(s,t,W,H,m,k):return s.gs(t,W,H,[(0,((-1.5,-1.9,3.9),(.05,2.6,5.30),46,-.05) if k==0 else ((1.0,-3.4,2.6),(.0,2.6,5.0),52,.05))],[s.bar(t,{'hL':dict(p=(-.40,.16,1.15+.05*S_(t*8)),hand='open',dir=(-.5,.1,1)) if k else dict(p=(-.26,.05,.74),hand='fist',dir=(1,.2,-.2)),'hR':dict(p=(.40,.34,.98),hand='hold',dir=(.75,1,.02),z='top',over=bhompu),'head':(.1,.04,.05*m)},face('khush',eyes='happy' if k==0 else 'dot',**talk(m,'grin')))])
    def a8(s,t,T,W,H):return s.bol_(t,W,H,s.m('b1'),1)
    # ------------------------------------------------------------- the whole town runs up the hill
    def lk(s,t,W,H,a,b,hd,cam):return s.sq(t,W,H,cam,[(a,{**dar(t),'head':(hd*E3((t-.2)/.2),0,0)},face('dara',look=(-hd,0)),(-.62,.0),PI),(b,{**dar(t+1),'head':(hd*E3((t-.5)/.2),0,0)},face('dara',look=(-hd,0)),(.62,.0),PI)],bk=False,fw=False)
    def c1(s,t,T,W,H):return s.lk(t,W,H,'mayorP','barberP',-.8,[(0,((-.1,-2.9,1.4),(0,0,1.2),46,.04))])
    def c2(s,t,T,W,H):return s.lk(t,W,H,'barberP','goalP',-.8,[(0,((.1,-2.8,1.45),(0,0,1.25),46,-.04))])
    def c3(s,t,T,W,H):
        w=wt('n2','up')-s.t0;u=E3((t-.2)/.3);return s.sq(t,W,H,[(0,((-.4,-4.4,.8),(.1,.6,1.2),56,.03))],s.log_(('mayorP','barberP','goalP','c0P','c2P','dentP','c5P'),[(-.7,.3),(.3,.2),(1.3,.4),(-1.8,.7),(2.3,.8),(-2.8,1.0),(3.2,1.1)],f=face('hairan',look=(.5,-.6),mouth='o',k=.5),q=lambda i:{**khada(t,i),'head':(-.45*u,.24*u,0)}),bk=False,fw=False)
    def hill(s,t,W,H,keys,A,ex=(),o=1.3,L='subah',**k):return s.go(t,W,H,'pahari',L,keys,A,s.chakki_gate(o)+[s.ped(t)]+list(ex),**k)
    def d1(s,t,T,W,H):
        A=[]
        for i,n in enumerate(ALLP):x=3.9-(i%4)*.95-.2*(i//4);y=-3.6-(i//4)*1.15-(i%4)*-.25;v=1.25*t;A.append((n,bhaag(t*2.5+i*.37),face('dara',mouth='shout',k=.5),(x-v*.62,y+v*.78),PI*2-(-.67)))
        return s.hill(t,W,H,[(0,((-.6,2.2,2.6),(3.0,-4.2,.7),64,.03))],A)
    def d2(s,t,T,W,H):return s.hill(t,W,H,[(0,((.2,-6.6,1.2),(.2,-.6,1.1),54,-.04))],[(n,bhaag(t*2.5+i*.37),face('dara',mouth='shout',k=.6),(-2.2+1.4*i-.9*t+1.0,-.6+.35*(i%2)),PI*.5+.5) for i,n in enumerate(('mayorP','c5P','barberP','c4P'))])
    def give(s,t,n,p,h=PI,f=None,**q):return (n,{**khada(t),'hL':dict(p=(-.17,.42,.78),hand='hold',dir=(.3,.4,.4),z='top'),'hR':dict(p=(.17,.42,.78),hand='hold',dir=(-.3,.4,.4),z='top'),**q},f or face('dara',mouth='grin'),p,h)
    def d3(s,t,T,W,H):
        N=('c8P','c1P','goalP','c2P','c0P');X=[-1.9,-.95,0,.95,1.9];O=[s.br,s.gls[0],s.cts[1],s.gls[1],s.br];K_=[.85,1.2,.85,1.2,.85];Z=[.46,.82,.56,.82,.46];return s.hill(t,W,H,[(0,((.1,-5.4,1.5),(0,-.6,1.0),54,.03))],[s.give(t+i,n,(x,-.6+.15*(i%2))) for i,(n,x) in enumerate(zip(N,X))],[o.at((x,-.6+.15*(i%2)-.42,z),k=k) for i,(o,x,z,k) in enumerate(zip(O,X,Z,K_))])
    def d4(s,t,T,W,H):p=(0,-.8);return s.hill(t,W,H,[(0,((-.3,-3.1,1.2),(0,-.8,1.0),42,-.03))],[s.give(t,'c8P',p,lean=.12)],[s.br.at((0,-1.22,.50),k=.95),s.mr.at((.42,-1.15,1.0),Ry(.6),1.1)] if False else [s.br.at((0,-1.22,.50),k=.95)])
    def d5(s,t,T,W,H):p=(0,-.8);return s.hill(t,W,H,[(0,((.3,-3.1,1.2),(0,-.8,1.05),42,.03))],[s.give(t,'c2P',p)],[s.gls[0].at((-.14,-1.20,.84),Ry(-.2),1.25),s.gls[1].at((.16,-1.18,.84),Ry(.2),1.25)])
    def d6(s,t,T,W,H):return s.hill(t,W,H,[(0,((.1,-4.0,1.1),(0,-.8,.72),50,-.04))],[s.give(t,'goalP',(0,-.5)),s.give(t+1,'c4P',(-1.15,-.4)),s.give(t+2,'c5P',(1.15,-.4))],[s.cts[1].at((0,-.93,.55),k=.9),s.cts[0].at((-1.15,-.80,.42),k=.85),s.cts[3].at((1.15,-.84,.52),k=.9)]+[s.cts[i%4].at((x,-1.5+.18*(i%2),0),Rz(.3*(i-2)),.85) for i,x in enumerate((-1.7,-1.05,-.35,.35,1.0,1.7))])
    MM=(-.95,.35);MI=(.05,.45)
    def e1(s,t,T,W,H):
        m=s.m('y1');return s.hill(t,W,H,[(0,((.4,-2.9,1.3),(-.15,-.4,1.15),46,.04))],[('mayorP',{**khada(t),'lean':.16,'head':(.1,.0,.05*m),'hL':dict(p=(-.02,.32,.98),hand='flat',dir=(.12,.1,1),z='top'),'hR':dict(p=(.02,.32,.98),hand='flat',dir=(-.12,.1,1),z='top')},face('dara',**talk(m,'wavy')),(.1,-.5),PI-.1)]+s.log_(('barberP','c0P','c5P','goalP'),[(-1.0,.5),(1.05,.5),(1.95,.9),(-1.9,.9)],f=face('dara'),q=lambda i:dar(t+i)))
    def kan(s,t,W,H,keys,kq,kf,mq,mf):return s.hill(t,W,H,keys,[('k15',{**khada(t),**kq},kf,(-.95,1.1),PI-.35),('mia',{**khada(t+1),**mq},mf,(-.05,1.1),PI+.35)])
    def e2(s,t,T,W,H):m=s.m('k1');return s.kan(t,W,H,[(0,((-.75,-1.2,1.35),(-.60,1.1,1.18),44,-.03))],{'lean':.06,'head':(-.4,-.02,.05*m),'hL':dict(p=(-.02,.26,1.10),hand='flat',dir=(-.2,.2,1),z='top')},face('dara',look=(.5,.0),**talk(m)),{'head':(.3,0,0)},face('normal',eyes='dot',look=(-.4,0)))
    def e3(s,t,T,W,H):m=s.m('m1');return s.kan(t,W,H,[(0,((-.25,-1.2,1.30),(-.35,1.1,1.12),44,.03))],{'head':(-.3,0,0)},face('dukhi',eyes='dot',look=(.4,0),mouth='line'),{'head':(.4,-.02,.05*m)},face('ghamand',eyes='dot',look=(-.5,0),**talk(m,'smirk')))
    def f1(s,t,T,W,H):return s.hill(t,W,H,[(0,((3.5,-1.6,1.3),(2.6,.9,1.12),44,.03))],[('k15',{**khada(t),'head':(-.25,-.06,0)},face('dukhi',eyes='dot',look=(.4,.2),mouth='line'),(2.6,.9),PI-.2)])
    def alk(s,t,W,H,keys,A,o=.16,L='ghar_din',ol=0.,foot=True,**k):
        a=(-1.25,2.55);return s.go(t,W,H,'kaksha',L,keys,A,s.al_(a,o,ol=ol)+([s.foot().at((a[0]+.10,a[1]-.50,.09))] if foot else []),**k)
    def foot(s):
        if not s._pr1:T=Thing();T.tube([(0,.30,.34),(0,.02,.22),(0,-.03,.12)],.070,'#1f5a6b',14);T.tube([(0,.0,.17),(0,-.03,.115)],.080,'#174757',14);T.ball(0,-.15,.075,.105,'#ffffff',sub=4,sq=(.80,1.55,.70));T.box(0,-.14,-.01,.17,.33,.045,'#2a8fa3',bevel=.02);[T.tube([(-.05,-.15-.05*i,.148-.010*i),(.05,-.15-.05*i,.148-.010*i)],.010,'#2a8fa3',5) for i in range(3)];s._pr1=roshan(T,.35)
        return s._pr1
    def f2(s,t,T,W,H):return s.alk(t,W,H,[(0,((-.95,-1.7,1.35),(-1.15,2.6,.98),50,.02))],[],foot=False,o=0.,L='ghar_shaam')
    def f3(s,t,T,W,H):u=E3((t-.6)/.5);return s.hill(t,W,H,[(0,((2.7,-1.3,1.25),(2.6,.9,1.14),40,-.03))],[('k15',{**khada(t),'head':(-.1,.05*u,0),'hL':dict(p=(-.24,.10,.72),hand='fist'),'hR':dict(p=(.24,.10,.72),hand='fist')},face('dukhi',eyes='dot',mouth='line') if u<.5 else face('gussa',eyes='dot',mouth='line'),(2.6,.9),PI-.1)])
    # ------------------------------------------------------------- alone in front of the machine
    KP=(.3,-1.9)
    def g1(s,t,T,W,H):
        u=t/2.4;return s.hill(t,W,H,[(0,((3.2,-9.4,1.1),(1.6,-1.8,1.6),58,.04))],[('k15',chal(t*1.3),face('gussa',eyes='dot',mouth='line'),(.2+2.7*u,-1.0-2.9*u),PI-.55)]+s.log_(('mayorP','barberP','mia','nana','c2P','goalP','c4P'),[(-3.4,.9),(-2.4,1.4),(-1.4,1.0),(-.5,1.5),(.5,1.2),(1.4,1.8),(2.4,1.5)],f=face('dukhi',mouth='o',k=.3),q=lambda i:khada(t,i)))
    def g2(s,t,T,W,H):return s.gs(t,W,H,[(0,((1.8,-8.4,1.7),(.2,4.,2.7),60,.03))],[('k15',chal(t*1.2),face('normal'),(.3,-3.4+.9*min(t,1.7)),PI*2)])
    def g3(s,t,T,W,H):return s.gs(t,W,H,[(0,((-2.9,-3.6,.35),(.1,4.4,4.6),74,-.06))],[('k15',{**khada(t),'head':(0,.3,0)},face('normal'),(-2.35,-.9),PI*2)])
    def g4(s,t,T,W,H):return s.gs(t,W,H,[(0,((.2,-.9,1.5),(1.45,3.0,1.55),56,.04))],[('k15',{**khada(t),'head':(.35,.10,0)},face('hairan',eyes='wide',look=(-.4,-.3),mouth='o',k=.3),(.75,2.05),PI-.1)],tip=(-1.7,.6,2.6),d=(-.4,-1,.1))
    BG=(-1.85,.9)
    def bg(s,t,W,H,keys,q,f,A=(),p=None,h=PI-.25,ex=(),**k):return s.gs(t,W,H,keys,[s.bar(t,q,f,p or s.BG,h)]+list(A),ex,**k)
    def h1(s,t,T,W,H):m=s.m('b2');return s.bg(t,W,H,[(0,((-1.3,-2.6,1.2),(-1.8,.9,1.32),46,.05))],{**kamar(t),'lean':-.06,'head':(-.1,-.05,.05*m)},face('khush',eyes='happy' if t<.8 else 'dot',look=(.3,.4),**talk(m,'grin')))
    def km_(s,t,W,H,keys,q,f,A=(),ex=(),nz_=True,**k):
        """seen from the machine: his face; the town behind him"""
        im=s.sq(t,W,H,keys,[('k15',{**khada(t),**q},f,s.KP,PI*2)]+list(A),ex,fw=False,bn=False,bk=False,**k);return s.naak_lal(im,'k15') if nz_ else im
    def tn(s,t,q,f,L=('mayorP','barberP','c0P','goalP','c2P','dentP','c5P','c4P','c1P','bakerP'),y=-5.2):return s.log_(L,[(((i%5)-2)*1.25+.6*(i//5)+.2,y-1.2*(i//5)-.2*(i%2)) for i in range(len(L))],f=f,q=q,h=PI*2)
    def h2(s,t,T,W,H):m=s.m('k2');return s.km_(t,W,H,[(0,((.9,.9,.95),(.3,-1.9,1.20),46,-.05))],{'head':(0,.10,.04*m),'hL':dict(p=(-.25,.06,.72),hand='fist'),'hR':dict(p=(.25,.06,.72),hand='fist')},face('gussa',eyes='dot',**talk(m)),s.tn(t,lambda i:khada(t,i),face('dara')))
    def h3(s,t,T,W,H):
        w=at('k3')-s.t0;return s.km_(t,W,H,[(0,((-.1,.7,1.15),(.3,-1.9,1.20),44,.04))],saans(E3(t/.9),t),face('hairan',eyes='half' if t>w-.3 else 'closed',mouth='o',k=.5+.4*E3((t-w)/.3)),s.tn(t,lambda i:khada(t,i),face('dara')))
    def i1(s,t,T,W,H):return s.km_(t,W,H,[(0,((.5,1.6,1.8),(.4,-3.6,.95),58,.03))],{**saans(1,t)},face('hairan',eyes='half',mouth='o',k=.8),s.tn(t,lambda i:girna((t-.15-.03*i)/.22,t,i),face('dara')),[s.gard((.4,-5.2,0),t-.35,10,2.6,.22)])
    def i2(s,t,T,W,H):return s.sq(t,W,H,[(0,((2.6,-2.9,.75),(.2,-5.4,.45),56,-.05))],s.tn(t,lambda i:jhuk(t,i),face('dara')),fw=False,bn=False,bk=False,free=True)
    def i3(s,t,T,W,H):m=s.m('b3');return s.bg(t,W,H,[(0,((-1.5,-2.2,1.35),(-1.8,.9,1.36),42,-.03))],{'head':(-.25,-.03,.05*m),'hL':dict(p=(-.40,.30,1.00+.02*S_(t*18)),hand='point',dir=(-.7,.8,.0),z='top')},face('dara',look=(.5,.1),**talk(m,'wavy')))
    def i4(s,t,T,W,H):return s.km_(t,W,H,[(0,((.2,.1,1.2),(.3,-1.9,1.24),40,-.03))],saans(1,t),face('hairan',eyes='half',mouth='o',k=1.))
    def j1(s,t,T,W,H):return s.sq(t,W,H,[(0,((.5,-2.0,.95),(-.05,-5.4,.50),46,.03))],[('barberP',{**jhuk(t)},face('rona'),(0,-5.4),PI*2),('c0P',jhuk(t,1),face('dara'),(-1.1,-5.9),PI*2),('c5P',jhuk(t,2),face('dara'),(1.15,-5.9),PI*2)],fw=False,bn=False,bk=False,free=True)
    def j2(s,t,T,W,H):
        T_=s.T;return s.sq(t,W,H,[(0,((-.3,-3.1,1.1),(0,-5.4,.85),44,-.03))],[('mayorP',{**khada(t),'hip':(0,0,-.30),'fL':dict(p=(-.15,.12,0)),'fR':dict(p=(.15,.02,0)),'head':(.0,-.12,.06*S_(t*4)),'hL':dict(p=(-.15,.36,.72),hand='hold',dir=(.4,.3,.6),z='top'),'hR':dict(p=(.15,.36,.72),hand='hold',dir=(-.4,.3,.6),z='top')},face('dukhi',eyes='cry',mouth='wavy'),(0,-5.4),PI*2)],[s.hat3().at((0,-4.98,.68))],fw=False,bn=False,bk=False)
    def hat3(s):
        if not hasattr(s,'_h3'):T=Thing();T.lathe(0,0,0,[(.30,0),(.31,.02),(.19,.035),(.17,.20),(.13,.24),(0,.22)],'#6b3fa0',n=30);T.lathe(0,0,.035,[(.192,0),(.186,.05)],'#ffcf3a',n=30);s._h3=roshan(T,.3)
        return s._h3
    def j3(s,t,T,W,H):u=E3((t-.6)/.35);return s.bg(t,W,H,[(0,((-.6,-3.6,1.25),(-1.8,1.1,1.25),50,.04))],{**(khada(t)),'lean':-.14*u,'head':(-.2,.02,0),'hL':dict(p=(-.34,.26,1.05),hand='stop',dir=(-.3,.4,1)),'hR':dict(p=(.34,.26,1.05),hand='stop',dir=(.3,.4,1)),'fL':dict(p=(-.12,-.24*S_(PI*u) if u<1 else 0,.05*S_(PI*u)))},face('dara',look=(.4,.1)),p=(s.BG[0]-.05*u,s.BG[1]+.55*u))
    def j4(s,t,T,W,H):return s.km_(t,W,H,[(0,((.6,.5,1.15),(.3,-1.9,1.24),40,.04))],{**saans(1,t),'head':(.1,.14,0)},face('khush',eyes='dot',look=(.5,.2),mouth='smirk'))
    def j5(s,t,T,W,H):
        w=wt('k5','choo')-s.t0;return s.km_(t,W,H,[(0,((.0,.6,1.15),(.3,-1.9,1.22),42,-.04))],ck(t,w,.35,.6),face('hairan',eyes='half',mouth='o',k=.9) if t<w else face('dard',mouth='o',k=.35) if t<w+.25 else face('hairan',eyes='wide',mouth='line'))
    def j6(s,t,T,W,H):
        u=E3(t/1.1);x=.9+.42*u;return s.gs(t,W,H,[(0,((1.0,-2.6,.42),(1.1,-.6,.14),46,.05))],[],[s.patta.at((x,-.6,.05+.16*S_(PI*u)),Rz(.6+1.2*u)@Ry(.7*S_(PI*u)),1.25)],pipe=False,free=True)
    def k1(s,t,T,W,H):m=s.m('b4');return s.bg(t,W,H,[(0,((-2.2,-2.7,1.2),(-1.8,1.2,1.30),48,.04))],{**khada(t),'lean':-.14+.10*abs(S_(t*9)),'head':(0,.10*abs(S_(t*9)),0),'hL':dict(p=(-.12,.26,.76),hand='flat',dir=(.8,.2,.1),z='top'),'hR':dict(p=(-.0,.30,.70),hand='flat',dir=(-.8,.2,.1),z='top')},face('hasna',**talk(m,'open')))
    def l1(s,t,T,W,H):return s.sq(t,W,H,[(0,((.2,-2.6,1.3),(.4,-5.6,.95),58,-.03))],s.tn(t,lambda i:{**khada(t,i),**({} if i%3 else {'hip':(0,0,-.10)})},lambda i:face('hairan',mouth='o',k=.5,look=(0,.1))),fw=False,bn=False,bk=False)
    def l2(s,t,T,W,H):return s.km_(t,W,H,[(0,((-.5,2.6,2.6),(.3,-1.9,.75),46,.03))],{'head':(0,-.05,0)},face('dukhi',eyes='dot',look=(0,-.2),mouth='wavy'))
    def l3(s,t,T,W,H):
        u=E3(t/1.5);tp=np.array([1.5,-.2,1.9])*(1-u)+np.array([.4,-.55,1.25])*u;im=s.gs(t,W,H,[(0,((2.9,-4.1,1.15),(.35,-.6,1.35),56,.05))],[('k15',{**khada(t),'lean':-.10*u,'head':(0,.05,0)},face('dara'),s.KP,PI*2+.35)],tip=tuple(tp),d=(0,-1,-.02));return s.hawa(im,tp,t,.9,900)
    def l4(s,t,T,W,H):j=.05*S_(t*34);return s.gs(t,W,H,[(0,((.9,-4.0,.55),(.3,-1.9,.42),40,-.04))],[('k15',{**khada(t),'hip':(0,0,-.05),'fL':dict(p=(-.10,0,0),pole=(-.10+j*6,1,.1)),'fR':dict(p=(.10,0,0),pole=(.10+j*6,1,.1))},face('dara'),s.KP,PI+.2)],pipe=False,free=True)
    def l5(s,t,T,W,H):return s.km_(t,W,H,[(0,((.15,-.2,1.15),(.3,-1.9,1.22),40,.03))],{'headoff':(.004*S_(t*50),0,0),'head':(0,.02,0)},face('dara',eyes='dot',look=(0,-.1),mouth='line'))
    # ------------------------------------------------------------- nobody goes home
    def m1(s,t,T,W,H):u=E3((t-.35)/.3);y=-3.1+.9*u;return s.sq(t,W,H,[(0,((.2,-.9,.36),(-.1,-2.6,.20),46,.03))],[('barberP',{**khada(t),'fR':dict(p=(.10,.0,.16*S_(PI*u)))},face('dara'),(-.45,y),PI*2),('k15',khada(t),face('normal'),s.KP,PI*2)],fw=False,bn=False,bk=False,free=True)
    ROW=[('barberP',-.55),('goalP',1.25),('dentP',-1.40),('mayorP',2.15),('c0P',-2.25),('c5P',3.0),('mia',-.95)]
    def row(s,t,n,q=None,f=None,y=-1.9):
        o=[]
        for i,(a,x) in enumerate(s.ROW[:n]):o.append((a,({**khada(t,i),**q[a]} if q and a in q else dar(t+i)),(f or {}).get(a,face('dara',mouth='line')),(x,y-(.5 if a=='mia' else 0)-.12*(i%2)),PI*2))
        return o
    def m2(s,t,T,W,H):return s.km_(t,W,H,[(0,((.1,.7,1.2),(-.10,-1.9,1.25),46,-.03))],{'head':(.35,.02,0)},face('hairan',eyes='wide',look=(.5,0),mouth='o',k=.4),s.row(t,1,{'barberP':{}},{'barberP':face('dara')}))
    def m3(s,t,T,W,H):m=s.m('s1');return s.km_(t,W,H,[(0,((-.7,.3,1.35),(-.50,-1.9,1.34),40,.04))],{'head':(.35,.02,0)},face('hairan',eyes='dot',look=(.5,0),mouth='o',k=.3),s.row(t,1,{'barberP':{**khada(t),'headoff':(.006*S_(t*50),0,0),'hR':dict(p=(.20,.34,1.02+.008*S_(t*45)),hand='hold',dir=(.1,.4,1),z='top',over=kainchi(.5+.3*S_(t*8)))}},{'barberP':face('dara',**talk(m,'line'))}))
    def stp(s,t,W,H,n,x,keys,q=None,f=None):
        u=E3((t-.05)/.35);R=s.row(t,n,q,f);a=R[-1];R[-1]=(*a[:3],(a[3][0],a[3][1]-1.1*(1-u)),a[4]);return s.km_(t,W,H,keys,{'head':(-.3 if x>0 else .3,.02,0)},face('hairan',eyes='wide',look=(-.4 if x>0 else .4,0),mouth='o',k=.4),R)
    def n1_(s,t,T,W,H):return s.stp(t,W,H,2,1,[(0,((1.0,1.0,1.25),(.85,-1.9,1.28),46,-.04))],{'goalP':kamar(t)},{'goalP':face('gussa',eyes='dot',mouth='line')})
    def n2_(s,t,T,W,H):return s.stp(t,W,H,3,-1,[(0,((-1.1,1.1,1.25),(-.85,-1.9,1.20),48,.04))],{'goalP':kamar(t),'dentP':khada(t)},{'dentP':face('gussa',eyes='dot',mouth='line')})
    FQ=dict(goalP=1,mayorP=1,c5P=1)
    def n3_(s,t,T,W,H):return s.km_(t,W,H,[(0,((.4,3.2,1.6),(.35,-1.9,1.1),58,.03))],{'head':(.3*S_(t*2),.04,0)},face('chamak',eyes='dot',mouth='o',k=.4),s.row(t,7,{k:khada(t) for k in('goalP','mayorP','dentP','c5P','mia','c0P')},{k:face('gussa',eyes='dot',mouth='line') for k in('goalP','mayorP','dentP','c5P','mia','c0P')})+s.tn(t,lambda i:khada(t,i),face('gussa',eyes='dot',mouth='line'),('c2P','c1P','c8P','c4P','bakerP') if False else ('c2P','c1P','c8P','c4P','c6P'),-3.6))
    def n4_(s,t,T,W,H):return s.km_(t,W,H,[(0,((.1,.5,1.15),(.3,-1.9,1.22),44,-.03))],{'head':(0,.05,0)},face('khush',eyes='cry' if t>.6 else 'dot',mouth='smile'),s.row(t,2,{'goalP':khada(t),'barberP':khada(t)},{'goalP':face('khush',mouth='smile'),'barberP':face('khush',mouth='smile')}))
    def o1(s,t,T,W,H):m=s.m('y2');return s.sq(t,W,H,[(0,((.3,-.2,1.1),(0,-2.9,1.25),46,.05))],[('mayorP',{**khada(t),'lean':.10,'head':(0,.10,.05*m),'hR':dict(p=(.26,.16,1.46),hand='fist',dir=(.1,0,1),z='top')},face('gussa',eyes='dot',**talk(m,'shout')),(0,-2.9),PI*2)]+s.log_(('c5P','c0P','c2P','c1P'),[(-1.2,-3.9),(1.2,-3.9),(2.2,-4.4),(-2.2,-4.4)],f=face('gussa',eyes='dot',mouth='line'),h=PI*2),fw=False,bn=False,bk=False)
    def p1(s,t,T,W,H):
        w=wt('n13','every')-s.t0 if False else 1.2;return s.sq(t,W,H,[(0,((-.3,-4.6,1.6),(0,.3,.95),56,.03))],s.log_(('c0H','mayorH','barberH','goalH','c2H','c5H','dentH'),[((i-3)*1.05,.3+.35*(i%2)) for i in range(7)],f=face('dara',mouth='grit'),q=lambda i:girna(((t+.1*i*0)%1.0-.45)/.22,t,i)),fw=False,bn=False,L=look('subah',mul=(1.06,.98,.80)))
    def p2(s,t,T,W,H):return s.sq(t,W,H,[(0,((.2,-3.4,1.2),(0,0,1.15),50,-.03))],s.log_(('mayorH','barberH','goalH'),[(-1.0,.2),(0,0),(1.05,.2)],f=face('thaka',mouth='flat',sweat=1),q=lambda i:{**khada(t,i),'lean':.12}),fw=False,bn=False,L=look('subah',mul=(1.06,.98,.80)))
    def p3(s,t,T,W,H):
        w=wt('n13','bites')-s.t0;u=inn((t-w+.25)/.3,2);tp=np.array([1.2,-.6,2.6])*(1-u)+np.array([.2,-2.6,.95])*u;v=lambda i:min(1,max(0,(t-w+.45-.02*i)/.22));L=('c0P','c5P','goalP','c2P','barberP','c1P');im=s.gs(t,W,H,[(0,((4.0,-6.4,1.3),(.2,-1.6,1.3),58,.05))],[(n,bhaag(t*3+i) if v(i)>0 else khada(t,i),face('dara',mouth='shout',k=.6),(((i%3)-1)*.8+(4.4*v(i)**1.6)*(-1 if i%2 else 1),-2.6-.6*(i//3)),(PI*.5 if i%2 else PI*1.5) if v(i)>0 else PI*2) for i,n in enumerate(L) if v(i)<.97],[s.gard((.2,-2.6,0),t-w-.05,9,1.2,.25)],tip=tuple(tp),d=(-.05,-1,-.5-.4*u),shake_=.10 if t>w+.04 else 0);return s.hawa(im,tp,t,.8,900)
    def p4(s,t,T,W,H):
        O=[(-3.3,-.6),(3.4,-.5),(-4.6,.4),(4.7,.5),(-2.4,-4.6),(2.6,-4.7)];return s.gs(t,W,H,[(0,((.2,-8.2,1.9),(.2,1.2,1.7),62,-.03))],[(n,jhuk(t,i),face('ghamand',eyes='dot',mouth='smirk') if i>3 else face('dara'),(x,y),PI) for i,(n,(x,y)) in enumerate(zip(('c0P','c5P','goalP','c2P'),O))],[s.dbb.at((x,y-.62,0),k=1.1) for x,y in O[:4]],tip=(.2+1.2*S_(t*3),-2.2,1.35),d=(.3*S_(t*3),-1,-.1))
    def p5(s,t,T,W,H):
        w=wt('n13','telescope')-s.t0;return s.go(t,W,H,'sadak','din',[(0,((.9,-3.7,1.45),(-.15,.0,1.12),50,.04))],[('dentP',{**khada(t),'lean':.12,'head':(0,-.02,0),'hL':dict(p=(-.36,.20,1.20+.08*S_(t*10)),hand='point',dir=(-.8,.4,.4),z='top')} if S_(t*3)>-.2 else {**khada(t),'lean':.12,'hL':dict(p=(-.30,.42,1.15),hand='point',dir=(.3,1,.2),z='top')},face('gussa',eyes='squeeze',mouth='shout',k=.3+.5*abs(S_(t*9))),(-.75,.0),PI*1.5)],[s.tl_.at((-.10,.0,0),Rz(PI/2))])
    # ------------------------------------------------------------- the goalkeeper
    GO=(-2.6,-1.6)
    def q1(s,t,T,W,H):return s.gs(t,W,H,[(0,((-2.2,-4.8,1.1),(-2.5,-1.6,1.15),46,-.04))],[('goalP',{**khada(t),'lean':.18,'hip':(.05*S_(t*5),0,-.10),'hL':dict(p=(-.36,.28,.92),hand='open',dir=(-.4,.4,.6)),'hR':dict(p=(.36,.28,.92),hand='open',dir=(.4,.4,.6)),'fL':dict(p=(-.22,0,0)),'fR':dict(p=(.22,0,0))},face('gussa',eyes='dot',mouth='line'),s.GO,PI-.1)])
    def pak(s,t,W,H,th,w,cam,k=1.,z=1.95,P0=(1.2,.2,2.2),lift=0.,f=None,ex=(),A=()):
        """something flies out of the pipe and the goalkeeper catches it"""
        u=min(max((t-w+.55)/.55,0),1);G_=np.array([s.GO[0],s.GO[1]-.02,z]);P0=np.array(P0,float);p=P0*(1-u)+G_*u+[0,0,1.0*S_(PI*u)];j=.06*math.exp(-6*max(t-w,0))*S_((t-w)*30)*(u>=1);pr=[] if u<=0 else [th.at(p+[0,0,j],Rz(3*(1-u))@Ry(2.2*(1-u)),k)];q={**khada(t),'lean':.10 if u<1 else -.10,'hip':(0,0,-.08),'hL':dict(p=(-.40,.08,1.36 if u>.6 else 1.15),hand='flat',dir=(-.1,.1,1)),'hR':dict(p=(.40,.08,1.36 if u>.6 else 1.15),hand='flat',dir=(.1,.1,1)),'fL':dict(p=(-.22,0,0)),'fR':dict(p=(.22,0,0))};return s.gs(t,W,H,cam,[('goalP',q,f or (face('hasna') if u>=1 else face('gussa',eyes='wide',mouth='o')),s.GO,PI-.05)]+list(A),pr+list(ex),tip=(1.4,.1,2.1),d=(-.8,-.6,.2))
    def q2(s,t,T,W,H):return s.pak(t,W,H,s.bn,wt('n14','bench')-s.t0+.05,[(0,((-1.6,-6.6,1.3),(-1.9,-1.4,1.55),56,.04))],.85,1.66)
    def q3(s,t,T,W,H):return s.pak(t,W,H,s.fw,wt('n14','fountain')-s.t0+.05,[(0,((-3.2,-6.8,1.1),(-2.0,-1.4,1.60),56,-.04))],.60,1.66)
    def q4(s,t,T,W,H):
        w=wt('n14','baker')-s.t0+.08;u=min(max((t-w+.55)/.55,0),1);p=np.array([1.2,.2,2.0])*(1-u)+np.array([s.GO[0],s.GO[1]+.02,1.46])*u+[0,0,1.0*S_(PI*u)];bq={**baitha(t,.32),'air':1,'fL':dict(p=(-.12,.42,.30)),'fR':dict(p=(.12,.42,.24)),'hR':dict(p=(.40,.14,1.24+.05*S_(t*13)),hand='open',dir=(.1+.35*S_(t*13),0,1))};return s.gs(t,W,H,[(0,((-2.2,-7.2,1.4),(-2.1,-1.5,1.75),56,.04))],[('goalP',{**khada(t),'lean':-.08,'hL':dict(p=(-.40,.08,1.36),hand='flat',dir=(-.1,.1,1)),'hR':dict(p=(.40,.08,1.36),hand='flat',dir=(.1,.1,1)),'fL':dict(p=(-.22,0,0)),'fR':dict(p=(.22,0,0))},face('hasna') if u>=1 else face('gussa',eyes='wide',mouth='o'),s.GO,PI-.05)]+([('baker',{**bq,'roll':3*(1-u)},face('khush',eyes='wide',mouth='grin'),tuple(p),PI-.25)] if u>0 else []),tip=(1.4,.1,2.1),d=(-.8,-.6,.2),free=True)
    def r1(s,t,T,W,H):m=s.m('b5');return s.bg(t,W,H,[(0,((-1.5,-2.5,1.3),(-1.8,1.2,1.32),46,.05))],{**khada(t),'hip':(0,0,.05*abs(S_(t*12))),'head':(0,.03,.06*S_(t*12)),'hL':dict(p=(-.32,.12,1.25+.08*S_(t*12)),hand='fist',dir=(0,0,1)),'hR':dict(p=(.32,.12,1.25-.08*S_(t*12)),hand='fist',dir=(0,0,1))},face('gusse_me_chillana',**talk(m,'grit')))
    HP=(3.3,-2.6)
    def r2(s,t,T,W,H):m=s.m('m2');return s.sq(t,W,H,[(0,((3.0,-5.6,1.2),(2.5,-2.6,1.10),46,-.04))],[('mia',{**khada(t),'lean':.10,'head':(-.35,.04,.06*m),'hL':dict(p=(-.13,.34,1.10),hand='flat',dir=(.7,.6,.6),z='top'),'hR':dict(p=(.05,.34,1.14),hand='flat',dir=(-.5,.6,.6),z='top')} if False else {**bol(t,1.2),'head':(-.35,.04,.06*m)},face('gussa',eyes='dot',look=(.4,0),**talk(m,'shout')),(2.0,-2.6),PI-.3),('k15',{**khada(t),'head':(.35,0,0)},face('hairan',look=(-.5,0),mouth='o',k=.3),(3.1,-2.5),PI+.3)],fw=False,bn=False,bk=False)
    def sch(s,t,W,H,q,f,keys,ex=()):return s.sq(t,W,H,keys,[('k15',{**khada(t),**q},f,(3.1,-2.5),PI)],ex,fw=False,bn=False,bk=False)
    def r3(s,t,T,W,H):return s.sch(t,W,H,soch(t),face('soch'),[(0,((3.3,-5.0,1.2),(3.1,-2.5,1.14),42,.03))])
    def r4(s,t,T,W,H):
        a,b,c_=wt('n15','football')-s.t0,wt('n15','spelling')-s.t0,wt('n15','jokes')-s.t0;im=s.sch(t,W,H,{**soch(t),'head':(.12+.10*S_(t*14)*(t%1<.4),-.05,.05)},face('soch',look=(-.5,-.6),mouth='flat'),[(0,((2.9,-4.9,1.2),(3.1,-2.5,1.16),42,-.03))]);x=None
        for q,w in(('FOOTBALL',a),('SPELLING',b),('JOKES',c_)):
            if t>w-.05:x=(q,w)
        if x:
            im=neem(im,x[0],1450,240,480,t-x[1]+.05,bg=(150,140,170));u=min(max((t-x[1]-.20)/.18,0),1)
            if u>0:
                H_,W0=im.shape[:2];f=W0/1920;cv2.line(im,(int(1215*f),int(300*f)),(int((1215+470*u)*f),int((300-120*u)*f)),(214,40,60),max(2,int(16*f)),cv2.LINE_AA)
        return im
    def r5(s,t,T,W,H):u=E3((t-.35)/.15);return s.sch(t,W,H,{'head':(0,.05*u,0),'hR':dict(p=(.16,.30,1.12),hand='point',dir=(-.05,.1,1),z='top')} if u>.5 else soch(t),face('hairan',eyes='wide',mouth='o',k=.6) if u>.5 else face('soch'),[(0,((3.25,-4.6,1.2),(3.1,-2.5,1.2),40,.03))])
    def r6(s,t,T,W,H):m=s.m('k6');return s.sch(t,W,H,{'head':(0,-.03,.04)},face('ghamand',eyes='dot',**talk(m,'smirk')),[(0,((3.0,-4.3,1.2),(3.1,-2.5,1.2),38,-.03))])
    # ------------------------------------------------------------- hiding
    def s1(s,t,T,W,H):
        w=wt('n16','gone')-s.t0;u=E3((t-.15)/.35);return s.bg(t,W,H,[(0,((-.6,-4.6,1.35),(-1.3,.8,1.20),52,.03))],{**khada(t),'head':(0,0,0),'hL':dict(p=(-.32,.24,.95),hand='open',dir=(-.4,.4,.6)),'hR':dict(p=(.32,.24,.95),hand='open',dir=(.4,.4,.6))},face('hairan',mouth='o'),h=PI*2*(1-u)+PI*u)
    def s2(s,t,T,W,H):
        a,b,c_=[wt('n16',q)-s.t0 for q in('left','right','everywhere')];y=(.9 if t<b-.2 else -.9 if t<c_-.2 else .9*S_(t*9));return s.bg(t,W,H,[(0,((-1.6,-2.7,1.3),(-1.85,.9,1.32),46,-.03))],{**khada(t),'head':(y,0,0),'hR':dict(p=(.12,.30,1.42),hand='flat',dir=(-1,.1,.1),z='top')},face('gussa',eyes='dot',look=(-y*.8,0),mouth='frown'))
    def s3(s,t,T,W,H):
        tp=np.array([.7,-1.3,1.15]);d=nz(np.array([.15,-1,-.12]));R=Rx(-.12)@Rz(-.0);f=s.foot();k=.06*S_(t*9);return s.gs(t,W,H,[(0,((1.6,-4.3,1.15),(.25,-.7,1.20),50,.04))],[s.bar(t,{'head':(.7,0,0),'hR':dict(p=(.12,.30,1.42),hand='flat',dir=(-1,.1,.1),z='top')},face('gussa',eyes='dot',look=(-.6,0),mouth='frown'),(-1.6,-.2),PI-.2)],[f.at(tp+[.16,-.10,-.52],Rz(.1)@Rx(k),1.25)],tip=tuple(tp),d=d)
    def pet_(s,t,W,H,keys,A,u=0.,z=0.,ex=(),bolt=True,**k):
        b=[s.bp.at((.9,.88-.12*z-.0,1.15),Rx(PI/2)@Rz(u),1.05)] if bolt else [];return s.go(t,W,H,'pet',GR(expo=1.45),keys,A,b+list(ex),**k)
    def t1(s,t,T,W,H):x=-2.4+.85*t;return s.pet_(t,W,H,[(0,((-.9,-2.9,1.35),(-1.0,1.0,1.15),56,.05))],[('k15',{**chal(t*1.1,.7),'hL':dict(p=(-.30,.30,.95),hand='open',dir=(-.3,.6,.5)),'hR':dict(p=(.30,.30,.95),hand='open',dir=(.3,.6,.5))},face('hairan',eyes='wide',look=(.4,-.2),mouth='o',k=.4),(x,.0),PI*1.5-.5)],shake_=.012)
    def t2(s,t,T,W,H):
        im=s.pet_(t,W,H,[(0,((.35,-1.7,1.35),(.88,.9,1.18),46,-.04))],[]);x,y=s.px((.9,.7,1.2));im=G(im,x,y,520,(1.,.82,.35),.45+.12*S_(t*4));return FX.sparkle(im,*s.px((1.0,.45,1.28)),130*abs(S_(t*3))+16,1.,t)
    def u1(s,t,T,W,H):
        m=s.m('g1');a=s.go(t,W,H,'ghar',look('sapna'),[(0,((1.05,-1.35,1.30),(1.05,.6,1.02),42,-.04))],[('nana',{**khada(t),'lean':.10,'head':(0,-.12,.03*m),'hL':dict(p=(-.13,.42,.74),hand='flat',dir=(.8,.4,.1),z='top'),'hR':dict(p=(.13,.42,.76),hand='hold',dir=(-.8,.4,.1),z='top')},face('khush',eyes='dot',look=(0,.3),**talk(m,'smile')),(1.05,1.0),PI)],[s.bp.at((1.05,.60,.66),k=1.0)]);H_,W0=a.shape[:2];yy,xx=np.mgrid[0:H_,0:W0];d=np.hypot((xx/W0-.5)*1.1,(yy/H_-.5));k=np.clip((d-.36)*3.2,0,1)[...,None];return (a*(1-k)+np.array([250,236,214])*k).astype(np.uint8)
    def tur(s,t,W,H,keys,u,z,kf,hd=(0,0,0),j=0.):
        b=np.array([.9,.42-.12*z,1.18]);a=.13;c1_,s1_=math.cos(u),math.sin(u);return s.pet_(t,W,H,keys,[('k15',{**khada(t),'lean':.10,'head':hd,'hL':dict(world=tuple(b+[a*c1_,0,a*s1_*.8]),hand='fist',dir=(.2,1,.2),z='top'),'hR':dict(world=tuple(b+[-a*c1_,0,-a*s1_*.8]),hand='fist',dir=(-.2,1,.2),z='top'),'hip':(j,0,-.03)},kf,(.32,.18),PI*1.5+.35)],u,z)
    def u2(s,t,T,W,H):
        w=wt('n18','stuck')-s.t0;j=.012*S_(t*42);return s.tur(t,W,H,[(0,((-.2,-2.3,1.35),(.55,.5,1.16),46,.04))],.10*S_(t*20) if t<w+.4 else 0,0,face('dard',mouth='grit') if t<w+.4 else face('hairan',eyes='dot',mouth='o',k=.4),hd=(.55,0,0),j=j)
    def u3(s,t,T,W,H):
        w=wt('n18','moves')-s.t0;u=0 if t<w-.05 else (t-w+.05)*3.6;return s.tur(t,W,H,[(0,((.2,-1.9,1.30),(.70,.5,1.18),42,-.04))],u,min(u/6,.9),face('dard',mouth='grit') if t<w else face('hasna'),hd=(.55,0,0),j=.012*S_(t*42)*(t<w))
    def u4(s,t,T,W,H):
        w=wt('n18','right')-s.t0;u=min(max((t-.10)/.55,0),1);tp=np.array([.7,-.6,1.45]);p=tp*(1-u)+np.array([.5,-2.6,0])*u;p[2]=1.0*(1-u*u);A=[s.bar(t,chaunk(max(t-.45,0)) if t>.45 else khada(t),face('hairan',mouth='o',k=.8,look=(.4,.4)),(-.55,-1.9),PI*1.5-.6)]
        if u>0:A.append(('k15',{**zameen(t),'hip':(0,0,-.52+(.12 if u<1 else 0)),'air':1 if u<1 else 0,'hL':dict(p=(-.36,.05,.80+.3*(1-u)),hand='open',dir=(-.4,0,1)),'hR':dict(p=(.36,.05,.80+.3*(1-u)),hand='open',dir=(.4,0,1))},face('hairan',mouth='shout',k=.7) if u<1 else face('hairan',mouth='o',k=.4),tuple(p),PI+.1))
        return s.gs(t,W,H,[(0,((1.4,-6.2,1.35),(.1,-1.9,1.15),52,.04))],A,[s.gard((.5,-2.6,0),t-.62,7,.8,.18)],tip=tuple(tp),d=(0,-1,-.45))
    def u5(s,t,T,W,H):
        w=wt('n18','nose')-s.t0;p=(.5,-2.6);im=s.gs(t,W,H,[(0,((.7,-5.0,1.0),(.5,-2.6,.95),42,-.04))],[('k15',{**zameen(t),'head':(0,.04+.10*E3((t-w)/.8),.03*S_(t*20)*(t>w)),'hR':dict(p=(.05,.30,.52),hand='point',dir=(-.1,.1,1),z='top') if t>w+.3 else dict(p=(.30,-.06,.10),hand='flat')},face('hairan',eyes='dot',mouth='o',k=.3) if t<w else face('hairan',eyes='half',mouth='o',k=.7),p,PI)],[],tip=(.7,-.2,1.9),d=(0,-1,-.2),free=False);return s.naak_lal(im,'k15',1.+.15*S_(t*14)*(t>w))
    def v1(s,t,T,W,H):
        w=wt('k7','achoo')-s.t0+.30;p=(.5,-2.6);b=t>w;a=math.exp(-3*max(t-w,0));im=s.gs(t,W,H,[(0,((.9,-5.3,1.05),(.5,-2.6,.95),46,.05)),(w-.10,((1.3,-6.0,.9),(.45,-2.3,1.10),52,-.05))],[('k15',{**zameen(t),'lean':-.25*E3(t/.8) if not b else .50*a,'head':(0,.24*E3(t/.8) if not b else -.25*a,0),'hL':dict(p=(-.36,.0,.45),hand='open',dir=(-.5,0,.6)),'hR':dict(p=(.36,.0,.45),hand='open',dir=(.5,0,.6))},face('hairan',eyes='half',mouth='o',k=1.) if not b else face('dard',mouth='shout',k=1.2),p,PI)],[],tip=(.7,-.2,1.9),d=(0,-1,-.2),shake_=.12 if b else 0);im=s.naak_lal(im,'k15');return FX.speedlines(im,960,560,.6*a,3,60,520) if b else im
    # ------------------------------------------------------------- it falls down
    def v2(s,t,T,W,H):
        w=wt('n19','falls')-s.t0;u=inn((t-w+.10)/.55,2);q=1-.86*u;P=s.gob(t=t,sq=q,tilt=.10*S_(PI*u)) if u<1 else [s.dh.at((0,5.6,0))];r=np.random.default_rng(2);D=tukde([((r.uniform(-3,3)*(1+u),5+r.uniform(-3,2),max(.05,7*r.random()*(1-u*u)+3*S_(PI*u)*r.random())),(.16,.16,.16),(i,t*6+i,0)) for i in range(26)],(GP,BR)) if u>0 else None;im=s.sq(t,W,H,[(0,((3.6,-8.2,1.1),(.1,4.2,3.3),66,.05))],[('k15',{**zameen(t),'lean':.15},face('dard',mouth='o'),(.9,-3.4),PI)],P+[D,s.gard((0,5.2,0),t-w-.25,22,5.5,1.5)],fw=False,bn=False,bk=False,shake_=.16 if t>w+.2 else 0);return im
    def dhr(s,t,W,H,keys,A,ex=(),**k):return s.sq(t,W,H,keys,A,[s.dh.at((0,5.6,0))]+list(ex),fw=False,bn=False,bk=False,**k)
    def v3(s,t,T,W,H):return s.dhr(t,W,H,[(0,((-2.4,-7.2,1.6),(0,4.4,1.8),60,-.03))],[('k15',{**zameen(t),'head':(0,.1,0)},face('hairan',eyes='wide',mouth='o',k=.3),(.5,-2.6),PI)],[s.gard((0,5.2,0),1.0+t*.7,22,5.5,1.6)]) if False else s.ph_(t,W,H)
    def ph_(s,t,W,H):return s.dhr(t,W,H,[(0,((.3,-6.4,1.2),(.3,3.6,1.6),56,-.03))],[('k15',{**zameen(t),'head':(0,.03,0)},face('hairan',eyes='wide',mouth='line'),(.5,-2.8),PI)],[s.gard((0,5.2,0),.7+t*.8,20,5.5,1.6)])
    def w1(s,t,T,W,H):
        w=wt('n20','machine')-s.t0;u=E3((t-w+.5)/.25);return s.dhr(t,W,H,[(0,((-.5,-6.2,1.5),(-.2,1.0,1.2),56,.03))],[s.bar(t,{'head':(0,0,0)},face('hairan',mouth='o'),(-1.3,-1.4),PI*2 if t>w-.6 else PI),('k15',{**zameen(t)},face('hairan',eyes='wide',mouth='line'),(.7,-2.4),PI)])
    def w2(s,t,T,W,H):u=E3((t-.25)/.3);return s.dhr(t,W,H,[(0,((-1.1,-4.8,1.25),(-1.0,-1.4,1.25),46,-.03))],[s.bar(t,{'head':(-.35*u,-.10*u,0)},face('dara',look=(.5*u,.3*u)),(-1.3,-1.4),PI*2-(PI)*u)])
    def w3(s,t,T,W,H):m=s.m('b6');return s.dhr(t,W,H,[(0,((-1.6,-3.9,1.35),(-1.28,-1.4,1.36),40,.03))],[s.bar(t,{**dar(t),'head':(-.05,-.03,.02*S_(t*40))},face('dara',**talk(m,'wavy')),(-1.3,-1.4),PI)])
    def w4(s,t,T,W,H):x=-1.3-4.2*max(0,t-.2);return s.dhr(t,W,H,[(0,((-1.6,-6.6,1.5),(-2.6,.6,1.1),58,.04))],([s.bar(t,{**bhaag(t*3.),'hL':dict(p=(-.36,.05,1.4),hand='open',dir=(-.3,0,1)),'hR':dict(p=(.36,.05,1.4),hand='open',dir=(.3,0,1))},face('dara',mouth='shout'),(x,-1.0),PI*.5+.35)] if x>-9 else [])+[('k15',{**zameen(t),'head':(.5,0,0),'hR':dict(p=(.17,.30,.45),hand='hold',dir=(0,.3,1),z='top',over=aiskareem())} if False else {**zameen(t),'head':(.5,0,0)},face('hairan',eyes='wide',look=(-.6,0),mouth='o',k=.3),(.7,-2.4),PI)],[s.gard((x+.8,-1.0,0),.25+.1*(t%.5),6,.7,.18)])
    # ------------------------------------------------------------- Nana tells them
    NP=(0,5.2,1.72)
    def x1(s,t,T,W,H):u=E3(t/1.4);p=(-.9*(1-u),4.4+.8*u,1.72*u);return s.dhr(t,W,H,[(0,((-.6,-3.8,1.7),(0,4.6,2.2),50,.03))],[('nana',{**chal(t*1.4 if u<1 else 0,.8 if u<1 else 0)},face('normal',eyes='dot',mouth='line'),p,PI)]+s.log_(('c0P','c5P','goalP','c2P'),[(-2.0,.2),(-1.0,-.3),(1.1,-.2),(2.1,.3)],f=face('normal'),h=PI*2,q=lambda i:khada(t,i)))
    def x2(s,t,T,W,H):
        z=1.42+.03*S_(t*3);p=s.NP;im=s.dhr(t,W,H,[(0,((.7,1.7,2.6),(.05,5.0,3.0),46,-.03))],[('nana',{**khada(t),'hR':dict(p=(.24,.16,z),hand='hold',dir=(-.1,0,1),z='top'),'hL':dict(p=(-.26,.04,.70),hand='fist')},face('dukhi',eyes='dot',look=(0,.2),mouth='line'),p,PI)],[s.bp.at(tuple(own(p,PI,.22,.16,z*.92-.02)),k=.80)]);return FX.sparkle(im,*s.px(own(p,PI,.25,.2,z*.92+.24)),130*abs(S_(t*3))+14,1.,t)
    def x3(s,t,T,W,H):m=s.m('g2');p=s.NP;return s.dhr(t,W,H,[(0,((-.3,2.6,2.85),(.02,5.1,2.94),42,.03))],[('nana',{**khada(t),'head':(0,-.05,.03*m),'hL':dict(p=(-.13,.34,.74),hand='flat',dir=(.8,.4,.1),z='top'),'hR':dict(p=(.13,.34,.74),hand='hold',dir=(-.8,.4,.1),z='top')},face('dukhi',eyes='cry' if t>.6 else 'dot',**talk(m,'wavy')),p,PI)],[s.bp.at((p[0],p[1]-.34,p[2]+.60),k=.85)])
    TR=('c0P','c5P','barberP','goalP','c2P','dentP','c4P','c1P','c8P','bakerP')
    def tw_(s,t,W,H,keys,A=(),f=None,q=None,L=None,ex=(),**k):
        """the town looks at the pile; seen from the pile"""
        N=L or s.TR;return s.sq(t,W,H,keys,list(A)+s.log_(N,[(((i%5)-2)*1.15+.5*(i//5),-1.6-1.0*(i//5)-.15*(i%2)) for i in range(len(N))],f=f or face('hairan',mouth='o',k=.3),q=q or (lambda i:khada(t,i)),h=PI*2),list(ex),fw=False,bn=False,bk=False,**k)
    def y1(s,t,T,W,H):return s.tw_(t,W,H,[(0,((.2,3.0,2.3),(.2,-2.2,1.05),56,-.02))],f=lambda i:face('hairan',eyes='wide',mouth='line' if i%2 else 'o',k=.2))
    MY=(0,-.4)
    def mk(s,t,W,H,keys,q,f,n=0,A=(),ex=(),op=True,rip=0.,**k):
        """the mayor with the open book in his hands"""
        p,h=s.MY,PI*2;b=own(p,h,0,.42,.78);R=Rz(h-PI)@Rx(.25);P=[s.ko.at(tuple(b),R,.72) if op is True else s.kb_.at(tuple(b+[0,0,.05]),Rz(h-PI),.6) if op is False else s.kb_.at((-.55*min(op*2.5,1),b[1]+.2,max(.07,b[2]-4.9*op*op)),Rz(.4)@Rx(-PI/2*min(op*3,1)),.6)];return s.sq(t,W,H,keys,[('mayorP',{**khada(t),'hL':dict(p=(-.28,.40,.80),hand='hold',dir=(.5,.4,.2)),'hR':dict(p=(.28,.40,.80),hand='hold',dir=(-.5,.4,.2)),**q},f,p,h)]+list(A)+s.log_(('c0P','c5P','goalP','barberP'),[(-1.3,-1.7),(1.35,-1.7),(-2.4,-2.2),(2.4,-2.2)],f=face('dukhi',eyes='dot',mouth='line'),h=h),P+list(ex),fw=False,bn=False,bk=False,**k)
    def kag(s,L):
        """paper sheets in the air"""
        T=Thing()
        for (x,y,z),a,b in L:
            R=Rz(a)@Rx(b);P=[tuple(np.array([x,y,z])+R@np.array(v)) for v in((-.13,-.17,0),(.13,-.17,0),(.13,.17,0),(-.13,.17,0))];T.quads(P,[(0,1,2,3)],'#fff6e0');nn_=R@np.array([0,0,-.006]);T.quads([tuple(np.array(v)+nn_) for v in P],[(3,2,1,0)],'#fff6e0')
        return roshan(T,.4).at() if L else None
    def y2(s,t,T,W,H):
        im=s.mk(t,W,H,[(0,((.4,2.5,1.35),(0,-.4,1.12),46,.03))],{'head':(0,-.14,0)},face('dukhi',eyes='dot',look=(0,.4),mouth='line'),op=False);return s.tex(im,s.tasveer('cv',kitab_card),own(s.MY,PI*2,0,.42,.83)+[0,.062,0],.30,.40,Rz(PI))
    def y3(s,t,T,W,H):
        a=wt('n23','rips',1)-s.t0;b=wt('n23','rips',2)-s.t0;L=[]
        for w,sg in((a,1),(b,-1)):
            v=t-w-.05
            if v>0:L.append(((sg*(.15+.55*v),.05+.2*v,1.05+.75*v-.7*v*v),v*3,.6+v*2))
        k=max(math.exp(-6*abs(t-a-.1)),math.exp(-6*abs(t-b-.1)));return s.mk(t,W,H,[(0,((-.45,2.3,1.35),(0,-.4,1.10),46,-.03))],{'head':(0,-.10,.05*k),'hR':dict(p=(.10+.30*k,.42,.90+.35*k),hand='fist',dir=(-.3,.4,.6),z='top')},face('gussa',eyes='dot',look=(0,.3),mouth='grit' if k>.3 else 'line'),ex=[s.kag(L)])
    def y4(s,t,T,W,H):
        r=np.random.default_rng(5);w=.35;v=max(t-w,0);L=[] if v<=0 else [((r.uniform(-1.6,1.6)*min(1,v*1.6)+.15*S_(v*3+i),.1+r.uniform(-.6,1.0)*min(1,v*1.6),1.0+(r.uniform(.6,1.7))*min(1,v*2)-.35*max(0,v-.5)+.05*S_(v*5+i)),v*2+i,.6*S_(v*4+i)) for i in range(34)];return s.mk(t,W,H,[(0,((.3,3.1,1.4),(0,-.5,1.35),52,.04))],{'head':(0,.10,0),'hL':dict(p=(-.40,.12,1.30),hand='open',dir=(-.4,.1,1)),'hR':dict(p=(.40,.12,1.30),hand='open',dir=(.4,.1,1))} if t>w else {},face('gussa',eyes='dot',mouth='shout',k=.6),ex=[s.kag(L)],op=True if t<w else v)
    # ------------------------------------------------------------- page nine
    KZ=(.55,-.3);YZ=(-.55,-.2)
    def zz(s,t,W,H,keys,mq,mf,kq,kf,cr=None,cq=None,**k):
        r=np.random.default_rng(3);pp=s.kag([((r.uniform(-2.6,2.6),r.uniform(-1.2,.6),.02+.01*i%.05),r.uniform(0,6),0.) for i in range(16)]);return s.dhr(t,W,H,keys,[('mayorP',{**khada(t),**mq},mf,s.YZ,PI*1.5-.75),('k15',{**khada(t+1),**kq},kf,s.KZ,PI*.5+.75)]+s.log_(('barberP','goalP','c0P','c5P','dentP','c2P'),[(-1.75,.9),(1.75,.9),(-1.0,1.4),(.05,1.7),(-2.8,1.3),(2.8,1.3)],f=cr or face('dukhi',eyes='dot',mouth='line'),q=cq or (lambda i:khada(t,i))),[pp],**k)
    def z1(s,t,T,W,H):m=s.m('y3');return s.zz(t,W,H,[(0,((-.2,-3.4,1.3),(-.38,-.2,1.16),44,.03))],{'lean':.12,'head':(0,-.12,.03*m),'hL':dict(p=(-.02,.30,.92),hand='flat',dir=(.12,.1,1),z='top'),'hR':dict(p=(.02,.30,.92),hand='flat',dir=(-.12,.1,1),z='top')},face('dukhi',eyes='dot',look=(.3,.2),**talk(m)),{},face('normal',eyes='dot',mouth='line'))
    def z2(s,t,T,W,H):m=s.m('k8');return s.zz(t,W,H,[(0,((.35,-2.7,1.25),(.50,-.3,1.18),40,-.03))],{},face('dukhi'),{**haath_baandh(t)},face('normal',eyes='dot',look=(-.4,0),**talk(m,'flat')))
    def z3(s,t,T,W,H):return s.zz(t,W,H,[(0,((0,-5.4,1.5),(0,.4,1.15),54,.03))],chaunk(t),face('hairan',mouth='o',k=1.),haath_baandh(t),face('normal',eyes='dot',look=(-.4,0),mouth='flat'),cr=face('hairan',eyes='wide',mouth='o',k=1.),cq=lambda i:chaunk(max(t-.04*i,0)))
    def z4(s,t,T,W,H):m=s.m('k9');return s.zz(t,W,H,[(0,((.4,-2.4,1.25),(.50,-.3,1.20),38,.03))],{},face('hairan'),{'head':(.05,.03,.08)},face('khush',eyes='dot',look=(-.4,0),**talk(m,'grin')))
    def z5(s,t,T,W,H):h=abs(S_(t*8));return s.zz(t,W,H,[(0,((-.2,-5.2,1.5),(0,.4,1.15),54,-.03))],{'lean':-.12+.16*h,'head':(0,.12*h,0),'hL':dict(p=(-.10,.28,.74),hand='flat',dir=(.8,.2,.1),z='top')},face('hasna'),{'lean':-.10+.14*h},face('hasna'),cr=face('hasna'),cq=lambda i:{**khada(t,i),'lean':-.12+.18*abs(S_(t*8+i)),'head':(0,.12*abs(S_(t*8+i)),0),'hL':dict(p=(-.10,.28,.74),hand='flat',dir=(.8,.2,.1),z='top')})
    def z6(s,t,T,W,H):return s.zz(t,W,H,[(0,((.1,-2.7,1.3),(.10,-.2,1.18),46,.03))],{'lean':.05},face('hasna'),{'head':(0,.08*abs(S_(t*8)),.05)},face('khush',eyes='happy',mouth='open',k=.8),cr=face('hasna'),cq=lambda i:{**khada(t,i),'lean':.10*abs(S_(t*8+i))})
    # ------------------------------------------------------------- found
    AL=(-1.25,2.55)
    def A1(s,t,T,W,H):return s.alk(t,W,H,[(0,((-1.0,-1.8,1.4),(-1.0,2.5,1.0),52,.03))],[('k15',{**chal(t*1.3 if t<1.3 else 0,.9 if t<1.3 else 0)},face('normal'),(.2-1.35*min(t/1.4,1),1.2+.85*min(t/1.4,1)),PI*2+.55)],foot=False,o=1.45,ol=1.3)
    def andar(s,t,W,H,f,q,gl=.28,cam=None):
        a=s.AL;im=s.go(t,W,H,'kaksha',GR(expo=.62,mul=(.55,.62,1.05)),cam or [(0,((a[0]+.20,a[1]-1.5,1.20),(a[0]+.0,a[1],1.12),46,.04))],[('k15',{**khada(t),**q},f,(a[0],a[1]-.02,.09),PI)],[s.al.at((*a,0))]);x,y=s.px((a[0]+.05,a[1]-.3,1.15));return G(im,x,y,900,(1.,.88,.60),gl)
    def A2(s,t,T,W,H):
        o=1.45*(1-E3((t-.2)/.7));return s.alk(t,W,H,[(0,((-.7,-.6,1.45),(-1.2,2.5,1.08),50,-.03))],[('k15',{**khada(t),'hR':dict(world=(-1.70+.3*(1-o/1.45),1.95,1.05),hand='hold',dir=(0,1,0))},face('normal',eyes='dot',look=(0,-.2),mouth='line'),(*s.AL,.09),PI)] if o>.06 else [],foot=o<.1,o=max(o,0),ol=o*.9)
    def A3(s,t,T,W,H):return s.andar(t,W,H,face('normal',eyes='dot',look=(.4*S_(t*2),0),mouth='line',blink=blink(t+.5)),{'head':(0,-.05,0)})
    def A4(s,t,T,W,H):
        w=.3;k=max(0,S_(t*11));return s.andar(t,W,H,face('hairan',eyes='wide',look=(.1,.1),mouth='o' if t>.6 else 'line',k=.3),{'head':(-.05,.02,0)},.28+.22*k,[(0,((s.AL[0]-.10,s.AL[1]-1.35,1.20),(s.AL[0]+.0,s.AL[1],1.16),42,-.03))])
    def A5(s,t,T,W,H):
        m=s.m('m3');o=E3(t/.25)*1.45;a=s.AL;return s.go(t,W,H,'kaksha','ghar_din',[(0,((a[0]+.10,a[1]+.10,1.30),(a[0]+.05,.6,1.02),66,.0))],[('mia',{**khada(t),'lean':.10,'head':(.0,.02,.05*m),'hR':dict(p=(.38,.24,1.05),hand='flat',dir=(.7,.4,.3))},face('khush',eyes='dot',look=(0,-.1),**talk(m,'smile')),(a[0]+.02,1.30),PI*2)]+s.log_(('mayor','barber','goal','dent','c0','c5','nana','c2'),[(-2.35,.95),(-.15,.95),(.65,.55),(-3.05,.45),(-1.95,.15),(-.65,.10),(-1.30,.35),(.05,-.1)],f=face('khush',eyes='happy',mouth='smile'),h=PI*2),[],hide=lambda c_,col:(c_[:,1]<2.2)&(c_[:,1]>-3.)&(c_[:,2]>.03)&(c_[:,2]<1.3)&(np.abs(c_[:,0])<4.2),free=True)
    def A6(s,t,T,W,H):a=s.AL;return s.alk(t,W,H,[(0,((a[0]+.05,.55,1.32),(a[0],a[1],1.22),42,.03))],[('k15',{**khada(t),'head':(0,.03,.03),'hL':dict(p=(-.13,.28,1.0),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.13,.28,1.0),hand='fist',dir=(-.3,.2,1),z='top')},face('khush',eyes='cry' if t>.8 else 'dot',mouth='smile'),(*a,.09),PI)],foot=False,o=1.5,ol=1.5)
    # ------------------------------------------------------------- Nana and Miku
    def dn(s,t,W,H,keys,nq,nf,kq,kf):return s.sq(t,W,H,keys,[('nana',{**baitha(t,.40),**nq},nf,(-.36,1.55,.02),PI-.15),('k15',{**baitha(t+1,.40),**kq},kf,(.40,1.55,.02),PI+.15)],[s.bn.at((0,1.7,0))],bn=False,fw=False,L='shaam')
    def B1(s,t,T,W,H):m=s.m('k10');return s.dn(t,W,H,[(0,((.55,-.7,1.2),(.40,1.5,1.08),42,.03))],{'head':(-.2,0,0)},face('khush',eyes='dot',look=(.3,0)),{'head':(.35,.02,.05*m)},face('normal',eyes='dot',look=(-.5,0),**talk(m)))
    def B2(s,t,T,W,H):m=s.m('g3');return s.dn(t,W,H,[(0,((-.5,-.7,1.25),(-.40,1.5,1.08),42,-.03))],{'head':(-.05 if t<.8 else -.3,-.04,.03*m)},face('normal' if t<1. else 'khush',eyes='dot',look=(.3,.0),**talk(m)),{'head':(.3,0,0)},face('hairan',eyes='wide',look=(-.4,0),mouth='o',k=.3))
    def B3(s,t,T,W,H):m=s.m('g3');u=E3((t-.3)/.4);return s.dn(t,W,H,[(0,((.05,-1.3,1.3),(0,1.5,1.02),48,.03))],{'head':(-.35,-.02,.03*m),'hL':dict(p=(-.42,.10,1.10*u+.6*(1-u)),hand='flat',dir=(-1,.1,.0))},face('khush',eyes='happy' if m<.1 else 'dot',look=(.4,0),**talk(m,'smile')),{'head':(.25,-.03,-.12*u)},face('khush',eyes='closed' if u>.6 else 'dot',mouth='smile'))
    # ------------------------------------------------------------- spring
    def bahar(s):
        if not hasattr(s,'_bh'):
            T=Thing();r=np.random.default_rng(6)
            for i in range(110):
                a,b=(r.uniform(-7,7),r.uniform(5.6,8.4)) if i%2 else (r.choice([-1,1])*r.uniform(4.6,7.5),r.uniform(-1.5,5.5));c_=('#ff5a7a','#ffd23a','#b06ae0','#ff9f43','#ffffff')[i%5];h=r.uniform(.22,.40);T.tube([(a,b,0),(a,b,h)],.014,'#3f9e3a',4);[T.ball(a+math.cos(q)*.055,b+math.sin(q)*.055,h,.045,c_,sub=1) for q in np.arange(5)*1.257];T.ball(a,b,h+.02,.035,'#fff1a8',sub=1)
            s._bh=roshan(T,.2)
        return s._bh.at()
    def sp_(s,t,W,H,keys,A,ex=(),L='din',tw='new',**k):return s.sq(t,W,H,keys,A,[s.bahar()]+list(ex),tw=tw,L=L,**k)
    PT_=('c0','c1','mayor','c2','c5','barber','goal','c4','baker','dent','c6','c8')
    def F1(s,t,T,W,H):return s.sp_(t,W,H,[(0,((-4.4,-2.6,.62),(-5.4,2.6,1.0),60,.05))],[('c7',{**khushi(t*.7)},face('hasna'),(-5.0,.6),PI),('c2',{**khada(t),'hL':dict(p=(-.02,.36,.92),hand='hold',dir=(.1,.2,1),z='top')},face('khush',eyes='happy',mouth='smile'),(-6.2,1.2),PI)],[s.gls[0].at((-6.2,.86,.88),k=1.1)])
    def F2(s,t,T,W,H):return s.sp_(t,W,H,[(0,((.5,-3.2,.6),(.1,-.2,.42),50,-.04))],[('c9',{**khada(t),'hip':(0,0,-.22),'fL':dict(p=(-.14,.12,0)),'fR':dict(p=(.14,0,0)),'lean':.25,'hR':dict(p=(.16,.40,.52),hand='flat',dir=(0,1,-.1),z='top')},face('khush',eyes='happy',mouth='smile'),(.9,.0),PI*.5+.5)],[s.cts[i].at((x,y+.0,.05*abs(S_(t*5+i))),Rz(a),.8) for i,(x,y,a) in enumerate(((-1.0,.2,.3),(.25,-.45,.6),(-.35,-.3,-.2),(1.9,.3,-.3)))])
    def F3(s,t,T,W,H):return s.sp_(t,W,H,[(0,((-2.6,-6.2,.8),(.2,8.,5.2),74,.05))],s.log_(('c0','c5','c4'),[(-1.6,1.0),(1.9,1.2),(3.0,.8)],h=PI*2,q=lambda i:{**khada(t,i),'head':(0,.25,0)}))
    def F4(s,t,T,W,H):return s.sp_(t,W,H,[(0,((.2,-6.0,2.0),(0,1.0,1.25),60,-.03))],[('k15',{**khushi(t*.6)},face('hasna'),(0,-.4),PI),('mia',taali(t),face('khush',eyes='happy',mouth='open',k=.6),(1.05,-.2),PI),('nana',khada(t),face('khush',eyes='happy',mouth='smile'),(-1.05,-.2),PI)]+s.log_(s.PT_,[((i%6-2.5)*1.25+.3*(i//6),1.3+1.0*(i//6)) for i in range(12)],f=face('hasna'),q=lambda i:naach(t+i*.3) if i%3==0 else taali(t+i*.2)))
    def F5(s,t,T,W,H):return s.sp_(t,W,H,[(0,((-.4,-5.2,1.6),(0,.8,1.15),56,.03))],[('k15',naach(t),face('hasna'),(0,-.3),PI),('mia',naach(t+.5),face('hasna'),(1.05,-.1),PI)]+s.log_(('barber','goal','c2','mayor','c0','c5'),[(-1.25,.2),(2.2,.6),(-2.4,.8),(-.6,1.5),(.7,1.6),(3.3,1.2)],f=face('hasna'),q=lambda i:naach(t+i*.4)),L=NIGHT(expo=1.65))
    def G1(s,t,T,W,H):
        w=at('k11')+.36-s.t0;return s.sp_(t,W,H,[(0,((.4,-3.9,1.2),(0,-.3,1.1),46,-.03))],[('k15',ck(t,w,1.,.40),cf(t,w),(0,-.3),PI),('mia',{**khada(t),'head':(.35,0,0)},face('hairan',eyes='wide',look=(-.4,0),mouth='o') if t>w else face('khush'),(1.0,.2),PI)]+s.log_(('barber','c2','mayor'),[(-1.1,.6),(2.1,.9),(-2.2,1.0)],f=face('hairan',eyes='wide',mouth='o') if t>w else face('khush')),L=NIGHT(expo=1.65) if False else 'shaam')
    def G2(s,t,T,W,H):
        w=wt('n29','everybody')-s.t0;l=t>w-.1;return s.sp_(t,W,H,[(0,((-.3,-5.0,1.5),(0,.4,1.15),54,.03))],[('k15',{**khada(t),'head':(.0,.02,0)},face('hasna') if l else face('hairan',eyes='wide',mouth='line',look=(.4*S_(t*5),0)),(0,-.3),PI),('mia',{**khada(t),'lean':.10*abs(S_(t*8)) if l else 0},face('hasna') if l else face('hairan',mouth='o'),(1.0,.2),PI)]+s.log_(('barber','c2','mayor','goal','c5','c0'),[(-1.1,.6),(2.1,.9),(-2.2,1.0),(3.1,1.4),(-.1,1.4),(1.1,1.6)],f=face('hasna') if l else face('hairan',eyes='wide',mouth='o',k=.4),q=lambda i:{**khada(t,i),'lean':(-.10+.16*abs(S_(t*8+i)))*l}),L='shaam')
    def mt(s,a):return [s.minar.at(s.TWP,Ry(a)),s.taal.at(s.TWP,Ry(a))]
    def G3(s,t,T,W,H):
        w=wt('n29','creak')-s.t0;a=.035*bounce(max(t-w,0)*.8)+.010*S_(max(t-w,0)*9)*(t>w);return s.sp_(t,W,H,[(0,((-1.2,-4.6,1.4),(.1,13.,9.4),54,.04))],[],s.mt(a),L='shaam',tw=None)
    def mu(s,t,W,H,keys,hd,f,A=(),a=.035,**k):return s.sp_(t,W,H,keys,list(A)+s.log_(('mayor','barber','c0','goal','c2','dent','c5','baker'),[(-2.6,.4),(-1.55,.0),(-.55,.35),(.55,.05),(1.55,.4),(2.6,.05),(3.6,.5),(-3.7,.2)],f=f,q=lambda i:{**khada(t,i),'head':(hd(i) if callable(hd) else hd,0.05,0)}),s.mt(a),L='shaam',tw=None,**k)
    def E1(s,t,T,W,H):u=E3((t-.6)/.4);return s.sp_(t,W,H,[(0,((.1,-4.8,1.5),(.1,.4,1.2),56,.03))],s.log_(('mayor','barber','c0','goal','c2','dent','c5','baker'),[(-2.6,.4),(-1.55,.0),(-.55,.35),(.55,.05),(1.55,.4),(2.6,.05),(3.6,.5),(-3.7,.2)],f=face('hairan',mouth='o',k=.5),h=lambda i:PI*2-PI*E3((t-.55-.05*i)/.35)*(1),q=lambda i:khada(t,i)),s.mt(.035),L='shaam',tw=None)
    def E2(s,t,T,W,H):
        w=wt('n30','nana')-s.t0;u=E3((t-w+.45)/.3);return s.mu(t,W,H,[(0,((-.3,-4.3,1.4),(-.2,.3,1.2),52,-.03))],.0+.85*u,face('hairan',eyes='half',look=(-.8*u,0),mouth='flat') if u>.4 else face('normal',eyes='dot',mouth='line'),[('k15',{**khada(t),'head':(.85*u,0,0)},face('normal',eyes='dot',look=(-.6*u,0),mouth='smirk'),(.1,-1.0),PI),('mia',{**khada(t),'head':(.85*u,0,0)},face('normal',eyes='dot',look=(-.6*u,0),mouth='smirk'),(1.1,-.9),PI)])
    NE=(-1.2,-1.2)
    def E3_(s):pass
    def nk_(s,t,W,H,keys,q,f,ex=(),a=.04):return s.sp_(t,W,H,keys,[('nana',{**khada(t),**q},f,s.NE,PI),('k15',{**khada(t),'head':(.6,0,0)},face('normal',eyes='dot',look=(-.6,0),mouth='smirk'),(.25,-.5),PI)]+s.log_(('mayor','barber','goal'),[(-2.7,.1),(1.2,.2),(-.6,.5)],f=face('bore'),q=lambda i:{**khada(t,i),'head':((-.5,.5,.3)[i],0,0)}),s.mt(a)+list(ex),L='shaam',tw=None)
    def E3s(s,t,W,H):u=E3((t-.6)/.8);return s.nk_(t,W,H,[(0,((-1.0,-4.2,1.3),(-1.0,-1.1,1.12),46,.03))],{'head':(.0,-.06,0),'hR':dict(p=(.13,.22,.98-.34*u),hand='flat',dir=(-.2,.2,-1),z='top')},face('normal',eyes='dot',look=(.6*S_(t*3),0),mouth='line',sweat=1))
    def E4(s,t,T,W,H):
        w=wt('n30','big')-s.t0;u=E3((t-.25)/.45);p=s.NE;z=.66+.24*u;im=s.nk_(t,W,H,[(0,((-1.45,-3.5,1.2),(-1.22,-1.2,1.10),42,-.03))],{'head':(0,-.05,0),'hR':dict(p=(.16,.36,z),hand='hold',dir=(-.1,.2,1),z='top')},face('dara',mouth='wavy',look=(-.2,.4)),[s.bpn.at(tuple(own(p,PI,.15,.36,z*.92-.03)),k=.72)] if u>.25 else []);return FX.sparkle(im,*s.px(own(p,PI,.17,.42,z*.92+.2)),170*abs(S_(t*3.4))+20,1.,t) if u>.6 else im
    def E5(s,t,T,W,H):
        m=s.m('g4');p=s.NE;w=_L['g4'][1]-s.t0;a=.04+.05*max(0,t-w)**1.5;im=s.nk_(t,W,H,[(0,((-1.0,-5.0,1.0),(-.55,1.5,2.4),56,.05)) if False else (0,((-1.05,-4.0,1.1),(-.95,-1.1,1.18),46,.04)),(w+.15,((-.9,-6.8,.8),(-.2,8.,4.6),66,-.04))],{'head':(0,-.02,.05*m),'hR':dict(p=(.16,.36,.90),hand='hold',dir=(-.1,.2,1),z='top'),'hL':dict(p=(-.30,.24,.98),hand='open',dir=(-.4,.3,.8))},face('khush',eyes='wide',sweat=1,look=(0,-.1),**talk(m,'grin')),[s.bpn.at(tuple(own(p,PI,.15,.36,.80)),k=.72)],a=a);return im
def _e3(s,t,T,W,H):return s.E3s(t,W,H)
setattr(Kahani,'E3',_e3)

MUSIC=dict(raag='bilawal',sa=52,tempo=120,seed='town3',motif=[(0,.5),(2,.5),(4,.5),(7,.5),(4,1),(2,.5),(0,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.2,fade_out=.6)
def music(M):
    A=at;w=wt;M.bed('jung',0,A('b1')-.1,.55,.85);M.bed('masti',A('b1'),A('n2')-.2,.40,.55);M.bed('rahasya',A('n2'),A('n3')-.2,.35,.55);M.bed('jung',A('n3'),A('y1')-.2,.55,.75);M.bed('rahasya',A('y1'),A('n4')-.2,.35,.50);M.bed('pyaar',A('n4'),A('n5')-.2,.40,.65);M.bed('tanav',A('n5'),A('n6')-.1,.50,.80)
    M.bed('rahasya',A('n6'),A('n8')-.1,.40,.60);M.bed('masti',A('n8'),A('k5')-.2,.45,.65);M.bed('masti',A('b4'),A('n10')-.2,.35,.50);M.bed('tanav',A('n10'),A('n11')-.2,.45,.85);M.bed('pyaar',A('n11')+1.2,A('n12')-.1,.35,.50);M.bed('jeet',A('n12'),A('y2')-.1,.45,.85);M.hit(A('y2')-.05,.6);M.bed('jung',A('n13'),A('b5')-.1,.65,.95)
    M.bed('masti',A('n15'),A('n16')-.2,.40,.60);M.bed('rahasya',A('n16'),A('n17')-.2,.45,.65);M.bed('tanav',A('n17'),A('g1')-.1,.40,.60);M.motif('musicbox',A('g1')-.05,2,.6,48,A('n18')-.1,1);M.bed('jung',A('n18'),A('k7')-.1,.50,.90);M.hit(w('n19','falls')-.02,.9);M.bed('rahasya',A('n20'),A('b6')-.1,.25,.40);M.bed('jeet',A('n21'),A('n22')-.2,.50,.70)
    M.bed('udaas',A('n22'),A('n23')-.2,.40,.60);M.bed('udaas',A('n23'),w('n23','rips')-.1,.35,.50);M.bed('jeet',w('n23','rips'),A('y3')-.2,.45,.75);M.bed('rahasya',A('y3'),A('k9')-.1,.30,.40);M.bed('masti',A('n25')-.1,A('n26')-.2,.55,.75);M.bed('pyaar',A('n26'),A('m3')-.2,.35,.50);M.bed('jeet',A('m3'),A('k10')-.2,.45,.70);M.bed('pyaar',A('k10'),A('n28')-.2,.40,.65)
    M.bed('jeet',A('n28'),A('k11')-.2,.55,.85);M.bed('masti',w('n29','everybody'),w('n29','and')-.1,.45,.60);M.bed('rahasya',A('n30'),A('g4')-.2,.35,.60);M.hit(A('g4')-.05,.4);M.bed('masti',A('g4')+.5,END_-.4,.55,.75)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];steps=lambda t0,n,d,g=.24,s_='concrete':[A_(f'footstep_{s_}_00{i%3}',t0+d*i,g) for i in range(n)]
    A_.amb('generator-2',0,e('b1'),.13);A_('cinematic-drum-big',.05,.44);A_('sting-bold-short',w('n1','grubb')-.05,.26);A_('pop-1',w('n1','towns')-.05,.26);A_('bass-rumble-long',w('n1','and')-.1,.50);A_('car_horn-1',w('n1','gobbler')-.05,.40,0,.7)
    for q,o in(('bench',-.1),('fountain',-.1),('window',-.05)):A_('reverse-whoosh-short-strong',w('n1',q)+o-.45,.55);A_('impactMetal_heavy_00%d'%(len(q)%2),w('n1',q)+o+.40,.55);A_('zip-in-hard',w('n1',q)+o+.05,.34)
    A_('splash-1',w('n1','fountain')-.05,.34);A_('squish-2',w('n1','window')+.45,.40);A_('car_horn-1',a('b1')-.1,.22);A_('sting-playful-short',e('b1')-.1,.22)
    A_('swish-medium',w('n2','barber',1)-.35,.22);A_('swish-medium',w('n2','goalkeeper')-.35,.22);A_('whoosh-slow-soft',w('n2','up')-.1,.28);A_('gasp-1',a('n2'),.24);steps(a('n3')-.1,26,.12,.30,'grass');A_('scream-1',a('n3')+.4,.12);A_('sting-playful-short',w('n3','pajamas')-.05,.22);A_('sprinkle-1',w('n3','pepper')-.05,.40);A_('shimmer-short-sparkle',w('n3','flowers')-.05,.32);A_('cat-1',w('n3','cats')-.05,.50);A_('cat-2',w('n3','cats')+.45,.44)
    A_('breath-2',a('y1')-.1,.40);A_('swish-soft',a('k1')-.1,.18);A_('swish-soft',a('m1')-.1,.18);A_.amb('wind-1',a('n4'),e('n4'),.10);A_('creak1',w('n4','blue')-.05,.22);A_('heartbeat-1',w('n4','found')-.4,.30);steps(a('n5'),6,.36,.28,'grass');steps(w('n5','right'),4,.40,.34);A_.amb('generator-1',w('n5','right')-.1,a('n6'),.14);A_('bass-rumble-medium',w('n5',"it's")-.05,.50);A_('hiss-1',w('n5','headlights')-.1,.28)
    A_('laugh-2',a('b2')-.15,.30);A_('sting-minimal-short',e('k2')+.02,.26);A_('breath-1',a('n6')+.05,.56);A_('bass-sub-drop-short',a('k3')-.05,.36);[A_('impactSoft_medium_00%d'%(i%2),a('n7')+.10+.045*i,.40,(i%5-2)*.3) for i in range(11)];A_('ground_slam-1',a('n7')+.35,.40);A_('crickets-2',w('n7','without'),.26);A_('gasp-2',a('b3')-.1,.26);A_('heartbeat-2',a('k4')-.05,.40)
    A_('squish-1',w('n8','crying')-.05,.24);A_('slap-1',w('n8','hat')-.1,.14);A_('footstep_concrete_001',w('n8','step')-.05,.50);A_('sting-warm-short',w('n8',"it's")-.05,.26);A_('pop-1',w('k5','choo')-.02,.34,0,1.6);A_('leaves-2',a('n9')-.05,.44);A_('crickets-2',e('n9')-.3,.34);A_('laugh-1',a('b4')-.1,.34)
    A_('wind-3',w('n10','never')-.1,.20);A_('reverse-whoosh-long-soft',w('n10','and',2)-.05,.50);A_('chain-1',w('n10','pipe')-.05,.36);A_('heartbeat-1',w('n10','knees')-.05,.50);A_('heartbeat-1',w('n10','knees')+.9,.44);A_('footstep_concrete_000',w('n11','step')-.03,.70);A_('sting-warm-short',w('n11',"it's"),.24);A_('scissors-1',a('s1')+.3,.44);A_('scissors-2',w('s1','all')-.05,.44)
    for i,q in enumerate((1,2,3)):A_('footstep_concrete_00%d'%i,w('n12','then',q)+.05,.62);A_('impact-medium-soft',w('n12','then',q)+.05,.34)
    [A_('footstep_concrete_00%d'%(i%3),w('n12','all')+.07*i,.34,(i%5-2)*.3) for i in range(9)];A_('shimmer-medium-soft',w('n12','nobody',2)-.05,.30);A_('cinematic-drum-massive',a('y2')-.1,.56)
    [A_('impactSoft_medium_00%d'%(i%2),a('n13')+.45+1.0*(i//4)+.05*(i%4),.34) for i in range(8)];A_('roar-1',w('n13','bites')-.35,.40);A_('impactMetal_heavy_000',w('n13','bites')+.04,.72);A_('ground_slam-3',w('n13','bites')+.04,.50);steps(w('n13','bites')-.3,10,.07,.30);A_('crickets-2',w('n13','empty')-.05,.34);A_('sting-playful-short',w('n13','street',2)-.05,.24);A_('zip-in-soft',w('n13','telescope')-.05,.36)
    A_('cloth2',a('n14')+.2,.30)
    for q in('bench','fountain','baker'):A_('zip-out-hard',w('n14',q)-.45,.44);A_('impactSoft_heavy_00%d'%(len(q)%2),w('n14',q)+.06,.70);A_('applause-1',w('n14',q)+.15,.16)
    A_('impactPunch_heavy_000',a('b5')+.1,.36);A_('whoosh-fast-soft',a('m2')-.1,.24);A_('swish-soft',a('n15')-.1,.18);[A_('chop',w('n15',q)+.12,.50) for q in('football','spelling','jokes')];A_('ding-1',w('n15','know')-.35,.50);A_('sting-playful-short',a('k6')-.05,.26)
    A_('whoosh-fast-medium',a('n16')+.1,.40);A_('appear-poof',w('n16','gone')-.1,.40);[A_('swish-medium',w('n16',q)-.1,.28) for q in('left','right','everywhere')];A_('squish-2',w('n16','pipe')-.3,.30);A_('sting-playful-short',w('n16','pipe'),.26)
    A_.amb('generator-2',a('n17'),e('n18')-2.5,.20);A_('impactMetal_medium_000',a('n17')+.3,.40);A_('chain-2',w('n17','loud')-.05,.34);A_('impactMetal_medium_001',w('n17','iron'),.40);A_('shimmer-medium-sparkle',w('n17','bolt')-.2,.46);A_('shimmer-long-soft',a('g1')-.1,.26)
    A_('creak2',a('n18')+.1,.50);A_('impactMetal_light_000',w('n18','stuck')-.05,.44);A_('creak3',w('n18','again')-.2,.54);A_('wrench-1',w('n18','moves')-.05,.70);A_('impactMetal_heavy_001',w('n18','moves')+.6,.40);A_('zip-out-medium',w('n18','slide')-.1,.50);A_('impactSoft_heavy_000',w('n18','slide')+.55,.56);A_('sprinkle-1',w('n18','dust')-.05,.34);A_('squish-1',w('n18','nose')-.05,.30)
    A_('breath-3',a('k7')-.1,.50);A_('cinematic-slam-massive',w('k7','achoo')+.29,.70);A_('boom-hit-strong',w('k7','achoo')+.31,.50);f=w('n19','falls');A_('creak3',f-.40,.50);A_('explosionCrunch_001',f+.12,.62);A_('lowFrequency_explosion_001',f+.20,.60);A_('ground_slam-2',f+.35,.60);[A_('impactMetal_heavy_00%d'%(i%2),f+.25+.19*i,.42,(i%3-1)*.5) for i in range(7)];[A_('impactPlate_heavy_00%d'%(i%4),f+1.4+.30*i,.24,(i%3-1)*.4) for i in range(4)]
    A_('crow-1',a('n20')+.3,.30);A_('impactMetal_light_002',w('n20','machine')-.2,.26);A_('whoosh-fast-soft',w('n20','then')+.1,.26);A_('gasp-3',a('b6')-.12,.26);A_('zip-out-hard',a('n21')+.1,.40);steps(a('n21')+.1,16,.08,.34);A_('impactPlate_medium_000',a('n22')+.3,.28);A_('impactPlate_medium_001',a('n22')+.8,.28);A_('shimmer-medium-sparkle',w('n22','bolt')-.3,.44)
    A_('heartbeat-1',a('g2')-.1,.24);A_('wind-2',a('n23'),.20);A_('bookOpen',w('n23','book')-.05,.44);A_('paper-1',w('n23','rips',1)-.05,.70);A_('paper-2',w('n23','rips',2)-.05,.70);A_('paper-1',w('n23','rips',3)-.05,.70);[A_('page_turn-%d'%(1+i%2),w('n23','rips',3)+.1+.10*i,.36,(i%3-1)*.4) for i in range(9)];A_('bookPlace2',w('n23','rips',3)+.55,.40)
    A_('impact-deep-soft',a('k8')-.03,.44);A_('gasp-1',a('n24')-.1,.60);A_('gasp-2',a('n24')+.05,.50);A_('sting-playful-short',a('k9')-.1,.28);A_('laugh-1',a('n25')-.1,.44);A_('laugh-2',a('n25')+.5,.44);A_('applause-1',a('n25')+.3,.24)
    steps(a('n26')+.2,5,.28,.26,'wood');A_('doorClose_001',w('n26','close')+.45,.56);A_('breath-2',w('n26','wait')-.05,.26);[A_('footstep_wood_00%d'%(i%3),w('n26','hear')-.1+.09*i,.16+.018*i,(i%5-2)*.2) for i in range(20)];A_('doorOpen_001',a('m3')-.22,.56);A_('shimmer-long-bright',a('m3')-.05,.44);A_('shimmer-short-soft',w('n27','nicest')-.05,.26)
    A_.amb('crickets-1',a('k10')-.2,e('g3'),.06);A_('heartbeat-1',a('g3')+.2,.26);A_('cloth3',w('g3','every',2)+.1,.28);A_.amb('bird-2',a('n28')-.1,w('n28','and',3),.10);A_('shimmer-short-sparkle',w('n28','flowers')-.05,.30);A_('cat-2',w('n28','cats')-.05,.50);A_('impactBell_heavy_000',w('n28','tower')-.05,.50);A_('applause-1',w('n28','whole')-.05,.40);A_('firework-2',w('n28','and',3)-.05,.30);A_('firework-1',w('n28','and',3)+.7,.26)
    A_('impact-medium-firm',a('k11')+.35,.44);A_('crickets-2',a('n29')+.05,.40);A_('laugh-1',w('n29','laughs')-.15,.44);A_('laugh-2',w('n29','laughs')+.1,.34);A_('creak3',w('n29','creak')-.05,.75);A_('swish-medium',w('n30','around')-.35,.34);A_('swish-soft',w('n30','nana')-.4,.30);A_('cloth1',w('n30','pocket')-.15,.40);A_('shimmer-medium-bright',w('n30','shiny')-.05,.50);A_('ding-2',w('n30','bolt')-.05,.34);A_('creak2',e('g4')+.05,.60);A_('creak3',e('g4')+.6,.75);A_('creak1',e('g4')+1.2,.60)

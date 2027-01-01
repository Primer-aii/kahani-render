import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('town_shared','pizza_shared','watchman_shared')]
from tw import *
import script
at,wt,_L=setup_t(_D);LINES=script.lines(2);NAAM='town-2'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','the')),('a3',W_('n1',"you've")),('a4',W_('n1','every',2)),('a5',W_('n1','you',1)),('b1',at('n2',-.15)),('b2',W_('n2','because')),('b3',W_('n2','you')),
 ('c1',at('n3',-.15)),('c2',W_('n3','a',2)),('c3',W_('n3','a',3)),('c4',W_('n3','and',2)),('d1',at('m1',-.12)),('d2',W_('m1',"you're")),('e1',at('n4',-.12)),('e2',at('k1',-.12)),('e3',at('m2',-.12)),
 ('f1',at('n5',-.12)),('f2',W_('n5','so')),('f3',W_('n5',"it's")),('g1',at('n6',-.12)),('g2',W_('n6',"there's")),('g3',W_('n6','so')),('g4',W_('n6','rock')),('g5',W_('n6','the',1)),('g6',W_('n6','the',2)),('g7',W_('n6',"they're")),
 ('h1',at('m3',-.12)),('h2',at('n7',-.12)),('h3',W_('n7','you',2)),('h4',at('k2',-.12)),('i1',at('n8',-.12)),('i2',W_('n8','the',2)),('i3',W_('n8','and')),('i4',W_('n8',"it's")),
 ('j1',at('n9',-.12)),('j2',at('k3',-.12)),('j3',W_('k3','because')),('j4',at('n10',-.12)),('j5',W_('n10','and')),('j6',W_('n10','because')),('l1',at('m4',-.12)),('l2',at('n11',-.12)),('l3',W_('n11','four')),('l4',W_('n11','and')),
 ('m1_',at('n12',-.12)),('m2_',W_('n12','page',2)),('m3_',at('m5',-.12)),('m4_',at('k4',-.12)),('m5_',at('m6',-.12)),('o1',at('n13',-.12)),('o2',W_('n13','do')),('o3',W_('n13','they')),
 ('p1',at('n14',-.12)),('p2',W_('n14','the',2)),('p3',W_('n14','and',2)),('p4',at('k5',-.12)),('q1',at('n15',-.12)),('q2',W_('n15','every',2)),('q3',W_('n15','every',3)),('q4',W_('n15','it',1)),('q5',W_('n15','it',2)),('q6',W_('n15','and')),('q7',W_('n15','now')),
 ('r1',at('n16',-.12)),('r2',W_('n16','you',2)),('r3',W_('n16','you',3)),('r4',W_('n16','and')),('r5',W_('n16','up',2)),('s1',at('n17',-.12)),('s2',W_('n17','and')),('s3',W_('n17','the',3)),('s4',W_('n17','the',4)),
 ('t1',at('n18',-.12)),('t2',W_('n18',"it's")),('t3',W_('n18',"she's",1)),('t4',W_('n18','and')),('u1',at('k6',-.12)),('u2',at('g1',-.12)),('u3',at('n19',-.12)),('u4',at('k7',-.20)),('u5',at('n20',-.12)),('u6',W_('n20','the',2)),
 ('v1',at('g2',-.12)),('v2',W_('g2','i',2)),('v3',W_('g2','and',1)),('v4',W_('g2','so')),('w1',at('k8',-.12)),('w2',at('g3',-.12)),('w3',at('k9',-.12)),('x1',at('g4',-.12)),('x2',W_('g4','but')),('x3',W_('g4','and',2)),('x4',W_('g4','so',2)),
 ('y1',at('n21',-.12)),('y2',at('n22',-.12)),('y3',W_('n22','or')),('y4',W_('n22','and')),('y5',at('k10',-.12)),('y6',at('g5',-.12))]
END_=round(_L['g5'][1]+.45,2)
SH=todo(SH,END_,_D,skip=('p3',))
GRI=lambda **k:face('khush',eyes='wide',mouth='grin',sweat=1,**k)
def cup3():
    T=Thing();T.cyl(0,0,0,.11,.05,'#8a5a3c',n=20,bevel=.01);T.cyl(0,0,.05,.025,.09,BR,n=12);T.lathe(0,0,.13,[(.03,0),(.11,.06),(.13,.20),(.115,.20),(.09,.06)],'#ffcf3a',n=24);[T.tube([(q*.12,0,.31),(q*.19,0,.29),(q*.18,0,.20),(q*.10,0,.18)],.014,'#ffcf3a',7) for q in(-1,1)];return roshan(T,.3)
class Kahani(TB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.cup=cup3();s.stand=Thing();s.stand.box(0,0,0,.72,.46,.42,'#e8e0f0',bevel=.03);T=Thing();T.cyl(0,0,0,.20,.02,'#ffffff',n=28,bevel=.006);T.cyl(0,0,.02,.12,.03,'#c98a4a',n=26,bevel=.012);r=np.random.default_rng(3);[T.ball(math.cos(i*2.4)*.07*((i+.5)/6)**.5*1.3,math.sin(i*2.4)*.07*((i+.5)/6)**.5*1.3,.052,.015,'#4a2c1a',sub=2) for i in range(6)];s.bis=roshan(T,.3)
        s.gl2=gate_goal();s.bag2=basta();return P
    # ------------------------------------------------------------- fifteen
    def a1(s,t,T,W,H):return s.sq(t,W,H,[(0,((-.4,-4.9,1.45),(.2,.6,1.15),54,.03))],[('k15',chal(t*1.25),face('khush',eyes='dot',mouth='smile'),(-.6+.5*t,-.5),PI*1.5-.6)]+s.log_(('mayorH','c1H','c5H','c2H'),[(-2.4,1.1),(-1.0,1.5),(1.1,1.5),(2.5,1.1)],f=GRI(),q=lambda i:{**khada(t,i),'lean':.30,'head':(0,.1,0),'hR':dict(p=(.05,.26,.74),hand='flat',dir=(-1,.2,0),z='top')}),sign=3650)
    def a2(s,t,T,W,H):
        w=wt('n1','fifty')-s.t0 if False else .9;return s.pop3(s.sq(t,W,H,[(0,((8.2,1.7,2.9),(8.6,7.0,3.50),42,-.03))],[],sign=3650 if t>.35 else 3649),(8.6,6.9,3.4),t-.35,420)
    def a3(s,t,T,W,H):
        x=-5.2+1.15*t;return s.go(t,W,H,'maidan','din',[(0,((-3.6,-11.2,1.15),(-3.9,-6.4,1.05),56,.04))],[('k15',chal(t*1.15),face('khush',eyes='dot',mouth='smile'),(x+.9,-6.9),PI*1.5-.3)]+[(n,bhaag(t*2.6+i*.3),GRI(),(x-1.0-.75*i,-6.3+.65*i),PI*1.5-.2) for i,n in enumerate(('c5','c1','c8'))])
    def a4(s,t,T,W,H):
        w=.55;u=inn((t-w)/.25,2);return s.go(t,W,H,'padosi','din',[(0,((.15,-2.9,1.45),(0,.6,.95),50,-.04))],[('k15',{**baitha(t,.32),'head':(-.2,-.1,0)},face('hairan',eyes='dot',look=(.4,.2),mouth='o',k=.3),(-1.02,.6),PI*1.5-.55),('c3',{**baitha(t,.32),'lean':.15,'hR':dict(world=(.52,.52,.80),hand='point',dir=(0,1,-.2),z='top')},GRI(look=(-.4,.2)),(1.02,.6),PI*.5+.55)])
    def a5(s,t,T,W,H):
        w=wt('n1','spelled')-s.t0;k=wt('n1','cat')-s.t0
        def un(im):
            if t<w:return im
            return s.chalk_(im,'K A T',(-.05,3.28,1.48),2.0,.62)
        return s.go(t,W,H,'kaksha','ghar_din',[(0,((-.3,-1.1,1.55),(-.15,3.0,1.42),60,.03))],[('k15',{**khada(t),'hR':dict(p=(.42,.12,1.12),hand='hold',dir=(.6,.1,.5),z='top',over=cheez('kalam',col='#ffffff')) if False else dict(p=(.40,.14,1.10),hand='open',dir=(.6,.2,.6))},face('khush',eyes='happy',mouth='smile'),(-1.45,2.4),PI-.3),('c4',taali(t),GRI(),(1.35,2.4),PI+.2)],under=un,hide=AAGE)
    def b1(s,t,T,W,H):return s.sq(t,W,H,[(0,((.6,-5.8,1.9),(0,1.6,.9),54,.03))],[('k15',{**baitha(t,.40),'head':(0,-.14,.03)},face('dukhi',eyes='dot',look=(0,.3),mouth='line'),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0))]+[s.cup.at((x,y,z),k=k) for x,y,z,k in((-1.3,.9,0,1.5),(-.95,.5,0,1.1),(-1.75,.6,0,1.2),(1.0,.6,0,1.3),(1.45,.95,0,1.7),(1.9,.55,0,1.1),(-.55,.75,0,.9),(.62,1.62,.44,1.),(-.62,1.62,.44,1.1))],L='shaam',bn=False)
    def b2(s,t,T,W,H):return s.sq(t,W,H,[(0,((-.3,-.8,1.25),(0,1.5,.98),44,-.03))],[('k15',{**baitha(t,.40),'head':(0,-.16,.03),'hL':dict(p=(-.13,.34,.68),hand='hold',dir=(.4,.3,1),z='top'),'hR':dict(p=(.13,.34,.68),hand='hold',dir=(-.4,.3,1),z='top')},face('dukhi',eyes='dot',look=(0,.4),mouth='line'),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0)),s.cup.at((0,1.16,.52),k=1.)],L='shaam',bn=False)
    def b3(s,t,T,W,H):w=wt('n2','just')-s.t0;return s.sq(t,W,H,[(0,((.25,-.2,1.2),(0,1.5,1.12),40,.03))],[('k15',{**baitha(t,.40),'head':(.0,.14,0)},face('dukhi',eyes='dot',look=(.1,-.6),mouth='line' if t<w else 'o',k=.2),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0))],L='shaam',bn=False)
    # ------------------------------------------------------------- Mia
    MB=(-.55,-1.15);MP=(1.05,-1.2)
    def str_(s,t,W,H,keys,A,ex=(),trk=True,box=True,**k):return s.go(t,W,H,'sadak','din',keys,A,([s.trk.at((2.3,1.35,0))] if trk else [])+([s.dbb.at((*s.MB,0))] if box else [])+list(ex),**k)
    def c1(s,t,T,W,H):x=6.8-4.5*out(t/2.2,2);return s.go(t,W,H,'sadak','din',[(0,((-3.4,-5.2,1.3),(1.2,.6,1.25),60,.04))],[('c4H',khada(t),face('hairan',mouth='o'),(-3.6,3.2,.12),PI*1.5-.3),('c1H',{**khada(t,1)},face('hairan',mouth='o'),(-2.6,3.4,.12),PI*1.5-.2)],[s.trk.at((x,1.35,.02*abs(S_(t*18)))),dhuan((x+2.7,1.2,.4),t,6)],shake_=.012)
    def fam(s,n,t,p,h,f,**q):return (n,{**khada(t),'hL':dict(p=(-.30,.34,.62),hand='flat',dir=(.5,.3,.3),z='top'),'hR':dict(p=(.30,.34,.62),hand='flat',dir=(-.5,.3,.3),z='top'),**q},f,p,h)
    def c2(s,t,T,W,H):
        P=[(-1.2,-.9),(.1,-.7)];return s.str_(t,W,H,[(0,((-.6,-4.2,1.35),(-.2,0,1.05),54,-.04))],[s.fam('c8',t,P[0],PI-.1,face('khush',mouth='smile')),s.fam('c6',t+1,P[1],PI+.1,face('khush',eyes='happy',mouth='smile'))],[s.dbb.at(own(p,h,0,.42,.58),Rz(h-PI),.9) for p,h in((P[0],PI-.1),(P[1],PI+.1))],box=False)
    def c3(s,t,T,W,H):p=(-.4,-1.0);u=E3(t/.4);return s.str_(t,W,H,[(0,((-.05,-3.5,1.2),(-.4,-1.,1.05),42,.04))],[('mia',{**khada(t),'hL':dict(p=(-.24,.05,.74),hand='fist',dir=(1,.2,-.2)),'hR':dict(p=(.24,.05,.74),hand='fist',dir=(-1,.2,-.2)),'head':(.35*(1-u),.02,0)},face('khush',eyes='dot',mouth='smirk'),p,PI)],[s.dbb.at((-1.25,-.9,0)),s.dbb.at((.55,-.7,0),Rz(.3))],box=False)
    def c4(s,t,T,W,H):
        a=S_(t*15)*.4;q=lambda i:{**khada(t),'hL':dict(p=(-.38,.10,1.32+.1*S_(t*15+i)),hand='open',dir=(-.3+a,0,1)),'hR':dict(p=(.38,.10,1.32-.1*S_(t*15+i)),hand='open',dir=(.3-a,0,1)),'head':(.25*S_(t*14+i),0,0)};return s.go(t,W,H,'sadak','din',[(0,((.3,-2.6,1.45),(0,1.6,1.25),50,-.04))],s.log_(('mayorH','barberH','dentH'),[(-.95,1.6),(.05,1.9),(1.05,1.6)],f=lambda i:face('dara',mouth='shout',k=.5),q=q))
    def d1(s,t,T,W,H):m=s.m('m1');return s.str_(t,W,H,[(0,((.5,-3.2,1.2),(1.0,-1.2,1.06),42,.04))],[('mia',{**kamar(t),'head':(.25,.12,.06*m)},face('normal',eyes='dot',look=(-.4,-.2),**talk(m)),s.MP,PI)])
    def d2(s,t,T,W,H):
        m=s.m('m1');return s.str_(t,W,H,[(0,((.1,-5.2,1.35),(.2,-1.1,1.10),50,-.03))],[('mia',{**khada(t),'hR':dict(p=(.42,.30,.72),hand='point',dir=(.9,.4,-.4)),'hL':dict(p=(-.24,.05,.74),hand='fist',dir=(1,.2,-.2)),'head':(.3,.10,.05*m)},face('normal',eyes='dot',look=(-.4,.1),**talk(m)),s.MP,PI-.1),('k15',{**khada(t),'head':(-.3,-.10,0)},face('hairan',eyes='wide',mouth='o',k=.4,look=(.4,.2)),(*s.MB,.505),PI)])
    def e1(s,t,T,W,H):
        w=wt('n4','breathing')-s.t0;return s.go(t,W,H,'sadak','din',[(0,((-.3,-4.6,1.6),(.1,1.2,1.15),58,.04))],s.log_(('c0H','barberH','mayorH','c5H','c4H','c2H','bakerH'),[(-2.6,1.3),(-1.6,.9),(-.55,1.2),(.5,.9),(1.5,1.2),(2.5,.9),(3.4,1.4)],f=face('hairan',eyes='wide',mouth='o',k=.9),q=lambda i:chaunk(max(t-.03*i,0))))
    def e2(s,t,T,W,H):m=s.m('k1');return s.str_(t,W,H,[(0,((-.25,-3.2,1.75),(-.55,-1.15,1.66),42,-.03))],[('k15',{**khada(t),'head':(-.2,.0,.08*m)},face('hairan',eyes='wide',**talk(m,'o')),(*s.MB,.505),PI)],trk=False)
    def e3(s,t,T,W,H):m=s.m('m2');w=wt('m2','please')-s.t0;return s.str_(t,W,H,[(0,((.6,-2.9,1.2),(1.0,-1.2,1.08),40,.04))],[('mia',{**(kamar(t) if t<w-.15 else {**khada(t),'hL':dict(p=(-.32,.24,.96),hand='open',dir=(-.4,.3,.8)),'hR':dict(p=(.32,.24,.96),hand='open',dir=(.4,.3,.8))}),'head':(.2,.10,.12 if t>w else 0)},face('normal',eyes='dot',look=(-.4,-.2),**talk(m,'line' if t<w else 'smile')),s.MP,PI)])
    def f1(s,t,T,W,H):return s.str_(t,W,H,[(0,((-.75,-2.9,1.72),(-.55,-1.15,1.66),40,.03))],[('k15',{**khada(t),'head':(.0,.02,0)},face('hairan',eyes='wide',mouth='o',k=.25,blink=blink(t)),(*s.MB,.505),PI)],trk=False)
    def f2(s,t,T,W,H):
        u=E3((t-.1)/.5);x=s.MB[0]-1.0*u;z=.505*(1-inn((t-.15)/.4,2))+.28*S_(PI*min(max((t-.1)/.45,0),1));return s.str_(t,W,H,[(0,((.1,-5.6,1.35),(0,-1.1,1.15),50,-.03))],[('k15',{**khada(t),'hL':dict(p=(-.36,.1,1.0+.2*(z>.1)),hand='open',dir=(-.6,0,.6)),'hR':dict(p=(.36,.1,1.0+.2*(z>.1)),hand='open',dir=(.6,0,.6)),'air':1 if .1<t<.5 else 0},face('hasna') if t>.4 else face('hairan'),(x,s.MB[1],max(z,0)),PI),('mia',{**khada(t),'head':(.35,0,0)},face('normal',eyes='dot',look=(-.5,0),mouth='o',k=.2),s.MP,PI)],free=True)
    def f3(s,t,T,W,H):return s.str_(t,W,H,[(0,((-1.3,-3.1,1.15),(-1.55,-1.15,1.12),42,.05))],[('k15',{**khada(t),'head':(0,.08,.06*S_(t*3)),'hL':dict(p=(-.12,.27,1.02),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.12,.27,1.02),hand='fist',dir=(-.3,.2,1),z='top')},face('chamak',mouth='open',k=.8),(-1.55,-1.15),PI)],trk=False)
    # ------------------------------------------------------------- rock, paper, scissors
    RK=(-.62,-1.1);RM=(.62,-1.1)
    def rp(s,t,W,H,keys,kq,kf,mq,mf,A=(),ex=(),bis=True,L='din',**k):return s.go(t,W,H,'sadak',L,keys,[('k15',{**khada(t),**kq},kf,s.RK,PI*1.5-.62),('mia',{**khada(t+1),**mq},mf,s.RM,PI*.5+.62)]+list(A),([s.dbb.at((0,-.72,0)),s.bis.at((0,-.72,.505))] if bis else [])+[s.trk.at((3.6,1.35,0))]+list(ex),**k)
    def g1(s,t,T,W,H):w=wt('n6','mia')-s.t0;im=s.rp(t,W,H,[(0,((.1,-3.2,1.2),(.55,-1.1,1.06),42,.04))],{},face('khush',eyes='dot'),haath_hilao(t,'L'),face('khush',eyes='happy',mouth='open',k=.4));return neem(im,'MIA',480,880,300,t-w,bg=(209,51,91))
    def g2(s,t,T,W,H):return s.rp(t,W,H,[(0,((.15,-2.6,1.35),(0,-.72,.62),40,-.04))],{'head':(0,-.15,0)},face('hairan',eyes='wide',look=(.2,.5),mouth='o',k=.3),{'head':(0,-.15,0)},face('hairan',eyes='wide',look=(-.2,.5),mouth='o',k=.3))
    def g3(s,t,T,W,H):u=back(min(t/.3,1));return s.rp(t,W,H,[(0,((.05,-3.9,1.25),(.05,-1.0,1.0),46,.04))],{'head':(0,-.05,0)},face('soch',eyes='dot',look=(.5,.2),mouth='line'),{'hR':dict(p=(.08,.16+.32*u,.92),hand='fist',dir=(0,1,.1),z='top')},face('ghamand',eyes='dot',look=(-.5,.1),mouth='smirk'))
    def g4(s,t,T,W,H):
        k=wt('n6','paper')-s.t0;w=[wt('n6',q)-s.t0 for q in('rock','paper','scissors')];z=.92+.13*max(0,S_((t-w[0])*2*PI/(w[1]-w[0])+1.6));im=s.rp(t,W,H,[(0,((0,-4.3,1.2),(0,-1.0,.98),44,-.03))],{'hR':dict(p=(.08,.44,z),hand='fist',dir=(0,1,.1),z='top')},face('chamak',eyes='dot',look=(.5,.2),mouth='grin'),{'hR':dict(p=(.02,.44,z),hand='fist',dir=(0,1,.1),z='top')},face('khush',eyes='dot',look=(-.5,.2),mouth='smirk'))
        for i,(q,a) in enumerate(zip(('ROCK','PAPER','SCISSORS'),w)):
            if a<=t<(w[i+1] if i<2 else 99):im=neem(im,q,960,165,150+70*len(q),t-a,bg=((52,34,96),(47,125,224),(214,40,60))[i])
        return im
    def run_(s,t,W,H,n,cam):
        p=(-1.2+2.2*t,.1);return s.sq(t,W,H,cam,[(n,{**bhaag(t*2.7),'hL':dict(p=(-.30,.40,.92),hand='open',dir=(-.2,.8,.4)),'hR':dict(p=(.30,.40,.92),hand='open',dir=(.2,.8,.4))},face('dara',mouth='shout',k=.9),p,PI*1.5-.35)],sign=3650,free=True)
    def g5(s,t,T,W,H):return s.run_(t,W,H,'mayorH',[(0,((.6,-4.0,1.2),(.1,.1,1.05),50,.05))])
    def g6(s,t,T,W,H):return s.run_(t,W,H,'barberH',[(0,((-.5,-3.7,1.0),(.1,.1,1.05),50,-.05))])
    def g7(s,t,T,W,H):
        u=E3(t/.45);return s.rp(t,W,H,[(0,((-.6,-4.2,1.25),(-.8,-.9,.95),54,.03))],{'hR':dict(p=(.08,.44,.98),hand='fist',dir=(0,1,.1),z='top')},face('hairan',eyes='wide',look=(.5,.2),mouth='o'),{'hR':dict(p=(.02,.44,.98),hand='flat',dir=(0,1,.1),z='top')},face('khush',eyes='dot',look=(-.5,.2),mouth='smirk'),[('mayorH',{**udo(t),'tilt':1.2,'air':1},face('dara',mouth='shout'),(-3.6+1.3*u,-.9,.25*(1-u)+.05),PI*1.5)])
    def h1(s,t,T,W,H):
        m=s.m('m3');k=.02*S_(t*8);return s.rp(t,W,H,[(0,((.10,-3.5,1.15),(.08,-1.0,.98),40,-.04))],{'hR':dict(p=(.08,.46,.98),hand='fist',dir=(0,1,.1),z='top')},face('hairan',eyes='wide',look=(.4,.3),mouth='o',k=.4),{'hR':dict(p=(.02,.46,1.01+k),hand='flat',dir=(0,1,.1),z='top'),'head':(.1,.03,.06*m)},face('khush',eyes='dot',look=(-.4,.1),**talk(m,'smirk')))
    def h2(s,t,T,W,H):return s.rp(t,W,H,[(0,((-.30,-3.6,1.15),(-.35,-1.0,.98),40,.03))],{'hR':dict(p=(.10,.42,.99),hand='fist',dir=(.1,.5,.8),z='top'),'head':(.1,-.14,0)},face('hairan',eyes='wide',look=(.2,.5),mouth='o',k=.3),{},face('khush'))
    def h3(s,t,T,W,H):return s.rp(t,W,H,[(0,((.4,-3.2,1.15),(.35,-1.0,1.0),40,-.03))],{'head':(0,-.02,0)},face('hairan',eyes='wide',look=(.6,.1),mouth='o',k=.4),{'hR':dict(p=(.10,.36,1.08),hand='flat',dir=(.2,.3,1),z='top')},face('khush',eyes='happy',mouth='smile'))
    def h4(s,t,T,W,H):
        w=wt('k2','everybody')-s.t0;m=s.m('k2');q=khushi(t) if t>w-.1 else {'hR':dict(p=(.14,.30,1.10),hand='fist',dir=(0,.2,1),z='top'),'hL':dict(p=(-.14,.30,1.10),hand='fist',dir=(0,.2,1),z='top')};return s.rp(t,W,H,[(0,((-.35,-4.1,1.25),(-.30,-1.1,1.30),48,.05))],q,face('hasna',eyes='happy' if t>w-.1 else 'star',mouth='shout',k=.4+.6*m),{},face('khush',eyes='dot',look=(-.4,0),mouth='o',k=.3),free=True)
    # ------------------------------------------------------------- the best day
    def i1(s,t,T,W,H):x=-2.2+2.6*t;return s.sq(t,W,H,[(0,((x*.7+.4,-4.9,1.35),(x*.8,.2,1.1),54,.04))],[('k15',{**bhaag(t*2.3),'hL':dict(p=(-.34,.05,1.45),hand='open',dir=(-.3,0,1)),'hR':dict(p=(.34,.05,1.45),hand='open',dir=(.3,0,1))},face('hasna'),(x,-.4),PI*1.5-.45)]+s.log_(('c0H','c5H','c4H','bakerH','c1H'),[(-2.7,1.3),(-1.2,1.6),(.4,1.4),(1.9,1.6),(3.4,1.3)],f=face('hairan',mouth='o',k=.8),q=lambda i:{**chaunk(max(0,t-.2*i))} if t>.2*i else khada(t,i)),sign=3650)
    def i2(s,t,T,W,H):u=E3((t-.2)/.4);return s.sq(t,W,H,[(0,((3.0,-.9,1.2),(3.55,3.3,.95),48,-.04))],[('mayorH',blend(khada(t),{**baitha(t,.40),'hL':dict(p=(-.14,.22,.90),hand='flat',dir=(.8,.1,.4),z='top'),'hR':dict(p=(.26,.24,1.10+.03*S_(t*16)),hand='flat',dir=(-.6,.1,1),z='top')},u),face('thaka',mouth='o',k=.4,sweat=1),(3.4,3.55-.1*(1-u),.02),PI),('dentH',{**khada(t),'head':(-.4,-.1,0),'hR':dict(p=(.38,.24,1.05+.10*S_(t*14)),hand='flat',dir=(.7,.3,.4))},face('dara'),(2.3,3.4),PI*1.5-.5)])
    def i3(s,t,T,W,H):
        w=wt('n8','sixty-three')-s.t0;n=int(min(63,1+62*(t/(w+.35))));z=.96+.12*abs(S_(t*9));k=int(t*2.9)%3;im=s.rp(t,W,H,[(0,((0,-4.0,1.25),(0,-1.0,1.0),46,.03))],{'hR':dict(p=(.08,.44,z),hand=('fist','peace','flat')[k],dir=(0,1,.2),z='top')},face('hasna'),{'hR':dict(p=(.02,.44,z),hand=('flat','fist','peace')[k],dir=(0,1,.2),z='top')},face('khush',eyes='happy',mouth='open',k=.5),L='shaam',bis=False);return neem(im,f'LOST {n}x',960,165,420,t,bg=(214,40,60))
    def i4(s,t,T,W,H):return s.sq(t,W,H,[(0,((.2,-1.2,1.3),(0,1.5,1.0),46,-.03))],[('k15',{**baitha(t,.40),'head':(-.15,.06,.10*S_(t*3))},face('hasna'),(-.40,1.55,.02),PI-.1),('mia',{**baitha(t+1,.40),'head':(.15,.05,-.08*S_(t*3))},face('khush',eyes='happy',mouth='open',k=.6),(.42,1.55,.02),PI+.1)],[s.bn.at((0,1.7,0))],L='shaam',bn=False)
    def ben(s,t,W,H,keys,kq,kf,mq,mf,ex=(),A=(),L='shaam',**k):return s.sq(t,W,H,keys,[('k15',{**baitha(t,.40),**kq},kf,(-.42,1.55,.02),PI-.12),('mia',{**baitha(t+1,.40),**mq},mf,(.44,1.55,.02),PI+.12)]+list(A),[s.bn.at((0,1.7,0))]+list(ex),L=L,bn=False,**k)
    def j1(s,t,T,W,H):return s.ben(t,W,H,[(0,((-.1,-.9,1.25),(-.05,1.5,1.0),46,.04))],{'head':(-.35,.05,.04*S_(t*6)),'hR':dict(p=(.16,.34,.98),hand='point',dir=(-.1,.2,1),z='top')},face('khush',eyes='dot',look=(.5,0),mouth='grin'),{'head':(.35,0,0)},face('khush',eyes='dot',look=(-.5,0),mouth='smile'))
    def j2(s,t,T,W,H):m=s.m('k3');return s.ben(t,W,H,[(0,((-.75,-.6,1.2),(-.42,1.5,1.08),42,-.04))],{'head':(-.2,.03,.08*m),'hR':dict(p=(.30,.28,.92),hand='open',dir=(.3,.4,.8)),'hL':dict(p=(-.30,.28,.92+.05*m),hand='open',dir=(-.3,.4,.8))},face('khush',eyes='dot',look=(.4,0),**talk(m,'smile')),{},face('khush'))
    def j3(s,t,T,W,H):m=s.m('k3');return s.ben(t,W,H,[(0,((-.2,-.55,1.2),(-.40,1.5,1.12),40,.05))],{'head':(-.1,.08,.10*m),'hR':dict(p=(.40,.16,1.10),hand='open',dir=(.6,.1,.8)),'hL':dict(p=(-.40,.16,1.10),hand='open',dir=(-.6,.1,.8))},face('hasna',eyes='happy',**talk(m,'open')),{},face('khush'))
    def j4(s,t,T,W,H):return s.ben(t,W,H,[(0,((.6,-.5,1.2),(.44,1.5,1.08),40,-.02))],{},face('khush'),{'head':(.2,.0,0)},face('normal',eyes='dot',look=(-.4,0),mouth='flat',blink=blink(t*1.5)))
    def j5(s,t,T,W,H):return s.ben(t,W,H,[(0,((.0,-1.7,1.35),(0,1.5,1.0),46,.02))],{'head':(-.35,.05,.0),'hR':dict(p=(.40,.16,1.05),hand='open',dir=(.6,.1,.8)),'hL':dict(p=(-.40,.16,1.05),hand='open',dir=(-.6,.1,.8))},face('khush',eyes='dot',look=(.5,0),mouth='grin'),{'head':(.3,0,0)},face('normal',eyes='dot',look=(-.4,0),mouth='flat'))
    def j6(s,t,T,W,H):return s.ben(t,W,H,[(0,((-.6,-.4,1.2),(-.42,1.5,1.10),38,.03))],{'head':(-.25,.03,0)},face('khush',eyes='dot',look=(.5 if S_(t*3)>0 else .2,0),mouth='grin' if t<1.0 else 'smile',sweat=1),{},face('normal'))
    def l1(s,t,T,W,H):
        m=s.m('m4');h=PI+.12;p=(.44,1.55,.02);u=E3((t-.5)/.5);b=own(p,h,.02,.36,.40+.24*u);im=s.ben(t,W,H,[(0,((.75,-.7,1.25),(.40,1.5,.98),44,.04))],{},face('khush'),{'head':(.25,-.05,.04*m),'hL':dict(p=(-.27,.34,.42+.31*u),hand='hold',dir=(.6,.2,.2)),'hR':dict(p=(.30,.34,.42+.31*u),hand='hold',dir=(-.6,.2,.2))},face('dukhi',eyes='dot',look=(-.4,.1),**talk(m)),[s.boo(b,Rz(.12),.80)]);return s.tex(im,s.tasveer('cv',kitab_card),b+Rz(.12)@np.array([0,-.094,0]),.41,.55,Rz(.12))
    # ------------------------------------------------------------- the book
    BX=(0,.62)
    def bk_(s,t,W,H,keys,kq,kf,mq,mf,book=True,ex=(),op=False,**k):
        x,y=s.BX;e=[s.dbb.at((x,y,0),k=1.15)]
        if book:e.append(s.ko.at((x,y,.585),k=1.1) if op else s.kb_.at((x,y,.70),Rx(-PI/2),.95))
        return s.ben(t,W,H,keys,kq,kf,mq,mf,e+list(ex),**k)
    LK={'head':(-.15,-.22,0)};LM={'head':(.15,-.22,0)}
    def l2(s,t,T,W,H):
        im=s.bk_(t,W,H,[(0,((.1,-1.6,1.65),(0,1.0,.86),46,-.03))],s.LK,face('normal',eyes='dot',look=(.2,.6),mouth='o',k=.3),s.LM,face('dukhi',eyes='dot',look=(-.3,.5),mouth='line'));return s.cov(im)
    def cov(s,im):return s.tex(im,s.tasveer('cv',kitab_card),(s.BX[0],s.BX[1],.812),.49,.66,Rx(-PI/2))
    def l3(s,t,T,W,H):im=s.bk_(t,W,H,[(0,((-1.0,-.55,.92),(0,.62,.70),36,.05))],{},face('normal'),{},face('normal'));return s.cov(im)
    def l4(s,t,T,W,H):im=s.bk_(t,W,H,[(0,((0,-.12,1.75),(0,.60,.80),40,.03))],{},face('normal'),{},face('normal'),free=True);return s.cov(im)
    def pg(s,t,W,H,tx,ro=.03,key='',lt=None,cam=None,ex=()):
        """the open book on the box, seen from above; the page is on the right side"""
        x,y=s.BX;im=s.bk_(t,W,H,cam or [(0,((x+.16,y-.70,1.62),(x+.13,y+.02,.70),42,ro))],{},face('normal'),{},face('normal'),op=True,free=True,ex=ex);R=Rx(-PI/2);im=s.tex(im,tx,(x+.2585,y,.665),.475,.64,R);return s.tex(im,s.tasveer('pl',lambda:panna_l()),(x-.2585,y,.665),.475,.64,R)
    def m1_(s,t,T,W,H):return s.pg(t,W,H,s.tasveer('p1',lambda:panna(1,'NEVER','TELL HIM','"NO".')))
    def m2_(s,t,T,W,H):return s.pg(t,W,H,s.tasveer('p2',lambda:panna(2,'ALWAYS','LET HIM','WIN.')),-.04)
    def m3_(s,t,T,W,H):m=s.m('m5');return s.bk_(t,W,H,[(0,((.75,-.9,1.30),(.42,1.45,1.02),42,.03))],s.LK,face('dukhi'),{'head':(.05,-.20,.04*m),'hR':dict(world=(.22,.85,.76),hand='point',dir=(-.1,1,-.3),z='top')},face('dukhi',eyes='dot',look=(-.2,.6),**talk(m)),op=True)
    def m4_(s,t,T,W,H):m=s.m('k4');return s.bk_(t,W,H,[(0,((-.7,-.6,1.15),(-.42,1.5,1.05),38,-.02))],{'head':(-.25,-.06,.06*m)},face('dukhi',eyes='dot',look=(.4,.1),**talk(m,'frown')),{},face('dukhi'),op=True)
    def m5_(s,t,T,W,H):m=s.m('m6');return s.bk_(t,W,H,[(0,((.7,-.6,1.15),(.44,1.5,1.06),38,.03))],{},face('dukhi'),{'head':(.3,-.03,.06*m)},face('dukhi',eyes='dot',look=(-.5,0),**talk(m)),op=True)
    def o1(s,t,T,W,H):return s.pg(t,W,H,s.tasveer('p30',lambda:panna(30,'HE HIDES IN THE','BLUE CUPBOARD.','DO NOT OPEN IT.')),.04)
    def o2(s,t,T,W,H):
        a=(-1.25,2.55);T_=s.foot();return s.go(t,W,H,'kaksha',look('ghar_din',mul=(1.,.93,.80)),[(0,((-.4,-1.6,1.5),(-.7,2.4,.95),56,.03))],[('c0',{**khada(t),'head':(.2,0,0)},face('dara'),(.12,2.1),PI*.5+.1),('c8',{**khada(t,2),'head':(.2,0,0)},face('dara'),(.95,2.2),PI*.5+.1),('c7',khada(t,1),face('dara'),(-2.45,2.1),PI*1.5-.2)],s.al_(a,.16)+[T_.at((a[0]+.10,a[1]-.50,.09))])
    def foot(s):
        if not hasattr(s,'_pr1'):T=Thing();T.tube([(0,.30,.34),(0,.02,.22),(0,-.03,.12)],.070,'#1f5a6b',14);T.tube([(0,.0,.17),(0,-.03,.115)],.080,'#174757',14);T.ball(0,-.15,.075,.105,'#ffffff',sub=4,sq=(.80,1.55,.70));T.box(0,-.14,-.01,.17,.33,.045,'#2a8fa3',bevel=.02);[T.tube([(-.05,-.15-.05*i,.148-.010*i),(.05,-.15-.05*i,.148-.010*i)],.010,'#2a8fa3',5) for i in range(3)];s._pr1=roshan(T,.35)
        return s._pr1
    def o3(s,t,T,W,H):return s.bk_(t,W,H,[(0,((-.6,-.4,1.15),(-.42,1.5,1.06),36,-.02))],{'head':(-.05,-.14,0)},face('dukhi',eyes='dot',look=(.1,.5),mouth='frown',blink=blink(t+1)),{},face('dukhi'),op=True)
    def foto(s,W=680,H=560):
        def f():
            t0=s.now;im=s.sq(1.9,W,H,[(0,((.1,-4.6,1.15),(0,4.,1.55),56,0))],[('k5',{**khada(0),'hR':dict(p=(.17,.34,.98),hand='hold',dir=(-.05,.25,1),z='top',over=aiskareem())},face('hairan',eyes='wide',mouth='line'),(0,-1.7),PI)],[s.gard((0,11.5,0),1.9,20,6.5,1.7)],tw='malba');return photo_card(im)
        return s.tasveer('foto',f)
    def p1(s,t,T,W,H):
        tx=s.foto();return s.pg(t,W,H,tx,.03)
    def p2(s,t,T,W,H):tx=s.foto();x,y=s.BX;w=wt('n14','a',2)-s.t0;return s.pg(t,W,H,tx,0,cam=[(0,((x+.26,y-.20,1.28),(x+.2585,y+.055,.665),42,.04)),(w-.1,((x+.25,y-.15,1.10),(x+.2585,y+.035,.665),36,-.03))])
    def p3(s,t,T,W,H):tx=s.foto();x,y=s.BX;return s.pg(t,W,H,tx,0,cam=[(0,((x+.26,y-.62,1.12),(x+.2585,y-.15,.665),45,.02))])
    def p4(s,t,T,W,H):m=s.m('k5');return s.bk_(t,W,H,[(0,((-.45,-.3,1.12),(-.42,1.5,1.08),34,.0))],{'head':(0,-.06,.05*m)},face('dukhi',eyes='cry' if t>.4 else 'dot',look=(0,.2),**talk(m,'wavy')),{},face('dukhi'),op=True)
    # ------------------------------------------------------------- everything looks different
    ML=dict(mul=(.86,.86,1.0))
    def q1(s,t,T,W,H):return s.go(t,W,H,'maidan',look('badal'),[(0,((11.0,-.9,1.1),(11.9,2.4,.95),50,.04))],[('goal',{**dar(t)},face('dara'),(12.2,2.4),PI*.5+.5)],[s.gd2.at((14.4,2.6,.16))])
    def q2(s,t,T,W,H):return s.sq(t,W,H,[(0,((-.3,-2.6,1.35),(0,.6,1.2),48,-.04))],s.log_(('c2','c1','c5'),[(-.95,.6),(0,.7),(1.0,.6)],f=face('dara',mouth='grin'),q=lambda i:taali(t+i*.2)),L='badal')
    def q3(s,t,T,W,H):return s.sq(t,W,H,[(0,((1.6,-2.4,.60),(2.2,.9,.55),52,.04))],s.log_(('c0H','barberH','goalH','c4H'),[(.9,.98),(1.75,.98),(2.65,.98),(3.6,.98)],f=face('dara'),q=lambda i:neeche(t,i)),[s.mz2.at((0,.2,0)),s.mz2.at((3.6,.2,0))],L='badal',bn=False,free=True)
    def q4(s,t,T,W,H):return s.sq(t,W,H,[(0,((.5,-6.0,2.3),(0,1.5,.95),50,.02))],[('k15',{**baitha(t,.40),'lean':.20,'head':(0,-.25,0)},face('dukhi',eyes='closed',mouth='frown'),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0)),s.dbb.at((*s.BX,0),k=1.15),s.ko.at((*s.BX,.585),k=1.1)],L=NIGHT(expo=1.5),bn=False)
    def q5(s,t,T,W,H):return s.sq(t,W,H,[(0,((-.2,-2.9,1.35),(0,.6,1.2),54,-.03))],s.log_(('c0H','mayorH','barberH','c5H','c2H'),[(-1.9,.8),(-1.0,.5),(0,.7),(1.0,.5),(1.9,.8)],f=face('dara'),q=lambda i:dar(t+i)),L=NIGHT(expo=1.5))
    def q6(s,t,T,W,H):return s.sq(t,W,H,[(0,((-.25,-.7,1.2),(0,1.5,1.0),42,.03))],[('k15',{**baitha(t,.40),'head':(0,-.20,0),'hL':dict(p=(-.13,.33,.74),hand='open',dir=(.1,.5,.8),z='top'),'hR':dict(p=(.13,.33,.74),hand='open',dir=(-.1,.5,.8),z='top')},face('dukhi',eyes='dot',look=(0,.5),mouth='wavy'),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0))],L=NIGHT(expo=1.55),bn=False)
    def q7(s,t,T,W,H):return s.sq(t,W,H,[(0,((.3,-.3,1.15),(0,1.5,1.02),38,-.03))],[('k15',{**baitha(t,.40),**{k:v for k,v in dar(t).items() if k in('hL','hR','headoff')},'hL':dict(p=(-.16,.24,.88),hand='flat',dir=(.9,.1,.3),z='top'),'hR':dict(p=(.16,.26,.84),hand='flat',dir=(-.9,.1,.3),z='top'),'head':(0,-.05,0)},face('dara',eyes='wide',look=(0,.2)),(0,1.55,.02),PI)],[s.bn.at((0,1.7,0))],L=NIGHT(expo=1.55),bn=False)
    def r1(s,t,T,W,H):p=(.35,.15);return s.go(t,W,H,'kamra',GR(expo=1.3),[(0,((-.7,-2.7,1.45),(-.05,.1,.70),48,.04))],[('k15',{**khada(t),'lean':.28,'head':(0,-.15,0),'hL':dict(p=(-.10,.42,.74+.05*S_(t*7)),hand='hold',dir=(.2,.7,-.3),z='top'),'hR':dict(p=(.22,.38,.70),hand='hold',dir=(-.3,.6,-.2),z='top')},face('dukhi',eyes='dot',look=(-.3,.5),mouth='line'),p,PI*.5+.55)],[s.stand.at((-.38,-.10,0)),s.bag2.at((-.38,-.10,.42),k=1.05)])
    TD=(8.6,7.95)
    def r2(s,t,T,W,H):
        w=wt('n16','note')-s.t0;h=PI*2-.15;return s.sq(t,W,H,[(0,((7.2,3.6,1.5),(8.5,7.6,1.45),50,-.04))],[('k15',{**khada(t),'hR':dict(world=(8.62,7.70,1.46),hand='flat',dir=(0,1,.4),z='top'),'head':(0,.03,0)},face('dukhi'),(8.22,7.28,.32),PI*2-.55)],L=NIGHT(expo=1.45),sign=3650,under=lambda im:s.note(im) if t>.5 else im)
    def note(s,im):return s.tex(im,s.tasveer('nt',lambda:likhai(['You can have','your pepper back.'],W=900,H=520)),(8.62,7.83,1.50),.62,.36)
    def r3(s,t,T,W,H):return s.note(s.sq(t,W,H,[(0,((8.45,6.95,1.52),(8.62,7.83,1.50),40,.04))],[],L=NIGHT(expo=1.7),free=True))
    def r4(s,t,T,W,H):
        u=min(t/2.2,1);P=[(3.9,-4.3),(1.0,-1.6),(-1.0,.3)];f=u*2;j=min(int(f),1);q=f-j;p=(P[j][0]*(1-q)+P[j+1][0]*q,P[j][1]*(1-q)+P[j+1][1]*q);h=PI*.5-.8;return s.go(t,W,H,'pahari',NIGHT(expo=1.5),[(0,((3.0,-9.2,1.7),(-.2,3.0,2.3),58,.04))],[('k15',{**chal(t*1.2),'head':(0,-.12,0)},face('dukhi'),p,h)],s.chakki_gate(0)+[s.ped(t*.4),s.bag2.at(own(p,h,.34,-.02,.20),Rz(h-PI),.8)])
    def r5(s,t,T,W,H):
        u=min(t/.75,1);o=1.35*(1-E3((t-.75)/.5));A=[('k15',{**chal(t*1.6),'head':(0,-.08,0)},face('dukhi'),(-2.6,1.35+1.0*u),PI*2)] if u<1 else [];return s.go(t,W,H,'pahari',NIGHT(expo=1.5),[(0,((-1.5,-2.6,1.5),(-2.5,2.3,1.35),50,-.03))],A,s.chakki_gate(o)+[s.ped(t*.4)])
    # ------------------------------------------------------------- the town without him
    def s1(s,t,T,W,H):
        w=wt('n17','off')-s.t0;on=t<w;im=s.sq(t,W,H,[(0,((7.0,.6,2.0),(8.5,7.0,3.0),52,.03))],[('mayor',{**khada(t),'hR':dict(p=(.44,.20,1.02),hand='flat',dir=(.8,.2,.2)),'head':(0,.2,0)},face('dukhi',eyes='dot',look=(.2,-.5),mouth='line'),(10.4,5.2),PI*2-.6)],L=NIGHT(expo=1.5),sign=3650 if on else '');x,y=s.px((8.6,6.95,3.5));return G(im,x,y,800,(1.,.80,.60),.55) if on else im
    def s2(s,t,T,W,H):return s.sq(t,W,H,[(0,((.2,-4.4,1.7),(0,.8,1.1),56,-.03))],s.log_(('c0','c1','dent','c2','c5','c4','baker'),[(-2.9,1.1),(-1.9,.7),(-.95,1.1),(.05,.7),(1.05,1.1),(2.0,.7),(3.0,1.1)],f=lambda i:face('dukhi',eyes='dot',look=((-1)**i*.4,.3),mouth='line'),q=lambda i:{**khada(t,i),'head':((-1)**i*.2,-.14,0),'hL':dict(p=(-.10,.24,.74),hand='hold',dir=(.5,.2,.2),z='top'),'hR':dict(p=(.10,.24,.74),hand='hold',dir=(-.5,.2,.2),z='top')}),[s.hel.at((x,y,0),Rz(i),.95) for i,(x,y) in enumerate(((-1.4,-.2),(.6,-.4),(2.2,-.1)))],L=NIGHT(expo=1.5)) if hasattr(s,'hel') else s.s2h(t,T,W,H)
    def s2h(s,t,T,W,H):T=Thing();T.lathe(0,0,0,[(.30,0),(.31,.05),(.27,.19),(.16,.29),(0,.33)],'#e5383b',n=30);T.box(0,0,.02,.10,.60,.30,'#ffffff',bevel=.05);s.hel=T;return s.s2(t,T,W,H)
    def s3(s,t,T,W,H):return s.go(t,W,H,'nai',GR(expo=1.35),[(0,((.4,-2.1,1.45),(-.15,.5,1.2),44,.03))],[('barber',{**khada(t),'head':(0,-.18,0),'hR':dict(p=(.14,.36,.80),hand='hold',dir=(-.8,.3,.5),z='top',over=kainchi(.2)),'hL':dict(p=(-.22,.18,.78))},face('dukhi',eyes='dot',look=(.1,.5),mouth='line'),(-.65,.35),PI-.15)],[s.kn.at((.45,.75,0))])
    def s4(s,t,T,W,H):return s.go(t,W,H,'maidan',NIGHT(expo=1.45),[(0,((10.3,-2.2,1.3),(12.9,2.6,1.05),54,-.03))],[('goal',{**khada(t),'head':(0,-.12,0)},face('dukhi',eyes='dot',look=(.2,.3),mouth='line'),(12.0,2.3),PI*1.5-.35)])
    # ------------------------------------------------------------- Nana comes
    GT=(0,2.90);KM=(-1.35,.55);NM=(.55,.75)
    def mill(s,t,W,H,keys,A,ex=(),o=0.,L=None,**k):return s.go(t,W,H,'chakki',L or GR(expo=1.38),keys,A,s.gate((*s.GT,0),o,'#8a4a2c')+list(ex),**k)
    def km(s,t,q,f,p=None,h=PI*1.5-.62):return ('k15',{**baitha(t,.42),**q},f,p or (-1.55,1.05),h)
    def t1(s,t,T,W,H):
        w=wt('n18','knock')-s.t0;u=t>w;im=s.mill(t,W,H,[(0,((.3,-2.6,1.45),(-.7,1.2,.95),54,.03))],[s.km(t,{'head':(-.6 if u else 0,.02 if u else -.2,0)},face('hairan',eyes='wide',look=(.5,0)) if u else face('dukhi',eyes='dot',look=(0,.4),mouth='line'),h=PI)],[s.bag2.at((-.75,1.35,0),k=.95)]);return im
    def soup(s,p,h,z=.78):return s.sp.at(tuple(own(p,h,-.17,.38,z)),Rz(h-PI),1.05)
    def nn(s,t,p,h,f,q=None,bolt=True):
        """Nana with the pot on the left hand and the bolt in the right one"""
        return ('nana',{**khada(t),'hL':dict(p=(-.18,.40,.84),hand='flat',dir=(.7,.6,.1),z='top'),'hR':dict(p=(.26,.32,.80) if bolt else (.26,.05,.66),hand='flat' if bolt else 'rest',dir=(-.3,.7,.2) if bolt else (0,.3,-1),z='top' if bolt else None),**(q or {})},f,p,h)
    def bol3(s,p,h,k=.72,z=.76):return s.bp.at(tuple(own(p,h,.25,.36,z)),k=k)
    def bhaap(s,p,h,t):return dhund([(own(p,h,-.17+.05*S_(t*2+i*2),.38,1.10+((i*.09+t*.25)%.42)),.036*(1-((i*.09+t*.25)%.42)*1.6)) for i in range(5)],'#ffffff',.42)
    def t2(s,t,T,W,H):p=(.0,2.35);h=PI;return s.mill(t,W,H,[(0,((-.5,-1.2,1.35),(0,2.3,1.12),46,-.04))],[s.nn(t,p,h,face('khush',eyes='dot',mouth='smile'))],[s.soup(p,h,.79),s.bol3(p,h)],o=1.35)
    def t3(s,t,T,W,H):p=(.0,2.2);h=PI;return s.mill(t,W,H,[(0,((.45,.4,1.32),(.08,1.9,.98),44,.05))],[s.nn(t,p,h,face('khush',eyes='closed',mouth='o',k=.3),{'head':(0,-.05,0)})],[s.soup(p,h,.79),s.bol3(p,h),s.bhaap(p,h,t)],o=1.35)
    def t4(s,t,T,W,H):p=(.0,2.2);h=PI;im=s.mill(t,W,H,[(0,((-.50,.05,1.10),(-.16,1.85,.93),38,-.05))],[s.nn(t,p,h,face('dukhi',eyes='dot',look=(-.3,.4),mouth='line'),{'head':(.12,-.12,0)})],[s.soup(p,h,.79),s.bol3(p,h)],o=1.35,free=True);x,y=s.px(own(p,h,.25,.36,.92));return G(im,x,y,330,(1.,.80,.35),.35)
    def two(s,t,W,H,keys,kq,kf,nq,nf,ex=(),soup=True,bolt=True,kn=True,**k):
        """Miku sits on the straw, Nana stands at the right with the pot on the box beside her"""
        p,h=s.NM,PI*.5+.70;A=[('nana',{**khada(t),**({'hR':dict(p=(.10,.34,.80),hand='flat',dir=(-.6,.5,.2),z='top'),'hL':dict(p=(-.12,.34,.80),hand='flat',dir=(.6,.5,.2),z='top')} if bolt else {}),**nq},nf,p,h)]
        if kn:A.append(s.km(t,kq,kf))
        E_=[s.stand.at((.05,-.35,0),k=1.07)] if soup else []
        if soup:E_.append(s.sp.at((.05,-.35,.452)))
        if bolt:E_.append(s.bp.at(tuple(own(p,h,0,.36,.72)),k=.8))
        return s.mill(t,W,H,keys,A,E_+list(ex),**k)
    def u1(s,t,T,W,H):m=s.m('k6');return s.mill(t,W,H,[(0,((-.5,-1.1,1.25),(-1.5,1.0,1.05),44,.05))],[s.km(t,{'lean':-.10,'head':(0,.02,.05*m),'hL':dict(p=(-.17,.42,1.02),hand='stop',dir=(-.1,.5,1),z='top'),'hR':dict(p=(.17,.42,1.02),hand='stop',dir=(.1,.5,1),z='top')},face('dara',**talk(m,'wavy')),h=PI*1.5-.9)])
    def u2(s,t,T,W,H):m=s.m('g1');return s.two(t,W,H,[(0,((.05,-1.3,1.40),(.50,.7,1.20),42,-.04))],{},face('dara'),{'head':(0,-.02,.03*m)},face('normal',eyes='dot',look=(-.2,.2),**talk(m,'smile')),kn=False)
    def u3(s,t,T,W,H):
        j=.012*S_(t*45);return s.naak_lal(s.mill(t,W,H,[(0,((-1.1,-.9,1.2),(-1.5,1.0,1.08),38,.04))],[s.km(t,{'headoff':(j,0,0),'head':(0,.05+.06*t,0),'hL':dict(p=(-.05,.30,1.06),hand='flat',dir=(.7,.2,.6),z='top'),'hR':dict(p=(.05,.30,1.02),hand='flat',dir=(-.7,.2,.6),z='top')},face('dard',eyes='squeeze' if t<1. else 'half',mouth='wavy'),h=PI-.15)]),'k15') if False else s.mill(t,W,H,[(0,((-1.1,-.9,1.2),(-1.5,1.0,1.08),38,.04))],[s.km(t,{'headoff':(j,0,0),'head':(0,.02+.08*t,0),'hL':dict(p=(-.17,.30,.86),hand='fist',dir=(.3,.2,1)),'hR':dict(p=(.17,.30,.86),hand='fist',dir=(-.3,.2,1))},face('dard',mouth='wavy') if t<1. else face('hairan',eyes='half',mouth='o',k=.9),h=PI-.15)])
    def u4(s,t,T,W,H):
        w=at('k7')+.16-s.t0;a=math.exp(-3*max(t-w,0));b=t>w;return s.two(t,W,H,[(0,((-.3,-2.9,1.35),(-.45,.8,.95),50,-.03))],{'lean':.40*a if b else -.15,'head':(0,-.25*a if b else .2,0),'hL':dict(p=(-.30,-.02,.70),hand='fist'),'hR':dict(p=(.30,-.02,.70),hand='fist')},face('dard',mouth='shout',k=1.) if b and t<w+.35 else face('hairan',eyes='half' if not b else 'wide',mouth='o',k=.5),{},face('normal',eyes='dot',mouth='line'))
    def u5(s,t,T,W,H):return s.two(t,W,H,[(0,((.1,-3.0,1.7),(-.4,.9,1.05),54,.03))],{'head':(.5*S_(t*3.4),.18,0),'hL':dict(p=(-.17,.30,.86),hand='fist',dir=(.3,.2,1)),'hR':dict(p=(.17,.30,.86),hand='fist',dir=(-.3,.2,1))},face('hairan',eyes='wide',look=(.5*S_(t*3.4),-.5),mouth='o',k=.4),{},face('khush',eyes='dot',mouth='smirk'))
    def u6(s,t,T,W,H):return s.mill(t,W,H,[(0,((.35,-1.55,.95),(.05,-.35,.60),34,-.04))],[],[s.stand.at((.05,-.35,0),k=1.07),s.sp.at((.05,-.35,.452)),dhund([((.05+.05*S_(t*2+i*2),-.35,.78+((i*.09+t*.25)%.42)),.036*(1-((i*.09+t*.25)%.42)*1.6)) for i in range(5)],'#ffffff',.42)])
    # ------------------------------------------------------------- the truth
    def v1(s,t,T,W,H):m=s.m('g2');return s.two(t,W,H,[(0,((-.05,-1.6,1.38),(.48,.7,1.12),44,.03))],{},face('normal'),{'head':(.05,-.05,.04*m)},face('dukhi',eyes='dot',look=(-.3,.1),**talk(m)),kn=False)
    def v2(s,t,T,W,H):
        m=s.m('g2');im=s.two(t,W,H,[(0,((-.02,-1.25,1.18),(.38,.6,1.02),38,-.03))],{},face('normal'),{'head':(.0,-.20,.02*m)},face('dukhi',eyes='dot',look=(-.1,.6),**talk(m)),kn=False,free=True);x,y=s.px(own(s.NM,PI*.5+.7,0,.36,.92));return G(im,x,y,300,(1.,.80,.35),.35)
    ICE=dict(p=(.17,.34,.98),hand='hold',dir=(-.05,.25,1),z='top',over=aiskareem())
    YD=dict(mul=(1.06,.98,.80))
    def v3(s,t,T,W,H):return s.naak_lal(s.sq(t,W,H,[(0,((.9,-5.0,1.0),(.2,1.5,2.0),60,.03))],[('nana',{**khada(t),'hip':(0,0,-.26),'fL':dict(p=(-.13,.16,0)),'fR':dict(p=(.13,-.04,0)),'lean':.20,'head':(.1,-.05,0),'hL':dict(p=(-.12,.40,.80),hand='flat',dir=(.2,1,.2),z='top'),'hR':dict(p=(.16,.40,.76),hand='flat',dir=(-.2,1,.2),z='top')},face('dukhi',eyes='dot',look=(-.4,.2),mouth='o',k=.3),(.55,-1.3),PI*.5+.45),('k5',{**khada(t),'head':(0,.05,.04*S_(t*18)),'hL':dict(p=(-.13,.24,1.02),hand='fist',dir=(.4,.1,1),z='top'),'hR':dict(p=(.13,.24,1.02),hand='fist',dir=(-.4,.1,1),z='top')},face('rona'),(-.35,-1.4),PI*1.5-.75)],L=look('subah',**s.YD),tw='up'),'k5')
    def v4(s,t,T,W,H):m=s.m('g2');return s.naak_lal(s.sq(t,W,H,[(0,((.1,-4.0,1.05),(.1,-1.3,.92),46,-.03))],[('nana',{**khada(t),'lean':.15,'head':(.15,-.12,0),'hL':dict(p=(-.30,.10,.66),hand='rest'),'hR':dict(p=(.18,.40,.90),hand='flat',dir=(.3,.8,.1))},face('khush',eyes='happy',mouth='smile'),(.60,-1.2),PI-.2),('k5',{**khada(t),'head':(-.2,.1,0),'hR':s.ICE},face('khush',eyes='happy',mouth='smile'),(-.20,-1.3),PI+.1)],L=look('subah',**s.YD),tw='up'),'k5')
    def w1(s,t,T,W,H):m=s.m('k8');return s.mill(t,W,H,[(0,((-1.0,-.9,1.2),(-1.5,1.0,1.06),38,.03))],[s.km(t,{'head':(-.1,.0,.04*m)},face('hairan',eyes='dot',look=(.4,-.1),**talk(m,'o')),h=PI*1.5-.95)])
    def w2(s,t,T,W,H):
        m=s.m('g3');w=wt('g3','it',2)-s.t0;return s.two(t,W,H,[(0,((-.3,-1.6,1.35),(.10,.8,1.02),48,-.03))],{'head':(-.1,.06,0)},face('dukhi',eyes='dot',look=(.4,-.2),mouth='o',k=.2),{'head':(0,-.05 if t<w else -.20,.03*m)},face('dukhi',eyes='dot',look=(-.3,.1 if t<w else .5),**talk(m,'line')))
    def w3(s,t,T,W,H):m=s.m('k9');return s.mill(t,W,H,[(0,((-1.25,-.7,1.15),(-1.5,1.0,1.08),36,-.03))],[s.km(t,{'lean':.12,'head':(-.1,.03,.06*m)},face('gussa',eyes='cry',**talk(m,'frown')),h=PI*1.5-.95)])
    def x1(s,t,T,W,H):m=s.m('g4');return s.two(t,W,H,[(0,((.05,-1.25,1.36),(.50,.7,1.16),42,.03))],{},face('dukhi'),{'head':(-.05,-.06,.03*m)},face('dukhi',eyes='dot',look=(-.2,.2),**talk(m)),kn=False)
    def x2(s,t,T,W,H):
        m=s.m('g4');return s.naak_lal(s.go(t,W,H,'ghar',GR(expo=1.25),[(0,((.9,-2.9,1.45),(1.5,.9,.95),50,-.03))],[('nana',{**khada(t),'hip':(0,0,-.26),'fL':dict(p=(-.13,.16,0)),'fR':dict(p=(.13,-.04,0)),'lean':.20,'head':(0,-.02,0),'hL':dict(p=(-.30,.36,.74),hand='flat',dir=(.6,.6,.2)),'hR':dict(p=(.30,.36,.74),hand='flat',dir=(-.6,.6,.2))},face('dukhi',eyes='dot',look=(-.3,.3),mouth='line'),(1.95,1.0),PI*.5+.5),('k5',{**khada(t),'head':(0,-.18,0),'hL':dict(p=(-.12,.26,.80),hand='fist',dir=(.4,.2,.6),z='top'),'hR':dict(p=(.12,.26,.80),hand='fist',dir=(-.4,.2,.6),z='top')},face('dukhi',eyes='cry',mouth='frown'),(1.20,.85),PI*1.5-.7)]),'k5')
    def x3(s,t,T,W,H):
        return s.sq(t,W,H,[(0,((-.2,-4.3,1.15),(0,-.6,.95),50,.03))],[('k5',{**khada(t),'hR':s.ICE,'hL':dict(p=(-.22,.24,.95),hand='hold',dir=(0,.3,1),z='top',over=cheez('balla') if False else aiskareem((.6,.86,1.)))},face('khush',eyes='happy',mouth='open',k=.5),(0,-1.1),PI),('c2',{**khada(t),'lean':.25,'head':(0,-.1,0),'hL':dict(p=(-.12,.46,.86),hand='open',dir=(0,1,.3),z='top')},face('khush',eyes='dot',mouth='grin'),(-1.15,-.7),PI*1.5-.5),('c5',{**khada(t),'lean':.25,'head':(0,-.1,0),'hR':dict(p=(.12,.46,.86),hand='open',dir=(0,1,.3),z='top')},face('khush',eyes='dot',mouth='grin'),(1.15,-.7),PI*.5+.5),('baker',taali(t),face('khush',mouth='smile'),(.2,.9),PI)],L=look('subah',**s.YD))
    def x4(s,t,T,W,H):
        m=s.m('g4');w=wt('g4','one')-s.t0;return s.two(t,W,H,[(0,((.15,-.9,1.30),(.48,.7,1.20),38,-.02))],{},face('dukhi'),{'head':(.0,-.10,.03*S_(t*9))},face('dukhi',eyes='cry',look=(-.1,.3),**talk(m,'wavy')),kn=False)
    def y1(s,t,T,W,H):
        n=int(min(3650,3650*(t/1.5)));im=s.two(t,W,H,[(0,((.2,-3.1,2.1),(-.3,.9,.95),56,.02))],{'head':(0,-.15,0)},face('dukhi',eyes='dot',look=(.2,.4),mouth='line'),{'head':(0,-.22,0)},face('dukhi',eyes='closed',mouth='line'));return neem(im,f'{n:,} DAYS',960,165,520,t,bg=(52,34,96))
    def y2(s,t,T,W,H):return s.mill(t,W,H,[(0,((-.8,-1.2,1.25),(-1.4,1.0,1.05),42,.03))],[('k15',{**khada(t),'hL':dict(p=(-.26,.06,.70),hand='fist'),'hR':dict(p=(.26,.06,.70),hand='fist'),'head':(0,.02,.02*S_(t*20))},face('gussa',eyes='cry',mouth='grit'),(-1.25,.55),PI*1.5-.75)])
    def y3(s,t,T,W,H):return s.two(t,W,H,[(0,((-.2,-2.7,1.40),(-.25,.7,1.05),50,-.03))],{},face('dukhi'),{'head':(0,-.05,0)},face('dukhi',eyes='cry',look=(-.4,.1),mouth='wavy'),kn=False,ex=()) if False else s.y3_(t,W,H)
    def y3_(s,t,W,H):
        p,h=s.NM,PI*.5+.70;return s.mill(t,W,H,[(0,((-.2,-2.7,1.40),(-.20,.7,1.08),50,-.03))],[('nana',{**khada(t),'hR':dict(p=(.10,.34,.80),hand='flat',dir=(-.6,.5,.2),z='top'),'hL':dict(p=(-.12,.34,.80),hand='flat',dir=(.6,.5,.2),z='top')},face('dukhi',eyes='cry',look=(-.4,.1),mouth='wavy'),p,h),('k15',{**khada(t),'hL':dict(p=(-.28,.26+.06*S_(t*4),.92),hand='open',dir=(-.1,1,.3)),'hR':dict(p=(.28,.26+.06*S_(t*4),.92),hand='open',dir=(.1,1,.3)),'head':(0,.02,0)},face('dukhi',eyes='cry',look=(.3,0),mouth='frown'),(-1.0,.60),PI*1.5-.6)],[s.bp.at(tuple(own(p,h,0,.36,.72)),k=.8)])
    def hil(s,t,W,H,keys,f1,f2,k=1.):
        r=np.random.default_rng(3);D=tukde([((r.uniform(-3,3),r.uniform(-1,2.5),2.9-((t*2.6+i*.31)%2.9)),(.045,.045,.045),(i,i*2,0)) for i in range(26)],('#cdb48e','#a8713f'));p,h=s.NM,PI*.5+.70;im=s.mill(t,W,H,keys,[('nana',{**khada(t),'hR':dict(p=(.10,.34,.80),hand='flat',dir=(-.6,.5,.2),z='top'),'hL':dict(p=(-.12,.34,.80),hand='flat',dir=(.6,.5,.2),z='top')},f2,p,h),('k15',{**khada(t),'hL':dict(p=(-.40,.10,.92),hand='open',dir=(-.7,0,.3)),'hR':dict(p=(.40,.10,.92),hand='open',dir=(.7,0,.3)),'fL':dict(p=(-.18,0,0)),'fR':dict(p=(.18,0,0))},f1,(-1.0,.60),PI*1.5-.8)],[s.bp.at(tuple(own(p,h,0,.36,.72+.02*abs(S_(t*30)))),k=.8),D]);return s.hilao(im,t,k)
    def hilao(s,im,t,k=1.):H,W=im.shape[:2];M=cv2.getRotationMatrix2D((W/2,H/2),.5*k*S_(t*37),1.03);M[0,2]+=W*.004*k*S_(t*53);M[1,2]+=H*.010*k*S_(t*61);return cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    def y4(s,t,T,W,H):return s.hil(t,W,H,[(0,((-.1,-2.9,1.5),(-.2,.8,1.10),56,.05))],face('hairan',eyes='wide',look=(0,.4),mouth='o'),face('hairan',eyes='wide',mouth='o',look=(0,.3)),min(1,t*1.5))
    def y5(s,t,T,W,H):m=s.m('k10');return s.hil(t,W,H,[(0,((-.75,-1.2,1.25),(-1.0,.6,1.10),44,-.05))],face('hairan',eyes='wide',**talk(m,'o')),face('normal'),.8)
    def y6(s,t,T,W,H):m=s.m('g5');return s.hil(t,W,H,[(0,((.0,-1.1,1.30),(.50,.7,1.16),42,.04))],face('hairan'),face('gussa',eyes='dot',look=(-.2,-.2),**talk(m)),.6)
def panna_l(W=700,H=900):
    im=np.full((H,W,3),(255,248,230),np.uint8);[cv2.line(im,(60,y),(W-70 if (y//58)%5 else W-260,y),(214,200,176),9,cv2.LINE_AA) for y in range(130,H-80,58)];return im

MUSIC=dict(raag='kafi',sa=52,tempo=108,seed='town2',motif=[(0,.5),(3,.5),(7,.5),(5,.5),(3,1),(2,.5),(0,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.2,fade_out=.9)
def music(M):
    A=at;w=wt;M.bed('jeet',0,A('n2')-.2,.50,.70);M.bed('udaas',A('n2'),A('n3')-.2,.35,.50);M.bed('masti',A('n3'),A('n4')-.2,.45,.70);M.bed('rahasya',A('n4'),A('n5')-.2,.30,.45);M.bed('pyaar',A('n5'),A('n6')-.2,.40,.60);M.bed('masti',A('n6'),w('n6','the',1)-.1,.45,.65);M.bed('jung',w('n6','the',1),A('m3')-.1,.55,.75)
    M.bed('rahasya',A('n7'),A('k2')-.1,.30,.40);M.bed('jeet',A('k2')-.05,A('n9')-.2,.60,.85);M.bed('pyaar',A('n9'),A('n10')-.1,.35,.50);M.bed('rahasya',A('n10')+1.2,A('n11')-.2,.25,.40);M.bed('rahasya',A('n11'),A('n13')-.2,.40,.60);M.hit(w('n11','miku')-.03,.4);M.bed('tanav',A('n13'),A('n14')-.2,.40,.60);M.bed('tanav',A('n14'),A('k5')-.2,.45,.75);M.hit(w('n14','run')-.03,.6)
    M.bed('udaas',A('k5'),A('n16')-.2,.40,.65);M.motif('musicbox',w('n15','now')-.05,2,.6,48,A('n16')-.2,1);M.bed('udaas',A('n16'),A('n18')-.2,.40,.60);M.bed('rahasya',A('n18'),A('k7')-.1,.35,.55);M.bed('pyaar',A('g2'),A('g3')-.2,.35,.50);M.bed('udaas',A('g3'),A('n22')-.2,.35,.60);M.motif('musicbox',w('g4','so',2)-.05,2,.6,46,A('n21'),1);M.bed('udaas',A('n22'),w('n22','and')-.1,.35,.50);M.bed('jung',w('n22','and'),_L['g5'][1],.55,.90);M.hit(_L['g5'][1]+.05,.8)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];steps=lambda t0,n,d,g=.24,s_='concrete':[A_(f'footstep_{s_}_00{i%3}',t0+d*i,g) for i in range(n)]
    steps(.15,4,.42);A_('ding-1',w('n1','three')-.15,.40);A_('swish-medium',w('n1','the')-.1,.18);steps(w('n1','won',1),7,.18,.24,'grass');A_('applause-1',w('n1','race')-.05,.24);A_('impactWood_light_000',w('n1','game')+.05,.44);A_('pencil-1',w('n1','spelled')-.05,.40);A_('applause-1',w('n1','k')-.1,.26)
    A_.amb('wind-1',a('n2'),e('n2'),.12);A_('impactMetal_light_000',w('n2','because')-.05,.30);A_('shimmer-short-soft',w('n2','lose')-.05,.26)
    A_('car_horn-1',a('n3')-.1,.26);A_.amb('generator-1',a('n3'),w('n3','a',2),.10);A_('doorClose_000',w('n3','a',2)-.1,.36);A_('impactPlank_medium_000',w('n3','a',3)-.1,.38);A_('sting-warm-short',w('n3','girl')-.05,.26);A_('gasp-1',w('n3','and',2),.30);A_('swish-hard',w('n3','nobody'),.22)
    A_('footstep_concrete_001',a('m1')-.05,.34);A_('sting-playful-short',w('m1',"you're")-.1,.24);A_('gasp-2',a('n4')-.05,.46);A_('impact-deep-soft',a('n4')+.05,.40);A_('sting-minimal-short',a('k1')-.05,.22)
    A_('heartbeat-1',a('n5')+.2,.30);A_('whoosh-fast-soft',w('n5','so')-.05,.30);A_('impactPlank_medium_001',w('n5','so')+.48,.40);A_('shimmer-medium-bright',w('n5',"it's")-.05,.36)
    A_('pop-1',w('n6','mia')-.05,.30);A_('porcelain-1',w('n6','cookie')-.05,.34);A_('swish-medium',w('n6','fist')-.1,.28);[A_('impactSoft_medium_00%d'%(i%2),w('n6',q)-.03,.44,0,1.+.08*i) for i,q in enumerate(('rock','paper','scissors'))]
    for q in(1,2):A_('whoosh-fast-soft',w('n6','the',q)-.12,.30);steps(w('n6','the',q),9,.15,.28)
    A_('impactSoft_heavy_000',w('n6',"they're")+.45,.44);A_('slap-1',w('m3','beats')-.05,.26);A_('ding-2',w('m3','win')-.05,.36);A_('swish-soft',a('n7')-.1,.18);A_('swish-soft',w('n7','you',2)-.1,.18)
    A_('shimmer-medium-sparkle',w('k2','lost',1)-.05,.34);A_('firework-1',w('k2','everybody')-.05,.30);steps(a('n8'),10,.21);A_('gasp-3',a('n8')+.6,.24);A_('impactWood_medium_000',w('n8','sit')+.05,.40);[A_('pop-1',w('n8','and')+.1+.17*i,.24,(i%3-1)*.3,1.+.03*i) for i in range(12)];A_('laugh-1',w('n8',"it's")-.05,.24);A_.amb('crickets-1',a('n9')-.3,e('n12'),.07)
    A_('drawKnife1',a('n9'),.0001);A_('cork' if False else 'pop-2',a('k3')-.1,.20);A_('clock_tick-1',w('k3','clock')-.05,.30);A_('sting-playful-short',e('k3')+.05,.24);A_('crickets-2',a('n10')+.1,.44);A_('crow-1',w('n10','wait')+.1,.32);[A_('clock_tick-2',w('n10','because')+.5*i,.26) for i in range(4)]
    A_('handleSmallLeather',a('m4')+.4,.36);A_('bookPlace1',a('n11')-.05,.56);A_('impactWood_light_001',a('n11'),.30);A_('bookFlip2',w('n11','four')-.05,.40);A_('impact-deep-soft',w('n11','how')-.05,.40)
    A_('bookOpen',a('n12')-.08,.50);A_('page_turn-1',w('n12','page',2)-.10,.50);A_('page_turn-2',a('m5')-.12,.44);A_('page_turn-1',a('n13')-.12,.50);A_('whoosh-slow-soft',w('n13','do')-.12,.28);A_('squish-2',w('n13','do')+.4,.22);A_('heartbeat-2',w('n13','they'),.32)
    A_('page_turn-2',a('n14')-.12,.50);A_('foley-paper-slide',w('n14','photo')-.05,.30);A_('whoosh-slow-medium',w('n14','the',2)-.1,.28);A_('impact-deep-soft',w('n14','he')-.03,.46);A_('impact-deep-firm',w('n14','run')-.03,.62)
    [A_('camera' if False else 'impact-medium-soft',w('n15','every',i)-.08,.42) for i in(1,2,3)];A_.amb('wind-2',w('n15','it',1),e('n15'),.10);A_('gasp-1',w('n15','afraid')-.05,.26);A_('heartbeat-1',w('n15','now')-.05,.40);A_('heartbeat-1',w('n15','now')+1.0,.40)
    A_('zipper-1',w('n16','pack')-.05,.44);A_('foley-paper-touch',w('n16','leave')+.1,.40);A_('foley-paper-slide',w('n16','you',3)-.05,.28);A_.amb('wind-1',w('n16','and'),e('n17'),.13);A_('owl-1',w('n16','hill'),.28);steps(w('n16','and'),8,.40,.22,'grass');A_('creak3',w('n16','up',2)+.5,.36);A_('doorClose_001',w('n16','up',2)+1.05,.50)
    A_('lever-1',w('n17','off')-.05,.60);A_('bass-sub-drop-short',w('n17','off'),.28);A_('crickets-3',w('n17','nobody'),.24);A_('scissors-1',w('n17','scissors')-.1,.30);A_('wind-3',w('n17','net')-.6,.20)
    [A_('impactWood_medium_00%d'%(i%2),w('n18','knock')-.35+.22*i,.60) for i in range(3)];A_('doorOpen_000',w('n18',"it's")-.05,.50);A_('bubbles-1',w('n18','soup')-.1,.24);A_('impactMetal_light_001',w('n18','bolt')-.05,.44);A_('shimmer-short-soft',w('n18','bolt'),.24)
    A_('gasp-2',a('k6')-.15,.28);A_('breath-1',a('n19')+.3,.50);A_('impact-medium-firm',a('k7')+.14,.40);A_('dust' if False else 'crickets-2',a('n20')+.2,.36);A_('porcelain-2',w('n20','soup')-.05,.34);A_('sting-minimal-long',a('g2')-.1,.18)
    A_('clock_tick-1',w('g2','clock')-.05,.36);[A_('clock_tick-1',w('g2','one')-.1+.5*i,.26) for i in range(3)];A_('wrench-1',w('g2','tighten')-.05,.36);A_('whoosh-slow-soft',w('g2','and',1)-.15,.30);A_.amb('bird-1',w('g2','and',1),e('g2'),.05);A_('shimmer-short-sparkle',w('g2','ice')-.05,.30)
    A_('impact-deep-soft',a('g3')-.05,.36);A_('heartbeat-2',w('g3','me')-.4,.34);A_('sting-minimal-short',a('k9')-.1,.20);A_('whoosh-slow-soft',w('g4','but')-.12,.24);A_('whoosh-slow-soft',w('g4','and',2)-.12,.24);A_('shimmer-short-soft',w('g4','smiling')-.05,.28);A_('heartbeat-1',w('g4','one')-.05,.36)
    [A_('clock_tick-2',a('n21')+.12*i,.26,0,1.+.02*i) for i in range(13)];A_('impact-deep-soft',w('n21','one-more-days')-.05,.36);A_('bass-rumble-long',w('n22','and')-.05,.60);A_('ground_slam-2',w('n22','shake')-.05,.44);[A_('impactMining_00%d'%(i%2),w('n22','and')+.4+.45*i,.32,(i%3-1)*.5) for i in range(7)];A_('bass-rumble-medium',a('k10')-.05,.46);A_('roar-2',a('g5')+.3,.24);A_('cinematic-slam-big',e('g5')+.05,.60)

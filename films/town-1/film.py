import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('town_shared','pizza_shared','watchman_shared')]
from tw import *
import script
at,wt,_L=setup_t(_D);LINES=script.lines(1);NAAM='town-1'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','terrified')),('a3',W_('n1','and')),('b1',at('n2',-.15)),('b2',W_('n2','with')),('b3',W_('n2','and',1)),('b4',W_('n2','and',2)),
 ('c1',at('n3',-.15)),('c2',W_('n3','a')),('c3',W_('n3','three')),('c4',W_('n3','in')),('c5',at('k2',-.12)),('d1',at('n4',-.12)),('d2',W_('n4','look')),('d3',W_('n4','then')),('d4',at('y1',-.15)),('d5',W_('y1','another')),
 ('e1',at('n5',-.15)),('e2',W_('n5','the')),('e3',W_('n5','and')),('f1',at('y2',-.12)),('f2',W_('y2','rule',2)),('f3',W_('y2','and')),('f4',W_('y2','makes')),
 ('g1',at('n6',-.15)),('g2',W_('n6','no',2)),('g3',W_('n6','no',3)),('g4',W_('n6','and')),('g5',W_('n6','days')),
 ('h1',at('n7',-.15)),('h2',W_('n7','so')),('h3',W_('n7','and',2)),('h4',W_('n7','one')),('i1',at('n8',-.15)),('i2',W_('n8','your')),('i3',W_('n8','but')),('i4',W_('n8','opens')),('i5',at('k3',-.12)),
 ('j1',at('n9',-.15)),('j2',W_('n9','the')),('j3',W_('n9','he')),('j4',W_('n9','and')),('j5',at('s1',-.15)),('k1',at('n10',-.15)),('k2',W_('n10','from')),('k3',W_('n10','with')),
 ('l1',at('n11',-.15)),('l2',W_('n11','it',1)),('l3',W_('n11','it',2)),('l4',W_('n11','so')),('l5',W_('n11','puts')),('l6',W_('n11','and')),('l7',at('r1',-.15)),
 ('m1',at('n12',-.15)),('m2',W_('n12','the',1)),('m3',W_('n12','the',2)),('m4',W_('n12','and')),('o1',at('n13',-.15)),('o2',W_('n13','your')),('o3',W_('n13','she')),('o4',W_('n13','toasters')),('o5',W_('n13','trucks')),('o6',W_('n13','and')),('p1',at('k4',-.12)),('p2',at('g1',-.15)),
 ('q1',at('n14',-.12)),('q2',W_('n14',"it's")),('r1_',at('n15',-.15)),('r2_',W_('n15','a')),('r3_',at('g2',-.12)),('r4_',W_('g2','one')),('r5_',W_('g2','and')),
 ('u1',at('n16',-.15)),('u2',W_('n16','they')),('u3',W_('n16','and',2)),('u4',at('k5',-.12)),('u5',at('y3',-.12)),('v1',at('n17',-.15)),('v2',W_('n17','every')),('v3',W_('n17',"we're")),('v4',W_('n17','and')),
 ('w1',at('n18',-.15)),('w2',W_('n18','and')),('w3',W_('n18','in')),('w4',W_('n18',"they've")),('x1',at('n19',-.15)),('x2',W_('n19','they',2)),('x3',W_('n19','and')),('x4',W_('n19','nobody')),('x5',W_('n19','nobody',2)),
 ('y1',at('k6',-.15)),('z1',at('n20',-.15)),('z2',W_('n20','she',1)),('z3',W_('n20','and')),('z4',W_('n20','she',3))]
END_=round(_L['n20'][1]+.45,2)
SH=todo(SH,END_,_D)
ALL=B10+('mayor','barber','goal','dent','baker')
ICE=dict(p=(.17,.34,.98),hand='hold',dir=(-.05,.25,1),z='top',over=aiskareem())
ICE2=dict(p=(-.17,.34,.98),hand='hold',dir=(.05,.25,1),z='top',over=aiskareem((.60,.86,1.)))
DS=[(-2.9,.9),(-1.75,1.3),(-.55,1.0),(.75,1.25),(1.95,.95),(3.1,1.35),(-3.7,2.2),(-2.3,2.5),(-1.1,2.3),(.1,2.6),(1.4,2.35),(2.6,2.6),(3.9,2.4)]
CR=('c1','c0','mayor','c2','barber','c5','goal','c4','baker','c3','dent','c6','c8')
class Kahani(TB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();T=Thing();T.box(0,0,0,1.0,.26,.05,'#a8713f','wood',.012);[T.box(q*.36,.05,-.14,.05,.14,.14,'#8a5a3c','wood',.01) for q in(-1,1)];s.takh=T
        T=Thing();T.box(0,0,.45,5.2,2.1,2.1,'#ffc21a',bevel=.18);T.box(0,-1.055,1.45,4.7,.02,.75,'#bfe4ff',bevel=.02);T.box(0,-1.06,1.0,5.0,.02,.10,'#33304a',bevel=0);[T.box(-2.0+i*.8,-1.07,1.42,.07,.02,.80,'#ffc21a',bevel=0) for i in range(6)];[T.cyl(x,-1.12,.42,.42,.28,'#33304a',axis='y',n=26,bevel=.05) for x in(-1.6,1.6)];[T.cyl(x,-1.15,.42,.20,.04,'#cfd6e2',axis='y',n=18) for x in(-1.6,1.6)];T.box(2.0,-1.075,.62,.78,.03,1.72,'#8fd0ff',bevel=.03);s.bas=roshan(T,.2)
        T=Thing();T.box(0,0,0,.34,.20,.22,'#e5533d',bevel=.05);[T.box(0,q*.045,.205,.24,.035,.02,'#2a2340',bevel=0) for q in(-1,1)];T.box(.185,0,.12,.04,.06,.03,'#33304a',bevel=.01);[T.box(0,q*.045,.16,.20,.025,.14,'#e8b26a',bevel=.02) for q in(-1,1)];s.tos=roshan(T,.3)
        T=Thing();T.cyl(0,0,.24,.22,.10,'#8a5a3c',axis='y',n=30,bevel=.02);T.cyl(0,-.045,.24,.185,.05,'#fff6dc',axis='y',n=30,em=.15);T.tube([(0,-.075,.24),(0,-.075,.37)],.012,'#33304a',5);T.tube([(0,-.075,.24),(.08,-.075,.20)],.012,'#33304a',5);[T.ball(q*.13,0,.02,.03,'#8a5a3c',sub=2) for q in(-1,1)];s.gha=roshan(T,.3)
        s.gl2=gate_goal();s.hel=Thing();s.hel.lathe(0,0,0,[(.30,0),(.31,.05),(.27,.19),(.16,.29),(0,.33)],'#e5383b',n=30);s.hel.box(0,0,.02,.10,.60,.30,'#ffffff',bevel=.05);roshan(s.hel,.3);return P
    KP=(0,-1.3)
    # ------------------------------------------------------------- hook
    def a1(s,t,T,W,H):
        y=1.2-1.05*t;q=[(-1.5,.4),(1.55,.5),(-2.0,-.6),(2.1,-.7),(-1.35,1.7),(1.4,1.8),(-2.9,1.1),(3.0,1.2)]
        return s.sq(t,W,H,[(0,((.5,-6.2,1.5),(0,0,1.0),52,.03))],[('k15',chal(t*1.3),face('khush',eyes='happy',mouth='open',k=.4),(0,y),PI)]+[(n,haath_hilao(t+i,'LR'[i%2]),face('khush',mouth='smile'),p,PI*1.5-.3 if p[0]<0 else PI*.5+.3) for i,(n,p) in enumerate(zip(('mayor','barber','c2','c5','c0','c1','baker','c8'),q))])
    def a2(s,t,T,W,H):
        y=-1.3-.7*t;return s.sq(t,W,H,[(0,((-.6,-4.4,1.5),(.1,1.,.95),56,-.05))],[('k15',chal((t+2)*1.3),face('khush',eyes='happy',mouth='smile'),(0,y),PI)]+s.log_(('mayorH','barberH','c2H','c5H','c0H','c1H','bakerH','c8H'),[(-1.5,.4),(1.55,.5),(-2.4,-.1),(2.5,-.2),(-.75,1.5),(.8,1.6),(-2.9,1.4),(3.0,1.5)],f=face('dara'),q=lambda i:jhuk(t,i)))
    def a3(s,t,T,W,H):
        u=t>.95;return s.sq(t,W,H,[(0,((.25,-3.1,1.42),(.05,0,1.18),46,.04))],[('k15',{**khada(t),'head':(.9*E3((t-.25)/.25)*(1-E3((t-.95)/.25)),.03,0)},face('normal',eyes='dot',look=(.6 if .3<t<1. else 0,0),mouth='o' if t<1.1 else 'smile',k=.4),(0,-.6),PI)]+[(n,{**khada(t,i)},face('khush',eyes='wide',mouth='grin',sweat=1,look=(.8 if p[0]<0 else -.8,0)),p,PI) for i,(n,p) in enumerate(zip(('mayorH','barberH','c5H','c2H'),((-1.15,.9),(1.15,.95),(2.2,1.3),(-2.25,1.4))))])
    # ------------------------------------------------------------- five
    def b1(s,t,T,W,H):return s.naak_lal(s.sq(t,W,H,[(0,((3.4,-7.4,.75),(.4,4.,3.3),68,.06))],[('k5',{**khada(t),'hR':ICE},face('khush'),(1.0,-2.4),PI-.2)]+s.log_(('c0','c5','mayor','c3','c2','barber'),[(-2.6,.6),(3.4,.4),(-1.0,2.0),(5.0,1.2),(4.4,2.4),(-4.4,1.2)],f=face('khush'),t=t),tw='up'),'k5')
    def b2(s,t,T,W,H):
        u=.5+.5*S_(t*6);return s.naak_lal(s.sq(t,W,H,[(0,((.55,-3.3,1.05),(.05,-1.2,.92),42,-.04))],[('k5',{**khada(t),'head':(.05,-.05,.05*S_(t*5)),'hR':{**ICE,'p':(.10,.34,1.06+.05*u)}},face('khush',eyes='happy',mouth='tongue' if u>.4 else 'open',k=.4),(0,-1.3),PI)],tw='up'),'k5')
    def b3(s,t,T,W,H):
        im=s.naak_lal(s.sq(t,W,H,[(0,((-.45,-2.75,1.0),(.02,-1.2,.95),38,.05))],[('k5',{**khada(t),'hip':(.008*S_(t*40),0,0),'head':(0,-.03,.03*S_(t*20)),'hR':ICE},face('thaka',mouth='wavy'),(0,-1.3),PI)],tw='up'),'k5',1.15);return im
    def b4(s,t,T,W,H):
        w=at('k1')+.56-s.t0;return s.naak_lal(s.sq(t,W,H,[(0,((.2,-3.5,.95),(0,-1.2,.92),44,-.04))],[('k5',{**ck(t,w,1.,.9),'hR':{**ICE,'p':(.26,.26,.86)}},cf(t,w),(0,-1.3),PI)],tw='up'),'k5')
    def c1(s,t,T,W,H):
        w=wt('n3','falls')-s.t0;a=1.42*inn((t-w+.45)/.95,2.3);im=s.sq(t,W,H,[(0,((1.5,-5.6,.55),(.1,5,3.5),70,.05))],[('k5',{**khada(t),'hR':ICE},face('normal',eyes='dot',look=(.1,0),mouth='o',k=.3),(.55,-1.2),PI)],[s.gard((0,14,0),t-w-.5,20,5.,1.8)],tw=('fall',a) if a<1.4 else 'malba',shake_=.10 if t>w+.45 else 0.);return s.naak_lal(im,'k5')
    def c2(s,t,T,W,H):
        a=.25+.65*min(t/1.0,1)**1.8;return s.sq(t,W,H,[(0,((-7.0,1.,.9),(-.3,14.5,7.2),68,-.10))],[],[s.gard((0,13.2,.2),.4+t,14,3.6,1.1)],tw=('fall',a),shake_=.07)
    def c3(s,t,T,W,H):return s.sq(t,W,H,[(0,((-1.5,-5.6,1.7),(0,8,1.8),62,.05))],s.log_(('c0','mayor','c5','barber'),[(-3.2,1.0),(-1.6,1.5),(2.4,1.2),(3.8,.9)],f=face('hairan'),q=chaunk(t),h=lambda i:PI*2+.2 if i<2 else PI*2-.2),[s.gard((0,11.5,0),.12+t*.8,26,6.5,2.2)],tw='malba',shake_=.12)
    def c4(s,t,T,W,H):return s.naak_lal(s.sq(t,W,H,[(0,((.1,-5.4,1.15),(0,4.,1.5),56,-.03))],[('k5',{**khada(t),'hR':ICE},face('hairan',eyes='wide',mouth='line',look=(0,.1)),(0,-1.5),PI)],[s.gard((0,11.5,0),1.4+t*.7,20,6.5,1.9)],tw='malba'),'k5')
    def c5(s,t,T,W,H):m=s.m('k2');return s.naak_lal(s.sq(t,W,H,[(0,((-.35,-3.0,1.05),(.02,-1.2,.95),40,.04))],[('k5',{**khada(t),'head':(.1,.05,.08),'hR':ICE},face('soch',eyes='dot',look=(0,-.2),**talk(m,'line')),(0,-1.3),PI)],tw='malba'),'k5')
    def log5(s,t,h,f,ex=0.,A=(),keys=None,W=0,H=0,**k):return s.sq(t,W,H,keys,list(A)+s.log_(CR,DS,f=f,q=lambda i:{**khada(0,i),**({'head':(h[i%3] if isinstance(h,tuple) else h,ex,0)})}),tw='malba',**k)
    def d1(s,t,T,W,H):return s.log5(t,0.,face('hairan',mouth='o',k=.5),keys=[(0,((0,-5.6,2.2),(0,1.4,1.05),58,.03))],W=W,H=H)
    def d2(s,t,T,W,H):
        u=E3((t-.15)/.2);return s.log5(t,-.95*u,face('hairan',eyes='wide',mouth='o',k=.7,look=(.9*u,-.4)),.16*u,keys=[(0,((-1.4,-3.6,1.5),(.3,1.4,1.25),54,.06))],W=W,H=H)
    def d3(s,t,T,W,H):
        w=wt('n4','you')-s.t0;u=E3((t-w+.45)/.22);return s.log5(t,-.95*(1-u),face('dara',look=(.9*(1-u),.3*u)),.16*(1-u)-.10*u,keys=[(0,((-.3,-2.9,.95),(.05,1.4,1.10),58,-.04))],W=W,H=H)
    def d4(s,t,T,W,H):m=s.m('y1');return s.sq(t,W,H,[(0,((-.35,-1.9,1.35),(.02,.6,1.22),44,.04))],[('mayor',{**dar(t),'head':(0,-.05,.02*S_(t*40))},face('dara',**talk(m,'wavy')),(0,.6),PI)]+s.log_(('c0','barber','c5'),[(-1.4,1.7),(1.35,1.6),(2.4,2.2)],f=face('dara'),q=lambda i:dar(t+i)),tw='malba')
    def d5(s,t,T,W,H):
        u=E3(t/.3);x=1.55-.62*u;return s.naak_lal(s.sq(t,W,H,[(0,((-.4,-4.1,1.2),(.45,-1.2,.92),48,-.04))],[('baker',{**khada(t),'lean':.42,'head':(0,-.05,0),'hL':dict(p=(-.02,.62,.86),hand='hold',dir=(0,.3,1),z='top',over=aiskareem((.60,.86,1.)))},face('dara',mouth='grin'),(x+.35,-1.0),PI*.5+.3),('k5',{**khada(t),'head':(-.55,.1,0),'hL':ICE2 if False else dict(p=(-.17,.3,.80)),'hR':ICE},face('khush',eyes='star' if t>.4 else 'dot',mouth='open',k=.5,look=(.5,-.2)),(-.10,-1.3),PI)],tw='malba'),'k5')
    # ------------------------------------------------------------- the secret meeting
    def e1(s,t,T,W,H):return s.naak_lal(s.go(t,W,H,'kamra',GR(expo=1.25),[(0,((-.75,-.25,1.35),(-2.05,1.62,.72),46,-.04))],[('k5',{**zameen(t),'hip':(0,0,-.50),'head':(.05,.08+.02*S_(t*2),.10)},face('neend',mouth='o',k=.3+.25*S_(t*2)),(-2.10,1.78,.17),PI-.12)],[s.quilt()]),'k5')
    BA=[(-3.6,.72),(-2.6,.72),(-1.5,.72),(1.5,.72),(2.6,.72),(3.6,.72),(-3.1,-.52),(-2.0,-.52),(2.0,-.52),(3.1,-.52)]
    def bd_(s,k1,k2=0.,k3=0.):return lambda im:s.tex(im,niyam_card([('1. NOBODY SAYS NO.',k1),('2. NOBODY BEATS HIM.',k2),('3. NOBODY MAKES HIM SNEEZE!',k3)]),(0,3.33,1.97),4.3,1.66)
    def sb(s,t,W,H,keys,A,b=(0,0,0),f=None,q=None,rows=True,**k):return s.go(t,W,H,'sabha',GR(expo=1.42),keys,A+(s.log_(('c0','c1','c2','barber','goal','dent','c4','c5','baker','c6'),s.BA,f=f or face('dara'),q=q or (lambda i:{**baitha(t+i,.45)}),h=0.) if rows else []),under=s.bd_(*b),**k)
    def e2(s,t,T,W,H):return s.sb(t,W,H,[(0,((-.6,-3.5,2.3),(.1,2.4,1.25),64,.04))],[('mayor',{**khada(t),'head':(.2*S_(t*3),0,0)},face('dara'),(1.55,2.35,.22),PI)])
    def e3(s,t,T,W,H):w=wt('n5','three')-s.t0;return s.sb(t,W,H,[(0,((-.9,-.9,1.5),(1.0,2.4,1.45),52,-.05))],[('mayor',{**khada(t),'hL':dict(p=(-.24,.26,1.24),hand='peace' if t<w else 'open',dir=(0,.2,1),z='top'),'hR':dict(p=(.16,.24,.84),hand='fist',dir=(-1,.3,0),z='top')},face('dara',mouth='flat'),(1.35,2.3,.22),PI)],rows=False)
    def f1(s,t,T,W,H):
        m=s.m('y2');w=wt('y2','nobody')-s.t0;return s.sb(t,W,H,[(0,((-.2,-1.9,1.7),(.10,2.9,1.62),58,.03))],[('mayor',{**khada(t),'hR':dict(world=(1.05,3.0,2.25),hand='point',dir=(-1,.3,.2)),'head':(-.2,.02,.05*m)},face('gussa',eyes='dot',sweat=1,**talk(m)),(1.75,2.5,.22),PI+.25)],((t-w)/.55,0,0),rows=False)
    def f2(s,t,T,W,H):
        m=s.m('y2');w=wt('y2','nobody',2)-s.t0;return s.sb(t,W,H,[(0,((0,-3.3,2.1),(.1,2.8,1.45),60,-.03))],[('mayor',{**bol(t,.7),'head':(0,.02,.05*m)},face('dara',**talk(m)),(1.75,2.4,.22),PI)],(1,(t-w+.1)/.45,0),q=lambda i:{**baitha(t+i,.45),'head':(0,-.12+.12*S_(t*9+i),0)})
    def f3(s,t,T,W,H):m=s.m('y2');u=E3(t/.8);return s.sb(t,W,H,[(0,((2.3,-.55,1.55),(1.95,2.2,1.38),40,.05))],[('mayor',{**khada(t),'lean':.22*u,'head':(0,.05,.03*m),'hR':dict(p=(.15,.30,1.16),hand='point',dir=(-.1,.2,1),z='top')},face('dara',**talk(m,'line')),(1.9,2.2,.22),PI)],(1,1,0),rows=False)
    def f4(s,t,T,W,H):w=wt('y2','sneeze')-s.t0;return s.sb(t,W,H,[(0,((-.4,3.2,2.5),(.05,-.2,.75),76,-.04))],[],(1,1,1),f=face('dara'),q=lambda i:{**baitha(t+i,.45),'lean':.45*E3((t-w+.15-.03*i)/.18),'hL':dict(p=(-.20,.05,.30),**{'from':'head'},hand='flat',dir=(.8,.2,.3),z='top') if t>w-.05 else dict(p=(-.15,.25,.65)),'hR':dict(p=(.20,.05,.30),**{'from':'head'},hand='flat',dir=(-.8,.2,.3),z='top') if t>w-.05 else dict(p=(.15,.25,.65))},hide=None)
    # ------------------------------------------------------------- the next morning
    def g1(s,t,T,W,H):
        x=-2.4+1.5*t;return s.sq(t,W,H,[(0,((-.4,-4.9,1.4),(.3,.5,.95),54,.04))],[(n,{**bhaag(t*2.3+i*.4,.8),'hL':dict(p=(-.17,.42,.72),hand='hold',dir=(.3,.4,.4),z='top'),'hR':dict(p=(.17,.42,.72),hand='hold',dir=(-.3,.4,.4),z='top')},face('dara'),(x+i*1.7,.3+.5*(i%2)),PI*1.5-.35) for i,n in enumerate(('baker','c5','c3'))],[s.br.at(own((x+i*1.7,.3+.5*(i%2)),PI*1.5-.35,0,.52,.42),k=.95) for i in range(3)])
    def g2(s,t,T,W,H):p=(-1.2+2.*t,.2);return s.sq(t,W,H,[(0,((.5,-4.1,1.2),(-.1,.3,1.0),50,-.04))],[('c2',{**bhaag(t*2.3),'hL':dict(p=(-.16,.40,.80),hand='hold',dir=(.2,.3,1),z='top'),'hR':dict(p=(.18,.40,.80),hand='hold',dir=(-.2,.3,1),z='top')},face('dara'),p,PI*1.5-.35),('c0',{**bhaag(t*2.3+.5),'hL':dict(p=(-.16,.40,.80),hand='hold',dir=(.2,.3,1),z='top'),'hR':dict(p=(.18,.40,.80),hand='hold',dir=(-.2,.3,1),z='top')},face('dara'),(p[0]-1.5,.6),PI*1.5-.35)],[s.gl.at(own(q,PI*1.5-.35,.01,.42,.86),Rx(.1),1.25) for q in(p,(p[0]-1.5,.6))])
    def g3(s,t,T,W,H):p=(.25,.1);j=.03*S_(t*13);return s.sq(t,W,H,[(0,((-.45,-3.3,1.15),(.2,.1,.95),46,.05))],[('goal',{**khada(t),'head':(.0,-.1,.04*S_(t*7)),'hL':dict(p=(-.22,.36,.70),hand='hold',dir=(.6,.3,.5),z='top'),'hR':dict(p=(.22,.36,.70),hand='hold',dir=(-.6,.3,.5),z='top')},face('dara'),p,PI)],[s.cts[1].at((p[0],p[1]-.40,.56+j),Ry(.12*S_(t*9)),1.0)])
    def g4(s,t,T,W,H):w=wt('n6','sign')-s.t0;u=bounce(max(t,0)*1.2);return s.sq(t,W,H,[(0,((5.4,-.8,1.5),(8.5,7.3,2.6),56,-.04))],[('mayor',{**khada(t),'hL':dict(p=(-.36,.10,1.36),hand='open',dir=(-.2,0,1)),'head':(0,.1,0)},face('dara',mouth='grin'),(7.0,4.6),PI+.2),('barber',{**khada(t),'head':(-.7,.25,0)},face('dara'),(10.0,4.9),PI-.3)],sign=1 if t>.0 else None)
    def g5(s,t,T,W,H):
        w=wt('n6','one')-s.t0;im=s.sq(t,W,H,[(0,((7.9,2.2,2.6),(8.6,7.0,3.45),44,.03))],[],sign=1 if t>w-.05 else '');return s.pop3(im,(8.6,6.9,3.45),t-w,460)
    # ------------------------------------------------------------- hide and seek
    def h1(s,t,T,W,H):return s.go(t,W,H,'schoolyard','din',[(0,((.4,-4.2,1.2),(0,.4,.85),52,.04))],[('k6',khushi(t),face('hasna'),(0,0),PI),('c7',{**khada(t),'head':(-.5,0,0)},face('dara',mouth='grin'),(-1.25,.4),PI-.3),('c9',{**khada(t),'head':(.5,0,0)},face('dara',mouth='grin'),(1.25,.4),PI+.3)])
    AL=(-1.25,2.55)
    def ks(s,t,W,H,keys,A,o=.0,L='ghar_din',ol=0.,ex=(),foot=True,**k):
        P=s.al_(s.AL,max(o,.16 if foot else 0),ol=ol)+list(ex)
        if foot:P+=s.pair()
        return s.go(t,W,H,'kaksha',L,keys,A,P,**k)
    def pair(s):
        """his foot sticks out between the doors"""
        x,y=s.AL[0]+.10,s.AL[1]-.50
        if not hasattr(s,'_pr1'):T=Thing();T.tube([(0,.30,.34),(0,.02,.22),(0,-.03,.12)],.070,'#1f5a6b',14);T.tube([(0,.0,.17),(0,-.03,.115)],.080,'#174757',14);T.ball(0,-.15,.075,.105,'#ffffff',sub=4,sq=(.80,1.55,.70));T.box(0,-.14,-.01,.17,.33,.045,'#2a8fa3',bevel=.02);[T.tube([(-.05,-.15-.05*i,.148-.010*i),(.05,-.15-.05*i,.148-.010*i)],.010,'#2a8fa3',5) for i in range(3)];s._pr1=roshan(T,.35)
        return [s._pr1.at((x,y,.09))]
    def h2(s,t,T,W,H):
        w=wt('n7','cupboard')-s.t0;u=E3((t-.1)/(w-.1));o=1.5*(1-E3((t-w-.35)/.3));p=(1.3-2.55*u,2.0+.5*u,.09 if u>.9 else 0);A=[('k6',{**(chal(t*2.2,1.) if u<.97 else khada(t)),'hR':dict(p=(.10,.28,1.06),hand='point',dir=(-.2,.1,1),z='top') if u>.97 else dict(p=(.27,.05,.66))},face('khush',eyes='happy',mouth='smile'),p,PI*.5-.3 if u<.97 else PI)];return s.ks(t,W,H,[(0,((-2.3,-1.1,1.6),(-.75,2.4,.95),58,.04))],A if o>.12 else [],o=o,ol=o*.9,foot=o<.12)
    def h3(s,t,T,W,H):
        T_=dict(d='#152a5c');return s.andar(t,W,H,face('khush',eyes='happy',mouth='grin'),{})
    def andar(s,t,W,H,f,q,**k):
        """inside the cupboard, light through the gap"""
        im=s.go(t,W,H,'kaksha',ANDH(.16) if False else GR(expo=.62,mul=(.55,.62,1.05)),[(0,((s.AL[0]+.30,s.AL[1]-1.02,.98),(s.AL[0]+.02,s.AL[1],.88),50,.05))],[('k6',{**khada(t),**q},f,(s.AL[0],s.AL[1]-.02,.09),PI)],[s.al.at((*s.AL,0))],**k);x,y=s.px((s.AL[0]+.05,s.AL[1]-.3,.95));return G(im,x,y,900,(1.,.88,.60),.28)
    def h4(s,t,T,W,H):
        a,b=wt('n7','three')-s.t0-.08,wt('n7','six',2)-s.t0-.08 if False else wt('n7','three')-s.t0+.80;L='ghar_din' if t<a else 'ghar_shaam' if t<b else GR(expo=1.1);i=0 if t<a else 1 if t<b else 2;im=s.ks(t,W,H,[(0,((-1.05,-1.1,1.25),(-1.2,2.6,.88),52,.03))],[],L=L);return neem(im,('1 HOUR','3 HOURS','6 HOURS')[i],1490,170,470,t-(0,a,b)[i],bg=(52,34,96))
    def i1(s,t,T,W,H):return s.ks(t,W,H,[(0,((-1.5,-1.5,1.75),(-.85,2.3,.90),60,-.03))],[('c0',{**khada(t),'head':(.3,0,0)},face('dara'),(.12,2.1),PI*.5+.1),('c7',khada(t,1),face('dara'),(-2.35,2.1),PI*1.5-.2),('c8',{**khada(t,2),'head':(.3,0,0)},face('dara'),(.95,2.2),PI*.5+.1)])
    def i2(s,t,T,W,H):
        x,y=s.AL[0]+.10,s.AL[1]-.5;u=.03*S_(t*16);im=s.ks(t,W,H,[(0,((x-.55,y-1.05,.62),(x+.03,y,.22),42,.05))],[],free=True);return im
    def i3(s,t,T,W,H):
        j=.10*S_(t*7);return s.ks(t,W,H,[(0,((.9,-1.05,1.5),(.15,2.1,1.05),54,.04))],[('c8',{**khada(t),'lean':-.12,'head':(.3,0,0),'hL':dict(p=(-.30,.42,.98),hand='flat',dir=(-.2,1,.2))},face('dara'),(.02+j,2.15),PI*.5+.2),('c0',{**khada(t),'hL':dict(p=(-.12,.44,.98),hand='stop',dir=(0,1,.3),z='top'),'hR':dict(p=(.16,.44,.98),hand='stop',dir=(0,1,.3),z='top')},face('dara'),(.78+j,2.15),PI*.5+.1)])
    def i4(s,t,T,W,H):
        k=.02*S_(t*50);return s.ks(t,W,H,[(0,((-.75,.35,1.32),(-.85,2.2,1.08),50,-.05))],[('c8',{**dar(t),'lean':.10,'hL':dict(world=(-.86+k,2.08,1.06+k),hand='open',dir=(-1,.3,0),z='top'),'hR':dict(p=(.13,.27,1.02),hand='fist',dir=(-.3,.2,1),z='top')},face('dara',mouth='grit',look=(-.6,.1)),(-.36,1.85),PI*.5+.45)],free=True)
    def i5(s,t,T,W,H):m=s.m('k3');return s.andar(t,W,H,face('ghamand',eyes='happy',**talk(m,'smirk')),{'head':(.05,.05,.06*m),'hR':dict(p=(.10,.28,1.06),hand='point',dir=(-.2,.1,1),z='top')})
    # ------------------------------------------------------------- barber, dentist
    BC=(0,.42,.14)
    def nk(s,t,W,H,keys,A,f=None,q=None,**k):return s.go(t,W,H,'nai','ghar_din',keys,[('k7',{**baitha(t,.45),**(q or {})},f or face('khush',eyes='dot',mouth='smile',blink=blink(t)),s.BC,PI)]+A,[s.kn.at((0,.55,0))],**k)
    def j1(s,t,T,W,H):return s.nk(t,W,H,[(0,((.5,-2.7,1.3),(.05,.5,1.1),50,.03))],[])
    def j2(s,t,T,W,H):return s.nk(t,W,H,[(0,((.1,-1.75,1.55),(.75,.4,1.42),46,-.04))],[('barberH',{**khada(t),'head':(.1,-.08+.05*S_(t*3),.05),'hR':dict(p=(.20,.30,1.0+.01*S_(t*40)),hand='hold',dir=(0,.2,1),z='top',over=kainchi(.5))},face('thaka',eyes='half',mouth='wavy',sweat=1),(.95,.35),PI+.15)])
    def j3(s,t,T,W,H):
        a=PI*.15+t*3.6;x,y=.98*math.cos(a),.42+.92*math.sin(a);h=a+PI/2 if False else math.atan2(-(0-x),(.42-y));return s.nk(t,W,H,[(0,((0,-3.0,1.95),(0,.45,1.05),52,.04))],[('barberH',{**chal(t*2.4,.6),'head':(0,-.1,0),'hR':dict(p=(.18,.32,1.0),hand='hold',dir=(0,.4,1),z='top',over=kainchi(.4+.2*S_(t*12)))},face('dara'),(x,y),h)],f=face('khush',eyes='dot',look=(.8*math.cos(a),0),mouth='smile'),q={'head':(.45*math.cos(a+PI),0,0)})
    def j4(s,t,T,W,H):
        w=wt('n9','one')-s.t0;o=.7 if t<w else .06;P=[]
        if t>w:P.append(tukde([((.02+.05*S_(t*6),.30,1.72-.55*(t-w)),(.010,.010,.09),(.5,.3*S_(t*9),0))],('#1a1030','#1a1030')))
        return s.go(t,W,H,'nai','ghar_din',[(0,((-.25,-1.75,1.55),(.22,.42,1.20),44,.04))],[('k7',{**baitha(t,.45),'head':(0,.05,0)},face('khush',eyes='dot',look=(0,-.9),mouth='o',k=.4),s.BC,PI),('barberH',{**khada(t),'lean':.20,'hL':dict(p=(-.30,.1,.80)),'hR':dict(world=(.44,.22,1.33+.006*S_(t*50)),hand='hold',dir=(0,1,.05),z='top',over=kainchi(o))},face('dara',mouth='grit',look=(-.6,.3)),(.98,.50),PI*.5+.35)],[s.kn.at((0,.55,0))]+P)
    def j5(s,t,T,W,H):m=s.m('s1');return s.nk(t,W,H,[(0,((-.2,-2.5,1.45),(.40,.45,1.15),50,-.04))],[('barberH',{**dar(t),'head':(.0,0,.03*S_(t*40))},face('dara',**talk(m,'wavy')),(.95,.45),PI+.15)],f=face('khush',eyes='happy',mouth='smile'),q={'head':(-.35,0,0),'hL':dict(p=(-.24,.26,1.06),hand='thumb',dir=(0,.2,1),z='top')})
    def k1(s,t,T,W,H):
        T_=.5+.5*S_(t*4);return s.go(t,W,H,'sadak','din',[(0,((.45,-2.0,1.05),(0,.4,1.0),44,.05))],[('k7',{**baitha(t,.45),'head':(0,.10,0)},face('khush',eyes='dot',mouth='shout',k=1.),(0,.3,.02),PI)],[s.kn.at((0,.42,0))])
    def k2(s,t,T,W,H):return s.go(t,W,H,'sadak','din',[(0,((-5.2,-4.6,1.9),(.8,.6,.9),52,.03))],[('k7',{**baitha(t,.45),'head':(0,.10,0)},face('khush',mouth='shout',k=1.),(4.0,-.2,.02),PI*.5),('dentH',{**khada(t),'lean':.16,'head':(0,-.02,0),'hR':dict(p=(.12,.42,1.12),hand='hold',dir=(-.3,1,.1),z='top')},face('dara',eyes='squeeze',mouth='line'),(-3.0,-.2),PI*1.5)],[s.kn.at((4.12,-.2,0),Rz(-PI/2)),s.tl_.at((-2.35,-.2,0),Rz(PI/2))])
    def k3(s,t,T,W,H):
        im=s.go(t,W,H,'sadak','din',[(0,((.10+.03*S_(t*3),-1.35,1.12),(0,.4,.95),36,0))],[('k7',{**baitha(t,.45),'head':(0,.10,0),'hR':dict(p=(.42,.12,1.12+.04*S_(t*13)),hand='open',dir=(.1+.3*S_(t*13),0,1))},face('khush',eyes='happy',mouth='shout',k=1.),(0,.3,.02),PI)],[s.kn.at((0,.42,0))]);H_,W0=im.shape[:2];yy,xx=np.mgrid[0:H_,0:W0];d=np.hypot((xx-W0/2),(yy-H_/2))/(H_*.47);m=np.clip((1.0-d)*22,0,1)[...,None];r=np.clip(1-abs(d-1.03)*18,0,1)[...,None];im=(im*m+np.array([26,18,44])*(1-m));im=im*(1-r)+np.array([207,160,58])*r;return im.clip(0,255).astype(np.uint8)
    # ------------------------------------------------------------- football
    def md(s,t,W,H,keys,A,b=None,ex=(),**k):return s.go(t,W,H,'maidan','din',keys,A,([s.gd2.at((b[0],b[1],b[2] if len(b)>2 else .16),Ry((b[0])/.16)@Rx(.3))] if b else [])+list(ex),**k)
    def l1(s,t,T,W,H):
        w=wt('n11','kick')-s.t0;x=6.2+max(0,t-w)*1.6;q=khada(t) if t<w-.25 else {**khada(t),'lean':-.12,'fR':dict(p=(.10,.34,.16),pitch=-.4),'hL':dict(p=(-.4,.1,.95)),'hR':dict(p=(.4,-.1,.95))};return s.md(t,W,H,[(0,((5.6,-1.6,.95),(6.6,2.5,.72),50,.04))],[('k8',q,face('gussa',eyes='dot',mouth='grit') if t<w+.3 else face('khush',mouth='open',k=.6),(5.75,2.5),PI*1.5+.1),('goal',{**khada(t),'lean':.18,'hL':dict(p=(-.34,.24,.92),hand='open',dir=(-.4,.4,.6)),'hR':dict(p=(.34,.24,.92),hand='open',dir=(.4,.4,.6))},face('dara'),(13.0,2.5),PI*.5)],(x,2.35))
    def l2(s,t,T,W,H):x=8.4+1.0*t-.13*t*t;return s.md(t,W,H,[(0,((x-1.0,.75,.30),(x+.6,2.6,.42),48,.05))],[('goal',{**khada(t),'lean':.18,'hL':dict(p=(-.34,.24,.92),hand='open',dir=(-.4,.4,.6)),'hR':dict(p=(.34,.24,.92),hand='open',dir=(.4,.4,.6))},face('dara',look=(-.2,.5)),(12.9,2.5),PI*.5+.2)],(x,2.3),free=True)
    def l3(s,t,T,W,H):return s.md(t,W,H,[(0,((10.1,-.4,1.0),(11.5,2.5,.75),52,-.04))],[('goal',{**khada(t),'head':(.0,-.25,.03*S_(t*6))},face('dara',look=(-.2,.6)),(12.5,2.5),PI*.5+.35)],(10.6,2.3))
    def l4(s,t,T,W,H):u=E3(t/.8);z=.16+.62*u;return s.md(t,W,H,[(0,((10.9,-.6,1.2),(11.3,2.4,.95),48,.04))],[('goal',{**khada(t),'lean':.75*(1-u),'hip':(0,-.10*(1-u),-.26*(1-u)),'hL':dict(world=(10.95,2.22,z+.03),hand='hold',dir=(-.6,-.3,.2),z='top'),'hR':dict(world=(11.0,2.55,z+.03),hand='hold',dir=(-.6,.3,.2))},face('dara',look=(-.3,.5)),(11.42,2.42),PI*.5+.2)],(10.98,2.36,z))
    def l5(s,t,T,W,H):
        u=min(t/.55,1);b=(12.6+1.75*u,2.5,.9+.9*u-1.65*u*u);return s.md(t,W,H,[(0,((10.6,-.9,1.3),(13.0,2.6,.95),54,-.04))],[('goal',{**khada(t),'lean':.25,'hL':dict(p=(-.17,.46,.92+.1*u),hand='open',dir=(0,1,.3),z='top'),'hR':dict(p=(.17,.46,.92+.1*u),hand='open',dir=(0,1,.3),z='top')},face('dara',mouth='grit'),(12.15,2.5),PI*1.5+.25)],b)
    def l6(s,t,T,W,H):
        w=wt('n11','falls')-s.t0;u=inn((t-w+.05)/.38,2);return s.md(t,W,H,[(0,((11.3,-1.3,1.15),(12.3,2.5,.80),50,.04))],[('goal',{**khada(t),'tilt':-1.50*u,'pivot':(0,-.05,.10*u),'hL':dict(p=(-.45,.0,1.20),hand='open',dir=(-.6,0,1)),'hR':dict(p=(.45,.0,1.20),hand='open',dir=(.6,0,1))},face('dard',mouth='shout'),(12.0,2.3),PI*.5+.2)],(14.3,2.6),[s.gard((12.8,2.3,0),t-w-.30,9,.9,.22,'#dff0c0')])
    def l7(s,t,T,W,H):m=s.m('r1');return s.md(t,W,H,[(0,((12.0,-.4,.95),(12.4,2.3,.62),48,-.05))],[('goal',{**zameen(t),'head':(.1,.08,.05*m),'hL':dict(p=(-.36,.12,.86),hand='open',dir=(-.4,.2,1)),'hR':dict(p=(.26,.30,.70),hand='thumb',dir=(0,.3,1),z='top')},face('khush',eyes='wide',sweat=1,**talk(m,'grin')),(12.35,2.3),PI)],(14.3,2.6))
    def m1(s,t,T,W,H):
        w=wt('n12','forty-one')-s.t0;n=int(min(41,max(1,41*(t/(w+.45)))));im=s.md(t,W,H,[(0,((-.4,-4.9,1.2),(0,1.2,1.35),54,.03))],[('k8',{**khushi(t)},face('hasna'),(0,.2),PI)]+[(q,{**khada(t,i),**dict(hL=dict(p=(-.3,.1,1.35),hand='fist',dir=(0,0,1)),hR=dict(p=(.3,.1,1.35),hand='fist',dir=(0,0,1)))},face('khush',eyes='wide',mouth='grin',sweat=1),p,PI) for i,(q,p) in enumerate((('c1',(-1.6,1.4)),('c5',(1.6,1.4)),('c6',(-2.9,1.9)),('c8',(2.9,1.9))))]);return neem(im,f'{n} : 0',960,165,460,t,bg=(47,158,79))
    def m2(s,t,T,W,H):return s.sq(t,W,H,[(0,((.5,-3.2,1.2),(.15,-.3,.98),48,-.04))],[('k8',{**khada(t),'hR':ICE,'hL':ICE2,'head':(0,.04,.06*S_(t*6))},face('khush',eyes='happy',mouth='open',k=.5),(-.25,-.6),PI),('baker',{**khada(t),'hR':dict(p=(.16,.42,1.0),hand='hold',dir=(0,.3,1),z='top',over=aiskareem((1.,.88,.45)))},face('khush',eyes='wide',mouth='grin',sweat=1),(.95,.0),PI+.45 if False else PI-.0)])
    def m3(s,t,T,W,H):return s.go(t,W,H,'sadak','din',[(0,((-.9,-6.0,1.35),(.0,.6,1.10),62,.04))],[('k8',chal(t*1.0,.8),face('khush',eyes='happy',mouth='smile'),(-2.7+.75*t,-1.3),PI*1.5-.3),('c3',{**khada(t),'hR':dict(p=(.36,.14,1.12),hand='open',dir=(.6,.3,.5))},face('khush',eyes='wide',mouth='grin',sweat=1),(3.15,-1.35),PI+.2)],[s.bas.at((.6,1.0,.012*S_(t*30)))])
    def m4(s,t,T,W,H):w=wt('n12','everybody')-s.t0;return s.sq(t,W,H,[(0,((-.35,-3.0,1.25),(0,-.5,1.0),44,-.03))],[('k8',{**khada(t),'head':(.12*S_(t*1.5),.02,.05),'hL':dict(p=(-.40,.16,.96),hand='open',dir=(-.6,.2,.6)),'hR':dict(p=(.40,.16,.96),hand='open',dir=(.6,.2,.6))},face('khush',eyes='dot' if t<w else 'happy',mouth='smile'),(0,-.6),PI)]+s.log_(('c1','c2','c5','c4'),[(-1.7,1.5),(1.7,1.5),(2.8,2.2),(-2.8,2.2)],f=face('khush',eyes='wide',mouth='grin',sweat=1),q=lambda i:taali(t+i*.3)))
    # ------------------------------------------------------------- Nana
    def o1(s,t,T,W,H):
        w=wt('n13','scared')-s.t0;return s.sq(t,W,H,[(0,((.3,-4.6,1.5),(0,.3,1.05),54,.03))],[('nana',{**haath_baandh(t),'head':(0,0,.02)},face('khush',eyes='dot',mouth='smirk'),(0,-.3),PI)]+s.log_(('c0H','mayorH','barberH','c5H','c2H','c1H'),[(-1.15,.5),(1.2,.5),(-2.2,.9),(2.3,.9),(-3.2,1.5),(3.3,1.5)],f=face('dara'),q=lambda i:dar(t+i)))
    def o2(s,t,T,W,H):
        w=wt('n13','nana')-s.t0;im=s.sq(t,W,H,[(0,((-.3,-2.7,1.45),(.25,-.3,1.16),44,-.04))],[('nana',{**khada(t),'hL':dict(p=(-.42,.14,.98),hand='flat',dir=(-.6,.3,-.1)),'head':(-.12,0,.05)},face('khush',eyes='happy',mouth='smile'),(.2,-.3),PI),('k8',{**khada(t),'head':(.35,.12,0)},face('khush',eyes='happy',mouth='smile'),(.92,-.45),PI)]);return neem(im,'NANA ROSE',480,880,560,t-w,bg=(47,143,158))
    KQ=(-.55,-.72)
    def gr(s,t,W,H,keys,A,props=(),L='ghar_din',sh=True,**k):return s.go(t,W,H,'ghar',L,keys,A,([s.takh.at((1.95,2.62,1.24)),s.bp.at((1.95,2.60,1.29),k=1.0)] if sh else [])+list(props),**k)
    def tz_(s,t,W,H,x,pr,f=None,k=0.):
        """Nana repairs something on the table"""
        a=.05*S_(t*16);return s.gr(t,W,H,[(0,((-1.0,-1.9,1.35),(-1.25,.7,1.05),48,.04 if k==0 else -.04))],[('nana',{**khada(t),'lean':.12,'head':(0,-.22,0),'hL':dict(world=(-1.00,.30,.84),hand='hold',dir=(.8,.4,.1),z='top'),'hR':dict(world=(-1.58,.26+a*.3,.88+a),hand='hold',dir=(-1,.3,-.2),z='top',over=cheez('kalam')),'desk':1},f or face('khush',eyes='dot',look=(0,.5),mouth='smirk'),(-1.27,.86),PI)],pr,hide=MEZ)
    def o3(s,t,T,W,H):return s.tz_(t,W,H,0,[s.gha.at((-1.27,.18,.62),k=1.1)])
    def o4(s,t,T,W,H):return s.tz_(t,W,H,0,[s.tos.at((-1.27,.16,.62),Rz(.06*S_(t*30)),1.15)]+([s.gard((-1.27,.16,.88),t+.1,5,.25,.05,'#cfcad6')]),k=1)
    def o5(s,t,T,W,H):return s.go(t,W,H,'sadak','din',[(0,((-3.8,-4.0,1.0),(-2.0,.2,1.05),50,.04))],[('nana',{**khada(t),'lean':.25,'head':(0,-.1,0),'hR':dict(p=(.14,.50,.90+.05*S_(t*14)),hand='hold',dir=(-.1,1,.1),z='top',over=cheez('kalam')),'hL':dict(p=(-.17,.50,1.0),hand='flat',dir=(0,1,.2),z='top')},face('khush',eyes='dot',mouth='smirk'),(-3.25,.0),PI*1.5+.12)],[s.trk.at((0,.2,0))])
    def o6(s,t,T,W,H):
        return s.gr(t,W,H,[(0,((1.75,-2.7,1.35),(1.5,1.0,1.05),52,-.03))],[('nana',{**kamar(t),'head':(-.25,-.06,0)},face('khush',eyes='dot',mouth='smirk',look=(.4,.2)),(.95,1.2),PI-.2),('k8',{**khada(t),'head':(.35,.14,0)},face('khush',eyes='dot',look=(-.4,-.3)),(2.0,.8),PI+.25)])
    def p1(s,t,T,W,H):m=s.m('k4');return s.gr(t,W,H,[(0,((1.55,-1.15,1.15),(2.0,.8,.98),42,.04))],[('k8',{**khada(t),'head':(.3,.12,.07*m),'hL':dict(p=(-.06,.28,.98),hand='flat',dir=(.2,.2,1),z='top'),'hR':dict(p=(.06,.28,.98),hand='flat',dir=(-.2,.2,1),z='top')},face('khush',eyes='dot',look=(-.4,-.3),**talk(m,'smile')),(2.0,.8),PI+.2)])
    def p2(s,t,T,W,H):m=s.m('g1');return s.gr(t,W,H,[(0,((1.15,-.9,1.4),(.95,1.2,1.18),42,-.04))],[('nana',{**kamar(t),'head':(-.2,-.08,0)},face('ghamand',eyes='dot',look=(.4,.3),**talk(m,'smirk')),(.95,1.2),PI-.2)])
    def q1(s,t,T,W,H):
        return s.gr(t,W,H,[(0,((-.6,-2.6,1.4),(1.0,1.0,1.02),52,.04))],[('nana',{**khada(t),'hR':dict(p=(.05,.32,1.02),hand='hold',dir=(-.3,.3,.6),z='top',over=cheez('cup')),'head':(0,-.04,0)},face('khush',eyes='closed' if t>1.4 else 'dot',mouth='smile'),(.8,1.0),PI),('k8',{**khada(t),'head':(-.0,.02,.1),'hR':dict(p=(.30,.2,.80))},face('thaka',mouth='wavy'),(1.75,.8),PI+.1)])
    def q2(s,t,T,W,H):
        w=wt('n14','why')-s.t0;u=E3((t-w+.3)/.3);return s.gr(t,W,H,[(0,((.7,-1.0,1.38),(.85,1.0,1.16),40,-.03))],[('nana',{**khada(t),'hR':dict(p=(.05,.32,.98),hand='hold',dir=(-.3,.3,.6),z='top',over=cheez('cup')),'head':(-.45*u,-.05*u,0)},face('dukhi' if u>.5 else 'khush',eyes='dot',look=(.8*u,.1),mouth='smile' if u<.5 else 'line'),(.85,1.0),PI)])
    def r1_(s,t,T,W,H):return s.gr(t,W,H,[(0,((.5,-1.0,1.25),(1.75,2.2,1.30),50,.05))],[('k8',{**khada(t),'head':(-.05,.30,0),'hR':dict(p=(.26,.26,1.30),hand='open',dir=(0,.4,1),z='top')},face('khush',eyes='wide',mouth='o',k=.4),(1.55,1.45),PI*2-.25)])
    def r2_(s,t,T,W,H):
        im=s.gr(t,W,H,[(0,((1.55,1.15,1.52),(1.96,2.6,1.48),40,-.05))],[],free=True);x,y=s.px((1.95,2.5,1.5));im=G(im,x,y,520,(1.,.82,.35),.45+.12*S_(t*4));return FX.sparkle(im,*s.px((2.03,2.48,1.62)),120*abs(S_(t*3))+16,1.,t)
    def r3_(s,t,T,W,H):
        m=s.m('g2');p=(1.05,1.0);return s.gr(t,W,H,[(0,((1.7,-1.9,1.25),(1.45,1.0,1.05),48,.04))],[('nana',{**khada(t),'lean':.08,'head':(-.35,-.12,.04*m),'hL':dict(p=(-.14,.40,.66),hand='flat',dir=(.8,.4,.1),z='top'),'hR':dict(p=(.14,.40,.66),hand='flat',dir=(-.8,.4,.1),z='top')},face('khush',eyes='dot',look=(.5,.3),**talk(m,'smile')),p,PI-.25),('k8',{**khada(t),'head':(.4,.05,0)},face('chamak',eyes='dot',look=(-.5,.1),mouth='o',k=.3),(2.0,.85),PI+.35)],[s.takh.at((1.95,2.62,1.24)),s.bp.at(tuple(own(p,PI-.25,0,.42,.62)))],sh=False)
    def r4_(s,t,T,W,H):
        u=t*1.8;im=s.gr(t,W,H,[(0,((1.05,-1.35,1.30),(1.05,.6,1.02),42,-.04))],[('nana',{**khada(t),'lean':.10,'head':(0,-.18,0),'hL':dict(p=(-.13,.42,.74),hand='flat',dir=(.8,.4,.1),z='top'),'hR':dict(p=(.13,.42,.76),hand='hold',dir=(-.8,.4,.1),z='top')},face('normal',eyes='dot',look=(0,.5),**talk(s.m('g2'))),(1.05,1.0),PI)],[s.bp.at((1.05,.60,.66),Rz(u),1.0)],sh=False);return FX.sparkle(im,*s.px((1.10,.5,.98)),90*abs(S_(t*4))+12,1.,t)
    def r5_(s,t,T,W,H):
        w=wt('g2','falls')-s.t0;return s.gr(t,W,H,[(0,((2.2,-.6,1.05),(2.02,.85,1.0),40,.05))],[('k8',{**khada(t),'head':(.2,.06,0),'hL':dict(p=(-.12,.26,.96),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.12,.26,.96),hand='fist',dir=(-.3,.2,1),z='top')},face('hairan',eyes='wide' if t>w else 'dot',look=(-.4,-.1),mouth='o',k=.4+.5*(t>w)),(2.0,.85),PI+.15)],sh=False)
    # ------------------------------------------------------------- the birthday
    TB_=[(-3.6,.2),(0,.2),(3.6,.2)];GS=('c0','c1','mayor','c2','c5','barber','goal','c4','baker','c6')
    GX=[-4.7,-3.7,-2.8,-1.9,-1.05,1.05,1.95,2.85,3.8,4.8]
    def bday(s,t,W,H,keys,A=(),f=None,q=None,kq=None,kf=None,lit=1.,L='din',guests=True,sfx='H',ex=(),kp=True,**k):
        G_=[(n+sfx,(q(i) if callable(q) else q or khada(t,i)),(f(i) if callable(f) else f or face('khush',eyes='wide',mouth='grin',sweat=1)),(x,.98),PI) for i,(n,x) in enumerate(zip(s.GS,s.GX))] if guests else []
        K_=[('k9',{**khada(t),**(kq or {})},kf or face('hasna'),(0,.86,.66),PI)] if kp else []
        return s.sq(t,W,H,keys,K_+list(A)+G_,[s.mz2.at((x,y,0)) for x,y in s.TB_]+[s.kk.at((0,.12,1.0)),lau((0,.12,1.0),9,t,lit),s.stul()]+list(ex),L=L,bn=False,**k)
    def stul(s):
        if not hasattr(s,'_stu'):T=Thing();T.box(0,0,0,.62,.46,.66,'#c98a4a','wood',.03);s._stu=T
        return s._stu.at((0,.86,0))
    def u1(s,t,T,W,H):
        im=s.bday(t,W,H,[(0,((-.8,-5.3,2.1),(0,.8,1.15),62,.03))],kq=haath_hilao(t));r=np.random.default_rng(4);return im
    def u2(s,t,T,W,H):return s.bday(t,W,H,[(0,((3.6,-3.1,1.55),(1.6,.9,1.25),54,-.05))],kq={'head':(.3*S_(t*3),0,0)},q=lambda i:taali(t+i*.2))
    def u3(s,t,T,W,H):
        w=wt('n16','helmet')-s.t0;x=-3.4+1.9*t;im=s.bday(t,W,H,[(0,((-3.2,-1.9,1.75),(-3.2,.98,1.35),48,.04)),(.85,((-1.4,-1.9,1.75),(-1.5,.98,1.35),48,.0)),(1.75,((3.2,-1.9,1.75),(2.9,.98,1.35),48,-.04))],q=lambda i:khada(t,i));return im
    def u4(s,t,T,W,H):m=s.m('k5');return s.bday(t,W,H,[(0,((.25,-2.0,2.05),(0,.80,1.42),44,.04))],kq={'head':(.5*S_(t*2.2),.02,.08*m)},kf=face('soch',eyes='dot',look=(.6*S_(t*2.2),0),**talk(m)))
    def u5(s,t,T,W,H):m=s.m('y3');return s.bday(t,W,H,[(0,((-2.35,-1.2,1.55),(-2.75,.98,1.30),42,-.04))],f=lambda i:face('khush',eyes='wide',sweat=1,**(talk(m,'grin') if i==2 else dict(mouth='grin'))),q=lambda i:chaunk(t) if i==2 else khada(t,i),kp=False)
    def v1(s,t,T,W,H):return s.bday(t,W,H,[(0,((1.1,-3.2,1.40),(1.65,.4,1.15),48,.05))],[('dentH',{**khada(t),'lean':.22,'head':(0,.05,.05*S_(t*9)),'hR':dict(p=(.30,.36,1.18),hand='flat',dir=(-.4,.1,1),z='top'),'hL':dict(p=(-.24,.42,1.02+.03*S_(t*12)),hand='point',dir=(0,1,.05),z='top')},face('dara',mouth='talk',k=.5+.5*abs(S_(t*11))),(1.75,-.75),PI)],lit=1.,kq={'head':(.1,-.1,0)},kf=face('khush',eyes='happy'))
    def v2(s,t,T,W,H):
        a=wt('n17','subscribes')-s.t0;b=wt('n17','helmet')-s.t0;u=inn((t-b+.38)/.40,1.6);d=u>=1;p=(.05,-.6);im=s.sq(t,W,H,[(0,((-.3,-3.4,1.35),(.25,-.5,1.12),46,-.04))],[('c5H' if d else 'c5',{**(khada(t) if not d else {**khada(t),'squash':1-.10*math.exp(-7*(t-b))*C(26*(t-b))}),'head':(0,.18*(not d),0),'hL':dict(p=(-.2,.3,.78),hand='fist'),'hR':dict(p=(.2,.3,.78),hand='fist')},face('khush',eyes='happy') if d else face('dara',look=(0,-.8)),p,PI),('c2H',{**khada(t),'head':(.3,0,0)},face('dara'),(-1.4,.4),PI),('c1H',{**khada(t),'head':(-.3,0,0)},face('dara'),(1.45,.4),PI)],[] if d else [s.hel.at((p[0],p[1],4.2-2.62*u))]);k=float(back(min(max(t/.3,.02),1)))*(1-.12*(0<=t-a<.16));im=nishan(im,s.tasveer('bt',botan),1480,250,max(20,560*k));return s.pop3(im,(p[0],p[1],1.6),t-b,300)
    def v3(s,t,T,W,H):return s.sq(t,W,H,[(0,((.2,-3.5,1.15),(0,0,1.10),52,.04))],[(n,{**dar(t+i),'head':(.15*S_(t*3+i),.05,0)},face('dara',look=(0,-.3)),p,PI) for i,(n,p) in enumerate((('c3',(-1.5,0)),('c0',(-.55,-.1)),('c8',(.5,-.1)),('c6',(1.45,0))))])
    def v4(s,t,T,W,H):
        im=s.bday(t,W,H,[(0,((-.5,-1.9,2.05),(0,.75,1.40),46,-.05))],kq=saans(E3(t/.9),t),kf=face('khush',eyes='closed',mouth='o',k=.9),f=face('dara'),q=lambda i:dar(t+i));return im
    def w1(s,t,T,W,H):
        w=wt('n18','blow')-s.t0+.10;l=1-E3((t-w-.1)/.35);im=s.bday(t,W,H,[(0,((.35,-1.95,2.05),(0,.75,1.40),45,.04))],kq=saans(1,t) if t<w else {**khada(t),'lean':.36,'head':(0,-.05,0)},kf=face('khush',eyes='closed',mouth='o',k=.9 if t<w else .45),lit=l,f=face('dara'),q=lambda i:girna((t-w-.35)/.25,t,i));return im
    def nch(s,t,W,H,keys,u=1.,kf=None,kq=None,**k):return s.bday(t,W,H,keys,lit=0.,f=face('dara'),q=lambda i:neeche(t,i) if u>=1 else blend(khada(t,i),neeche(t,i),E3(u)),kf=kf or face('hairan',mouth='o',k=.3),kq=kq,**k)
    def w2(s,t,T,W,H):return s.nch(t,W,H,[(0,((1.5,-5.9,1.6),(.15,.6,.95),58,-.03))],min(1,(t+.1)/.25),kq={'head':(.5*S_(t*2),-.05,0)},guests=True)
    def w3(s,t,T,W,H):return s.nch(t,W,H,[(0,((1.7,-2.6,.55),(2.4,.9,.52),54,.05))],1,free=True,kp=False)
    def w4(s,t,T,W,H):return s.nch(t,W,H,[(0,((-2.1,-2.4,.60),(-2.6,.6,.55),46,-.04))],1,A=[('mayorH',{**neeche(t),'hL':dict(p=(-.02,.42,.70),hand='hold',dir=(0,.3,1),z='top',over=ghadi),'hR':dict(p=(.26,.38,.72),hand='thumb',dir=(0,.3,1),z='top')},face('ghamand',eyes='happy',mouth='smile'),(-2.55,-.62),PI)],kp=False,free=True,guests=True) if False else s.sabz(t,W,H)
    def sabz(s,t,W,H):
        return s.bday(t,W,H,[(0,((-2.1,-3.0,.95),(-2.7,.2,.80),46,-.04))],[('dentH',{**khada(t),'hip':(0,0,-.34),'fL':dict(p=(-.15,.12,0)),'fR':dict(p=(.15,.06,0)),'hL':dict(p=(-.16,.36,.62),hand='hold',dir=(0,.3,1),z='top',over=ghadi),'hR':dict(p=(.30,.34,.82),hand='thumb',dir=(0,.3,1),z='top')},face('khush',eyes='happy',mouth='grin'),(-2.75,-.75),PI)],lit=0.,f=face('dara'),q=lambda i:neeche(t,i),kp=False)
    def x1(s,t,T,W,H):return s.bday(t,W,H,[(0,((.6,-3.8,1.8),(0,.8,1.25),56,.03))],kf=face('khush',eyes='happy',mouth='open',k=.5),lit=0.,L='shaam',f=lambda i:face('khush',eyes='wide',sweat=1,mouth='shout',k=.35+.5*abs(S_(t*7+i))),q=lambda i:{**khada(t,i),'side':.08*S_(t*5)})
    def x2(s,t,T,W,H):return s.bday(t,W,H,[(0,((-2.9,-2.4,1.6),(-1.6,.9,1.25),52,-.04))],kf=face('hasna'),lit=0.,L='shaam',q=lambda i:taali(t+i*.17))
    def x3(s,t,T,W,H):
        w=wt('n19','exactly')-s.t0;v=max(0,t-.9);return s.bday(t,W,H,[(0,((-1.5,-5.5,2.3),(-.1,1.2,1.2),62,.03))],kf=face('hairan',eyes='dot',mouth='o',k=.4,look=(.5,0)),kq={'head':(.4*S_(t*3),0,0)},lit=0.,L='shaam',f=face('khush',eyes='wide',mouth='grin',sweat=1),guests=False,A=[(n+'H',bhaag(t*2.4+i*.3) if v>0 else khada(t,i),face('khush',eyes='wide',mouth='grin',sweat=1),(x+(4.6*v*(1 if x>0 else -1)),1.35+.2*(i%2)),(PI*1.5 if x>0 else PI*.5) if v>0 else PI) for i,(n,x) in enumerate(zip(s.GS,s.GX))])
    def x4(s,t,T,W,H):return s.bday(t,W,H,[(0,((.4,-6.4,2.6),(0,1.,1.0),56,-.02))],kf=face('normal',eyes='dot',mouth='line'),lit=0.,L=NIGHT(expo=1.5),guests=False)
    def x5(s,t,T,W,H):return s.bday(t,W,H,[(0,((-.4,-2.0,2.05),(0,.8,1.40),44,.03))],kf=face('dukhi',eyes='dot',look=(0,.3),mouth='line'),kq={'head':(0,-.14,0),'lean':.08},lit=0.,L=NIGHT(expo=1.55),guests=False)
    # ------------------------------------------------------------- the question
    def kn_(s,t,W,H,keys,kq,kf,nq,nf,**k):return s.gr(t,W,H,keys,[('nana',{**khada(t),**nq},nf,(.95,1.05),PI-.15),('k9',{**khada(t),**kq},kf,(2.05,.95),PI+.15)],L=GR(expo=1.4),**k)
    def y1(s,t,T,W,H):m=s.m('k6');return s.kn_(t,W,H,[(0,((2.0,-1.1,1.15),(2.0,.95,1.03),42,.04))],{'head':(.25,.06,.05*m)},face('dukhi',eyes='dot',look=(-.5,-.2),**talk(m)),{},face('normal'))
    def z1(s,t,T,W,H):return s.kn_(t,W,H,[(0,((1.2,-2.2,1.35),(1.4,1.0,1.08),50,-.03))],{'head':(.35,.10,0)},face('dukhi',eyes='dot',look=(-.5,-.3),mouth='line'),{'head':(-.3,-.08,0),'hL':dict(p=(-.05,.30,.86),hand='fist',dir=(.5,.2,.3),z='top')},face('normal',eyes='dot',look=(.5,.3),mouth='o',k=.2))
    def z2(s,t,T,W,H):
        w=wt('n20','no')-s.t0 if False else 1.4;return s.kn_(t,W,H,[(0,((.95,-1.0,1.38),(.95,1.05,1.18),40,.03))],{},face('dukhi'),{'head':(.12*S_(t*1.6),-.10,0)},face('dukhi',eyes='dot',look=(.4*S_(t*1.6),.3),mouth='line'))
    def z3(s,t,T,W,H):return s.kn_(t,W,H,[(0,((2.4,-1.2,1.2),(2.05,.95,1.03),42,-.04))],{'head':(.3,.10,0)},face('dukhi',eyes='big' if False else 'dot',look=(-.5,-.3),mouth='line',blink=blink(t+1.4)),{'head':(-.3,-.05,0)},face('dukhi',eyes='dot'))
    def z4(s,t,T,W,H):
        w=wt('n20','bolt')-s.t0;im=s.go(t,W,H,'ghar',GR(expo=1.4),[(0,((.35,-.55,1.5),(1.15,1.9,1.38),46,.03)),(w-.25,((1.62,1.25,1.52),(1.96,2.6,1.47),40,-.03))],[('nana',{**khada(t),'head':(-.55 if t>.2 else 0,.10,0)},face('dukhi',eyes='dot',look=(.4,-.2),mouth='line'),(.95,1.05),PI*2-.62)] if t<w-.05 else [],[s.takh.at((1.95,2.62,1.24)),s.bp.at((1.95,2.60,1.29))],free=t>w-.25)
        if t>w-.1:x,y=s.px((1.95,2.5,1.5));im=G(im,x,y,480,(1.,.82,.35),.5+.15*S_(t*4))
        return im

MUSIC=dict(raag='bilawal',sa=52,tempo=116,seed='town1',motif=[(0,.5),(2,.5),(4,.5),(7,.5),(4,1),(2,.5),(0,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.2,fade_out=.9)
def music(M):
    A=at;w=wt;M.bed('masti',0,A('n2')-.2,.55,.80);M.bed('pyaar',A('n2'),A('k1')-.1,.35,.50);M.hit(w('n3','falls')+.42,.6);M.bed('jung',A('n3')+.1,w('n3','in')-.1,.55,.80);M.bed('rahasya',A('n4'),A('n5')-.2,.35,.55)
    M.bed('rahasya',A('n5'),A('n6')-.2,.45,.70);M.hit(w('y2','sneeze'),.4);M.bed('masti',A('n6'),A('n7')-.2,.50,.70);M.bed('masti',A('n7'),A('n8')-.2,.45,.65);M.bed('rahasya',A('n8'),A('n9')-.2,.35,.55);M.bed('tanav',A('n9'),A('s1')-.1,.45,.75);M.bed('masti',A('s1'),A('n11')-.2,.45,.60)
    M.bed('jung',A('n11'),w('n11','it',2)-.1,.50,.70);M.bed('masti',w('n11','so'),A('n12')-.1,.45,.65);M.bed('jeet',A('n12'),A('n13')-.2,.55,.80);M.bed('pyaar',A('n13'),A('n14')-.2,.40,.60);M.bed('rahasya',A('n14'),A('n15')-.2,.30,.45);M.bed('samjhao',A('n15'),A('n16')-.2,.40,.60)
    M.bed('jeet',A('n16'),A('k5')-.2,.50,.75);M.bed('masti',A('k5'),A('n18')-.2,.45,.75);M.hit(w('n18','and')+.05,.5);M.bed('rahasya',w('n18','and')+.3,A('n19')-.2,.35,.50);M.bed('masti',A('n19'),w('n19','nobody')-.2,.40,.45);M.bed('udaas',w('n19','nobody'),A('n20')-.2,.35,.45);M.bed('udaas',A('n20'),_L['n20'][1],.35,.55);M.motif('musicbox',w('n20','bolt')-.05,2,.6,50,_L['n20'][1]+.4,1)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];steps=lambda t0,n,d,g=.24,s='concrete':[A_(f'footstep_{s}_00{i%3}',t0+d*i,g) for i in range(n)]
    steps(.1,5,.36);A_('gasp-1',w('n1','terrified')-.08,.36);[A_('impactSoft_medium_00%d'%(i%2),w('n1','terrified')+.10*i,.26,(i%3-1)*.5) for i in range(4)];A_('sting-playful-short',w('n1','told')-.05,.24)
    A_.amb('bird-1',a('n2'),a('k1'),.06);A_('squish-1',w('n2','ice')-.05,.26);A_('drip-1',w('n2','cold')-.05,.34);A_('breath-1',w('n2','sneeze')-.1,.50);A_('impact-light-soft',a('k1')+.54,.34)
    f=w('n3','falls');A_('creak3',f-.45,.60);A_('cinematic-slam-massive',f+.46,.62);A_('explosionCrunch_000',f+.48,.55);A_('ground_slam-1',w('n3','a')+.3,.50);A_('lowFrequency_explosion_000',w('n3','three')-.05,.55);[A_('impactMining_00%d'%(i%2),w('n3','three')+.22*i,.30,(i%3-1)*.5) for i in range(6)];A_.amb('wind-1',w('n3','three'),a('n4')+.3,.14);A_('impactBell_heavy_000',w('n3','in')-.1,.36)
    A_('sting-minimal-short',a('k2')-.1,.20);A_('crow-1',a('n4')+.3,.26);A_('whoosh-fast-soft',w('n4','look')+.12,.34);A_('whoosh-fast-medium',w('n4','you')-.45,.38);A_('gasp-2',a('y1')-.2,.28);A_('pop-1',w('y1','another')+.2,.32);A_('shimmer-short-sparkle',w('y1','ice'),.32)
    A_.amb('crickets-1',a('n5')-.1,w('n5','the'),.14);A_('snore-1',a('n5')+.2,.30);A_('doorClose_000',w('n5','the')-.05,.36);A_('gavel-1',w('n5','mayor')-.05,.46)
    A_('gavel-1',a('y2')-.05,.34);[A_('pencil-1',w('y2','nobody',i)-.05,.42) for i in(1,2)];A_('gavel-1',w('y2','rule',2)-.05,.34);A_('heartbeat-1',w('y2','rule',3),.40);A_('gasp-3',w('y2','sneeze')-.05,.46);[A_('impactWood_light_00%d'%(i%3),w('y2','sneeze')+.06*i,.24,(i%3-1)*.5) for i in range(5)]
    A_('rooster-1',a('n6')-.12,.30);steps(a('n6'),9,.2);[A_('sprinkle-1',w('n6','pepper')+.1,.30)];A_('leaves-1',w('n6','flowers')-.05,.34);A_('cat-1',w('n6','cats')-.05,.46);A_('hammer-1',w('n6','sign')-.25,.44);A_('hammer-2',w('n6','sign')+.05,.40);A_('ding-1',w('n6','one')-.03,.46)
    A_.amb('bird-2',a('n7'),w('n7','so'),.06);A_('laugh-1',w('n7','play')-.05,.20);steps(w('n7','so'),5,.24,.26,'wood');A_('doorClose_001',w('n7','cupboard')+.55,.50);A_('breath-2',w('n7','and',2)+.1,.24);[A_('clock_tick-1',w('n7','one')-.1+.25*i,.40) for i in range(8)];A_('swish-medium',w('n7','three')-.1,.24);A_('swish-medium',w('n7','three')+.78,.24)
    A_('sting-minimal-short',a('n8')-.1,.18);A_('squish-2',w('n8','foot')-.05,.34);A_('sting-playful-short',w('n8','foot')+.1,.22);A_('cloth2',w('n8','nobody')-.05,.32);A_('cloth3',w('n8','wants'),.28);A_('creak1',w('n8','door')-.1,.26);A_('heartbeat-2',w('n8','opens')-.05,.36)
    A_('props-shop-bell',a('n9')-.1,.26);A_('scissors-1',w('n9','slept')-.05,.34);[A_('footstep_wood_00%d'%(i%3),w('n9','walks')+.24*i,.26) for i in range(8)];[A_('scissors-1',w('n9','around')+.42*i,.28) for i in range(3)];A_('scissors-2',w('n9','one')-.05,.60);A_('shimmer-short-soft',w('n9','hair')-.02,.32);A_('gasp-1',a('s1')-.05,.24)
    A_('drawKnife1',w('n10','teeth')-.1,.0001);A_.amb('traffic-1',w('n10','from'),a('n11')-.2,.05);A_('click1',w('n10','with')-.05,.36);A_('zip-in-soft',w('n10','telescope')-.12,.34);A_('shimmer-short-sparkle',w('n10','telescope')+.2,.28)
    A_.amb('crowd-1',a('n11'),e('n12'),.07);A_('impactPunch_medium_000',w('n11','kick')+.02,.50);A_('leaves-2',w('n11','rolls')-.05,.24);A_('crickets-2',w('n11','stops')+.1,.26);A_('footstep_grass_000',w('n11','goalkeeper')-.05,.30);A_('whoosh-fast-soft',w('n11','puts')+.0,.34);A_('impactSoft_medium_000',w('n11','net')-.05,.36);A_('impactSoft_heavy_000',w('n11','falls')+.30,.60);A_('applause-1',a('r1')+.2,.26)
    [A_('ding-1',a('n12')+.17*i,.22,0,1.+.03*i) for i in range(7)];A_('applause-1',a('n12')+.2,.26);A_('pop-1',w('n12','ice')-.05,.30);A_('car_horn-1',w('n12','bus')-.05,.28);A_('hiss-1',w('n12','waits')-.05,.26);A_('sting-warm-short',w('n12','everybody')-.05,.22)
    A_('whoosh-slow-soft',a('n13')-.1,.24);A_('sting-warm-short',w('n13','nana')-.05,.26);[A_('clock_tick-1',w('n13','clocks')-.1+.2*i,.32) for i in range(4)];A_('spring-1',w('n13','toasters')+.1,.40);A_('hiss-2',w('n13','toasters')+.2,.22);A_('wrench-1',w('n13','trucks')-.05,.44);A_('foley-wood-touch',w('n13','and',1),.18)
    A_('swish-soft',a('k4')-.1,.20);A_('impactWood_light_000',a('g1')+.1,.32);A_('sting-playful-short',a('g1')+.25,.24);A_('drink-1',a('n14')+.5,.30);A_('sting-minimal-short',w('n14','why')-.1,.26)
    A_('whoosh-slow-soft',a('n15')-.1,.22);A_('shimmer-medium-sparkle',w('n15','big')-.05,.40);A_('impactMetal_light_000',a('g2')-.05,.34);A_('metalClick',w('g2','one')-.05,.40);A_('creak2',w('g2','biggest')-.05,.30);A_('impact-deep-soft',w('g2','falls')-.03,.46)
    A_('applause-1',a('n16')-.1,.34);A_('firework-1',a('n16')+.3,.18);[A_('impactPlank_medium_00%d'%(i%2),w('n16','every')+.3*i,.24,(i%3-1)*.4) for i in range(4)];A_('sting-playful-short',a('y3')-.05,.28)
    A_('whoosh-fast-soft',a('n17')-.1,.28);A_('pop-2',a('n17')+.1,.26);A_('pop-1',w('n17','every')-.05,.30);A_('click1',w('n17','subscribes')-.05,.56);A_('bell-1',w('n17','subscribes')+.12,.26);A_('impactPlank_medium_000',w('n17','helmet')+.02,.56);A_('breath-1',w('n17','breathing')-.1,.54);A_('alarm-1',w('n17','hurry')-.05,.12)
    A_('breath-3',w('n18','blow')+.05,.55);A_('whoosh-medium-soft',w('n18','blow')+.1,.36);[A_('impactSoft_medium_00%d'%(i%2),w('n18','and')-.08+.05*i,.40,(i%5-2)*.3) for i in range(9)];A_('crickets-1',w('n18','without')-.1,.34);A_('click2',w('n18','practicing')-.05,.40);A_('ding-2',w('n18','practicing')+.1,.24)
    A_('laugh-2',a('n19')+.1,.20);[A_('clap-%d'%(1+i%2),w('n19','clap')-.1+.16*i,.36,(i%3-1)*.4) for i in range(7)];[A_('impactBell_heavy_001',w('n19',"o'clock")-.2+.5*i,.34) for i in range(3)];steps(w('n19','all')-.05,12,.11,.24);A_.amb('crickets-1',w('n19','nobody')-.1,e('n20'),.14);A_.amb('wind-2',w('n19','nobody')-.1,a('k6')-.1,.10)
    A_('clock_tick-2',a('n20')+.5,.24);A_('clock_tick-2',a('n20')+1.5,.24);A_('clock_tick-2',w('n20','she'),.26);A_('clock_tick-2',w('n20','and'),.26);A_('whoosh-fast-soft',w('n20','bolt')-.35,.24);A_('shimmer-medium-soft',w('n20','bolt')-.05,.40)

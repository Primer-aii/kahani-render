import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(_D),'watchman_shared'))
from kit3 import *
import script
at,wt,_L=setup_lines(_D);LINES=script.lines(3);NAAM='watchman-3'
PLANTS={'keys':('n2','n21'),'flash':('n9','n16'),'red light':('n11','n20')};NIYAM=dict(shot=(1.,2.9),lamba=6.2,raftar=(125,240),sfx_min=40,sfx_shuru=4)
SH=[('a1',0.),('a2',at('leo1',-.10)),('a3',at('dad1',-.10)),('a4',wt('dad1','and',1,-.10)),('b1',at('n2',-.15)),('b2',wt('n2','and',1,-.10)),('b3',at('dad2',-.10)),
 ('c1',at('n3',-.10)),('c2',at('dad3',-.10)),('c3',wt('dad3','the',1,-.12)),('d1',at('n4',-.12)),('d2',at('dad4',-.10)),('d3',at('leo2',-.18)),('d4',at('dad5',-.06)),
 ('e1',at('n5',-.12)),('e2',wt('n5','every',2,-.12)),('e3',wt('n5','and',1,-.12)),('e4',wt('n5','and',2,-.10)),('e5',wt('n5','if',1,-.12)),('f1',at('leo3',-.10)),('f2',at('dad6',-.10)),
 ('g1',at('n6',-.12)),('g2',wt('n6','the',1,-.12)),('g3',at('dad7',-.10)),('h1',at('n7',-.12)),('h2',at('leo4',-.10)),('h3',at('n8',-.12)),('h4',at('dad8',-.10)),('h5',wt('dad8','if',2,-.12)),
 ('i1',at('n9',-.12)),('i2',wt('n9','your',1,-.17)),('i3',at('dad9',-.08)),('j1',at('n10',-.12)),('j2',wt('n10','you',1,-.12)),('j3',wt('n10','you',2,-.12)),('j4',wt('n10','you',3,-.12)),('j5',wt('n10','and',1,-.10)),
 ('k1',at('n11',-.12)),('k2',wt('n11','cameras',1,-.12)),('k3',wt('n11','he',2,-.12)),('k4',at('leo5',-.10)),('l1',at('n12',-.12)),('l2',wt('n12',"it's",1,-.12)),('l3',wt('n12','you',1,-.10)),('l4',wt('n12','he',2,-.10)),('l5',at('tyler1',-.10)),
 ('m1',at('n13',-.12)),('m2',at('rose1',-.10)),('m3',at('n14',-.12)),('m4',wt('n14','because',1,-.12)),('m5',wt('n14',"he's",1,-.12)),('n1',at('n15',-.12)),('n2',at('tyler2',-.10)),('n3',at('leo6',-.20)),
 ('o1',at('n16',-.12)),('o2',wt('n16','the',4,-.10)),('o5',wt('n16','three',1,-.12)),('o6',wt('n16','the',7,-.12)),('p1',at('n17',-.10)),('p2',wt('n17','it',1,-.10)),('p3',at('man1',-.10)),('p4',at('chief1',-.10)),
 ('q1',at('n18',-.12)),('q2',wt('n18','nobody',2,-.12)),('r1',at('n19',-.12)),('r1b',wt('n19','somebody',1,-.10)),('r2',wt('n19','and',1,-.12)),('r3',wt('n19','you',2,-.12)),('r4',at('leo7',-.10)),('s1',at('n20',-.12)),('s2',wt('n20','and',1,-.12)),
 ('t1',at('n21',-.12)),('t2',wt('n21','your',1,-.12)),('t3',wt('n21',"they're",1,-.12)),('t4',wt('n21','it',1,-.12)),('u1',at('leo8',-.12)),('u2',at('n22',-.12)),('u3',at('dad10',-.10)),('u4',wt('dad10',"that's",1,-.12)),
 ('v1',at('n23',-.12)),('v2',wt('n23','and',1,-.12)),('v3',wt('n23','at',1,-.12)),('v4',wt('n23','nobody',1,-.14))]
END_=round(_L['n23'][1]+.70,2)
CHESS=lambda c_,col:(np.abs(c_[:,0])<1.7)&(c_[:,1]>-.3)&(c_[:,1]<1.5)&(c_[:,2]>.03)&(c_[:,2]<1.2)
N14=lambda **k:NIGHT(**{'expo':1.40,**k})
DIN='ghar_din'
class Kahani(Base3):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    LB2=((-.45,-3.62,-.52),(.45,-3.58,-.52))
    # ---------------------------------------------------------------- he knew
    def a1(s,t,T,W,H):
        w=wt('n1','he',2)-s.t0;u=float(E3((t-.12)/.45));h=-.12+(PI+.05)*u;p=(.0,.2);return s.go(t,W,H,'sadak',N14(),[(0,((.45,-2.35,1.45),(.0,.3,1.38),46,.05)),(w-.08,((-.30,-1.35,1.38),(.0,.2,1.42),42,-.04))],[('dad',{**khada(t),'head':(0,-.03,0),'hR':dict(p=(.30,.36,.90),hand='hold',dir=(.05,1,-.12),z='top' if u>.5 else None,over=torch)},face('khush',eyes='dot',mouth='smirk',look=(0,-.2)),p,h)],[s.belt(p,h,t,sw=.2)])
    def a2(s,t,T,W,H):
        m=s.m('leo1');u=float(back(min(t/.30,1)));a,b=s.LB2;z=-.52+.42*u;return s.go(t,W,H,'sadak',N14(),[(0,((.15,-.75,.95),(.0,-3.4,.92),50,-.05))],[('leom',{**khada(t),'head':(0,.03,.06*m),'hL':dict(p=(-.34,.24,1.0+.04*m),hand='open',dir=(-.5,.4,.8),z='top'),'hR':dict(p=(.34,.24,1.0+.04*m),hand='open',dir=(.5,.4,.8),z='top')},face('hairan',look=(0,-.1),**talk(m,'o')),(a[0],a[1],z),0.),('maya',{**khada(t+1),'head':(.20,-.02,0)},face('sharm',eyes='dot',mouth='wavy',look=(-.4,.1)),(b[0]+.05,b[1],z-.05),0.)],[s.jh.at((0,-3.12,-.10))])
    def a3(s,t,T,W,H):
        m=s.m('dad1');p=(.0,.2);return s.go(t,W,H,'sadak',N14(),[(0,((-.35,-1.75,1.35),(.0,.2,1.36),46,.04))],[('dad',{**khada(t),'head':(-.06,-.02,.05*m),'hL':dict(p=(-.34,.22,1.0+.05*m),hand='open',dir=(-.5,.3,.8),z='top')},face('pyaar',eyes='dot',look=(-.1,.1),**talk(m,'smile')),p,PI)],[s.belt(p,PI,t)])
    def a4(s,t,T,W,H):
        w=wt('dad1','sandwich')-s.t0;k=float(back(min(max((t-w+.18)/.2,0),1)));a,b=s.LB2;P=(b[0],b[1],-.10);q=own(P,0.,.34,.40,lerp(.74,1.06,k));im=s.go(t,W,H,'sadak',N14(),[(0,((.60,-1.25,1.05),(.30,-3.4,.98),48,-.04))],[('maya',{**khada(t),'head':(.05,.02,.04*S_(t*4)),'hR':dict(p=(.34,.32,lerp(.70,1.0,k)),hand='hold',dir=(-.1,.3,1),z='top')},face('sharm',eyes='dot',mouth='smile') if t<w else face('ghamand',eyes='happy',mouth='grin'),P,0.),('leom',{**khada(t+1),'head':(-.35,0,0)},face('bore',eyes='half',mouth='flat',look=(.6,0)),(a[0]-.05,a[1],-.10),0.)],[s.jh.at((0,-3.12,-.10))]+([s.sw.at(q+[-.07,.03,-.04],Rz(PI-.3),.62*min(k,1))] if k>.15 else []));return FX.pop(im,*s.px(q),t-w+.05,320) if t>w-.05 else im
    # ---------------------------------------------------------------- the ring like a campfire
    PD_=(0,2.52,0);PL=(.98,2.55,0);PM=(-.98,2.55,0);RG=(0,1.72,.035)
    def beth(s,t,k=1.,z=.17):
        a=khada(t);b={**baitha(t,z),'desk':0};a['desk']=0;o=blend(a,b,k) if k<.999 else b;return {x:y for x,y in o.items() if y is not None}
    def gol(s,t,W,H,keys,q=None,f=None,props=(),ring=True,glow=.55,who='dlm',legs=True,**k):
        """the three of them on the kerb, the ring in the middle"""
        q=q or {};f=f or {};A=[('dad',{**s.beth(t),**q.get('d',{})},f.get('d',face('khush',eyes='dot',mouth='smile')),s.PD_,PI),('leom',{**s.beth(t+1,z=.20),**q.get('l',{})},f.get('l',face('normal',look=(-.4,.3))),s.PL,PI+.32),('maya',{**s.beth(t+2,z=.20),**q.get('m',{})},f.get('m',face('normal',look=(.4,.3))),s.PM,PI-.32)];A=[a for a,n in zip(A,'dlm') if n in who]
        im=s.go(t,W,H,'sadak',N14(expo=1.44),keys,A,([s.ring.at(s.RG,Rx(-PI/2+.04),1.9)] if ring else [])+([s.taang().at(s.PD_)] if legs else [])+list(props),**k)
        if glow:x,y=s.px(np.array(s.RG)+[0,-.3,.05]);im=G(im,x,y,900,(1.,.72,.34),glow*(1+.08*S_(t*9)))
        return im
    def taang(s):
        """dad's bent knees and shoes in front of his long coat"""
        if not hasattr(s,'_tg'):
            T=Thing();c_='#4d5f78'
            for q in(-1,1):T.tube([(q*.115,-.10,.33),(q*.135,-.36,.37)],.088,c_,12);T.ball(q*.135,-.37,.36,.092,c_,sub=3);T.tube([(q*.135,-.38,.35),(q*.140,-.40,.10)],.074,c_,12);T.ball(q*.145,-.47,.055,.085,'#5f3d22',sub=3,sq=(.85,1.45,.72))
            s._tg=T
        return s._tg
    def b1(s,t,T,W,H):
        w=wt('n2','sits')-s.t0;u=float(E3((t-w+.05)/.55));v=float(E3((t-w-.45)/.5));return s.gol(t,W,H,[(0,((1.5,-2.6,1.35),(.1,2.3,.92),54,-.05))],dict(d=s.beth(t,u),l={**s.beth(t+1,v,.20),'head':(.2,0,0)},m={**s.beth(t+2,v,.20),'head':(-.2,0,0)}),dict(d=face('khush',eyes='dot',mouth='smile'),l=face('hairan',look=(-.5,0),mouth='line'),m=face('normal',look=(.5,0))),[s.belt(s.PD_,PI,t,z=lerp(.86,.50,u))],ring=False,glow=0,legs=u>.85)
    def b2(s,t,T,W,H):
        w=wt('n2','ring')-s.t0;c_=wt('n2','like')-s.t0;u=float(E3((t-w+.30)/.40));a=np.array([.05,2.02,.80]);R=a+(np.array(s.RG)-a)*u;g=float(E3((t-c_+.10)/.4));D=dict(world=tuple(R+[0,.10,.05]),hand='fist',dir=(0,-1,-.4),z='top') if t<w+.25 else dict(p=(.20,.42,.42),hand='flat',dir=(0,1,0),z='top')
        return s.gol(t,W,H,[(0,((-1.15,-1.7,1.25),(.0,2.1,.72),54,.05)),(c_-.12,((.05,-.45,2.45),(.0,2.22,.16),64,.0))],dict(d={'lean':.30*(1-abs(2*u-1))+.1,'hR':D,'head':(0,-.15,0),'kat':1},l={'head':(.1,-.15,0)},m={'head':(-.1,-.15,0)}),dict(d=face('khush',eyes='dot',look=(0,.5)),l=face('chamak' if t>c_ else 'hairan',eyes='dot',look=(-.3,.7),mouth='o'),m=face('hairan',eyes='dot',look=(.3,.7),mouth='o')),[s.ring.at(R,Rx((-PI/2+.04)*u),lerp(1.05,1.9,u))],ring=False,glow=.75*g,free=t>c_-.12)
    def b3(s,t,T,W,H):
        m=s.m('dad2');return s.gol(t,W,H,[(0,((.25,-.55,1.05),(.02,2.4,.93),46,-.03))],dict(d={'head':(-.18,-.02,.05*m),'hL':dict(p=(-.22,.46,.62+.03*m),hand='open',dir=(-.2,.8,.4),z='top')}),dict(d=face('khush',eyes='dot',look=(.4,.2),**talk(m,'smile')),l=face('hairan',look=(-.3,.6),mouth='line')),glow=.45)
    # ---------------------------------------------------------------- blue paint: the police station
    def uthai(s,t,W,H,th,w,keys,fl,ql=None,sc=.60,g=.4):
        """Leo holds one key up"""
        k=float(back(min(max((t-w+.20)/.18,0),1)));q=own(s.PL,PI+.32,.37,.40,lerp(.55,1.00,k));im=s.gol(t,W,H,keys,dict(l={'head':(.05,-.02,0),'hR':dict(p=(.35,.38,lerp(.50,.88,k)),hand='hold',dir=(-.1,.2,1),z='top'),**(ql or {})}),dict(l=fl,m=face('hairan',eyes='dot',look=(.6,0),mouth='o'),d=face('khush',eyes='dot',look=(.5,.1))),([th.at(q+[0,0,.05],Rz(.25)@Ry(.10*S_(t*5)),sc*min(k,1.))] if k>.12 else []),glow=g);return FX.pop(im,*s.px(q),t-w,320) if t>w else im
    def c1(s,t,T,W,H):return s.uthai(t,W,H,s.kn,wt('n3','blue')-s.t0,[(0,((.55,-.35,1.0),(.92,2.4,.82),48,.05))],face('normal',eyes='dot',look=(-.5,-.1),mouth='smile'))
    def c2(s,t,T,W,H):
        m=s.m('dad3');return s.gol(t,W,H,[(0,((-.45,-.10,1.0),(.05,2.4,.98),44,.05))],dict(d={'head':(-.10,.02,.05*m),'hR':dict(p=(.32,.32,.78+.05*m),hand='point',dir=(.2,.3,1),z='top')}),dict(d=face('ghamand',eyes='dot',look=(.2,-.3),**talk(m,'smile'))),glow=.35,who='dl')
    PS=(7.72,4.84,.12)
    def c3(s,t,T,W,H):
        a=wt('dad3','locked')-s.t0;b=wt('dad3','pajamas')-s.t0;x,y,z=s.PS;p=(x-.05,3.95,.12);kn=S_(t*22)*(t<a);tx=s.tasveer('police',lambda:takhti('POLICE'))
        if t<a-.10:q={**khada(t),'lean':.08,'hR':dict(p=(.26,.40,1.12+.05*kn),hand='fist',dir=(0,1,.3),z='top')};h=.12;f=face('normal')
        else:q={**khada(t),'kat':1 if t>b-.12 else 0,'side':.03*S_(t*16),'head':(0,-.02,.03*S_(t*16)),'hL':dict(p=(-.02,.24,.90),hand='fist',dir=(1,.2,.2),z='top'),'hR':dict(p=(.02,.26,.98),hand='fist',dir=(-1,.2,.2),z='top')};h=PI;f=face('sharm',eyes='dot',mouth='wavy',look=(.3*S_(t*2),.0))
        im=s.go(t,W,H,'sadak',N14(),[(0,((x-1.5,-.6,1.45),(x+.1,4.6,1.55),56,.05)),(a-.10,((x+.55,.75,1.25),(x-.02,4.0,1.18),50,-.05)),(b-.12,((x-.25,1.2,.85),(x,4.0,.72),50,.04))],[('chiefp',q,f,p,h)],s.gate(s.PS,0,'#2f4f9e'),free=t>b-.12);return chipka(s,im,tx,[(x-.62,4.70,2.72),(x+.62,4.70,2.72),(x+.62,4.70,2.42),(x-.62,4.70,2.42)],.95) if t<a else im
    # ---------------------------------------------------------------- the cake and the duck
    def d1(s,t,T,W,H):return s.uthai(t,W,H,s.kc,wt('n4','wedding')-s.t0,[(0,((1.55,-.25,1.05),(.95,2.4,.84),46,-.05))],face('chamak',eyes='dot',look=(-.5,-.1),mouth='o'),sc=.66)
    def d2(s,t,T,W,H):
        c_=wt('dad4','cake')-s.t0;d=wt('dad4','door',2)-s.t0;x,y=s.HD;j=.03*S_(t*15);A=(x-.95,2.95);B_=(x+1.0,2.75);k=math.exp(-6*max(t-d,0))*(t>d);im=s.go(t,W,H,'padosi',N14(),[(0,((x-2.5,-1.2,1.45),(x-.1,3.6,1.35),58,.06)),(d-.14,((x+.9,.7,1.55),(x,3.5,2.46),54,-.05))],[('dad',{**khada(t),'lean':.25,'hL':dict(p=(-.10,.46,1.0+j),hand='flat',dir=(0,1,.4),z='top'),'hR':dict(p=(.16,.46,.90-j),hand='flat',dir=(0,1,.4),z='top')},face('normal',mouth='grit',look=(.4,-.4)),A,PI*1.5+.35),('bell',{**khada(t+1),'hL':dict(p=(-.12,.24,1.12),hand='flat',dir=(.4,0,1),z='top'),'hR':dict(p=(.12,.24,1.12),hand='flat',dir=(-.4,0,1),z='top')},face('dara',eyes='dot',mouth='o',look=(-.5,-.4)),B_,PI/2+.55)],s.gate(s.HD,1.25,'#e07a3c')+[s.cake.at((x+.02+.3*j,3.28,0),Ry(.03*S_(t*9)+.05*k),1.),s.belt(A,PI*1.5+.35,t)],free=t>d-.14);return FX.pop(im,*s.px((x,3.4,2.2)),t-d,520) if t>d else im
    def d3(s,t,T,W,H):
        m=s.m('leo2');q=own(s.PL,PI+.32,.37,.40,.98);return s.gol(t,W,H,[(0,((.65,-.05,.98),(.96,2.4,.86),44,.04))],dict(d={'kat':1},l={'head':(.10,.0,.08*m),'hR':dict(p=(.35,.38,.86),hand='hold',dir=(-.1,.2,1),z='top')}),dict(l=face('khush',eyes='dot',look=(-.5,0),**talk(m,'smirk'))),[s.kb.at(q+[0,0,.05],Rz(.2)@Ry(.1*S_(t*6)),.60)],glow=.35)
    def d4(s,t,T,W,H):
        m=s.m('dad5');return s.gol(t,W,H,[(0,((.10,.15,1.02),(.02,2.4,1.02),42,-.03))],dict(d={'head':(.0,-.02,.03*m),**kamar_h()}),dict(d=face('bore',eyes='half',look=(0,0),**talk(m,'flat')),l=face('sharm',eyes='dot',look=(-.5,0),mouth='line'),m=face('shaitan',eyes='dot',look=(.5,0),mouth='smirk')),glow=.3)
    # ---------------------------------------------------------------- every key is a person
    def chehra(s,t,W,H,n,place,light,e,l,q,f,p,h=PI,props=(),**k):e=tuple(np.array(l)+(np.array(e)-np.array(l))*1.45);return s.scene(place,(e,l,44,.02),light,[(n,{**khada(t),**q},f,p,h)],props=[x for x in props if x is not None],W=W,H=H,**k)
    def e1(s,t,T,W,H):
        w=wt('n5','person')-s.t0;a=(0.,.30,w-.18);k=sum(min(max((t-q)/.20,0),1) for q in a);I=[s.chehra(t,W,H,'novak','novak_ghar',GR(expo=1.35),(-.35,-1.3,1.15),(-.25,.7,1.12),{'hR':dict(p=(.02,.34,.86),hand='hold',dir=(0,.2,1),z='top')},face('khush',eyes='dot'),(-.25,.7),props=[s.kw.at((-.27,.33,1.00),Rz(.2),.55)])]
        if t>=a[1]:I.append(s.chehra(t+1,W,H,'fisher','bandar',N14(),(.1,-2.1,1.2),(.1,.0,1.18),{'hR':dict(p=(.02,.34,.86),hand='hold',dir=(0,.2,1),z='top')},face('khush',eyes='happy'),(.1,.0),props=[s.kd.at((.08,-.37,1.02),Rz(.2),.85)]))
        if t>=a[2]:I.append(s.chehra(t+2,W,H,'bell','bakery',GR(expo=1.4),(.9,-1.7,1.10),(.9,.4,1.05),{'hR':dict(p=(.02,.34,.86),hand='hold',dir=(0,.2,1),z='top')},face('khush',eyes='dot'),(.9,.4),props=[s.kc.at((.88,.04,.92),Rz(.2),.60)]))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def e2(s,t,T,W,H):
        x=.55+.55*t;h=PI/2;p=(x+2.02,.35);q={**chal(t*1.0,.7),'lean':.50,'hL':dict(p=(-.18,.50,.92),hand='flat',dir=(0,1,.3),z='top'),'hR':dict(p=(.18,.50,.92),hand='flat',dir=(0,1,.3),z='top')};x=.55-.55*t;p=(x+2.05,.30);return s.go(t,W,H,'sadak',N14(),[(0,((-.9,-4.2,1.25),(.75,.4,.95),58,-.05))],[('dad',q,face('normal',mouth='grit',look=(.3,0)),p,h),('teacher',{**chal(t*.9,.5),'hR':dict(p=(.20,.24,1.0),hand='open',dir=(0,.4,1),z='top')},face('dukhi',eyes='dot',mouth='o',look=(.4,0)),(x-.4,-1.15),PI/2+.2)],[s.car2.at((x,.35,0)),s.belt(p,h,t*2)])
    def e3(s,t,T,W,H):
        w=wt('n5','put')-s.t0;b=wt('n5','hand')-s.t0;u=float(E3((t-w+.10)/.55));p=(-.42,3.6,.12);r=(.62,3.62,.12);a=np.array([.30,3.42,1.02]);c_=np.array([.06,3.42,.98]);K=a+(c_-a)*u;tl_=1.25*float(E3((t-w)/.5));K[2]+=.06*S_(PI*u);x=3.1
        return s.go(t,W,H,'sadak',N14(),[(0,((x-.5,.35,1.35),(x+.10,3.6,1.18),52,.04)),(b-.45,((x+.30,1.75,1.22),(x+.08,3.5,1.02),44,-.04))],[('dad',{**khada(t),'head':(-.10,-.08,0),'hL':dict(world=(x+.06,3.42,.90),hand='open',dir=(.8,.0,.5),z='top')},face('pyaar' if t>b-.2 else 'hairan',eyes='dot',look=(.4,.4),mouth='smile' if t>b-.2 else 'line'),(p[0]+x,p[1],.12),PI*1.5-1.05),('teacher',{**khada(t+1),'kat':1 if t>b-.45 else 0,'head':(.10,-.04,0),'hR':dict(world=tuple(K+[x+.10,.02,.0]),hand='hold',dir=(-.8,.2,.2),z='top')},face('khush',eyes='happy' if t>b else 'dot',look=(-.4,.2)),(r[0]+x,r[1],.12),PI/2+1.05)],[s.kr.at(K+[x,-.17,.05],Ry(tl_),.46),s.belt((p[0]+x,p[1],.12),PI*1.5-1.05,t)],free=t>b-.45)
    def e4(s,t,T,W,H):
        w=wt('n5','say')-s.t0;k=lambda i:.45+.35*S_(t*13+i);M_=lambda i:dict(mouth='open',k=k(i)) if t>w-.25 else dict(mouth='smile');P=(('fisher',-1.55,.75),('bell',-.78,.35),('novak',.0,.70),('mum2',.80,.35),('teacher',1.55,.75));return s.go(t,W,H,'bazaar',N14(expo=1.46),[(0,((-.9,-3.9,1.25),(.0,.5,1.08),56,.05))],[(n,{**khada(t+i),'head':(0,.02,.04*S_(t*5+i)),'hR':dict(p=(.16,.26,.98),hand='flat',dir=(-.6,.1,.6),z='top'),**({'baal':khare_baal(s.now)} if n=='mum2' else {})},face('khush',eyes='dot' if i%2 else 'happy',**M_(i)),(x,y),PI) for i,(n,x,y) in enumerate(P)],[],free=True)
    def e5(s,t,T,W,H):
        w=wt('n5','home')-s.t0;b=wt('n5','yours')-s.t0;x,y=s.HD;p=(x-.95,2.45);h=PI+.30;q=own(p,h,.24,.40,1.12);im=s.go(t,W,H,'padosi',N14(),[(0,((x-1.9,-.9,1.30),(x-.55,2.9,1.22),52,-.04)),(w+.25,((x-1.45,.35,1.25),(x-.88,2.5,1.20),46,.04))],[('dad',{**khada(t),'head':(-.05,-.14,.04),'hR':dict(p=(.23,.38,1.0),hand='hold',dir=(-.1,.3,1),z='top')},face('pyaar',eyes='dot',look=(-.3,.6),mouth='smile' if t>w else 'line'),p,h)],s.gate(s.HD,1.25,'#c8643c')+[s.ujala_(1.).at((x,y,0)),s.kr.at(q+[0,0,.05],Rz(.3)@Ry(.08*S_(t*4)),.42),s.belt(p,h,t)]);X,Y=s.px((x,y-.2,1.1));return G(im,X,Y,760,k=.35) if t<w+.25 else im
    def ujala_(s,k=1.):
        if not hasattr(s,'_uj'):T=Thing();T.box(0,.02,.02,.96,.01,2.03,'#ffdca0',bevel=0,em=.65);s._uj=T
        return s._uj
    # ---------------------------------------------------------------- 3644 homes, the first key
    def f1(s,t,T,W,H):
        m=s.m('leo3');w=wt('leo3',"that's")-s.t0;b=wt('leo3','homes')-s.t0;return s.gol(t,W,H,[(0,((.75,-.10,1.02),(.96,2.4,.88),44,-.04)),(w-.06,((.25,-.75,2.65),(.05,2.28,.22),62,.05)),(b-.35,((.55,.25,1.05),(.96,2.4,.93),40,.03))],dict(l={'head':(.42,-.06 if t<b-.3 else .02,.05*m),'hL':dict(p=(-.32,.32,.44),hand='open',dir=(-.3,.6,.5),z='top')}),dict(l=face('hairan',eyes='wide',look=(-.4,.3 if t<b-.3 else 0),**talk(m,'o'))),glow=.6,free=w-.06<t<b-.35)
    def f2(s,t,T,W,H):
        m=s.m('dad6');w=wt('dad6','my')-s.t0;k=float(E3((t-w+.05)/.25));return s.gol(t,W,H,[(0,((-.35,-.10,1.02),(.02,2.4,.98),46,.04))],dict(d={'lean':-.14*k,'side':.06*k,'head':(.05,-.02+.08*k,.05*m),'hR':dict(p=(lerp(.20,.30,k),lerp(.34,-.16,k),lerp(.44,.58,k)),hand='fist' if k>.5 else 'flat',dir=(-.6,-.4,0) if k>.5 else (0,1,0),z='top' if k<.5 else None)}),dict(d=face('khush',eyes='dot',**talk(m,'smile')) if t<w else face('dard',eyes='squeeze',**talk(m,'grit')),m=face('hasna',look=(.4,0)),l=face('khush',eyes='dot',look=(-.5,0))),glow=.35)
    def g1(s,t,T,W,H):
        w=wt('n6',"won't")-s.t0;k=float(E3((t-w+.15)/.35));q=np.array([.42,1.50,.06]);h=dict(world=(lerp(.45,.20,k),lerp(1.98,1.74,k),lerp(.45,.17,k)),hand='flat',dir=(0,-1,-.1),z='top');return s.gol(t,W,H,[(0,((.75,-.55,1.75),(.12,2.2,.42),60,-.05))],dict(d={'lean':.25*k+.1,'head':(0,-.18,0),'hL':h,'kat':1},l={'lean':.12,'head':(.1,-.18,0)}),dict(d=face('normal',eyes='dot',look=(-.1,.8),mouth='line'),l=face('hairan',look=(-.4,.8),mouth='line'),m=face('hairan',look=(.4,.8),mouth='line')),[s.kz.at(q,Rx(-PI/2)@Ry(.5),.85)],glow=.45,free=True)
    def g2(s,t,T,W,H):
        a=[wt('n6',x)-s.t0-.05 for x in('small','rusty','almost')];x0=(0,2.0,1.05);im=s.go(t,W,H,'sadak',N14(expo=1.42),[(0,((.30,.60,1.05),(.02,2.0,1.12),42,.05)),(a[1]-.06,((.12,1.05,1.08),(.02,2.0,1.10),40,-.05))],[('dad',{**khada(t),'kat':1,'hR':dict(world=(.02,2.03,.93),hand='hold',dir=(.0,-.3,1),z='top')},face('normal'),(.60,2.55,.0),PI)],[s.kz.at((0,1.96,1.12),Rz(.25*S_(t*1.7))@Ry(.06*S_(t*3)),.52)],free=True);X,Y=s.px((0,1.96,1.1));im=G(im,X,Y,620,(1.,.70,.40),.40)
        return im
    def g3(s,t,T,W,H):
        m=s.m('dad7');w=wt('dad7','when')-s.t0;k=float(E3((t-.35)/.35));q=own(s.PD_,PI,.24,.42,.76);return s.gol(t,W,H,[(0,((.40,-.15,1.02),(.05,2.4,.95),46,.04)),(w-.10,((-.55,-.55,1.0),(.62,2.45,.88),46,-.05))],dict(d={'head':(-.30,-.04,.05*m),'hR':dict(p=(.22,.38,.64),hand='fist' if k>.5 else 'open',dir=(0,.3,1),z='top')},l={'head':(.35,.05,0)}),dict(d=face('pyaar',eyes='dot',look=(.5,.1),**talk(m,'smile')),l=face('hairan',eyes='dot',look=(-.5,-.2),mouth='line' if t<w else 'smile')),[s.kz.at(q+[0,0,.03],Ry(.2),.45*(1-k)+.001)] if k<.95 else [],glow=.35)
    # ---------------------------------------------------------------- they laugh at you
    def h1(s,t,T,W,H):
        w=wt('n7','stuck')-s.t0;return s.gol(t,W,H,[(0,((-.35,-2.4,1.25),(.35,2.4,.75),52,.05)),(w-.10,((.72,.35,.92),(.97,2.5,.86),42,-.03))],dict(l={'head':(.25,-.16,.05),'hL':dict(p=(-.16,.34,.42),hand='fist',dir=(.5,.4,0),z='top'),'hR':dict(p=(.05,.24,.70),hand='flat',dir=(-.5,.1,.8),z='top') if t>w-.1 else dict(p=(.16,.34,.42),hand='fist',dir=(-.5,.4,0),z='top')}),dict(l=face('dukhi',look=(-.1,.7),mouth='wavy' if t>w else 'line'),d=face('normal',eyes='dot',look=(.5,.1)),m=face('dukhi',eyes='dot',look=(.5,.2),mouth='line')),glow=.40)
    def h2(s,t,T,W,H):
        m=s.m('leo4');w=wt('leo4','why')-s.t0;return s.gol(t,W,H,[(0,((1.55,.05,1.0),(.92,2.45,.88),44,.05)),(w-.08,((.45,.10,1.0),(.90,2.45,.90),40,-.04))],dict(l={'head':(.52,-.02,.05*m),'hL':dict(p=(-.32,.28,.70+.05*m),hand='open',dir=(-.4,.5,.7),z='top') if t>w else dict(p=(-.16,.34,.42),hand='fist',dir=(.5,.4,0),z='top')},d={'head':(-.30,-.04,0)}),dict(l=face('dukhi',look=(-.5,-.1),**talk(m,'wavy')),d=face('dukhi',eyes='dot',look=(.5,.2),mouth='line')),glow=.30)
    def h3(s,t,T,W,H):return s.gol(t,W,H,[(0,((-.75,-.15,.98),(.02,2.4,1.0),44,.05))],dict(d={'head':(.10,.10,.04),'hR':dict(p=(.06,.28,.68),hand='fist',dir=(-.2,.1,1),z='top')},l={'head':(.3,0,0)}),dict(d=face('soch',eyes='dot',look=(-.3,-.7),mouth='line'),l=face('dukhi',eyes='dot',look=(-.5,0),mouth='line')),glow=.30)
    def h4(s,t,T,W,H):
        m=s.m('dad8');w=wt('dad8','they')-s.t0;return s.gol(t,W,H,[(0,((.30,-.05,1.02),(.05,2.4,1.0),44,-.04))],dict(d={'head':(-.22,.0,.05*m),'hL':dict(p=(-.34,.28,.74+.05*m),hand='open',dir=(-.5,.4,.7),z='top'),'hR':dict(p=(.32,.28,.72),hand='open',dir=(.4,.4,.7),z='top') if t>w else dict(p=(.20,.34,.40),hand='flat',dir=(0,1,0),z='top')}),dict(d=face('khush',eyes='dot',look=(.4,.1),**talk(m,'smile')),l=face('normal',eyes='dot',look=(-.5,0),mouth='line')),glow=.35)
    def h5(s,t,T,W,H):
        w=wt('dad8','go')-s.t0;x=-1.35+.60*t;a=(x+.75,.35);b=(x-.10,.55);h=PI*1.5-.35;q=own(a,h,0,.50,.72);return s.go(t,W,H,'bazaar','subah',[(0,((-1.6,-3.6,1.2),(-.55,.5,1.05),54,.05)),(w-.05,((1.1,-2.7,1.2),(.05,.5,1.08),52,-.04))],[('mum2',{**chal(t*.95,.6),'baal':khare_baal(s.now),'hL':dict(p=(-.24,.46,.74),hand='flat',dir=(.6,.5,.3),z='top'),'hR':dict(p=(.24,.46,.74),hand='flat',dir=(-.6,.5,.3),z='top')},face('khush',eyes='happy'),a,h),('novak',{**chal(t*.95+.5,.4),'hR':dict(p=(.34,.24,1.0),hand='open',dir=(.3,.4,.8),z='top')},face('khush' if t>w else 'hairan',eyes='dot',look=(.4,0)),b,h)],[s.dabba_().at(q,Rz(h-PI),1.)])
    def dabba_(s):
        if not hasattr(s,'_db'):T=Thing();T.box(0,0,0,.48,.34,.26,'#d9984f','wood',.015);[T.ball((i-1.5)*.11,.02*(i%2),.29,.075,('#e5383b','#ffc21a','#57b53a','#ff8a2a')[i],sub=3) for i in range(4)];s._db=T
        return s._db
    # ---------------------------------------------------------------- your size
    def i1(s,t,T,W,H):
        w=wt('n9','takes')-s.t0;b=wt('n9','tiny')-s.t0;k=float(E3((t-w)/.45));r=float(E3((t-.15)/.35));P=np.array(own(s.PD_,PI,lerp(.04,.36,k),lerp(.20,.42,k),lerp(.50,.70,k)));return s.gol(t,W,H,[(0,((-.45,-.45,1.02),(.05,2.4,.90),48,.04)),(b-.12,((-.55,.15,.98),(-.22,2.2,.86),44,-.04))],dict(d={'head':(-.10,-.12,0),'hR':dict(p=(lerp(lerp(.27,.02,r),.36,k),lerp(.18,.38,k),lerp(lerp(.50,.52,r),.64,k)),hand='hold',dir=(.4,.5,.6),z='top')},l={'head':(.3,0,0)}),dict(d=face('khush',eyes='dot',look=(.1,.6),mouth='smirk'),l=face('hairan',eyes='dot',look=(-.6,0),mouth='o')),[s.tch.at(P+[0,-.02,.05],Ry(-.5)@Rz(-.3),1.)] if k>.05 else [],glow=.30)
    def i2(s,t,T,W,H):
        q=own(s.PL,PI+.32,.06,.46,.52);im=s.gol(t,W,H,[(0,((.55,-.10,.98),(.92,2.4,.80),44,.03))],dict(d={'kat':1},l={'head':(0,-.10,0),'hL':dict(p=(-.12,.38,.46),hand='open',dir=(.3,.6,.4),z='top'),'hR':dict(p=(.12,.40,.46),hand='hold',dir=(-.3,.6,.4),z='top')}),dict(l=face('chamak',eyes='star' if t>.35 else 'dot',look=(-.1,.5),mouth='smile'),d=face('pyaar',eyes='dot',look=(.6,.1),mouth='smile')),[s.tch.at(q,Ry(-.35)@Rz(.3),1.05)],glow=.25);x,y=s.px(q+[.24,-.02,.08]);return G(im,x,y,420*float(E3((t-.30)/.12)),k=1.) if t>.3 else im
    def i3(s,t,T,W,H):
        m=s.m('dad9');w=wt('dad9','you')-s.t0;k=float(E3((t-w+.15)/.3));p=(0,2.45,0);return s.go(t,W,H,'sadak',N14(expo=1.44),[(0,((.95,-.75,.80),(.10,2.5,1.28),50,.05))],[('dad',{**khada(t),'lean':.10*k,'head':(-.25,-.06,.05*m),'hL':dict(p=(lerp(-.27,-.36,k),lerp(.05,.46,k),lerp(.66,.96,k)),hand='open',dir=(-.1,1,.3),z='top')},face('khush',eyes='dot',look=(.4,.2),**talk(m,'smirk')),p,PI)],[s.belt(p,PI,t)])
    # ---------------------------------------------------------------- the best week
    def j1(s,t,T,W,H):
        x=-1.7+.85*t;h=PI*1.5-.35;tq={'hR':dict(p=(.28,.42,.92),hand='hold',dir=(.05,1,-.1),z='top',over=torch)};a=(x+.55,.35);b=(x-.45,.10);d=(x-1.25,.45);bo=.05*abs(S_(t*9));im=s.go(t,W,H,'bazaar',N14(),[(0,((.9,-3.9,1.05),(-.35,.3,1.02),56,-.06))],[('dad',{**chal(t*1.0,.9),**tq},face('khush',eyes='happy'),a,h),('leo',{**chal(t*1.5,1.),'hip':(0,0,bo),'hR':dict(p=(.28,.42,.98),hand='hold',dir=(.05,1,.05),z='top',over=torchu)},face('hasna'),b,h),('maya',{**chal(t*1.5+.5,1.),'hip':(0,0,.05-bo)},face('khush',eyes='happy'),d,h)],[s.belt(a,h,t*2,sw=.25)]);im=roshni(im,s.px(own(a,h,.30,.62,.92)),s.px(own(a,h,.36,2.6,.05)),40,360,.75);return roshni(im,s.px(own(b,h,.26,.52,.84)),s.px(own(b,h,.30,2.0,.25)),20,260,.70)
    def j2(s,t,T,W,H):
        p=(1.30,1.62);h=PI/2+.30;L=[((.76+.05*S_(i*2.3),1.98,1.24-((t*.9+i*.19)%.95)*.24),.012) for i in range(6)];im=s.go(t,W,H,'novak_ghar',GR(expo=1.42),[(0,((.35,-.55,1.05),(1.0,1.95,1.02),48,.05))],[('leo',{**khada(t),'lean':.12,'head':(.05,-.05,0),'hL':dict(p=(-.16,.28,.78),hand='fist',dir=(.3,.4,.3),z='top'),'hR':dict(p=(.10,.50,1.16+.03*S_(t*12)),hand='hold',dir=(-.1,.8,-.4),z='top')},face('khush',eyes='dot',look=(-.3,.3)),p,h)],[s.bowl2.at((.75,2.2,.70),k=1.15) if False else s.bowl2.at((.75,2.2,.70),Rz(0),1.15),s.fishy.at((.75+.05*S_(t*3),2.015,.90),Rz(0),1.35),puff(L,'#c8643c')]);return im
    def j3(s,t,T,W,H):
        x=6.0;p=(x+.02,2.98,1.24);j=.03*S_(t*10);a=(x-.62,2.62,.12);return s.go(t,W,H,'sadak',N14(),[(0,((x-1.6,-1.7,1.15),(x-.15,3.0,1.60),60,.06))],[('dad',{**khada(t),'air':1,'head':(0,.15,0),'hR':dict(p=(.16,.24,1.52+j),hand='hold',dir=(0,.1,1),z='top'),'hL':dict(p=(-.18,.20,.72),hand='fist',dir=(0,.5,.3),z='top')},face('normal',mouth='tongue',look=(0,-.6)),p,PI-.2),('leo',{**khada(t+1),'lean':.10,'head':(-.10,.18,0),'hL':dict(p=(-.06,.40,.98),hand='fist',dir=(0,1,.2),z='top'),'hR':dict(p=(.12,.40,.80),hand='fist',dir=(0,1,.2),z='top')},face('normal',mouth='grit',look=(.2,-.7)),a,PI*1.5-.15)],[s.ldr.at((x,2.80,.12),Rx(-.06),1.35)],free=True)
    def j4(s,t,T,W,H):
        w=wt('n10','mailbox')-s.t0;MP=(-6.75,3.0);LP=(-7.62,2.55);j=.45*S_(t*13)*(t>w-.2);k=float(E3((t-w+.45)/.25));R=np.array(own(LP,PI*1.5-.35,.10,.50,lerp(.80,1.08,k)));c_=t<w;q=own(MP,PI,.02,.40,.36);f=face('rona',eyes='squeeze',mouth='shout',k=.8,laal=.5) if c_ else face('hasna',eyes='happy',mouth='open',k=.7)
        return s.go(t,W,H,'padosi',N14(),[(0,((-6.5,-.45,1.10),(-7.10,2.9,1.02),52,.05))],[('mum2',{**khada(t),'baal':khare_baal(s.now),'head':(.1,-.10,0),'hL':dict(p=(-.15,.40,.86),hand='flat',dir=(.7,.6,0),z='top'),'hR':dict(p=(.17,.40,.80),hand='flat',dir=(-.7,.6,0),z='top')},face('thaka',bags=1,mouth='wavy') if c_ else face('khush',bags=1,eyes='dot',look=(-.2,.5)),MP,PI),('baby',{**khada(t),'kat':1,'head':(.2,.05,.12*S_(t*17)*c_),'hL':dict(p=(-.30,.22,1.05),hand='open',dir=(-.2,.6,1),z='top'),'hR':dict(p=(.30,.22,1.05),hand='open',dir=(.2,.6,1),z='top')},f,tuple(q),PI+.15),('leo',{**khada(t+1),'head':(-.05,-.05,0),'hR':dict(world=tuple(R),hand='hold',dir=(.5,.1,.6),z='top')},face('khush',eyes='dot',look=(.4,.2)),LP,PI*1.5-.35)],s.gate((-7.13,4.02),1.25,'#3f8fae')+[s.ujala_().at((-7.13,4.02,0)),s.kd.at(R+[.04,-.03,-.02],Ry(j),.80)],hide=lambda c_,col:(np.asarray(col)[:,1]<np.asarray(col)[:,0]*1.12)&(c_[:,0]>-7.35)&(c_[:,0]<-4.6)&(c_[:,1]>2.0)&(c_[:,1]<3.98)&(c_[:,2]>.09)&(c_[:,2]<1.15))
    def perh(s):
        if not hasattr(s,'_pr'):s._pr=chhota_ped()
        return s._pr.at((0,-.3,0))
    def j5(s,t,T,W,H):
        w=wt('n10','does')-s.t0;b=wt('n10','purpose')-s.t0;up=float(E3((t-w+.25)/.55));C0=np.array([.62,-1.15,.0]);C1=np.array([1.22,-.36,2.08]);P=C0+(C1-C0)*up;P[2]+=.35*S_(PI*up);D=(-.55,-1.55);L_=(-1.35,-1.75);M_=(1.55,-1.85)
        return s.go(t,W,H,'maidan',N14(),[(0,((.25,-5.3,1.15),(.15,-1.,1.35),58,.05)),(b-.40,((.95,-1.75,2.40),(1.22,-.36,2.48),42,-.05))],[('dad',{**khada(t),'head':(-.25*(1-up),.15*up,0),'hL':dict(p=(-.32,.14,.62+.2*up),hand='open',dir=(-.6,.3,.4),z='top')},face('thaka',eyes='half',mouth='flat',look=(.4,-.5*up)),D,PI),('leo',{**khada(t+1),'head':(-.25,.15*up,0)},face('hairan',eyes='dot',mouth='o',look=(.5,-.6*up)),L_,PI),('maya',{**khada(t+2),'head':(.25,.15*up,0)},face('hasna',look=(-.4,-.5*up)),M_,PI)] if t<b-.40 else [],[s.perh(),s.cat.at(P,Rz(.2*S_(PI*up)+.05*S_(t*2)),.95)],hide=KHAMBA)
    # ---------------------------------------------------------------- the white house
    HV=(0,4.50,.24)
    KM=((-2.25,4.44,3.02,.5),(2.25,4.44,3.02,-.5),(-4.2,4.44,3.0,.7),(4.3,4.44,3.0,-.7),(-4.35,4.44,6.2,.5),(4.4,4.44,6.2,-.5),(-1.65,4.44,6.2,.2),(1.75,4.44,6.2,-.2),(-5.0,3.84,3.3,.5),(-6.8,3.84,3.3,.8),(-5.0,3.84,6.8,.5),(6.7,4.44,6.2,-.8))
    def kams(s,k=1.,n=12,look_=None,t=0.):
        o=[]
        for i,(x,y,z,yw) in enumerate(s.KM[:n]):
            if look_ is not None:yw=math.atan2(look_[0]-x,y-look_[1])
            o+=s.kam((x,y,z),yw*k,-.40,True,k=1.9)
        return o
    def k1(s,t,T,W,H):
        w=wt('n11','huge')-s.t0;y=min(-1.6+1.15*t,.2);a=(-.45,y);b=(.55,y-.25);st=y<.2;q=lambda o:chal(t*1.05+o,.9) if st else khada(t+o);im=s.go(t,W,H,'haveli',N14(expo=1.32),[(0,((1.7,-4.4,.95),(.1,.6,1.35),58,-.05)),(w-.20,((-.85,-6.0,1.55),(.1,4.5,2.95),72,.05))],[('dad',q(0),face('normal'),a,.05),('leo',{**q(.4),'head':(0,.12,0)},face('hairan',mouth='o'),b,-.05)],s.gate(s.HV,0,'#3b4366')+s.kams(1.)+[s.belt(a,.05,t*2)],free=t>w-.20);return im
    def k2(s,t,T,W,H):
        w=wt('n11','twelve')-s.t0;k=float(E3((t-.25)/.35));A=(0,.4);return s.go(t,W,H,'haveli',N14(expo=1.40),[(0,((-3.15,2.3,2.35),(-2.25,4.4,2.92),44,.06)),(.62,((3.6,1.2,2.2),(3.3,4.4,2.95),52,-.06)),(w-.14,((.4,-2.8,2.4),(.0,4.5,4.35),78,.0))],[],s.gate(s.HV,0,'#3b4366')+s.kams(k,12,A),free=True)
    def k3(s,t,T,W,H):
        a=[0.,wt('n11','at')-s.t0,wt('n11','single')-s.t0+.1];i=max(j for j,x in enumerate(a) if t>=x);v=t-a[i];hv=lambda t_:{**khada(t_),'hL' if i%2 else 'hR':dict(p=((-1 if i%2 else 1)*.40,.10,1.36+.02*S_(t*9)),hand='open',dir=((-1 if i%2 else 1)*(.2+.45*S_(t*10)),0,1),z='top')};E=((1.3,2.6,2.75),(-1.4,2.6,2.75),(.6,2.7,2.75))[i];p=(0,.6);l=(0.,.55,1.15 if i<2 else 1.35);h=math.atan2(-(E[0]-p[0]),E[1]-p[1]);im=s.scene('haveli',(E,l,(56,56,44)[i],(.05,-.05,0)[i]),NIGHT(expo=1.75),[('dad',hv(t),face('khush',eyes='happy',mouth='grin'),p,h),('leo',{**khada(t+1),'head':(.2,.1,0)},face('hairan',eyes='dot',mouth='line',look=(-.3,-.4)),(p[0]+(.95 if i!=1 else -.95),p[1]-.10),h)],props=[s.belt(p,h,t)],W=W,H=H);im=cctv(im,t,f'CAM {(3,7,12)[i]:02d}');return FXM.flash(im,.5*(1-v/.10)) if v<.10 and hasattr(FXM,'flash') else im
    def k4(s,t,T,W,H):
        m=s.m('leo5');w=wt('leo5','this')-s.t0;k=float(E3((t-.05)/.2));p=(.45,1.0);return s.go(t,W,H,'haveli',N14(),[(0,((-.25,-1.15,1.05),(.30,1.1,1.08),46,.05))],[('leo',{**khada(t),'head':(.20*(t<w)-.1,.03,.07*m),'hL':dict(p=(-.40,.10,1.10),hand='point',dir=(-.5,-.6,.7),z='top') if t>w-.1 else dict(p=(-.27,.05,.70))},face('hairan',eyes='wide',look=(-.4,-.2),**talk(m,'o')),p,PI)],s.gate(s.HV,0,'#3b4366'))
    # ---------------------------------------------------------------- Tyler
    def l1(s,t,T,W,H):
        w=wt('n12','opens')-s.t0;o=1.25*float(E3((t-w+.10)/.35));A=(-.80,3.35,.24);B_=(.92,3.20,.24);h=.18;R=own(A,h,-.02,.44,1.05);j=.25*S_(t*14)*(t<w+.2);x=(0,3.92,.24);im=s.go(t,W,H,'haveli',N14(),[(0,((-1.9,.35,1.75),(-.15,4.0,1.35),54,.05)),(w-.05,((.15,.1,1.85),(.0,4.2,1.25),50,-.05))],[('dad',{**khada(t),'head':(-.05,-.18 if t<w+.2 else -.03,0),'hL':dict(p=(-.14,.38,.98),hand='fist',dir=(.3,.3,.8),z='top'),'hR':dict(p=(.16,.38,.90),hand='hold',dir=(-.2,.3,1),z='top')},face('soch',look=(0,.8)) if t<w+.2 else face('hairan'),A,h),('leo',{**khada(t+1),'head':(0,.03,0)},face('normal'),B_,.0)]+([('tylerp',{**khada(t),'head':(0,.02,0)},face('normal',eyes='dot',mouth='line'),(.0,4.30,.24),PI)] if o>.35 else []),s.gate(s.HV,o,'#3b4366')+[s.ujala_().at((0,4.50,.24)),s.ring.at(R,Rz(h)@Ry(j),1.)]);return im
    def drw(s,t,W,H,keys,q,f,ex=(),**k):
        """Tyler in the open door"""
        return s.go(t,W,H,'haveli',N14(expo=1.46),keys,[('tylerp',{**khada(t),**q},f,(0,3.95,.24),PI)]+list(ex),s.gate(s.HV,1.25,'#3b4366')+[s.ujala_().at((0,4.50,.24))],**k)
    def l2(s,t,T,W,H):
        a=wt('n12','pajamas')-s.t0;b=wt('n12','rockets')-s.t0;im=s.drw(t,W,H,[(0,((.25,1.55,1.32),(.0,3.95,1.32),46,.04)),(a-.12,((-.30,2.15,.98),(.0,3.95,.98),42,-.04))],{'head':(0,.02,0),'kat':1 if t>a-.12 else 0,'hL':dict(p=(-.27,.03,.66)) if t<b+.3 else dict(p=(.10,.24,.88),hand='flat',dir=(.8,.1,.2),z='top'),'hR':dict(p=(.27,.03,.66)) if t<b+.3 else dict(p=(-.10,.25,.80),hand='flat',dir=(-.8,.1,.2),z='top')},face('normal',eyes='dot',mouth='line') if t<a else face('sharm',eyes='dot',mouth='wavy',look=(.2,.4)),free=t>a-.12);return FX.sparkle(im,*s.px((.10,3.7,1.12)),130,1.,t*2) if b<t<b+.35 else im
    def l3(s,t,T,W,H):return s.go(t,W,H,'haveli',N14(),[(0,((.62,5.0,1.45),(.48,3.1,1.33),44,.04))],[('leo',{**khada(t),'head':(0,.02,0)},face('hairan',eyes='wide',look=(0,0),mouth='line',blink=blink(t+.6)),(.48,3.1,.24),0.)],[],hide=lambda c_,col:c_[:,1]>4.2) if False else s.go(t,W,H,'haveli',N14(),[(0,((.15,-1.35,1.12),(.1,1.0,1.10),42,.04))],[('leo',{**khada(t),'head':(0,.02,0)},face('hairan',eyes='wide',look=(0,0),mouth='line'),(.1,1.0),PI)],[])
    def l4(s,t,T,W,H):return s.drw(t,W,H,[(0,((.02,1.95,1.38),(.0,3.95,1.36),40,-.03))],{'head':(0,.02,0)},face('hairan',eyes='wide',look=(0,0),mouth='line'))
    def l5(s,t,T,W,H):
        m=s.m('tyler1');w=wt('tyler1',"i'm")-s.t0;return s.drw(t,W,H,[(0,((-.45,1.75,1.36),(.0,3.95,1.30),44,.05)),(w-.10,((.35,1.95,1.38),(.02,3.95,1.36),40,-.05))],{'lean':.10,'head':(0,-.02,.06*m),'hR':dict(p=(.30,.36,1.02+.05*m),hand='point',dir=(-.1,1,.3),z='top')} if t<w else {'head':(0,.02,.07*m),'hL':dict(p=(-.36,.20,1.0+.05*m),hand='open',dir=(-.5,.4,.8),z='top'),'hR':dict(p=(.36,.20,1.0+.05*m),hand='open',dir=(.5,.4,.8),z='top')},face('gussa',eyes='dot',look=(0,.1),**talk(m,'flat')) if t<w else face('dara',eyes='dot',**talk(m,'wavy')))
    # ---------------------------------------------------------------- grandmother Rose
    WP=(-.15,.55)
    def rose_(s,t,q=None,f=None):return ('rose',{**baitha(t,.44),'desk':0,'hL':dict(p=(-.24,.16,.66),hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.24,.16,.66),hand='flat',dir=(-.2,1,0),z='top'),**(q or {})},f or face('khush',eyes='dot'),s.WP,PI)
    def hall(s,t,W,H,keys,act,pr=(),L=None,**k):
        tx=s.tasveer('crane',s.tasveer_crane);u=lambda q:chipka(s,q,tx,[(-2.85,2.84,2.57),(-1.55,2.84,2.57),(-1.55,2.84,1.07),(-2.85,2.84,1.07)],.90);return s.go(t,W,H,'haveli_andar',L or GR(expo=1.45),keys,act,pr,under=u,**k)
    def tasveer_crane(s):
        im=s.scene('kontrol',((0.,-2.6,1.45),(0,-.6,1.36),36,0.),'ghar_din',[('crane',{**khada(0),'hL':dict(p=(-.02,.24,.98),hand='flat',dir=(1,.1,.1),z='top'),'hR':dict(p=(.02,.26,1.04),hand='flat',dir=(-1,.1,.1),z='top')},face('ghamand',eyes='half',mouth='smirk'),(0,-.6),PI)],props=[],W=960,H=540);return im[20:520,264:696].copy()
    def m1(s,t,T,W,H):
        w=wt('n13','wheelchair')-s.t0;y=1.35-.80*float(E3((t-.35)/1.1));P=(-.15,y);a=('tylerp',{**khada(t),'head':(.4,0,0)},face('normal',eyes='dot',look=(-.5,0)),(1.10,.15),PI);r=s.rose_(t,{'head':(0,.03,0)});r=(r[0],r[1],r[2],P,PI);return s.hall(t,W,H,[(0,((1.5,-2.6,1.35),(.0,.9,1.15),54,-.05)),(w-.10,((-.75,-1.95,1.05),(-.12,.6,.98),48,.04))],[a,r] if t<w-.10 else [r],[s.wc.at((*P,0))])
    def m2(s,t,T,W,H):
        m=s.m('rose1');w=wt('rose1','this')-s.t0;return s.hall(t,W,H,[(0,((-.35,-1.55,1.05),(-.15,.55,1.02),44,.04)),(w-.10,((.85,-2.1,1.15),(.22,.45,1.05),48,-.05))],[s.rose_(t,{'head':(-.05 if t<w else -.25,.03,.06*m),'hL':dict(p=(-.36,.30,.98+.04*m),hand='open',dir=(-.4,.5,.8),z='top') if t<w else dict(p=(-.24,.16,.66),hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.24,.16,.66),hand='flat',dir=(-.2,1,0),z='top')},face('khush',eyes='dot',**talk(m,'smile')) if t<w else face('gussa',eyes='dot',look=(.5,0),**talk(m,'flat')))]+([('tylerp',{**khada(t+1),'head':(.25,-.06,0),'hR':dict(p=(.12,.30,.88),hand='hold',dir=(-.1,.3,1),z='top',over=mug),'hL':dict(p=(-.12,.30,.86),hand='flat',dir=(.6,.4,.3),z='top')},face('sharm',eyes='dot',mouth='wavy',look=(-.4,.4)),(.88,.45),PI+.1)] if t>w-.12 else []),[s.wc.at((*s.WP,0))])
    def m3(s,t,T,W,H):
        k=min(t*.52,1.5);st=lambda x:.17*max(0,math.floor((x-.60)/.26)+1)+.0;X=1.05+k*.55;xr=X+.30;xd=X-.42;zz=lambda x:.17*max(0,(x-.60)/.26+.62);h=PI*1.5-.42;D=(xd,1.72,zz(xd));R=(xr,1.80,zz(xr));im=s.hall(t,W,H,[(0,((-.9,-3.0,1.55),(1.35,1.8,1.55),56,.05))],[('rose',{**chal(t*.7,.5),'lean':.14,'hR':dict(p=(.26,.10,.92),hand='fist',dir=(.3,.6,.2),z='top')},face('khush',eyes='dot',look=(.2,-.2)),R,h),('dad',{**chal(t*.7+.5,.5),'lean':.12,'head':(0,.06,0),'hR':dict(p=(.20,.50,1.02),hand='flat',dir=(0,1,.2),z='top'),'hL':dict(p=(-.10,.50,.92),hand='flat',dir=(.2,1,.2),z='top')},face('pyaar',eyes='dot',look=(.3,-.3)),D,h)],[s.wc.at((-.35,1.2,0),Rz(-.5)),s.belt(D,h,t)],free=True);return im
    def m4(s,t,T,W,H):
        w=wt('n14','never')-s.t0;return s.hall(t,W,H,[(0,((-.6,-2.0,1.30),(-2.3,1.6,1.25),54,-.05)),(w-.10,((-1.6,-.55,1.30),(-2.2,2.8,1.65),50,.05))],[('tylerp',{**baitha(t,.34),'desk':0,'head':(-.45,.10,0)},face('dukhi',eyes='dot',look=(.4,-.6),mouth='line'),(-3.22,1.12),PI)] if t<w-.015 else [('tylerp',{**khada(t),'head':(0,.10,0)},face('normal'),(-1.45,1.35),.25)],[],L=GR(expo=1.25))
    # ---------------------------------------------------------------- the tower of screens
    def nazar(s):
        """eight little pictures from security cameras"""
        def f():
            L=[];V_=(('sadak',(-3,-4,4.2),(1,3.5,.6)),('padosi',(4.9,-1.2,3.7),(2.5,2.9,.6)),('bazaar',(3.,-4.6,4.),(-1,2.4,.6)),('haveli',(-3.5,-1.0,3.6),(.2,4.,.9)),('schoolyard',(-4,-5,4.2),(1,4,.8)),('padosi',(-5.2,-1.2,3.7),(-7.1,2.9,.6)),('bandar',(3,-4,3.8),(-1,1.5,.3)),('sadak',(12,-1.,3.4),(9.2,4.0,.7)))
            for i,(p,e,l) in enumerate(V_):L.append(cctv(s.scene(p,(e,l,62,0.),NIGHT(expo=1.7),[],props=[x for x in(s.gate(s.HD) if i==1 else s.gate((-7.13,4.02),0,'#3f8fae') if i==5 else s.gate(s.PS,0,'#2f4f9e') if i==7 else s.gate(s.HV,0,'#3b4366') if i==3 else [])],W=432,H=240),i*.7,f'CAM {i*7+3:02d}'))
            return L
        return s.tasveer('nazar',f)
    def deewar(s,im,L,o=0):
        n=0
        for z in(3.09,2.02,.95):
            for x in(-2.85,-.95,.95,2.85):im=chipka(s,im,L[(n*3+o)%len(L)],[(x-.86,2.85,z+.475),(x+.86,2.85,z+.475),(x+.86,2.85,z-.475),(x-.86,2.85,z-.475)],1.05);n+=1
        return im
    def m5(s,t,T,W,H):
        L=s.nazar();w=wt('n14','watching')-s.t0;return s.go(t,W,H,'kontrol',look('ghar_raat',expo=1.35),[(0,((-1.5,-4.1,1.45),(.1,1.8,1.95),66,.05)),(w-.10,((.95,.10,1.38),(.10,1.62,1.36),48,-.05))],[('crane',{**khada(t),'head':(.25*S_(t*1.4),.06,0),'hL':dict(p=(-.22,-.16,.80),hand='fist',dir=(.6,-.2,0)),'hR':dict(p=(.22,-.16,.80),hand='fist',dir=(-.6,-.2,0))},face('normal'),(.1,-.35),0.)] if t<w-.10 else [('crane',{**khada(t),'head':(.10*S_(t*1.5),.02,0)},face('ghamand',eyes='half',look=(.5*S_(t*1.8),0),mouth='flat'),(.05,1.45),PI-.25)],[],under=lambda q:s.deewar(q,L,int(t*1.2)))
    # ---------------------------------------------------------------- the coat is warm
    def n1(s,t,T,W,H):
        w=wt('n15','he')-s.t0;y=3.4-1.05*min(t,1.35);z=.24 if y>2.95 else .12 if y>2.6 else 0.;a=(-.42,y,z);b=(.45,y+.05,z);st=t<1.35;q=lambda o:chal(t*1.0+o,.8) if st else khada(t+o);im=s.go(t,W,H,'haveli',N14(),[(0,((1.6,-1.6,1.25),(.0,2.7,1.15),54,-.05)),(w-.08,((-.60,.10,.80),(-.38,2.3,.16),44,.05))],[('tylerp',{**q(0),'head':(0,-.22 if t>w-.1 else 0,0)},face('sharm',eyes='dot',look=(.1,.8 if t>w-.1 else 0),mouth='line'),a,PI),('leo',{**q(.5),'head':(.2,0,0)},face('normal',eyes='dot',look=(-.4,0)),b,PI)],s.gate(s.HV,1.25,'#3b4366')+[s.ujala_().at((0,4.50,.24))],free=t>w-.08);return im
    TP=(-.45,1.9);LQ=(.45,1.9)
    def n2(s,t,T,W,H):
        m=s.m('tyler2');w=wt('tyler2','your')-s.t0;return s.go(t,W,H,'haveli',N14(),[(0,((.10,-.55,1.10),(-.30,1.9,1.08),44,.05)),(w-.08,((-.95,-.15,1.12),(-.38,1.9,1.12),42,-.04))],[('tylerp',{**khada(t),'head':(-.10 if t<w else -.30,-.10 if t<w else .0,.05*m),'hL':dict(p=(-.10,.22,.78),hand='fist',dir=(.7,.2,0),z='top'),'hR':dict(p=(.10,.22,.78),hand='fist',dir=(-.7,.2,0),z='top')},face('sharm',eyes='dot',look=(.1,.6) if t<w else (.5,0),**talk(m,'line' if t<w else 'smile')),s.TP,PI),('leo',{**khada(t+1),'head':(.30,0,0)},face('hairan' if t>w else 'normal',eyes='dot',look=(-.5,0),mouth='line'),s.LQ,PI)],s.gate(s.HV,1.25,'#3b4366')+[s.ujala_().at((0,4.50,.24))])
    def n3(s,t,T,W,H):
        m=s.m('leo6');return s.go(t,W,H,'haveli',N14(),[(0,((.25,-.25,1.10),(.42,1.9,1.12),42,.04))],[('leo',{**khada(t),'head':(.12,.0,.06*m)},face('pyaar',eyes='dot',look=(-.4,0),**talk(m,'smile')),s.LQ,PI)],s.gate(s.HV,1.25,'#3b4366')+[s.ujala_().at((0,4.50,.24))])
    # ---------------------------------------------------------------- the whole city has seen it
    def video(s,t,i=0):
        """the dad on the security tape; i = coat, flashlight, pants"""
        p=(0,1.2);h=PI+.25;K=(((-.9,-1.5,2.0),(0,1.2,1.02),40),((-1.25,-.55,1.22),(-.17,.70,.96),36),((.45,-.55,1.1),(.0,1.15,.60),40),((1.6,-3.6,2.9),(0,1.2,.9),46))[i];return K,p,h
    def vframe(s,t,i,W,H):
        (e,l,f),p,h=s.video(t,i);w=.02*S_(t*7);q=s.tq(khada(t));q['hL']=dict(p=(-.14,.20,.72+w),hand='fist',dir=(.6,.2,-.2),z='top');im=s.scene('padosi',(e,l,f,.03),NIGHT(expo=1.75),[('dad',{**q,'kat':1},face('normal',look=(.3,0)),p,h)],props=s.gate(s.HD)+[s.belt(p,h,t)],W=W,H=H,hide=CHESS);return cctv(im,t)
    def o1(s,t,T,W,H):
        w=wt('n16','video')-s.t0;tex=s.tasveer('vid',lambda:s.vframe(.4,3,640,384));V0=(0,1.55,1.02);sc=2.1;f=lambda x,z:np.array([V0[0]+x*sc,V0[1]-.108*sc,V0[2]+z*sc]);u=lambda q:chipka(s,q,tex,[f(-.40,.58),f(.40,.58),f(.40,.10),f(-.40,.10)],1.04);P=(('fisher',-1.35,-.55),('kid1',-.62,-.95),('mum2',.15,-.60),('novak',.95,-.70),('teacher',1.62,-.45));B_=s.dabba2()
        return s.go(t,W,H,'bazaar','subah',[(0,((-1.3,-4.6,1.75),(.05,.9,1.25),56,.05)),(w-.10,((.25,-1.35,1.70),(.0,1.5,1.72),52,-.04))],[(n,{**khada(t+i),**({'baal':khare_baal(s.now)} if n=='mum2' else {}),'head':(0,.04,.03*S_(t*2+i))},face('normal'),(x,y),0.) for i,(n,x,y) in enumerate(P)] if t<w-.10 else [],[B_.at((0,1.6,.40)),B_.at((.05,1.62,-.20),Rz(.03),1.05),s.tv.at(V0,Rz(0),sc)],under=u,free=True)
    def dabba2(s):
        if not hasattr(s,'_d2'):T=Thing();T.box(0,0,0,1.7,.60,.62,'#c98a4a','wood',.02);[T.box(0,-.305,.08+.18*i,1.72,.02,.12,'#b0743a','wood',.008) for i in range(3)];s._d2=T
        return s._d2
    def o2(s,t,T,W,H):
        a=wt('n16','flashlight')-s.t0-.14;b=wt('n16','pants')-s.t0-.14;i=0 if t<a else 1 if t<b else 2;v=t-(0,a,b)[i];im=s.vframe(t,i,W,H);L=int(W*.045*math.exp(-9*v));im=FX.zoomblur(im,W/2,H/2,.06*math.exp(-12*v)) if v<.2 and hasattr(FX,'zoomblur') else im;return cv2.rectangle(im.copy(),(int(W*.08)-L,int(H*.10)-L),(int(W*.92)+L,int(H*.90)+L),(255,194,26),max(2,int(W*.004)),cv2.LINE_AA)
    def o5(s,t,T,W,H):
        a=(0.,.42,.84);k=sum(min(max((t-q)/.20,0),1) for q in a);z=dict(p=(.05,.33,1.13),hand='point',dir=(-.05,.0,1),z='top');I=[s.chehra(t,W,H,'novak','novak_ghar',DIN,(-.35,-1.2,1.15),(-.25,.7,1.14),{'hR':dict(p=(.06,.34,1.10),hand='point',dir=(-.05,0,1),z='top')},face('shaitan',eyes='half',mouth='smirk',look=(.4,0)),(-.25,.7))]
        if t>=a[1]:I.append(s.chehra(t+1,W,H,'bell','bakery',DIN,(.9,-1.5,1.08),(.9,.4,1.06),{'hR':z},face('khush',eyes='happy',mouth='smile'),(.9,.4)))
        if t>=a[2]:I.append(s.chehra(t+2,W,H,'fisher','bandar','subah',(.1,-2.0,1.2),(.1,.0,1.20),{'hR':dict(p=(.05,.34,1.12),hand='point',dir=(-.05,0,1),z='top')},face('ghamand',eyes='dot',look=(-.4,0)),(.1,.0)))
        return split3(I+[None]*(3-len(I)),W,H,k)
    # ---------------------------------------------------------------- the police wait
    FP=(.42,.58,.64);CP=(0,1.45)
    def daftar(s,t,W,H,keys,act,pr=(),L=None,ring=0.,rc=True,**k):
        x,y,z=s.FP;j=ring*S_(t*70)*.012;return s.go(t,W,H,'thana',L or look(DIN,expo=1.05),keys,act,[s.fone.at((x+j,y,z),Rz(-.2),1.25)]+([s.rcv.at((x+j,y+.03,z+.225+.05*ring*abs(S_(t*24))),Rz(-.2)@Ry(.10*ring*S_(t*40)),1.25)] if rc else [])+list(pr),**k)
    def chf(s,t,q,f,h=PI):return ('chief',{**khada(t),'desk':1,**q},f,s.CP,h)
    def o6(s,t,T,W,H):
        w=wt('n16','for')-s.t0;hm=dict(hL=dict(p=(-.22,.40,.70),hand='flat',dir=(.4,.9,0),z='top'),hR=dict(p=(.22,.40,.70),hand='flat',dir=(-.4,.9,0),z='top'));return s.daftar(t,W,H,[(0,((-1.3,-2.9,1.55),(.05,1.0,1.05),56,.05)),(w-.10,((.95,-.75,1.12),(.30,.95,.98),48,-.05))],[s.chf(t,{**hm,'lean':.22,'head':(-.10,-.08,0)},face('normal',eyes='dot',look=(.4,.6),mouth='line')),('cop1',{**khada(t+1),'lean':.10,'head':(-.4,-.04,0)},face('normal',eyes='dot',look=(.5,.5),mouth='line'),(-1.25,1.05),PI+.5*-1),('cop2',{**khada(t+2),'lean':.10,'head':(.4,-.04,0)},face('normal',eyes='dot',look=(-.5,.5),mouth='line'),(1.42,1.0),PI+.45)])
    def p1(s,t,T,W,H):
        a=[wt('n17',x,n)-s.t0-.10 for x,n in(('one',1),('two',1),('three',1))];i=max([j for j,x in enumerate(a) if t>=x] or [0]);v=t-a[i];hm=dict(hL=dict(p=(-.22,.40,.70),hand='flat',dir=(.4,.9,0),z='top'),hR=dict(p=(.18,.38,.70),hand='flat',dir=(-.4,.9,0),z='top'));Q=({**hm,'lean':.18},{'lean':.28,'head':(0,-.12,.14),'hL':dict(p=(-.10,.34,.92),hand='fist',dir=(.1,-.1,1),z='top'),'hR':hm['hR']},{'lean':.62,'head':(.25,-.30,.35),**hm})[i];F=(face('normal',eyes='dot',look=(.4,.5)),face('bore',eyes='half',look=(.4,.4),mouth='flat'),face('neend',eyes='closed',mouth='open',k=.3))[i]
        im=s.daftar(t,W,H,[(0,((.55,-1.15,1.15),(.22,1.2,1.02),50,(.03,-.03,.03)[i]))],[s.chf(t,Q,F)],L=look(DIN,expo=(1.08,1.0,.94)[i]));k=1+.35*math.exp(-14*v);return nishan(im,s.tasveer(f'din{i}',lambda:din_card(i+1)),235,300,320*k)
    def p2(s,t,T,W,H):
        w=.15;im=s.daftar(t,W,H,[(0,((.62,-.95,.95),(.40,.62,.78),40,.05))],[s.chf(t,{'lean':.45,'kat':1,'head':(0,-.15 if t<w+.1 else .02,.0),'hL':dict(p=(-.24,.36,.70),hand='flat',dir=(.4,.9,0),z='top'),'hR':dict(p=(.24,.36,.70),hand='flat',dir=(-.4,.9,0),z='top')},face('hairan',eyes='wide',mouth='o') if t>w+.1 else face('neend',eyes='closed'))],ring=1. if t>w else 0.);x,y=s.px((s.FP[0],s.FP[1],.90));return FX.speedlines(im,x,y,.26,int(t*14),34,560) if t>w else im
    def p3(s,t,T,W,H):
        w=wt('man1','pizza')-s.t0;h=PI-.10;q=own(s.CP,h,.395,.10,1.31);m=s.m('man1');return s.daftar(t,W,H,[(0,((-.45,-1.05,1.25),(.05,1.4,1.28),46,.04)),(w-.10,((.35,-.55,1.32),(.05,1.4,1.34),40,-.03))],[s.chf(t,{'desk':0,'head':(-.05,-.02,.06 if t<w else -.04),'hR':dict(p=(.40,.12,1.26),hand='fist',dir=(-.1,.1,1),z='top'),'hL':dict(p=(-.22,.38,.70),hand='flat',dir=(.4,.9,0),z='top') if t>w else dict(p=(-.30,.28,1.02),hand='fist',dir=(.1,.2,1),z='top')},face('chamak',eyes='dot',look=(.3,-.2),mouth='smile') if t<w else face('bore',eyes='half',look=(0,0),mouth='flat'),h)],[s.rcv.at(q,Rz(h-PI)@Ry(PI/2+.15),1.25)],rc=False)
    def p4(s,t,T,W,H):
        m=s.m('chief1');w=wt('chief1','and')-s.t0;return s.daftar(t,W,H,[(0,((.15,-.95,1.22),(.02,1.4,1.24),46,.04)),(w-.10,((-1.75,-2.2,1.45),(.0,1.1,1.10),54,-.05))],[s.chf(t,{'lean':.16,'head':(0,.0,.07*m),'hL':dict(p=(-.36,.30,1.02+.06*m),hand='open',dir=(-.4,.4,.8),z='top'),'hR':dict(p=(.36,.30,1.02+.06*m),hand='open',dir=(.4,.4,.8),z='top')},face('gussa',eyes='dot',look=(0,0),**talk(m,'flat')))]+([(n,{**khada(t+i),'head':(g*.35,.0,g*.12),'hL':dict(p=(-.40,.16,.96),hand='open',dir=(-.8,.2,.4),z='top'),'hR':dict(p=(.40,.16,.96),hand='open',dir=(.8,.2,.4),z='top')},face('sharm',eyes='dot',mouth='wavy',look=(g*.4,-.2)),(x,1.0),PI+g*.3) for i,(n,x,g) in enumerate((('cop1',-1.35,-1),('cop2',1.50,1)))] if t>w-.12 else []))
    # ---------------------------------------------------------------- nobody says a word, except you
    def q1(s,t,T,W,H):
        o=.55+.45*S_(t*6);P=(('fisher',-1.30,.55,.45,-.5),('bell',-.45,.35,-.4,.5),('mum2',.45,.55,.4,-.5),('novak',1.30,.35,-.45,.5));B=lambda n:{'baal':khare_baal(s.now)} if n=='mum2' else {};return s.go(t,W,H,'bazaar','subah',[(0,((.7,-3.4,1.15),(.0,.5,1.08),54,-.05))],[(n,{**khada(t+i),**B(n),'head':(g,.10,.05*S_(t*4+i)),**{**kamar_h()}} if i%2==0 else {**khada(t+i),'head':(g,.10,.05*S_(t*4+i)),'hL':dict(p=(-.10,-.20,.72),hand='fist',dir=(.5,0,0)),'hR':dict(p=(.10,-.20,.72),hand='fist',dir=(-.5,0,0))},face('normal',eyes='dot',look=(l,-.6),mouth='o' if i%2 else 'flat'),(x,y),PI) for i,(n,x,y,g,l) in enumerate(P)],[])
    def q2(s,t,T,W,H):
        w=wt('n18','except')-s.t0;return s.go(t,W,H,'schoolyard','subah',[(0,((-.6,-3.2,1.12),(.0,.0,1.0),50,.04)),(w-.10,((.12,-1.75,1.10),(.0,.0,1.08),42,-.03))],[('leob',{**khada(t),'head':(0,.02,0),'hL':dict(p=(-.22,.20,.92),hand='fist',dir=(.2,.1,1),z='top'),'hR':dict(p=(.22,.20,.92),hand='fist',dir=(-.2,.1,1),z='top')},face('normal',eyes='dot',look=(.4,0)) if t<w else face('sharm',eyes='dot',mouth='wavy',look=(0,0)),(0,0),PI)],[])
    # ---------------------------------------------------------------- Friday, in class
    LS=(-2.84,.30)
    def klas(s,t,f=None,g=None,no=()):
        f=f or {};g=g or {};S0=[('tyler',(-.34,.30)),('kid1',(.34,.30)),('maya',(-2.16,.30)),('leo',s.LS)];return [(n,{**baitha(t+i*.7,mez=.62),**g.get(n,{})},f.get(n,face('normal',blink=blink(t+i))),p,PI) for i,(n,p) in enumerate(S0) if n not in no]
    def r1(s,t,T,W,H):
        return s.go(t,W,H,'kaksha',DIN,[(0,((1.7,-3.2,1.65),(-1.2,.6,1.0),58,.05))],s.klas(t,dict(leo=face('khush',eyes='dot'),maya=face('khush',eyes='dot',look=(-.4,0)),kid1=face('normal',eyes='dot',look=(-.4,0)))),[s.cork.at()])
    def r1b(s,t,T,W,H):
        w=wt('n19','coat')-s.t0;x=.35;p=(x,2.35);q={**khada(t),'lean':.10,'side':.10*S_(t*7),'head':(0,-.04,.10*S_(t*7)),'hL':dict(p=(-.20,.18,.66),hand='fist',dir=(.5,.2,-.3),z='top'),'hR':dict(p=(.20,.18,.66),hand='fist',dir=(-.5,.2,-.3),z='top')};return s.go(t,W,H,'kaksha',DIN,[(0,((-.45,-.55,1.25),(.25,2.4,1.05),50,-.05)),(w-.45,((-2.9,-1.6,1.15),(-.75,.4,1.02),52,.05))],[('kid2c',q,face('hasna',eyes='happy',mouth='grin'),p,PI)] if t<w-.45 else s.klas(t,dict(tyler=face('gussa',eyes='dot',look=(.4,0),mouth='flat'),kid1=face('hasna'),maya=face('gussa',eyes='dot',look=(-.4,0),mouth='flat'),leo=face('dukhi',eyes='dot',look=(.4,.2),mouth='flat')),dict(kid1={'side':.07*S_(t*13)})),[s.deko.at()] if t<w-.45 else [s.cork.at()],**(dict(hide=AAGE) if t<w-.45 else {}))
    def r2(s,t,T,W,H):
        w=wt('n19',"can't")-s.t0;j=.012*S_(t*37)*(t>w-.2);u=min(max((t-w)/1.0,0),1);p=s.LS;return s.go(t,W,H,'kaksha',DIN,[(0,((-2.35,-1.75,1.10),(-2.78,.3,.98),44,.04)),(w-.10,((-2.98,-1.25,1.02),(-2.84,.3,1.02),38,-.03))],[('leo',{**baitha(t,mez=.62),'side':j*2,'head':(j*3,.02+.05*u,j*3),'hL':dict(p=(-.17,.36,.68),hand='fist',dir=(.5,.7,0),z='top'),'hR':dict(p=(.17,.36,.68),hand='fist',dir=(-.5,.7,0),z='top')},face('ghamand',eyes='dot',look=(.3,0),mouth='smile') if t<w-.1 else face('gussa',eyes='wide' if u>.5 else 'dot',mouth='grit',laal=.3+.4*u),p,PI),('maya',{**baitha(t+1,mez=.62),'head':(.45,0,0)},face('dara',eyes='dot',look=(-.5,0),mouth='line'),(-2.16,.30),PI)],[s.cork.at()])
    def khara(s,t,k=1.,m=0.,q=None):
        """Leo on his chair"""
        a={**baitha(t,mez=.62)};a.pop('desk',None);b=khada(t);x,y=s.LS;o=blend(a,b,k) if k<.999 else b;return ('leo',{**{e:f for e,f in o.items() if f is not None},**(q or {})},None,(x,lerp(y,y+.10,k),.32*k),PI)
    def r3(s,t,T,W,H):
        w=wt('n19','stand')-s.t0;k=float(back(min(max((t-w+.05)/.45,0),1)));a=s.khara(t,min(k,1.));z=.32*k;a=('leo',{**a[1],'head':(0,.05,0),'hL':dict(p=(-.36,.10,.80),hand='fist',dir=(-.5,.2,-.5)),'hR':dict(p=(.36,.10,.80),hand='fist',dir=(.5,.2,-.5))},face('gussa',eyes='dot',mouth='flat',brow=(.0,.16)),(a[3][0],a[3][1],z),PI);return s.go(t,W,H,'kaksha',DIN,[(0,((-1.2,-2.7,.75),(-2.55,.35,1.25),58,.07))],[a]+s.klas(t,dict(maya=face('hairan',eyes='wide',look=(-.4,-.6),mouth='o'),tyler=face('hairan',look=(-.5,-.4),mouth='o'),kid1=face('hairan',look=(-.5,-.4),mouth='o')),no=('leo',)),[s.cork.at()])
    def r4(s,t,T,W,H):
        m=s.m('leo7');w=wt('leo7','my',2)-s.t0;b=wt('leo7','key')-s.t0;x,y=s.LS;p=(x,y+.10,.32);Q={**khada(t),'lean':.06,'head':(0,.04,.05*m),'hL':dict(p=(-.34,.16,.92),hand='fist',dir=(-.2,.2,.6),z='top'),'hR':dict(p=(.40,.14,lerp(1.0,1.40,float(E3((t-w+.05)/.2)))),hand='fist' if t<w else 'point',dir=(.1,.1,1),z='top')};im=s.go(t,W,H,'kaksha',DIN,[(0,((-2.2,-1.7,1.15),(-2.80,.35,1.42),48,.06)),(w-.08,((-3.05,-1.35,1.25),(-2.84,.4,1.52),44,-.05))],[('leo',Q,face('gussa',eyes='dot',brow=(.0,.14),**(dict(mouth='shout',k=m) if m>.1 else dict(mouth='flat'))),p,PI)],[s.cork.at()]);X,Y=s.px((x,y,1.60));return FX.speedlines(im,X,Y,.34,int(t*14),46,700) if t>b-.05 else im
    def s1(s,t,T,W,H):
        a=lambda n:face('hairan',eyes='wide',mouth='o',look=(-.4,-.3),blink=0.);x,y=s.LS;return s.go(t,W,H,'kaksha',DIN,[(0,((1.9,-2.9,1.5),(-1.1,.6,1.08),58,-.04))],s.klas(t,dict(tyler=a(0),kid1=a(1),maya=a(2)),no=('leo',))+[('leo',{**khada(t),'head':(0,.0,0),'hR':dict(p=(.36,.14,1.10),hand='fist',dir=(.1,.1,1),z='top')},face('hairan',eyes='dot',mouth='o',look=(.4,0)),(x,y+.10,.32),PI)],[s.cork.at()])
    def s2(s,t,T,W,H):
        w=wt('n20','little')-s.t0;l=wt('n20','light')-s.t0;P=(4.18,3.17,2.80);on=t>l-.12;im=s.go(t,W,H,'kaksha',DIN,[(0,((-.3,-1.6,1.25),(3.5,3.0,2.35),56,.06)),(w-.12,((3.30,1.05,1.80),(4.10,2.9,2.52),36,-.05))],[],[s.deko.at()]+s.kam(P,-.45,-.45,on,k=1.7),hide=AAGE)
        if on:q=np.array(P)+[-.10,-.62,-.42];x,y=s.px(np.array(P)+[-.12,-.55,-.40]);im=G(im,x,y,300*float(E3((t-l+.12)/.10)),(1.,.15,.2),.9)
        return im
    # ---------------------------------------------------------------- two police cars
    GH=(-4.35,4.90,.12);DS=(-4.25,3.80,.12)
    def ghar_(s,o=.0):return s.gate(s.GH,o,'#8a4a3c')
    def t1(s,t,T,W,H):
        w=wt('n21','there')-s.t0;x=max(.9-1.0*t,.1);p=(x,1.9);st=x>.1;return s.go(t,W,H,'sadak','shaam',[(0,((1.9,-2.7,1.25),(.0,2.2,1.05),54,-.05)),(w-.10,((-.6,-4.9,1.45),(-3.7,1.6,1.0),62,.05))],[('leob',{**(chal(t*1.2,.9) if st else khada(t)),'head':(0,.02,0)},face('khush',eyes='dot') if t<w-.3 else face('hairan',eyes='wide',mouth='o'),p,PI/2+.35)],s.gari((-3.1,.9),0.,t)+s.gari((-6.7,1.0),.10,t+.1)+s.ghar_(),free=t>w-.10)
    def pol(s,t,P=((-5.25,3.55),(-3.30,3.50)),f=None):return [('cop1',{**khada(t+1),'head':(-.2,0,0)},f or face('normal',eyes='dot',look=(.4,0),mouth='line'),(*P[0],.12),PI*1.5+.9),('cop2',{**khada(t+2),'head':(.2,0,0)},f or face('dukhi',eyes='dot',look=(-.4,0),mouth='line'),(*P[1],.12),PI/2-.9)]
    def t2(s,t,T,W,H):
        w=wt('n21','standing')-s.t0;return s.go(t,W,H,'sadak','shaam',[(0,((-3.3,.2,1.25),(-4.25,4.0,1.15),52,.05))],[('dad',{**khada(t),'head':(-.05,-.02,0)},face('khush',eyes='dot',look=(.2,0),mouth='line',brow=(.05,-.2)),s.DS,PI)]+s.pol(t),s.ghar_(1.1)+[s.belt(s.DS,PI,t)])
    def t3(s,t,T,W,H):
        w=wt('n21','off')-s.t0;u=float(E3((t-w+.35)/.7));a=own(s.DS,PI,.24,.26,.86);b=np.array([-4.05,3.25,.98]);R=a+(b-a)*u;P=((-5.05,3.45),(-3.42,3.28));A=s.pol(t,P);g=dict(world=tuple(R+[.03,-.06,.0]),hand='fist',dir=(-1,0,0),z='top');A[1]=('cop2',{**A[1][1],'lean':.12,'head':(.1,-.10,0),'hL':g,'hR':dict(world=tuple(R+[.17,-.02,-.10]),hand='fist',dir=(-1,0,0),z='top')},face('dukhi',eyes='dot',look=(-.4,.4),mouth='wavy'),A[1][3],PI/2-.25);return s.go(t,W,H,'sadak','shaam',[(0,((-4.95,.65,1.02),(-4.08,3.6,.86),50,-.05))],[('dad',{**khada(t),'head':(-.12,-.14,0),'hL':dict(p=(-.34,.10,.92),hand='open',dir=(-.6,.2,.6),z='top'),'hR':dict(p=(.36,.02,.92),hand='open',dir=(.6,.2,.6),z='top')},face('dukhi',eyes='dot',look=(-.2,.6),mouth='line'),s.DS,PI),A[1],],s.ghar_(1.1)+[s.ring.at(R,Rz(.2)@Ry(.12*S_(t*8)),1.0)])
    def t4(s,t,T,W,H):
        x=-4.35+.35*t;h=PI*1.5-.25;bz=.02*S_(t*9);G0=((x+1.05,2.95),(x+.05,3.25),(x-.95,3.0));zc=.12;R=np.array([x+.10,2.62,1.02+bz]);N=('chief','cop1','cop2');F=(face('gussa',eyes='squeeze',mouth='grit',laal=.5),face('dard',eyes='squeeze',mouth='grit',laal=.4),face('normal',mouth='grit',laal=.4));A=[]
        for i,(n,p) in enumerate(zip(N,G0)):
            q={**chal(t*.8+i*.3,.5),'lean':(-.18,.05,.22)[i],'hip':(0,0,-.08)};hh=(PI/2-.2,PI,PI*1.5-.2)[i];o=(.34,.0,-.34)[i];q['hL']=dict(world=(R[0]+o-.06,R[1]+.06,R[2]-.10-.10*(i!=1)),hand='fist',dir=(0,-.4,.3),z='top');q['hR']=dict(world=(R[0]+o+.06,R[1]+.06,R[2]-.10-.10*(i!=1)),hand='fist',dir=(0,-.4,.3),z='top');A.append((n,q,F[i],(p[0]-(.22 if i==0 else -.22 if i==2 else 0),p[1],zc),hh))
        return s.go(t,W,H,'sadak','shaam',[(0,((x+.9,-.55,1.15),(x+.10,3.0,1.0),54,.05))],A,[s.ring.at(R,Rz(0)@Ry(.05*S_(t*7)),2.25)])
    # ---------------------------------------------------------------- it's my fault
    LD=(-4.62,3.02,.12)
    def u1(s,t,T,W,H):
        m=s.m('leo8');w=wt('leo8',"it's")-s.t0;p=(-3.95,2.95,.12);return s.go(t,W,H,'sadak','shaam',[(0,((-3.55,.55,1.10),(-3.95,2.95,1.10),46,.04)),(w-.10,((-4.30,.85,1.12),(-3.95,2.95,1.14),40,-.04))],[('leob',{**khada(t),'side':.03*S_(t*9),'head':(0,-.02,.05*m),'hL':dict(p=(-.17,.26,.94+.04*m),hand='fist',dir=(.3,.2,.8),z='top'),'hR':dict(p=(.17,.26,.94+.04*m),hand='fist',dir=(-.3,.2,.8),z='top')},face('rona',eyes='cry',look=(-.2,-.4),brow=(.06,-.3),**talk(m,'wavy')) if t>w-.1 else face('dukhi',eyes='dot',look=(-.2,-.4),brow=(.06,-.3),**talk(m,'wavy')),p,PI)],[])
    KD=(-4.05,3.55,.12);KL=(-3.10,3.35,.12)
    def ghut(s,t,k=1.,q=None):
        """dad on one knee"""
        a=khada(t);b={**khada(t),'hip':(0,0,-.28),'fL':dict(p=(-.12,.20,0),pole=(-.1,1,.2)),'fR':dict(p=(.12,-.30,.03),pitch=-.7,pole=(.1,1,-.3))};o=blend(a,b,k) if k<.999 else b;return {**{x:y for x,y in o.items() if y is not None},**(q or {})}
    def u2(s,t,T,W,H):
        k=float(E3((t-.05)/.45));w=wt('n22',"he's")-s.t0;b=wt('n22','out')-s.t0;p=dict(hL=dict(p=(-.17,.20,.46),hand='fist',dir=(.5,.2,-.3),z='top'),hR=dict(p=(.17,.20,.46),hand='fist',dir=(-.5,.2,-.3),z='top')) if t>w-.25 else {};h=PI*1.5+.35;return s.go(t,W,H,'sadak','shaam',[(0,((-3.5,-.05,1.05),(-3.62,3.4,.98),50,-.05)),(w-.10,((-4.55,.95,.72),(-3.98,3.5,.60),44,.05)),(b-.12,((-3.35,1.05,1.05),(-3.95,3.5,.98),42,-.04))],[('dad',s.ghut(t,k,{'head':(0,-.06,0),'kat':1,**p}),face('pyaar',eyes='dot',look=(.4,-.1),mouth='smile') if t<w else face('khush',eyes='dot',look=(0,.3) if t<b else (.2,0),mouth='smirk'),s.KD,h if t<w-.10 else PI+.25)]+([('leob',{**khada(t+1),'head':(0,-.06,0)},face('dukhi',eyes='dot',look=(-.3,.1),mouth='wavy'),s.KL,PI/2-.35)] if t<w-.10 else []),[],free=w-.10<t<b-.12)
    def u3(s,t,T,W,H):
        m=s.m('dad10');w=wt('dad10','told')-s.t0;h=PI*1.5+.55;return s.go(t,W,H,'sadak','shaam',[(0,((-3.05,1.05,1.08),(-3.92,3.5,1.05),44,.04)),(w-.12,((-3.45,.60,1.05),(-3.60,3.45,1.0),46,-.05))],[('dad',s.ghut(t,1.,{'head':(.05,-.02,.05*m),'hR':dict(world=(-3.36,3.22,.98),hand='flat',dir=(1,-.2,.3),z='top')}),face('pyaar',eyes='dot',look=(.4,-.1),**talk(m,'smile')),s.KD,h),('leob',{**khada(t+1),'head':(.05,-.02,0)},face('dukhi',eyes='dot',look=(-.4,0),mouth='line'),s.KL,PI/2-.55)],[])
    def u4(s,t,T,W,H):
        m=s.m('dad10');w=wt('dad10','ever')-s.t0;k=float(E3((t-w+.10)/.45));h=PI*1.5+.10;L=(lerp(-3.10,-3.36,k),3.40,.12);return s.go(t,W,H,'sadak','shaam',[(0,((-3.0,1.15,1.10),(-3.88,3.5,1.05),42,.03)),(w-.18,((-3.55,.75,1.05),(-3.74,3.45,1.0),46,-.04))],[('leob',{**khada(t+1),'lean':.10*k,'head':(-.25*k,-.05,.10*k),'hL':dict(p=(-.14,.44,.74),hand='flat',dir=(.4,.6,.3)),'hR':dict(p=(.16,.44,.76),hand='flat',dir=(-.4,.6,.3))} if k>.1 else {**khada(t+1),'head':(0,-.03,0)},face('rona',eyes='closed' if k>.5 else 'dot',mouth='smile' if k>.5 else 'wavy',),L,PI/2-.25),('dad',s.ghut(t,1.,{'head':(-.10*k,-.03,.04*m-.06*k),'hR':dict(p=(.12,lerp(.36,.46,k),lerp(.62,.72,k)),hand='flat',dir=(-.5,.6,.2),z='top')}),face('pyaar',eyes='dot' if k<.6 else 'closed',look=(.4,-.1),**talk(m,'smile')),s.KD,h if t>w-.18 else PI*1.5+.45)],[])
    # ---------------------------------------------------------------- nobody comes
    def v1(s,t,T,W,H):
        w=wt('n23','closes')-s.t0;x=-3.1-1.9*max(0,t-w-.28)**1.6;tx=s.tasveer('dadcar',s.dad_car);im=s.go(t,W,H,'sadak','shaam',[(0,((-3.9,-2.7,1.15),(-3.0,.6,1.0),50,.05))],[('leob',{**khada(t),'head':(.25,0,0)},face('rona',eyes='cry',look=(-.5,0),mouth='wavy'),(-1.55,2.95,.12),PI)],s.gari((x,.6),0.,t),shake_=.03*math.exp(-9*max(t-w,0))*(t>w));y=.6-.665;return chipka(s,im,tx,[(x-.52,y,1.27),(x+.10,y,1.27),(x+.10,y,.92),(x-.52,y,.92)],.92)
    def dad_car(s):
        im=s.scene('kontrol',((0.,-2.35,1.45),(0,-.6,1.45),40,0.),look(DIN,expo=1.1),[('dad',{**khada(0),'head':(-.35,-.04,0)},face('dukhi',eyes='dot',look=(.5,0),mouth='smile'),(0,-.6),PI)],props=[],W=960,H=540);im=im[0:540,60:900].copy();c_=np.array([150,190,225]);return (im*.86+c_*.14).astype(np.uint8)
    def v2(s,t,T,W,H):
        p=(.62,1.72);return s.go(t,W,H,'kamra',GR(expo=1.10),[(0,((-1.35,-1.6,1.35),(.25,1.9,1.12),54,.05))],[('leo',{**khada(t),'head':(.30,.02,0),'hR':dict(p=(.18,.32,1.0),hand='flat',dir=(0,.5,1),z='top'),'hL':dict(p=(-.18,.32,1.0),hand='flat',dir=(0,.5,1),z='top')},face('dukhi',eyes='dot',look=(-.3,-.3),mouth='line'),p,PI/2+.60)],[s.ghari(1,59)])
    def v3(s,t,T,W,H):return s.go(t,W,H,'kamra',GR(expo=1.05),[(0,((-.78,.92,.80),(-1.12,1.98,.69),38,.05))],[],[s.ghari(2,0)])
    def v4(s,t,T,W,H):
        w=.95;im=s.go(t,W,H,'sadak',NIGHT(expo=1.12),[(0,((-1.6,-2.6,1.2),(.45,4.2,1.75),60,-.04))],[],[]) if t<w-.10 else None
        if im is None:
            v=t-w+.10;im=s.go(v,W,H,'kamra',GR(expo=1.0),[(0,((.02,.10,1.12),(.50,1.8,1.12),44,.03))],[('leo',{**khada(t),'head':(.10,-.06,0),'hR':dict(p=(.18,.32,.96),hand='flat',dir=(0,.5,1),z='top'),'hL':dict(p=(-.18,.32,.96),hand='flat',dir=(0,.5,1),z='top')},face('dukhi',eyes='dot',look=(-.2,.5),mouth='wavy',),(.62,1.72),PI/2+.85)],[])
        k=float(E3((t-(T-.35))/.33));return (im*(1-k)).astype(np.uint8) if k>0 else im
def kamar_h():return dict(hL=dict(p=(-.27,.06,.64)),hR=dict(p=(.27,.06,.64)))
MUSIC=dict(raag='khamaj',sa=50,tempo=104,seed='watchman3',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(9,1),(7,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.6,fade_out=.9)
def music(M):
    A=at;M.bed('masti',0,A('n2')-.2,.40,.50);M.bed('samjhao',A('n2'),A('n3')-.2,.35,.50);M.bed('masti',A('n3'),A('n5')-.2,.50,.65);M.bed('pyaar',A('n5'),A('n6')-.2,.40,.65);M.bed('rahasya',A('n6'),A('n7')-.2,.35,.50)
    M.bed('udaas',A('n7'),A('dad8')-.3,.35,.45,False);M.bed('pyaar',A('dad8'),A('n10')-.2,.40,.65);M.motif('musicbox',A('n9'),2,.6,55,A('n10')-.3,2);M.bed('masti',A('n10'),A('n11')-.2,.60,.80);M.bed('rahasya',A('n11'),A('tyler1')-.2,.45,.70);M.bed('masti',A('tyler1'),wt('n14','because')-.2,.45,.60)
    M.bed('rahasya',wt('n14','because'),A('n15')-.2,.40,.60);M.bed('pyaar',A('n15'),A('n16')-.2,.35,.50);M.bed('rahasya',A('n16'),wt('n16','three')-.1,.45,.65);M.bed('masti',wt('n16','three'),A('n18')-.2,.45,.60);M.bed('rahasya',A('n18'),A('leo7')-.2,.40,.85);M.hit(wt('leo7','key')-.05,.45)
    M.bed('udaas',A('n20'),A('n21')-.2,.25,.35,False);M.bed('udaas',A('n21'),A('n22')-.2,.40,.60);M.bed('pyaar',A('n22'),A('n23')-.2,.40,.70);M.bed('udaas',A('n23'),END_-.2,.35,.50,False);M.motif('musicbox',wt('n23','and')+.2,2,.55,50,END_-.8,2)
def sound(A_):
    a=at;w=wt;A_.amb('crickets-1',0,a('n10')-.2,.045);A_('cloth-1',.15,.22);A_('leaves-1',a('leo1')-.05,.30);A_('pop-1',w('dad1','sandwich')-.12,.22,0,1.2);A_('cloth1',w('n2','sits')+.25,.22);A_('impactSoft_medium_000',w('n2','sits')+.45,.22);A_('chain-1',w('n2','puts')-.05,.35);A_('impactMetal_medium_001',w('n2','ring')+.12,.40);A_('shimmer-short-soft',w('n2','like')-.05,.25)
    A_('chain-2',w('n3','pick')+.05,.28);A_('metalClick',w('n3','blue')-.05,.28);[A_(f'impactWood_light_00{i%3}',w('dad3','the',1)+.10+.24*i,.30) for i in range(4)];A_('sting-minimal-short',w('dad3','pajamas')-.08,.20);A_('chain-2',w('n4','pick')+.05,.26);A_('metalClick',w('n4','wedding')-.05,.26,0,1.1);A_('scratch_001',w('dad4','cake')+.10,.24);A_('impactWood_heavy_000',w('dad4','door',2)-.02,.45);A_('squish-1',w('dad4','door',2)+.05,.30);A_('pop-1',a('leo2')-.12,.22,0,1.3)
    for i,q in enumerate((a('n5')-.05,a('n5')+.25,w('n5','person')-.15)):A_('swish-hard',q,.22,0,1.+.1*i)
    [A_(f'footstep_concrete_00{i%4}',w('n5','every',2)+.05+.40*i,.18) for i in range(4)];A_('metalClick',w('n5','key',2)-.02,.32);A_('chain-1',w('n5','hand')+.05,.24);A_('doorOpen_001',w('n5','if')-.02,.22);A_('shimmer-short-soft',w('n5','home')-.05,.22);A_('chain-1',w('leo3','six')-.10,.30);A_('cloth-1',w('dad6','back')-.05,.25);A_('metalClick',w('n6','first')-.08,.30,0,.8);A_('impact-deep-soft',w('n6','small')-.05,.22);A_('heartbeat-1',w('n7','stuck')-.05,.28)
    A_('cloth2',w('n9','reaches'),.24);A_('pop-1',w('n9','takes')+.10,.20);A_('click1',w('n9','your')+.12,.35);A_('shimmer-short-sparkle',w('n9','your')+.16,.28);A_('cloth-1',w('dad9','you')-.05,.18);A_('whoosh-fast-soft',a('n10')-.10,.26);[A_(f'footstep_concrete_00{i%4}',a('n10')+.2+.5*i,.16) for i in range(3)];A_('sprinkle-1',w('n10','feed')+.05,.26);A_('bubbles-1',w('n10','goldfish'),.16);A_('impactWood_light_001',w('n10','hold')+.05,.28);A_('creak3',w('n10','ladders')-.05,.24);A_('chain-1',w('n10','mailbox')-.10,.40);A_('leaves-2',w('n10','kevin')-.05,.28);A_('cat-1',w('n10','does')+.25,.30);A_('cat-2',w('n10','purpose')+.10,.20,0,.9)
    A_.amb('crickets-2',a('n11'),a('n13')-.1,.04);[A_(f'footstep_concrete_00{i%4}',a('n11')+.15+.6*i,.18) for i in range(2)];A_('impact-deep-soft',w('n11','huge')-.10,.30);[A_('click2',w('n11','cameras')+.10+.30*i,.18) for i in range(3)]
    for q in(('he',2),('at',1),('single',1)):A_('swish-medium',w('n11',*q)-.05,.20)
    A_('unlock-1',w('n12','opens')-.25,.30);A_('creak2',w('n12','opens')-.05,.32);A_('shimmer-short-sparkle',w('n12','rockets')-.05,.26);A_('swish-medium',w('n13','wheelchair')-.30,.20);A_('porcelain-1',w('rose1','tea')-.05,.24);[A_(f'footstep_wood_00{i%3}',w('n14','helps')+.05+.42*i,.24) for i in range(4)];A_.amb('typing-1',w('n14',"he's"),a('n15')-.1,.05);[A_('click2',w('n14','screens')-.2+.4*i,.14) for i in range(2)]
    [A_(f'footstep_concrete_00{i%4}',w('n15','walks')-.05+.36*i,.17) for i in range(4)];A_('sting-tech-short',a('n16')-.08,.28);A_('click1',w('n16','video')-.10,.24)
    for q in('coat','flashlight','pants'):A_('impact-deep-soft',w('n16',q)-.10,.28);A_('click2',w('n16',q)-.05,.26)
    for q in(w('n16','three')-.05,w('n16','three')+.37,w('n16','three')+.79):A_('swish-hard',q,.20)
    A_.amb('clock_tick-1',w('n16','police')-.1,w('n17','it')-.1,.16)
    for q in(('one',1),('two',1),('three',1)):A_('page_turn-1',w('n17',*q)-.10,.30)
    for i in range(8):A_('click1',w('n17','it')+.06+.075*i,.24,0,2.1 if i%2 else 1.7)
    A_('metalClick',a('man1')-.12,.28);A_('scratch_001',w('man1','pizza')-.05,.22);A_('impactWood_heavy_001',a('chief1')-.02,.30);A_('sting-minimal-short',w('n18','except')-.08,.24);A_('laugh-1',w('n19','joke')-.10,.20,0,1.2);A_('heartbeat-1',w('n19',"can't")-.05,.32);A_('heartbeat-1',w('n19','anymore')-.05,.32);A_('creak1',w('n19','stand')-.05,.30);A_('impactWood_medium_000',w('n19','chair')-.05,.32);A_('impact-deep-soft',w('leo7','key')-.05,.40)
    A_.amb('clock_tick-1',a('n20'),w('n20','little')-.1,.10);A_('click2',w('n20','little')-.05,.22);A_('click1',w('n20','light')-.10,.42);A_('impact-deep-soft',w('n20','light')-.06,.30);A_('swish-medium',w('n21','there')-.10,.22);A_('chain-1',w('n21','taking')+.10,.35);A_('metalClick',w('n21','off')-.05,.30);A_('chain-2',w('n21','three')-.10,.35);[A_(f'footstep_concrete_00{i%4}',w('n21','takes')+.05+.36*i,.24) for i in range(4)];pass
    A_.amb('bird-1',a('n21'),a('n23')-.1,.04);A_('cloth1',w('n22','kneels')+.05,.24);A_('cloth-1',w('n22','holding')-.05,.20);A_('cloth2',w('dad10','ever')-.02,.24);A_('doorClose_001',w('n23','closes')-.02,.50);A_('impact-deep-soft',w('n23','closes'),.28);A_.amb('wind-1',w('n23','and'),END_,.07,0,80,1000);A_.amb('clock_tick-1',w('n23','and'),END_-.2,.14);A_('clock_tick-1',w('n23','two')-.05,.22)

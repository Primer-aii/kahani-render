import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(_D),'watchman_shared'))
from kit2 import *
import script
at,wt,_L=setup_lines(_D);LINES=script.lines(2);NAAM='watchman-2'
PLANTS={'shoe':('n1','dad6'),'trash':('n5','novak4'),'keys':('maya4','dad4')};NIYAM=dict(shot=(1.,2.9),lamba=6.2,raftar=(125,240),sfx_min=40,sfx_shuru=4)
SH=[('a1',0.),('a2',wt('n1',"you're",1,-.10)),('a3',wt('n1','with',1,-.10)),('a4',at('n2',-.12)),('a5',wt('n2','a',1,-.08)),('a6',wt('n2','the',1,-.08)),('a7',wt('n2','the',2,-.10)),('a8',wt('n2','you',1,-.10)),('a9',wt('n2','and',1,-.10)),('a10',wt('n2','you',2,-.12)),('a11',wt('n2','you',3,-.10)),
 ('b1',at('maya1',-.10)),('b2',at('n3',-.10)),('b3',wt('n3','she',1,-.10)),('b4',at('leo1',-.08)),('b5',at('maya2',-.08)),
 ('c1',at('n4',-.15)),('c2',wt('n4','he',1,-.12)),('c3',wt('n4','and',1,-.12)),('c4',at('maya3',-.10)),
 ('d1',at('n5',-.12)),('d2',wt('n5','then',1,-.10)),('d3',wt('n5','he',2,-.12)),('d4',wt('n5','he',3,-.12)),('d5',wt('n5','opens',1,-.12)),('d6',wt('n5','four',1,-.12)),
 ('e1',at('n6',-.12)),('e2',wt('n6','another',1,-.12)),('f1',at('n7',-.12)),('f2',at('maya4',-.10)),('f3',at('leo2',-.08)),('f4',at('maya5',-.08)),('f5',at('leo3',-.08)),
 ('g1',at('n8',-.12)),('g2',wt('n8','and',1,-.10)),('h1',at('news1',-.10)),('h2',wt('news1','a',1,-.10)),('h3',wt('news1','police',1,-.10)),
 ('i1',at('n9',-.12)),('i2',wt('n9','perfect',1,-.12)),('i3',wt('n9','he',1,-.12)),('j1',at('crane1',-.10)),('j2',wt('crane1','in',1,-.10)),
 ('k1',at('n10',-.12)),('k2',at('dad1',-.08)),('l1',at('n11',-.12)),('l2',wt('n11','before',1,-.10)),
 ('m1',at('n12',-.15)),('m3',wt('n12','he',1,-.12)),('m4',wt('n12','you',1,-.10)),('m5',wt('n12',"it's",1,-.12)),
 ('n1',at('novak1',-.10)),('n2',at('dad2',-.08)),('n3',at('novak2',-.08)),('o1',at('n13',-.12)),('o2',wt('n13','and',1,-.10)),('o3',wt('n13','puts',1,-.12)),('p1',at('dad3',-.10)),('p2',at('novak3',-.08)),
 ('q1',at('n14',-.12)),('q2',wt('n14','he',1,-.10)),('q3',wt('n14','he',2,-.10)),('q4',wt('n14','and',1,-.10)),('q5',at('novak4',-.08)),('r1',at('n15',-.12)),('r2',wt('n15',"he's",1,-.10)),
 ('s1',at('n16',-.12)),('s2',wt('n16','two',1,-.12)),('s3',wt('n16',"that's",2,-.10)),('s4',wt('n16','two',2,-.12)),('s5',wt('n16',"that's",3,-.10)),
 ('t1',at('n17',-.12)),('t2',wt('n17','with',1,-.08)),('t3',wt('n17','your',1,-.12)),('t4',wt('n17','the',1,-.12)),('t5',at('woman1',-.08)),('t6',at('dad4',-.10)),
 ('u1',at('n18',-.12)),('u2',wt('n18','the',1,-.12)),('u3',wt('n18','this',1,-.12)),('u4',at('dad5',-.10)),
 ('v1',at('n19',-.12)),('v2',wt('n19',"you're",1,-.12)),('v3',wt('n19','and',2,-.12)),('v4',wt('n19','he',1,-.12)),('v5',at('dad6',-.12)),('v6',wt('dad6','your',1,-.10))]
END_=round(_L['dad6'][1]+.70,2)
BX=2.65
CH=lambda c_,col:(c_[:,0]>-7.35)&(c_[:,0]<-4.6)&(c_[:,1]>2.0)&(c_[:,1]<3.98)&(c_[:,2]>.09)&(c_[:,2]<1.15)      # bench and bush by the mother's door
SHAT=lambda c_,col:(np.abs(c_[:,0])<1.7)&(c_[:,1]>-.3)&(c_[:,1]<1.5)&(c_[:,2]>.03)&(c_[:,2]<1.2)      # the chess table in the garden
class Kahani(Base2):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    # ---------------------------------------------------------------- 1:59, one shoe
    def a1(s,t,T,W,H):
        return s.go(t,W,H,'kamra',GR(),[(0,((-.72,.72,.95),(-1.11,1.98,.70),40,.05)),(1.12,((1.7,-2.2,1.75),(-1.5,1.3,.75),56,-.05))],[('leom',{**zameen(t),'head':(-.1,.05,.12)},face('normal',eyes='dot',look=(.4*S_(t*3),0)),(-2.10,1.80,.17),PI-.3)] if t>1.0 else [],[s.quilt(),s.ghari(1,59)])
    def a2(s,t,T,W,H):
        w=wt('n1','fully')-s.t0;u=E3((t-w+.08)/.25);return s.go(t,W,H,'kamra',GR(),[(0,((-1.05,-.35,1.55),(-2.05,1.55,.86),46,.04))],[('leom',{**zameen(t),'head':(-.12,.04,.10*(1-u)),**({} if u<.3 else dict(hL=dict(p=(-.24,.30,.42),hand='fist',dir=(.3,.4,.6),z='top'),hR=dict(p=(.24,.30,.42),hand='fist',dir=(-.3,.4,.6),z='top')))},face('normal',look=(.5*S_(t*4),0)) if u<.5 else face('shaitan',eyes='dot',mouth='smirk',look=(.3,0)),(-2.10,1.80,lerp(.05,.50,u)),PI-.25)],[s.quilt(dy=.10-.40*u,dz=.02-.05*u),s.ghari(1,59)])
    def a3(s,t,T,W,H):
        w=wt('n1',"couldn't")-s.t0;p=(-1.16,.72)
        if t<w-.10:
            j=.04*S_(t*9);return s.go(t,W,H,'kamra',GR(),[(0,((.55,-1.30,.62),(-1.08,.78,.62),54,.05))],[('leom',{**baitha(t,.50),'desk':0,'head':(-.1,-.28,0),'fL':dict(p=(-.13,.42,.16+j),pitch=-.35),'fR':dict(p=(.13,.40,.10-j),pitch=-.25),'hL':dict(p=(-.15,.30,.72),hand='flat',dir=(.2,.8,0),z='top'),'hR':dict(p=(.15,.30,.72),hand='flat',dir=(-.2,.8,0),z='top')},face('normal',look=(0,.9),mouth='side'),p,PI*1.5-.45)],[s.quilt(dy=.25),s.ghari(1,59)])
        u=t-w+.10;return s.go(u,W,H,'kamra',GR(),[(0,((1.35,-1.9,1.15),(.15,.1,.85),54,-.05))],[('leom',{**khada(u),'head':(.5*S_(u*5),-.05,0),'side':.05*S_(u*5),'hL':dict(p=(-.40,.20,1.02),hand='open',dir=(-.6,.4,.7),z='top'),'hR':dict(p=(.40,.20,1.02),hand='open',dir=(.6,.4,.7),z='top')},face('hairan',eyes='dot',look=(.6*S_(u*5),.5),mouth='wavy'),(.15,-.1),PI+.2)],[s.ghari(1,59)])
    def a4(s,t,T,W,H):return s.go(t,W,H,'kamra',GR(),[(0,((-1.45,.95,.80),(-1.12,1.98,.70),38,-.07))],[],[s.ghari(2,0)],shake_=.012*(t>.15))
    def a5(s,t,T,W,H):
        x=-.55+.9*t;im=s.go(t,W,H,'kamra_bade',GR(),[(0,((.25,-.30,.16),(-.12,1.35,.24),48,-.05))],[('dad',{**chal(t*.75+.25,1.),'kat':1},face('normal'),(x,1.35),PI*1.5)],[],free=True);return im
    def a6(s,t,T,W,H):
        p=(.3,.0);q=own(p,PI,.24,.26,.62);return s.go(t,W,H,'ghar',GR(),[(0,((q[0]-.40,q[1]-1.25,.80),(q[0],q[1],.68),46,.05))],[('dad',{**khada(t),'kat':1,'hR':dict(p=(.40,.14,.84),hand='rest')},face('normal'),p,PI)],[s.belt(p,PI,t*2.4,1.15,sw=.30)],free=True)
    def a7(s,t,T,W,H):
        u=E3((t-.10)/.32);D=(-4.35,4.90,.12);p=(-3.70,4.0,.12);h=PI*1.5-.6;im=s.go(t,W,H,'sadak',NIGHT(),[(0,((-2.2,.6,1.5),(-4.0,4.6,1.25),54,.05))],[('dad',{**s.tq(khada(t)),'hL':dict(p=(-.34,.10,.98),hand='fist',dir=(-.8,-.1,.2),z='top') if u<.95 else dict(p=(-.27,.02,.66))},face('normal',look=(.4,0)),p,h)],s.gate(D,1.25*(1-u),'#8a4a3c')+[s.belt(p,h,t)]);return s.tl(im,p,h,.7)
    def a8(s,t,T,W,H):
        f=wt('n2','three')-s.t0+.02;q=(.62,1.72);im=s.go(t,W,H,'kamra',GR(),[(0,((-.95,-.15,1.15),(.45,1.95,1.12),52,.04))],[('leom',{**khada(t),'head':(.30,.05,0),'hR':dict(p=(.18,.32,1.0),hand='flat',dir=(0,.5,1),z='top'),'hL':dict(p=(-.18,.32,1.0),hand='flat',dir=(0,.5,1),z='top')},face('normal',look=(-.3,-.3),mouth='line') if t<f else face('pyaar',eyes='dot',look=(-.4,-.3)),q,PI/2+.60)],[]);return s.flash(im,*s.px((.25,2.6,1.75)),t,[f,f+.36,f+.72],1300,1.)
    def a9(s,t,T,W,H):
        p=(.30,.75);w=wt('n2','first')-s.t0;u=E3((t-w-.05)/.5);return s.go(t,W,H,'kamra',GR(),[(0,((-.05,-1.10,1.10),(.28,.75,1.10),46,-.04))],[('leom',{**khada(t),'head':(.12*(1-u),-.10*u,.04),'hR':dict(p=(.26,.32,lerp(1.02,.72,u)),hand='hold',dir=(-.05,.3,lerp(1.,-.3,u)),z='top',over=torch)},face('dukhi',look=(-.2,.8*u),mouth='line',brow=(.05,-.25)),p,PI)],[])
    def a10(s,t,T,W,H):
        p=(-.55,2.2);w=wt('n2','back')-s.t0;return s.go(t,W,H,'sadak',NIGHT(),[(0,((-1.9,-1.5,.95),(-.25,3.4,2.15),62,.04))],[('dad',{**khada(t),'head':(-.20,-.02 if t<w else -.10,.03),'hL':dict(p=(-.30,.22,.80),hand='hold',dir=(-.1,.8,.2),z='top',over=torch)},face('normal',look=(.4,-.6)) if t<w else face('dukhi',eyes='dot',look=(.1,.5),mouth='line'),p,PI+.35)],[s.belt(p,PI+.35,t)])
    def a11(s,t,T,W,H):
        x=1.07;a=E3((t-.26)/.22);b=min(max((t-.48)/.34,0),1);c_=min(max((t-.82)/.26,0),1)
        if t<.26:P=(x,4.86,3.70)
        elif t<.48:P=(x,lerp(4.78,4.55,a),lerp(3.55,2.92,a))
        elif t<.82:P=(x,lerp(4.55,3.98,b*b),lerp(2.92,2.62,b*b))
        else:P=(x,lerp(3.98,3.35,c_),lerp(2.62,.12,c_*c_))
        ln=max(0,t-1.08);q={**zameen(t),'air':1,'hL':dict(p=(-.40,.05,.75),hand='open',dir=(-.6,.1,1),z='top'),'hR':dict(p=(.40,.05,.75),hand='open',dir=(.6,.1,1),z='top')} if t<.82 else ({**udo(t),'tilt':-.15,'air':1} if c_<1 else {**khada(t),'hip':(0,0,-.24*math.exp(-7*ln)),'squash':1-.10*math.exp(-6*ln),'hL':dict(p=(-.34,.14,.62),hand='open',dir=(-.8,.1,.1)),'hR':dict(p=(.34,.14,.62),hand='open',dir=(.8,.1,.1))})
        return s.go(t,W,H,'sadak',NIGHT(expo=1.36),[(0,((-1.6,-2.6,1.3),(.75,4.2,2.30),58,-.05)),(.86,((-.9,-.9,1.0),(1.0,3.5,.95),54,.05))],[('leom',q,face('hairan',mouth='o') if t<1.08 else face('khush',mouth='grit'),P,PI)],[])
    # ---------------------------------------------------------------- Maya
    MB=(-1.75,-.55);LP=(-2.85,-.65)
    def mil(s,t,W,H,keys,ml,mf,ll,lf,ex=(),hm=PI-.35,hl=PI+.35,light=None):
        """Maya (right) and Leo (left) behind the hedge in the garden street"""
        return s.go(t,W,H,'padosi',light or NIGHT(),keys,[('maya',{**khada(t+1),**ml},mf,s.MB,hm)]+([('leom',{**khada(t),**ll},lf,s.LP,hl)] if ll is not None else []),[s.jh.at((-2.35,-1.45,-.02)),*ex])
    def b1(s,t,T,W,H):
        m=s.m('maya1');u=back(min(t/.22,1));p=s.MB;return s.mil(t,W,H,[(0,((-2.15,-2.9,1.05),(-1.80,-.55,1.05),46,.04))],{'hip':(0,0,-.55*(1-u)),'head':(.10,.04,.06*m),'hL':dict(p=(-.13,.30,1.0),hand='hold',dir=(.2,.3,1),z='top'),'hR':dict(p=(.20,.30,.98),hand='fist',dir=(-.2,.3,1),z='top')},face('gussa',eyes='half',look=(-.3,0),**talk(m,'flat')),None,None)
    def b2(s,t,T,W,H):
        return s.mil(t,W,H,[(0,((-1.0,-3.7,1.15),(-2.25,-.5,.98),52,-.05))],{**haath_baandh(t),'head':(.25,.02,.04*S_(t*3))},face('ghamand',eyes='dot',mouth='smirk',look=(-.3,0),blink=blink(t+.5)),{'side':.03*S_(t*9),'head':(-.30,.05,0),'hR':dict(p=(.16,.24,.72),hand='flat',dir=(-.7,.2,.2),z='top')},face('thaka',eyes='dot',mouth='open',k=.35+.25*S_(t*9),look=(.5,0)))
    def b3(s,t,T,W,H):
        a=wt('n3','binoculars')-s.t0;b=wt('n3','notebook')-s.t0;d=wt('n3','sandwich')-s.t0;p=s.MB;h=PI-.05;i=0 if t<b-.12 else (1 if t<d-.14 else 2);v=t-(a,b,d)[i]+.14;k=float(back(min(max(v/.16,0),1)));Q=(dict(hL=dict(p=(-.13,.34,1.24),hand='hold',dir=(.1,.3,1),z='top'),hR=dict(p=(.13,.34,1.24),hand='hold',dir=(-.1,.3,1),z='top')),dict(hR=dict(p=(.36,.30,1.0),hand='hold',dir=(-.1,.3,1),z='top')),dict(hL=dict(p=(-.42,.28,1.0),hand='hold',dir=(.1,.3,1),z='top')))[i]
        f=(face('normal',mouth='flat'),face('ghamand',eyes='dot',mouth='smirk'),face('khush',eyes='happy',mouth='tongue'))[i];q=(own(p,h,0,.46,1.12),own(p,h,.40,.36,.92),own(p,h,-.44,.36,1.06))[i];pr=(s.db.at(q,Rz(0),1.25*k),s.cop.at(q,Rz(.12),.95*k),s.sw.at(q+[-.08,-.03,-.03],Rz(.38)@Ry(.10*S_(t*6)),.62*k))[i]
        im=s.mil(t,W,H,[(0,((-1.95,-2.75,1.10),(-1.75,-.55,1.02),46,.03)),(b-.14,((-1.45,-2.65,1.0),(-1.85,-.55,1.02),46,-.04)),(d-.16,((-2.0,-2.5,1.15),(-1.68,-.55,1.04),46,.04))],Q,f,None,None,[pr] if k>.05 else [],hm=h);return FX.pop(im,*s.px(q),v-.02,330)
    def b4(s,t,T,W,H):
        m=s.m('leo1');return s.mil(t,W,H,[(0,((-2.45,-2.75,1.05),(-2.80,-.65,1.03),46,-.04))],{},face('normal'),{'head':(-.18,.0,.05*m),'hL':dict(p=(-.32,.28,.98+.03*m),hand='point',dir=(-.8,.3,.2),z='top')},face('hairan',look=(.5,.1),**talk(m)))
    def b5(s,t,T,W,H):
        m=s.m('maya2');w=wt('maya2','read')-s.t0;q=own(s.MB,PI-.2,-.34,.38,1.05);bq=1.05-.12*(t>w);return s.mil(t,W,H,[(0,((-2.25,-2.6,1.1),(-1.80,-.55,1.05),46,.05)),(w-.08,((-1.55,-3.0,1.2),(-2.25,-.5,1.0),50,-.04))],{'head':(.15 if t<w else .35,-.02,.05*m),'hL':dict(p=(-.34,.32,1.0),hand='hold',dir=(.1,.3,1),z='top'),**({} if t<w else dict(hR=dict(p=(.40,.32,1.02),hand='point',dir=(.6,.6,.1),z='top')))},face('ghamand',eyes='half',look=(-.4,0),**talk(m,'smirk')),{'head':(-.25,-.02,0)},face('bore',eyes='dot',mouth='flat',look=(.5,0)),[s.sw.at(q+[-.05,-.03,-.05-.08*(t>w)],Rz(.36),.62)],hm=PI-.2)
    # ---------------------------------------------------------------- past the tower
    def jasoos(s,t,x=0.,y=-6.4,z=0.,**k):
        """the two of them from behind, low, in the front of the picture"""
        return [('leom',{**khada(t),'hip':(0,0,-.16),'head':(k.get('yl',0.),.06,0)},face('normal'),(x-.42,y,z),k.get('h',.05)),('maya',{**khada(t+1),'hip':(0,0,-.14),'head':(k.get('ym',0.),.06,0)},face('normal'),(x+.42,y+.05,z),k.get('h',.05)-.1)]
    def c1(s,t,T,W,H):
        p=(1.9-.32*t,-1.8+1.05*t);h=.28;im=s.go(t,W,H,'maidan',NIGHT(),[(0,((2.45,-10.4,1.30),(2.05,-6.6,1.72),62,.05))],[('dad',chal(t*1.1,.9),face('normal'),p,h),*s.jasoos(t,2.95,-7.2)],s.tow()+[s.belt(p,h,t*2),s.jh.at((2.95,-6.5,-.14))],hide=KHAMBA,free=True);return roshni(im,s.px((p[0]-.5,p[1]+1.3,.05)),s.px((p[0]-1.3,p[1]+4.2,.05)),40,170,.55)
    def c2(s,t,T,W,H):
        w=wt('n4','says')-s.t0;y=min(4.9+.95*t,5.95);k=float(E3((t-w+.12)/.25));e=float(E3((t-w-1.35)/.3));g=k*(1-e);p=(.55,y);h=.45;q=chal(t*1.05,.9) if y<5.95 else khada(t);return s.go(t,W,H,'maidan',NIGHT(expo=1.36),[(0,((4.4,-5.6,.9),(.25,8.,5.9),76,.05)),(w-.22,((-1.35,3.7,1.15),(.45,6.0,1.45),52,-.05))],[('dad',{**q,'lean':.16*g,'head':(.35*k*0,-.10*g,0),'hL':dict(p=(-.34,.16,1.52),hand='hold',dir=(.5,.1,.5),z='top') if g>.25 else dict(p=(-.27,.02,.66))},face('khush',eyes='happy' if g>.4 else 'dot',look=(.2,-.3),mouth='smile'),p,PI/2+.25 if t>w-.22 else h)],s.tow()+[s.belt(p,PI/2+.25 if t>w-.22 else h,t)],hide=KHAMBA)
    def c3(s,t,T,W,H):
        p=(.2-1.45*t-.4,5.2);h=PI/2;im=s.go(t,W,H,'maidan',NIGHT(expo=1.32),[(0,((-.9,-.4,1.1),(-.70,8.,3.1),62,.05))],[('dad',chal(t*1.25,1.),face('khush',eyes='dot'),p,h+.35)],s.tow()+[s.belt(p,h+.35,t*2.2,sw=.22)],hide=KHAMBA);return im
    def c4(s,t,T,W,H):
        m=s.m('maya3');w=wt('maya3',"isn't")-s.t0;k=float(E3((t-.05)/.3));A=(.42,-5.6);B_=(-.46,-5.7);q=own(A,PI,-.13*k,.44,lerp(1.13,.70,k));return s.go(t,W,H,'maidan',NIGHT(expo=1.36),[(0,((.10,-8.5,1.05),(-.02,-5.6,.98),50,-.05))],[('maya',{**khada(t),'head':(.25*(t<w),.0,.05*m),'hL':dict(p=(-.13,.34,lerp(1.24,.80,k)),hand='hold',dir=(.1,.3,1),z='top'),'hR':dict(p=(.13,.34,lerp(1.24,.96,k)),hand='hold',dir=(-.1,.3,1),z='top') if t<w else dict(p=(.42,.18,1.10),hand='point',dir=(.5,-.3,.9),z='top')},face('hairan',look=(-.4,0) if t<w else (.0,.0),**talk(m)),A,PI),('leom',{**khada(t+1),'head':(-.30,.03,0)},face('hairan',look=(.5,0),mouth='line'),B_,PI+.1)],[s.db.at(q,Rx(.0),1.2)]+s.tow(),hide=KHAMBA)
    # ---------------------------------------------------------------- left, right, a strange house
    def d1(s,t,T,W,H):
        w=wt('n5','left')-s.t0;u=float(E3((t-w+.12)/.35));p=(1.6-1.35*min(t,w)-.25*max(0,t-w),.95-1.35*max(0,t-w));h=PI/2+1.35*u;K=[(p[0]+1.65,.55),(p[0]+2.35,.75)];im=s.go(t,W,H,'sadak',NIGHT(expo=1.40),[(0,((1.2,-3.7,6.2),(.8,.65,.0),54,.07))],[('dad',chal(t*1.2,1.),face('normal'),p,h),('leom',{**chal(t*1.5,.7),'hip':(0,0,-.10),'lean':.22},face('normal'),K[0],PI/2),('maya',{**chal(t*1.5+.4,.7),'hip':(0,0,-.10),'lean':.22},face('normal'),K[1],PI/2)],[s.belt(p,h,t*2)],free=True);return im
    def d2(s,t,T,W,H):
        w=wt('n5','right')-s.t0;u=float(E3((t-w+.10)/.25));p=(-1.0+1.5*t,.3);h=PI*1.5+.35-.0*u;p=(-1.4+1.7*t,-.4+.5*t);im=s.go(t,W,H,'bazaar',NIGHT(expo=1.40),[(0,((2.6,-3.4,2.0),(.1,.35,.95),58,-.08))],[('dad',chal(t*1.2,1.),face('normal'),p,PI*1.5+.3*u),('leom',{**chal(t*1.6,.7),'hip':(0,0,-.10),'lean':.22},face('normal'),(p[0]-1.45,p[1]-.75),PI*1.5),('maya',{**chal(t*1.6+.4,.7),'hip':(0,0,-.10),'lean':.22},face('normal'),(p[0]-2.15,p[1]-.55),PI*1.5)],[s.belt(p,PI*1.5,t*2)],free=True);return s.tl(im,p,PI*1.5+.3*u,.8)
    def d3(s,t,T,W,H):
        w=wt('n5','house')-s.t0;p=(2.75,min(1.3+1.0*t,2.35));h=0.05;q=chal(t*1.05,.9) if t<1.05 else khada(t);n=wt('n5',"you've")-s.t0
        if t<n-.05:im=s.go(t,W,H,'padosi',NIGHT(),[(0,((1.2,-3.4,1.5),(2.9,4.0,1.95),58,.05))],[('dad',s.tq(q),face('normal'),p,h)],s.gate(s.HD)+[s.belt(p,h,t)]);return im
        v=t-n;return s.go(v,W,H,'padosi',NIGHT(expo=1.34),[(0,((1.45,1.4,.95),(1.35,-1.0,.98),52,-.05))],[('leom',{**khada(t),'head':(-.25*(v>.7),.10,0)},face('hairan',look=(-.2,-.4),mouth='line'),(1.02,-1.0),.1),('maya',{**khada(t+1),'head':(.2,.10,0)},face('hairan',look=(.2,-.4),mouth='o'),(1.90,-.95),-.1)],[s.jh.at((1.45,-.50,-.12))],hide=SHAT)
    def d4(s,t,T,W,H):
        w=wt('n5','takes')-s.t0;p=(2.7,2.4);h=PI+.45;k=float(E3((t-w)/.30));q=own(p,h,.10,.46,1.06);R=own(p,h,-.16,.40,1.09)
        im=s.go(t,W,H,'padosi',NIGHT(expo=1.40),[(0,((1.75,-.15,1.20),(2.55,2.3,1.18),46,.04)),(w-.10,((2.25,-.20,1.12),(2.50,2.1,1.12),44,-.05))],[('dad',{**khada(t),'head':(-.05,-.20,.03),'hL':dict(p=(-.17,.36,1.06),hand='fist',dir=(.2,.3,1),z='top'),'hR':dict(p=(lerp(-.02,.40,k),.36,lerp(.84,1.02,k)),hand='hold',dir=(-.1,.3,1),z='top')},face('soch',look=(.35,.95),mouth='line') if t<w else face('khush',eyes='dot',look=(-.4,.5)),p,h)],[s.ring.at(R+[0,0,-.02],Rz(.45)@Ry(.12*S_(t*4)),.92)]+([s.kw.at(own(p,h,lerp(-.02,.43,k),.43,lerp(.88,1.17,k)),Rz(.3)@Ry(.10*S_(t*5)),.40)] if k>.02 else []));return FX.pop(im,*s.px(own(p,h,.43,.43,1.05)),t-w-.25,300) if t>w+.25 else im
    def d5(s,t,T,W,H):
        g=wt('n5','goes')-s.t0;o=1.25*float(E3((t-.05)/.35))*(1-float(E3((t-g-.62)/.28)));y=2.75+max(0,t-g+.10)*1.75;p=(2.80,min(y,4.6));A=[('dad',{**(chal(t*1.2,.9) if t>g-.1 else khada(t)),'hR':dict(p=(.36,.36,1.0),hand='fist',dir=(0,1,.1),z='top') if t<.5 else dict(p=(.27,.05,.66))},face('normal'),p,0.05)] if y<4.35 else []
        return s.go(t,W,H,'padosi',NIGHT(),[(0,((1.0,-3.6,1.45),(1.45,-.3,1.38),58,-.04))],A+s.jasoos(t,.45,-.85),s.gate(s.HD,o)+([s.belt(p,.05,t)] if A else [])+[s.jh.at((.5,-.30,-.16))],free=True,hide=SHAT)
    def d6(s,t,T,W,H):
        w=wt('n5','he',4)-s.t0
        if t<w-.10:return s.go(t,W,H,'padosi',NIGHT(expo=1.34),[(0,((1.35,1.3,.90),(1.45,-1.0,.92),50,.05))],[('leom',{**khada(t),'hip':(0,0,-.10),'head':(.1,-.10-.10*S_(t*3),.18),'hL':dict(p=(-.10,.28,.94),hand='fist',dir=(.3,.2,1),z='top')},face('neend',eyes='half',mouth='flat'),(1.02,-1.0),0.),('maya',{**khada(t+1),'head':(0,.03*S_(t*13),0),'hL':dict(p=(-.12,.34,1.02),hand='hold',dir=(.2,.3,1),z='top')},face('khush',eyes='dot',mouth='open',k=.25+.25*S_(t*13)),(1.90,-.95),0.)],[s.jh.at((1.45,-.50,-.18)),s.sw.at(own((1.90,-.95),0.,-.14,.42,.80),Rz(PI+.4),.50)],hide=SHAT)
        v=t-w+.10;b=wt('n5','big')-s.t0-w;o=1.25*float(E3((v+.05)/.22));y=4.1-1.5*max(0,v);p=(2.80,max(y,2.45));h=PI-.12;q=own(p,h,.44,.10,.80);im=s.go(v,W,H,'padosi',NIGHT(expo=1.36),[(0,((1.7,-1.3,1.2),(2.75,3.0,1.10),52,-.05)),(max(.05,b-.10),((1.55,-.7,.85),(2.50,2.5,.80),50,.05))],[('dad',{**(chal(v*1.2,.8) if y>2.45 else khada(t)),'lean':.05,'side':-.10,'hR':dict(p=(.42,.10,.78),hand='fist',dir=(.2,.1,-1))},face('normal',look=(.4,0)),p,h)],s.gate(s.HD,o)+[s.belt(p,h,t),s.bag.at(q,Ry(.08*S_(v*6)),.95)]);return im
    # ---------------------------------------------------------------- again and again
    def e1(s,t,T,W,H):
        x=-1.7+2.6*t;h=PI*1.5-.25;p=(x,.1);im=s.go(t,W,H,'bazaar',NIGHT(expo=1.34),[(0,((.5,-4.3,1.1),(.35,.5,1.15),58,.06))],[('dad',{**bhaag(t*1.6,.7),'hR':dict(p=(.42,.0,.78),hand='fist',dir=(.2,.1,-1))},face('khush',eyes='dot'),p,h)],[s.belt(p,h,t*3,sw=.3),s.bag.at(own(p,h,.46,-.02,.80),Ry(.2*S_(t*9)),.95)]);return FX.streaks(im,960,420,1,0,12,int(t*15),(260,700),420,a=.30,w=4)
    def e2(s,t,T,W,H):
        a=[wt('n6',w,n)-s.t0-.08 for w,n in(('house',1),('key',1),('bag',1))];a[0]=0.;k=sum(min(max((t-q)/.22,0),1) for q in a);I=[]
        if t>=a[0]:
            p=(-7.13,2.7);I.append(s.scene('padosi',((-6.4,-1.6,1.25),(-7.13,3.6,1.25),50,.04),NIGHT(expo=1.36),[('dad',{**khada(t),'hR':dict(p=(.32,.36,1.0),hand='fist',dir=(0,1,.1),z='top')},face('normal'),p,0.)],props=s.gate((-7.13,4.02),.9*float(E3((t-.25)/.4)),'#3f8fae'),W=W,H=H))
        if t>=a[1]:v=t-a[1];I.append(s.scene('padosi',((0,-3.9,1.2),(0,-2.6,1.2),44,-.04),NIGHT(expo=1.4),[],props=[s.kd.at((0,-2.6,1.36),Rz(.5*S_(v*5))@Ry(.1),.80*(1+.35*math.exp(-7*v)*math.cos(v*22)))]+[s.rays2().at((0,-1.95,1.2),Ry(t*.3))],W=W,H=H))
        if t>=a[2]:v=t-a[2];I.append(s.scene('sadak',((9.0,-1.6,.95),(9.0,3.2,.95),46,.03),NIGHT(expo=1.45),[],props=[s.bag.at((9.0,.6,1.36),Ry(.12*S_(v*7)),1.15*(1+.2*math.exp(-7*v)*math.cos(v*20)))],W=W,H=H))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def rays2(s):
        if not hasattr(s,'_r2'):s._r2=sooraj('#3f5fd0','#7f9fff',em=.45)
        return s._r2
    def baat(s,t,W,H,keys,ml,mf,ll,lf,ex=()):
        """Maya and Leo talk on the bench side of the street"""
        U=(8.35+BX,3.55,.12);V_=(7.25+BX,3.50,.12);keys=[(k,((a[0][0]+BX,*a[0][1:]),(a[1][0]+BX,*a[1][1:]),*a[2:])) for k,a in keys];return s.go(t,W,H,'sadak',NIGHT(expo=1.40),keys,[('maya',{**khada(t+1),**ml},mf,U,PI-.30),('leom',{**khada(t),**ll},lf,V_,PI+.30)],list(ex))
    def f1(s,t,T,W,H):
        u=float(E3((t-wt('n7','closes')+s.t0+.05)/.75));p=(8.35+BX,3.55,.12);h=PI-.30;q=own(p,h,.0,.42,.76)
        L=Thing();w2=.34*(1-u)+.004;L.box(0,.0,0,.32,.03,.42,'#8e5fc0',bevel=.008);L.box(0,-.02,.012,.29,.012,.39,'#fffdf4',bevel=0) if u<.96 else None
        ang=2.5*(1-u);cov=Thing();cov.box(-.16,0,0,.32,.018,.42,'#a57bd6',bevel=.006);return s.baat(t,W,H,[(0,((7.9,.35,1.45),(8.30,3.4,1.10),42,.04))],{'head':(.0,-.14*(1-u),0),'hL':dict(p=(-.15,.36,.80),hand='hold',dir=(.3,.3,1),z='top'),'hR':dict(p=(.15,.36,.80),hand='hold',dir=(-.3,.3,1),z='top')},face('hairan',look=(0,.7*(1-u)),mouth='line'),{},face('hairan',look=(.4,0),mouth='line'),[L.at(q+[0,0,-.10],Rz(h-PI),.72),cov.at(q+own((0,0),h,-.115,.030,0.)[:3]*np.array([1,1,0])+[0,0,-.10],Rz(h-PI+ang),.72)])
    def f2(s,t,T,W,H):
        m=s.m('maya4');a=wt('maya4','three')-s.t0;b=wt('maya4','other')-s.t0;return s.baat(t,W,H,[(0,((7.55,.35,1.35),(8.32,3.5,1.30),46,-.04)),(a-.10,((7.95,1.45,1.30),(8.34,3.5,1.36),44,.04))],{'head':(.18*(t<a),.02,.06*m),'lean':.06,'hL':dict(p=(-.38,.26,1.10+.04*m),hand='open',dir=(-.4,.4,1),z='top') if t>b else dict(p=(-.27,.02,.66)),'hR':dict(p=(.38,.26,1.10+.04*m),hand='open',dir=(.4,.4,1),z='top') if t>a else dict(p=(.27,.02,.66))},face('hairan',look=(-.3,0),**talk(m,'line')),{'head':(-.2,0,0)},face('normal',look=(.5,0)))
    def f3(s,t,T,W,H):
        m=s.m('leo2');return s.baat(t,W,H,[(0,((7.75,1.15,1.10),(7.24,3.5,1.18),44,.04))],{},face('bore'),{'head':(-.12,.02,.08*m),'hR':dict(p=(.32,.26,1.0),hand='open',dir=(.4,.4,.8),z='top')},face('normal',eyes='dot',look=(.4,-.4),sweat=.25,**talk(m,'wavy')))
    def f4(s,t,T,W,H):
        m=s.m('maya5');return s.baat(t,W,H,[(0,((8.75,1.25,1.12),(8.34,3.5,1.18),42,-.05))],{**kamar(t),'head':(.10,-.02,.05*m)},face('bore',look=(-.4,0),**talk(m,'flat')),{},face('normal'))
    def f5(s,t,T,W,H):
        m=s.m('leo3');return s.baat(t,W,H,[(0,((7.0,.55,1.25),(7.72,3.5,1.12),50,.04))],{**haath_baandh(t),'head':(.30,0,0)},face('bore',look=(-.5,0),mouth='flat',blink=blink(t+.4)),{'head':(-.05,.03,.10*m),'hL':dict(p=(-.34,.24,1.02),hand='open',dir=(-.5,.4,.8),z='top'),'hR':dict(p=(.34,.24,1.02),hand='open',dir=(.5,.4,.8),z='top')},face('sharm',look=(.1,-.3),sweat=.3+.1*S_(t*2),**talk(m,'wavy')))
    # ---------------------------------------------------------------- the morning news
    def g1(s,t,T,W,H):
        u=float(E3((t-.35)/.70));L=look('ghar_raat',expo=1.18+.10*u) if u<.5 else look('ghar_shaam',mul=(1.05,.95,.92),expo=1.1);im=s.go(t,W,H,'kamra',L,[(0,((-1.55,-.75,1.75),(-2.05,1.55,.82),46,-.05))],[('leom',{**zameen(t),'head':(0,.05,.04)},face('normal',eyes='wide',bags=1,mouth='flat',look=(.5*S_(t*2.4),0)),(-2.10,1.80,.17),PI-.10)],[s.quilt(),s.ghari(2 if u<.25 else 4 if u<.5 else 6 if u<.8 else 7,50)]);return im
    TVP=(-1.42,.16,.65);TVA=.80
    def tvpic(s,im,tex):
        f=lambda x,z:np.array([s.TVP[0]+x*math.cos(s.TVA)+.105*math.sin(s.TVA),s.TVP[1]+x*math.sin(s.TVA)-.105*math.cos(s.TVA),s.TVP[2]+z]);return chipka(s,im,tex,[f(-.40,.58),f(.40,.58),f(.40,.10),f(-.40,.10)],1.04)
    def tele(s):return s.tv.at(s.TVP,Rz(s.TVA))
    def khabar(s):
        """the news as seen on the kitchen television"""
        def f():im=s.scene('studio',((-.2,-2.1,1.35),(.1,1.6,1.32),46,0.),'ghar_din',[('news',khada(0),face('normal',mouth='open',k=.4),(.75,1.25),PI)],props=[],W=960,H=540);im=chipka(s,im,silhouette_card(),[(-1.7,2.85,2.73),(1.7,2.85,2.73),(1.7,2.85,1.18),(-1.7,2.85,1.18)]);return news_bar(im,'BREAKING','WHO IS THE KEY MAN?')
        return s.tasveer('khabar',f)
    def g2(s,t,T,W,H):
        tex=s.khabar();w=wt('n8','worse')-s.t0;im=s.go(t,W,H,'ghar','ghar_din',[(0,((1.5,-2.5,1.45),(-.55,.35,1.02),54,.05)),(w-.25,((-.30,-1.15,1.12),(-1.36,.10,.99),50,-.05))],[('leom',{**khada(t),'lean':.06,'head':(-.10 if t<w-.3 else -.05,-.03,.10*(t<w-.3))},face('thaka',bags=1,mouth='flat',look=(.2,.2)) if t<w-.3 else face('hairan',bags=1,look=(-.5,.1),mouth='o'),(.10,.55),PI/2+.55)] if t<w-.10 else [],[s.tele()],hide=MEZ,under=lambda q:s.tvpic(q,tex));return im
    def scr(s,im,tex):return chipka(s,im,tex,[(-1.7,2.85,2.73),(1.7,2.85,2.73),(1.7,2.85,1.18),(-1.7,2.85,1.18)],1.02)
    def side(s,im,tex,q):return chipka(s,im,tex,[(q*3.-.75,2.85,2.45),(q*3.+.75,2.85,2.45),(q*3.+.75,2.85,1.35),(q*3.-.75,2.85,1.35)],1.02)
    def h1(s,t,T,W,H):
        m=s.m('news1');im=s.go(t,W,H,'studio','ghar_din',[(0,((0,-2.6,1.45),(0,1.6,1.35),50,.04))],[('news',{**khada(t),'desk':1,'head':(0,.02,.05*m),'hL':dict(p=(-.17,.42,.76),hand='flat',dir=(.7,.6,0)),'hR':dict(p=(.17,.42,.76),hand='flat',dir=(-.7,.6,0))},face('hairan',eyes='dot',**talk(m)),(0,1.25),PI)],under=lambda q:s.scr(q,s.tasveer('blank',lambda:news_blank())));return im
    def h2(s,t,T,W,H):
        p=(2.55,3.05-.0*t);a=min(t*.9,1.2);x=1.2+a*1.25;y=1.6+a*1.15+max(0,t-1.55)*1.15;o=1.2*float(E3((t-1.0)/.35));im=s.scene('padosi',((4.9,-1.2,3.7),(2.5,2.9,.6),60,0.),NIGHT(expo=1.7),[('dad',{**(chal(t*1.1,.9) if a<1.2 or t>1.55 else khada(t)),'hR':dict(p=(.32,.36,1.0),hand='fist',dir=(0,1,.1),z='top') if 1.2<=a and t<1.55 else dict(p=(.27,.05,.66))},face('normal'),(x,y),.75 if a<1.2 else .02)] if y<4.25 else [],props=[q for q in s.gate(s.HD,o)+([s.belt((x,y),.4,t*2)] if y<4. else []) if q is not None],W=W,H=H);return cctv(im,t)
    def h3(s,t,T,W,H):
        m=s.m('news1');w=wt('news1','key')-s.t0;k=float(back(min(max((t-w+.10)/.20,0),1)));im=s.go(t,W,H,'studio','ghar_din',[(0,((.55,-1.9,1.40),(.05,1.8,1.45),52,-.04)),(w-.14,((-.25,-1.55,1.55),(-.10,2.3,1.68),50,.05))],[('news',{**khada(t),'desk':1,'head':(.20 if t>w-.1 else 0,.02,.05*m),'hL':dict(p=(-.17,.42,.76),hand='flat',dir=(.7,.6,0)),'hR':dict(p=(.42,.12,1.18),hand='open',dir=(.6,-.1,.8),z='top') if t>w-.1 else dict(p=(.17,.42,.76),hand='flat',dir=(-.7,.6,0))},face('hairan',eyes='dot',look=(-.2 if t>w else 0,0),**talk(m)),(.95,1.25),PI)],under=lambda q:s.scr(q,silhouette_card() if t>w-.10 else s.tasveer('blank',lambda:news_blank())));return news_bar(im,'POLICE ALERT','CALLING HIM THE KEY MAN',t-w+.05) if t>w-.05 else im
    def cam4(s):
        """four security camera pictures"""
        def f():
            L=[]
            for i,(p,e,l) in enumerate((('sadak',(-3,-4,4.2),(1,3.5,.6)),('bazaar',(3.,-4.6,4.),(-1,2.4,.6)),('padosi',(2,-4,4.),(-1,3,.6)),('schoolyard',(-4,-5,4.2),(1,4,.8)))):L.append(cctv(s.scene(p,(e,l,62,0.),NIGHT(expo=1.7),[],props=[],W=480,H=270),i,f'CAM {i*7+3:02d}'))
            return L
        return s.tasveer('cam4',f)
    def i1(s,t,T,W,H):
        w=wt('n9','mister')-s.t0;k=float(E3((t-w+.10)/.3));im=s.go(t,W,H,'studio','ghar_din',[(0,((-1.8,-2.6,1.5),(.0,1.4,1.30),56,.05)),(w-.12,((1.35,-1.35,1.45),(.72,1.3,1.42),50,-.05))],[('news',{**khada(t),'head':(-.3,0,0),'hL':dict(p=(-.42,.18,1.02),hand='open',dir=(-.8,.2,.4),z='top')},face('khush',eyes='dot',look=(.5,0)),(-.75,1.25),PI),('crane',{**khada(t+1),'head':(.0,.03,0),'hL':dict(p=(-.10,.24,.95),hand='flat',dir=(.7,.2,.4),z='top')},face('ghamand',eyes='half',mouth='smirk'),(.75,1.25),PI)],under=lambda q:s.scr(q,s.tasveer('eye',lambda:eye_wide())));return news_bar(im,'LIVE','MR. CRANE, CRANE SECURITY',t-w-.05) if t>w+.02 else im
    def i2(s,t,T,W,H):
        a=wt('n9','perfect',2)-s.t0;w=wt('n9','teeth')-s.t0;p=(.75,1.25);im=s.go(t,W,H,'studio','ghar_din',[(0,((.45,-.75,1.0),(.75,1.2,lerp(.88,1.02,min(t/1.0,1))),44,.03)),(a-.10,((.62,-.10,1.50),(.76,1.3,1.44),40,-.04))],[('crane',{**khada(t),'kat':1,'head':(.10*S_(t*2),.03,.03),**({} if t>a-.1 else dict(hL=dict(p=(-.13,.24,1.0),hand='hold',dir=(.4,.2,.8),z='top'),hR=dict(p=(.13,.24,1.0),hand='hold',dir=(-.4,.2,.8),z='top')))},face('ghamand',eyes='half',mouth='smirk') if t<a else face('ghamand',eyes='half',mouth='grin'),p,PI)],free=t<a-.1,under=lambda q:s.scr(q,s.tasveer('eye',lambda:eye_wide())))
        if t>w-.05:v=t-w+.05;x,y=s.px(own(p,PI,-.04,.42,1.33));im=FX.sparkle(im,x+6,y+4,230*math.exp(-1.6*v)*min(v/.08,1)+1,1.,v*2.)
        return im
    def i3(s,t,T,W,H):
        w=wt('n9','camera')-s.t0;L=s.cam4();p=(0,1.25);G4=np.vstack([np.hstack([L[0],L[1]]),np.hstack([L[2],L[3]])]);im=s.go(t,W,H,'studio',look('ghar_raat',expo=1.25),[(0,((1.6,-1.6,1.2),(.2,2.2,1.55),58,-.05)),(max(w-.35,.8),((0,-3.1,1.6),(0,2.2,1.55),58,.04))],[('crane',{**khada(t),'head':(-.15,.02,0),'hL':dict(p=(-.40,.16,1.05+.05*S_(t*3)),hand='open',dir=(-.6,.2,.8),z='top'),'hR':dict(p=(.40,.16,1.05+.05*S_(t*3)),hand='open',dir=(.6,.2,.8),z='top')},face('ghamand',eyes='half',mouth='smirk'),p,PI)],under=lambda q:s.side(s.side(s.scr(q,G4),L[int(t*1.5)%4],-1),L[(int(t*1.5)+2)%4],1));return im
    def j1(s,t,T,W,H):
        m=s.m('crane1');p=(.98,1.25);return s.go(t,W,H,'studio','ghar_din',[(0,((-.30,-2.15,1.35),(.05,1.9,1.60),56,.03))],[('crane',{**bol(t,.9),'head':(.12,.03,.05*m),'hR':dict(p=(.42,.12,1.16+.03*m),hand='open',dir=(.7,-.1,.7),z='top')},face('ghamand',eyes='half',**talk(m,'smirk')),p,PI)],under=lambda q:s.scr(q,s.tasveer('inaam',lambda:inaam())))
    def j2(s,t,T,W,H):
        m=s.m('crane1');C4=s.cam4();w=wt('crane1','without')-s.t0;p=(.0,1.25);im=s.go(t,W,H,'studio',look('ghar_raat',expo=1.30),[(0,((.75,-1.1,1.0),(.0,1.25,1.42),48,-.05)),(w-.10,((.10,-.35,1.35),(.0,1.25,1.42),42,.04))],[('crane',{**khada(t),'lean':.10,'head':(0,-.04,.04*m)},face('gussa',eyes='half',look=(0,0),brow=(-.02,.2),**talk(m,'smirk')),p,PI)],under=lambda q:s.side(s.side(s.scr(q,C4[1]),C4[0],-1),C4[2],1));return im
    def k1(s,t,T,W,H):
        w=wt('n10','sip')-s.t0;k=float(E3((t-w+.15)/.3))*(1-float(E3((t-w-.85)/.3)));tex=s.khabar();p=(.10,.42);h=PI/2+.50;im=s.go(t,W,H,'ghar','ghar_din',[(0,((1.75,-2.6,1.5),(-.45,.35,1.08),56,.05)),(w-.45,((-.75,-1.75,1.15),(.16,.42,1.22),50,-.04))],[('dad',{**khada(t),'head':(0,.05*k,0),'hR':dict(p=(lerp(.26,.10,k),lerp(.32,.36,k),lerp(.98,1.17,k)),hand='hold',dir=(-.2,.3,1),z='top',over=cheez('cup','#e5383b'))},face('normal',look=(-.4,.1),eyes='dot' if k<.5 else 'closed',mouth='flat'),p,h),('leom',{**khada(t+1),'head':(-.05,.06,0)},face('hairan',bags=1,look=(-.5,-.2),mouth='line'),(.98,.55),PI/2+.45)],[s.tele(),s.belt(p,h,t)],hide=MEZ,under=lambda q:s.tvpic(q,tex));return im
    def k2(s,t,T,W,H):
        m=s.m('dad1');p=(.10,.42);h=PI-.22;return s.go(t,W,H,'ghar','ghar_din',[(0,((.15,-1.75,1.30),(.30,.45,1.28),48,.04))],[('dad',{**khada(t),'head':(.12,-.03,.05*m),'hR':dict(p=(.28,.32,.96),hand='hold',dir=(-.2,.3,1),z='top',over=cheez('cup','#e5383b'))},face('bore',eyes='half',look=(0,0),**talk(m,'flat')),p,h),('leom',{**khada(t+1),'head':(.30,.08,0)},face('hairan',bags=1,look=(-.6,-.3),mouth='flat'),(1.02,.40),PI-.55)],[s.belt(p,h,t)],hide=MEZ)
    # ---------------------------------------------------------------- the plan
    def l1(s,t,T,W,H):
        w=wt('n11','catch')-s.t0;p=(.15,1.55);u=float(E3((t-w+.10)/.18));C0=(.25,2.44,1.62);k=1.0;im=s.go(t,W,H,'kamra',GR(expo=1.30),[(0,((-1.2,-1.0,1.35),(.20,1.8,1.25),54,.05)),(w-.10,((.75,-.35,1.25),(.10,1.6,1.28),48,-.05))],[('leom',{**khada(t),'head':(.25*(1-u),.02,0),'hL':dict(p=(-.36,lerp(.20,.05,u),lerp(1.0,1.32,u)),hand='fist' if u>.5 else 'open',dir=(-.2,-.3,1),z='top')},face('gussa',eyes='dot',brow=(.0,.16),mouth='flat' if u<.5 else 'smirk',look=(.0,0)),p,PI),('maya',{**haath_baandh(t+1),'head':(.25,.02,0)},face('ghamand',eyes='dot',mouth='smirk',look=(-.4,0)),(1.05,1.45),PI-.25)],[s.takhta().at((.25,2.40,0))]);return im
    def takhta(s):
        """the plan on the wall: a town map with keys, houses and red thread"""
        if not hasattr(s,'_tk'):
            T=Thing();T.box(0,0,1.10,1.75,.04,1.35,'#c98a4a','wood',.02);T.box(0,-.022,1.16,1.62,.012,1.23,'#e9c08a',bevel=0);P=[(-.55,1.40),(-.15,1.95),(.30,1.55),(.58,2.10),(-.60,2.12),(.62,1.32)];C_=('#e5383b','#2f7dc0','#57b53a','#ffb21f','#7a4bb0','#2f9e8f')
            for i,(x,z) in enumerate(P):T.box(x,-.035,z-.13,.30,.012,.26,'#fffdf4',bevel=0);T.box(x,-.045,z-.10,.15,.008,.11,C_[i],bevel=0);T.poly([(x-.10,z+.01),(x+.10,z+.01),(x,z+.10)],.008,'#c8643c',y=-.045);T.ball(x,-.05,z+.115,.018,'#e5383b',sub=2)
            for a,b in((0,1),(1,2),(2,3),(1,4),(2,5),(0,4)):T.tube([(P[a][0],-.055,P[a][1]+.115),(P[b][0],-.055,P[b][1]+.115)],.006,'#e5383b',5)
            T.box(.02,-.05,1.60,.34,.012,.40,'#dff1ff',bevel=0);T.ball(.02,-.06,1.80,.085,'#2a2340',sub=3,sq=(1,.15,1));T.box(.02,-.062,1.86,.24,.008,.025,'#2a2340',bevel=0);T.box(.02,-.062,1.88,.13,.008,.07,'#2a2340',bevel=0);T.box(.02,-.062,1.62,.22,.008,.11,'#2a2340',bevel=0);s._tk=T
        return s._tk
    def l2(s,t,T,W,H):
        p=(-7.5,1.0);a=.55*S_(t*2.6);h=PI-.75+a*.35;R=int(t*4)%2;im=s.go(t,W,H,'sadak',NIGHT(expo=1.30),[(0,((-8.3,-3.0,.95),(-7.3,1.4,1.35),54,-.05))],[('chief',{**khada(t),'head':(a*.5,0,0),'hR':dict(p=(.32,.42,1.05),hand='hold',dir=(.05,1,.05),z='top',over=torch)},face('gussa',eyes='dot',look=(.5*S_(t*2.6),0),mouth='flat'),p,h)],[]);im=roshni(im,s.px(own(p,h,.32,.66,1.06)),s.px(own(p,h,.55,2.6,.95)),60,760,1.);return G(im,(250,1670)[R],210,900,col=((1.,.25,.25),(.3,.5,1.))[R],k=.55)
    # ---------------------------------------------------------------- the third floor
    def m1(s,t,T,W,H):
        w=wt('n12','third')-s.t0;a=wt('n12','an')-s.t0;return s.go(t,W,H,'bazaar',NIGHT(expo=1.36),[(0,((6.2,-4.6,.9),(-1.0,5.4,3.4),64,.08)),(w-.12,((1.8,-3.4,2.2),(4.6,5.6,6.5),56,-.07))],[('dad',chal(t*1.05,.9),face('normal'),(-.6-.8*t,1.0+.35*t),PI/2-.5),*([] if t>w else [('leom',{**chal(t*1.5,.7),'hip':(0,0,-.10),'lean':.2},face('normal'),(4.6-.8*t,-1.0),PI/2-.2),('maya',{**chal(t*1.5+.4,.7),'hip':(0,0,-.10),'lean':.2},face('normal'),(5.4-.8*t,-1.15),PI/2-.2)])],[],free=True)
    DR='#5f8f6a'
    def rdoor(s,o):
        if s.DR not in s.gates:s.gates[s.DR]=gate_door(s.DR)
        return s.gates[s.DR][1].at((.52,1.36,.0),Rz(-o))
    def m3(s,t,T,W,H):
        g=.10;l=wt('n12','leaves')-s.t0;d=wt('n12','just')-s.t0;y=.35+1.35*max(0,t-.15);o=1.25*float(E3((t+.15)/.3));o=lerp(o,.30,float(E3((t-l-.35)/.60)));P=(.0,min(y,2.2));A=[('dad',chal(t*1.1,.9),face('normal'),P,0.)] if y<1.95 else [];kx=-2.55+.9*float(E3((t-.9)/.8));return s.go(t,W,H,'rahdari',GR(expo=1.36),[(0,((-1.6,-2.9,1.35),(-.35,1.0,1.10),58,.05)),(d-.15,((-.75,-1.25,1.15),(.05,1.2,1.12),52,-.04))],A+([('leom',{**chal(t*1.3,.5),'hip':(0,0,-.10),'lean':.18},face('normal',eyes='wide',mouth='line'),(kx,.45),PI*1.5+.25),('maya',{**chal(t*1.3+.4,.5),'hip':(0,0,-.10),'lean':.18},face('normal',eyes='dot',mouth='line'),(kx-.72,.30),PI*1.5+.25)] if t<d-.1 else []),[s.rdoor(o)])
    def m4(s,t,T,W,H):
        w=wt('n12','one')-s.t0;k=float(E3((t-.05)/.25));f=float(E3((t-w+.15)/.55));o=.30+.28*f;p=(-.42,lerp(.80,.98,f));h=PI*1.5+.80;D_=(.52-.78*math.cos(o),1.27+.78*S_(o),1.0);return s.go(t,W,H,'rahdari',GR(expo=1.40),[(0,((1.15,-1.15,1.10),(-.40,1.0,1.04),50,.05))],[('leom',{**khada(t),'lean':.10,'head':(-.10,.02,0),'hL':dict(world=tuple(np.array(D_)-np.array([.05,.09,0])*(1+2.*(1-k))),hand='point',dir=(.05,1,.05),z='top')},face('dara',eyes='wide',mouth='wavy',look=(.4,0)),p,h),('maya',{**khada(t+1),'head':(-.1,.03,0),'hL':dict(p=(-.12,.26,1.0),hand='fist',dir=(.3,.2,1),z='top')},face('dara',eyes='dot',mouth='line',look=(.4,0)),(-1.28,.55),h)],[s.rdoor(o)])
    def nroom(s,t,W,H,light,keys,actors,props=(),bulb=None,**k):
        """Mister Novak's room; the entrance (open door, dark corridor) is on the right wall"""
        E_=Thing();E_.box(2.985,-.10,0,.02,.98,2.05,'#1a1030',bevel=0);[E_.box(2.97,-.10+q*.56,0,.10,.14,2.12,'#f7ead0','wood',.02) for q in(-1,1)];E_.box(2.97,-.10,2.06,.10,1.26,.13,'#f7ead0','wood',.02)
        if s.DR not in s.gates:s.gates[s.DR]=gate_door(s.DR)
        C_=Thing();C_.tube([(.15,.55,2.9),(.15,.55,2.28)],.010,'#33304a',5);C_.cyl(.15,.55,2.20,.045,.09,'#5a3524',n=14)
        pr=[E_.at(),s.gates[s.DR][1].at((2.92,.38,0),Rz(PI/2+2.0)),C_.at(),s.bowl2.at((.75,2.14,.70),Rz(0),1.15),s.fishy.at((.75+.030*S_(t*1.6),2.14-.170,.70+.185+.010*S_(t*3)),Rz(0 if C(t*1.6)>0 else PI),.85)]
        if bulb is not None:pr.append(s.balbs(bulb).at((.15,.55,2.21)))
        return s.go(t,W,H,'novak_ghar',light,keys,actors,pr+list(props),**k)
    def balbs(s,on):
        if not hasattr(s,'_bl'):s._bl=(balb(False),balb(True))
        return s._bl[int(on)]
    ANDH=staticmethod(lambda **k:look('ghar_raat',**{'mul':(.42,.44,.72),'expo':.92,'k1':.35,**k}))
    def m5(s,t,T,W,H):
        w=wt('n12','you',2)-s.t0;im=s.nroom(t,W,H,s.ANDH(),[(0,((.4,-1.5,1.1),(2.75,-.1,1.02),52,.04)),(w-.10,((1.35,-.75,1.05),(2.75,-.1,1.05),46,-.04))],[('leom',{**khada(t),'lean':.12,'head':(.05,.03,.08),'hR':dict(p=(.22,.24,1.0),hand='flat',dir=(-.2,.4,1),z='top')},face('dara',eyes='wide',mouth='wavy' if t<w else 'o',look=(-.3 if t>w else .5*S_(t*4),0)),(2.72,-.30),PI/2+.45),('maya',{**khada(t+1),'lean':.12,'head':(.05,.03,-.08)},face('dara',eyes='dot',mouth='line',look=(-.3 if t>w else -.5*S_(t*4),0)),(2.80,.42),PI/2+.45)],bulb=False);return G(im,*s.px((2.95,-.1,1.4)),620,col=(1.,.85,.6),k=.30)
    NF=(-.95,.62);NB=(-1.95,1.30,.48);DN=(-.05,.72)
    def n1(s,t,T,W,H):
        m=s.m('novak1');im=s.nroom(t,W,H,s.ANDH(expo=1.30,mul=(.66,.62,.80)),[(0,((.5,-1.9,.95),(-.80,.75,.85),52,.05))],[('novak',{**zameen(t),'head':(-.25,.08,.05*m)},face('bore',eyes='half',look=(.5,-.2),**talk(m,'flat')),s.NF,PI+.25)],bulb=False);p=s.px((s.NF[0],s.NF[1]-.2,.62));return roshni(im,(p[0]+1500,p[1]-380),p,150,640,.95)
    def n2(s,t,T,W,H):
        m=s.m('dad2');p=(1.15,.10);h=PI/2+.55;im=s.nroom(t,W,H,s.ANDH(expo=1.55,mul=(.60,.58,.80)),[(0,((-.30,-1.55,1.0),(1.10,.15,1.30),48,-.05))],[('dad',{**khada(t),'head':(0,-.02,.05*m),'hR':dict(p=(.28,.42,.98),hand='hold',dir=(.05,1,-.10),z='top',over=torch)},face('bore',eyes='half',look=(-.2,.2),**talk(m,'flat')),p,h)],[s.belt(p,h,t)],bulb=False);return roshni(im,s.px(own(p,h,.29,.64,.97)),s.px(own(p,h,.30,1.7,.72)),50,520,.95)
    def n3(s,t,T,W,H):
        m=s.m('novak2');im=s.nroom(t,W,H,s.ANDH(expo=1.32,mul=(.68,.63,.80)),[(0,((-.85,-1.25,.75),(-.92,.65,.74),46,-.04))],[('novak',{**zameen(t),'head':(-.10,.05,.07*m),'hR':dict(p=(.34,.24,.62+.04*m),hand='open',dir=(.4,.4,.8),z='top')},face('gussa',eyes='dot',look=(.4,-.2),brow=(.02,.1),**talk(m,'flat')),s.NF,PI+.10)],bulb=False);p=s.px((s.NF[0],s.NF[1]-.2,.62));return roshni(im,(p[0]+1700,p[1]-420),p,170,900,.75)
    RG_=staticmethod(lambda **k:look('ghar_raat',**{'expo':1.34,'mul':(1.02,.90,.86),**k}))
    def o1(s,t,T,W,H):
        w=wt('n13','next')-s.t0;return s.nroom(t,W,H,s.RG_(),[(0,((1.9,-2.5,1.75),(-.75,.8,.55),54,.05)),(w-.10,((-2.3,-1.7,1.05),(-1.05,.8,.58),52,-.04))],[('novak',{**zameen(t),'head':(.10*S_(t*1.5),-.05,0)},face('normal',eyes='half',look=(.2,.2),mouth='flat'),s.NF,PI+.10)],bulb=False)
    def o2(s,t,T,W,H):
        a=wt('n13','burglar')-s.t0;b=wt('n13','man',2)-s.t0-.20;p=(.65,.25);h=PI/2+.75;return s.nroom(t,W,H,s.RG_(expo=1.22),[(0,((-.35,-1.9,.85),(.62,.3,1.22),52,.04)),(a-.12,((1.7,-1.35,.70),(.62,.3,1.28),50,-.09)),(b-.05,((.15,-.85,1.35),(.62,.25,1.34),44,.05))],[('dad',{**khada(t),'head':(.0,-.04,0)},face('dukhi',eyes='dot',look=(-.4,.5),mouth='line',brow=(.05,-.2)) if t<a-.1 else face('normal',eyes='half',look=(-.3,.2),mouth='line') if t<b-.05 else face('pyaar',eyes='dot',look=(-.3,.5),mouth='smile'),p,h)],[s.belt(p,h,t)],bulb=False)
    def o3(s,t,T,W,H):
        l=wt('n13','lifts')-s.t0;g=wt('n13','gently')-s.t0;u=float(E3((t-l+.05)/1.05));N=(lerp(-.95,-1.05,u),.62,0);p=(-.12,.98);h=PI/2+.40;AZ=lerp(.50,.90,u);zz=lerp(.46,.92,u);qn=dict(hip=(0,0,-.52*(1-u)),lean=-.08*(1-u),squash=1.,head=(-.20,.06,0),fL=dict(p=(-.10,.50*(1-u),.02),pitch=-1.1*(1-u)),fR=dict(p=(.10,.46*(1-u),.02),pitch=-1.1*(1-u)),hR=dict(p=(.28,-.04*(1-u),lerp(.16,.64,u)),hand='rest'));qn.update(hL=dict(p=(-.30,.04,lerp(.30,.66,u)),hand='rest'))
        return s.nroom(t,W,H,s.RG_(),[(0,((-1.1,-2.4,.95),(-.62,.7,.85),52,.03)),(g-.30,((.55,-2.05,1.25),(-.66,.7,1.05),52,-.03))],[('dad',{**khada(t),'lean':lerp(.40,.06,u),'hip':(0,-.10*(1-u),-.22*(1-u)),'head':(.05,-.05-.1*(1-u),0),'hL':dict(world=(N[0]+.20,.52,AZ),hand='flat',dir=(.3,.9,.1),z='top'),'hR':dict(world=(N[0]+.08,.86,AZ+.02),hand='flat',dir=(-.2,.9,.2))},face('pyaar',eyes='dot',look=(-.3,.4),mouth='line'),p,h),('novak',qn,face('normal',eyes='half',look=(.5,-.3),mouth='line') if u<.7 else face('khush',eyes='closed',mouth='smile'),N,PI+.25)],[s.belt(p,h,t,1.,z=lerp(.62,.86,u))],bulb=False)
    def p1(s,t,T,W,H):
        m=s.m('dad3');p=(-.38,.72);h=PI/2+.80;N=(-1.10,.62);return s.nroom(t,W,H,s.RG_(),[(0,((-1.0,-1.75,1.15),(-.62,.7,1.22),50,.05))],[('dad',{**khada(t),'lean':.08,'head':(.10,-.10,.05*m),'hR':dict(p=(.20,.46,.90),hand='flat',dir=(-.1,.9,.3))},face('pyaar',eyes='dot',look=(-.3,.4),**talk(m,'line')),p,h),('novak',{**khada(t+1),'head':(-.30,.04,0)},face('bore',eyes='half',look=(.5,-.2),mouth='flat',blink=blink(t)),N,PI+.30)],[s.belt(p,h,t)],bulb=False)
    def p2(s,t,T,W,H):
        m=s.m('novak3');w=wt('novak3','checking')-s.t0;N=(-1.10,.62);return s.nroom(t,W,H,s.RG_(),[(0,((-1.55,-1.85,1.10),(-1.02,.62,1.00),48,-.05))],[('novak',{**khada(t),'head':(-.05 if t<w else -.20,.05 if t<w else -.08,.06*m),**({**haath_baandh(t)} if t<w-.1 else dict(hL=dict(p=(-.40,.30,.80),hand='point',dir=(-.6,.4,-.7),z='top')))},face('ghamand',eyes='half',look=(.3,0) if t<w else (.4,.7),**talk(m,'flat')),N,PI+.12)],bulb=False)
    def bistar(s,t,q=None,f=None):return ('novak',{**zameen(t),**(q or {})},f or face('khush',eyes='closed',mouth='smile'),s.NB,PI-.12)
    def kambal(s):
        if not hasattr(s,'_kb'):T=Thing();T.box(0,0,0,1.02,1.05,.20,'#5f8f6a','cloth',.09);T.box(0,.50,.14,1.03,.18,.08,'#ffffff','cloth',.04);s._kb=T
        return s._kb.at((-1.95,.66,.48))
    def takiya(s,dx=0.,a=0.):
        if not hasattr(s,'_tkp'):T=Thing();T.box(0,0,0,1.06,.20,.66,'#fff1d6','cloth',.09);[T.box(q*.36,-.105,.06,.05,.012,.54,'#c8643c','cloth',0) for q in(-1,1)];s._tkp=T
        return s._tkp.at((-1.95+dx,1.66,.62),Ry(a)@Rx(.10))
    def q1(s,t,T,W,H):
        w=wt('n14','pillow')-s.t0;j=.03*S_(t*14)*(t<w+.2);p=(-.68,1.62);h=PI/2+.25;return s.nroom(t,W,H,s.RG_(),[(0,((-1.35,-1.15,1.45),(-1.52,1.6,1.02),50,.04))],[('dad',{**khada(t),'lean':.16,'head':(0,-.08,0),'hL':dict(world=(-1.36,1.50,.92+j),hand='flat',dir=(.2,.9,.1)),'hR':dict(world=(-1.36,1.62,1.20-j),hand='flat',dir=(-.2,.9,.1))},face('pyaar',eyes='dot',look=(-.2,.3),mouth='smile'),p,h),s.bistar(t,{'head':(0,-.02,.05*S_(t*7)*(t<w+.2))},face('normal',eyes='half',mouth='flat',look=(.3,0)))],[s.takiya(j*.5,j),s.kambal(),s.belt(p,h,t)],bulb=False)
    def q2(s,t,T,W,H):
        w=wt('n14','light')-s.t0+.05;on=t>w;a=t*7;p=(.60,.55,.42);im=s.nroom(t,W,H,s.RG_(mul=(.86,.80,.86)) if not on else s.ROSH(),[(0,((-.85,-1.9,1.15),(.42,.55,1.72),56,-.05))],[('dad',{**khada(t),'head':(.25,.10,0),'hR':dict(p=(.42,.02,1.44+.012*S_(a)),hand='hold',dir=(-.05+.25*S_(a)*(not on),0,1),z='top')},face('khush',eyes='happy') if on else face('soch',look=(-.5,-.7),mouth='line'),p,PI-.1)],[s.stool().at((p[0],p[1],0))],bulb=on);return G(im,*s.px((.15,.55,2.10)),620,k=1.0*max(.45,1-(t-w)*1.4)) if on else im
    def stool(s):
        if not hasattr(s,'_st'):T=Thing();T.cyl(0,0,.36,.24,.06,'#c98a4a','wood',n=26);[T.tube([(a*.13,b*.13,.36),(a*.20,b*.20,0)],.024,'#8a5a3c',8) for a in(-1,1) for b in(-1,1)];s._st=T
        return s._st
    ROSH=staticmethod(lambda **k:look('ghar_raat',**{'expo':1.62,'mul':(1.10,.98,.86),**k}))
    def q3(s,t,T,W,H):
        w=wt('n14','goldfish')-s.t0;p=(1.32,1.70);h=PI/2+.35;L=[((.75+.05*S_(i*2.3),1.98,1.30-((t*.9+i*.19)%.95)*.28),.012) for i in range(5)] if t>.35 else [];return s.nroom(t,W,H,s.ROSH(),[(0,((.55,-.25,1.20),(1.02,1.95,1.12),50,.05)),(w-.12,((.60,1.0,.98),(.76,2.14,.90),42,-.03))],[('dad',{**khada(t),'lean':.22,'head':(0,-.10,0),'hR':dict(p=(.10,.56,1.14+.02*S_(t*10)),hand='hold',dir=(-.1,.8,-.4))},face('khush',eyes='dot',look=(-.2,.5)),p,h)] if t<w-.05 else [],[puff(L,'#c8643c') if L else None]+([s.belt(p,h,t)] if t<w-.05 else []),bulb=True)
    def q4(s,t,T,W,H):
        w=wt('n14','picks')-s.t0;u=float(E3((t-w)/.45));x=min(.55+1.35*t,1.95);p=(x,-.05);h=PI*1.5-.35 if t<w-.1 else PI+.30;b0=np.array([2.30,-.30,.62]);q=own(p,h,.44,.18,lerp(.62,.84,u));B=q if t>w+.02 else b0;return s.nroom(t,W,H,s.ROSH(),[(0,((.2,-2.8,1.35),(1.65,.1,1.0),54,.04)),(w-.12,((1.00,-3.1,1.0),(1.85,-.05,.88),52,-.05))],[('dad',{**(chal(t*1.05,.9) if x<1.95 else khada(t)),'lean':.45*S_(PI*min(max((t-w+.25)/.60,0),1)),'hR':dict(p=(.42,.18,lerp(.55,.80,u)),hand='fist',dir=(.2,.1,-1)) if t>w-.12 else dict(p=(.27,.05,.66))},face('normal',eyes='dot',look=(.2,.3),mouth='line') if u<.9 else face('khush',eyes='dot'),p,h)],[s.belt(p,h,t),s.bag.at(B,Ry(.10*S_(t*5)*(u>.1)),.95)],bulb=True)
    def q5(s,t,T,W,H):
        m=s.m('novak4');return s.nroom(t,W,H,s.ROSH(),[(0,((-1.10,-1.05,1.20),(-1.95,1.35,1.02),46,.05))],[s.bistar(t,{'head':(-.15,.04,.08*m),'hR':dict(p=(.36,.30,.62+.05*m),hand='point',dir=(.7,.5,.2),z='top')},face('gussa',eyes='dot',look=(.4,0),**({**talk(m,'flat')} if m<.08 else dict(mouth='shout',k=m))))],[s.takiya(),s.kambal()],bulb=True)
    def r1(s,t,T,W,H):
        w=wt('n15','look')-s.t0;a=.42*float(E3((t-w)/.25));return s.go(t,W,H,'rahdari',GR(expo=1.40),[(0,((-.05,-1.95,1.10),(.02,.55,1.03),50,.04))],[('leom',{**khada(t),'head':(-a,.02,0)},face('hairan',look=(0,0) if t<w else (.6,0),mouth='line'),(-.42,.55),PI+.05),('maya',{**khada(t+1),'head':(a,.02,0)},face('hairan',look=(0,0) if t<w else (-.6,0),mouth='line'),(.46,.55),PI-.05)],[s.rdoor(.30)])
    def r2(s,t,T,W,H):
        w=wt('n15','the',2)-s.t0
        if t<w-.10:
            x=.9-.62*t;p=(x,.0);h=PI/2+.45;im=s.go(t,W,H,'maidan',NIGHT(expo=2.1,mul=(.95,.85,.95)),[(0,((-.1,-3.7,.95),(.25,.2,1.05),52,-.06))],[('dad',{**chal(t*1.7,.7),'hip':(0,0,-.10),'lean':.25,'head':(.45*S_(t*5),0,0),'hR':dict(p=(.34,-.16,1.02),hand='fist',dir=(0,-.6,.6),z='top'),'hL':dict(p=(-.18,.30,1.0),hand='fist',dir=(.3,.3,1),z='top')},face('shaitan',look=(.6*S_(t*5),0),mouth='grin'),p,h)],[s.belt(p,h,t*2),s.bag.at(own(p,h,.32,-.30,1.02),Ry(.1*S_(t*8)),1.15)]);q=s.px((x,0,.05));return s.spot(im,q[0],q[1])
        v=t-w+.10;return s.go(v,W,H,'rahdari',GR(expo=1.40),[(0,((.40,-1.25,1.12),(-.05,.55,1.05),50,-.05))],[('leom',{**khada(t),'head':(0,-.03,.10)},face('bore',eyes='half',look=(0,0),mouth='flat'),(-.42,.55),PI+.05),('maya',{**khada(t+1),'head':(0,-.03,-.06)},face('bore',eyes='half',look=(0,0),mouth='flat'),(.46,.55),PI-.05)],[s.rdoor(.30)])
    def spot(s,im,x,y):
        """one theatre light from above on the thief in the children's heads"""
        H,W=im.shape[:2];f=W/1920;yy,xx=np.mgrid[0:H,0:W];d=np.hypot((xx-x*f)/(430*f),(yy-(y-330)*f)/(620*f));m=np.clip(1.25-d,.16,1.)[...,None];q=im*m*np.array([1.20,1.10,.92]);return q.clip(0,255).astype(np.uint8)
    # ---------------------------------------------------------------- the other stops
    def s1(s,t,T,W,H):
        w=wt('n16','one')-s.t0;k=float(E3((t-w+.05)/.25));p=(8.35+BX,3.55,.12);im=s.go(t,W,H,'sadak',NIGHT(expo=1.40),[(0,((8.15+BX,1.0,1.40),(8.34+BX,3.3,1.08),42,.05))],[('maya',{**khada(t),'head':(-.05,-.10,0),'hR':dict(p=(.32,.40,.98),hand='hold',dir=(-.5,.3,.6),z='top',over=cheez('kalam')),'hL':dict(p=(-.24,.36,.96),hand='hold',dir=(.4,.3,.8),z='top')},face('hairan',look=(0,.6),mouth='line'),p,PI)],[]);q=own(p,PI,-.02,.44,.90);f=lambda x,z:q+np.array([x*.52,-.02,z*.52]);return chipka(s,im,s.suchi(1 if k>.5 else 0),[f(-.42,.22),f(.42,.22),f(.42,-.40),f(-.42,-.40)],.96)
    def suchi(s,n):
        def g():
            im=np.full((520,700,3),(255,253,244),np.uint8);im[:,:34]=(142,95,192)
            for i in range(5):
                y=80+i*92;cv2.line(im,(60,y+34),(670,y+34),(185,178,214),3,cv2.LINE_AA);likho_(im,('2:14','2:31','2:40','2:55','3:10')[i] if i<n else '?',150,y,46,(52,70,150))
                if i<n:cv2.line(im,(590,y),(608,y+22),(87,181,58),11,cv2.LINE_AA);cv2.line(im,(608,y+22),(645,y-28),(87,181,58),11,cv2.LINE_AA);likho_(im,('TRASH','OVEN','BOXES','BABY','KEVIN')[i],380,y,46,(52,70,150))
            return im
        return s.tasveer(f'suchi{n}',g)
    def s2(s,t,T,W,H):
        w=wt('n16','fixes')-s.t0;b=wt('n16','bakery')-s.t0;p=(.42,1.30);j=.05*S_(t*16)*(t>w-.1);return s.go(t,W,H,'bakery',GR(expo=1.40,mul=(1.05,.92,.80)),[(0,((-2.0,-2.6,1.55),(.1,1.5,1.05),56,.05)),(w+.55,((-1.55,-.75,1.15),(.12,1.75,1.08),52,-.05))],[('dad',{**khada(t),'lean':.30,'head':(.55 if t>b else .0,-.02,0),'hR':dict(p=(.18,.52,1.02+j),hand='hold',dir=(-.2,.8,.4),z='top',**({'over':cheez('danda')} if t<w+.55 else {})),'hL':dict(p=(-.18,.52,.98),hand='flat',dir=(.2,.9,.2),z='top')},face('normal',eyes='dot',look=(.3,0),mouth='tongue'),p,PI/2-.75),('bell',{**khada(t+1),'head':(-.35,.02,0),'hL':dict(p=(-.10,.26,.96),hand='fist',dir=(.4,.2,.8),z='top'),'hR':dict(p=(.10,.26,.94),hand='fist',dir=(-.4,.2,.8),z='top')},face('dukhi',eyes='dot',look=(.5,-.1),mouth='wavy'),(-1.50,.95),PI*1.5-.45)],[s.belt(p,PI/2-.75,t),aag(t*.6)])
    def s3(s,t,T,W,H):
        w=.12;p=(.10,.95);v=max(0,t-w);u=min(v/.25,1);L=[]
        for i in range(16):a=i*2.4;r=.15+.85*min(v*1.5,1)*(i%5+1)/5;L.append(((.05+math.cos(a)*r*.8,1.62-.35*min(v*2,1),1.30+math.sin(a)*r*.40+.25*v),(.16+.10*(i%3))*u*(1-.35*max(0,v-.6))))
        im=s.go(t,W,H,'bakery',GR(expo=1.38,mul=(1.06,.93,.80)),[(0,((-.35,-1.05,1.25),(.06,1.1,1.28),50,.04))],[('dad',{**(chaunk(v) if v>0 else khada(t)),'mul':(1,1,1) if v<.15 else (.62,.58,.62)},face('hairan',mouth='o') if v<.25 else face('bore',eyes='half',mouth='flat',look=(0,0)),p,PI)],[puff(L,'#7f7a8c'),aag(t) if v>0 else None]);return im
    def s4(s,t,T,W,H):
        w=wt('n16','carry')-s.t0;x=-1.6+.72*t;p=(x+.95,.10);f_=(x-.35,.25);h=PI*1.5-.30;bz=.03*abs(S_(t*7));K=[(own(p,h,0,.52,.66+bz),0),(own(p,h,0,.52,.94+bz),1)];pr=[]
        for q,i in K:pr.append(s.crt().at(q,Rz(h-PI+.05*i),1.))
        pr.append(s.crt().at(own(f_,h,0,.50,.74-bz),Rz(h-PI),1.));return s.go(t,W,H,'bandar',NIGHT(expo=1.38),[(0,((-1.9,-4.6,1.35),(-.35,.6,1.15),56,-.05)),(w-.10,((2.0,-3.1,1.15),(.2,.4,1.12),54,.06))],[('dad',{**chal(t*1.05,.7),'lean':-.10,'head':(-.35,0,0),'hL':dict(p=(-.26,.46,.66+bz),hand='flat',dir=(.6,.5,.3),z='top'),'hR':dict(p=(.26,.46,.66+bz),hand='flat',dir=(-.6,.5,.3),z='top')},face('khush',mouth='grit',look=(.3,0)),p,h),('fisher',{**chal(t*1.05+.4,.7),'lean':-.06,'hL':dict(p=(-.26,.46,.74-bz),hand='flat',dir=(.6,.5,.3),z='top'),'hR':dict(p=(.26,.46,.74-bz),hand='flat',dir=(-.6,.5,.3),z='top')},face('khush',eyes='happy'),f_,h)],pr)
    def crt(s):
        if not hasattr(s,'_cr'):T=Thing();T.box(0,0,0,.52,.34,.27,'#d9984f','wood',.015);[T.box(0,-.175,.03+.09*i,.53,.02,.06,'#b9783a','wood',.006) for i in range(3)];[T.ball((i-1.5)*.11,-.02,.28,.055,'#7fb4d8',sub=3,sq=(.7,1.6,.7)) for i in range(4)];s._cr=T
        return s._cr
    def s5(s,t,T,W,H):
        w=wt('n16','fish')-s.t0-.12;u=min(max((t-w+.30)/.30,0),1);p=(.4,.10);z=lerp(2.9,1.95,u*u);b=.03*abs(S_((t-w)*13))*math.exp(-3*max(t-w,0));q=np.array([p[0]+.9*(1-u),p[1]-.04,z+b]);im=s.go(t,W,H,'bandar',NIGHT(expo=1.42),[(0,((-.15,-2.1,1.25),(.38,.1,1.52),50,.04))],[('dad',{**khada(t),'squash':1-.05*math.exp(-8*max(t-w,0))*(t>w)},face('khush',eyes='dot') if t<w else face('bore',eyes='half',mouth='flat',look=(0,-.6)),p,PI)],[s.mach().at(q,Rz(.15)@Ry(1.2*(1-u)+.12*S_(t*13)),1.1),s.belt(p,PI,t)]);return FX.pop(im,*s.px((p[0],p[1],1.98)),t-w,300) if t>w else im
    def mach(s):
        if not hasattr(s,'_mc'):s._mc=macchli()
        return s._mc
    # ---------------------------------------------------------------- the baby
    MD=(-7.13,4.02);MP=(-7.13,3.30);DB=(-6.05,2.55)
    def bachi(s,t,cry=1.,h=PI,p=None,look_=(0,0)):
        p=p or s.MP;q=own(p,h,.02,.40,.36);return ('baby',{**khada(t),'kat':1,'head':(.05,.10*cry,.16*S_(t*17)*cry),'hL':dict(p=(-.34,.10,1.10+.14*S_(t*15)*cry),hand='fist',dir=(-.3,.1,1),z='top') if cry>.3 else dict(p=(-.22,.24,.80),hand='open',dir=(0,.3,1),z='top'),'hR':dict(p=(.34,.10,1.10-.14*S_(t*15)*cry),hand='fist',dir=(.3,.1,1),z='top') if cry>.3 else dict(p=(.22,.24,.80),hand='open',dir=(0,.3,1),z='top')},face('rona',eyes='squeeze',mouth='shout',k=.8+.2*S_(t*15),laal=.6,brow=(.0,-.3)) if cry>.3 else face('chamak' if cry<-.5 else 'hairan',eyes='dot',mouth='o' if cry>-.5 else 'smile',look=look_),tuple(q),h)
    def maa_(s,t,f,ex=None,h=PI):return ('mum2',{**khada(t),'hL':dict(p=(-.15,.40,.86),hand='flat',dir=(.7,.6,0),z='top'),'hR':dict(p=(.17,.40,.80),hand='flat',dir=(-.7,.6,0),z='top'),'baal':khare_baal(s.now),**(ex or {})},f,s.MP,h)
    def ghar3(s,t,W,H,keys,act,pr=(),o=1.25,**k):return s.go(t,W,H,'padosi',NIGHT(expo=1.36),keys,act,s.gate(s.MD,o,'#3f8fae')+[s.ujala().at((s.MD[0],s.MD[1]+.0,0))]+list(pr),hide=CH,**k)
    def ujala(s):
        if not hasattr(s,'_uj'):T=Thing();T.box(0,.02,.02,.96,.01,2.03,'#ffdca0',bevel=0,em=.65);s._uj=T
        return s._uj
    def t1(s,t,T,W,H):
        w=wt('n17','opens')-s.t0;o=1.25*float(E3((t-w+.12)/.30));p=s.DB;h=PI/2-.75;A=[('dad',{**khada(t),'hL':dict(p=(-.27,.02,.66)),'hR':dict(p=(.30,.36,1.06+.04*S_(t*20)*(t<w-.2)),hand='fist',dir=(0,1,.2),z='top') if t<w-.1 else dict(p=(.27,.05,.66))},face('normal'),(-6.75,2.75) if t<w-.1 else p,.10 if t<w-.1 else h)]
        return s.ghar3(t,W,H,[(0,((-5.0,-1.5,1.35),(-6.9,3.4,1.25),52,.05)),(w-.14,((-7.9,.45,1.15),(-7.0,3.4,1.18),50,-.05))],A+([s.maa_(t,face('thaka',bags=1,mouth='wavy')),s.bachi(t)] if o>.5 else []),[s.belt(A[0][3],A[0][4],t)],o=o)
    def t2(s,t,T,W,H):
        w=wt('n17','hair')-s.t0;x,y=0,0;im=s.ghar3(t,W,H,[(0,((-6.85,.75,.98),(-7.13,3.0,.90),46,.05)),(w-.12,((-7.45,.85,1.05),(-7.13,3.3,1.42),50,-.05))],[s.maa_(t,face('thaka',eyes='wide',bags=1,mouth='wavy'),{'head':(0,0,.04*S_(t*17))}),s.bachi(t)]);q=s.px(own(s.MP,PI,.02,.55,.78));return FX.speedlines(im,q[0],q[1],.22,int(t*12),40,620) if t<w-.1 else im
    def t3(s,t,T,W,H):
        a=wt('n17','jingles')-s.t0;b=wt('n17','twice')-s.t0;p=s.DB;h=PI/2+.62;J=lambda q:math.exp(-4.5*max(t-q,0))*(t>q)*S_((t-q)*30);j=J(a)+J(b);k=float(E3((t-a+.35)/.25));R=own(p,h,.36,.42,lerp(.86,1.17,k));im=s.ghar3(t,W,H,[(0,((-7.7,.35,1.2),(-6.3,2.7,1.25),50,.05)),(b-.35,((-7.35,-.15,1.15),(-6.45,2.5,1.02),50,-.05))],[('dad',{**khada(t),'head':(-.05,-.03,0),'hR':dict(p=(.35,.37,lerp(.84,1.12,k)),hand='fist',dir=(0,.2,1),z='top')},face('khush',eyes='dot',look=(-.3,.1)),p,h),s.maa_(t,face('thaka',bags=1,mouth='wavy',look=(.5,0)),h=PI-.25),s.bachi(t)],[s.ring.at(R,Rz(h-PI)@Ry(.40*j),1.0)])
        for q in(a,b):
            if 0<t-q<.45:im=FX.pop(im,*s.px(R+[0,0,-.2]),t-q,300)
        return im
    def t4(s,t,T,W,H):
        w=wt('n17','stops')-s.t0;c_=1. if t<w-.10 else (0. if t<w+.28 else -1.);return s.ghar3(t,W,H,[(0,((-7.0,1.30,1.05),(-7.13,3.0,.98),44,-.04))],[s.maa_(t,face('hairan',eyes='dot',look=(0,.6),mouth='o'),{'kat':1,'head':(-.1,-.10,0)}),s.bachi(t,c_,look_=(.5,-.1))],free=True)
    def t5(s,t,T,W,H):
        m=s.m('woman1');return s.ghar3(t,W,H,[(0,((-6.55,.45,1.20),(-7.10,3.3,1.12),46,.05))],[s.maa_(t,face('hairan',bags=1,look=(.5,0),**talk(m,'line')),{'head':(-.25,.02,.05*m)},PI-.15),s.bachi(t,-1.,look_=(.4,-.2))])
    def t6(s,t,T,W,H):
        m=s.m('dad4');w=wt('dad4','one')-s.t0;p=s.DB;h=PI/2+.95;k=.05*S_(t*3);R=own(p,h,.32,.37,1.17);return s.ghar3(t,W,H,[(0,((-6.9,.10,1.20),(-6.1,2.5,1.26),48,-.05)),(w-.08,((-6.05,.60,1.28),(-6.05,2.5,1.34),46,.04))],[('dad',{**khada(t),'head':(.10,-.02,.06*m),'hR':dict(p=(.31,.33,1.12),hand='fist',dir=(0,.2,1),z='top')},face('pyaar',eyes='dot' if t<w+1.2 else 'happy',look=(-.2,0),**talk(m,'smile')),p,h)],[s.ring.at(R,Rz(h-PI)@Ry(k),.95)])
    # ---------------------------------------------------------------- Kevin
    PD=(.0,-.3);PC=0
    def perh(s):
        if not hasattr(s,'_pr'):s._pr=chhota_ped()
        return s._pr.at((*s.PD,0))
    def pscene(s,t,W,H,keys,act,pr=(),**k):return s.go(t,W,H,'maidan',NIGHT(expo=1.36),keys,act,[s.perh(),*pr],hide=KHAMBA,**k)
    def u1(s,t,T,W,H):
        z=.02+.42*min(t,1.7)+.035*S_(t*9);p=(-.02,-.62,z);j=.10*S_(t*9);w=wt('n18','cat')-s.t0;return s.pscene(t,W,H,[(0,((-2.3,-4.1,1.3),(.35,-.3,1.55),56,.05)),(w-.20,((2.1,-3.1,1.55),(.75,-.3,2.0),54,-.06))],[('dad',{**khada(t),'air':1,'lean':.05,'head':(-.25,.10,0),'hL':dict(p=(-.17,.24,1.36+j),hand='flat',dir=(.4,.5,1),z='top'),'hR':dict(p=(.17,.24,1.36-j),hand='flat',dir=(-.4,.5,1),z='top'),'fL':dict(p=(-.16,.12,.16-j),pitch=.3),'fR':dict(p=(.16,.12,.16+j),pitch=.3)},face('normal',mouth='grit'),p,.0)],[s.cat.at((1.22,-.36,2.08),Rz(-.25+.1*S_(t*2)),.92),s.belt((-.02,-.62,z),.0,t*2)])
    def u2(s,t,T,W,H):
        w=wt('n18','kevin')-s.t0;k=.35*math.exp(-8*max(t-w,0))*C(t*20)*(t>w);im=s.pscene(t,W,H,[(0,((.85,-2.15,2.30),(1.20,-.36,2.38),42,.04)),(w-.12,((1.20,-1.75,2.40),(1.22,-.36,2.46),42,-.05))],[],[s.cat.at((1.22,-.36,2.08),Rz(.05*S_(t*2)),1.0+.10*k)]);return FX.pop(im,*s.px((1.22,-.6,2.48)),t-w,430) if t>w else im
    def u3(s,t,T,W,H):
        w=wt('n18','fourteenth')-s.t0;p=(.50,-.95,0.);im=s.pscene(t,W,H,[(0,((.05,-4.7,1.35),(.85,-.5,1.55),54,-.05)),(w-.45,((-.25,-1.45,1.30),(.0,-.40,1.32),34,.05))],[('dad',{**khada(t),'air':0,'head':(-.20,.06,0),'hL':dict(p=(-.30,.16,1.20),hand='open',dir=(-.6,.2,.8),z='top'),'hR':dict(p=(.235,.05,.74),hand='fist',dir=(-1,.2,-.2),pole=(1,-.3,.1))},face('thaka',eyes='half',mouth='flat',look=(.4,-.2)),p,PI)] if t<w-.45 else [],[s.cat.at((1.42,-.34,2.09),Rz(-.35),.95),s.ginti().at((s.PD[0],s.PD[1]-.17,1.05))]);return im
    def ginti(s):
        """tally marks cut into the trunk: many, many times"""
        if not hasattr(s,'_gn'):
            T=Thing();n=0
            for r in range(15):
                for g in range(3):
                    x0=-.125+g*.088;z=.80-r*.066;y=lambda x:-(.03-.9*x*x)
                    [T.tube([(x0+i*.017,y(x0+i*.017),z),(x0+i*.017,y(x0+i*.017),z+.045)],.0035,'#ffe9c0',4) for i in range(4)];T.tube([(x0-.008,y(x0),z+.006),(x0+.060,y(x0+.06),z+.040)],.0035,'#ffe9c0',4)
            s._gn=T
        return s._gn
    def u4(s,t,T,W,H):
        m=s.m('dad5');p=(.55,-1.35);h=PI-.05;q=own(p,h,.0,.42,.60);return s.pscene(t,W,H,[(0,((-.05,-4.1,1.15),(.52,-1.4,1.10),48,.04))],[('dad',{**khada(t),'head':(.0,-.12,.06*m),'hL':dict(p=(-.07,.60,.62),hand='flat',dir=(1,.1,.1),z='top'),'hR':dict(p=(.09,.60,.74),hand='flat',dir=(-1,.1,.1),z='top')},face('pyaar',eyes='dot',look=(0,.5),**talk(m,'smile')),p,h)],[s.cat.at(q,Rz(h-PI),.88)])
    # ---------------------------------------------------------------- caught
    def v1(s,t,T,W,H):
        x=-1.0+.36*t;h=PI*1.5-.45;return s.go(t,W,H,'sadak',NIGHT(expo=1.38),s.fut([(0,((.9,-3.6,1.0),(-.15,.0,.90),54,.05))]),[('leom',{**chal(t*.7,.5),'lean':.38,'head':(.0,-.12+.05*S_(t*4),.12),'hL':dict(p=(-.24,.22,.46)),'hR':dict(p=(.24,.22,.46))},face('thaka',bags=1,mouth='wavy'),(x+.35,3.1,.12),h),('maya',{**chal(t*.7+.5,.5),'lean':.34,'head':(.0,-.10+.05*S_(t*4+1),-.12),'hL':dict(p=(-.24,.22,.48)),'hR':dict(p=(.24,.22,.48))},face('thaka',bags=1,eyes='squeeze' if (t%1.1)>.7 else 'half',mouth='wavy'),(x-.60,3.25,.12),h)],[])
    LB2=((-.45,-3.62,-.52),(.45,-3.58,-.52))
    def leten(s,t,ql,fl,qm,fm):
        """both flat behind the bush: only heads and hands above it"""
        a,b=s.LB2;g=lambda q:{**khada(t),'hL':dict(p=(-.17,.26,.98),hand='flat',dir=(.3,.3,1),z='top'),'hR':dict(p=(.17,.26,.98),hand='flat',dir=(-.3,.3,1),z='top'),**q};return [('leom',g(ql),fl,a,0.),('maya',g(qm),fm,b,0.)]
    def v2(s,t,T,W,H):
        w=wt('n19','bush')-s.t0;u=float(back(min((t+.05)/.25,1)));return s.go(t,W,H,'sadak',NIGHT(expo=1.38),[(0,((.35,-.65,.62),(.0,-3.4,.62),50,-.05))],s.leten(t,{'head':(-.12,-.02,.12)},face('thaka',bags=1,mouth='wavy',look=(.1,-.1),blink=blink(t)),{'head':(.12,-.02,-.12)},face('thaka',bags=1,eyes='half',mouth='flat')),[s.jh.at((0,-3.12,-.10))])
    def v3(s,t,T,W,H):
        a=wt('n19','stops')-s.t0;x=-1.7+1.35*min(t,a);h=PI*1.5;p=(x+.35,.2);q=chal(t*1.05,.9) if t<a else khada(t);im=s.go(t,W,H,'sadak',NIGHT(expo=1.34),[(0,((.45,-7.1,1.35),(-.1,.2,1.15),56,.04)),(max(a+.40,1.2),((.55,-2.9,.80),(-.10,.2,1.20),54,-.06))],[('dad',s.tq(q),face('normal',look=(.3,0)) if t<a else face('normal',eyes='dot',look=(0,0),mouth='line'),p,h-(.0 if t<a else .25))]+[('leom',{**khada(t),'head':(0,.03,0)},face('normal'),(-.02,-4.6,-.35),0.),('maya',{**khada(t+1),'head':(0,.03,0)},face('normal'),(.86,-4.55,-.35),0.)][:2 if t<max(a+.40,1.2)-.02 else 0],[s.belt(p,h,t*(2 if t<a else 1)),s.jh.at((.42,-4.05,-.12)) if t<max(a+.40,1.2)+.1 else None],free=t<max(a+.40,1.2)-.02);return s.tl(im,p,h-.25,.7) if t>max(a+.40,1.2) else im
    def v4(s,t,T,W,H):
        p=(.0,.2);return s.go(t,W,H,'sadak',NIGHT(expo=1.38),[(0,((.45,-2.35,1.45),(.0,.3,1.38),46,.05))],[('dad',{**khada(t),'hR':dict(p=(.30,.36,.90),hand='hold',dir=(.05,1,-.12),over=torch)},face('normal'),p,-.12)],[s.belt(p,-.12,t*.5,sw=.03)])
    def v5(s,t,T,W,H):
        m=s.m('dad6');return s.go(t,W,H,'sadak',NIGHT(expo=1.40),[(0,((.25,2.9,1.25),(-.05,.2,1.38),46,-.04))],[('dad',{**khada(t),'head':(0,-.02,.03*m),'hR':dict(p=(.30,.36,.90),hand='hold',dir=(.05,1,-.12),z='top',over=torch)},face('khush',eyes='dot',look=(.0,0),**talk(m,'smirk')),(-.02,.2),-.05),*[(n,q,f,(P[0]+1.05,P[1],P[2]),hh) for n,q,f,P,hh in s.leten(t,{},face('hairan',eyes='wide',mouth='line'),{},face('hairan',eyes='wide',mouth='line'))]],[s.belt((-.02,.2),-.05,t),s.jh.at((1.05,-3.12,-.10))])
    def v6(s,t,T,W,H):
        a=wt('dad6','under')-s.t0-.12;b=wt('dad6','sofa')-s.t0+.62
        if t<a:return s.go(t,W,H,'sadak',NIGHT(expo=1.38),[(0,((.05,-1.15,.62),(.0,-3.4,.60),46,.05))],s.leten(t,{'head':(0,.02,0)},face('hairan',eyes='wide',mouth='o'),{'head':(.35*float(E3((t-.35)/.2)),.0,0)},face('hairan',eyes='wide',mouth='line',look=(-.6 if t>.4 else 0,0))),[s.jh.at((0,-3.12,-.10))])
        if t<b:
            v=t-a;im=s.go(v,W,H,'kamra_bade',GR(expo=1.45),[(0,((.12,-1.7,.20),(.36,.35,.17),32,.03))],[],[s.sofa.at((.45,.55,0),Rz(0),1.15),s.shoe.at((.38,.24,.0),Rz(.35),1.15)],free=True);return FX.pop(im,*s.px((.36,.0,.10)),v-.10,330)
        v=t-b;im=s.go(v,W,H,'sadak',NIGHT(expo=1.38),[(0,((-.25,-1.9,.70),(-.45,-3.4,.66),40,-.03))],s.leten(t,{'head':(0,-.06,.05)},face('sharm',eyes='dot',mouth='wavy',look=(0,0)),{'head':(.35,0,0)},face('bore',eyes='half',mouth='flat',look=(-.6,0))),[s.jh.at((0,-3.12,-.10))]);k=float(E3((t-(T-.25))/.24));return (im*(1-k)).astype(np.uint8) if k>0 else im
def news_blank(W=640,H=292):
    im=np.zeros((H,W,3),np.uint8);im[:]=(38,60,130)
    for i in range(12):cv2.line(im,(i*70-200,H),(i*70,0),(52,80,160),22,cv2.LINE_AA)
    cv2.circle(im,(W//2,H//2),int(H*.33),(111,216,255),6,cv2.LINE_AA);cv2.ellipse(im,(W//2,H//2),(int(H*.14),int(H*.33)),0,0,360,(111,216,255),5,cv2.LINE_AA);cv2.line(im,(W//2-int(H*.33),H//2),(W//2+int(H*.33),H//2),(111,216,255),5,cv2.LINE_AA);cv2.rectangle(im,(W//2-170,H//2-34),(W//2+170,H//2+34),(214,40,60),-1);likho_(im,'CITY NEWS',W/2,H/2,42);return im
def inaam(W=640,H=292):
    im=news_blank(W,H);im[:]=(38,60,130);[cv2.line(im,(i*70-200,H),(i*70,0),(52,80,160),22,cv2.LINE_AA) for i in range(12)];likho_(im,'REWARD',W/2-60,62,44,(255,255,255));likho_(im,'$100,000',W/2-70,165,76,(255,194,26),thick=10);return im
def eye_wide(W=640,H=292):
    im=np.zeros((H,W,3),np.uint8);im[:]=(24,34,66);e=eye_card(280,200);im[46:246,20:300]=e;likho_(im,'CRANE',440,118,64);likho_(im,'SECURITY',440,186,38,(111,216,255));return im
MUSIC=dict(raag='khamaj',sa=50,tempo=112,seed='watchman2',motif=[(0,.5),(4,.5),(2,.5),(4,.5),(7,1),(4,.5),(2,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.6,fade_out=.8)
def music(M):
    A=at;M.bed('rahasya',0,wt('n2','and')-.1,.40,.55);M.bed('udaas',wt('n2','and'),A('maya1')-.3,.35,.45,False);M.bed('masti',A('maya1'),A('n4')-.2,.45,.60);M.bed('rahasya',A('n4'),A('n7')-.2,.45,.75);M.bed('samjhao',A('n7'),A('n8')-.2,.30,.45)
    M.bed('udaas',A('n8'),A('news1')-.2,.30,.40,False);M.bed('rahasya',A('news1'),A('n10')-.2,.45,.70);M.bed('masti',A('n10'),A('n11')-.2,.45,.55);M.bed('rahasya',A('n11'),A('n13')-.2,.45,.80);M.bed('pyaar',A('n13'),A('n15')-.2,.40,.60);M.motif('musicbox',A('n13')+5,2,.6,55,A('n14')-.3,2)
    M.bed('masti',A('n15'),A('n17')-.2,.50,.70);M.bed('pyaar',A('n17'),A('n18')-.2,.40,.55);M.bed('masti',A('n18'),A('n19')-.2,.50,.65);M.bed('rahasya',A('n19'),A('dad6')-.4,.40,.60);M.bed('masti',wt('dad6','your'),END_-.1,.55,.70);M.hit(wt('news1','key')-.05,.4)
def sound(A_):
    a=at;w=wt;A_.amb('clock_tick-1',0,a('n2'),.12);A_.amb('crickets-1',w('n2','front'),a('n8')-.2,.045);A_('metalClick',a('n2')-.02,.25);A_('creak2',w('n2','floorboard')-.05,.35);A_('footstep_wood_001',w('n2','a')+.10,.35);A_('chain-1',w('n2','keys')-.10,.32);A_('doorClose_000',w('n2','door')+.02,.40)
    for i in range(3):A_('metalClick',w('n2','three')+.02+.36*i,.20)
    A_('cloth2',w('n2','climb')+.05,.22);A_('swish-medium',w('n2','out')+.05,.22);A_('impactSoft_medium_000',w('n2','you',3)+.98,.35);A_('leaves-1',a('maya1')-.08,.25)
    for q in('binoculars','notebook','sandwich'):A_('pop-1',w('n3',q)-.12,.20,0,{'binoculars':1.,'notebook':1.12,'sandwich':1.25}[q])
    A_('pencil-1',w('n3','notebook')+.05,.12);A_.amb('wind-1',a('n4'),a('maya3'),.06,0,80,1000);[A_(f'footstep_grass_00{i%4}',a('n4')+.2+.48*i,.16) for i in range(6)];[A_(f'footstep_concrete_00{i%4}',a('n5')+.1+.42*i,.17) for i in range(5)]
    A_('chain-2',w('n5','ring')-.10,.22);A_('metalClick',w('n5','key')-.05,.28,0,1.2);A_('unlock-1',w('n5','opens')-.05,.35);A_('creak1',w('n5','door')-.05,.25);A_('doorClose_001',w('n5','goes')+.72,.32);A_('doorOpen_000',w('n5','comes')-.05,.32);A_('plastic-1',w('n5','bag')-.15,.25)
    A_('whoosh-fast-soft',w('n6','then')+.05,.25)
    for q in('house','key','bag'):A_('swish-hard',w('n6',q)-.12,.24)
    A_('metalClick',w('n6','key')+.05,.25);A_('plastic-2',w('n6','bag')+.05,.22);A_('bookClose',w('n7','closes')+.75,.30);A_('rooster-1',w('n8','morning')-.05,.12);A_.amb('bird-1',w('n8','and'),a('news1')-.1,.05)
    A_('sting-tech-short',a('news1')-.10,.30);A_.amb('typing-1',a('news1'),a('n10')-.2,.03);A_('click1',w('news1','a')-.05,.25);A_('impact-deep-soft',w('news1','key')-.08,.35);A_('shimmer-short-sparkle',w('n9','teeth')-.05,.32);[A_('click2',w('n9','camera')-.35+.22*i,.16) for i in range(3)];A_('drink-1',w('n10','sip')+.05,.32);A_('porcelain-1',w('n10','coffee')+.25,.18)
    A_('impactWood_light_000',w('n11','catch')-.02,.22);A_('whoosh-slow-soft',w('n11','before'),.20);A_.amb('wind-2',a('n12'),w('n12','he')-.1,.06,0,90,1400);A_('creak3',w('n12','push')+.20,.38);A_('footstep_wood_002',w('n12','goes'),.22);A_('footstep_wood_000',w('n12','goes')+.45,.20);A_('heartbeat-1',w('n12',"it's"),.35)
    A_('click1',a('n13')-.10,.28);A_('cloth1',w('n13','lifts'),.20);A_('impactSoft_medium_001',w('n14','fixes')+.10,.22);A_('impactSoft_medium_000',w('n14','fixes')+.50,.20);A_('click2',w('n14','light')+.05,.35);A_('sprinkle-1',w('n14','feeds')+.15,.25);A_('bubbles-1',w('n14','goldfish')+.05,.16);A_('plastic-1',w('n14','picks')+.10,.25);A_('chain-1',w('n14','out')-.05,.12)
    A_('scratch_001',w('n15','the',2)-.12,.30);A_('pencil-2',w('n16','number')+.10,.28);A_('wrench-1',w('n16','fixes')+.05,.28);A_('wrench-2',w('n16','oven')+.10,.24);A_('hiss-1',w('n16',"that's",2)+.02,.30);A_.amb('ocean_wave-1',w('n16','two',2)-.1,a('n17')-.1,.10);A_('seagull-1',w('n16','fisherman')+.1,.12);A_('impactWood_medium_000',w('n16','boxes')-.05,.22);A_('squish-1',w('n16','fish')-.12,.42)
    A_('impactWood_light_001',a('n17')+.40,.30);A_('impactWood_light_002',a('n17')+.62,.30);A_('doorOpen_001',w('n17','opens')-.05,.28)
    for i in range(2):A_('chain-1',(w('n17','jingles'),w('n17','twice'))[i],.42);A_('metalClick',(w('n17','jingles'),w('n17','twice'))[i]+.05,.20)
    A_('shimmer-short-soft',w('n17','stops')+.25,.22);A_('leaves-2',w('n18','climbs'),.28);A_('twig_snap-1',w('n18','tree')+.10,.25);A_('cat-1',w('n18','kevin')-.55,.30);A_('scratch_002',w('n18','fourteenth')-.10,.22);A_('cat-2',a('dad5',1.55),.22,0,.9);A_.amb('crickets-2',a('n16'),END_,.035)
    [A_(f'footstep_concrete_00{i%4}',a('n19')+.2+.62*i,.12) for i in range(4)];A_('leaves-1',w('n19',"you're")-.05,.28);[A_(f'footstep_concrete_00{i%4}',w('n19','and',2)-.05+.24*i,.20) for i in range(3)];A_('sting-minimal-short',w('dad6','under')-.12,.22);A_('pop-2',w('dad6','under')+.02,.22)

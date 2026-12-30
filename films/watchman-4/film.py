import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(os.path.dirname(_D),'watchman_shared'))
from kit4 import *
import script
at,wt,_L=setup_lines(_D);LINES=script.lines(4);NAAM='watchman-4'
PLANTS={'old lock':('n3','n13'),'shoe':('n17',),'flash':('n4','n23')};NIYAM=dict(shot=(1.,2.9),lamba=6.2,raftar=(125,240),sfx_min=48,sfx_shuru=5)
SH=[('a1',0.),('a2',wt('n1','by',1,-.12)),('a3',at('crane1',-.10)),('a4',wt('crane1','no',1,-.12)),('a5',wt('crane1','your',1,-.12)),('b1',at('n2',-.12)),('b2',wt('n2','a',1,-.12)),('b3',at('n3',-.12)),('b4',at('novak1',-.08)),('b5',wt('novak1','i',2,-.10)),
 ('c1',at('n4',-.15)),('c2',wt('n4','and',1,-.12)),('c3',wt('n4','the',1,-.12)),('c4',wt('n4','two',1,-.12)),('c5',wt('n4','now',1,-.12)),('d1',at('n5',-.12)),('d2',wt('n5','the',1,-.12)),('d3',wt('n5','one',2,-.12)),('d4',wt('n5','and',1,-.12)),
 ('e1',at('n6',-.12)),('e2',wt('n6','every',3,-.12)),('e3',wt('n6','and',1,-.12)),('e4',at('n7',-.25)),('e5',at('n8',-.05)),('f1',at('n9',-.12)),('f2',wt('n9','under',1,-.12)),('f3',wt('n9',"it's",1,-.12)),('f4',wt('n9','and',3,-.10)),('g1',at('maya1',-.10)),
 ('h1',at('n10',-.12)),('h2',wt('n10','your',2,-.12)),('h3',wt('n10',"she's",1,-.12)),('h4',at('mom1',-.10)),('i1',at('n11',-.12)),('i2',wt('n11','the',1,-.12)),('i3',wt('n11','you',4,-.12)),('i4',wt('n11','inside',1,-.12)),('i5',at('chief1',-.10)),
 ('j1',at('n12',-.12)),('j2',at('dad1',-.10)),('k1',at('n13',-.12)),('k2',wt('n13','but',1,-.12)),('k3',wt('n13','you',1,-.12)),('k4',wt('n13','and',1,-.12)),('k5',wt('n13','three',1,-.12)),('k6',at('chief2',-.10)),
 ('l1',at('n14',-.12)),('l2',wt('n14','because',1,-.10)),('l3',wt('n14','you',1,-.12)),('l4',at('leo1',-.08)),('l5',wt('leo1','between',1,-.12)),('m1',at('n15',-.12)),('m2',wt('n15','then',1,-.12)),('m3',at('n16',-.12)),('m4',wt('n16','you',2,-.12)),('m5',wt('n16','and',1,-.10)),
 ('n1',at('n17',-.12)),('n2',wt('n17','you',2,-.12)),('n3',at('dad2',-.10)),('o1',at('n18',-.12)),('o2',wt('n18','the',2,-.10)),('o3',wt('n18','the',3,-.10)),('o4',wt('n18',"he's",1,.34)),('o5',wt('n18','but',1,-.12)),('o6',wt('n18','then',1,-.12)),
 ('p1',at('n19',-.12)),('p2',wt('n19','and',1,-.12)),('p3',wt('n19','your',1,-.12)),('p4',wt('n19','he',1,-.12)),('p5',wt('n19','he',2,-.12)),('p6',wt('n19','and',2,-.12)),('q1',at('dad3',-.10)),('q2',at('n20',-.12)),('q3',wt('n20','he',1,-.12)),('q4',wt('n20','and',1,-.12)),
 ('r1',at('n21',-.12)),('r2',wt('n21','and',1,-.12)),('r3',at('leo2',-.10)),('s1',at('n22',-.12)),('s2',wt('n22','at',1,-.12)),('s3',wt('n22','the',3,-.12)),('s4',wt('n22','and',2,-.12)),('t1',at('n23',-.12)),('t2',wt('n23','one',1,-.15)),('t3',at('n24',-.10)),('u1',at('n25',-.12)),('u2',wt('n25','just',1,-.12))]
END_=round(_L['n25'][1]+.90,2)
CHESS=lambda c_,col:(np.abs(c_[:,0])<1.7)&(c_[:,1]>-.3)&(c_[:,1]<1.5)&(c_[:,2]>.03)&(c_[:,2]<1.2)
BENCH=lambda c_,col:(np.asarray(col)[:,1]<np.asarray(col)[:,0]*1.12)&(c_[:,0]>-7.35)&(c_[:,0]<-4.6)&(c_[:,1]>2.0)&(c_[:,1]<3.98)&(c_[:,2]>.09)&(c_[:,2]<1.15)
RAIL=lambda c_,col:(c_[:,1]<.06)&(np.asarray(col)[:,:3].max(1)<.42)
BAG=lambda c_,col:(c_[:,1]<-1.5)&(c_[:,2]>.05)
N14=lambda **k:NIGHT(**{'expo':1.40,**k})
DIN='ghar_din'
class Kahani(Base4):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    GH=(-4.35,4.90,.12);PS=(7.72,4.84,.12);HV=(0,4.50,.24);MD=(-7.13,4.02);TVP=(-1.42,.16,.65);TVA=.80
    def barf(s,t,x=0.,y=0.,n=120,z=5.):
        """falling snow around (x,y), never right in front of the camera"""
        r_=np.random.default_rng(1);L=[]
        for i in range(int(n*1.5)):a,b,p=r_.uniform(x-5.5,x+5.5),r_.uniform(y+.2,y+5.2),r_.uniform(0,z);L.append(((a+.25*S_(t*1.5+i),b,(p-1.1*t)%z),(.032,)*3,(0,0,.1*i)))
        return tukde(L,('#ffffff','#eaf2ff'))
    def tvpic(s,im,tex):
        f=lambda x,z:np.array([s.TVP[0]+x*math.cos(s.TVA)+.105*math.sin(s.TVA),s.TVP[1]+x*math.sin(s.TVA)-.105*math.cos(s.TVA),s.TVP[2]+z]);return chipka(s,im,tex,[f(-.40,.58),f(.40,.58),f(.40,.10),f(-.40,.10)],1.04)
    def scr(s,im,tex):return chipka(s,im,tex,[(-1.7,2.85,2.73),(1.7,2.85,2.73),(1.7,2.85,1.18),(-1.7,2.85,1.18)],1.02)
    # ---------------------------------------------------------------- CraneLock
    def crtex(s,i=0):
        """Mister Crane on television"""
        def f():
            s._under=lambda q:s.scr(q,s.tasveer('ccard',crane_card));im=s.scene('studio',((.1,-1.9,1.35),(.35,1.5,1.45),44,0.),DIN,[('crane',{**khada(0),'hR':dict(p=(.40,.14,1.12),hand='open',dir=(.6,-.1,.8),z='top')},face('ghamand',eyes='half',mouth='grin'),(.80,1.25),PI)],props=[],W=960,H=540);im=s._under(im) if s._under is not None else im;s._under=None;return news_bar(im,'LIVE','CRANELOCK IS HERE')
        return s.tasveer('crtex',f)
    def a1(s,t,T,W,H):
        w=wt('n1',"doesn't")-s.t0;k=float(E3((t-w)/.35));p=(.05,1.25);return s.go(t,W,H,'studio',DIN,[(0,((-.95,-1.9,1.15),(.05,1.3,1.30),50,.05))],[('crane',{**khada(t),'head':(-.15+.15*k,.03,0),'hL':dict(p=(lerp(-.27,-.12,k),lerp(.04,.25,k),lerp(.66,1.06,k)),hand='hold',dir=(.3,.1,.9),z='top'),'hR':dict(p=(lerp(.27,.12,k),lerp(.04,.25,k),lerp(.66,1.06,k)),hand='hold',dir=(-.3,.1,.9),z='top')},face('ghamand',eyes='half',mouth='smirk'),p,PI)],under=lambda q:s.scr(q,s.tasveer('ccard',crane_card)))
    def a2(s,t,T,W,H):
        tx=s.crtex();a=(0.,.40,.80);k=sum(min(max((t-q)/.20,0),1) for q in a);I=[]
        im=s.scene('ghar',((-.75,-1.75,1.2),(-1.40,.12,1.0),44,0.),DIN,[],props=[s.kapra.at(),s.tv.at(s.TVP,Rz(s.TVA))],W=W,H=H,hide=MEZ);I.append(s.tvpic(im,tx))
        if t>=a[1]:
            V0=(0,1.55,1.02);sc=2.1;f=lambda x,z:np.array([V0[0]+x*sc,V0[1]-.108*sc,V0[2]+z*sc]);im=s.scene('bazaar',((.2,-2.9,1.6),(.0,1.5,1.62),46,0.),'subah',[(n,{**khada(t+i)},face('normal'),(x,-.45),0.) for i,(n,x) in enumerate((('fisher',-.95),('teacher',1.0)))],props=[s.dabba2().at((0,1.6,.40)),s.dabba2().at((.05,1.62,-.20),Rz(.03),1.05),s.tv.at(V0,Rz(0),sc)],W=W,H=H);I.append(chipka(s,im,tx,[f(-.40,.58),f(.40,.58),f(.40,.10),f(-.40,.10)],1.04))
        if t>=a[2]:im=s.scene('kontrol',((.95,-2.2,2.0),(.95,2.8,2.02),46,0.),look('ghar_raat',expo=1.35),[],props=[],W=W,H=H);I.append(s.deewar(im,[tx]))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def dabba2(s):
        if not hasattr(s,'_d2'):T=Thing();T.box(0,0,0,1.7,.60,.62,'#c98a4a','wood',.02);[T.box(0,-.305,.08+.18*i,1.72,.02,.12,'#b0743a','wood',.008) for i in range(3)];s._d2=T
        return s._d2
    def deewar(s,im,L,o=0):
        n=0
        for z in(3.09,2.02,.95):
            for x in(-2.85,-.95,.95,2.85):im=chipka(s,im,L[(n*3+o)%len(L)],[(x-.86,2.85,z+.475),(x+.86,2.85,z+.475),(x+.86,2.85,z-.475),(x-.86,2.85,z-.475)],1.05);n+=1
        return im
    def a3(s,t,T,W,H):
        m=s.m('crane1');w=wt('crane1','cranelock')-s.t0;p=(.95,1.25);q=own(p,PI,-.30,.42,1.18);k=float(back(min(max((t-w+.15)/.22,0),1)));im=s.go(t,W,H,'studio',DIN,[(0,((.30,-1.35,1.30),(.55,1.3,1.42),50,.04)),(w-.12,((-.15,-2.0,1.35),(.25,1.6,1.62),54,-.04))],[('crane',{**khada(t),'head':(.10,.02,.05*m),'hL':dict(p=(-.32,.36,1.02),hand='hold',dir=(.1,.3,1),z='top') if t>w-.15 else dict(p=(-.30,.24,1.0+.05*m),hand='open',dir=(-.4,.4,.8),z='top')},face('ghamand',eyes='half',**talk(m,'smirk')),p,PI)],[s.tb.at(q,Rz(-.1),1.35*k)] if t>w-.12 else [],under=lambda q:s.scr(q,s.tasveer('ccard',crane_card) if t>w-.1 else s.tasveer('khaali',khaali)));return FX.sparkle(s.chamak(im,q+[0,-.1,.07],r=260,k=.8),*s.px(q+[.1,-.1,.22]),200*math.exp(-1.6*(t-w))+1,1.,t*2) if t>w else im
    def a4(s,t,T,W,H):
        m=s.m('crane1');a=[0.,wt('crane1','no',2)-s.t0-.05,wt('crane1','no',3)-s.t0-.05];i=max(j for j,x in enumerate(a) if t>=x);p=(-.45,1.25);v=t-a[i];cr=lambda im:im
        def u(q):
            q=s.scr(q,s.tasveer('khaali',khaali));A=[(-1.05+.95*j,2.84,1.98) for j in range(3)]
            for j in range(i+1):q=s.manaa(q,j,A[j],1+.5*math.exp(-14*(t-a[j])))
            return q
        return s.go(t,W,H,'studio',DIN,[(0,((.45,-2.2,1.45),(.20,2.0,1.72),56,.05))],[('crane',{**khada(t),'head':(-.2,.02,.05*m),'hL':dict(p=(-.38,.18,1.10+.03*m),hand='open',dir=(-.6,-.1,.8),z='top')},face('ghamand',eyes='half',**talk(m,'smirk')),(-1.25,1.25),PI)],under=u)
    def manaa(s,im,j,P,k):
        """a crossed-out picture on the big screen: key, stranger, fear"""
        h=300;c_=np.zeros((h,h,3),np.uint8);c_[:]=(38,60,130)
        if j==0:cv2.circle(c_,(95,150),44,(255,207,58),20,cv2.LINE_AA);cv2.line(c_,(140,150),(240,150),(255,207,58),20);cv2.line(c_,(225,150),(225,190),(255,207,58),16);cv2.line(c_,(190,150),(190,180),(255,207,58),16)
        elif j==1:cv2.circle(c_,(150,120),52,(20,14,40),-1,cv2.LINE_AA);cv2.ellipse(c_,(150,95),(88,16),0,0,360,(20,14,40),-1,cv2.LINE_AA);cv2.rectangle(c_,(108,45),(192,95),(20,14,40),-1);cv2.ellipse(c_,(150,260),(92,82),0,180,360,(20,14,40),-1,cv2.LINE_AA)
        else:cv2.ellipse(c_,(150,150),(70,84),0,0,360,(250,250,255),-1,cv2.LINE_AA);[cv2.circle(c_,(x,130),14,(52,42,96),-1,cv2.LINE_AA) for x in(122,178)];cv2.ellipse(c_,(150,188),(16,24),0,0,360,(52,42,96),-1,cv2.LINE_AA)
        cv2.circle(c_,(150,150),132,(230,43,58),18,cv2.LINE_AA);cv2.line(c_,(58,58),(242,242),(230,43,58),18,cv2.LINE_AA);r=.40*k;x,y,z=P;return chipka(s,im,c_,[(x-r,y,z+r),(x+r,y,z+r),(x+r,y,z-r),(x-r,y,z-r)],1.02)
    def a5(s,t,T,W,H):
        w=wt('crane1','knows')-s.t0;b=wt('crane1','face')-s.t0;x,y=s.HD;p=(x-.30,2.85);k=min(max((t-w+.1)/.7,0),1);im=s.go(t,W,H,'padosi','subah',[(0,((x-2.05,2.15,1.35),(x-.40,3.35,1.18),50,-.05))],[('teacher',{**khada(t),'head':(-.05,.02,0)},face('hairan' if t<b else 'khush',eyes='dot',mouth='line' if t<b else 'smile'),p,.10)],s.gate(s.HD,.35*float(E3((t-b)/.3)),'#c8643c')+[s.tb.at((x+.48-.84*math.cos(.35*float(E3((t-b)/.3))),y-.10+.84*math.sin(.35*float(E3((t-b)/.3))),1.0),Rz(-.35*float(E3((t-b)/.3))),1.25)]);im=s.chamak(im,s.lp((x,y))+[0,.29*float(E3((t-b)/.3)),0],r=260,k=.9 if t<b else 0);a=s.px(s.lp((x,y)));q=s.px((p[0]-.10,p[1]+.25,1.28));z=q[1]-130+260*k;return roshni(im,a,(q[0],z),14,120,.9,(.25,.75,1.)) if 0<k<1 else im
    # ---------------------------------------------------------------- on every door
    def b1(s,t,T,W,H):
        a=[0.,wt('n2',"there's")-s.t0-.05,wt('n2','every')-s.t0-.08];i=max(j for j,x in enumerate(a) if t>=x);v=t-a[i];L='shaam'
        if i==0:im=s.go(v,W,H,'bandar',L,[(0,((2.2,-1.6,1.45),(-.05,2.3,1.30),56,.05))],[('sales',{**khada(t),'head':(0,.03,0),'hR':dict(p=(.20,.42,1.0),hand='fist',dir=(0,1,.2),z='top',over=cheez('danda')) if False else dict(p=(.20,.42,1.0),hand='fist',dir=(0,1,.2),z='top')},face('khush',eyes='happy'),(-.95,1.55),-.35)],s.gate(s.HT,0,'#e0a54a')+[s.lock(s.HT,k=1.25),s.jhonpri()]);return s.chamak(im,s.lp(s.HT))
        if i==1:x,y=s.HD;im=s.go(v,W,H,'padosi',L,[(0,((x+1.6,.2,1.4),(x-.1,3.9,1.2),52,-.05))],[],s.gate(s.HD,0,'#c8643c')+[s.lock(s.HD,k=1.25)]);return s.chamak(im,s.lp(s.HD))
        im=s.go(v,W,H,'haveli',L,[(0,((1.9,.2,1.7),(-.1,4.3,1.45),52,.05))],[],s.gate(s.HV,0,'#3b4366')+[s.lock(s.HV,k=1.25)]);return s.chamak(im,s.lp(s.HV))
    def b2(s,t,T,W,H):
        x,y=s.MD;w=wt('n2','keyhole')-s.t0;q=s.lp((x,y));im=s.go(t,W,H,'padosi',look('shaam',expo=.80),[(0,((x-.15,2.35,1.25),(x-.33,4.0,1.08),46,.04)),(w-.30,((x-.75,3.05,1.10),(x-.36,4.0,1.03),40,-.05))],[],s.gate(s.MD,0,'#3f8fae')+[s.lock((x,y),k=1.2)],hide=BENCH,free=True);return s.chamak(im,q,r=420,k=.75+.1*S_(t*3))
    DR='#5f8f6a'
    def rdoor(s,o):
        if s.DR not in s.gates:s.gates[s.DR]=gate_door(s.DR)
        return s.gates[s.DR][1].at((.52,1.24,.0),Rz(-o))
    def b3(s,t,T,W,H):
        w=wt('n3','refuses')-s.t0;k=float(E3((t-w+.10)/.18));N=(-.05,.62);V_=(1.05,-.05);S=.10*S_(t*14)*k*(t<w+.9);return s.go(t,W,H,'rahdari',GR(expo=1.45),[(0,((-1.25,-2.4,1.25),(.35,.7,1.10),54,.05))],[('novak',{**haath_baandh(t),'head':(-.30+S,-.02,0)},face('gussa',eyes='half',look=(.5,0),mouth='flat'),N,PI+.35),('sales',{**khada(t+1),'lean':.10*(1-k),'head':(.05,.02,0),'hL':dict(p=(-.22,.44,.84),hand='hold',dir=(.2,.4,1),z='top'),'hR':dict(p=(.32,.22,.98),hand='open',dir=(.4,.3,.8),z='top')},face('khush',eyes='happy',mouth='grin') if t<w else face('sharm',eyes='dot',mouth='wavy',look=(-.4,0)),V_,PI/2-.25)],[s.tb.at(own(V_,PI/2-.25,-.22,.52,.98),Rz(-.35),1.15),s.pt.at((-.30,1.16,1.0))])
    def b4(s,t,T,W,H):
        m=s.m('novak1');p=(-.05,.62);return s.go(t,W,H,'rahdari',GR(expo=1.45),[(0,((.25,-1.15,1.20),(-.03,.7,1.18),46,-.04))],[('novak',{**haath_baandh(t),'head':(.0,-.02,.05*m)},face('gussa',eyes='half',look=(.1,0),**talk(m,'flat')),p,PI)],[])
    def b5(s,t,T,W,H):
        m=s.m('novak1');w=wt('novak1','toaster')-s.t0;u=float(back(min(max((t-w-.05)/.14,0),1)));c0=(.62,2.20,.70);p=(-.10,1.55);im=s.go(t,W,H,'novak_ghar',GR(expo=1.48),[(0,((.55,-.75,1.25),(.18,1.8,1.05),50,.05)),(w-.12,((.95,.55,1.12),(.38,2.0,.98),46,-.05))],[('novak',{**khada(t),'lean':-.12*(t>w),'head':(-.35,-.10+.05*(t>w),.05*m)},face('gussa',eyes='half',look=(.5,.4),**talk(m,'flat')) if t<w+.05 else face('hairan',eyes='wide',look=(.5,.3),**talk(m,'o')),p,PI*1.5-.85)],[toaster(u*.5).at(c0,Rz(-.1),1.2)]);return FX.pop(im,*s.px((c0[0],c0[1],1.22)),t-w-.05,380) if t>w else im
    # ---------------------------------------------------------------- Thursday night, snow
    def zam(s,x0,x1,y0,y1,z=.0,seed=3):
        """soft snow drifts"""
        k=f'_z{x0}{y0}'
        if not hasattr(s,k):
            T=Thing();r=np.random.default_rng(seed)
            for i in range(26):x,y=r.uniform(x0,x1),r.uniform(y0,y1);T.ball(x,y,-.02,r.uniform(.4,.9),'#eef4ff',sub=3,sq=(1.3,.8,.12),rough=.03)
            setattr(s,k,T)
        return getattr(s,k).at((0,0,z))
    def c1(s,t,T,W,H):
        w=wt('n4',"it's",2)-s.t0;x,y,z=s.WIN;return s.go(t,W,H,'sadak',N14(expo=1.32),[(0,((-3.4,-5.4,1.6),(-.4,4.2,2.2),62,.04)),(w-.10,((-1.3,-1.4,2.0),(.6,4.9,3.5),58,-.05))],[],[s.barf(t,0,1.5,170),s.zam(-6,6,2.9,4.4,.14),s.zam(-7,7,-2.2,2.2,.0,5)],free=True)
    def letaa(s,t,W,H,L,keys,q,f,ex=(),**k):return s.go(t,W,H,'kamra',L,keys,[('leo',{**zameen(t),**q},f,(-2.10,1.80,.17),PI-.12)],[s.quilt(),*ex],**k)
    def c2(s,t,T,W,H):
        w=wt('n4','ten')-s.t0;tx=s.tasveer('das',das_card);u=lambda q:chipka(s,q,tx,[(-2.56,2.48,1.92),(-1.70,2.48,1.92),(-1.70,2.48,1.28),(-2.56,2.48,1.28)],.62);return s.letaa(t,W,H,GR(expo=1.05),[(0,((-1.25,-.65,1.55),(-2.10,1.9,1.22),54,-.05)),(wt('n4',"you're")-s.t0-.12,((-1.55,-.20,1.60),(-2.06,1.62,.78),46,.04))],{'head':(0,.03,.04)},face('dukhi',eyes='dot',look=(.4*S_(t*1.2),-.3),mouth='line'),[s.ghari(1,20)],under=u)
    def c3(s,t,T,W,H):
        w=wt('n4','no')-s.t0
        if t<w-.05:return s.go(t,W,H,'kamra',ANDHG(expo=1.45),[(0,((-.75,-.35,1.25),(.25,2.6,1.62),50,.05))],[],[s.barf(t,.3,2.75,150,4.)])
        return s.letaa(t-w,W,H,GR(expo=1.05),[(0,((-1.20,.25,1.25),(-2.02,1.7,.82),42,-.04))],{'head':(-.45,.06,.05)},face('dukhi',eyes='dot',look=(.6,-.4),mouth='wavy'),[])
    def c4(s,t,T,W,H):
        w=wt('n4','stay')-s.t0;A=(.1,1.35);B_=(1.05,1.55);d=1.6*float(E3((t-w)/1.5));q=chal(t*1.1,.8) if w<t<w+1.5 else khada(t);return s.go(t,W,H,'sadak',look('subah',mul=(1.02,.94,.86),expo=.98),[(0,((-1.5,-2.2,1.15),(.45,1.6,1.05),54,.04)),(w-.12,((-2.7,-1.6,1.15),(.35,1.7,1.0),52,-.03))],[('leob',{**(khada(t) if t<w else chal(t*1.0,.7)),'head':(-.30 if t<w else 0,0,0),'hR':dict(p=(.32,.26,1.0),hand='open',dir=(.4,.6,.5),z='top') if t<w else dict(p=(.22,.05,.70))},face('sharm',eyes='dot',look=(.4,0) if t<w else (-.3,.3),mouth='line'),(A[0]-(0 if t<w else .55*min(t-w,1.6)),A[1]),PI+.2 if t<w else PI/2+.35),('dad',{**khada(t+1),'head':(.30,-.08,0),**({} if t<w+.4 else {'hL':dict(p=(-.40,.10,1.18+.03*S_(t*7)),hand='open',dir=(-.1+.2*S_(t*7),0,1),z='top')})},face('khush',eyes='dot',look=(-.4,.2),mouth='smile',brow=(.05,-.25)),B_,PI)],[s.belt(B_,PI,t)])
    def c5(s,t,T,W,H):
        w=wt('n4','that')-s.t0
        if t<w-.10:return s.letaa(t,W,H,GR(expo=1.08),[(0,((-1.75,-.05,1.45),(-2.08,1.68,.80),42,.05))],{'head':(.05,.02,0),'hL':dict(p=(-.14,.34,.44),hand='fist',dir=(.3,.3,.6),z='top'),'hR':dict(p=(.14,.34,.44),hand='fist',dir=(-.3,.3,.6),z='top')},face('dukhi',eyes='cry',mouth='wavy'))
        v=t-w+.10;u=float(E3(v/.8));im=s.go(v,W,H,'sadak',N14(expo=1.18,mul=(.75,.66,.80)),[(0,((.25,-1.15,1.25),(.0,2.4,1.24),46,.04))],[('dad',{**khada(t),'head':(0,-.03,.04)},face('khush',eyes='happy',mouth='smile'),(0,2.4),PI)],[s.belt((0,2.4),PI,t),s.barf(t,0,1.,90)]);x,y=s.px((0,2.4,1.1));return G(im,x,y,950,(1.,.80,.50),.30)
    # ---------------------------------------------------------------- the city goes black
    def d1(s,t,T,W,H):return s.go(t,W,H,'kamra',GR(expo=1.0),[(0,((-.60,.85,.86),(-1.10,1.98,.69),42,.06))],[],[s.ghari(1,45)])
    def d2(s,t,T,W,H):
        im=s.go(t,W,H,'sadak',N14(expo=1.18),[(0,((1.6,-5.2,1.3),(-1.4,4.0,2.0),62,-.06+.02*S_(t*7)))],[],[s.zam(-6,6,2.9,4.4,.14),s.zam(-7,7,-2.2,2.2,.0,5),s.barf(t*3.2,0,.5,150)],shake_=.03);r=np.random.default_rng(3)
        for i in range(3):im=FX.streaks(im,1100-300*i,250+260*i,-1,.12,12,int(t*15)+i*7,(320,900),420,a=.30,w=4)
        return im
    def d3(s,t,T,W,H):
        a=wt('n5','flicker')-s.t0;k=S_(t*31)*S_(t*13+1.)>.05 and t>a-.35 or (a+.55<t<a+.70)
        return s.go(t,W,H,'sadak',ANDH(expo=1.45) if k else N14(expo=1.35),[(0,((-1.2,-2.2,1.3),(.2,4.6,2.6),62,.05))],[],[s.barf(t*2.4,0,1.5,130),s.zam(-6,6,2.9,4.4,.14)],free=True)
    def d4(s,t,T,W,H):
        a=wt('n5','whole')-s.t0;b=wt('n5','black')-s.t0-.05
        if t<a-.12:return s.go(t,W,H,'kamra',GR(expo=.96),[(0,((-.95,.95,.80),(-1.12,1.98,.69),38,-.05))],[],[s.ghari(1,55)])
        v=t-a+.12;im=s.go(v,W,H,'minar_top',ANDH(expo=1.30) if t>b else NIGHT(expo=1.55),[(0,((-8,-21,24),(1.,12,8.),64,.03))],[],[barish_up(t*2,170,-5,-12,12,14)],free=True);return im
    # ---------------------------------------------------------------- locked in
    def e1(s,t,T,W,H):
        w=wt('n6','every',2)-s.t0;return s.go(t,W,H,'bazaar' if t<w-.10 else 'sadak',ANDH(expo=1.55),[(0,((-3.6,-4.4,1.5),(1.2,1.6,1.7),64,.05))] if t<w-.10 else [(0,((-1.0,-.9,2.1),(1.5,5.0,3.4),60,-.05))],[],[s.barf(t*1.6,0,.5,140)],free=True)
    def e2(s,t,T,W,H):
        w=.42;L=ANDH(expo=1.65);return s.go(t,W,H,'haveli',L,[(0,((-3.0,2.35,2.35),(-2.25,4.4,2.88),46,-.05))],[],s.gate(s.HV,0,'#3b4366')+s.kam((-2.25,4.44,3.02),.5*(1-float(E3((t-w)/.35))),-.40-.55*float(E3((t-w)/.35)),t<w,k=1.9),free=True)
    def e3(s,t,T,W,H):
        w=wt('n6','turns')-s.t0;r=wt('n6','red')-s.t0-.10;red=t>r;x,y=s.HD;a=(x,y);im=s.go(t,W,H,'padosi',ANDH(expo=1.60),[(0,((x-2.2,-.6,1.5),(x-.1,3.9,1.25),56,.05)),(wt('n6','nice')-s.t0-.10,((x-.60,2.35,1.18),(x-.34,4.0,1.04),42,-.04))],[],s.gate(a,0,'#c8643c')+[s.lock(a,red=red,k=1.25),s.barf(t,x,1.5,60)],free=True);return s.chamak(im,s.lp(a),red,r=520 if t>wt('n6','nice')-s.t0 else 260,k=1.05 if red else .85)
    def e4(s,t,T,W,H):
        w=.25;x,y=s.MD;b=float(out((t-w+.02)/.07));im=s.go(t,W,H,'padosi',ANDH(expo=1.65),[(0,((x-.02,3.15,1.08),(x-.34,4.0,1.03),46,.04))],[],s.gate(s.MD,0,'#3f8fae')+[s.lock((x,y),red=True,k=1.25),s.kunda().at((x-.36-.16*b,y-.10,.70))],hide=BENCH,free=True,shake_=.03*math.exp(-14*max(t-w,0))*(t>w));im=s.chamak(im,s.lp((x,y)),True,r=560,k=1.1);return FX.pop(im,*s.px((x-.50,y-.14,.73)),t-w,360) if t>w else im
    def kunda(s):
        """steel bolt that slides shut"""
        if not hasattr(s,'_ku'):T=Thing();T.box(0,0,0,.26,.05,.07,'#cfd6e2',bevel=.015);T.ball(.06,-.04,.035,.024,'#8a8fa8',sub=2);s._ku=T
        return s._ku
    def andar(s,t,W,H,n,q,f,e,l,place='rahdari',ex=()):
        """someone locked in behind his own door"""
        D=(0,1.10);im=s.scene(place,(e,l,50,.03),ANDHG(expo=1.75),[(n,q,f,(-.05,.52),.0 if False else PI+.35)],props=s.gate(D,0,'#c8643c' if n!='fisher' else '#3f8fae')+[s.lock(D,red=True,k=1.2)]+list(ex),W=W,H=H);return s.chamak(im,s.lp(D),True,r=300,k=.9)
    def e5(s,t,T,W,H):
        a=(0.,.34,.68);k=sum(min(max((t-q)/.18,0),1) for q in a);j=.05*S_(t*22);I=[]
        q=lambda i:{**khada(t+i),'head':(-.55,-.02,.05*S_(t*9+i)),'lean':-.06+.05*S_(t*11+i),'hR':dict(world=(-.40,.92,.92),hand='fist',dir=(-.3,.6,.1),z='top'),'hL':dict(p=(-.34,.18,1.15+.10*abs(S_(t*13+i))),hand='fist',dir=(-.1,.3,1),z='top')}
        for i,(n,F,ex) in enumerate((('mum2',face('dara',eyes='wide',mouth='wavy'),{'baal':khare_baal(s.now)}),('fisher',face('gussa',eyes='dot',mouth='grit'),{}),('bell',face('dara',eyes='dot',mouth='o'),{}))):
            if t>=a[i]:I.append(s.andar(t,W,H,n,{**q(i),**ex},F,(.55,-1.75,1.25),(-.10,.7,1.08)))
        return split3(I+[None]*(3-len(I)),W,H,k)
    # ---------------------------------------------------------------- the water
    def f1(s,t,T,W,H):
        w=wt('n9','hear')-s.t0;return s.go(t,W,H,'kamra',ANDHG(expo=1.8),[(0,((-1.15,-.55,1.45),(-2.02,1.6,.95),46,.05))],[('leo',{**zameen(t),'head':(-.35,.02,.10*(t>w)),'hL':dict(p=(-.38,.10,.86),hand='open',dir=(.1,.1,1),z='top') if t>w else dict(p=(-.24,.28,.40),hand='flat',dir=(.2,1,0),z='top')},face('hairan',eyes='wide',look=(.5,0),mouth='line' if t>w else 'o'),(-2.10,1.80,.50),PI-.25)],[s.quilt(dy=-.30,dz=-.03)])
    def f2(s,t,T,W,H):
        w=wt('n9','burst')-s.t0;k=float(out((t-w+.03)/.18));j=.03*(1-min(abs(t-w)/.9,1));return s.go(t,W,H,'surang',GR(expo=1.40),[(0,((-3.4,-2.6,1.3),(-.4,.9,1.25),60,.06)),(w-.42,((-.9,-3.0,1.35),(.05,.6,1.10),58,-.04))],[],[s.daraar(min(max((t-w+.9)/.9,0),1))]+([phuwara(t,(0,.26,1.25),k),s.pani2().at(t,.04+.10*k,.02)] if t>w-.03 else []),free=True,shake_=j+.10*math.exp(-6*max(t-w,0))*(t>w))
    def pani2(s):
        if not hasattr(s,'_p2'):s._p2=Pani(-7,7,-3.2,1.8,30,14)
        return s._p2
    def daraar(s,k):
        """crack growing in the pipe"""
        T=Thing();P=[(0,.27,1.25),(.10,.29,1.36),(.05,.33,1.50),(.17,.40,1.62)];Q=[(0,.27,1.25),(-.12,.28,1.18),(-.08,.31,1.05),(-.22,.36,.94)];n=max(2,int(1+3*k+.5));[T.tube([(x,y-.012,z) for x,y,z in L[:n]],.018,'#122b26',6) for L in(P,Q)];return T.at()
    def f3(s,t,T,W,H):
        w=wt('n9','black')-s.t0;x=-2.2+3.4*t;im=s.go(t,W,H,'sadak',ANDH(expo=1.60),[(0,((-3.2,-4.6,1.35),(.8,1.6,.55),64,.06)),(w-.10,((1.5,-3.2,.55),(-1.2,1.4,.20),56,-.05))],[],[s.panif(t,x,.10),s.barf(t*1.6,0,.0,130),s.zam(-6,6,2.9,4.4,.14)],free=True);return im
    def panif(s,t,x,z):
        """first wave: the road fills from the left up to x"""
        n=max(4,int((min(x,14)+14)*1.6));P=Pani(-14,min(x,14.),-2.62,2.62,n,14);return P.at(t,z,.05,3.2)
    def f4(s,t,T,W,H):
        z=lerp(.10,.42,min(t/1.0,1));return s.go(t,W,H,'sadak',ANDH(expo=1.65),[(0,((-3.2,1.05,.75),(-4.25,4.3,.42),46,.04))],[],s.gate(s.GH,0,'#8a4a3c',False)+[s.pani.at(t,z,.03,2.2),s.barf(t*1.4,-4,2.,60)],free=True)
    def g1(s,t,T,W,H):
        m=s.m('maya1');w=wt('maya1','my')-s.t0;p=(-.35,1.0,0.);q={**khada(t),'head':(.05,.16,.06*m),'hL':dict(p=(-.34,.20,1.10),hand='open',dir=(-.3,.1,1),z='top'),'hR':dict(p=(.34,.20,1.10),hand='open',dir=(.3,.1,1),z='top')} if t<w else {**khada(t),'head':(-.05,.12,.07*m),'hL':dict(p=(-.27,.03,.66)),'hR':dict(p=(.42,.0,1.14),hand='point',dir=(.5,-.7,.5),z='top')};return s.go(t,W,H,'sadak',ANDH(expo=1.72),[(0,((-1.3,-1.9,2.4),(-.32,1.1,1.0),50,-.05)),(w-.08,((.35,-.85,1.15),(-.30,1.0,1.12),44,.05))],[('maya',q,face('dara',eyes='wide',look=(.0,-.4),**(dict(mouth='shout',k=m) if m>.10 else dict(mouth='wavy'))),p,PI)],[s.pani.at(t,.12,.03,2.6),s.barf(t*1.5,0,.0,110)])
    # ---------------------------------------------------------------- the old lock at home
    def ghk(s):return np.array([s.GH[0]-.36,s.GH[1]-.08,s.GH[2]+1.0])
    def h1(s,t,T,W,H):
        w=wt('n10','old')-s.t0;q=s.ghk();im=s.go(t,W,H,'sadak',ANDH(expo=1.75),[(0,((-3.1,1.2,1.45),(-4.30,4.7,1.25),52,.05)),(w-.30,((-4.35,3.55,1.22),(q[0]+.04,q[1],1.12),40,-.04))],[],s.gate(s.GH,0,'#8a4a3c',False)+[s.pt.at(q,k=1.25),s.pani.at(t,.14,.02,2.),s.barf(t,-4,2.4,50)],free=True);x,y=s.px(q);return FX.sparkle(G(im,x,y,380,(1.,.80,.40),.45),x+40,y-60,120,1.,t*2) if t>w else im
    def h2(s,t,T,W,H):
        w=wt('n10','never')-s.t0;M_=(-4.55,3.80,.12);V_=(-3.35,3.45,.12);k=float(E3((t-w)/.2));S=.30*S_(t*13)*math.exp(-1.2*max(t-w,0))*(t>w);return s.go(t,W,H,'sadak',look('shaam',expo=.95),[(0,((-4.0,.75,1.30),(-3.98,3.7,1.18),50,-.05))],[('momb',{**haath_baandh(t),'head':(-.30+S,.02,0)},face('ghamand',eyes='half',look=(.5,0),mouth='flat'),M_,PI+.25),('sales',{**khada(t+1),'head':(.35,-.06*k,0),'hL':dict(p=(-.16,.38,.90),hand='fist',dir=(.4,.3,1),z='top'),'hR':dict(p=(.16,.38,.90),hand='fist',dir=(-.4,.3,1),z='top')},face('khush',eyes='happy',mouth='grin') if t<w+.1 else face('sharm',eyes='dot',mouth='wavy',look=(-.4,.2)),V_,PI/2+.95)],s.gate(s.GH,1.2,'#8a4a3c')+[s.tb.at(own(V_,PI/2+.95,.0,.50,.94),Rz(.45),1.0)])
    def h3(s,t,T,W,H):
        w=wt('n10','boots')-s.t0;p=(.55,.30);u=float(E3((t-.25)/.5));im=s.go(t,W,H,'ghar',ANDHG(expo=1.8),[(0,((-.75,-2.5,.95),(.48,.1,.60),58,.05))],[('mom',{**baitha(t,.34),'desk':0,'kat':1,'lean':.30,'head':(.0,-.14,0),'fR':dict(p=(.13,.40,.14-.06*u),pitch=-.2),'hL':dict(p=(-.02,.44,.34),hand='fist',dir=(.2,.3,-1),z='top'),'hR':dict(p=(.22,.44,.34),hand='fist',dir=(-.2,.3,-1),z='top')},face('gussa',eyes='dot',look=(0,.8),mouth='flat',brow=(.0,.14)),p,PI)],[s.morha().at((p[0],p[1]+.27,0)),s.boots.at(own(p,PI,.14,.44,.12-.10*u),Rz(0),1.25),s.boots.at(own(p,PI,-.18,.40,.0),Rz(.2),1.25)],free=True);x,y=s.px((p[0]-1.2,p[1]+.2,.95));return G(im,x,y,900,(1.,.82,.50),.45)
    def morha(s):
        if not hasattr(s,'_mo'):T=Thing();T.cyl(0,0,0,.24,.32,'#c98a4a','wood',n=24);T.cyl(0,0,.30,.26,.05,'#e5533d','cloth',n=24,bevel=.02);s._mo=T
        return s._mo
    def h4(s,t,T,W,H):
        m=s.m('mom1');w=wt('mom1',"i'll")-s.t0;g=wt('mom1','go',2)-s.t0;A=(-4.55,3.45,.12);B_=(-3.62,3.25,.12);tq=dict(p=(.30,.34,.96),hand='hold',dir=(.1,1,.1),z='top',over=torch)
        im=s.go(t,W,H,'sadak',ANDH(expo=1.75),[(0,((-3.55,.65,1.20),(-4.05,3.4,1.14),50,.05)),(w-.10,((-5.05,.95,1.25),(-4.30,3.4,1.18),46,-.05)),(g-.10,((-4.1,1.2,1.15),(-4.25,3.4,1.24),42,.05))],[('mom',{**khada(t),'lean':.10,'head':(-.30 if t<w or t>g else .25,-.05,.06*m),'hR':tq,'hL':dict(p=(-.30,.40,1.02+.04*m),hand='point',dir=(.5 if t<w or t>g else -.6,.7,.2),z='top')},face('gussa',eyes='dot',look=(.4 if t<w or t>g else -.4,.1),**talk(m,'flat')),A,PI+.15),('leo',{**khada(t+1),'head':(.35,.05,0)},face('hairan',eyes='wide',look=(-.5,-.2),mouth='line'),B_,PI+.35)],s.gate(s.GH,1.2,'#8a4a3c')+[s.pani.at(t,.17,.03,2.4),s.barf(t*1.4,-4,1.6,90)]);q=own(A,PI+.15,.30,.62,1.09);x,y=s.px(q);return G(im,x,y,420,k=.9)
    # ---------------------------------------------------------------- to the police station
    def i1(s,t,T,W,H):
        a=wt('n11','slip')-s.t0;b=wt('n11','get')-s.t0;x=-3.3+2.7*min(t,a)+1.1*min(max(t-a,0),b-a)+2.6*max(t-b-.1,0);u=min(max((t-a+.03)/.22,0),1)*(1-float(E3((t-b)/.25)));h=PI*1.5-.25;q=bhaag(t*2.0,1.)
        if u>.02:q={**blend(q,{**zameen(t),'hL':dict(p=(-.42,-.05,.30),hand='open',dir=(-.6,.1,.1)),'hR':dict(p=(.42,-.05,.30),hand='open',dir=(.6,.1,.1))},u)};q={k:v for k,v in q.items() if v is not None}
        ex=[chhinte(t-a-.16,(x,.45,.16),1.3,26)];return s.go(t,W,H,'sadak',ANDH(expo=1.70),[(0,((x*.35+.4,-4.0,1.05),(x*.75,.6,.85),58,.06))],[('leo',q,face('dard',eyes='squeeze',mouth='shout',k=.5) if u>.3 else face('dara',eyes='dot',mouth='grit'),(x,.6,0),h)],[s.pani.at(t,.12,.04,2.8),s.barf(t*1.6,0,.0,130),*ex],shake_=.05*math.exp(-6*max(t-a-.2,0))*(t>a+.2))
    def station(s,o=0.,off=True,toota=False):
        """police door with the dead lock; the sign is put on by takht()"""
        p=s.PS;return s.gate(p,o,'#2f4f9e',False)+([s.lock(p,k=1.3,off=True)] if not toota else [])
    def takht(s,im):
        x=s.PS[0];return chipka(s,im,s.tasveer('police',lambda:takhti('POLICE')),[(x-.62,4.70,2.72),(x+.62,4.70,2.72),(x+.62,4.70,2.42),(x-.62,4.70,2.42)],.55)
    SJ=lambda c_,col:(c_[:,0]>9.0)&(c_[:,1]<4.4)&(c_[:,1]>2.4)&(c_[:,2]>.14)
    def i2(s,t,T,W,H):
        x=s.PS[0];p=(x-1.9+1.5*min(t,1.1),2.2+.8*min(t,1.1),.12);im=s.go(t,W,H,'sadak',ANDH(expo=1.60),[(0,((x-2.3,-1.9,1.35),(x-.1,4.6,1.65),60,-.05))],[('leo',bhaag(t*1.9,.9) if t<1.1 else khada(t),face('normal'),p,PI*1.5+.75)],s.station()+[s.pani.at(t,.11,.03,2.5),s.barf(t*1.5,x,.8,110)],hide=Kahani.SJ);return s.takht(im)
    LG=(7.80,3.75,.12)
    def i3(s,t,T,W,H):
        k=abs(S_(t*15));im=s.go(t,W,H,'sadak',ANDH(expo=1.85),[(0,((7.90,4.78,1.20),(7.80,3.0,1.10),48,.04))],[('leo',{**khada(t),'lean':.08,'head':(0,.04,.04*S_(t*15)),'hL':dict(p=(-.24,.40,1.05+.10*k),hand='fist',dir=(0,1,.3),z='top'),'hR':dict(p=(.24,.40,1.15-.10*k),hand='fist',dir=(0,1,.3),z='top')},face('dara',eyes='dot',mouth='shout',k=.4+.5*k),(7.80,3.15,.12),0.)],[s.barf(t*1.4,7.8,-3.2,90)],shake_=.02*k);return sheesha(im,.13)
    # through the glass: the dark police office
    def andh(s,t,W,H,keys,act,pr=(),rng=True,g=None,**k):
        im=s.go(t,W,H,'thana',ANDHG(expo=1.9),keys,act,[s.fone.at((.55,.62,.64),Rz(-.2),1.15),s.rcv.at((.55,.65,.845),Rz(-.2),1.15)]+([s.ring.at((-.42,.62,.67),Rx(-PI/2+.04),1.45)] if rng else [])+list(pr),**k)
        if g:x,y=s.px(g[0]);im=G(im,x,y,g[1],(1.,.92,.70),g[2])
        return sheesha(im)
    CF=(.10,-.75)
    def chiefq(s,t,q=None):return {**khada(t),'hR':dict(p=(.26,.30,.86),hand='hold',dir=(-.25,.05,1),z='top',over=torch),**(q or {})}
    def i4(s,t,T,W,H):
        w=wt('n11','flashlight')-s.t0;p=s.CF;im=s.andh(t,W,H,[(0,((-.55,-3.3,1.25),(.05,-.5,1.15),50,.05)),(w-.10,((.10,-2.55,1.25),(.08,-.75,1.25),46,-.04))],[('chief',s.chiefq(t,{'head':(.10*S_(t*5),-.04,0)}),face('hairan',eyes='wide',mouth='wavy',blink=blink(t*2)),p,PI)],g=((p[0]-.05,p[1]-.3,1.32),620,1.0));return im
    def i5(s,t,T,W,H):
        m=s.m('chief1');w=wt('chief1',"i've")-s.t0;b=wt('chief1','both')-s.t0;p=s.CF;y=0. if t<w else (.95 if t<b else -.95);yy=y*float(E3((t-(w if t<b else b)+.05)/.22));return s.andh(t,W,H,[(0,((-.25,-2.45,1.25),(.08,-.75,1.33),48,.05)),(w-.10,((.15,-2.25,1.30),(.08,-.75,1.36),45,-.04))],[('chief',s.chiefq(t,{'head':(yy,-.02,.05*m),'hL':dict(p=(-.38,.26,1.08+.05*m),hand='open',dir=(-.4,.3,.9),z='top') if t<w else dict(p=(-.34,.24,1.02),hand='point',dir=(.7,.1,.4),z='top')}),face('dara',eyes='wide' if t<w else 'dot',**talk(m,'wavy')),p,PI)],g=((p[0]-.05,p[1]-.3,1.32),620,.95),free=True)
    DP=(-.95,.35)
    def j1(s,t,T,W,H):
        w=wt('n12','old')-s.t0;p=(s.CF[0]+.62,s.CF[1]);d=(-.42,.10-.45*float(E3((t-w+.5)/.8)));im=s.andh(t,W,H,[(0,((.55,-2.7,1.20),(.25,-.6,1.12),50,.04)),(w-.35,((-.75,-2.6,1.05),(-.40,.0,1.02),46,-.05))],[('dad',{**khada(t),'head':(0,-.02,0)},face('khush',eyes='dot',mouth='smile'),d,PI),('chief',s.chiefq(t,{'head':(.55*float(E3((t-.35)/.3)),0,0)}),face('hairan',eyes='dot',look=(-.5,0),mouth='line'),p,PI)],g=((d[0],d[1]-.3,1.05),720,.80*float(E3((t-w+.4)/.5))));return im
    def j2(s,t,T,W,H):
        m=s.m('dad1');w=wt('dad1',"where's")-s.t0;p=(-.42,-.60);return s.andh(t,W,H,[(0,((-.15,-2.35,1.28),(-.40,-.6,1.32),44,.04)),(w-.08,((-.62,-2.15,1.35),(-.42,-.6,1.38),40,-.04))],[('dad',{**khada(t),'lean':.10,'head':(-.05,-.03,.05*m),'hL':dict(p=(-.24,.40,1.10),hand='flat',dir=(0,.3,1),z='top')},face('dukhi' if t<w else 'pyaar',eyes='dot',look=(.1,.2),**talk(m,'line')),p,PI)],g=((p[0]+.2,p[1]-.3,1.2),700,.75))
    # ---------------------------------------------------------------- the old keyhole
    def psk(s):return np.array([s.PS[0]-.36,s.PS[1]-.09,s.PS[2]+1.0])
    def taale(s,t,W,H,keys,act=(),tukre=0.,ex=(),**k):
        """close to the lock of the police door; tukre 0 whole, 1 broken away"""
        q=s.psk();P=[]
        if 0<tukre:r=np.random.default_rng(2);P=[(q[0]+r.uniform(-.10,.10)+r.uniform(-.5,.5)*tukre,q[1]-.05-r.uniform(.1,.6)*tukre,max(q[2]+r.uniform(-.15,.2)+.5*tukre*r.uniform(0,1)-1.9*tukre**2,.14),i*.7) for i in range(9)]
        im=s.go(t,W,H,'sadak',ANDH(expo=1.85),keys,list(act),s.gate(s.PS,k.pop('o',0.),'#2f4f9e',False)+([s.lock(s.PS,k=1.3,off=True)] if tukre<=0 else [plastic(P)] if tukre<1.2 else [])+([s.pt.at(q,k=1.2)] if k.pop('pt',True) else [])+list(ex)+[s.barf(t,7.7,2.2,40)],free=True,hide=Kahani.SJ);x,y=s.px(q);return G(im,x,y,520,(1.,.90,.62),.55)
    def k1(s,t,T,W,H):
        im=s.taale(t,W,H,[(0,((7.75,3.05,1.28),(7.40,4.75,1.17),40,.05))],pt=False);w=wt('n13','dead')-s.t0
        if t<w and S_(t*40)>.3:im=s.chamak(im,s.lp(s.PS),True,r=240,k=.9)
        return im
    def k2(s,t,T,W,H):
        a=wt('n13','old')-s.t0;u=float(E3((t-a+.55)/.6));q=s.psk();ex=[]
        if u>0:ex=[(s.to).at((q[0]+.40*u,q[1]-.05-.10*u,q[2]+.0-.10*u),Rz(-.75*u)@Ry(1.5*u),1.3)]
        im=s.go(t,W,H,'sadak',ANDH(expo=1.85),[(0,((7.05,3.35,1.18),(7.38,4.75,1.14),38,-.05)),(a-.45,((7.30,3.75,1.14),(7.37,4.75,1.12),34,.04))],[],s.gate(s.PS,0,'#2f4f9e',False)+([s.pt.at(q,k=1.2)])+(ex or [s.lock(s.PS,k=1.3,off=True)]),free=True,hide=Kahani.SJ);x,y=s.px(q);im=G(im,x,y,520,(1.,.88,.56),.60);return FX.sparkle(im,x+30,y-40,110,1.,t*2) if t>a else im
    def k3(s,t,T,W,H):
        w=wt('n13','right')-s.t0;p=(7.75,3.55,.12);return s.go(t,W,H,'sadak',ANDH(expo=1.88),[(0,((7.0,1.45,1.12),(7.68,3.6,1.12),46,.05))],[('leo',{**khada(t),'head':(-.15,-.03,.05),'hR':dict(p=(.10,.26,.98),hand='fist',dir=(-.3,.1,1),z='top')},face('soch',eyes='dot',look=(-.2,-.2),mouth='line'),p,PI)],s.station()+[s.barf(t,7.7,2.,70)],hide=Kahani.SJ)
    def dher(s):
        """three thousand keys: a whole heap of rings on the desk"""
        if not hasattr(s,'_dh'):
            r_=np.random.default_rng(6);s._dh=cat(*[s.ring.at((-.42+r_.uniform(-.42,.42),.72+r_.uniform(-.24,.20),.665+.018*i),Rz(r_.uniform(0,6.28))@Rx(-PI/2+.10),1.15) for i in range(9)])
        return s._dh
    def k4(s,t,T,W,H):
        w=wt('n13','desk')-s.t0;im=s.andh(t,W,H,[(0,((.55,-1.85,1.45),(-.10,.6,.80),52,-.05)),(w-.45,((-.20,-.85,1.45),(-.40,.66,.68),48,.04))],[],[s.dher()],g=((-.42,.45,.70),560,.75),free=True);return im
    def k5(s,t,T,W,H):
        w=wt('n13','in')-s.t0;x=(t*.55)%1.;im=s.andh(t,W,H,[(0,((-1.15,-.35,1.30),(-.42,.70,.66),48,.05)),(w-.10,((-.10,-.20,1.15),(-.44,.70,.68),46,-.04))],[],[s.dher()],g=((-.62+.42*(.5+.5*S_(t*2.2)),.52,.68),380 if t<w else 230,.95),free=True);return im
    def k6(s,t,T,W,H):
        m=s.m('chief2');p=(.30,1.42);return s.andh(t,W,H,[(0,((-.05,-1.35,1.25),(.10,1.2,1.12),50,.04))],[('chief',{**khada(t),'desk':1,'head':(.10,-.05,.07*m),'hL':dict(p=(-.38,.30,1.05+.05*m),hand='open',dir=(-.4,.4,.8),z='top'),'hR':dict(p=(.38,.30,1.05+.05*m),hand='open',dir=(.4,.4,.8),z='top')},face('dara',eyes='wide',**talk(m,'wavy')),p,PI),('dad',{**khada(t+1),'head':(-.25,-.14,0)},face('normal',eyes='dot',look=(.2,.7),mouth='line'),(-.72,1.30),PI-.2)],g=((-.1,.8,1.05),800,.70))
    # ---------------------------------------------------------------- you had this
    def l1(s,t,T,W,H):
        w=.30;p=(7.75,3.55,.12);return s.go(t,W,H,'sadak',ANDH(expo=1.90),[(0,((7.85,1.75,1.12),(7.76,3.6,1.12),42,-.03))],[('leo',{**khada(t),'head':(.14*S_(t*11)*(t<.8),-.02,0)},face('gussa' if t>w else 'normal',eyes='dot',look=(0,0),mouth='flat' if t<.75 else 'smirk'),p,PI)],s.station()+[s.barf(t,7.7,2.,70)],hide=Kahani.SJ)
    def l2(s,t,T,W,H):
        O=np.array([-2.6,-.6]);p=tuple(O+[.45,-.25]);B=[((-.45,-.35),0,'#e5383b'),((-.45,-.35),1,'#3f9fe0'),((-.45,-.35),2,'#ffc21a'),((-.12,-.62),0,'#57b53a'),((-.12,-.62),1,'#ff8fa3')];T_=Thing()
        for (x,y),i,c_ in B:T_.box(O[0]+x+.02*S_(i*3),O[1]+y,.27*i,.26,.26,.26,c_,bevel=.03)
        return s.go(t,W,H,'padosi','subah',[(0,((O[0]+1.0,O[1]-2.5,.95),(O[0]+.05,O[1]-.3,.66),50,.05))],[('kid2',{**zameen(t),'hR':dict(p=(.36,.40,.62+.03*S_(t*8)),hand='hold',dir=(.2,.4,.6),z='top'),'head':(.15,-.05,0)},face('hasna'),p,PI)],[T_.at()])
    def l3(s,t,T,W,H):
        d=(.42,.35);p=(-.30,-.05);return s.go(t,W,H,'ghar',look('ghar_shaam',mul=(1.08,.98,.88),expo=1.1),[(0,((-.95,-2.0,1.1),(.05,.15,.78),56,-.05))],[('dad',{**khada(t),'head':(.3,-.18,0)},face('khush',eyes='happy'),d,PI-.1),('leo5',{**ishara((.75,.35,.05),'R',t),'head':(-.45,.03,0)},face('khush',eyes='dot',look=(.7,.1),mouth='talk',k=.3+.3*S_(t*9)),p,PI+.15)],[s.belt(d,PI-.1,t*1.5,1.35,sw=.22)])
    def l4(s,t,T,W,H):
        m=s.m('leo1');w=wt('leo1','blue')-s.t0;k=float(back(min(max((t-w+.12)/.2,0),1)));p=(7.75,3.55,.12);q=np.array([8.42,3.30,1.40]);im=s.go(t,W,H,'sadak',ANDH(expo=1.90),[(0,((7.55,1.55,1.12),(7.80,3.6,1.15),46,.04)),(w-.12,((8.05,1.35,1.18),(8.02,3.6,1.24),48,-.05))],[('leo',{**khada(t),'head':(-.05,.06,.06*m),'hL':dict(p=(-.24,.38,1.08),hand='flat',dir=(0,.4,1),z='top'),'hR':dict(p=(.24,.38,1.08),hand='flat',dir=(0,.4,1),z='top')},face('gussa',eyes='closed',brow=(.0,.10),**(dict(mouth='shout',k=m) if m>.10 else dict(mouth='flat'))),p,PI)],s.station()+[s.barf(t,7.7,2.,50)]+([s.kn.at(q,Rz(.2)@Ry(.08*S_(t*3)),.85*k)] if k>.05 else []),hide=Kahani.SJ)
        if k>.05:x,y=s.px(q+[0,0,-.15]);im=G(im,x,y,520,(.35,.65,1.),.65);im=FX.pop(im,x,y-60,t-w,380) if t>w else im
        return im
    def l5(s,t,T,W,H):
        a=[wt('leo1','brass')-s.t0,wt('leo1','bite')-s.t0];ks=[(s.kw,-.62,a[0]),(s.kn,0.,-9),(s.kq,.62,a[1])];O=np.array([7.6,2.6,1.45]);pr=[]
        for th,x,w in ks:
            k=float(back(min(max((t-w+.18)/.2,0),1)))
            if k>.03:pr.append(th.at(O+[x,0,.08],Rz(.25*S_(t*1.6+x))@Ry(.06*S_(t*3+x)),.95*k*(1.12 if x==0 else 1)))
        im=s.go(t,W,H,'sadak',ANDH(expo=1.0),[(0,((7.6,-.35,1.38),(7.6,2.6,1.26),46,.0))],[],pr+[s.parda().at((7.6,3.35,-.2)),s.barf(t,7.6,1.9,40)],free=True,hide=Kahani.SJ)
        for th,x,w in ks:
            if t>w-.1:X,Y=s.px(O+[x,0,.0]);im=G(im,X,Y,430,(.35,.65,1.) if x==0 else (1.,.82,.45),.75 if x==0 else .5);im=FX.pop(im,X,Y-40,t-w,300) if 0<t-w<.6 else im
        return im
    # ---------------------------------------------------------------- blue paint
    def parda(s):
        if not hasattr(s,'_pd'):T=Thing();T.box(0,0,0,9,.05,4,'#27336e',bevel=0);[T.box((i-6)*.7,-.03,0,.30,.01,4,'#2d3b7c',bevel=0) for i in range(13)];s._pd=T
        return s._pd
    def m1(s,t,T,W,H):
        c_=[wt('n15','clink',i)-s.t0 for i in(1,2,3)];p=(-.30,1.35);j=sum(math.exp(-7*max(t-x,0))*(t>x)*S_((t-x)*34) for x in c_);R=own(p,PI,.02,.46,1.10);z=1.02-.16*((t*1.9)%1.);im=s.andh(t,W,H,[(0,((-.05,-.95,1.25),(-.25,1.2,1.12),48,.05)),(c_[0]-.12,((-.62,-.35,1.12),(-.28,.95,.98),48,-.05))],[('dad',{**khada(t),'desk':1,'kat':1,'head':(-.05,-.16,0),'hL':dict(p=(-.17,.38,1.02),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.17,.44,z-.08),hand='hold',dir=(-.4,.3,.6),z='top')},face('soch',eyes='half',look=(0,.6),mouth='line'),p,PI)],[s.ring.at(R,Ry(.12*S_(t*5)+.30*j),1.35)],rng=False,g=((p[0],p[1]-.5,.95),560,.80),free=t>c_[0]-.12);return im
    def m2(s,t,T,W,H):
        a=wt('n15','slides')-s.t0;u=float(out((t-a+.05)/.55));x=s.PS[0];q=np.array([x-.12+.10*u,lerp(4.95,4.02,u),.16]);b=wt('n15','blue')-s.t0;im=s.go(t,W,H,'sadak',ANDH(expo=1.95),[(0,((x+.45,2.75,.70),(x-.05,4.45,.22),50,.05)),(b-.15,((x+.12,3.02,.78),(x+.02,3.92,.17),50,-.04))],[],s.gate(s.PS,0,'#2f4f9e',False)+([s.kn.at(q,Rz(.5*u)@Rx(-PI/2),.62)] if t>a-.05 else [])+[s.barf(t,7.7,2.,30)],free=True,hide=Kahani.SJ);X,Y=s.px((x-.1,4.75,.16));im=G(im,X,Y,420,(1.,.90,.62),.6);X,Y=s.px(q);return G(im,X,Y,300,(.35,.65,1.),.6*u)
    def m3(s,t,T,W,H):
        w=wt('n16','break')-s.t0+.05;q=s.psk();v=t-w;k=.35*(1-float(E3((t-w+.18)/.18))) if t<w else .06;im=s.taale(t,W,H,[(0,((7.75,2.85,1.30),(7.46,4.65,1.12),44,-.05))],[('leo',{**khada(t),'kat':1,'lean':.12,'hR':dict(world=(q[0]+.24+.2*k,q[1]-.18-k,q[2]+.08+.6*k),hand='hold',dir=(-.8,.6,-.2),z='top',over=torchu)},face('gussa',eyes='dot',mouth='grit'),(8.24,3.80,.12),PI*.30)],tukre=max(v*1.2,0),shake_=0.) if True else None;return FX.pop(im,*s.px(q),v,560,2) if v>0 else im
    def m4(s,t,T,W,H):
        w=wt('n16','turn')-s.t0;q=s.psk();u=float(E3((t-w)/.30));i=float(E3((t+.05)/.25));return s.taale(t,W,H,[(0,((7.10,3.65,1.20),(7.37,4.70,1.12),38,.05))],[('leo',{**khada(t),'kat':1,'hR':dict(world=(q[0]+.10,q[1]-.42+.04*i,q[2]+.02),hand='hold',dir=(-.4,.9,.0),z='top')},face('normal'),(7.95,3.95,.12),PI*.20)],tukre=2.,ex=[s.kn.at((q[0],q[1]-.40+.16*i,q[2]+.03),Rx(PI/2)@Rz(PI/2*u),.55)])
    def m5(s,t,T,W,H):
        w=wt('n16','opens')-s.t0;o=1.25*float(E3((t-w+.12)/.35));x,y,z=s.PS;im=s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((x+.9,1.0,1.35),(x-.05,4.6,1.28),54,-.05))],[('leo',{**khada(t),'head':(0,.03,0)},face('normal'),(x-.75,3.35,.12),-.45)]+([('dad',{**khada(t),'lean':.10,'hL':dict(p=(-.40,.30,1.0),hand='open',dir=(-.5,.6,.4),z='top'),'hR':dict(p=(.40,.30,1.0),hand='open',dir=(.5,.6,.4),z='top')},face('khush',eyes='happy',mouth='grin'),(x+.02,4.42,.12),PI)] if o>.35 else []),s.gate(s.PS,o,'#2f4f9e',False)+([s.pt.at(s.psk(),k=1.2)] if o<.05 else [])+[s.barf(t,x,1.6,90)]+([s.belt((x+.02,4.42,.12),PI,t)] if o>.35 else []),hide=Kahani.SJ);X,Y=s.px((x,4.4,1.1));return G(s.takht(im),X,Y,900,(1.,.88,.58),.65*o/1.25)
    # ---------------------------------------------------------------- the same shoe
    def n1(s,t,T,W,H):
        u=float(back(min(max((t-.10)/.40,0),1),1.2));a=.25*S_(t*3.4);p=(7.72,3.35,.12);h=PI*1.5-.30+.5*a;q=own(p,h,.10,.56,0);im=s.go(t,W,H,'sadak',ANDH(expo=1.85),[(0,((8.05,.35,1.10),(8.0,3.3,1.18),56,.06))],[('dad',{**khada(t),'lean':-.08,'head':(-.20,.02,.06),'hL':dict(p=(-.12,.40,.98),hand='flat',dir=(.7,.4,.2),z='top'),'hR':dict(p=(.14,.40,.84),hand='flat',dir=(-.7,.4,.2),z='top')},face('pyaar',eyes='closed',mouth='grin'),p,h),('leo',{**khada(t),'air':1,'head':(.35,.05,-.10),'hL':dict(p=(-.26,.26,.72),hand='flat',dir=(.2,.8,.3)),'hR':dict(p=(.26,.26,.72),hand='flat',dir=(-.2,.8,.3)),'fL':dict(p=(-.10,-.16-.10*S_(t*7),.10),pitch=-.6),'fR':dict(p=(.10,-.20+.10*S_(t*7),.06),pitch=-.6)},face('khush',eyes='closed',mouth='smile'),(q[0],q[1],.12+.34*u),h+PI)],s.station(1.25,toota=True)+[s.barf(t,7.7,1.4,90)],hide=Kahani.SJ);X,Y=s.px((7.72,3.1,1.2));return G(im,X,Y,900,(1.,.84,.56),.40)
    def n2(s,t,T,W,H):
        v=max(t-.10,0);w=wt('n17','same')-s.t0;z=max(.12,1.0-3.2*v*v);bo=.18*abs(S_((v-.53)*9))*math.exp(-6*(v-.53)) if v>.53 else 0;im=s.go(t,W,H,'sadak',ANDH(expo=1.90),[(0,((7.35,1.75,.62),(7.75,3.15,.42),46,-.05)),(w-.10,((7.45,2.25,.42),(7.70,3.05,.24),36,.05))],[],[s.shoe.at((7.72,3.05,z+bo),Rz(.5)@Ry(1.8*max(0,.53-v)*2),1.25),s.zam(6.2,9.2,2.95,4.2,.13,8),*s.station(1.25,toota=True),s.barf(t,7.7,2.,40)],free=True,hide=Kahani.SJ);X,Y=s.px((7.72,3.05,.25));im=G(im,X,Y,480,(1.,.88,.62),.45);return FX.pop(im,X,Y,t-w,300) if t>w else im
    def n3(s,t,T,W,H):
        m=s.m('dad2');w=wt('dad2',"let's")-s.t0;p=(7.62,3.20,.12);l=(8.42,3.05,.12);k=float(back(min(max((t-w+.05)/.25,0),1)));im=s.go(t,W,H,'sadak',ANDH(expo=1.88),[(0,((7.0,.95,.95),(7.75,3.2,1.22),50,.05)),(w-.10,((8.15,1.05,1.10),(7.78,3.2,1.24),46,-.05))],[('dad',{**khada(t),'head':(-.12,-.02,.05*m),'hR':dict(p=(.38,.26,lerp(.74,1.12,k)),hand='fist',dir=(.1,.2,1),z='top')},face('ghamand',eyes='dot',look=(.2,0),**talk(m,'smirk')),p,PI),('leom',{**khada(t+1),'head':(.35,.05,0)},face('ghamand',eyes='dot',look=(-.4,-.2),mouth='smirk'),l,PI)],s.station(1.25,toota=True)+[s.ring.at(own(p,PI,.38,.40,lerp(.80,1.20,k)),Ry(.15*S_(t*7)),1.15),s.barf(t,7.7,1.4,90)],hide=Kahani.SJ);X,Y=s.px((7.7,3.0,1.2));return G(im,X,Y,900,(1.,.84,.56),.35)
    # ---------------------------------------------------------------- click, click, click
    def jhonpri(s):
        """the fisherman's hut on the pier: blue boards, foot at the origin, its front at y=0"""
        if not hasattr(s,'_jh'):
            T=Thing();T.box(0,.60,0,3.4,1.0,2.7,'#4f86b8','wood',.02);[T.box(-1.6+i*.29,.085,0,.03,.02,2.7,'#3f6f9c',bevel=0) for i in range(12)];T.box(0,.45,2.7,3.9,1.7,.14,'#c9523a','tile',.03);T.box(1.15,.07,1.0,.62,.06,.75,'#ffffff',bevel=.02);T.box(1.15,.04,1.06,.50,.03,.63,'#24407f',bevel=0);[T.tube([(q,.02,2.1),(q+.02,.02,1.35)],.02,'#cbb08a',6) for q in(-1.35,-1.15)];T.ball(-1.25,.0,1.30,.13,'#e5533d',sub=3);T.box(-1.25,-.0,1.28,.27,.27,.05,'#ffffff',bevel=.01);s._jh=T
        return s._jh.at((0,2.62,0))
    HT=(.0,2.60,0.)
    def khol(s,t,W,H,place,D,col,keys,who,wq,wf,wp,c_,dp,lv,hide=None,ex=(),wh=PI):
        """dad opens one door: turns the key at c_, the door swings, someone comes out"""
        o=1.25*float(E3((t-c_+.02)/.25));z=D[2] if len(D)>2 else 0.;g=o>.4;h=.25;A=[('dad',{**khada(t),'lean':.08,'hL':dict(world=(D[0]-.30,D[1]-.32,z+1.02),hand='fist',dir=(.2,1,0),z='top') if t<c_+.05 else dict(p=(-.40,.24,1.0),hand='open',dir=(-.6,.4,.6),z='top')},face('normal'),(*dp,z),h)]
        if g:A.append((who,{**khada(t),**wq},wf,wp,wh))
        im=s.go(t,W,H,place,ANDH(expo=1.75),keys,A,s.gate(D,o,col)+([s.lock(D,red=True,k=1.25)] if t<c_-.15 else [])+[s.belt((*dp,z),h,t),s.pani.at(t,lv,.03,2.6)]+list(ex),hide=hide);X,Y=s.px((D[0]-.36,D[1]-.2,z+1.05))
        if t<c_-.15:im=s.chamak(im,s.lp(D),True,r=240)
        if t>c_-.02:im=FX.pop(im,X,Y,t-c_,420,2)
        X,Y=s.px((dp[0],D[1]-.6,z+1.1));return G(im,X,Y,760,(1.,.88,.60),.42)
    def o1(s,t,T,W,H):x,y=s.HD;return s.khol(t,W,H,'padosi',s.HD,'#e07a3c',[(0,((x+1.3,.35,1.35),(x-.15,3.7,1.15),52,.06))],'bell',{'hL':dict(p=(-.14,.26,1.0),hand='fist',dir=(.3,.2,1),z='top'),'hR':dict(p=(.14,.26,1.0),hand='fist',dir=(-.3,.2,1),z='top')},face('khush',eyes='happy',mouth='o'),(x+.05,3.62),wt('n18','click',1)-s.t0,(x-.78,2.95),.10)
    def o2(s,t,T,W,H):x,y,z=s.PS;return s.khol(t,W,H,'bandar',s.HT,'#e0a54a',[(0,((1.6,-1.2,1.35),(-.12,2.3,1.22),52,-.06))],'fisher',{'hR':dict(p=(.38,.14,1.24),hand='open',dir=(.2,.1,1),z='top')},face('khush',eyes='happy',mouth='grin'),(.05,2.05,0.),wt('n18','click',2)-s.t0-.10,(-.85,1.45),.07,ex=[s.jhonpri()])
    def o3(s,t,T,W,H):
        x,y=s.MD;MP=(x+.05,3.45);q=own(MP,PI,.02,.40,.36);c_=wt('n18','click',3)-s.t0-.12;o=1.25*float(E3((t-c_+.02)/.25));dp=(x-.85,2.75);A=[('dad',{**khada(t),'lean':.08,'hL':dict(world=(x-.30,y-.32,1.02),hand='fist',dir=(.2,1,0),z='top') if t<c_+.05 else dict(p=(-.40,.24,1.0),hand='open',dir=(-.6,.4,.6),z='top')},face('normal'),dp,.3)]
        if o>.4:A+=[('mum2',{**khada(t),'baal':khare_baal(s.now),'hL':dict(p=(-.15,.40,.86),hand='flat',dir=(.7,.6,0),z='top'),'hR':dict(p=(.17,.40,.80),hand='flat',dir=(-.7,.6,0),z='top')},face('khush',eyes='dot',mouth='o'),MP,PI),('baby',{**khada(t),'kat':1,'head':(.1,.05,.06*S_(t*8))},face('khush',eyes='happy',mouth='smile'),tuple(q),PI)]
        im=s.go(t,W,H,'padosi',ANDH(expo=1.75),[(0,((x+1.0,.25,1.30),(x-.20,3.5,1.10),52,.06))],A,s.gate(s.MD,o,'#3f8fae')+([s.lock(s.MD,red=True,k=1.25)] if t<c_-.15 else [])+[s.belt(dp,.3,t),s.pani.at(t,.16,.03,2.6)],hide=BENCH);X,Y=s.px((x-.36,y-.2,1.05))
        if t<c_-.15:im=s.chamak(im,s.lp(s.MD),True,r=240)
        if t>c_-.02:im=FX.pop(im,X,Y,t-c_,420,2)
        X,Y=s.px((x-.5,3.4,1.1));return G(im,X,Y,760,(1.,.88,.60),.42)
    def o4(s,t,T,W,H):
        w=wt('n18','seen')-s.t0;tq=dict(p=(.30,.46,.98),hand='hold',dir=(.05,1,-.05),z='top',over=torch)
        if t<w-.10:x=-3.2+3.2*t;P='bazaar';K=[(0,((x*.45+.6,-4.2,1.1),(x*.85+.3,.4,1.0),58,.06))];h=PI*1.5-.25;v=t
        else:v=t-w+.10;x=3.4-3.3*v;P='sadak';K=[(0,((x*.5-.6,-3.6,.95),(x*.85-.2,.8,.95),58,-.07))];h=PI/2+.25
        d=1 if h>PI else -1;a=(x,.5);b=(x-1.05*d,.75);im=s.go(v,W,H,P,ANDH(expo=1.72),K,[('dad',{**bhaag(t*2.3,1.1),'hR':tq},face('gussa',eyes='dot',mouth='grit',brow=(0,.1)),a,h),('leom',{**bhaag(t*2.6+.3,1.)},face('normal',mouth='grit'),b,h)],[s.pani.at(t,.14,.04,2.8),s.belt(a,h,t*3,sw=.35),s.barf(t*1.6,0,.0,110),chhinte((t*2.2)%.7,(x-.2*d,.35,.16),1.,12,int(t*2.2/.7))]);im=FX.streaks(im,960,420,d,0,16,int(t*15),(300,900),420,a=.35,w=5);return roshni(im,s.px(own(a,h,.32,.68,.98)),s.px(own(a,h,.36,2.8,.15)),40,380,.8)
    def o5(s,t,T,W,H):
        p=(.0,.9);d=(.85,1.1);z=lerp(.12,.24,min(t/1.2,1));h=PI*1.5-.35;return s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((-.75,-1.35,.62),(.15,1.0,.32),52,.05))],[('leom',{**chal(t*.8,.7),'kat':1,'head':(0,-.18,0)},face('dara',eyes='dot',look=(0,.8),mouth='o'),p,h),('dad',{**chal(t*.8+.4,.7),'kat':1},face('normal'),d,h)],[s.pani.at(t,z,.035,2.8)],free=True)
    def o6(s,t,T,W,H):
        p=(-.35,.8);d=(.65,1.1);z=lerp(.24,.40,min(t/.9,1));h=PI*1.5-.45;j=.04*S_(t*6);return s.go(t,W,H,'sadak',ANDH(expo=1.80),[(0,((.9,-2.7,1.05),(.12,.95,.85),52,-.05))],[('leom',{**chal(t*.6,.5),'lean':.12,'hL':dict(p=(-.42,.10,.86+j),hand='open',dir=(-.8,.2,.2),z='top'),'hR':dict(p=(.42,.10,.86-j),hand='open',dir=(.8,.2,.2),z='top')},face('dara',eyes='wide',mouth='wavy'),p,h),('dad',{**chal(t*.6+.4,.5),'head':(.25,0,0),'hL':dict(p=(-.34,.18,.90),hand='open',dir=(-.8,.2,.1),z='top')},face('dard',eyes='dot',mouth='grit',look=(-.4,.2)),d,h)],[s.pani.at(t,z,.04,2.8),s.belt(d,h,t),s.barf(t*1.5,0,.0,110)])
    # ---------------------------------------------------------------- there is only one of me
    LV=.42
    def p1(s,t,T,W,H):
        w=wt('n19','ten')-s.t0;x=-9+.0;D=[(-6.6,'#3f8fae'),(-4.35,'#8a4a3c'),(-2.2,'#c8643c')];y=4.88;pr=[]
        for i,(xx,c_) in enumerate(D):pr+=s.gate((xx,y,.12),1.2,c_)
        im=s.go(t,W,H,'sadak',ANDH(expo=1.75),[(0,((-1.2,-1.4,1.5),(-4.6,4.6,1.25),64,.05))],[('dad',{**bhaag(t*2.1,.9)},face('gussa',eyes='dot',mouth='grit'),(-4.3+1.6*t,2.2,0.),PI*1.5-.2),('leom',{**bhaag(t*2.4,.9)},face('normal',mouth='grit'),(-5.5+1.6*t,2.35,0.),PI*1.5-.2)],pr+[s.pani.at(t,.36,.04,2.6),s.barf(t*1.5,-3,.5,90)],hide=lambda c_,col:(c_[:,1]<4.6)&(c_[:,1]>2.6)&(c_[:,2]>.14)&(c_[:,0]<-5.2)&(c_[:,2]<2.));return im
    def p2(s,t,T,W,H):
        b=wt('n19','thousands')-s.t0;im=s.go(t,W,H,'minar_top',ANDH(expo=1.55),[(0,((3.,-24,27),(0.,8.,2.),62,-.05))],[],[barish_up(t*1.6,120,0,-16,8,14)],free=True);r=np.random.default_rng(8)
        for i in range(70):
            gx,gy=int(r.integers(-5,6)),int(r.integers(-2,6));x=gx*8.6+(gy%2)*1.8+r.uniform(-2,2);y=gy*9.4-.2
            if math.hypot(x,y)<9 or t<(i/70)*b:continue
            if y>0 and abs(x)>2.6+y*.06:X,Y=s.px((x,y,1.1));im=G(im,X,Y,60*30/max(8,math.hypot(x-3,y+24)),(1.,.12,.18),1.)
        return im
    AK=(.35,.35)
    def akela(s,t,W,H,keys,q,f,h=PI,L=None,leo=None,ex=(),**k):
        a=s.AK;A=[('dad',{**khada(t),'kat':1,**q},f,a,h)]+([('leom',{**khada(t+1),**leo[0]},leo[1],leo[2],leo[3])] if leo else []);return s.go(t,W,H,'sadak',L or ANDH(expo=1.82),keys,A,[s.pani.at(t,s.LV,.04,2.6),s.barf(t*1.4,0,.0,120),*ex],**k)
    def p3(s,t,T,W,H):
        w=wt('n19','stops')-s.t0;k=float(E3((t-w)/.35));x=1.7-1.35*min(t/max(w,.1),1);a=(x,.35);h=PI/2+.35+(PI/2-.35)*k;return s.go(t,W,H,'sadak',ANDH(expo=1.75),[(0,((-1.1,-5.0,1.5),(.45,.6,1.05),58,.05))],[('dad',chal(t*1.0,.8) if t<w else khada(t),face('dard',eyes='dot',mouth='grit') if t<w else face('thaka',eyes='half',mouth='open',k=.4),a,h),('leom',chal(t*1.1,.7) if t<w+.2 else khada(t),face('dara',eyes='dot',mouth='line'),(a[0]+1.05,.7),PI/2+.3)],[s.pani.at(t,s.LV,.04,2.6),s.belt(a,h,t),s.barf(t*1.4,0,.0,130)])
    def p4(s,t,T,W,H):
        b=wt('n19','he',2)-s.t0;j=.03*S_(t*9);R=own(s.AK,PI,.0,.42,.98)
        if t<wt('n19',"ring") -s.t0-.75 if False else t<1.05:pass
        w=wt('n19','he',1)-s.t0
        return s.akela(t,W,H,[(0,((-.30,-2.15,1.20),(.33,.35,1.10),46,.05))],{'lean':.12+j,'head':(0,-.20,0),'hL':dict(p=(-.17,.38,1.0),hand='fist',dir=(.3,.3,1),z='top'),'hR':dict(p=(.17,.38,.96),hand='fist',dir=(-.3,.3,1),z='top')},face('dukhi',eyes='dot',look=(0,.8),mouth='line'),ex=[s.ring.at(R,Ry(.08*S_(t*3)),1.2)],free=True)
    def p5(s,t,T,W,H):
        w=wt('n19','dark')-s.t0
        if t<w-.12:return s.akela(t,W,H,[(0,((.95,-1.25,1.10),(.35,.4,1.32),44,-.04))],{'head':(.35*S_(t*1.6),.02,0)},face('dukhi',eyes='dot',look=(.4*S_(t*1.6),-.6),mouth='line'),ex=[s.belt(s.AK,PI,t)])
        v=t-w+.12;return s.go(v,W,H,'sadak',ANDH(expo=1.55),[(0,((-2.4,-1.6,1.4),(1.5,5.,3.4),66,.06))],[],[s.barf(t*1.4,0,.8,130)],free=True)
    def p6(s,t,T,W,H):
        w=wt('n19','you')-s.t0;return s.akela(t,W,H,[(0,((-.6,-4.6,2.3),(.55,.5,.95),52,-.04)),(w-.10,((1.95,-1.75,1.25),(.75,.45,1.18),50,.05))],{'head':(-.10,-.12,.06),'side':.03,'hL':dict(p=(-.27,.02,.62)),'hR':dict(p=(.27,.02,.62))},face('dukhi',eyes='dot',look=(0,.4),mouth='wavy'),leo=({'head':(.45,.08,0)},face('hairan',eyes='wide',look=(-.5,-.3),mouth='line'),(1.25,.45),PI+.15),ex=[s.belt(s.AK,PI,t)])
    def q1(s,t,T,W,H):
        m=s.m('dad3');w=wt('dad3','there')-s.t0;b=wt('dad3','and')-s.t0;return s.akela(t,W,H,[(0,((.60,-1.15,1.22),(.36,.35,1.28),42,.04)),(w-.10,((-.75,-1.45,1.15),(.40,.4,1.18),48,-.05)),(b-.10,((.25,-.85,1.30),(.35,.35,1.34),38,.04))],{'head':(-.25 if t<b else -.05,-.05,.05*m),'hL':dict(p=(-.40,.20,.74+.04*m),hand='open',dir=(-.7,.4,.1),z='top') if w<t<b else dict(p=(-.27,.03,.64)),'hR':dict(p=(.40,.20,.74+.04*m),hand='open',dir=(.7,.4,.1),z='top') if w<t<b else dict(p=(.27,.03,.64))},face('dukhi',eyes='dot',look=(.3,.2) if t<b else (0,.1),**talk(m,'wavy')),leo=({'head':(.4,.06,0)},face('dukhi',eyes='dot',look=(-.5,-.3),mouth='line'),(1.30,.55),PI+.1) if t<b-.1 else None,ex=[s.belt(s.AK,PI,t)])
    def q2(s,t,T,W,H):
        """faces and hands behind the windows"""
        a=(0.,.36,.72);k=sum(min(max((t-q)/.18,0),1) for q in a);I=[];B_=lambda i:abs(S_(t*12+i*1.3))
        for i,(n,pl,F,ex) in enumerate((('teacher','kamra',face('dara',eyes='dot',mouth='o'),{}),('rose','ghar',face('dara',eyes='wide',mouth='o'),{}),('novak','novak_ghar',face('gussa',eyes='dot',mouth='grit'),{}))):
            if t<a[i]:continue
            z=B_(i);im=s.scene(pl,((.0,-3.25,1.25),(.0,-.5,1.18),44,.03*(-1)**i),ANDHG(expo=1.95),[(n,{**khada(t+i),'lean':.10,'head':(0,.02,.04*S_(t*12+i)),'hL':dict(p=(-.26,.42,1.08+.10*z),hand='flat',dir=(0,.3,1),z='top'),'hR':dict(p=(.26,.42,1.18-.10*z),hand='flat',dir=(0,.3,1),z='top'),**ex},F,(0,-.55),PI)],props=[],W=W,H=H);X,Y=s.px((0,-.9,1.2));I.append(sheesha(G(im,X,Y,560,(.45,.6,1.),.25),.16))
        return split3(I+[None]*(3-len(I)),W,H,k)
    def q3(s,t,T,W,H):
        w=wt('n20','ten')-s.t0;x,y=s.HD;D=(x-.72,2.75);im=s.go(t,W,H,'padosi',N14(expo=1.45),[(0,((x+1.75,.55,1.30),(x-.30,3.2,1.18),54,-.05))],[('dad',{**khada(t),'head':(-.10,.02,0),'hL':dict(p=(-.32,.30,1.0),hand='open',dir=(-.3,.6,.6),z='top')},face('khush',eyes='happy'),D,PI*1.5-.25),('bell',{**taali(t),'head':(.2,0,0)},face('khush',eyes='happy',mouth='grin'),(x+.10,3.40),PI/2+.55)],s.gate(s.HD,1.25,'#e07a3c')+[s.ujala_().at((x,y,0)),s.belt(D,PI*1.5-.25,t)]);X,Y=s.px((x,y-.3,1.1));return G(im,X,Y,900,(1.,.82,.50),.45)
    def ujala_(s,k=1.):
        if not hasattr(s,'_uj'):T=Thing();T.box(0,.02,.02,.96,.01,2.03,'#ffdca0',bevel=0,em=.65);s._uj=T
        return s._uj
    def q4(s,t,T,W,H):return s.akela(t,W,H,[(0,((-2.0,-5.6,2.2),(.55,1.0,1.15),58,.04))],{'head':(0,-.20,.05)},face('dukhi',eyes='dot',look=(0,.6)),leo=({'head':(.4,.05,0)},face('dukhi',eyes='dot'),(1.35,.5),PI),L=ANDH(expo=1.62),ex=[s.belt(s.AK,PI,t)],free=True)
    # ---------------------------------------------------------------- the old flashlight
    def r1(s,t,T,W,H):
        w=wt('n21','that')-s.t0;fl=.55+.45*(S_(t*23)*S_(t*7)>-.15)
        if t<w-.10:
            im=s.akela(t,W,H,[(0,((.65,-2.15,1.15),(.90,.45,1.02),52,.05))],{'head':(0,-.12,0),'hL':dict(p=(-.30,.30,.80),hand='hold',dir=(-.1,1,-.3),z='top',over=torch)},face('dukhi',eyes='dot',look=(0,.6),mouth='line'),leo=({'head':(.45,-.16,0)},face('hairan',eyes='dot',look=(-.6,.6),mouth='line'),(1.35,.35),PI+.15),ex=[s.belt(s.AK,PI,t)],free=True);q=own(s.AK,PI,-.31,.62,.78)
        else:im=s.akela(t-w,W,H,[(0,((.42,-.95,.98),(.62,.2,.80),36,-.04))],{'kat':1,'hL':dict(p=(-.26,.36,.80),hand='hold',dir=(-.75,.5,-.05),z='top',over=torch)},face('normal'),free=True);q=own(s.AK,PI,-.40,.46,.80)
        x,y=s.px(q);return G(im,x,y,330 if t<w else 520,k=.9*fl)
    def r2(s,t,T,W,H):
        w=wt('n21','window')-s.t0;b=wt('n21','who')-s.t0
        if t<b-.10:
            q=(.42,1.78);h=-.35;im=s.go(t,W,H,'kamra',GR(expo=1.22,mul=(1.0,.86,.86)),[(0,((1.55,-.35,1.10),(.36,2.1,1.12),52,.05))],[('leo5',{**khada(t),'head':(.0,.10,0),'hL':dict(p=(-.14,.38,1.06),hand='hold',dir=(0,1,.5),z='top',over=torch)},face('khush',eyes='dot',look=(.2,-.2)),q,h)]);k=max(0,1-((t%.55)/.40)) if t>.35 else 0
            if k>0:P1=s.px((.28,2.62,1.62));im=roshni(im,s.px(own(q,h,-.14,.60,1.16)),P1,40,300,1.2*k);im=G(im,*P1,700,k=1.1*k)
            return im
        v=t-b+.10;return s.go(v,W,H,'kamra',GR(expo=1.22,mul=(1.0,.86,.86)),[(0,((-1.45,-.55,1.25),(-2.02,1.55,.86),46,-.04))],[('leo5',{**zameen(t),'head':(-.10,.10,.12)},face('neend',mouth='smile') if v<.95 else face('shaitan',eyes=('closed','dot'),look=(.5,0),mouth='smirk'),(-2.10,1.78,.22),PI-.3)],[s.quilt(),s.ghari()])
    def r3(s,t,T,W,H):
        m=s.m('leo2');w=wt('leo2','how')-s.t0;return s.akela(t,W,H,[(0,((1.75,-1.35,1.05),(1.28,.4,1.06),46,.04)),(w-.06,((.95,-.75,1.08),(1.28,.4,1.12),42,-.04))],{'head':(-.3,-.06,0)},face('hairan',eyes='dot',look=(.5,.2),mouth='line'),leo=({'head':(.25 if t<w else .10,.03 if t<w else .10,.06*m)},face('chamak',eyes='dot',look=(-.4,-.1) if t<w else (.1,-.5),brow=(.03,-.1),**talk(m,'line')),(1.30,.42),PI+.05),ex=[s.belt(s.AK,PI,t)])
    # ---------------------------------------------------------------- the clock tower
    def seedhi(s,t,x0,v):x=x0+v*t;n=(x+4.2)/.323+1;return x,.20*(math.floor(n)+float(E3((n%1.-.55)/.45)))
    def s1(s,t,T,W,H):
        w=wt('n22','your')-s.t0;v=1.05 if t<w else .62;x,z=s.seedhi(t if t<w-.10 else t-w,-2.6 if t<w-.10 else 1.1,v);xd,zd=x-.95,s.seedhi(t if t<w-.10 else t-w,(-2.6 if t<w-.10 else 1.1)-.95,v)[1];h=PI*1.5-.30;tf=t<w-.10;im=s.go(t if tf else t-w+.10,W,H,'zeena',ANDHG(expo=1.95),[(0,((x+.9,-3.6,z+1.5),(x-.25,.7,z+.95),58,.05) if tf else ((x+1.05,-1.9,z+.95),(x-.02,.6,z+1.0),46,-.05))],[('leom',{**chal(t*(1.6 if tf else 1.0),.9),'lean':.12 if tf else .32,'head':(0,.04 if tf else -.10,.05*S_(t*5)),**({} if tf else dict(hR=dict(p=(.13,.26,.40),hand='flat',dir=(0,.4,-1),z='top')))},face('normal',mouth='grit') if tf else face('dard',eyes='squeeze',mouth='open',k=.4,laal=.35),(x,.62,z),h),('dad',{**chal(t*(1.6 if tf else 1.0)+.4,.9),'lean':.12,'hR':dict(p=(.30,.46,1.0),hand='hold',dir=(.05,1,.2),z='top',over=torch)},face('dard' if not tf else 'normal',eyes='dot',mouth='grit'),(xd,.72,zd),h)],[s.belt((xd,.72,zd),h,t*2)],free=True,hide=RAIL);a=own((xd,.72,zd),h,.32,.68,1.02);return roshni(im,s.px(a),s.px(a+[1.7,.4,.9]),40,420,.85)
    def chhat(s,t,W,H,keys,q,f,p=(.35,-1.35,14.71),h=PI,L=None,dad=None,ex=(),n=130,**k):
        """on the roof of the tower"""
        A=[('leom',{**khada(t),**q},f,p,h)]+([('dad',{**khada(t+1),**dad[0]},dad[1],dad[2],dad[3])] if dad else []);return s.go(t,W,H,'minar_top',L or ANDH(expo=1.80),keys,A,[barish_up(t*2.2,n,p[0],p[1]+2.9,14.7,3.4),*ex],**k)
    def s2(s,t,T,W,H):
        w=wt('n22','throws')-s.t0;u=float(E3((t-w+.15)/.35))*(1-float(E3((t-w-.75)/.5)));x=-.2+.95*u;j=.05*S_(t*23);im=s.chhat(t,W,H,[(0,((-1.55,-4.6,15.5),(.10,-.6,15.45),56,.06)),(w-.35,((1.9,-4.3,15.3),(.45,-.9,15.40),54,-.10))],{'side':.45*u+j,'lean':-.05,'head':(0,.02,.10*u),'hL':dict(p=(-.42,.05,1.0+.15*u+j),hand='open',dir=(-.8,.1,.5),z='top'),'hR':dict(p=(.42,.05,1.0+.15*u-j),hand='open',dir=(.8,.1,.5),z='top'),'fR':dict(p=(.14,.05,.20*u))},face('dara',eyes='wide' if u>.2 else 'dot',mouth='shout' if u>.2 else 'grit',k=.7),p=(-x,-1.0,14.71),dad=({'lean':.05,'hL':dict(p=(-.20,.50,.98),hand='open',dir=(0,1,.1),z='top'),'hR':dict(p=(.34,.40,1.0),hand='open',dir=(.2,1,.1),z='top')},face('dara',eyes='dot',mouth='o',look=(-.4,.2)),(.95,-.35,14.71),PI/2+.45))
        for i in range(3):im=FX.streaks(im,1000-250*i,260+260*i,-1,.10,14,int(t*15)+i*5,(320,900),420,a=.32,w=4)
        return im
    def s3(s,t,T,W,H):return s.chhat(t,W,H,[(0,((1.1,3.0,17.4),(.1,-9.,12.6),66,-.05))],{'head':(0,-.10,0)},face('normal'),p=(.0,-1.45,14.71),h=PI,L=ANDH(expo=1.60),dad=({'head':(0,-.05,0)},face('normal'),(.95,-1.30,14.71),PI),free=True)
    def s4(s,t,T,W,H):
        w=wt('n22','single')-s.t0
        if t<w-.10:return s.go(t,W,H,'minar_top',ANDH(expo=1.50),[(0,((-12,-14,15.5),(2.,14,5.),62,.05))],[],[barish_up(t*1.8,140,-9,-8,11,8)],free=True)
        return s.chhat(t-w,W,H,[(0,((.55,-3.25,15.75),(.02,-1.4,15.82),44,.04))],{'head':(.25*S_(t*2),-.03,0)},face('dukhi',eyes='dot',look=(.4*S_(t*2),.3),mouth='line'),p=(.0,-1.35,14.71))
    # ---------------------------------------------------------------- one, two, three
    def t1(s,t,T,W,H):
        w=wt('n23','your')-s.t0;u=float(E3((t-.15)/.6));j=.018*S_(t*41);P=(.0,-1.35,14.71);T_=dict(p=(lerp(.16,.30,u)+j,.24,lerp(.76,1.60,u)+j),hand='hold',dir=(-.1,.25,1),z='top',over=torch);im=s.chhat(t,W,H,[(0,((-.75,-3.35,15.25),(.02,-1.4,15.80),50,.05)),(w-.10,((.35,-2.55,15.95),(-.06,-1.5,16.02),44,-.04))],{'head':(0,.08,0),'hR':T_,'hL':dict(p=(-.20+j,.30,lerp(.70,1.0,u)-j),hand='fist',dir=(.3,.2,1),z='top')},face('gussa' if t<w else 'dara',eyes='dot',look=(.1,-.6),mouth='flat' if t<w else 'wavy',brow=(.03,-.05)),p=P);return im
    def t2(s,t,T,W,H):
        T0=[wt('n23',q)-s.t0-.02 for q in('flash','two','three')];k=max([0]+[1-(t-a)/.36 for a in T0 if 0<=t-a<.36]);q=np.array([0,8.35,16.15]);im=s.go(t,W,H,'maidan',ANDH(expo=1.45+.25*k),[(0,((-3.8,-12.5,1.5),(.3,10.,10.6),66,.05))],[('leom',{**khada(t),'hR':dict(p=(.10,.30,1.35),hand='hold',dir=(-.1,.2,1),z='top')},face('normal'),(0,8.55,14.72),PI)],[s.minar.at((0,10.,0)),s.taal.at((0,10.,0)),s.barf(t*1.3,-2,-7.,140,9)],free=True,hide=KHAMBA)
        if k>0:x,y=s.px(q);im=G(im,x,y,1500,k=1.1*k);im=G(im,x,y,420,(1.,1.,.92),1.4*k);im=FX.sparkle(im,x,y,380*k+1,1.,.4)
        return im
    def t3(s,t,T,W,H):
        im=s.chhat(t,W,H,[(0,((.10,-3.05,15.80),(.0,-1.4,15.86),42,-.03))],{'head':(0,.03,0),'hR':dict(p=(.36,.24,1.20),hand='hold',dir=(-.15,.3,1),z='top',over=torch),'hL':dict(p=(-.12,.30,1.0),hand='fist',dir=(.3,.2,1),z='top')},face('dukhi',eyes='dot',look=(0,-.1),mouth='smile'),p=(.0,-1.35,14.71));x,y=s.px((-.34,-1.7,16.15));return G(im,x,y,700,k=.55)
    def u1(s,t,T,W,H):return s.chhat(t,W,H,[(0,((-1.05,-3.5,15.6),(.35,-1.3,15.66),50,.05))],{'head':(.20,-.04,0),'hR':dict(p=(.17,.32,.92),hand='hold',dir=(-.1,.5,.8),z='top',over=torch)},face('dukhi',eyes='dot',look=(.2,.2),mouth='wavy'),p=(.0,-1.35,14.71),dad=({'head':(-.15,-.05,0)},face('dukhi',eyes='dot',look=(.1,.3),mouth='line'),(.98,-1.20,14.71),PI))
    def u2(s,t,T,W,H):
        im=s.go(t,W,H,'minar_top',ANDH(expo=1.42),[(0,((-1.6,-7.5,17.6),(.2,-1.,15.6),50,.03) if False else ((-3.4,7.6,18.4),(.6,-12.,10.),64,.04))],[('leom',khada(t),face('normal'),(.0,-1.40,14.71),PI),('dad',khada(t+1),face('normal'),(.95,-1.25,14.71),PI)],[barish_up(t*1.2,190,1.5,2.5,13.5,7)],free=True);k=float(E3((t-(T-.45))/.42));return (im*(1-k)).astype(np.uint8) if k>0 else im
def barish_up(t,n,x,y,z0,h):
    """snow in the air high above the ground, around (x,y), from z0 up"""
    r=np.random.default_rng(1);L=[]
    for i in range(n):
        a,b,p=r.uniform(x-5,x+5),r.uniform(y-3.5,y+3.5),r.uniform(0,h);zz=(p-1.1*t)%h;L.append(((a+.25*S_(t*1.5+i),b,z0+zz),(.034,.034,.034),(0,0,.1*i)))
    return tukde(L,('#ffffff','#eaf2ff'))
def khaali(W=640,H=292):
    im=np.zeros((H,W,3),np.uint8);im[:]=(38,60,130);[cv2.line(im,(i*70-200,H),(i*70,0),(52,80,160),22,cv2.LINE_AA) for i in range(12)];return im
def das_card(W=420,H=320):
    """a child's drawing on the wall: TOMORROW 10"""
    im=np.full((H,W,3),(255,250,235),np.uint8);likho_(im,'TOMORROW',W/2,56,40,(70,90,190));likho_(im,'10',W/2,H*.60,130,(229,56,59),thick=18);[cv2.circle(im,(x,y),13,c_,-1,cv2.LINE_AA) for x,y,c_ in((50,110,(255,194,26)),(370,120,(87,181,58)),(60,270,(63,159,224)),(365,265,(255,143,163)))];cv2.rectangle(im,(3,3),(W-4,H-4),(200,150,90),6);return im
MUSIC=dict(raag='khamaj',sa=50,tempo=112,seed='watchman4',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(2,1),(0,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.6,fade_out=.9)
def music(M):
    A=at;M.bed('masti',0,A('n2')-.2,.50,.70);M.bed('rahasya',A('n2'),A('n3')-.2,.40,.55);M.bed('masti',A('n3'),A('n4')-.2,.45,.55);M.bed('udaas',A('n4'),A('n5')-.2,.35,.50);M.motif('musicbox',wt('n4','two'),2,.55,52,A('n5')-.4,2)
    M.bed('rahasya',A('n5'),wt('n5','whole')-.1,.50,.90);M.bed('tanav',A('n6'),A('n9')-.2,.50,.80);M.hit(wt('n7','click')-.02,.5);M.bed('tanav',A('n9'),A('n10')-.2,.50,.85);M.bed('jung',A('n10'),A('chief1')-.2,.45,.75);M.bed('masti',A('chief1'),A('n12')-.2,.40,.50);M.bed('pyaar',A('n12'),A('n13')-.2,.35,.50)
    M.bed('rahasya',A('n13'),A('n14')-.2,.40,.75);M.bed('pyaar',A('n14'),A('leo1')-.2,.40,.55);M.bed('rahasya',A('leo1'),A('n16')-.2,.45,.85);M.bed('jeet',A('n16'),A('n18')-.2,.50,.75);M.bed('jung',A('n18'),wt('n18','but')-.1,.65,.90);M.bed('tanav',wt('n18','but'),wt('n19','your')-.2,.55,.75)
    M.bed('udaas',wt('n19','your'),A('n21')-.2,.35,.60);M.bed('pyaar',A('n21'),A('n22')-.2,.35,.60);M.motif('musicbox',wt('n21','and')+.1,2,.6,55,A('leo2')-.3,2);M.bed('jung',A('n22'),wt('n22','the',3)-.1,.55,.85);M.bed('udaas',wt('n22','the',3),A('n23')-.2,.30,.40,False);M.bed('rahasya',A('n23'),wt('n23','one')-.1,.35,.60);M.hit(wt('n23','flash')-.03,.35);M.bed('udaas',A('n24'),END_-.3,.30,.45,False)
def sound(A_):
    a=at;w=wt;A_('sting-tech-short',.05,.30);A_('cloth-1',w('n1','lose')-.05,.18)
    for q in(0.,.40,.80):A_('swish-hard',w('n1','by')-.10+q,.22)
    A_('shimmer-short-sparkle',w('crane1','cranelock')-.05,.30);A_('metalClick',w('crane1','cranelock')-.10,.25);[A_('impact-deep-soft',w('crane1','no',i)-.03,.24) for i in(1,2,3)];A_('click2',w('crane1','knows')-.05,.28);A_('shimmer-short-soft',w('crane1','face'),.24);A_('unlock-1',w('crane1','face')+.05,.25)
    [A_('click2',x,.24,0,1.+.1*i) for i,x in enumerate((a('n2')+.10,w('n2',"there's")+.05,w('n2','every')+.05))];A_('shimmer-short-soft',w('n2','blue')-.05,.20);A_('impactWood_light_000',w('n3','refuses')-.05,.22);A_('click1',w('novak1','toaster')+.03,.45);A_('metalClick',w('novak1','toaster')+.05,.30)
    A_.amb('wind-1',a('n4'),a('n5'),.05,0,80,900);A_.amb('clock_tick-1',w('n4','and'),w('n4','two')-.1,.12);A_.amb('bird-1',w('n4','two'),w('n4','now')-.1,.05);A_('footstep_concrete_001',w('n4','stay')+.1,.15);A_('footstep_concrete_002',w('n4','stay')+.6,.15)
    A_.amb('clock_tick-1',a('n5'),w('n5','the')-.1,.18);A_.amb('wind-2',w('n5','wind')-.1,a('n9'),.16,0,90,1600);A_('whoosh-slow-soft',w('n5','scream')-.1,.30);[A_('click1',w('n5','flicker')-.3+.16*i,.24,0,.9+.1*(i%3)) for i in range(4)];A_('click1',w('n5','black')-.05,.45,0,.7);A_('impact-deep-soft',w('n5','black')-.05,.55)
    A_('click2',w('n6','camera')+.0,.22,0,.7);A_('sting-tech-short',w('n6','red')-.10,.30,0,.7);A_('metalClick',a('n7')-.02,.50,0,.8);A_('impactMetal_medium_001',a('n7')+.0,.45);[A_(f'impactWood_light_00{i%3}',a('n8')+.05+.22*i,.28) for i in range(6)];A_('heartbeat-1',a('n8')+.1,.25)
    A_.amb('ocean_wave-1',w('n9','hear'),w('n9','under')-.1,.10);A_('creak1',w('n9','pipe')-.4,.40);A_('creak3',w('n9','just')-.1,.36);A_('impactMetal_heavy_000',w('n9','burst')-.03,.50);A_('hiss-1',w('n9','burst'),.45);A_.amb('ocean_wave-1',w('n9','burst'),w('leo1','two')-.1,.17);A_.amb('wind-1',a('n9'),a('n24'),.07,0,80,1000)
    A_('shimmer-short-soft',w('n10','lock')-.05,.24);A_('cloth-1',w('n10','never'),.15);A_('squish-1',w('n10','boots')-.1,.32);A_('swish-medium',a('mom1')-.05,.16);[A_(f'footstep_concrete_00{i%4}',a('n11')+.02+.17*i,.24) for i in range(3)];A_('squish-1',w('n11','slip')+.12,.48);A_('impactSoft_medium_000',w('n11','slip')+.16,.35);[A_(f'footstep_concrete_00{i%4}',w('n11','the')+.05+.26*i,.20) for i in range(3)]
    [A_('impactGlass_light_00%d'%(i%3),w('n11','bang')+.02+.21*i,.40) for i in range(5)];A_('click1',w('n11','flashlight')-.05,.30);A_('swish-medium',w('chief1','both')-.05,.16);A_('heartbeat-1',w('n12','old')-.1,.25);[A_('click2',w('n13','new')+.12*i,.16,0,.7) for i in range(3)];A_('scratch_001',w('n13','plastic')-.05,.28);A_('shimmer-short-soft',w('n13','keyhole')-.05,.26);A_('chain-1',w('n13','ring'),.26);A_('chain-2',w('n13','three')+.1,.30);A_('chain-1',w('n13','keys'),.30)
    A_('whoosh-fast-soft',w('n14','because')-.10,.22);A_('impactWood_light_001',w('n14','blocks')-.05,.26);A_('chain-1',w('n14','this')-.05,.26);A_('shimmer-short-sparkle',w('leo1','blue')-.08,.30);[A_('metalClick',w('leo1',q)-.05,.28,0,p) for q,p in(('brass',.9),('bite',1.2))];[(A_('metalClick',w('n15','clink',i),.42,0,1.+.06*i),A_('chain-2',w('n15','clink',i)+.03,.22)) for i in(1,2,3)];A_('scratch_002',w('n15','slides')-.03,.36);A_('shimmer-short-soft',w('n15','blue')-.05,.26)
    A_('impactGlass_medium_000',w('n16','break')+.04,.50);A_('plastic-2',w('n16','break')+.08,.34);A_('unlock-1',w('n16','turn')+.02,.50);A_('doorOpen_001',w('n16','opens')-.10,.40);A_('cloth1',w('n17','picks')+.05,.28);A_('impactSoft_medium_001',w('n17','lose')+.12,.34);A_('pop-1',w('n17','same')-.10,.20);A_('chain-1',w('dad2',"let's")-.05,.34)
    for i in(1,2,3):A_('unlock-1',w('n18','click',i)-(.12 if i==3 else 0),.55,0,.95+.06*i);A_('doorOpen_000',w('n18','click',i)+.05,.30)
    [A_(f'footstep_concrete_00{i%4}',w('n18',"he's")+.35+.23*i,.22) for i in range(9)];A_('whoosh-fast-soft',w('n18','seen')-.12,.30);A_('squish-1',w('n18','ankles')-.05,.32);A_('squish-1',w('n18','knees')-.05,.38,0,.85);A_.amb('ocean_wave-1',a('n18'),a('n22')-.1,.16);A_('impact-deep-soft',w('n19','thousands')-.05,.35);A_('chain-2',w('n19','ring')-.05,.26);A_('heartbeat-1',w('n19','first')-.05,.28)
    [A_('impactGlass_light_00%d'%(i%3),a('n20')+.05+.24*i,.32) for i in range(7)];A_('doorOpen_000',w('n20','opened')-.05,.24);A_('shimmer-short-soft',w('n20','opened')+.10,.18);[A_('click1',w('n21','that')+.1+.42*i,.20) for i in range(3)];A_('whoosh-slow-soft',w('n21','remember')-.1,.22);A_('shimmer-short-soft',w('n21','little')-.05,.20);A_('chime-1' if False else 'shimmer-short-sparkle',a('leo2')-.05,.18)
    [A_(f'footstep_concrete_00{i%4}',a('n22')+.05+.25*i,.26) for i in range(11)];A_.amb('wind-2',w('n22','at')-.1,END_,.22,0,90,1700);A_('whoosh-slow-soft',w('n22','throws')-.25,.42);A_('cloth2',w('n22','throws'),.25);A_('heartbeat-1',w('n23','hands')-.05,.30)
    for q in('flash','two','three'):A_('click1',w('n23',q)-.03,.50);A_('shimmer-short-soft',w('n23',q),.24)

from engine.studio import *
import cairo
NAAM='paanch-minute-aur-20s'
BACHA=dict(voice='purush2',pitch=1.32,speed=1.18)
JAWAN=dict(voice='purush2',pitch=.98,speed=1.2);BABA=dict(voice='purush2',pitch=.86,speed=1.05);MAA=dict(voice='mahila',speed=1.22);SIR=dict(voice='purush',speed=1.2)
LINES=[('l1','सोचो, हर पाँच मिनट और पर, तुम बूढ़े होते जाओ!',dict(speed=1.22)),
 ('m1','गोलू, उठो!',{**MAA,'gap':.20}),('g1','बस पाँच मिनट और!',{**BACHA,'gap':.12}),
 ('m2','स्कूल की बस आ गई!',{**MAA,'gap':.55}),('g2','पाँच मिनट और!',{**JAWAN,'gap':.15}),
 ('l2','आँख खुली, तो जवानी जा चुकी थी!',dict(speed=1.2,gap=.60)),
 ('l3','पर स्कूल तो जाना था!',dict(speed=1.2,gap=.30)),
 ('t1','गोलू कहाँ है?',{**SIR,'gap':.45}),('g3','हाज़िर, सर!',{**BABA,'gap':.12}),
 ('t2','इतनी देर?',{**SIR,'gap':.30}),('g4','बस पाँच मिनट, सर!',{**BABA,'gap':.12})]
PLANTS={'budhapa':('l1','g4')}
PI=math.pi
from engine.toon import hx
class Buddha(Toon):
    """long silver beard that hangs over the chest"""
    lamba=1.
    def head_(s,p,T):
        super().head_(p,T);R,(x,y)=T['HR'],T['hc'];rv,rx=T['rv'],T['rx'];c=p.c;L=p.lw;col=hx(s.mooch_col);sw=T['q'].get('string',0.)*.10+T['q'].get('hawa',0.)
        top=[]
        for a in np.linspace(-1.25,1.25,21):
            r,u,d=rv(rx(a,-.16-.60*math.cos(a)**1.5))
            if d>-.02:top.append((r*R,-u*R))
        if len(top)<4:return          # seen from behind
        cx=rv(rx(0,-.70))[0]*R;x0,y0=top[0];x1,y1=top[-1]
        if x0>x1:top=top[::-1];x0,y0,x1,y1=x1,y1,x0,y0
        tip=(cx+sw*R,R*(1.0+.92*s.lamba));c.save();c.translate(x,y);c.move_to(x0,y0);[c.line_to(*q) for q in top[1:]]
        def side(a,b,n,sg):        # scalloped locks from a to b
            a,b=np.array(a),np.array(b);P=[]
            for i in range(n+1):
                k=i/n;q=a+(b-a)*k;P.append(q+np.array([sg*R*.30*math.sin(math.pi*k)**.8,0]))
            for u,v in zip(P,P[1:]):m=(u+v)/2;o=np.array([sg*R*.11,R*.05]);c.curve_to(*(u+o),*(m+o*1.3),*v)
        side((x1,y1),tip,4,1);P0=[]
        a,b=np.array(tip),np.array((x0,y0))
        side(a,b,4,-1);c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(L);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_width(L*.6);c.set_source_rgba(*p.ink,.45)
        for q,l in((-.26,.42),(0,.62),(.26,.42)):X=cx+q*R;c.move_to(X,R*1.0);c.curve_to(X+.04*R,R*(1.0+l*.35),X-.04*R+sw*R*.4,R*(1.0+l*.6),X*.6+cx*.4+sw*R*.6,R*(1.0+l*s.lamba));c.stroke()
        c.restore()
# ---- fast camera: inside every shot the camera jumps from key to key. (time in the shot, eye, look, fov, roll)
G=(.2,-.1,1.24);B=(-2.08,1.55,1.22);SR=(-1.2,2.4,1.31);BG=(-.34,.3,1.13);RJ=(.46,.3,1.12)
CAM=dict(
 s1=[(0,(1.5,-3.4,.85),(.2,-.1,1.1),60,.12),(.16,(.35,-1.85,1.22),G,48,0),(.92,(-1.35,-1.75,.75),(.2,-.1,1.16),52,-.10),(1.42,(.15,-1.55,1.32),G,46,.03)],
 s2=[(0,(-.9,-3.5,1.45),(.2,-.1,1.),54,0),(.46,(1.65,-2.4,1.0),(.2,-.1,1.12),50,.08),(1.02,(-1.25,-2.1,.70),(.2,-.1,1.10),54,-.09)],
 s3=[(0,(.5,-3.4,1.5),(-.55,-.1,1.05),58,-.08),(.10,(-.85,-2.0,1.2),(-.66,-.1,1.33),48,.04),(.62,(-.60,-1.65,1.25),(-.58,-.1,1.35),48,-.05)],
 s4=[(0,(.7,-2.7,1.9),(-1.2,1.,.9),58,.05),(.14,(-1.1,-1.0,1.55),B,46,0),(.80,(-1.55,-.55,1.40),B,44,.05),(1.26,(-2.75,-.55,1.25),B,48,-.08)],
 s3b=[(0,(.35,-2.7,1.35),(-2.0,1.5,1.),52,.05),(.08,(.45,-2.5,1.30),(-.42,.1,1.16),52,-.03),(.62,(-.15,-1.75,1.2),(-.42,.1,1.28),48,.06),(1.18,(-1.0,-1.5,1.60),(-2.05,1.5,1.08),48,0)],
 s5=[(0,(-2.75,-.62,1.32),B,46,.04),(.52,(-2.25,-.25,1.32),(-2.08,1.55,1.27),46,-.05),(1.06,(-1.35,-.75,1.30),(-2.08,1.55,1.16),50,.07)],
 s10=[(0,(-2.05,.05,1.40),(-2.08,1.6,1.36),36,0),(.46,(-1.95,-.45,1.38),(-2.08,1.55,1.21),46,.05),(.88,(-1.35,-.45,1.15),(-2.08,1.55,1.16),48,-.06)],
 s11=[(0,(-1.45,-1.8,.50),(.2,-.1,1.12),56,-.08),(.36,(1.65,-1.8,.60),(.2,-.1,1.14),54,.09),(.72,(.2,-1.75,1.1),(.2,-.1,1.20),50,0)],
 s12=[(0,(1.5,-3.5,.75),(.25,0,1.02),58,.03),(.50,(3.0,-1.7,.55),(.05,0,1.05),52,-.08),(1.06,(-.4,-3.0,1.9),(.35,0,.98),58,.07)],
 s6=[(0,(-2.7,-.7,1.35),(-1.2,2.4,1.2),52,.05),(.12,(-2.25,.35,1.25),SR,46,0),(.66,(-.55,.55,1.15),SR,46,.06)],
 s7=[(0,(.8,-2.5,1.4),(.6,.3,1.05),52,-.05),(.08,(-.45,-1.45,1.12),BG,50,.03),(.62,(.25,-2.3,1.30),(.05,.3,1.06),50,0),(.98,(.20,-1.25,1.12),RJ,46,-.06)],
 s13=[(0,(-.3,-.2,1.2),SR,50,.06),(.08,(-.65,.62,1.12),SR,46,-.06),(.48,(-1.05,.85,1.22),SR,44,.03)],
 s14=[(0,(-1.4,-1.55,1.10),BG,48,.04),(.56,(.35,-1.30,1.08),BG,48,-.06),(1.10,(-.45,-1.10,1.16),(-.34,.3,1.16),46,.03)],
 s15=[(0,(.40,-1.45,1.15),RJ,48,0),(.56,(1.40,-1.10,.90),RJ,50,.09),(1.00,(-.30,-2.0,1.05),(.10,.35,1.08),54,-.06),(1.34,(.15,-1.95,1.32),(.10,.35,1.08),50,0)])
SWING=.17
class Kahani(Film):
    def fastcam(s,n,t):
        """returns camera and the amount of motion in this instant"""
        K=CAM[n];i=max(j for j,k in enumerate(K) if t>=k[0]-1e-6);at=lambda k,u:(np.array(k[1],float)+(np.array(k[2],float)-np.array(k[1],float))*min(.22,.13*u),np.array(k[2],float),k[3],k[4])
        a=at(K[i],t-K[i][0])
        if i==0:return a,0.,(0,0)
        u=(t-K[i][0])/SWING
        if u>=1:return a,0.,(0,0)
        o=at(K[i-1],K[i][0]-K[i-1][0]);k=float(E3(u));m=tuple(x+(y-x)*k for x,y in zip(o,a));d0,d1=[(q[1]-q[0]) for q in(o,a)];turn=math.atan2(d1[0],d1[1])-math.atan2(d0[0],d0[1]);side=float(np.dot(a[0]-o[0],(math.cos(turn/2),0,0)));zoom=np.linalg.norm(d0)/np.linalg.norm(d1)-1
        return m,math.sin(math.pi*u),(abs(turn)*1.1+abs(side)*.18,zoom)
    def scene(s,place,cam_,light='din',actors=(),**k):
        n=s.shotname;t=s.now-s.t0;c,s.mv,s.kind=s.fastcam(n,t)
        if n=='s12':x=-3.6+4.*t;c=(c[0]+[x,0,0],c[1]+[x,0,0],c[2],c[3])
        if n in('s3b',):k.pop('main',None)
        k.pop('focus',None);k.pop('ap',None);W,H=k.get('W',1920),k.get('H',1080);im=super().scene(place,c,light,actors,**k)
        if s.mv>.02:
            w,z=s.kind
            if w>.05:im=FX.lineblur(im,0.,W*min(.085,.05*w+.01)*s.mv)
            if abs(z)>.12:im=FX.zoomblur(im,W*.5,H*.45,min(.09,abs(z)*.07)*s.mv)
        return im
    def frame(s,i,W,H):
        t=i/30;q=[q for q in s.shots if t<q[2]-1e-6];s.shotname=q[0][0] if q else None;return super().frame(i,W,H)
    cuts=[('s1',1.80),('s2',3.40),('s3',4.50),('s4',6.25),('s3b',7.82),('s5',9.35),('s10',10.65),('s11',11.75),('s12',13.40),('s6',14.55),('s7',15.80),('s13',16.70),('s14',18.32),('s15',20.)];END=20.
    def people(s):
        s.chadar=Thing();s.chadar.box(0,0,0,1.44,1.05,.24,'#2f7dc0','cloth',.10);s.chadar.box(0,.50,.17,1.45,.20,.09,'#ffffff','cloth',.04)
        kid=dict(top='school',top_col='#ffffff',trim='#e5383b')
        return dict(golu=Toon('golu',size=.88),bada=Toon('bada',size=.98,mooch='badi',mooch_col='#2a1a3e'),
            budha=Buddha('budha',size=.96,hair_col='#bdb8da',age='boodha',mooch='badi',mooch_col='#bdb8da'),budha_b=Buddha('budha_b',size=.96,hair_col='#bdb8da',age='boodha',mooch='badi',mooch_col='#bdb8da',acc=('basta',)),raju_j=Toon('raju_j',size=.93,hair='spiky',hair_col='#7a3a14',bottom='shorts',bottom_col='#2c3a86',mooch='badi',mooch_col='#5a2a10',**kid),raju_b=Buddha('raju_b',size=.92,hair='spiky',hair_col='#bdb8da',age='boodha',mooch='badi',mooch_col='#bdb8da',bottom='shorts',bottom_col='#2c3a86',**kid),chacha=Toon('chacha',hair='chhote',hair_col='#2a1a3e',top='kurta',top_col='#f3e3c0',bottom='pyjama',bottom_col='#ffffff',mooch='chhoti',wide=1.15),
            maa=Toon('maa',hair='juda',hair_col='#7a3f1c',top='saree',top_col='#1f8a7a',inner='#d1335b',trim='#ffcf3a',lash=True,acc=('bindi','choodi')),
            sir=Toon('sir',hair='side',hair_col='#4a3a66',top='sweater',top_col='#7a4bb0',trim='#ffffff',bottom='suit',bottom_col='#4a4668',mooch='chhoti',glasses='#33304a',shoe='#4a4668'),
            pinky=Toon('pinky',size=.88,hair='choti',bottom='skirt',bottom_col='#2c3a86',lash=True,**kid),raju=Toon('raju',size=.88,hair='spiky',hair_col='#7a3a14',bottom='shorts',bottom_col='#2c3a86',**kid))
    # 1 hook: an old man in Golu's hoodie finds his own beard
    def s1(s,t,T,W,H):
        k=out(t/T,3);j=.03*S(t*22);q={**chaunk(t),'string':S(t*8),'sir':1.05,'head':(.10*S(t*4),-.04,.06*S(t*3)),'hL':dict(p=(-.33,.20,1.02+j),hand='open',dir=(-.4,.3,1),z='top'),'hR':dict(p=(.33,.20,1.02-j),hand='open',dir=(.4,.3,1),z='top')}
        im=s.scene('kamra',(lerp((1.0,-3.1,.95),(.45,-2.05,1.12),k)+shake(t,.03),(.2,-.1,1.24),50,.06-.06*k),'ghar_din',[('budha',q,face('hairan',pupil=.75,mouth='open',k=.55,look=(.25*S(t*5),.15),sweat=.2+t*.25),(.2,-.1),PI-.10)],W=W,H=H,focus=2.2,ap=.0022,main='budha');return im
    # 2 the rule, seen in three steps
    def s2(s,t,T,W,H):
        a,b=.58,1.12;n='golu' if t<a else 'bada' if t<b else 'budha';h=t-(b if t>b else a if t>a else -9)
        g=1+.22*math.exp(-7*h)*math.cos(h*26) if h<5 else 1.;f=face('khush',blink=0) if n=='golu' else face('hairan',look=(0,.6)) if n=='bada' else face('dukhi',mouth='wavy',sweat=.3+t*.2)
        im=s.scene('kamra',(lerp((-.9,-3.4,1.45),(-.25,-2.9,1.28),E3(t/T)),(.2,-.1,.98),54),'ghar_din',[(n,{**khada(t),'sir':float(g),'lean':.10 if n=='budha' else 0.,'string':S(t*9)},f,(.2,-.1),PI+.12)],W=W,H=H);x,y=s.px((.2,-.1,1.25))
        for t0 in(a,b):im=FX.pop(im,x,y,t-t0,430)
        return im
    # 3 maa
    def s3(s,t,T,W,H):
        m=s.mouth(s.now,'m1');k=out(t/T);p=(-.55,-.10);return s.scene('kamra',(lerp((-1.05,-2.25,1.12),(-.85,-1.95,1.20),k),(-.68,-.1,1.35),50,.04),'ghar_din',[('maa',{**kamar(t),'lean':.08+.05*m,'head':(0,-.05,.07*m)},face('gussa',mouth='talk' if m>.08 else 'flat',k=m,eyes='half',brow=(.02,.22)),p,PI-.42),s.bed(t,'golu',face('neend'),1.,0.,-.3)],props=[s.chadar.at((-2.1,.86,.50))],W=W,H=H,focus=2.0,ap=.003,main='maa')
    # 4-5 in bed: five more minutes, and the years go by
    def bed(s,t,n,f,g,up,extra=0.):
        q={**zameen(t),'sir':float(g),'head':(.05,-.10,.16+.03*S(t*2)),'hR':dict(p=(.47,.10,lerp(.45,1.10,up)),hand='open',dir=(.1,.2,1),z='top'),'hL':dict(p=(-.26,.22,.36),hand='flat')};return (n,q,f,(-2.1,1.62,.50),PI-.12-extra)
    def s4(s,t,T,W,H):
        m=s.mouth(s.now,'g1');t0=1.42;o=t>t0;h=t-t0;g=1+.25*math.exp(-7*h)*math.cos(h*26) if o else 1.;f=face('neend',mouth='talk' if m>.08 else 'line',k=m) if not o else face('hairan',eyes='half',mouth='line')
        im=s.scene('kamra',(lerp((-.55,-1.75,1.75),(-1.05,-1.15,1.55),E3(t/T)),(-2.02,1.45,1.12),46),'ghar_din',[s.bed(t,'bada' if o else 'golu',f,g,out(t/.35),-.52)],props=[s.chadar.at((-2.1,.86,.50))],W=W,H=H);return FX.pop(im,*s.px((-2.1,1.55,1.32)),t-t0,430)
    def s5(s,t,T,W,H):
        m=s.mouth(s.now,'g2');t0=1.15;o=t>t0;h=t-t0;g=1+.28*math.exp(-7*h)*math.cos(h*26) if o else 1.;f=face('neend',mouth='talk' if m>.08 else 'line',k=m) if not o else face('hairan',eyes='wide',mouth='o',k=.5)
        im=s.scene('kamra',(lerp((-2.75,-.62,1.32),(-2.50,-.30,1.36),E3(t/T)),(-2.08,1.6,1.24),44,.05),'ghar_din',[s.bed(t+2,'budha' if o else 'bada',f,g,out(t/.3)*(1-out((t-t0)/.2)*o),-.2)],props=[s.chadar.at((-2.1,.86,.50))],W=W,H=H);return FX.pop(im,*s.px((-2.1,1.55,1.36)),t-t0,520,2)
    # 6-7 school: the last joke
    def s6(s,t,T,W,H):
        m=s.mouth(s.now,'t1');k=E3(t/T);return s.scene('kaksha',(lerp((-2.5,.05,1.22),(-2.2,.42,1.26),k),(-1.2,2.4,1.27),46),'ghar_din',[('sir',{**pakad((0,.32,.90),t),'over':None,'hR':dict(p=(.10,.32,.92),hand='hold',dir=(-.3,.3,1),z='top',over=cheez('kitaab')),'head':(.25*S(t*3.),-.02,0)},face('soch',mouth='talk' if m>.08 else 'flat',k=m,look=(.5*S(t*4),.1)),(-1.2,2.4),PI+.30)],W=W,H=H,focus=2.3,ap=.002,main='sir')
    def s7(s,t,T,W,H):
        m=s.mouth(s.now,'g3');k=E3(t/T);u=out(t/.25);r=E3((t-.35)/.25)
        A=[('budha',{**baitha(t,mez=.62),'hR':dict(p=(.46,.04,lerp(.8,1.32,u)),hand='open',dir=(.1,0,1),z='top'),'head':(0,.02,.05*S(t*7))},face('khush',eyes='dot',mouth='talk' if m>.08 else 'smile',k=m,blink=blink(t+1.6)),(-.34,.30),PI),
           ('raju',{**baitha(t+1,mez=.62),'side':.14*r,'head':(.65*r,0,-.10*r)},face('hairan',look=(-.6*r,0),mouth='o' if r>.5 else 'line',k=.5),(.42+.08*r,.30),PI),
           ('pinky',{**baitha(t+2,mez=.62),'head':(.6*r,0,0)},face('hairan',look=(.6*r,0)),(-2.16,.30),PI)]
        return s.scene('kaksha',(lerp((.55,-2.75,1.50),(-.05,-2.15,1.34),k),(-.12,.35,1.06),50),'ghar_din',A,W=W,H=H)
    # maa again, the bus is here
    def s3b(s,t,T,W,H):
        m=s.mouth(s.now,'m2');k=E3(t/T);return s.scene('kamra',(lerp((1.55,-3.2,1.45),(1.05,-2.75,1.35),k),(-.35,.2,1.10),54,-.03),'ghar_din',[('maa',{**ishara((1,.25,.25),'L',t),'lean':.05+.05*m,'head':(.25,0,.05*m)},face('gusse_me_chillana' if m>.08 else 'gussa',k=.3+.6*m,look=(-.5,0)),(-.45,.1),PI-.30),s.bed(t,'bada',face('neend'),1.,0.,-.3)],props=[s.chadar.at((-2.1,.86,.50))],W=W,H=H)
    # the discovery
    def s10(s,t,T,W,H):
        d=E3((t-.55)/.3);b=1.-out((t-.12)/.2)
        return s.scene('kamra',(lerp((-1.95,-.55,1.42),(-2.02,-.05,1.36),E3(t/T)),(-2.08,1.6,1.22),42,-.04),'ghar_din',[('budha',{**zameen(t),'head':(0,-.02-.16*d,.05*S(t*3)),'hL':dict(p=(-.42,.22,.42),hand='open'),'hR':dict(p=(.42,.22,.42),hand='open')},face('hairan' if d>.5 else 'normal',blink=float(np.clip(b,0,1)),look=(0,.9*d),mouth='wavy' if d>.5 else 'line'),(-2.1,1.62,.50),PI+.05)],props=[s.chadar.at((-2.1,.86,.50))],W=W,H=H)
    def s11(s,t,T,W,H):
        k=out(t/T);a=S(t*13);return s.scene('kamra',(lerp((-.75,-2.3,.55),(-.45,-1.95,.62),k),(.2,-.1,1.14),56,-.06),'ghar_din',[('budha',{**khada(t),'string':1.3*a,'side':.03*a,'head':(.05*a,-.05,.06*a),'hL':dict(p=(-.13,.34,.86+.03*a),hand='fist',dir=(.4,.2,.5),z='top'),'hR':dict(p=(.13,.34,.80-.03*a),hand='fist',dir=(-.4,.2,.5),z='top')},face('rona',mouth='shout',k=.7),(.2,-.1),PI+.10)],W=W,H=H,main='budha')
    # late for school
    def s12(s,t,T,W,H):
        x=-3.6+4.*t;q=bhaag(t*2.);q.update(hawa=-.55+.10*S(t*17));e=(x+lerp(1.5,.7,t/T),-3.5,lerp(.75,1.15,t/T));im=s.scene('sadak',(e,(x+.25,0,1.02),58,.04*S(t*6)),'din',[('budha_b',q,face('dard',eyes='wide',mouth='open',k=.6,sweat=.2+t*.3),(x,0),PI/2+PI-.62),('chacha',{**chaunk(t),'head':(-.2+.3*t,0,0)},face('hairan',mouth='o'),(-.2,3.4,.12),PI),('pinky',khada(t),face('hairan',look=(-.4,0)),(2.3,3.5,.12),PI+.2)],W=W,H=H)
        X,Y=s.px((x-.4,0,.9));return FX.streaks(im,X,Y,-1,0,9,int(t*15),(120,340),170,a=.55,w=6)
    def s13(s,t,T,W,H):
        m=s.mouth(s.now,'t2');k=out(t/.4);return s.scene('kaksha',(lerp((-.35,.30,1.05),(-.62,.72,1.14),k),(-1.2,2.4,1.33),46,-.06),'ghar_din',[('sir',{**ishara((.35,.8,.0),'R',t),'lean':.10*k,'head':(0,-.05,.06*m)},face('gussa',mouth='talk' if m>.08 else 'frown',k=m,eyes='wide'),(-1.2,2.4),PI-.12)],W=W,H=H,focus=1.8,ap=.002,main='sir')
    def klass(s,t,g,gf,r,rf,gq={},rq={}):
        return [(g,{**baitha(t,mez=.62),**gq},gf,(-.34,.30),PI),(r,{**baitha(t+1,mez=.62),**rq},rf,(.46,.30),PI)]
    def s14(s,t,T,W,H):
        m=s.mouth(s.now,'g4');k=E3(t/T);return s.scene('kaksha',(lerp((-1.35,-1.55,1.10),(-1.05,-1.12,1.18),k),(-.30,.3,1.15),46,.03),'ghar_din',s.klass(t+2,'budha',face('sharm',eyes='dot',look=(.5*S(t*3),-.2),mouth='talk' if m>.08 else 'grin',k=m,sweat=.2+t*.2),'raju',face('bore',look=(-.6,0)),dict(hR=dict(p=(.40,.24,1.02),hand='open',dir=(.2,.2,1),z='top'),string=.6*S(t*5),head=(.05,.02,.10*S(t*4))),dict(head=(.5,0,0))),W=W,H=H,focus=1.8,ap=.0015,main='budha')
    # the rule was not only for Golu
    def s15(s,t,T,W,H):
        a,b=.14,.66;n='raju' if t<a else 'raju_j' if t<b else 'raju_b';h=t-(b if t>b else a if t>a else -9);g=1+.28*math.exp(-7*h)*math.cos(h*26) if h<5 else 1.;d=E3((t-.8)/.25)
        rf=face('bore') if t<a else face('hairan',look=(0,.7)) if t<b else face('hairan',eyes='wide',pupil=.7,mouth='open',k=.6,look=(0,.5*(1-d)))
        rq=dict(sir=float(g),string=S(t*9))
        if t>b:rq.update(hL=dict(p=(-.40,.12,lerp(.7,1.1,d)),hand='open',dir=(-.3,.2,1),z='top'),hR=dict(p=(.40,.12,lerp(.7,1.1,d)),hand='open',dir=(.3,.2,1),z='top'))
        im=s.scene('kaksha',(lerp((.35,-2.55,1.42),(.12,-2.05,1.34),E3(t/T)),(.10,.35,1.10),52),'ghar_din',s.klass(t+3,'budha',face('hairan',look=(.7,0),mouth='o') if t<1.05 else face('ghamand',look=(.0,0),mouth='smirk'),n,rf,dict(head=(-.55*E3((t-.2)/.2)*(1-E3((t-1.0)/.2)),0,0)),rq),W=W,H=H);x,y=s.px((.46,.3,1.18))
        for t0 in(a,b):im=FX.pop(im,x,y,t-t0,430)
        return im
MUSIC=dict(raag='khamaj',sa=50,tempo=118,seed=NAAM,motif=[(0,.5),(4,.5),(3,.5),(2,.5),(4,1),(0,1)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.4,fade_out=.6)
def music(M):
    M.bed('masti',0,3.4,.45,.65);M.bed('masti',3.4,8.9,.45,.7);M.hit(8.97,.45);M.bed('udaas',9.4,11.7,.4,.6);M.bed('jung',11.75,13.35,.5,.75);M.bed('samjhao',13.4,16.7,.35,.55,False);M.bed('rahasya',16.7,18.3,.35,.5,False);M.hit(18.46,.5);M.bed('masti',18.6,20.,.65,.8)
def sound(A):
    A('gasp-1',.03,.3);A.amb('bird-1',0,11.7,.05,.4)
    for t,g,v in((2.38,.4,.9),(2.92,.45,.6),(5.92,.5,.8),(8.97,.6,.55),(18.46,.5,.8),(18.98,.6,.55)):A('pop-1',t,g,0,v)
    A.steps([11.85,12.10,12.35,12.60,12.85,13.10],'pakka',.22);A.amb('crowd-1',13.4,20.,.04,0,200,2400);A.whoosh(.16,.18,500,1900,.5,.13);A.whoosh(12.25,.18,500,1900,.5,.13);A.whoosh(18.88,.18,500,1900,.5,.13)

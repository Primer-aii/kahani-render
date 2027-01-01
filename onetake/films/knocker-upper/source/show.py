"""She shot at windows, and people paid her: performance and the single camera path, keyed to timing.json."""
from world import *
from core import *
from core import _C,_R
MP=V(-.9,0,1.9);MQ=V(1.05,0,2.5)
SH0=[.34,W('hook',6)+.02,W('hook',9)+.02];HIT0=[.70,W('hook',6)+.36,W('hook',9)+.36];SHT=[RI,2,1]
COINS=[T0('pay')+.34+.30*i for i in range(5)]
GATE=W('late',4)+.16;LATE=W('late',5)+.05;RING=W('clock',3)-.05;TAG=W('clock',5)-.02
PUFF=W('human',4)-.06;SIGN=W('human',6)-.02
BANG=[W('door',3)-.02,W('door',3)+.26,W('door',5)+.02];WAKE=W('street',2)-.06;PAYS=W('free',2);CHEER=W('free',5)
OFF=T1('sd2')+.12;POLE=W('quiet',4)-.06;SCR0,SCR1=W('quiet',7)-.05,T1('quiet')+.10;DUCK=T0('mary')-.10
WHIP=W('tube',1)-.05;PCK=W('tube',4)-.05
S1,S2=W('tap',0)-.24,W('tap',1)-.20;TAP1,TAP2=W('tap',0)+.01,W('tap',1)+.01;LIT=T0('one')-.16
SIX=T0('six')-.28;OPN=T1('six')-.02;RUP=W('rosie',3)-.02;SHUT=T0('face')+.10;SHOW=W('face',7)-.12
ALLN=W('who',5)-.1;RAIN=W('cheap',1)-.28;CHP=W('cheap',4)-.02;VANM=W('cheap',8)+.06
OPN2=T0('noon')-.95;JOLT=W('noon',2)+.02;SHUT2=T1('noon')+.06;LEAN=T0('why')-.28
FLIP=T0('end')-.10;AIM=T1('end')+.18;S3=T1('end')+.58;NOSE=S3+.34
def night(t):return 1.-ramp(t,RAIN+.2,T1('cheap')-.1)
def shake(t):
    a=0.
    for c,k,d in((HIT0[0],.018,10.),(GATE,.05,7.),(LATE,.03,8.),(PUFF,.03,7.),(BANG[0],.045,9.),(BANG[1],.045,9.),(BANG[2],.055,8.),(TAP1,.012,12.),(TAP2,.012,12.),(CHP,.03,8.),(JOLT,.035,8.),(NOSE,.03,9.)):
        if t>=c:a+=k*exp(-d*(t-c))
    return a*V(sin(t*71+1),sin(t*83),0)
def opn(i):
    def f(t):
        k=ramp(t,OPN,OPN+.50)*(1-ramp(t,SHUT,SHUT+.45));q=ramp(t,OPN2,OPN2+.5)*(1-ramp(t,SHUT2,SHUT2+.32));return max(k,q if i==DI else 0.)
    return f
OA,OB=opn(RI),opn(DI)
ORD={2:0,1:1,3:2,4:3,0:4,5:5,6:6}
def lit(t,i):
    k=0.
    for c,j in zip(HIT0,SHT):
        if i==j:k=max(k,ramp(t,c+.05,c+.12)*(1-ramp(t,T0('place')-.3,T0('place'))))
    if i==DI:k=max(k,ramp(t,T0('notme')-.45,T0('notme')-.35)*(1-ramp(t,T0('place')-.3,T0('place'))))
    c=WAKE+.13*ORD[i];k=max(k,ramp(t,c,c+.06)*(1-ramp(t,OFF+.02,OFF+.16)))
    if i==RI:k=max(k,ramp(t,SCR1-.25,SCR1-.18)*(1-ramp(t,DUCK-.1,DUCK+.1)),ramp(t,LIT,LIT+.06)*(1-ramp(t,T0('who')-.1,T0('who')+.1)))
    return k*.95
def soft(f,t,n=6,fence=()):
    W_=0.;o=0.
    for i in range(-n,n+1):
        u=t+i/60
        if any((t<c)!=(u<c) for c in fence):continue
        w=1-abs(i)/(n+1);o=o+np.asarray(f(u),'d')*w;W_+=w
    return o/W_
REST={-1:((-.33,.12,.12),(0,0,0)),1:((.33,.12,.12),(0,0,0))}
def walk(t,r=8.,L=.24):
    return {s_:(s_*.13,max(0,sin(t*r+s_*pi/2))*.13,.02+L*cos(t*r+s_*pi/2)*-1) for s_ in(-1,1)}
SIT={-1:(-.15,.08,.46),1:(.15,.08,.46)}
def pack(p):
    h=p.get('hands',{});f=p.get('feet',{-1:(-.15,0,.02),1:(.15,0,.02)});v=[*p['pos'],p['yaw'],*p['head'],p.get('bend',0),p.get('lean',0),p.get('twist',0),p.get('jump',0)]
    for s_ in(-1,1):q=h.get(s_,REST[s_]);v+=[*q[0],*(q[2] if isinstance(q[1],str) else q[1]),*f[s_]]
    return v
def draw(T,who,fn,t,fence=()):
    p=fn(t)
    if p is None:return None
    def num(u):
        q=fn(u);return pack(q if q is not None else p)
    v=soft(num,t,6,fence);p.update(pos=tuple(v[:3]),yaw=v[3],head=tuple(v[4:7]),bend=v[7],lean=v[8],twist=v[9],jump=v[10]);H={};F={};k=11
    for s_ in(-1,1):
        o=p.get('hands',{}).get(s_,REST[s_]);kind=o[1] if isinstance(o[1],str) else 'mitt';H[s_]=(tuple(v[k:k+3]),kind,tuple(v[k+3:k+6]))+(tuple(o[3:]) if len(o)>3 else ());F[s_]=tuple(v[k+6:k+9]);k+=9
    p['hands']=H;p['feet']=F;p.setdefault('knee',(0,1,.4) if p.get('sit') else (0,.15,1));person(T,who,p);return p
def mug(b,s_,col='FFFFFF'):
    def f(q):
        for x in s_:h=q['hands'][x][0];b.cyl(h[0]*.96,h[1]+.10,h[2]+.09,.17,.19,.17,col,CLOTH);b.cyl(h[0]*.96,h[1]+.196,h[2]+.09,.14,.01,.14,'6B3A22',0);b.put('ring',h[0]*.96+.10,h[1]+.10,h[2]+.09,.12,.12,.2,col,CLOTH)
    return f
def _w(p,q):
    """torso-frame point of a drawn person to the world"""
    b=Batch();hip=.52-p.get('crouch',0.)*.2;x,y,z=p['pos']
    with b.pose(x,y+p.get('jump',0.),z,yaw=p['yaw']):
        with b.pose(0,hip,0,yaw=p.get('twist',0.),ax=p.get('bend',0.),az=p.get('lean',0.)):return b.world(*q)
def cup(d,T,c,t):
    T.cyl(*c,.17,.19,.17,'FFFFFF',CLOTH);T.b(c[0],c[1],c[2]+.086,.06,.06,.01,RED);d.cyl(c[0],c[1]+.097,c[2],.14,.012,.14,'6B3A22',0)
    for i in range(3):u=(t*.7+i/3)%1;d.ball(c[0]+.04*sin(u*7+i),c[1]+.16+.34*u,c[2],*(3*[.03+.04*u]),'FFFFFF',.5*(1-u)+.1)
def tubepts(p,L=1.25):
    """the rubber tube, from her lips along the line she is looking"""
    y,hp,_=p['head'];R=rot(y,hp,0);m=V(0,.76,0)+R@V(0,.165,.47);d=R@V(0,.03,1.);return m,d
def aimhands(p,g=0.):
    m,d=tubepts(p);a=m+d*.30;b_=m+d*.60;return {1:(tuple(a+V(.05,-.07,0)),(0,-.5,-.6),(1,-.5,.1)),-1:(tuple(b_+V(-.05,-.07,0)),(0,-.5,.6),(-1,-.5,.2))}
def drawtube(T,p,c='C8553C',L=1.25):
    m,d=tubepts(p);a=m-d*.02;P=[a+d*L*u+V(0,-.10*sin(pi*u)*.35,0) for u in np.linspace(0,1,7)];P=[_w(p,q) for q in P]
    for q,r in zip(P,P[1:]):rod(T,q,r,.085,c,CLOTH)
    rod(T,P[-1]-unit(P[-1]-P[-2])*.05,P[-1],.12,GOLD,METAL);return P[-1]
def face_to(a,b):return atan2(b[0]-a[0],b[2]-a[2])
WR=V(0,WY+.08,FZ+.02);HIPS={-1:((-.27,.10,.20),(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))}
def puffc(t,shots):
    """cheeks: 0 idle, up before each shot"""
    return max([ramp(t,c-.26,c-.05)*(t<c)+exp(-((t-c)/.05)**2)*(t>=c) for c in shots])
def mary(t):
    br=.2*sin(t*2.);f=dict(mouth='smile',lid=max(.25,blink(t,2)),brow=(.3,0),gaze=(0,.05));p=dict(face=f,breath=br)
    def aim(pos,tg,shots):
        k=puffc(t,shots);e=V(*pos)+V(0,1.9,0);dl=V(*tg)-e;pitch=-atan2(dl[1],np.hypot(dl[0],dl[2]));p.update(pos=tuple(pos),yaw=face_to(pos,tg),head=(0,pitch*.92,0),bend=-.06+.05*exp(-((t-min(shots,key=lambda c:abs(c-t)))/.06)**2));p['hands']=aimhands(p)
        f.update(mouth='O',mw=.55,mh=.45,lid=(.95,.10) if k>.3 else (.5,.15),brow=(.3+.3*k,.5),gaze=(0,0));p['_tube']=1;p['breath']=br+1.2*k
    if t<T0('pay')-.22:
        j=0 if t<SH0[0]+.5 else 1 if t<SH0[1]+.45 else 2;tg=V(HX[SHT[j]],WY+.08,FZ);aim(MP,tg,SH0[:1] if j==0 else SH0[1:2] if j==1 else SH0[2:]);return p
    if t<T0('place'):                        # coins in the tin
        g=sum(exp(-((t-c-.02)/.06)**2) for c in COINS);p.update(pos=tuple(MP),yaw=.10,head=(.05,-.10-.05*g,.05*sin(t*3)),hands={-1:((-.13,.34-.03*g,.44),(.5,0,0)),1:((.13,.34-.03*g,.44),(-.5,0,0))});f.update(mouth='grin' if g<.3 else 'laugh',lid=(.2,.2) if t<T1('pay') else (.95,.2),brow=(.6,-.1),gaze=(0,-.3+.5*(1-min(1,g))));p['_tin']=1;return p
    if PUFF<t<T0('door')-.1:
        k=ramp(t,PUFF,PUFF+.16);p.update(pos=(CLK[0],CLK[1]+.77,CLK[2]),yaw=.05,hands=HIPS,head=(0,-.05,.07*sin(t*4)),jump=.35*sin(pi*lim((t-PUFF)/.30)));f.update(mouth='grin' if t<SIGN else 'smile',lid=max(.2,blink(t,2)),brow=(.6,0))
        if t>SIGN-.1:p['hands']={-1:HIPS[-1],1:((.48,.60+.06*sin(t*9),.24),(0,0,-.4))}
        return p
    if DUCK-.45<t<T0('who')-.18:
        if t<WHIP-.1:p.update(pos=tuple(MQ+V(0,0,-.9*(1-ramp(t,DUCK-.45,DUCK+.35)))),yaw=.10,hands=HIPS,head=(0,-.12,.04),feet=walk(t,8) if t<DUCK+.3 else {-1:(-.18,0,.02),1:(.18,0,.02)});f.update(mouth='smirk',lid=.35,brow=(.5,.2));return p
        if t<S1-.34:                         # the tube, then the peas
            k=ramp(t,WHIP-.05,WHIP+.12);dn=ramp(t,PCK-.1,PCK+.15);p.update(pos=tuple(MQ),yaw=.10,head=(.05,-.05+.22*dn,.03),hands={1:(tuple(mix((.30,.10,.28),(.44,.86,.22),k*(1-.55*dn))),(0,0,-.2)),-1:(tuple(mix((-.27,.10,.20),(-.10,.16,.40),dn)),(.3,0,0))});p['_wand']=k;f.update(mouth='grin',lid=max(.15,blink(t,2)),brow=(.6,.1),gaze=(.3*(1-dn),.3-.9*dn));p['_rum']=dn;return p
        if t<LIT+.25:aim(MQ,WR,[S1,S2]);return p
        if t<T0('rosie')-.2:                 # she catches her pay
            p.update(pos=tuple(MQ),yaw=.55,head=(-.15,-.16,0),hands={1:((.24,.42,.46),(0,-.3,0)),-1:HIPS[-1]});f.update(mouth='smile',gaze=(-.2,.3),brow=(.5,0));return p
        ok=t>SHOW+.10;p.update(pos=tuple(MQ),yaw=face_to(MQ,WR),hands={-1:((.13,.34,.27),(.9,0,0),(-1,-.3,0)),1:((-.13,.40,.29),(-.9,0,0),(1,-.3,0))},head=(0,-.34,.04*sin(t*2)),feet={-1:(-.16,0,.02),1:(.16,.07*max(0,sin(t*16)),.04)})
        f.update(mouth='flat' if not ok else 'smile',lid=.42 if not ok else max(.15,blink(t,2)),brow=(.3,.5) if not ok else (.6,-.1),gaze=(0,.15));return p
    if T0('who')-.18<=t<RAIN+.12:            # up all night
        o=CHAIR;q=ramp(t,ALLN,ALLN+1.3);nod=.30*max(0,sin((t-ALLN)*5.2))*(t>ALLN);p.update(pos=(o[0],.06,o[2]-.15),yaw=.06,sit=True,feet={-1:(-.16,.02,.46),1:(.16,.02,.46)},head=(.05*sin(t),.02+nod,.05*sin(t*1.3)),hands={1:((.20,.26,.38),(0,0,0),(1,-.6,0)),-1:((-.20,.22,.36),(0,0,0),(-1,-.5,0))})
        f.update(mouth='flat',lid=.05 if nod<.08 else .55,wide=.45*(nod<.08),brow=(1.,-.2),gaze=(.15*sin(t*3),0));p['_cup']=1;p['_bags']=q;return p
    if RAIN+.12<=t<VANM:                     # walking off into the morning
        u=(t-RAIN-.12);p.update(pos=(3.6+1.15*u,0,4.3-.10*u),yaw=1.25,feet=walk(t,7,.2),head=(-.7,-.02,.03*sin(t*7)),hands={-1:((-.32,.14,.10+.14*sin(t*7)),(0,0,0)),1:((.26,.44,.30),(0,0,0))});f.update(mouth='smile',lid=max(.35,blink(t,2)),brow=(.5,-.5),gaze=(-.4,0));p['_wand']=.5;return p
    return None
def lying(d,T,who,x,t,br,f,tilt=.72,u=0.,end=None):
    """on the back, face tipped to us; u swings the whole body up to sitting at end"""
    y,z=UP+.04,FZ-1.75;th=u*pi/2;Yc=V(-cos(th),sin(th),0);Zc=mix(V(0,cos(tilt),sin(tilt)),V(0,0,1),u);Zc=unit(Zc-Yc*(Zc@Yc));R=np.stack([np.cross(Yc,Zc),Yc,Zc],1);o=V(x+.62,y+.80,z+.02)
    if u>0:o=mix(o,end,u)
    with T.pose(*o,R=R):person(T,who,dict(pos=(0,0,0),yaw=0,face=f,coat='9FD0E8' if who=='D' else 'F6E2F0',head=(0,.05*(1-u),.10*(1-u)),feet={k_:tuple(mix((k_*.15,0,.02),(k_*.16,-.05,.50),u)) for k_ in(-1,1)},hands={-1:(tuple(mix((-.30,.36,.22),(-.34,.3,.2),u)),'mitt',(0,0,0)),1:(tuple(mix((.26,.40,.26),(.34,.3,.2),u)),'mitt',(0,0,0))},breath=br))
def rosie(t):
    f=dict(mouth='smile',lid=max(.2,blink(t,1)),brow=(.3,.1),gaze=(0,0));p=dict(face=f,breath=.2*sin(t*2.1))
    def win(c,k):
        u=ramp(t,c,c+.20)+.08*spring(t-c-.18,4,8)*(t>c+.18)
        if k:u*=1-ramp(t,k-.24,k-.02)
        p.update(pos=(0,UP+.11-.55*(1-u),FZ-.03-.95*(1-min(1,u))),yaw=0,coat='F6E2F0')
    if HIT0[0]+.12<t<T0('place')-.2:win(HIT0[0]+.12,T0('place')-.2);f.update(mouth='O' if t<HIT0[0]+.8 else 'smile',lid=.6 if t<1.3 else .3);p.update(head=(.1*sin(t),.12,.05),hands={1:((.44,.62+.08*sin(t*12),.30),(0,0,-.3)),-1:((-.24,.26,.34),(0,0,0))});return p
    if WAKE+.45<t<OFF+.12:win(WAKE+.45,OFF+.12);f.update(mouth='frown',lid=.55,brow=(.2,.4));p.update(head=(-.3,.05,.12),hands={-1:((-.30,.70,.24),(0,0,.4)),1:((.24,.26,.34),(0,0,0))});return p
    if OPN-.1<t<SHUT+.42:
        if t<RUP:return None
        v=t-RUP;j=.30*sin(pi*lim(v/.26));a=ramp(t,RUP+.05,RUP+.28);p.update(pos=(-.42,UP+.20,FZ-1.45),yaw=.12,sit=True,feet={-1:(-.16,-.10,.52),1:(.16,-.10,.52)},jump=j,coat='F6E2F0',head=(.05,-.16*a,.08*sin(t*3)),hands={-1:(tuple(mix((-.30,.2,.2),(-.46,.98,.06),a)),(0,0,.3)),1:(tuple(mix((.30,.2,.2),(.46,.98,.06),a)),(0,0,-.3))});f.update(mouth='laugh' if v<.9 else 'grin',lid=1. if v<.75 else .1,brow=(.7,0));return p
    if SHOW<t<T0('who')+.05:win(SHOW,T0('who')+.05);w=sin(t*15);f.update(mouth='grin',lid=max(.1,blink(t,1)),brow=(.6,0),gaze=(.25,-.4));p.update(head=(.12,.14,.06*w),hands={1:((.46,.74+.05*w,.28),(0,0,-.3+.4*w)),-1:((-.24,.26,.34),(0,0,0))});return p
    if T0('noon')-.2<t:
        g=V(2.35,0,1.15);tg=V(4.,WY+.05,FZ);e=V(2.35,1.9,1.15);dl=tg-e;pitch=-atan2(dl[1],np.hypot(dl[0],dl[2]));p.update(pos=tuple(g),yaw=face_to(g,tg),coat='2BA89C',hands=HIPS,head=(0,-.24,0));f.update(mouth='flat',lid=.35,brow=(.3,.2),gaze=(0,.25))
        if FLIP-.25<t<AIM-.06:p['hands']={-1:HIPS[-1],1:((.34,.74,.36),(0,-.2,-.2),(1,-.5,0))};p['_coin']=1;p['face']=merge(lips(t,'R','smirk',.9),lid=max(.38,blink(t,1)),brow=(.5,-.1),gaze=(0,.2));p['head']=(0,-.26,-.05)
        if t>=AIM-.06:k=puffc(t,[S3]);p['head']=(0,pitch*.9,0);p['hands']=aimhands(p);p['_tube']=1;f.update(mouth='O',mw=.55,mh=.45,lid=(.95,.1),brow=(.4,.5),gaze=(0,0))
        return p
    return None
def dale(t):
    f=dict(mouth='smirk',lid=max(.3,blink(t)),brow=(.35,.4),gaze=(0,0),cap=1);p=dict(face=f,breath=.2*sin(t*2.2))
    def win(c,k=0):
        u=ramp(t,c,c+.20)+.08*spring(t-c-.18,4,8)*(t>c+.18)
        if k:u*=1-ramp(t,k-.24,k-.02)
        p.update(pos=(4.,UP+.11-.55*(1-u),FZ-.03-.95*(1-min(1,u))),yaw=0,coat='9FD0E8')
    fold={-1:((.13,.34,.27),(.9,0,0),(-1,-.3,0)),1:((-.13,.40,.29),(-.9,0,0),(1,-.3,0))}
    if T0('notme')-.42<t<T0('place')-.05:win(T0('notme')-.42);p['face']=merge(lips(t,'D','smirk',1.1),cap=1,lid=.35,brow=(.5,.3),gaze=(0,0));p.update(head=(.08*sin(t*3),-.08,.09),hands=fold);return p
    if WAKE+.13*3+.12<t<OFF+.12:
        win(WAKE+.13*3+.12,OFF+.12);z=t>T0('exactly')-.25;p['hands']={-1:((-.46,.92,.06),(0,0,.3)),1:((.46,.92,.06),(0,0,-.3))} if CHEER-.2<t<T0('exactly')-.35 else fold if not z else {-1:fold[-1],1:((.36,.74,.34),(0,0,-.3))}
        p['face']=merge(lips(t,'D','grin' if t>CHEER else 'O',1.15),cap=1,lid=(.95,.15) if t>T1('exactly')+.02 else .3,brow=(.6,.3),gaze=(0,0));p['head']=(0,-.06,.10 if z else .06*sin(t*8));return p
    if JOLT<t<SHUT2+.34:
        v=t-JOLT;p.update(pos=(4-.55,UP+.20,FZ-1.70),yaw=.15,sit=True,feet={-1:(-.16,.0,.50),1:(.16,.0,.50)},coat='9FD0E8',jump=.34*sin(pi*lim(v/.28)),head=(.25*(v>.35),-.05,0),hands={-1:((-.48,.66,.20),(0,0,.5)),1:((.48,.66,.20),(0,0,-.5))});f.update(mouth='gasp',lid=0,wide=1.,brow=(1.2,-.8),gaze=(.3*(v>.35),.1));return p
    if t>LEAN:
        win(LEAN);k=amp(t);hit=t>NOSE
        if t<T1('why')+.12:p['face']=merge(lips(t,'D','flat',1.35),cap=1,lid=max(.05,blink(t)),brow=(.8,.9),gaze=(-.35,-.45));p.update(head=(-.35,.14-.06*k,.07*sin(t*9)),hands={-1:((-.44,.50,.38),(0,0,.4)),1:((.44,.50,.38),(0,0,-.4))},bend=.16)
        elif not hit:f.update(mouth='worry' if t>AIM+.1 else 'flat',lid=max(.2,blink(t)),brow=(.8,-.6),gaze=(-.35,-.45));p.update(head=(-.35,.18,.05),bend=.14,hands={-1:((-.24,.28,.36),(0,0,0)),1:((.24,.28,.36),(0,0,0))})
        else:v=t-NOSE;f.update(mouth='O' if v<.35 else 'flat',lid=.95 if v<.10 else .25,wide=.5*(v>.1),brow=(1.,-.5),gaze=(0,-.15));p.update(head=(-.1,-.20*exp(-8*v),.0),bend=.06,hands={-1:((-.24,.28,.36),(0,0,0)),1:((.24,.28,.36),(0,0,0))})
        return p
    return None
# ------------------------------------------------------------------
def pea(d,T,a,b,t,c,dur):
    u=(t-c)/dur
    if 0<=u<1:
        q=lambda u:mix(a,b,u)+V(0,.25*sin(pi*u),0)
        d.ball(*q(u),.17,.17,.17,'9BD04A',.25)
        for i in range(1,7):v=max(0,u-.045*i);d.ball(*q(v),*(3*[.13-.018*i]),'D8F2A0',.5)
    elif 1<=u<1+.9/dur:                      # it bounces off and drops
        v=t-c-dur;n=unit(np.asarray(a)-b)*V(1,0,1);p=V(*b)+n*(.25+1.3*v)+V(.3*v,1.2*v-5.*v*v,0);d.ball(p[0],max(.07,p[1]),p[2],.15,.15,.15,'9BD04A',.2)
        for i in range(3):
            k=v*3.2-.16*i
            if 0<k<1:d.put('ring',b[0],b[1],FZ+.13+.01*i,.14+.48*k,.14+.48*k,.3*(1-k)+.03,'FFF6C8',.8*(1-k))
def man(C,i,x,z,yaw,t,y=0.,walkk=0.,mood=0.,arms=0.,gaze=0.):extra(C,i,x,z,yaw,t,mood,arms,gaze,y+abs(sin(t*9))*.10*walkk)
def act(d,T,C,t):
    street=not(T0('late')<t<T0('human')+.6*9 and t<T0('door')-.6) and not(T0('who')+.2<t<RAIN-.25)
    if street:
        terrace(d,t,lambda i:max(lit(t,i),.30*(1-night(t))),lambda i:OA(t) if i==RI else OB(t))
        for i,x in enumerate(HX):
            k=sum(exp(-16*(t-c))*sin(70*(t-c)) for c in BANG if t>=c) if i==CI else 0.;door(d,i,x,k)
        n=night(t)
        for x,z in LAMPS:d.put('taper',x,3.68,z,.43,.57,.43,'FFE2A0',.3+1.9*n,az=pi)
        if n>.3:
            for x,z in LAMPS:d.ball(x,3.68,z,.60,.66,.60,'FFE9B8',.9*n) if 0 else None
        # sleepy neighbours at their windows
        for i,x in enumerate(HX):
            if i in(RI,DI):continue
            on=off=None
            for c,j in zip(HIT0,SHT):
                if i==j and c+.15<t<T0('place'):on=c+.15
            c=WAKE+.13*ORD[i]+.12
            if c<t<OFF+.12:on=c
            if on is None:continue
            u=(ramp(t,on,on+.20)+.08*spring(t-on-.18,4,8)*(t>on+.18))*(1-ramp(t,OFF-.10,OFF+.10)*(t>WAKE));ch=t>CHEER and i!=CI
            extra(C,40+i,x+.05,FZ-.03-.9*(1-min(1,u)),0,t,1. if ch and i%2 else -1. if t>WAKE and not ch and i!=CI else 0.,.9 if ch else 0.,-.1,UP-.02-.45*(1-u),legs=False)
    # shots
    M=mary(t);mz=None
    m=draw(T,'S',mary,t,(SH0[0]+.5,SH0[1]+.45,T0('pay')-.22,T0('place'),PUFF,T0('door')-.1,DUCK-.45,S1-.34,LIT+.25,T0('rosie')-.2,T0('who')-.18,RAIN+.12,VANM)) if M else None
    if m:
        w=lambda *q:_w(m,q)
        if m.get('_tube'):mz=drawtube(T,m)
        if m.get('_wand',0)>0:
            h=np.array(m['hands'][1][0]);P=[w(*(h+V(.02+.05*sin(u*5+t*9)*u,.10+1.15*u*m['_wand'],.06+.10*u))) for u in np.linspace(-.25,1,8)]
            for a,b_ in zip(P,P[1:]):rod(T,a,b_,.085,'C8553C',CLOTH)
            rod(T,P[-2],P[-1],.11,GOLD,METAL)
        if m.get('_rum',0)>.3:
            c=w(.10,.14,.36)
            for i in range(14):v=((t-PCK)*1.5+hsh(i))%1;d.ball(*(c+V((hsh(i+3)-.5)*.34*(1+v),.02+1.5*v-1.9*v*v,.04+.14*hsh(i+6))),.075,.075,.075,['9BD04A','7DB03A','B4DC62'][i%3],.1)
        if m.get('_tin'):
            c=w(0,.36,.58);T.cyl(*c,.34,.28,.34,'6FA8D8',METAL);T.cyl(c[0],c[1]+.13,c[2],.37,.04,.37,GOLD,METAL);d.cyl(c[0],c[1]+.145,c[2],.30,.02,.30,'1B2030')
            for i,q in enumerate(COINS):
                v=(t-q)
                if -.42<v<0:sixpence(T,c+V((1 if i%2 else -1)*2.6*(-v),.16+4.2*(-v)**1.3*1.6,.2*(-v)),.24,t*14+i,.3)
                elif 0<=v<.25:[d.ball(*(c+V(.30*cos(a_)*v*4,.20+.5*v*3,.3*sin(a_)*v*4)),.05,.05,.05,'FFF6C8',1.) for a_ in np.arange(6)*1.05]
        if m.get('_cup'):cup(d,T,w(*(np.array(m['hands'][1][0])+V(0,.10,.12))),t)
    for a_,tg,c,h in((MP,RI,SH0[0],HIT0[0]),(MP,2,SH0[1],HIT0[1]),(MP,1,SH0[2],HIT0[2]),(MQ,RI,S1,TAP1),(MQ,RI,S2,TAP2)):
        if c-.02<t<h+.95:
            b_=V(HX[tg]+(.12 if c==S2 else -.10 if c==S1 else 0),WY+.10+(.14 if c==S2 else 0),FZ+.13);e=V(*a_)+V(0,1.75,0);a=e+unit(b_-e)*1.5;pea(d,T,a,b_,t,c,h-c)
    # coin for Mary
    if SIX-.05<t<T0('rosie')-.05:
        u=(t-SIX)/(OPN+.25-SIX);sixpence(T,V(.95,4.1-1.1*u,1.0+.6*u),.86,(t-SIX)*5.2-1.1,.12)
    # the docks
    o=DOCK
    if T0('place')+.9<t<PUFF-.5:
        u=1-ramp(t,GATE-.20,GATE)
        for s in(-1,1):
            with T.pose(o[0]+s*(.82+1.0*u),0,o[2]-1.5):
                for q in range(5):T.cyl(-.62+q*.31,1.35,0,.085,2.7,.085,'25304A',METAL);T.cone(-.62+q*.31,2.82,0,.16,.28,.16,GOLD,METAL)
                for y in(.35,2.35):T.b(0,y,0,1.5,.12,.10,'25304A',METAL)
        alarm(T,o[0],5.84,o[2]-1.9,.95,'FFF0D2',6.,5.,0,t)
        r=ramp(t,T0('late')-.25,GATE-.02);z=mix(o[2]+4.4,o[2]-.95,r);man(C,11,o[0]+.15,z,pi-.5*ramp(t,LATE,LATE+.3),t,walkk=1-ramp(t,GATE-.1,GATE),mood=-1.,arms=.8 if t<GATE else 0.);extra(C,23,o[0]+.1,o[2]-2.6,0,t,-1.,0.,0.,0)
        if t>LATE-.2:
            k=ramp(t,LATE-.14,LATE);y=3.35+2.4*(1-k)+.12*spring(t-LATE,4,7)*(t>LATE)
            with T.pose(o[0],y,o[2]-1.2,az=.07+.06*spring(t-LATE,3,4)*(t>LATE)):T.b(0,0,0,2.3,.92,.10,RED,WOOD);T.put('@late',0,0,.055,2.2,.86,.004,'FFFFFF')
            for s in(-.8,.8):rod(T,(o[0]+s,y+.45,o[2]-1.2),(o[0]+s,5.0,o[2]-1.6),.03,'22283A')
    # a clock nobody can afford, and the human one
    o=CLK
    if T0('late')+.9<t<T0('door')+.2:
        if t<PUFF:
            k=1.9;rg=ramp(t,RING,RING+.05)*(1-ramp(t,RING+.55,RING+.7))+ramp(t,PUFF-.35,PUFF-.05);alarm(T,o[0],.77,o[2],k,RED,6.,0.,rg,t,.15*sin(t*1.5))
            q=ramp(t,TAG-.12,TAG)+.15*spring(t-TAG,4,7)*(t>TAG)
            if q>.01:
                with T.pose(o[0]+.72,1.55,o[2]+.62,scale=q,az=-.15+.15*sin(t*5)*exp(-2*max(0,t-TAG)),yaw=.1):T.b(0,0,0,.98,.62,.05,'FFF6E0',WOOD);T.put('@tag',0,0,.03,.94,.58,.003,'FFFFFF');T.b(0,.40,0,.05,.3,.02,'5B3420')
        v=t-PUFF
        if 0<=v<.7:
            for j in range(26):a=j*2.4;r=.3+1.5*(1-exp(-v*6))*(.4+.6*hsh(j));d.ball(o[0]+r*cos(a),2.0+r*sin(a)*.9+.3*v,o[2]+.45,*(3*[1.15*(1-v/.7)*(.5+.5*hsh(j+3))]),'FFF6F0',.45)
            for j in range(8):a=j*.8;T.ball(o[0]+2.6*v*cos(a)*1.3,2.+2.4*v*sin(a)+1.5*v-3*v*v,o[2]+.9,.16,.16,.10,GOLD,METAL)
        q=ramp(t,SIGN-.10,SIGN+.06)+.12*spring(t-SIGN-.06,4,7)*(t>SIGN+.06)
        if q>.01:
            with T.pose(o[0],3.62,o[2]+.5,scale=q,az=.03*sin(t*5)):T.b(0,0,0,2.5,.56,.08,'FFF0D2',WOOD);T.put('@knk',0,0,.045,2.44,.50,.004,'FFFFFF')
        if t<PUFF+.3:man(C,12,o[0]-1.55,o[2]+1.15,2.2,t,mood=-1.,gaze=.3)
    # the old way: bang on the door
    if T0('door')-.5<t<OFF+.3:
        g=[max(0,ramp(t,c-.20,c-.05)*(t<c)) for c in BANG];sw=max(g);x=HX[CI]-1.05;C_=V(x+.15,.13,-.72);back=ramp(t,T1('door')+.25,T1('door')+.7);X=C_+V(.9*back,-.13*back,1.5*back)
        extra(C,17,X[0],X[2],pi-.9*back,t,0,0,.25*back,X[1]);a=V(X[0]+.28,1.25,X[2]-.35);b_=a+V(-.18,.35+.55*sw-.2*back,-.55+.60*sw);rod(C,V(X[0]+.20,1.12,X[2]),a,.12,'2C2836',CLOTH);C.ball(*a,.17,.17,.17,'E0A074',SKIN);rod(T,a-.35*(b_-a),b_,.10,'8A5634',WOOD);T.ball(*b_,.22,.22,.22,'6B3A22',WOOD)
        for c in BANG:
            v=t-c
            if 0<=v<.3:
                for j in range(8):a_=j*.785;q0,q1=.3+2.2*v,.55+2.9*v;rod(d,(x+q0*cos(a_),1.6+q0*sin(a_),FZ+.25),(x+q1*cos(a_),1.6+q1*sin(a_),FZ+.25),.07*(1-v/.3)+.01,'FFF0B0',1.)
    # he pays: one coin, and everyone rises
    if PAYS-.1<t<OFF:
        q=ramp(t,PAYS-.05,PAYS+.12)+.15*spring(t-PAYS-.1,4,7)*(t>PAYS+.1);sixpence(T,V(HX[CI]+.10,6.0+.06*sin(t*5),FZ+.45),.80*q,.5*sin(t*3.5))
        for i in(1,3,4,0,5):
            c=CHEER+.07*abs(i-2)
            if t>c:q=ramp(t,c,c+.12);[rod(d,(HX[i]+r_*.35,5.85,FZ+.35),(HX[i]+r_*.75,6.35+.1*sin(t*9),FZ+.35),.06*q+.005,'FFF0B0',1.) for r_ in(-1,0,1)]
    # the long pole
    if OFF-.1<t<DUCK+.15:
        xx=mix(4.2,1.25,ramp(t,OFF-.1,POLE-.15));tip=abs(sin(t*6))*(t<POLE-.2);b0=V(xx-.12,1.35,1.15);k=ramp(t,POLE-.02,POLE+.34);sc=SCR0<t<SCR1;e=mix(b0+V(-.1,.9,-.3),V(.30+(.16*sin(t*15) if sc else 0),WY+.05+(.05*cos(t*15) if sc else 0),FZ+.24),k)
        extra(C,29,xx,1.45,pi+.35,t,0,0,.45*k,.12*tip);rod(C,(xx+.1,1.12,1.4),b0,.12,'2C2836',CLOTH);C.ball(*b0,.17,.17,.17,'E0A074',SKIN);rod(T,b0-.25*unit(e-b0),e,.07,'D9A25A',WOOD,r2=.045)
        for j in(-1,0,1):rod(T,e,e+V(.10*j,.20,-.10),.022,'C6D0DE',METAL);rod(T,e+V(.10*j,.20,-.10),e+V(.14*j,.27,-.14),.018,'C6D0DE',METAL)
        if sc:
            for j in range(3):u=((t-SCR0)*2.4+j/3)%1;rod(d,(.3-.5*u-.2,WY+.3+.25*j,FZ+.2),(.1-.5*u-.2,WY+.45+.25*j,FZ+.2),.03*(1-u)+.004,'FFF6C8',.9)
    # two bedrooms
    for i,x,who,on in((RI,0.,'R',OA(t)),(DI,4.,'D',OB(t))):
        if on<.01:continue
        dl=who=='D';bed(d,x,dl);br=sin(t*2.6)
        up=(t>RUP and t<SHUT2) if not dl else (JOLT<t<SHUT2+.5)
        if not up:lying(d,T,who,x,t,br,dict(mouth='O' if br>0 else 'flat',mw=.6,mh=.5,lid=1.,happy=-1,brow=(.1,-.1),gaze=(0,0),cap=1),u=ramp(t,JOLT-.15,JOLT) if dl else ramp(t,RUP-.15,RUP),end=V(4-.55,UP+.20,FZ-1.70) if dl else V(-.42,UP+.20,FZ-1.45))
        cover(d,x,dl,br if not up else 0.,1. if up else 0.)
        y,z=UP+.04,FZ-1.75;d.b(x+1.62,y+.36,z-.9,.5,.72,.5,'7A4A30',WOOD);d.cyl(x+1.62,y+.86,z-.9,.08,.3,.08,GOLD,METAL);wk=(.25+1.2*(t>RUP)) if not dl else .05;d.put('taper',x+1.62,y+1.12,z-.9,.44,.36,.44,'FFE2A0',wk)
        d.b(x+.3,y+2.0,FZ-3.35,.9,.7,.05,'7A4A30',WOOD);d.b(x+.3,y+2.0,FZ-3.32,.76,.56,.03,'E8A33A' if dl else '7FBF9A',.1)
        if dl and not up:
            for j in range(3):
                u=(t*.42+j/3)%1;c=V(x-1.0+.5*u+.10*sin(u*9),y+1.25+1.05*u,z+.75);k=.10+.20*u;a_=(1-u)**.4
                for p_,q_ in(((-1,1),(1,1)),((1,1),(-1,-1)),((-1,-1),(1,-1))):rod(d,c+V(p_[0]*k*.5,p_[1]*k*.5,0),c+V(q_[0]*k*.5,q_[1]*k*.5,0),.045*a_+.004,'FFFFFF',.9)
    # up all night
    if T0('face')+1.2<t<RAIN+.3:
        o=CHAIR;c='B8434A'
        d.b(o[0],.42,o[2]-.25,1.25,.34,1.05,c,CLOTH);d.b(o[0],1.15,o[2]-.78,1.35,1.7,.28,c,CLOTH);d.ball(o[0],2.0,o[2]-.78,1.35,.5,.32,c,CLOTH)
        for s in(-1,1):d.b(o[0]+s*.68,.72,o[2]-.25,.24,.72,1.05,dim(color(c),.9),CLOTH);d.cyl(o[0]+s*.68,1.10,o[2]-.25,.30,1.08,.30,c,CLOTH,ax=pi/2)
        q=lim((t-T0('who')-.3)/(T1('who')-T0('who')+.2));X=o[0]+1.55;d.b(X,2.45,o[2]-2.21,1.3,1.5,.04,tuple(mix(color('101A44'),color('E8A070'),ramp(q,.8,1.))),.5);a=mix(-1,1,q);d.ball(X+.52*a,2.35+.55*(1-a*a),o[2]-2.17,.34,.34,.05,'FFF6D8',1.5)
        for j in range(7):d.ball(X-.55+1.1*hsh(j),2.0+1.0*hsh(j+5),o[2]-2.18,.04,.04,.02,'FFFFFF',1.6*(1-ramp(q,.8,1.)))
        d.b(X,2.45,o[2]-2.16,.06,1.5,.05,CREAM);d.b(X,2.45,o[2]-2.16,1.3,.06,.05,CREAM)
        d.cyl(o[0]-1.9,1.34,o[2]-.3,.14,.34,.14,'FFF6E8',CLOTH);f_=.5+.1*sin(t*23);d.ball(o[0]-1.9,1.62,o[2]-.3,.10,.22*f_*2,.10,'FFC04A',2.4);alarm(d,o[0]-1.68,1.17,o[2]-.15,.36,'2F7F8A',12+8*q*1.,480*q,0,t)
        if m and m.get('_bags'):
            R=rot(m['yaw']+m['head'][0],m['head'][1],m['head'][2]);H=m['_head']
            for s in(-1,1):T.put('ball',*(H+R@V(s*.148,-.075,.415)),.19*m['_bags'],.055,.05,'A06A8A',SKIN,R=R)
    # clocks for everyone
    if RAIN-.3<t<T0('noon')+.2:
        for i in range(30):
            c=RAIN+.028*i;v=t-c
            x=.2+4.2*hsh(i*3+1)-1.2*(i%3==0);z=.5+1.9*hsh(i*3+2);lay=.0 if i<16 else .62 if i<25 else 1.2
            if i>=16:x=1.0+2.2*hsh(i*3+1);z=.8+1.1*hsh(i*3+2)
            if v<-.02:continue
            fall=.42;u=min(1,(v+.02)/fall);y=lay+7.5*(1-u*u)+.45*abs(sin((v-fall)*9))*exp(-5*(v-fall))*(v>fall);rg=1. if CHP+.05<t<T1('cheap') else 0.
            alarm(d,x,y+.12*(z<.0),z,.62+.18*hsh(i),[RED,'2F7F8A','F2B84A','6A4F8A','4E9A5A','E8A0B8'][i%6],12*hsh(i),60*hsh(i+9),rg,t+i,.7*(hsh(i+4)-.5),.5*(hsh(i+6)-.5)*(1 if i%2 else .3))
        q=ramp(t,CHP-.1,CHP+.05)+.14*spring(t-CHP-.05,4,7)*(t>CHP+.05)
        if q>.01:
            with T.pose(2.0,2.75,2.35,scale=q,az=-.07+.03*sin(t*6)):T.b(0,0,0,1.9,.76,.08,GOLD,WOOD);T.put('@cheap',0,0,.045,1.84,.72,.004,'FFFFFF')
            rod(T,(2.0,0,2.3),(2.0,2.5,2.3),.09,'7A4E30',WOOD)
        v=t-VANM;M_=V(3.6+1.15*(VANM-RAIN-.12),0,4.3-.10*(VANM-RAIN-.12))
        if 0<=v<.7:
            for j in range(20):a=j*2.4;r=.2+.95*(1-exp(-v*6))*(.4+.6*hsh(j));d.ball(M_[0]+r*cos(a),1.1+r*sin(a)*1.1+.4*v,M_[2]+.2,*(3*[.72*(1-v/.7)*(.5+.5*hsh(j+3))]),'FFF6F0',.4)
        if v>=0:                             # only the tube and a few peas are left
            y=max(.07,1.2-6*v*v)
            for q_ in range(6):u=q_/6;rod(T,(M_[0]-.5+1.0*u,y+.10*sin(u*6)*.3,M_[2]+.15*sin(u*5)),(M_[0]-.5+1.0*(u+1/6),y+.03*sin(u*6+1),M_[2]+.15*sin(u*5+.8)),.085,'C8553C',CLOTH)
            for j in range(7):d.ball(M_[0]-.6+1.3*hsh(j),max(.10,1.0-5*v*v+.25*abs(sin(v*12+j))*exp(-4*v)),M_[2]+.2+.5*hsh(j+4),.12,.12,.12,'9BD04A',.1)
    e=draw(T,'R',rosie,t,(HIT0[0]+.12,T0('place')-.2,WAKE+.45,OFF+.12,RUP,SHUT+.42,SHOW,T0('who')+.05,T0('noon')-.2)) if rosie(t) else None
    if e:
        if e.get('_coin'):h=np.array(e['hands'][1][0]);sixpence(T,_w(e,h+V(0,.19,.06)),.34,e['yaw']+.25*sin(t*6))
        if e.get('_tube'):drawtube(T,e,L=max(.05,1.25*ramp(t,AIM-.06,AIM+.14)))
    g=draw(T,'D',dale,t,(T0('notme')-.42,T0('place')-.05,WAKE+.13*3+.12,OFF+.12,JOLT,SHUT2+.34,LEAN)) if dale(t) else None
    if t>S3-.02:
        a=V(2.35,1.75,1.15);b_=(V(*g['_head'])+V(-.05,-.03,.52)) if g is not None and '_head' in g else V(4,5,-1.6);pea(d,T,a+unit(b_-a)*1.5,b_,t,S3,NOSE-S3)
        if NOSE<t<NOSE+.3:v=t-NOSE;[rod(d,b_+V(cos(k)*(.15+1.5*v),sin(k)*(.15+1.5*v),.05),b_+V(cos(k)*(.26+2.0*v),sin(k)*(.26+2.0*v),.05),.05*(1-v/.3)+.004,'FFF0B0',1.) for k in np.arange(8)*.785]
    if t>T0('noon')-.3:
        for j,(x,z,s) in enumerate(((-4.,3.2,1),(8.5,4.0,-1),(-7.,4.6,1))):man(C,80+j,x+s*.9*(t-T0('noon')),z,pi/2*s,t,walkk=.5)
# ------------------------------------------------------------------ one camera, no cuts
def cam_keys():
    K=[]
    def o(t,p,d,yaw,rise,fov=46,bank=0):K.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    def k(t,e,a,fov=52,bank=0):K.append((t,V(*e),V(*a),fov,bank))
    MH=MP+V(0,1.72,0);QH=MQ+V(0,1.72,0);DH=V(4.,UP+1.72,FZ+.15);RH=V(0,UP+1.72,FZ+.15)
    # down the barrel
    k(0,MH+V(.72,.95,-2.05),MH+V(.06,.16,0),48,-5);k(.30,MH+V(.55,.90,-1.85),MH+V(.08,.16,-.1),48,-2);k(.72,(1.5,5.3,1.2),WR+V(0,-.05,0),48,4);k(1.15,(.9,5.1,1.4),RH+V(0,-.05,0),48,1)
    k(W('hook',6)-.02,(3.9,2.3,4.7),(-1.2,2.6,-.4),54,-2);k(T1('hook'),(3.0,2.6,5.3),(-2.2,2.9,-.6),54,1)
    o(T0('pay')+.35,MP+V(.02,1.45,.15),2.9,12,.35,47,-2);o(T1('pay')+.05,MP+V(.02,1.42,.15),2.5,-2,.45,45,1)
    o(T0('notme')+.16,DH,2.7,-10,-.25,46,-2);o(T1('sd1'),DH+V(0,-.02,0),2.35,6,-.15,45,1)
    # East London
    o(T0('place')+.60,V(-13.1,2.35,1.6),6.2,-16,-.2,52,-3);o(T1('place')-.05,V(-13.2,2.4,1.6),5.3,-2,-.1,50,0)
    q=DOCK;o(T0('late')+.46,q+V(.1,2.4,-1.),7.6,-16,.1,54,-3);o(GATE+.06,q+V(.1,2.3,-1.),6.2,4,-.1,54,1);o(T1('late')-.02,q+V(.05,2.55,-1.1),5.0,-4,-.3,52,0)
    q=CLK;o(T0('clock')+.52,q+V(0,1.75,.1),5.4,14,.4,52,-3);o(RING+.35,q+V(.05,1.85,.2),4.3,-4,.2,50,1);o(T1('clock')-.05,q+V(.30,1.75,.3),3.4,6,.15,48,0);o(PUFF+.02,q+V(0,1.85,.2),4.5,-8,.1,50,0);o(SIGN-.05,q+V(0,2.10,.3),5.9,4,-.1,52,1);o(T1('human')+.05,q+V(0,2.05,.4),5.8,-4,-.1,52,0)
    # bang bang bang
    x=HX[CI];k(T0('door')+.42,(x+2.3,1.9,2.6),(x-.75,1.45,-1.5),50,-3);k(BANG[2]-.02,(x+1.3,1.75,1.5),(x-.95,1.50,-1.7),48,1);k(T1('door')+.12,(x+1.2,1.9,2.0),(x-.8,1.9,-1.8),49,0)
    k(WAKE+.40,(-10.2,5.0,3.2),(-3.5,4.1,-2.4),56,4);k(T1('street')-.02,(-12.0,5.2,3.9),(-2,3.9,-2.6),56,0);o(PAYS+.10,V(x+.1,5.25,-1.9),4.6,-12,-.4,51,-2);o(CHEER-.05,V(x+.6,5.2,-1.9),5.2,2,-.3,52,0);k(CHEER+.36,(8.0,5.0,2.5),(.2,4.6,-2.4),56,-3);k(T1('free')+.02,(9.4,5.1,3.1),(1.0,4.4,-2.4),56,0)
    o(T0('exactly')+.14,DH+V(0,-.02,0),2.55,-10,.0,46,-2);o(T1('sd2')-.06,DH+V(0,-.02,0),2.2,4,.05,45,1)
    # quieter
    k(T0('quiet')+.50,(4.6,1.7,5.6),(1.9,1.5,1.2),50,-3);k(W('quiet',3)+.25,(3.6,1.8,5.0),(1.1,1.7,1.2),50,0);k(POLE+.42,(4.3,3.0,4.6),(.7,3.1,-.6),54,2);k(SCR0+.16,(1.5,5.2,-.05),(.25,WY+.18,FZ+.2),46,-2);k(SCR1-.10,(.95,5.15,-.15),(.22,WY+.2,FZ+.2),44,1)
    # Mary
    o(T0('mary')+.36,QH+V(0,-.35,0),3.9,-16,-1.0,50,-4);o(T1('mary')-.02,QH+V(.02,-.15,0),3.0,2,-.75,48,0);o(WHIP+.22,QH+V(.20,.25,.1),2.8,12,-.2,48,2);o(PCK-.10,QH+V(.15,.0,.15),2.3,4,.1,46,0)
    o(W('tube',5)-.05,MQ+V(.12,.78,.36),1.35,-8,.55,45,-1);o(T1('tube')-.25,MQ+V(.13,.80,.36),1.20,4,.5,44,1)
    k(S1-.02,(2.5,2.5,-.25),(.95,2.0,1.9),48,-3);k(TAP1-.03,(1.35,5.25,-.55),WR+V(-.02,.10,.05),46,3);k(TAP2+.20,(.95,5.15,-.50),WR+V(.0,.10,.05),45,0)
    o(T0('one')+.62,V(.8,3.9,-1.9),10.5,-10,-.5,56,-2);o(W('one',2)+.15,V(.9,4.0,-1.9),11.8,4,-.2,56,0);o(T1('one')-.02,V(.3,4.5,-1.9),7.0,0,-.2,53,0)
    o(T0('six')+.06,V(.95,3.72,1.2),2.25,-10,.0,45,-3);o(T1('six')-.10,V(.95,3.42,1.35),2.0,6,.0,45,1)
    # open up
    o(T0('rosie')+.18,V(-.1,UP+1.25,FZ-1.4),5.0,-6,.2,51,-1);o(RUP-.05,V(-.35,UP+1.15,FZ-1.4),4.2,4,.2,50,0);o(T1('rosie')+.05,V(-.35,UP+1.45,FZ-1.3),3.7,-2,.1,50,0)
    o(T0('next')+.42,V(3.6,UP+1.15,FZ-1.5),4.5,-6,.3,50,2);o(W('next',2)+.05,V(3.3,UP+1.05,FZ-1.4),3.6,4,.3,47,0);o(T1('next')+.15,V(3.15,UP+1.02,FZ-1.3),3.0,0,.3,45,0)
    k(T0('face')+.48,(2.2,2.7,-.35),QH+V(0,-.12,0),49,-3);k(W('face',5)-.02,(1.9,2.5,-.15),QH+V(0,-.10,0),46,0);k(W('face',5)+.25,(3.9,3.3,1.1),(1.2,3.3,.2),50,4);o(SHOW+.32,RH,2.9,-10,-.15,46,3);o(T1('face')+.02,RH,2.5,2,-.1,45,0)
    # all night
    q=CHAIR;o(T0('who')+.55,q+V(.1,1.6,-.3),5.2,14,.5,52,-3);o(T1('who')-1.65,q+V(.15,1.6,-.3),4.0,-4,.2,50,0);o(T1('who')+.0,q+V(.10,1.65,-.1),2.9,6,.1,47,1)
    k(RAIN+.36,(2.6,3.1,9.4),(2.0,1.6,1.5),54,-3);k(CHP+.12,(3.0,2.8,8.1),(2.2,1.8,1.6),54,1);k(W('cheap',6)+.02,(4.6,1.9,8.2),(4.9,1.35,4.2),50,0);k(T1('cheap')+.10,(5.3,1.35,6.9),(5.6,.45,4.2),48,0)
    # noon
    o(T0('noon')+.16,V(3.5,UP+1.15,FZ-1.5),4.4,-8,.3,50,-2);o(JOLT+.08,V(3.45,UP+1.45,FZ-1.5),3.5,2,.2,48,1);o(T1('noon')+.06,V(3.45,UP+1.65,FZ-1.5),2.9,-4,.1,46,0)
    o(LEAN+.10,DH+V(0,-.2,.3),4.4,-16,-.5,50,2);o(T0('why')+.30,DH+V(-.05,-.12,.3),2.7,-10,-.55,46,-1);o(T1('why'),DH+V(-.05,-.12,.3),2.4,0,-.45,45,0)
    g=V(2.35,1.62,1.15);k(T1('why')+.30,(5.3,3.5,.15),(3.0,3.0,-.05),50,-3);k(T0('end')-.02,g+V(1.35,.75,-2.35),g+V(.12,.05,0),47,-2);k(T1('end')-.05,g+V(1.15,.65,-2.15),g+V(.12,.06,0),46,0);k(S3-.02,g+V(1.6,1.0,-2.3),g+V(.3,.3,-.1),48,2);k(S3+.15,(5.3,3.7,.0),(3.2,3.6,-.1),50,3);o(NOSE+.04,DH+V(-.02,-.1,.25),2.6,-12,-.2,46,-2);o(DUR+.05,DH+V(-.02,-.1,.25),2.9,2,-.1,46,0)
    return K
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,calm=[(0,1.2,.2),(T0('pay'),T1('pay'),.5),(T0('door'),T1('door')+.3,.4),(SCR0,SCR1,.4),(W('tube',4),T0('one')+.1,.2),(T0('rosie')-.1,T1('next')+.3,.35),(T0('face')+.2,T1('face')-.9,.4),(CHP,T1('cheap')+.2,.3),(T0('noon'),T1('noon')+.1,.4),(LEAN-.1,DUR+1,.35)])
def camera(t):
    eye,at,fov,bank=CAM.at(t);s=shake(t)*min(1,np.linalg.norm(eye-at)/2.4);return eye+s,at+s*.8,fov,radians(bank)
def frame(t):
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;n=night(t);act(d,T,C,t)
    v=unit(eye-at);side=unit(np.cross((0,1,0),v));D=np.linalg.norm(eye-at);q=min(1.,D/2.2);L0=at+v*1.5*q+V(0,.75,0)*q-side*.8*q
    A=mix((.52,.51,.56),(.25,.30,.52),n);KY=mix(V(1.16,1.0,.76),(.36,.48,.84),n)
    near=sorted(LAMPS,key=lambda l:abs(l[0]-at[0]))[:2];L=[((x,3.3,z+.1),V(1.5,1.05,.5)*n) for x,z in near]
    oa,ob=OA(t),OB(t);ro=V(0,0,0)
    st=dict(sun=(-.42,.78,.66) if n<.5 else (.45,.80,.50),amb=tuple(A),key=tuple(KY),mist=.005+.010*n,fog=tuple(mix((.86,.84,.80),(.17,.21,.42),n)),rad=5.6,bank=bank,night=n,
        lamps=[(L0,V(.55,.47,.40)*(1+.25*n)),(at+V(1.6,.6,-1.7),V(.30,.40,.70))]+L+[(at-v*1.6+side*1.4+V(0,1.2,0),V(.40,.34,.40))],dof=.75 if D<6 else .3,motion=1.,flash=0.,ink=.0021)
    if oa>.1:st['lamps'].append(((1.2,UP+1.9,FZ-1.3),V(1.9,1.35,.7)*oa*(.5+.5*(t>RUP))))
    if ob>.1:st['lamps'].append(((4.,UP+2.0,FZ-.9),(V(.35,.45,.9) if t<T0('who') else V(1.2,1.0,.7))*ob))
    if abs(at[0]-CHAIR[0])<5:st['lamps'][2]=((CHAIR[0]-1.7,1.9,CHAIR[2]+.1),(1.7,1.0,.4));st['lamps'][3]=((CHAIR[0]+1.3,2.6,CHAIR[2]-1.2),(.35,.45,.8))
    if abs(at[0]-DOCK[0])<5:st['lamps'][2]=((DOCK[0]-1.7,4.6,DOCK[2]-.6),(1.7,1.15,.5));st['lamps'][3]=((DOCK[0]+1.7,4.6,DOCK[2]-.6),(1.7,1.15,.5))
    if abs(at[0]-CLK[0])<4:st['lamps'][2]=((CLK[0]-1.6,3.6,CLK[2]+2.2),(1.9,1.4,.8));st['lamps'][3]=((CLK[0]+1.8,3.4,CLK[2]+2.),(1.3,.7,.9))
    if D>6:st['rad']=12.
    if D>11:st.update(rad=18.)
    return d,T,C,cam,st

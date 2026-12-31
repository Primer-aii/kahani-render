"""The bus stop where no bus ever comes: performance and the single camera path, keyed to timing.json."""
from world import *
from core import *
from core import _C,_R
PLANT=T0('hook')+.62;LAUGH=T0('laugh')-.05;DUSK=T1('scare')+.08;DAY2=T0('europe')-.20
VAN=[W('vanish',1),W('vanish',3)-.12,W('vanish',3)+.22];GOLD0=T0('ago')-.15
CAR=[T0('police')-.10,T0('again')-.12,W('again',2)-.12];LOCK0=T0('lock')-.02;SHOCK=W('night',4)+.05
PK,BRG,STN,NOTH=T0('park')+.28,T0('bridge')-.05,T0('station')+.08,T0('nothing')-.10
OUT=T0('outside')-.22;REV=T0('there')-.05;IN=T0('why')-.12;NEW0=W('new',3);NEW1=T1('new')+.45;OLD=W('old',1)-.05;BLD=W('building',3)+.12;SGN=W('sign',5)
PATH=T0('wait')+.05;HOMEK=W('wait',5);BACK=T1('wait')+.22;DAWN0,DAWN1=T0('fades')+.4,T1('fades')+.4
COF=T0('late')-.9;GIVE=T0('coffee')+.05;EUR=T0('europe')+.30;HOME2=T0('dale')-.42;TURN=T0('work')
def night(t):
    if t<CAR[0]:return 0.
    if t<LOCK0-.35:return .5-.5*cos(2*pi*1.0*(t-CAR[0]))                      # days and nights race by
    if t<DUSK:return 0.
    if t<DAWN0:return ramp(t,DUSK,DUSK+.35)
    return 1-ramp(t,DAWN0,DAWN1+.6)
def snowk(t):return ramp(t,DUSK+.05,DUSK+.4)*(1-ramp(t,DAY2,DAY2+.3))
def shake(t):
    a=0.
    for c,k,d in((PLANT,.05,10.),(PLANT+.62,.04,10.),(SHOCK,.03,9.),(TURN+.65,.012,9.)):
        if t>=c:a+=k*exp(-d*(t-c))
    for i in range(7):
        c=LOCK0+.12*i
        if t>=c:a+=.012*exp(-14*(t-c))
    return a*V(sin(t*71+1),sin(t*83),0)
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
# ---- Rosie
def rosie(t):
    br=.2*sin(t*2.1);f=dict(mouth='smile',lid=max(.2,blink(t,1)),brow=(.3,.1),gaze=(0,.05));p=dict(face=f,breath=br)
    if t<T0('works')-.25:              # she plants the sign, they laugh, she does not mind
        p.update(pos=(2.05,0,1.35),yaw=-.75,head=(.35,0,0))
        if t<PLANT+1.25:
            u=[PLANT,PLANT+.62];s_=max([exp(-((t-c)/.10)**2) for c in u]);up=max([ramp(t,c-.42,c-.16)*(t<c)+(1-ramp(t,c,c+.05))*(t>=c)*(t<c+.05) for c in u]);h=V(-.10,.62+.62*up,.44-.12*up)
            p.update(hands={-1:(tuple(h),(0,-.6*up,0),(-1,.2,0)),1:(tuple(h+V(.16,-.04,-.02)),(0,-.6*up,0),(1,.2,0))},bend=.16*s_-.10*up,_ham=1);f.update(mouth='grin' if t<PLANT else 'smile',brow=(.3,-.1),gaze=(-.3,.4*up));p['head']=(.42,-.2*up,0)
        elif t<T0('did')-.2:p.update(hands={-1:((-.27,.10,.20),(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))});f.update(mouth='flat',lid=max(.35,blink(t,1)),gaze=(-.35,.05));p['head']=(.28,.03,.05*sin(t*2))
        else:p.update(hands={-1:((-.27,.10,.20),(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))},head=(.45,-.04,-.12));p['face']=merge(lips(t,'R','smirk'),lid=(.12,.95) if t>T1('did')+.1 and t<T1('did')+.6 else .28,brow=(.7,-.1),gaze=(-.2,.05))
        return p
    if t<T0('dem')+.2:               # at the porch, counting heads
        k=sum(t>v for v in VAN);p.update(pos=(-.1,.16,-4.6),yaw=-.30,head=(.1-.45*(t>T0('vanish')-.1),.10,0));f.update(mouth='smile' if k==0 else 'O' if k<3 else 'gasp',wide=.5*min(k,2)/2,brow=(.3+.3*k,-.3*k),gaze=(-.5*(t>T0('vanish')),-.1),lid=blink(t,1)*.8)
        if t<T0('vanish'):a=.7+.12*sin(t*9);p['hands']={1:((.46,.60+.18*a,.22),(0,0,-.3+.35*sin(t*9))),-1:REST[-1]}
        if k==3:p['hands']={-1:((-.30,.78,.20),(0,0,.4)),1:((.30,.78,.20),(0,0,-.4))}
        return p
    if OUT-.1<t<IN+.5:                 # out into the snow, no hurry
        u=max(0,t-OUT-.12);w=1-ramp(t,REV-.1,REV+.35);x=mix((0,.16,-5.2),(.75,0,1.75),ramp(u,0,REV-OUT+.35)*.999)
        p.update(pos=tuple(x),yaw=.22+.95*ramp(t,REV-.1,REV+.4),head=(-.10,.02,.03*sin(t*4)),coat='F6C22F',feet=walk(t) if w>.05 else {-1:(-.15,0,.02),1:(.15,0,.02)},hands={-1:((-.30,.20,.10+.16*sin(t*8)*w),(0,0,0)),1:((.30,.20,.10-.16*sin(t*8)*w),(0,0,0))});f.update(mouth='smirk' if t<REV else 'smile',lid=max(.25,blink(t,1)),brow=(.3,-.2));return p
    if COF<t<DAY2+.4:                    # coffee
        a=ramp(t,COF,COF+.7);sit=a>.6;g=ramp(t,GIVE,GIVE+.35)
        p.update(pos=tuple(mix((S[0]-2.1,0,S[2]+1.0),(S[0]-.52,-.05,S[2]-.02),a)),yaw=mix(1.5,.28,a)*1.,head=(.25,.0,.04),coat='F6C22F',sit=sit,feet=SIT if sit else walk(t,9),hands={-1:((-.20,.22,.36),(0,0,0),(-1,-.5,0)),1:(tuple(mix((.22,.24,.38),(.50,.30,.36),g)),(0,0,0),(1,-.6,0))},prop=None)
        p['face']=merge(lips(t,'R','smile',.9),lid=max(.22,blink(t,1)),brow=(.4,-.2),gaze=(.45 if t<T0('sr2') or t>GIVE-.1 else .1,.0));p['_mugs']=1;return p
    if t>HOME2:                          # Dale's turn
        k=ramp(t,TURN-.75,TURN-.15);p.update(pos=(S[0]+1.62-.0*k,0,S[2]+.35),yaw=-.22,head=(-.20,.04,.0),hands={-1:((-.27,.10,.20),(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))})
        p['face']=merge(lips(t,'R','flat',.85),lid=max(.42,blink(t,1)),brow=(.1,.1),gaze=(-.5,-.35) if t<TURN+.45 else (-.1,-.05))
        if t>T1('work')+.25:p['face']=dict(mouth='smirk',lid=(.35,.35),brow=(.6,.0),gaze=(.1,.05))
        return p
    return None
# ---- Dale
def dale(t):
    br=.2*sin(t*2.2);f=dict(mouth='smirk',lid=max(.3,blink(t)),brow=(.35,.4),gaze=(0,0));p=dict(face=f,breath=br)
    if t<T0('works')-.2:
        p.update(pos=(.62,0,1.15),yaw=.80,head=(-.42,0,0))
        if t<LAUGH:f.update(mouth='flat',brow=(.9,-.2),gaze=(.5,.45),lid=max(.15,blink(t)));p['head']=(-.35,-.12,.14);p['hands']={1:((.16,.66,.30),(0,.3,-.4),(1,-.6,0)),-1:REST[-1]}
        elif t<T0('forgot')-.02:u=t-LAUGH;p.update(bend=.10+.14*sin(u*19),head=(-.35,-.22+.12*sin(u*19),.1),hands={-1:((-.16,.18,.34),(0,.4,0)),1:((.50,.52+.05*sin(u*19),.40),(0,0,-.4))});f.update(mouth='laugh',lid=1.,brow=(.7,.2))
        elif t<T1('sd1')+.2:k=amp(t);p['face']=merge(lips(t,'D','grin',1.2),lid=max(.2,blink(t)),brow=(.7,.3),gaze=(-.1,.05) if t>T1('forgot') else (.45,.1));p.update(head=(-.45,-.08-.05*k,.10*sin(t*7)),hands={1:((.46,.60+.05*sin(t*12),.42),(0,0,-.3)),-1:((-.42,.36,.22),(0,0,.3))},lean=.06)
        else:f.update(mouth='smirk' if t<T1('did')+.3 else 'flat',brow=(.2,.5) if t<T1('did')+.3 else (.8,-.4),gaze=(.55,.05),lid=max(.25,blink(t)));p['head']=(-.20,0,.12)
        return p
    if LOCK0-.55<t<DUSK+.25:            # locks everything
        k=amp(t) if t<T1('lock')+.1 else 0;p.update(pos=(1.12,.16,-4.75),yaw=-.35,head=(.10,-.05-.05*k,.06*sin(t*6)),hands={-1:((-.52,.62+.06*sin(t*14),.12),(0,0,.5)),1:((.36,.30,.30),(0,0,-.2))},twist=.2)
        p['face']=merge(lips(t,'D','grin',1.25),lid=max(.15,blink(t)),brow=(.5,.6),gaze=(0,.05))
        if t>T0('scare')-.1:q=ramp(t,W('scare',4),W('scare',4)+.25);p['face']=dict(mouth='smirk' if q<.4 else 'worry',lid=blink(t)*.9,brow=(.5+.4*q,.4-1.4*q),gaze=(-.55*q,0),wide=.4*q);p.update(head=(-.75*q+.1,0,0),hands=REST)
        return p
    if SHOCK-.42<t<PK-.45:       # an empty bed
        a=ramp(t,SHOCK-.42,SHOCK-.08);o=ROOM;p.update(pos=(o[0]+mix(3.2,1.35,a),.05,o[2]+.55),yaw=-1.15+.45*ramp(t,SHOCK+.1,SHOCK+.35),head=(.30,-.02,0),feet=walk(t,15) if a<.95 else {-1:(-.15,0,.02),1:(.15,0,.02)},hands={-1:((-.34,.74,.24),(0,0,.4)),1:((.34,.74,.24),(0,0,-.4))} if t>SHOCK else REST);f.update(mouth='gasp' if t>SHOCK else 'flat',wide=1.*(t>SHOCK),lid=0,brow=(1.2,-1.));return p
    torch={1:((.34,.44,.50),(0,-.2,0),(1,-.5,0)),-1:((-.36,.30,.20),(0,0,.2))}
    def run(o,x0,x1,z,a,b,**k):
        u=ramp(t,a,b)*.9+.1*lim((t-a)/(b-a));p.update(pos=(o[0]+x0+(x1-x0)*u,k.get('y',0.),o[2]+z),yaw=k.get('yaw',1.1),head=(-.55+.5*sin(t*9),.0,0),feet=walk(t,17,.30),hands=torch,bend=.14,_torch=1);f.update(mouth='worry',wide=.5,lid=0,brow=(1.,-1.1),gaze=(.5*sin(t*11),0))
    if PK-.45<t<BRG-.18:run(PARK,-2.6,.4,1.5,PK-.45,BRG-.1);return p
    if BRG-.18<=t<STN-.22:
        run(BRIDGE,-1.4,-.2,.10,BRG-.18,STN-.3,y=1.95);p.update(bend=.55,head=(-.2,.15,0),yaw=.25,feet={-1:(-.15,0,.02),1:(.15,0,.02)});return p
    if STN-.22<=t<OUT-.02:
        if t<NOTH-.15:run(STAT,-2.6,.35,.55,STN-.22,NOTH-.2,y=.70);return p
        q=ramp(t,NOTH-.1,NOTH+.35);p.update(pos=(STAT[0]+.35,.70,STAT[2]+.65),yaw=.05,head=(0,.28*q,.05*sin(t*2)),bend=.22*q,hands={-1:((-.30,.02,.16),(0,0,0)),1:((.30,.02,.18),(0,0,0))},crouch=.35*q,_torch=2);f.update(mouth='frown',lid=max(.35,blink(t)),brow=(.5,-1.3),gaze=(0,-.4),wide=0);return p
    if t>HOME2:
        p.update(pos=(S[0]-.15,-.05,S[2]-.02),yaw=.12,sit=True,feet=SIT,hands={-1:((-.17,.06,.36),(0,.3,0)),1:((.17,.06,.36),(0,.3,0))},head=(.0,.0,.10))
        if t<T0('when')-.1:f.update(mouth='flat',lid=max(.55,blink(t)),brow=(.3,-.4),gaze=(-.5,0));p['head']=(-.35+.0*t,.04,.10)
        elif t<TURN-.05:p['face']=merge(lips(t,'D','flat',1.1),lid=max(.2,blink(t)),brow=(.6,-.8),gaze=(.4,.3));p['head']=(.45,-.14,.06)
        else:
            v=t-W('work',3);f.update(mouth='flat' if v<.05 else 'O' if v<.55 else 'worry',lid=blink(t)*(v>1.),wide=.6*(v>.05),brow=(1.,-.6),gaze=(.3,.3) if v<.2 else (.05,-.75) if v<.85 else (-.05,.05));q=ramp(v,.15,.40);p['head']=(.45*(1-q),-.14+.34*q*(1-ramp(v,.85,1.1)),0)
            if v>.2:p['hands']={-1:((-.17,.06,.36),(0,.3,0)),1:((.13,.34,.36),(0,.5,-.4),(1,-.6,0))}
        return p
    return None
# ---- Walter
def walter(t):
    br=.15*sin(t*1.7);f=dict(mouth='flat',lid=max(.3,blink(t,2)),brow=(.2,-.4),gaze=(0,0));p=dict(face=f,breath=br)
    if t<VAN[0]+.0:
        if t<T0('works')-.3:return None
        p.update(pos=(-2.75,-.04,-3.55),yaw=.2,sit=True,feet=SIT,head=(.05,0,.05*sin(t*1.5)));f['mouth']='smile';return p
    if T0('dem')-.25<t<CAR[0]+.1:         # off home, suitcase in hand
        u=lim((t-T0('dem')+.25)/(CAR[0]-T0('dem')+.2));p.update(pos=(-1.0-5.6*u,0,1.7+.5*u),yaw=-1.10,head=(.55-.5*ramp(t,T0('walk')+.5,GOLD0+.2),-.02-.22*ramp(t,GOLD0-.1,GOLD0+.3),0),feet=walk(t,6.5,.2),hands={1:((.34,-.02,.10),(0,0,0)),-1:((-.34,.12,.14+.12*sin(t*6.5)),(0,0,0))},_case=1);f.update(mouth='smile',lid=max(.15,blink(t,2)),brow=(.6,-.7),gaze=(-.1,.2));return p
    if LOCK0-.4<t<DUSK+.25:              # behind the bars
        q=ramp(t,W('scare',1)-.1,W('scare',2));p.update(pos=(-2.75,.52,DZ+.04),yaw=.10,head=(.05*sin(t*11)*q,.02,0),hands={-1:((-.36,.62+.05*sin(t*17)*q,.40),(0,0,0)),1:((.36,.62-.05*sin(t*17)*q,.40),(0,0,0))});f.update(mouth='flat' if q<.3 else 'worry',wide=.8*q,lid=blink(t,2)*.8,brow=(.4+.7*q,-1.2),gaze=(.35*sin(t*7)*q,0));return p
    if REV-.45<t<IN+1.2 or BACK-.3<t<DAY2+.4:
        g=ramp(t,GIVE+.12,GIVE+.45);calm=ramp(t,DAWN0,DAWN1);p.update(pos=(S[0]+.42,-.05,S[2]-.02),yaw=.02,sit=True,feet=SIT,head=(-.05-.42*ramp(t,T0('late'),T0('late')+.3),.02,.03*sin(t*1.3)),hands={-1:(tuple(mix((-.17,.05,.36),(-.12,.26,.40),g)),(0,.3,0)),1:(tuple(mix((.17,.05,.36),(.14,.26,.40),g)),(0,.3,0))})
        w=(t>BACK-.3)*(1-calm);f.update(mouth='smile' if t<IN+1 or calm>.45 else 'flat',lid=max(.35,blink(t,2)),brow=(.35+.2*w,-.5-.6*w),gaze=(-.05,.1) if t<T0('late') else (-.55,.0));p['_mug']=g>.95;return p
    return None
# ------------------------------------------------------------------
LX=[(-1.0,-.3),(-2.0,.5),(-1.9,-1.2),(-.4,-1.5),(4.9,.1),(5.7,-.7),(5.2,1.2),(6.5,.5),(-3.0,-.3),(6.4,-1.8)]
def act(d,T,C,t):
    sn=snowk(t)
    if t<IN+1.5 or t>BACK-.4:
        drop=.34*(1-.55*ramp(t,PLANT-.01,PLANT+.05)-.45*ramp(t,PLANT+.61,PLANT+.67)) if t<3 else 0.
        with d.pose(*S),T.pose(*S):busstop(d,T,t,sn,drop,pole=True)
        op=ramp(t,OUT,OUT+.3)*(1-ramp(t,IN,IN+.2));lk=max(0,(t-LOCK0)/.12) if LOCK0<t<DUSK+.3 else 0.;door(d,T,op,lk,t);bay(d)
        if lk:bars(d,ramp(t,LOCK0+.2,LOCK0+.45))
    if t<T0('works')-.1:
        for i,(x,z) in enumerate(LX):m=LAUGH<t<T0('did');extra(C,i+3,x,z,atan2(1.6-x,1.6-z),t,1. if m else 0.,0.,.05+.12*sin(t*17+i)*m)
    # the three on the porch bench
    if T0('works')-.35<t<T0('dem')+.6:
        d.b(-2.75,.42,-3.55,2.7,.08,.5,'C98A50',WOOD)
        for s_ in(-1,1):d.b(-2.75+s_*1.1,.2,-3.55,.1,.4,.4,NAVY,METAL)
        for i,x in enumerate((-3.55,-1.95)):
            if t<VAN[i+1]:extra(C,40+i,x,-3.50,.2,t,-0. if t<VAN[0]+.1 else 1.,0.,0.,-.30,old=True)
        for i,x in enumerate((-2.75,-3.55,-1.95)):
            v=t-VAN[i]
            if 0<=v<.6:
                for j in range(12):a=j*2.4;r=.15+.75*(1-exp(-v*7))*(.4+.6*hsh(j));d.ball(x+r*cos(a),1.0+r*sin(a)*.9+.3*v,-3.3,*(3*[.80*(1-v/.6)*(.5+.5*hsh(j+3))]),'FFFFFF',.55)
    r=draw(T,'R',rosie,t,(T0('works')-.25,T0('dem')+.2,OUT-.1,IN+.5,COF,DAY2+.4,HOME2)) if rosie(t) else None
    if r:
        w=lambda *q:_w(r,q)
        if r.get('_ham'):h=np.mean([r['hands'][s_][0] for s_ in(-1,1)],0);up=lim((h[1]-.62)/.62);a=w(*(h+V(0,-.05,.02)));z=w(*(h+V(-.02,.10+.40*up,.46*(1-up)-.10*up)));rod(T,a,z,.05,'B5764A',WOOD);R=unit(z-a);sd=unit(np.cross(R,(0,1,.01)));rod(T,z-np.cross(R,sd)*.17,z+np.cross(R,sd)*.17,.20,RED,METAL)
        if r.get('_mugs'):
            for s_ in((-1,1) if t<GIVE+.42 else (-1,)):cup(d,T,w(*(np.array(r['hands'][s_][0])+V(0,.13,.10))),t)
    e=draw(T,'D',dale,t,(T0('works')-.2,LOCK0-.55,DUSK+.25,SHOCK-.42,SHOCK,PK-.45,BRG-.18,STN-.22,NOTH-.15,OUT-.02,HOME2)) if dale(t) else None
    if e and e.get('_torch'):
        h=np.array(e['hands'][1][0]);a=_w(e,h+V(0,.03,.0));z=_w(e,h+V(-.02,.02,.30));rod(T,a,z,.09,NAVY,METAL);rod(T,a+(z-a)*.8,z,.14,YEL,METAL,r2=.16)
        if e['_torch']==1:n=unit(z-a);[d.ball(*(z+n*(.10+.05*i)),*(3*[.15-.012*i]),'FFF6C8',2.4-.3*i) for i in range(4)]
    if e and t>HOME2:                     # he really has been here a while
        c=V(S[0]-.15,0,S[2]);
        for i in range(7):a=-.9+i*.3;p0=c+V(1.05,2.30,-.45);p1=c+V(.28+.10*i,1.55-.03*i,-.05);rod(d,p0,mix(p0,p1,1.)+V(0,.05*sin(i),0),.012,'FFFFFF',.4,caps=False)
        for i in range(3):u=(i+1)/4;P=[mix(c+V(1.05,2.30,-.45),c+V(.28+.10*j,1.55-.03*j,-.05),u) for j in range(7)];[rod(d,a,b_,.010,'FFFFFF',.4,caps=False) for a,b_ in zip(P,P[1:])]
        T.ball(*(c+V(.42,1.84+.03*sin(t*3),.08)),.10,.10,.10,'2A1420');[T.ball(*(c+V(.42+s_*.02,1.86+.03*sin(t*3),.13)),.03,.03,.02,'FFFFFF',.6) for s_ in(-1,1)]
        for i in range(3):T.cyl(S[0]-1.05+.16*(i%2),.09+0*i,S[2]+.35+.14*i,.15,.18,.15,'FFFFFF',CLOTH)
    g=draw(T,'M',walter,t,(VAN[0],T0('dem')-.25,CAR[0]+.1,LOCK0-.4,DUSK+.25,REV-.45,IN+1.2,BACK-.3)) if walter(t) else None
    if g and g.get('_case'):h=np.array(g['hands'][1][0]);suitcase(T,_w(g,h+V(.02,-.24,0)),g['yaw'])
    if g and (REV-.45<t<IN+1.2 or t>BACK-.3):
        suitcase(T,V(S[0]+1.02,.24,S[2]+.30),1.57)
        if sn>.1:T.ball(S[0]+.42,1.80,S[2]+.0,.60,.13*sn,.58,'F6FAFF',CLOTH)
        if t>GIVE+.42:cup(d,T,_w(g,(np.array(g['hands'][-1][0])+np.array(g['hands'][1][0]))/2+V(0,.10,.06)),t)
        if BACK-.2<t<DAWN1+.1:                 # the worry over his head
            k=(1-ramp(t,DAWN0+.2,DAWN1))*ramp(t,BACK-.2,BACK+.1);c=V(S[0]+.42,2.22,S[2]+.35)
            for i in range(30):a,b_=i*.85+t*2.5,(i+1)*.85+t*2.5;q=lambda a:c+V(.34*k*cos(a)*(1+.3*sin(a*.37)),.15*k*sin(a*1.3)*(1+.3*cos(a*.51)),.10*sin(a*.7));rod(T,q(a),q(b_),.030*k+.002,'2B2250',0,caps=False)
def _w(p,q):
    """torso-frame point of a drawn person to the world"""
    b=Batch();hip=.52-p.get('crouch',0.)*.2;x,y,z=p['pos']
    with b.pose(x,y+p.get('jump',0.),z,yaw=p['yaw']):
        with b.pose(0,hip,0,yaw=p.get('twist',0.),ax=p.get('bend',0.),az=p.get('lean',0.)):return b.world(*q)
def cup(d,T,c,t):
    T.cyl(*c,.17,.19,.17,'FFFFFF',CLOTH);T.b(c[0],c[1],c[2]+.086,.06,.06,.01,RED);d.cyl(c[0],c[1]+.097,c[2],.14,.012,.14,'6B3A22',0)
    for i in range(3):u=(t*.7+i/3)%1;d.ball(c[0]+.04*sin(u*7+i),c[1]+.16+.34*u,c[2],*(3*[.03+.04*u]),'FFFFFF',.5*(1-u)+.1)
def suitcase(T,c,yaw):
    with T.pose(*c,yaw=yaw):T.b(0,0,0,.16,.40,.56,'9A5A34',WOOD);T.b(0,0,.17,.17,.41,.05,'F2B233',METAL);T.b(0,0,-.17,.17,.41,.05,'F2B233',METAL);T.put('ring',0,.22,0,.16,.16,.3,'5B3A22',WOOD,yaw=pi/2)
# ------------------------------------------------------------------ one camera, no cuts
def cam_keys():
    K=[]
    def o(t,p,d,yaw,rise,fov=44,bank=0):K.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    def k(t,e,a,fov=52,bank=0):K.append((t,V(*e),V(*a),fov,bank))
    up=V(0,1,0);R=V(1,0,0);SG=S+V(-1.72,2.66,.42);RF=V(2.0,1.58,1.4);DF=V(.66,1.58,1.2);WF=V(S[0]+.42,1.52,S[2]+.05)
    # the sign goes up
    o(0,SG-up*.28,1.55,-14,-.25,46,-4);o(.55,SG-up*.40,1.8,6,-.45,48,1);o(1.55,V(1.7,1.75,1.1),3.9,14,.25,50,0);o(2.7,V(1.9,1.9,.2),7.0,6,.7,54,2);o(T0('laugh')+.45,V(1.4,1.45,.8),5.2,-8,.15,52,-2)
    o(T0('forgot')+.40,DF+V(.12,-.10,0),2.35,-4,.0,45,2);o(T1('sd1')-.05,DF+V(.10,-.08,0),2.15,8,.02,44,0);o(T0('did')+.08,RF+V(-.02,-.08,0),2.15,-16,.0,44,-2);o(T1('sr1'),RF+V(0,-.06,0),1.95,-4,.02,43,0)
    # Linden House
    o(T0('works')+.75,V(0,2.9,-5.4),10.4,10,.2,54,-3);o(W('works',5),V(-.2,2.7,-5.2),8.6,-2,.0,54,1);o(T0('vanish')+.12,V(-2.6,1.05,-3.6),4.9,-6,.25,50,2);o(T1('vanish')-.1,V(-2.6,1.05,-3.6),4.4,6,.15,50,0)
    # Walter sets off for a house that is not there any more
    o(T0('dem')+.42,V(-1.9,1.25,1.85),3.0,-14,.10,47,-2);o(T0('walk')+.35,V(-3.1,1.25,1.95),2.9,4,.10,47,1);o(T1('walk')-.08,V(-4.75,1.40,2.05),4.3,16,-.05,50,0)
    dr=DREAM+V(0,1.5,.5);o(GOLD0+.55,dr+V(.8,-.4,0),7.4,34,-.3,52,-3);o(T1('ago')-.1,dr,5.6,22,.0,50,0)
    # police, again and again
    o(CAR[0]+.55,V(-2.2,1.0,6.6),6.2,-12,.7,54,4);o(T1('police')+.05,V(1.2,1.0,6.6),5.6,4,.5,52,0);o(T0('again')+.45,V(-.5,1.1,6.5),5.4,14,.3,52,-2);o(T1('again')-.1,V(1.0,1.1,6.4),4.4,-6,.2,50,1)
    # padlocks
    o(LOCK0+.18,V(.72,1.50,-5.1),3.6,-10,.05,48,-3);o(T1('sd2')-.15,V(1.0,1.48,-5.0),3.5,2,.05,47,0);o(W('scare',2)+.1,V(-2.6,1.95,-5.2),2.6,16,.0,47,2);o(T1('scare')-.1,V(-2.72,1.95,-5.2),2.15,2,.0,45,0)
    # the empty bed
    q=ROOM;o(T0('night')+.72,q+V(-.6,1.25,-.8),4.9,24,.9,54,-4);o(SHOCK-.1,q+V(-.2,1.2,-.5),4.2,12,.6,53,0);o(T1('night'),q+V(1.30,1.32,.4),3.4,0,.15,50,1)
    # the search
    q=PARK;o(PK,q+V(-.6,1.35,.2),5.4,-18,.4,54,-4);o(T1('park')-.02,q+V(.2,1.3,.4),4.6,4,.2,53,1);q=BRIDGE;o(BRG+.28,q+V(-.3,2.6,.2),4.8,-14,.2,54,4);q=STAT;o(STN+.36,q+V(-.6,2.1,.6),5.0,-20,.2,54,-4);o(NOTH-.12,q+V(.35,2.05,.7),3.6,-4,.2,50,0);o(T1('nothing')+.10,q+V(.33,2.0,.75),2.9,0,.15,46,0)
    # she just walks outside
    k(OUT+.14,(15,8.2,13),(2,3.4,-4),58,4)
    o(OUT+.56,V(.15,1.55,-4.2),4.4,-16,.25,50,-2);o(REV-.15,V(1.0,1.5,-.6),3.9,-6,.25,49,0);o(W('there',2)+.05,V(S[0]-.15,1.45,S[2]),5.0,14,.45,51,1);o(T0('sitting')+.6,V(S[0]+.2,1.45,S[2]),3.8,6,.25,48,0);o(T0('calm')-.1,WF,2.3,-8,.05,44,0);o(T1('calm')+.05,WF,1.95,2,.05,43,0)
    # up into his memory
    m=MEM;o(T0('why')+.30,m+V(0,-.6,0),7.2,-6,-1.0,52,-3);o(NEW0-.25,m+V(0,1.05,0),4.6,-14,.1,50,1);o(NEW0+.75,m+V(.1,.85,0),4.0,8,.0,50,0);o(OLD+.35,m+V(0,-1.25,0),3.1,16,.15,48,-2);o(T1('old')-.05,m+V(0,-1.25,0),2.6,0,.1,47,0)
    o(BLD-.35,m+V(0,-.18,.5),2.05,-12,.05,45,2);o(BLD+.32,m+V(.05,-.50,.5),2.2,-2,.1,46,0);o(SGN+.05,m+V(0,-.42,1.1),2.0,10,.0,45,-1);o(T1('sign')+.05,m+V(0,-.42,1.1),1.75,2,.0,44,0);o(PATH+.55,m+V(.02,-.42,1.1),4.0,-6,.05,46,0);o(T1('wait')-.02,m+V(.04,-.42,1.1),3.5,4,.05,46,1)
    # morning
    o(BACK+.55,WF+V(-.1,.12,0),3.1,-14,.30,47,-2);o(W('fades',5),WF+V(-.05,.18,0),2.6,2,.12,45,0);o(T1('fades')-.05,WF+V(-.15,.05,0),2.7,14,.08,46,1);o(T0('late')+.2,V(S[0]-.05,1.42,S[2]),3.6,-6,.08,46,0);o(T1('sr2'),V(S[0]-.05,1.40,S[2]),3.4,6,.06,46,0);o(GIVE+.3,V(S[0]-.04,1.36,S[2]),3.35,0,.06,46,0)
    # across Europe
    k(T0('europe')+.12,(-6,7.5,1),(-26,2.5,-26),58,-6);o(T0('europe')+.75,EU+V(0,1.6,-1.5),12.5,24,3.4,54,-2);o(W('europe',5)+.2,EU+V(0,1.6,-1.5),10.6,4,2.6,54,1);o(T1('europe')+.02,EU+V(.2,1.7,-1.5),9.4,-8,2.2,54,1)
    # and Dale
    k(HOME2+.26,(-5,6.0,3),(1.5,1.6,0),58,5);o(T0('dale')+.62,V(S[0]-.1,1.5,S[2]),4.6,-8,.25,50,0);o(T1('dale')+.1,V(S[0]-.1,1.48,S[2]),3.6,2,.12,48,0);o(T0('when')+.25,V(S[0]+.05,1.42,S[2]),2.7,12,.05,46,1);o(T1('when')-.02,V(S[0]+.15,1.44,S[2]),2.7,6,.05,46,0)
    o(TURN+.10,V(S[0]+1.60,1.55,S[2]+.35),2.5,-10,.0,44,-2);o(T1('work')+.02,V(S[0]+1.58,1.53,S[2]+.35),2.5,-6,.0,44,0);o(T1('work')+.42,V(S[0]-.05,1.38,S[2]),2.9,2,.05,47,1);o(DUR+.05,V(S[0]+.45,1.42,S[2]+.1),4.3,6,.15,49,0)
    return K
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,calm=[(T0('there'),T1('calm')+.1,.45),(NEW0,T1('wait'),.55),(T0('europe'),T0('europe')+.8,0.),(HOME2,HOME2+.8,0.),(T0('late'),T1('coffee')+.2,.5),(T0('when'),DUR+1,.5),(OUT-.1,OUT+.5,.3)])
def camera(t):
    eye,at,fov,bank=CAM.at(t);s=shake(t)*min(1,np.linalg.norm(eye-at)/2.4);return eye+s,at+s*.8,fov,radians(bank)
def frame(t):
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;n=night(t);sn=snowk(t);mem=IN+.1<t<BACK+.3;act(d,T,C,t)
    if GOLD0-.9<t<CAR[0]+.35:dream(d,t,.2+.8*ramp(t,GOLD0-.8,GOLD0+.2))
    if CAR[0]-.4<t<LOCK0-.02:
        for i,(c,dr) in enumerate(zip(CAR,(1,-1,1))):
            v=t-c;x=dr*((-6.5+6.6*v) if i==0 else (-7+13*v))
            if -.1<v<1.7 and abs(x)<13:
                s_=police(d,T,x,dr,t)
                for q in range(2):extra(C,90+q,x+dr*(-.05+.45*(q==0)-.35*(q==1)),6.6,pi/2*dr,t,0.,0.,0.,-.42,old=q==1,police=q==0)
    if DUSK<t<PK-.05:room(d,t,1.)
    if SHOCK+.2<t<BRG+.1:park(d,t)
    if PK<t<STN+.1:bridge(d,t)
    if BRG<t<OUT+.35:station(d,T,t,ramp(t,STN-.1,NOTH+.8)**2)
    if mem:memory(d,T,t,(NEW0,NEW1,OLD,BLD,SGN,PATH,HOMEK))
    if DAY2<t<HOME2+.5:europe(d,T,C,t,EUR)
    snowground(d,sn)
    if sn>.05 and not (IN+.5<t<BACK):snowfall(d,t,at,sn*(1-.8*ramp(t,DAWN0,DAWN1)))
    if n>.3 and t>DUSK:
        for x in(-8.6,8.4):d.ball(x,3.1,3.6,.44,.48,.44,'FFE2A0',2.2)
        d.ball(S[0],2.30,S[2]+.1,1.9,.06,.12,'FFF1C8',2.0)
        for x in(-1.35,1.35):d.ball(x,2.72,-4.5,.26,.30,.26,'FFE2A0',2.2)
    v=unit(eye-at);side=unit(np.cross((0,1,0),v));D=np.linalg.norm(eye-at);q=min(1.,D/2.2);L0=at+v*1.5*q+V(0,.75,0)*q-side*.8*q;warm=ramp(t,DAWN0,DAWN1)*(t<DAY2)
    A=mix((.50,.52,.60),(.22,.27,.48),n);KY=mix(V(1.12,.98,.76)+warm*V(.10,-.06,-.18),(.30,.42,.74),n);room_=DUSK+.3<t<PK-.2
    st=dict(sun=(-.45,.80,.62),amb=tuple(A),key=tuple(KY),mist=.006+.010*n,fog=tuple(mix((.72,.84,.92),(.16,.21,.42),n)),rad=5.4,bank=bank,night=n,
        lamps=[(L0,V(.55,.47,.40)*(1+.35*n)),(at+V(1.6,.6,-1.7),V(.30,.40,.70)),((S[0],2.1,S[2]+.35),V(1.1,.80,.42)*n),((0,2.3,-4.2),V(1.0,.62,.28)*(n*.9+.1)),((-2.75,1.9,DZ+.9),V(.9,.55,.25)*(.35+.5*n)),(at-v*1.6+side*1.4+V(0,1.2,0),V(.40,.34,.40))],dof=.75 if D<7 else .35,motion=1.,flash=0.,ink=.0021)
    if D>6:st['rad']=11.
    if t>T0('europe')+.2 and t<HOME2+.3:st.update(rad=13.,dof=.3)
    if GOLD0-.5<t<CAR[0]+.1:k=ramp(t,GOLD0,GOLD0+.4);st.update(amb=tuple(mix(A,(.66,.52,.42),k)),fog=tuple(mix(st['fog'],(1.,.80,.52),k)),mist=.006+.03*k)
    if room_:st['lamps'][3]=(ROOM+V(-2.2,1.5,-1.2),(1.2,.75,.35));st['amb']=(.34,.36,.52)
    if PK-.5<t<BRG-.1:st['lamps'][3]=(PARK+V(-2.4,2.8,-.2),(1.,.75,.42))
    if BRG-.1<=t<STN-.1:st['lamps'][3]=(BRIDGE+V(-3.2,2.8,1.4),(1.,.75,.42));st['lamps'][4]=(BRIDGE+V(3.2,2.8,1.4),(1.,.75,.42))
    if STN-.1<=t<OUT+.1:st['lamps'][3]=(STAT+V(0,3.,1.4),(1.,.78,.48))
    if mem:k=ramp(t,IN+.1,IN+.4)*(1-ramp(t,BACK,BACK+.3));st.update(amb=tuple(mix(A,(.50,.48,.62),k)),lamps=st['lamps'][:2]+[(MEM+V(0,-1.6,1.6),V(1.1,.75,.35)*k)]+st['lamps'][3:])
    if CAR[0]<t<LOCK0-.2:st['lamps'][3]=((at[0],1.9,6.6),V(.2,.5,1.6)*(.4+.6*(sin(t*22)>0)))
    return d,T,C,cam,st

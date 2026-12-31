"""Pistol shrimp: performance, the snap, and the single camera path. Everything is keyed to timing.json."""
from world import *
from core import *
from core import _C,_R
SNAP=T0('snap')+.05;FZ=SNAP+.09;REW=T0('closer')-.05;SHUT0=W('slam',3);SHUT1=T1('slam')-1.55;PUNCH=W('slam',7)+.02
BORN=W('jet',5)-.02;CRUSH0=W('crush',3);BOOM=T0('boom')+.02;WAVE=T0('sound');UNF=T0('andcarl')-.16;LAND=UNF+.74;OUT=T0('lights')
WAR=T0('war')-.30;HOME=T0('ohcave')-.36;LOU=T0('lobster')-.1;POP=T1('trust')+.12
PX,PZ,PS=-.62,.30,.62;CS=.95
WP=V(44.,0,-22.)
def frozen(t):return ramp(t,FZ,FZ+.10)*(1-ramp(t,UNF-.08,UNF+.01))
def simtime(t):
    if t<FZ:return t
    if t<UNF:return FZ+.02*(t-FZ)
    return FZ+.02*(UNF-FZ)+(t-UNF)
def shake(t):
    a=0.
    for c,k,d in((SNAP,.050,8.),(PUNCH+.12,.010,10.),(BOOM,.030,7.),(UNF,.045,7.),(LAND,.05,8.)):
        if t>=c:a+=k*exp(-d*(t-c))
    return a*V(sin(t*71+1),sin(t*83),0)
def openk(t):
    if t<T0('aims')+.10:return .0
    if t<SNAP:return smooth((t-T0('aims')-.10)/.35)*(1+.06*sin(t*40)*(t>T1('aims')))
    if t<REW:return max(0.,1-(t-SNAP)/.05)
    if t<SHUT0:return smooth((t-REW)/.50)
    if t<PUNCH:return 1-.60*smooth((t-SHUT0)/(PUNCH-SHUT0))
    if t<PUNCH+.24:return .40*(1-((t-PUNCH)/.24)**2)
    return 0.
def penny_state(t):
    """aim 0..1, blow 0..1"""
    aim=ramp(t,T0('aims')-.25,T0('aims')+.15)*(1-ramp(t,OUT-.05,OUT+.25));return aim,ramp(t,OUT-.05,OUT+.30)
CLAWL=V(.10,.80,.86)
def CP(t=None):                         # claw origin in the world while aiming
    return V(PX+CLAWL[2]*PS,CLAWL[1]*PS,PZ-CLAWL[0]*PS)
K=.82*PS;CO=CP();MUZ=CO+V(.90*K,.10*K,0);BUB=CO+V(1.62*K,.10*K,0);SOCK=CO+V(.42*K,.06*K,0)
def carlpos(t):
    if t<T0('charge')-.25:return V(1.62-.14*ramp(t,T0('orwhat'),T0('orwhat')+.3)+.14*ramp(t,T0('nope')+.2,T0('nope')+.7),0,.10)
    if t<T0('charge')+.55:return V(1.62+1.9*ramp(t,T0('charge')-.25,T0('charge')+.45),0,.15)
    a=T1('aims')-.12
    if t<a:return V(3.52+.05*sin(t*40),0,.15)
    if t<FZ:u=(t-a)/(FZ-a);return V(3.52-1.62*u**1.6,.20*u,.15)
    if t<UNF:return V(1.90,.20,.15)
    v=t-UNF;u=min(1,v/(LAND-UNF));y=.20+1.7*u-1.9*u*u
    if v>LAND-UNF:w=v-(LAND-UNF);y=.10*abs(sin(w*12))*exp(-w*6)
    return V(1.90+1.25*(1-(1-u)**2),max(0,y),.15)
def soft(f,t,n=6,fence=()):
    """average a pose vector over a few frames, never across a fence: no one-frame snaps"""
    W_=0.;o=0.
    for i in range(-n,n+1):
        u=t+i/60
        if any((t<c)!=(u<c) for c in fence):continue
        w=1-abs(i)/(n+1);o=o+np.asarray(f(u),'d')*w;W_+=w
    return o/W_
def penny_num(t):p=penny_act(None,None,t);return [*p['head'],*p['claw'][0],p['yaw'],p['lean'],p['_r'][0],p['_r'][1]]
def carl_num(t):
    p=carl_act(None,None,t);v=[p['yaw'],p['stalk'],p['roll'],p['lean'],p['limp']]
    for s_ in(-1,1):v+=[*p['arms'][s_][0],*p['arms'][s_][1]]
    return v
def penny_act(d,T,t):
    s=simtime(t);aim,blow=penny_state(t);yaw=.95+.62*aim;hd=[-.10,0,0];f=dict(mouth='smirk',lid=max(.40,blink(t)),brow=(.2,.2),gaze=(.55,.45))
    rest=(V(.62,.62,.30),-1.2,.25);c=mix(rest[0],CLAWL,aim);ry=-1.2-.37*aim;rz=.25*(1-aim);bob=.012*sin(s*2.2);sm=((-.44,.52,.26),(-1.9,0,.3));lean=0.
    if t<T0('cave'):
        a=ramp(t,1.0,1.4)*(1-ramp(t,3.2,3.6));f=dict(mouth='smirk' if t<2.4 else 'smile',lid=max(.42-.2*a,blink(t)),brow=(.2+.4*a,.3),gaze=(-.25*(1-a)+.3*a,.15*(1-a)+.3*a));hd=[-.65+.35*a,0,.06*sin(t*2)]
        c=mix(c,V(.60,.86,.46),a);rz+=.35*a
    elif t<T0('last')-.05:f=dict(mouth='flat',lid=max(.50,blink(t)),brow=(.1,.1),gaze=(.55,.6));hd=[.0,-.18,0]
    elif t<T0('orwhat'):k=amp(t);f=merge(lips(t,'P','flat',.9),lid=max(.48,blink(t)),brow=(.1,.6),gaze=(.4,.5));hd=[-.22,-.14-.05*k,.05]
    elif t<T0('nope')-.05:f=dict(mouth='flat',lid=max(.5,blink(t)),brow=(.0,.3),gaze=(.55,.6));hd=[.0,-.16,0]
    elif t<T0('thumb')+.1:f=merge(lips(t,'P','smirk',.9),lid=.45,brow=(.3,.2),gaze=(.0,.1));z_=1-ramp(t,T1('nope'),T0('thumb')+.06);hd=[-.65+.05*(1-z_),-.02*z_,(-.10+.16*sin((t-T0('nope'))*9))*z_+.04*sin(t*3)*(1-z_)]
    elif t<T0('aims')-.2:
        a=ramp(t,W('claw',3)-.2,W('claw',4))*(1-ramp(t,T0('charge')-.2,T0('charge')));f=dict(mouth='smile',lid=max(.35,blink(t)),brow=(.5*a+.2,.1),gaze=(-.1+.6*a,-.2*a));hd=[-.6+.4*a,.05*a,.04*sin(t*3)];c=mix(c,V(.52,1.0,.62),a);rz+=.55*a+.05*sin(t*9)*a
    elif t<UNF:
        w=t>=SNAP;f=dict(mouth='flat',lid=(.62,.35) if not w else .35,brow=(-.2,.9),gaze=(.35,.1));hd=[-.30,.0,.05];lean=.04
    elif t<OUT:f=dict(mouth='smirk',lid=.35,brow=(.4,.3),gaze=(.55,.1));hd=[-.12,0,0]
    else:
        bl=.55<t-OUT<1.0 or 0.20<t-OUT<.5;f=dict(mouth='O' if bl else 'smirk',mw=.55 if bl else 1,mh=.6 if bl else 1,lid=.55 if bl else (.95,.3),brow=(.3,.1),gaze=(.3,-.1));hd=[-.42+.35*blow,.02,.0]
    ry_=ry+(-.25)*blow;c=mix(c,V(.30,.98,.66),blow);rz=rz*(1-blow)+1.05*blow
    o=openk(t);plug=ramp(t,W('plug',2)-.05,W('plug',2)+.2)*(1-ramp(t,PUNCH+.1,PUNCH+.4))
    p=dict(pos=(PX,0,PZ),yaw=yaw,scale=PS,t=s,face=f,head=tuple(hd),claw=(c,rot(ry_,0,rz)),open=o,plug=plug,small=sm,bob=bob*(1-aim),lean=lean);p['_r']=(ry_,rz)
    if T is None:return p
    q=soft(penny_num,t,6,(SNAP,));p.update(head=tuple(q[:3]),claw=(V(*q[3:6]),rot(q[8],0,q[9])),yaw=q[6],lean=q[7]);yaw=q[6];c=V(*q[3:6]);ry_,rz=q[8],q[9]
    penny(T,p)
    if blow>.6:
        with T.pose(PX,0,PZ,yaw=yaw,scale=PS):tip=T.world(*(c+rot(ry_,0,rz)@V(.72,.02,0)))
        for i in range(9):
            w=((t-OUT)*1.4+hsh(i))%1;d.ball(tip[0]+.10*sin(w*7+i)*w,tip[1]+.55*w,tip[2]+.05*(hsh(i+3)-.5),*(3*[.035+.05*w]),'D8FBFF',.55)
def carl_act(d,T,t):
    s=simtime(t);P=carlpos(t);yaw=-.95;f=dict(mouth='frown',lid=max(.15,blink(t,1)),brow=(-.1,.9),gaze=(-.6,-.55));st=0.;run=0.;roll=0.;lean=0.;twist=0.;A={};limp=0.;stars=0
    up=lambda q,w=0.:{s_:((s_*1.12,.70+q,.24),(-pi/2-s_*.35,0,.35+w*s_)) for s_ in(-1,1)}
    A=up(.02*sin(s*3))
    if t<T0('cave'):f=dict(mouth='smirk',lid=max(.25,blink(t,1)),brow=(-.1,.8),gaze=(-.6,-.5));st=-.4;lean=.06
    elif t<T0('last'):
        k=amp(t);u=t-T0('cave');f=merge(lips(t,'C','frown',1.3),lid=.12,brow=(-.2+.2*k,1.1),gaze=(-.6,-.6));st=-.7;lean=.13+.05*k;A[-1]=((-1.0,1.0+.10*sin(u*13),.95),(-pi/2-.1,0,.05));A[1]=((1.1,1.15+.08*sin(u*11),.3),(-pi/2-.6,0,.6))
    elif t<T0('orwhat')-.05:f=dict(mouth='smirk',lid=max(.45,blink(t,1)),brow=(.2,.3),gaze=(-.55,-.5));st=.2
    elif t<T0('nope')-.02:
        k=amp(t);u=t-T0('orwhat');f=merge(lips(t,'C','grin',1.2),lid=.2,brow=(.5*sin(u*6),.4),gaze=(-.6,-.6));st=-.8+.4*sin(u*5);lean=.12
        q=W('orwhat',3);o=.10*abs(sin((t-q)*14))*(t>q-.1);A[-1]=((-.92,1.02+o,.98),(-pi/2-.1,0,.05+2*o))
    elif t<T0('charge')-.25:
        u=t-T0('nope');f=dict(mouth='laugh' if u<2.2 else 'grin',lid=1. if u<1.5 else .25,brow=(.3,.5),gaze=(-.6,-.5));lean=-.05+.03*sin(t*20)*(u<1.5)
    elif t<FZ:
        a=T1('aims')-.12;run=1. if t>T0('charge')+.45 else .4;f=dict(mouth='yell' if t>T0('charge')+.3 else 'frown',lid=0.,brow=(-.3,1.4),gaze=(-.55,-.2));yaw=-1.05;lean=.10+.10*ramp(t,a,FZ);A=up(.45*ramp(t,T0('charge'),T0('charge')+.3)+.08*sin(t*25),.3)
    elif t<UNF:f=dict(mouth='yell',lid=0.,brow=(-.3,1.4),gaze=(-.55,-.25));yaw=-1.05;lean=.20;run=1.;A=up(.50,.3)
    elif t<LAND:v=(t-UNF)/(LAND-UNF);f=dict(mouth='worry',wide=1.,lid=0.,brow=(1.,-1.2),gaze=(0,.3),mw=1.2);yaw=-1.05+.3*v;lean=.20-.95*v;A=up(.30-.5*v,-.3);roll=.3*sin(v*3)
    else:
        v=t-LAND;f=dict(mouth='flat' if v<.3 else 'smile',lid=1. if v>.12 else .4,happy=-1 if v>.12 else 1,brow=(.6,-1.),mw=.9);yaw=-.45;lean=-.50;roll=.22;limp=1.;stars=v>.2;A={s_:((s_*1.15,.42,.30),(-pi/2-s_*.9,0,-.3)) for s_ in(-1,1)}
    if T is None:return dict(yaw=yaw,stalk=st,roll=roll,lean=lean,limp=limp,arms=A)
    q=soft(carl_num,t,6,(UNF,));yaw,st,roll,lean,limp=q[:5];A={-1:(tuple(q[5:8]),tuple(q[8:11])),1:(tuple(q[11:14]),tuple(q[14:17]))}
    crab(T,dict(pos=tuple(P+V(0,-.12*limp,0)),yaw=yaw,scale=CS,t=s if t<LAND else t,face=f,stalk=st,run=run,roll=roll,lean=lean,twist=twist,arms=A,band=1,limp=limp,bob=0. if t>=FZ else None or .015*sin(s*2.8)))
    if stars:
        for i in range(5):
            a=t*3.4+i*2*pi/5;q=P+V(-.05+.50*cos(a),1.36+.05*sin(a*2),.35+.34*sin(a))
            for j in range(5):c=j*2*pi/5+pi/2;rod(T,q,q+V(.085*cos(c),.085*sin(c),0),.050,'FFE23A',1.05,r2=.012)
def ringz(d,p,r,th,col,g,ax=0.):
    if r>.004:d.put('hoop',*p,r*2,r*2,th,col,g,ax=ax)
def physics(d,T,t):
    """jet, bubble, collapse, light, sound"""
    if SNAP<=t<FZ+.35:
        v=t-SNAP;n=ramp(v,0,.03)*(1-ramp(t,FZ+.10,FZ+.35))
        for i in range(16):a=i*2.4;r=.06+.35*min(1,v*9)*hsh(i);d.ball(*(MUZ+V(.16+r*cos(a)*.7,r*sin(a)*.8,.08*(hsh(i+4)-.5))),*(3*[.045*n*(.5+hsh(i+2))]),'E8FDFF',.8)
    if T0('never')+.25<t<T0('what')-.05:             # the gap
        a=ramp(t,T0('never')+.25,T0('never')+.45)*(1-ramp(t,T0('what')-.25,T0('what')-.05));x0=MUZ[0]+.06;x1=1.02;m=(x0+x1)/2;L=(x1-x0)/2*a
        for q in(-1,1):rod(d,(m,CO[1]+.06,CO[2]+.2),(m+q*L*.70,CO[1]+.06,CO[2]+.2),.030,'FFE23A',1.2);d.put('cone',m+q*L*.86,CO[1]+.06,CO[2]+.2,.10*a,L*.30,.10*a,'FFE23A',1.2,az=-q*pi/2)
    if T0('what')-.02<t<REW+.15:
        a=ramp(t,T0('what')-.02,T0('what')+.14)*(1+.25*spring(t-T0('what')-.1,3.,7.))*(1-ramp(t,REW-.05,REW+.15));T.put('@q',.78,CO[1]+.18,CO[2]+.16,.40*a,.52*a,.004,'FFFFFF',0,az=.10*sin(t*5))
    if T0('plug')-.1<t<PUNCH+.12:                     # the pocket of water
        a=ramp(t,W('plug',6)-.1,W('plug',6)+.15);o=openk(t)
        for i in range(12):
            q=(hsh(i),hsh(i+20),hsh(i+40));w=.012*sin(t*4+i);d.ball(*(SOCK+V((q[0]-.5)*.10*K*1.4,(-.02+.10*q[1])*K+w*.3,(q[2]-.5)*.10*K*1.4+.0)),*(3*[.030*a*(.6+.6*q[1])]),'9BEBFF',.75)
        if a>0:ringz(d,SOCK+V(0,.035*K,0),.115*K*(1+.10*sin(t*8)),.03,'BFF6FF',1.0,ax=pi/2)
    if PUNCH+.10<=t<CRUSH0+.3:                        # the jet
        v=t-PUNCH-.10;fade=1-ramp(t,BORN+.5,CRUSH0+.3);head=MUZ[0]-.10+(BUB[0]-MUZ[0]+.62)*(1-exp(-v*1.9));tail=SOCK[0]+max(0,v-1.1)*.42
        n=15;pt=lambda u:V(tail+(head-tail)*u,CO[1]+.09*K+.010*sin((tail+(head-tail)*u)*20-t*16)*u,CO[2]+.008*cos(tail*19+u*5-t*15))
        for i in range(n):
            u=(i+.5)/n;r=(.030+.055*u**1.3)*fade
            if r>.003:rod(d,pt(i/n),pt((i+1)/n),r,'C9F7FF',.72);rod(d,pt(i/n)+V(0,r*.22,r*.42),pt((i+1)/n)+V(0,r*.22,r*.42),r*.30,'FFFFFF',1.1,caps=False)
        for i in range(16):
            u=(t*1.9+hsh(i))%1;x=SOCK[0]+(head-SOCK[0])*u;a=i*2.4;r=.04+.07*u;d.b(x,CO[1]+.09*K+r*sin(a),CO[2]+r*cos(a),.12*fade*(1-u*.3),.008*fade,.008*fade,'FFFFFF',1.0)
        if fade>.05:ringz(d,(head,CO[1]+.09*K,CO[2]),.07*fade,.5,'E8FDFF',.8)
    # bubble
    rb=0.
    if t>=BORN and t<BOOM:
        g=ramp(t,BORN,BORN+.75);rb=.155*g*(1+.04*sin(t*17)*g)*(1+.12*spring(t-BORN-.6,2.6,4.));c=ramp(t,CRUSH0,BOOM);rb*=(1-.93*c**2.2);rb*=1+.10*sin(t*46)*c*(c<.9)
        sq=1+.10*sin(t*30)*c;d.ball(*BUB,rb*2*sq,rb*2/sq,rb*2,'BFF1FF',.42);ringz(d,BUB+V(0,0,rb*.2),rb*1.02,.10,'F4FFFF',1.2);d.ball(*(BUB+V(-rb*.38,rb*.42,rb*.80)),rb*.40,rb*.26,rb*.14,'FFFFFF',1.4);d.ball(*(BUB+V(rb*.42,-rb*.40,rb*.78)),rb*.16,rb*.12,rb*.08,'FFFFFF',1.1)
        if c>0:
            for i in range(10):          # the sea pushes in from every side
                a=i*2*pi/10+.1;w=((t*2.1+i*.13)%1);r=rb+.045+.13*(1-w);p=BUB+V(cos(a)*r,sin(a)*r,.02);k=sin(pi*w)*min(1,c*5);q=V(-cos(a),-sin(a),0)
                rod(d,p,p+q*.07*k,.016*k,'2FE0FF',1.1,caps=False);d.put('cone',*(p+q*.085*k),.050*k,.06*k,.050*k,'2FE0FF',1.1,az=a+pi/2)
    if BOOM<=t<UNF+.3:
        v=t-BOOM;life_=1-ramp(t,WAVE-.15,WAVE+.35)*.55;life_*=1-ramp(t,UNF,UNF+.25);pul=1+.12*sin(t*23)+.08*sin(t*37)
        r=.050*life_*pul*(1+3.2*exp(-v*9));hot=ramp(t,W('sun',4),W('sun',7))*(1-ramp(t,WAVE-.3,WAVE))
        d.ball(*BUB,r*2,r*2,r*2,'FFF6D0',2.8);d.ball(*(BUB-V(0,0,.03)),r*3.2,r*3.2,r*1.6,'FFC23A',1.6);d.ball(*(BUB-V(0,0,.06)),r*4.6,r*4.6,r*1.4,'FF7A2A',1.2)
        for i in range(14):a=i*2*pi/14+t*.7;L=r*(3.0+1.4*sin(t*19+i*2.2));p=BUB+V(cos(a),sin(a),0)*r*1.6;rod(d,p,BUB+V(cos(a),sin(a),0)*L,r*.55,'FFD85A' if i%2 else 'FF9A35',1.5,r2=r*.05,caps=False)
        if hot>0:                          # the sun, for scale
            c=BUB+V(-.42,.66,-1.1);R0=.50*hot*(1+.05*spring(t-W('sun',7),2.5,4.));d.ball(*c,R0*2,R0*2,R0*1.2,'FFC53A',1.35)
            for i in range(9):a=i*2.4+t*.3;q=.75*hsh(i);d.ball(c[0]+R0*q*cos(a),c[1]+R0*q*sin(a),c[2]+R0*.55*sqrt(1-q*q),R0*.42,R0*.30,R0*.10,'FFE88A',1.3)
            for i in range(16):a=i*pi/8+t*.25;p=c+V(cos(a),sin(a),0)*R0*.96;d.put('cone',*(p+V(cos(a),sin(a),0)*R0*.16),R0*.34,R0*(.40+.12*sin(t*6+i*2)),R0*.20,'FF8F2E',1.3,az=a-pi/2)
        for j in range(3):
            w=v*1.5-j*.18
            if 0<w<1:ringz(d,BUB,.06+.9*w,.6,'FFF3C0',1.0)
    if WAVE-.05<t<UNF+.55:                       # sound rings
        for j in range(5):
            w=((t-WAVE)*.75-j*.2)
            if w>0:w%=1.;ringz(d,BUB,.08+.85*w,.6,'FFE23A',1.0*(1-w)+.2)
    if T0('notclaw')-.02<t<W('notclaw',3)-.05:
        a=ramp(t,T0('notclaw')-.02,T0('notclaw')+.12)*(1-ramp(t,W('notclaw',3)-.2,W('notclaw',3)-.05));q=1+.8*(1-ramp(t,T0('notclaw'),T0('notclaw')+.12));T.put('@no',*(CO+V(.15,.02,.22)),.36*a*q,.36*a*q,.004,'FFFFFF')
    if UNF<=t<UNF+.6:
        v=t-UNF
        for i in range(26):a=i*2.4;r=(.2+1.3*hsh(i))*(1-exp(-v*6));d.ball(*(BUB+V(.3*v+r*cos(a)*.9,r*sin(a)*.8+.5*v*v,.4*(hsh(i+7)-.5))),*(3*[.10*(1-v/.6)*(.4+hsh(i+2))]),'E8FDFF',.7)
    if LAND<=t<LAND+.9:                          # sand puff
        v=t-LAND;c=carlpos(t)
        for i in range(18):a=i*2.4;r=.5+1.1*(1-exp(-v*4))*(.5+.5*hsh(i));d.ball(c[0]+r*cos(a),.10+.35*v*hsh(i+3),c[2]+r*sin(a)*.6,*(3*[.20*(1-v/.9)*(.5+hsh(i+1))]),SAND,0)
# ------------------------------------------------------------------ 1943: the noisy sea
def war(d,T,C,t):
    v=t-T0('war');P=WP
    with d.pose(*P),T.pose(*P),C.pose(*P):
        for i in range(30):a=i*2.4;d.ball(2.6*sqrt(i)*cos(a),12.4+.1*sin(t+i),-9-1.6*sqrt(i)*(1+sin(a)),2.4+sin(t+i),.10,.8,'E8FFFA',.9)     # the surface from below
        # destroyer hull with an open side
        T.ball(-.6,10.6,-1.,15,4.4,3.4,'8E9BB0',METAL);T.ball(-.6,10.1,-1.,14,3.9,3.1,'B5433A',METAL);d.b(-.6,11.6,-1,14.5,1.0,3.3,'8E9BB0',METAL)
        for i in range(4):
            a=t*7+i*pi/2;d.ball(-7.4,9.4+.42*sin(a),-1+.42*cos(a),.12,.75,.30,GOLD_,METAL,ax=-a)
        # sailor in a porthole
        with d.pose(.7,9.75,.62,scale=1.12),T.pose(.7,9.75,.62,scale=1.12):
            d.cyl(0,0,-.22,2.0,.10,2.0,'FFC56A',.75,ax=pi/2);T.put('ring',0,0,.02,2.25,2.25,1.7,GOLD_,METAL)
            for i in range(8):a=i*pi/4;T.ball(1.0*cos(a),1.0*sin(a),.18,.12,.12,.08,'B5762A',METAL)
            k=ramp(t,W('war',8),W('war',8)+.3);sh=.03*sin(t*37)*k
            with T.pose(sh,-.16,.16,az=.10*sin(t*9)*k):
                T.ball(0,-.62,-.05,1.05,.62,.4,'F4F4F0',CLOTH);T.ball(0,-.40,.12,.36,.16,.12,'2B4E9A',CLOTH);T.ball(0,.05,.10,.92,.88,.70,'F2BC94',SKIN);T.ball(0,-.02,.47,.16,.15,.16,'E89A72',SKIN)
                for i,s_ in enumerate((-1,1)):eye(T,s_*.18,.13,.36,.85,(.1*sin(t*5),-.1),.15+.7*k*(sin(t*7)>.2),.3*k,'E5A97E',(.6,-.9*k),s_,-1,'5B2C16')
                T.put('@worry' if k>.3 else '@flat',0,-.22,.40,.36,.22,.08,'FFFFFF',0)
                T.cyl(0,.47,.06,.66,.20,.52,'F7F7F2',CLOTH);T.cyl(0,.42,.06,.74,.07,.60,'E4E8EE',CLOTH)
                for i in range(9):a=i*pi/9;c=(i+1)*pi/9;q=lambda a:(.52*cos(a),.05+.55*sin(a),.12);rod(T,q(a),q(c),.075,'22283A',METAL,caps=False)
                for s_ in(-1,1):T.ball(s_*.50,.02,.14,.24,.40,.36,'22283A',METAL);T.ball(s_*.66,-.02+.05*k,.26,.24,.28,.22,'F2BC94',SKIN);rod(T,(s_*.60,-.62,.0),(s_*.68,-.10,.22),.18,'F4F4F0',CLOTH)
            if k>0:
                for i in range(8):w=(t*3+hsh(i))%1;a=i*2.4;q=(.75+.55*w);p=(q*cos(a)*.9,q*sin(a)*.8,.45);rod(d,p,(p[0]+.12*cos(a+.8),p[1]+.12*sin(a+.8),.45),.05*(1-w),'FFE23A',1.1,caps=False)
        # sonar rings going down
        for j in range(4):
            w=(v*.55+j/4)%1;ringz(d,(0,8.6-5.6*w,-.5),.5+2.9*w,.05*(1-w)+.01,'7CF0C8',.9*(1-w)+.1,ax=pi/2)
        # enemy submarine sneaking behind the reef
        X=4.6-1.5*max(0,v)*.9;
        with d.pose(X,4.6+.06*sin(t),-2.6),T.pose(X,4.6+.06*sin(t),-2.6):
            T.ball(0,0,0,7.6,1.45,1.45,'3A4258',METAL);T.b(-.3,.95,0,1.5,.95,.55,'3A4258',METAL);T.cyl(-.5,1.7,0,.10,.9,.10,'59647E',METAL);T.ball(-.62,2.15,0,.34,.16,.16,'59647E',METAL);T.b(3.4,0,0,.6,1.5,.10,'2B3347',METAL)
            for i in range(5):d.ball(-2.2+i*.85,.18,.66,.26,.26,.12,'FF5A4A',1.6)
            for i in range(3):a=t*8+i*2.09;d.ball(3.85,.36*sin(a),.36*cos(a),.08,.6,.2,GOLD_,METAL,ax=-a)
        # reef full of gunslingers
        for i in range(9):rock(d,-4+i*1.0,.2,-.2-.5*(i%2),2.0,2.0+.7*hsh(i),1.7,[ROCK,'8A7BA8','6C6388'][i%3],i)
        for i,(x,y,z,k,kd,c) in enumerate(((-4.3,1.,-.6,1.2,0,'FF6B8A'),(4.4,.9,-.8,1.2,3,'F45FA8'),(-1.5,1.4,-1.2,.9,2,'FFB03A'),(2.2,1.4,-1.3,1.,0,'3FC9B0'))):coral(d,x,y,z,k,kd,c,i)
        for i in range(8):
            x=-3.3+.95*i;y=1.05+.30*hsh(i)+.25*(i%2);z=.55-.35*(i%2);ph=(t*1.7+hsh(i+11)*1.0)%1.;o=0 if ph>.55 else smooth(ph/.4);w=ph-.55;dr=-1 if i%2 else 1
            penny(C,dict(pos=(x,y,z),yaw=dr*.7,scale=.52,t=t+i,face=dict(mouth='smirk' if i%2 else 'grin',lid=.3,brow=(.1,.4)),hat=i%3==1,claw=(V(.36,.98,.62),rot(-1.2,0,.55)),open=o,bob=.05*max(0,.15-abs(w)) if w>0 else 0))
            if 0<w<.30:
                p=V(x+dr*.52,y+.86,z+.62);u=w/.30;d.ball(*p,*(3*[.16*(1-u)]),'FFF3B0',2.2);ringz(d,p,.10+.55*u,.10*(1-u),'FFE23A',1.0)
                for j in range(6):a=j*pi/3+i;rod(d,p+V(cos(a),sin(a),0)*(.12+.3*u),p+V(cos(a),sin(a),0)*(.20+.42*u),.045*(1-u),'FFFFFF',1.2,caps=False)
        for i in range(26):w=(t*.16+hsh(i))%1;d.ball(-5+10*hsh(i+3),1+9*w,-1.5+4*hsh(i+5),*(3*[.05+.10*hsh(i+8)]),'D8FBFF',.5)
def ending(d,T,t):
    cp=V(.86,0,-.62);k=amp(t);say=t<T1('trust')+.05
    if t<T0('dont')-.05:f=dict(mouth='flat',lid=max(.55,blink(t)),brow=(.2,-.6),gaze=(.1,.0) if t<LOU+.35 else (.55,.45));yaw=.15+.45*ramp(t,LOU+.2,LOU+.6);A={}
    else:
        f=merge(lips(t,'C','flat',.8),lid=max(.55,blink(t)),brow=(.3,-1.),gaze=(.5,.4) if t<T0('trust')-.15 else (.2,.3));yaw=.55-.15*ramp(t,T0('trust')-.2,T0('trust'));A={1:((1.02,1.15+.03*sin(t*7),.75),(-pi/2+.2,0,.9))}
        if t<T0('trust')-.2:A[1]=((1.02,1.15+.10*sin((t-T0('dont'))*8)*(t<T1('dont')),.75),(-pi/2+.2,0,.9))
    if t>POP+.45:f=dict(mouth='smirk',lid=.5,brow=(.4,-.1),gaze=(-.3,.0));A={}
    k_=ramp(t,T0('dont')-.12,T0('dont')+.12)*(1-ramp(t,POP+.35,POP+.62));wv=.10*sin((t-T0('dont'))*8)*(1-ramp(t,T1('dont')-.1,T1('dont')+.1))*k_
    A={1:(tuple(mix((1.05,.86,.52),(1.02,1.15+wv,.75),k_)),(-pi/2-.35+.55*k_,0,.35+.55*k_))};yaw=.15+.45*ramp(t,LOU+.2,LOU+.6)-.15*ramp(t,T0('trust')-.2,T0('trust'))
    crab(T,dict(pos=tuple(cp),yaw=yaw,scale=.70,t=t,face=f,doorman=1,arms=A))
    # lobster
    a=ramp(t,LOU,LOU+.62);x=5.2-2.95*a;hop=abs(sin((t-LOU)*9))*.10*(1-a)*(a>0);sc=ramp(t,POP+.22,POP+.34);go=max(0,t-POP-.62);x+=3.2*go*go*1.6+.5*go
    x+=.70;g=dict(mouth='frown',lid=max(.40,blink(t,2)),brow=(-.1,.7),gaze=(-.6,-.6))
    if t>T0('dont'):g=dict(mouth='smirk',lid=(.55,.35),brow=(.4,.2),gaze=(-.6,-.55))
    if sc>.3:g=dict(mouth='worry',wide=1.,lid=0,brow=(1.,-1.3),gaze=(-.8,-.6),mw=1.2)
    ar={s_:((s_*1.12,.50+.55*sc+.06*sin(t*30)*sc,.24),(-pi/2-s_*.35,0,.35+.3*sc)) for s_ in(-1,1)};lobster(T,dict(pos=(x,hop,-.45),yaw=-.80+.4*sc,scale=1.18,t=t,face=g,arms=ar,run=1. if go>0 or 0<a<1 else 0.))
    # Penny looks out of her cave
    q=ramp(t,POP-.05,POP+.22)
    if q>0:o=ramp(t,POP+.12,POP+.30);penny(T,dict(pos=(-.42,0,-1.75+1.45*q),yaw=.75,scale=PS,t=t,face=dict(mouth='smirk',lid=.4,brow=(.3,.4),gaze=(.45,.35)),head=(-.15,-.12,0),claw=(V(.30,1.02,.66),rot(-1.25,0,.45)),open=o))
# ------------------------------------------------------------------ one camera, no cuts
def cam_keys():
    K_=[]
    def o(t,p,d,yaw,rise,fov=44,bank=0):K_.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    up=V(0,1,0);R=V(1,0,0);F=V(PX,.72,PZ);CF=V(1.30,.70,.25)
    o(0,F+R*.10-up*.04,1.75,14,.0,44,-3);o(.95,F+R*.16-up*.08,1.65,6,.02,44,0);o(1.72,F+R*.42-up*.08,1.55,-4,.08,44,2);o(2.45,CF+up*.04,3.1,-34,-.30,46,-3);o(3.3,V(.55,.75,.2),3.9,8,.10,50,0);o(3.95,V(.60,.78,.2),3.7,12,.05,50,1)
    o(T0('cave')+.40,CF+up*.02,3.0,-36,-.25,46,-2);o(T1('cave'),CF,2.75,-44,-.22,46,1);o(T1('carl'),V(.75,.80,.2),3.4,-4,.0,48,0)
    o(T0('last')+.30,F+R*.05,1.60,32,.02,43,2);o(T1('last'),F+R*.05,1.45,24,.0,43,0);o(T1('penny')+.1,V(.50,.80,.2),3.2,10,.1,48,-1)
    o(T0('orwhat')+.35,CF,2.95,-34,-.2,46,-3);o(T1('orwhat')-.1,CF,2.7,-44,-.18,46,0);o(T0('nope')-.02,F+R*.04,1.55,26,.04,42,2);o(T1('nope')+.12,F+R*.04,1.40,20,.02,42,0)
    o(T0('thumb')+.75,V(.45,1.05,.0),5.6,6,.7,52,-3);o(T1('thumb'),V(.40,1.0,.0),5.2,16,.4,52,0);o(W('claw',3)+.15,F+V(.30,.02,.18),1.30,-10,.12,42,3);o(T1('claw')+.05,F+V(.32,.02,.18),1.15,6,.06,42,0)
    o(T0('charge')+.35,V(3.0,.66,.2),3.8,-32,-.15,50,-4);o(T1('charge')+.10,V(3.2,.64,.2),3.4,-42,-.22,50,-1);o(T0('aims')+.25,V(PX+.45,.60,PZ),1.75,14,.0,45,2);o(T1('aims')-.05,V(PX+.50,.58,PZ),1.60,4,.02,45,0)
    o(SNAP-.03,V(.22,.62,.2),4.4,-4,.06,50,-3);o(FZ+.05,V(.24,.62,.2),4.3,-6,.05,50,-2)
    # bullet time
    o(T0('freeze')+.10,V(.32,.64,.2),4.3,-24,.55,50,4);o(T1('freeze')+.1,V(.36,.62,.2),4.1,12,.45,50,-2);o(W('never',3),V(.72,.55,.3),2.2,8,.10,47,0);o(T1('never')+.1,V(.76,.54,.3),2.0,-6,.08,46,0);o(T0('what')+.35,V(.78,.62,.3),1.75,4,.05,45,1)
    M=SOCK+up*.09
    o(T1('closer')-.05,M,1.25,-8,.42,42,-2);o(W('plug',2)+.05,M+up*.07-R*.03,.82,-14,.24,41,0);o(T1('plug')-.9,M+up*.06,.78,6,.26,41,1);o(T1('plug')-.1,M-up*.02,.72,14,.40,41,0)
    o(SHUT0+.05,M+up*.02,.95,-6,.22,42,-1);o(PUNCH-.05,M+up*.0,.85,4,.14,42,0);o(T1('slam')-.25,M+R*.14-up*.04,1.02,-8,.12,43,1)
    o(T0('jet')+.35,MUZ+R*.12,1.20,-16,.12,44,-2);o(BORN-.1,MUZ+R*.18,1.15,-4,.08,44,0);o(T1('jet')-.1,BUB-up*.05,1.15,6,.06,42,1);o(CRUSH0-.1,BUB-up*.05,1.15,-4,.05,42,0);o(BOOM-.08,BUB-up*.03,.95,4,.03,41,0);o(BOOM+.22,BUB,1.05,-2,.05,44,-1)
    o(W('sun',4),BUB+up*.02,.92,-8,.04,44,0);o(W('sun',8),BUB+up*.17-R*.12,2.0,-4,.02,46,1);o(T1('sun')-.15,BUB+up*.19-R*.12,1.9,4,.0,46,0);o(T0('sound')+.45,BUB+R*.03,2.0,-10,.08,46,-2);o(T0('notclaw')+.15,CO+R*.16+up*.04,1.45,-4,.10,44,0);o(W('notclaw',2)+.05,CO+R*.20+up*.04,1.40,2,.08,44,0);o(W('notclaw',3)+.35,BUB+up*.0,1.25,0,.05,43,1)
    # Carl
    o(UNF-.03,V(1.35,.72,.2),2.7,-4,.05,50,-2);o(LAND,V(2.7,.60,.2),3.6,-10,.15,50,3);o(OUT-.05,V(3.05,.58,.3),3.4,-14,.25,47,0);o(T1('lights')-.05,V(3.05,.60,.3),3.2,-8,.20,46,0)
    # up to 1943
    p=lambda x,y,z:tuple(WP+V(x,y,z))
    K_.append((WAR+.22,V(12.,5.2,9.),V(26,5.,-10),60,-6));K_.append((WAR+.62,V(34.,6.6,1.),WP+V(0,5.4,0),58,-3));K_.append((T0('war')+.95,WP+V(-.6,5.4,12.4),WP+V(0,5.6,0),56,0));K_.append((W('war',6),WP+V(1.0,3.0,7.4),WP+V(.2,2.5,0),52,2))
    K_.append((W('war',8)+.20,WP+V(1.4,9.2,6.2),WP+V(.7,9.55,.6),46,-2));K_.append((W('war',10)-.05,WP+V(.2,9.4,5.4),WP+V(.7,9.55,.6),45,0));K_.append((W('war',12)+.10,WP+V(1.6,4.9,7.2),WP+V(1.2,4.7,-2.4),52,3));K_.append((T1('war')+.05,WP+V(-.2,4.7,6.6),WP+V(.0,4.8,-2.4),52,0))
    # home
    K_.append((HOME+.25,V(28.,6.,6.),V(10,2.4,-3),60,6));K_.append((HOME+.62,V(7.,2.8,8.6),V(1.,1.,-.6),56,3))
    D=V(.84,.60,-.45);o(T0('ohcave')+.62,D+V(-.1,.02,0),3.2,-8,.2,47,0);o(LOU+.22,D+V(.55,.10,0),3.6,0,.15,50,-1);o(T1('lobster')-.15,V(1.75,1.0,-.4),4.9,-10,.0,50,1)
    o(T0('dont')+.05,D+V(.05,.0,0),2.7,16,.04,44,0);o(T1('says2')-.05,D+V(.05,.0,0),2.5,10,.02,44,0);o(T0('trust')+.15,D+V(.03,.0,0),2.35,6,.0,43,-1);o(T1('trust')+.0,D+V(.03,.0,0),2.2,2,.0,43,0)
    o(POP+.35,V(1.30,.85,-.45),6.2,0,.12,50,1);o(POP+.85,V(1.0,.80,-.45),5.4,4,.10,50,0);o(DUR+.05,V(.28,.70,-.5),3.6,8,.08,50,0)
    return K_
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,calm=[(T0('closer')+.3,BOOM+.1,.5),(WAR,WAR+.95,0.),(HOME,HOME+.9,0.),(T0('dont'),DUR+1,.5)])
def camera(t):
    eye,at,fov,bank=CAM.at(t);D=np.linalg.norm(eye-at)
    want=None
    s=shake(t)*min(1,D/2.4);return eye+s,at+s*.8,fov,radians(bank)
def frame(t):
    """returns (dyn batch, toon batch, crowd batch, camera, style)"""
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;s=simtime(t);w=WAR+.10<t<HOME+.35;reef=t<WAR+.45;end=t>HOME+.02
    if not(WAR+.6<t<HOME):life(d,s)
    if reef:penny_act(d,T,t);carl_act(d,T,t);physics(d,T,t)
    if w:war(d,T,C,t)
    if end:ending(d,T,t)
    f=frozen(t);n=unit(eye-at);side=unit(np.cross((0,1,0),n));D=np.linalg.norm(eye-at);q=min(1.,D/2.2);L0=at+n*1.5*q+V(0,.75,0)*q-side*.8*q;m=max(0,1-D/1.4)
    b=exp(-max(0,t-BOOM)*2.2)*(t>=BOOM);gl=(BOOM<=t<UNF)*(.55+.05*sin(t*23))
    st=dict(sun=(-.35,.88,.50),amb=tuple(V(.34,.48,.58)*(1-.18*f)),key=tuple(V(.98,.90,.72)*(1-.22*f)),mist=.030,fog=(.05,.38,.48),rad=1.9 if D<1.5 else 4.6,bank=bank,
        lamps=[(L0,V(.72,.56,.46)),(at+V(1.6,.6,-1.7),V(.25,.60,.80)),((-1.05,1.2,-1.2),(.8,.55,.25)),((1.05,1.2,-1.2),(.8,.55,.25)),(BUB+V(0,0,.25),V(1.3,.80,.30)*(gl+2.0*b)),(at-n*1.6+side*1.4+V(0,1.2,0),V(.50,.35,.50))],
        dof=.75 if D>1.4 else .30,motion=1.-.5*f,freeze=f*.40*(1-.8*ramp(t,REW,REW+.6)),flash=.40*exp(-max(0,t-SNAP)*24)*(t>=SNAP)+.75*exp(-max(0,t-BOOM)*9)*(t>=BOOM)+.35*exp(-max(0,t-UNF)*18)*(t>=UNF),ink=.0021)
    if WAR+.35<t<HOME+.3:g_=ramp(t,WAR+.35,WAR+.75)*(1-ramp(t,HOME+.02,HOME+.3));st.update(rad=11.,mist=.030-.017*g_,dof=.4,lamps=[(L0,V(.72,.56,.46)),(WP+V(0,2.4,3.),V(.9,.55,.45)),(WP+V(.7,9.6,2.6),V(.9,.65,.45)),(WP+V(-3,5,1),V(.3,.6,.8)),(WP+V(4,5,1),V(.4,.5,.8)),st['lamps'][5]])
    elif D>6:st.update(rad=8.,dof=.4)
    return d,T,C,cam,st

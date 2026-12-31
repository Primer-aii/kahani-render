"""The Convincer: performance, belt physics and the single camera path. Everything is keyed to timing.json."""
from world import *
from core import *
from core import _C,_R
# ---- key events
REL=W('count',2)+.10;HIT=T0('freeze')-.13;FZ=HIT+.07;UNF=W('stops',2)+.02
SPLAT=W('melon',2)+.16;OPEN=T0('look')+.12;DEMO0=T0('free')-.15;DEMO1=T1('free')-.02
STOP=W('rolls',2)+.04;ROLLB=W('rolls',3);CLIMB=W('climbs',3)-.05;LIFT=T1('climbs')-1.95;JAM=W('climbs',8)+.12;CLICK=T0('click')+.05
SEE=T0('hill')-.42;FLY2=T0('wedding')-.42;LEAN0=T1('ido')+.10;SNAG=T0('nice')-.36;KISS=T1('nice')+.42
def frozen(t):return ramp(t,FZ,FZ+.12)*(1-ramp(t,UNF-.10,UNF+.01))
def simtime(t):
    if t<FZ:return t
    if t<UNF:return FZ+.02*(t-FZ)
    return FZ+.02*(UNF-FZ)+(t-UNF)
def sledx(t):
    if t<REL:return X0+.004*sin(t*3)*(t>T0('turn'))
    if t<HIT:u=(t-REL)/(HIT-REL);return X0*(1-(.25*u+.75*u*u))
    s=simtime(t)-HIT;return -.07*sin(min(1,s*7)*pi)*exp(-s*3) if s<.5 else 0.
def shake(t):
    a=0.
    for c,k,d in((SPLAT,.06,9.),(HIT,.075,7.),(UNF,.05,9.),(CLICK,.010,12.),(JAM+.4,.004,14.),(STOP,.012,10.),(SNAG,.03,10.)):
        if t>=c:a+=k*exp(-d*(t-c))
    return a*V(sin(t*71+1),sin(t*83),.0)
# ---- belt: how much webbing is out, and the wheel angle that goes with it
def pull(t):            # Dale's demonstration tugs, 0..1
    a=T0('broken')+.02;return float(key(t,[(0,0),(a,0),(a+.30,1.),(a+.62,.25),(a+.95,1.),(T1('says')-.2,.9),(T0('slides')+.02,.25),(W('slides',1)+.30,1.15),(T1('slides')+.05,1.25),(T0('bet')+.15,.0),(1e4,0)]))
def lunge(t):           # torso swing in radians
    if t<REL:return 0.
    if t<HIT:return -.20*ramp(t,REL,REL+.15)
    if t<FZ:return -.20+.42*ramp(t,HIT,FZ)
    if t<UNF:return .22+.04*ramp(t,FZ,UNF)
    v=t-UNF;return .26+.50*(1-exp(-v*16))-.10*(1-spring(v-.14,2.4,4.))*(v>.14)-.16*ramp(v,1.4,2.0)
def feed(t):
    if FZ<=t<UNF:            # inside the frozen second: the explanation runs on its own clock
        f=.42*pull(0)
        r=1.05*ramp(t,DEMO0,DEMO1)*1. ;f+=r+.30*ramp(t,W('sudden',1),STOP)
        g=ramp(t,ROLLB,JAM+.35);f+=.16*g;return f
    if t>=UNF:return feed(UNF-.01)
    return .42*pull(t)+.30*max(0,lunge(t)+.2)*(t>HIT)
_A0=-feed(CLICK-.02)/ROLL;_AL=wheel_locked(_A0-.02)
def wang(t):
    a=-feed(t)/ROLL
    if t<JAM:return a+0.
    if t<CLICK:return mix(a,_AL+TOOTH*.85,ramp(t,JAM,CLICK-.08)) if True else a
    return _AL+.05*spring(t-CLICK,9,14)
def ballx(t):
    if t<FZ:return .010*sin(t*9)*sin(t*2.3)*(1 if t<REL else .3)
    if t>=UNF:return LMAX
    w=.007*sin((t-DEMO0)*13)*ramp(t,DEMO0,DEMO0+.2)*(1-ramp(t,DEMO1,STOP))
    r=.052*ramp(t,ROLLB,ROLLB+.55)-.020*bump(t,ROLLB+.85,.22)+.022*ramp(t,CLIMB-.35,CLIMB+.25)+(LMAX-.074)*ramp(t,JAM-.1,JAM+.42)
    return w+r+(.004*spring(t-CLICK,9,12) if t>CLICK else 0)
def door(t):
    if t<OPEN:return 0.
    if t<UNF:return 2.55*ramp(t,OPEN,OPEN+.55)
    return 2.55
# ---- people
def dale(d,T,t):
    s=simtime(t);x=sledx(t);y=slY(x);bend=lunge(t);hd=(0,0,0);br=.2*sin(s*2.2);twist=0.;lean=0.;slack=0.;jump=0.
    feet={-1:(-.17,.20,.44),1:(.17,.20,.44)};H={-1:((-.30,.12,.34),'mitt',(0,.3,0)),1:((.30,.12,.34),'mitt',(0,.3,0))};f=dict(mouth='smirk',lid=max(.3,blink(t)),brow=(.35,.4),gaze=(-.5,.1))
    cam=-.95       # head turn that faces the camera (it sits to his right)
    if t<T0('broken')-.06:
        a=ramp(t,.0,.35);tap=T0('hook')+W('hook',9)*0+W('hook',5);b_=bump(t,tap+.05,.35)
        f=dict(mouth='grin' if t<1.0 else 'smirk',lid=(.3,.3) if blink(t)<.5 else 1.,brow=(.5+.3*b_,.3),gaze=(-.35,.05));hd=(cam*.85,-.06,.10*sin(t*2.6));H[1]=((.40,.62+.03*sin(t*5),.30),'thumb',(-.7,0,-.2)) if t<1.4 else H[1]
    elif t<T1('slides')+.12:
        p=pull(t);f=merge(lips(t,'D','flat',1.15),lid=max(.12,blink(t)),brow=(.2+.3*amp(t),.8),gaze=(-.5,.0 if t<T0('says') else -.3));hd=(cam*(.9+.08*sin(t*9)),-.02-.05*amp(t),.10*sin(t*6));slack=.36*p;bend=-.05;twist=-.18*p
    elif t<T0('deal')-.12:
        u=t-T0('bet');a=ramp(u,.0,.25);k=amp(t);w=ramp(t,W('bet',5)-.1,W('bet',5)+.15);f=merge(lips(t,'D','grin',1.2),lid=max(.18,blink(t)),brow=(.6+.2*k,.2),gaze=(.45-.5*w,.10));hd=(.30-.62*w+.05*sin(t*7),-.10-.06*k,.10*sin(t*5));twist=.10;bend=-.08+.06*k
        H[-1]=(mix((-.30,.12,.34),(-.10,.42+.02*sin(t*14),.36),a),'thumb',(1.2,.2,-1.2),(-1,-.5,0));H[1]=(mix((.30,.12,.34),(.48,.66+.06*sin(t*11),.26),a),'point' if w<.5 else 'mitt',(0,0,-.3))
    elif t<T0('ride'):f=dict(mouth='smirk',lid=(.35,.35),brow=(.5,.2),gaze=(.7,.1));hd=(1.0,-.08,.08)
    elif t<T0('melon')-.1:
        a=ramp(t,T0('five')+1.0,T0('five')+1.45)*(1-ramp(t,T1('five')+.05,T1('five')+.35));f=dict(mouth='O' if a>.3 else 'smirk',mh=1+.5*a,lid=max(.3+.65*a,blink(t)),brow=(.3+.7*a,.2),gaze=(0,.2));hd=(cam*.6,-.28*a,.12*a);bend=-.14*a
        H[-1]=(mix((-.30,.12,.34),(-.10,.86,.44),a),'mitt',(1.,0,-.6))
    elif t<REL:
        g=T0('turn');v=t-g;c=sum(exp(-((t-W('count',i))/.14)**2) for i in range(3));f=dict(mouth='worry' if v>.15 else 'flat',mw=1.05+.1*c,wide=.5+.5*c,lid=0 if blink(t)<.5 else 1,brow=(1.,-1.1),gaze=(.1 if v<.7 else .55*sin(t*9),-.10));hd=(cam*.62+.04*sin(t*31),.02-.05*c,.03*sin(t*37));bend=-.10-.04*c
        H={-1:((-.27,.20,.40),'mitt',(0,.6,0)),1:((.27,.20,.40),'mitt',(0,.6,0))}
        if v<.45:hd=(cam*.62,.04-.16*bump(v,.22,.1),0)
    elif t<HIT:
        u=t-REL;f=dict(mouth='yell',mh=1.15+.1*sin(t*50),mw=1.05,wide=1.,lid=0,brow=(1.2,-1.),gaze=(0,0));hd=(cam*.55+.05*sin(t*43),-.20,.06*sin(t*37));H={-1:((-.54,.86+.05*sin(t*30),-.10),'mitt',(0,0,.4)),1:((.44,.98+.05*sin(t*33),.10),'mitt',(0,0,-.4))};jump=.03
    elif t<UNF:
        f=dict(mouth='yell',mh=1.2,mw=1.1,wide=1.,lid=0,brow=(1.2,-1.3),gaze=(.1,0));hd=(cam*.50,.02,.06);H={-1:((-.42,.62,.46),'mitt',(0,.5,.3)),1:((.42,.70,.44),'mitt',(0,.5,-.3))};jump=.05;feet={-1:(-.17,.34,.56),1:(.17,.40,.55)}
    else:
        v=t-UNF;w=v>.85;f=dict(mouth='worry' if v<1.7 else 'smile',mw=1.1,wide=1.*(1-ramp(v,1.5,1.9)),lid=(1. if .18<v<.55 else 0.) if not(w and blink(t)>.5) else 1.,happy=-1,brow=(1.1,-1.2),gaze=(.55*ramp(v,.75,.95)*(1-ramp(v,1.5,1.8)),-.1));q=exp(-v*3)
        hd=(cam*(.42+.45*ramp(v,1.45,1.85)),-.36+.34*q+.0,.10*sin(v*17)*q);sw=sin(v*15)*q;H={-1:((-.44,.44+.2*sw,.52),'mitt',(0,.5,.3)),1:((.44,.44-.2*sw,.50),'mitt',(0,.5,-.3))};feet={-1:(-.17,.30-.1*ramp(v,.3,.8),.52),1:(.17,.34-.14*ramp(v,.3,.8),.52)}
        if v>1.7:H[-1]=((-.46,.62,.42),'thumb',(-.6,0,.1))
    st={};side=-1
    with T.pose(x,y,0):
        P,_=chest(side,slack)
        if slack>.10:q=P[7]+V(-.02,.0,.05);H[-1]=((q[0],q[1],q[2]),'mitt',(0,.5,-.4),(-1,-.5,0))
        p=dict(pos=(0,-.02,0),yaw=pi/2,face=f,head=hd,bend=bend,lean=lean,breath=br,hands=H,feet=feet,knee=(0,1,.4),twist=twist,jump=jump,over=belt(d,side,slack,feed(t),st));person(T,'D',p)
    base=V(x,y,0);dr=base+DR;R0=base+REEL;top=st['top'];ex=R0+V(-ROLL,.42,-.06)
    ribbon_w(d,spline([top,mix(top,dr,.5)+V(0,.05-.03*(t>UNF),0),dr],5),V(0,1,.25),feed(t));ribbon_w(d,[dr+V(0,-.03,0),mix(dr,ex,.5),ex,R0+V(-ROLL,.17,-.065)],V(-.55,0,1.),-feed(t))
    if W('stops',3)-.05<t<T1('stops')+.35:
        a=ramp(t,W('stops',3)-.05,W('stops',3)+.12);h=p['_head'];n0=h[0]+.47;n1=WALL-.13;yy=h[1]+.02;zz=h[2]+.34;mid=(n0+n1)/2;L=(n1-n0)*.5*a
        for q in(-1,1):rod(d,(mid,yy,zz),(mid+q*L*.62,yy,zz),.026,'FFE23A',1.2);d.put('cone',mid+q*L*.80,yy,zz,.085*a,L*.42,.085*a,'FFE23A',1.2,az=-q*pi/2)
    lp=st['lap'][0];ribbon_w(d,[lp,base+V(-.10,.30,.40)],V(0,.3,1),0)
    with d.pose(x,y,0):sled(d,t,-(x-X0)/.10)
    with d.pose(*R0),T.pose(*R0):
        hot=ramp(t,T0('ball')+.15,T0('ball')+.4)*(1-ramp(t,T1('ball'),T0('smooth')))+ramp(t,ROLLB,ROLLB+.2)*(1-ramp(t,CLIMB,CLIMB+.3))+ramp(t,W('just',4),W('just',5))*(1-ramp(t,UNF-.2,UNF))
        lh=ramp(t,W('climbs',4),W('climbs',6))*(1-ramp(t,JAM,CLICK));wh=ramp(t,W('climbs',10),T1('climbs'))*(1-ramp(t,CLICK+.3,CLICK+.8))
        reel(d,T,wang(t),ballx(t),door(t),hot,wh,lh);mech_fx(d,T,t)
def mech_fx(d,T,t):
    """small extras beside the open reel"""
    if CLICK<=t<CLICK+.34:
        v=(t-CLICK)/.34
        for i in range(9):a=i*2*pi/9+.3;c=V(.055,.0,.05);q=V(cos(a),sin(a),.15);d.ball(*(c+q*(.05+.14*v)),.014*(1-v)+.003,.014*(1-v)+.003,.010,'FFE9A0',1.8)
    if DEMO0<t<DEMO1+.25 or W('rolls',1)-.1<t<STOP:     # speed streaks: the sled is moving
        k=ramp(t,DEMO0,DEMO0+.2) if t<STOP-1 else 1.
        for i in range(9):
            u=(t*2.3+hsh(i))%1;y=-.34+.86*hsh(i+20);d.b(.62-1.5*u,y,-.24,.24*k,.010,.010,CREAM,1.2)
    def pop(b,a,z,x,y,f):
        if a<=t<z+.45:
            k=ramp(t,a,a+.14)*(1+.30*spring(t-a-.1,3.2,8.))*.84 if t<z else .84;v=max(0,t-z)
            with d.pose(x+.8*v*np.sign(x),y+.5*v-4*v*v,.18,az=.06*sin(t*7)-v*5*np.sign(x),scale=k),T.pose(x+.8*v*np.sign(x),y+.5*v-4*v*v,.18,az=.06*sin(t*7)-v*5*np.sign(x),scale=k):f()
            if t>=a+.22:
                q=1+.9*(1-ramp(t,a+.22,a+.32))
                with T.pose(x+.8*v*np.sign(x),y+.5*v-4*v*v,.18,az=.06*sin(t*7)-v*5*np.sign(x),scale=q):T.put('@no',0,0,.075,.14,.14,.004,'FFFFFF')
    def bat():T.cyl(0,-.01,0,.13,.20,.13,NAVY,METAL);T.cyl(0,.075,0,.134,.06,.134,GOLD,METAL);T.cyl(0,.118,0,.05,.03,.05,'D4DCE8',METAL)
    def comp():T.b(0,.02,0,.22,.17,.07,CREAM,0);T.put('@screen',0,.025,.040,.17,.125,.002,'FFFFFF');T.b(0,-.085,.0,.10,.04,.05,'D4C6A8',0);T.b(0,-.11,.03,.22,.025,.10,CREAM,0)
    z=W('just',4)-.02;pop(d,T0('just')+.10,z,-.118,.235,bat);pop(d,W('just',2)+.12,z,.118,.235,comp)
RP=V(-4.72,1.02,-1.72)
def rosie(d,T,t):
    s=simtime(t);k=ramp(t,REL-.16,REL-.02);lv=leverpost(d,k);yaw=.0;hd=(0,0,0);bend=0.;twist=0.;jump=0.;br=.2*sin(s*2.1)
    H={-1:((-.27,.10,.20),'mitt',(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),'mitt',(0,0,.5),(1,-.1,-.2))};f=dict(mouth='smile',lid=max(.32,blink(t,1)),brow=(.3,.2),gaze=(.2,.1))
    if t<T0('broken'):hd=(.2,.05,.05*sin(t*2))
    elif t<T0('bet'):f=dict(mouth='flat',lid=max(.45,blink(t,1)),brow=(.5,.1),gaze=(.3,-.1));hd=(.18,.04,.12)
    elif t<T0('deal')-.10:
        c=ramp(t,W('bet',5),W('bet',5)+.3);f=dict(mouth='smirk',lid=(.35-.2*c,.35),brow=(.4+.5*c,0),gaze=(.35,.0));hd=(.16,.0,-.10*c)
    elif t<T0('ride')+.2:
        u=t-T0('deal');f=merge(lips(t,'R','smirk',1.1),lid=(.10,.98) if .33<u<.85 else (.25,.25),brow=(.6,.2),gaze=(.1,.05));hd=(.42,-.02+.10*bump(u,.12,.1),-.10);yaw=.28;a=ramp(u,-.05,.2);H[-1]=(mix((-.27,.10,.20),(-.50,.44,.30),a),'thumb',(.3,0,.1),(-1,-.5,0));bend=.06*a
    elif t<T0('turn'):f=dict(mouth='smile',lid=max(.2,blink(t,1)),brow=(.5,.1),gaze=(.2,.1));H[-1]=((-.46,.98+.06*sin(t*9),.12),'mitt',(0,0,.3+.3*sin(t*9)))
    elif t<REL+1.5 or t<FZ:
        n=sum(t>W('count',i)-.03 for i in range(3));f=dict(mouth=['grin','E','O','A'][n] if n<3 or t<REL+.2 else 'grin',lid=.15,brow=(.6,.3),gaze=(.4,-.2));hd=(.42,.04,0);yaw=.35
        g=ramp(t,T0('turn'),T0('turn')+.3)
    else:f=dict(mouth='grin' if t<UNF+.8 else 'laugh',lid=.35 if t<UNF+.8 else 1.,brow=(.6,.1),gaze=(.6,-.2));hd=(.55,.08,.0);yaw=.35
    reachL=ramp(t,T0('turn')-.05,T0('turn')+.25)
    if reachL>0:     # her left hand (screen right) rests on the lever, then throws it
        c,s_=cos(yaw),sin(yaw);v=lv-RP;loc=V(c*v[0]-s_*v[2],v[1]-.52,s_*v[0]+c*v[2]);n=np.linalg.norm(loc-V(.185,.56,0));loc=V(.185,.56,0)+(loc-V(.185,.56,0))*min(1,.56/n);H[1]=(mix(H[1][0],loc,reachL),'mitt',(0,.5,0),(1,-.4,0));twist=.15*k;bend=.10*k
    person(T,'R',dict(pos=tuple(RP),yaw=yaw,face=f,head=hd,bend=bend,twist=twist,jump=jump,breath=br,hands=H))
def mort(d,T,t):
    """the neighbour on the hill, tugging a belt that will not come"""
    u=t-SEE;tug=abs(sin(u*6.5))**3
    with d.pose(HX,3.4,HZ,az=-HT),T.pose(HX,3.4,HZ,az=-HT):
        car(d,T,t);st={};q=(-.30-.06*tug,.62+.05*tug,.30+.16*tug)
        f=dict(mouth='worry' if tug<.6 else 'E',lid=.75 if tug>.6 else .15,brow=(-.1,1.) if tug>.4 else (.6,-.3),gaze=(-.6,-.1))
        if t>T0('thinks')+.45:f=dict(mouth='O',mw=.8,lid=.05,wide=.4,brow=(1.,-.5),gaze=(-.75,-.55));q=(-.30,.62,.30)
        def prop(b):
            st['h']=b.world(q[0],q[1],q[2]+.05);n=b.r@V(-.4,.2,1);ribbon_w(d,[b.world(q[0]+.02,q[1]-.10,q[2]+.05),b.world(q[0]-.03,q[1]+.10,q[2]+.05)],n,0)
        person(T,'M',dict(pos=(-.10,.26,0),yaw=pi/2,face=f,head=(-1.05,-.10,.12+.05*sin(u*6)),bend=.10*tug,hands={-1:(q,'mitt',(0,.4,-.5),(-1,-.4,0)),1:((.26,.36,.42),'mitt',(0,.5,0))},feet={-1:(-.14,.20,.40),1:(.14,.20,.40)},knee=(0,1,.4),prop=prop))
        pst=T.world(-.62,1.50,.60);lo=T.world(-.62,.75,.62);ribbon_w(d,[st['h'],mix(st['h'],pst,.5)-V(0,.03*(1-tug),0),pst],T.r@V(.2,1,.4),0);ribbon_w(d,[pst,lo],T.r@V(0,0,1),0)
        # porthole on the rear door: the same ball, rolled downhill
        a=ramp(t,T0('thinks')-.30,T0('thinks')+.02)*(1+.10*spring(t-T0('thinks'),2.8,6.))
        if a>.02:
            with d.pose(-.98,.86,.95,scale=1.3*a),T.pose(-.98,.86,.95,scale=1.3*a):
                d.cyl(0,.03,-.17,.74,.04,.74,'252A4C',METAL,ax=pi/2);T.put('ring',0,.03,-.10,.80,.80,.70,GOLD,METAL)
                reel(d,T,_AL,LMAX+.002*sin(t*30),9.,.6*(t>W('thinks',1)),0.,0.,back=False)
def wedding(d,T,t):
    s=t;O=V(WX,.15,WZ)
    k=ramp(t,LEAN0,SNAG)*1.;b_=.62*k
    if t>SNAG:v=t-SNAG;b_=.62+.05*spring(v,5.,7.)-.10*ramp(v,.5,.9)
    kiss=ramp(t,KISS,KISS+.30)
    # groom
    f=merge(lips(t,'D','flat',.9),lid=max(.3,blink(t)),brow=(.5,-1.0),gaze=(-.55,-.15));hd=(-.62,.05,.05)
    if t>T1('ido')+.03:f=dict(mouth='O',mw=.55,mh=.55,lid=1.,happy=-1,brow=(.7,-.2),gaze=(0,0));hd=(-.30,-.38*k,0)
    if t>SNAG:f=dict(mouth='worry',wide=.7,lid=0 if blink(t)<.5 else 1,brow=(1.,-1.1),gaze=(-.55,-.3));hd=(-.45,-.34,.10*spring(t-SNAG,5,6))
    if kiss>.6:f=dict(mouth='grin',lid=1.,happy=1,brow=(.8,-.4));hd=(-.45,-.30,.12*sin(t*8))
    st={};gp=(-.86,0,.0);side=-1
    H={-1:((-.28,.16,.26),'mitt',(0,.2,-.3)),1:((.20,.30,.34+.1*k),'mitt',(0,.4,0))}
    if t>SNAG:H={-1:((-.42,.46,.40),'mitt',(0,.4,.3)),1:((.36,.44,.42),'mitt',(0,.4,-.3))}
    fd=.62*k
    with T.pose(*O):
        person(T,'D',dict(pos=gp,yaw=pi/2-.25,suit=True,face=f,head=hd,bend=b_,breath=.2*sin(s*2),hands=H,over=belt(d,side,0.,fd,st)))
    # belt runs back to a post with the same reel
    with d.pose(*O),T.pose(*O):
        X,Z=-1.92,.30;d.cyl(X,.95,Z,.10,1.9,.10,STEEL,METAL);d.cyl(X,.03,Z,.5,.06,.5,NAVY,METAL);T.put('ring',X+.07,1.62,Z+.02,.24,.17,.4,'D4DCE8',METAL,yaw=.5)
        with d.pose(X,.80,Z+.24,scale=.92),T.pose(X,.80,Z+.24,scale=.92):reel(d,T,-fd/ROLL if t<SNAG else _AL,LMAX*ramp(t,SNAG-.05,SNAG),0.)
        dr=T.world(X+.07,1.62,Z+.02);ex=T.world(X-ROLL,1.15,Z+.18)
    sg=.10*(1-k);ribbon_w(d,spline([st['top'],mix(st['top'],dr,.5)-V(0,sg,0),dr],6),V(0,1,.2),fd);ribbon_w(d,[dr,ex,ex-V(0,.3,0)],V(-.3,0,1),-fd)
    # bride
    f=dict(mouth='smile',lid=max(.3,blink(t,1)),brow=(.4,-.1),gaze=(.45,.1),veil=1);hd=(.62,.0,-.05);bend=0.
    if LEAN0+.1<t:f=dict(mouth='flat',lid=max(.35,blink(t,1)),brow=(.5,.1),gaze=(.55,.0),veil=1);hd=(.45,.0,.0)
    if SNAG+.08<t<T0('nice')-.03:f=dict(mouth='flat',lid=.48,brow=(.1,.1),gaze=(.40,-.55),veil=1);hd=(.50,.12,0)
    if t>=T0('nice')-.03:f=merge(lips(t,'R','smirk',.9),lid=(.40,.40),brow=(.7,0),gaze=(-.35,.0),veil=1);hd=(.95,.0,-.10)
    if t>KISS-.12:f=dict(mouth='O' if kiss<.95 else 'smile',mw=.6 if kiss<.95 else 1,mh=.6,lid=1.,brow=(.5,0),veil=1);bend=.40*kiss-.18*ramp(t,KISS+.55,KISS+.85);hd=(.30,-.24*kiss,0)
    with T.pose(*O):
        def bq(b):
            for i in range(9):a=i*2.4;q=.10*sqrt(i/9);b.ball(q*cos(a),.36+q*sin(a)*.7,.44+.03*(i%2),.12,.12,.11,['FF9CB8','FFF3E0','F0647A'][i%3],CLOTH)
            b.cone(0,.24,.42,.12,.2,.12,'4E8A4A',CLOTH,ax=pi)
        person(T,'R',dict(pos=(.80,0,.0),yaw=-pi/2+.25,suit=True,face=f,head=hd,bend=bend,breath=.2*sin(s*2+1),hands={-1:((-.10,.26,.36),'mitt',(0,.3,0)),1:((.10,.26,.36),'mitt',(0,.3,0))},prop=bq))
        # officiant
        person(T,'M',dict(pos=(0,.12,-1.15),yaw=0,scale=.95,face=dict(mouth='smile' if t<SNAG else 'O',lid=max(.2,blink(t,2)),brow=(.4,0),gaze=(-.4 if t<SNAG else -.5,-.2)),head=(-.15,.12,.04*sin(t*2)),hands={-1:((-.12,.34,.34),'mitt',(0,.4,0)),1:((.12,.34,.34),'mitt',(0,.4,0))},prop=lambda b:(b.b(-.10,.42,.40,.20,.26,.03,'7A1F3B',CLOTH,yaw=.25,ax=-.5),b.b(.10,.42,.40,.20,.26,.03,'7A1F3B',CLOTH,yaw=-.25,ax=-.5))))
    # petals, then hearts after the kiss
    for i in range(46):
        w=(t*.24+hsh(i))%1;d.ball(WX-2.2+4.4*hsh(i+9)+.2*sin(t*2+i),3.7-3.5*w,WZ-.6+2.*hsh(i+4),.06,.018,.045,['FF9CB8','FFF3E0','FFD27A'][i%3],CLOTH,yaw=t*3+i,ax=t*2+i)
    if kiss>.9:
        for i in range(7):
            v=t-KISS-.27-.06*i
            if v>0:
                p=O+V(-.05+.6*(hsh(i+3)-.5)+.08*sin(v*6+i),1.62+.95*v,.50+.1*(i%2));q=.13*ramp(v,0,.15)*(.7+.6*hsh(i))
                with T.pose(*p,az=.2*sin(v*5+i)):
                    for s_ in(-1,1):T.ball(s_*q*.42,0,0,q*1.05,q*1.05,q*.6,RED,CLOTH);T.put('cone',0,-q*.62,0,q*1.62,q*1.25,q*.55,RED,CLOTH,ax=pi)
def melon_fly(d,T,t):
    a=SPLAT-.50
    if a<=t<SPLAT:
        u=(t-a)/.50;x=-6.5+(WALL-.35+6.5)*u;melon(T,x,1.86+.35*sin(pi*u),0,az=-u*.5+.1*sin(u*20),k=1.15)
        for i in range(6):d.b(x-.7-.5*hsh(i),1.75+.35*(hsh(i+4)-.5)+.35*sin(pi*u),.3*(hsh(i+8)-.5),.55,.014,.014,CREAM,1.2)
    splat(T if t<SPLAT+3.6 else d,t-SPLAT)
# ------------------------------------------------------------------ one camera, no cuts
def cam_keys():
    K=[]
    def o(t,p,d,yaw,rise,fov=44,bank=0):K.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    up=V(0,1,0);R=V(1,0,0);S=lambda x:V(x,slY(x),0);top=S(X0);bot=S(0.);DF=top+V(.02,1.62,0);RE=top+REEL;RB=bot+REEL;B=RB+V(0,-.112,0)
    RF=RP+V(0,1.62,0)
    # hook: his face, down to the marble in its window, back to him
    o(0,DF,2.35,20,-.05,44,-3);o(.95,DF-up*.05,2.10,12,-.02,44,0);o(1.72,RE+V(0,-.06,0),1.25,-10,.10,42,3);o(3.35,RE+V(0,-.10,0),.72,10,.04,40,-1);o(4.05,top+V(.05,1.18,.1),2.35,16,-.02,45,-2)
    o(5.1,top+V(.08,1.22,.1),2.65,10,.02,45,0);o(T1('says'),DF-up*.10,2.30,22,.0,43,1);o(T1('slides'),top+V(.10,1.16,.1),2.55,8,.05,46,-1)
    o(T0('bet')+.42,DF-up*.14+V(.05,0,0),2.6,56,.06,45,2);o(T1('bet')-.2,DF-up*.10,2.35,46,.0,44,0)
    o(T0('deal')+.02,RF+V(.02,-.08,0),2.35,46,.08,45,-3);o(T1('rosie')-.02,RF-up*.06,2.15,38,.05,44,0);o(T1('rosie')+.22,RF+V(.3,.1,.2),3.2,34,.15,48,-2)
    # the ride, wide
    o(T0('ride')+.75,V(-2.75,3.25,-1.),11.4,8,.6,58,-4);o(T1('ride')-.1,V(-2.7,3.2,-1.),10.6,20,.3,58,0)
    o(T0('five')+.35,V(.95,3.35,-2.9),3.4,-14,-.15,46,4);o(W('five',3)+.12,V(.92,3.30,-2.9),3.1,-4,.0,46,1);o(W('five',4)+.42,DF-up*.05,2.5,26,.02,44,-2);o(T1('five')+.12,DF-up*.05,2.4,20,.02,44,-1)
    # the melon replay at the wall
    wl=V(WALL-.35,1.86,0);o(T0('melon')+.30,wl-R*.7,4.2,-26,.30,56,3);o(SPLAT-.08,wl-R*.35,3.7,-34,.20,54,1);o(SPLAT+.25,wl,3.3,-42,.15,52,-1);o(T1('nobelt')-.15,wl-up*.05,2.75,-52,.05,50,0)
    # countdown
    o(T0('turn')+.40,DF-up*.10+R*.1,2.9,38,.05,46,-3);o(W('count',0)+.05,V(-3.6,2.62,-.8),4.3,20,-.05,50,0);o(W('count',1)+.05,V(-3.7,2.66,-.7),3.7,10,-.10,49,1);o(W('count',2)-.02,V(-3.9,2.66,-.5),3.4,2,-.10,49,0)
    # tracking the sled exactly
    for u in np.linspace(REL,HIT,9):
        x=sledx(u);q=(u-REL)/(HIT-REL);o(u,S(x)+V(.02+.48*q,1.35,0),3.7+.1*q,6-24*q,.05+.1*q,50+4*q,-3+4*q)
    o(FZ+.10,bot+V(.55,1.36,0),3.4,-24,.12,52,2)
    # bullet time, then down into the reel
    o(T1('freeze'),bot+V(.55,1.36,0),2.9,-2,.40,50,-3);o(T0('look')+.42,RB+V(.05,.08,0),2.0,-8,.10,46,0);o(T1('look'),RB+V(0,-.04,0),1.40,-4,.05,44,0)
    o(T0('ball')+.35,B+V(0,.02,0),.62,-14,.10,42,-2);o(T1('ball'),B+V(0,.02,0),.56,14,.08,41,1);o(T0('smooth')+.4,RB+V(0,-.05,0),1.18,8,.06,44,0)
    o(T0('free')+.8,RB+V(-.02,-.04,0),1.12,-12,.10,44,-2);o(T1('free'),RB+V(-.02,-.02,0),1.18,-20,.12,44,0);o(T0('sudden')+.4,RB+V(0,-.06,0),1.12,2,.05,44,2);o(STOP+.05,RB+V(.03,-.08,0),.95,8,.05,44,0)
    o(W('rolls',5),B+V(.03,.03,0),.60,12,.07,42,0);o(CLIMB,B+V(.05,.04,0),.55,-8,.07,41,-1);o(W('climbs',6)+.1,RB+V(.03,-.04,0),.64,-16,.06,42,0);o(JAM+.35,RB+V(.05,.0,0),.58,8,.03,42,1);o(T1('climbs')+.1,RB+V(.03,-.03,0),.80,12,.06,43,0)
    o(CLICK+.05,RB+V(.05,.02,0),.62,2,.03,42,-1);o(W('click',2)+.15,RB+V(-.02,.0,0),1.20,-10,.10,45,0);o(T0('just')+.4,RB+V(-.0,.06,0),1.50,-3,.06,45,0);o(T1('just')-1.0,RB+V(0,.06,0),1.45,5,.06,45,0);o(W('just',5)+.05,B+V(.06,.02,0),.62,4,.05,42,0)
    # time restarts: the catch, and the gap
    o(UNF-.16,bot+V(.40,1.25,0),3.3,-16,.12,50,-2);o(UNF+.30,bot+V(.75,1.32,0),2.9,-20,.06,49,2);o(W('stops',3)+.12,bot+V(1.04,1.38,0),1.95,-12,.05,45,0);o(T1('stops')+.05,bot+V(.95,1.38,0),2.15,-26,.04,45,-1)
    # over the wall to the hill
    C=V(HX-.1,4.2,HZ);K.append((SEE+.20,V(8.,6.6,8.),V(30,6.0,-6),58,-6));K.append((SEE+.62,V(29.,5.6,1.6),V(HX-.8,4.6,HZ),56,-3));o(T0('hill')+1.05,C+V(0,.55,0),5.4,14,.45,52,0);o(T1('hill')-.3,C+V(.10,.95,.2),4.0,24,.05,47,1)
    P_=V(HX,3.4,HZ)+rot(0,0,-HT)@V(-.98,.90,.95);o(T0('thinks')+.25,P_+V(.40,.12,0),3.2,10,.10,46,-1);o(T1('thinks')-.45,P_+V(.12,-.10,0),2.2,-4,.05,45,0);o(T1('thinks')+.12,P_+V(.35,.30,0),2.7,6,.1,47,1)
    # home by way of a wedding
    M=V(WX,1.62,WZ);K.append((FLY2+.22,V(30.,6.6,9.),V(19,4.8,6),58,6));K.append((FLY2+.62,V(18.2,4.0,18.6),V(WX+.2,1.9,WZ),54,3));o(T0('wedding')+.72,M+V(0,.10,0),5.6,10,.15,50,0)
    o(T0('ido')-.03,M+V(-.72,.10,0),2.75,16,.0,45,-1);o(T1('ido')+.05,M+V(-.58,.06,0),2.6,10,.0,45,0);o(SNAG-.04,M+V(-.15,-.08,0),3.1,0,.05,47,1);o(T0('nice')+.05,M+V(.30,.02,0),3.1,-8,.04,46,-1);o(T1('nice')+.12,M+V(.24,.0,0),3.15,-2,.03,46,0)
    o(KISS+.35,M+V(.0,-.06,0),3.3,6,.08,48,1);o(DUR+.05,M+V(-.05,.10,0),4.3,12,.12,49,0)
    return K
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,lock=[(REL,HIT+.05)],calm=[(T0('deal')-.1,T1('rosie')+.3,.3),(1.5,3.6,.45),(T0('ball')-.2,T0('just')+2.6,.55),(SEE,SEE+.9,0.),(FLY2,FLY2+.9,0.),(T0('ido')-.1,DUR+1,.45)])
def camera(t):
    eye,at,fov,bank=CAM.at(t);s=shake(t)*min(1,np.linalg.norm(eye-at)/2.4);return eye+s,at+s*.8,fov,radians(bank)
def crowd(b,t,eye,mood,arms,look,wed):
    for c in CROWD:
        i,x,z,y=c;w=i>=200
        if w!=wed or hypot(x-eye[0],z-eye[2])<.8:continue
        extra(b,i,x,z,y,t,mood,arms,look)
def frame(t):
    """returns (dyn batch, toon batch, crowd batch, camera, style)"""
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;s=simtime(t);hill=SEE+.15<t<FLY2+.45;wed=t>FLY2;ride=t<SEE+.75
    if ride:
        dale(d,T,t);rosie(d,T,t);n=sum(t>=W('count',i)-.03 for i in range(3));lights(d,n if t<UNF else 0);melon_fly(d,T,t)
        cheer=ramp(t,T1('stops')-.3,T1('stops'));g=(SPLAT<t<SPLAT+1.) or HIT<t<UNF+.6;crowd(C,s,eye,1. if g or cheer>.5 else 0.,max(cheer,.7*(.0 if t<REL else 1)*(t<HIT)),.05,False)
    if UNF-.3<t<FLY2+.45:hill_static(d);mort(d,T,t)       # already there before the camera turns to it
    if wed:wedding(d,T,t);crowd(C,s,eye,1. if t>SNAG else 0.,ramp(t,KISS+.2,KISS+.5),.05,True)
    wheel(d,s)
    f=frozen(t);n=unit(eye-at);side=unit(np.cross((0,1,0),n));D=np.linalg.norm(eye-at);q=min(1.,D/2.2);L0=at+n*1.5*q+V(0,.75,0)*q-side*.8*q
    st=dict(sun=(-.45,.80,.60),amb=tuple(V(.44,.43,.62)*(1-.10*f)),key=(.92,.72,.55),mist=.010,fog=(.44,.28,.50),rad=5.2,bank=bank,
        lamps=[(L0,V(.80,.68,.56)*(1-.05*f)),((-2.4,4.6,-1.8),(1.0,.55,.25)),(at+V(1.6,.6,-1.7),V(.55,.35,.95)),((-6.,3.,-5.),(1.0,.5,.25)),((3.,3.2,-5.5),(.9,.45,.35)),(at-n*1.6+side*1.4+V(0,1.2,0),V(.75,.35,.30))],
        dof=.80 if D>1.4 else .35,motion=1.-.5*f,freeze=f*.55*(1-.75*ramp(t,OPEN,OPEN+.6)),flash=.30*exp(-max(0,t-HIT)*22)*(t>=HIT)+.10*exp(-max(0,t-CLICK)*16)*(t>=CLICK)+.12*exp(-max(0,t-SPLAT)*24)*(t>=SPLAT),ink=.0021)
    if D<1.5:st['rad']=2.2
    if hill:st.update(rad=9.,dof=.5,lamps=st['lamps'][:1]+[((HX-4.7,7.,HZ-1),(1.1,.65,.3)),st['lamps'][2],((HX+4,4.6,HZ-1),(1.1,.65,.3)),((HX,6,HZ+4),(.5,.45,.5)),st['lamps'][5]])
    if t>FLY2+.35:st.update(lamps=st['lamps'][:1]+[((WX-1.4,3.2,WZ+.4),(.75,.45,.28)),st['lamps'][2],((WX+1.4,3.2,WZ+.4),(.75,.45,.28)),((WX,4.4,WZ-2.5),(.8,.45,.3)),st['lamps'][5]])
    elif D>6:st.update(rad=10.,dof=.4)
    return d,T,C,cam,st
CLEARED=clear_crowd(camera,CROWD)

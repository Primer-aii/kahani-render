"""All Safe: performance, physics cues and the single camera path. Everything is keyed to timing.json."""
from world import *
from core import *
from scipy.spatial.transform import Rotation,Slerp
# ---- key events
CHOP=T1('cut')+.52;FZ=CHOP+.10;REW0=T1('wagon')+.02;REW1=T0('tight')+.20;RECUT=T0('gone')+.18
SNAPS=W('kicks',2);KICK=W('kicks',5);TEETH=W('kicks',10);CLANG=T1('kicks')+.24
SNAP2=W('snap',2)+.05;FALL=W('goes',4)-.02;CR0=5.45;CRASH=FALL+sqrt(2*(CR0-.0)/9.8)
DROP=P0-(68.97*PITCH-2.90)
def frozen(t):return ramp(t,FZ,FZ+.18)*(1-ramp(t,CLANG-.12,CLANG+.02))
def simtime(t):       # clock for idle motion; almost stops during the bullet-time section
    if t<FZ:return t
    if t<CLANG:return FZ+.02*(t-FZ)
    return FZ+.02*(CLANG-FZ)+(t-CLANG)
def is_cut(t):return CHOP<=t<(REW0+REW1)/2 or t>=RECUT
def bow(t):           # 1 = spring held up by the rope
    if t<RECUT:return 1.
    k=ramp(t,SNAPS-.05,SNAPS+.62);return 1-k*1.0+.10*spring(t-SNAPS-.55,2.2,3.) if t>SNAPS+.55 else 1-k
def kick(t):return lim(ramp(t,KICK,KICK+.45)*.55+ramp(t,TEETH-.45,TEETH+.18)*.45)
def deck(t):
    if t<CHOP:return P0+.012*sin(t*1.9)
    if t<REW1:return P0+.012*sin(CHOP*1.9)*(1-ramp(t,CHOP,CHOP+.2))-.02*(ramp(t,CHOP,CHOP+.25)-ramp(t,REW0,REW1))
    if t<RECUT:return P0
    if t<CLANG-.10:return P0-.06*ramp(t,RECUT+.3,CLANG-.1)
    if t<CLANG:return P0-.06-(DROP-.06)*((t-CLANG+.10)/.10)**2
    if t<44.6 or True:return P0-DROP-.035*spring(t-CLANG,5.,7.)*(t>CLANG)
def shake(t):
    a=0.
    for c,k,d in((CLANG,.085,6.),(CRASH,.075,6.),(CHOP,.05,14.),(T0('cut')+.05,.022,5.),(SNAP2,.03,9.)):
        if t>=c:a+=k*exp(-d*(t-c))
    return a*V(sin(t*71+1),sin(t*83),.0)
_up=lambda Y,Z:np.stack([np.cross(unit(Y),unit(np.asarray(Z)-unit(Y)*np.dot(unit(Y),Z))),unit(Y),unit(np.asarray(Z)-unit(Y)*np.dot(unit(Y),Z))],1)
AX=Slerp([0,1,2,3],Rotation.from_matrix([_up((-.50,.84,.20),(.75,.35,.35)),_up((.62,.70,-.42),(-.55,.62,.35)),_up((.0,.10,1),(-1,-.12,0)),_up((-.55,-.10,.86),(-.86,-.2,-.5))]))
GP=(-.80,12.11,-.98);GY=atan2(.80,.98)
def gus(b,t):
    s=simtime(t)
    # 0 rest on shoulder, 1 wound up, 2 blade at rope, 3 follow through
    q=float(key(t,[(0,0.),(AT(1.5),.0),(AT(1.9),.14),(AT(2.2),.0),(T0('cut')+.15,.0),(CHOP-.22,1.),(CHOP-.06,1.05)]))
    if t>CHOP-.06:q=1.05+.95*lim((t-CHOP+.06)/.06)
    if t>CHOP:q=2+.24*(1-exp(-(t-CHOP)*22)) if t<FZ else 2.21
    if REW0<t<REW1+.05:q=2.21-.95*ramp(t,REW0,REW1)
    if REW1+.05<=t<RECUT-.08:q=1.26
    if RECUT-.08<=t<CLANG:q=1.26+.98*ramp(t,RECUT-.08,RECUT+.05)
    if t>=CLANG:q=2.24-2.24*ramp(t,CLANG+.3,CLANG+1.1)
    R=AX([min(q,3)]).as_matrix()[0];hp=key(q,[(0,(-.26,.56,.36)),(1,(.27,.80,.06)),(2,(.0,.86,.40)),(3,(-.16,.66,.40))])
    if t<AT(4):f=dict(mouth='gap',lid=blink(t,1),brow=(.8,-.2),gaze=(.5,-.5) if AT(1.5)<t else (.6,-.8),wide=.2)
    elif t<CHOP-.35:f=dict(mouth='gasp',wide=.8,brow=(1.,-1.),gaze=(.7,-.7))
    elif t<CLANG:f=dict(mouth='grin',lid=.62 if t<FZ else .35,brow=(-.4,1.2),gaze=(.6,-.1))
    elif t<T0('safe'):f=dict(mouth='worry',wide=.8,brow=(1.2,-1.2),gaze=(.7,-.9))
    else:f=dict(mouth='laugh',lid=1.,brow=(.8,0))
    h1=hp+R@V(0,.02,0);h2=hp+R@V(0,.27,0);p=dict(pos=GP,yaw=GY,face=f,head=(.0+.1*sin(s*1.7),.12,-.06+.04*sin(s*2)),bend=.05+.22*ramp(q,1,2),twist=.38*(ramp(q,0,1)-1.6*ramp(q,1,2.4)),crouch=.3*bump(q,1.6,.5),
        hands={1:(h1,'mitt',(0,.4,0)),-1:(h2,'mitt',(0,.4,0))},feet={-1:(-.20,0,.12),1:(.2,0,-.08)},prop=lambda bb:axe(bb,hp,R))
    if t>=T0('safe'):p['jump']=.10*abs(sin((t-T0('safe'))*6))
    person(b,'G',p)
def otis(b,t):
    P=deck(t);s=simtime(t);y=.0;hd=(0,0,0);bend=0.;lean=0.;br=.2*sin(s*2.2);jump=0.;crouch=0.;twist=0.
    H={-1:((-.40,.20+.02*sin(s*2),.06),'mitt',(0,0,0)),1:((.40,.20+.02*sin(s*2+1),.06),'mitt',(0,0,0))}   # hands on hips
    H={-1:((-.27,.10,.20),'mitt',(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),'mitt',(0,0,.5),(1,-.1,-.2))}
    if t<AT(4.02):       # hook
        a=ramp(t,AT(.72),AT(1.05))*(1-ramp(t,AT(3.0),AT(3.4)));f=dict(mouth='smirk',lid=max(.28-.2*a,blink(t)),brow=(.25+.5*a,.5-.5*a),gaze=(.25*(1-a)-.1*a,.1+.85*a));hd=(-.05,-.30*a,.07*sin(t*2.4));y=.05
        H[1]=(mix((.27,.10,.20),(.33,1.02,.16),a),'point' if a>.4 else 'mitt',(.1,0,-.1),(1,-.3,.1))
    elif t<T0('pancake'):
        a=ramp(t,AT(4.1),AT(4.4))*(1-ramp(t,AT(4.9),AT(5.1)));w=ramp(t,AT(5.05),AT(5.2));f=dict(mouth='grin' if t>AT(5.05) else 'smile',lid=max(.35*w,blink(t)),brow=(.5+.5*sin(t*16)*w,.2),gaze=(-.2*a,-.9*a));hd=(-.1,.30*a,.10*w)
    elif t<T0('year')+.2:
        a=ramp(t,AT(10.45),AT(10.75));f=merge(lips(t,'O','smirk'),lid=max(.30,blink(t)) if not(AT(11.15)<t<AT(11.6)) else (.95,.1),brow=(.35,.5),gaze=(-.6,-.7),happy=1);hd=(-.38*a,.20*a,.10*a);bend=.16*a;lean=0.
        H[-1]=(mix((-.27,.10,.20),(-.30,.52,.46),a),'thumb',(.3,-.1,0),(-1,-.5,0))
    elif t<AT(18.3):
        f=dict(mouth='smile',lid=max(.2,blink(t)),brow=(.2,.2),gaze=(.5,-.4));hd=(.3,.1,0)
        if t>SNAP2:f=dict(mouth='worry',wide=.8,brow=(1,-1),gaze=(.8,-.8));hd=(.55,.2,0)
    elif t<T0('cut'):    # breath
        a=ramp(t,W('breath',4)-.1,T0('cut')-.12);g=ramp(t,AT(18.3),AT(18.9));br=2.3*a;f=dict(mouth='flat' if a<.12 else 'O',mw=.75,mh=.7+.25*a,lid=max(.9*a*(a<.85),blink(t)),brow=(.2+.8*a,-.3),gaze=(0,.4*g),wide=.4*a);hd=(0,-.22*a,0);bend=-.12*a
        H={-1:(mix((-.27,.10,.20),(-.44,.42,.02),a),'mitt',(0,0,.4)),1:(mix((.27,.10,.20),(.44,.42,.02),a),'mitt',(0,0,-.4))}
    elif t<CHOP:
        a=ramp(t,T0('cut')-.12,T0('cut')+.06);l=lips(t,'O','grin',1.7);f=merge(l,lid=.10,brow=(-.2+.3*a,1.),gaze=(0,.7));br=2.3*(1-a);hd=(.02*sin(t*60)*amp(t),-.36*a,0);bend=.10*a;b_=ramp(t,CHOP-.25,CHOP);f['lid']=.1+.0*b_
        H={-1:(mix((-.44,.42,.02),(-.44,.92,.18),a),'mitt',(0,0,.3)),1:(mix((.44,.42,.02),(.36,1.05,.16),a),'point',(0,0,-.1))}
    elif t<CLANG-.1:     # frozen terror
        f=dict(mouth='worry',mw=1.25,mh=1.3,wide=1.,lid=0,brow=(1.2,-1.3),gaze=(0,.8));hd=(.05,-.30,.06);jump=.07;crouch=.5
        H={-1:((-.50,.86,.20),'mitt',(0,0,.5)),1:((.50,.80,.22),'mitt',(0,0,-.5))}
    elif t<T0('stops')-.05:
        u=t-CLANG;k=exp(-max(0,u)*2.6);w=sin(u*19)*k;f=dict(mouth='worry',mw=1.2,wide=1.,lid=0 if u<.8 else 1.,brow=(1.2,-1.3),gaze=(.3*w,-.6));f['happy']=-1
        hd=(.25*w,.22*k,.18*w);lean=.20*w;crouch=1.6*exp(-max(0,u-.02)*3)+.35;jump=.12*bump(u,.16,.08)
        H={-1:((-.52,.62+.36*sin(u*22)*k,.18),'mitt',(0,0,.5)),1:((.52,.62-.36*sin(u*22)*k,.18),'mitt',(0,0,-.5))}
    elif t<T0('safe')-.08:
        a=ramp(t,T0('stops'),T0('stops')+.3);c=ramp(t,T1('stops'),T1('stops')+.2);f=dict(mouth='flat' if c<.5 else 'smile',lid=(1-.9*a,1.-.9*c),brow=(.8,-.8+.9*c),gaze=(.7*sin(t*6)*(1-c),-.5),happy=-1);hd=(.12*sin(t*6),.12,.0);crouch=.35*(1-c)
        H={-1:((-.40,.50,.26),'mitt',(0,0,.2)),1:((.40,.50,.26),'mitt',(0,0,-.2))}
    elif t<AT(44.4):
        a=ramp(t,T0('safe')-.08,T0('safe')+.3);f=merge(lips(t,'O','laugh' if t>T1('safe') else 'smile'),lid=max(.1,blink(t)) if t<T1('safe') else 1.,brow=(.7,-.1),gaze=(-.2*sin(t*2),-.35));u=t-T0('safe');hd=(-.22*sin(u*2.6),.08,.06*sin(u*3));twist=-.14*sin(u*2.6)
        H={-1:(mix((-.40,.50,.26),(-.56,.62+.05*sin(t*5),.24),a),'mitt',(0,-.3,.9)),1:(mix((.40,.50,.26),(.56,.62+.05*sin(t*5+1),.24),a),'mitt',(0,-.3,-.9))}
        if t>T1('safe'):jump=.10*abs(sin((t-T1('safe'))*7))
    else:return None
    p=dict(pos=(0,P,.34),yaw=y,face=f,head=hd,bend=bend,lean=lean,breath=br,hands=H,jump=jump,crouch=crouch,twist=twist)
    person(b,'O',p);return p
def shaker(b,x,y,z,az=0.):
    with b.pose(x,y,z,az=az):b.cyl(0,0,0,.12,.17,.12,'DDEBF2',METAL);b.ball(0,.09,0,.125,.10,.125,'C9D0DA',METAL);b.cyl(0,-.02,0,.125,.05,.125,'2E6FA8')
BF=pi+.86          # Barnaby's heading in the last scene
def barnaby(b,t):
    late=t>AT(44.);s=simtime(t);yaw=.38;hd=(.05,-.10,0);bend=0.;lean=0.;prop=None;hat=True;jump=0.;br=.2*sin(s*2);lift=0.
    H={-1:((-.27,.12,.20),'mitt',(0,0,-.5),(-1,-.1,-.2)),1:((.27,.12,.20),'mitt',(0,0,.5),(1,-.1,-.2))}
    if t<AT(5.6):f=dict(mouth='smirk',lid=(.4,.25),gaze=(.4,.9),brow=(.2,.4));hd=(.3,-.3,0)
    elif t<T0('yells')-.02:
        a=ramp(t,AT(5.75),AT(6.15));k=amp(t);f=merge(lips(t,'B','grin',1.25),lid=.12,brow=(.1+.2*k,.9),gaze=(.45,.7));hd=(.16+.04*sin(t*9),-.20-.10*k,.08*sin(t*7));bend=-.05+.10*k
        H[1]=(mix((.27,.12,.20),(.46,.92+.07*sin(t*13),.30),a),'point',(0,.15,-.45));H[-1]=((-.36,.62,.34),'mitt',(0,0,.3));lean=.05*sin(t*7)
    elif t<T0('eat')-.05:
        u=t-T0('yells');f=dict(mouth='laugh' if u<.75 else 'smirk',lid=1. if u<.75 else (.42,.3),brow=(.3,.2),gaze=(.4,.5));hd=(-.05,-.12+.05*sin(t*24)*(u<.75),.06);bend=.04*sin(t*24)*(u<.75)
        a=ramp(u,.55,1.0);H[1]=(mix((.40,.35,.30),(.36,1.12,.20),a),'mitt',(0,0,.1),(1,-.2,0))
    elif t<AT(11.3):
        k=amp(t);u=t-T0('eat');tap=W('eat',6);a=1-ramp(t,T1('eat')+.05,T1('eat')+.4);f=merge(lips(t,'B','smirk',1.1),lid=(.30,.2),brow=(.25+.2*k,.55),gaze=(.45,.55) if u<.7 else (.15,.15));hd=(-.04+.12*sin(u*4),-.10-.05*k,.10*sin(u*3.4));lift=.10*bump(t,tap+.05,.12)*1.3
        H[1]=((.37,1.13+lift*.9,.18),'mitt',(0,0,.1),(1,-.2,0)) if a>.05 else H[1];H[-1]=((-.30,.42+.05*sin(t*8),.40),'mitt',(0,.2,.2))
    elif t<CHOP:
        f=dict(mouth='smirk',lid=.3,gaze=(.4,.9),brow=(.2,.4));hd=(.3,-.3,0)
        if t>SNAP2:f=dict(mouth='gasp',wide=1.,brow=(1,-.6),gaze=(.9,.3));hd=(.6,-.1,0)
    elif t<AT(44):f=dict(mouth='gasp',wide=1.,brow=(1.2,-.8),gaze=(.4,.9));hd=(.3,-.32,0)
    else:             # eating the hat
        yaw=BF;hat=False;u=t-T0('hat');ch=sin(t*11.5)
        say=T0('salt')-AT(.05)<t<T1('salt')+.08
        f=dict(mouth='chewL' if ch>0 else 'chewR',lid=.42+.1*abs(ch),brow=(-.1+.25*ch*.5,-.7),gaze=(.0,-.05),squash=.05*abs(ch));hd=(.02,.05+.035*ch,.05*sin(t*5.7));bend=.02
        bite=bump(t,T0('hat')+.52,.13)
        if say:f=merge(lips(t,'B','flat'),lid=.45,brow=(.0,-.5),gaze=(0,.02));hd=(0,.0,-.03)
        if t>T1('salt')+.08:
            v=t-T1('salt');f=dict(mouth='flat' if v<.35 else ('chewL' if ch>0 else 'chewR'),lid=(.5,.35),brow=(.1,-.4),gaze=(-.75*ramp(v,.2,.45)*(1-ramp(v,1.1,1.3)),-.45*ramp(v,.2,.45)*(1-ramp(v,1.1,1.3))));hd=(-.20*ramp(v,.2,.45)*(1-ramp(v,1.1,1.35)),.10*ramp(v,.2,.45)*(1-ramp(v,1.1,1.35)),0)
            if v>1.2:f['lid']=.5
        lift_=ramp(t,T0('hat')+.30,T0('hat')+.5)*(1-ramp(t,T0('hat')+.62,T0('hat')+.8))
        fh=mix((.36,.34,.46),(.05,.55,.48),lift_)+V(0,.015*ch,0);hh=V(-.46,.30+.01*ch,.42);H={-1:(hh,'mitt',(0,.4,.2),(-1,-.3,-.2)),1:(fh,'mitt',(0,.2,-.1))}
        def prop(bb):
            with bb.pose(-.40,.33+.01*ch,.52,yaw=-.10,ax=.22,az=-.10):bb.put('bitten',0,0,0,.92,.92,.92,'6A2B70',CLOTH);bb.cyl(0,.088,0,.547,.078,.547,'F2B233',CLOTH)
            u=V(fh[0]-.01,fh[1],fh[2]+.04);rod(bb,u-V(0,.10,0),u+V(-.03,.36,.05),.030,'DCE3EC',METAL)
            for j in(-1,0,1):rod(bb,u+V(-.03+j*.04,.36,.05),u+V(-.035+j*.04,.50,.06),.022,'DCE3EC',METAL)
            rod(bb,u+V(-.075,.36,.05),u+V(.015,.36,.05),.032,'DCE3EC',METAL)
            if t<T0('hat')+.52 or t>T1('salt')+1.2:bb.ball(*(u+V(-.035,.50,.075)),.15,.12,.08,'6A2B70',CLOTH);bb.b(*(u+V(-.035,.47,.10)),.13,.04,.05,'F2B233',CLOTH)
    p=dict(pos=(BX,BY,BZ),yaw=yaw,face=f,head=hd,bend=bend,lean=lean,hands=H,hat=hat,jump=jump,breath=br,prop=prop);f['hatlift']=lift
    person(b,'B',p);return p
def salt_otis(b,t):
    """Otis leans in with the shaker: the final gag"""
    v=t-T1('salt')-.10
    if v<0:return
    a=ramp(v,0,.32);c,s=cos(BF),sin(BF);loc=lambda x,y,z:V(BX+c*x+s*z,BY+y,BZ-s*x+c*z)
    X=-1.04-.75*(1-a);p0=loc(X,0,-.02);sh=sin(v*24)*(.45<v<1.45);q=(.44,.93+.035*sh,.42)
    f=dict(mouth='grin',lid=(.95,.12) if 1.15<v<1.5 else .25,brow=(.6,.2),gaze=(.55,-.1),happy=1)
    def prop(bb):shaker(bb,q[0]+.10,q[1]+.05,q[2]+.06,-2.25+.25*sh)
    person(b,'O',dict(pos=(p0[0],.42,p0[2]),yaw=BF+.12,face=f,head=(.22,.04,-.10),lean=-.06*a,hands={1:(q,'mitt',(0,.2,-1.1)),-1:((-.3,.12,.2),'mitt',(0,0,0))},prop=prop))
    crate(b,p0[0],0,p0[2],.8,.42,.7,BF)
    for i in range(34):       # salt
        w=(v*1.6+hsh(i))%1
        if .5<v<1.65:b.ball(*loc(X+.62+.13*(hsh(i+9)-.5)+.05*w,1.36-.50*w*w,.46+.12*(hsh(i+4)-.5)),.020,.020,.020,'FFFFFF',.9)
def freight(b,t):
    """the ordinary hoist beside the show: strands part, then gravity wins"""
    c=cos(-.45);X,Z=6.1,-1.6;cy=CR0+.02*sin(t*2)
    if SNAP2<t<FALL:cy-=.16*(1-exp(-(t-SNAP2)*9)*cos((t-SNAP2)*22))
    if t>=FALL:cy=CR0-.16-4.9*(t-FALL)**2
    hit=cy<=.0
    if not hit:
        tilt=.10*sin(t*1.6)+(.14*ramp(t,SNAP2,SNAP2+.15))+(1.0*(t-FALL)**2 if t>FALL else 0)
        with b.pose(X,cy,Z,yaw=-.45,az=tilt):
            b.b(0,-.08,0,1.75,.12,1.35,'7A4A2A',WOOD);crate(b,-.33,0,.05,.95,.82,.95,mark=True);crate(b,.50,0,-.05,.66,.60,.75,.1);crate(b,-.22,.82,0,.62,.5,.6,.25,col='C98A4A');barrel(b,.50,.60,0,.72)
            apex=b.world(0,1.95,0)
            for s in(-1,1):
                if t<FALL+.0:rod(b,(s*.80,0,0),(0,1.95,0),.05,'D9B374')
                else:rod(b,(s*.80,0,0),(s*.5,1.3+.2*sin(t*9),.1),.05,'D9B374')
        top=cy+1.95
        if t<SNAP2:rope(b,apex,(X,11.4,Z),.085)
        elif t<FALL:
            rope(b,apex,(X,8.35,Z),.085);rope(b,(X,8.75,Z),(X,11.4,Z),.085);rod(b,(X,8.3,Z),(X+.03*sin(t*50),8.8,Z),.028,'F0DDB0');rod(b,(X,8.3,Z),(X-.05,8.8,Z+.02),.02,'F0DDB0');fray(b,(X,8.35,Z),.6,.7);fray(b,(X,8.75,Z),-.6,.7)
        else:
            u=t-FALL;rope(b,(X+.5*sin(u*7)*u,8.9+min(1.4,u*3),Z),(X,11.4,Z),.085,wob=.12*exp(-u));fray(b,(X+.5*sin(u*7)*u,8.9+min(1.4,u*3),Z),-.6,.9)
            rope(b,(X,top-.2,Z),(X+.25*sin(t*13),top+1.3,Z),.085,wob=.18,t=t)
    else:
        u=t-CRASH;rope(b,(X+.3*sin(u*5)*exp(-u),10.2,Z),(X,11.4,Z),.085)
        for i in range(44):       # planks
            a=hsh(i)*2*pi;v=1.8+4.4*hsh(i+50);vy=2.2+4.6*hsh(i+90);h=.15;tf=(vy+sqrt(vy*vy+2*9.8*.5))/9.8;q=min(u,tf);y=max(.05+.05*hsh(i+7),.5+vy*q-4.9*q*q);r=v*q*.62;sp=(hsh(i+3)-.5)*16*q
            b.b(X+sin(a)*r,y,Z+cos(a)*r,.50+.65*hsh(i+11),.06,.17,['B9783E','8E5A30','D29A58'][i%3],WOOD,yaw=a+sp,ax=sp*.7*(u<tf),az=sp*.5*(u<tf))
        for i in range(24):       # oranges
            a=hsh(i+200)*2*pi;v=1.+2.6*hsh(i+250);q=u;y=.11+abs((2.6+1.5*hsh(i))*q*exp(-q*.9)*cos(q*5.5+i))*(exp(-q*1.2));r=.3+v*(1-exp(-q*1.5));b.ball(X+sin(a)*r,y,Z+cos(a)*r,.21,.21,.21,'F28A1E')
        if u<1.3:
            for i in range(150):   # dust
                a=i*2.4;r=.5+1.5*(1-exp(-u*4))*(.5+.8*hsh(i));k=(.04+.06*hsh(i+5))*(1-exp(-u*14))*max(0,1-u/1.3);b.ball(X+sin(a)*r,.15+1.5*hsh(i+8)*(1-exp(-u*2.5)),Z+cos(a)*r,k,k*.85,k,'EBCBA4',.45)
def rig(d,T,t):
    """platform, spring, hooks, rope and debris"""
    P=deck(t);platform(d,P)
    f=frozen(t);hot=0.
    if t>T0('wagon') and t<CLANG:hot=bump(t,T0('wagon')+.9,.55)+.55*ramp(t,T0('tight'),T0('tight')+.2)*(1-ramp(t,RECUT,RECUT+.4))*(.7+.3*sin(t*9))+bump(t,SNAPS+.25,.3)
    hh=(bump(t,W('bent',6)+.25,.5)+bump(t,W('bent',9),.35)+.8*ramp(t,KICK-.1,KICK+.2))*(t<CLANG+.4)
    top=mechanism(T,P,bow(t),kick(t),lim(hot),lim(hh),d)
    CY=13.30
    if not is_cut(t):
        rope(d,(0,top,0),(0,BEAM-.25,0))
        if T0('tight')<t<RECUT:
            for i in range(3):
                u=((t-T0('tight'))*.9+i/3)%1;k=sin(pi*u);arrow(d,(.24,12.80+.9*u,.12),(0,1,0),.28,k=k*.75+.01);arrow(d,(-.24,12.80+.9*u,.12),(0,1,0),.28,k=k*.75+.01)
    else:
        first=t<REW1;u=(t-CHOP) if first else (t-RECUT);u=max(0,u);sl=.09*(1-exp(-u*16))
        if first and t>REW0:sl*=1-ramp(t,REW0,REW1)
        if first:
            rope(d,(0,CY+.03+sl,0),(0,BEAM-.25,0),wob=.05*(sl>0));fray(d,(0,CY+.03+sl,0),-.75,.75);rope(d,(0,top,0),(0,CY-.03-sl*.6,0));fray(d,(0,CY-.03-sl*.6,0),.75,.75)
        else:
            up=.09+1.3*ramp(t,RECUT,RECUT+1.6)+2.*ramp(t,CLANG,CLANG+.5);rope(d,(.10*sin(u*3),min(BEAM-1,CY+up),0),(0,BEAM-.25,0),wob=.10*exp(-u*.5),t=t*.5);fray(d,(.10*sin(u*3),min(BEAM-1,CY+up),0),-.75,.9)
            fall=ramp(t,SNAPS-.35,SNAPS+.5);L=CY-.09-(P0+HEAD+1.1);a=fall*2.2;q=V(0,top,0);seg=11     # severed tail flops over the spring
            for i in range(seg):
                th=a*min(1.25,(i+1)/6);n=q+V(sin(th)*.45,cos(th),sin(th)*.75)*(L/seg*1.15)
                if n[1]<P+HEAD+.30 and n[2]<.3:n[1]=P+HEAD+.30
                rod(d,q,n,.075,'D9B374',0,caps=False);d.ball(*n,.075,.075,.075,'C39A5C');q=n
            fray(d,q,.2 if fall<.5 else -.7,.8)
        uu=(min(t,FZ)-CHOP)+.03*max(0,t-FZ) if first else .10+.12*max(0,t-RECUT)
        if first and t>REW0:uu*=1-ramp(t,REW0,REW1)
        if not first and t>CLANG:uu+=2.5*(t-CLANG)
        if uu<1.5:
            for i in range(34):          # fibres and splinters hanging in the air
                a=hsh(i+300)*2*pi;v=2.+4.2*hsh(i+340);w=V(cos(a)*v,(hsh(i+380)-.35)*4.5,sin(a)*v)*uu*.85;p=V(0,CY,0)+w-V(0,4.9*uu*uu,0);rod(d,p,p+unit(V(hsh(i)-.5,hsh(i+1)-.5,hsh(i+2)-.5))*(.05+.08*hsh(i+4)),.018,'F3DDAE',.25,caps=False)
    if t>KICK-.05 and t<CLANG:           # outward arrows
        for s in(-1,1):
            u=((t-KICK)*1.3)%1;arrow(d,(s*(.42+.22*u),P+HEAD+.36,.16),(s,0,0),.30,'FF5A2A',k=sin(pi*u)*.7+.01)
    u=t-CLANG
    if 0<=u<.75:                         # sparks off both racks
        for s in(-1,1):
            for i in range(26):
                a=hsh(i+400+30*s)*2*pi;v=1.6+3.8*hsh(i+440);q=V(s*1.36-s*abs(cos(a))*v*u*.8,P0+HEAD-.10+sin(a)*v*u+1.*u-4.9*u*u,.12+hsh(i+480)*v*u*.7);k=.020*(1-u/.75)*min(1,u*14);dv=unit(q-V(s*1.36,P0+HEAD-.1,.1));rod(d,q,q+dv*.07*(1-u/.75)*min(1,u*14),k+.002,'FFB02E',1.5,caps=False)
    # Otis' cargo hops when the hooks bite
    hop=.16*abs(sin(max(0,u)*9))*exp(-max(0,u)*4.) if u>0 else .06*f*(t>CHOP)*(1-ramp(t,REW0,REW1) if t<RECUT else ramp(t,RECUT,RECUT+1.5))
    crate(d,.76,P+hop,-.52,.74,.62,.62,.12,az=.10*hop,mark=True);barrel(d,-.76,P+hop*.7,-.50,.86);crate(d,.74,P+.62+hop*1.5,-.55,.46,.36,.42,-.25,az=-.3*hop,col='CF965A')
def city(b,t):
    if AT(43.)<t<AT(49.2):
        cab(b,t,2.2+5.2*ramp(t,AT(43.7),AT(47.3)))
    g0=T0('cities')-.15
    if t>g0-.05 and t<AT(50):
        def g(i):
            u=t-g0-.75*hsh(i+600);return 0. if u<0 else (1-exp(-u*5.2)*cos(u*8.5))
        skyline(b,g)
# ------------------------------------------------------------- camera
OF=V(0,P0+1.60,.36);BF_=V(BX,BY+1.68,BZ);GF=V(-.62,13.74,-.80);SP=P0+HEAD+.22
def cam_keys():
    K=[]
    def o(t,p,d,yaw,rise,fov=44,bank=0):K.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    def e(t,eye,at,fov=50,bank=0):K.append((t,V(*eye),V(*at),fov,bank))
    up=V(0,1,0);R=V(1,0,0)
    # hook: Otis, up the arm to Gus, down the rope, reveal the drop
    o(AT(0),OF+R*.05,2.05,-16,-.22,44,-4);o(AT(.85),OF+up*.02,2.75,-3,-.12,44,0);o(AT(1.38),GF+R*-.02+up*.10,3.3,16,.0,47,4);o(AT(2.05),GF+R*.06+up*.08,2.95,21,-.05,46,1)
    o(AT(2.55),(0,13.1,0),1.75,8,-.05,44,-2);o(AT(2.95),(0,12.75,0),1.85,0,.1,46,-2);o(AT(3.55),(0,P0+1.55,.2),4.1,-14,.55,50,0);o(AT(3.98),(0,P0+1.45,.2),4.25,-20,.65,50,0)
    e(AT(4.42),(.75,P0+3.35,2.35),(-.12,P0-1.0,.95),62,5);e(AT(4.92),(.55,P0+3.25,2.35),(-.12,P0-1.2,.95),62,3);o(AT(5.32),OF,2.45,12,.0,43,0);o(AT(5.68),OF,2.2,8,-.03,42,-1)
    # dive to Barnaby
    o(AT(6.16),BF_-up*.12,2.75,16,-.30,45,-5);o(AT(6.75),BF_-up*.10,2.45,20,-.38,44,-1);o(AT(7.42),BF_-up*.08,2.55,26,-.30,44,1);o(AT(8.0),BF_-up*.02,2.95,37,-.1,44,2);o(AT(8.75),BF_-up*.0,2.9,30,.0,44,0)
    o(AT(9.6),BF_-up*.04,2.55,18,-.10,43,-1);o(AT(10.52),BF_+up*.0,2.35,12,-.12,43,-2)
    o(AT(10.98),OF+V(-.10,-.10,.1),2.55,-16,.42,45,4);o(AT(11.62),OF+V(-.10,-.10,.1),2.3,-10,.36,44,1)
    # the hall, then the ordinary hoist
    o(AT(12.35),(0,P0-.4,0),9.4,30,1.4,60,-5);o(AT(13.05),(.6,P0-.8,0),9.0,48,1.1,60,-3)
    X,Z=6.1,-1.6
    o(AT(13.75),(X,CR0+1.0,Z),4.6,22,.7,50,3);o(AT(14.75),(X,CR0+.95,Z),4.2,2,.3,50,0);o(AT(15.45),(X,8.35,Z),2.3,-6,-.25,45,-2);o(AT(16.45),(X,8.45,Z),2.0,6,-.1,45,1)
    o(FALL-.12,(X,CR0+.9,Z),4.0,0,1.3,52,2);o(FALL+.12,(X,CR0+.6,Z),4.0,-2,1.3,52,2);o(FALL+.55,(X,3.9,Z),4.1,-7,1.6,54,3);o(CRASH-.02,(X,.95,Z),3.9,-14,1.25,54,2);o(CRASH+.35,(X,.75,Z),3.9,-18,.95,54,0)
    # breath, order, chop
    o(CRASH+.95,OF+up*.0,2.95,-6,-.05,45,-4);o(T0('breath')+1.2,OF-up*.10,2.6,4,-.10,44,0);o(T0('cut')-.10,OF-up*.08,2.15,8,-.14,42,1);o(T0('cut')+.25,OF+up*.10,2.05,9,-.30,46,3);o(T1('cut')+.12,OF+up*.06,2.05,9,-.32,46,2)
    o(CHOP-.10,(-.28,13.42,-.4),2.75,20,.10,48,-4);o(FZ,(-.20,13.38,-.35),2.55,17,.05,47,-2)
    # bullet time: orbit the severed rope, sink to the spring
    o(AT(23.45),(-.16,13.40,-.32),2.5,-6,.12,47,3);o(T1('freeze')+.10,(-.06,13.30,-.15),2.55,-27,.34,48,5);o(T0('look')+.62,(0,P0+2.35,.1),4.3,-24,.10,50,1);o(T1('look')+.12,(0,P0+2.45,.05),4.1,-13,.2,50,0)
    o(W('tied',3)+.1,(0,SP+.42,0),1.95,-4,.42,46,-2);o(T1('tied'),(0,SP+.34,0),2.1,12,.38,46,0);o(W('wagon',5)+.1,(0,SP+.05,0),3.25,20,.45,55,1);o(T1('wagon'),(0,SP+.06,0),3.2,12,.40,55,0)
    o(T0('tight')+.35,(0,SP+.30,0),3.2,2,.15,56,0);o(W('bent',4),(0,SP+.06,0),3.1,-6,.30,55,0);o(W('bent',7)+.1,(1.06,SP-.20,0),1.55,-22,.22,46,-2);o(T1('bent')+.05,(1.12,SP-.20,0),1.45,-8,.16,45,0)
    o(T0('gone')+.42,(0,SP+.34,0),3.2,2,.28,56,1);o(SNAPS-.05,(0,SP+.10,0),3.15,6,.30,56,0);o(KICK+.05,(.05,SP+.0,0),3.1,0,.25,56,0)
    o(KICK+.62,(1.20,SP-.22,0),1.55,-20,.20,46,-2);o(TEETH+.1,(1.26,SP-.24,0),1.32,-8,.12,45,0);o(CLANG-.06,(1.27,SP-.26,0),1.28,4,.08,45,0)
    P=P0-DROP
    o(CLANG+.12,(1.05,P+HEAD+.0,.05),1.7,6,.08,48,3);o(CLANG+.62,(0,P+1.70,.2),4.0,12,.15,50,-2);o(T1('drops'),(0,P+1.60,.25),3.5,3,.0,48,0)
    F=V(0,P+1.55,.36);o(T0('stops')+.25,F,2.4,-8,-.05,43,1);o(T1('stops')+.1,F,2.3,-5,-.05,43,0);o(T0('safe')+.35,F-up*.10,3.0,-17,.05,46,-2);o(T1('safe')-.1,F-up*.12,2.95,15,.12,46,2)
    # out through the open bay to Broadway, up with the car and the skyline, home again
    sx,sz=sin(SA),cos(SA);q=lambda r,y,s=0.:(sx*r+sz*s,y,sz*r-sx*s)
    e(T0('years')+.10,(1.2,P+2.2,3.7),(-.4,P+1.0,-.5),52,3);e(AT(43.25),(-3.6,P+.6,2.2),(-3.6,7.4,-8.),58,-6);e(AT(43.85),(-4.5,7.75,-7.2),q(24,6.2),56,-3);e(AT(44.35),q(14.6,7.35),q(26,5.6),54,0)
    e(AT(45.1),q(19.4,6.0,.5),q(26.5,5.9),50,1);e(AT(46.05),q(20.0,7.7,-.4),q(26.5,7.6),48,-1);e(AT(46.7),q(18.6,14.6,-.8),q(36,17.5),60,-3);e(AT(47.25),q(17.6,20.5,-1.6),q(46,23.5),64,-1);e(AT(47.85),q(17.8,21.0,.8),q(46,24.5),64,2)
    f=V(sin(BF),0,cos(BF));fx=V(cos(BF),0,-sin(BF));G=V(BX,BY+1.50,BZ)
    e(AT(48.05),q(16.4,20.2,1.6),q(20,12.5,10.5),62,-5);e(AT(48.27),q(12.2,17.6,1.0),q(3.,8.,3.),62,-7);e(AT(48.52),(-4.9,10.2,-6.6),(-3.2,3.2,.6),58,-6);e(AT(48.78),tuple(G+f*3.4+up*1.2-fx*.3),tuple(G-up*.05),48,4);e(AT(49.15),tuple(G+f*2.95+up*.08-fx*.15),tuple(G-up*.08),45,0)
    e(T0('salt')-.05,tuple(G+f*2.55+up*.04-fx*.02),tuple(G-up*.02),44,0);e(T1('salt'),tuple(G+f*2.30+up*.02+fx*.02),tuple(G+up*.0),43,0);e(T1('salt')+.5,tuple(G+f*3.05+up*.10-fx*.38),tuple(G-fx*.44-up*.06),46,-1);e(DUR,tuple(G+f*2.8+up*.08-fx*.34),tuple(G-fx*.42-up*.03),45,0)
    return K
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,lock=[(FALL-.12,CRASH+.35)],calm=[(W('bent',7)-.2,T1('bent')+.05,.35),(KICK+.3,CLANG,.35),(AT(43.2),AT(44.5),0.),(AT(47.9),AT(48.9),0.),(T1('salt')+.15,DUR+1,.3)])
def camera(t):
    eye,at,fov,bank=CAM.at(t);s=shake(t);return eye+s,at+s*.8,fov,radians(bank)
def frame(t):
    """returns (dyn batch, toon batch, crowd batch, camera, style)"""
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;s=simtime(t)
    out=AT(43.6)<t<AT(48.12)
    cheer=ramp(t,T0('safe')+.25,T0('safe')+.7);gasp=1. if (SNAP2<t<AT(19) or CHOP<t<T1('stops') or AT(4)<t<AT(6) or cheer>.5) else 0.
    if not out:rig(d,T,t)
    if not(out) and t<AT(44.4):gus(T,t)
    if not out:otis(T,t);barnaby(T,t);crate(d,BX,0,BZ,.95,.52,.85,.2)
    if AT(13)<t<AT(19.4):freight(d,t)
    else:
        b=d
        if t<AT(13):rope(d,(6.1,CR0+1.95,-1.6),(6.1,11.4,-1.6),.085);d.b(6.1,CR0-.08,-1.6,1.75,.12,1.35,'7A4A2A',WOOD,yaw=-.45);crate(d,6.0,CR0,-1.6,1.0,.85,.95,-.45,mark=True)
    salt_otis(T,t);city(d,t)
    crowd(C,s,eye,gasp,cheer,.45 if t<AT(48) else .1)
    f=frozen(t);n=unit(eye-at);side=unit(np.cross((0,1,0),n));L0=at+n*1.5+V(0,.75,0)-side*.8
    st=dict(sun=(-.45,.85,.55),amb=tuple(V(.47,.44,.60)*(1-.12*f)),key=(.95,.72,.48),mist=.016,fog=(.66,.48,.47),rad=5.2,bank=bank,
        lamps=[(L0,V(.84,.70,.56)*(1-.1*f)),((1.05,13.3,-1.5),(1.1,.60,.22)),(at+V(1.6,.6,-1.7),V(.32,.55,.85)),((-3.0,3.4,4.6),(1.0,.55,.2)),((6.1,3.0,.8),(1.0,.55,.2)),(at-n*1.6+side*1.4+V(0,1.2,0),V(.75,.38,.14))],
        dof=.85,motion=1.-.4*f,freeze=f*.85,flash=.34*exp(-max(0,t-CHOP)*26)*(t>=CHOP)+.35*exp(-max(0,t-CLANG)*20)*(t>=CLANG)+.18*exp(-abs(t-(REW0+REW1)/2)*18),ink=.0021)
    if out:st.update(rad=16.,mist=.007,fog=(.80,.55,.50),dof=.25)
    elif np.linalg.norm(eye-at)>6:st.update(rad=9.)
    if t>AT(48.12):st.update(sun=(-.55,.8,-.45))
    return d,T,C,cam,st

CLEARED=clear_crowd(camera,CROWD)

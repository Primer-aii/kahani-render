"""They lifted a city with everyone inside: performance and the single camera path, keyed to timing.json."""
from world import *
import world
from core import *
from core import _C,_R
SL,DG,BK=W('need',3)-.05,W('dig',1),W('dig',5)+.1;TOPP=W('plan',2)+.05;ROAD=W('plan',5)+.05;UPS=W('lift',3)+.02
TEN=[W('screws',8)+i*.085 for i in range(10)];CR0,CR1,REW=T0('crack')+.10,W('crack',6)+.16,T1('crack')+.14
TQ=[W('turn',0)+.10,W('rise',3)-.05,T0('again')+.02,W('again',1)+.10];DL=[.03,.10,.06,.06];DAYS=[T0('five')+.10+.48*k for k in range(5)]
TAG=W('five',7)+.10;CITY=T0('city')+.15;OPEN_=W('dale',2);STEP=T1('dale')-.02;FALL=STEP+.34;MUDT=FALL+.24;HATT=T1('you')+.62
GONE=W('cholera',4)+.12;SNAP0=REW+.02
E_=dict(SL=SL,DG=DG,BK=BK,TOPP=TOPP,ROAD=ROAD,UP=UPS)
def Lt(t):
    L=sum(a*ramp(t,c+.06,c+.50) for c,a in zip(TQ,DL));return L+(LF-sum(DL))/5*sum(ramp(t,c,c+.34) for c in DAYS)
def phi(t,i=0):
    """every bar swings a quarter turn together, then slips back for the next bite"""
    p=-pi/4
    for c in TQ+[x+.02 for x in DAYS]:p+=pi/2*(ramp(t,c,c+.34)-ramp(t,c+.50,c+.80) if c in TQ else 0)
    return p+.03*sin(t*2+i)
def scr(t):return sum(pi/2*ramp(t,c,c+.34) for c in TQ)+sum(4*pi*ramp(t,c,c+.34) for c in DAYS)
def crk(t):return ramp(t,CR0,CR1)*(1-ramp(t,REW,REW+.36))
def night(t):
    a,b_=DAYS[0]-.16,DAYS[4]+.32
    return .72*(.5-.5*cos(2*pi*(t-a)/.48)) if a<t<b_ else 0.
def shake(t):
    a=0.
    for c,k,d in((TQ[0]+.3,.020,9.),(TQ[1]+.3,.012,9.),(TQ[2]+.3,.02,9.),(TQ[3]+.3,.02,9.),(CR1,.05,5.),(BK+.45,.03,7.),(ROAD+.1,.03,8.),(UPS+.38,.025,8.),(MUDT,.06,8.)):
        if t>=c:a+=k*exp(-d*(t-c))
    for i in range(4):
        c=TOPP+.10*i
        if t>=c:a+=.016*exp(-12*(t-c))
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
def _w(p,q):
    """torso-frame point of a drawn person to the world"""
    b=Batch();hip=.52-p.get('crouch',0.)*.2;x,y,z=p['pos']
    with b.pose(x,y+p.get('jump',0.),z,yaw=p['yaw']):
        with b.pose(0,hip,0,yaw=p.get('twist',0.),ax=p.get('bend',0.),az=p.get('lean',0.)):return b.world(*q)
def cup(d,T,c,t):
    T.cyl(*c,.17,.19,.17,'FFFFFF',CLOTH);T.b(c[0],c[1],c[2]+.086,.06,.06,.01,RED);d.cyl(c[0],c[1]+.097,c[2],.14,.012,.14,'6B3A22',0)
    for i in range(3):u=(t*.7+i/3)%1;d.ball(c[0]+.04*sin(u*7+i),c[1]+.16+.34*u,c[2],*(3*[.03+.04*u]),'FFFFFF',.5*(1-u)+.1)
GROUNDSIT={-1:(-.24,.44,.56),1:(.26,.44,.52)}
def rosie(t):
    br=.2*sin(t*2.1);f=dict(mouth='smile',lid=max(.2,blink(t,1)),brow=(.3,.1),gaze=(0,.05));p=dict(face=f,breath=br)
    o=DIO
    if T0('need')-.6<t<T0('screws')+.1:     # on the slice, explaining with her hands on her hips
        k=ramp(t,ROAD-.30,ROAD+.02);hop=sin(pi*k)*.5;y=G0+.02+(G1-G0)*ramp(t,ROAD-.28,ROAD-.02);p.update(pos=(o[0]+1.05,y+hop,o[2]-.35),yaw=-.20,head=(-.10,.05,0))
        hips={-1:((-.27,.10,.20),(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))};p['hands']=hips
        if t<BK+.3:f.update(mouth='flat',gaze=(-.2,-.5),brow=(.2,.2))
        elif t<T0('dont')-.1:f.update(mouth='smirk',lid=.35,gaze=(-.5,.1),brow=(.6,-.1));p['head']=(-.3,0,.05)
        elif t<T0('plan'):p['face']=merge(lips(t,'R','smirk'),lid=max(.28,blink(t,1)),brow=(.6,-.1),gaze=(0,.05));p['head']=(.12,-.03,-.06);p['hands']={-1:hips[-1],1:((.46,.58,.30),(0,0,-.3))}
        elif t<T0('hole'):a=.5+.5*sin(t*7);p['hands']={-1:hips[-1],1:((.50,.50+.14*a,.34),(0,-.3,-.5))};f.update(mouth='smile',gaze=(.3,-.3))
        else:p['yaw']=-.75;p['face']=merge(lips(t,'R','smirk'),lid=max(.28,blink(t,1)),brow=(.6,-.1),gaze=(-.3,-.1));p['head']=(-.15,.05,0);p['hands']={1:hips[1],-1:((-.44,.60+.22*ramp(t,UPS-.05,UPS+.3),.34),(0,0,.3))}
        return p
    if T1('crack')-.3<t<TQ[0]+.7:            # one signal
        w=ramp(t,T0('signal')+.05,T0('signal')+.38);p.update(pos=(2.0,0,2.1),yaw=.10,head=(-.05,.0,0),hands={1:((.10+.20*(1-w),.20+.69*w,.20+.33*w),(0,-.5,-.6),(1,-.4,.2)),-1:((-.44,.30+.72*w,.14),(0,0,.25))},whistle=w<.6)
        blow=ramp(t,TQ[0]-.12,TQ[0]-.04);f.update(mouth='O' if blow>.5 else 'flat',brow=(.5,.3) if blow<.5 else (.9,.2),lid=.25 if blow<.5 else .05,gaze=(.0,-.05),mw=.8,mh=.7);p['_whis']=w;p['_blow']=blow
        if blow>.5:p['head']=(-.05,.06,0);p['breath']=1.2
        return p
    if T0('you')-1.9<t:                      # Nobody. We moved you.
        p.update(pos=(1.02,BASE+LF,-.86),yaw=-.30,head=(-.18,.34,.0),hands={-1:((-.20,.28,.34),(0,0,0),(-1,-.5,0)),1:((.27,.10,.20),(0,0,.5),(1,-.1,-.2))})
        p['face']=merge(lips(t,'R','flat',.9),lid=max(.38,blink(t,1)),brow=(.2,-.1),gaze=(-.25,-.55))
        if t>T1('you')+.2:p['face']=dict(mouth='smirk',lid=(.35,.35),brow=(.7,0.),gaze=(-.25,-.5))
        p['_mug']=-1;return p
    return None
def dale(t):
    br=.2*sin(t*2.2);f=dict(mouth='smirk',lid=max(.3,blink(t)),brow=(.35,.4),gaze=(0,0));p=dict(face=f,breath=br);o=DIO;tea={1:((.24,.26,.36),(0,0,0),(1,-.6,0)),-1:((-.34,.20,.16),(0,0,0))}
    if t<T0('year')+.7 or T0('five')-.6<t<T1('glass')+1.:     # at his window
        L=Lt(t);p.update(pos=(0,BASE+L+3.56,FZ-.03),yaw=0,head=(.10*sin(t*.8),.02,0),hands=tea);p['_mug']=1
        if t<T0('told')-.35:f.update(mouth='smile',gaze=(.4*sin(t),.1),lid=max(.35,blink(t)))
        elif t<T0('told')-.02:f.update(mouth='O',lid=0,wide=.7,brow=(1.,-.3),gaze=(0,-.6));p['head']=(0,.25,0)
        elif t<T1('told')+.1:k=amp(t);p['face']=merge(lips(t,'D','gasp',1.35),lid=0,wide=.7,brow=(1.1,-.5),gaze=(0,.05));p.update(head=(.05*sin(t*13),-.06-.06*k,.08*sin(t*9)),hands={-1:((-.42,.62,.34),(0,0,.4)),1:((.42,.58,.34),(0,0,-.4))},bend=.12);p['_mug']=0
        elif t<T0('year')+.7:f.update(mouth='worry',lid=max(0,blink(t)),wide=.4,brow=(.9,-.9),gaze=(0,-.5));p.update(head=(0,.22,.05),hands={-1:((-.34,.30,.34),(0,0,.1)),1:((.34,.30,.34),(0,0,-.1))});p['_mug']=0
        else:f.update(mouth='smile',lid=1. if (t%1.6)<.9 else .4,brow=(.5,-.2));p['head']=(.0,-.05,.06*sin(t*2))
        return p
    if T0('need')-.6<t<T0('screws')+.1:     # beside his shop on the slice
        up=ramp(t,UPS,UPS+.40)+.06*spring(t-UPS-.40,4,7)*(t>UPS+.4);y=G0+.07+(G1-G0)*up;p.update(pos=(o[0]-1.78,y,o[2]+.52),yaw=.45,head=(.1,.02,0),hands=REST)
        if t<BK+.35:f.update(mouth='smirk' if t<DG else 'flat',gaze=(.5,-.5),brow=(.4,.3));p['head']=(.25,.12,0)
        elif t<T0('plan')+.1:f.update(mouth='frown',lid=.9 if t<BK+.9 else .4,brow=(.5,-1.),gaze=(0,0));p['head']=(0,0,.08);p['_drip']=1
        elif t<T0('hole')-.15:f.update(mouth='flat',gaze=(.5,.2),brow=(.7,-.2));p['head']=(.25,-.05,0)
        elif t<T1('hole')+.12:k=amp(t);p['face']=merge(lips(t,'D','worry',1.3),lid=max(0,blink(t)),wide=.5,brow=(1.1,-1.),gaze=(0,.15));p.update(head=(.0,-.12-.06*k,.07*sin(t*9)),hands={-1:((-.36,.78,.30),(0,0,.4)),1:((.40,.72,.34),(0,0,-.4))})
        elif t<UPS:f.update(mouth='worry',gaze=(.5,.2),brow=(.9,-.9));p['head']=(.3,-.1,0)
        else:f.update(mouth='gasp' if t<UPS+.45 else 'grin',lid=0,wide=.8 if t<UPS+.45 else .2,brow=(1.1,-.2),gaze=(.2,-.3 if t<UPS+.45 else .1));p['hands']={-1:((-.50,.70,.14),(0,0,.5)),1:((.50,.70,.14),(0,0,-.5))}
        return p
    if t>OPEN_-.45:                          # out he comes, nose in the morning
        y0=BASE+LF
        if t<FALL:
            u=ramp(t,OPEN_+.06,STEP+.05);z=mix(FZ-.30,-.02,u)*1.;p.update(pos=(0,y0,float(z)),yaw=0,head=(0,-.14,.04*sin(t*6)),feet=walk(t,12,.20) if .02<u<.97 else {-1:(-.13,0,.02),1:(.13,0,.10)},hands={-1:((-.34,.14,.12+.18*sin(t*12)),(0,0,0)),1:((.34,.14,.12-.18*sin(t*12)),(0,0,0))});f.update(mouth='smile',lid=1. if t<STEP-.06 else 0,brow=(.5,-.1),wide=0)
            if t>STEP+.02:f.update(mouth='O',wide=.8,brow=(1.1,-.6),gaze=(0,-.8));p['head']=(0,.30,0);p['hands']={-1:((-.46,.62,.10),(0,0,.6)),1:((.46,.62,.10),(0,0,-.6))}
            return p
        v=lim((t-FALL)/(MUDT-FALL));p.update(pos=(.0,float(mix(y0,-.40,v*v)),.35+.35*v),yaw=.12*v,sit=True,feet=GROUNDSIT if v>.5 else {-1:(-.2,.1,.25),1:(.2,.1,.25)},hands={-1:((-.48,.80-.72*ramp(t,MUDT,MUDT+.2),.14),(0,0,.5)),1:((.48,.80-.72*ramp(t,MUDT,MUDT+.2),.14),(0,0,-.5))},head=(.0,.0,0),bend=-.05);f.update(mouth='gasp',lid=0,wide=.9,brow=(1.2,-.7),gaze=(0,-.2))
        if t>MUDT+.10:
            p['_mud']=1
            if t<T1('who')+.1:k=amp(t);p['face']=merge(lips(t,'D','flat',1.35),lid=max(.1,blink(t)),brow=(.7,.9),gaze=(.35,.45));p['head']=(.25,-.20-.06*k,.07*sin(t*9))
            elif t<HATT:f.update(mouth='flat' if t<W('you',1) else 'worry',lid=max(.25,blink(t)),wide=0,brow=(.8,-.5),gaze=(.35,.45));p['head']=(.30,-.24,.05)
            else:f.update(mouth='flat',lid=.62,wide=0,brow=(.1,-.3),gaze=(0,0));p['head']=(0,.03,0)
        return p
    return None
# ------------------------------------------------------------------
WINF=[(0,0,-1),(0,1,1),(1,0,1),(1,1,-1),(3,0,-1),(3,1,1),(4,0,1),(4,0,-1),(2,1,-1),(2,1,1),(1,2,1),(3,2,-1)]
CREW=[(x,ROWS[0]-1.25) for x in COLS[::2]];CREW2=[(x,ROWS[1]-1.25) for x in COLS[1::3]]
PPL=[((j-(n-1)/2)*.98+.1*(r%2),-.95*r,i0+j) for r,(n,i0) in enumerate(((5,0),(4,5),(4,9),(4,13))) for j in range(n)]
def act(d,T,C,t):
    L=Lt(t);cr=crk(t);dio=T0('need')-1.1<t<T0('screws')+.5;away=T0('need')+.5<t<T0('screws')-.45
    fr=ramp(t,DAYS[0]+.1,DAYS[4]+.1)
    if not away:
        row(d,L,cr)
        if cr>0:
            k=lim((t-CR1+.15)/.35)*(1-ramp(t,REW,REW+.25));crack(d,T,L,k) if k>0 else None
            tc=t if t<REW else REW-(t-REW)*2.2
            for i in range(16):
                v=tc-CR1-.02*i
                if v>0:d.b(CX[1]+2.2+(hsh(i)-.5)*2.6*min(1,.4+v),max(.1,8.5*hsh(i+3)+1.+BASE-5*v*v),FZ+.5+1.5*v*hsh(i+7),.42,.20,.24,['C4604A','D9B98C','B8503C'][i%3],WOOD,yaw=i+v*6,ax=v*7)
        foundation(d,L,fr)
        op=ramp(t,OPEN_,OPEN_+.28);gable(d,T,t,op,L)
        under=t<T0('year') or T0('screws')-.5<t<DAYS[4]
        if under and fr<1:
            a,ph=scr(t),phi(t);nr=t<T0('told') or t>T0('screws')-.5
            mine=V(*camera_(t)[1])
            for r,z in enumerate(ROWS):
                for j,x in enumerate(COLS):
                    near=r==0 and abs(x-mine[0])<4.5
                    if r and (j+r)%2 and not near and t<T0('screws'):pass
                    pop=1. if t<T0('year') else ramp(t,T0('screws')+.25+.045*j+.15*r,T0('screws')+.42+.045*j+.15*r)
                    if pop<=0:continue
                    gl=0.
                    if r==0 and 5<=j<15:c=TEN[j-5];gl=ramp(t,c,c+.06)*(1-ramp(t,T1('screws')+.15,T1('screws')+.35))
                    jack(d,T,x,z,a,L-(1-pop)*.9,r<2,gl,phi=ph if (j%2==0 and r==0) or (r==1 and (j-1)%3==0) else -pi/4,near=near)
            out=1-ramp(t,DAYS[0],DAYS[0]+.01)
            if out>0:
                for i,(x,z) in enumerate(CREW):
                    worker(C,i,x,z,t,phi(t,i) if t>T0('screws')-.5 or True else 0,look=-.22*(T0('crack')<t<TQ[0]))
                for i,(x,z) in enumerate(CREW2):worker(C,20+i,x,z,t,phi(t,i+20))
            for x in(-8.,-2.,4.,9.5):d.ball(x,PIT+2.0,-2.15,.22,.28,.22,'FFD890',2.2);d.cyl(x,PIT+2.2,-2.15,.18,.06,.18,NAVY,METAL)
        if t<T0('year') or t>T0('rise')-.3:ruler(d,T,L,ramp(t,TAG,TAG+.16)*(1+.2*spring(t-TAG-.1,4,8)*(t>TAG+.1))*(1-ramp(t,T0('city')-.5,T0('city')-.3)))
        if t>DAYS[4]-.1:
            stairs(d,3.15,LF)
            d.put('@open',3.15,BASE+L+1.95,FZ+.18,.56,.32,.004,'FFFFFF')
        for i,(s,f_,x) in enumerate(WINF):
            if cr>0 and s<2:continue
            y=BASE+L+[5.15-.86,7.45-.72,9.55-.72][f_];hi=1. if (t<T0('told') or T0('glass')-.3<t<T0('city')) and i%3!=1 else 0.
            extra(C,30+i,CX[s]+x*1.02,FZ-.02,.1*sin(i),t,hi*(i%2),hi*.8,-.1,y-.56,legs=False)
        # customers
        if t>T0('glass')-.6:
            for i in range(2):
                u=(t-T0('glass'))*.17+.10+.32*i
                if 0<u<1:z=mix(2.5,-.75,u);extra(C,60+i,3.15+.05*i,z,pi,t,0,0,0,(BASE+LF)*lim((2.25-z)/2.3)+.0)
        for i,(x,z) in enumerate(((-6.0,3.6),(-5.1,4.2),(-7.3,3.9),(7.6,3.0),(8.6,3.5),(6.9,3.9))):
            if T0('screws')<t<T0('dale')-.3 or t<T0('year')-1.2:extra(C,70+i,x,z,pi+.3*(1 if x<0 else -1),t,0.,1. if T0('glass')<t<T0('dale') else 0.,.35)
    cs=[CITY-.10+(h[0]+33)/66*1.5 for h in TOWN];town(d,t,lambda i:ramp(t,cs[i],cs[i]+.34)+.07*spring(t-cs[i]-.34,4,7)*(t>cs[i]+.34))
    # the foul water
    if T0('year')-.6<t<T0('cholera')+.5:
        x,z=PUD[1][:2]
        with T.pose(x+.15+.04*sin(t),.10+.02*sin(t*2.3),z+.05,az=.5+.08*sin(t*2)):T.cyl(0,.28,0,.26,.52,.26,'4A2A1A',CLOTH);T.ball(.16,.02,.0,.55,.24,.27,'4A2A1A',CLOTH);T.cyl(0,.53,0,.29,.06,.29,'6B3A22',CLOTH)
        for i in range(9):u=(t*.8+hsh(i))%1;k=.05+.15*u;d.ball(x-.9+1.8*hsh(i+4),.03+.05*u,z-.4+.8*hsh(i+8),k,k*.8,k,'A3B04A',.2)
        for i in range(7):a=t*(3+i*.4)+i*2;d.ball(x+.6*cos(a)*(.6+.1*i),.55+.25*sin(a*1.7+i),z+.45*sin(a),.045,.045,.045,'1B1014')
    # one in seventeen
    if T0('cholera')-.9<t<T0('need')+.35:
        for j,(x,z,i) in enumerate(PPL):
            X,Z=CHO[0]+x,CHO[2]+z
            if i==2:
                v=t-GONE
                if v<0:extra(C,i+5,X,Z,0,t,-1.,0,0)
                else:
                    hy=max(0,1.55-4.5*v*v);topper(T,X,hy,Z,.5*min(1,v*3)*(hy>0)+.06,k=.72)
                    if v<.7:
                        for q in range(12):a=q*2.4;r=.15+.75*(1-exp(-v*7))*(.4+.6*hsh(q));d.ball(X+r*cos(a),.9+r*sin(a)*.9+.3*v,Z,*(3*[.8*(1-v/.7)*(.5+.5*hsh(q+3))]),'F2F4FF',.45)
                    for q in range(3):k=ramp(t,GONE+.75+.08*q,GONE+1.0+.08*q);rod(T,(X-.55+.1*q,0,Z+.28),(X-.62+.16*q,.42*k,Z+.28),.03,'4E8A4A',CLOTH);T.ball(X-.62+.16*q,.44*k,Z+.28,.16*k,.14*k,.14*k,'FFFFFF',CLOTH)
            else:extra(C,i+5,X,Z,(.0 if t<GONE+.1 else .35*np.sign(CHO[0]-X+.01)*min(1,abs(x))),t,-1.,0.,0. if t<GONE+.2 else -.30)
    if dio:slice_(d,T,C,t,E_)
    r=draw(T,'R',rosie,t,(T0('need')-.6,T0('screws')+.1,T1('crack')-.3,TQ[0]+.7,T0('you')-1.9)) if rosie(t) else None
    if r:
        w=lambda *q:_w(r,q)
        if r.get('_whis',0)>.5:
            h=np.array(r['hands'][1][0]);a=w(.0,.935,.60);b_=w(.10,.935,.50);rod(T,w(-.06,.935,.60),w(.05,.935,.60),.06,'F3B53C',METAL);T.ball(*w(.05,.915,.60),.11,.11,.08,'F3B53C',METAL)
            if r['_blow']>.5:
                for i in range(6):a=-.9+i*.36;u=(t*5)%1;rod(T,w(.45*sin(a)*1.3,.95+.45*cos(a)*.9,.62),w((.60+.1*u)*sin(a)*1.3,.95+(.60+.1*u)*cos(a)*.9,.62),.035,'FFF6C8',.8)
        if r.get('_mug'):cup(d,T,w(*(np.array(r['hands'][-1][0])+V(0,.10,.12))),t)
    e=draw(T,'D',dale,t,(T0('year')+.7,T0('five')-.6,T1('glass')+1.,T0('need')-.6,T0('screws')+.1,OPEN_-.45,FALL)) if dale(t) else None
    if e:
        if e.get('_mug'):cup(d,T,_w(e,np.array(e['hands'][1][0])+V(0,.10,.12)),t)
        H=e.get('_head')
        if e.get('_mud') and H is not None:
            hd=rot(e['yaw']+e['head'][0],e['head'][1],e['head'][2])
            for j,(x,y,k) in enumerate(((-.27,-.10,1.),(.30,.00,.8),(.17,-.33,.9),(-.08,.34,1.),(-.35,.17,.8),(.25,.31,.7))):
                for q in range(7):      # a flat splat: a middle, drops round it, one long drip
                    a_=q*1.05+j;r_=0 if q==0 else .055*k*(.8+.6*hsh(j*7+q));X,Y=x+r_*cos(a_),y+r_*sin(a_)-(.05*k if q==4 else 0);z=.446*sqrt(max(.05,1-(X/.46)**2-(Y/.46)**2));n=unit(V(X,Y,z));g=.13*k if q==0 else .055*k*(.7+.7*hsh(q+j));d.put('ball',*(H+hd@V(X,Y,z)),g*1.15,g,.022,'5E3E28',0,R=hd@rot(atan2(n[0],n[2]),-np.arcsin(n[1])))
            for i in range(26):
                yy=.06+.50*hsh(i);a_=-1.1+2.2*hsh(i+9);rr=np.interp(yy,[0,.14,.34,.52,.64],[.325,.317,.258,.212,.167])+.012;g=.035+.075*hsh(i+4)**2
                d.put('ball',*_w(e,V(rr*sin(a_),yy,rr*cos(a_)*.84)),g*1.2,g,g*.8,'5E3E28',0)
        if e.get('_drip') and H is not None:
            for i in range(9):a=i*.75;T.ball(H[0]+.40*cos(a),H[1]+.42*sin(a)*.5+.25,H[2]+.25,.16,.11,.12,'7F8F3A',.05)
    if t>FALL:
        v=t-MUDT
        if 0<=v<.9:
            for i in range(46):a=i*2.4;s=.8+2.0*hsh(i);h=(2.2+2.6*hsh(i+4))*v-5.5*v*v;d.ball(s*v*cos(a)*1.3,max(.02,h),.7+s*v*sin(a),*(3*[(.12+.16*hsh(i+9))*(1-.5*v)]),['6B4A30','8A6446','5A3C26'][i%3],0)
        if v>0:d.cyl(.0,.012,.75,2.4*min(1,v*5),.05,1.5*min(1,v*5),'5E4230',0)
        if t>HATT-.5 and H is not None:
            u=lim((t-HATT+.42)/.42);yy=mix(5.2,H[1]+.30,u*u)+.05*max(0,spring(t-HATT,5,9))*(t>HATT);topper(T,H[0],yy,H[2]-.03,.10+.5*(1-u),k=1.06)
# ------------------------------------------------------------------ one camera, no cuts
def cam_keys():
    K=[]
    def o(t,p,d,yaw,rise,fov=46,bank=0):K.append((t,orb(p,d,yaw,rise),V(*p),fov,bank))
    def k(t,e,a,fov=52,bank=0):K.append((t,V(*e),V(*a),fov,bank))
    J=COLS[10];jy=PIT+1.05;B1=BASE+LF;DWH=V(0,BASE+3.56+1.60,FZ+.15)
    # a pit full of men, and what stands on it
    k(0,(-5.6,-.95,.62),(-3.2,-1.02,-1.5),54,-5);k(.75,(-2.9,-.85,.66),(-.2,-.98,-1.6),54,-2);k(1.22,(.3,-.45,.62),(.9,-.7,-1.6),54,1);k(1.52,(1.0,1.1,.62),(.8,.6,-1.6),55,2);o(2.15,V(.6,3.0,-1.),9.5,16,-.6,56,3);o(T1('hook')-.02,V(-.4,4.9,-1.2),12.5,-10,-1.2,58,0)
    k(W('hand',0)+.06,(.3,1.25,.66),(J,-.7,-1.4),52,-2);o(W('hand',1)+.10,V(J,jy+.22,-1.35),1.98,-16,.15,47,-3);o(T1('hand')+.10,V(J,jy+.26,-1.45),1.9,-2,.10,46,0)
    k(T0('inside')+.14,(.3,1.2,.62),(.3,1.6,-1.5),54,2);o(W('inside',2)+.02,V(.3,6.2,-1.4),6.6,20,-.7,54,3);o(T1('inside'),V(.0,5.9,-1.4),5.2,2,-.2,52,0);o(T0('told')+.16,DWH,2.6,-10,-.05,46,-2);o(T1('sd1'),DWH+V(0,-.05,0),2.3,8,.0,44,1)
    # Chicago, 1860
    o(T0('year')+.55,V(-6.2,1.95,2.8),5.4,16,.1,50,-3);o(T1('year')+.05,V(-6.2,1.95,2.8),4.7,2,.05,48,0)
    x,z=PUD[1][:2];o(T0('flat')+.72,V(x-.1,.75,z-.6),5.4,26,.7,54,-2);o(T1('flat')-.2,V(x+.05,.42,z),2.7,4,.65,50,1)
    c=CHO;o(T0('cholera')+.52,c+V(0,1.55,-1.2),7.6,-14,1.1,52,-2);o(GONE+.06,c+V(0,1.35,-.4),5.0,4,.4,50,0);o(T1('cholera')-.05,c+V(-.05,.70,.0),2.9,10,.55,48,1)
    # why pipes cannot go down
    q=DIO;o(T0('need')+.40,q+V(-.1,1.85,1.),6.6,-16,.7,54,-3);o(T1('need')-.10,q+V(1.25,1.45,1.),5.3,-6,.5,53,0);o(BK-.12,q+V(1.9,1.40,1.),4.5,8,.45,52,1);o(BK+.35,q+V(-1.0,2.35,.9),4.5,-6,.5,52,-1);o(T1('dig')+.20,q+V(-1.55,2.95,.8),4.0,6,.2,50,0)
    o(T0('dont')+.10,q+V(1.0,3.52,-.1),2.6,-10,-.02,46,-2);o(T1('sr1'),q+V(1.02,3.50,-.1),2.4,2,.0,45,0)
    o(TOPP+.30,q+V(.3,2.85,.9),5.4,-12,.9,54,2);o(ROAD+.10,q+V(.3,2.95,.9),5.0,2,.8,54,0);o(T1('plan')+.05,q+V(-.4,3.3,.8),5.2,12,.8,54,-1)
    o(T0('hole')+.12,q+V(-1.62,3.52,.7),2.7,8,.15,47,-2);o(T1('hole')+.05,q+V(-1.62,3.52,.7),2.45,-4,.12,45,1);o(UPS-.05,q+V(-1.0,3.7,.6),4.9,4,.35,54,0);o(UPS+.50,q+V(-1.3,4.3,.6),5.0,-8,.2,54,-1)
    # six thousand screws
    k(T0('screws')+.20,(-7.0,1.1,1.0),(-5.2,-.6,-1.9),56,-4);k(T0('screws')+.46,(-6.4,-.55,.60),(-3.6,-1.0,-1.9),56,-4);k(W('screws',7)+.1,(-3.0,-.62,.70),(.2,-.98,-1.7),56,-1);k(T1('screws')+.02,(1.0,-.55,.80),(2.2,-.98,-1.6),56,2)
    X=CX[1]+WID/2;k(T1('screws')+.19,(.9,1.2,.68),(.6,1.2,-1.6),56,2);o(CR0+.40,V(X+.1,4.4,-1.2),11.,-12,-1.4,56,2);o(CR1,V(X,4.0,-1.2),8.4,4,-1.0,56,0);o(REW-.02,V(X,3.6,-1.2),7.0,10,-.6,55,-2)
    RF=V(2.0,1.62,2.3);o(T0('signal')+.10,RF,2.9,-12,-.05,47,-2);o(TQ[0]-.02,RF+V(0,.02,0),2.5,0,.0,46,0)
    # quarter turn
    k(TQ[0]+.09,(.95,1.15,1.05),(J,-.6,-1.3),52,1);o(TQ[0]+.24,V(J,jy+.20,-1.3),2.0,-22,.25,50,3);o(T1('turn')+.15,V(J,jy+.15,-1.3),2.2,-6,.2,48,0);k(T1('turn')+.34,(1.3,.95,.68),(1.3,.2,-1.0),50,0);o(T0('rise')+.62,V(1.55,.75,-.3),3.0,16,.3,50,-2);o(TQ[1]-.06,V(1.78,BASE+.07,-.1),1.45,6,.12,44,0);o(T1('rise')-.05,V(1.78,BASE+.14,-.1),1.30,-6,.08,43,0)
    k(TQ[2]-.24,(-.9,1.0,.62),(1.2,-.4,-1.6),56,-2);k(TQ[2]+.02,(-1.9,-.72,.72),(1.6,-1.05,-1.6),56,-3);k(W('again',1)-.1,(.8,-.66,.76),(4.1,-1.05,-1.6),56,0);k(T1('again')+.05,(3.0,-.60,.78),(5.8,-1.0,-1.6),56,2)
    # five days
    k(T1('again')+.26,(4.0,1.5,.95),(4.0,1.2,-1.6),56,1);o(DAYS[0]-.12,V(.3,4.2,-1.),12.5,24,-.6,56,-3);o(DAYS[3],V(.2,4.4,-1.),11.5,6,-.5,56,0);o(TAG+.05,V(1.45,BASE+LF+.15,-.1),4.0,-10,.2,50,2);o(T1('five'),V(1.42,BASE+LF+.2,-.1),3.2,4,.15,48,0)
    o(W('glass',2),V(4.4,B1+6.4,-1.4),5.0,-14,-.2,52,-2);o(T1('glass')-1.72,V(.1,B1+5.2,-1.4),3.7,4,.0,50,1);o(W('glass',5)+.12,V(3.1,B1+1.3,-.8),5.2,-10,.7,54,-2);o(T1('glass')+.15,V(3.15,B1+1.2,-.9),4.4,4,.6,53,0)
    # a city climbs out of the mud
    k(T0('city')+.50,(-14.5,5.4,9.5),(-22,2.4,-5),58,-4);k(W('city',3),(-9,7.4,11.5),(-14.5,2.6,-5),60,0);k(W('city',4)+.3,(1,9.6,13.0),(3,3.4,-4),60,2);k(T1('city')+.18,(10.5,7.0,11.5),(18,2.6,-5),58,3)
    # and Dale
    o(OPEN_-.10,V(0,B1+1.35,-1.4),4.9,-8,.1,50,-1);o(STEP-.10,V(.05,B1+1.0,-.5),5.0,30,.1,52,0);o(FALL+.02,V(.05,2.3,-.1),5.2,36,.2,53,1);o(MUDT+.12,V(.05,1.25,.6),3.6,16,.5,50,-1)
    DF=V(.05,1.17,.85);o(T0('who')+.22,DF,2.6,-8,.15,46,0);o(T1('who')+.05,DF,2.35,6,.12,45,1)
    o(T0('you')+.05,V(.93,B1+1.50,-.6),2.9,-14,-.75,47,-2);o(T1('you')-.10,V(.93,B1+1.50,-.6),2.6,-4,-.6,46,0);o(T1('you')+.48,V(.42,2.05,.2),5.6,-4,.0,54,1);o(DUR+.05,V(.40,1.95,.2),5.9,4,.05,54,0)
    return K
CAMERA_SPEED=2.2
CAM=Camera(cam_keys(),CAMERA_SPEED,calm=[(0,1.5,.2),(T0('hand'),T1('hand')+.1,.5),(T0('screws')+.1,T1('screws')+.1,.2),(TQ[0],T1('again')+.2,.3),(T0('city')-.1,T1('city')+.2,.3),(STEP-.3,MUDT,.3),(T0('you'),DUR+1,.4)])
def camera_(t):return CAM.at(t)
def camera(t):
    eye,at,fov,bank=CAM.at(t);s=shake(t)*min(1,np.linalg.norm(eye-at)/2.4);return eye+s,at+s*.8,fov,radians(bank)
def frame(t):
    d,T,C=Batch(),Batch(),Batch();cam=camera(t);eye,at,fov,bank=cam;n=night(t);act(d,T,C,t)
    v=unit(eye-at);side=unit(np.cross((0,1,0),v));D=np.linalg.norm(eye-at);q=min(1.,D/2.2);L0=at+v*1.5*q+V(0,.75,0)*q-side*.8*q
    sad=ramp(t,GONE-.2,GONE+.5)*(1-ramp(t,T0('need')-.2,T0('need')+.3));pit=1. if eye[1]<.2 and at[1]<0 else ramp(.6-eye[1],0,.6)
    A=mix((.52,.51,.56),(.24,.28,.48),n);A=mix(A,(.42,.45,.56),sad);KY=mix(V(1.16,.99,.74),(.34,.44,.74),n)*(1-.35*sad)
    st=dict(sun=(-.42,.78,.66),amb=tuple(A),key=tuple(KY),mist=.005+.006*n,fog=tuple(mix((.86,.82,.72),(.18,.22,.42),n)),rad=5.6,bank=bank,night=n,
        lamps=[(L0,V(.55,.47,.40)*(1+.2*pit)),(at+V(1.6,.6,-1.7),V(.30,.40,.66)),((at[0]-1.6,PIT+2.0,-2.0),V(1.3,.86,.42)),((at[0]+2.2,PIT+2.0,-2.0),V(1.2,.78,.38)),(at-v*1.6+side*1.4+V(0,1.2,0),V(.40,.34,.40))],dof=.75 if D<6 else .3,motion=1.,flash=0.,ink=.0021)
    if D>6:st['rad']=12.
    if D>14:st.update(rad=24.,dof=.12)
    return d,T,C,cam,st

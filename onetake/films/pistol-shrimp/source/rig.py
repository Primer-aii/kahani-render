"""Cast: Penny the pistol shrimp, Carl the crab, Lou the lobster. +z is forward."""
from engine import *
def ik(a,h,l1,l2,pole):
    """two-bone elbow; returns (elbow, clamped hand)"""
    a=np.asarray(a,'d');h=np.asarray(h,'d');v=h-a;d=np.linalg.norm(v);n=v/(d+1e-9);d=min(d,(l1+l2)*.995);h=a+n*d
    c=(l1*l1+d*d-l2*l2)/(2*d+1e-9);q=np.asarray(pole,'d');q=unit(q-n*(q@n));return a+n*c+q*sqrt(max(0,l1*l1-c*c)),h

CORAL='FF7A5C';PEACH='FFB48A';CRAB='7B4FC9';CRABL='A67BE6';LOB='C8322E';CLAWC='2FA8C9'
def eye(b,x,y,z,k,g,lid,wide,skin,brow=None,side=1,happy=1,bc='2A1420'):
    """eyeball facing +z. brow (height, angle)"""
    r=.30*k*(1+.12*wide);b.ball(x,y,z,r,r*1.12,r*.92,'FFFDF4',.12);gx,gy=g[0]*r*.24,g[1]*r*.26;gy=min(gy,.635*r*(1-2*lid)-.03*r) if lid<.8 else gy;zz=r*.46*sqrt(max(.2,1-(gx/(r*.5))**2-(gy/(r*.56))**2));ps=1-.28*wide
    b.ball(x+gx,y+gy,z+zz-.012*k,r*.50*ps,r*.60*ps,r*.16,'1B1014');b.ball(x+gx+r*.10,y+gy+r*.14,z+zz+r*.055,r*.15,r*.17,r*.06,'FFFFFF',1.3)
    n=int(round(lim(lid)*12))
    if n>0:b.put('lid%d'%n,x,y,z,r*1.15,r*1.27,r*1.24,skin,SKIN)
    if n>=11:
        Q=[(x+u*r*.44,y+(-.06 if happy>0 else -.16)*r+happy*r*.2*(1-u*u),z+r*.61-.10*r*u*u) for u in(-1,-.5,0,.5,1)]
        for p,q in zip(Q,Q[1:]):rod(b,p,q,.026*k,'2A1216')
    if brow:
        P=[(x+u*r*.52,y+r*.66+brow[0]*r*.22+u*side*brow[1]*r*.30+.05*r*(1-u*u),z+r*.34) for u in(-1,-.33,.33,1)]
        for p,q in zip(P,P[1:]):rod(b,p,q,.055*k,bc,CLOTH)
def lids(f):l=f.get('lid',.12);return l if isinstance(l,(tuple,list)) else (l,l)
def bigclaw(b,open_=0.,col=CLAWC,plug=0.,cocked=0.):
    """aimed along +x. open_ 0 shut .. 1 cocked"""
    b.put('palm',0,0,0,1,1,1,col,SKIN)
    for a_,s_ in((-.30,.10),(-.14,.13),(.03,.10)):
        for z in(-1,1):b.ball(a_,.10,z*.185,s_,s_*.9,.07,dim(col,1.28),SKIN)
    b.cyl(.42,.075,0,.215,.03,.215,dim(col,1.35),SKIN);b.cyl(.42,.092,0,.165,.012,.165,'07222E',0)       # the socket
    with b.pose(.15,.235,0,az=1.12*open_):
        b.put('dactyl',0,0,0,1,1,1,dim(col,.86),SKIN);b.cyl(.27,-.13,0,.168,.11,.168,'FFC93A',SKIN);b.ball(.27,-.175,0,.166,.08,.166,'FFC93A',SKIN);b.ball(0,0,0,.20,.20,.30,GOLD_,METAL)
        if plug>0:b.ball(.27,-.12,0,.19,.20,.19,'FFC93A',.4+.8*plug)
GOLD_='F2B233'
def penny(b,p):
    """pos yaw scale head(yaw,pitch,roll) face claw=(xyz,R) open small=(xyz,(yaw,ax,az)) bob curl hat star t"""
    x,y,z=p['pos'];t=p.get('t',0.);f=p.get('face',{});bob=p.get('bob',.012*sin(t*2.2));cr=p.get('crouch',0.)
    with b.pose(x,y+bob-.12*cr,z,yaw=p.get('yaw',0.),scale=p.get('scale',1.),ax=p.get('lean',0.),az=p.get('roll',0.)):
        # tail: a curl of armour plates
        A=[(0,.62,-.10,.52),(0,.60,-.32,.50),(0,.50,-.52,.45),(0,.34,-.66,.39),(0,.19,-.76,.32)];w=.05*sin(t*2.6)
        for i,(ax_,ay,az_,r) in enumerate(A):
            q=(ax_+w*i*.35,ay+.02*sin(t*2.6+i),az_);b.ball(*q,r,r*1.02,r*.72,CORAL if i%2==0 else PEACH,SKIN,ax=-.35*i)
        for s_ in(-1,0,1):b.ball(w*2+s_*.13,.10,-.92,.17,.05,.32,PEACH if s_ else CORAL,SKIN,yaw=s_*.55)
        for s_ in(-1,1):
            for i in range(3):
                sw=.05*sin(t*5+i*2+s_);k=(s_*(.36+.03*i),.34,-.02-.17*i+sw);rod(b,(s_*.14,.52,-.02-.15*i),k,.075,PEACH,SKIN,r2=.055);rod(b,k,(s_*(.34+.05*i),.02+.0*cr,.08-.22*i+sw),.055,CORAL,SKIN,r2=.03)
        b.ball(0,.60,.10,.46,.52,.42,PEACH,SKIN)
        with b.pose(0,.60,.30,ax=-.12):         # sheriff star
            b.ball(0,0,.0,.15,.15,.05,GOLD_,METAL)
            for i in range(5):a=i*2*pi/5+pi/2;b.ball(.085*cos(a),.085*sin(a),0,.06,.06,.045,GOLD_,METAL)
        hy,hp,hr=p.get('head',(0,0,0))
        with b.pose(0,1.06,.05,yaw=hy,ax=hp,az=hr):
            b.ball(0,0,0,.86,.80,.80,CORAL,SKIN);b.ball(0,-.12,.20,.62,.46,.52,PEACH,SKIN)
            l=lids(f);g=f.get('gaze',(0,0));wd=f.get('wide',0.);br=f.get('brow',(0,0))
            for i,s_ in enumerate((-1,1)):eye(b,s_*.175,.10,.30,.92,g,l[i],wd,dim(CORAL,.93),br,s_,f.get('happy',1),'8E2F2A')
            for s_ in(-1,1):b.ball(s_*.30,-.10,.30,.13,.08,.06,'FF9C8C',SKIN)
            b.put('@'+f.get('mouth','smirk'),.02,-.155,.44,.34*f.get('mw',1),.21*f.get('mh',1),.10,'FFFFFF',0,ax=.25)
            for s_ in(-1,1):
                P=[np.array((s_*(.16+.30*u),.26+.62*u-.35*u*u+.03*sin(t*3+u*4+s_),.26-.95*u*u+.25*u)) for u in np.linspace(0,1,8)]
                for i,(q,r_) in enumerate(zip(P,P[1:])):rod(b,q,r_,.040-.003*i,'FFD0A8' if i%2 else CORAL,SKIN,caps=i==6)
            if p.get('hat',True):
                with b.pose(0,.33+f.get('hatlift',0.),-.05,ax=-.10,az=.09):b.put('cowboy',0,0,0,.86,.86,.86,'8A4E2A',CLOTH);b.cyl(0,.055,0,.52,.055,.50,'E5483A',CLOTH)
        c=p.get('claw');ch,R=c if c else ((.62,.62,.30),rot(-1.2,0,.25));k=p.get('clawk',.82)
        a=np.array((.22,.72,.10));w_=np.asarray(ch,'d')-R@V(.40,.0,0)*k;m=(a+w_)/2+V(.06,-.10,-.02);rod(b,a,m,.13,PEACH,SKIN);rod(b,m,w_,.13,CORAL,SKIN)
        with b.pose(*ch,R=R,scale=k):bigclaw(b,p.get('open',0.),plug=p.get('plug',0.))
        sh,(sy,sx,sz)=p.get('small',((-.44,.52,.26),(-1.9,0,.3)));a=np.array((-.22,.72,.10));m=(a+np.asarray(sh))/2+V(-.08,-.06,0);rod(b,a,m,.09,PEACH,SKIN);rod(b,m,sh,.09,CORAL,SKIN)
        with b.pose(*sh,yaw=sy,ax=sx,az=sz,scale=.34):b.put('pincer',.2,0,0,1,1,1,PEACH,SKIN)
def crab(b,p,col=CRAB,colL=CRABL):
    """Carl. arms={-1:(xyz,(yaw,ax,az)),1:...} stalk sway, doorman, dizzy"""
    x,y,z=p['pos'];t=p.get('t',0.);f=p.get('face',{});bob=p.get('bob',.015*sin(t*2.8))
    with b.pose(x,y+bob,z,yaw=p.get('yaw',0.),ax=p.get('lean',0.),az=p.get('roll',0.),scale=p.get('scale',1.)):
        for s_ in(-1,1):
            for i in range(3):
                run=p.get('run',0.);sw=(.05+.16*run)*sin(t*(4+14*run)+i*2.1+s_);q=p.get('limp',0.)
                k=(s_*(1.02+.06*i),.62-.38*q,.18-.26*i+sw);e=(s_*(1.20+.05*i),.02+max(0,sw)*run*.6,.26-.34*i+sw*1.3);rod(b,(s_*.62,.48,.16-.20*i),k,.15,colL,SKIN,r2=.12);rod(b,k,e,.12,col,SKIN,r2=.035)
        with b.pose(0,.66,0,yaw=p.get('twist',0.)):
            b.put('shell',0,0,0,1,1,1,col,SKIN);b.ball(0,-.14,.10,1.36,.60,.98,colL,SKIN)
            for a_,b_,r in((-.50,.24,.13),(.46,.27,.16),(.62,.10,.09),(-.66,.08,.10)):b.ball(a_,b_+.05,.26-.35*abs(a_)**2,r,r*.7,.08,colL,SKIN)
            l=lids(f);g=f.get('gaze',(0,0));br=f.get('brow',(0,0));wd=f.get('wide',0.);sy=p.get('stalk',0.)
            for i,s_ in enumerate((-1,1)):
                e=V(s_*.27+.10*sy,.66+.03*sin(t*3+s_),.34);rod(b,(s_*.22,.28,.30),e,.13,col,SKIN,r2=.11);b.ball(*e,.40,.42,.36,col,SKIN);eye(b,e[0],e[1],e[2]+.09,1.10,g,l[i],wd,dim(col,.95),br,s_,f.get('happy',1),'2B1650')
            b.put('@'+f.get('mouth','smirk'),0,-.10,.545,.62*f.get('mw',1),.38*f.get('mh',1),.12,'FFFFFF',0,ax=.12)
            if p.get('band'):          # red bandana, tough guy
                for i in range(11):a0=-1.15+i*.23;q=lambda a:(.80*sin(a),.30,.47*cos(a));rod(b,q(a0),q(a0+.23),.13,'E5483A',CLOTH,caps=False)
                for i in range(-2,3):b.ball(.80*sin(i*.42),.30,.47*cos(i*.42)+.055,.05,.05,.02,'FFF0D2',CLOTH)
            if p.get('doorman'):
                with b.pose(0,.98,.22,az=.10):b.cyl(0,.16,0,.62,.24,.56,'B02333',CLOTH);b.ball(0,.05,.26,.60,.05,.34,'2A1420',CLOTH);b.cyl(0,.07,0,.635,.055,.575,GOLD_,METAL);b.cyl(0,.29,0,.66,.05,.60,'B02333',CLOTH)
                for az_ in(.45,-.45):b.b(.50,.18,.36,.30,.085,.05,'F3D9B0',CLOTH,az=az_,yaw=.5)
        A=p.get('arms',{})
        for s_ in(-1,1):
            h,(hy,hx,hz)=A.get(s_,((s_*1.05,.86,.52),(-pi/2-s_*.35,0,.35)));a=(s_*.66,.66,.24);m=(np.array(a)+h)/2+V(s_*.16,-.08,0);rod(b,a,m,.20,colL,SKIN);rod(b,m,h,.18,col,SKIN)
            with b.pose(*h,yaw=hy,ax=hx,az=hz,scale=.82):b.put('pincer',.12,0,0,1,1,1,col,SKIN);b.ball(.02,.04,0,.34,.28,.44,colL,SKIN)
        if p.get('stars'):
            for i in range(5):
                a=t*4+i*2*pi/5;q=V(.52*cos(a),1.72+.05*sin(a*2),.10+.40*sin(a))
                for j in range(5):c=j*2*pi/5+pi/2;rod(b,q,q+V(.10*cos(c),.10*sin(c),0),.055,'FFE23A',1.1,r2=.012)
def lobster(b,p):
    """Lou: a big, broad, bored lobster"""
    q=dict(p);crab(b,q,LOB,'E8604A')
    x,y,z=p['pos'];t=p.get('t',0.)
    with b.pose(x,y,z,yaw=p.get('yaw',0.),scale=p.get('scale',1.)):
        for i in range(5):b.ball(0,.62-.03*i,-.50-.26*i,.92-.10*i,.66-.08*i,.44,LOB if i%2 else 'E8604A',SKIN)
        for s_ in(-1,0,1):b.ball(s_*.26,.40,-1.86,.34,.08,.50,LOB,SKIN,yaw=s_*.5)
        for s_ in(-1,1):
            P=[V(s_*(.34+.5*u),1.0+1.0*u-.5*u*u,.40-1.2*u*u+.04*sin(t*2+u*3)) for u in np.linspace(0,1,8)]
            for a,c in zip(P,P[1:]):rod(b,a,c,.05,LOB,SKIN,caps=False)

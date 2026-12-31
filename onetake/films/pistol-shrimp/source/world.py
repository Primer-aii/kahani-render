"""A bright reef: Penny's cave, coral, kelp and a sunken anchor."""
from rig import *
from math import hypot,radians
SAND='E8CF9A';ROCK='7A6E94'
def coral(b,x,y,z,k,kind,col,seed=0,t=0.):
    with b.pose(x,y,z,yaw=seed*1.7,scale=k):
        if kind==0:        # branching
            def br(p,d,L,r,n):
                q=p+d*L;rod(b,p,q,r,col,SKIN,r2=r*.8)
                if n==0:b.ball(*q,r*1.15,r*1.15,r*1.15,dim(col,1.35),SKIN);return
                for s_ in(-1,1):a=.55*s_+.25*(hsh(seed+n*7+s_)-.5);e=rot(hsh(seed+n)*3,0,a)@d;br(q,unit(e),L*.74,r*.74,n-1)
            br(V(0,0,0),V(0,1,0),.55,.20,3)
        if kind==1:        # brain
            b.ball(0,.16,0,1.1,.90,1.0,col,SKIN)
            for i in range(16):a=i*2.4;h=.15+.75*(i/16);r=sqrt(max(0,1-h*h));b.ball(.5*r*cos(a),.16+.42*h,.46*r*sin(a),.24,.16,.22,dim(col,1.22),SKIN)
        if kind==2:        # tubes
            for i in range(6):a=i*1.05;h=.5+.55*hsh(seed+i);q=(.22*cos(a),0,.22*sin(a));rod(b,q,(q[0]*1.7,h,q[2]*1.7),.21,col,SKIN);b.put('ring',q[0]*1.7,h+.09,q[2]*1.7,.25,.25,.6,dim(col,1.3),SKIN,ax=pi/2);b.cyl(q[0]*1.7,h+.10,q[2]*1.7,.15,.02,.15,dim(col,.35),0)
        if kind==3:        # fan
            for i in range(13):
                a=-1.15+i*.19;L=.95+.12*sin(i*2.);rod(b,(0,.05,0),(L*sin(a),L*cos(a),0),.065,col,SKIN,r2=.03)
            for r in(.45,.68,.88):
                for i in range(12):a=-1.1+i*.183;rod(b,(r*sin(a),r*cos(a),0),(r*sin(a+.183),r*cos(a+.183),0),.035,dim(col,1.2),SKIN,caps=False)
def rock(b,x,y,z,w,h,d,col=ROCK,seed=0):
    b.ball(x,y,z,w,h,d,col,SKIN,yaw=seed);b.ball(x+w*.22,y+h*.10,z+d*.16,w*.6,h*.72,d*.62,dim(col,1.10),SKIN,yaw=seed+1);b.ball(x-w*.24,y-h*.05,z+d*.2,w*.5,h*.6,d*.5,dim(col,.92),SKIN)
CX,CZ=0.,-1.9          # mouth of the cave
def static():
    b=Batch();r=np.random.default_rng(3)
    b.cyl(0,-.10,0,160,.20,160,SAND,0)
    for i in range(60):a=r.uniform(0,2*pi);q=r.uniform(3.2,17);b.ball(q*sin(a),-.06,q*cos(a),r.uniform(1.2,3.4),r.uniform(.22,.5),r.uniform(.8,1.8),dim(SAND,r.uniform(.94,1.05)),0,yaw=a)
    # the cave: an arch of boulders with a round dark door
    b.ball(CX,.85,CZ-1.0,2.0,2.3,1.6,'171430',1.)
    for i in range(13):a=-.25+i*(pi+.5)/12;rock(b,CX+1.35*cos(a),.78+1.22*sin(a),CZ-.45-.12*(i%2),.98,.90,1.0,[ROCK,'8A7BA8','6C6388'][i%3],i)
    rock(b,CX,2.9,CZ-1.6,4.2,1.7,2.6,'6C6388',2);rock(b,CX-2.5,.9,CZ-1.3,2.4,2.6,2.4,ROCK,1);rock(b,CX+2.6,.8,CZ-1.4,2.5,2.2,2.4,'8A7BA8',4)
    b.b(CX,.03,CZ+.75,1.25,.05,.62,'B5533C',CLOTH);b.put('@mat',CX,.075,CZ+.75,1.15,.52,.002,'FFFFFF',0,ax=-pi/2)
    with b.pose(CX+1.55,0,CZ+.75,yaw=-.35):b.cyl(0,.42,0,.09,.84,.09,'C98A50',WOOD);b.ball(0,.95,0,.34,.36,.56,'F58FA8',SKIN);b.b(0,.84,0,.34,.20,.54,'F58FA8',SKIN);b.b(.20,1.02,.10,.03,.22,.05,'E5483A',METAL)
    for s_ in(-1,1):b.ball(CX+s_*1.05,1.18,CZ+.18,.22,.26,.22,'FFE9A0',2.2);rod(b,(CX+s_*1.05,1.32,CZ+.18),(CX+s_*1.12,1.5,CZ-.1),.05,GOLD_,METAL)
    C=['FF6B8A','FFB03A','B06BE0','3FC9B0','FF8A4C','F45FA8','FFE066']
    G=[(-2.7,.0,-.7,1.1,0,0),(-3.5,0,-1.4,1.2,2,1),(2.9,0,-.7,1.0,3,2),(3.7,0,-1.5,1.2,0,4),(-1.75,2.05,-2.2,.7,3,5),(1.4,2.2,-2.5,.8,2,6),(0,3.5,-3.4,1.1,0,3),(-3.9,0,.9,.8,1,3),(5.4,0,-.3,.9,1,0),(-4.8,0,-.4,1.3,3,2),(4.9,0,-.6,1.3,2,5),(2.3,1.6,-2.2,.6,1,1)]
    for i,(x,y,z,k,kd,c) in enumerate(G):coral(b,x,y,z,k,kd,C[c],i)
    for i in range(46):
        a=r.uniform(0,2*pi);q=r.uniform(6.5,18);c=(q*sin(a),0,q*cos(a),r.uniform(.9,2.2),int(r.integers(0,4)),C[int(r.integers(0,7))],i+20);clear=c[2]>1.6 and -6<c[0]<11;clear or coral(b,*c)
    for i in range(22):a=r.uniform(0,2*pi);q=r.uniform(9,24);c=(q*sin(a),.4,q*cos(a),r.uniform(2,5),r.uniform(1.5,6),r.uniform(2,4),['4A6A8E','5A6FA0','4F6488'][i%3],i);(c[2]>1.6 and -7<c[0]<12) or rock(b,*c)
    for i in range(40):a=r.uniform(0,2*pi);q=r.uniform(2.4,8);b.ball(q*sin(a),.03,q*cos(a),.14,.10,.12,['FFF0E0','F5C2B0','C9B8E8'][i%3],SKIN)
    with b.pose(-6.4,.9,-5.2,az=.5,yaw=.5):      # sunken anchor
        rod(b,(0,0,0),(0,3.2,0),.26,'4A5A78',METAL);rod(b,(-.9,2.6,0),(.9,2.6,0),.20,'4A5A78',METAL);b.put('fat',0,3.6,0,.8,.8,.5,'4A5A78',METAL)
        for i in range(10):a=pi+.35+i*(pi-.7)/10;c=a+(pi-.7)/10;rod(b,(1.5*cos(a),1.1+1.3*sin(a),0),(1.5*cos(c),1.1+1.3*sin(c),0),.28,'4A5A78',METAL)
    return b.freeze(True)
def life(b,t):
    """kelp, bubbles and little fish"""
    for i in range(16):
        a=i*2.4;q=5.6+4.5*hsh(i);x,z=q*sin(a),q*cos(a)-2
        if z>2.2 and abs(x)<5:continue
        p=V(x,0,z);n=9;H=3.+3.*hsh(i+9)
        for j in range(n):
            u=(j+1)/n;c=V(x+.45*u*sin(t*.9+u*3+i),H*u,z+.2*u*cos(t*.7+u*2+i));rod(b,p,c,.11,['3E9E6A','58B878'][i%2],SKIN,caps=False);b.ball(*(c+V(.16*(-1)**j,0,0)),.36,.12,.05,['4CB67A','6CCB88'][i%2],SKIN,az=.5*(-1)**j);p=c
    for i in range(30):
        w=(t*(.10+.08*hsh(i))+hsh(i+5))%1;b.ball(-6+12*hsh(i+20)+.1*sin(t*3+i),7*w,-6.5+5*hsh(i+30),*(3*[.05+.09*hsh(i+3)]),'D8FBFF',.55)
    for i in range(14):
        a=t*.18+i*.09+(i//7)*3.;q=6.5+1.2*(i//7)+.5*sin(i*3);x,z=q*sin(a),q*cos(a)-3;y=2.6+.7*sin(i*2.1)+.15*sin(t*2+i)+1.0*(i//7);c=['FFC93A','FF7AA8'][i//7]
        with b.pose(x,y,z,yaw=a+pi/2):b.ball(0,0,0,.11,.24,.42,c,SKIN);b.ball(.05*sin(t*12+i),0,-.27,.03,.24,.18,dim(c,.85),SKIN);[b.ball(s_*.05,.03,.12,.04,.06,.06,'1B1014') for s_ in(-1,1)]

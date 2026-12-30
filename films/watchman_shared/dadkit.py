"""Tools shared by all parts of the film: fast keyed camera, props, flashlight, weather."""
from engine.studio import *
from engine import fx as FXM
import json,os,cairo
from dadcast import *
S_=S
def G(im,x,y,r,col=(1.,.93,.70),k=1.):
    """soft light added on the picture; x,y,r in 1920 units"""
    H,W=im.shape[:2];f=W/1920;x,y,r=x*f,y*f,max(r*f,2);x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r)),int(max(0,y-r)),int(min(H,y+r))
    if x1-x0<2 or y1-y0<2 or k<=.01:return im
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1)**2.2;im=im.copy();q=im[y0:y1,x0:x1].astype('f4')/255;q=1-(1-q)*(1-np.clip(d[...,None]*np.array(col,'f4')*k,0,1));im[y0:y1,x0:x1]=(q*255).astype(np.uint8);return im
# ------------------------------------------------------------------ props
def minar():
    """the old clock tower, 17 m high, foot at the origin, clock looks toward -y"""
    T=Thing();c='#d9b48a';T.box(0,0,0,4.6,4.6,1.2,'#a8927c','plaster',.10);T.box(0,0,1.2,3.8,3.8,9.6,c,'plaster',.08);T.box(0,0,10.6,4.3,4.3,.35,'#f3e3c0',bevel=.06);T.box(0,0,10.95,3.9,3.9,3.5,c,'plaster',.08);T.box(0,0,14.4,4.5,4.5,.30,'#f3e3c0',bevel=.06)
    [T.box(a*2.05,b*2.05,14.7,.30,.30,.70,'#f3e3c0',bevel=.03) for a in(-1,0,1) for b in(-1,0,1) if a or b];[T.box(0,q*2.05,15.1,4.2,.12,.12,'#f3e3c0',bevel=.02) for q in(-1,1)];[T.box(q*2.05,0,15.1,.12,4.2,.12,'#f3e3c0',bevel=.02) for q in(-1,1)]
    T.cyl(0,-1.99,12.7,1.42,.10,'#8a5a3c',axis='y',n=36);T.cyl(0,-2.06,12.7,1.26,.08,'#fff6dc',axis='y',n=36,em=.10)
    for i in range(12):a=i*PI/6;T.box(math.sin(a)*1.05,-2.13,12.66+math.cos(a)*1.05,.09,.03,.09,'#33304a',bevel=0)
    T.box(0,-1.95,0,1.25,.18,2.15,'#6b4630','wood',.03);T.box(0,-1.98,2.15,1.5,.25,.18,'#f3e3c0',bevel=.03);[T.box(0,-2.09-.02*i,1.05+.28*i,1.75,.05,.20,'#b98a55','wood',.02,ry=a) for i,a in enumerate((.42,-.38,.05))];[T.tube([(x+dx*k,-1.915,z-i*k*.6+0*dx) for k,dx in((0,0),(.35,.4),(.7,-.25),(1.1,.35),(1.5,-.1))],.028,'#7d5a44',5) for x,z,i in((-1.3,9.6,1),(1.2,6.6,1.2),(-.9,4.9,1),(1.35,3.0,.9))];T.ball(.42,-2.08,1.05,.06,'#ffcf3a',sub=2);[T.box(0,-1.93,z,.55,.06,1.05,'#3b4a78',bevel=.02) for z in(4.,7.2)];return T
def suiyan(h,m,z=12.7,y=-2.17):
    """hands of the clock"""
    T=Thing();[T.tube([(0,y-.02*i,z),(math.sin(a)*L,y-.02*i,z+math.cos(a)*L)],r,'#33304a',6) for i,(a,L,r) in enumerate((((h%12+m/60)*PI/6,.62,.065),(m*PI/30,.95,.045)))];T.ball(0,y-.03,z,.09,'#33304a',sub=2);return T
def chabi(col='#ffcf3a',kind='sada',L=.62):
    """one big key for close shots, standing in the x-z plane, handle on top"""
    T=Thing();n=26
    if kind=='bat':T.ball(.02,0,.13,.15,'#ffc21a',sub=4,sq=(1.35,.55,.85));T.ball(-.20,0,.20,.07,'#ffc21a',sub=3,sq=(1.3,.6,.7));T.ball(.17,0,.32,.105,'#ffc21a',sub=4,sq=(1,.7,1));T.ball(.30,0,.31,.05,'#ff8a1c',sub=3,sq=(1.4,.8,.55));T.ball(.205,-.066,.35,.020,'#33304a',sub=2);T.ball(.0,-.075,.14,.075,'#e8a80c',sub=3,sq=(1.3,.35,.7))
    elif kind=='dak':T.box(0,0,0,.17,.05,.13,col,bevel=.03);T.box(0,-.028,.05,.09,.01,.03,'#33304a',bevel=0);L=.24
    else:T.tube([(math.cos(a)*.115,0,.115+math.sin(a)*.115) for a in np.linspace(0,2*PI,n)],.030,'#2f7de0' if kind=='neel' else col,9);kind=='neel' and T.ball(0,0,.115,.05,'#2f7de0',sub=3,sq=(1,.5,1))
    T.cyl(0,0,-L,.022,L,col,n=14);[T.box(.055,0,-L+z,w,.035,.045,col,bevel=.006) for z,w in((.0,.10),(.075,.07))];return T
def parchi():
    """the little paper tag"""
    T=Thing();T.box(0,0,-.17,.40,.012,.24,'#fff6dc',bevel=.004);T.cyl(-.15,-.008,-.0,.022,.014,'#c98a4a',axis='y',n=12)
    for r_,z in enumerate((-.02,-.095)):T.tube([(-.10+i*.012,-.010,z+.016*math.sin(i*1.9+r_)+.010*math.sin(i*.8)) for i in range(20 if r_ else 22)],.0055,'#3f6fc4',5)
    return T
def torch(c,r):
    """old flashlight in the hand (hand 'over')"""
    ink=(.135,.02,.40)
    def P(q,co,w=.16):
        c.move_to(q[0][0]*r,q[0][1]*r);[c.line_to(x*r,y*r) for x,y in q[1:]];c.close_path();c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(w*r);c.set_line_join(1);c.stroke()
    P([(-1.6,-.5),(1.5,-.5),(1.5,.5),(-1.6,.5)],(.36,.40,.55));P([(1.5,-.5),(2.6,-1.05),(2.6,1.05),(1.5,.5)],(.55,.60,.75));P([(2.6,-1.05),(3.0,-1.05),(3.0,1.05),(2.6,1.05)],(1.,.93,.55))
def lunch(c,r):
    """the red lunch box, hanging from the hand by its handle (same look as the 3D one)"""
    ink=(.135,.02,.40);c.set_line_join(1)
    c.move_to(-.9*r,-1.1*r);c.curve_to(.5*r,-1.0*r,.5*r,1.0*r,-.9*r,1.1*r);c.set_source_rgb(*ink);c.set_line_width(.42*r);c.stroke()
    for a,b,co in((-1.1,-5.2,(.90,.22,.23)),(-.9,-2.2,(1.,.76,.10))):c.rectangle(b*r,-2.9*r,(a-b)*r,5.8*r);c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.20*r);c.stroke()
def aadha():
    """only the front half of the soup bowl"""
    T=Thing();P=[(.09,0),(.19,.05),(.215,.13)];A=np.linspace(PI,2*PI,19)
    for (r0,z0),(r1,z1) in zip(P,P[1:]):
        for a,b in zip(A,A[1:]):T.add([(r0*math.cos(a),r0*math.sin(a),z0),(r0*math.cos(b),r0*math.sin(b),z0),(r1*math.cos(b),r1*math.sin(b),z1),(r1*math.cos(a),r1*math.sin(a),z1)],[[0,1,2],[0,2,3]],'#ffffff')
    T.tube([(.215*math.cos(a),.215*math.sin(a),.13) for a in A],.010,'#ffffff',6);return T
def nishan(im,tex,cx,cy,w):
    """flat sign on the screen, centre and width in 1920 units"""
    import cv2;H,W=im.shape[:2];f=W/1920;w=int(w*f);h=int(w*tex.shape[0]/tex.shape[1])
    if w<8:return im
    x,y=int(cx*f-w/2),int(cy*f-h/2);q=cv2.resize(tex,(w,h),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:h,0:w];R=h*.30;d=np.hypot(np.maximum(np.abs(xx-w/2+.5)-(w/2-R),0),np.maximum(np.abs(yy-h/2+.5)-(h/2-R),0));m=np.clip(R-d,0,1)[...,None];b=np.clip(d-(R-max(2,h*.05)),0,1)[...,None]*(d>0)[...,None];q=q*(1-b)+255*b
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0:return im
    im=im.copy();s_=np.s_[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-m[s_])+q[s_]*m[s_]).astype(np.uint8);return im
PEHLE=lambda c_,col:(c_[:,1]<.2)&(c_[:,2]>.03)&(c_[:,2]<1.6)                 # furniture in the front half
KHAMBA=lambda c_,col:(c_[:,1]<7.6)&(c_[:,1]>-6)&(np.abs(c_[:,0])<9)&(c_[:,2]>.25)     # flood-light poles in front of the tower
def katora():T=Thing();T.lathe(0,0,0,[(.09,0),(.19,.05),(.21,.12),(.19,.12)],'#ffffff',n=26);T.cyl(0,0,.108,.186,.014,'#ff8f2e',n=26,em=.15);[T.ball(.10*math.cos(i*2.1),.10*math.sin(i*2.1),.122,.022,('#57b53a','#fff0b0','#e5383b')[i%3],sub=2,sq=(1,1,.4)) for i in range(5)];return T
def darwaza(col='#3f8f7a'):
    """a door in a frame, looks toward -y"""
    T=Thing();[T.box(q*.62,0,0,.12,.22,2.25,'#f3e3c0',bevel=.02) for q in(-1,1)];T.box(0,0,2.2,1.40,.24,.14,'#f3e3c0',bevel=.02);T.box(0,.03,0,1.12,.08,2.2,col,'wood',.02);[T.box(0,-.02,z,.80,.03,.75,col,'wood',.02) for z in(.25,1.2)];T.ball(.42,-.06,1.05,.045,'#ffcf3a',sub=2);return T
def sooraj(c1,c2,n=18,R=2.6,em=0.):
    """sunburst wall behind a single object"""
    T=Thing()
    for i in range(n):a,b=i*2*PI/n,(i+1)*2*PI/n;T.add([(0,0,0),(math.sin(a)*R,0,math.cos(a)*R),(math.sin(b)*R,0,math.cos(b)*R)],[[0,2,1],[0,1,2]],(c1,c2)[i%2],em=em)
    return T
def chhatri(ulti=True):
    """umbrella, turned inside out by the wind"""
    T=Thing();R=[(.02,0),(.30,.05),(.56,.17),(.74,.36)] if ulti else [(.74,0),(.56,.19),(.30,.31),(.02,.36)];T.lathe(0,0,.95,R,'#e5383b',n=16);T.lathe(0,0,.955,[(q-.01,z+.012) for q,z in R][::-1],'#c22c30',n=16);T.tube([(0,0,0),(0,0,1.25)],.016,'#4a4668',7);T.tube([(0,0,0),(.03,0,-.05),(.08,0,-.05),(.10,0,.0)],.018,'#8a5a3c',7);return T
def ped():
    """decorated winter tree"""
    T=Thing();T.cyl(0,0,0,.10,.35,'#8a5a3c',n=12);[T.lathe(0,0,.28+i*.42,[(.78-i*.19,0),(.05,.72)],('#2f8a4a','#36994f','#3fa858')[i%3],n=18) for i in range(4)];r=np.random.default_rng(5)
    for i in range(26):h=r.uniform(.35,1.95);a=r.uniform(PI,2*PI);q=max(.05,(.80-.40*(h-.28)));T.ball(math.cos(a)*q,math.sin(a)*q,h,.055,('#ff4d5e','#ffd23a','#6fb7ff','#ffffff')[i%4],sub=2,em=.5)
    T.ball(0,0,2.38,.13,'#ffd23a',sub=3,em=.9);return T
def kabootar():
    T=Thing();c_='#b9bfd6';T.ball(0,0,.16,.13,c_,sub=3,sq=(1.35,1,1));T.ball(.15,0,.31,.08,'#8f98c0',sub=3);T.tube([(.21,0,.31),(.28,0,.295)],.018,'#ff9f43',6);T.tube([(-.13,0,.17),(-.32,0,.14)],.045,'#8f98c0',7);T.ball(.17,-.07,.33,.018,'#120a30',sub=2);[T.tube([(q*.04,0,.05),(q*.04,0,0)],.010,'#ff8a5c',5) for q in(-1,1)];return T
def jahaz():
    """toy plane"""
    T=Thing();T.ball(0,0,0,.16,'#ffffff',sub=4,sq=(2.6,.9,.9));T.box(0,0,-.02,.20,1.0,.035,'#e5383b',bevel=.012);T.box(-.36,0,.05,.12,.36,.03,'#e5383b',bevel=.01);T.box(-.38,0,.06,.13,.03,.20,'#e5383b',bevel=.01);T.ball(.20,0,.07,.085,'#6fb7ff',sub=3,sq=(1.4,.8,.8));T.ball(.42,0,0,.04,'#ffc21a',sub=3);return T
def career():
    """class decoration: chalk plane on the board, paper flags, drawings"""
    T=Thing();y=3.265;W_='#f4fff8';Q=lambda P,w=.014,c_=W_:T.tube([(x,y,z) for x,z in P],w,c_,5)
    Q([(.10,1.62),(.25,1.55),(1.05,1.62),(1.25,1.75),(1.20,1.86),(.95,1.90),(.25,1.84),(.10,1.74),(.10,1.62)]);Q([(.55,1.70),(.30,1.38),(.46,1.36),(.86,1.66)]);Q([(.14,1.80),(.02,2.06),(.16,2.06),(.34,1.85)]);[Q([(x+.045*math.cos(a),1.78+.045*math.sin(a)) for a in np.linspace(0,2*PI,9)],.009) for x in(.5,.68,.86)];Q([(1.42,1.55),(1.62,1.55)],.010);Q([(1.38,1.72),(1.70,1.72)],.010)
    Q([(-1.75+.17*math.cos(a),2.12+.17*math.sin(a)) for a in np.linspace(0,2*PI,16)],.013,'#ffe45c');[Q([(-1.75+.24*math.cos(a),2.12+.24*math.sin(a)),(-1.75+.34*math.cos(a),2.12+.34*math.sin(a))],.011,'#ffe45c') for a in np.arange(8)*PI/4]
    for i in range(23):
        x=-4.1+i*.37;z=2.92-.10*math.sin((i%6)/6*PI);T.add([(x-.12,3.20,z),(x+.12,3.20,z),(x,3.20,z-.25)],[[0,1,2],[0,2,1]],('#e5383b','#ffc21a','#2f7dc0','#57b53a','#ff8fa3')[i%5])
    return T
def macchli():T=Thing();T.ball(0,0,0,.13,'#6fb7e0',sub=3,sq=(1.7,.6,.8));[T.ball(-.27,0,q*.05,.075,'#4a90c4',sub=3,sq=(1.,.35,.9)) for q in(-1,1)];T.ball(0,-.01,.09,.05,'#4a90c4',sub=3,sq=(1.6,.3,.8));T.ball(.13,-.06,.03,.022,'#ffffff',sub=2);T.ball(.14,-.075,.03,.012,'#120a30',sub=2);return T
def kapra():
    """cream cloth with a red border on the dining table: its top is z .645"""
    T=Thing();T.box(-1.4,.1,.60,1.76,1.01,.045,'#fff1d6','cloth',.015);T.box(-1.4,.1,.6455,1.60,.85,.002,'#e5533d',bevel=0);T.box(-1.4,.1,.6465,1.52,.77,.002,'#fff1d6',bevel=0);[T.box(-1.4+x*.881,.1,.50,.012,1.0,.12,'#fff1d6','cloth',0) for x in(-1,1)];T.box(-1.4,.1-.506,.50,1.75,.012,.12,'#fff1d6','cloth',0);T.box(-1.4,.1-.514,.52,1.75,.004,.03,'#e5533d',bevel=0);return T
def cork():
    """pin board with children's drawings, for shots toward the pupils"""
    T=Thing();T.box(0,3.23,1.02,4.7,.05,1.62,'#c98a4a','wood',.02);T.box(0,3.20,1.08,4.5,.03,1.50,'#e9c08a',bevel=0);C_=('#fffdf4','#bfe4ff','#ffd2dd','#fff0b0','#c9f0d0');I=('#e5383b','#2f7dc0','#57b53a','#ffb21f','#7a4bb0')
    for i in range(12):
        x=-1.95+.78*(i%6);z=1.16+.72*(i//6)+.03*math.sin(i*2.3);T.box(x,3.175,z,.60,.012,.56,C_[i%5],bevel=0);k=I[(i*2)%5]
        if i%4==0:T.ball(x,3.165,z+.36,.10,k,sub=3,sq=(1,.1,1));T.box(x,3.165,z+.08,.20,.01,.18,k,bevel=0)
        elif i%4==1:T.box(x,3.165,z+.16,.30,.01,.18,k,bevel=0);[T.ball(x+q*.10,3.16,z+.14,.05,'#33304a',sub=2,sq=(1,.2,1)) for q in(-1,1)]
        elif i%4==2:T.box(x,3.165,z+.10,.26,.01,.20,'#fff6dc',bevel=0);T.tube([(x-.18,3.16,z+.30),(x,3.16,z+.44),(x+.18,3.16,z+.30)],.018,k,5)
        else:[T.ball(x+.10*math.cos(a),3.165,z+.28+.10*math.sin(a),.05,k,sub=2,sq=(1,.2,1)) for a in np.arange(5)*2*PI/5];T.ball(x,3.16,z+.28,.05,'#ffe45c',sub=2,sq=(1,.2,1))
        T.ball(x,3.16,z+.53,.022,I[i%5],sub=2)
    for i in range(23):
        x=-4.1+i*.37;z=2.92-.10*math.sin((i%6)/6*PI);T.add([(x-.12,3.20,z),(x+.12,3.20,z),(x,3.20,z-.25)],[[0,1,2],[0,2,1]],('#e5383b','#ffc21a','#2f7dc0','#57b53a','#ff8fa3')[i%5])
    return T
def alarm(h=11,m=0):
    """alarm clock, foot at the origin, looks toward -y"""
    T=Thing();T.cyl(0,.03,.17,.145,.10,'#e5383b',axis='y',n=32);T.cyl(0,-.03,.17,.122,.03,'#fffdf4',axis='y',n=32,em=.25);[T.ball(q*.09,.03,.315,.055,'#ffc21a',sub=3,sq=(1,.8,.7)) for q in(-1,1)];[T.tube([(q*.08,.03,.06),(q*.11,.03,0)],.014,'#33304a',6) for q in(-1,1)];T.tube([(0,.03,.30),(0,.03,.36)],.010,'#33304a',6)
    for i in range(12):a=i*PI/6;T.box(math.sin(a)*.100,-.050,.17+math.cos(a)*.100-.006,.010,.006,.012,'#33304a',bevel=0)
    for a,L,w in(((h%12+m/60)*PI/6,.062,.0075),(m*PI/30,.092,.005)):T.tube([(0,-.055,.17),(math.sin(a)*L,-.055,.17+math.cos(a)*L)],w,'#33304a',6)
    return T
def palna():
    """baby bed: bars, foot at the origin, 1.0 wide"""
    T=Thing();c_='#ffd9a0';T.box(0,0,.30,1.0,.60,.12,'#dff1ff','cloth',.04);[T.box(0,q*.31,z,1.06,.05,.05,c_,bevel=.02) for q in(-1,1) for z in(.24,.72)];[T.box(q*.52,0,z,.05,.62,.05,c_,bevel=.02) for q in(-1,1) for z in(.24,.72)];[T.tube([(-.5+i*.125,q*.31,.24),(-.5+i*.125,q*.31,.74)],.016,'#fff6e8',7) for i in range(9) for q in(-1,1)];[T.box(a*.52,b*.31,0,.06,.06,.80,c_,bevel=.02) for a in(-1,1) for b in(-1,1)];return T
def patloon():
    """a pair of trousers hung over an edge, top at the origin"""
    T=Thing();c_='#6f97d8';T.box(0,0,-.10,.34,.10,.12,c_,'cloth',.03);T.box(0,-.01,-.03,.36,.115,.045,'#5a3524',bevel=.01);T.box(0,-.07,-.03,.06,.02,.05,'#ffcf3a',bevel=.008);[T.box(q*.09,0,-.62,.15,.10,.54,c_,'cloth',.04) for q in(-1,1)];return T
def botan(text='SUBSCRIBE',col=(230,43,43)):
    """a red button picture"""
    import cv2;im=np.full((150,560,3),col,np.uint8);w=cv2.getTextSize(text,0,2.3,9)[0][0];cv2.putText(im,text,((560-w)//2,100),0,2.3,(255,255,255),9,cv2.LINE_AA);return im
def roshni(im,a,b,wa,wb,k=.75,col=(1.,.93,.66)):
    """flashlight beam on the picture from a to b (1920 units), widths wa..wb"""
    H,W=im.shape[:2];f=W/1920;yy,xx=np.mgrid[0:H,0:W].astype('f4');ax,ay,bx,by=(v*f for v in(*a,*b));dx,dy=bx-ax,by-ay;L=max(math.hypot(dx,dy),1.);u=((xx-ax)*dx+(yy-ay)*dy)/L/L;v=np.abs((xx-ax)*dy-(yy-ay)*dx)/L;w=(wa+(wb-wa)*np.clip(u,0,1))*f/2
    m=np.clip(1.15-v/w,0,1)**1.3*np.clip(u*14,0,1)*np.clip((1.04-u)*9,0,1)*(1-.55*np.clip(u,0,1))*k;q=im.astype('f4')/255;return ((1-(1-q)*(1-np.clip(m[...,None]*np.array(col,'f4'),0,1)))*255).astype(np.uint8)
# ------------------------------------------------------------------ camera
def c(p,az,d,h=1.15,z=1.25,fov=48,roll=0.):
    a=math.radians(az);return((p[0]+d*math.sin(a),p[1]-d*math.cos(a),h),(p[0],p[1],z),fov,roll)
def own(p,h,right,fwd,z):
    """a point beside a person, in his own axes"""
    return np.array([p[0]+math.cos(h)*right-math.sin(h)*fwd,p[1]+math.sin(h)*right+math.cos(h)*fwd,(p[2] if len(p)>2 else 0)+z])
class Base(Film):
    SWING=.17;part=1
    def people(s):
        s.ring=keyring();s.kapra=kapra();s.minar=minar();s.taal=suiyan(9,20);return cast()
    def view(s,keys,t):
        i=max([j for j,k in enumerate(keys) if t>=k[0]-1e-6] or [0]);A=lambda k,u:(np.array(k[1][0],float)+(np.array(k[1][1],float)-np.array(k[1][0],float))*min(.20,.055*u),np.array(k[1][1],float),k[1][2],k[1][3]);a=A(keys[i],t-keys[i][0])
        if i==0:return a,0.,0.,0.
        u=(t-keys[i][0])/s.SWING
        if u>=1:return a,0.,0.,0.
        o=A(keys[i-1],keys[i][0]-keys[i-1][0]);k=float(E3(u));m=tuple(x+(y-x)*k for x,y in zip(o,a));d0,d1=o[1]-o[0],a[1]-a[0];tr=abs((math.atan2(d1[0],d1[1])-math.atan2(d0[0],d0[1])+PI)%(2*PI)-PI);return m,math.sin(PI*u),tr*1.1+abs(a[0][0]-o[0][0])*.15,np.linalg.norm(d0)/np.linalg.norm(d1)-1
    def go(s,t,W,H,place,light,keys,actors,props=(),shake_=0.,free=False,**k):
        props=list(props)+([s.kapra.at()] if place=='ghar' else []);cm,mv,w,z=s.view(keys,t);cm=cm if free else s.fit(cm,actors,W,H);cm=(cm[0]+shake(t,shake_),*cm[1:]) if shake_ else cm
        im=s.scene(place,cm,light,actors,props=[p for p in props if p is not None],W=W,H=H,**k)
        if mv>.02:
            if w>.05:im=FXM.lineblur(im,0.,W*min(.08,.05*w+.01)*mv)
            if abs(z)>.12:im=FXM.zoomblur(im,W*.5,H*.45,min(.09,abs(z)*.07)*mv)
        return im
    def fit(s,cm,actors,W,H):
        """hats and curls stay inside the picture"""
        e,l,fv,ro=np.array(cm[0],float),np.array(cm[1],float),cm[2],cm[3]
        for _ in range(24):
            C_=cam(e,l,fv,W,H,roll=ro);B=[]
            for a in actors[:3]:
                x,t0,b,r_,z=s.head_box(C_,a);x=x/W if x>3 else x
                if r_>0 and r_>.09 and .06<x<.94 and b>.18 and t0<.8:
                    hk={'hat':.56,'oon':.50,'cap':.25,'topi':.7}.get(s.T[a[0]].hat,.17 if s.T[a[0]].hair in('kuch_nahi','spiky','afro','juda') else .05);B.append((r_,t0-hk*r_,b,z,2*r_+hk*r_))
            if not B:break
            q=max(B,key=lambda v:v[0]);v=e-l
            if q[4]>.9005:e=e+v/np.linalg.norm(v)*q[3]*(q[4]/.90-1);continue
            tp=min(p[1] for p in B if p[0]>q[0]*.6)
            up=min(.030-tp,1.12-q[2])
            if tp<.025 and up>.003:l=l+[0,0,up*H/C_['F']*np.linalg.norm(v)*1.03]
            else:break
        return e,l,fv,ro
    def m(s,i):return s.mouth(s.now,i)
    def belt(s,p,h,t=0.,k=1.,size=1.04,sw=.10,z=.86):
        """the key ring on dad's belt"""
        return s.ring.at(own(p,h,.23*size,.25*size,z),Rz(h-PI)@Ry(sw*S_(t*4.2))@Rx(.05*S_(t*3)),k)
    def pant(s,t,q=None,k=1.):
        """holds his pants up"""
        w=.02*S_(t*7)*k;return {**(q or khada(t)),'hL':dict(p=(-.20,.16,.74+w),hand='fist',dir=(.5,.2,-.3),z='top'),'hR':dict(p=(.20,.16,.74-w),hand='fist',dir=(-.5,.2,-.3),z='top')}
def talk(m,rest='line'):return dict(mouth='talk' if m>.08 else rest,k=m)
def barish(t,n=60,snow=False,box=(-4,4,-1.1,2),z=4.2,seed=1):
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        x,y,p=r.uniform(box[0],box[1]),r.uniform(box[2],box[3]),r.uniform(0,z);v=1.1 if snow else 8.;zz=(p-v*t)%z
        L.append(((x+(.25*S_(t*1.5+i) if snow else 0),y,zz),(.045,.045,.045) if snow else (.012,.012,.34),(0,0,.1*i)))
    return tukde(L,('#ffffff','#eaf2ff') if snow else ('#9fc4f0','#b9d6f7'))
def puff(L,col='#ffffff'):
    T=Thing();[T.ball(*p,max(q,.004),col,sub=3) for p,q in L if q>.004];return T.at() if T.V else None
def dhuan(p,t,n=10,col='#cfcad6'):return puff([((p[0]+.22*S_(i*2.1+t),p[1]+.12*C(i*1.7),p[2]+(i*.13+t*.55)%1.0),.07+.10*((i*.13+t*.55)%1.0)) for i in range(n)],col)
def setup_lines(folder):
    J=json.load(open(os.path.join(folder,'awaaz.json')));L=J['lines'];Wd={}
    for i,w,a,b in J['words']:Wd.setdefault(i,[]).append((w.lower().strip('.,!?…"\''),a))
    def at(q,o=0.):return L[q][0]+o
    def wt(q,w,n=1,o=0.):
        """time of the n-th word w in line q"""
        z=[a for x,a in Wd[q] if x==w];return z[n-1]+o
    return at,wt,L

NIGHT=lambda **k:look('raat',**{'expo':1.26,**k})
GR=lambda **k:look('ghar_raat',**{'expo':1.18,**k})
AAGE=lambda c_,col:(c_[:,1]<1.98)&(c_[:,1]>-3.1)&(c_[:,2]>.05)&(np.abs(c_[:,0])<4.2)&(c_[:,2]<1.6)          # class seen from the board side: no desks in front
KONA=lambda c_,col:(c_[:,1]<1.98)&(c_[:,1]>-3.1)&(c_[:,2]>.05)&(c_[:,0]>1.5)&(c_[:,0]<4.2)&(c_[:,2]<1.6)
MEZ=lambda c_,col:((c_[:,1]<-.33)&(c_[:,1]>-1.1)&(c_[:,2]>.03)&(c_[:,2]<1.05)&(c_[:,0]>-2.4)&(c_[:,0]<-.45)&~((c_[:,2]>.50)&(c_[:,2]<.625)&(c_[:,1]>-.385)))|((np.hypot(c_[:,0]+1.4,c_[:,1]-.1)<.27)&(c_[:,2]>.625)&(c_[:,2]<.90))   # dining table without front chairs and fruit
def likhai(lines,W=900,H=520,seed=3,paper=(214,246,255)):
    """a small note in shaky handwriting -> picture"""
    import cv2;im=np.full((H,W,3),paper[::-1],np.uint8);[cv2.line(im,(40,y),(W-40,y),(205,190,170)[::-1],2,cv2.LINE_AA) for y in range(150,H,150)]
    ly=np.full((H,W),255,np.uint8)
    for i,t in enumerate(lines):
        sc=4.2;w=cv2.getTextSize(t,cv2.FONT_HERSHEY_SCRIPT_COMPLEX,sc,9)[0][0];sc*=min(1,(W-130)/w);w=cv2.getTextSize(t,cv2.FONT_HERSHEY_SCRIPT_COMPLEX,sc,9)[0][0];cv2.putText(ly,t,((W-w)//2+20,205+i*205),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,sc,0,9,cv2.LINE_AA)
    yy,xx=np.mgrid[0:H,0:W].astype('f4');ly=cv2.remap(ly,xx+5*np.sin(yy/13+seed)+2.5*np.sin(yy/6),yy+11*np.sin(xx/47+seed)+4.5*np.sin(xx/11),cv2.INTER_LINEAR,borderValue=255);a=(255-ly.astype('f4'))[...,None]/255;return (im*(1-a)+np.array((52,70,150))*a).astype(np.uint8)
def chipka(s,im,tex,P3,shade=1.):
    """puts a flat picture on a 3D rectangle (corners: top-left, top-right, bottom-right, bottom-left as seen)"""
    import cv2;H,W=im.shape[:2];h,w=tex.shape[:2];D=np.float32([[x*W/1920,y*W/1920] for x,y in(s.px(p) for p in P3)]);M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),D);q=cv2.warpPerspective(tex,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR).astype('f4')[...,None]/255;return (im*(1-m)+q*shade*m).clip(0,255).astype(np.uint8)

# ---------------------------------------------------------------- one family of eyes for the whole film
# Same solid ink oval in every mood. Shock = the same oval, bigger, with a bigger light; bored / smug / angry = the same oval under a lid.
import engine.toon as _T
_eye0=_T.draw_eye
def _eye(p,kind,sg,R,look,lash,blink=0.,o=1.):
    if kind not in('dot','big','wide','half','angry') or blink>.75:return _eye0(p,kind,sg,R,look,lash,blink,o)
    c=p.c;L=.030*R;w,h=.158*R,.215*R;lx,ly=look[0]*.05*R,look[1]*.05*R;k=1.12 if kind=='wide' else 1.;lid=kind in('half','angry');t=(-.34*sg if kind=='angry' else .05*sg) if lid else 0.;y0=-h*.30
    c.save()
    if lid:c.rotate(t);c.rectangle(-w*3,y0,w*6,h*4);c.clip();c.rotate(-t);ly*=.4
    c.save();c.translate(lx,ly);c.scale(w*k,h*k*(1-blink*.8));c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*p.ink);c.fill()
    for x,y,q in((-.045,-.085,.044),(.050,.080,.022)):c.arc(x*R*k+lx*1.1,(y*R*k+(.075*R if lid and y<0 else 0))*(1-blink*.8)+ly*1.1,q*R*k,0,7);c.set_source_rgb(1,1,1);c.fill()
    c.restore();c.set_source_rgb(*p.ink)
    if lid:c.save();c.rotate(t);c.set_line_width(L*2.1);c.move_to(-w*1.25,y0);c.line_to(w*1.25,y0);c.stroke();c.restore()
    if lash:
        for a in(.2,.55):c.move_to(sg*w*(.92+.1*a)+lx,-h*(.55-.45*a)+ly);c.line_to(sg*w*(1.36+.1*a)+lx,-h*(.82-.45*a)+ly);c.set_line_width(L);c.stroke()
_T.draw_eye=_eye

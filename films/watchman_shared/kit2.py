"""more props for parts 2 to 5"""
from dadkit import *
import cv2
import engine.toon as _T2
_leg0=Toon.leg
def _leg(s,p,T,sd):
    """a person with moza='L' or 'R' wears only a sock on that foot"""
    if getattr(s,'moza',None)!=sd:return _leg0(s,p,T,sd)
    a,b=s.shc,s.sh2;s.shc=s.sh2=hx('#ff5a6e')
    try:return _leg0(s,p,T,sd)
    finally:s.shc,s.sh2=a,b
Toon.leg=_leg
def cast2():
    P=cast();P['leom']=Toon('leom',size=.84);P['leom'].moza='L'
    P['leoq']=P['leom'];P['baby']=Toon('baby',size=.36,head=1.4,hair='spiky',hair_col='#3a1f14',top='sweater',top_col='#8fe0b8',trim='#ffffff',bottom='pyjama',bottom_col='#8fe0b8')
    P['mum2']=Toon('mum2',hair='kuch_nahi',top='tshirt',top_col='#ffc21a',bottom='pyjama',bottom_col='#e58fb1',lash=True)
    P['leop']=Toon('leop',size=.84,top='shirt',top_col='#ffb84d',pattern='dhari_khadi',pat_col='#ffffff',bottom='pyjama',bottom_col='#ffb84d');return P
def joota():
    """Leo's shoe, foot at the origin, points toward -x"""
    T=Thing();T.box(0,0,0,.30,.125,.035,'#2a8fa3',bevel=.015);T.ball(-.075,0,.065,.075,'#ffffff',sub=3,sq=(1.15,.82,.72));T.box(.055,0,.03,.17,.115,.085,'#ffffff',bevel=.03);T.cyl(.075,0,.10,.055,.045,'#ffffff',n=18);T.cyl(.075,0,.135,.044,.012,'#33304a',n=18);[T.tube([(-.05+i*.035,-.045,.115+.004*i),(-.03+i*.035,.045,.115+.004*i)],.007,'#2a8fa3',5) for i in range(3)];return T
def thaila():
    """big black bag, knot at the origin, hangs down"""
    T=Thing();T.ball(0,0,-.34,.27,'#3b3654',sub=4,sq=(1.,.85,1.05),rough=.05);T.ball(.10,-.04,-.42,.20,'#443e60',sub=3,sq=(1,.9,1));T.lathe(0,0,-.13,[(.13,0),(.045,.09),(.075,.17)],'#4a4468',n=16);T.tube([(-.045,0,-.035),(.045,0,-.035)],.03,'#6a6390',8);[T.tube([(-.10+i*.09,-.215+.02*abs(i-1),-.22),(-.13+i*.11,-.235,-.40)],.008,'#6a6390',5) for i in range(3)];return T
def durbeen(c,r):
    """binoculars in the hands"""
    ink=(.135,.02,.40);c.set_line_join(1)
    for q in(-1,1):
        c.rectangle(-.5*r,q*1.05*r-.75*r,3.2*r,1.5*r);c.set_source_rgb(.20,.19,.30);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.2*r);c.stroke();c.rectangle(2.5*r,q*1.05*r-.95*r,.7*r,1.9*r);c.set_source_rgb(.36,.72,.92);c.fill_preserve();c.set_source_rgb(*ink);c.stroke()
def durbeen3():
    T=Thing();[(T.cyl(q*.075,.0,0,.055,.17,'#33304a',axis='y',n=20,bevel=.01),T.cyl(q*.075,-.095,0,.066,.03,'#4a4668',axis='y',n=20),T.cyl(q*.075,-.113,0,.052,.012,'#8fd8ff',axis='y',n=20,em=.4)) for q in(-1,1)];T.box(0,0,-.02,.08,.07,.04,'#4a4668',bevel=.01);return T
def sandwich():
    """thick square sandwich, centre at the origin"""
    T=Thing();T.box(0,0,-.115,.34,.26,.065,'#e8b56a',bevel=.02);T.box(0,0,-.050,.38,.30,.028,'#7bc950',bevel=.01);T.box(0,0,-.022,.35,.27,.030,'#e5383b',bevel=.01);T.box(0,0,.008,.37,.29,.022,'#ffd23a',bevel=.006);T.box(0,0,.030,.34,.26,.075,'#e8b56a',bevel=.03);T.box(0,0,.098,.29,.21,.012,'#f6d9a0',bevel=.005);return T
def copy(lines=4,fill=0):
    """Maya's notebook, standing, seen from -y"""
    T=Thing();T.box(0,.012,0,.34,.018,.44,'#8e5fc0',bevel=.008);T.box(0,0,.012,.31,.012,.415,'#fffdf4',bevel=0);[T.tube([(-.12+i*.06,-.012,.43),(-.12+i*.06,.02,.455),(-.12+i*.06,.03,.42)],.006,'#cfd6e2',5) for i in range(5)];[T.box(0,-.009,.06+.075*i,.25,.004,.010,'#b9b2d6',bevel=0) for i in range(lines)];return T
def cat_(col='#8d93a8',shut=False):
    """Kevin: fat grey cat, foot at the origin, looks toward -y"""
    T=Thing();d='#6b7089';T.ball(0,.05,.20,.21,col,sub=4,sq=(1.05,.95,1.));T.ball(0,-.11,.17,.13,'#f3f0fa',sub=3,sq=(.95,.55,1.05));T.ball(0,-.06,.47,.175,col,sub=4,sq=(1.12,.95,.92))
    for q in(-1,1):
        T.lathe(q*.115,-.05,.585,[(.062,0),(.03,.08),(0,.12)],col,n=12);T.ball(q*.09,-.20,.045,.055,'#f3f0fa',sub=3,sq=(1,1.3,.75));T.ball(q*.072,-.205,.49,.046,'#e8d24a',sub=3,sq=(1,.5,1));T.ball(q*.072,-.226,.485,.026,'#1a1030',sub=3,sq=(.75,.4,1));T.box(q*.072,-.215,.505,.105,.045,.035,d,bevel=.012,ry=0);[T.tube([(q*.06,-.215,.425+.012*k),(q*.24,-.20,.41+.03*k)],.004,'#ffffff',4) for k in(-1,0,1)]
    T.ball(0,-.225,.445,.020,'#ff8fa3',sub=2,sq=(1.3,.7,.8));T.tube([(-.035,-.222,.40),(0,-.226,.412),(.035,-.222,.40)],.006,'#33304a',5);[T.box((i-1)*.07,-.06,.625-.012*abs(i-1),.022,.14,.02,d,bevel=.006) for i in range(3)];T.tube([(.15,.14,.10),(.33,.16,.14),(.38,.12,.30),(.32,.10,.42)],.042,col,9);T.cyl(0,-.06,.335,.115,.035,'#e5383b',n=20);T.ball(0,-.175,.33,.028,'#ffcf3a',sub=2);return T
def bowl():
    """goldfish bowl, foot at the origin"""
    T=Thing();T.cyl(0,0,0,.10,.02,'#dff3ff',n=22);T.ball(0,0,.155,.155,'#9fdcf6',sub=4,sq=(1,1,.92),em=.10);T.tube([(math.cos(a)*.105,math.sin(a)*.105,.275) for a in np.linspace(0,2*PI,25)],.010,'#ffffff',6);T.ball(-.06,-.125,.21,.018,'#ffffff',sub=2,em=.5);[T.ball((i-1.5)*.036,-.118,.050+.01*(i%2),.016,('#ffc21a','#ff8fa3')[i%2],sub=2) for i in range(4)];return T
def sunehri():
    T=Thing();T.ball(0,0,0,.045,'#ff8a2a',sub=3,sq=(1.35,.6,.9),em=.15);[T.ball(-.058,0,q*.018,.028,'#ffb52e',sub=2,sq=(1,.35,.8),em=.15) for q in(-1,1)];T.ball(.035,-.026,.012,.010,'#ffffff',sub=2);T.ball(.038,-.034,.012,.006,'#1a1030',sub=1);return T
def balb(on=True):
    """light bulb, its screw at the origin, hangs down"""
    T=Thing();T.cyl(0,0,-.05,.030,.06,'#b8c4d6',n=16);T.ball(0,0,-.12,.075,'#fff3b8' if on else '#c9c4d6',sub=4,sq=(1,1,1.1),em=1.6 if on else 0.);return T
def tv():
    """small television, foot at the origin; screen corners x +-.40, z .10..58, y=-.105"""
    T=Thing();T.box(0,0,.06,.92,.16,.56,'#33304a',bevel=.03);T.box(0,-.085,.10,.80,.012,.48,'#12182e',bevel=0);T.box(0,0,0,.40,.20,.06,'#4a4668',bevel=.015);[T.tube([(0,.02,.62),(q*.20,.04,.86)],.008,'#cfd6e2',5) for q in(-1,1)];return T
def sofa():
    T=Thing();c_='#3f8fae';d='#347a96';T.box(0,0,.17,1.9,.80,.22,c_,'cloth',.07);T.box(0,.33,.30,1.9,.22,.62,c_,'cloth',.09);[T.box(q*.90,0,.17,.22,.82,.48,d,'cloth',.08) for q in(-1,1)];[T.box(q*.40,-.04,.37,.76,.62,.14,'#4fa6c6','cloth',.06) for q in(-1,1)];[T.cyl(a*.82,b*.30,0,.035,.18,'#5a3524',n=12) for a in(-1,1) for b in(-1,1)];return T
def jhari(n=9,w=2.6,seed=2):
    """a wide bush, foot at the origin, hides whoever lies behind it"""
    T=Thing();r=np.random.default_rng(seed);C_=('#3f9e3a','#57b53a','#4aa83c','#2f8a38')
    for i in range(n*3):x=(i/(n*3-1)-.5)*w;T.ball(x+r.uniform(-.05,.05),r.uniform(-.14,.14),.18+.20*r.uniform(0,1)*(1-abs(x)/w*1.0),r.uniform(.17,.25),C_[i%4],sub=3,rough=.10)
    for i in range(14):T.ball(r.uniform(-w/2,w/2),-.36,r.uniform(.12,.46),.028,('#ffffff','#ffd23a','#ff8fa3')[i%3],sub=2)
    return T
def chhota_ped(cols=('#3f9e3a','#57b53a','#4aa83c')):
    """a tree with a strong low branch at z=1.95 to the right, foot at the origin"""
    T=Thing();b='#a56a42';T.cyl(0,0,0,.19,2.9,b,n=14,r2=.13);T.tube([(0,0,1.70),(.45,0,1.93),(1.15,0,1.99),(1.85,0,2.12)],.095,b,10);[T.ball(1.95+.16*math.cos(i*2.1),.16*math.sin(i*2.1),2.24+.07*(i%2),.17,cols[i%3],sub=3,rough=.12) for i in range(4)];T.tube([(0,0,1.9),(-.65,.05,2.9)],.07,b,9);T.tube([(0,0,2.5),(.25,.1,3.4)],.08,b,9);r=np.random.default_rng(4)
    for i in range(17):a=i*2.4;q=.35+.75*(i/17);T.ball(math.cos(a)*q*1.05-.1,math.sin(a)*q*.7+.15,3.62+.5*math.sin(i*1.7)*.8,.46-.10*(i/17),cols[i%3],sub=3,rough=.12)
    return T
def aag(t):
    T=Thing();[T.lathe(-.32+i*.13,2.22,.99,[(.075,0),(.085,.10),(.0,.26+.10*math.sin(t*13+i*2.2))],('#ff8a2a','#ffc21a','#ff5a2e')[i%3],n=10,em=1.1) for i in range(6)];return T.at()
def gate_door(col='#c8643c',no=None):
    """a front door with frame and dark inside; hinge right. at() puts the frame, leaf(o) the leaf"""
    F=Thing();F.box(0,.03,0,.98,.02,2.05,'#1a1030',bevel=0);[F.box(q*.56,0,0,.14,.16,2.12,'#fff1d6','plaster',.02) for q in(-1,1)];F.box(0,0,2.06,1.26,.16,.14,'#fff1d6','plaster',.02);F.box(0,-.16,-.01,1.3,.40,.07,'#e9dcc6','plaster',.02)
    L=Thing();L.box(-.48,0,.02,.95,.05,2.03,col,'wood',.015);[L.box(-.48+q*.22,-.03,z,.32,.02,h,_dk2(col),bevel=.012) for q in(-1,1) for z,h in((.18,.72),(1.08,.80))];L.ball(-.86,-.06,.98,.040,'#ffcf3a',sub=3);return F,L
def _dk2(c_,k=.82):h=c_.lstrip('#');return '#'+''.join('%02x'%int(int(h[i:i+2],16)*k) for i in(0,2,4))
# ---------------------------------------------------------------- pictures on the screen
def likho_(im,text,x,y,h,col=(255,255,255),anchor='m',thick=None):
    """clean text on a picture, sizes in the picture's own pixels"""
    sc=h/22.;th=thick or max(1,int(h/9));w=cv2.getTextSize(text,0,sc,th)[0][0];x=int(x-(w/2 if anchor=='m' else 0));cv2.putText(im,text,(x,int(y+h*.36)),0,sc,col,th,cv2.LINE_AA);return w
def news_bar(im,kicker,title,t=1.):
    """lower third of the television news"""
    H,W=im.shape[:2];f=W/1920;u=float(E3(t/.30));im=im.copy();x0=int(-1900*f*(1-u));a,b=int(800*f),int(1000*f)
    cv2.rectangle(im,(x0+int(90*f),a),(x0+int(560*f),a+int(70*f)),(214,40,60),-1);cv2.rectangle(im,(x0+int(90*f),a+int(70*f)),(x0+int(1830*f),b),(250,250,255),-1);cv2.rectangle(im,(x0+int(90*f),b),(x0+int(1830*f),b+int(14*f)),(255,194,26),-1)
    likho_(im,kicker,x0+int(325*f),a+int(36*f),40*f);likho_(im,title,x0+int(125*f),a+int(136*f),70*f,(34,30,74),'l');return im
def cctv(im,t,name='CAM 07'):
    """security camera picture"""
    H,W=im.shape[:2];f=W/1920;g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY).astype('f4');g=(g-60)*1.35+70;q=np.stack([g*.78,g*1.02,g*.92],-1);q*=(.86+.14*((np.arange(H)//max(2,int(4*f)))%2))[:,None,None];y=int((t*.35%1.)*H);q[y:y+int(46*f)]*=1.18;r=np.random.default_rng(int(t*30));q+=r.normal(0,5,(H,W,1));yy,xx=np.mgrid[0:H,0:W];q*=(1.08-.42*(((xx/W-.5)**2+(yy/H-.5)**2)*2)[...,None]);q=q.clip(0,255).astype(np.uint8)
    likho_(q,name,70*f,70*f,40*f,(235,255,245),'l');likho_(q,'02:14:%02d'%(8+int(t)),W-330*f,70*f,40*f,(235,255,245),'l')
    if int(t*2)%2==0:cv2.circle(q,(int(1500*f),int(72*f)),int(15*f),(235,50,60),-1,cv2.LINE_AA)
    return q
def silhouette_card(W=640,H=292,text='KEY MAN'):
    """news picture: a dark figure with hat and keys"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(38,60,130);yy,xx=np.mgrid[0:H,0:W];im[((np.arctan2(yy-H*.5,xx-W*.30)*9/PI).astype(int)%2)==0]=(52,80,160);cx,cy=int(W*.30),int(H*.47);k=(16,12,34);cv2.circle(im,(cx,cy),int(H*.21),k,-1,cv2.LINE_AA);cv2.ellipse(im,(cx,cy-int(H*.13)),(int(H*.33),int(H*.06)),0,0,360,k,-1,cv2.LINE_AA);cv2.rectangle(im,(cx-int(H*.16),cy-int(H*.33)),(cx+int(H*.16),cy-int(H*.13)),k,-1);cv2.ellipse(im,(cx,H+10),(int(H*.34),int(H*.34)),0,180,360,k,-1,cv2.LINE_AA)
    cv2.putText(im,'?',(cx-int(H*.075),cy+int(H*.10)),0,H/115,(255,194,26),max(3,H//32),cv2.LINE_AA);likho_(im,text.split()[0],W*.72,H*.36,H*.26,(255,255,255));likho_(im,text.split()[-1],W*.72,H*.68,H*.26,(255,194,26));return im
def eye_card(W=300,H=220):
    """logo of Crane's company: a camera eye"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(24,34,66);c0=(W//2,H//2);[cv2.circle(im,c0,int(r),c_,-1,cv2.LINE_AA) for r,c_ in((H*.36,(111,216,255)),(H*.30,(24,34,66)),(H*.20,(111,216,255)),(H*.10,(255,255,255)))];return im
def split3(ims,W,H,k):
    """three slanted panels side by side; k = 0..3 how many have slid in"""
    out=(cv2.GaussianBlur(ims[0],(0,0),W/50)*np.array([.42,.40,.62])).astype(np.uint8) if ims and ims[0] is not None else np.full((H,W,3),(34,26,74),np.uint8);g=int(W*.006);sl=int(W*.05)
    for i,im in enumerate(ims):
        u=float(E3(min(max(k-i,0),1)))
        if u<=0 or im is None:continue
        x0=i*W/3;dy=int((1-u)*H*(1 if i%2 else -1));P=np.array([[x0+(sl if i else -sl),0],[x0+W/3+sl,0],[x0+W/3-sl,H],[x0-sl,H]],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P+np.array([0,dy])],255,cv2.LINE_AA);lay=np.zeros_like(out);cx=int(x0+W/6-W/2);M=np.float32([[1,0,cx],[0,1,dy]]);lay=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE);a=m[...,None].astype('f4')/255;out=(out*(1-a)+lay*a).astype(np.uint8);cv2.polylines(out,[P+np.array([0,dy])],True,(255,255,255),g,cv2.LINE_AA)
    return out
# ---------------------------------------------------------------- common base for parts 2 to 5
class Base2(Base):
    TW=(0,10.);U=np.array([0,3.1,.12]);WIN=(1.07,5.0,4.50);BD=(-2.10,1.62,.50);HD=(2.87,4.02)
    def people(s):
        super().people();s.kw=chabi('#ffd257');s.kn=chabi('#cfd6e2','neel');s.kd=chabi('#d9a566','dak');s.kb=chabi('#ffc21a','bat');s.kr=chabi('#ff5a6e');s.jh=jhari();s.bag=thaila();s.cat=cat_();s.shoe=joota();s.bowl2=bowl();s.fishy=sunehri();s.tv=tv();s.sofa=sofa();s.sw=sandwich();s.cop=copy();s.db=durbeen3();s.gates={};s._gh={};return cast2()
    def tow(s):return [s.minar.at((*s.TW,0)),s.taal.at((*s.TW,0))]
    def quilt(s,col='#5f7fb8',dy=0.,dz=0.):
        k='_q'+col
        if not hasattr(s,k):q=Thing();q.box(0,0,0,1.44,1.05,.24,col,'cloth',.10);q.box(0,.50,.17,1.45,.20,.09,'#ffffff','cloth',.04);setattr(s,k,q)
        return getattr(s,k).at((-2.1,.86+dy,.50+dz))
    def ghari(s,h=11,m=0):
        if (h,m) not in s._gh:s._gh[h,m]=alarm(h,m)
        return s._gh[h,m].at((-1.12,1.98,.50),Rz(.18),1.0)
    def go(s,*a,under=None,**k):
        """under(picture) is drawn on the place before the people: pictures on screens"""
        s._under=under;im=super().go(*a,**k);im=under(im) if s._under is not None else im;s._under=None;return im
    def _contact(s,im,C,act,dep,L):
        im=super()._contact(im,C,act,dep,L)
        if getattr(s,'_under',None) is not None:im=s._under(im);s._under=None
        return im
    def fut(s,keys):return [(k,(np.array(a[0],float)+s.U,np.array(a[1],float)+s.U,*a[2:])) for k,a in keys]
    def flash(s,im,x,y,t,T0,r=520,k=1.1):
        for a in T0:
            u=t-a
            if 0<=u<.26:im=G(im,x,y,r,k=k*(1-u/.34))
        return im
    def gate(s,p,o=0.,col='#c8643c'):
        """front door at p=(x,y[,z]); o = opening angle, + opens into the house"""
        if col not in s.gates:s.gates[col]=gate_door(col)
        F,L=s.gates[col];z=p[2] if len(p)>2 else 0.;return [F.at((p[0],p[1],z)),L.at((p[0]+.48,p[1]-.05,z),Rz(-o))]
    def tq(s,q,k=1.):
        """dad holds the flashlight forward and down"""
        return {**q,'hR':dict(p=(.30,.42,.92),hand='hold',dir=(.05,1,-.12),z='top',over=torch)}
    def tl(s,im,p,h,k=.8,L=2.4):return roshni(im,s.px(own(p,h,.32,.60,.94)),s.px(own(p,h,.36,L,.05)),40,400,k)
    def tasveer(s,name,f):
        """draws a picture once and keeps it"""
        if not hasattr(s,'_tas'):s._tas={}
        if name not in s._tas:s._tas[name]=f()
        return s._tas[name]
def khare_baal(t=0.,k=1.):
    """a tired mother's hair, standing straight up"""
    from engine.toon import INK
    def f(p,T):
        c=p.c;R=T['HR'];x,y=T['hc'];L=p.lw;tilt=T['q'].get('head',(0,0,0))[2]+T['q'].get('side',0.);c.save();c.translate(x,y);c.rotate(tilt);c.set_line_join(1);n=9;P=[(-1.0,-.28)]
        for i in range(n):
            a=-.92+1.84*(i+.5)/n;h=1.0+k*(1.05+.16*S_(i*2.3)+.03*S_(t*21+i*1.7));P+=[(a*1.02+.05*a,-h-.18*C(a)),(-.92+1.84*(i+1)/n,-1.02*math.cos((-.92+1.84*(i+1)/n)*.95)-.18*(i<n-1))]
        P+=[(1.0,-.28),(.62,-.62),(.22,-.74),(-.22,-.74),(-.62,-.62)];c.new_path();[c.line_to(a*R,b*R) for a,b in P];c.close_path();c.set_source_rgb(*hx('#5a2f1c'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(L);c.stroke()
        for i in range(1,n-1,2):a=-.92+1.84*(i+.5)/n;c.move_to(a*.9*R,-.95*R);c.line_to(a*1.0*R,-(1.45+.12*S_(i))*R);c.set_source_rgb(*hx('#8a5236'));c.set_line_width(L*.9);c.set_line_cap(1);c.stroke()
        c.restore()
    return f

def mug(c,r):
    """red coffee mug held in the hand (hand 'over')"""
    ink=(.135,.02,.40);c.set_line_join(1)
    c.move_to(.1*r,1.5*r);c.curve_to(.2*r,3.1*r,2.2*r,3.1*r,2.3*r,1.5*r);c.set_source_rgb(*ink);c.set_line_width(.62*r);c.stroke_preserve();c.set_source_rgb(.90,.22,.23);c.set_line_width(.30*r);c.stroke()
    for a,b,co in((-1.0,3.0,(.90,.22,.23)),(2.5,3.0,(1.,.97,.92))):c.rectangle(a*r,-1.7*r,(b-a)*r,3.4*r);c.set_source_rgb(*co);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.20*r);c.stroke()

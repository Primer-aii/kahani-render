import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('spy2_shared','town_shared','pizza_shared','watchman_shared')]
from sp import *
import cv2
from sp import _on as s_on
import importlib.util as _iu;_sp=_iu.spec_from_file_location('spy_script',os.path.join(os.path.dirname(_D),'spy2_shared','script.py'));script=_iu.module_from_spec(_sp);_sp.loader.exec_module(script)
at,wt,_L=setup_t(_D);LINES=script.lines(1);NAAM='spy2-1'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','and')),('a2z',W_('n1','spies')),('a3',at('n2',-.3)),('a4',W_('n2',"it's")),('a5',W_('n2','your')),('a6',W_('n2','climbs')),('a7',at('n3',-.2)),('a8',W_('n3','your')),('a9',W_('n3','climbs')),
 ('b1',at('n4',-.2)),('b2',W_('n4','and')),('b3',at('k1',-.2)),('b4',W_('k1','every',2)),
 ('c1',at('n5',-.25)),('c2',W_('n5',"you're")),('c3',W_('n5','and')),('c4',W_('n5','first')),('c5',at('m1',-.2)),('c6',at('n6',-.15)),('c7',at('w1',-.22)),('c8',at('n7',-.15)),('c9',at('d1',-.15)),('d1',at('n8',-.15)),('d2',W_('n8','everybody')),
 ('e1',at('n9',-.25)),('e2',W_('n9','mom')),('e3',W_('n9','she')),('e4',W_('n9',"there's")),('e5',at('m2',-.15)),('e6',W_('m2',"i'm")),('e7',W_('m2','they')),
 ('f1',at('n10',-.15)),('f2',W_('n10','she',2)),('f3',W_('n10',"she's")),('f4',W_('n10','and')),('f5',at('d2',-.15)),('f6',W_('d2','listen')),('f7',at('n11',-.12)),('f8',W_('n11',"there's")),('g1',at('d3',-.15)),('g2',W_('d3','and')),('g3',W_('d3','she',1)),('g4',at('k2',-.15)),
 ('h1',at('n12',-.2)),('h2',W_('n12',"she's")),('h3',W_('n12','and')),('i1',at('n13',-.15)),('i2',W_('n13','you')),('j1',at('n14',-.2)),('j2',W_('n14',"mom's")),('j3',W_('n14',"dad's")),('j4',W_('n14','in',2)),('j5',W_('n14','so')),('j6',at('w2',-.25)),
 ('k1_',at('n15',-.12)),('k2_',W_('n15','dad')),('k3_',W_('n15','and')),('k4_',at('m3',-.15)),('k5_',at('d4',-.15)),('k6_',at('n16',-.12)),('k7_',W_('n16','she')),
 ('l1',at('n17',-.15)),('l2',W_('n17',"she's")),('l3',W_('n17','and')),('l4',at('m4',-.15)),('l5',W_('m4','turn')),('l6',W_('m4','and')),('m1_',at('n18',-.12)),('m2_',W_('n18','blue')),('m3_',W_('n18','you')),('m4_',at('m5',-.15)),
 ('n1_',at('n19',-.15)),('n2_',W_('n19','so')),('n3_',W_('n19','with')),('n4_',at('d5',-.15)),('n5_',W_('d5','fingers')),('n6_',W_('d5','and')),('o1',at('n20',-.15)),('o2',W_('n20','every')),('o3',W_('n20','forty-one')),('o4',at('k3',-.15)),
 ('p1',at('n21',-.15)),('p2',W_('n21','not')),('p3',W_('n21','with')),('p4',W_('n21','and',1)),('p5',W_('n21','and',2)),('p6',at('m6',-.15)),('p7',at('d6',-.15)),('q1',at('n22',-.15)),('q2',_L['n22'][1]+.15)]
END_=round(_L['n22'][1]+2.15,2)
SH=todo(SH,END_,_D,3.7)
def daraar_b(p,T):
    """broken glasses, close: white cracks over the lens"""
    c=p.c;R=T['HR'];c.save();c.set_line_cap(1);c.set_line_join(1)
    for sg in(-1,1):
        x,y,d=s_on(T,sg*.40,-.02);x+=sg*.02*R;y-=.03*R
        for w,col in((.030,p.ink),(.013,(.93,.97,1.))):
            c.set_line_width(w*R);c.set_source_rgb(*col)
            for a,l in((.35,.25),(1.25,.24),(2.3,.26),(3.3,.25),(4.2,.24),(5.3,.26)):c.move_to(x,y);c.line_to(x+math.cos(a+.28)*l*.55*R,y+math.sin(a+.28)*l*.55*R);c.line_to(x+math.cos(a)*l*R,y+math.sin(a)*l*R)
            c.stroke()
            for q in(.10,.17):c.move_to(x+math.cos(.35)*q*R,y+math.sin(.35)*q*R);[c.line_to(x+math.cos(a)*q*R,y+math.sin(a)*q*R) for a in(1.25,2.3,3.3,4.2)];c.stroke()
    c.restore()
_AK={}
def _mahman(T):
    """mom with her mask on the rope, drawn small once: the picture in the baby's eyes"""
    if 'm' not in _AK:
        import cairo;from engine.toon import Pen;from engine.render import cam as _cam
        C=_cam((0,-4.6,1.0),(0,0,1.0),31,360,528);q={**khada(.2),'air':1,'head':(0,0,0),'hL':dict(p=(-.16,.10,1.78),hand='fist',dir=(0,0,1),z='top'),'hR':dict(p=(.16,.10,1.78),hand='fist',dir=(0,0,1),z='top'),'fL':dict(p=(-.10,.12,.20)),'fR':dict(p=(.12,-.10,.10))};p=Pen(360,528,3);T['momM'].draw(p,C,q,face('ghamand',eyes='dot',mouth='smirk'),(0,0,0),PI);a=p.array().copy();_AK['m']=(cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,a.shape[1],a.shape[0]),a)
    return _AK['m'][0]
def aks(p,T,x,y,cast=None):
    """the window and the masked visitor in it, small, in both pupils"""
    c=p.c;R=T['HR'];S=_mahman(cast);w,h=S.get_width(),S.get_height()
    for sg in(-1,1):
        ex,ey,d=s_on(T,sg*.392,-.02)
        if d<.1:continue
        c.save();c.translate(ex,ey);c.save();c.scale(.117*R,.208*R);c.arc(0,0,1,0,7);c.restore();c.clip();W_2,H_2=.098*R,.178*R
        g=__import__('cairo').LinearGradient(0,-H_2,0,H_2);g.add_color_stop_rgba(0,.46,.60,1.,1);g.add_color_stop_rgba(1,.24,.26,.70,1);c.set_source(g);c.move_to(-W_2,-H_2);c.curve_to(-W_2*.4,-H_2*1.10,W_2*.4,-H_2*1.10,W_2,-H_2);c.line_to(W_2*.94,H_2);c.curve_to(W_2*.4,H_2*1.08,-W_2*.4,H_2*1.08,-W_2*.94,H_2);c.close_path();c.fill()
        c.save();c.rectangle(-W_2,-H_2*1.06,2*W_2,2.10*H_2);c.clip();X=x*.085*R;c.translate(X,y*R);c.set_source_rgb(.86,.66,.38);c.set_line_width(.010*R);c.move_to(0,-.5*R);c.line_to(0,0);c.stroke();k=.54*R/h;c.scale(k,k);c.set_source_surface(S,-w/2,-h/2);c.paint();c.restore()
        c.set_source_rgb(.10,.02,.36);c.set_line_width(.011*R);c.move_to(-W_2,-.045*R);c.line_to(W_2,-.045*R);c.stroke() if 0 else c.new_path();c.restore()
        c.set_source_rgb(1,1,1);c.arc(ex-.042*R,ey-.078*R,.038*R,0,7);c.fill()
def nikal(a,e):
    """behind the wall he goes on along the line of sight, so that the window shows him"""
    x,y,z=a[3];k=max(y-2.15,0);d=(x-e[0])/(2.62-e[1]);return (*a[:3],(x+d*k,y,z),*a[4:])
def saya(im,u):
    """the shadow of somebody passes over the picture; u: place of the middle, 0..1"""
    H,W=im.shape[:2];w,h=W//4,H//4;m=np.zeros((h,w),np.float32);x=int(u*w);cv2.circle(m,(x,int(.36*h)),int(.27*h),1.,-1,cv2.LINE_AA);cv2.ellipse(m,(x,int(1.05*h)),(int(.34*h),int(.50*h)),0,0,360,1.,-1,cv2.LINE_AA);m=cv2.resize(cv2.GaussianBlur(m,(0,0),h*.030),(W,H))[...,None];return (im*(1-m*np.array((.62,.58,.42),'f4'))).astype(np.uint8)
class Kahani(SB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.cl3=alarm(3,0);roshan(s.cl3,.25);s.jt2=None;return P
    WL=(-2.5,2.62,.84);WR=(2.5,2.62,.84)
    def khidki(s,t,who,side,u):
        """climbs over the window sill, u 0..1: stands in front .. sits on the sill .. gone"""
        x=2.5*side;u=min(max(u,0),1)
        if u<.45:k=E3(u/.45);p=(x,2.15+.38*k,.80*k);q=blend(khada(t),{**khada(t),'hip':(0,0,-.22),'lean':.3,'hL':dict(p=(-.42,.2,1.0),hand='fist'),'hR':dict(p=(.42,.2,1.0),hand='fist'),'fL':dict(p=(-.14,.1,0)),'fR':dict(p=(.14,-.05,.12))},k);h=PI*2
        else:k=inn((u-.45)/.55,1.6);p=(x,2.53+1.1*k,.80-1.9*k*k+.15*S_(PI*min(k*2,1)));q={**khada(t),'hip':(0,0,-.18),'lean':.35,'air':1,'hL':dict(p=(-.3,.3,1.2),hand='fist'),'hR':dict(p=(.3,.3,1.2),hand='fist')};h=PI*2
        return (who,{**q,'air':1},face('gussa',eyes='dot',mouth='line'),p,h)
    # ------------------------------------------------------------- three in the morning
    def a1(s,t,T,W,H):
        u=min(t/T,1);s._ak=(.20+.26*u,-.045+.080*u+.006*math.sin(u*14));return s.bc(t,W,H,[(0,((.01,-.62,.99),(0,.55,1.03),21,.03))],[s.baby(t,face('hairan',eyes='dot',look=(0,0),brow=(-.05,0)),{'head':(.05-.10*E3(u),0,0)},ex=lambda p,T_:aks(p,T_,*s._ak,s.T))],free=True,nz=dict(blur=1.2))
    def a2(s,t,T,W,H):
        """they smile at each other and hide the masks behind their backs; only the baby sees"""
        k=E3((t-.55)/.35);mp,dp=(-.80,1.30),(.82,1.34);mh,dh=-PI/2+.10,PI/2-.10;q=dict(hL=dict(p=(-.06,-.40,.92),hand='hold',dir=(.2,-.5,.6)),hR=dict(p=(.20,-.36,.92),hand='hold',dir=(-.2,-.5,.6),z='top'));q2=dict(hR=dict(p=(.06,-.40,.92),hand='hold',dir=(-.2,-.5,.6)),hL=dict(p=(-.20,-.36,.92),hand='hold',dir=(.2,-.5,.6),z='top'));z1,z2=s.T['momM'].size,s.T['dadM'].size
        lt=.05*S_(t*5);return s.bc(t,W,H,[(0,((0,-1.80,1.24),(0,.8,1.15),62,.02))],[('momS',{**khada(t),**q,'head':(.50,.02,.05+lt)},face('khush',eyes='happy' if t<1.2 else 'dot',look=(.7,0),mouth='smile'),mp,mh),('dadS',{**khada(t+1),**q2,'head':(-.50,.02,-.05-lt)},face('khush',eyes='happy' if t<1.6 else 'dot',look=(-.7,0),mouth='smile'),dp,dh),s.baby(t,face('thaka',eyes='half',look=(-.8+1.6*E3((t-1.0)/.25),.0)) if t>.5 else face('normal',eyes='dot'),{'head':(.22-.44*E3((t-1.0)/.25),0,0)})],[s.nk.at(own(mp,mh,.16,-.46,1.0*z1),Rz(.25)@Ry(.35+.08*S_(t*7)),1.25),s.nk.at(own(dp,dh,-.16,-.46,1.0*z2),Rz(-.25)@Ry(-.35-.08*S_(t*7+1)),1.25)])
    def a2z(s,t,T,W,H):
        k=E3(t/.16);m=('momM',{**khada(t),'head':(-.35,0,0),'hR':dict(p=(.05,.25,1.15),hand='fist',dir=(0,0,1),z='top'),'hL':dict(p=(-.05,.25,.95),hand='fist',dir=(0,0,1),z='top'),'squash':1+.10*math.exp(-9*t)*math.cos(t*30)},face('ghamand',eyes='dot'),(-.98,1.05),PI+.15);d=('dadM',{**khada(t+1),**kamar(t),'head':(.35,0,0),'squash':1+.10*math.exp(-9*t)*math.cos(t*30)},face('ghamand',eyes='dot'),(.96,1.05),PI-.15)
        im=s.bc(t,W,H,[(0,((0,-1.95+.30*(1-k),.62),(0,.7,1.10),58,-.04))],[m,d,s.baby(t,face('normal',eyes='half',look=(0,0)),{'head':(0,-.04,0)})],s.jet((.96,1.05),PI-.15,t,False));return FX.speedlines(im,960,470,.45*math.exp(-5*t),2,60,520) if t<.6 else im
    def a3(s,t,T,W,H):return s.bc(t,W,H,[(0,((1.05,-1.55,.66),(0,.55,.86),46,-.05))],[s.baby(t,face('normal',eyes='dot',look=(-.7*E3((t-.55)/.2),0),blink=blink(t+2.2)),{'head':(.30*E3((t-.55)/.25),0,0)})],nz=dict(near=.5))
    def a4(s,t,T,W,H):
        im=s.bc(t,W,H,[(0,((.95,1.05,1.20),(.44,2.3,1.04),32,.06))],[],[s.cl3.at((.42,2.28,.86+.004*S_(t*60)),Rz(-.25),1.25)]);return saya(im,-.45+1.9*t/T)
    def nq(s,t,W,H,n,x,keys,k,A=(),free=False):
        """puts on the mask: k 0..1"""
        d=(1-k)*.42;q={**khada(t),'hL':dict(p=(-.20,.22+.10*(1-k),1.42-d),hand='hold',dir=(.4,.2,.8),z='top'),'hR':dict(p=(.20,.22+.10*(1-k),1.42-d),hand='hold',dir=(-.4,.2,.8),z='top')} if k<1.15 else {**khada(t),'head':(-(0),-.04,0),'hL':dict(p=(-.25,.06,.74),hand='fist'),'hR':dict(p=(.25,.06,.74),hand='fist')}
        on=k>=1.;z=s.T[n+'S'].size;h=PI;P=own((x,1.2),h,0,(.36 if k<.9 else .34)*z,(1.42-d)*z);return s.bc(t,W,H,keys,[(n+('M' if on else 'S'),q,face('ghamand',eyes='dot',mouth='smirk'),(x,1.2),h)]+list(A),[] if on else [s.nk.at(P,k=1.25)],free=free)
    def a5(s,t,T,W,H):return s.nq(t,W,H,'mom',-1.75,[(0,((-1.62,-.35,1.02),(-1.75,1.0,1.00),40,.10)),(.30,((-1.48,-1.02,1.40),(-1.75,1.2,1.31),44,.04))],(t-.28)/.36,free=True)
    OM,OD=(.42,.20),(-.42,.20)
    def a6(s,t,T,W,H):
        return s.bc(t,W,H,[(0,((.42,-1.25,1.22),(-1.30,2.3,1.16),54,-.04))],[nikal(s.khidki(t,'momM',-1,t/.95),(.42,-1.25)),s.baby(t,face('normal'),{'head':(.0,.02,0)},h=.72)],[rassi((-.80,2.1,.35),(-2.45,2.62,.84),.018),rassi((-2.5,3.1,.86),(-2.5,3.3,-.5),.018)])
    def a7(s,t,T,W,H):
        u=E3((t-.35)/.16);return s.bc(t,W,H,[(0,((.06,-.70,.93),(0,.55,.91),44,-.03))],[s.baby(t,face('normal',eyes='half' if u<.5 else 'dot',look=(-.9+1.8*u,0)),{'head':(.5-1.0*u,0,0)})],nz=dict(blur=1.2))
    def a8(s,t,T,W,H):return s.nq(t,W,H,'dad',1.75,[(0,((1.62,-.35,1.10),(1.75,1.0,1.06),40,-.10)),(.28,((1.48,-1.05,1.46),(1.75,1.2,1.41),44,-.04))],(t-.26)/.34,free=True)
    def a9(s,t,T,W,H):
        u=t/1.05;A=nikal(s.khidki(t,'dadM',1,u),(-.42,-1.25));return s.bc(t,W,H,[(0,((-.42,-1.25,1.22),(1.30,2.3,1.22),54,.04))],[A,s.baby(t,face('thaka'),{'head':(0,.02+.16*E3((t-.5)/.4),0)},h=2*PI-.72)],s.jet(A[3],PI*2,t,u>.5))
    def b1(s,t,T,W,H):
        def pic():
            k=s.now;im=s.bc(0,640,600,[(0,((0,-1.75,1.35),(0,.9,1.22),50,0))],[('mom',{**khada(.3),'head':(-(.1),0,.10)},face('khush',eyes='happy',mouth='grin'),(-.33,.9),PI),('dad',{**khada(.7),'head':(-(-.1),0,-.08)},face('khush',mouth='smile',blush=1),(.34,.95),PI)],L='ghar_din',cr=False);return shaadi_card(im)
        C0=getattr(s,'C',None);tx=s.tasveer('shaadi',pic);im=s.bc(t,W,H,[(0,((.25,.75,1.18),(.10,2.3,1.13),40,.05))],[]);return s.tex(im,tx,(.14,2.28,1.14),.48,.56,Rz(-.12)@Rx(.06))
    def b2(s,t,T,W,H):
        u=t/T;a=-.9+1.5*u;m=(-1.9-.8*math.sin(a*.8),3.9,3.35-.4*C(a*2));d=(1.5+1.7*u,3.6,2.9+.9*u+.08*S_(t*9));L=look('raat',expo=1.40,mul=(.92,.88,1.02))
        return s.go(t,W,H,'sadak',L,[(0,((.1,-2.6,2.5),(.0,3.6,4.0),58,0))],[('momM',{**khada(t),'air':1,'roll':.5*S_(a),'hL':dict(p=(.20,.18,1.02),hand='fist',dir=(.6,0,1),z='top'),'hR':dict(p=(.38,.06,1.55),hand='fist',dir=(0,0,1),z='top'),'fL':dict(p=(-.14,-.2,.12)),'fR':dict(p=(.14,.25,.22))},face('khush',eyes='dot',mouth='smirk'),m,PI-.9),('dadM',{**khada(t),'air':1,'lean':.35,'hL':dict(p=(-.3,-.2,.66),hand='fist'),'hR':dict(p=(.3,-.2,.66),hand='fist'),'fL':dict(p=(-.1,-.25,.14)),'fR':dict(p=(.1,-.32,.20))},face('khush',eyes='dot',mouth='smirk'),d,PI+1.1)],[rassi(own(m,PI-.9,.37,.08,.9),own(m,PI-.9,.37,.06,1.5),.03),rassi(own(m,PI-.9,.37,.06,1.5),(-1.9+.3,4.2,8.5),.03)]+s.jet(d,PI+1.1,t))
    def b3(s,t,T,W,H):return s.bc(t,W,H,[(0,((-.15,-1.05,.98),(0,.55,.88),42,-.05))],[s.baby(t,face('thaka',eyes='half'),{'head':(-(0),-.05,0)})])
    def b4(s,t,T,W,H):return s.bc(t,W,H,[(0,((.1,-.55,.96),(0,.55,.90),40,.05))],[s.baby(t,face('thaka',eyes='closed' if .35<t<1.05 else 'half'),{'head':(-(0),-.05-.10*E3((t-.3)/.2)+.1*E3((t-1.05)/.2),.07*E3((t-1.1)/.3))})])
    # ------------------------------------------------------------- day one
    HB=(-.02,.70,.72)
    def hb(s,t,f=None,q=None,pac=False):return s.baby(t,f,q,s.HB,PI,'b4',pac)
    def c1(s,t,T,W,H):return s.hs(t,W,H,[(0,((.75,-3.6,1.7),(.40,.8,1.15),62,.03))],[('mom',{**khada(t),'lean':.12,'head':(-(.3),-.20,0)},face('khush',eyes='happy'),(-.95,1.35),PI+.5),('dad',{**khada(t+1),'lean':.10,'head':(-(-.3),-.20,0),**{}},face('khush',mouth='grin',blush=1),(.95,1.4),PI-.5),('doc',{**khada(t+2),'hL':dict(p=(-.1,.3,.84),hand='hold',dir=(.6,.5,.4),z='top'),'hR':dict(p=(.16,.3,.84),hand='hold',dir=(-.6,.5,.4),z='top',over=takht)},face('khush'),(2.15,1.1),PI-.25),s.hb(t,face('hairan',eyes='dot',mouth='o',k=.3))])
    def c2(s,t,T,W,H):return s.hs(t,W,H,[(0,((-.25,-1.0,1.35),(0,.70,1.16),44,-.04))],[s.hb(t,face('normal',eyes='dot',mouth='o',k=.25,blink=blink(t+2.)))])
    def c3(s,t,T,W,H):u=min(max((t-.2)/.9,0),1);return s.hs(t,W,H,[(0,((.45,-1.3,1.3),(0,.70,1.14),48,.03))],[s.hb(t,face('soch',look=(.3-.6*u,-.5),mouth='side'),{'head':(-(.2-.4*u),.10,0)})])
    def c4(s,t,T,W,H):return s.hs(t,W,H,[(0,((0,-2.3,1.45),(0,.9,1.22),52,-.03))],[('mom',{**bol(t,.8),'head':(-(.55),-.02,.04*S_(t*9))},face('khush',mouth='talk' if S_(t*13)>-.2 else 'smile',k=.6),(-.85,1.35),PI+.45),('dad',{**bol(t+.5,.8),'head':(-(-.55),-.02,.04*S_(t*8))},face('khush',mouth='talk' if S_(t*11+1)>-.1 else 'smile',k=.6),(.85,1.4),PI-.45),s.hb(t,face('hairan',eyes='wide',look=(.8*S_(t*3.2),-.3),mouth='line'),{'head':(-(.35*S_(t*3.2)),.06,0)})])
    def c5(s,t,T,W,H):m=s.m('m1');return s.hs(t,W,H,[(0,((.45,-1.45,1.35),(-.36,.95,1.20),50,.04))],[('mom',{**khada(t),'lean':.38,'head':(-(.35),-.12,.04*m),'hL':dict(p=(-.02,.42,.72),hand='open',dir=(.4,.8,.1),z='top')},face('khush',eyes='dot',look=(.4,.4),**talk(m,'smile')),(-.98,1.28),PI+.55),s.hb(t,face('khush',eyes='dot',look=(-.5,-.4),mouth='smile'),{'head':(-(-.35),.14,0)})])
    def c6(s,t,T,W,H):return s.hs(t,W,H,[(0,((.1,-.75,1.25),(0,.70,1.16),42,-.04))],[s.hb(t,face('hairan',eyes='squeeze' if t>.25 else 'dot',mouth='o',k=.5),{'head':(-(0),.10*E3(t/.3),0)})])
    def c7(s,t,T,W,H):
        w=.20;k=math.exp(-4*max(t-w,0))*(t>w);im=s.hs(t,W,H,[(0,((-.1,-1.5,1.35),(0,.9,1.18),50,.04))],[('dad',(chaunk(max(t-w,0)) if t>w else khada(t)),face('hairan',eyes='wide',mouth='o',k=.6),(.75,1.4),PI-.4),s.hb(t,face('rona',eyes='squeeze',mouth='shout',k=.9) if t>w else face('hairan',eyes='squeeze',mouth='o',k=.5),{'head':(-(0),.16,0)})],shake_=.05*k);return FX.speedlines(im,*s.px(np.array(s.HB)+[0,0,.45]),.5*k,2,40,380) if t>w else im
    def c8(s,t,T,W,H):
        w=wt('n7','crack')-s.t0-.10;im=s.hs(t,W,H,[(0,((.64,-.10,1.50),(.70,1.3,1.475),24+5*E3((t-w-.45)/.3),-.04))],free=True,A=[('dad',{**khada(t),'head':(-(-.05),0,.05*math.exp(-6*max(t-w,0))*S_((t-w)*40)*(t>w)),'extra':daraar_b if t>w else None},face('hairan',eyes='wide',mouth='line' if t<w else 'o',k=.3),(.70,1.3),PI)]);return im
    def c9(s,t,T,W,H):m=s.m('d1');return s.hs(t,W,H,[(0,((.35,-.85,1.45),(.62,1.3,1.38),46,.04))],[('dad',{**khada(t),'head':(-(0),.03,.05*m),'extra':daraar2,**{k:v for k,v in kamar(t).items() if k in('hL','hR')}},face('khush',eyes='happy',**talk(m,'grin')),(.70,1.3),PI),('mom',{**khada(t+1),'head':(-(-.4),0,0)},face('hairan',eyes='dot',look=(-.6,0),mouth='o',k=.3),(-.15,1.4),PI+.2)])
    def d1(s,t,T,W,H):
        u=E3((t-.1)/.55);p=np.array([.56,.22,1.02])*(1-u)+np.array([.035,.48,1.06])*u;on=u>=1;hp=np.array([.95,.35]);return s.hs(t,W,H,[(0,((-.55,-1.7,1.35),(.22,.70,1.14),50,-.03))],[('doc',{**khada(t),'lean':.18,'head':(-(-.3),-.1,0),'hL':dict(world=tuple(p+[.05,0,-.03]) ,hand='hold',dir=(-.3,.8,.1),z='top')},face('khush',eyes='dot',mouth='smile'),(.95,.62),PI-1.0),s.hb(t,face('hairan',eyes='wide' if not on else 'dot',mouth='o',k=.6) if not on else face('normal',eyes='dot',look=(.4,-.2)),{'head':(-(.1),.05,0)},pac=on)],[] if on else [s.ch3.at(tuple(p),Rz(.3),1.05)])
    def d2(s,t,T,W,H):
        n=S_(t*9);return s.hs(t,W,H,[(0,((.35,-3.0,1.5),(.40,.9,1.18),60,.02))],[('mom',{**khada(t),'head':(-(.25),-.16*max(0,n),0)},face('hairan',eyes='dot',mouth='line'),(-.95,1.35),PI+.3),('dad',{**khada(t+1),'head':(-(-.2),-.16*max(0,S_(t*9+.6)),0),'extra':daraar2},face('hairan',eyes='dot',mouth='line'),(.95,1.4),PI-.3),('doc',{**khada(t+2),'head':(-(-.3),-.16*max(0,S_(t*9+1.3)),0)},face('hairan',eyes='dot',mouth='line'),(1.85,1.2),PI-.35),s.hb(t,face('ghamand',eyes='half'),pac=True)])
    # ------------------------------------------------------------- night two: mom
    KD=(1.85,1.10)
    def soya(s,t,ek=0.,p=None,q=None,f=None):
        """dad sleeps in a chair; ek = one eye open"""
        p=p or s.KD;br=.5+.5*S_(t*1.5);A=('dadP',{**baitha(t,.42),'head':(-(.05),-.12-.04*br,.20*(1-ek)),**(q or {})},f or (face('neend',mouth='o',k=.2+.3*br) if ek<.3 else face('ghamand',eyes=('dot','closed'),look=(-.6,0),mouth='line')),(p[0],p[1]-.05,.02),PI-.25);return [A],[s.ak.at((p[0],p[1],0),Rz(.25))]
    def e1(s,t,T,W,H):A,P=s.soya(t);return s.bc(t,W,H,[(0,((-.4,-2.9,1.5),(.6,.8,.95),54,.03))],A+[s.baby(t,face('normal',blink=blink(t)))],P)
    def jm(s,t,f,z=.0,**k):return ('momS',{**khada(t),'lean':.34,'head':(-(0),-.10,0),**k},f,(-.72,.95),PI+.85)
    def e2(s,t,T,W,H):
        u=E3(t/.35);return s.bc(t,W,H,[(0,((.75,-1.5,1.35),(-.28,.7,1.06),50,-.04))],[s.jm(t,face('khush',eyes='dot',look=(.4,.3),mouth='smile'),lean=.05+.30*u),s.baby(t,face('normal',look=(-.6,-.4)),{'head':(-(-.4),.12,0)})])
    BP=(-.58,.18,.80)
    def e3(s,t,T,W,H):
        w=wt('n9','library')-s.t0;u=E3((t-w)/.3);p=(-1.15,.45);B=own(p,PI+.2,0,.40,.86);return s.bc(t,W,H,[(0,((-.75,-1.75,1.40),(-1.15,.45,1.14),46,.04))],[('momS',dono(.84,.34,.20 if u>.5 else .12,t=t,q={**khada(t),'head':(-(0),-.18,0)}),face('ghamand',eyes='dot',look=(0,.5),mouth='smirk'),p,PI+.2)],[s.kr.at(tuple(B),Rz(-.2)@Rx(.5),.95*max(u,.05)) if u>.5 else s.kr0.at(tuple(B-[0,0,.17]),Rz(-.2),1.05)])
    def e4(s,t,T,W,H):
        u=E3((t-.35)/.45);p=(-1.15,.45);B=own(p,PI+.2,0,.40,.84);b=B+np.array([.15,0,.10]);return s.bc(t,W,H,[(0,((-.95,-1.55,1.62),(-1.08,.35,1.16),54,-.05))],[('momS',{**dono(.82,.34,.20,t=t,q={**khada(t),'head':(-(0),-.22,0)}),'hR':dict(p=(.10,.36,.90+.08*u),hand='fist',dir=(0,.2,1),z='top')} if u>.02 else dono(.82,.34,.20,t=t,q={**khada(t),'head':(-(0),-.22,0)}),face('ghamand',eyes='dot',look=(0,.5),mouth='smirk'),p,PI+.2)],[s.kr.at(tuple(B),Rz(-.2)@Rx(.45),.95)]+([rassi(b,own(p,PI+.2,.10,.35,(.88+.08*u)*.98),.018)] if u>.02 else []),free=True)
    def mbol(s,t,W,H,keys,m,f=None,q=None,bf=None,L_=()):
        return s.bc(t,W,H,keys,[('momS',{**khada(t),'lean':.30,'head':(-(.05),-.06,.05*m),**(q or {})},f or face('normal',eyes='dot',look=(.4,.3),**talk(m)),(-.74,.95),PI+.85),s.baby(t,bf or face('normal',look=(-.6,-.4)),{'head':(-(-.4),.12,0)})])
    def e5(s,t,T,W,H):m=s.m('m2');return s.mbol(t,W,H,[(0,((.60,-1.55,1.35),(-.32,.72,1.02),52,.04))],m)
    def e6(s,t,T,W,H):
        w=wt('m2','secret')-s.t0;m=s.m('m2');return s.bc(t,W,H,[(0,((-.45,-1.2,1.45),(-.85,.75,1.28),44,-.04))],[('momS',{**khada(t),'head':(-(.05),-.02,.05*m),**{}},face('ghamand' if t>w-.2 else 'normal',eyes='dot',look=(.3,.2),**talk(m,'smirk')),(-.85,.75),PI+.25)])
    def e7(s,t,T,W,H):
        m=s.m('m2');return s.bc(t,W,H,[(0,((.15,-2.1,.65),(-.35,.9,1.18),52,.06))],[('momS',{**kamar(t),'head':(-(.1),.06,.04*m)},face('ghamand',eyes='dot',**talk(m,'smirk')),(-.72,1.0),PI+.3),s.baby(t,face('hairan',eyes='wide',look=(-.6,-.4)),{'head':(-(-.5),.14,0)})])
    def f1(s,t,T,W,H):
        u=E3((t-.15)/.3);return s.bc(t,W,H,[(0,((.85,-1.35,1.10),(-.22,.65,.98),50,-.03))],[('momS',{**khada(t),'lean':.20+.16*u,'head':(-(-.25),-.30,0),'hip':(0,0,.0)},face('khush',eyes='closed',mouth='o',k=.2),(-.66+.10*u,.46),PI+1.25),s.baby(t,face('khush',eyes='happy' if u>.6 else 'dot'),{'head':(-(-.1),-.05,0)})])
    def f2(s,t,T,W,H):
        k=min(t/T,1);z=.15+1.5*k;return s.bc(t,W,H,[(0,((.7,-2.7,1.3),(2.6,.9,1.35),54,.03))],[('momS',{**chal(t*2.2),'ulta':True,'hL':dict(p=(-.16,.34,1.05),hand='fist',dir=(0,0,1),z='top'),'hR':dict(p=(.16,.34,1.18),hand='fist',dir=(0,0,1),z='top'),'roll':PI/2,'air':1,'head':(-(0),.2,0)},face('ghamand',eyes='dot',mouth='smirk'),(3.72,.9,.35+1.6*k),PI),s.baby(t,face('hairan',eyes='wide',look=(.8,-.5)),{'head':(-(.6),.2,0)})],[rassi((2.60,.55,.30+1.6*k),(2.72,.80,3.0),.02)])
    def f3(s,t,T,W,H):return s.bc(t,W,H,[(0,((-.2,-1.9,1.0),(.1,.55,1.05),50,-.03))],[s.baby(t,face('normal',eyes='dot',look=(.2,-.9)),{'head':(-(.15),.30,0)})],[rassi((1.15,1.3,3.0),(1.15+.10*S_(t*5),1.3,1.6),.018)])
    def f4(s,t,T,W,H):w=wt('n10','opens')-s.t0;A,P=s.soya(t,1. if t>w else 0.);return s.bc(t,W,H,[(0,((1.45,-1.0,1.15),(1.83,1.05,1.12),44,.04))],A,P)
    # ------------------------------------------------------------- night two: dad
    def db(s,t,W,H,keys,q=None,f=None,bf=None,ex=(),p=(.76,.92),h=PI-.85,bq=None,nm='dadP'):return s.bc(t,W,H,keys,[(nm,{**khada(t),**(q or {})},f or face('normal',eyes='dot',look=(-.4,.3)),p,h),s.baby(t,bf or face('normal',look=(.6,-.4)),bq or {'head':(-(.4),.12,0)})],ex)
    def f5(s,t,T,W,H):m=s.m('d2');g=S_(t*4);return s.db(t,W,H,[(0,((-.45,-1.9,1.3),(.35,.75,1.12),52,-.04))],{'lean':.12,'head':(-(.7*g),0,0)},face('soch',eyes='dot',look=(.7*g,0),**talk(m)))
    def f6(s,t,T,W,H):m=s.m('d2');return s.db(t,W,H,[(0,((-.5,-1.6,1.25),(.34,.7,1.02),52,.04))],{'lean':.32,'head':(-(-.05),-.06,.05*m),'hL':dict(p=(.02,.30,1.06),hand='flat',dir=(.2,.1,1),z='top')},face('normal',eyes='dot',look=(-.4,.3),**talk(m)))
    CP=(.95,-.55)
    def f7(s,t,T,W,H):
        u=E3((t-.25)/.6);y0=.25;p=(.95,.55);R=s.ql;return s.bc(t,W,H,[(0,((-.6,-3.1,1.5),(.7,-.1,.65),54,.04))],[('dadP',{**khada(t),'lean':.55,'hip':(0,-.05,-.16),'hL':dict(p=(-.25,.50,.30),hand='flat',dir=(0,1,0),z='top'),'hR':dict(p=(.25,.50,.30),hand='flat',dir=(0,1,0),z='top')},face('ghamand',eyes='dot',mouth='smirk'),p,PI),s.baby(t,face('hairan',eyes='wide',look=(.7,-.2)),{'head':(-(.55),0,0)})],[R.at((.95,-.12-.63*u,.004),np.diag([1,max(u,.06),1])),s.lp_.at((.95,-.22-1.48*u,.17*(1-.65*u)),Rx(-5*u),1-.55*u)] if u<.98 else [R.at((.95,-.75,.004))])
    def f8(s,t,T,W,H):
        u=float(back(min(t/.3,1)));return s.bc(t,W,H,[(0,((.45,-2.35,1.15),(.95,-.55,.45),44,-.05))],[],[s.ql.at((.95,-.75,.004)),s.pk.at((.95,-.75,.40*u),Rz(.3),1.1*max(u,.1))])
    def g1(s,t,T,W,H):
        m=s.m('d3');p=(.72,.85);return s.db(t,W,H,[(0,((-.15,-1.9,.75),(.45,.85,1.22),50,.06))],{**kamar(t),'head':(-(-.1),.06,.04*m)},face('ghamand',eyes='dot',look=(-.3,0),**talk(m,'grin')),face('hairan',eyes='wide',look=(.6,-.4)),s.jet(p,PI-.3,t,False),p,PI-.3)
    def g2(s,t,T,W,H):m=s.m('d3');return s.db(t,W,H,[(0,((-.35,-1.45,1.25),(.36,.7,1.02),52,-.04))],{'lean':.34,'head':(-(-.05),-.05,.05*m),'hL':dict(p=(-.02,.34,1.02),hand='point',dir=(-.1,.5,1),z='top')},face('dara',eyes='dot',look=(-.4,.3),**talk(m)),ex=s.jet((.76,.92),PI-.85,t,False))
    def g3(s,t,T,W,H):
        w=wt('d3','likes')-s.t0;m=s.m('d3');return s.bc(t,W,H,[(0,((.55,-1.0,1.45),(.76,.92,1.40),42,.04))],[('dadP',{**khada(t),'head':(-(0),-.02+.06*(t>w),.06*m)},face('dukhi',eyes='dot',**talk(m)) if t<w else face('sharm',eyes='dot',**talk(m,'smile')),(.76,.92),PI)],s.jet((.76,.92),PI,t,False))
    def g4(s,t,T,W,H):return s.bc(t,W,H,[(0,((0,-.75+.15*E3(t/.2),.98),(0,.55,.89),40,-.05))],[s.baby(t,face('hairan',eyes='wide',blink=1. if .55<t<.68 else 0.),{'head':(-(0),.02,0)})])
    # ------------------------------------------------------------- grandma
    def h1(s,t,T,W,H):A,P=s.dadi(t);return s.bc(t,W,H,[(0,((-.9,-2.9,1.45),(.55,.85,.90),54,.03))],A+[s.baby(t,face('normal',look=(.7,-.1)),{'head':(-(.5),0,0)})],P)
    def h2(s,t,T,W,H):A,P=s.dadi(t);return s.bc(t,W,H,[(0,((1.15,-1.35,1.15),(1.45,1.0,.92),44,-.04))],A,P)
    def h3(s,t,T,W,H):
        A,P=s.dadi(t);x=S_(t*2.4)*.10;T_=Thing();z=.27;q=(1.42+.38,1.0,1.28);im=s.bc(t,W,H,[(0,((1.75,-.75,1.25),(1.46,1.05,1.08),40,.04))],A,P+s.makri());return im
    def makri(s):
        """a spider's web from her hair to the chair"""
        T=Thing();c_=np.array([1.80,1.06,1.37]);N_=9;pt=lambda i,r:c_+np.array([math.cos(2*PI*i/N_+.2)*r*1.05,.10*math.cos(2*PI*i/N_)*r,math.sin(2*PI*i/N_+.2)*r]);[T.tube([c_,pt(i,.235+.03*(i%2))],.0026,'#ffffff',4) for i in range(N_)];[T.tube([pt(i,r),pt(i+.5,r*.90),pt(i+1,r)],.0024,'#ffffff',4) for i in range(N_) for r in(.06,.11,.16,.21)]
        T.ball(1.80,1.15,1.28,.018,'#33304a',sub=2);return [roshan(T,.5).at()]
    def i1(s,t,T,W,H):return s.bc(t,W,H,[(0,((-.3,-1.25,1.05),(0,.55,.88),46,-.04))],[s.baby(t,face('gussa',eyes='dot'),{'head':(-(0),.03,0)})],L='ghar_din')
    def i2(s,t,T,W,H):
        g=E3((t-.2)/.2)-2*E3((t-.95)/.25);return s.bc(t,W,H,[(0,((0,-3.3,1.4),(0,.9,1.15),60,.02))],[('mom',{**khada(t),'hL':dict(p=(-.13,.28,.86),hand='hold',dir=(.5,.6,.3),z='top'),'hR':dict(p=(.13,.28,.86),hand='hold',dir=(-.5,.6,.3),z='top')},face('khush',eyes='dot',look=(.3,0)),(-1.45,1.0),PI+.35),('dad',{**khada(t+1),**kamar(t)},face('khush',eyes='dot',look=(-.3,0)),(1.45,1.0),PI-.35),s.baby(t,face('soch',eyes='half',look=(-.9*g,0),mouth='flat'),{'head':(-(-.55*g),0,0)})],[s.kr0.at(tuple(own((-1.45,1.0),PI+.35,0,.34,.72)),Rz(-.35),.9)],L='ghar_din')
    def j1(s,t,T,W,H):return s.bc(t,W,H,[(0,((.85,.95,1.2),(.45,2.3,1.06),36,-.06))],[],[s.cl3.at((.42,2.28,.86+.004*S_(t*60)),Rz(-.2),1.25)])
    def j2(s,t,T,W,H):
        u=E3(t/1.5);p=(.2,2.10-.35*u,.90-.1*u);return s.go(t,W,H,'ghar',look('ghar_raat',mul=(1.,.95,.98),expo=1.3),[(0,((1.1,-2.6,1.35),(.25,2.0,1.30),50,.04))],[('momM',{**khada(t),'air':1,'hip':(0,0,-.24),'lean':.28,'hL':dict(p=(-.40,.1,.95),hand='fist'),'hR':dict(p=(.40,.1,.95),hand='fist'),'fL':dict(p=(-.15,.18-.1*u,.0)),'fR':dict(p=(.15,-.05,.10*(1-u)))},face('ghamand',eyes='dot',look=(.8*S_(t*3),0),mouth='line'),p,PI)],[rassi((.55,2.6,2.3),(.5,2.35,1.0),.016)])
    def bk_(s,t,W,H,keys,A,ex=()):return s.go(t,W,H,'baithak',look('ghar_raat',mul=(1.,.95,.98),expo=1.3),keys,A,list(ex))
    def j3(s,t,T,W,H):
        w=.55;u=inn(min(t/w,1),2);z=1.5*(1-u);k=t-w;st=E3((k-.28)/.35);q={**khada(t),'air':1,'hL':dict(p=(-.14,.1,1.5),hand='open',dir=(0,0,1)),'hR':dict(p=(.14,.1,1.5),hand='open',dir=(0,0,1))} if u<1 else {**khada(t),'hip':(0,0,-.50*(1-st)),'lean':.30*(1-st),'hL':dict(p=(-.34,.1,.80),hand='open'),'hR':dict(p=(.34,.1,.80),hand='open')}
        d=s.gard((0,2.0,.05),k,18,1.3,.17,'#6a6478',.10) if k>0 else None;im=s.bk_(t,W,H,[(0,((-.9,-2.3,1.2),(0,2.1,.95),52,-.04))],[('dadM',q,face('dara',eyes='squeeze') if k<.25 else face('ghamand',eyes='dot'),(0,2.55-.95*st,z if u<1 else 0),PI)],[d]);return im
    def j4(s,t,T,W,H):
        u=t/T;return s.gl_(t,W,H,[(0,((0,-4.0,1.5),(0,.2,1.05),72,.02))],[('momM',{**chal(t*1.5),'lean':.2},face('ghamand',eyes='dot'),(-3.5+1.3*u,.15+1.2*(1-min(u*2.2,1))),PI+1.25),('dadM',{**chal(t*1.5),'lean':.2},face('ghamand',eyes='dot'),(3.5-1.3*u,.15+1.2*(1-min(u*2.2,1))),PI-1.25)])
    def j5(s,t,T,W,H):
        w=wt('n14','spit')-s.t0;u=min(max((t-w)/.5,0),1);p=np.array([.0,.04,.86])+u*np.array([.52,-.20,-.10])+[0,0,.03*S_(PI*u)];on=t<w;return s.bc(t,W,H,[(0,((.25,-1.35,1.1),(0,.55,.90),46,.05))],[s.baby(t,face('gussa',eyes='dot') if on else face('hairan',eyes='half',mouth='o',k=.6),{'head':(-(0),-.05 if on and t>w-.3 else .05,0)},pac=on)],[] if on or u>=1 else [s.ch3.at(tuple(p),Ry(9*u),.85)])
    def j6(s,t,T,W,H):
        w=at('w2')-s.t0;k=(t>w)*max(.25,math.exp(-1.2*max(t-w,0)));im=s.bc(t,W,H,[(0,((-.05,-.9,.98),(0,.55,.90),44,-.05))],[s.baby(t,face('rona',eyes='squeeze',mouth='shout',k=.9+.1*S_(t*30)) if t>w else face('hairan',eyes='squeeze',mouth='o',k=.6),{'head':(-(0),.14,.03*S_(t*26))},pac=False)],shake_=.03*(t>w));return FX.speedlines(im,960,500,.55*k,1+int(t*14),46,470) if t>w else im
    def k1_(s,t,T,W,H):
        p=(-1.9-3.2*t,.0);return s.gl_(t,W,H,[(0,((-1.4,-3.1,1.3),(-2.5,.2,1.05),56,.05))],[('momM',bhaag(t*2.6),face('dara',mouth='grit'),p,PI/2)])
    def k2_(s,t,T,W,H):
        p=(1.9+3.2*t,.0);return s.gl_(t,W,H,[(0,((1.4,-3.1,1.3),(2.5,.2,1.05),56,-.05))],[('dadM',bhaag(t*2.6),face('dara',mouth='grit'),p,PI*1.5)])
    PRP=(2.45,1.9,2.40)
    def k3_(s,t,T,W,H):
        u=E3(t/.7);return s.bc(t,W,H,[(0,((0,-3.4,1.4),(0,.8,1.12),60,-.02))],[('momP',(chal(t*1.6) if u<1 else khada(t)),face('hairan',mouth='grin',sweat=1),(-2.7+1.25*u,.9),PI+(1.1*(1-u)) if u<1 else PI+.35),('dadP',(chal(t*1.6+.3) if u<1 else khada(t)),face('hairan',mouth='grin',sweat=1),(2.7-1.1*u,.9),PI-(1.1*(1-u)) if u<1 else PI-.35),s.baby(t,face('ghamand',eyes='half'),pac=False)],[s.par.at(s.PRP)])
    def duo(s,t,W,H,keys,mf,df,mq=None,dq=None,ex=()):return s.bc(t,W,H,keys,[('momP',{**khada(t),'head':(-(.3),0,0),**(mq or {})},mf,(-1.30,.9),PI+.35),('dadP',{**khada(t+1),'head':(-(-.3),0,0),**(dq or {})},df,(1.50,.9),PI-.35),s.baby(t,face('ghamand',eyes='half'),pac=False)],[s.par.at(s.PRP)]+list(ex))
    def k4_(s,t,T,W,H):m=s.m('m3');return s.duo(t,W,H,[(0,((-.85,-1.25,1.45),(-1.25,.9,1.28),46,.04))],face('hairan',eyes='dot',look=(.5,0),sweat=1,**talk(m,'grin')),face('hairan'),{'lean':.05,'hip':(0,0,.02*S_(t*12)),'head':(-(.25),0,.05*m),'hL':dict(p=(-.52,.05,1.40),hand='open',dir=(-.15,.1,1),z='top')})
    def k5_(s,t,T,W,H):m=s.m('d4');return s.duo(t,W,H,[(0,((.95,-1.35,1.45),(1.48,.9,1.32),46,-.04))],face('hairan'),face('hairan',eyes='dot',look=(-.5,0),sweat=1,**talk(m,'grin')),None,{'hip':(0,0,.02*S_(t*12)),'head':(-(-.25),0,.05*m),**{}})
    def k6_(s,t,T,W,H):return s.duo(t,W,H,[(0,((1.05,-2.0,1.55),(2.15,1.6,1.45),54,.04))],face('hairan'),face('hairan',eyes='dot',look=(-.6,0),mouth='grin',sweat=1),None,{'hR':dict(p=(.40,.1,.90),hand='stop',dir=(.5,.2,.6)),'hL':dict(p=(-.46,-.1,1.0),hand='flat',dir=(-1,-.3,.2))})
    def k7_(s,t,T,W,H):return s.duo(t,W,H,[(0,((.1,-3.0,1.45),(.15,1.0,1.18),58,-.03))],face('khush',eyes='dot',look=(.6,-.1),mouth='smile'),face('hairan',eyes='dot',mouth='grin',sweat=1),{**soch(t),'head':(-(.5),.05,0)})
    # ------------------------------------------------------------- the safe and the rings
    SF=(-.95,-.25);RI=(.55,-.55)
    def tzo(s,t,W,H,keys,mq=None,mf=None,bq=None,bf=None,o=0.,n=5,ex=(),skip=(),L='ghar_din',rg=True,a=0.):
        HT={'hR':dict(world=(-1.22,-.10,.71),hand='flat',dir=(.2,1,-.3),z='top'),'hL':dict(world=(-.78,-.10,.71),hand='flat',dir=(-.2,1,-.3),z='top')};A=[('momS' if False else 'mom',{**khada(t),**HT,**(mq or {})},mf or face('soch',eyes='dot',look=(0,.3)),(-.99,.26,0),PI+.10),s.baby(t,bf or face('normal',look=(-.5,0)),bq,(.55,.10,0),PI-.1,'b4')];return s.bc(t,W,H,keys,A,s.safe((-1.02,-.32,0),o,0.,1.,a)+(s.rings((.55,-.42,0),n,1.,skip) if rg else [])+list(ex),L=L,cr=False)
    def l1(s,t,T,W,H):
        p=(-1.9+1.2*min(t/1.3,1),.3);k=min(t/1.3,1);B=own(p,PI+.5,0,.45,.36);return s.bc(t,W,H,[(0,((.2,-3.5,1.35),(-.15,.4,.92),58,.03))],[('mom',{**(chal(t*1.3) if k<1 else khada(t)),'lean':-.08,'hL':dict(p=(-.35,.40,.60),hand='flat',dir=(.3,.9,-.2),z='top'),'hR':dict(p=(.35,.40,.60),hand='flat',dir=(-.3,.9,-.2),z='top')},face('dard',eyes='dot',mouth='grit',sweat=1),p,PI+.5),s.baby(t,face('normal',look=(-.7,-.2)),{'head':(-(-.5),.05,0)},(1.1,.1,0),PI,'b4')],[s.tj0.at(tuple(B),Rz(-.5),.95),s.tjd.at(tuple(B+Rz(-.5)@np.array([.26,-.25,.05])*.95),Rz(-.5),.95)],L='ghar_din',cr=False)
    def l2(s,t,T,W,H):return s.tzo(t,W,H,[(0,((-.62,-2.8,1.15),(-1.08,.3,.84),47,-.04))],{'lean':.34,'hR':dict(world=(-1.00,-.64,.40),hand='hold',dir=(0,1,.1),z='top'),'hL':dict(world=(-1.36,-.50,.52),hand='flat',dir=(0,1,0),z='top')} if False else {'lean':.24,'head':(-(0),-.18,0)},face('soch',eyes='dot',look=(0,.6),mouth='side'))
    def l3(s,t,T,W,H):return s.tzo(t,W,H,[(0,((1.15,-2.1,.95),(.55,.0,.38),44,.05))],bf=face('khush',eyes='dot',look=(0,.6),mouth='smile'),bq={'head':(-(0),-.18,0),'hL':dict(p=(-.26,.40,-.22),**{'from':'chest'},hand='open',dir=(.2,1,0),z='top'),'hR':dict(p=(.26,.40,-.22),**{'from':'chest'},hand='open',dir=(-.2,1,0),z='top')})
    def sik(s,t,W,H,keys,m):
        return s.tzo(t,W,H,keys,{'lean':.16,'head':(-(.45),-.04,.05*m),'hL':dict(p=(-.36,.26,.02),**{'from':'chest'},hand='point',dir=(-.2,.5,.9),z='top')},face('normal',eyes='dot',look=(.6,.1),**talk(m)),{'head':(-(-.5),.05,0)},face('normal',look=(-.7,-.2)))
    def l4(s,t,T,W,H):m=s.m('m4');return s.sik(t,W,H,[(0,((-.40,-2.95,1.15),(-.28,.3,.84),54,-.03))],m)
    def l5(s,t,T,W,H):
        a=.9*t;im=s.tzo(t,W,H,[(0,((-.95,-1.65,.55),(-1.02,-.3,.36),40,.05))],{'lean':.20,'hR':dict(p=(.3,.2,.5),hand='fist')},a=1.9*E3(t/.7)+.5*E3((t-.75)/.2));return im
    def l6(s,t,T,W,H):m=s.m('m4');w=wt('m4','stop')-s.t0;return s.tzo(t,W,H,[(0,((-.35,-1.65,1.35),(-.90,.25,1.20),46,-.04))],{'lean':.12,'head':(-(.35),-.02,.05*m),'hL':dict(p=(-.34,.30,.06 if t>w-.1 else -.15),**{'from':'chest'},hand='stop' if t>w-.1 else 'flat',dir=(0,.3,1),z='top')},face('hairan' if t>w-.1 else 'normal',eyes='dot',look=(.5,.1),**talk(m,'smile')))
    def ring_p(s,p,z,u):
        """from his hand, over the top of the pole, down"""
        a=np.array([p[0]+.25,p[1]+.16,p[2]+.30]);b=np.array([p[0],p[1],p[2]+.44]);c=np.array([p[0],p[1],p[2]+z]);return tuple(a*(1-u/.5)+b*(u/.5) if u<.5 else b+(c-b)*((u-.5)/.5)**1.5)
    def girna_(s,t,w,p,i):
        """ring i drops on the pole at w"""
        u=min(max((t-w+.36)/.36,0),1);z=.035+.062*i;return s.chl[i].at(s.ring_p(p,z,u),Ry(.25*(1-u)))
    def rr(s,t,W,H,i,w,keys):
        u=min(max((t-w+.36)/.36,0),1);hz=0;v_=min(u/.5,1);HL=dict(world=tuple(np.array(s.ring_p((.55,-.42,0),.035+.062*i,min(u,.5)))*(1-E3((u-.5)/.5))+np.array([.72,-.22,.22])*E3((u-.5)/.5)+np.array([.10*(1-E3((u-.5)/.5)),.05,-.01])),hand='hold',dir=(-.8,-.3,.2),z='top');return s.tzo(t,W,H,keys,bf=face('khush',eyes='closed',mouth='line'),bq={'head':(-(.25),-.06,.12),'hL':HL,'hR':dict(p=(.19,.42,-.16-.12*(1-u)),**{'from':'chest'},hand='open',dir=(-.3,1,-.2),z='top')},n=i,ex=[s.girna_(t,w,(.55,-.42,0),i)])
    def m1_(s,t,T,W,H):w=wt('n18','click')-s.t0;im=s.rr(t,W,H,0,w,[(0,((.25,-1.95,1.25),(.56,-.12,.30),50,.04))]);return FX.pop(im,*s.px((.55,-.42,.10)),t-w,240) if 0<=t-w<.4 else im
    def m2_(s,t,T,W,H):w=wt('n18','click',2)-s.t0;im=s.rr(t,W,H,1,w,[(0,((.90,-1.90,1.20),(.56,-.12,.30),50,-.04))]);return FX.pop(im,*s.px((.55,-.42,.16)),t-w,240) if 0<=t-w<.4 else im
    def m3_(s,t,T,W,H):
        u=E3((t-.25)/.2);return s.tzo(t,W,H,[(0,((0,-3.0,1.15),(-.22,.3,.82),54,.03))],{'lean':.22,'head':(-(0),-.15,0)},face('dard',eyes='squeeze',mouth='side',sweat=1),{'hL':dict(p=(-.42,.05,-.2+.62*u),**{'from':'chest'},hand='open',dir=(-.3,0,1)),'hR':dict(p=(.42,.05,-.2+.62*u),**{'from':'chest'},hand='open',dir=(.3,0,1))},face('khush',eyes='happy'))
    def m4_(s,t,T,W,H):
        m=s.m('m5');return s.tzo(t,W,H,[(0,((-.30,-2.85,1.15),(-.25,.3,.86),54,-.03))],{'lean':.04,'head':(-(.5),-.02,.05*m),'hL':dict(p=(-.04-.14*abs(S_(t*9)),.36,-.06),**{'from':'chest'},hand='flat',dir=(.2,.4,1),z='top'),'hR':dict(p=(.04+.14*abs(S_(t*9)),.36,-.06),**{'from':'chest'},hand='flat',dir=(-.2,.4,1),z='top')},face('khush',eyes='happy',**talk(m,'open')),{'head':(-(-.45),.06,0)},face('ghamand',eyes='half',look=(-.5,0)))
    # ------------------------------------------------------------- the ducks
    def btk(s,n,skip=None):
        """ducks all over the hallway floor"""
        r=np.random.default_rng(6);L=[]
        for i in range(n):
            x=-4.2+(i%10)*.93+r.uniform(-.16,.16)+.2*(i//10%2);y=.72-.56*(i//10)+r.uniform(-.10,.10)
            if skip and skip(x,y):continue
            L.append(s.dk_.at((x,y,0),Rz(r.uniform(-2.6,2.6)),.85))
        return L
    LANE=-.66
    def n1_(s,t,T,W,H):return s.gl_(t,W,H,[(0,((-.9,-3.0,1.25),(-.28,.2,.92),54,.03))],[('dad',{**khada(t),'head':(-(.5),-.05,0),'hL':dict(p=(-.25,.30,.72),hand='flat',dir=(.7,.5,-.1),z='top'),'hR':dict(p=(.25,.30,.72),hand='flat',dir=(-.7,.5,-.1),z='top')},face('ghamand',eyes='dot',look=(.5,.2)),(-.7,.25),PI+.25),s.baby(t,face('normal',look=(-.5,-.5)),{'head':(-(-.4),.18,0)},(.25,-.15,0),PI,'b9')],[s.bdb(own((-.7,.25),PI+.25,0,.48,.52))],L='ghar_din')
    def bdb(s,p):
        """box full of ducks"""
        if not hasattr(s,'_bd'):
            T=Thing();T.box(0,0,0,.66,.42,.34,'#d9a566','wood',.012);T.box(0,-.214,.10,.66,.006,.10,'#e5383b',bevel=0);s._bd=roshan(T,.15)
        return cat_mesh([s._bd.at(p)]+[s.dk_.at((p[0]-.21+.21*i,p[1]+.08*(i%2)-.05,p[2]+.22),Rz(.5*i-.5),.75) for i in range(3)])
    def n2_(s,t,T,W,H):
        n=int(min(40,6+t*44));return s.gl_(t,W,H,[(0,((0,-4.1,2.3),(0,-.1,.58),66,.02))],[('dad',{**bhaag(t*2.),'lean':.3},face('khush',eyes='dot',mouth='grin'),(-3.4+min(t*5.5,7.4),.40),PI*1.5)],s.btk(n),L='ghar_din',free=True)
    def n3_(s,t,T,W,H):return s.gl_(t,W,H,[(0,((-.9+.25*t,-2.1,.42),(.1+.2*t,-.3,.25),54,-.05))],[],s.btk(40),L='ghar_din')
    def sam(s,t,W,H,keys,m,dq=None,df=None,bf=None,bq=None):return s.gl_(t,W,H,keys,[('dad',{**khada(t),'hip':(0,-.05,-.28),'lean':.28,'fL':dict(p=(-.16,.16,0)),'fR':dict(p=(.16,-.06,0)),'head':(-(.45),-.05,.05*m),'hL':dict(p=(-.24,.30,-.30),**{'from':'chest'},hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.30,.36,-.02),**{'from':'chest'},hand='point',dir=(.1,1,-.1),z='top'),**(dq or {})},df or face('normal',eyes='dot',look=(.5,.2),**talk(m)),(-4.30,-.55),PI+.55),s.baby(t,bf or face('normal',look=(-.6,-.4)),bq or {'head':(-(-.5),.14,0)},(-3.45,-.80,0),PI-.1,'b9')],s.btk(40,lambda x,y:x<-2.95),L='ghar_din',free=True)
    def n4_(s,t,T,W,H):m=s.m('d5');return s.sam(t,W,H,[(0,((-3.1,-3.8,1.15),(-3.80,-.6,.84),50,.03))],m)
    def n5_(s,t,T,W,H):
        w=wt('d5','knees')-s.t0;m=s.m('d5');return s.sam(t,W,H,[(0,((-3.45,-3.35,.95),(-3.92,-.6,.84),50,-.04))],m,{'hR':dict(p=(.24,.36,-.10+.05*S_(t*9)),**{'from':'chest'},hand='open',dir=(.1,.4,1),z='top'),'hL':dict(p=(-.24,.36,-.10-.05*S_(t*9)),**{'from':'chest'},hand='open',dir=(-.1,.4,1),z='top')} if t<w-.1 else {'hL':dict(p=(-.18,.30,-.40),**{'from':'chest'},hand='flat',dir=(.2,.6,-.5),z='top'),'hR':dict(p=(.18,.30,-.40),**{'from':'chest'},hand='flat',dir=(-.2,.6,-.5),z='top')})
    def n6_(s,t,T,W,H):
        m=s.m('d5');w=wt('d5','squeaks')-s.t0;im=s.sam(t,W,H,[(0,((-2.9,-3.25,1.0),(-3.88,-.6,.86),48,.05))],m,{'hR':dict(p=(-.17,.36,-.30),**{'from':'head'},hand='point',dir=(-.1,.1,1),z='top')},face('normal',eyes='half',look=(.5,.2),**talk(m)),face('gussa',eyes='dot'));return im
    def crl(s,t,W,H,keys,x,f=None,n=40,up=0.,ck=False,v=2.2,A=(),L='ghar_din',ex=(),h=PI*1.5,pac=True):
        """baby crawls along the free lane between the ducks"""
        q=ghutno(t*v,1.,up)
        if pac:q['extra']=chusni
        if ck:q['hR']=dict(p=(.24,.62,.62),hand='hold',dir=(0,1,.5),z='top',over=biskut)
        return s.gl_(t,W,H,keys,[('b9',q,f or face('gussa',eyes='dot'),(x,s.LANE),h)]+list(A),s.btk(n,lambda a,b:abs(b-s.LANE)<(.22 if v>3 else .17) or (b<s.LANE and (v>3 or abs(a-x)<.62)))+list(ex),L=L)
    def o1(s,t,T,W,H):return s.crl(t*.25,W,H,[(0,((.0,-2.75,.55),(-.22,-.66,.50),46,-.04))],-.5,face('ghamand',eyes='dot',look=(.2,0)),h=PI-.35,up=-.1)
    def o2(s,t,T,W,H):
        w=wt('n20','duck')-s.t0;u=E3((t-w+.35)/.25);p=(-.6,.35);return s.gl_(t,W,H,[(0,((.4,-3.2,1.35),(0,.0,.72),54,.03))],[('dad',{**khada(t),'lean':.45*u,'hip':(0,0,-.16*u),'head':(-(.1),-.1,0),'hR':dict(p=(.18,.40,.80-.58*u),hand='hold',dir=(0,1,-.2),z='top'),'hL':dict(p=(-.25,.1,.72),hand='fist')},face('khush',eyes='dot',look=(.2,.6),mouth='grin'),p,PI+.15)],s.btk(40)+[s.dk_.at(tuple(own(p,PI+.15,.18,.46,(.72-.60*u))) if t<w+.05 else tuple(own(p,PI+.15,.18,.46,.12)-np.array([0,0,.12*min((t-w)*8,1)])),Rz(.3),.85)],L='ghar_din')
    def o3(s,t,T,W,H):
        w=[wt('n20','forty-one')-s.t0,wt('n20','forty-two')-s.t0,wt('n20','fifty')-s.t0];Q=[(-.9,-1.28),(.9,-1.22)]+[((-1.95,-1.55,-1.15,-.74,.74,1.15,1.55,1.95)[i],-1.55-.14*(i%2)) for i in range(8)];ex=[]
        for i,(x,y) in enumerate(Q):
            a=w[min(i,2)]+(.05*(i-2) if i>2 else 0);u=(t-a+.22)/.22
            if u>0:u=min(u,1);ex.append(s.dk_.at((x,y,1.5*(1-u*u)),Rz(i*1.3+2*(1-u)),.85*(1+.12*math.exp(-8*max(t-a,0))*S_((t-a)*30)*(u>=1))))
        return s.crl(t*.15,W,H,[(0,((.1,-4.1,1.15),(0,-.66,.42),54,-.03))],0.,face('hairan',eyes='wide',look=(.5*S_(t*5),-.3)),ex=ex,h=PI+.1,up=.05)
    def o4(s,t,T,W,H):return s.crl(t*.10,W,H,[(0,((.05,-2.05,.55),(0,-.72,.36),40,.04))],0.,face('bore',eyes='half'),h=PI,up=-.02)
    def p1(s,t,T,W,H):u=t/T;x=-3.6+4.2*u;return s.crl(t,W,H,[(0,((x+.5,-3.1,.95),(x+.25,-.6,.40),50,.03))],x,face('gussa',eyes='dot'),v=3.6)
    def p2(s,t,T,W,H):x=.2+1.0*t;return s.crl(t,W,H,[(0,((x+.9,-2.25,.50),(x+.1,-.62,.44),48,-.06))],x,face('ghamand',eyes='half'),v=3.2)
    def p3(s,t,T,W,H):x=1.6+.9*t;return s.crl(t,W,H,[(0,((x+.45,-2.15,.60),(x+.2,-.66,.38),44,.04))],x,face('khush',eyes='happy',mouth='grin'),v=3.2,ck=True,pac=False)
    def darw(s,t,W,H,keys,mf,mq=None,dq=None,df=None,bf=None,x=.95,dad=False,ga=True,chh=True):
        A,P=s.dadi(t,(3.15,.42),PI-.25);A=(A if ga else [])+[('mom',{**khada(t),'head':(-(0),-.10,0),**(mq or {})},mf,(-3.35,.95),PI+.2)]+([('dad',{**khada(t+1),**(dq or {})},df or face('hairan',sweat=1),(-.2+2.0,.62),PI-.3)] if dad else [])
        if not chh:return s.gl_(t,W,H,keys,A,s.btk(50),L='ghar_din')
        return s.crl(0.,W,H,keys,x,bf or face('hairan',eyes='wide',look=(-.3,0),mouth='o',k=.3),n=50,A=A,ck=True,pac=False,h=PI-.15,up=.02,ex=P if ga else ())
    def p4(s,t,T,W,H):
        u=E3((t-.1)/.3);return s.gl_(t,W,H,[(0,((-2.5,-2.5,1.35),(-3.3,1.0,1.22),50,-.04))],[('mom',{**khada(t),'hR':dict(p=(.40,.2,1.02),hand='flat',dir=(1,.2,.1))},face('khush',eyes='dot',mouth='smile') if t<.55 else face('hairan',eyes='wide',mouth='o',k=.4),(-3.35,1.75-.75*u),PI+.1)],s.btk(50),L='ghar_din')
    def p5(s,t,T,W,H):return s.darw(t,W,H,[(0,((-.05,-4.3,1.9),(-.05,.0,.66),78,.02))],face('hairan',eyes='wide',mouth='o',k=.6),dad=True)
    def p6(s,t,T,W,H):m=s.m('m6');return s.darw(t,W,H,[(0,((-2.7,-1.7,1.35),(-3.3,.95,1.24),46,.04))],face('hairan',eyes='wide',look=(.3,.4),**talk(m,'o')),{'head':(-(0),-.06,.05*m),'hL':dict(p=(-.32,.28,1.0),hand='open',dir=(-.3,.5,.5)),'hR':dict(p=(.32,.28,1.0),hand='open',dir=(.3,.5,.5))},ga=False,chh=False)
    def p7(s,t,T,W,H):m=s.m('d6');return s.darw(t,W,H,[(0,((1.25,-2.0,1.4),(1.85,.62,1.28),46,-.04))],face('hairan'),None,{'hip':(0,0,.02*S_(t*12)),'head':(-(.3),0,.06*m),'hR':dict(p=(.38,.18,1.08),hand='open',dir=(.5,.2,.6)),'hL':dict(p=(-.42,.18,1.02),hand='point',dir=(-1,.1,.1))},face('hairan',eyes='dot',look=(-.4,0),sweat=1,**talk(m,'grin')),dad=True)
    def q1(s,t,T,W,H):return s.darw(t,W,H,[(0,((-2.9,-1.5,1.35),(-3.3,.95,1.28),42,-.03))],face('soch',eyes='half',look=(.9,0),mouth='flat'),{'head':(-(.75*E3(t/.25)),0,0)},ga=False,chh=False)
    def q2(s,t,T,W,H):
        A,P=s.dadi(t*1.3,(3.15,.42),PI-.15);u=E3((t-1.2)/.3);return s.gl_(t,W,H,[(0,((2.75,-1.75+.2*t,1.05),(3.15,.35,.92),46,.04))],A,P+[s.dk_.at((3.13,.42-.35,.50),Rz(.2),.62),s.dk_.at((2.55,-.35,0),Rz(-.4),.85)]+s.btk(50,lambda x,y:x>2.5),L='ghar_din')
def biskut(c,r):
    """big chocolate cookie in the hand"""
    ink=(.135,.02,.40);c.new_path();c.arc(2.3*r,0,2.0*r,0,7);c.set_source_rgb(.85,.60,.32);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.22*r);c.stroke()
    for x,y in((1.5,-.8),(2.7,-1.0),(3.3,.2),(2.3,.3),(1.6,.9),(2.9,1.1)):c.arc(x*r,y*r,.30*r,0,7);c.set_source_rgb(.36,.18,.12);c.fill()
def cat_mesh(L):return np.concatenate([q[0] for q in L]),np.concatenate([q[1] for q in L])
MUSIC=dict(raag='khamaj',sa=52,tempo=118,seed='spybaby',motif=[(0,.5),(0,.5),(3,.5),(4,.5),(0,.5),(6,.5),(4,1)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.05,fade_out=.05)
def music(M):
    A=at;w=wt;M.bed('rahasya',0,A('n2')-.1,.5,.7);M.bed('masti',A('n2'),A('n4')-.1,.55,.75);M.hit(w('n4','six'),.35);M.bed('masti',A('n4'),A('k1')-.2,.40,.5);M.bed('pyaar',A('n5'),A('n6')-.1,.40,.60);M.hit(A('w1'),.55);M.bed('masti',A('n7')-.1,A('n9')-.2,.50,.65)
    M.bed('rahasya',A('n9'),A('n10')-.2,.45,.65);M.bed('pyaar',A('n10'),w('n10','walks')-.1,.35,.45);M.bed('rahasya',w('n10','walks'),A('n11')-.1,.45,.70);M.bed('masti',A('n11'),A('k2')-.2,.50,.70);M.bed('samjhao',A('n12'),A('n13')-.2,.40,.55);M.bed('masti',A('n13'),A('n14')-.2,.50,.65)
    M.bed('tanav',A('n14'),A('w2')-.05,.50,.90);M.hit(A('w2'),.5);M.bed('jung',A('n15')-.1,A('m3')-.1,.50,.70);M.bed('masti',A('n16'),A('n17')-.2,.40,.55);M.bed('samjhao',A('n17'),A('n18')-.1,.40,.60);M.bed('rahasya',A('n18'),A('m5')-.1,.45,.65)
    M.bed('masti',A('n19'),A('n20')-.2,.50,.70);M.bed('masti',A('n20'),A('k3')-.1,.55,.80);M.bed('jung',A('n21'),w('n21','and',1)-.1,.50,.75);M.bed('rahasya',w('n21','and',1),A('m6')-.2,.40,.55);M.bed('rahasya',A('n22'),END_,.30,.35,False)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];st=lambda t0,n,d,g=.24,s='wood':[A_(f'footstep_{s}_00{i%3}',t0+d*i,g) for i in range(n)]
    A_.amb('crickets-1',0,a('k1')+2.5,.10);A_('creak1',.05,.30);A_('whoosh-medium-soft',.35,.26);A_('sting-bold-short',w('n1','spies')-.06,.34);A_('whoosh-fast-medium',w('n1','spies')-.14,.34);A_('whoosh-slow-soft',w('n2',"it's")+.15,.26);A_('cloth2',w('n2','puts')-.05,.34);A_('sting-minimal-short',w('n2','three')-.1,.24);[A_('clock_tick-1',w('n2','three')-.1+.3*i,.34) for i in range(4)];A_('creak2',w('n2','climbs')-.05,.34);A_('whoosh-fast-soft',w('n2','window')-.05,.36);[A_('clock_tick-1',a('n3')-.1+.2*i,.30) for i in range(3)];A_('cloth3',w('n3','puts')-.05,.34);A_('hiss-1',w('n3','climbs')+.15,.34);A_('whoosh-fast-medium',w('n3','other')-.05,.42)
    A_('pop-1',a('n4')-.1,.34);A_('camera' if False else 'foley-paper-slide',a('n4')+.3,.28);A_('whoosh-medium-soft',w('n4','neither')-.2,.34,-.5);A_('whoosh-medium-soft',w('n4','noticed')-.3,.34,.5);A_('breath-1',a('k1')-.3,.26)
    A_('reverse-whoosh-short-soft',a('n5')-.45,.36);A_.amb('bird-1',a('n5'),a('n9')-.3,.05);A_('shimmer-short-soft',w('n5','two')-.05,.28);A_('pop-2',w('n5','first')-.05,.30);A_('sting-warm-short',a('m1')-.1,.24);A_('pop-2',a('n6')-.05,.30);A_('whoosh-fast-hard',a('w1')-.08,.36);A_('impactGlass_light_000',a('w1')+.28,.55);A_('impactGlass_medium_000',w('n7','crack')-.05,.50);A_('applause-1',a('d1')+.1,.16);st(a('n8'),3,.28,.2,'concrete');A_('pop-1',w('n8','pacifier')-.03,.46);A_('squish-1',w('n8','pacifier')+.25,.26);A_('sting-playful-short',w('n8','stay')-.05,.24)
    A_('whoosh-slow-soft',a('n9')-.2,.30);A_.amb('crickets-2',a('n9'),a('n12')-.2,.09);A_('snore-1',w('n9',"dad's")+.1,.30);A_('creak1',w('n9','leans')-.05,.26);A_('bookOpen',w('n9','opens')-.03,.60);A_('shimmer-short-sparkle',w('n9','rope')-.2,.30);A_('props-zip',w('n9','rope')+.05,.30);A_('sting-tech-short',w('m2','secret')-.1,.22);A_('owl-1',w('m2','owl')-.05,.44)
    A_('squish-2',w('n10','kisses')-.02,.30);[A_('footstep_carpet_00%d'%(i%3),w('n10','walks')+.22*i,.36) for i in range(6)];A_('whoosh-fast-soft',w('n10','gone')-.1,.38);A_('ding-1',w('n10','eye')-.1,.34);A_('footstep_wood_000',w('d2','good')-.1,.26);A_('foley-fabric-slide',w('n11','unrolls')-.05,.50);A_('cloth1',w('n11','carpet')-.05,.44);A_('sting-bright-short',w('n11','jet')-.1,.32);A_('impactMetal_light_000',w('n11','jet')-.02,.36);A_('lighter-1',w('d3','fox')+.2,.30);A_('sting-playful-short',w('d3','boring',2)-.05,.18);A_('impact-light-soft',a('k2')-.05,.30)
    A_('whoosh-slow-soft',a('n12')-.15,.26);A_('ding-2',w('n12',"she's")-.02,.20);[A_('foley-wood-touch',w('n12','knitting')-.2+.16*i,.34) for i in range(3)];A_('snore-1',e('n12')+.10,.62);A_('sting-bold-short',a('n13')-.1,.26);A_('pop-1',w('n13','keep')-.05,.26)
    [A_('clock_tick-1',a('n14')-.05+.22*i,.36) for i in range(4)];A_('creak3',w('n14','coming',1)-.05,.38);A_('impact-light-soft',w('n14','window')+.1,.32);A_('impactMining_000',w('n14','coming',2),.28);A_('impactSoft_heavy_000',w('n14','chimney')+.1,.52);A_('hiss-2',w('n14','chimney')+.2,.22);[A_('footstep_wood_00%d'%(i%3),w('n14','four')+.26*i,.28,(-1)**i*.5) for i in range(8)];A_('pop-2',w('n14','spit')+.05,.55);A_('whoosh-fast-hard',a('w2')-.08,.40);A_('impactGlass_light_001',a('w2')+.5,.30)
    A_('whoosh-fast-medium',w('n15','left')-.15,.44,-.6);A_('whoosh-fast-medium',w('n15','right')-.15,.44,.6);st(a('n15'),6,.17,.24);A_('doorOpen_000',w('n15','walk')+.1,.34);A_('cloth4',w('n15','pajamas')-.1,.34);A_('breath-2',a('m3')-.25,.44);A_('cloth2',w('n16','parachute')-.05,.50);A_('whoosh-slow-soft',w('n16','parachute'),.24);A_('sting-playful-short',w('n16','curtain')-.03,.26)
    A_('whoosh-slow-soft',a('n17')-.15,.22);A_.amb('bird-2',a('n17'),a('n18'),.05);st(w('n17','bringing')-.2,4,.28,.26);A_('impactMetal_heavy_000',w('n17','safe')-.05,.34);A_('plastic-1',w('n17','toy')-.05,.42);A_('ding-1',w('n17','rings')-.05,.28);[A_('clock_tick-2',w('m4','turn')+.22*i,.34) for i in range(5)];A_('metalClick',w('m4','clicks')-.02,.52)
    for i in(1,2):A_('plastic-2',w('n18','ring',i)+.02,.48);A_('metalClick',w('n18','click',i)-.03,.66);A_('ding-1',w('n18','click',i)+.05,.26,0,1.+.12*i)
    A_('unlock-1',w('n18','finish')-.05,.42);A_('applause-1',a('m5')+.1,.24)
    A_('duck-1',a('n19')+.2,.24);A_('plastic-1',w('n19','covers')-.05,.40);[A_('squish-%d'%(1+i%2),w('n19','covers')+.15+.11*i,.26,(i%3-1)*.5,1.5) for i in range(9)];A_('duck-2',w('n19','ducks')-.03,.52);A_('pop-2',w('n19','forty')-.05,.30);A_('alarm-1',w('d5','alarm')-.05,.14,cut=.5);st(w('d5','fingers'),3,.3,.28,'carpet');A_('squish-1',w('d5','squeaks')-.03,.42,0,1.6)
    A_('foley-glass-touch',a('n20')+.1,.50);A_('foley-glass-touch',a('n20')+.35,.50);A_('click1',w('n20','subscribes')-.03,.60);[A_('duck-%d'%(1+i%2),w('n20',q)+.02,.44) for i,q in enumerate(('forty-one','forty-two','fifty'))];A_('gavel-1',w('k3','stop')-.05,.22);A_('squish-2',w('k3','diaper')-.03,.28)
    A_('whoosh-fast-soft',w('n21','cross')-.1,.36);[A_('footstep_carpet_00%d'%(i%4),w('n21','cross')+.15*i,.34) for i in range(13)];[A_('clock_tick-1',w('n21','six')-.1+.15*i,.28) for i in range(4)];A_('eat-1',w('n21','cookie')-.03,.50);A_('doorOpen_001',w('n21','opens')-.08,.52);A_('crickets-2',w('n21','sees')+.1,.24);A_('duck-1',w('n21','ducks')-.03,.44);A_('sting-minimal-short',a('m6')-.15,.24);A_('bubbles-1',w('d6','bath')-.05,.34);A_('swish-soft',a('n22')-.1,.24);A_('snore-1',e('n22')+.05,.55);A_('duck-2',END_-.55,.40)

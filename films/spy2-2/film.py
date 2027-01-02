import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('spy2_shared','town_shared','pizza_shared','watchman_shared')]
from sp import *
import importlib.util as _iu;_sp=_iu.spec_from_file_location('spy_script',os.path.join(os.path.dirname(_D),'spy2_shared','script.py'));script=_iu.module_from_spec(_sp);_sp.loader.exec_module(script)
at,wt,_L=setup_t(_D);LINES=script.lines(2);NAAM='spy2-2'
PLANTS={};NIYAM=dict(shot=(1.,3.4),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
W_=lambda q,w,n=1:wt(q,w,n,-.12)
SH=[('a1',0.),('a2',W_('n1','because')),('a3',W_('n1','you',2)),('a4',at('m1',-.2)),('b1',at('n2',-.15)),('b2',W_('n2','you')),('b3',at('m2',-.15)),
 ('c1',at('n3',-.15)),('c2',W_('n3','then',2)),('c3',W_('n3',"it's")),('c4',W_('n3',"you've")),('c5',W_('n3','and')),
 ('d1',at('n4',-.2)),('d2',W_('n4','it')),('d3',W_('n4',"it's")),('e1',at('v1',-.15)),('e2',W_('v1',"there's")),('e3',W_('v1','on')),('e4',W_('v1','the',3)),('e5',at('m3',-.15)),('e6',at('v2',-.15)),('e7',W_('v2','and')),
 ('f1',at('n5',-.15)),('f2',at('p1',-.15)),('g1',at('n6',-.15)),('g2',W_('n6',"dad's")),('g3',at('v3',-.15)),('g4',W_('v3',"there's")),('g5',W_('v3','on')),('g6',W_('v3','the',3)),('g7',at('d1',-.15)),('g8',at('p2',-.15)),
 ('h1',at('n7',-.15)),('h2',W_('n7',"mom's")),('h3',W_('n7',"dad's")),('h4',W_('n7','two')),('h5',at('k1',-.15)),('i1',at('n8',-.15)),('i2',W_('n8','and')),('i3',W_('n8','and',2)),('i4',at('n9',-.15)),
 ('j1',at('n10',-.2)),('j2',W_('n10','you',2)),('j3',at('d2',-.15)),('j4',at('n11',-.15)),
 ('k1_',at('n12',-.2)),('k2_',W_('n12','and')),('k3_',W_('n12','an')),('k4_',W_('n12','and',2)),('k5_',W_('n12','it',2)),('k6_',W_('n12',"it's")),('l1',at('m4',-.15)),('l2',at('d3',-.15)),('l3',at('m5',-.15)),('l4',_L['m5'][1]+.2),
 ('m1_',at('n13',-.2)),('m2_',at('m6',-.15)),('m3_',W_('m6','no')),('m4_',W_('m6',"i'm",2)),('m5_',W_('m6','what')),('n1_',at('n14',-.15)),('n2_',at('d4',-.15)),('n3_',W_('d4','but')),('n4_',W_('d4','what')),
 ('o1',at('n15',-.15)),('o2',W_('n15','and')),('o3',at('w1',-.3)),('o4',at('d5',-.15)),
 ('p1_',at('n16',-.2)),('p2_',W_('n16','dad')),('p3_',W_('n16','rope')),('p4_',W_('n16','he')),('q1',at('n17',-.15)),('q2',W_('n17','he',2)),('r1',at('n18',-.15)),('r2',W_('n18','and')),('r3',W_('n18','but')),('r4',W_('n18','and',2))]
END_=round(_L['n18'][1]+.02,2)
SH=todo(SH,END_,_D,3.7)
class Kahani(SB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();T=Thing();T.box(0,0,0,.34,.012,.34,'#ffffff','cloth',.004);[T.box(q*.15,-.008,0,.02,.004,.34,'#ff8fa3',bevel=0) for q in(-1,1)];s.rum=roshan(T,.35)
        T=Thing();T.cyl(0,0,0,.16,.018,'#ffffff',n=30,bevel=.006);T.cyl(0,0,.016,.115,.006,'#dfe9ff',n=28);s.pl_=roshan(T,.3);T=Thing();T.box(0,0,0,.13,.12,.03,'#d99a55',bevel=.02);T.box(0,0,.026,.10,.09,.008,'#f3cf94',bevel=.004);s.ts=roshan(T,.3)
        T=Thing();T.cyl(0,0,0,.055,.10,'#e5383b',n=18,bevel=.01);T.cyl(0,0,.09,.045,.008,'#5a3524',n=16);T.tube([(.05,0,.075),(.085,0,.06),(.05,0,.03)],.010,'#e5383b',6);s.mg=roshan(T,.3)
        T=Thing();T.cyl(0,0,0,.10,.10,'#8fd0ff',n=22,bevel=.01);T.cyl(0,0,.095,.085,.012,'#6b3a22',n=20);s.pud=roshan(T,.3);T=Thing();T.cyl(0,0,0,.012,.11,'#e5383b',axis='y',n=10);s.cry=roshan(T,.4)
        T=Thing();T.cyl(0,0,0,.05,.02,'#ffffff',n=18);[T.cyl(0,0,.02+.012*i,.045,.010,('#b8f0d8','#ffffff')[i%2],n=18) for i in range(4)];s.mint=roshan(T,.3)
        T=Thing();T.tube([(0,0,.26),(0,0,.04),(.05,0,-.03),(.11,0,0),(.12,0,.06)],.017,'#cfd6e2',9);T.tube([(0,0,.04),(-.05,0,-.03),(-.11,0,0),(-.12,0,.06)],.017,'#cfd6e2',9);T.tube([(math.cos(a)*.03,0,.29+math.sin(a)*.03) for a in np.linspace(0,2*PI,16)],.010,'#cfd6e2',6);s.hk=roshan(T,.3);return P
    KC=lambda s,t,W,H,keys,A,ex=(),L='ghar_shaam',**k:s.go(t,W,H,'ghar',look('ghar_shaam',expo=1.12) if L=='ghar_shaam' else look('ghar_raat',mul=(1.,.95,.98),expo=1.3) if L=='ghar_raat' else L,keys,A,list(ex),**k)
    # ------------------------------------------------------------- the silly game; everybody on the floor of the living room
    def bt(s,t,W,H,keys,A,ex=(),L='shaam',gr=True,**k):
        B,P=s.dadi(t,(2.3,.95),PI-.35);return s.go(t,W,H,'baithak',look('ghar_shaam',expo=1.16) if L=='shaam' else look('ghar_raat',mul=(1.,.95,.98),expo=1.32) if L=='raat' else L,keys,A+(B if gr else []),list(ex)+(P if gr else []),**k)
    _legs=False
    def tin(s,t,who,nap,mf=None,df=None,bf=None,mq=None,dq=None,bq=None):
        """mom left, baby middle, dad right, on the rug; nap = 0..1 napkin over the face of who"""
        C="chest";up=lambda k:{'hL':dict(p=(-.20,.38,.02+.16*k),**{'from':C},hand='hold',dir=(.3,.1,1),z='top'),'hR':dict(p=(.20,.38,.02+.16*k),**{'from':C},hand='hold',dir=(-.3,.1,1),z='top')}
        lg={'aage':.85} if s._legs else {};s._legs=False;A=[('mom',{**zameen(t),**(lg if nap<=0 or who!='mom' else {}),**(up(1) if who=='mom' and nap>0 else {}),**(mq or {})},mf or face('khush',eyes='happy'),(-.78,.10,0),PI+.45),('dad',{**zameen(t+1),**(lg if nap<=0 or who!='dad' else {}),**(up(1) if who=='dad' and nap>0 else {}),**(dq or {})},df or face('khush',eyes='happy'),(.82,.10,0),PI-.45),s.baby(t,bf or face('khush',eyes='happy'),bq or {},(0,-.28,0),PI,'b12',False)]
        ex=[]
        if nap>0:
            p,h,z=((-.78,.10),PI+.45,.98) if who=='mom' else ((.82,.10),PI-.45,1.07);ex=[s.rum.at(own(p,h,0,.37*z,.64*z+ (1-nap)*.5),Rz(h-PI)@Rx(.06),1.55*z)]
        return A,ex
    def a1(s,t,T,W,H):
        def d(ph,x,f):return {**naach(t+ph)},f
        L=look('ghar_shaam',expo=1.18);return s.bt(t,W,H,[(0,((.25,-3.5,1.35),(.25,.1,.68),62,.02))],[('mom',taali(t),face('khush',eyes='happy',mouth='open'),(-1.2,.45),PI+.35),('dad',taali(t+.2),face('khush',eyes='happy',mouth='open'),(1.2,.45),PI-.35),s.baby(t,face('khush',eyes='happy' if t>1.2 else 'dot',mouth='smile'),{'hL':dict(p=(-.3,.1,.95+.06*S_(t*12)),hand='open',dir=(-.3,0,1)),'hR':dict(p=(.3,.1,.95-.06*S_(t*12)),hand='open',dir=(.3,0,1))},(0,-.15,0),PI,'b12',False)],s.cake((0,-.78,0),t))
    def cake(s,p,t):
        if not hasattr(s,'_ck'):T=Thing();T.cyl(0,0,0,.26,.02,'#ffffff',n=30);T.cyl(0,0,.02,.22,.13,'#ff9fc0',n=30,bevel=.02);T.cyl(0,0,.15,.15,.09,'#fff6e6',n=26,bevel=.015);T.cyl(0,0,.24,.016,.11,'#2f7de0',n=10);s._ck=roshan(T,.3)
        F=Thing();F.ball(0,0,.385,.030,'#ffd23a',sub=2,sq=(.8,.8,1.7+.3*S_(t*19)),em=1.6);return [s._ck.at(p),F.at(p)]
    def a2(s,t,T,W,H):return s.bt(t,W,H,[(0,((.15,-3.6,1.30),(.06,.4,.70),62,-.03))],[('momP',{**haath_hilao(t),'head':(-.2,0,0)},face('neend',mouth='o',k=.7) if t>.9 else face('khush'),(-.95,.5),PI+.3),('dadP',{**sir_pakad(t) ,**khada(t),'hL':dict(p=(-.30,.10,1.50),hand='fist',dir=(-.3,0,1)),'hR':dict(p=(.34,.10,1.45),hand='fist',dir=(.3,0,1)),'head':(.2,.1,0)},face('neend',mouth='open',k=.7),(.95,.5),PI-.3),s.baby(t,face('ghamand',eyes='half',look=(.8*S_(t*2.5),0)),{'head':(-.4*S_(t*2.5),0,0)},(0,-.15,0),PI,'b12',False)],L='raat')
    def a3(s,t,T,W,H):s._legs=True;A,ex=s.tin(t,'mom',0);return s.bt(t,W,H,[(0,((.1,-3.1,1.05),(.05,.2,.52),58,.03))],A,ex)
    def a4(s,t,T,W,H):m=s.m('m1');u=E3(t/.2);A,ex=s.tin(t,'mom',u,bf=face('chamak',eyes='dot',look=(-.5,-.2),mouth='grin'),df=face('khush',eyes='happy',mouth='grin'),bq={'head':(.45,.12,0)},mq={'head':(0,0,.10*S_(t*6))});return s.bt(t,W,H,[(0,((.45,-2.1,.95),(-.45,.05,.68),48,-.04))],A,ex)
    def b1(s,t,T,W,H):A,ex=s.tin(t,'mom',1,bf=face('chamak',eyes='dot',look=(-.5,-.2),mouth='o',k=.3),bq={'head':(.45,.12,0)},mq={'head':(0,0,.10*S_(t*6))});return s.bt(t,W,H,[(0,((-.15,-2.0,.95),(-.72,.10,.76),46,.04))],A,ex,gr=False)
    def khich(s,t,W,H,keys,who='mom',m=0.,w=.30):
        """the baby pulls the napkin off"""
        u=E3((t-w)/.18);sg=-1 if who=='mom' else 1;a=s.tin(t,who,0);g=face('khush',eyes='happy',**(talk(m,'grin') if m else dict(mouth='open')));A,_=s.tin(t,who,0 if u>=.5 else 1,**({'mf' if who=='mom' else 'df':g} if u>.5 else {}),bf=face('hasna'),bq={'head':(-.45*sg,.10,0),('hL' if sg>0 else 'hR'):dict(p=(.30*-sg,.30,.10+.22*(1-u) if u<1 else .18),**{'from':'chest'},hand='fist',dir=(-sg*.6,.5,.4),z='top')})
        p,h,z=((-.78,.10),PI+.45,.98) if who=='mom' else ((.82,.10),PI-.45,1.07);P0=own(p,h,0,.37*z,.64*z);P1=np.array([sg*.20,-.62,.42]);P=P0*(1-u)+P1*u;return s.bt(t,W,H,keys,A,[s.rum.at(P,Rz((h-PI)*(1-u))@Rx(.06+.5*u)@Ry(.9*u*sg),1.55*z*(1-.35*u))],gr=False)
    def b2(s,t,T,W,H):return s.khich(t,W,H,[(0,((.30,-2.1,.95),(-.40,.05,.68),48,-.03))],'mom',0,wt('n2','pull')-s.t0)
    def b3(s,t,T,W,H):m=s.m('m2');A,ex=s.tin(t,'mom',0,mf=face('khush',eyes='happy',**talk(m,'open')),bf=face('hasna'),bq={'head':(.45,.10,0)},mq={'head':(-.1,.02,.06*m),'hL':dict(p=(-.42,.10,.10),**{'from':'chest'},hand='open',dir=(-.3,.1,1)),'hR':dict(p=(.42,.10,.10),**{'from':'chest'},hand='open',dir=(.3,.1,1))});return s.bt(t,W,H,[(0,((-.20,-1.75,.95),(-.62,.10,.80),44,.05))],A,ex,gr=False)
    def c1(s,t,T,W,H):return s.khich(t,W,H,[(0,((-.25,-2.25,.98),(.45,.05,.78),50,.04))],'dad',0,.62)
    def c2(s,t,T,W,H):return s.khich(t,W,H,[(0,((.30,-2.1,.95),(-.40,.05,.68),48,-.04))],'mom',0,.62)
    def c3(s,t,T,W,H):s._legs=True;A,ex=s.tin(t,'dad',1,mf=face('hasna'),bf=face('hasna'),dq={'head':(0,0,.14*S_(t*7))});return s.bt(t,W,H,[(0,((.0,-3.1,1.1),(.1,.2,.62),54,.02))],A,ex)
    def c4(s,t,T,W,H):
        v=t/1.6;z=4.9-1.25*t;L=look('raat',expo=1.40,mul=(.92,.88,1.02));F=lambda i:{**khada(t,i),'air':1,'lean':.45,'hL':dict(p=(-.55,.1,1.1+.05*S_(t*20+i)),hand='open',dir=(-1,.2,.2)),'hR':dict(p=(.55,.1,1.1-.05*S_(t*20+i)),hand='open',dir=(1,.2,.2)),'fL':dict(p=(-.16,-.25,.20)),'fR':dict(p=(.16,-.30,.26)),'head':(0,.12,0)};return s.go(t,W,H,'sadak',L,[(0,((.1,-2.4,1.7),(.1,3.,3.2),66,.06))],[('momM',F(0),face('khush',mouth='grin'),(-.95,2.6,z+.3),PI+.2),('dadM',F(1),face('khush',mouth='grin'),(1.1,2.6,z),PI-.2)],free=True)
    def c5(s,t,T,W,H):s._legs=True;A,ex=s.tin(t,'mom',0,mf=face('hasna'),df=face('hasna'),bf=face('hasna'),mq={'head':(0,0,.08*S_(t*9))},dq={'head':(0,0,.08*S_(t*9+1))},bq={'hL':dict(p=(-.3,.1,.10+.06*S_(t*12)),**{'from':'chest'},hand='open',dir=(-.3,0,1)),'hR':dict(p=(.3,.1,.10-.06*S_(t*12)),**{'from':'chest'},hand='open',dir=(.3,0,1))});return s.bt(t,W,H,[(0,((.1,-2.7,.95),(.02,.1,.66),50,-.03))],A,ex)
    # ------------------------------------------------------------- the banana
    HC=(.05,-.30)
    def high(s,p=None,h=0.):
        """high chair of the baby, tray z .80, seat z .52"""
        if not hasattr(s,'_hc'):
            T=Thing();c_='#fff1d6';[T.tube([(a*.20,b*.18,.50),(a*.30,b*.28,0)],.028,c_,9) for a in(-1,1) for b in(-1,1)];T.box(0,0,.47,.46,.42,.06,'#5f8fc4',bevel=.03);T.box(0,.21,.52,.46,.06,.52,'#5f8fc4',bevel=.04);s._hc=roshan(T,.25);T=Thing();T.box(0,0,0,.66,.34,.035,'#ffffff',bevel=.015);s._tr=roshan(T,.25)
        p=p or s.HC;R=Rz(h);return [s._hc.at((*p,0),R),s._tr.at(np.array([*p,.745])+R@np.array([0,-.36,0]),R)]
    def bk(s,t,f=None,q=None,p=None,h=PI,pac=False,ex=None):
        """baby in the high chair, hands on the tray"""
        p=p or s.HC;return s.baby(t,f,{**zameen(t),'hL':dict(p=(-.20,.40,-.20),**{'from':'chest'},hand='flat',dir=(.2,1,0),z='top'),'hR':dict(p=(.20,.40,-.20),**{'from':'chest'},hand='flat',dir=(-.2,1,0),z='top'),**(q or {})},(p[0],p[1]+.02,.53),h,'b12',pac,ex=ex)
    def d1(s,t,T,W,H):
        r=.006*S_(t*70)*(t>.5);return s.KC(t,W,H,[(0,((.55,-2.5,1.35),(-.15,.2,.98),52,.03))],[('mom',{**khada(t),'head':(-.35,-.1,0)},face('hairan' if t>.9 else 'khush',eyes='dot',look=(.5,.2)),(-.95,.35),PI+.45),s.bk(t,face('normal',look=(.3,0),blink=blink(t+2.2)))],s.high()+[s.kel.at((.02+r,-.70,.79+abs(r)),Rz(.2))],L='ghar_raat')
    def d2(s,t,T,W,H):return s.KC(t,W,H,[(0,((-.9,-2.3,1.25),(-1.9,.5,1.10),48,-.04))],[('mom',{**khada(t),'head':(.6*S_(t*4),0,0)},face('soch',look=(-.6*S_(t*4),0),mouth='side'),(-1.9,.95),PI)],[s.fo.at((9,9,9))],L='ghar_raat')
    def d3(s,t,T,W,H):
        r=.012*S_(t*70)*(1 if (t%.8)<.5 else 0);im=s.KC(t,W,H,[(0,((.2,-1.80,1.15),(.04,-.60,1.08),54,.05))],[s.bk(t,face('hairan',eyes='wide',look=(0,.8),mouth='o',k=.3),{'head':(0,-.2,0)})],s.high()+[s.kel.at((.05+r,-.70,.79+abs(r)),Rz(.15)@Ry(r*6))],L='ghar_raat',free=True);return im
    def bol_(s,t,W,H,keys,q=None,f=None,bf=None,p=(-.80,.15),h=PI+.15,tota=0.):
        """mom with the banana at her ear, the baby beside her"""
        z=.98;kp=own(p,h,-.34*z,.10,1.36*z);return s.KC(t,W,H,keys,[('mom',{**khada(t),'hL':dict(p=(-.38,.10,1.24),hand='hold',dir=(.2,.1,1),z='top'),**(q or {})},f or face('normal',eyes='dot'),p,h),s.bk(t,bf or face('normal',look=(-.5,-.3)),{'head':(.35,.10,0)})],s.high()+[s.kel.at(kp,Rz(h-PI)@Ry(PI/2)@Rx(PI/2),1.1)],L='ghar_raat')
    def dal(s,t,kind='heera'):pass
    def khayal(s,im,tx,t,x=1400,y=330,w=620):
        """thought picture, pops up"""
        u=float(back(min(t/.22,1))) if t>0 else 0;return nishan(im,tx,x,y,max(8,w*u)) if u>.02 else im
    def pic_t(s):
        """picture: the tower at night with the diamond on top"""
        def f():
            s.mn_=minar_kaanch() if not hasattr(s,'mn_') else s.mn_;s.dh_=dhancha() if not hasattr(s,'dh_') else s.dh_;im=s.sh_(0,760,520,[(0,((7,-52,20),(0,0,21.5),48,0))],[],[s.dh_.at(),s.mn_.at(),s.hr.at((0,0,40.2),np.eye(3),3.4)],free=True);return im
        return s.tasveer('tower',f)
    def e1(s,t,T,W,H):return s.bol_(t,W,H,[(0,((-.45,-1.9,1.35),(-.72,.15,1.26),46,.04))],{'head':(0,0,0)},face('normal',eyes='dot',mouth='line',blink=blink(t+1.6)))
    def e2(s,t,T,W,H):
        im=s.pic_big(t,W,H,0);return im
    def pic_big(s,t,W,H,k):
        """the real tower, seen from the air"""
        if not hasattr(s,'mn_'):s.mn_=minar_kaanch()
        if not hasattr(s,'dh_'):s.dh_=dhancha()
        u=E3(t/2.2);e=(13-6*u,-37+15*u,48-2*u) if k==0 else (-15+8*u,-36+15*u,49-2*u);im=s.sh_(t,W,H,[(0,(e,(0,0,33+6.5*u),54,.03 if k==0 else -.03))],[],[s.dh_.at(),s.mn_.at(),s.hr.at((0,0,38.6),Rz(t),2.2)],free=True);x,y=s.px((0,0,38.8));return FX.sparkle(im,x+30,y-40,90+30*S_(t*5),.8)
    def e3(s,t,T,W,H):return s.bol_(t,W,H,[(0,((-1.25,-2.0,1.30),(-.68,.15,1.20),48,-.04))],{'head':(.05,-.02,0)},face('gussa',eyes='dot',mouth='line'))
    def e4(s,t,T,W,H):return s.saya(t,W,H,'dadM',0)
    def saya(s,t,W,H,who,k):
        """the other agent as a dark shape against the night city"""
        u=t/2.;p=(0,0,36.);im=s.sh_(t,W,H,[(0,((.6-.4*u,-3.6,36.9),(0,0,37.25),50,.04 if k==0 else -.04))],[(who,{**haath_baandh(t),'mul':(.20,.18,.38)},face('ghamand',eyes='dot'),p,PI)],[s.dhn().at()]);return im
    def dhn(s):
        if not hasattr(s,'dh_'):s.dh_=dhancha()
        return s.dh_
    def e5(s,t,T,W,H):m=s.m('m3');return s.bol_(t,W,H,[(0,((-.55,-1.55,1.35),(-.72,.15,1.30),44,.03))],{'head':(0,.02,.04*m)},face('gussa',eyes='dot',**talk(m)))
    def e6(s,t,T,W,H):return s.bol_(t,W,H,[(0,((-.1,-2.3,1.3),(-.45,.1,1.10),50,-.03))],None,face('ghamand',eyes='dot',mouth='smirk'),face('hairan',eyes='wide',look=(-.5,-.3),mouth='line'))
    def e7(s,t,T,W,H):
        b=np.zeros((10,10,3),np.uint8);return s.jail(t,W,H)
    def jail(s,t,W,H):
        """the silver fox behind bars, thought of"""
        im=s.go(t,W,H,'tehkhana',look('ghar_raat',mul=(.95,.92,1.05),expo=1.2),[(0,((.15,-1.9,1.3),(0,.4,1.18),48,.03))],[('dadM',{**khada(t),'hL':dict(p=(-.235,.42,.98),hand='fist',dir=(0,0,1),z='top'),'hR':dict(p=(.235,.42,.98),hand='fist',dir=(0,0,1),z='top')},face('dukhi',eyes='dot'),(.0,.3),PI)],[s.salaakh().at((.23,-.14,0))]);return im
    def salaakh(s):
        if not hasattr(s,'_sl'):T=Thing();[T.tube([(-2.3+i*.46,0,0),(-2.3+i*.46,0,2.9)],.032,'#8d98ad',9) for i in range(11)];[T.box(0,0,z,4.4,.06,.07,'#8d98ad',bevel=.01) for z in(.25,2.2)];s._sl=roshan(T,.2)
        return s._sl
    def f1(s,t,T,W,H):return s.bol_(t,W,H,[(0,((.10,-1.5,1.10),(.03,-.3,.98),44,.04))],None,face('normal',eyes='dot'),face('soch',eyes='dot',look=(-.6,-.5),mouth='o',k=.2)) if t<1.2 else s.bol_(t,W,H,[(0,((.12,-1.05,1.10),(.04,-.3,1.00),42,-.04))],None,face('normal',eyes='dot'),face('hairan',eyes='wide',look=(-.6,-.5),mouth='o',k=.4))
    def andhera(s,t,W,H,k,m,keys=None):
        """the boss's dark room: only his outline, the parrot is bright"""
        p=(0,1.25);q={**khada(t),'mul':(.10,.08,.20),'hL':dict(p=(-.36,.10,1.24),hand='hold',dir=(.2,.1,1),z='top')};b=(.52,.95,1.0);im=s.go(t,W,H,'kontrol',look('ghar_raat',mul=(.5,.45,.8),expo=.80),keys or [(0,((.55 if k==0 else -.1,-1.35,1.35),(.38,.9,1.22),44,.05 if k==0 else -.05))],[('vel',q,face('ghamand',eyes='dot'),p,PI+.1)],[s.bird((.62,.55,.95),.15,t,m,1.25),s.perch().at((.62,.55,.95))]);return im
    def perch(s):
        if not hasattr(s,'_pc'):T=Thing();T.tube([(-.16,0,0),(.16,0,0)],.016,'#ffcf3a',8);T.tube([(0,0,0),(0,0,-.30)],.014,'#ffcf3a',8);T.cyl(0,0,-.31,.10,.02,'#ffcf3a',n=20);s._pc=roshan(T,.4)
        return s._pc
    def f2(s,t,T,W,H):return s.andhera(t,W,H,0,s.m('p1'))
    # ------------------------------------------------------------- the shoe
    def g1(s,t,T,W,H):u=E3((t-.25)/.5);p=(-.80,.15);h=PI+.15;P=own(p,h,-.34,.10,1.33)*(1-u)+np.array([.10,-.68,.80])*u;return s.KC(t,W,H,[(0,((.1,-2.3,1.3),(-.35,.1,1.02),52,.03))],[('mom',{**khada(t),'hL':dict(p=(-.38+.02*u,.10+.35*u,1.24-.36*u),hand='hold',dir=(.2,.1+.6*u,1-u),z='top')},face('soch',eyes='dot',mouth='line'),p,h),s.bk(t,face('hairan',eyes='dot',look=(-.2,.3)),{'head':(.1,0,0)})],s.high()+[s.kel.at(P,Rz(h-PI+.2*u)@Ry(PI/2*(1-u))@Rx(PI/2*(1-u)),1.05)],L='ghar_raat')
    def sn(s,t,W,H,keys,A,ex=(),**k):return s.go(t,W,H,'snan',look('ghar_raat',mul=(1.,.97,1.),expo=1.3),keys,A,list(ex),**k)
    def g2(s,t,T,W,H):
        r=.02*S_(t*60);return s.sn(t,W,H,[(0,((.55,-2.9,1.3),(.1,.5,.85),54,-.03))],[('dadP',{**khada(t),'head':(0,-.25,0),'hR':dict(p=(.10,.30,1.10),hand='hold',dir=(-.8,.1,.3),z='top',over=brush)},face('hairan',eyes='wide',look=(.2,.7),mouth='grit'),(-.15,.9),PI-.1)],[s.jt.at((.62+r,.20,.0+abs(r)),Rz(-.3)@Ry(r*3),1.3)])
    def jb(s,t,W,H,keys,q=None,f=None):
        p=(-.15,.9);h=PI-.15;z=1.07;kp=own(p,h,.45*z,.06,1.30*z);return s.sn(t,W,H,keys,[('dadP',{**khada(t),'hR':dict(p=(.50,.10,1.20),hand='hold',dir=(-.2,.1,1),z='top'),**(q or {})},f or face('normal',eyes='dot'),p,h)],[s.jt.at(kp-np.array([0,0,.0]),Rz(h-PI)@np.array([[0,0,1.],[1.,0,0],[0,1.,0]]),.95)])
    def g3(s,t,T,W,H):return s.jb(t,W,H,[(0,((.35,-1.25,1.45),(.0,.9,1.36),46,.04))],None,face('normal',eyes='dot',mouth='line',blink=blink(t+1.5)))
    def g4(s,t,T,W,H):return s.pic_big(t,W,H,1)
    def g5(s,t,T,W,H):return s.jb(t,W,H,[(0,((-.6,-1.35,1.25),(-.05,.9,1.34),46,-.05))],{'head':(.05,-.02,0)},face('gussa',eyes='dot',mouth='line'))
    def g6(s,t,T,W,H):return s.saya(t,W,H,'momM',1)
    def g7(s,t,T,W,H):m=s.m('d1');return s.jb(t,W,H,[(0,((.15,-.95,1.45),(.0,.9,1.40),42,.03))],{'head':(0,.02,.05*m)},face('gussa',eyes='dot',**talk(m)))
    def g8(s,t,T,W,H):return s.andhera(t,W,H,1,s.m('p2'))
    # ------------------------------------------------------------- two and two
    def hc_(s,t,W,H,keys,f,q=None,ex=(),x=None,pud=False,L='ghar_raat',pac=False,A=()):return s.KC(t,W,H,keys,[s.bk(t,f,q,ex=pudding if pud else None,pac=pac)]+list(A),s.high()+list(ex),L=L)
    def h1(s,t,T,W,H):return s.hc_(t,W,H,[(0,((.05,-1.55,1.12),(.05,-.28,.99),44,.03))],face('hairan',eyes='dot',mouth='line'),{'head':(0,.02,0)},[s.ts.at((.05,-.70,.785),Rz(.3),1.1)])
    def do_(s,t,W,H,a,b,keys):
        """mom and dad seen from the chair, one on each side"""
        return s.KC(t,W,H,keys,a+[s.bk(t,face('hairan',eyes='wide',look=b,mouth='line'),{'head':(-.45 if b[0]>0 else .45,.08,0)})],s.high(),L='ghar_raat')
    def h2(s,t,T,W,H):return s.do_(t,W,H,[('mom',{**khada(t),'head':(.3,-.05,0)},face('soch',eyes='dot',mouth='line',look=(-.3,.2)),(-.85,.5),PI+.1)],(-.8,-.3),[(0,((-.05,-2.1,1.2),(-.32,.1,1.05),48,.04))])
    def h3(s,t,T,W,H):return s.do_(t,W,H,[('dadP',{**khada(t),'head':(-.3,-.05,0)},face('soch',eyes='dot',mouth='line',look=(.3,.2)),(.98,.5),PI-.1)],(.8,-.3),[(0,((.15,-2.1,1.2),(.42,.1,1.08),48,-.04))])
    def h4(s,t,T,W,H):
        c_=wt('n7','one')-s.t0;im=s.hc_(t,W,H,[(0,((.05,-1.25,1.12),(.05,-.28,1.02),42,0))],face('soch' if t<c_ else 'hairan',eyes='dot' if t<c_ else 'wide',look=(0,-.7),mouth='side' if t<c_ else 'o',k=.4),{'head':(0,.10,0)});return im
    def h5(s,t,T,W,H):return s.hc_(t,W,H,[(0,((.02,-.95-.05*t,1.05),(.05,-.28,1.01),40,-.05))],face('gussa',eyes='dot' if t>.25 else 'wide',mouth='line'),{'head':(0,-.04,0)})
    def i1(s,t,T,W,H):
        return s.sh_(t,W,H,[(0,((.3,-5.0,37.0),(0,0,37.05),58,.02))],[('dadM',{**haath_baandh(t),'mul':(.30,.27,.50)},face('ghamand',eyes='dot'),(1.9,.4,36),PI-.3),('momM',{**chal(t*1.5),'lean':.15},face('gussa',eyes='dot'),(-3.6+2.3*out(min(t/1.5,1),2),.1,36),PI+1.2)],[s.dhn().at()])
    def i2(s,t,T,W,H):
        return s.sh_(t,W,H,[(0,((-.3,-5.0,37.0),(0,0,37.05),58,-.02))],[('momM',{**haath_baandh(t),'mul':(.30,.27,.50)},face('ghamand',eyes='dot'),(-1.9,.4,36),PI+.3),('dadM',{**chal(t*1.5),'lean':.15},face('gussa',eyes='dot'),(3.6-2.3*out(min(t/1.5,1),2),.1,36),PI-1.2)],[s.dhn().at()])
    def saya2(s,t,W,H):
        A,P=s.dadi(t,(1.55,.55),PI-.1);return s.KC(t,W,H,[(0,((.5,-3.0,1.4),(.35,.0,.95),56,-.03))],A+[('mom',{**khada(t),'head':(0,-.05,0),'hL':dict(p=(-.12,.3,.86),hand='hold',dir=(.5,.6,.3),z='top'),'hR':dict(p=(.12,.3,.86),hand='hold',dir=(-.5,.6,.3),z='top')},face('khush',eyes='dot'),(-.95,.75),PI+.15),s.bk(t,face('gussa',eyes='dot',mouth='line'))],s.high()+P+[s.pud.at(own((-.95,.75),PI+.15,0,.34,.82))],L='ghar_raat')
    def i3(s,t,T,W,H):return s.hc_(t,W,H,[(0,((-.25,-1.35,1.10),(.05,-.28,1.0),44,.05))],face('gussa',eyes='dot',mouth='line'),{'head':(0,.04,0)},[s.pud.at((.18,-.70,.78))])
    def i4(s,t,T,W,H):return s.hc_(t,W,H,[(0,((-.62,-1.05,1.08),(.0,-.28,1.02),40,-.04))],face('gussa',eyes='dot',mouth='line') if t<.6 else face('bore',eyes='half',look=(-.6,0)),{'head':(-.75,.02,0)},[s.pud.at((.18,-.70,.78))],pud=True)
    # ------------------------------------------------------------- the mask for breakfast
    MZ=(-1.4,.1,.62)
    def mzz(s,t,W,H,keys,A,ex=(),**k):return s.KC(t,W,H,keys,A,list(ex),L='ghar_din',**k)
    def j1(s,t,T,W,H):
        w=wt('n10','mask')-s.t0;u=E3((t-w+.15)/.2);p=(1.75,.1);q={**khada(t),'hR':dict(p=(.20,.34,.55+.52*u),hand='hold',dir=(0,.4,1),z='top')};P=own(p,PI+.1,.20*.70,.40*.70,(.60+.52*u)*.70);T_=s.thela();return s.mzz(t,W,H,[(0,((1.55,-2.3,.95),(1.90,.1,.60),50,.04))],[('b12',q,face('chamak',eyes='dot',mouth='grin'),p,PI-.1)],[T_.at((2.35,.25,0),Rz(-.3))]+([s.nk.at(own(p,PI-.1,.20*.70,.40*.70,(.66+.52*u)*.70),Rz(.1)@Ry(.2),1.0)] if u>.15 else []))
    def thela(s):
        """mom's handbag on the floor"""
        if not hasattr(s,'_th'):T=Thing();T.box(0,0,0,.52,.24,.34,'#c2506a',bevel=.06);T.box(0,-.125,.20,.52,.012,.05,'#ffcf3a',bevel=.004);T.box(0,0,.335,.44,.14,.01,'#3a1a2a',bevel=0);T.tube([(-.16,0,.32),(-.14,0,.54),(.14,0,.54),(.16,0,.32)],.020,'#8a2f45',8);s._th=roshan(T,.25)
        return s._th
    def dt(s,t,f,q=None):
        """dad at breakfast behind the table"""
        return ('dad',{**baitha(t,.32,.62),**(q or {})},f,(-1.4,.80),PI)
    def j2(s,t,T,W,H):
        w=wt('n10','plate')-s.t0;u=E3((t-.1)/max(w-.1,.2));x=-.62;p=(x+.0,-.02);P=np.array([-.72,.02,1.02])*(1-u)+np.array([-1.35,-.02,.665])*u;return s.mzz(t,W,H,[(0,((-.80,-2.35,1.55),(-1.10,.2,.86),54,-.04))],[s.dt(t,face('khush',eyes='dot',look=(-.8,-.2)),{'head':(.55,0,0)}),('b12',{**khada(t),'hR':dict(world=tuple(P+[.10,-.02,0]),hand='hold',dir=(.6,.6,.0),z='top')},face('ghamand',eyes='dot',look=(-.5,0)),(-.42,-.12,.34),PI-1.1)],[s.pl_.at((-1.40,-.05,.625),k=1.3),s.ts.at((-1.50,.02,.65),Rz(.4),1.25),s.mg.at((-1.02,.12,.625),k=1.1),s.nk.at(P,Rz(.2)@Rx(-1.2*u),.9)]+s.stool((-.42,-.12)),hide=MEZ2)
    def stool(s,p):
        if not hasattr(s,'_st'):T=Thing();T.cyl(0,0,.28,.20,.06,'#e5533d',n=26,bevel=.02);[T.tube([(math.cos(a)*.12,math.sin(a)*.12,.28),(math.cos(a)*.18,math.sin(a)*.18,0)],.02,'#a8713f',7) for a in(.8,2.4,3.9,5.5)];s._st=roshan(T,.2)
        return [s._st.at((*p,0))]
    def j3(s,t,T,W,H):
        m=s.m('d2');P=own((-1.4,.80),PI,.14*1.07,.38*1.07,1.12);return s.mzz(t,W,H,[(0,((-1.0,-1.35,1.25),(-1.25,.7,1.08),48,.04))],[s.dt(t,face('khush',eyes='happy',**talk(m,'grin')),{'head':(.15,0,.06*m),'hR':dict(p=(.14,.36,.96),hand='hold',dir=(0,.2,1),z='top')}),('b12',khada(t),face('khush',mouth='grin'),(-.42,-.0,.34),PI-.8)],[s.pl_.at((-1.40,-.05,.625),k=1.3),s.ts.at((-1.40,-.02,.65),Rz(.4),1.25),s.mg.at((-1.02,.12,.625),k=1.1),s.nk.at(P,Rz(.0)@Ry(.5),.95)]+s.stool((-.42,-.0)),hide=MEZ2)
    def j4(s,t,T,W,H):
        x=.05*S_(t*16);P=own((-1.4,.80),PI,x,.345*1.07,1.03);return s.mzz(t,W,H,[(0,((-.95,-1.35,1.25),(-1.15,.6,1.05),48,-.04))],[s.dt(t,face('khush',eyes='happy',mouth='line'),{'hR':dict(p=(x+.05,.36,.90),hand='hold',dir=(-.5,.1,.7),z='top')}),('b12',khada(t),face('thaka',eyes='half',look=(0,0)),(-.42,-.0,.34),PI-.1)],[s.pl_.at((-1.40,-.05,.625),k=1.3),s.ts.at((-1.40,-.02,.65),Rz(.4),1.25),s.mg.at((-1.02,.12,.625),k=1.1),s.nk.at(P,Ry(.1),.85)]+s.stool((-.42,-.0)),hide=MEZ2)
    # ------------------------------------------------------------- the drawing
    WP=(0.,1.06,.66);WW,WH=1.9,1.07;WX=-1.72
    def wall(s,t,W,H,keys,A,k,ex=(),**kw):
        """drawing on the hallway wall, left of the blue door; the photo is hidden"""
        im=s.go(t,W,H,'rasoi','ghar_din',keys,A,list(ex),under=lambda im:s.chitra(im,k),**kw);return im
    def chitra(s,im,k):
        q=round(k*24)/24;tx=s.tasveer(('dw',q),lambda:deewar_card(q));m=s.tasveer(('dm',q),lambda:cv2.GaussianBlur(((tx.max(2)>0)*255).astype(np.uint8),(0,0),1.2));c_=(s.WX,1.075,.62);a=s.tex(np.zeros_like(im),np.repeat(m[...,None],3,2),c_,s.WW,s.WH).astype('f4')/255;b=s.tex(np.zeros_like(im),tx,c_,s.WW,s.WH).astype('f4');q_=a.max(2,keepdims=True);col=b/np.maximum(a,.02);return np.where(a>.01,im*(1-a*.95)+np.minimum(col,255)*a*.95*.97,im).clip(0,255).astype(np.uint8)
    def chk(s,t,x,z,f=None,y=.60,col='#e5383b'):
        """baby on a stool, draws at (x,z) on the wall"""
        zs=.34;p=(x-.36,y-.10,zs if z>.95 else 0.);return [('b12',{**khada(t),'hR':dict(world=(x,.98,z),hand='fist',dir=(0,1,.3),z='top')},f or face('normal'),p,PI*2-.1)],[s.cry.at((x,1.0,z+.02),Rx(.2),1.1)]+(s.stool((p[0],p[1])) if z>.95 else [])
    def k1_(s,t,T,W,H):
        w=wt('n12','crayon')-s.t0;u=E3((t-w+.2)/.2);p=(-1.7,-.25);return s.wall(t,W,H,[(0,((-1.5,-2.2,.75),(-1.7,.0,.52),46,.04))],[('b12',{**khada(t),'hR':dict(p=(.26,.24,.66+.44*u),hand='fist',dir=(.1,.2,1),z='top')},face('gussa',eyes='dot',mouth='smirk'),p,PI)],0,[s.cry.at(own(p,PI,.27*.70,.27*.70,(.76+.44*u)*.70),Rx(1.3),1.1)])
    def k2_(s,t,T,W,H):A,P=s.chk(t,-2.45+.25*t,.55+.12*S_(t*9));return s.wall(t,W,H,[(0,((-1.2,-2.0,.95),(-1.9,.9,.66),50,-.04))],A,.10+.10*t,P)
    def dr(s,t,W,H,x,k0,k1,T,keys):
        k=k0+(k1-k0)*min(t/T,1);return s.wall(t,W,H,keys,s.chk(t,x+.10*S_(t*13),.58+.20*C(t*11))[0],k,s.chk(t,x+.10*S_(t*13),.58+.20*C(t*11))[1])
    def k3_(s,t,T,W,H):
        w=wt('n12','fox')-s.t0;return s.dr(t,W,H,-2.35,.20,.42,w,[(0,((-2.1,-1.5,.72),(-2.35,1.0,.60),44,.04))]) if t<w-.15 else s.dr(t-w+.15,W,H,-1.15,.42,.80,T-w+.15,[(0,((-1.3,-1.5,.72),(-1.15,1.0,.60),44,-.04))])
    def k4_(s,t,T,W,H):return s.dr(t,W,H,-1.72,.80,.98,T,[(0,((-1.72,-1.35,.70),(-1.72,1.0,.60),42,.03))])
    def k5_(s,t,T,W,H):
        u=t/T;p=(-.42,.05);return s.wall(t,W,H,[(0,((-1.35,-3.0,1.1),(-1.40,.6,.66),50,-.02))],[('b12',{**zameen(t),'head':(0,-.1,0)},face('thaka',mouth='o',k=.4,sweat=1),p,PI)],1.)
    def k6_(s,t,T,W,H):return s.wall(t,W,H,[(0,((-1.10,-2.9,.95),(-1.08,.8,.74),52,.02))],[('b12',{**khada(t),**{k:v for k,v in kamar(t).items() if k in('hL','hR')}},face('ghamand',eyes='happy',mouth='grin'),(-.45,.10),PI+.15)],1.)
    def dekh(s,t,W,H,keys,mf,df,mq=None,dq=None,bf=None,gr=False,dx=None,**k):
        A=[('mom',{**khada(t),**(mq or {})},mf,(-2.72,.15),PI+.55),('dad',{**khada(t+1),**(dq or {})},df,(-.28 if dx is None else dx,.10),PI-.55),('b12',khada(t),bf or face('chamak',eyes='dot',mouth='grin',look=(-.3,-.4)),(-1.22,-.05),PI)];P=[]
        if gr:B,P=s.dadi(t,(2.05,.30),PI-.2);A+=B
        return s.wall(t,W,H,keys,A,1.,P,**k)
    def l1(s,t,T,W,H):m=s.m('m4');return s.dekh(t,W,H,[(0,((-1.9,-2.6,1.3),(-1.98,.2,1.08),54,.04))],face('pyaar',eyes='happy',blush=1,**talk(m,'smile')),face('khush'),{'head':(-.1,0,.05*m),'hL':dict(p=(-.10,.28,.92),hand='flat',dir=(.7,.1,.5),z='top'),'hR':dict(p=(.10,.28,.90),hand='flat',dir=(-.7,.1,.5),z='top')},dx=1.2)
    def l2(s,t,T,W,H):m=s.m('d3');return s.dekh(t,W,H,[(0,((-.9,-2.3,1.3),(-1.0,.2,1.05),54,-.04))],face('khush'),face('soch',eyes='dot',look=(-.5,.1),**talk(m,'side')),None,{'lean':.12,'head':(.25,-.05,.16),'hR':dict(p=(.06,.26,1.10),hand='hold',dir=(-.3,.2,1),z='top')},face('hairan',eyes='wide',look=(.5,-.3),mouth='line'))
    def l3(s,t,T,W,H):m=s.m('m5');return s.dekh(t,W,H,[(0,((-2.1,-2.3,1.3),(-2.05,.2,1.08),52,.04))],face('soch',eyes='dot',look=(.6,-.1),**talk(m,'line')),face('soch'),{'lean':.10,'head':(-.3,0,.05*m),'hR':dict(p=(.10,.30,1.10),hand='flat',dir=(.1,.1,1),z='top')},None,face('thaka',eyes='closed'))
    def l4(s,t,T,W,H):
        A,P=s.dadi(t,(2.05,.30),PI-.2,face('gussa',eyes='closed',mouth='frown') if t>.3 else None);u=math.exp(-4*max(t-.3,0))*S_((t-.3)*16)*(t>.3);A[0][1]['hip']=(0,0,-.18+.05*abs(u));return s.go(t,W,H,'rasoi','ghar_din',[(0,((1.7,-1.9,1.15),(2.02,.25,.95),46,-.04))],A,P)
    # ------------------------------------------------------------- the night before
    def nb(s,t,f=None,q=None):return s.baby(t,f or face('normal',eyes='dot',look=(0,-.3)),q,None,PI,'b9',False)
    def m1_(s,t,T,W,H):u=E3(t/1.1);return s.bc(t,W,H,[(0,((.6,-3.1,1.4),(-.35,.6,1.05),54,.03))],[('mom',{**(chal(t*1.3) if u<1 else khada(t))},face('dukhi',eyes='dot',mouth='line'),(-2.6+1.75*u,.95),PI+(1.3-.55*u)),s.nb(t,face('normal',look=(-.6,-.3)),{'head':(.4,.08,0)})])
    def mm(s,t,W,H,keys,m,f,q=None,bf=None):return s.bc(t,W,H,keys,[('mom',{**khada(t),'lean':.28,'head':(-.05,-.06,.05*m),'hL':dict(p=(-.02,.40,.72),hand='flat',dir=(.3,.9,.1),z='top'),**(q or {})},f,(-.76,.92),PI+.75),s.nb(t,bf or face('normal',look=(-.5,-.4)),{'head':(.38,.12,0)})])
    def m2_(s,t,T,W,H):m=s.m('m6');return s.mm(t,W,H,[(0,((.60,-1.5,1.35),(-.34,.72,1.05),50,.04))],m,face('normal',eyes='dot',look=(.4,.2),**talk(m)))
    def m3_(s,t,T,W,H):
        m=s.m('m6');P=own((-.85,.75),PI+.25,.10,.36,.86);return s.bc(t,W,H,[(0,((-.45,-1.35,1.40),(-.82,.75,1.20),46,-.04))],[('mom',{**khada(t),'head':(0,-.16,.04*m),**{k:v for k,v in dono(.84,.34,.15).items() if k in('hL','hR')}},face('dukhi',eyes='dot',look=(0,.5),**talk(m)),(-.85,.75),PI+.25)],[s.nk.at(own((-.85,.75),PI+.25,0,.37,.90),Rz(.25)@Rx(-.5),1.0)])
    def m4_(s,t,T,W,H):m=s.m('m6');return s.mm(t,W,H,[(0,((.2,-1.9,1.1),(-.38,.75,1.10),50,.05))],m,face('khush',eyes='dot',look=(.3,.1),**talk(m,'smile')),{'lean':.10,'head':(-.1,.02,.05*m),'hL':dict(p=(-.06,.28,.92),hand='flat',dir=(.8,.1,.4),z='top')},face('khush',eyes='dot',look=(-.5,-.4)))
    def m5_(s,t,T,W,H):m=s.m('m6');return s.mm(t,W,H,[(0,((.05,-1.05,1.30),(-.50,.78,1.18),44,-.04))],m,face('dukhi',eyes='dot',look=(.3,.4),**talk(m,'frown')),{'lean':.24},face('dukhi',eyes='dot',look=(-.5,-.4)))
    def n1_(s,t,T,W,H):
        u=min(t/1.5,1);return s.bc(t,W,H,[(0,((0,-3.3,1.35),(0,.7,1.08),58,-.02))],[('mom',chal(t*1.4),face('dukhi',eyes='dot',mouth='line'),(-.9-2.3*u,1.0),PI-1.35),('dadP',(chal(t*1.4+.3) if t>.45 else khada(t)),face('dukhi',eyes='dot',mouth='line'),(3.3-2.1*min(max((t-.35)/1.4,0),1),.95),PI-1.2),s.nb(t,face('normal',look=(.8*E3((t-.7)/.3)-.4,-.2)),{'head':(.3-.7*E3((t-.7)/.3),.05,0)})])
    def dd(s,t,W,H,keys,m,f,q=None,bf=None,bq=None,p=(.80,.92),h=PI-.75):return s.bc(t,W,H,keys,[('dadP',{**khada(t),'lean':.28,'head':(.05,-.06,.05*m),'hR':dict(p=(.02,.40,.72),hand='flat',dir=(-.3,.9,.1),z='top'),**(q or {})},f,p,h),s.nb(t,bf or face('normal',look=(.5,-.4)),bq or {'head':(-.38,.12,0)})])
    def n2_(s,t,T,W,H):m=s.m('d4');return s.dd(t,W,H,[(0,((-.60,-1.5,1.35),(.36,.72,1.08),50,-.04))],m,face('normal',eyes='dot',look=(-.4,.2),**talk(m)))
    def n3_(s,t,T,W,H):m=s.m('d4');return s.dd(t,W,H,[(0,((.30,-1.35,1.42),(.76,.80,1.30),46,.04))],m,face('dukhi',eyes='dot',**talk(m)),{'lean':.06,'head':(0,-.04,.05*m),'hL':dict(p=(-.30,.28,.86),hand='open',dir=(-.3,.6,.5)),'hR':dict(p=(.30,.28,.86),hand='open',dir=(.3,.6,.5))},h=PI-.2)
    def n4_(s,t,T,W,H):m=s.m('d4');return s.dd(t,W,H,[(0,((-.05,-1.15,1.28),(.44,.78,1.14),48,.04))],m,face('dukhi',eyes='dot',look=(-.3,.4),**talk(m,'frown')),{'lean':.24},face('dukhi',eyes='dot',look=(.5,-.4)))
    FG=np.array([.47,.26,.84])
    def o1(s,t,T,W,H):
        u=E3((t-.1)/.35);return s.bc(t,W,H,[(0,((.0,-1.95,1.10),(.40,.45,1.09),54,-.03))],[('dadP',{**khada(t),'lean':.34,'hR':dict(world=tuple(s.FG+[.07,.02,.0]),hand='point',dir=(-.25,1,0),z='top')},face('dukhi',eyes='dot',look=(-.5,.3),mouth='smile'),(.88,.72),PI-1.15),s.nb(t,face('dukhi',eyes='dot',look=(.5,-.2)),{'head':(-.35,.05,0),'hL':dict(world=tuple(s.FG*u+(1-u)*np.array([.25,.32,.66])),hand='fist',dir=(-.2,.6,.3),z='top')})],free=True)
    def o2(s,t,T,W,H):return s.bc(t,W,H,[(0,((.05,-.85,1.0),(0,.55,.92),42,.04))],[s.nb(t,face('dukhi',eyes='dot',mouth='o' if S_(t*9)>0 else 'wavy',k=.35),{'head':(-.15,.08,0)})])
    def o3(s,t,T,W,H):w=at('w1')-s.t0;return s.bc(t,W,H,[(0,((.05,-.72,.98),(0,.55,.92),40,-.04))],[s.nb(t,face('dukhi',eyes='dot',mouth='o' if t>w and t<w+.4 else 'frown',k=.5),{'head':(-.15,.10-.08*(t>w),0)})])
    def o4(s,t,T,W,H):m=s.m('d5');return s.dd(t,W,H,[(0,((-.45,-1.35,1.25),(.34,.70,1.08),48,-.03))],m,face('dukhi',eyes='dot',look=(-.4,.4),**talk(m,'smile')),{'lean':.32,'head':(.05,-.12-.05*m,0)},face('dukhi',eyes='dot',look=(.5,-.4)))
    # ------------------------------------------------------------- the bag
    BG=(.75,-.15)
    def fr(s,t,W,H,keys,A,ex=(),**k):return s.bt(t,W,H,keys,A,ex,L='raat',**k)
    def p1_(s,t,T,W,H):
        if not hasattr(s,'_cl11'):s._cl11=roshan(alarm(11,0),.25)
        return s.fr(t,W,H,[(0,((.15,.9,1.85),(-.28,2.2,1.73),46,.05))],[],[s._cl11.at((-.25,2.2,1.55+.004*S_(t*60)),Rz(-.1),1.3)],gr=False)
    def dp(s,t,f=None,q=None,p=(0.05,.10),h=PI-.35):return ('dadS',{**khada(t),'lean':.42,'hip':(0,-.04,-.14),'head':(0,-.1,0),**(q or {})},f or face('soch',eyes='dot',look=(.2,.6),mouth='line'),p,h)
    def p2_(s,t,T,W,H):return s.fr(t,W,H,[(0,((-.3,-3.1,1.45),(.95,.3,.78),56,.03))],[s.dp(t,q={'hL':dict(p=(-.30,.52,.44),hand='flat',dir=(0,1,-.3),z='top'),'hR':dict(p=(.12,.52,.44),hand='flat',dir=(0,1,-.3),z='top')},p=(.55,.42),h=PI-.1)],s.bag((.60,-.30)))
    def p3_(s,t,T,W,H):
        W0=[wt('n16',q)-s.t0 for q in('rope','hooks','mints')];B=np.array([.60,-.30,.30]);ex=s.bag((.60,-.30));Q=[s.coil(),s.hk,s.mint]
        for i,(w,o) in enumerate(zip(W0,Q)):
            d=t-w+.22;u=max(d-.30,0)/.28;h0=own((.55,.42),PI-.1,.16,.56,.98 if i!=1 else .74)
            if 0<d and u<1:hold=True;ex.append(o.at(h0*(1-u)+np.array([.60,-.30,.30])*u+[0,0,-.05*u],Rz((1.57 if i==1 else .3)+2*u),1.3 if i==2 else .85 if i==0 else 1.1))
        return s.fr(t,W,H,[(0,((.95,-2.3,1.35),(.52,.0,.72),48,-.04))],[s.dp(t,q={'hL':dict(p=(-.30,.50,.74),hand='open',dir=(0,1,-.1),z='top'),'hR':dict(p=(.16,.46,.90),hand='hold',dir=(0,1,.2),z='top')},p=(.55,.42),h=PI-.1)],ex,gr=False)
    def coil(s):
        if not hasattr(s,'_co'):T=Thing();[T.tube([(math.cos(a)*.13,math.sin(a)*.13,.03*i) for a in np.linspace(0,2*PI,26)],.022,'#e8c98a',8) for i in range(4)];s._co=roshan(T,.3)
        return s._co
    def p4_(s,t,T,W,H):
        u=E3(t/.5);return s.fr(t,W,H,[(0,((.55,-3.3,1.05),(.30,.1,.62),58,.03))],[('dadS',{**khada(t),'lean':.35,'head':(.3*S_(t*3),-.15,0),'hL':dict(p=(-.25,.30,.66),hand='open',dir=(0,1,0)),'hR':dict(p=(.25,.30,.66),hand='open',dir=(0,1,0))},face('soch',eyes='dot',look=(.5*S_(t*3),.5)),(-1.35-.5*u,.75),PI*2+.5),('b12',ghutno(t*3.2),face('gussa',eyes='dot'),(1.75-.55*min(t/T,1),-.55),PI*.5)],s.bag((.60,-.30))+[s.jt.at((-2.35,.55,0),Rz(1.2),1.1)])
    def uth(s,t,W,H,keys,u,f,q=None,p=(.62,.45),h=PI-.1,k=1.,ex=()):
        """dad lifts the closed bag by u"""
        B=(p[0]+.02,p[1]-.55,.44*u);hz=(.60+.44*u)/1.07;return s.fr(t,W,H,keys,[('dadS',{**khada(t),'lean':.42-.44*u,'hip':(0,-.04*(1-u),-.14*(1-u)),'hL':dict(p=(-.20,.47,hz),hand='fist',dir=(.2,.6,-.6),z='top'),'hR':dict(p=(.20,.47,hz),hand='fist',dir=(-.2,.6,-.6),z='top'),**(q or {})},f,p,h)],s.bag(B,0,0,k)+list(ex))
    def q1(s,t,T,W,H):
        w=wt('n17','picks')-s.t0;w2=wt('n17','heavier')-s.t0;u=E3((t-w)/.55)-.30*E3((t-w-.55)/.25);u=min(max(u+.02*S_(t*22)*(t>w),0),1);return s.uth(t,W,H,[(0,((.25,-3.1,1.25),(.62,.1,.88),54,-.03))],u,face('soch',eyes='dot',look=(0,.5)) if t<w else face('dard',eyes='squeeze',mouth='grit',sweat=1) if t<w2+.4 else face('hairan',eyes='dot',look=(0,.6),mouth='o',k=.4))
    def q2(s,t,T,W,H):
        P=own((.62,.45),PI-.1,.16*1.07,.36,1.30);return s.uth(t,W,H,[(0,((.85,-1.5,1.45),(.62,.4,1.28),46,.04))],.72,face('soch',eyes='dot',look=(.3,.3),mouth='side') if t<.9 else face('sharm',eyes='dot',mouth='grin'),{'lean':-.02,'head':(0,0,.10)})
    def andar(s,t,W,H,keys,z,f,q=None,L=None,ex=()):
        """inside the bag: the baby between the things; z = open share"""
        T=s.jhola();g=1-z;return s.fr(t,W,H,keys,[],[])
    def khula(s,t,W,H,keys,f,q=None,k=None,z=.10,ex=(),**kw):
        """the bag on the floor, baby looks out"""
        P=(.60,-.30);return s.fr(t,W,H,keys,[('b12',{**zameen(t),'aage':-.34,**(q or {})},f,(P[0],P[1]+.02,z),PI)],s.bag(P,0,0,k)+list(ex),**kw)
    def r1(s,t,T,W,H):return s.khula(t,W,H,[(0,((.35,-2.35,1.22),(.60,-.28,.64),50,.04))],face('ghamand',eyes='dot',look=(0,0),mouth='smirk'),{'head':(0,.02,0)},z=.13,free=True)
    def r2(s,t,T,W,H):
        w=wt('n18','climb')-s.t0;u=min(max((t-w+.1)/.55,0),1);p0=np.array([1.35,-.30,0]);p1=np.array([.60,-.28,.13]);p=p0*(1-u)+p1*u+[0,0,.34*S_(PI*u)];q=blend(khada(t),{**zameen(t)},E3((u-.5)/.5)) if u>.5 else {**khada(t),'lean':.3*S_(PI*u*2),'hL':dict(p=(-.3,.3,1.1),hand='open',dir=(0,1,.3)),'hR':dict(p=(.3,.3,1.1),hand='open',dir=(0,1,.3))};return s.fr(t,W,H,[(0,((.55,-3.0,1.15),(.85,-.25,.66),54,-.04))],[('b12',{**q,'air':1,'aage':-.34 if u>.62 else 0.},face('khush',mouth='grin'),tuple(p),PI-1.3*(1-u))],s.bag((.60,-.30)),free=True)
    def r3(s,t,T,W,H):
        x=.60+.47*.3;return s.khula(t,W,H,[(0,((.95,-2.3,1.22),(.62,-.30,.64),50,.05))],face('dard',eyes='squeeze',mouth='grit') if t<1.1 else face('soch',eyes='dot',mouth='side'),{'head':(0,-.05,.05*S_(t*12)*(t<1.1)),'hR':dict(p=(.40,.30,.12+.03*S_(t*14)),**{'from':'chest'},hand='fist',dir=(.5,.3,.2),z='top'),'hL':dict(p=(-.40,.30,.12+.03*S_(t*14)),**{'from':'chest'},hand='fist',dir=(-.5,.3,.2),z='top')},z=.13,free=True)
    def r4(s,t,T,W,H):
        w=wt('n18','somebody')-s.t0;k=min(max((t-w)/1.05,0),1);a=s.BGz=(.60,-.30);ex=[];P=np.array([a[0]-.47+.94*k,a[1]-.0,.47]);g=max(0,1-k*1.0);A=[('b12',{**zameen(t),'aage':-.34,'hip':(0,zameen(0.)['hip'][1],zameen(0.)['hip'][2]-.55*E3(k/.45))},face('hairan',eyes='wide',look=(.8*k-.5,-.7),mouth='o',k=.4),(a[0]+.06,a[1]+.02,.13),PI)] if k<.48 else [];hx_=('dot',{**khada(t),'hR':dict(world=tuple(P+[.02,.03,.03]),hand='hold',dir=(-.1,-.2,-1),z='top')},face('normal'),(P[0]+.10,a[1]+.95),PI);im=s.fr(t,W,H,[(0,((.55,-2.1,1.35),(.60,-.20,.56),50,-.03))],A+[('haath',{**khada(t),'hR':dict(world=tuple(P+[.02,.03,.04]),hand='hold',dir=(-.15,-.25,-1),z='top',over=sui)},face('normal'),(P[0]-.12,a[1]+.62,.10),PI)] if False else A,s.bag(a,0,0,k if k>0 else None)+s.haathi_(P,k,t),free=True,gr=False);return im
    def haathi_(s,P,k,t):
        """only the sleeve and the hand of somebody: purple wool, a knitting needle"""
        if k<=0:return []
        T=Thing();b=P+np.array([.02,.02,.03]);e=b+np.array([-.10,.55,.75]);T.tube([b+(e-b)*.16,b+(e-b)*.5+[0,0,.05],e],.085,'#9a6bd0',14,'cloth');T.tube([b+(e-b)*.14,b+(e-b)*.20],.098,'#ffffff',14);T.ball(*(b+(e-b)*.07),.072,'#efe6fb',sub=4);[T.tube([b+[x,-.02,.02],b+[x*.6,-.045,-.03]],.022,'#efe6fb',8) for x in(-.045,0,.045)];return [roshan(T,.25).at()]
def sui(c,r):pass
def brush(c,r):
    ink=(.135,.02,.40);c.rectangle(-1.2*r,-.3*r,6.2*r,.6*r);c.set_source_rgb(.31,.71,1.);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.16*r);c.stroke();c.rectangle(3.6*r,-1.15*r,1.5*r,.9*r);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ink);c.stroke()
MEZ2=lambda c_,col:((c_[:,1]<-.33)&(c_[:,1]>-1.1)&(c_[:,2]>.03)&(c_[:,2]<1.05)&(c_[:,0]>-2.4)&(c_[:,0]<-.45)&~((c_[:,2]>.50)&(c_[:,2]<.625)&(c_[:,1]>-.385)))|((np.hypot(c_[:,0]+1.4,c_[:,1]-.1)<.27)&(c_[:,2]>.625)&(c_[:,2]<.90))
POST=lambda c_,col:(np.abs(c_[:,0]+1.75)<.45)&(c_[:,2]>1.35)&(c_[:,2]<2.3)&(c_[:,1]>.95)&(c_[:,1]<1.099)
MUSIC=dict(raag='khamaj',sa=52,tempo=118,seed='spybaby',motif=[(0,.5),(0,.5),(3,.5),(4,.5),(0,.5),(6,.5),(4,1)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.05,fade_out=.05)
def music(M):
    A=at;w=wt;M.bed('pyaar',0,A('n3')-.1,.45,.65);M.bed('masti',A('n3'),w('n3',"it's")-.1,.45,.60);M.bed('pyaar',w('n3',"it's"),A('n4')-.2,.45,.65);M.bed('rahasya',A('n4'),A('v1')-.1,.45,.65);M.bed('tanav',A('v1'),A('n5')-.2,.40,.75);M.hit(w('v2','good'),.6);M.bed('rahasya',A('n5'),A('p1')-.1,.25,.35,False)
    M.bed('masti',A('n6'),A('v3')-.1,.50,.60);M.bed('tanav',A('v3'),A('p2')-.1,.45,.80);M.hit(w('n7','one'),.5);M.bed('rahasya',A('n7'),A('k1')+1.,.35,.60);M.bed('tanav',A('n8'),A('n9')-.1,.50,.85);M.bed('masti',A('n10'),A('n12')-.2,.50,.65);M.bed('samjhao',A('n12'),A('m4')-.1,.45,.70);M.bed('masti',A('m4'),A('m5')+1.2,.40,.50)
    M.bed('raat',102.,A('m6')-.1,.35,.50);M.bed('udaas',A('m6'),A('n14')-.2,.35,.60);M.bed('udaas',A('n14'),A('n15')-.2,.35,.60);M.bed('pyaar',A('n15'),A('w1')-.1,.45,.70);M.motif('musicbox',A('d5')-.1,2,.6,45,A('n16')-.2,1);M.bed('tanav',A('n16'),A('n17')-.2,.50,.75);M.bed('masti',A('n17'),A('n18')-.2,.45,.60);M.bed('rahasya',A('n18'),w('n18','and',2)-.1,.40,.60);M.hit(w('n18','somebody'),.7);M.bed('dar',w('n18','somebody')-.05,END_,.35,.60)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1];st=lambda t0,n,d,g=.24,s='wood':[A_(f'footstep_{s}_00{i%3}',t0+d*i,g) for i in range(n)]
    A_('matchstick-1',.15,.34);A_('chime-1',w('n1','one')-.03,.34);A_('breath-3',w('n1','one')+.5,.40);A_('applause-1',w('n1','good')-.1,.16);A_.amb('crickets-1',w('n1','evening'),a('n4'),.07);A_('swish-soft',w('n1','game')-.1,.24);A_('cloth1',w('n2','napkin')-.05,.38);A_('whoosh-fast-soft',w('n2','pull')-.02,.44);A_('pop-1',a('m2')-.03,.52);A_('sting-playful-short',a('m2')+.05,.24)
    A_('cloth2',w('n3','dad')-.05,.34);A_('pop-2',w('n3','dad')+.45,.40);A_('cloth3',w('n3','mom')-.05,.34);A_('pop-1',w('n3','mom')+.40,.40);A_('laugh-1',w('n3','silly'),.20);A_('whoosh-fast-medium',w('n3','jump')-.05,.46,-.4);A_('whoosh-fast-hard',w('n3','buildings')-.1,.40,.4);A_('wind-1',w('n3','jump'),.20);A_('shimmer-medium-soft',w('n3','best')-.05,.28)
    A_('phone_ring-1',w('n4','rings')-.05,.44);A_('phone_ring-1',w('n4','phone',2)-.1,.34);A_('sting-playful-short',w('n4','banana')-.05,.30);A_('squish-1',w('n4','banana')+.1,.34);A_('click1',a('v1')-.15,.44);A_('shimmer-short-bright',w('v1','diamond')-.05,.28);A_('bell-1',w('v1','midnight')-.05,.24);A_('sting-tech-short',w('v1','silver')-.05,.24);A_('impactMetal_heavy_001',w('v2','prison')-.03,.44);A_('chain-1',w('v2','for'),.24)
    A_('heartbeat-1',a('n5'),.40);A_('wing_flap-1',a('p1')-.1,.34);A_('sting-minimal-short',a('p1')-.2,.22);A_('squish-2',w('n6','puts')+.1,.30);A_('whoosh-fast-soft',w('n6','and')-.1,.30);A_('phone_ring-2',w('n6','starts')-.1,.46);A_('click2',a('v3')-.15,.44);A_('drip-1',w('v3',"there's")-.1,.26);A_('shimmer-short-bright',w('v3','diamond')-.05,.24);A_('bell-1',w('v3','midnight')-.05,.24);A_('owl-1',w('v3','owl')-.05,.30);A_('wing_flap-2',a('p2')-.1,.34)
    A_('eat-2',a('n7')-.05,.34);A_('pop-1',w('n7',"mom's")-.03,.34);A_('pop-2',w('n7',"dad's")-.03,.34);A_('ding-1',w('n7','two')-.03,.34);A_('impact-deep-soft',w('n7','one')-.03,.46);A_('sting-bold-short',a('k1')-.05,.34);A_('whoosh-medium-medium',w('n8','sending')-.1,.38,-.4);A_('whoosh-medium-medium',w('n8','sending',2)-.1,.38,.4);A_('drawKnife1',w('n8','catch',2)-.05,.20);A_('heartbeat-2',w('n8','only')-.05,.42);A_('heartbeat-2',w('n8','heard')-.05,.42);A_('squish-1',w('n9','pudding')-.03,.55)
    A_.amb('bird-1',a('n10'),a('n12')+1.,.06);A_('rooster-1',a('n10')-.1,.22);A_('plastic-1',w('n10','find')-.05,.30);A_('cloth1',w('n10','mask')-.05,.34);A_('impactPlate_light_000',w('n10','plate')-.03,.46);A_('spring-1',w('n10','toast')-.05,.40);A_('foley-fabric-slide',w('n11','wipes')-.05,.50);A_('sting-playful-short',w('n11','mouth')-.03,.24)
    A_('whoosh-slow-soft',a('n12')-.15,.22);A_('pencil-1',w('n12','crayon')+.3,.50);A_('pencil-2',w('n12','draw')-.05,.50);A_('pop-1',w('n12','owl')-.03,.34);A_('pop-2',w('n12','fox')-.03,.34);A_('heartbeat-1',w('n12','heart')-.05,.44);A_('shimmer-short-sparkle',w('n12','heart')+.1,.28);[A_('clock_tick-1',w('n12','takes')+.2*i,.28) for i in range(5)];A_('sting-warm-short',w('n12','best')-.05,.26);st(a('m4')+.1,5,.25,.26);A_('crickets-2',w('d3','two')-.3,.20);A_('sting-playful-short',w('d3','potatoes')-.03,.24);A_('snore-1',e('m5')+.3,.55)
    A_('whoosh-slow-soft',a('n13')-.1,.20);A_.amb('crickets-1',a('n13'),a('n16')-.2,.10);A_('creak1',w('n13','crib')-.05,.28);st(a('n13')+.3,4,.35,.18,'carpet');A_('breath-1',w('m6','what')-.35,.24);st(a('n14'),3,.3,.20,'carpet');A_('doorClose_000',w('n14','goes')+.1,.24);A_('doorOpen_000',w('n14','he')-.1,.24);A_('breath-2',w('d4','what')-.35,.24);A_('squish-2',w('n15','hold')-.03,.20);A_('heartbeat-1',w('n15','wanted')-.05,.44);A_('heartbeat-1',w('n15','life')-.05,.44);A_('breath-3',a('w1')-.5,.34);A_('sting-warm-short',a('d5')-.15,.22)
    A_('impactBell_heavy_000',a('n16')-.1,.30);A_('props-zip',w('n16','packs')-.05,.44);A_('foley-fabric-touch',w('n16','rope')-.03,.44);A_('impactMetal_light_001',w('n16','hooks')-.03,.44);A_('sprinkle-1',w('n16','mints')-.03,.40);A_('whoosh-fast-soft',w('n16','turns')-.05,.34);st(w('n16','find'),4,.2,.24);A_('impactSoft_medium_000',e('n16')+.15,.44);A_('creak2',w('n17','picks')-.05,.34);A_('impactSoft_heavy_001',w('n17','heavier')-.05,.48);A_('sprinkle-1',w('n17','mints')-.03,.34)
    A_.amb('wind-2',a('n18'),END_,.10);A_('sting-playful-short',w('n18','bag')-.05,.28);A_('cloth3',w('n18','climb')-.05,.40);A_('squish-1',w('n18','in',2),.24);A_('foley-fabric-touch',w('n18','close')-.05,.40);A_('sting-minimal-short',w('n18','somebody')-.1,.30);A_('zipper-1',w('n18','closed')-.02,.60)

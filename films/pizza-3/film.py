import os,sys
_D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(os.path.dirname(_D),q) for q in('pizza_shared','watchman_shared')]
from pz import *
import pscript
at,wt,_L=setup_p(_D);LINES=pscript.lines(3);NAAM='pizza-3'
PLANTS={};NIYAM=dict(shot=(1.,3.2),lamba=6.5,raftar=(110,240),sfx_min=48,sfx_shuru=5)
SH=[('a1',0.),('a2',wt('n1','the',1,-.12)),('a3',wt('n1','and',2,-.12)),('a4',wt('n1','first',1,-.12)),('b1',at('n2',-.12)),('c1',at('d1',-.15)),('c2',wt('d1','it',1,-.12)),('c3',wt('d1','yes',1,-.35)),
 ('d1_',at('r1',-.12)),('d2_',at('n3',-.12)),('d3_',wt('n3','the',3,-.12)),('d4_',wt('n3','he',1,-.12)),('d5_',wt('n3','you',1,-.12)),('e1',at('d2',-.12)),
 ('f1',at('n4',-.10)),('f2',wt('n4',"you're",1,-.12)),('f3',wt('n4','a',1,-.12)),('f4',wt('n4','six',1,-.12)),('f5',wt('n4','a',2,-.12)),('f6',wt('n4','the',2,-.12)),('g1_',at('n5',-.12)),('g2_',wt('n5','ten',1,-.12)),('g3_',wt('n5','you',1,-.12)),('h1',at('n6',-.15)),('h2',wt('n6','ping',1,-.12)),
 ('i1',at('n7',-.12)),('i2',wt('n7','it',1,-.12)),('i3',wt('n7','then',1,-.12)),('i4',wt('n7','and',1,-.12)),('j1',at('n8',-.12)),('j2',wt('n8','twelve',1,-.12)),('j3',wt('n8','rolling',1,-.12)),('k1_',at('n9',-.15)),('k1b',wt('n9','ten',1,-.10)),('k2_',wt('n9','you',2,-.12)),('k3_',wt('n9','and',1,-.12)),('k4_',at('d3',-.10)),('k5_',at('k1',-.10)),
 ('l1',at('n10',-.12)),('l2',wt('n10','you',2,-.12)),('l3',wt('n10','and',1,-.12)),('m1',at('n11',-.12)),('m2',wt('n11','it',1,-.12)),('m3',at('k2',-.12)),('m4',at('g1',-.12)),('m5',at('n12',-.12)),('m6',wt('n12','he',1,-.12)),('m7',at('g2',-.10)),('m8',at('k3',-.10)),('m9',at('g3',-.10)),
 ('n1_',at('n13',-.12)),('n2_',wt('n13','the',2,-.12)),('n3_',wt('n13','and',1,-.12)),('n4_',at('k4',-.12)),('n5_',at('g4',-.12)),('o1',at('n14',-.12)),('o2',wt('n14','it',1,-.12)),('o3',wt('n14','and',1,-.12)),('o4',wt('n14','you',1,-.12)),
 ('p1',at('n15',-.12)),('p2',wt('n15',"it's",1,-.12)),('p3',wt('n15','and',1,-.12)),('p4',wt('n15',"that's",1,-.12)),('p5',wt('n15',"that's",2,-.12)),('p6',at('g5',-.12)),('q1',at('n16',-.12)),('q2',wt('n16','it',2,-.12)),('q3',wt('n16','a',1,-.12)),('q4',wt('n16','three',1,-.12)),
 ('r1_',at('n17',-.15)),('r2_',wt('n17','one',1,-.12)),('r3_',wt('n17','turn.',1,-.12) if False else at('n17')+7.05),('r4_',at('n17')+9.95),('s1',at('n18',-.15)),('s2',wt('n18','your',1,-.12)),('s3',wt('n18','he',1,-.12)),
 ('t1',at('g6',-.12)),('t2',wt('g6','the',1,-.12)),('t3',wt('g6','trucks',1,-.12)),('t4',wt('g6','elephants',1,-.12)),('t5',wt('g6','i',2,-.12)),('t6',wt('g6','then',1,-.12)),('t7',wt('g6','and',1,-.12)),
 ('u1',at('k5',-.12)),('u2',at('g7',-.12)),('u3',wt('g7','and',1,-.12)),('u4',at('k6',-.12)),('u5',at('g8',-.12)),('v1',at('n19',-.12)),('v2',wt('n19',"he's",1,-.12)),('v3',at('k7',-.30)),('w1',at('n20',-.12)),('w2',wt('n20','inside',1,-.12)),('w3',wt('n20','and',1,-.12)),
 ('x1',at('d4',-.12)),('x2',wt('d4','three',1,-.12)),('x3',at('n21',-.12)),('x4',at('d5',-.62)),('x5',at('d5',-.02)),('y1',at('d6',-.15)),('y2',wt('d6','i',2,-.12)),('y3',wt('d6','what',1,-.12)),('z1',at('n22',-.12)),('z2',wt('n22','and',1,-.12)),('z3',at('n23',-.12)),('z4',wt('n23','of',1,-.12)),('A1',at('k8',-.12)),('A3',_L['k8'][1]+.02)]
END_=round(_L['g9'][1]+1.5,2)
tr3=lambda t:tray(t,z=1.60,x=.40)
tr4=lambda t:tray(t,z=1.60,x=.24,f=-.26)
FLAT=lambda z=.15:np.diag([1.,1.,z])
HX=-9.6;HY=3.4;HZ=WR+.9;HUB=(HX,HY,HZ)
TX_=5.4;TY=.15                    # judge's table
DAY='din'
class Kahani(PB):
    cuts=[(n,round(SH[i+1][1] if i+1<len(SH) else END_,3)) for i,(n,_) in enumerate(SH)];END=END_
    def people(s):
        P=super().people();s.elf=roshan(haathi(),.2);s.trk=truck();return P
    def me(s,t,W,H,keys,A,props=(),L=None,**k):return s.go(t,W,H,'mela',L or DAY,keys,A,list(props),**k)
    def table(s,x=None,y=None,jk=True,piz=False):
        x=TX_ if x is None else x;y=TY if y is None else y;return [s.mz.at((x,y,0))]+([s.kh_.at((x+1.35,y+.35,0)),s.jk.at((x+1.35,y+.28,1.62),k=1.05)] if jk else [])
    def stand(s,a=.0,cab=True):return s.wheel(HUB,a,cab=cab)+[s.tk.at(HUB)]
    TP=PI/2-.0                                   # turn that brings cabin 0 to the top: angle b=-a=PI/2
    CCP=(2.9,3.0)
    def runners(s,t,x0=0.,v=3.,y=(-.7,.0,.7)):return [(f'run{i}',{**bhaag(t*2.1+i*.3),**{k:v_ for k,v_ in tr3(t).items() if k=='hR'}},face('gussa',eyes='dot',mouth='grit'),(x0-i*.9+v*t,y[i]),PI*1.5) for i in range(3)]
    def trays(s,A,r=.30,dy=0.):
        """a pizza on the raised hand of each"""
        return [s.pz.at(s.T[n].bones(q,p,h)['aR'][2]+np.array([0,0,.05]),Ry(.0),r) for n,q,f,p,h in A]
    # ---------------------------------------------------------------- the fair
    def a1(s,t,T,W,H):return ginti(s.me(t,W,H,[(0,((9.5-.5*t,-13.5,6.2),(-2.6,4.,3.6),62,-.04))],[],s.stand(-.25*t-PI/2)+s.table()+[s.cc.at((*s.CCP,0))],free=True),3650,3650,t,1500,190,1.25)
    def a2(s,t,T,W,H):return s.me(t,W,H,[(0,((-1.5,-7.5,1.1),(-6.6,5.,5.0),66,.06))],[('kid1',chal(t*1.1),face('hasna'),(-4.4+.8*t,-.4),PI*1.5+.2),('chacha',{**khada(t),'head':(0,.2,0)},face('khush'),(-2.6,2.0),PI*2-.6)],s.stand(-.25*(t+2)-PI/2),free=True)
    def a3(s,t,T,W,H):
        A=[(f'run{i}',{**khada(t+i),'hR':tr3(t)['hR'],'head':(.1*S_(t+i),0,0)},face('ghamand',eyes='dot',mouth='smirk'),(-2.0+1.05*i,-.1+.15*(i%2)),PI) for i in range(3)]+[('n15h',{**tr3(t)},face('gussa',eyes='dot',mouth='line'),(1.25,-.25),PI)];im=s.me(t,W,H,[(0,((.4,-5.4,1.35),(-.25,0,1.35),54,-.04))],A,s.trays(A));return neem(im,'THE GREAT PIZZA RACE',960,130,980,t)
    def a4(s,t,T,W,H):
        im=s.me(t,W,H,[(0,((TX_+.75,-1.9,1.05),(TX_+1.33,.4,1.30),46,.05))],[],s.table());return FX.sparkle(im,*s.px((TX_+1.60,.2,1.66)),150*abs(S_(t*3))+20,1.,t)
    LN=(-2.2,-.15)
    def b1(s,t,T,W,H):p=s.LN;A=[('n15h',{**tr3(t),'head':(0,-.04,0)},face('gussa',eyes='dot',mouth='flat',brow=(-.02,.2)),p,PI)];return s.me(t,W,H,[(0,((p[0]+.55,p[1]-2.8,1.05),(p[0]-.05,p[1],1.32),48,.05))],A+[('run2',{**khada(t)},face('normal',eyes='dot',look=(-.4,0)),(p[0]-1.15,.15),PI)],s.trays(A[:1]))
    DB=(TX_-.05,.95)
    def dq(s,t,**k):return {**khada(t),'hL':dict(p=(-.06,.30,.72),hand='hold',dir=(.0,.2,1),z='top',over=takht),**k}
    def c1(s,t,T,W,H):
        m=s.m('d1');p=s.DB;n=1+int(t>wt('d1','one',2)-s.t0)+0;f=t>wt('d1','five')-s.t0-.1;return s.me(t,W,H,[(0,((p[0]-.55,p[1]-3.1,1.25),(p[0],p[1],1.14),48,.04))],[('dib',s.dq(t,**{'head':(0,.02,.04*m),'hR':dict(p=(.36,.24,1.16),hand='hold' if f else 'point',dir=(.1,.2,1),z='top',**(dict(over=ghadi) if f else {}))}),face('normal',eyes='dot',brow=(-.02,.12),**talk(m,'flat')),p,PI)],s.table())
    def c2(s,t,T,W,H):
        m=s.m('d1');p=s.DB;w=wt('d1','table')-s.t0;k=.05*math.exp(-6*max(t-w,0))*(t>w);return s.me(t,W,H,[(0,((p[0]+.75,p[1]-2.7,1.35),(p[0],p[1]-.1,1.02),50,-.05))],[('dib',{**khada(t),'lean':.10,'head':(0,-.02,.04*m),'hR':dict(world=(p[0]-.28,p[1]-.75,.80+k+.12*max(0,1-abs(t-w+.12)*7)),hand='point',dir=(0,.3,-1),z='top')},face('gussa',eyes='dot',brow=(-.02,.2),**talk(m,'flat')),p,PI)],s.table())
    def c3(s,t,T,W,H):
        m=s.m('d1');p=s.DB;cl=t<.55;return s.me(t,W,H,[(0,((p[0]-.25,p[1]-1.9,1.25),(p[0],p[1],1.18),44,.03))],[('dib',s.dq(t,**{'head':(0,-.10 if cl else .05,.03*m),'hR':dict(p=(.10,.28,1.06),hand='fist',dir=(-.3,.1,1),z='top') if cl else dict(p=(.27,.05,.68))}),face('normal',eyes='closed' if cl else 'half',look=(0,0),**talk(m,'flat')),p,PI)],s.table())
    RB=(-1.25,.10)
    def d1_(s,t,T,W,H):
        m=s.m('r1');p=s.LN;A=[('n15h',{**tr3(t),'head':(-.35,0,0)},face('normal',eyes='dot',look=(.6,0),mouth='line'),p,PI),('ruby',{**ishara((-.55,.5,.95),'L',t,.95),'head':(.3,.05,.05*m)},face('khush',eyes='dot',look=(-.5,0),**talk(m,'smile')),s.RB,PI)];return s.me(t,W,H,[(0,((-1.75,-3.0,1.15),(-1.68,0,1.22),50,-.04))],A,s.trays(A[:1]))
    def top0(s,a=0.):
        """turn that puts cabin 0 at the angle a from the top"""
        return -PI/2+a
    def d2_(s,t,T,W,H):
        a=s.top0(.03*S_(t));w=wt('n3','top')-s.t0;q=s.cpos(HUB,a,0);u=float(E3(min(max((t-.2)/max(w,.3),0),1)));e=lerp(np.array([-4.,-9.,1.6]),np.array([q[0]+.7,q[1]-4.6,q[2]-1.6]),u);l=lerp(np.array([HX,HY,5.]),q+[0,0,-.75],u);return s.me(t,W,H,[(0,(tuple(e),tuple(l),lerp(66,46,u),.04))],s.log(HUB,a,f={n:face('khush',eyes='dot',mouth='smile') for n in s.T},g={n:{'hL':dict(p=(-.27,.20,.80)),'hR':dict(p=(.27,.20,.80))} for n in s.T},only=(0,2,10)),s.stand(a)+s.kutta_c(HUB,a),free=True)
    def kab(s,t,W,H,a,f,q=None,az=.5,d=3.2,dz=.0,fov=44,roll=.03,hub=HUB,st=True,only=(0,),lk=(0,0,-.82),**k):
        """close on grandpa's cabin"""
        c0=s.cpos(hub,a,0);A=s.log(hub,a,f={'gino':f,**{n:face('khush',eyes='dot',mouth='smile') for n in s.T if n!='gino'}} if only!=(0,) else {'gino':f},g={'gino':q or {}},only=only);s.pas=True;R_=s.me(t,W,H,[(0,(tuple(c0+np.array([az,-d,-1.35+dz])),tuple(c0+np.array(lk)),fov,roll))],A,(s.stand(a) if st else s.wheel(hub,a))+s.kutta_c(hub,a),free=True,**k);s.pas=False;return R_
    REST={'hL':dict(p=(-.24,.24,.74),hand='flat',dir=(.5,.7,0),z='top'),'hR':dict(p=(.24,.24,.74),hand='flat',dir=(-.5,.7,0),z='top')}
    def d3_(s,t,T,W,H):return s.kab(t,W,H,s.top0(),face('khush',eyes='dot',look=(0,.3),mouth='smile'),{**s.REST,'head':(.2*S_(t),-.05,0)},-.6,3.4)
    def d4_(s,t,T,W,H):return s.kab(t,W,H,s.top0(),face('khush',eyes='dot',look=(0,.3),mouth='smile'),{**s.REST,'hR':dict(p=(.47+.05*S_(t*12),.14,1.02),hand='open',dir=(.2+.35*S_(t*12),0,1),z='top')},.4,2.9,fov=42)
    def d5_(s,t,T,W,H):u=E3((t-.35)/.4);p=s.LN;A=[('n15h',{**tr3(t),'head':(.35-.75*u,.12-.20*u,0)},face('dukhi',eyes='dot',look=(-.5+.8*u,-.5+.7*u),mouth='line'),p,PI)];return s.me(t,W,H,[(0,((p[0]-.35,p[1]-2.0,1.20),(p[0],p[1],1.24),44,.03))],A,s.trays(A))
    def e1(s,t,T,W,H):
        m=s.m('d2');w=wt('d2','go')-s.t0;u=float(out((t-w+.05)/.14,2));p=(1.6,.75);return s.me(t,W,H,[(0,((p[0]-.5,p[1]-3.0,1.25),(p[0],p[1],1.22),50,.05))],[('dib',{**khada(t),'head':(0,.05,.05*m),'hR':dict(p=(.30,.16+.24*u,1.62-.72*u),hand='hold',dir=(.2,.3+.8*u,1-1.1*u),z='top',over=jhanda)},face('gussa',eyes='dot',brow=(-.02,.2),**talk(m,'flat')),p,PI)],s.stand(-PI/2) if False else [])
    # ---------------------------------------------------------------- the race
    def daur(s,t,W,H,x,v,az=-.6,d=4.4,z=.95,fov=54,roll=.05,ln=0.,y=-.35,ex=(),A=(),z0=0.,f=None,look_=.4,side=0.):
        """nico runs along +x with his pizza"""
        X=x+v*t;p=(X,y+side,z0);q={**bhaag(t*2.6,1.05),'side':-.16*ln,'hR':dict(p=(.24,-.26,1.60),hand='flat',dir=(.4,-.8,.1),z='top')};a=('n15h',q,f or face('khush',eyes='dot',mouth='smirk'),p,PI*1.5-.30);P_=s.T['n15h'].bones(q,p,a[4])['aR'][2];return s.me(t,W,H,[(0,((X+az,y-d,z),(X+look_,y+.1,1.05+z0*.5),fov,roll))],[a]+list(A),[s.pz.at(P_+np.array([.0,0,.05]),Ry(.34*ln),.32)]+list(ex)+[dhund([((X-.45-.30*i,y+.06*(-1)**i,.08+.03*i),.05+.025*i) for i in range(4)],'#f0d9a0',.2)] if z0<=0 else [s.pz.at(P_+np.array([0,0,.05]),Ry(.34*ln),.32)]+list(ex),free=True)
    def f1(s,t,T,W,H):A=s.runners(t,-1.2,3.2);return s.me(t,W,H,[(0,((2.6,-4.2,.9),(-.4+2.2*t,.0,1.0),58,.06))],A,s.trays(A),free=True)
    def f2(s,t,T,W,H):return s.daur(t,W,H,-8.,8.5,az=-1.2,A=s.runners(t,-13.,3.))
    def f3(s,t,T,W,H):
        w=wt('n4','haystack')-s.t0;X0=1.5-9*w;u=min(max((t-w+.33)/.66,0),1);z=1.55*S_(PI*u);return s.daur(t,W,H,X0,9.,az=0.,d=5.0,z=.8,z0=z,ex=[s.hay.at((1.5,-.35,0),Rz(PI/2))],roll=-.05)
    def f4(s,t,T,W,H):
        X0=-6.5;L=[];r=np.random.default_rng(2)
        for i in range(6):
            x=-3.4+1.05*i;d=abs(X0+8.5*t-x);hop=.22*math.exp(-(d/.9)**2);L.append((s.gt if i%2 else s.gt2).at((x,(-1.05,.55)[i%2],hop),Rz((.5,-.4,.9,-1.,.2,-.6)[i])))
        return s.daur(t,W,H,X0,8.5,az=-.4,d=4.6,z=1.0,ln=.8*S_(t*7),ex=L,side=.0)
    def f5(s,t,T,W,H):
        B=[('tuba',{**khada(t),'side':.06*S_(t*8),'hL':dict(p=(-.14,.28,.92),hand='fist',z='top'),'hR':dict(p=(.14,.28,.92),hand='fist',z='top')},face('neend',eyes='closed',mouth='o',k=.5),(1.2,.45),PI),*[(n,{**khada(t+i),'side':.06*S_(t*8+i),'hL':dict(p=(-.14,.28,.92),hand='fist',z='top'),'hR':dict(p=(.14,.28,.92),hand='fist',z='top')},face('neend',eyes='closed',mouth='o',k=.5),(x_,.45),PI) for i,(n,x_) in enumerate((('chacha',2.5),('bhai',3.8)))]];return s.daur(t,W,H,-4.5,8.,az=-.2,d=4.6,A=B,ex=[s.tb_.at((x_+.10,.11,.72),Rz(PI)@Ry(.05*S_(t*8+x_))) for x_ in(1.2,2.5,3.8)],roll=-.04,side=.0,ln=.6*S_(t*6))
    def f6(s,t,T,W,H):
        A_=[(wt('n4','left',1)-s.t0,1.),(wt('n4','right',1)-s.t0,-1.)];S1=[(wt('n4','left',2)-s.t0,1.),(wt('n4','right',2)-s.t0,-1.)];l=x=0.
        for a,b in A_:u=float(E3((t-a+.1)/.28));l=l*(1-u)+b*u
        for a,b in S1:u=float(E3((t-a+.1)/.32));x=x*(1-u)+b*u
        l,x=-l,-x;p=(.55*x,-.3);q={**chal(t*2.2,.9),'side':-.12*(l-x*.6),'hR':dict(p=(.60,.08,1.44),hand='flat',dir=(1,.2,.1),z='top'),'hL':dict(p=(-.44,.10,1.02),hand='open',dir=(-1,.1,.2),z='top')};P_=s.T['n15h'].bones(q,p,PI)['aR'][2];return s.me(t,W,H,[(0,((.0+.1*x,-3.6,1.0),(.0,0,1.12),52,.03*x))],[('n15h',q,face('khush',eyes='dot',look=(-.4,-.2),mouth='smirk'),p,PI)]+[(n,{**taali(t+i)},face('hasna'),(xx,2.6),PI) for i,(n,xx) in enumerate((('kid1',-2.2),('bhai',2.1)))],[s.pz.at(P_+np.array([0,0,.05]),Ry(.22*(l-x*.6)),.34)])
    def jeet(s,t,W,H,keys,v=0.,x=2.6,f=None,q=None,A=(),ex=(),piz=True,h=PI*1.5-.3,**k):
        p=(x+v*t,-.25);qq=q or ({**bhaag(t*2.2),'hR':dict(p=(.24,-.26,1.60),hand='flat',dir=(.4,-.8,.1),z='top')} if v else tr4(t));P_=s.T['n15h'].bones(qq,p,h)['aR'][2];return s.me(t,W,H,keys,[('n15h',qq,f or face('khush',eyes='dot',mouth='smile'),p,h)]+list(A),([s.pz.at(P_+np.array([0,0,.05]),k=.32)] if piz else [])+s.table()+list(ex),**k)
    def DBA(s,t,f=None,**q):return ('dib',s.dq(t,**{'hR':dict(p=(.34,.26,1.08),hand='hold',dir=(.1,.2,1),z='top',over=ghadi),**q}),f or face('normal',eyes='dot',look=(-.4,0),mouth='flat'),s.DB,PI)
    def g1_(s,t,T,W,H):
        w=wt('n5','one')-s.t0;im=s.me(t,W,H,[(0,((s.DB[0]-.3,s.DB[1]-2.0,1.2),(s.DB[0],s.DB[1],1.15),44,.04))],[s.DBA(t,**{'head':(.2,-.12,0)})],s.table());return neem(im,'4:00',1420,300,300,t-w+.1,(52,34,96)) if t>w-.1 else im
    def g2_(s,t,T,W,H):return s.jeet(t,W,H,[(0,((3.0,-4.6,1.1),(3.9,.1,1.05),56,.04))],2.2,.8,A=[s.DBA(t)])
    def g3_(s,t,T,W,H):
        w=wt('n5','jacket')-s.t0;im=s.jeet(t,W,H,[(0,((2.9,-1.9,1.25),(2.55,-.2,1.22),46,-.04)),(w-.25,((3.6,-1.0,1.25),(TX_+1.32,.4,1.30),30,.03))],0.,2.5,f=face('chamak',eyes='star',mouth='smile'),A=[s.DBA(t)] if t>w-.25 else []);return FX.sparkle(im,*s.px((TX_+1.6,.2,1.68)),130*abs(S_(t*4)),1.,t) if t>w else im
    def h1(s,t,T,W,H):
        w=wt('n6','above')-s.t0;u=E3((t-w+.1)/.35);q={**tr4(0.),'head':(.0,.30*u,0)};return s.jeet(0.,W,H,[(0,((2.75-.05*t,-2.4+.1*t,1.0),(2.5,-.2,1.20),46,.03))],0.,2.5,f=face('khush',eyes='dot',mouth='smile') if t<w else face('hairan',eyes='wide',look=(-.2,-.8),mouth='o',k=.4),q=q)
    def h2(s,t,T,W,H):
        w=.12;v=max(t-w,0);p=np.array([HX,HY-1.32,HZ]);q=p+np.array([.5*v,-.8*v,1.2*v-4.9*v*v]);return s.me(t,W,H,[(0,((HX+1.6,HY-4.6,HZ-.5),(HX,HY-1.0,HZ-.25*v),40,-.05))],[],s.stand(-PI/2+.02*S_(t*40)*math.exp(-4*v)*(t>w))+[s.pc_.at(q if t>w else p,Rz(-PI/2)@Rx(v*9),1.1)],free=True,shake_=.05*math.exp(-6*v)*(t>w))
    def i1(s,t,T,W,H):return s.me(t,W,H,[(0,((3.3,-2.6,1.2),(2.7,1.6,3.9-1.2*t),58,.06))],[],[s.cc.at((*s.CCP,0)),s.pc_.at((2.9,2.6,6.6-1.9*t),Ry(t*5)@Rz(t*3),1.7)],free=True)
    def i2(s,t,T,W,H):
        w=wt('n7','cotton')-s.t0;v=max(t-w,0);q=(2.9,2.75,max(1.62,1.62+7*(w-t)));r=np.random.default_rng(2);D=[((2.9+math.cos(a)*v*1.3*k,2.8+math.sin(a)*v*.8*k,1.7+1.6*v*k-3*v*v),.12*k*math.exp(-1.2*v)) for a,k in zip(r.uniform(0,6.28,12),r.uniform(.5,1.2,12))];return s.me(t,W,H,[(0,((3.6,-.3,1.55),(2.9,2.9,1.35),48,-.05))],[('kid1',{**khada(t),'head':(0,.1,0),'hR':dict(p=(.26,.24,1.08),hand='open',z='top')},face('hairan',look=(-.4,-.2)) if t>w else face('khush'),(4.15,3.0),PI+.3)],[s.cc.at((*s.CCP,0)),s.pc_.at(q,Ry(1.2)@Rz(.4),1.5)]+([dhund(D,'#ff9fd0',.3)] if 0<v<1.1 else []),shake_=.04*math.exp(-6*v)*(t>w))
    def i3(s,t,T,W,H):
        w=wt('n7','another')-s.t0;v=max(t-w,0);p=np.array([HX,HY-1.32,HZ]);return s.me(t,W,H,[(0,((HX-2.2,HY-5.2,HZ+.6),(HX,HY-1.0,HZ-.2),44,.06))],[],s.wheel((HX+.05*S_(t*30)*min(v*3,1),HY,HZ-.10*min(v*2,1)),-PI/2+.10*min(v,1)**2)+[s.tk.at(HUB),s.pc_.at(p+[.3*v,-.9*v,1.*v-4.9*v*v],Rz(-PI/2)@Rx(v*9),1.1)],free=True)
    def roll(s,x):
        """hub and turn when the free wheel stands at x"""
        return (x,HY,WR+.02),-PI/2+.3+(x-HX)/WR
    def i4(s,t,T,W,H):
        w=wt('n7','rolls')-s.t0;v=max(t-w+.35,0);z=max(WR+.02,HZ-4.9*v*v) if v>0 else HZ;hit=v>.43;x=HX+1.3*max(v-.43,0)**1.6;a=-PI/2+.3+(x-HX)/WR;F_=s.log((x,HY,z),a);return s.me(t,W,H,[(0,((HX+7.5,-11.5,2.2),(HX+.8,HY,6.4),62,.06))],F_,s.wheel((x,HY,z),a)+[s.tk.at(HUB),dhund(dust((x,HY-1.,.1),max(v-.43,0),18,.32,spread=3.),'#d8c8a0',.2) if hit else None],free=True,shake_=.30*math.exp(-4*max(v-.43,0))*hit)
    def j1(s,t,T,W,H):x=-6.5+2.6*t;c_,a=s.roll(x);return s.me(t,W,H,[(0,((x+7.4,-6.4,.55),(x+.5,HY,6.0),68,.10))],s.log(c_,a),s.wheel(c_,a),free=True,shake_=.015)
    def j2(s,t,T,W,H):
        x=-3.6+2.6*t;c_,a=s.roll(x);i=8 if t<.95 else 2;q=s.cpos(c_,a,i);return s.me(t,W,H,[(0,(tuple(q+[.8,-4.2,-.7]),tuple(q+[0,0,-.8]),50,.10))],s.log(c_,a),s.wheel(c_,a),free=True)
    def j3(s,t,T,W,H):
        x=-1.5+3.6*t;c_,a=s.roll(x);r_=lambda n,X,i:(n,bhaag(t*2.4+i),face('dara',mouth='shout'),(X+2.6*t,-1.5-.4*(i%2)),PI*1.5);return s.me(t,W,H,[(0,((x-9.5,-9.5,5.2),(x+7.5,2.,2.6),66,.12))],s.log(c_,a)+[r_('kid1',5.,0),r_('kid2',6.2,1),r_('nurse',7.4,2),r_('kow',4.0,3)],s.wheel(c_,a)+s.table(),free=True,shake_=.02)
    # ---------------------------------------------------------------- the choice
    def k1_(s,t,T,W,H):return s.jeet(t,W,H,[(0,((1.05,-1.35,1.35),(TX_+.1,.2,.95),52,.03))],0.,2.4,q={**tr3(t),'head':(.05,0,0)},A=[s.DBA(t,face('khush',eyes='dot',look=(-.4,0),mouth='smile'),**{'hR':dict(p=(.42,.24,.98),hand='open',dir=(.6,.5,.4),z='top')})]) if False else s.jeet(t,W,H,[(0,((2.9,-2.3,1.15),(2.45,-.2,1.20),46,.04))],0.,2.4,f=face('normal',eyes='dot',look=(.6,0),mouth='line'),q={**tr4(t),'head':(-.35,0,0)})
    def k1b(s,t,T,W,H):return s.me(t,W,H,[(0,((1.6,-.9,1.35),(TX_+.45,.3,1.02),50,-.03))],[s.DBA(t,face('khush',eyes='dot',look=(-.5,0),mouth='smile'),**{'hR':dict(p=(.42,.26,1.0),hand='open',dir=(.7,.5,.4),z='top')})],s.table())
    def k2_(s,t,T,W,H):x=.0+2.2*t;c_,a=s.roll(x-3.);w=.75;return s.me(t,W,H,[(0,((x+6.0,-5.6,1.2),(x-2.4,HY,5.2),62,.10))],s.log(c_,a),s.wheel(c_,a),free=True) if t<w else s.jeet(t,W,H,[(0,((1.9,-1.7,1.2),(2.4,-.2,1.24),42,-.04))],0.,2.4,f=face('normal',eyes='wide',look=(-.6,-.2),mouth='line'),q={**tr3(t),'head':(.10,.05,0)},h=PI-.85)
    def k3_(s,t,T,W,H):
        w=wt('n9','throw')-s.t0;v=max(t-w-.06,0);z0=1.52;z=z0+5.2*(1-math.exp(-2.6*v))+1.5*v;cr=t<w+.02;q={**khada(t),'hip':(0,0,-.16 if cr else .10),'lean':0,'head':(0,.16 if cr else .34,0),'hR':dict(p=(.24,.40,.74 if cr else 1.62),hand='flat',dir=(.6,.2,.4),z='top'),'hL':dict(p=(-.24,.40,.74 if cr else 1.62),hand='flat',dir=(-.6,.2,.4),z='top')};p=(2.4,-.25);u=float(E3((t-w-.02)/.5));pz=(p[0],p[1]-.36+.24*u,(.735 if cr else z));return s.me(t,W,H,[(0,((3.1,-3.6+.6*u,.75),(2.4,-.1,1.45+(z0+5.2*(1-math.exp(-2.6*v))+1.5*v-1.9)*u),58,.05))],[('n15h',q,face('gussa',eyes='dot',look=(0,-.5),mouth='grit') if cr else face('gussa',eyes='dot',look=(0,-.8),mouth='shout',k=.8),p,PI)][:int(u<.97)],[s.pz.at(pz,Rz(t*12)@Rx(.12),.34)],free=True)
    def k4_(s,t,T,W,H):
        m=s.m('d3');return s.me(t,W,H,[(0,((s.DB[0]-.45,s.DB[1]-2.4,1.2),(s.DB[0],s.DB[1],1.18),48,-.05))],[('dib',{**khada(t),'hip':(0,0,.05*S_(PI*min(t/.2,1))),'head':(0,.05,.05*m),'hL':dict(p=(-.38,.22,1.16),hand='open',dir=(-.4,.3,1),z='top'),'hR':dict(p=(.38,.22,1.16),hand='open',dir=(.4,.3,1),z='top')},face('hairan',look=(-.5,-.3),**talk(m,'shout')),s.DB,PI)],s.table())
    def k5_(s,t,T,W,H):
        m=s.m('k1');X=1.8-7.5*t;return s.me(t,W,H,[(0,((X-1.6,-4.0,1.0),(X-.3,.3,1.1),54,.06))],[('n15h',{**bhaag(t*2.8,1.1),'head':(-.35,.05,0)},face('gussa',eyes='dot',look=(.4,0),**talk(m,'grit')),(X,.3),PI*.5+.35)],[dhund([((X+.45+.3*i,.3+.06*(-1)**i,.08+.03*i),.05+.03*i) for i in range(5)],'#f0d9a0',.2)],free=True)
    # ---------------------------------------------------------------- the stop
    XN=3.38+.42                                  # nico stands so far in front of the hub
    def dhk(s,t,k=1.,z=.95):j=.012*S_(t*39)*k;return {**dhakka(t,k),'hL':dict(p=(-.24,.48,.92+j),hand='stop',dir=(0,.6,1),z='top'),'hR':dict(p=(.20,.48,.80-j),hand='stop',dir=(0,.6,1),z='top')}
    def rok(s,t,W,H,x,keys,q=None,f=None,n='n15h',spin=0.,A=None,ex=(),h=PI*.5+.70,shake_=0.,logs=True,**k):
        """nico holds the rolling wheel; hub at x"""
        c_=(x,HY,WR+.02);a=-PI/2+.3+(x-HX)/WR+spin;return s.me(t,W,H,keys,(s.log(c_,a) if logs else [])+[(n,q or s.dhk(t),f or face('dard',mouth='grit',sweat=1),(x+s.XN,HY-.75),h)]+list(A or []),s.wheel(c_,a)+list(ex),free=True,shake_=shake_,**k)
    def l1(s,t,T,W,H):
        x=-1.2+3.4*t;X=6.4;c_,a=s.roll(x);u=E3(t/.4);return s.me(t,W,H,[(0,((X+3.6,-3.6,1.0),(X-2.6,HY-.4,3.4),66,.08))],s.log(c_,a)+[('n15h',{**(bhaag(t*2.6) if t<.35 else khada(t))},face('gussa',eyes='dot',mouth='grit'),(X+1.2*(1-u),HY-.75),PI*.5+.2)],s.wheel(c_,a),free=True,shake_=.02)
    def l2(s,t,T,W,H):
        x=1.5+.75*t;X=6.4;c_,a=s.roll(x);u=E3((t-.1)/.3);return s.me(t,W,H,[(0,((X-1.5,HY-4.6,.9),(X-.45,HY-.7,1.55),56,-.06))],[('n15h',{**khada(t),'lean':.18*u,'fL':dict(p=(-.12,-.30*u,0),pitch=.3*u),'hL':dict(p=(-.20,.40*u+.05,.7+.45*u),hand='stop',dir=(0,.6,1),z='top'),'hR':dict(p=(.20,.40*u+.05,.7+.40*u),hand='stop',dir=(0,.6,1),z='top')},face('gussa',eyes='dot',mouth='grit'),(X,HY-.75),PI*.5+.35)],s.wheel(c_,a),free=True)
    def l3(s,t,T,W,H):
        w=wt('n10','hits')-s.t0;X=6.4;hub0=X-s.XN;x=hub0-5.*max(w-t,0) if t<w else hub0+.7*float(out((t-w)/.5));hit=t>w;im=s.me(t,W,H,[(0,((X+1.6,-4.0,1.1),(X-1.0,HY-.3,1.9),62,.07))],s.log(*s.roll(x))+[('n15h',s.dhk(t) if hit else {**khada(t),'lean':.18,'hL':dict(p=(-.20,.44,1.12),hand='stop',dir=(0,.6,1),z='top'),'hR':dict(p=(.20,.44,1.08),hand='stop',dir=(0,.6,1),z='top')},face('dard',mouth='grit',sweat=1) if hit else face('gussa',eyes='dot',mouth='grit'),(max(x,hub0)+s.XN,HY-.75),PI*.5+.45)],s.wheel(*s.roll(x))+([dhund(dust((x+s.XN,HY-.8,.1),t-w,14,.18,spread=2.),'#d8c8a0',.2)] if hit else []),free=True,shake_=.26*math.exp(-4*max(t-w,0))*hit);return FX.pop(im,*s.px((X-.45,HY-.9,1.1)),t-w,620,3) if hit else im
    def lakeer(s,x0,x1):
        """two furrows in the grass"""
        T=Thing();[T.box((x0+x1)/2,HY-.75+q*.13,.0,max(x1-x0,.02),.11,.03,'#7a5230',bevel=.005) for q in(-1,1)];[T.ball(x0+(x1-x0)*i/14,HY-.75+q*.24,.02,.06,'#8f6238',sub=2,sq=(1.2,.8,.7)) for i in range(15) for q in(-1,1)];return T.at()
    def m1(s,t,T,W,H):
        x=3.2+1.7*t;return s.rok(t,W,H,x,[(0,((x+s.XN+1.1,HY-3.0,.42),(x+s.XN+.15,HY-.75,.42),50,.05))],ex=[s.lakeer(6.4,x+s.XN-.05),dhund([((x+s.XN+.25+.12*i,HY-.75+.16*(-1)**i,.08+.05*S_(t*17+i)),.030+.012*(i%3)) for i in range(6)],'#a9794a',.1)],logs=False,shake_=.02)
    def m2(s,t,T,W,H):
        w=wt('n11','but')-s.t0;x=6.6+(1.1*t-.33*t*t if t<w else 1.1*w-.33*w*w+.55*(t-w));return s.rok(t,W,H,x,[(0,((x+s.XN+2.9,-3.4,1.2),(x+2.1,HY-.3,2.2),64,.08)),(w-.1,((x+s.XN+.6,-1.2,1.1),(x+s.XN-.5,HY-.6,1.5),56,-.07))],ex=[s.lakeer(6.4,x+s.XN-.05)],shake_=.012)
    def m3(s,t,T,W,H):m=s.m('k2');x=8.0+.35*t;return s.rok(t,W,H,x,[(0,((x+s.XN+.1,HY-2.9,1.15),(x+s.XN-.35,HY-.72,1.12),46,.05))],q={**s.dhk(t),'head':(.35,.25,.05*m)},f=face('dard',eyes='squeeze',sweat=1,**talk(m,'grit')),logs=False,shake_=.01,h=PI*.5+.85)
    def udta(s,t,W,H,a0,v,f,x=8.4,az=.5,d=3.6,q=None,fov=50,roll=.05,dl=(0,0,-.85)):
        """follows grandpa's cabin on the turning wheel; angle a0 (0 = in front low side) grows with v"""
        c_=(x+.3*t,HY,WR+.02);a=a0+v*t;c0=s.cpos(c_,a,0);s.pas=True;R_=s.me(t,W,H,[(0,(tuple(c0+np.array([az,-d,-1.4])),tuple(c0+np.array(dl)),fov,roll))],s.log(c_,a,f={'gino':f},g={'gino':q or {}}),s.wheel(c_,a)+s.kutta_c(c_,a),free=True);s.pas=False;return R_
    CH_={'hL':dict(p=(-.42,.26,.94),hand='open',dir=(-.4,.4,1),z='top'),'hR':dict(p=(.42,.26,.94),hand='open',dir=(.4,.4,1),z='top')}
    def m4(s,t,T,W,H):m=s.m('g1');return s.udta(t,W,H,-PI*1.02,1.0,face('gussa',eyes='wide',brow=(.1,.1),look=(.3,.5),**talk(m,'shout')),q={**s.CH_,'head':(-.2,-.05,.05*m)})
    def m5(s,t,T,W,H):
        w=wt('n12','over')-s.t0;x=8.8;c_=(x,HY,WR+.02);a=-PI*.72+1.5*t;return s.me(t,W,H,[(0,((x+2.6,-8.2,1.6),(x+.6,HY,6.8),68,.05)),(1.05,((x+s.XN+.2,HY-3.2,1.1),(x+s.XN-.25,HY-.7,1.2),46,-.04))],s.log(c_,a)+[('n15h',{**s.dhk(t),'head':(.3,.45+.05*S_(t*2),0)},face('hairan',eyes='wide',look=(.3,-.7),mouth='line',sweat=1),(x+s.XN,HY-.75),PI*.5+.75)],s.wheel(c_,a)+s.kutta_c(c_,a),free=True)
    def m6(s,t,T,W,H):x=8.9;c_=(x,HY,WR+.02);a=-.5+1.0*t;return s.me(t,W,H,[(0,((x+s.XN+1.6,-4.2,1.3),(x+2.7,HY-.4,1.95),62,.05))],s.log(c_,a)+[('n15h',{**s.dhk(t),'head':(.2,.25,0)},face('hairan',eyes='wide',look=(.2,-.4),mouth='line',sweat=1),(x+s.XN,HY-.75),PI*.5+.35)],s.wheel(c_,a)+s.kutta_c(c_,a),free=True)
    def m7(s,t,T,W,H):m=s.m('g2');return s.udta(t,W,H,-.12,.35,face('gussa',eyes='wide',brow=(.1,.1),look=(.3,.4),**talk(m,'shout')),x=9.0,q={**s.CH_,'head':(-.2,-.05,.05*m)},d=2.9,fov=46)
    def m8(s,t,T,W,H):m=s.m('k3');x=9.1;return s.rok(t,W,H,x,[(0,((x+s.XN+.5,HY-2.7,1.2),(x+s.XN-.10,HY-.75,1.18),46,.04))],q={**s.dhk(t),'head':(.5,.10,.05*m)},f=face('gussa',eyes='wide',look=(.2,-.2),sweat=1,**talk(m,'shout')),logs=False,h=PI*.5+.90)
    def m9(s,t,T,W,H):m=s.m('g3');return s.udta(t,W,H,.35,.5,face('gussa',eyes='dot',look=(.3,.3),**talk(m,'shout')),x=9.1,az=-.5,q={**s.CH_,'head':(-.1,-.05,.05*m)},d=2.9,fov=46,roll=-.04)
    # ---------------------------------------------------------------- apron and hat
    XA=9.3
    def nn(s):return np.array([s.XA+s.XN,HY-.75,0.])
    def n1_(s,t,T,W,H):
        w=wt('n13','string')-s.t0;u=E3((t-w+.45)/.45);p=s.nn();return s.rok(t,W,H,s.XA,[(0,((p[0]+1.5,p[1]-2.5,1.0),(p[0]+.05,p[1],.90),46,-.05))],q={**s.dhk(t),'hR':dict(p=(.14+.16*u,-.16-.14*u,.76),hand='fist',dir=(.5,-.6,0),z='top'),'head':(.2,-.05,0)},f=face('gussa',eyes='dot',mouth='grit',sweat=1),logs=False,ex=[s.dori(own(p,PI*.5+.70,.12,.02,.66)+np.array([0,-.10,0]),s.T['n15h'].bones({**s.dhk(t),'hR':dict(p=(.14+.16*u,-.16-.14*u,.76),hand='fist',dir=(.5,-.6,0),z='top')},(p[0],p[1]),PI*.5+.70)['aR'][2])])
    def dori(s,a,b):
        """the apron string from the waist to the hand"""
        a,b=np.asarray(a,float),np.asarray(b,float);b=np.array([b[0]+.315,2.40,b[2]+.04]);a=np.array([13.45,2.40,.50]);T=Thing();T.tube([a,(a+b)/2+[0,0,-.03],b],.013,'#2f9e4f',6);return roshan(T,.4).at((0,0,0))
    def gir(s,t,W,H,w,obj,n0,n1,keys,z0,k,off=(-.80,-.42),big=1.,cr=(),f0=None):
        """something falls off nico at w and hits the ground like a stone"""
        p=s.nn();v=max(t-w,0);z=max(z0-9*v*v,.06);hit=v>math.sqrt(z0/9.);h0=max(v-math.sqrt(z0/9.),0);q=(p[0]+off[0],p[1]+off[1],z);im=s.rok(t,W,H,s.XA,keys,q={**s.dhk(t,.5),'head':(.3,-.10,0)},f=f0 or (face('hairan',look=(.3,.6),mouth='o') if hit else face('dard',mouth='grit')),n=n0 if t<w else n1,logs=False,ex=list(cr)+([obj.at(q,Rx(-1.35*min(v*4,1)) if big<1.2 else np.eye(3),k)] if t>=w else [])+([s.gd.at((q[0],q[1],0),k=.85*big),s.dr_.at((q[0],q[1],0),FLAT(),k=2.6*big),dhund(dust((q[0],q[1],.1),h0,18,.17*big,spread=2.4*big),'#d8c8a0',.25)] if hit else []),shake_=.24*big*math.exp(-4.5*h0)*hit);return FX.pop(im,*s.px((q[0],q[1]-.1,.25)),h0,560*big,4) if hit else im
    def n2_(s,t,T,W,H):
        w=wt('n13','falls')-s.t0;p=s.nn();return s.gir(t,W,H,w,s.ap,'n15h','n15t',[(0,((p[0]+.7,p[1]-3.6,.95),(p[0]-.05,p[1]-.1,.78),52,.05))],.95,1.0)
    CR1=lambda s:[s.gd.at((s.nn()[0]-.80,s.nn()[1]-.42,0),k=.85),s.dr_.at((s.nn()[0]-.80,s.nn()[1]-.42,0),FLAT(.15),k=2.0),s.ap.at((s.nn()[0]-.80,s.nn()[1]-.42,.03),Rx(-1.5),.95)]
    def n3_(s,t,T,W,H):
        w=wt('n13','jumps')-s.t0;h=.55*abs(S_(PI*min(max((t-w+.12)/.45,0),1)));A=[('bhai',{**chaunk(9.),'air':1},face('hairan',mouth='shout'),(-3.4,1.2,h),PI),('lili',{**chaunk(9.),'air':1},face('hairan',mouth='shout'),(-2.4,1.5,h*.9),PI),('kid1',{**chaunk(9.),'air':1},face('hairan',mouth='shout'),(-1.2,.9,h*1.1),PI),('nurse',{**chaunk(9.),'air':1},face('hairan',mouth='shout'),(1.3,1.2,h),PI),('kow',{**chaunk(9.),'air':1},face('hairan',mouth='shout'),(2.4,.9,h*.95),PI)];return s.me(t,W,H,[(0,((.1,-6.6,1.5),(-.3,2.,1.9),62,.05+.02*S_(t*20)*math.exp(-3*t)))],A,[s.gt.at((-.1,.4,h*1.2),Rz(.4)),s.gt2.at((3.6,1.4,h),Rz(-.6)),s.hay.at((-4.9,1.8,h*.7)),s.cc.at((.2,3.4,h*.8))],shake_=.16*math.exp(-5*max(t-w+.1,0))*(t>w-.1),free=True)
    def n4_(s,t,T,W,H):
        m=s.m('k4');p=s.nn();w=.75;return s.rok(t,W,H,s.XA,[(0,((p[0]+.9,p[1]-2.7,1.35),(p[0]-.02,p[1]-.15,.92),50,-.05))],q={**s.dhk(t,.4),'head':(.35,-.30+.24*E3((t-w)/.3),.05*m)},f=face('hairan',eyes='wide',look=(.2,.7) if t<w else (.2,-.5),**talk(m,'o')),n='n15t',logs=False,ex=s.CR1(),h=PI*.5+.80)
    def n5_(s,t,T,W,H):
        m=s.m('g4');h=wt('g4','hat')-s.t0;gap=_L['g4'][0]+.35-s.t0
        if t<gap+.10:return s.udta(t,W,H,.9,1.6,face('gussa',eyes='wide',brow=(.1,.1),look=(.3,.4),**talk(m,'shout')),x=s.XA,d=2.9,fov=46,q=s.CH_)
        return s.udta(t-gap,W,H,-.25,1.1,face('gussa',eyes='wide',brow=(.1,.1),look=(.3,.4),**talk(m,'shout')),x=s.XA,az=-.3,d=2.7,fov=44,roll=-.05,q={**s.CH_,'hR':dict(p=(.22,.10,.42),**{'from':'head'},hand='point',dir=(-.6,.1,.5),z='top')})
    def o1(s,t,T,W,H):
        w=wt('n14','hat')-s.t0+.10;p=s.nn();q={**s.dhk(t,.4),'hL':dict(p=(-.24,-.06,.40),**{'from':'head'},hand='fist',dir=(.5,.1,.6),z='top')}
        return s.rok(t,W,H,s.XA,[(0,((p[0]+.4,p[1]-2.5,1.35),(p[0]-.02,p[1],1.30),46,.04))],q=q if t<w else {**s.dhk(t,.4),'head':(.4,-.10,0),'hR':dict(p=(.40,.30,.95),hand='open',dir=(.5,.5,-.3),z='top')},f=face('normal',eyes='dot',look=(.1,-.7),mouth='line') if t<w else face('normal',eyes='dot',look=(.3,.5),mouth='o'),n='n15t' if t<w+.02 else 'n15',logs=False,ex=s.CR1()+([s.th.at((p[0]+.30,p[1]-.42,1.05-2.*(t-w)**2),Rx(.5),1.05)] if t>=w else []),h=PI*.5+.90)
    CR2=(1.30,-.30)
    def o2(s,t,T,W,H):
        w=wt('n14','bigger')-s.t0-.05;p=s.nn();return s.gir(t,W,H,w-.28,s.th,'n15','n15',[(0,((p[0]+1.2,p[1]-4.6,1.35),(p[0]+.25,p[1]-.25,.72),56,-.06))],.95,1.05,off=s.CR2,big=1.35,cr=s.CR1(),f0=face('hairan',look=(.3,.6),mouth='o'))
    def craters(s):p=s.nn();q=(p[0]+s.CR2[0],p[1]+s.CR2[1],0);return s.CR1()[1:]+[s.gd.at(q,k=.85*1.35),s.dr_.at(q,FLAT(.12),k=3.2),s.th.at((q[0],q[1],.06),k=1.05)]
    def o3(s,t,T,W,H):
        p=s.nn();return s.rok(t,W,H,s.XA,[(0,((p[0]+.2,p[1]-2.7,1.25),(p[0]-.02,p[1],1.20),46,.03))],q={**khada(t),'head':(.25,-.18,0),'hL':dict(p=(-.20,.34,1.02),hand='flat',dir=(.2,.4,1),z='top'),'hR':dict(p=(.20,.34,1.02),hand='flat',dir=(-.2,.4,1),z='top')},f=face('normal',eyes='dot',look=(0,.6),mouth='o',k=.4),n='n15',logs=False,ex=s.craters(),h=PI*.5+.75)
    def o4(s,t,T,W,H):
        w=wt('n14','light')-s.t0;u=float(back(min(max((t-w+.1)/.35,0),1)));p=s.nn();im=s.rok(t,W,H,s.XA,[(0,((p[0]-.25,p[1]-2.5,.95),(p[0],p[1],1.16+.10*u),46,-.03))],q={**khada(t),'air':u>.3,'hip':(0,0,.16*u),'fL':dict(p=(-.10,0,.12*u),pitch=.5*u),'fR':dict(p=(.10,0,.16*u),pitch=.6*u),'head':(.1,.12*u,0),'hL':dict(p=(-.50,.14,.84+.14*u),hand='open',dir=(-1,.1,.4),z='top'),'hR':dict(p=(.50,.14,.84+.14*u),hand='open',dir=(1,.1,.4),z='top')},f=face('normal',eyes='dot',mouth='line') if t<w else face('chamak',eyes='wide',look=(0,-.2),mouth='open',k=.6),n='n15',logs=False,ex=s.craters(),h=PI*.5+.85);x,y=s.px((p[0],p[1],1.1));return G(im,x,y,900,(1.,.93,.7),.45*u)
    # ---------------------------------------------------------------- it is a pizza
    def p1(s,t,T,W,H):p=s.nn();return s.rok(t,W,H,s.XA,[(0,((p[0]+.35,p[1]-1.9,.95),(p[0]-.05,p[1],1.34),46,.04))],q={**khada(t),'head':(.15,.34,0)},f=face('hairan',eyes='wide',look=(0,-.8),mouth='o',k=.4),n='n15',logs=False,ex=s.craters(),h=PI*.5+1.15)
    def upar_se(s,t,W,H,keys,sp=.25,**k):
        x=s.XA;c_=(x,HY,WR+.02);a=-1.2+sp*t;return s.me(t,W,H,keys,s.log(c_,a),s.wheel(c_,a,k.pop('lean',0.),(x,HY,0))+s.kutta_c(c_,a),free=True,**k)
    def p2(s,t,T,W,H):
        w=wt('n15','wobbles')-s.t0;l=.05*S_((t-w)*6)*(t>w-.1);x=s.XA;c_=(x,HY,WR+.02);a=-1.2+.25*t;pv=(x,HY,0);return s.me(t,W,H,[(0,((x+2.2,-7.6,1.2),(x-.2,HY,6.1),70,.03))],s.log(c_,a,l,pv),s.wheel(c_,a,l,pv)+s.kutta_c(c_,a,l,pv),free=True)
    def p3(s,t,T,W,H):
        x=s.XA;c_=(x,HY,WR+.02);a=-1.2+.25*(t+2);i=2 if t<1.1 else 8;q=s.cpos(c_,a,i);return s.me(t,W,H,[(0,(tuple(q+[.5,-3.4,-.8]),tuple(q+[0,0,-.85]),48,.05*(-1)**(i==2)))],s.log(c_,a,g={'bibi':{'hL':dict(p=(-.36,.20,.72),hand='flat'),'hR':dict(p=(.36,.20,.72),hand='flat')}}),s.wheel(c_,a),free=True)
    def p4(s,t,T,W,H):p=s.nn();return s.rok(t,W,H,s.XA,[(0,((p[0]+.05,p[1]-1.75,1.15),(p[0],p[1],1.27),42,.02))],q={**khada(t),'head':(.1,.22,.05)},f=face('soch',eyes='dot',look=(0,-.6),mouth='line'),n='n15',logs=False,ex=s.craters(),h=PI*.5+1.25)
    def p5(s,t,T,W,H):
        w=wt('n15','pizza')-s.t0;p=s.nn()
        if t<w+.62 and t>w-.12:
            im=s.me(t,W,H,[(0,((s.XA+2.2,-7.6,3.2),(s.XA,HY,6.2),66,.03))],[],[s.pz.at((s.XA,HY,6.2),Rx(PI/2)@Rz(t*1.2),5.9*float(back(min((t-w+.12)/.18,1))))],free=True);return FX.flash(im,max(0,1-(t-w+.12)*8))
        return s.rok(t,W,H,s.XA,[(0,((p[0]-.05,p[1]-1.75,1.12),(p[0],p[1],1.27),42,-.02))],q={**khada(t),'head':(.05,.10,.04)},f=face('soch',eyes='dot',look=(0,-.6),mouth='line') if t<w else face('ghamand',eyes='dot',look=(0,-.5),mouth='smirk'),n='n15',logs=False,ex=s.craters(),h=PI*.5+1.25)
    def p6(s,t,T,W,H):m=s.m('g5');return s.udta(t,W,H,-PI*.42,.12,face('khush',eyes='dot',look=(.2,.5),**talk(m,'smile')),x=s.XA,az=.3,d=2.7,fov=42,q={**s.REST,'head':(0,-.08,.03*m)},roll=.03)
    # ---------------------------------------------------------------- the dance with the wheel
    def upr(s,t,W,H,x,l,keys,ph=0.,step=0.,A=(),ex=(),f=None,y=HY-.0,sp=.10,z0=0.,**k):
        """nico carries the whole wheel over his head; x = his place, l = lean"""
        hz=1.67;pv=(x,y,hz);c_=(x,y,hz+WR);a=-1.0+sp*s.now;q={**chal(ph,step),'lean':0.,'side':-.10*l,'head':(-.15*l,.10,0),'hL':dict(p=(-.29,.02,1.66),hand='flat',dir=(-.8,.2,.3),z='top'),'hR':dict(p=(.29,.02,1.66),hand='flat',dir=(.8,.2,.3),z='top')};L=.13*l;return s.me(t,W,H,keys,s.log(c_,a,L,pv,f={n:face('hasna') if k.get('khush') else face('hairan',mouth='o') for n in s.T}|{'gino':face('khush',eyes='dot',mouth='smile')})+[('n15',q,f or face('khush',eyes='dot',look=(0,-.3),mouth='smile'),(x,y-.05),PI)]+list(A),s.wheel(c_,a,L,pv)+s.kutta_c(c_,a,L,pv)+list(ex),free=True)
    def dance(s,T_):
        L=[(wt('n16','left',1),1.),(wt('n16','right',1),-1.),(wt('n16','dancing'),1.)];S1=[(wt('n16','left',2),1.),(wt('n16','right',2),-1.),(wt('n16','a',1),0.)];l=x=0.
        for a,b in L:u=float(E3((T_-a+.10)/.34));l=l*(1-u)+b*u
        for a,b in S1:u=float(E3((T_-a+.10)/.42));x=x*(1-u)+b*u
        return -l,-x
    def q1(s,t,T,W,H):l,x=s.dance(s.now);X=9.8+1.1*x;return s.upr(t,W,H,X,l-x*.6,[(0,((9.9,-9.4,2.0),(9.8,HY,4.4),72,.03))],ph=t*1.2,step=.7)
    def q2(s,t,T,W,H):l,x=s.dance(s.now);X=9.8+1.1*x;return s.upr(t,W,H,X,l-x*.6,[(0,((10.7,-3.3,.55),(9.8,HY,3.1),76,-.05))],ph=t*1.2,step=.7)
    def q3(s,t,T,W,H):
        X=9.9+1.0*t+.35*S_(t*3.4);l=.85*C(t*3.4);A=[('bhai' if False else 'kid1',{**naach(t)},face('hasna'),(6.6,1.0),PI),('nurse',{**naach(t+.3)},face('hasna'),(7.7,.7),PI)];return s.upr(t,W,H,X,l,[(0,((9.3,-9.6,3.0),(11.2,HY,5.6),72,.08)),(1.75,((12.6,-3.6,.8),(11.6,HY,2.9),72,-.06))],ph=t*1.3,step=.8,A=A,khush=1)
    def q4(s,t,T,W,H):
        w=wt('n16','stops')-s.t0;u=float(out(min(t/max(w,.1),1)));X=13.6+1.9*u;l=.5*math.exp(-2.5*max(t-w,0))*S_(max(t-w,0)*7)*(t>w);return s.upr(t,W,H,X,l,[(0,((13.6,-7.2,1.0),(15.8,HY,3.6),72,.05)),(w-.2,((14.9,HY-4.2,.80),(16.1,HY,1.10),58,.03))],ph=t*1.3 if t<w else .25,step=.6 if t<w else 0.,f=face('khush',eyes='dot',look=(0,-.3),mouth='smile'))
    # ---------------------------------------------------------------- one cabin after the other
    ZX=13.2
    def utr(s,t,W,H,i,w,out_,keys,ff=None,ex=()):
        """the wheel stands at the river; turns until cabin i is at the bottom at w; out_ = people who are out already or step out"""
        a1=i*2*PI/CB+PI/2;u=float(E3(min(max((t-w+.75)/.75,0),1)));a=a1-(2*2*PI/CB)*(1-u) if False else a1-(PI/3)*(1-u);c_=(s.ZX,HY,WR+.02);nx=s.ZX+3.75;k=[j for j in s.WHO if j not in s.gone(i) and (j!=i or t<w)];A=s.log(c_,a,only=k,f={n:face('khush',eyes='dot',mouth='smile') for n in s.T},g={n:{'hL':dict(p=(-.27,.2,.8)),'hR':dict(p=(.27,.2,.8))} for n in s.T});q={**khada(t),'head':(.3,.05,0),'hR':dict(p=(.18,.40,1.14+.10*S_(t*6)*(1-u)),hand='point',dir=(0,.6,.8),z='top'),'hL':dict(p=(-.18,.40,1.02-.10*S_(t*6)*(1-u)),hand='point',dir=(0,.6,.8),z='top')};return s.me(t,W,H,keys,A+[('n15',q,face('khush',eyes='dot',look=(.2,.1),mouth='smile'),(nx+.27,HY-1.05),PI*.5+.50)]+out_(t-w,c_),s.wheel(c_,a)+(s.kutta_c(c_,a))+list(ex),free=True)
    def gone(s,i):o=(2,6,8,4,10);return o[:o.index(i)] if i in o else o
    def bahar(s,v,c_,L,i):
        """before v=0 in the cabin (near the bottom), then they walk out toward the camera"""
        A=[]
        for j,(n,dx,q,f) in enumerate(L):
            u=float(E3(min(max((v-.15-.12*j)/.6,0),1)));A.append((n,{**(chal(v*1.6+j*.3,.7) if 0<u<1 else khada(v)),**(q if u>=.2 or n=='tuba' else {})},f,(c_[0]+dx,HY-.75-1.6*u),PI))
        return A if v>=0 else []
    def r1_(s,t,T,W,H):
        c_=(s.ZX,HY,WR+.02);a=1.1+.16*t;p=(s.ZX+4.02,HY-1.05);w=wt('n17','fingertips')-s.t0;q={**khada(t),'head':(.3,.10,0),'hR':dict(p=(.18,.40,1.14+.10*S_(t*4)),hand='point',dir=(0,.6,.8),z='top'),'hL':dict(p=(-.18,.40,1.02-.10*S_(t*4)),hand='point',dir=(0,.6,.8),z='top')};return s.me(t,W,H,[(0,((s.ZX+5.2,-7.4,1.5),(s.ZX+.4,HY,5.4),70,.04)),(w-.5,((p[0]+.35,p[1]-2.5,1.3),(p[0]-.30,p[1],1.18),48,-.04))],s.log(c_,a,f={n:face('khush',eyes='dot',mouth='smile') for n in s.T},g={n:{'hL':dict(p=(-.27,.2,.8)),'hR':dict(p=(.27,.2,.8))} for n in s.T})+[('n15',q,face('khush',eyes='dot',look=(.2,.1),mouth='smile'),p,PI*.5+.50)],s.wheel(c_,a)+s.kutta_c(c_,a),free=True)
    def r2_(s,t,T,W,H):
        w=wt('n17','mother')-s.t0-.2;return s.utr(t,W,H,2,w,lambda v,c_:s.bahar(v,c_,[('bibi',0.,{},face('hasna')),('tw1',-.55,{},face('hasna')),('tw2',.55,{},face('chamak'))],2),[(0,((s.ZX-.8,-3.7,1.05),(s.ZX+.55,HY-1.,1.05),58,.04))])
    def r3_(s,t,T,W,H):
        w=wt('n17','man')-s.t0-.1;tb=[]
        def o(v,c_):
            A=s.bahar(v,c_,[('tuba',0.,{'hL':dict(p=(-.14,.28,.92),hand='fist',z='top'),'hR':dict(p=(.14,.28,.92),hand='fist',z='top')},face('hasna',eyes='happy') if v<.9 else face('khush',eyes='squeeze',mouth='o'))],6)
            if A:tb.append(s.tb_.at((A[0][3][0]+.10,A[0][3][1]-.34,.72),Rz(PI)@Ry(.05*S_(v*9))))
            return A
        a=o(t-w,(s.ZX,HY,0));return s.utr(t,W,H,6,w,lambda v,c_:a,[(0,((s.ZX+.9,-3.4,1.05),(s.ZX+.55,HY-1.,1.10),56,-.04))],ex=tb)
    def r4_(s,t,T,W,H):
        w=wt('n17','two')-s.t0-.1
        def o(v,c_):
            if v<0:return []
            y=HY-1.55;return [('bhai',{**khada(t),'lean':.16,'head':(0,.05,.10),'hL':dict(p=(-.12,.34,.92),hand='flat',dir=(.4,.6,.2),z='top')},face('neend',eyes='closed',mouth='smile',blush=1),(c_[0]-.34,y),PI*1.5-.45),('lili',{**khada(t+1),'lean':.16,'head':(0,.05,-.10),'hR':dict(p=(.12,.34,.92),hand='flat',dir=(-.4,.6,.2),z='top')},face('neend',eyes='closed',mouth='smile',blush=1),(c_[0]+.34,y-.01),PI*.5+.45)]
        im=s.utr(t,W,H,8,w,o,[(0,((s.ZX-.5,-2.9,1.15),(s.ZX+.30,HY-1.2,1.15),54,.04))]);v=t-w
        if v>.1:
            for i in range(4):
                u=(v*.6+i*.25)%1;x,y=s.px((s.ZX+.16*S_(i*2+v*2),HY-1.6,1.72+.8*u));im=dil(im,x,y,(34+14*(i%2))*(1-u*.5))
        return im
    GP=(12.6,.35);NG=(11.92,.15)
    def s1(s,t,T,W,H):
        w=wt('n18','grandpa')-s.t0;a1=PI/2;u=float(E3(min(max((t-w+.7)/.8,0),1)));a=a1-(PI/3)*(1-u);c_=(s.ZX,HY,WR+.02);return s.me(t,W,H,[(0,((s.ZX+.9,-3.3,1.1),(s.ZX+.55,HY-.6,1.05),52,.04))],s.log(c_,a,only=(0,),f={'gino':face('khush',eyes='dot',look=(.4,0),mouth='smile')},g={'gino':s.REST})+[('n15',{**khada(t),'head':(.3,0,0),'hR':dict(p=(.18,.40,1.14),hand='flat',dir=(0,.6,.8),z='top'),'hL':dict(p=(-.18,.40,1.02),hand='flat',dir=(0,.6,.8),z='top')},face('thaka',eyes='dot',look=(.4,0),mouth='line'),(s.ZX+3.0*1.,HY-.70) if False else (s.ZX+2.10,HY-1.0),PI*.5+.40)],s.wheel(c_,a)+s.kutta_c(c_,a),free=True)
    def haath(s,t,W,H,both,jN=1.,jG=0.,keys=None):
        """grandpa's red cabin has come down: nico holds its edge, grandpa lays his hand on nico's"""
        x=s.ZX+1.9;y=HY-1.2;j1=.010*S_(t*33)*jN;j2=.010*S_(t*27+1)*jG;c0=(x-.92,y+.42,2.05);rm=(x-.33,y+.16,.985);A=[('n15',{**khada(t),'head':(.2,-.18,0),'hL':dict(world=(rm[0],rm[1]-.12,rm[2]+j1),hand='flat',dir=(-.8,.5,.0),z='top'),'hR':dict(world=(rm[0]+.02,rm[1]+.12,rm[2]-j1),hand='flat',dir=(-.8,.5,.0),z='mid')},face('thaka',eyes='dot',look=(-.4,.3),mouth='wavy'),(x+.16,y+.02),PI*.5+.55),
         ('gino',{**baitha(t),'air':1,'fL':dict(p=(-.10,.10,.36)),'fR':dict(p=(.10,.10,.36)),'lean':.10,'head':(-.35,-.10,0),'hR':dict(p=(.26,.20,.92),hand='rest'),'hL':dict(world=(rm[0]-.03,rm[1]-.13,rm[2]+.055+j2),hand='flat',dir=(.9,.0,-.05),z='top') if both else dict(p=(-.24,.24,.86),hand='flat',dir=(.5,.7,0),z='top')},face('dukhi' if both else 'khush',eyes='dot',look=(.5,.3),mouth='line' if both else 'smile'),(c0[0]-.04,c0[1]-.02,c0[2]-1.72),PI*1.5-.75)]
        return s.me(t,W,H,keys,A,[s.cbn[0].at(c0)]+s.dog((c0[0]-.34,c0[1]+.10,c0[2]-1.50),PI,s.now,.85),free=True)
    def s2(s,t,T,W,H):x=s.ZX+1.9;y=HY-1.2;return s.haath(t,W,H,False,1.6,keys=[(0,((x-.20,y-2.7,1.30),(x-.28,y,1.22),50,.04))])
    def s3(s,t,T,W,H):x=s.ZX+1.9;y=HY-1.2;w=wt('n18','and',2)-s.t0;return s.haath(t,W,H,True,1.,1.8 if t>w-.1 else .3,keys=[(0,((x-.30,y-2.6,1.32),(x-.36,y,1.20),48,-.03)),(w-.1,((x-.24,y-1.35,1.50),(x-.34,y+.05,1.04),38,.03))])
    # ---------------------------------------------------------------- the great gino
    def do(s,t,W,H,keys,gq=None,gf=None,nq=None,nf=None,n='n15',ex=(),gn='gino',A=(),**k):
        """grandpa and nico side by side at the river"""
        return s.me(t,W,H,keys,[(gn,gq or khada(t),gf or face('khush',eyes='dot',look=(-.4,.2),mouth='smile'),s.GP,PI),(n,nq or khada(t),nf or face('normal',eyes='dot',look=(.4,-.3),mouth='line'),s.NG,PI)]+list(A),list(ex),**k)
    def t1(s,t,T,W,H):m=s.m('g6');return s.do(t,W,H,[(0,((s.GP[0]-.75,-2.6,1.2),(s.GP[0]-.30,.2,1.28),48,.03))],{**khada(t),'head':(.3,.05,.03*m),'hL':dict(p=(-.27,.10,.70))},face('khush',eyes='dot',look=(-.4,-.2),**talk(m,'smile')),{**khada(t),'head':(-.35,.08,0)})
    def yaad(s,im,sep=.75):
        """old photograph: brown tones, soft pale frame"""
        q=im.astype('f4');g=q@np.array([.30,.55,.15],'f4');z=np.stack([g*1.06+14,g*.90+8,g*.66],2);q=(q*(1-sep)+z*sep).clip(0,255);H,W=q.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype('f4');v=np.clip(1.25-np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.05,0,1)[...,None];q=(q*v).astype(np.uint8);b=int(W*.022);cv2.rectangle(q,(0,0),(W-1,H-1),(250,240,218),b*2);return q
    def purana(s,t,W,H,keys,ex,k=.05,f=None,who='ginoy',p=(0.,HY),A=(),zh=1.63,hx=.29):
        q={**khada(t),'side':.03*S_(t*2),'hL':dict(p=(-hx,.02,zh),hand='flat',dir=(-.8,.2,.3),z='top'),'hR':dict(p=(hx,.02,zh),hand='flat',dir=(.8,.2,.3),z='top')};return s.yaad(s.me(t,W,H,keys,[(who,q,f or face('ghamand',eyes='dot',mouth='smirk'),(p[0],p[1]-.05),PI)]+list(A),ex,free=True))
    def bh(s,t):return [(n,{**taali(t+i*.2)},face('hasna'),(x,1.0),PI*2 if False else PI) for i,(n,x) in enumerate((('kow',-3.0),('chacha',3.1)))]
    def t2(s,t,T,W,H):
        c_=(0.,HY,1.80+WR);l=.03*S_(t*2);return neem(s.purana(t,W,H,[(0,((.5,-4.2,1.5),(0,HY,3.05),74,.02))],s.wheel(c_,-1.+.05*t,l,(0,HY,1.8))),'THE GREAT GINO',960,110,820,t,(150,60,44))
    def t3(s,t,T,W,H):return s.purana(t,W,H,[(0,((-.8,-4.2,1.25),(0,HY,2.1),62,-.03))],[s.trk.at((0,HY,1.34),Rz(.06*S_(t*2)),1.)],A=s.bh(t))
    def t4(s,t,T,W,H):return s.purana(t,W,H,hx=.44,keys=[(0,((.9,-4.0,1.25),(0,HY,2.2),62,.03))],ex=[s.elf.at((-.24,HY,1.71),Ry(.03*S_(t*3)),.80)],A=s.bh(t))
    def t5(s,t,T,W,H):return s.purana(t,W,H,[(0,((.05,.05,1.45),(0,HY,1.75),46,.02))],[],f=face('ghamand',eyes='dot',mouth='smirk'),A=[]) if False else s.purana(t,W,H,hx=.44,keys=[(0,((.3,-.4,1.35),(0,HY,1.72),50,.03))],ex=[s.elf.at((-.24,HY,1.71),np.eye(3),.80)])
    def hosp(s,t,W,H,keys,A,props=(),**k):
        R=Rz(-PI/2);g=s.gates.setdefault('hd',gate_door('#9fd0e8'));return s.yaad(s.go(t,W,H,'hospital','ghar_din',keys,A,[g[0].at((3.40,.40,0),R),g[1].at((3.36,-.08,0),R)]+list(props),**k),.30)
    def goda(s,t,shk,look_=(0,.5),mouth='smile'):
        """gino holds the new-born baby in front of him"""
        p=(.55,-.55);j=.009*S_(t*21)*shk;b=(p[0]+.0,p[1]-.62,.66+j);return p,[('ginon',{**khada(t),'head':(0,-.24,0),'hL':dict(p=(-.25,.52,.62+j),hand='flat',dir=(.7,.5,.1),z='top'),'hR':dict(p=(.25,.52,.62-j),hand='flat',dir=(-.7,.5,.1),z='top')},face('pyaar' if not shk else 'dukhi',eyes='dot',look=look_,mouth=mouth),p,PI),('n0',{**zameen(t),'hip':(0,0,-.50),'head':(0,.05,.05*S_(t*2)),'hL':dict(p=(-.24,.16,.40)),'hR':dict(p=(.24,.16,.40))},face('khush',eyes='dot',blink=blink(t+.4),mouth='smile'),b,PI)]
    def t6(s,t,T,W,H):p,A=s.goda(t,0.);return s.hosp(t,W,H,[(0,((.15,-2.9,1.35),(p[0],p[1],1.28),50,.03))],A)
    def t7(s,t,T,W,H):
        w=wt('g6','hands')-s.t0;p,A=s.goda(t,1.5 if t>w-.3 else .4,(0,.7),'line');im=s.hosp(t,W,H,[(0,((.35,-2.3,1.30),(p[0],p[1],1.22),46,-.02)),(w-.3,((.40,-3.0,1.25),(p[0]+.02,p[1]-.2,1.02),53,.02))],A,free=True);return im
    def u1(s,t,T,W,H):m=s.m('k5');return s.do(t,W,H,[(0,((s.NG[0]+.35,-2.1,1.2),(s.NG[0]+.08,.15,1.20),44,.03))],nq={**khada(t),'head':(-.48,.10,.03*m)},nf=face('dukhi',eyes='dot',look=(.5,-.4),**talk(m,'line')))
    def u2(s,t,T,W,H):m=s.m('g7');return s.do(t,W,H,[(0,((s.GP[0]-.35,-2.0,1.25),(s.GP[0]-.02,.35,1.40),44,-.03))],{**khada(t),'head':(.42,-.05,.03*m),'hL':dict(p=(-.15,.36,.92+.008*S_(t*30)),hand='open',dir=(.1,.8,.6),z='top'),'hR':dict(p=(.15,.36,.92-.008*S_(t*30)),hand='open',dir=(-.1,.8,.6),z='top')},face('dukhi',eyes='dot',look=(-.3,.3),**talk(m,'line')))
    def log2(s,t,f=None,q=None):
        """the saved people behind"""
        return [(n,{**khada(t+i),'head':(.1*S_(t+i),0,0),**((q(t+i*.13) if q else {}))},f or face('khush',eyes='dot',mouth='smile'),p,PI) for i,(n,p) in enumerate((('bibi',(10.1,2.3)),('tw1',(9.55,2.0)),('tw2',(10.65,2.0)),('tuba',(14.4,2.4)),('bhai',(11.35,2.7)),('lili',(13.5,2.7)),('nurse',(15.3,2.2)),('kow',(9.0,2.6))))]
    def u3(s,t,T,W,H):m=s.m('g7');w=wt('g7','on')-s.t0;return s.do(t,W,H,[(0,((s.GP[0]-.2,-4.6,1.4),(s.GP[0]-.35,.8,1.18),56,.03)),(w-.2,((s.GP[0]-.6,-1.9,1.25),(s.GP[0]-.06,.35,1.38),42,-.03))],{**khada(t),'head':(.30,-.05,.03*m),'hR':dict(p=(.40,.20,.92),hand='flat',dir=(.7,.4,0),z='top')},face('pyaar',eyes='dot',look=(-.5,.3),**talk(m,'smile')),{**khada(t),'head':(-.3,.08,0)},face('khush',eyes='dot',look=(.5,-.3),mouth='smile'),A=s.log2(t))
    def u4(s,t,T,W,H):m=s.m('k6');return s.do(t,W,H,[(0,((s.NG[0]-.45,-2.2,1.2),(s.NG[0]+.05,.15,1.16),46,-.04))],nq={**khada(t),'head':(-.25,-.10,.04*m),'hL':dict(p=(-.32,.28,.88),hand='open',dir=(-.5,.6,.3),z='top'),'hR':dict(p=(.32,.28,.88),hand='open',dir=(.5,.6,.3),z='top')},nf=face('dukhi',eyes='dot',look=(.3,.2),**talk(m,'frown')),A=s.log2(t))
    def u5(s,t,T,W,H):m=s.m('g8');return s.do(t,W,H,[(0,((s.GP[0]-.5,-2.7,1.2),(s.GP[0]-.32,.2,1.28),48,.03))],{**khada(t),'head':(.30,-.04,.05+.03*m)},face('khush',eyes='dot' if t<1. else 'happy',look=(-.4,.2),**talk(m,'smirk')),{**khada(t),'head':(-.35,.08,0)},face('hairan',eyes='dot',look=(.5,-.3),mouth='line'),A=s.log2(t))
    # ---------------------------------------------------------------- now
    def v1(s,t,T,W,H):
        w=wt('n19','jacket')-s.t0;u=float(E3((t-w+.55)/.5));g=s.GP;jz=lerp(.98,1.08,u);jx=lerp(g[0]+.24,g[0]-.08,u);jy=lerp(g[1]+.30,g[1]-.42,E3((t-w+.62)/.25));return s.do(t,W,H,[(0,((g[0]+.1,-3.0,1.2),(g[0]-.35,.2,1.24),53,.04))],{**khada(t),'head':(.25,-.05,0),'hR':dict(world=(jx-.18,jy-.02,jz-.02),hand='fist',dir=(.3,.3,.8),z='top'),'hL':dict(world=(jx+.18,jy-.02,jz-.02),hand='fist',dir=(-.3,.3,.8),z='top')},face('pyaar',eyes='dot',look=(-.5,.3),mouth='smile'),{**khada(t),'head':(-.3,.05,0)},face('hairan',eyes='wide',look=(.5,-.1),mouth='o'),ex=[s.jk.at((jx,jy,jz),Rz(-.25),.60)],A=s.log2(t),free=True)
    def lidp(s,im,p,w,tex,y,rot=0.):
        c0,s0=math.cos(rot),math.sin(rot);h=w/2;q=lambda a,b:(p[0]+a*c0-b*s0,y,p[1]+a*s0+b*c0);return chipka(s,im,tex,[q(-h,h),q(h,h),q(h,-h),q(-h,-h)])
    def now_(s):
        if 'now' not in s.cache:s.cache['now']=lid_card('DAY 3,650',None,'NOW')
        return s.cache['now']
    def back_(s):
        if 'bk' not in s.cache:
            im=np.full((600,600,3),(224,190,140),np.uint8);cv2.rectangle(im,(18,18),(581,581),(206,168,116),6);cv2.circle(im,(300,300),150,(214,60,58),-1,cv2.LINE_AA);cv2.circle(im,(300,300),112,(250,244,228),-1,cv2.LINE_AA);cv2.circle(im,(300,300),76,(47,158,79),-1,cv2.LINE_AA);s.cache['bk']=im
        return s.cache['bk']
    def v2(s,t,T,W,H):
        w=wt('n19','only')-s.t0;g=s.GP;n=s.NG;q=(g[0]-.10,.94);im=s.do(t,W,H,[(0,((g[0]-.25,-2.7,1.2),(g[0]-.32,.2,1.16),50,-.03)),(w-.12,((n[0]+.55,-2.5,1.25),(n[0]+.28,.1,1.08),47,.03))],{**khada(t),'head':(.25,-.10,0),'hR':dict(world=(q[0]-.24,g[1]-.44,q[1]),hand='fist',dir=(.3,.3,.5),z='top'),'hL':dict(world=(q[0]+.24,g[1]-.44,q[1]),hand='fist',dir=(-.3,.3,.5),z='top')},face('khush',eyes='dot',look=(-.5,.3),mouth='smile'),{**khada(t),'head':(-.35,-.10,0)},face('hairan',eyes='wide',look=(.6,.4),mouth='line'),A=s.log2(t));return s.lidp(im,q,.46,s.back_(),g[1]-.46)
    def v3(s,t,T,W,H):
        m=s.m('k7');w=at('k7')-s.t0
        if t<w+.55:return s.lidp(s.me(t,W,H,[(0,((12.1,-1.35,1.12),(12.1,.0,1.12),40,.0))],[],[],free=True),(12.1,1.12),.60+.03*t,s.now_(),-.05,.02)
        return s.do(t,W,H,[(0,((s.NG[0]+.05,-1.75,1.2),(s.NG[0],.15,1.24),42,.02))],nq={**khada(t),'head':(-.05,-.12,.03*m)},nf=face('dukhi',eyes='cry',look=(.1,.4),mouth='talk' if m>.08 else 'smile',k=m))
    def w1(s,t,T,W,H):
        n=s.NG;w=wt('n20','perfectly')-s.t0;return s.do(t,W,H,[(0,((n[0]+.6,-3.3,.95),(n[0]+.22,.1,1.02),50,.04)),(w-.1,((n[0]-.2,-2.4,1.15),(n[0]+.05,.15,1.14),46,-.04))],{**khada(t),'head':(.3,-.10,0),'hR':dict(world=(n[0]+.22,n[1]-.10,1.02),hand='flat',dir=(-.7,.4,.1),z='top')},face('pyaar',eyes='dot',look=(-.5,.4),mouth='smile'),{**khada(t),'head':(0,-.12 if t<w else .02,0),'hL':dict(p=(-.40,.10,.98),hand='fist',dir=(-.5,.2,.6),z='top'),'hR':dict(p=(.40,.10,.98),hand='fist',dir=(.5,.2,.6),z='top')},face('chamak',eyes='dot',look=(0,.4) if t<w else (0,0),mouth='smile'),n='n15j',A=s.log2(t))
    def w2(s,t,T,W,H):
        a=wt('n20','yours')-s.t0;b=wt('n20','sewn')-s.t0;im=s.me(t,W,H,[(0,((12.1,-1.5,1.32),(12.1,.0,1.30),40,.0))],[],[s.kal().at((12.1,.0,1.0))],free=True)
        if 'naam' not in s.cache:
            q=np.full((210,560,3),(255,250,238),np.uint8);cv2.rectangle(q,(10,10),(549,199),(214,60,58),5)
            for x in range(24,540,26):cv2.line(q,(x,20),(x+12,20),(150,120,90),3);cv2.line(q,(x,190),(x+12,190),(150,120,90),3)
            likho_(q,'NICO',280,105,110,(62,46,110));q0=q.copy();q0[34:176,40:520]=(255,250,238);s.cache['naam']=(q,q0)
        q,q0=s.cache['naam'];u=min(max((t-a+.45)/.5,0),1);n=int(560*u);z=q0.copy();z[:,:n]=q[:,:n];return s.lidp2(im,(12.1,1.33),.50,.19,z,-.17)
    def lidp2(s,im,p,w,h,tex,y):q=lambda a,b:(p[0]+a,y,p[1]+b);return chipka(s,im,tex,[q(-w/2,h/2),q(w/2,h/2),q(w/2,-h/2),q(-w/2,-h/2)])
    def kal(s):
        if not hasattr(s,'_kl'):
            T=Thing();c_=RED;d_='#b8262c';T.box(0,.05,-.55,1.9,.10,1.15,d_,'cloth',.04);T.tube([(-.95,-.05,.55),(-.50,-.12,.62),(0,-.02,.70),(.50,-.12,.62),(.95,-.05,.55)],.10,c_,12,'cloth');[T.tube([(q*.95,-.05,.55),(q*.62,-.18,.05),(q*.40,-.20,-.55)],.13,c_,12,'cloth') for q in(-1,1)];T.box(0,-.02,.10,1.0,.06,.48,'#c22c30','cloth',.03);s._kl=roshan(T,.25)
        return s._kl
    def w3(s,t,T,W,H):
        w=wt('n20','puts')-s.t0;d=wt('n20','nose')-s.t0-.12;u=float(E3((t-d+.55)/.45));g=s.GP;n=s.NG;gq={**khada(0.),'hip':(0,0,-.12),'head':(.25,-.05,0)};J=s.T['gino'].bones(gq,g,PI);nz_=J['head']+np.array([.04,-J['kh'],-.19]);q=lerp(np.array([n[0]+.30,n[1]-.40,1.05]),nz_+[-.05,-.04,0],u if t<d+.35 else 1-float(E3((t-d-.35)/.3)));im=s.do(t,W,H,[(0,((12.05,-2.9,1.25),(12.26,.2,1.26),46,.03)),(d-.25,((12.05,-2.1,1.35),(12.45,.3,1.42),44,-.03))],gq,face('khush',eyes='dot',look=(-.4,.1),mouth='smile') if t<d else face('rona',eyes='cry',mouth='smile'),{**khada(t),'head':(-.35,.10,0),'hL':dict(world=tuple(q),hand='point',dir=(.7,.3,.4),z='top')},face('khush',eyes='dot',look=(.5,-.3),mouth='smile'),n='n15j',A=s.log2(t));im=s.nose(im,'gino',1.,t-d) if t>d else im;return s.pop3(im,nz_,t-d,230)
    # ---------------------------------------------------------------- on time
    TB2=(13.75,-.55);DQ=(13.75,.25)
    def saath(s,t,W,H,keys,dq_,df,gq=None,gf=None,nq=None,nf=None,rq=None,rf=None,ex=(),b=True,log=True,**k):
        """everybody after the rescue: ruby, nico in red, grandpa, dibble with his table"""
        A=[('gino',gq or khada(t),gf or face('khush',eyes='dot',look=(.4,0),mouth='smile'),s.GP,PI),('n15j',nq or khada(t+1),nf or face('khush',eyes='dot',look=(.4,0),mouth='smile'),s.NG,PI),('ruby',rq or khada(t+2),rf or face('khush',eyes='dot',look=(.4,0),mouth='smile'),(11.15,.35),PI),('dib',dq_,df,s.DQ,PI)];return s.me(t,W,H,keys,A+(s.log2(t) if log else []),[s.mz.at((*s.TB2,0))]+list(ex),**k)
    def saathp(s,*a,**k):return s.saath(*a,ex=[s.pz.at((*s.TB2,.745),k=.36)],**k)
    def dg_(s,t,k=0.):return {**khada(t),'head':(.0,-.05,0),'hR':dict(p=(.30,.26,1.10),hand='hold',dir=(.1,.2,1),z='top',over=ghadi)}
    def NS(s,im):return s.nose(im,'gino')
    def x1(s,t,T,W,H):m=s.m('d4');return s.NS(s.saath(t,W,H,[(0,((13.3,-3.9,1.25),(13.0,.0,1.12),52,.04))],{**s.dg_(t),'head':(.3,0,.04*m)},face('gussa',eyes='dot',brow=(-.02,.15),look=(-.4,0),**talk(m,'flat')),{**khada(t),'head':(-.35,0,0)},None,{**khada(t),'head':(-.4,.05,0)}))
    def x2(s,t,T,W,H):
        m=s.m('d4');im=s.me(t,W,H,[(0,((13.5,-2.6,1.25),(13.75,.25,1.14),44,-.03))],[('dib',{**s.dg_(t),'head':(.1,-.14,.03*m)},face('normal',eyes='dot',look=(-.3,.5),**talk(m,'flat')),s.DQ,PI)],[s.mz.at((*s.TB2,0))]);L=[wt('d4',q)-s.t0 for q in('three','two','one')];i=sum(t>q-.05 for q in L)
        return neem(im,'321'[i-1],1500,330,190,t-L[i-1]+.05) if i else im
    def sab_upar(s,t,W,H,keys,**k):
        f=lambda:face('hairan',eyes='wide',look=(.05,-.8),mouth='o',k=.4);h={**khada(t),'head':(0,.32,0)};return s.saath(t,W,H,keys,{**s.dg_(t),'head':(0,.32,0)},f(),h,f(),{**h},f(),{**h},f(),**k)
    def x3(s,t,T,W,H):return s.sab_upar(t,W,H,[(0,((12.5,-4.4,.95),(12.5,.0,1.35),52,.03))])
    def x4(s,t,T,W,H):
        w=max(T-.12,.2);z=.78+17*max(w-t,0);hit=t>w;return s.sab_upar(t,W,H,[(0,((13.2,-4.0,1.1),(13.35,-.2,1.5),54,-.04))],ex=[s.pz.at((s.TB2[0],s.TB2[1],z),Rz(t*13),.36)],log=False,shake_=.10*hit)
    def x5(s,t,T,W,H):
        m=s.m('d5');e=min(1,t*4);im=s.me(t,W,H,[(0,((13.35,-2.75,1.35),(13.75,.1,1.10),46,.04))],[('dib',{**khada(t),'lean':.06,'head':(0,.02,.05*S_(t*9)),'hR':dict(p=(.13,.30,1.04+.04*S_(t*9)),hand='hold',dir=(-.3,.3,.8),z='top',over=_slice)},face('khush',eyes='happy' if t>1.2 else 'dot',mouth='talk',k=.35+.4*abs(S_(t*9))),s.DQ,PI)],[s.mz.at((*s.TB2,0)),s.pz.at((*s.TB2,.745),k=.36)]+[dhund([((s.TB2[0]+.12*S_(i*2+t*2),s.TB2[1]+.1*C(i*3),.85+((t*.5+i*.25)%1)*.6),.035*(1-((t*.5+i*.25)%1))) for i in range(4)],'#ffffff',.5)]);return FX.pop(im,*s.px((*s.TB2,.8)),t,420,3) if t<.5 else im
    def y1(s,t,T,W,H):m=s.m('d6');return s.NS(s.saath(t,W,H,[(0,((12.9,-4.1,1.25),(12.75,.0,1.14),54,-.04))],{**s.dq(t),'head':(.1,-.10,.04*m)},face('soch',eyes='dot',look=(-.2,.4),**talk(m,'side')),{**khada(t),'head':(-.35,0,0)},None,{**khada(t),'head':(-.35,.05,0)},ex=[s.pz.at((*s.TB2,.745),k=.36)]))
    def y2(s,t,T,W,H):
        m=s.m('d6');w=wt('d6','forty')-s.t0;f=.5+.5*S_(t*7);return s.me(t,W,H,[(0,((13.45,-2.4,1.25),(13.75,.25,1.12),46,.04)),(w-.12,((14.2,-2.2,1.20),(13.75,.25,1.16),44,-.04))],[('dib',{**s.dq(t),'head':(.0,-.12,.04*m),'hR':dict(p=(.10,.34,.98+.03*f),hand='point',dir=(-.5,.4,-.2),z='top')},face('soch',eyes='dot',look=(-.1,.5),**talk(m,'flat')),s.DQ,PI)],[s.mz.at((*s.TB2,0)),s.pz.at((*s.TB2,.745),k=.36)])
    def y3(s,t,T,W,H):m=s.m('d6');return s.NS(s.saathp(t,W,H,[(0,((12.2,-4.3,1.2),(12.6,.0,1.16),54,.05))],{**soch(t),'head':(.12,.05,.05*m)},face('soch',eyes='dot',look=(-.2,-.4),**talk(m,'side')),{**khada(t),'head':(.3,.10,0),'hL':dict(p=(-.12,-.18,.70)),'hR':dict(p=(.12,-.18,.70))},face('normal',eyes='dot',look=(-.6,-.6),mouth='line'),soch(t+1),face('soch',eyes='dot',mouth='side'),{**haath_baandh(t),'head':(0,.08,0)},face('soch',eyes='dot',mouth='side')))
    # ---------------------------------------------------------------- the dog
    KD=(11.0,-1.0)
    def z1(s,t,T,W,H):
        w=wt('n22','cabin')-s.t0;u=min(max((t-.25)/max(w-.25,.3),0),1);c_=(s.ZX,HY,WR+.02);x=lerp(s.ZX,11.6,u);y=lerp(HY-.3,.9,u);z=.40*(1-u)+.55*abs(S_(PI*u*2));return s.me(t,W,H,[(0,((11.7,-3.4,.9),(12.1,1.8,.95),58,.04))],[],s.wheel(c_,PI/2)+s.dog((x,y,z+.18*abs(S_(PI*u*2))*(1-u)),PI-.4,t*1.4,1.1,fold=min(1.,1.2*abs(S_(PI*u*2)))),free=True)
    def z2(s,t,T,W,H):
        w=wt('n22','cracks')-s.t0-.10;hop=.35*max(0,S_(PI*min(max((t-w+.35)/.35,0),1)));hit=t>w;v=max(t-w,0);u=float(out(v/.35));p=(11.6,.5);im=s.me(t,W,H,[(0,((11.2,-2.7,.75),(11.6,.5,.42),50,-.05))],[],s.dog((*p,hop),PI+.15,t*1.5,1.15,fold=min(1.,hop/.30))+([s.dr_.at((*p,0),FLAT(),k=.3+4.6*u),s.gd.at((*p,0),k=.62*min(u*1.5,1)),dhund(dust((*p,.08),v,16,.14,spread=2.2),'#d8c8a0',.25)] if hit else []),free=True,shake_=.22*math.exp(-4*v)*hit);return FX.pop(im,*s.px((*p,.1)),v,520,4) if hit else im
    def z3(s,t,T,W,H):
        u=float(E3((t-.05)/.6));lk=face('hairan',eyes='wide',look=(-.4*u,.5*u),mouth='line');hh=lambda d:{**khada(t),'head':(d*u,-.18*u,0)};return s.NS(s.saathp(t,W,H,[(0,((12.6,-4.3,1.25),(12.45,.0,1.14),54,.03))],{**s.dq(t),'head':(.5*u,-.12*u,0)},lk,hh(.45),lk,hh(.35),lk,hh(.25),lk))
    def z4(s,t,T,W,H):
        w=.62;v=t-w;p=(11.6,.5);b=t>w;im=s.me(t,W,H,[(0,((11.45,-2.0,.72),(11.6,.4,.48),42,.03))],[],s.dog((*p,.0),PI+.10,t*(1.2 if not b else .2),1.15*(1+.05*math.exp(-6*max(v,0))*S_(v*30)*b),pitch=-.10*math.exp(-3*max(v,0))*b)+[s.dr_.at((*p,0),FLAT(),k=4.9),s.gd.at((*p,0),k=.62)],free=True);return neem(im,'BURP',1330,330,330,v,(47,158,79)) if b and v<1.0 else im
    def A1(s,t,T,W,H):m=s.m('k8');w=wt('k8','how')-s.t0;return s.NS(s.saathp(t,W,H,[(0,((12.0,-2.9,1.25),(12.2,.1,1.22),48,.03))],s.dq(t),face('hairan',eyes='wide',look=(-.5,.4),mouth='line'),{**khada(t),'head':(.10,.02,0)},face('normal',eyes='dot',look=(-.6,.4),mouth='line'),{**khada(t),'head':(-.05 if t<w else -.40,-.10 if t<w else .06,.04*m)},face('normal',eyes='wide',look=(-.2,.6) if t<w else (.5,-.3),**talk(m,'line'))))
    def A2(s,t,T,W,H):return s.NS(s.me(t,W,H,[(0,((s.GP[0]-.15,-2.3,1.3),(s.GP[0],.35,1.40),44,-.02))],[('gino',{**khada(t),'head':(.30-.55*float(E3((t-.35)/.4)),.02+.10*float(E3((t-.35)/.4)),0)},face('normal',eyes='dot',look=(-.5+1.1*float(E3((t-.35)/.3)),.2-.8*float(E3((t-.35)/.3))),mouth='line',blink=blink(t+2.2)),s.GP,PI)]))
    def A3(s,t,T,W,H):
        m=s.m('g9');e=_L['g9'][1]-s.t0;wh=t>e+.15;im=s.NS(s.me(t,W,H,[(0,((s.GP[0]+.10,-2.1,1.3),(s.GP[0],.35,1.42),42,.02))],[('gino',{**khada(t),'head':(-.28,.16,.05*S_(t*3)*wh),'hL':dict(p=(-.12,-.18,.70)),'hR':dict(p=(.12,-.18,.70))},face('normal',eyes='dot',look=(.6,-.7),**(dict(mouth='o',k=.3+.12*S_(t*7)) if wh else talk(m,'line'))),s.GP,PI)]));k=min(max((t-(T-.35))/.3,0),1);return (im*(1-k)).astype(np.uint8) if k>0 else im
def jhanda(c,r):
    """checkered start flag"""
    ink=(.135,.02,.40);c.rectangle(-1.*r,-.16*r,8.*r,.32*r);c.set_source_rgb(.65,.44,.25);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.12*r);c.stroke();n=4;w=.95*r
    for i in range(n):
        for j in range(n):c.rectangle(3.2*r+i*w,.16*r+j*w,w,w);c.set_source_rgb(*((1,1,1) if (i+j)%2 else (.16,.12,.26)));c.fill()
    c.rectangle(3.2*r,.16*r,n*w,n*w);c.set_source_rgb(*ink);c.set_line_width(.16*r);c.stroke()
def dil(im,x,y,r):
    H,W=im.shape[:2];f=W/1920;s,c=FX.ctx(W,H);c.translate(x,y);c.scale(r,r);c.move_to(0,.9);c.curve_to(-1.4,-.1,-.8,-1.1,0,-.4);c.curve_to(.8,-1.1,1.4,-.1,0,.9);c.set_source_rgb(1.,.33,.48);c.fill_preserve();c.set_source_rgb(.135,.02,.40);c.set_line_width(.14);c.stroke();s.flush();return FX.over(im,s)
def _slice(c,r):
    ink=(.135,.02,.40);c.set_line_join(1);P=lambda q,co:(c.new_path(),c.move_to(q[0][0]*r,q[0][1]*r),[c.line_to(x*r,y*r) for x,y in q[1:]],c.close_path(),c.set_source_rgb(*co),c.fill_preserve(),c.set_source_rgb(*ink),c.set_line_width(.18*r),c.stroke())
    P([(-.6,-2.2),(-.6,2.2),(4.6,0)],(1.,.84,.34));P([(-1.4,-2.4),(-1.4,2.4),(-.4,2.4),(-.4,-2.4)],(.87,.61,.28))
    for x,y in((.6,-.8),(.7,.9),(2.2,.1)):c.new_path();c.arc(x*r,y*r,.55*r,0,7);c.set_source_rgb(.84,.26,.23);c.fill()

MUSIC=dict(raag='khamaj',sa=52,tempo=116,seed='pizza3',motif=[(0,.5),(4,.5),(7,.5),(4,.5),(2,1),(0,.5),(4,.5)])
MIX=dict(sangeet=-14,asar=-15,fade_in=.1,fade_out=1.2)
def music(M):
    A=at;w=wt;M.bed('jeet',0,A('n2')-.2,.50,.75);M.bed('jung',A('n2'),A('r1')-.2,.40,.55);M.bed('udaas',A('r1'),A('d2')-.2,.35,.50);M.hit(w('d2','go')-.02,.55);M.bed('jung',w('d2','go')+.2,A('n5')-.1,.65,.95);M.bed('jeet',A('n5'),w('n6','something')-.2,.55,.75);M.bed('dar',w('n6','something')-.1,A('n8')-.2,.40,.80);M.bed('tanav',A('n8'),A('n9')-.2,.65,.95);M.bed('tanav',A('n9'),w('n9','and')-.1,.40,.70);M.hit(w('n9','throw')-.02,.55);M.bed('jung',A('d3'),w('n10','hits')-.2,.60,.90);M.hit(w('n10','hits')-.02,.85)
    M.bed('jung',A('n11'),A('n13')-.2,.60,.80);M.bed('tanav',A('n13'),A('k4')-.2,.55,.85);M.hit(w('n13','falls')+.28,.70);M.bed('masti',A('k4'),A('n14')-.2,.50,.65);M.bed('pyaar',w('n14','and'),A('n15')-.2,.35,.65);M.bed('rahasya',A('n15'),w('n15',"that's",1)-.1,.40,.60);M.bed('jeet',w('n15',"that's",1),A('n16')-.2,.55,.80);M.hit(w('n15','pizza')-.03,.60);M.bed('masti',A('n16'),w('n16','three')-.1,.70,1.);M.bed('pyaar',w('n16','three'),A('n17')-.2,.30,.45);M.bed('masti',A('n17'),A('n18')-.2,.40,.60)
    M.bed('udaas',A('n18'),A('g6')-.2,.40,.60);M.bed('samjhao',A('g6'),w('g6','then')-.2,.40,.60);M.bed('pyaar',w('g6','then'),A('k5')-.2,.35,.55);M.motif('musicbox',w('g6','six')-.1,2,.6,52,A('k5')-.2,2);M.bed('udaas',A('k5'),A('k6')-.2,.35,.60);M.bed('pyaar',A('k6'),A('n19')-.2,.35,.50);M.bed('pyaar',A('n19'),A('k7')-.35,.40,.65);M.hit(A('k7')-.04,.40);M.bed('jeet',A('n20'),A('d4')-.2,.55,.95);M.bed('tanav',A('d4'),A('d5')-.65,.45,.70);M.bed('jeet',A('d5')+.1,A('d6')-.2,.50,.65);M.bed('rahasya',A('d6'),A('n22')-.2,.35,.50);M.bed('masti',A('n22'),A('k8')-.3,.45,.60);M.bed('masti',A('g9')+.9,END_-.1,.60,.80)
def sound(A_):
    a=at;w=wt;e=lambda k:_L[k][1]
    A_.amb('crowd-1',0.,a('n6'),.10);A_('applause-1',a('n1')+.2,.14);A_('chime-1',w('n1','fair')-.05,.24);A_('shimmer-short-sparkle',w('n1','red')-.05,.42);A_('impact-deep-soft',a('n2')-.05,.28);[A_('click1',w('d1',q)-.05,.32) for q in('pizza','lap','minutes')];A_('impactWood_light_001',w('d1','table')-.03,.50);A_('click2',a('d1')+4.3,.30)
    A_('whoosh-slow-soft',a('n3')-.1,.30);A_('dog-1',w('n3','pepperoni')+.15,.24);A_('cloth-1',w('n3','waves')-.05,.20);A_('swish-hard',w('d2','go')-.05,.46);A_('bell-1',w('d2','go'),.34);A_.steps([w('d2','go')+.35+.16*i for i in range(int((e('n4')-w('d2','go')-.4)/.16))],g=.24)
    A_('whoosh-fast-soft',w('n4','haystack')-.12,.44);A_('leaves-1',w('n4','haystack')+.25,.34);A_('sheep-1',w('n4','goats')-.05,.34);A_('whoosh-fast-soft',w('n4','goats')-.05,.30);A_('crowd-1',w('n4','brass')-.1,.12);[A_('swish-medium',w('n4',q,j)-.05,.30,p) for q,j,p in(('left',1,-.4),('left',2,-.4),('right',1,.4),('right',2,.4))]
    [A_('clock_tick-1',a('n5')+.35*i,.32) for i in range(3)];A_('shimmer-short-sparkle',w('n5','jacket')-.05,.40);A_('creak3',w('n6','above')-.05,.34);A_('metalClick',w('n6','ping')-.02,.80,0,1.3);A_.ring(w('n6','ping')-.02,1240,1.4,3.,.22);A_('whoosh-fast-soft',a('n7')-.05,.34);A_('squish-1',w('n7','cotton')-.02,.52);A_('impactSoft_medium_000',w('n7','cotton')-.02,.40);A_('metalClick',w('n7','another')-.02,.66,0,1.1);A_('creak3',w('n7','big')-.10,.60);A_('cinematic-metal-big',w('n7','rolls')+.08,.60);A_('impact-deep-soft',w('n7','rolls')+.08,.90)
    r0,r1=w('n7','rolls')+.3,w('n10','hits');A_.amb('wind-2',r0,r1,.26,0,60,700);[A_('impact-deep-soft',r0+.55*i,.26,0,.8) for i in range(int((r1-r0)/.55))];[A_('creak2',r0+1.7*i,.30) for i in range(int((r1-r0)/1.7))];A_.amb('crowd-1',r0,r1,.16);A_('heartbeat-1',a('n9')+.3,.44);A_('heartbeat-1',w('n9','you',2)-.1,.44);A_('whoosh-fast-soft',w('n9','throw')-.05,.62);A_.slide(w('n9','throw')+.1,500,1700,.9,.05);A_.steps([a('k1')+.15*i for i in range(9)],g=.30)
    h=w('n10','hits')-.02;A_.blow(h,.95,1.);A_('impactMetal_heavy_000',h,.95);A_('impact-deep-soft',h,.95);A_.amb('wind-2',a('n11')-.1,w('n11','it',1)+.4,.20);[A_('scratch_00%d'%(1+i%2),a('n11')+.42*i,.38) for i in range(7)];A_('creak3',w('n11','but')-.05,.44);A_('creak1',a('k2')-.05,.34);A_('whoosh-slow-soft',w('n12','over')-.1,.44);[A_('clock_tick-1',w('n12','wait')+.3*i,.26) for i in range(2)];A_('whoosh-slow-soft',w('n12','he',1)-.1,.38);A_('creak2',a('g2')-.1,.26);A_('creak1',a('g3')-.1,.26)
    A_('cloth2',w('n13','string')-.10,.44);f=w('n13','falls')+.31;A_('impact-deep-soft',f,1.);A_('impactWood_heavy_000',f,.90);A_.debris(f+.1,.20,22);j=w('n13','jumps');[A_('plastic-1',j+.33+.05*i,.24,(i%3-1)*.5) for i in range(5)];A_('impactSoft_medium_001',j+.33,.46);A_('page_turn-1',w('n14','hat')-.02,.34);f=w('n14','bigger')-.02;A_('impact-deep-soft',f,1.,0,.8);A_('impactWood_heavy_001',f,1.);A_('impactMetal_heavy_000',f,.40,0,.6);A_.debris(f+.1,.26,30);A_('shimmer-short-sparkle',w('n14','light')-.05,.48)
    A_('whoosh-slow-soft',a('n15')-.05,.24);A_('creak2',w('n15','wobbles')-.05,.42);A_('pop-2',w('n15','pizza')-.05,.60);A_('shimmer-short-sparkle',w('n15','pizza')-.02,.46);[A_('creak1',w('n16','leans',i)-.05,.38,0,.8) for i in(1,2)];[A_('impact-deep-soft',w('n16','step',i),.50) for i in(1,2)];b=w('n16','boy');[A_('impactSoft_medium_00%d'%(i%2),b+.27*i,.34) for i in range(int((w('n16','three')-b)/.27))];A_('applause-1',w('n16','dancing')-.1,.16);A_('creak3',w('n16','stops')-.45,.40);A_('impact-deep-soft',w('n16','stops')-.02,.50);A_.amb('ocean_wave-1',w('n16','three'),e('n18'),.12)
    [A_('creak1',w('n17',q,j)-.30,.28,0,1.2) for q,j in(('one',1),('turn',2),('turn',3))];A_('laugh-1',w('n17','mother')+.6,.22);A_('duck-1',w('n17','tuba')+.25,.26,0,.45);A_('pop-2',w('n17','kissing')-.05,.38);A_('creak1',a('n18')+.3,.28);A_('heartbeat-1',w('n18','arms')-.1,.40);A_('cloth1',w('n18','puts')-.05,.24);A_('heartbeat-1',w('n18','shaking',2)-.2,.44)
    A_('whoosh-slow-soft',w('g6','the',1)-.15,.32);A_('crowd-1',w('g6','great')-.1,.14);A_('impactMetal_heavy_000',w('g6','trucks')-.05,.44);A_('impact-deep-soft',w('g6','elephants')-.05,.60);A_('shimmer-short-soft',w('g6','then')-.1,.34);A_('heartbeat-1',w('g6','hands')-.3,.44);A_('cloth-1',w('n19','takes')-.05,.36);A_('shimmer-short-sparkle',w('n19','jacket')-.05,.40);A_('page_turn-1',w('n19','box')-.05,.34);A_('impact-deep-soft',a('k7')-.12,.44);A_('shimmer-short-sparkle',a('k7')-.10,.40)
    A_('zipper-1',w('n20','fits')-.05,.40);A_('shimmer-short-sparkle',w('n20','perfectly')-.05,.30);A_('cloth1',w('n20','inside')-.05,.26);[A_('pencil-1' if False else 'click1',w('n20','sewn')+.12*i,.14,0,1.5) for i in range(5)];A_('pop-2',w('n20','nose')-.08,.44);A_('shimmer-short-sparkle',w('n20','nose')+.02,.30)
    [A_('clock_tick-1',w('d4',q)-.04,.44) for q in('three','two','one')];p=a('d5')-.14;A_.slide(p-.75,1900,520,.7,.07);A_('whoosh-fast-soft',p-.35,.54);A_('impactWood_heavy_000',p,.66);A_('squish-1',p+.02,.46);A_('hiss-1',p+.12,.26);A_('pencil-1',a('d6')+.4,.24);A_('swish-medium',w('d6','what')-.05,.22)
    A_('creak1',a('n22')+.1,.30);A_('cloth-1',w('n22','hops')-.03,.22);A_('impact-deep-soft',w('n22','cracks')-.12,1.);A_('impactWood_heavy_001',w('n22','cracks')-.12,.90);A_.debris(w('n22','cracks'),.24,26);A_('sting-minimal-short',a('n23')-.05,.24);A_('snore-1',w('n23','of')+.50,.34,0,1.7,cut=.45);A_('swish-medium',a('k8')-.05,.18);A_.amb('crickets-1',e('k8')+.05,a('g9')-.05,.30);A_('pop-1',e('g9')+.12,.22)

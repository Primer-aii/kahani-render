"""Cast: Dale, who never trusts anything, and Rosie, who runs the ride. +z is forward."""
from engine import *
SK=dict(D='F4B78F',R='B9764A',M='EFC3A0',S='F0C2A2')
def ik(a,h,l1,l2,pole):
    """two-bone elbow; returns (elbow, clamped hand)"""
    a=np.asarray(a,'d');h=np.asarray(h,'d');v=h-a;d=np.linalg.norm(v);n=v/(d+1e-9);d=min(d,(l1+l2)*.995);h=a+n*d
    c=(l1*l1+d*d-l2*l2)/(2*d+1e-9);q=np.asarray(pole,'d');q=unit(q-n*(q@n));return a+n*c+q*sqrt(max(0,l1*l1-c*c)),h
def face(b,who,f):
    """f: gaze, lid, brow(height,angle), mouth, mw, mh, look"""
    sk=SK[who];g=f.get('gaze',(0,0));lid=f.get('lid',.12);bh,ba=f.get('brow',(0,0));lk=f.get('wide',0.)
    W,H=.205+.03*lk,.265+.045*lk
    for s in(-1,1):
        L=lid[(s+1)//2] if isinstance(lid,(tuple,list)) else lid
        x,y=s*.148,.085;z=.372
        b.ball(x,y,z,W,H,.13,'FFFDF4',.12)
        gx=lim(abs(g[0]))*np.sign(g[0])*.052;gy=lim(abs(g[1]))*np.sign(g[1])*.066
        zz=.065*sqrt(max(.1,1-(gx/(W/2))**2-(gy/(H/2))**2));ps=.9-.25*lk
        b.ball(x+gx,y+gy,z+zz,.098*ps,.128*ps,.03,'1B1014');b.ball(x+gx+.018,y+gy+.030,z+zz+.013,.030,.036,.012,'FFFFFF',1.3)
        n=int(round(lim(L)*12))
        if n>0:b.put('lid%d'%n,x,y,z-.002,W+.018,H+.018,.172,dim(sk,.93),SKIN,az=-s*f.get('tilt',0.))
        if n>=11:
            hp=f.get('happy',1);Q=[(x+u*W*.46,y+(-.02 if hp>0 else -.05)+hp*.045*(1-u*u),z+.088-.035*u*u) for u in(-1,-.5,0,.5,1)]
            for p_,q_ in zip(Q,Q[1:]):rod(b,p_,q_,.022,'2A1216')
        # brow: three-point arc riding on the skull
        by=y+H/2+(.044)+min(bh,.6)*.07;c={'D':'A8661A','R':'2A1420','M':'E8E4DC','S':'D8D4D8'}[who];th={'D':.050,'R':.036,'M':.055,'S':.045}[who]
        P=[]
        for u in(-1,-.33,.33,1):
            px=x+u*.088;py=by+(-u*s)*ba*-.055+.022*(1-u*u);P.append((px,py,.435*sqrt(max(.05,1-(px/.47)**2-(py/.47)**2))+.022))
        for p,q in zip(P,P[1:]):rod(b,p,q,th,c)
    my=-.195;mw=.36*f.get('mw',1);mh=.225*f.get('mh',1)
    b.put('@'+f.get('mouth','smile'),f.get('mx',0.),my,.36,mw,mh,.10,'FFFFFF',0,ax=.40)
def head(b,who,f,hat=True):
    sk=SK[who];sq=f.get('squash',0.)
    b.ball(0,0,0,.88*(1+.4*sq),.84*(1-.6*sq),.82,sk,SKIN)
    if who=='D':b.ball(0,-.30,.13,.50,.34,.52,sk,SKIN)            # the chin
    for s in(-1,1):b.ball(s*.435,-.01,-.02,.12,.18,.09,dim(sk,.95),SKIN)
    face(b,who,f)
    if who=='D':
        b.ball(0,-.03,.445,.13,.15,.19,'EE9A72',SKIN);b.put('hairD',0,-.02,-.02,1,.60 if f.get('cap') else 1,1,'E9A92E',CLOTH)
        for s in(-1,1):b.ball(s*.27,-.075,.318,.11,.07,.04,'F08C6C',SKIN);rod(b,(s*.425,.08,.06),(s*.40,-.16,.13),.08,'E9A92E',CLOTH,r2=.05)
    if who=='M':
        b.ball(0,-.03,.46,.17,.17,.20,'E89A7C',SKIN);b.put('stacheB',0,-.13,.36,1,1,1,'F4F0E8',CLOTH)
        for s in(-1,1):b.ball(s*.40,-.02,-.10,.20,.34,.40,'F4F0E8',CLOTH);b.ball(s*.27,-.075,.318,.12,.08,.04,'EE8C70',SKIN)
        b.put('flatcap',0,.18,0,1,1,1,'4C7A5C',CLOTH)
    if who=='S':                       # Mary: silver hair, a small hat, apple cheeks
        b.ball(0,-.04,.45,.15,.14,.18,'E59A80',SKIN)
        for s in(-1,1):
            b.ball(s*.27,-.09,.318,.16,.12,.05,'F0917A',SKIN);b.ball(s*.36,.10,-.02,.26,.42,.50,'D8D6DE',CLOTH);b.ball(s*.25,.28,.20,.26,.20,.22,'E6E4EA',CLOTH)
            for q in range(2):rod(b,(s*(.245),-.01-.03*q,.372-.01*q),(s*(.31),-.005-.045*q,.335),.010,'C98A70')
        b.ball(0,.12,-.16,.84,.70,.62,'D8D6DE',CLOTH);b.ball(0,.10,-.50,.36,.34,.30,'E6E4EA',CLOTH)
        b.cyl(0,.35,-.02,.98,.05,.94,'2F3A66',CLOTH);b.ball(0,.40,-.03,.74,.44,.70,'2F3A66',CLOTH);b.cyl(0,.395,-.03,.76,.09,.72,'E5483A',CLOTH);b.ball(.33,.44,.20,.16,.16,.10,'F6C22F',CLOTH)
    if who=='D' and f.get('cap'):      # nightcap
        b.ball(0,.26,-.02,.86,.50,.84,'6FA8D8',CLOTH);b.cone(.05,.60,-.02,.66,.62,.64,'6FA8D8',CLOTH,az=-.22);rod(b,(.11,.84,-.02),(.34,.80,.10),.13,'6FA8D8',CLOTH,r2=.08);b.ball(.40,.74,.13,.19,.19,.19,'FFFDF4',CLOTH)
        for i in range(16):a=i*pi/8;b.ball(.40*cos(a),.235,.38*sin(a)-.02,.17,.14,.17,'FFFDF4',CLOTH)
    if who=='R':
        b.ball(0,-.03,.44,.11,.10,.14,'A8683E',SKIN);b.put('hairR',0,0,0,1,1,1,'5B1F3E',CLOTH)
        for s in(-1,1):
            b.ball(s*.27,-.07,.318,.11,.065,.04,'D0744A',SKIN);b.put('ring',s*.45,-.17,.02,.17,.17,.17,'F3B53C',METAL,yaw=pi/2)
        if f.get('veil'):
            
            for i in range(9):
                a=pi+(i-4)*.27;p=V(.30*sin(a),.60,.26*cos(a)-.10);q=V(.74*sin(a),.10,.70*cos(a)-.12);w=V(.80*sin(a),-.86,.74*cos(a)-.10);rod(b,p,q,.30,'FFF6F0',CLOTH);rod(b,q,w,.34,'FFF6F0',CLOTH)
            for i in range(9):a=-1.15+i*.29;b.ball(.42*sin(a),.38-.03*abs(i-4)*.6,.30*cos(a)-.02,.12,.12,.12,['FFD0DC','FFF3D6','F58FA8'][i%3],CLOTH)
        else:
            for i in range(14):
                a=-1.45+i*2.9/13;p=lambda q:(.452*sin(q),.335,.405*cos(q)-.03);rod(b,p(a),p(a+2.9/13),.115,'F6C22F',CLOTH,caps=False)
            for s in(-1,1):b.ball(s*.10,.43,.40,.17,.10,.07,'F6C22F',CLOTH,az=s*.5)
            b.ball(0,.39,.42,.08,.08,.07,'E0A51E',CLOTH)
def person(b,who,p):
    """p: pos yaw bend lean twist head hands{-1,1:(xyz,mitt,(yaw,ax,az)[,pole])} face feet sit suit prop"""
    sk=SK[who];x,y,z=p['pos'];hip=.52-p.get('crouch',0.)*.2;br=p.get('breath',0.);suit=p.get('suit',False)
    leg={'D':'E8D9B4' if not suit else '6FA8D8','R':'3E4A78','M':'8FB2DE','S':'3A3448'}[who];shoe={'D':'F4F0E6' if not suit else '25304A','R':'6B3A22','M':'B5533C','S':'2A2028'}[who]
    with b.pose(x,y+p.get('jump',0.),z,yaw=p.get('yaw',0.),scale=p.get('scale',1.)):
        sway=p.get('sway',0.);gown=who=='R' and suit
        if gown:b.cone(0,.44,0,1.25,1.5,1.25,'FFF6F0',CLOTH);b.cyl(0,.03,0,1.22,.07,1.22,'FFE3EA',CLOTH)
        else:
            for s in(-1,1):
                ft=p.get('feet',{}).get(s,(s*.15,0,.02));kn,_=ik((s*.10+sway,hip+.06,0),(ft[0],ft[1]+.09,ft[2]),.27,.27,p.get('knee',(s*.25,0,1)))
                rod(b,(s*.10+sway,hip+.06,0),kn,.135,leg,CLOTH,r2=.11);rod(b,kn,(ft[0],ft[1]+.10,ft[2]),.115,leg,CLOTH);b.put('shoe',*ft,1.15,1.15,1.15,shoe,0,yaw=s*.25)
        with b.pose(sway,hip,0,yaw=p.get('twist',0.),ax=p.get('bend',0.),az=p.get('lean',0.)):
            k=1+br*.10;tc={'D':'F0564A' if not suit else '7FB8E6','R':'D8492F' if not suit else 'FFF6F0','M':'7E9B4E','S':'6A4F8A'}[who];tc=p.get('coat',tc);b.put('torso',0,0,0,k,1+br*.05,k,tc,CLOTH)
            with b.pose(0,0,br*.026):
                if who=='D' and not suit:      # loud holiday shirt
                    for i in range(30):
                        yy=.04+.055*(i//3);a=(i%3)*2.094+(i//3)*1.05+.25*hsh(i);rr=np.interp(yy,[0,.14,.34,.52,.64],[.325,.317,.258,.212,.167])

                        with b.pose(rr*sin(a),yy,rr*cos(a)*.82,yaw=atan2(sin(a),cos(a)*1.2)):
                            for q in range(5):b.ball(.035*cos(q*1.257),.035*sin(q*1.257),0,.045,.045,.022,'FFF3E0',CLOTH)
                            b.ball(0,0,.008,.032,.032,.024,'25B0A8',CLOTH)
                    for s in(-1,1):b.put('taper',s*.085,.645,.135,.14,.17,.05,'F7705F',CLOTH,az=s*2.3,ax=-.3)
                    b.ball(0,.60,.12,.13,.17,.09,SK['D'],SKIN);rod(b,(-.08,.66,.12),(0,.50,.20),.016,'F3B53C',METAL);rod(b,(.08,.66,.12),(0,.50,.20),.016,'F3B53C',METAL);b.ball(0,.485,.21,.05,.05,.03,'F3B53C',METAL)
                if who=='D' and suit:
                    b.ball(0,.42,.095,.24,.44,.24,'FFFDF6',CLOTH)
                    for i in range(5):b.ball(0,.58-.075*i,.20+.016*i,.15,.06,.06,'FFF3E4',CLOTH)
                    for s in(-1,1):rod(b,(s*.13,.65,.09),(s*.06,.24,.27),.07,'5E98CC',CLOTH);b.put('taper',s*.075,.645,.165,.10,.14,.06,'25304A',CLOTH,az=s*1.45)
                    b.ball(-.17,.46,.20,.09,.09,.07,'F0564A',CLOTH)
                if who=='R' and not suit:      # the crew boss: work jacket, belt, whistle
                    for q in(-1,1):
                        b.put('taper',q*.085,.62,.15,.14,.18,.05,'F2B233',CLOTH,az=q*2.4,ax=-.3)
                        for i in range(3):b.ball(q*.085,.20+.12*i,.300-.030*i-.02*(i>1),.045,.045,.03,'F3B53C',METAL)
                    for i in range(12):A=lambda q:(.322*sin(q),.085,.265*cos(q));u=i*pi/6;rod(b,A(u),A(u+pi/6),.075,'5B3420',CLOTH,caps=False)
                    b.b(0,.085,.275,.13,.11,.03,'F3B53C',METAL)
                    if p.get('whistle',False):rod(b,(-.10,.66,.12),(0,.40,.262),.016,'FFF0D2');rod(b,(.10,.66,.12),(0,.40,.262),.016,'FFF0D2');rod(b,(-.02,.375,.285),(.07,.375,.285),.05,'F3B53C',METAL);b.ball(-.03,.36,.285,.085,.085,.06,'F3B53C',METAL)
                if who=='D' and p.get('staff',False):   # his badge
                    for q in(-1,1):rod(b,(q*.10,.67,.12),(0,.34,.292),.018,'25304A',CLOTH,caps=False)
                    b.put('@staff',0,.27,.325,.24,.16,.004,'FFFFFF',0,ax=.04)
                if who=='S':           # coat, apron, and the pocket
                    b.cone(0,-.06,0,.80,.62,.70,'6A4F8A',CLOTH)
                    for i in range(12):y_=.02+.042*i;rr=np.interp(y_,[0,.14,.34,.52,.64],[.325,.317,.258,.212,.167]);b.ball(0,y_,rr*.84-.055,.34-.012*i,.12,.15,'FFF6E8',CLOTH)
                    b.ball(0,-.12,.25,.46,.36,.14,'FFF6E8',CLOTH);b.b(.10,.02,.315,.20,.15,.05,'EADFCB',CLOTH,yaw=.2)
                    for i in range(6):b.ball(.03+.030*i,.10+.012*(i%2),.325,.055,.055,.055,'7DB03A')
                    for q in range(8):a=q*2*pi/8;b.ball(.155*sin(a),.665,.15*cos(a),.14,.12,.13,'E8A33A',CLOTH)
                if who=='M':
                    for q in range(4):b.ball(0,.16+.12*q,.300-.028*q-.02*(q>2),.045,.045,.03,'F3D9B0',CLOTH)
                    if p.get('scarf',True):
                        for q in range(9):a=q*2*pi/9;b.ball(.155*sin(a),.665,.15*cos(a),.14,.12,.13,'E5483A',CLOTH)
                        rod(b,(.10,.64,.16),(.13,.40,.285),.11,'E5483A',CLOTH)
                if gown:
                    for i in range(9):a=i*2*pi/9;b.ball(.30*sin(a),.06,.26*cos(a),.13,.12,.12,'FFE3EA',CLOTH)
            if p.get('over'):p['over'](b)
            sh=.56+br*.05
            for s in(-1,1):
                h=p.get('hands',{}).get(s,((s*.36,.16,.10),'mitt',(0,0,0)));a=(s*.185,sh,.01);e,hp=ik(a,h[0],.29,.29,h[3] if len(h)>3 else (s*.8,-.6,-.25));long=suit and who=='D'
                rod(b,a,e if long else np.asarray(a)+(e-a)*.8,.14,tc,CLOTH,r2=.125);rod(b,a,e,.10,sk,SKIN);rod(b,e,hp,.115 if long else .092,tc if long else sk,CLOTH if long else SKIN)
                if long:q=e+(hp-e)*.82;rod(b,q,hp,.125,'FFFDF6',CLOTH)
                b.put(h[1],*(hp+unit(hp-e)*.05),1.12,1.12,1.12,'FFFFFF' if gown else sk,CLOTH if gown else SKIN,yaw=h[2][0],ax=h[2][1],az=h[2][2])
            if p.get('prop'):p['prop'](b)
            hy,hp_,hr=p.get('head',(0,0,0));b.cyl(0,.73,0,.15,.14,.15,sk,SKIN)
            with b.pose(0,.76,.0,yaw=hy,ax=hp_,az=hr):
                with b.pose(0,.36,.04):head(b,who,p.get('face',{}),p.get('hat',True));p['_head']=b.world(0,0,0)
def extra(b,i,x,z,yaw,t,mood=0.,arms=0.,gaze=0.,y=0.,old=False,police=False,legs=True):
    """crowd member"""
    r=[hsh(i*7+j) for j in range(9)];col=['3B5E86','8A3B3F','4C7A5C','7C5A8E','B8812F','2F3E5C','96603A','A24D68'][int(r[0]*8)];sk=['F2BC94','E0A074','C07F52','8E5A3A','F6C8A4'][int(r[1]*5)]
    if police:col='2B4E8C'
    H=.86+.26*r[2];lady=r[3]>.6;bob=.03*sin(t*(3+2*r[4])+i)+arms*.10*abs(sin(t*7+i*2))
    with b.pose(x,y+bob,z,yaw=yaw+.15*sin(t*.8+i),scale=H):
        if not legs:pass
        elif lady and r[7]>.6:b.cone(0,.42,0,.72,1.1,.72,col,CLOTH)
        else:
            for s in(-1,1):b.cyl(s*.11,.25,0,.13,.5,.13,'2C2836',CLOTH)
        b.put('torso',0,.5,0,.95,.95,.95,col,CLOTH)
        pass
        for s in(-1,1):
            if arms>.3:rod(b,(s*.18,1.05,0),(s*(.36+.08*sin(t*9+i)),1.05+.50*arms,.12),.10,col,CLOTH);b.ball(s*(.37+.08*sin(t*9+i)),1.10+.52*arms,.13,.15,.15,.15,sk,SKIN)
            else:rod(b,(s*.18,1.05,0),(s*.30,.70,.10),.10,col,CLOTH);b.ball(s*.30,.66,.11,.13,.13,.13,sk,SKIN)
        with b.pose(0,1.50,0,ax=-gaze):
            b.ball(0,0,0,.66,.66,.62,sk,SKIN)
            for s in(-1,1):b.ball(s*.115,.05,.285,.13,.17,.07,'FFFDF4',.1);b.ball(s*.115,.075+.0*gaze,.322,.055,.075,.03,'1B1014')
            if mood>.5:b.ball(0,-.13,.285,.14,.16,.05,'5A0E16')
            elif mood<0:rod(b,(-.08,-.17,.285),(0,-.125,.30),.028,'3A1418');rod(b,(0,-.125,.30),(.08,-.17,.285),.028,'3A1418')
            else:rod(b,(-.07,-.13,.295),(.07,-.13,.295),.025,'3A1418')
            b.ball(0,-.02,.33,.08,.07,.09,dim(sk,.94),SKIN)
            hc=['5B2C16','2B1A20','B0601F','D9A441'][int(r[5]*4)] if not old else 'ECE8E0'
            if police:b.cyl(0,.27,-.02,.70,.16,.66,'1F3560',CLOTH);b.ball(0,.20,.28,.50,.05,.34,'14203A',CLOTH);b.ball(0,.29,.32,.09,.09,.04,'F3B53C',METAL);b.ball(0,.05,-.10,.70,.5,.55,hc,CLOTH);return
            if lady:b.ball(0,.08,-.09,.76,.72,.62,hc,CLOTH);b.ball(0,.06,-.40,.26,.42,.24,hc,CLOTH)
            elif r[6]>.5:b.ball(0,.13,-.03,.70,.50,.66,dim(col,1.4),CLOTH);b.ball(0,.16,.30,.46,.06,.36,dim(col,1.2),CLOTH)
            else:b.ball(0,.14,-.07,.70,.52,.62,hc,CLOTH)

"""Cast of All Safe: three articulated principals and a cheap crowd rig. +z is forward."""
from engine import *
SK=dict(O='EDA173',B='F2B590',G='F7BE93')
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
        by=y+H/2+(.040 if who=='B' else .048)+min(bh,.3 if who=='B' else .7)*.07;c={'O':'32170C','B':'2B1A20','G':'B24A16'}[who];th={'O':.046,'B':.034,'G':.042}[who]
        P=[]
        for u in(-1,-.33,.33,1):
            px=x+u*.088;py=by+(-u*s)*ba*-.055+.022*(1-u*u);P.append((px,py,.435*sqrt(max(.05,1-(px/.47)**2-(py/.47)**2))+.022))
        for p,q in zip(P,P[1:]):rod(b,p,q,th,c)
    my={'O':-.105,'B':-.20,'G':-.185}[who];mw=.27*f.get('mw',1) if who=='O' else .36*f.get('mw',1);mh=.17*f.get('mh',1) if who=='O' else .225*f.get('mh',1)
    b.put('@'+f.get('mouth','smile'),f.get('mx',0.),my,.36 if who!='O' else .373,mw,mh,.10,'FFFFFF',0,ax=.40 if who!='O' else .2)
def head(b,who,f,hat=True):
    sk=SK[who];sq=f.get('squash',0.)
    b.ball(0,0,0,.88*(1+.4*sq),.84*(1-.6*sq),.82,sk,SKIN)
    for s in(-1,1):b.ball(s*(.43 if who!='G' else .455),-.01,-.02,.11 if who!='G' else .15,.17 if who!='G' else .21,.09,dim(sk,.95),SKIN)
    face(b,who,f)
    if who=='O':
        b.ball(0,.0,.425,.115,.10,.14,dim(sk,.96),SKIN);b.put('hairO',0,0,0,1,1,1,'5B2C16',CLOTH);b.put('beard',0,0,0,1,1,1,'5B2C16',CLOTH)
        for s in(-1,1):b.ball(s*.27,-.03,.325,.10,.055,.03,'E07F5C',SKIN)
    if who=='B':
        b.put('fringe',0,0,0,1,1,1,'38202A',CLOTH);b.ball(0,-.035,.44,.13,.155,.20,'EE9C7C',SKIN);b.put('stacheB',0,-.125,.355,1,1,1,'38202A',CLOTH)
        b.put('ring',.148,.085,.452,.30,.345,.24,'F3B53C',METAL);rod(b,(.29,.03,.44),(.36,-.22,.30),.010,'F3B53C',METAL);rod(b,(.36,-.22,.30),(.24,-.46,.24),.010,'F3B53C',METAL)
        for s in(-1,1):
            rod(b,(s*.415,.10,.05),(s*.405,-.13,.10),.085,'38202A',CLOTH,r2=.05)
            b.ball(s*.265,-.075,.315,.12,.08,.04,'F08C74',SKIN)
        if hat:
            with b.pose(0,.24+f.get('hatlift',0),-.03,ax=-.10,az=f.get('hattilt',.10)):
                b.put('tophat',0,0,0,1,1,1,'5A2460',CLOTH);b.cyl(0,.095,0,.594,.085,.594,'F2B233',CLOTH)
        else:b.put('tuft',0,.40,.02,1,1,1,'38202A',CLOTH)
    if who=='G':
        b.ball(0,-.025,.44,.12,.10,.15,'F29F78',SKIN);b.put('hairG',0,0,0,1,1,1,'D9601C',CLOTH)
        for s in(-1,1):
            b.ball(s*.27,-.06,.32,.11,.07,.04,'F28A66',SKIN)
            for dx,dy in((0,0),(.05,.03),(.045,-.035)):
                px=s*(.235+dx);py=-.03+dy;b.ball(px,py,.41*sqrt(1-(px/.44)**2-(py/.42)**2)+.004,.018,.018,.012,'C4622F')
        with b.pose(0,.18,0,ax=-.16):b.put('flatcap',0,0,0,1,1,1,'C98A22',CLOTH)
def person(b,who,p):
    """p: pos yaw bob bend lean twist head(yaw,pitch,roll) hands{-1,1:(xyz,mitt,(yaw,ax,az))} face"""
    sk=SK[who];x,y,z=p['pos'];hip=.52-p.get('crouch',0.)*.2;br=p.get('breath',0.)
    leg={'O':'33303F','B':'3C2742','G':'36455F'}[who];shoe={'O':'5E3218','B':'241820','G':'54311C'}[who]
    with b.pose(x,y+p.get('jump',0.),z,yaw=p.get('yaw',0.),scale=p.get('scale',1.)):
        sway=p.get('sway',0.)
        for s in(-1,1):
            ft=p.get('feet',{}).get(s,(s*.15,0,.02));kn,_=ik((s*.10+sway,hip+.06,0),(ft[0],ft[1]+.09,ft[2]),.27,.27,(s*.25,0,1))
            rod(b,(s*.10+sway,hip+.06,0),kn,.135,leg,CLOTH,r2=.11);rod(b,kn,(ft[0],ft[1]+.10,ft[2]),.115,leg,CLOTH);b.put('shoe',*ft,1.15,1.15,1.15,shoe,0,yaw=s*.35)
        with b.pose(sway,hip,0,yaw=p.get('twist',0.),ax=p.get('bend',0.),az=p.get('lean',0.)):
            k=1+br*.10;tc={'O':('1F7A6B',CLOTH),'B':('6B2C70',CLOTH),'G':('B8322A',STRIPE)}[who]
            b.put('torso',0,0,0,k*(1.10 if who=='B' else 1),1+br*.05,k*(1.18 if who=='B' else 1),*tc)
            with b.pose(0,0,br*.026):
                if who=='O':
                    b.ball(0,.50,.115,.20,.34,.17,'FFF3DC',CLOTH)
                    for s in(-1,1):rod(b,(s*.115,.64,.10),(s*.02,.37,.215),.055,'2A9482',CLOTH)
                    for i in range(3):b.ball(0,.31-.095*i,.222+.021*i,.042,.042,.03,'F2B640',METAL)
                    for s in(-1,1):b.put('taper',s*.075,.575,.215,.10,.13,.06,'F07A22',CLOTH,az=s*1.35)
                    b.ball(0,.575,.225,.07,.07,.055,'DB5F14',CLOTH);b.cyl(0,.045,0,.655,.075,.535,'59331C',CLOTH);b.b(0,.045,.27,.10,.085,.03,'F2B640',METAL)
                if who=='B':
                    b.ball(0,.34,.10,.37,.62,.36,'F2B233',CLOTH)
                    for i in range(4):b.ball(0,.50-.10*i,.262+.018*min(i,2),.036,.036,.03,'FFF1C9',METAL)
                    for s in(-1,1):
                        rod(b,(s*.13,.66,.09),(s*.055,.40,.27),.075,'84398A',CLOTH);b.put('taper',s*.062,.665,.17,.10,.11,.05,'FFF3E4',CLOTH,az=s*1.2)
                        b.ball(s*.13,-.10,-.24,.20,.52,.09,'5A2460',CLOTH,az=s*.10)
                    b.ball(0,.655,.185,.07,.07,.06,'C22F3B',CLOTH)
                if who=='G':
                    for s in(-1,1):
                        rod(b,(s*.10,.665,.09),(s*.155,.36,.20),.045,'5A3A22',CLOTH);rod(b,(s*.155,.36,.20),(s*.165,.05,.235),.045,'5A3A22',CLOTH);rod(b,(s*.10,.665,-.09),(s*.13,.05,-.24),.045,'5A3A22',CLOTH)
                        b.ball(s*.165,.07,.25,.05,.05,.03,'F2B640',METAL)
                    b.cyl(0,.03,0,.65,.13,.54,'36455F',CLOTH)
            sh=.56+br*.05
            for s in(-1,1):
                h=p.get('hands',{}).get(s,((s*.36,.16,.10),'mitt',(0,0,0)));a=(s*.185,sh,.01);e,hp=ik(a,h[0],.29,.29,h[3] if len(h)>3 else (s*.8,-.6,-.25))
                up={'O':'FFF3DC','B':'6B2C70','G':'B8322A'}[who];lo={'O':sk,'B':'6B2C70','G':sk}[who]
                rod(b,a,e,.135,up,CLOTH if who!='G' else 0,r2=.12);rod(b,e,hp,.095 if who!='B' else .11,lo,SKIN if who!='B' else CLOTH)
                if who!='B':
                    q=e+(hp-e)*.12;rod(b,e,q,.145,dim(up,.95),CLOTH)
                else:q=e+(hp-e)*.80;rod(b,q,hp,.125,'FFF3E4',CLOTH)
                b.put(h[1],*(hp+unit(hp-e)*.05),1.12*(s if s<0 else 1)*(1 if s>0 else 1) if False else 1.12,1.12,1.12,'FFF3E4' if who=='B' else sk,CLOTH if who=='B' else SKIN,yaw=h[2][0],ax=h[2][1],az=h[2][2])
            if p.get('prop'):p['prop'](b)
            hy,hp_,hr=p.get('head',(0,0,0));b.cyl(0,.73,0,.15,.14,.15,sk,SKIN)
            with b.pose(0,.76,.0,yaw=hy,ax=hp_,az=hr):
                with b.pose(0,.36,.04):
                    head(b,who,p.get('face',{}),p.get('hat',True));p['_head']=b.world(0,0,0);p['_hr']=b.r.copy()
def extra(b,i,x,z,yaw,t,mood=0.,arms=0.,gaze=0.,y=0.):
    """crowd member"""
    r=[hsh(i*7+j) for j in range(9)];col=['3B5E86','8A3B3F','4C7A5C','7C5A8E','B8812F','2F3E5C','96603A','A24D68'][int(r[0]*8)];sk=['F2BC94','E0A074','C07F52','8E5A3A','F6C8A4'][int(r[1]*5)]
    H=.86+.26*r[2];lady=r[3]>.6;bob=.03*sin(t*(3+2*r[4])+i)+arms*.10*abs(sin(t*7+i*2))
    with b.pose(x,y+bob,z,yaw=yaw+.15*sin(t*.8+i),scale=H):
        if lady:b.cone(0,.42,0,.86,1.5,.86,col,CLOTH)
        else:
            for s in(-1,1):b.cyl(s*.11,.25,0,.13,.5,.13,'2C2836',CLOTH)
        b.put('torso',0,.5,0,.95,.95,.95,col,CLOTH)
        b.ball(0,.85+.0,.13,.17,.3,.12,'F6E7CC',CLOTH)
        for s in(-1,1):
            if arms>.3:rod(b,(s*.18,1.05,0),(s*(.36+.08*sin(t*9+i)),1.05+.50*arms,.12),.10,col,CLOTH);b.ball(s*(.37+.08*sin(t*9+i)),1.10+.52*arms,.13,.15,.15,.15,sk,SKIN)
            else:rod(b,(s*.18,1.05,0),(s*.30,.70,.10),.10,col,CLOTH);b.ball(s*.30,.66,.11,.13,.13,.13,sk,SKIN)
        with b.pose(0,1.50,0,ax=-gaze):
            b.ball(0,0,0,.66,.66,.62,sk,SKIN)
            for s in(-1,1):b.ball(s*.115,.05,.285,.13,.17,.07,'FFFDF4',.1);b.ball(s*.115,.075+.0*gaze,.322,.055,.075,.03,'1B1014')
            if mood>.5:b.ball(0,-.13,.285,.14,.16,.05,'5A0E16')
            elif mood<0:rod(b,(-.08,-.11,.295),(0,-.15,.30),.025,'3A1418');rod(b,(0,-.15,.30),(.08,-.11,.295),.025,'3A1418')
            else:rod(b,(-.07,-.13,.295),(.07,-.13,.295),.025,'3A1418')
            b.ball(0,-.02,.33,.08,.07,.09,dim(sk,.94),SKIN)
            if lady:b.ball(0,.08,-.09,.76,.72,.62,['5B2C16','2B1A20','B0601F'][int(r[5]*3)],CLOTH);b.cyl(0,.30,-.04,.86,.03,.86,dim(col,1.35),CLOTH);b.ball(0,.33,-.04,.46,.26,.46,dim(col,1.35),CLOTH);b.ball(.2,.38,.12,.13,.13,.13,'F2B640')
            elif r[6]>.45:
                hc=['26222E','4A3324','3A4256'][int(r[5]*3)];b.cyl(0,.26,-.02,.78,.035,.78,hc,CLOTH);b.cyl(0,.44,-.02,.48,.36,.48,hc,CLOTH);b.cyl(0,.31,-.02,.50,.07,.50,'B5432F')
            else:b.ball(0,.14,-.07,.70,.52,.62,['5B2C16','2B1A20','B0601F'][int(r[5]*3)],CLOTH)

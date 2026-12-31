import json,sys,numpy as np,soundfile as sf,fluidsynth,pyloudnorm as pyln
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve,resample
SR=48000;S=Path(__file__).resolve().parent.parent/'sound';ev=json.load(open(S/'events.json'));REAL=json.load(open(S/'timing.json'));TM=REAL;L={l['id']:l for l in TM['lines']};DUR=round(REAL['duration']*60)/60;n=int(DUR*SR);g=globals();g.update(ev)
T0=lambda i:L[i]['t0'];T1=lambda i:L[i]['t1'];W=lambda i,j:L[i]['words'][j][1]
CM=json.load(open(S/'clock.json'));AT=lambda t:float(np.interp(t,CM['choreo'],CM['real'])) if t<=CM['choreo'][-1] else CM['real'][-1]+t-CM['choreo'][-1]     # a second typed against an older recording -> this recording
BACK=lambda t:float(np.interp(t,CM['real'],CM['choreo']))
R=np.random.default_rng(4)
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=sosfilt(butter(o,min(hi,23000),'lp',fs=SR,output='sos'),x,axis=0)
    return x
def noise(d):return R.standard_normal(int(d*SR)).astype('f')
def tt(d):return np.arange(int(d*SR))/SR
def env(x,a=.005,r=.05):
    m=len(x);e=np.ones(m);A=min(m,int(a*SR));Q=min(m,int(r*SR));e[:A]*=np.linspace(0,1,A);e[-Q:]*=np.linspace(1,0,Q)**1.5;return x*e
def sweep(d,f0,f1,q=.5):      # time-varying band noise
    m=int(d*SR);out=np.zeros(m);x=noise(d);B=1024;w=np.hanning(B*2)
    for i in range(0,m-B*2,B):
        f=f0*(f1/f0)**(i/m);X=np.fft.rfft(x[i:i+2*B]*w);fr=np.fft.rfftfreq(2*B,1/SR);out[i:i+2*B]+=np.fft.irfft(X*np.exp(-.5*(np.log2(np.maximum(fr,1)/f)/q)**2))
    return out/(abs(out).max()+1e-9)
fx=np.zeros((n+SR*3,2));amb=np.zeros((n+SR*3,2))
def add(x,t,gain=1.,pan=0.,bus=None,raw=False):
    bus=fx if bus is None else bus;i=int(max(0,t)*SR);x=np.asarray(x)
    if x.ndim==1:x=np.stack([x*np.sqrt(.5*(1-pan)),x*np.sqrt(.5*(1+pan))],1)*1.2
    m=min(len(x),len(bus)-i);bus[i:i+m]+=x[:m]*gain
def norm(x):return x/(abs(x).max()+1e-9)
def thud(f=70,d=.35,cl=.4):t=tt(d);return norm(np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*30))/30*3))*np.exp(-t*13)+cl*filt(noise(d),400,3500)*np.exp(-t*70)*.3)
def knock(f=420,d=.16):t=tt(d);return norm(sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(38+20*k))/k for k in(1,1.52,2.41,3.3))+.25*filt(noise(d),1500,7000)*np.exp(-t*110))
def metal(f=310,d=1.6,br=1.,dec=2.4):
    t=tt(d);x=sum(a*np.sin(2*np.pi*f*r*t+R.uniform(0,6))*np.exp(-t*dec*(1+.5*i)) for i,(r,a) in enumerate(((1,1),(1.48,.8),(2.03,.75),(2.74,.6),(3.76,.55*br),(5.2,.4*br),(6.9,.3*br),(9.3,.2*br))));return norm(x+.8*filt(noise(d),2500)*np.exp(-t*55))
def ding(f=1760,d=1.4):t=tt(d);return norm(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,3.4),(2.76,.35,6),(5.4,.15,10))))
def boing(f=150,d=.9):t=tt(d);ph=2*np.pi*np.cumsum(f*(1+1.2*np.exp(-t*5)+.16*np.sin(2*np.pi*11*t)*np.exp(-t*3)))/SR;return norm((np.sin(ph)+.5*np.sin(2.01*ph)+.3*np.sin(3.98*ph))*np.exp(-t*4.2))
def creak(d=.5,f=95):t=tt(d);p=np.cumsum(f*(1+.35*np.sin(2*np.pi*1.3*t)+.1*R.standard_normal(len(t)).cumsum()/60))/SR;return env(norm(filt(((p%1)<.12).astype(float)*(1+.5*noise(d)),350,2600)),.05,.15)
def crowd(d,kind):
    out=np.zeros((int(d*SR),2));t=tt(d);nv={'murmur':46,'gasp':30,'cheer':70}[kind]
    for i in range(nv):
        f=R.choice([115,135,205,240])*R.uniform(.85,1.2);st=0 if kind!='gasp' else R.uniform(0,.05)
        if kind=='murmur':a=np.clip(np.interp(t,np.arange(0,d+.3,.17),R.uniform(-.6,1,len(np.arange(0,d+.3,.17)))),0,1);v=1+.1*np.sin(2*np.pi*R.uniform(.4,1.2)*t+i)
        if kind=='gasp':a=np.clip((t-st)/.07,0,1)*np.exp(-np.clip(t-st-.12,0,9)*6.5);v=1+.5*np.clip(t/.25,0,1)
        if kind=='cheer':a=np.clip(t/R.uniform(.15,.6),0,1)*np.clip((d-t)/1.4,0,1)*(1+.5*np.sin(2*np.pi*R.uniform(1,3)*t+i));v=1.6+.35*np.sin(2*np.pi*R.uniform(.5,1.6)*t+i)
        ph=np.cumsum(f*v)/SR;x=((ph%1)*2-1)*.7+noise(d)*(.9 if kind=='gasp' else .35)
        F1,F2=[(700,1150),(500,900),(400,1900),(650,1700)][i%4];y=filt(x,F1*.75,F1*1.3,1)+.6*filt(x,F2*.85,F2*1.2,1)
        p=R.uniform(.1,.9);y*=a;out[:,0]+=y*np.sqrt(1-p);out[:,1]+=y*np.sqrt(p)
    if kind=='cheer':
        for _ in range(int(d*95)):
            c=env(filt(noise(.03),900,5200),.001,.028)*R.uniform(.2,1);i=int(R.uniform(.1,d-.2)*SR);p=R.uniform(0,1);k=np.clip((d-i/SR)/1.2,0,1);out[i:i+len(c),0]+=c*(1-p)*5*k;out[i:i+len(c),1]+=c*p*5*k
    return norm(out)
# ---------------- foley. no constant crowd or wind bed: it reads as hiss under a voice
sp=np.load(S/'camera_speed.npy');i=0;last=-9
while i<len(sp):
    if sp[i]>24:
        j=i
        while j<len(sp) and sp[j]>10:j+=1
        pk=i+int(np.argmax(sp[i:j]))
        if pk/60-last>1.1:
            last=pk/60;d=max(.38,min(.95,(j-i)/60+.28));x=np.r_[sweep(d*.55,260,1700),sweep(d*.6,1700,330)];m=len(x);x*=np.exp(-.5*((np.arange(m)/m-.5)/.19)**2);add(filt(x,120),pk/60-d*.57,.09+.10*min(1,sp[pk]/45),-.3 if (i//7)%2 else .3)
        i=j
    i+=1
def swish(t,k=.3,f=900):add(env(sweep(.24,f*.5,f*3),.08,.1),t-.12,k)
def tick(f=2600):return norm(metal(f,.10,.6,30))
def zipp(t,d,k=.12,n=None):           # webbing off the spool: a run of soft ticks
    n=n or int(d*34)
    for q in range(n):add(tick(1900+500*(q%2)),t+d*q/n,k*(.7+.3*(q%3==0)),-.15)
def rollb(d,f0,f1):                    # steel ball on steel
    t=tt(d);f=np.linspace(f0,f1,len(t));return env(norm(np.sin(2*np.pi*np.cumsum(f)/SR)*(1+.6*np.sin(2*np.pi*23*t))+.5*filt(noise(d),900,2600)),.05,.08)
add(ding(2600,.7),T0('hook')+1.95,.12);add(rollb(.7,430,520),2.35,.07)
a=T0('broken')+.02;zipp(a,.30,.16);zipp(a+.62,.33,.16);zipp(W('slides',1),.34,.18);swish(W('slides',1)+.1,.10);add(boing(190,.4),T1('slides')+.02,.12)
swish(W('bet',5)-.1,.10);add(ding(1980,.9),T0('deal')+.42,.17);add(thud(140,.12,.8),T0('deal')-.02,.16)
for q in range(3):add(ding(1568*2**(q*4/12),.6),T0('ride')+.05+q*.09,.07)
add(metal(880,.6,.6,6),T0('five')+.12,.16)
t=tt(.42);add(env(np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*2.2))/SR),.05,.03),SPLAT-.46,.13)
add(thud(62,.6,1.),SPLAT,.85);add(norm(filt(noise(.35),180,1900)*np.exp(-tt(.35)*15)),SPLAT,.75)
for q in range(14):add(norm(filt(noise(.07),200,1300)*np.exp(-tt(.07)*50)),SPLAT+.10+R.exponential(.28),R.uniform(.08,.30),R.uniform(-.6,.6))
add(filt(crowd(.9,'gasp'),None,2600),SPLAT+.10,.09);add(knock(520),SPLAT+.55,.16)
add(knock(260),T0('turn')+.35,.16)
for q,f in enumerate((660,660,1320)):
    t=tt(.24 if q<2 else .5);add(env(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t),.004,.06),W('count',q)-.10,.07)
add(creak(.3,70),REL-.18,.14);add(metal(240,.6,1.,7),REL+.05,.13);add(thud(80,.3,.9),REL+.05,.16)
d=HIT-REL;t=tt(d);u=t/d;add(env(norm(filt(noise(d),60,700)*(.05+.95*u**1.3)+.5*np.sin(2*np.pi*np.cumsum(38+60*u)/SR)*(.05+1.2*u)),.05,.01),REL,.50)
x=0
while x<d-.05:add(knock(300+260*x/d,.07),REL+x,.13+.16*x/d,.2*(-1)**int(x*20));x+=.17-.115*x/d
add(env(sweep(.5,240,3000)*np.linspace(.1,1,int(.5*SR))**2,.05,.01),HIT-.5,.32)
add(thud(44,1.1,.9),HIT,1.1);add(metal(162,1.8,1.2,2.6),HIT,.70);add(knock(240,.3),HIT+.01,.5)
add(metal(196,2.6,.5,1.3),FZ,.13);add(sweep(.9,3800,140),FZ-.02,.28)
add(creak(.5,110),OPEN,.16);add(metal(540,.4,.8,9),OPEN+.52,.22)
add(ding(2093,1.1),T0('ball')+.18,.14);add(rollb(.5,500,470),W('ball',3),.05)
zipp(DEMO0,DEMO1-DEMO0,.075)
add(thud(95,.3,.9),STOP,.62);add(metal(300,.5,.8,8),STOP,.22)
add(rollb(CLIMB+.3-ROLLB,420,640),ROLLB,.10)
add(creak(.5,150),W('climbs',4),.12);add(rollb(.5,620,760),JAM-.08,.08)
for q in range(3):add(metal(900+110*q,.15,.8,24),JAM+.12+q*.17,.16)
add(metal(420,.8,1.1,7.),CLICK-.11,.25);add(knock(900,.2),CLICK-.11,.28);add(thud(80,.3,.6),CLICK-.11,.26)
add(boing(120,.7),W('click',2),.09);add(creak(.5,60),W('click',2)+.1,.05)
for q in(T0('just')+.10,W('just',2)+.12):add(thud(230,.12,.3),q,.26);add(norm(np.sin(2*np.pi*np.cumsum(300+900*tt(.10)/.1)/SR)*np.exp(-tt(.10)*20)),q,.12);add(thud(120,.18,.7),q+.27,.30)
add(sweep(.35,900,240),W('just',4)-.05,.18);add(ding(2093,1.2),W('just',5)+.05,.13)
add(env(sweep(.40,280,4200),.2,.02),UNF-.40,.35);add(thud(56,.7,.9),UNF,.95);add(metal(330,.8,1.,6),UNF,.38);zipp(UNF,.10,.2,5);add(boing(135,1.1),UNF+.16,.34)
add(norm(filt(noise(.09),200,1200)*np.exp(-tt(.09)*45)),T1('stops')+.08,.30)
u0=SEE+.75
for q in range(4):add(thud(130,.14,.6),u0+.25+q*.483,.22);add(creak(.16,170),u0+.18+q*.483,.09)
add(rollb(.35,480,600),T0('thinks')+.05,.08);add(metal(620,.5,.9,8),T0('thinks')+.40,.20)
for q in range(3):add(metal(523*(1,1.26,1.5)[q],1.7,.5,2.2),FLY2+.30+q*.34,.13,.3*(q-1))
zipp(LEAN0+.05,SNAG-LEAN0-.08,.12,14);add(metal(420,.8,1.2,5),SNAG,.70);add(knock(900,.2),SNAG,.45);add(thud(82,.3,.8),SNAG,.55);add(boing(150,.6),SNAG+.05,.20)
t=tt(.09);add(norm(np.sin(2*np.pi*np.cumsum(500+1700*t/.09)/SR)*np.exp(-t*14)),KISS+.30,.36)
for q in range(6):add(ding(1318*2**([0,4,7,12,16,19][q]/12),.6),KISS+.42+q*.07,.055)
add(filt(crowd(DUR-KISS-.35,'cheer'),200,3600),KISS+.38,.11)
# ---------------- score
fs=fluidsynth.Synth(samplerate=float(SR),gain=.55);sid=fs.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
fs.set_reverb(.62,.35,.8,.42)
INS=dict(pizz=(0,45),bass=(1,32),bsn=(2,70),clar=(3,71),str=(4,48),trem=(5,44),horn=(6,60),brass=(7,61),cel=(8,8),harp=(10,46),tuba=(11,58),glock=(12,9),timp=(13,47),flute=(14,73),acc=(15,21))
for c,p in INS.values():fs.program_select(c,sid,0,p)
fs.program_select(9,sid,128,0)
EV=[]
def nt(i,t,p,d,v):
    c=9 if i=='drum' else INS[i][0];EV.append((t,1,c,int(p),int(max(1,min(127,v)))));EV.append((t+d,0,c,int(p),0))
def seq(i,t,bt,s,v=80,leg=.9,tr=0):    # "D4:1 F4:.5 -:1"
    N_=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
    L_=sum(float(w.partition(':')[2] or 1) for w in s.split())*bt;bt*=float(np.clip((AT(BACK(t)+L_)-t)/max(L_,1e-6),.85,1.35))
    for w in s.split():
        p,_,d=w.partition(':');d=float(d or 1)
        if p!='-':
            for q in p.split('+'):nt(i,t,12*(int(q[-1])+1)+N_[q[0]]+q.count('#')-q[1:].count('b')+tr,d*bt*leg,v+R.uniform(-5,5))
        t+=d*bt
    return t
b=.27     # hook: sneaky circus, A minor
seq('bass',0,b*2,"A2 E2 A2 E2 F2 C2 E2 G#2",84,.5);seq('pizz',0,b,"A4 E4 C5 E4 A4 E4 C5 E4 F4 A4 D5 A4 G#4 B4 E5",70,.5);seq('bsn',b*2,b,"A3:1.5 B3:.5 C4 A3 E4:2 D#4:1 D4:1 C4 B3 G#3:2",72)
seq('cel',1.8,b/2,"E6 A6 C7 A6 E6 C6",50)
b=.262    # Dale: strutting oom-pah in C
t=T0('broken')-.06
seq('tuba',t,b,"C2 - G1 - C2 - G1 - F2 - C2 - G2 - G1 - C2 - G1 -",86,.6);seq('pizz',t+b,b,"E4+G4 - E4+G4 - E4+G4 - E4+G4 - F4+A4 - F4+A4 - F4+B4 - F4+B4 - E4+G4 -",66,.5)
seq('clar',t,b,"G4 E4:.5 F4:.5 G4 C5 G4 E4 D4 E4 A4 F4:.5 G4:.5 A4 F4 B4 G4 D5 B4 C5:1.5 G4:.5 E4",62,.7)
seq('harp',T0('deal')-.36,.045,"G4 B4 D5 F5 G5 B5 D6 F6",60);seq('brass',T0('deal')-.01,.2,"C4+E4+G4+C5:1",80);seq('pizz',T1('deal')+.12,.16,"G4 E4 C4",66,.5)
b=.205    # the fair: fast barrel-organ waltz in F
t=T0('ride')-.24
seq('tuba',t,b*3,"F2 C2 F2 C2 Bb1 F2 C2",80,.4);seq('acc',t+b,b,"A3+C4:.6 A3+C4:.6 -:1.8 A3+C4:.6 A3+C4:.6 -:1.8 A3+C4:.6 A3+C4:.6 -:1.8 Bb3+E4:.6 Bb3+E4:.6 -:1.8 Bb3+D4:.6 Bb3+D4:.6 -:1.8 A3+C4:.6 A3+C4:.6 -:1.8 Bb3+E4:.6 Bb3+E4:.6",58,.8)
seq('flute',t,b,"C5 F5 A5 C6:2 A5 G5 A5 F5 E5 G5 Bb5 D6:2 Bb5 A5 C6 A5 G5 A5 G5",74);seq('glock',t,b,"C6 F6 A6 - - A6 - - F6 E6 G6 Bb6 - - Bb6 A6 - A6 G6 - G6",46)
seq('bsn',W('five',3)+.35,.30,"C3 Bb2 A2 G2:1.4",66)
seq('trem',T0('melon')-.05,1,"D4+F4+Ab4:.72",58);seq('tuba',SPLAT,1,"D2+Ab2:.4",104);nt('drum',SPLAT,49,1.2,86);nt('timp',SPLAT,38,.8,104)
seq('bsn',SPLAT+.55,.24,"F3 E3 Eb3 D3:2",70,.8)
# countdown
seq('trem',T0('turn'),1,"D4+F4:1.2 D4+F4+Ab4:.95 F4+Ab4+B4:.9",60)
for q in range(3):nt('timp',W('count',q),(38,38,45)[q],.5,62);nt('drum',W('count',q),35,.2,56)
for q in range(int((REL-T0('count'))/.055)):nt('drum',T0('count')+q*.055,38,.04,24+q*.8)
nq=12
for q in range(nq):tq=REL+.12+(HIT-REL-.12)*q/nq;nt('str',tq,62+q,.10,84+q*2);nt('horn',tq,50+q,.10,80)
nt('drum',HIT,49,1.8,112);nt('timp',HIT,38,1.4,118);seq('brass',HIT,1,"D4+F4+Ab4+B4:.30",100)
# inside the reel: clockwork, D dorian
b=.26;t=T0('look')-.02
seq('cel',t,b,"D5 A5 F5 A5 D5 A5 G5 A5 D5 B5 G5 B5 C#5 A5 E5 A5",58,.8);seq('pizz',t,b*2,"D3 A3 D3 A3 G3 D3 A3 E3",50,.4);seq('glock',T0('ball')+.18,1,"D6+A6:1",50)
b=.24;t=T0('smooth')      # smooth ride: a gliding little waltz
seq('harp',t,b/2,"D4 F#4 A4 D5 A4 F#4 G4 B4 D5 G5 D5 B4 A4 C#5 E5 A5 E5 C#5 D4 F#4 A4 D5 F#5 A5",58);seq('flute',t,b,"F#5:2 A5 B5:2 G5 A5 G5 E5 F#5:2",60);seq('str',t,b*3,"D4+F#4 D4+G4 C#4+E4 D4+F#4",56)
seq('bones' if 'bones' in INS else 'tuba',STOP,1,"D2:.35",96);nt('timp',STOP,38,.6,98);seq('trem',T0('sudden')+.05,1,"C#4+G4:1.3",54)
t=ROLLB;q=0;L0_=T1('climbs')-t      # the ball climbs: step by step
while q<14:nt('pizz',t+L0_*q/14,57+q,.12,62+2*q);nt('pizz',t+L0_*q/14+L0_/28,69+q,.10,48+2*q);q+=1
seq('str',W('climbs',4),1,"D4+F4+A4:1.4 E4+G4+Bb4:1.4",58);seq('horn',W('climbs',7),1,"A3+C#4:1.6",60)
seq('glock',CLICK-.11,1,"D6+A6:1.2",56);seq('brass',T1('click')+.04,1,"D4+F#4+A4+D5:.35",88);nt('timp',T1('click')+.04,38,.6,90)
seq('horn',W('click',1)+.1,.2,"A3+D4 A3+D4 D4+F#4:3",48)
seq('bsn',T0('just'),.22,"F#3 D3:2",74,.7);seq('bsn',W('just',2),.22,"E3 C#3:2",74,.7);seq('cel',W('just',4),.12,"A5 D6 F#6 A6:3",62)
seq('str',W('stops',0)-.05,1,"C#4+E4+G4:.30",70);nt('drum',UNF,49,1.2,102);nt('timp',UNF,38,1.,112);seq('brass',UNF,1,"D4+F4+A4:.28",96)
seq('pizz',W('stops',3),.24,"A4 - G#4 - A4",60,.5);seq('tuba',T1('stops')+.10,.2,"D2",80)
b=.235;t=T0('hill')-.10   # the hill: grumpy little march in G minor
seq('tuba',t,b,"G2 - D2 - G2 - D2 - C2 - G2 - D2 -",84,.6);seq('pizz',t+b,b,"Bb3+D4 - Bb3+D4 - Bb3+D4 - Bb3+D4 - C4+Eb4 - C4+Eb4 - C4+F#4",64,.5);seq('clar',t,b,"G4 A4 Bb4 D5 C5:.5 Bb4:.5 A4 Bb4 G4 Eb5 D5 C5 A4 F#4:2",66,.7)
b=.29;t=FLY2+.12          # the wedding
seq('harp',t,b/2,"D4 F#4 A4 D5 F#5 A5 D6 A5 G4 B4 D5 G5 A4 C#5 E5 A5",58);seq('str',t,b*4,"D4+F#4+A4 G4+B4",58);seq('horn',t,b*4,"D3+A3 G3+D4",54)
seq('str',T0('ido')-.05,1,"C#4+E4+A4:.5",48);seq('harp',LEAN0+.05,.05,"A4 B4 C#5 D5 E5 F#5 G5 A5 B5 C#6",58)
seq('bsn',T1('nice')+.08,.13,"A2 - D3",70,.6)
b=.155;t=KISS+.28;seq('brass',t,b,"D5 F#5 A5:2 G5 F#5 E5 D5:.9",84,.85);seq('str',t,b*4,"D4+F#4+A4 A4+C#5+E5",72);seq('harp',t,b/2,"D4 F#4 A4 D5 F#5 A5 D6 A5 A4 C#5 E5 A5 C#6 E6",56);seq('tuba',t,b*2,"D2 A1 A1",86,.7);nt('drum',t,49,1.,80)
seq('glock',t+7*b,b,"D6+A6:3",70);seq('pizz',t+7*b,b,"D3+D4+F#4:1",96,.6);nt('timp',t+7*b,38,.6,96);nt('drum',t+7*b,38,.1,80)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
mus=mus*gate(HIT+.35,T0('look')-.1,.25)*gate(SNAG-.02,T0('nice')+.0,.02)*gate(T1('stops')+.45,T1('stops')+.5,1.)
# ---------------- mix
v,sr=sf.read(S/'voice.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n]
wet=np.stack([v,v],1)          # the recording, dry: no echo, nothing added to it
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'));k=np.clip(e/.05,0,1);k=np.maximum(k,np.r_[k[4800:],np.zeros(4800)]);k=np.convolve(k,np.hanning(7200)/np.hanning(7200).sum(),'same')[:,None]
def tail():
    r=filt(np.exp(-tt(.45)*14)*noise(.45),250,3500);return r/np.sqrt((r**2).sum())
room=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],tail())[:len(x)] for c in(0,1)],1)
fxs=room(fx,.16)[:n];am=amb[:n]
# ducking that follows the voice: while he speaks, music stays 16 dB and effects 13 dB under him, whatever the score does
slow=lambda x:np.sqrt(np.convolve((x**2 if x.ndim==1 else (x**2).mean(1)),np.hanning(24000)/np.hanning(24000).sum(),'same'))+1e-6
def under(x,db_):
    g=np.minimum(1,10**(-db_/20)*slow(v)/slow(x));g=np.convolve(g,np.hanning(9600)/np.hanning(9600).sum(),'same')[:,None];return x*(1-k[:len(x)]*(1-g))
M=under(mus*1.0,16);F=under(fxs*1.15,13);mixd=wet*1.0+M+F+am*(1-.3*k)
mixd[-int(.10*SR):]*=np.linspace(1,0,int(.10*SR))[:,None]
meter=pyln.Meter(SR)
def master(x,target):
    for _ in range(4):
        x=x*10**((target-meter.integrated_loudness(x))/20);up=resample(np.pad(x,((0,(-len(x))%SR),(0,0))),0+4*(len(x)+(-len(x))%SR)) if False else x
        pk=abs(x).max(1);from scipy.ndimage import maximum_filter1d,uniform_filter1d;gr=np.minimum(1,.70/np.maximum(maximum_filter1d(pk,481),1e-6));x=x*uniform_filter1d(gr,481)[:,None]
    return x
mixd=master(mixd,-14.6)
sf.write(S/'mixed.wav',mixd.astype('f'),SR,subtype='PCM_24');sf.write(S/'music.wav',(mus*.8).astype('f'),SR,subtype='PCM_24');sf.write(S/'sound_effects.wav',(norm(F+am)*.8).astype('f'),SR,subtype='PCM_24')
print('LUFS',meter.integrated_loudness(mixd),'peak',abs(mixd).max(),'dur',len(mixd)/SR);rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
act=k[:,0]>.8;print('voice dB',rm(wet[act]),'music under voice',rm(M[act]),'fx under voice',rm(F[act]))

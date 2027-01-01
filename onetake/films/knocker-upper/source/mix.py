import json,sys,numpy as np,soundfile as sf,fluidsynth,pyloudnorm as pyln
from pathlib import Path
from scipy.signal import butter,sosfilt,fftconvolve,resample
SR=48000;S=Path(__file__).resolve().parent.parent/'sound';ev=json.load(open(S/'events.json'));REAL=json.load(open(S/'timing.json'));TM=REAL;L={l['id']:l for l in TM['lines']};DUR=round(REAL['duration']*60)/60;n=int(DUR*SR);g=globals();g.update(ev)
T0=lambda i:L[i]['t0'];T1=lambda i:L[i]['t1'];W=lambda i,j:L[i]['words'][j][1]
CM=json.load(open(S/'clock.json'));AT=lambda t:float(np.interp(t,CM['choreo'],CM['real'])) if t<=CM['choreo'][-1] else CM['real'][-1]+t-CM['choreo'][-1]     # a second typed against an older recording -> this recording
BACK=lambda t:float(np.interp(t,CM['real'],CM['choreo']))
hsh=lambda i:(np.sin(i*127.1+311.7)*43758.5453)%1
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
def bub(f=500,d=.10,g=1.):
    t=tt(d);return norm(np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/d))/SR)*np.exp(-t*26))*g
def crack(v=1.):return norm(filt(noise(.05),1200,9000)*np.exp(-tt(.05)*130)+.5*np.sin(2*np.pi*1900*tt(.05))*np.exp(-tt(.05)*160))*v
def step(f=700):return norm(knock(f,.05))



def puffs(t,v=1.):add(env(norm(filt(noise(.10),500,3800)*np.exp(-tt(.10)*34)),.002,.05),t,.34*v);add(bub(300,.09),t,.16*v)
def tapg(t,v=1.):add(norm(sum(np.sin(2*np.pi*f*tt(.12))*np.exp(-tt(.12)*q) for f,q in((2450,55),(3900,80),(6100,110)))+.3*filt(noise(.12),2500)*np.exp(-tt(.12)*240)),t,.30*v)
def clink(t,v=1.):add(ding(3100,.5),t,.10*v);add(ding(4150,.35),t+.05,.06*v)
def ringer(t,d,v=1.):x=tt(d);add(env(sum(np.sin(2*np.pi*f*x)*a for f,a in((2100,1),(2790,.6),(4310,.35)))*(.55+.45*np.sign(np.sin(2*np.pi*21*x))),.005,.08),t,.030*v)
for q,h in zip(SH0,HIT0):puffs(q,.9 if q<1 else .55);tapg(h,1. if q<1 else .6)
for i,q in enumerate(COINS):clink(q,.9);add(knock(1700,.06),q,.08)
add(creak(.22,170),T0('notme')-.42,.07);add(boing(190,.3),T1('sd1')+.08,.07)
for q in range(2):
    t=tt(1.5);add(env(norm(np.sin(2*np.pi*98*t)+.5*np.sin(2*np.pi*147*t)+.2*np.sin(2*np.pi*196*t)),.25,.6),T0('place')-.35+q*.0,.035)     # a ship's horn on the river
for q in range(7):add(step(560),T0('late')-.18+q*.115,.10)
add(metal(210,1.0,.9,4),GATE,.20);add(thud(70,.4,1.),GATE,.36);add(thud(110,.25,.9),LATE,.24);add(creak(.3,120),LATE+.10,.07)
for q in range(8):add(knock(1900 if q%2 else 1500,.03),T0('clock')+.10+q*.25,.07)
ringer(RING+.02,.40,1.);add(knock(700,.08),TAG,.16);add(ding(2637,.8),TAG+.04,.07);ringer(PUFF-.30,.26,1.1)
add(env(norm(filt(noise(.30),300,2400)*np.exp(-tt(.30)*12)),.004,.1),PUFF,.24);add(ding(1568,.7),PUFF+.06,.10);add(thud(120,.25,.8),SIGN,.20)
for i,q in enumerate(BANG):add(thud(92,.35,1.),q,[.42,.42,.55][i]);add(knock(230,.16),q,.36);add(metal(620,.25,.4,14),q+.01,.05)
for q in range(7):add(knock(980,.04),WAKE+.13*q,.10,-.6+.2*q);add(ding(1047*2**([0,2,4,5,7,9,11][q]/12),.4),WAKE+.13*q,.045,-.6+.2*q)
for q in range(3):add(env(norm(filt(np.sin(2*np.pi*np.cumsum(430-160*tt(.13)/.13)/SR)+.5*noise(.13),250,1600)),.005,.06),WAKE+.75+q*.27,.045,.5)     # somebody's dog
clink(PAYS,1.);swish(CHEER-.05,.12)
for q in range(4):add(ding(784*2**([0,4,7,12][q]/12),.45),CHEER+.07+q*.07,.05)
swish(OFF+.05,.12)
for q in range(5):add(step(420),OFF+.20+q*.24,.05)
add(sweep(.36,500,2600),POLE-.02,.10);add(knock(1400,.05),POLE+.34,.12)
x=SCR0
while x<SCR1-.12:add(env(norm(filt(noise(.11),3200,7000)),.02,.05),x,.030,.2);x+=.21
add(creak(.2,160),DUCK-.2,.05);add(ding(1175,1.2),DUCK+.25,.06)
swish(WHIP+.05,.26,1300);add(ding(1976,.6),WHIP+.14,.08)
for q in range(12):add(bub(700+60*(q%5),.05),PCK+.05+q*.075,.07,R.uniform(-.4,.4))
puffs(S1,.8);tapg(TAP1,1.);puffs(S2,.55);tapg(TAP2,1.)
add(knock(980,.05),LIT,.12);add(ding(1568,1.),LIT+.02,.08)
clink(SIX,1.);add(sweep(.5,900,2200),SIX-.05,.05)
add(creak(.5,80),OPN,.15);add(thud(90,.3,.8),OPN+.46,.18)
add(boing(260,.3),RUP,.13);add(ding(1568,.6),RUP+.12,.07);add(ding(1976,.6),RUP+.20,.06)
def snore(t,v=1.):
    d=.95;x=tt(d);p=np.cumsum(62*(1+.15*np.sin(2*np.pi*2*x)))/SR;y=filt(((p%1)*2-1)+.35*noise(d),90,900);add(env(norm(y)*np.sin(np.pi*x/d)**1.2,.1,.2),t,.085*v)
snore(T0('next')-.28,.5);snore(W('next',2)+.44,1.)
add(creak(.35,85),SHUT,.10);add(thud(85,.3,.8),SHUT+.42,.16)
for q in range(5):add(step(480),T0('face')+.55+q*.39/2,.06)
add(creak(.2,170),SHOW,.06);add(ding(1760,.6),SHOW+.10,.07)
for q in range(13):add(knock(1900 if q%2 else 1500,.03),T0('who')+.30+q*.25,.055)
for q in range(30):add(knock(600+90*(q%7),.06),RAIN+.028*q+.40,.10,R.uniform(-.7,.7));add(ding(2100+130*(q%6),.18),RAIN+.028*q+.40,.022,R.uniform(-.7,.7))
add(thud(110,.25,.9),CHP,.22)
add(env(norm(filt(noise(.30),300,2400)*np.exp(-tt(.30)*12)),.004,.1),VANM,.18);add(knock(300,.1),VANM+.42,.14)
for q in range(5):add(bub(600,.05),VANM+.44+q*.07,.07)
for q in(0,.13,.26):add(env(np.sin(2*np.pi*np.cumsum(3000+700*np.sin(2*np.pi*11*tt(.10)))/SR),.01,.03),OPN2+.35+q,.020,.5)   # morning sparrow
snore(OPN2+.1,.7)
add(boing(150,.4),JOLT,.16);add(thud(80,.3,.8),JOLT+.28,.16)
add(creak(.3,100),SHUT2,.09);add(thud(85,.25,.8),SHUT2+.30,.16)
add(boing(170,.35),T1('why')+.08,.07);clink(FLIP+.06,1.)
puffs(S3,1.);tapg(NOSE,.5);add(knock(520,.10),NOSE,.34);add(boing(330,.35),NOSE+.02,.16)
# ---------------- score
fs=fluidsynth.Synth(samplerate=float(SR),gain=.55);sid=fs.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
fs.set_reverb(.62,.35,.8,.42)
INS=dict(pizz=(0,45),bass=(1,32),bsn=(2,70),clar=(3,71),str=(4,48),trem=(5,44),horn=(6,60),brass=(7,61),cel=(8,8),harp=(10,46),tuba=(11,58),glock=(12,9),timp=(13,47),vib=(14,11),mute=(15,59))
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
b=.25     # four in the morning: brushed swing in D minor, walking bass, muted trumpet
def walk_(t,n,v=66):
    L_=["D2 F2 A2 C3","B2 A2 G2 F2","E2 G2 B2 D3","A2 G2 F2 E2"]
    for q in range(n):
        seq('bass',t+q*4*b,b,L_[q%4],v,.85)
        for k_ in range(4):nt('drum',t+(q*4+k_)*b,42 if k_%2 else 44,.05,30);(k_%2==1) and nt('drum',t+(q*4+k_)*b+b*.66,42,.04,22)
        seq('vib',t+q*4*b+b*.66,b,["F4+A4+C5 - F4+A4+C5","F4+A4+B4 - F4+A4+B4","G4+B4+D5 - G4+B4+D5","G4+C#5+E5 - G4+C#5+E5"][q%4],v-22,.35)
walk_(.05,4);seq('mute',1.1,b*.667,"D5 F5 A5:2 G#5 A5 F5:2 D5:2",46,.8);seq('mute',T0('pay'),b*.667,"A5 C6 A5 G5 F5:2 D5:2",44,.8)
seq('bsn',T0('notme')-.03,.2,"A3 F3 D3:2",56,.6);seq('pizz',T1('sd1')+.05,.14,"D4 - A3",54,.5)
t=T0('place')-.05;walk_(t,2,62);seq('clar',t+.1,b*.667,"D4:2 F4 A4:2 C5 B4:2 A4 F4:3",48,.9)
t=T0('late')-.05;[nt('str',t+q*.11,62+[0,3,7,3][q%4]+q//5,.08,50+q) for q in range(int((GATE-t)/.11))];seq('brass',LATE,1,"D4+F4+G#4:.45",70);seq('tuba',LATE+.02,.3,"D2 A1",70,.7)
b=.22;t=T0('clock')-.04;seq('cel',t,b/2,"D5 A5 F5 A5 D5 A5 F5 A5 E5 B5 G5 B5 C#5 A5 G5 E5",42,.6);seq('bsn',TAG+.05,.18,"F3 E3 D#3 D3:2",54,.7)
t=T0('human')-.04;seq('bass',t,.25,"D2 F2 A2 C#3",66,.8);seq('brass',PUFF+.02,1,"F4+A4+C5+E5:.4",62);seq('vib',SIGN,.11,"D5 F5 A5 C6 E6:3",46,.9)
t=T0('door')-.05;seq('pizz',t,.22,"D3 - A2 -",54,.5);seq('brass',BANG[2]+.02,1,"C#4+G4+B4:.3",60)
b=.2;t=WAKE;seq('bass',t,b,"D2 D3 A2 D3 C3 A2 F2 A2",66,.7);seq('clar',t,b/2,"A4 D5 F5 A5 F5 D5 A4 D5 E5 G5 A#5 G5",52,.7)
b=.25;t=T0('free')-.05;walk_(t,2,64);seq('mute',CHEER,b*.667,"F5 A5 D6:2 C6 A5:3",52,.8)
seq('bsn',T0('exactly')-.02,.19,"D3 F3 A3:1.5",56,.7);seq('vib',T1('sd2')+.06,.1,"A5 D6:2",42,.9)
b=.24;t=T0('quiet')-.03;seq('pizz',t,b,"D3 - F3 - A3 - G#3 - A3 - F3 - E3 - D3 - C#3 - A2 -",48,.35);seq('bsn',t+b,b*2,"D4 F4 E4 D4 C#4 A3",40,.5)
t=T0('mary')-.08;seq('str',t,1,"D4+A4:.8 E4+B4:.8 F4+A4+D5:1.6",50);seq('horn',t,1,"D3+A3:.8 E3+B3:.8 D3+A3+D4:1.5",52);seq('harp',WHIP,.06,"D4 F4 A4 D5 F5 A5 D6",48)
seq('pizz',PCK,.15,"D5 F5 A5 F5 D5 F5 B5 F5",44,.5)
b=.25;t=LIT+.05;walk_(t,3,62);seq('mute',t+.2,b*.667,"D5 F5 A5:2 C6 B5 A5:3 F5:2 E5 D5:3",46,.85)
seq('vib',SIX,.09,"D5 F#5 A5 D6 F#6",46,.9)
t=T0('rosie')-.04;seq('cel',t,.16,"D5 F#5 A5 F#5 E5 A5",46,.8);seq('harp',RUP,.07,"D4 F#4 A4 D5 F#5 A5 D6",52);seq('str',RUP+.05,1,"D4+F#4+A4+D5:.8",54)
seq('bsn',T0('next')-.02,.24,"F3 D3",44,.6)
b=.23;t=T0('face')-.02;seq('pizz',t,b,"D3 A3 F3 A3 D3 A3",52,.45);seq('clar',SHOW,.12,"A4 D5 F#5 A5 D6:3",50,.8)
t=T0('who')-.05;seq('cel',t,.25,"A5 F5 D5 F5 G5 E5 C5 E5 F5 D5 B4 D5 E5 C#5",42,.9);seq('str',t,1,"D4+F4+A4:1.0 C4+E4+G4:1.0 B3+D4+F4:.9 A3+C#4+E4:.6",40)
b=.16;t=RAIN+.15;seq('vib',t,b/2,"D5 E5 F#5 G5 A5 B5 C#6 D6 E6 D6 B5 A5 G5 F#5 E5 D5",46,.7);seq('bass',t,b*2,"D2 A2 B2 G2",66,.7);seq('brass',CHP,1,"D4+F#4+A4+D5:.35",64)
t=W('cheap',5)-.05;seq('clar',t,.20,"A4:1 F#4:1 E4:1 D4:3",48,.95);seq('str',t,1,"G3+B3+D4:.5 F#3+A3+D4:.9",42)
t=T0('noon')-.25;seq('cel',t,.14,"F5 - D5 -",36,.5);seq('brass',JOLT,1,"C#4+G4+B4+E5:.32",66)
seq('pizz',LEAN,.14,"D3 - A3",52,.5);seq('bsn',T1('why')+.06,.16,"E3 C#3",50,.6)
seq('pizz',AIM,.13,"A3 A3 A3",46,.35)
t=NOSE+.20;seq('vib',t,.11,"A5 F#5",50,.6);seq('bass',t,.11,"D2 A2",72,.6);u_=min(t+.24,n/SR-.40);seq('brass',u_,1,"D4+F#4+A4+E5:.26",82);seq('vib',u_,1,"D5+F#5+A5:.28",56);seq('tuba',u_,1,"D2:.26",86);nt('drum',u_,49,.4,58)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
mus=mus*gate(W('pay',5)+.45,T0('notme')-.10,.5)*gate(S1-.30,LIT-.02,.04)*gate(W('next',2)-.25,T0('face')-.10,.03)*gate(T0('end')-.30,AIM-.10,.03)*gate(T0('who')-.15,T0('who')-.05,.4)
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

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
def bub(f=500,d=.10,g=1.):
    t=tt(d);return norm(np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/d))/SR)*np.exp(-t*26))*g
def crack(v=1.):return norm(filt(noise(.05),1200,9000)*np.exp(-tt(.05)*130)+.5*np.sin(2*np.pi*1900*tt(.05))*np.exp(-tt(.05)*160))*v
def step(f=700):return norm(knock(f,.05))
for q in range(5):add(bub(420+90*q),.25+q*.07,.08,-.3+.15*q)
swish(1.25,.10);add(ding(1980,.8),2.0,.08)
add(thud(90,.3,.8),T0('cave')-.06,.22);add(thud(70,.25,.8),T1('cave')-.05,.16)
for q in(W('orwhat',3)-.02,W('orwhat',3)+.22,W('orwhat',3)+.44):add(knock(620,.08),q,.20,.3)
add(ding(1760,.9),T1('thumb')+.02,.08);swish(W('claw',3),.12);add(ding(2350,1.),W('claw',4)+.12,.14)
a=T0('charge')-.2;x=0
while a+x<SNAP-.12:
    v=1 if a+x>T1('aims')-.12 else .5;add(step(500+R.uniform(-90,90)),a+x,.14*v+.05,.45-.4*max(0,a+x-16)/1.);x+=.085 if v<1 else .055
add(creak(.35,140),T0('aims')+.12,.16);add(knock(880,.12),T0('aims')+.46,.30)
add(env(sweep(.45,240,2600)*np.linspace(.1,1,int(.45*SR))**2,.05,.01),SNAP-.46,.24)
add(crack(),SNAP-.09,.32);add(thud(54,.8,.5),SNAP+.10,.24);add(metal(300,.7,.8,7),SNAP+.10,.05)
add(sweep(.9,3800,140),FZ+.05,.30);add(metal(196,2.6,.5,1.2),FZ+.1,.11)
add(ding(1568,.5),T0('never')+.30,.10);add(boing(210,.4),T0('what')+.02,.16)
add(sweep(.55,300,4200)[::-1]*.9,REW-.02,.26);add(creak(.4,120),REW+.08,.14)
add(ding(2093,.9),W('plug',2)+.02,.12);add(ding(1568,.9),W('plug',6)+.02,.12)
for q in range(4):add(bub(600+70*q),W('plug',6)+.15+q*.12,.06)
add(creak(PUNCH-SHUT0-.1,80),SHUT0,.13);add(thud(78,.4,.8),PUNCH+.13,.55);add(knock(340,.2),PUNCH+.13,.30)
add(env(filt(noise(1.7),500,3000)*np.exp(-tt(1.7)*1.5),.03,.4),PUNCH+.13,.12)
add(bub(180,.5,1.),BORN,.28);add(boing(95,.6),BORN+.35,.10)
t=tt(BOOM-CRUSH0);u=t/t[-1];add(env(norm(np.sin(2*np.pi*np.cumsum(70+420*u**2.5)/SR)*(.15+u)+.25*filt(noise(len(t)/SR),100,900)[:len(t)]*u),.1,.01),CRUSH0,.24)
add(creak(.8,55),CRUSH0+.35,.10)
add(crack(),BOOM-.06,.42);add(thud(40,1.5,.6),BOOM-.02,.50);add(norm(filt(noise(1.0),90,1200)*np.exp(-tt(1.0)*5)),BOOM+.02,.13);add(thud(36,1.4,.7),T1('boom')+.02,.70);add(metal(120,1.6,.9,2.2),T1('boom')+.02,.18)
t=tt(3.2);add(env(norm(np.sin(2*np.pi*92*t)*(1+.4*np.sin(2*np.pi*11*t))+.5*np.sin(2*np.pi*138*t)),.3,.5),BOOM+.75,.055)
add(ding(1318,1.2),W('sun',7),.12)
for q in range(4):add(crack(.8),WAVE+.02+q*.27,.10,.2*(-1)**q)
add(thud(180,.15,.5),T0('notclaw')+.02,.28);add(ding(1760,.9),W('notclaw',3)+.05,.14)
add(thud(48,.5,1.),UNF-.03,.42);add(crack(),UNF-.04,.25);t=tt(LAND-UNF);add(env(np.sin(2*np.pi*np.cumsum(500+900*np.sin(np.pi*t/t[-1]))/SR),.03,.05),UNF+.05,.03)
add(thud(62,.5,1.),LAND+.03,.50);add(norm(filt(noise(.5),200,1600)*np.exp(-tt(.5)*9)),LAND,.22)
for q in range(6):add(ding(2093*2**([0,4,7,12,7,4][q]/12),.4),LAND+.25+q*.13,.05,.3*(-1)**q)
add(env(filt(noise(.45),700,2600),.12,.2),OUT+.22,.06);add(env(filt(noise(.4),700,2600),.12,.2),OUT+.60,.05)
# the crackling sea
for q in range(70):add(crack(R.uniform(.4,1)),T0('war')+.35+R.uniform(0,3.6),.075,R.uniform(-.8,.8))
for q in range(4):
    t=tt(1.);add(env(np.sin(2*np.pi*1180*t)*np.exp(-t*4.5),.004,.2),T0('war')+.1+q*1.1,.07)
t=tt(3.4);add(env(norm(np.sin(2*np.pi*43*t)*(1+.6*np.sin(2*np.pi*5.5*t))+.4*np.sin(2*np.pi*86*t)),.5,.5),T0('war')+1.0,.09)
# doorman
add(ding(1568,.7),T0('ohcave')+.75,.07)
for q in range(4):add(thud(70+6*q,.3,.8),LOU+.06+q*.17,.30,.5-.1*q)
add(knock(420,.1),T0('dont')-.05,.10)
add(bub(500),POP,.14);add(creak(.18,170),POP+.12,.13);add(knock(980,.14),POP+.30,.42);add(boing(250,.35),POP+.34,.14)
for q in range(14):add(step(520+R.uniform(-90,90)),POP+.62+q*.055,.22*(1-q/16),.3+.045*q)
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
b=.25     # a showdown on the sea bed: sneaky western in E minor
seq('bass',0,b*2,"E2 B2 E2 B2 G2 D2 A2 B2",86,.5);seq('pizz',0,b,"E4 B3 G4 B3 E4 B3 A4 G4 F#4 D4 A4 D4 G4 E4 F#4 D#4",68,.5);seq('clar',b*2,b,"E4:1.5 G4:.5 B4:2 A4:1 G4:1 F#4:2 D#4:2 E4:2",66,.8)
b=.24;t=T0('cave')-.05    # Carl: heavy tuba stomp
seq('tuba',t,b,"E2 - B1 - E2 - B1 -",92,.6);seq('bsn',t,b,"E3 E3:.5 F#3:.5 G3 E3 B3 A3 G3 F#3",74,.6);seq('pizz',t+b,b*2,"G3+B3 G3+B3 G3+B3 F#3+B3",62,.4)
seq('flute',T0('last')-.02,.16,"B5 - - G5 - - E5:3",60,.7);seq('harp',T0('last')+.9,.09,"E5 F#5 G5 B5",48)
t=T0('orwhat')-.05;seq('tuba',t,b,"C2 - G2 - C2 - B1",90,.6);seq('bsn',t,b,"C3 E3 G3 E3 A3 G3 F#3",72,.6)
seq('pizz',T1('nope')+.10,.13,"E4 - B3 - E3",70,.5)
b=.23;t=T0('thumb');seq('clar',t,b,"G5 F#5 G5 E5 D5 E5 B4:2",58,.7);seq('pizz',t,b*2,"E3+B3 G3+B3 E3+B3 D3+A3",58,.4)
seq('horn',W('claw',3)-.05,1,"E3+B3+E4:1.0",78);nt('timp',W('claw',4),40,.7,86)
q0=T0('charge')-.15;nq=int((SNAP-.15-q0)/.115)       # the charge
for q in range(nq):nt('timp',q0+q*.115,40 if q%4==0 else 47 if q%4==2 else 40,.1,58+q*2.0);nt('str',q0+q*.115,52+[0,3,7,3][q%4]+q//4,.09,56+q*2)
seq('trem',T0('aims'),1,"E4+G4+Bb4:1.1",66)
nt('drum',T1('snap')+.02,49,1.6,84);nt('timp',T1('snap'),40,1.2,90);seq('brass',T1('snap')+.02,1,"E4+G4+Bb4+C#5:.28",84)
b=.26;t=T0('freeze')+.05  # stopped time
seq('cel',t,b,"E5 B5 G5 B5 F#5 B5 G5 D6 E5 B5 G5 B5 A5 E6",56,.8)
seq('bsn',T0('what'),.20,"E3 G3 Bb3:1.5",62,.7)
b=.25;t=T0('closer');seq('cel',t,b,"E5 G5 B5 D6 E6 D6 B5 G5 A5 C6 E6 C6 B5 F#5 D#5 B4",56,.8);seq('pizz',t,b*2,"E3 B3 E3 B3 A3 E3 B3 F#3",52,.4)
t=T0('slam');seq('str',t,1,"E4+G4:.9 G4+B4:.95",56);nt('timp',PUNCH+.13,40,.6,92)
b=.19;t=T0('jet');seq('harp',t,b/2,"E4 G4 B4 E5 G5 B5 E6 B5 D4 F#4 A4 D5 F#5 A5 D6 A5 C4 E4 G4 C5 E5 G5 C6 E6",58);seq('flute',t,b,"E5 G5 B5:2 A5 B5 G5:2 E5 G5 C6:3",60)
Lc=BOOM-CRUSH0
for q in range(16):nt('trem',CRUSH0+Lc*q/16,52+q,.12,52+q*3);nt('timp',CRUSH0+Lc*q/16,40,.08,40+q*3)
nt('drum',T1('boom'),49,2.2,88);nt('drum',BOOM,35,.4,90);nt('timp',BOOM,40,1.4,112)
seq('brass',T1('boom')+.02,1,"E4+G#4+B4+E5:.5",84);seq('str',T0('sun'),1,"E4+G#4+B4:1.6 C4+E4+G4+C5:1.8",66);seq('horn',T0('sun'),1,"E3+B3:1.6 C3+G3:1.8",66);seq('harp',W('sun',4),.11,"C4 E4 G4 C5 E5 G5 C6 E6 G6",56)
seq('pizz',T0('sound'),.22,"E4 - G4 - B4",60,.5);seq('bsn',T0('notclaw'),.2,"D#3 B2:1.6",74,.7);seq('glock',W('notclaw',3)+.05,.12,"B5 E6:2",56)
seq('brass',UNF-.03,1,"E4+G4+Bb4:.14",78);seq('clar',UNF+.12,.075,"B5 A5 G5 F#5 E5 D5 C5 B4",40)
seq('tuba',T0('lights')-.02,.24,"E2 - B1",88,.6)
b=.21;t=T0('war')-.10     # 1943: snare and brass
for q in range(int((T1('war')-t)/(b/2))):nt('drum',t+q*b/2,38,.05,[70,30,46,30,62,30,50,40][q%8])
seq('tuba',t,b*2,"E2 B1 E2 B1 G2 D2 A1 B1 E2 B1 E2",84,.5);seq('horn',t,b,"E4:1.5 E4:.5 G4 B4:2 A4 G4 F#4:2 A4:1.5 A4:.5 B4 D5:2 C5 A4 B4:2 G4 F#4 E4:2",72,.8)
seq('trem',W('war',8),1,"E5+F5:1.1",40)
b=.24;t=T0('ohcave')-.08;seq('pizz',t,b,"E4 B3 G4 B3 E4",62,.5);seq('clar',t,b,"E4:1.5 G4:.5 B4:2",56,.8)
seq('tuba',LOU+.05,.19,"E2 E2 E2 E1+B1:2.",98,.7);seq('bones' if 'bones' in INS else 'tuba',T1('lobster')+.05,.2,"Bb1:1",70)
seq('trem',T1('says2')+.05,1,"E4+G4:.8",34)
nt('timp',POP+.30,40,.5,84);b=.15;t=POP+.62;seq('pizz',t,b,"E4+E5 G4+G5 B4+B5 A4+A5 B4+B5",84,.6);seq('bsn',t,b,"E3 G3 B3 A3 B3",74,.7);seq('brass',t+5.4*b,1,"E4+G#4+B4+E5:.28",90);seq('tuba',t+5.4*b,1,"E2:.3",92);nt('drum',t+5.4*b,49,.8,76);seq('glock',t+5.4*b,1,"E6+B6:.6",60)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
HOLD0=BOOM-.10;HOLD1=BOOM-.01
mus=mus*gate(T0('nope')-.12,T1('nope')+.04,.06)*gate(T1('lights')-.02,T0('war')-.12,.12)*gate(T0('trust')-.25,T1('trust')+.05,.25)*gate(HOLD0,HOLD1,.15)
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

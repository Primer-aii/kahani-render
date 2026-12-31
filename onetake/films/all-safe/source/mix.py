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
# ---------------- ambience and foley
# no constant crowd or wind bed: synthetic murmur reads as hiss under a voice
sp=np.load(S/'camera_speed.npy');i=0
while i<len(sp):                                 # a whoosh for every fast camera move
    if sp[i]>19:
        j=i
        while j<len(sp) and sp[j]>9:j+=1
        pk=i+int(np.argmax(sp[i:j]));d=max(.38,min(.95,(j-i)/60+.28));x=np.r_[sweep(d*.55,260,1700),sweep(d*.6,1700,330)];m=len(x);x*=np.exp(-.5*((np.arange(m)/m-.5)/.19)**2);add(filt(x,120),pk/60-d*.57,.10+.12*min(1,sp[pk]/45),-.3 if (i//7)%2 else .3,raw=True);i=j
    i+=1
def swish(t,k=.3,f=900):add(env(sweep(.24,f*.5,f*3),.08,.1),t-.12,k)
swish(AT(.95),.10);add(creak(.6,80),AT(3.0),.10);add(creak(.5,70),AT(3.75),.09);add(ding(2350,.8),AT(5.28),.10);swish(AT(8.2),.10);add(thud(150,.12,.8),W('eat',6)+.02,.18);swish(AT(10.86),.12);add(ding(1980,.9),AT(11.2),.16)
add(creak(.7,65),AT(13.9),.13);add(creak(.5,120),AT(15.1),.18)
def twang(f):t=tt(.5);return norm(np.sin(2*np.pi*f*t*(1+.02*np.exp(-t*9)))*np.exp(-t*9)+.6*filt(noise(.5),900,6500)*np.exp(-t*60))
add(twang(118),SNAP2,.62);add(knock(700),SNAP2,.25);add(filt(crowd(.9,'gasp'),None,2600),SNAP2+.16,.13)
for k in range(4):add(creak(.12,200+40*k),AT(16.15)+k*.17,.12)
add(twang(84),FALL,.72);t=tt((CRASH)-(FALL));add(env(np.sin(2*np.pi*np.cumsum(1650*np.exp(-t*1.05))/SR)*.5+.1*np.sin(4*np.pi*np.cumsum(1650*np.exp(-t*1.05))/SR),.05,.03),FALL,.15)
add(thud(46,1.1,.8),CRASH,1.05);add(norm(filt(noise(.8),200,6500)*np.exp(-tt(.8)*8)),CRASH,.55)
for k in range(26):add(knock(R.uniform(240,900)),CRASH+R.exponential(.16),R.uniform(.12,.42),R.uniform(-.8,.8))
for k in range(9):add(thud(R.uniform(150,240),.1,.2),CRASH+.35+.09*k+R.uniform(0,.05),.12,R.uniform(-.7,.7))
t=tt(1.5);add(env(filt(noise(1.5),500,3200)*np.clip(t/1.3,0,1)**2*np.exp(-np.clip(t-1.3,0,1)*16),.1,.1),W('breath',4)-.1,.10)
add(env(sweep(.26,300,3200),.12,.05),CHOP-.24,.42);add(thud(58,.9,1.),CHOP,1.0);add(knock(330,.3),CHOP,.8);add(twang(96),CHOP+.015,.6)
# bullet time
x=metal(196,3.4,.5,1.1);add(x,FZ,.17);r_=env(filt(noise(.55),3000)*np.linspace(0,1,int(.55*SR))**3,.01,.02);add(sweep(.9,3800,140),FZ-.02,.34)
t=tt((CLANG)-(FZ));drone=sum(np.sin(2*np.pi*f*t+i)*(.6+.4*np.sin(2*np.pi*.13*(i+1)*t)) for i,f in enumerate((55,82.4,110.3,164.8)));add(env(norm(drone),.5,.12),FZ,.10)
for k in range(int((REW0-AT(23.1))/.62)):add(knock(1250 if k%2 else 980,.06),AT(23.1)+k*.62,.10,.25*(-1)**k)
add(sweep(REW1-REW0+.45,280,4600)[::1],REW0-.22,.40);add(twang(130)[::-1],REW1-.5,.34);add(ding(1320,.7),REW1,.13);add(creak(.9,48),REW1+.1,.20)
add(creak(.5,60),W('bent',2),.10);add(metal(640,.5,.6,9),W('bent',6),.16);add(metal(820,.4,.6,10),W('bent',9),.15)
add(twang(88),RECUT,.62);add(boing(118,1.3),SNAPS,.42);add(metal(230,1.,.6,5),SNAPS+.05,.25)
for k in range(5):add(metal(900+60*k,.18,.7,22),KICK+k*.08,.20,.4)
add(boing(210,.4),KICK,.18);add(metal(520,.5,1.,8),TEETH,.30,.3)
t=tt(.62);add(env(sweep(.62,180,2600)*np.linspace(.1,1,int(.62*SR))**2,.05,.01),CLANG-.62,.42)
add(metal(148,2.4,1.3,2.),CLANG,1.0);add(metal(331,1.6,1.2,3.4),CLANG+.004,.55,.3);add(thud(42,1.2,.8),CLANG,1.15)
for k,(a,b) in enumerate(((.30,.4),(.52,.26),(.70,.15))):add(knock(260+40*k),CLANG+a,b);add(thud(95,.2),CLANG+a,b)
add(filt(crowd(1.1,'gasp'),None,2600),CLANG+.10,.16);add(creak(.9,58),AT(38.5),.20);add(creak(.5,75),AT(39.3),.10);add(ding(1480,.5),T0('stops')+.02,.07)
add(filt(crowd(2.4,'cheer'),200,3800),T1('safe')+.02,.13)
t=tt(3.2);add(env(norm(filt(np.sin(2*np.pi*(58*t+9*t*t))+.4*np.sin(2*np.pi*(117*t+18*t*t))+.25*noise(3.2),50,700)),.4,.5),AT(43.7),.11);add(ding(1568,1.3),AT(44.32),.19);add(ding(2093,1.3),AT(46.22),.19)
for k in range(15):add(thud(R.uniform(48,90),.35,.6),T0('cities')-.12+k*.082+R.uniform(0,.03),.34-.012*k,R.uniform(-.8,.8));add(ding(880*2**([0,2,4,7,9,12,14,16,19,21,24,26,28,31,33][k]/12),.5),T0('cities')-.1+k*.085,.035)
def crunch(d=.16):return norm(sum(np.pad(env(filt(noise(.022),500,5200),.001,.02),(int(R.uniform(0,d-.03)*SR),0))[:int(d*SR)] if True else 0 for _ in range(0)) if False else np.sum([np.r_[np.zeros(a:=int(R.uniform(0,d)*SR)),env(filt(noise(.02),500,5200),.001,.018),np.zeros(int((d+.05)*SR)-a)][:int((d+.05)*SR)]*R.uniform(.3,1) for _ in range(11)],axis=0))
add(ding(3100,.6),AT(48.95),.11);add(crunch(.2),T0("hat")+.52,.42)
for k,q in enumerate(map(AT,(49.24,49.48,49.72))):add(crunch(.13),q,.6-.06*k)
add(metal(1900,.4,.4,9),AT(51.25),.07);swish(T1('salt')+.24,.15)
for k in range(8):add(env(filt(noise(.06),4500),.004,.05),T1("salt")+.56+k*.131,.5,-.35)
add(crunch(.14),AT(52.42),.5);add(crunch(.12),AT(52.64),.4)
# ---------------- score
fs=fluidsynth.Synth(samplerate=float(SR),gain=.55);sid=fs.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
fs.set_reverb(.62,.35,.8,.42)
INS=dict(pizz=(0,45),bass=(1,32),bsn=(2,70),clar=(3,71),str=(4,48),trem=(5,44),horn=(6,60),brass=(7,61),cel=(8,8),harp=(10,46),tuba=(11,58),glock=(12,9),timp=(13,47),flute=(14,73),bones=(15,57))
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
b=.30     # hook: sneaky pizzicato in D minor
seq('bass',AT(0),b*2,"D2 A2 D2 A2 Bb1 F2 A1 A2 D2",84,.5);seq('pizz',AT(.0),b,"D4 A4 F4 A4 D4 A4 F4 A4 D4 Bb4 F4 Bb4 C#4 A4 E4 A4 D4",70,.5);seq('bsn',AT(.6),b,"D3:1.5 E3:.5 F3 D3 A3:2 Ab3:1 G3:1 F3 E3 C#3:2 D3:2",74)
nt('timp',AT(4.1),38,1.2,70);seq('trem',AT(4.1),1,"D3+Ab3:.85",52);seq('pizz',AT(5.05),.16,"A4 D5 F5 A5",80,.5)
b=.29     # Barnaby: pompous oom-pah in F
seq('tuba',AT(6.2),b,"F2 - C2 - F2 - C2 - Bb1 - F2 - C2 - C2 - ",86,.6);seq('pizz',AT(6.2)+b,b,"A3+C4 - A3+C4 - A3+C4 - Bb3+E4 - Bb3+D4 - A3+C4 - Bb3+E4 - ",66,.5);seq('clar',AT(6.2),b,"F4 A4 C5 A4 F4:.5 G4:.5 A4 G4 E4 D4 F4 Bb4 A4 G4 E4 F4",60,.7)
seq('harp',AT(10.55),.045,"C4 E4 G4 Bb4 C5 E5 G5 Bb5",66);seq('brass',AT(10.98),.2,"F4+A4+C5:1",84);nt('drum',AT(10.98),49,1,50)
b=.33     # New York, 1854: a little waltz
seq('bass',AT(11.75),b*3,"Bb1 Eb2 F2",84,.6);seq('str',AT(11.75),b*3,"Bb3+D4+F4 Bb3+Eb4+G4 A3+C4+Eb4",70);seq('flute',AT(11.75),b,"F5:2 D5 G5:2 Eb5 F5 Eb5 C5",72);seq('harp',AT(11.75),b/2,"Bb3 D4 F4 Bb4 F4 D4 Eb4 G4 Bb4 Eb5 Bb4 G4 F4 A4 C5 Eb5 C5 A4",56);seq('horn',AT(11.75),b*3,"D3+F3 Eb3+G3 F3+A3",66)
seq('trem',AT(14.8),1,"G3+Bb3:.9",56);seq('bsn',AT(14.8),.3,"G2 Bb2 C#3",70)
seq('trem',SNAP2+.02,1,"C#4+G4+Bb4:1.2",74);seq('trem',SNAP2+.3,1,"C#5+E5:.95",58);nt('timp',SNAP2,37,.8,92)
for k in range(9):nt('trem',FALL-.05+k*.10,82-k*3,.13,86)
nt('drum',CRASH,49,2,112);nt('drum',CRASH,35,.3,118);nt('timp',CRASH,36,1,112);seq('bones',CRASH,1,"C2+F#2:.5",96)
# circus drum roll to the order
t=T0('breath')+.05;e=T0('cut')-.06;k=0
while t<e:u=(t-T0('breath'))/(e-T0('breath'));nt('drum',t,38,.05,34+62*u+(k%2)*5);t+=.052;k+=1
for k in range(int((T0('cut')-T0('breath')-.15)/.29)):nt('timp',T0('breath')+.1+k*.29,38 if k%2==0 else 45,.25,46+k*7)
seq('trem',T0('breath'),1,"D3+A3:2.45",48);seq('trem',T0('breath')+1.2,1,"F4+A4:1.25",62)
nt('timp',CHOP,33,2,120);nt('drum',CHOP,57,2.,86);seq('bones',CHOP,1,"D2+Eb2:.35",92)
b=.62     # frozen: celesta clockwork
seq('cel',AT(23.1),b/2,"D5 A5 F5 E5 D5 A5 G#5 F5 D5 Bb5 A5 F5 E5 D5 C#5 E5 D5 F5",62);seq('harp',AT(23.1),b*2,"D3+A3 Bb2+F3 G2+D3 A2+E3 D3",58);seq('str',AT(24.05),b*4,"F4+A4 G4+Bb4",38)
b=.27     # tight: poised pizzicato; gone: the machine wakes
seq('pizz',REW1,b,"D4 F4 A4 D5 A4 F4 D4 F4 Bb4 D5 Bb4 F4 E4 G4",68,.5);seq('bass',REW1,b*2,"D2 D2 D2 Bb1 Bb1 A1 A1",80,.5);seq('flute',REW1+.27,b,"A5:2 F5 G5:2 E5 F5:3 D5 C#5:2",54);seq('str',REW1,b*7,"D4+F4 D4+E4",46)
t=SNAPS-.1;k=0;ar=[50,57,62,65,69,65,62,57]
while t<CLANG-.10:
    u=(t-SNAPS)/(CLANG-SNAPS);nt('str',t,ar[k%8]+(12 if u>.45 else 0)+(1 if u>.7 else 0),.10,70+42*u);nt('pizz',t,ar[k%8]+12,.1,60+30*u)
    if k%2==0:nt('bass',t,38+(1 if u>.7 else 0),.16,82+25*u);nt('drum',t,41 if k%4 else 43,.1,38+50*u)
    t+=.135-.035*u;k+=1
seq('horn',KICK,1,"D3+A3:.6 F3+Bb3:.6 G#3+B3:.75",88);seq('brass',TEETH-.1,1,"D4+G#4:.55 E4+Bb4:.5",92)
nt('drum',CLANG,49,2.5,120);nt('timp',CLANG,38,1.6,124);seq('bones',CLANG,1,"D2+A2:.5",110);seq('brass',CLANG,1,"D4+F4+A4:.35",104)
seq('pizz',AT(38.0),.36,"D4 - C#4 -",58,.5);seq('bsn',AT(39.42),.3,"A3 D3:1.5",62)       # near silence: he drops, he stops
seq('harp',T0('safe'),.09,"D4 F#4 A4 D5 F#5 A5 D6",66);seq('str',T0('safe'),1,"D4+F#4+A4:1.75",62);seq('horn',T0('safe')+.3,1,"A3+D4:1.4",66)
b=.262;t=AT(42.42)      # triumph in D major, climbing key by key with the skyline
seq('brass',t,b,"D5:1.5 A4:.5 D5 F#5 A5:3 F#5 G5:1.5 F#5:.5 E5 D5 B4:2 E5 F#5 G5:2 A5 B5:2 D6:3",86,.92);seq('str',t,b*4,"D4+F#4+A4 D4+F#4+A4 G4+B4+D5 E4+G4+B4 A4+C#5+E5",82);seq('horn',t,b*4,"D3+A3 F#3+D4 G3+D4 E3+B3 A3+E4",80);seq('tuba',t,b*2,"D2 A1 D2 F#2 G2 D2 E2 B1 A1 A2",92,.7)
seq('harp',t,b/2,"D4 F#4 A4 D5 F#5 D5 A4 F#4 "*2+"G4 B4 D5 G5 B5 G5 D5 B4 E4 G4 B4 E5 G5 E5 B4 G4 A4 C#5 E5 A5 C#6 E6 A6",52)
kb=(AT(42.42+20*b)-t)/20
for k in range(20):nt('drum',t+k*kb,38 if k%2 else 35,.1,56+k*1.6)
nt('drum',t,49,2,96);nt('drum',t+16*kb,57,1.6,86);seq('brass',AT(47.68),1,"D5+F#5+A5:.28",96);nt('drum',AT(47.68),49,.6,90)
seq('bsn',AT(48.28),.21,"D3 F3 G#3 A3:1.6",82);seq('pizz',AT(48.28),.21,"D4 - G#4 A4",66,.5);seq('tuba',AT(48.95),.3,"D2",78)
seq('tuba',T1('salt')+.14,.17,"A1 - D2",96,.6);nt('drum',T1('salt')+.14,38,.1,84);nt('drum',T1('salt')+.31,38,.1,70);nt('drum',T1('salt')+.48,49,.7,72)
b=.15;t=T1('salt')+.62;seq('pizz',t,b,"D4+D5 F4+F5 A4+A5 G#4+G#5 A4+A5 - - D4+F#4+D5",92,.6);seq('bsn',t,b,"D3 F3 A3 G#3 A3 - - D3",78,.7);seq('glock',t+7*b,b,"D6+A6:2",74)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
mus=mus*gate(T0('cut')-.03,CHOP-.01,.0)*gate(CLANG+.55,T0('drops'),.35)
# ---------------- mix
v,sr=sf.read(S/'voice.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n]
wet=np.stack([v,v],1)          # the recording, dry: no echo, nothing added to it
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same'));k=np.clip(e/.05,0,1);k=np.maximum(k,np.r_[k[4800:],np.zeros(4800)]);k=np.convolve(k,np.hanning(7200)/np.hanning(7200).sum(),'same')[:,None]
def tail():
    r=filt(np.exp(-tt(.45)*14)*noise(.45),250,3500);return r/np.sqrt((r**2).sum())
room=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],tail())[:len(x)] for c in(0,1)],1)
fxs=room(fx,.16)[:n];am=amb[:n]*np.interp(np.arange(n)/SR,[0]+[(q) for q in(FZ,FZ+.1,CLANG,CLANG+.1,AT(43.6),AT(44.2),AT(48.),AT(48.5))]+[DUR],[1,1,.08,.08,1,1,.15,.15,1,1])[:,None]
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

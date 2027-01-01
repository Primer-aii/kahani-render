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


def squeak(t,v=1.):add(creak(.42,105),t,.16*v);add(metal(240,.5,.6,7),t+.30,.05*v);add(thud(85,.25,.7),t+.33,.22*v)
def splat(t,v=1.):add(norm(filt(noise(.4),150,1500)*np.exp(-tt(.4)*12)),t,.30*v);add(thud(60,.35,.8),t,.30*v)
# the pit: men heaving, wood and iron
for q in range(4):squeak(.20+q*.62,.55-.08*q)
squeak(T0('hand')+.02,.7);swish(T1('hand')+.10,.14)
add(boing(240,.35),T1('inside')+.10,.10);add(knock(1250,.10),T0('told')-.18,.16)
add(knock(300,.12),T0('year')+.05,.14);swish(T0('year')-.12,.14)
for q in range(9):add(bub(210+60*(q%4),.14),T0('flat')+.1+q*.29,.07,.4*(-1)**q)
t=tt(2.0);add(env(norm(np.sin(2*np.pi*np.cumsum(205+22*np.sin(2*np.pi*1.7*t))/SR)+.4*np.sin(2*np.pi*np.cumsum(412+40*np.sin(2*np.pi*1.7*t))/SR)),.4,.6),T0('flat')+.5,.012)
# one in seventeen: a single low bell
for k_,g_ in((GONE-.02,.20),(T1('cholera')+.18,.13)):add(metal(147,2.6,.35,1.3),k_,g_)
add(env(norm(filt(noise(.3),300,2200)*np.exp(-tt(.3)*12)),.004,.1),GONE,.15)
swish(T0('need')-.25,.16);add(creak(.3,130),SL,.12)
for q in range(8):add(bub(520-25*q,.08),SL+.25+q*.085,.06)
add(creak(.4,90),DG,.10);add(env(sweep(.6,260,900,.7),.05,.15),BK,.18)
splat(BK+.50,.9);add(env(norm(filt(noise(.8),350,2600)*np.exp(-tt(.8)*3)),.05,.3),BK+.50,.12)
for q in range(4):add(thud(120-8*q,.25,.9),TOPP+.10*q,.34);add(metal(330+40*q,.35,.6,11),TOPP+.10*q,.07)
for q in range(5):add(thud(80+5*q,.28,1.),ROAD+.09*q,.36,-.3+.15*q)
add(boing(190,.4),T1('hole')+.08,.10)
add(creak(.35,150),UPS,.16);add(ding(1568,.8),UPS+.36,.13);add(knock(700,.1),UPS+.38,.15)
# six thousand screws
t0_=T0('screws')+.28
for q in range(13):add(knock(360+25*(q%5),.08),t0_+q*.055,.10,-.6+.1*q);add(metal(500,.2,.5,16),t0_+q*.055,.03)
for i,t_ in enumerate(TEN):add(ding(1047*2**([0,2,4,5,7,9,11,12,14,16][i]/12),.35),t_,.075,-.5+.11*i)
# too fast
add(creak(1.2,62),CR0,.22);add(crack(),CR1,.40);add(thud(52,.6,1.),CR1,.42)
for q in range(8):add(knock(260+150*hsh(q) if 'hsh' in globals() else 300+20*q,.10),CR1+.10+q*.045,.16,R.uniform(-.5,.5))
add(sweep(.42,400,3600)[::-1]*.9,REW-.01,.22)
# the whistle, and every man at once
t=tt(.42);add(env(np.sin(2*np.pi*np.cumsum(2350+130*np.sign(np.sin(2*np.pi*26*t)))/SR)+.15*filt(noise(.42),2000,5000)[:len(t)],.02,.08),TQ[0]-.17,.10)
for i,c in enumerate(TQ):squeak(c,[1.25,1.1,.50,.42][i]);add(thud(44,.5,.6),c+.33,[.30,.30,.14,.12][i])
add(ding(2093,.9),TQ[1]+.50,.09)
for i,c in enumerate(DAYS):squeak(c,.9);add(ding(784*2**([0,2,4,7,9][i]/12),.5),c+.30,.07)
add(thud(90,.3,.9),TAG+.02,.30);add(ding(1568,1.),TAG+.10,.12)
add(ding(2637,1.2),T1('glass')-1.62,.11)
add(ding(1976,.5),W('glass',5)-.06,.10);add(ding(1976,.5),W('glass',5)+.08,.07)
for q in range(6):add(knock(300+30*(q%2),.07),W('glass',4)+.1+q*.21,.07)
for q in range(14):add(thud(70+6*(q%5),.25,.9),CITY+.05+q*.125,.20,-.8+.12*q);add(bub(300+40*q,.09),CITY+.02+q*.125,.06,-.8+.12*q)
add(ding(1318,.4),OPEN_+.02,.09);add(ding(1568,.5),OPEN_+.12,.09);add(creak(.25,160),OPEN_,.08)
for q in range(3):add(knock(420,.06),OPEN_+.30+q*.17,.08)
t=tt(MUDT-FALL+.06);add(env(np.sin(2*np.pi*np.cumsum(1250-900*t/t[-1])/SR),.02,.03),FALL-.02,.07)
splat(MUDT,1.5);add(boing(85,.5),MUDT+.02,.12)
add(boing(160,.35),T1('who')+.10,.09)
t=tt(.34);add(env(np.sin(2*np.pi*np.cumsum(900-500*t/t[-1])/SR),.05,.03),HATT-.36,.045);add(thud(130,.25,.9),HATT,.34);add(boing(130,.4),HATT+.03,.12)
# ---------------- score
fs=fluidsynth.Synth(samplerate=float(SR),gain=.55);sid=fs.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
fs.set_reverb(.62,.35,.8,.42)
INS=dict(pizz=(0,45),bass=(1,32),bsn=(2,70),clar=(3,71),str=(4,48),trem=(5,44),horn=(6,60),brass=(7,61),cel=(8,8),harp=(10,46),tuba=(11,58),glock=(12,9),timp=(13,47),honk=(14,3),banjo=(15,105))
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
b=.155    # Lake Street strut: banjo, tin-pan piano and tuba in G
def strut(t,n,v=62,tr=0):
    R_=["G3 D4 B3 D4","G3 D4 B3 D4","C3 E4 G3 E4","D3 F#4 A3 F#4"]
    for q in range(n):seq('banjo',t+q*4*b,b,R_[q%4],v,.6,tr);seq('tuba',t+q*4*b,b*2,["G2 D2","B1 D2","C2 G1","D2 A1"][q%4],v+12,.5,tr)
strut(.02,5);seq('honk',.02+2*b,b,"B4 D5 G5:2 E5 D5 B4:2 C5 E5 D5 C5 B4 A4 G4:2",60,.7)
seq('honk',T0('told')-.02,.11,"Bb4+E5 - Bb4+E5",64,.5);seq('bsn',T0('sd1'),.19,"G3 E3 C#3:1.5",58,.6)
b=.165;t=T0('year')-.05;strut(t,3,56);seq('honk',t+b,b,"D5 G5 F#5 E5 D5:2 B4 D5 C5 A4:3",54,.75)
t=T0('flat')+.10;seq('bsn',t,.24,"E3 D#3 E3 C3 B2:2 C3 B2 A2 G#2:2",58,.7);seq('pizz',t,.48,"E3+G3 - E3+G3 - A2+E3",50,.4)
t=T0('cholera')-.05;seq('str',t,1,"E3+B3+G4:1.15 C3+A3+E4:1.2 B2+F#3+D#4:1.3",50);seq('clar',GONE,.42,"B4:1 A4:1 G4:1 F#4:2",44,.95)
b=.17;t=T0('need')-.05;seq('pizz',t,b,"G3 D4+B4 D3 D4+B4 G3 D4+B4 - D3 E3 B3+G4 B2 B3+G4 C3 E4 C#3 E4",56,.45);seq('honk',t+b,b,"B4 D5 G5 B5 A5 G5:2 - E5 D5 C5 Bb4",50,.7)
seq('brass',BK+.48,1,"C4+E4+Bb4:.22",66)
b=.16;t=T0('dont')-.02;seq('honk',t,b,"G4 B4 D5 G5:2 F#5 G5:2",54,.7);seq('tuba',t,b*2,"G2 D2 G2 D2",66,.5)
t=T0('plan')-.04;strut(t,4,58);seq('honk',t+b,b,"D5 E5 F#5 G5 B5 A5 G5:2 E5 G5 C6 B5 A5:2 F#5 D5",54,.7)
seq('bsn',T0('hole')-.02,.2,"Eb3 D3 C#3 C3 B2:2",62,.7)
seq('honk',T0('lift'),.14,"D4 G4 B4 D5",50,.6);seq('brass',UPS+.36,1,"G4+B4+D5:.35",70)
b=.15;t=T0('screws')-.10;nq=int((T1('screws')-t)/b)
for q in range(nq):nt('tuba',t+q*b,31+[0,7,0,7,5,12,7,2][q%8]+q//8,b*.5,70);nt('banjo',t+q*b,[67,71,74,79,74,71][q%6]+q//8,b*.6,50+q);(q%2==0) and nt('drum',t+q*b,38,.04,34)
nq=int((CR1-CR0)/.08)
for q in range(nq):nt('str',CR0+q*.08,58+q,.07,50+q*2)
seq('brass',CR1,1,"C4+F#4+B4:.5",82);nt('drum',CR1,49,1.,74);nt('timp',CR1,38,.9,86)
seq('trem',T0('signal')-.10,1,"D4+A4:1.0",44)
t=TQ[0]+.28;seq('tuba',t,.24,"G1:1.5 - G1",74,.7)
b=.24;t=T0('rise')-.05;seq('cel',t,b/1.5,"G5 D5 A5 D5 B5 D5 C6 D5 D6 B5 G5 D5 E5 G5",46,.8);seq('str',t,1,"G3+D4:1.2 A3+E4:1.2",48)
for c_ in(TQ[2],TQ[3]):seq('tuba',c_+.28,.2,"G1 D2",74,.6);seq('honk',c_+.30,.1,"D4+G4 B4+D5",58,.6)
for i,c_ in enumerate(DAYS):seq('honk',c_+.05,.115,["G4 B4 D5 G5","A4 C5 E5 A5","B4 D5 F#5 B5","C5 E5 G5 C6","D5 F#5 A5 D6"][i],60,.7);nt('tuba',c_,[31,33,35,36,38][i],.35,80)
seq('brass',TAG,1,"G4+B4+D5+G5:.6",76);nt('drum',TAG,49,1.,56)
b=.155;t=T0('glass')-.04;strut(t,4,58);seq('honk',t+b,b,"B4 D5 G5 B5:2 A5 G5:2 E5 G5 A5 G5 E5 D5 B4:2",54,.7)
b=.15;t=T0('city')-.06;strut(t,4,64);seq('honk',t,b,"G5+B5 - D5 G5+B5 A5 G5 B5+D6:2 C6+E6 - G5 C6 B5 A5 F#5+A5:2",64,.8);seq('str',t,b*4,"G4+B4+D5 G4+B4+D5 C4+E4+G4 D4+F#4+A4",54);seq('horn',t,b*8,"G3+D4 C4+G4",56)
b=.165;t=T0('dale')-.04;seq('pizz',t,b,"G3 B4+D5 D3 B4+D5 G3 B4 - -",56,.45);seq('clar',t,b,"D5 B4 D5 G5 B5:2",54,.7)
seq('bsn',T1('who')+.10,.15,"E3 D3",58,.6)
t=HATT+.16;b=.125;seq('honk',t,b,"G4+G5 D4+D5 E4+E5 D4+D5 - F#4+F#5",72,.6);seq('tuba',t,b,"G2 D2 E2 D2 - D2",82,.6)
u_=min(t+6.3*b,n/SR-.42);seq('honk',u_,1,"D4+G4+B4+G5:.26",84);seq('brass',u_,1,"D4+G4+B4:.24",78);seq('tuba',u_,1,"G1+G2:.26",92);nt('drum',u_,49,.4,64)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
mus=mus*gate(T0('signal')+.1,TQ[0]+.20,.15)*gate(FALL-.05,T0('who')-.05,.10)*gate(T0('you')-.35,T1('you')+.08,.05)*gate(GONE-.15,GONE+.5,.5)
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

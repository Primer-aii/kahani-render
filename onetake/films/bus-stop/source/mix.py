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

def hammer(t,v):add(metal(420,.5,.8,8),t,.16*v);add(thud(95,.25,.9),t,.42*v)
def puff(t):add(env(norm(filt(noise(.28),300,2400)*np.exp(-tt(.28)*13)),.004,.1),t,.26);add(bub(700,.12),t+.01,.14)
def lockc(t,v=1):add(knock(1500,.06),t,.22*v);add(metal(900,.3,.7,12),t+.02,.08*v)
def snowstep(t,v=1):add(env(norm(filt(noise(.12),500,3200)*np.exp(-tt(.12)*20)),.015,.05),t,.10*v)
swish(PLANT-.12,.20);hammer(PLANT,1.);swish(PLANT+.50,.16);hammer(PLANT+.62,.8);add(metal(260,.9,.4,4),PLANT+.64,.05)
# a few neighbours laughing: pitched ha-ha pulses, only in the gap round the word
for q in range(9):
    f=R.choice([190,230,290,340]);st=T1('laugh')-.55+R.uniform(0,.12)
    for h in range(5):
        t=tt(.10);ph=np.cumsum(f*(1.25-.05*h-t*1.2))/SR;x=((ph%1)*2-1);add(env(filt(x,600,1800,1),.012,.05),st+h*.125,.035,R.uniform(-.7,.7))
add(boing(230,.35),T1('sd1')+.05,.10);add(ding(2093,.8),T1('did')+.18,.10)
for v_ in(VAN0,VAN1,VAN2):puff(v_)
a=T0('walk')-.1
while a<T1('walk'):add(knock(260,.07),a,.07,-.1);a+=.48
for q in range(7):add(ding(1318*2**([0,4,7,11,14,16,19][q]/12),1.),T0('ago')-.12+q*.09,.035,.2*(-1)**q)
for c_,dr in((CAR0,1),(CAR1,-1),(CAR2,1)):      # a two-tone siren toy, soft
    L_=1.2;t=tt(L_);f=np.where((t%.62)<.31,440,587)*(1+.03*np.cos(np.pi*t/L_));x=np.sin(2*np.pi*np.cumsum(f)/SR);x=np.tanh(1.6*x)*np.sin(np.pi*t/L_)**1.3;p=dr*np.linspace(-.8,.8,len(t));add(np.stack([x*np.sqrt(.5*(1-p)),x*np.sqrt(.5*(1+p))],1),c_+.05,.036)
    add(env(sweep(1.,140,420),.4,.5),c_+.05,.05)
for i in range(7):lockc(LOCK0+.12*i,.9-.06*i)
add(thud(70,.4,1.),LOCK0+.88,.28)
t=tt(.7);add(env(np.sin(2*np.pi*np.cumsum(330+14*np.sin(2*np.pi*8*t))/SR),.2,.3),T0('scare')+.3,.03)
add(env(sweep(1.6,300,520,.8),.6,.7),DUSK+.1,.06)
add(thud(60,.5,.9),SHOCK-.06,.40);add(creak(.35,120),SHOCK-.45,.12)
for k_ in range(9):snowstep(PK-.35+k_*.185,.8)
for k_ in range(6):add(knock(300,.08),STN-.1+k_*.18,.12)
add(env(filt(np.sin(2*np.pi*370*tt(.7))+np.sin(2*np.pi*466*tt(.7))+np.sin(2*np.pi*311*tt(.7)),200,2500),.05,.3),T1('station')+.06,.045)
add(boing(120,.5),T1('nothing')+.04,.08)
add(creak(.45,105),OUT-.02,.13);add(ding(1568,.7),OUT+.25,.04)
for k_ in range(5):snowstep(OUT+.55+k_*.39,1.)
add(ding(1760,1.2),T1('there')+.12,.10);add(ding(2637,1.2),T1('there')+.24,.05)
add(ding(1318,1.4),T1('calm')+.05,.06)
for q in range(10):add(knock(R.uniform(380,760),.09),NEW0+.10+q*(NEW1-NEW0-.1)/10,.13,R.uniform(-.6,.6))
add(ding(1175,1.6),T1('old')+.06,.10);swish(BLD+.08,.22);add(knock(300,.2),T1('building')+.03,.20)
add(ding(1568,1.4),T1('sign')+.05,.13);add(ding(2349,1.4),T1('sign')+.15,.07)
for q in range(9):add(bub(620+45*q),PATH+.12+q*.10,.07)
add(ding(1760,1.2),T1('wait')+.05,.12)
for q in range(8):add(ding(2093*2**([0,-1,-3,-5,-7,-8,-10,-12][7-q]/12),.8),DAWN0+.5+q*.22,.028,.3*(-1)**q)
add(knock(900,.10),T1('coffee')+.10,.20);add(knock(1180,.10),T1('coffee')+.17,.12)
for q in range(9):add(bub(480+60*q),T0('europe')+.55+q*.13,.10,.6*(-1)**q)
for q in range(6):add(env(np.sin(2*np.pi*(4100+250*(q%2))*tt(.035))*np.exp(-tt(.035)*30),.004,.01),HOME2+.10+q*.075,.035)      # one cricket
add(boing(170,.45),T1('when')+.10,.12)
q_=T1('work');add(knock(640,.12),q_+.16,.22);add(boing(105,.7),q_+.42,.14)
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
b=.21     # a small town tune in G, pizzicato and clarinet
seq('pizz',0,b,"G3 D4+B4 D3 D4+B4 G3 D4+B4 D3 D4+B4 C3 E4+C5 D3 D4+A4 G3 D4+B4 D3",62,.45);seq('clar',b,b,"D5 B4 G4 B4 D5:1.5 E5:.5 D5:2 C5 E5 D5 F#4 G4:2",62,.75)
nt('drum',PLANT,36,.2,70);nt('drum',PLANT+.62,36,.2,64)
b=.17;t=T0('laugh')-.05;seq('bsn',t,b,"G3 E3 G3 E3 D3",66,.5)
b=.21;t=T0('forgot')-.05;seq('tuba',t,b*2,"G2 D2 G2 D2",80,.5);seq('bsn',t,b,"B3 B3 A3 B3 G3 D3 E3 D3",62,.6)
seq('pizz',T1('sd1')+.05,.13,"D4 - A3",62,.5)
seq('clar',T0('did')-.02,.15,"F#4 A4 D5:3",56,.8);seq('glock',T1('did')+.16,.1,"D6 G6:3",50)
b=.24;t=T0('works')-.05;seq('acc',t,b,"G4:1.5 A4:.5 B4 D5 C5 B4 A4:2",58,.8);seq('pizz',t,b,"G3 D4+B4 D3 D4+B4 G3 D4+B4 D3 F#3",60,.45)
seq('pizz',T0('vanish')-.05,.24,"E3 - B2 - E3 - B2 -",60,.4);[seq('flute',v_+.03,.07,w_,46,.6) for v_,w_ in((VAN0,"E5 B4"),(VAN1,"D#5 A4"),(VAN2,"C#5 G4"))]
b=.30;t=T0('dem')-.05     # Walter's theme: a slow little waltz
WAL="B4:2 D5:1 G5:2 F#5:1 E5:2 D5:1 B4:3 "
seq('clar',t,.27,"B4:2 D5:1 G5:2 F#5:1 E5:2 D5:1 B4:2",60,.9);seq('harp',t,.27,"G3 B3 D4 E3 G3 B3 C3 E3 G3 D3 F#3",48)
t=T0('ago')-.1;seq('str',t,1,"C4+E4+G4+B4:1.0 D4+F#4+A4:.9",54);seq('cel',t,.16,"E5 G5 B5 D6 B5 G5 F#5 A5 D6 A5 F#5",50)
b=.145;t=CAR0            # round and round
nq=int((LOCK0-.35-t)/b)
for q in range(nq):nt('pizz',t+q*b,[43,50,55,50,46,50,55,50][q%8]+(q//8)%3,b*.5,64);(q%2==0) and nt('drum',t+q*b,42,.04,26)
seq('bsn',t,b*2,"G3 Bb3 A3 G3 F#3 A3 G3 D3",60,.6)
b=.18;t=LOCK0-.03;seq('brass',t,b,"D4+G4+B4 D4+G4+B4:.5 D4+G4+B4:.5 G4+B4+D5:1.6",70,.6);seq('tuba',t,b,"G2 - D2 - G2",80,.5);seq('drum' if 0 else 'timp',t,b,"G2 D2 G2",60)
seq('trem',T0('scare')-.05,1,"E4+G4+Bb4:1.6",40);seq('bsn',W('scare',3),.2,"E3 Eb3 D3:2",56,.8)
t=T0('night')-.15;seq('str',t,1,"E3+B3+G4:1.35",56);seq('cel',t,.2,"B5 G5 E5 F#5 G5 E5",44)
seq('trem',SHOCK-.02,1,"D#4+A4+C5:.75",64);nt('timp',SHOCK,39,.8,84)
b=.115;t=PK-.40          # he runs
nq=int((NOTH-.05-t)/b)
for q in range(nq):nt('str',t+q*b,[52,55,59,55,51,54,59,54][q%8]+(q//16)*1,b*.55,60);(q%4==0) and nt('timp',t+q*b,40 if (q//4)%2==0 else 47,.1,62)
seq('horn',t,b*2,"E4:2 G4 B4:2 A4 G4 F#4:2 E4 D#4:2 F#4",60,.8)
seq('tuba',T1('nothing')-.30,.22,"Eb2 D2:1.4",70,.8)
b=.30;t=OUT;seq('pizz',t,.21,"G3 D4 B3 D4 G3 D4 B3 D4",54,.45);seq('clar',t+.1,.21,"G4 A4 B4:2 D5 B4 G4:2",54,.8)
t=T0('there')-.02;seq('str',t,1,"C4+E4+G4:.9 G3+D4+B4:1.8 E4+G4+C5:1.2",50);seq('flute' if 0 else 'clar',T0('sitting'),.29,"B4:2 D5:1 G5:3 E5:2 D5:4",52,.9);seq('harp',T0('sitting'),.145,"G3 B3 D4 G4 B4 D5 G5 D5 B4 G4 D4 B3",44)
b=.20;t=T0('why')-.1     # the wall of memories: celesta
seq('cel',t,b,"G5 D6 B5 D6 E5 B5 G5 B5 C5 G5 E5 G5 D5 A5 F#5 A5 E5 B5 G5 B5 C5 G5 E5 G5",50,.8);seq('bass',t,b*4,"G2 E2 C2 D2 E2 C2",62,.7)
for q in range(6):nt('pizz',NEW0+.2+q*.2,71-3*q,.12,56)
t=T0('building')-.75;seq('bsn',t+.02,.2,"E3 D3 C3 B2:1.4",52,.7)
t=T0('sign')-.02;seq('str',t,1,"C4+E4+G4:.85 D4+F#4+A4:1.2 G3+D4+G4+B4:1.3",58);seq('horn',W('sign',5)-.1,1,"D4+A4:.9 G3+D4:1.3",56);seq('harp',T0('wait'),.105,"G3 B3 D4 G4 B4 D5 G5 B5 D6 B5 G5 D5",50)
t=T0('fades')-.1;seq('clar',t,.27,"B4:2 D5:1 G5:2 F#5:1 E5:2 D5:1 B4:3",58,.92);seq('harp',t,.27,"G3 B3 D4 E3 G3 B3 C3 E3 G3 D3 F#3 A3",48);seq('str',t+.5,1,"G3+B3+D4:1.0 E3+G3+B3:.8 C4+E4+G4:1.0",42)
t=T0('late')-.02;seq('pizz',t,.24,"G3 D4+B4 D3 D4+B4 C3 E4+G4 D3 F#4+A4 G3:2",50,.5);seq('cel',T1('coffee')+.08,.1,"D6 G6:2",48)
b=.165;t=T0('europe')-.05;seq('acc',t,b,"D5 G5 B5:2 A5 G5 E5 G5 D5:2 G5 A5 B5:3",64,.8);seq('tuba',t,b*2,"G2 D2 G2 D2 C2 G2 D2",78,.5);seq('str',t,b*4,"G4+B4+D5 G4+B4+D5 E4+G4+C5 F#4+A4+D5",54)
seq('bsn',T0('dale')-.02,.23,"G3 - E3 - C#3:1.5",56,.5);seq('pizz',T1('dale')+.1,.2,"D3 - D3",50,.4)
seq('pizz',T0('when')+.05,.24,"G3 D4 B3 D4",44,.4)
t=T1('work')+.44;b=.125;seq('pizz',t,b,"G4+G5 D4+D5 E4+E5 D4+D5 - F#4+F#5",80,.6);seq('tuba',t,b,"G2 D2 E2 D2 - D2",82,.6);seq('brass',t+6.4*b,1,"D4+G4+B4+D5:.26",86);seq('tuba',t+6.4*b,1,"G1+G2:.28",92);nt('drum',t+6.4*b,49,.7,72);seq('glock',t+6.4*b,1,"G6+D6:.6",56)
EV.sort(key=lambda e:(e[0],e[1]));mus=[];cur=0
for tm,on,c,p,v in EV:
    k=int(max(0,(tm))*SR)
    if k>cur:mus.append(fs.get_samples(k-cur).reshape(-1,2));cur=k
    fs.noteon(c,p,v) if on else fs.noteoff(c,p)
mus.append(fs.get_samples(n+SR-cur).reshape(-1,2));mus=np.concatenate(mus)[:n].astype('f')/32768;mus=mus/abs(mus).max()
gate=lambda a,b_,k:np.interp(np.arange(n)/SR,[(a)-.04,(a),(b_),(b_)+.02],[1,k,k,1])[:,None]
mus=mus*gate(T0('again')-.1,T1('again')+.05,.6)*gate(T0('did')-.12,T1('did')+.03,.25)*gate(T0('nothing')-.02,T1('nothing')+.02,.2)*gate(T0('work')-.55,T1('work')+.10,.05)*gate(T0('calm')-.1,T1('calm')+.05,.35)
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

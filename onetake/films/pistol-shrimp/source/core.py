"""Shared episode core: voice timing, lip sync, captions, the one camera.

Everything runs in real film seconds. Key every action to the voice: T0(id), T1(id), W(id,i).
AT(x) converts a second that was typed against an older recording (sound/choreo.json) to this one, word for word,
so an episode can take a new voiceover: cues move, but every movement keeps its own natural speed."""
from engine import *
import json,wave
from math import radians
from scipy.interpolate import PchipInterpolator
SND=HERE.parent/'sound';REAL=json.load(open(SND/'timing.json'))
TM=REAL;OLD=json.load(open(SND/'choreo.json')) if (SND/'choreo.json').exists() else REAL
LN={l['id']:l for l in TM['lines']};DUR=TM['duration'];FPS=60;N=round(REAL['duration']*FPS)
WORDS=[(w,a,z,l['who'],l['id']) for l in TM['lines'] for w,a,z in l['words']]
REALW=[z-a for l in REAL['lines'] for w,a,z in l['words']]
def _map():
    if OLD is REAL:return [0.,DUR],[0.,DUR]
    c,r=[0.],[0.]
    for a,b in zip(OLD['lines'],REAL['lines']):
        assert a['id']==b['id'] and len(a['words'])==len(b['words']),('script differs',a['id'],b['id'])
        P=[(x[1],y[1]) for x,y in zip(a['words'],b['words'])]+[(a['t1'],b['t1'])]
        for x,y in P:
            if x-c[-1]>.10 and y-r[-1]>.07:c.append(x);r.append(y)
    c.append(OLD['duration']);r.append(max(REAL['duration'],r[-1]+.3));return c,r
_C,_R=_map()
def AT(t):return float(np.interp(t,_C,_R)) if t<_C[-1] else _R[-1]+t-_C[-1]
def W(id,i):return LN[id]['words'][i][1]
def T0(id):return LN[id]['t0']
def T1(id):return LN[id]['t1']
with wave.open(str(SND/'voice.wav')) as f:
    _v=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')/32768;_sr=f.getframerate()
    if f.getnchannels()==2:_v=_v.reshape(-1,2).mean(1)
_env=np.array([np.sqrt((_v[max(0,int((i/60-.02)*_sr)):int((i/60+.025)*_sr)+1]**2).mean()+1e-12) if int((i/60-.02)*_sr)<len(_v) else 0. for i in range(N+8)]);_top=np.percentile(_env[_env>.01],92)
def amp(t):return lim(_env[max(0,min(N,int(t*60)))]/_top)
VIS=dict(a='A',e='E',i='E',o='O',u='O',m='M',b='M',p='M',f='E',v='E',w='O',y='E')
def lips(t,who,rest,loud=1.):
    """mouth for a character while its own quoted words are spoken"""
    for w,a,z,s,id in WORDS:
        if s==who and a-.03<=t<=z+.03:
            c=[VIS.get(x) for x in w.lower() if x.isalpha()];c=[x for x in c if x] or ['E'];v=c[max(0,min(len(c)-1,int((t-a)/(z-a)*len(c))))]
            k=amp(t+.02)
            if v!='M' and k<.12:v='M'
            if v=='A' and loud>1.2:v='yell'
            return dict(mouth=v,mh=(.62+.55*k)*loud**.5,mw=(.86+.18*k)*loud**.4)
    return dict(mouth=rest)
def blink(t,i=0):
    u=(t+.9+i*1.37)%2.9;return 1. if u<.07 else (.6 if u<.11 else 0.)
def key(t,ks):
    """piecewise smooth numbers or vectors [(t,v)...]"""
    if t<=ks[0][0]:return np.asarray(ks[0][1],'d')
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:return mix(x,y,smooth((t-a)/(b-a)))
    return np.asarray(ks[-1][1],'d')
def merge(f,**k):f=dict(f);f.update(k);return f
def caption(t):
    for i,(w,a,z,who,id) in enumerate(WORDS):
        nx=WORDS[i+1][1] if i+1<len(WORDS) else 1e9
        if REALW[i]<.03:continue
        if a-.037<=t<min(z+.16,nx-.037):return w.strip('“”'),.94+.17*exp(-((t-a-.045)/.06)**2)
    return '',0.
def orb(p,d,yaw,rise):
    a=radians(yaw);return V(p[0]+d*sin(a),p[1]+rise,p[2]+d*cos(a))
class Camera:
    """One continuous tracking shot. keys: (t, eye, at, fov, bank degrees).
    speed 1 = calm; 2.2 = house style: moves land sooner, then the camera keeps orbiting and pushing, never parks.
    lock: [(t0,t1)] spans that must track an object exactly.   calm: [(t0,t1,k)] spans with less swing (macro shots)."""
    def __init__(s,keys,speed=2.2,lock=(),calm=()):
        s.t=np.array([k[0] for k in keys],'d');g=np.diff(s.t);assert (g>.04).all(),[(a,b) for a,b in zip(s.t,s.t[1:]) if b-a<=.04]
        s.I=PchipInterpolator(s.t,np.array([[*k[1],*k[2],k[3],k[4]] for k in keys]),axis=0);s.k=speed;s.lock=lock;s.calm=calm
        P=np.array([k[1] for k in keys],'d');far=np.linalg.norm(np.diff(P,axis=0),axis=1);s.T=np.where(far>2.2,np.clip(.34+.05*far,.40,.95)*2.2/speed,99.)
        r=max(2.4,4.6/speed**.75);s.o=np.arange(-12,13);s.g=np.exp(-.5*(s.o/r)**2);s.g/=s.g.sum()
    def warp(s,t):
        t=np.clip(t,s.t[0],s.t[-1]);i=np.clip(np.searchsorted(s.t,t,'right')-1,0,len(s.t)-2);a,b=s.t[i],s.t[i+1];u=(t-a)/(b-a);w=np.minimum(s.T[i],b-a);late=np.clip((t-(b-w))/w,0,1);u0=u;u=np.where(b-a>w*1.15,late,u)
        free=np.ones_like(u)
        for x,y in s.lock:free=np.where((t>=x)&(t<=y),0.,free)
        p=1+.62*(s.k-1);q=1+1.05*(s.k-1);f=u**p/(u**p+(1-u)**q*1.0+1e-12)          # early, quick, soft landing
        f=.80*f+.20*u;return a+(b-a)*np.where(free>0,f,u0)
    def swing(s,t):
        k=1.
        for x,y,c in s.calm:k*=1-(1-c)*ramp(t,x-.25,x+.1)*(1-ramp(t,y-.1,y+.25))
        for x,y in s.lock:k*=1-ramp(t,x-.3,x)*(1-ramp(t,y,y+.3))
        return k*(s.k-1)
    def at(s,t):
        q=(s.I(s.warp(t+s.o/60))*s.g[:,None]).sum(0);eye,at=q[:3].copy(),q[3:6];k=s.swing(t);bank=q[7]
        if k>0:
            v=eye-at;d=np.linalg.norm(v);r=min(1.,3.4/d);ya=radians(16.5)*k*r*sin(2*pi*.40*t+.6);h=.060*k*d*r*sin(2*pi*.31*t+1.9);z=1-.105*k*sin(2*pi*.47*t+.2)*r
            c,n=cos(ya),sin(ya);v=V(c*v[0]+n*v[2],v[1]+h,-n*v[0]+c*v[2])*z;v=v*max(1.,min(d,2.45)/np.linalg.norm(v));eye=at+v;bank=bank*(1+.35*k)+1.5*k*sin(2*pi*.40*t+2.2)
        return eye,at,float(q[6]),float(bank)
def camera_stats(cam):
    P=[cam((i+.5)/60) for i in range(N)];E=np.array([p[0] for p in P]);A=np.array([p[1] for p in P]);d=A-E;D=np.linalg.norm(d,axis=1);d/=D[:,None]
    v=np.linalg.norm(np.diff(E,axis=0),axis=1)*60/D[1:];w=np.degrees(np.arccos(np.clip((d[1:]*d[:-1]).sum(1),-1,1)))*60
    return dict(median_travel=round(float(np.median(v)),3),mean_travel=round(float(v.mean()),3),median_pan=round(float(np.median(w)),1),still_percent=round(100*float(((v<.15)&(w<6)).mean()),1),peak_pan_per_frame=round(float(w.max()/60),1))
def clear_crowd(cam,crowd,low=4.2):
    """drop crowd members who would ever stand in the lens; crowd rows start (id,x,z)"""
    bad=set()
    for i in range(0,N,3):
        eye,at=cam(i/60)[:2]
        if eye[1]>low:continue
        a=eye[[0,2]];v=at[[0,2]]-a;L=np.linalg.norm(v)
        for j,c in enumerate(crowd):
            p=V(c[1],c[2]);u=max(0,min(.82,((p-a)@v)/(L*L+1e-9)));e=np.linalg.norm(a+v*u-p)
            if e<.62+.10*u*L or (eye[1]<2.9 and np.linalg.norm(p-a)<1.05):bad.add(j)
    crowd[:]=[c for j,c in enumerate(crowd) if j not in bad];return len(bad)

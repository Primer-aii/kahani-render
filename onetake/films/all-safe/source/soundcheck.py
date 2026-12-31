"""python soundcheck.py ../sound   - run in the voice environment after mix.py. Finds noise you cannot hear."""
import sys,json,numpy as np,soundfile as sf
S=sys.argv[1].rstrip('/')+'/';m,sr=sf.read(S+'mixed.wav');m=m.mean(1) if m.ndim>1 else m;v,_=sf.read(S+'voice.wav');n=min(len(m),len(v));m,v=m[:n],v[:n];bad=0
for l in json.load(open(S+'timing.json'))['lines']:
    q=slice(int(l['t0']*sr),int(l['t1']*sr));a,b=m[q],v[q];g=(a@b)/(b@b+1e-12);r=a-g*b;d=10*np.log10((g*b)@(g*b)/(r@r+1e-9));ok=d>=9;bad+=not ok;print(f"{l['id']:12s} voice over everything else {d:5.1f} dB{'' if ok else '   <-- something covers or smears the voice'}")
f=lambda x:20*np.log10(np.percentile([np.sqrt((x[i:i+2400]**2).mean()) for i in range(0,len(x)-2400,2400)],5)+1e-7)
print(f'quietest moments: voice file {f(v):.0f} dB, mix {f(m):.0f} dB');print('PASS' if not bad else f'CHECK {bad} line(s)')

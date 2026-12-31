"""Original score (sampled GM instruments through FluidSynth) and synthesised foley, cut to the film's events."""
import sys;sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from show import *
from core import _C,_R
import json
json.dump({k:float(v) for k,v in dict(CHOP=CHOP,FZ=FZ,REW0=REW0,REW1=REW1,RECUT=RECUT,SNAPS=SNAPS,KICK=KICK,TEETH=TEETH,CLANG=CLANG,SNAP2=SNAP2,FALL=FALL,CRASH=CRASH).items()},open(SND/'events.json','w'),indent=1)
json.dump(dict(choreo=list(map(float,_C)),real=list(map(float,_R))),open(SND/'clock.json','w'))
E_=np.array([camera(to_choreo(i/60))[0] for i in range(N)]);A_=np.array([camera(to_choreo(i/60))[1] for i in range(N)]);d=A_-E_;d/=np.linalg.norm(d,axis=1)[:,None]
sp=np.r_[0,np.linalg.norm(np.diff(E_,axis=0),axis=1)*60+np.degrees(np.arccos(np.clip((d[1:]*d[:-1]).sum(1),-1,1)))*3];np.save(SND/'camera_speed.npy',sp)

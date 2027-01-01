"""Original score (sampled GM instruments through FluidSynth) and synthesised foley, cut to the film's events."""
import sys;sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
from show import *
from core import _C,_R
import json
json.dump({k:float(globals()[k]) for k in 'GATE LATE RING TAG PUFF SIGN WAKE PAYS CHEER OFF POLE SCR0 SCR1 DUCK WHIP PCK S1 S2 TAP1 TAP2 LIT SIX OPN RUP SHUT SHOW ALLN RAIN CHP VANM OPN2 JOLT SHUT2 LEAN FLIP AIM S3 NOSE'.split()}|{'SH0':list(map(float,SH0)),'HIT0':list(map(float,HIT0)),'COINS':list(map(float,COINS)),'BANG':list(map(float,BANG))},open(SND/'events.json','w'),indent=1)
json.dump(dict(choreo=list(map(float,_C)),real=list(map(float,_R))),open(SND/'clock.json','w'))
E_=np.array([camera(i/60)[0] for i in range(N)]);A_=np.array([camera(i/60)[1] for i in range(N)]);d=A_-E_;d/=np.linalg.norm(d,axis=1)[:,None]
sp=np.r_[0,np.linalg.norm(np.diff(E_,axis=0),axis=1)*60+np.degrees(np.arccos(np.clip((d[1:]*d[:-1]).sum(1),-1,1)))*3];np.save(SND/'camera_speed.npy',sp)

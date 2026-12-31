"""first look: cast and set"""
import sys;from world import *;import art
from PIL import Image,ImageDraw
W,H=540,960;E=Engine(W,art.load(),H);FX=static()
def st(at,eye,macro=False):
    n=unit(V(*eye)-V(*at));side=unit(np.cross((0,1,0),n));L=V(*at)+n*1.5+V(0,.8,0)-side*.8
    return dict(sun=(-.35,.90,.45),amb=(.34,.50,.58),key=(.98,.92,.74),mist=.030,fog=(.05,.38,.48),rad=5.2 if not macro else 2.2,bank=0,lamps=[(L,V(.80,.62,.50)),(V(*at)+V(1.6,.6,-1.7),V(.25,.60,.80)),((-1.05,1.3,-1.2),(.9,.6,.25)),((1.05,1.3,-1.2),(.9,.6,.25)),((0,3,3),(.25,.35,.35)),(V(*at)-n*1.6+side*1.4+V(0,1.2,0),V(.55,.35,.45))],dof=.6,motion=0.,freeze=0.,flash=0.,ink=.0021)
def shot(f,eye,at,fov,t=1.,macro=False):
    d,T=Batch(),Batch();life(d,t);f(T);E.prev=None;return Image.frombytes('RGBA',(W,H),E.render(FX,d.freeze(),T.freeze(),(V(*eye),V(*at),fov),st(at,eye,macro),t,'',0.)).convert('RGB')
AIM=rot(-.15,0,.05)
P0=dict(scale=.62,pos=(-1.0,0,.5),yaw=.5,t=1.,face=dict(mouth='smirk',lid=.35,brow=(.2,.2)),open=.0)
C0=dict(pos=(1.35,0,.2),yaw=-.55,t=1.,band=1,face=dict(mouth='A',lid=.12,brow=(-.1,1.),gaze=(-.7,-.3)),scale=.95)
S=[shot(lambda b:(penny(b,P0),crab(b,C0)),(.2,1.6,6.2),(.25,1.0,0),50),
   shot(lambda b:penny(b,dict(P0,scale=1.,pos=(0,0,0),yaw=.15,open=.0)),(.4,1.3,3.9),(.15,.92,0),42),
   shot(lambda b:penny(b,dict(P0,scale=1.,pos=(0,0,0),yaw=.9,claw=((.30,.80,.62),rot(-pi/2+.0,0,.05)),open=1.,face=dict(mouth='flat',lid=.45,brow=(-.2,.8)))),(.9,1.3,4.2),(.45,.9,.2),42),
   shot(lambda b:crab(b,dict(C0,pos=(0,0,0),yaw=-.15,face=dict(mouth='yell',lid=.05,brow=(-.1,1.)))),(0,1.5,5.0),(0,.95,0),46),
   shot(lambda b:crab(b,dict(C0,pos=(0,0,0),yaw=.1,band=0,doorman=1,face=dict(mouth='worry',lid=.35,brow=(.6,-1.)))),(0,1.5,5.0),(0,1.0,0),46),
   shot(lambda b:bigclaw_at(b,.9),(.5,1.25,1.9),(.32,1.0,0),40,macro=True) if 'bigclaw_at' in globals() else None]
S=[s for s in S if s]
def f(b):
    with b.pose(0,1.0,0):bigclaw(b,.85,plug=.0)
S.append(shot(f,(.75,1.95,2.0),(.30,1.10,0),40,macro=True))
im=Image.new('RGB',(W*len(S),H));[im.paste(s,(i*W,0)) for i,s in enumerate(S)];im.save(sys.argv[1],quality=90)

"""TEHKHANA: the secret cellar under the pizzeria, 9 m wide, 3.4 m high, stone walls covered with the lids of pizza boxes. Stairs on the right (x 3..4.2) going up; people come down to (2.6,.6). A hole in the ceiling at (-1.2,.4) with light falling in.
People stand at y -1..1.4. Camera from y=-3.6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.55,.60,.85);SPP=44
SPOTS=[(0,0,0)]
def lid(B,x,y,z,s,tilt,c,r,side=0):
    """a lid on the wall: board, darker edge, number strokes, two words"""
    f=(lambda a,b,d,w,t,h,co,**k:B(x+a,y-d,z+b,w,t,h,co,**k)) if side==0 else (lambda a,b,d,w,t,h,co,**k:B(x-side*d,y+a,z+b,t,w,h,co,**k))
    f(0,0,0,s,.03,s,c,bevel=.008);f(0,.03,.018,s-.06,.006,s-.06,_dk(c,1.06) if False else '#f3dcb0',bevel=0)
    n=r.choice((2,3,3,4));[f((i-(n-1)/2)*s*.15,s*.50,.024,s*.085,.004,s*.26,'#4a3a66',bevel=0) for i in range(n)];[f((i-(n-1)/2)*s*.15,s*.58,.027,s*.035,.004,s*.09,'#f3dcb0',bevel=0) for i in range(n)]
    f(-s*.14,s*.24,.024,s*.24,.004,s*.055,'#e5383b',bevel=0);f(s*.17,s*.24,.024,s*.22,.004,s*.055,'#e5383b',bevel=0)
def build():
    K=Kit();B=K.box;r=random.Random(7);C_=('#d9b27a','#cfa568','#e0bd8a')
    B(0,-.8,-.10,9.6,9.,.10,'#8d86a0','paver',0);B(0,2.8,0,9.4,.2,3.4,'#7a7492','concrete',0);[B(q*4.6,-.8,0,.2,7.4,3.4,'#7a7492','concrete',0) for q in(-1,1)]
    for a,b,w,d in((1.75,-.8,5.7,7.4),(-3.35,-.8,2.7,7.4),(-1.45,2.05,1.1,1.7),(-1.45,-2.2,1.1,4.4)):B(a,b,3.4,w,d,.14,'#a07a55','wood',0)
    [B(-4+i*1.6,-.8,3.22,.16,7.,.18,'#6b4a30','wood',.02) for i in range(6) if abs(-4+i*1.6+1.2)>.5]
    s=.52
    for j in range(5):
        for i in range(16):
            x=-4.2+i*.555+r.uniform(-.03,.03);z=.10+j*.60+r.uniform(-.03,.03)
            if x>2.95 and j<5:
                if x>4.3:continue
            lid(B,x,2.68,z,s,0,C_[(i+j)%3],r)
    for side in(-1,1):
        for j in range(5):
            for i in range(9):
                y=2.2-i*.56+r.uniform(-.03,.03);z=.10+j*.60+r.uniform(-.03,.03)
                if side==1 and y>.2:continue
                lid(B,side*4.48,y,z,s,0,C_[(i+j)%3],r,side)
    # stairs up on the right, along the back
    for i in range(9):B(3.3+i*.0+.0,1.9-i*.0,0,.01,.01,.01,'#7a7492',bevel=0) if False else B(4.0-i*.0,.35+i*.24,0,1.0,.26,.22*(i+1),'#9a93ae','concrete',.015)
    K.tube([(3.48,.30,.95),(3.48,2.45,2.85)],.035,'#6b4a30',8);[K.tube([(3.48,.35+i*.72,.05+i*.62),(3.48,.35+i*.72,.98+i*.62)],.028,'#6b4a30',8) for i in range(3)]
    # piles of lids and broken boards under the hole
    for a,b in((-3.6,1.9),(-3.0,2.1),(1.9,2.1)):
        for i in range(9):B(a+r.uniform(-.03,.03),b+r.uniform(-.03,.03),.0+i*.05,.52,.52,.045,C_[i%3],bevel=.008)
    K.lamp((-1.2,.35,3.3),34,(1.,.88,.66));hanging(K,1.6,.9,2.45,3.4,'#ffb52e',15.);K.lamp((0,-2.2,2.6),13,(1.,.86,.7));return K

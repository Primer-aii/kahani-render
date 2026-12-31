"""CHAKKI: inside the old mill at night. Stone walls, wooden beams, big mill stone right at (2.35,1.6), straw bed left at (-2.3,1.7) top z .42, door in the back wall at x 0 (loose door at (0,2.9)), small window. An oil lamp hangs at (0,.6,2.5). Camera from y=-3.4 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.42,.50,.88);SPP=46
SPOTS=[(0,0,0)]
def build():
    K=Kit();B=K.box;r=random.Random(5);room(K,7.4,6.0,3.3,'#a8754a','#c9b08c','#d9c4a0',trim='#8a5a3c',split=.9,ceil='#8a5f3c')
    for i in range(58):
        x=r.uniform(-3.5,3.5);z=r.uniform(.15,3.0)
        if abs(x)<.85:continue
        B(x,2.98,z,.44,.05,.22,('#bfa57f','#cdb48e','#b3986f')[i%3],bevel=.04)
    for sg in(-1,1):[B(sg*3.68,r.uniform(-2.4,2.6),r.uniform(.15,3.),.05,.44,.22,('#bfa57f','#cdb48e')[i%2],bevel=.04) for i in range(24)]
    [B(-3.0+i*2.0,0,3.06,.22,6.,.22,'#6b4a30','wood',.03) for i in range(4)];[B(q*3.45,2.7,0,.22,.22,3.2,'#6b4a30','wood',.03) for q in(-1,1)]
    K.cyl(2.35,1.6,0,.95,.30,'#9a93a6',n=44,bevel=.04);K.cyl(2.35,1.6,.32,.90,.28,'#b8b2c2',n=44,bevel=.04);K.cyl(2.35,1.6,.60,.12,2.5,'#6b4a30',n=16);[K.tube([(2.35+math.cos(a)*.2,1.6+math.sin(a)*.2,.605),(2.35+math.cos(a+.5)*.82,1.6+math.sin(a+.5)*.82,.605)],.014,'#8d86a0',4) for a in np.arange(8)*PI/4]
    B(-2.3,1.7,0,2.0,1.35,.24,'#8a5a3c','wood',.03);[K.ball(-2.3+r.uniform(-.85,.85),1.7+r.uniform(-.5,.5),.27,r.uniform(.14,.22),('#f0cd6a','#e6bf55')[i%2],sub=2,sq=(1.3,1,.55),rough=.12) for i in range(26)]
    [K.ball(a,b,.30,.32,'#e9dcc0',sub=3,sq=(.9,.8,1.1),rough=.04) for a,b in((1.0,2.45),(3.2,.2))];B(-3.2,.1,0,.55,.55,.55,'#a8713f','wood',.03)
    K.tube([(0,.6,3.1),(0,.6,2.62)],.012,'#33304a',5);K.lathe(0,.6,2.42,[(.15,0),(.10,.12),(.02,.20)],'#e0a13c',n=20);K.ball(0,.6,2.42,.085,'#ffe9a8',sub=3,em=1.8);K.lamp((0,.55,2.25),62,(1.,.80,.50));K.lamp((0,-2.0,2.3),34,(.85,.85,1.));return K

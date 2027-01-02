"""SNAN: the bathroom, 5.6 m wide. Wash basin with a round mirror at the back (x -1.2), bath tub on the right (1.6,1.5) full of foam, tiles. Free floor in front. Camera from y=-3.2 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(1.,.98,1.);SPP=38
SPOTS=[(0,.5,0)]
def build():
    K=Kit();B=K.box;room(K,5.6,4.4,3.0,'#e9f2f6','#4fb0c6','#fff1dc',ftex='tile',win=[(1.5,1.5,.9,.95)]);curtains(K,1.5,1.5,.9,.95,2.18,'#ff9fb8')
    for i in range(14):
        for j in range(4):
            x=-2.6+i*.40
            if abs(x-1.5)<.75 and j>2:continue
            B(x,2.185,.18+j*.21,.38,.02,.19,('#5cbcd0','#43a5bb','#7accdc')[(i*2+j)%3],bevel=.008)
    B(-1.2,1.95,0,.9,.46,.78,'#ffffff','wood',.03);B(-1.2,1.93,.78,1.0,.54,.06,'#eef4fb',bevel=.02);K.lathe(-1.2,1.90,.80,[(.17,0),(.24,.06),(.25,.07)],'#ffffff',n=26);K.tube([(-1.2,2.12,.84),(-1.2,2.12,1.04),(-1.2,2.0,1.06)],.022,'#cfd6e2',8);K.cyl(-1.2,2.17,1.72,.40,.05,'#ffcf3a',axis='y',n=40);K.cyl(-1.2,2.14,1.72,.35,.04,'#d6f0fb',axis='y',n=40,em=.10)
    K.cyl(-.86,1.9,.84,.045,.13,'#ff9f43',n=14);[K.tube([(-.86+q*.015,1.9,.90),(-.86+q*.04,1.9,1.08)],.009,c,5) for q,c in((-1,'#e5383b'),(1,'#2f7de0'))]
    B(1.55,1.5,.06,1.7,.90,.56,'#ffffff',bevel=.14);B(1.55,1.5,.52,1.46,.66,.08,'#bfe8f7',bevel=.04);r=random.Random(3);[K.ball(1.55+r.uniform(-.6,.6),1.5+r.uniform(-.24,.24),.62+r.uniform(0,.08),r.uniform(.07,.14),'#ffffff',sub=3) for _ in range(26)]
    K.ball(1.1,1.15,.70,.09,'#ffd23a',sub=3);K.ball(1.1,1.08,.83,.06,'#ffd23a',sub=3);K.ball(1.1,1.02,.82,.025,'#ff8a2a',sub=2)
    B(-2.3,2.0,1.2,.5,.10,.05,'#cfd6e2',bevel=.01);B(-2.3,1.95,.62,.42,.05,.60,'#ff9fb8','cloth',.02);rug(K,0,.45,.75,('#ffffff','#ff9fb8','#ffffff','#4fb0c6'));hanging(K,0,.2,2.4,3.0,'#ffffff',17.);K.lamp((0,-1.4,2.5),17);return K

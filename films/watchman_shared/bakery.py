"""BAKERY: warm bake house, 7 m wide. Brick oven in the middle of the back wall (mouth centre (0,2.02,1.05), .90 wide x .52 high, loose fire and door are props), bread shelves left (x=-2.5) and right (x=2.5),
long flour table in front at (-1.7,.35) top z=.66, counter right. People at y -.6..1.2. Camera from y=-3.6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(1.,.97,.92);SPP=40
SPOTS=[(0,-.4,0)]
def loaf(K,x,y,z,k,s=1.):
    c=('#d98a3c','#c97430','#e6a452')[k%3]
    if k%3==0:K.ball(x,y,z+.06*s,.13*s,c,sub=3,sq=(1.5,.8,.62));[K.box(x+(i-1)*.09*s,y,z+.135*s,.02*s,.13*s,.012*s,'#f6d9a0',bevel=.004) for i in range(3)]
    elif k%3==1:K.ball(x,y,z+.07*s,.14*s,c,sub=3,sq=(1,.9,.7));K.box(x,y,z+.165*s,.14*s,.02*s,.012*s,'#f6d9a0',bevel=.004);K.box(x,y,z+.165*s,.02*s,.13*s,.012*s,'#f6d9a0',bevel=.004)
    else:K.tube([(x-.17*s,y,z+.05*s),(x,y-.05*s,z+.06*s),(x+.17*s,y,z+.05*s)],.05*s,c,9)
def build():
    K=Kit();B=K.box;r=random.Random(3);room(K,7.,5.,3.,'#e9d6b8','#c8643c','#ffe9c0',ftex='tile')
    for q in(-1,1):B(q*.86,2.28,0,.72,.62,2.10,'#c97050','plaster',.03)
    B(0,2.28,0,1.0,.62,.98,'#c97050','plaster',.02);B(0,2.28,1.56,1.0,.62,.54,'#c97050','plaster',.02);B(0,2.44,.98,1.0,.06,.6,'#2a120c',bevel=0);B(0,2.28,.985,.98,.6,.02,'#3a1a10',bevel=0)
    for j in range(9):
        for i in range(9):
            x=-1.12+i*.28+(j%2)*.14;z=.06+j*.235
            if abs(x)<.60 and .85<z<1.60 or abs(x)>1.16:continue
            B(x,1.965,z,.25,.02,.20,('#d98463','#c0603f','#b8553a')[(i*2+j)%3],bevel=.012)
    [B(math.cos(a)*.56,1.95,1.40+math.sin(a)*.28-.06,.17,.05,.15,'#f3dcb8',bevel=.02,ry=0) for a in np.linspace(.15,PI-.15,9)];B(0,2.2,2.10,2.6,.86,.12,'#f3dcb8',bevel=.03);B(0,2.3,2.2,1.1,.5,.8,'#c97050','plaster',.03)
    for q in(-1,1):
        x=q*2.45;B(x,2.42,0,1.7,.06,2.35,'#a8713f','wood',.02);[B(x+a*.84,2.22,0,.06,.44,2.35,'#a8713f','wood',.02) for a in(-1,1)]
        for j in range(4):B(x,2.22,.30+j*.52,1.66,.44,.04,'#d9a566','wood',.01);[loaf(K,x-.60+i*.40,2.17,.34+j*.52,i+j,.95) for i in range(4)]
    B(-1.7,.35,.60,2.1,.86,.07,'#e8c08a','wood',.02);[B(-1.7+a*.95,.35+b*.34,0,.09,.09,.60,'#a8713f','wood',.015) for a in(-1,1) for b in(-1,1)];[K.ball(-2.4+i*.33,.42,.72,.12,'#fff3dc',sub=3,sq=(1,1,.7)) for i in range(3)];B(-1.05,.30,.67,.52,.36,.02,'#cfd6e2',bevel=.01);[loaf(K,-1.18+i*.24,.30,.69,1,.75) for i in range(2)];[K.cyl(-1.5+r.uniform(-.8,.5),.30+r.uniform(-.25,.25),.672,r.uniform(.03,.09),.003,'#ffffff',n=12) for _ in range(9)]
    B(2.2,.35,0,1.6,.7,.74,'#2f9e8f','wood',.03);B(2.2,.35,.74,1.75,.82,.06,'#fff6e6',bevel=.02);[B(1.65+i*.55,-.01,.12,.46,.03,.48,'#ffc21a' if i%2 else '#fff1d6',bevel=.02) for i in range(3)];[loaf(K,1.75+i*.42,.32,.80,i,1.) for i in range(3)];[(K.ball(x,y,.32,.30,'#efe2c6',sub=3,sq=(1,.9,1.1)),K.cyl(x,y,.56,.12,.10,'#efe2c6',n=14)) for x,y in((-3.0,1.35),(-2.95,.75))]
    hanging(K,-1.7,.3,2.2,3.,'#e5533d',16.);hanging(K,2.0,.2,2.2,3.,'#e5533d',14.);bunting(K,(-3.4,1.7,2.9),(3.4,1.7,2.9),.4,24,4);K.lamp((0,1.55,1.2),12,(1.,.5,.2));K.lamp((0,-1.8,2.5),16);return K

"""TOWER: the dark round-the-clock glass hall at the top of the Glass Tower, 15 m wide, 5 m high. Glass wall at the back (y 5.0) with steel posts; the middle bay x -2..2 is OPEN (its glass is loose). City far below outside.
Floor with exactly 200 little round alarm buttons: 20 columns x=-6.65..6.65 step .70, 10 rows y=-3.2..3.1 step .70. Pedestal in the middle (0,1.75) top z 1.05 (diamond is loose). Steel door in the back wall at x=4.6 (wall piece x 3.2..6), dial centre (4.6,4.72,1.25) loose. Camera from y=-6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.30,.36,.72);SPP=44
SPOTS=[(0,0,0)]
def shehr(K,z0,r0=9.,skip=None,seed=7,n=7):
    r=random.Random(seed)
    for gx in range(-n,n+1):
        for gy in range(-n,n+1):
            x=gx*8.6+(gy%2)*1.8;y=gy*9.4;q=math.hypot(x,y)
            if q<r0 or q>62 or (skip and skip(x,y)):continue
            h=r.uniform(4.2,8.5);w=r.uniform(4.6,6.6);O=On(K,(x,y,z0),0. if y>0 else PI);O.box(0,2,0,w,4,h,WALL[(gx+gy)%len(WALL)],'plaster',.03)
            for f in range(int(h/2.4)):
                for j in range(3):O.box(-w*.32+j*w*.32,-.03,1.0+f*2.3,.75,.05,1.05,'#8fc3e6',bevel=0,em=.77)
            roof(O,w,4,h,1.2,ROOF[(gx*3+gy)%3],cy=2)
def build():
    K=Kit();B=K.box;B(0,0,-.30,15.4,11.,.30,'#2b2f5c','tile',.02);B(0,0,-.005,15.2,10.6,.01,'#3a4080',bevel=0)
    for i in range(20):
        for j in range(10):x,y=-6.65+i*.70,-3.2+j*.70;K.cyl(x,y,0,.125,.022,'#8d98c8',n=18,bevel=.005);K.cyl(x,y,.018,.085,.022,'#ff4a5f',n=16,em=.75,bevel=.005)
    for x in(-7.5,-4.75,-2.05,2.05,3.1,6.1,7.5):B(x,5.05,0,.16,.20,5.,'#aab4d6',bevel=.02)
    for z in(0,2.5,4.85):[B((a+b)/2,5.05,z,b-a,.14,.14,'#aab4d6',bevel=.02) for a,b in((-7.5,-2.05),(2.05,7.5))]
    B(0,5.05,4.85,4.2,.16,.14,'#aab4d6',bevel=.02);B(4.6,5.05,0,2.9,.24,4.9,'#4a5288',bevel=.02);[B(4.6+q*.90,4.88,0,.16,.16,2.5,'#8d98ad',bevel=.03) for q in(-1,1)];B(4.6,4.88,2.42,1.96,.16,.16,'#8d98ad',bevel=.03);B(4.6,4.925,0,1.66,.03,2.42,'#1d1b3a',bevel=0);B(4.6,4.85,.30,.62,.14,.34,'#55607a',bevel=.03);B(4.6,4.85,1.5,1.2,.06,.5,'#33405e',bevel=.02);[K.ball(4.15+i*.22,4.81,1.75,.04,c,sub=2,em=1.) for i,c in enumerate(('#e5383b','#ffd23a','#7bc950','#6fd8ff','#ff8fa3'))]
    for q in(-1,1):
        for y in(-4.,-1.,2.,5.):B(q*7.5,y,0,.18,.16,5.,'#aab4d6',bevel=.02)
        for z in(0,2.5,4.85):B(q*7.5,.5,z,.14,9.,.14,'#aab4d6',bevel=.02)
    for y in(-3.5,-.5,2.5):B(0,y,4.9,15.,.30,.24,'#5a639c',bevel=.03)
    for x in(-5,0,5):B(x,0,4.95,.30,11.,.20,'#5a639c',bevel=.03)
    B(0,1.75,0,1.0,1.0,.16,'#aab4d6',bevel=.04);B(0,1.75,.14,.74,.74,.82,'#5a639c',bevel=.05);B(0,1.75,.94,.90,.90,.11,'#ffcf3a',bevel=.03)
    K.lamp((0,1.2,4.3),80,(.95,.92,1.));K.lamp((0,-3.,4.2),60,(.72,.78,1.));[K.lamp((x,-.5,4.),46,(.62,.70,1.)) for x in(-5,5)];K.lamp((4.6,3.4,3.4),30,(1.,.85,.6))
    B(0,40,-14.3,240,160,.3,'#3f4f78','asphalt',0);shehr(K,-14.,6.,lambda x,y:y<9);r=random.Random(11)
    for i in range(26):          # tall houses on the horizon
        x=-52+i*4.2+r.uniform(-1,1);y=r.uniform(26,52);w=r.uniform(2.6,4.4);h=14+r.uniform(-4,5.5);B(x,y,-14,w,w,h,('#5a6ab0','#6a5aa8','#4a6aa0','#7a5a9a')[i%4],'plaster',.05)
        for j in range(int(h/1.25)):
            for k in range(3):(r.random()<.72) and B(x+(k-1)*w*.3,y-w/2-.03,-13.2+j*1.25,w*.17,.05,.6,'#8fc3e6',bevel=0,em=.77)
    hills(K,96,14,('#4f5f8d','#5a6a98','#465682'),z=-16);return K

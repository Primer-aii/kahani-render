"""PIZZERIA: Gino's, 9 m wide. Brick oven in the middle of the back wall (y 3), strong shelf for the practice dough left of it at (-2.55,2.55) top z=.86,
work counter in front of the oven at (0,.95), 3.0 wide, top z=.74; people behind it stand at y=1.65, in front of it at y=.15. Entrance on the back wall at x=3.35 (loose door), jacket hook at (2.35,2.86,1.95).
Two small round tables at (-3.2,-.35) and (3.3,-.55), top z=.62. Camera from y=-3.6 toward +y, under z=3.1."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(1.,.96,.90);SPP=40
SPOTS=[(0,-.2,0)]
def mez(K,x,y,r=.55):
    K.cyl(x,y,0,.26,.05,'#4a4458',n=24);K.cyl(x,y,.04,.05,.54,'#4a4458',n=14);K.cyl(x,y,.57,r,.05,'#ffffff',n=36,bevel=.01);n=8
    for i in range(-n,n):
        for j in range(-n,n):
            a,b=(i+.5)*r/n,(j+.5)*r/n
            if (i+j)%2 and math.hypot(a,b)<r*.93:K.box(x+a,y+b,.6205,r/n,r/n,.003,'#e5383b',bevel=0)
def build():
    K=Kit();B=K.box;r=random.Random(3);room(K,9.,6.,3.3,'#e8d3b0','#2f8f76','#ffe9c0',ftex='tile')
    for q in(-1,1):B(q*.92,2.75,0,.82,.66,2.10,'#c97050','plaster',.03)
    B(0,2.75,0,1.1,.66,.98,'#c97050','plaster',.02);B(0,2.75,1.56,1.1,.66,.54,'#c97050','plaster',.02);B(0,2.96,.98,1.1,.06,.6,'#2a120c',bevel=0);B(0,2.75,.985,1.08,.62,.02,'#3a1a10',bevel=0)
    for j in range(9):
        for i in range(11):
            x=-1.40+i*.28+(j%2)*.14;z=.06+j*.235
            if abs(x)<.64 and .85<z<1.60 or abs(x)>1.26:continue
            B(x,2.415,z,.25,.02,.20,('#d98463','#c0603f','#b8553a')[(i*2+j)%3],bevel=.012)
    [B(math.cos(a)*.60,2.40,1.40+math.sin(a)*.28-.06,.17,.05,.15,'#f3dcb8',bevel=.02) for a in np.linspace(.15,PI-.15,9)];B(0,2.68,2.10,2.8,.90,.12,'#f3dcb8',bevel=.03);B(0,2.75,2.22,1.2,.55,1.1,'#c97050','plaster',.03)
    [K.lathe(-.32+i*.13,2.72,.99,[(.075,0),(.085,.10),(.0,.27+.05*(i%2))],('#ff8a2a','#ffc21a','#ff5a2e')[i%3],n=10,em=1.1) for i in range(6)]
    # the shelf of the practice dough: thick legs
    B(-2.55,2.55,.74,1.10,.80,.12,'#a8713f','wood',.03);[B(-2.55+a*.44,2.55+b*.30,0,.13,.13,.74,'#7d5230','wood',.02) for a in(-1,1) for b in(-1,1)];B(-2.55,2.55,.22,.92,.62,.06,'#a8713f','wood',.02);[K.ball(-2.85+i*.30,2.45,.42,.16,'#efe2c6',sub=3,sq=(1,.9,1.05)) for i in range(3)]
    B(-2.55,2.93,1.75,1.5,.28,.05,'#a8713f','wood',.015);[K.cyl(-3.1+i*.22,2.90,1.80,.075,.20+.03*(i%2),('#e5383b','#ffc21a','#2f9e8f','#fff6e6')[i%4],n=16,bevel=.01) for i in range(6)]
    # counter
    B(0,.95,0,2.9,.72,.68,'#e5533d','wood',.03);[B(-1.16+i*.58,.575,.10,.50,.03,.48,'#ffc21a' if i%2 else '#fff1d6',bevel=.02) for i in range(5)];B(0,.95,.68,3.1,.86,.06,'#fff6e6',bevel=.02);[K.cyl(r.uniform(-1.0,1.0),.85+r.uniform(-.2,.25),.742,r.uniform(.03,.08),.003,'#ffffff',n=12) for _ in range(10)]
    mez(K,-3.2,-.35);mez(K,3.3,-.55);chair(K,-3.2,.50,0,'#2f9e8f');chair(K,3.3,.30,0,'#2f9e8f')
    K.tube([(2.35,2.98,1.98),(2.35,2.86,1.98),(2.35,2.84,2.04)],.022,'#ffcf3a',8);B(2.35,2.985,1.92,.20,.03,.14,'#7d5230','wood',.01)
    poster(K,-3.9,2.98,1.35,.62,.80,'phal');wall_clock(K,1.75,2.98,2.55,.24)
    hanging(K,-1.1,.6,2.35,3.3,'#e5383b',16.);hanging(K,1.1,.6,2.35,3.3,'#e5383b',16.);hanging(K,3.3,-.55,2.2,3.3,'#2f9e8f',9.);hanging(K,-3.2,-.35,2.2,3.3,'#2f9e8f',9.);bunting(K,(-4.4,2.3,3.1),(4.4,2.3,3.1),.35,30,4,('#e5383b','#ffffff','#2f9e4f'));K.lamp((0,2.1,1.2),12,(1.,.5,.2));K.lamp((0,-1.8,2.7),16);return K

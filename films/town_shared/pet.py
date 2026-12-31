"""PET: inside the Gobbler. A dark round iron cave along x, 9 m long, ribs, pipes, moving light from the left (mouth). Swallowed things lie around. The middle pillar at (.9,1.3) carries the loose big bolt at (.9,.86,1.15). Camera from y=-3.2 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.30,.26,.50);SPP=46
SPOTS=[(0,0,0)]
def build():
    K=Kit();B=K.box;r=random.Random(4);B(0,0,-.2,12,7,.2,'#6a5f8a','concrete',0)
    n=14
    for i in range(9):
        x=-5+i*1.25;K.tube([(x,math.cos(a)*3.1,math.sin(a)*3.3) for a in np.linspace(PI*.62,0,14)],.12,'#8a7ab8',8)
    for j in range(16):
        a,b=PI*j/16,PI*(j+1)/16
        if math.cos((a+b)/2)<-.30:continue
        K.quads([(-6,math.cos(a)*3.2,math.sin(a)*3.4),(6,math.cos(a)*3.2,math.sin(a)*3.4),(6,math.cos(b)*3.2,math.sin(b)*3.4),(-6,math.cos(b)*3.2,math.sin(b)*3.4)],[(3,2,1,0),(0,1,2,3)],('#54497c','#5c5088')[j%2])
    B(6,0,0,.2,7,3.6,'#4a406e',bevel=0)
    B(.9,1.35,0,1.0,.8,3.2,'#9a5fb8',bevel=.10);B(.9,.93,.55,.80,.06,1.25,'#ffcf3a',bevel=.03);[K.ball(.9+a*.33,.88,1.17+b*.52,.045,'#8a6420',sub=2) for a in(-1,1) for b in(-1,1)]
    for x,z,R in((-1.6,1.6,.62),(-.55,2.3,.42),(2.6,1.9,.70),(3.7,1.1,.45)):
        K.cyl(x,2.35,z,R,.14,'#cfa03a',axis='y',n=30);[B(x+math.cos(a)*R,2.35,z+math.sin(a)*R-.06,.16,.14,.12,'#cfa03a',bevel=.02) for a in np.arange(12)*PI/6];K.cyl(x,2.24,z,R*.32,.10,'#6a5f8a',axis='y',n=20)
    [K.tube([(-5,2.2,.5+i*.35),(-2.4,2.3,.5+i*.35),(-2.1,2.4,1.+i*.5),(-2.1,2.4,3.0)],.055,('#e5383b','#2f9e8f')[i],8) for i in range(2)]
    [B(r.uniform(-4.5,-1),r.uniform(1.2,2.2),0,.7,.5,.4,('#c98a4a','#a8713f')[i%2],'wood',.02,rz=r.uniform(-1,1)) for i in range(4)];[K.ball(r.uniform(1.8,4.6),r.uniform(.8,2.1),.14,r.uniform(.12,.2),'#b8a48a',sub=2,rough=.12) for i in range(9)]
    K.lamp((-4.2,-.6,2.2),90,(1.,.90,.72));K.lamp((.6,-1.4,2.6),60,(1.,.72,.45));K.lamp((3.4,-1.6,2.2),40,(.8,.7,1.));return K

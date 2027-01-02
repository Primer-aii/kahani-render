"""BAITHAK: the living room, 8.4 m wide. Big open fireplace in the middle of the back wall: opening x -.75...75, z 0..1.25, hearth out to y 1.75. Mantel z 1.42 with a clock and frames. Armchair spot (loose chair) at (2.3,.9). Sofa on the left (-2.6,1.4).
Camera from y=-3.6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
from khol import *
SKY=(1.,.96,.9);SPP=40
SPOTS=[(0,0,0),(2.3,.9,0)]
def build():
    K=Kit();B=K.box;kamra_khula(K,8.4,5.2,3.05,'#b9794a','#7a5bb0','#f3cfc0',win=[(2.9,1.1,1.2,1.25)],gaps=[(0,1.5,1.25)]);curtains(K,2.9,1.1,1.3,1.25,2.56,'#ffb52e')
    B(0,3.35,0,1.9,.1,2.2,'#3a2a3a','concrete',0);[B(q*.85,2.95,0,.1,.9,2.2,'#4a3444','concrete',0) for q in(-1,1)];B(0,2.95,-.01,1.7,.9,.03,'#3a2a3a','concrete',0)
    [B(q*1.0,2.42,0,.48,.42,1.42,'#d98a6a','plaster',.03) for q in(-1,1)];B(0,2.42,1.22,2.48,.42,.26,'#d98a6a','plaster',.03);B(0,2.36,1.46,2.8,.60,.09,'#ffffff','wood',.02);B(0,2.48,1.55,1.9,.30,1.5,'#d98a6a','plaster',.03);B(0,2.05,0,2.3,.55,.06,'#8d98ad','concrete',.02)
    wall_clock(K,0,2.30,2.2,.24);[B(x,2.25,1.55,.24,.03,.30,c,bevel=.01) for x,c in((-.95,'#ffcf3a'),(-.60,'#ffffff'),(.95,'#ffcf3a'))];K.cyl(.60,2.25,1.55,.07,.20,'#2f9e8f',n=18);[K.ball(.60+.07*math.cos(i*1.3),2.25,1.80+.05*(i%2),.06,('#ff6f91','#ffd23a')[i%2],sub=2) for i in range(5)]
    c_='#3f8fae';X=-2.75;B(X,1.75,.17,2.0,.85,.24,c_,'cloth',.07);B(X,2.10,.30,2.0,.24,.66,c_,'cloth',.09);[B(X+q*.95,1.75,.17,.24,.87,.50,'#347a96','cloth',.08) for q in(-1,1)];[B(X+q*.42,1.70,.39,.80,.66,.15,'#4fa6c6','cloth',.06) for q in(-1,1)]
    rug(K,0,.1,1.5,('#fbf1dc','#c8643c','#fbf1dc','#7a5bb0'));poster(K,-2.75,2.56,1.5,1.3,.85,'pahad');B(-3.9,-.2,0,.45,1.6,2.1,'#a8713f','wood',.02);[B(-3.72,-.9+i*.16,.15+j*.48,.20,.12,.34,('#e5383b','#2f7de0','#ffc21a','#3f8a4a','#8a4bb0')[(i*3+j)%5],bevel=.006) for i in range(9) for j in range(4)]
    B(3.3,1.9,0,.5,.5,.55,'#a8713f','wood',.02);desk_lamp(K,3.3,1.9,.55,'#2f9e8f',9.);hanging(K,0,-.1,2.45,3.05,'#e5533d',16.);K.lamp((0,-1.6,2.6),18);bagicha(K,5);return K

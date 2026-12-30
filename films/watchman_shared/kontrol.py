"""KONTROL: Mister Crane's screen room, 9 m wide, dark. Twelve screens on the back wall in 3 rows of 4: centres x=-2.85,-.95,.95,2.85 ; z=.95,2.02,3.09 ; each 1.72 x .95 at y=2.85 (pictures are put on them in the film).
Long desk (0,.75) top z=.66, people stand behind the camera side of it at y -.5..0 or behind it at (x,1.35). Camera from y=-3.8 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.55,.65,1.);SPP=40
SPOTS=[(0,-1,0)]
def build():
    K=Kit();B=K.box;B(0,0,-.12,10,10,.12,'#26345f','tile',0);B(0,3.1,0,10,.2,4.2,'#1b2748','plaster',0);[B(q*4.8,-.5,0,.2,7.4,4.2,'#1b2748','plaster',0) for q in(-1,1)];B(0,-.4,4.1,10,7.4,.15,'#121a34','plaster',0)
    for x in(-2.85,-.95,.95,2.85):
        for z in(.95,2.02,3.09):B(x,2.93,z-.52,1.84,.12,1.04,'#0c1226',bevel=.03);B(x,2.86,z-.475,1.72,.01,.95,'#1f3f86',bevel=0,em=.3)
    B(0,.75,.60,4.2,.75,.06,'#3f4d7c',bevel=.02);[B(q*1.9,.75,0,.12,.65,.60,'#2b3760',bevel=.02) for q in(-1,1)];B(0,.40,.10,3.7,.03,.45,'#2b3760',bevel=.01);B(0,.38,.52,4.0,.02,.03,'#6fd8ff',bevel=0,em=1.)
    [B(-1.2+i*.8,.72,.662,.50,.22,.022,'#10182f',bevel=.006) for i in range(4)];[[K.ball(-1.36+i*.8+j*.08,.70+k*.07,.69,.016,('#ff5a6e','#ffc21a','#7bd88f','#6fd8ff')[(i+j+k)%4],sub=1,em=.6) for j in range(5) for k in range(2)] for i in range(4)]
    [B(0,2.97,z,9.4,.03,.04,'#6fd8ff',bevel=0,em=.8) for z in(.18,3.92)];[K.lamp((x,1.8,2.2),7,(.55,.75,1.)) for x in(-2.4,0,2.4)];K.lamp((0,-2.4,3.2),15,(.80,.86,1.));K.lamp((-3.4,-1.5,2.6),7,(.6,.7,1.));K.lamp((3.4,-1.5,2.6),7,(.6,.7,1.));return K

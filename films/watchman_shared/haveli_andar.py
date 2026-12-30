"""HAVELI_ANDAR: big cold entrance hall of the white house, 9 m wide. Staircase on the right along the back wall: first step at x=.60, last at x=3.72, 12 steps (rise .17, run .26), y 1.35..2.45.
Picture frame on the back wall: centre (-2.2,2.86,1.75), 1.30 x 1.50. Long dining table on the left (-2.6,.55) top z=.62 with ONE plate. Entrance door is on the left wall (loose). People at y -.8..1.0. Camera from y=-3.8 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.95,.96,1.);SPP=40
SPOTS=[(0,-.3,0)]
def build():
    K=Kit();B=K.box
    for i in range(20):
        for j in range(16):B(-4.8+i*.51,-4.8+j*.51,-.02,.50,.50,.03,('#eceaf4','#aab2cf')[(i+j)%2],'tile',0)
    B(0,3.0,0,9.4,.20,4.2,'#dfe3f2','plaster',0);[B(q*4.7,-.6,0,.20,7.4,4.2,'#d3d8ec','plaster',0) for q in(-1,1)];B(0,2.88,0,9.4,.06,.18,'#ffffff',bevel=.01);B(0,-.6,4.2,9.6,7.4,.14,'#f6f5fb','plaster',0)
    B(-2.2,2.90,1.0,1.44,.08,1.64,'#ffcf3a',bevel=.03);B(-2.2,2.865,1.0+.07,1.30,.02,1.50,'#1f2b52',bevel=0)
    for i in range(12):
        x=.60+i*.26;z=(i+1)*.17;B(x+.13,1.95,0,.27,1.10,z,'#ffffff',bevel=.012);B(x+.13,1.90,z,.27,.62,.014,'#8e6fb0','cloth',0);K.tube([(x+.13,1.42,z),(x+.13,1.42,z+.72)],.018,'#3b4366',7)
    K.tube([(.60,1.42,.90),(3.75,1.42,2.95)],.035,'#8a5a3c',9,'wood');K.cyl(.56,1.42,0,.055,1.0,'#3b4366',n=16);K.ball(.56,1.42,1.05,.085,'#ffcf3a',sub=3);B(4.2,1.95,0,1.0,1.10,2.04,'#ffffff',bevel=.012)
    B(-2.6,.55,.56,2.5,.95,.06,'#ffffff',bevel=.02);[B(-2.6+a*1.12,.55+b*.38,0,.08,.08,.56,'#3b4366',bevel=.012) for a in(-1,1) for b in(-1,1)];K.cyl(-3.3,.42,.622,.15,.014,'#cfe0ff',n=26);K.cyl(-3.3,.42,.634,.09,.006,'#ffffff',n=26);K.cyl(-3.0,.62,.622,.045,.13,'#9fdcf6',n=16);[chair(K,-3.3+i*.72,1.18,0.,'#8d9ac6') for i in range(3)]
    K.tube([(0,.2,4.2),(0,.2,3.35)],.02,'#3b4366',7);K.lathe(0,.2,3.1,[(.55,0),(.50,.05),(.06,.28)],'#ffcf3a',n=26);[K.ball(.44*math.cos(a),.2+.44*math.sin(a),3.12,.075,'#fff1c9',sub=3,em=1.4) for a in [i*PI/4 for i in range(8)]];K.lamp((0,.2,2.95),20,(1,.96,.90));K.lamp((-3.,-1.6,2.8),11);K.lamp((3.,-1.6,2.8),11)
    [(B(x,2.86,1.7,.10,.10,.26,'#3b4366',bevel=.02),K.ball(x,2.78,2.02,.09,'#fff1c9',sub=3,em=1.2)) for x in(-3.6,-.8)];K.cyl(-.25,2.45,0,.20,.42,'#8d9ac6',n=20,r2=.25);bush(K,-.25,2.45,.50,4);rug(K,0,-.5,1.3,('#ffffff','#8e6fb0','#ffffff','#b9a5e0'));return K

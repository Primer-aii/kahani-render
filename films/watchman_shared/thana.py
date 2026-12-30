"""THANA: small police office, 7 m wide. Big desk (0,.75) top z=.64, the chief sits or stands behind it at (0,1.45). Window at x=-2.1, notice board x=.2, cell with iron bars on the right (x 2.0..3.4, bars at y=1.2),
glass front door on the LEFT wall at y=-.2. The telephone, papers and key ring are props. People in front of the desk at y -.8..0. Camera from y=-3.6 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.92,.95,1.);SPP=40
SPOTS=[(0,-.3,0)]
def build():
    K=Kit();B=K.box;room(K,7.,5.2,3.0,'#a98a6a','#4a6fa5','#e9eef8',win=[(-2.1,1.10,1.05,1.20)]);curtains(K,-2.1,1.10,1.05,1.20,2.59,'#2f4f9e')
    B(0,.75,.58,2.1,.95,.06,'#b5793f','wood',.02);B(0,.30,.0,1.9,.05,.58,'#96602f','wood',.02);[B(q*.92,.75,0,.10,.85,.58,'#96602f','wood',.02) for q in(-1,1)];B(0,.27,.16,.40,.02,.30,'#ffcf3a',bevel=.05)
    B(.2,2.56,1.25,1.9,.05,1.15,'#c98a4a','wood',.02);B(.2,2.53,1.31,1.78,.02,1.03,'#e9c08a',bevel=0)
    for i in range(7):x=-.52+.24*i;z=1.40+.42*(i%2)+.04*math.sin(i*2.);B(x,2.51,z,.21,.01,.28,('#fffdf4','#ffe9a8','#dfeaff')[i%3],bevel=0);[B(x,2.50,z+.06+.05*j,.14,.006,.012,'#8d8aa8',bevel=0) for j in range(3)];K.ball(x,2.50,z+.27,.018,('#e5383b','#2f7dc0')[i%2],sub=1)
    wall_clock(K,1.55,2.56,2.15,.22);shelf(K,-.75,2.44,2.45,1.5,7,8,'kitab');B(-1.05,2.38,0,.62,.36,1.05,'#8d9ac6',bevel=.02);[B(-1.05,2.19,.08+.32*i,.54,.02,.27,'#7a86b0',bevel=.012) for i in range(3)]
    [K.tube([(2.0+i*.175,1.2,0),(2.0+i*.175,1.2,2.95)],.024,'#5a6280',8) for i in range(9)];[B(2.72,1.2,z,1.5,.05,.06,'#5a6280',bevel=.01) for z in(.08,1.1,2.4)];[K.tube([(2.0,1.2+i*.175,0),(2.0,1.2+i*.175,2.95)],.024,'#5a6280',8) for i in range(8)];B(2.8,2.2,.30,1.2,.55,.10,'#8a5a3c','wood',.02)
    desk_lamp(K,-.78,.95,.64,'#2f8a5a',6.);K.lamp((0,-1.4,2.5),15);K.lamp((.2,.9,2.5),11);K.cyl(-3.05,1.9,0,.18,.34,'#c8643c',n=20,r2=.22);bush(K,-3.05,1.9,.46,3);B(0,7,-.35,30,8,.3,'#6cc93a','asphalt',0);[house(K,-7+i*6.6,9.5,0,5.6,4,2,seed=i+2,balcony=False) for i in range(3)];return K

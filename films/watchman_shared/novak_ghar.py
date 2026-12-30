"""NOVAK_GHAR: old Mister Novak's room on the third floor, 6 m wide. Single bed on the left (x=-1.95, head at the back wall), window x=-.45, cabinet at (.75,2.25) top z=.70 (fish bowl spot),
armchair (1.95,1.55), old carpet at (.1,.1), entrance on the RIGHT wall at y=-.10 (loose door and dark opening are props). Camera from y=-3.6 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.95,.96,1.);SPP=40
SPOTS=[(0,-.2,0)]
def build():
    K=Kit();B=K.box;room(K,6.,5.,2.9,'#b87a48','#6d8f8a','#f1ddb0',win=[(-.45,1.10,1.05,1.20)]);curtains(K,-.45,1.10,1.05,1.20,2.48,'#c8643c')
    for i in range(17):[B(-2.85+i*.36,2.49,1.18+j*.36,.05,.006,.05,'#e3b97c',bevel=0,ry=.785) for j in range(5) if abs(-2.85+i*.36+.45)>.95]
    B(.1,.1,.004,2.5,1.7,.012,'#9c3f3a','cloth',0);B(.1,.1,.012,2.2,1.4,.010,'#e9c98a','cloth',0);B(.1,.1,.018,1.95,1.15,.010,'#b5524a','cloth',0);[K.cyl(.1+a*.62,.1,.026,.24,.006,'#e9c98a',n=6) for a in(-1,0,1)];[K.cyl(.1+a*.62,.1,.031,.14,.006,'#3f6f7a',n=6) for a in(-1,0,1)]
    B(-1.95,1.25,0,1.02,2.3,.28,'#8a5a3c','wood',.03);B(-1.95,2.38,0,1.08,.09,1.02,'#8a5a3c','wood',.05);B(-1.95,.10,0,1.08,.08,.56,'#8a5a3c','wood',.04);B(-1.95,1.25,.26,.94,2.15,.20,'#ffffff',bevel=.07);B(-1.95,.92,.34,1.00,1.5,.15,'#5f8f6a','cloth',.06);[B(-1.95+(i-1)*.31,.92,.485,.15,1.44,.008,'#d9e6c4','cloth',0) for i in range(3)]
    B(-1.13,2.22,0,.44,.42,.50,'#a8713f','wood',.03);B(-1.13,2.0,.27,.34,.02,.17,'#8a5a3c','wood',.01);desk_lamp(K,-1.13,2.24,.50,'#c8643c',7.)
    B(.75,2.25,0,1.10,.44,.70,'#a8713f','wood',.03);[B(.75+q*.27,2.02,.10,.48,.02,.50,'#8a5a3c','wood',.012) for q in(-1,1)];[K.ball(.75+q*.06,2.0,.36,.022,'#ffcf3a',sub=2) for q in(-1,1)]
    O=On(K,(1.95,1.55,0),PI-.45);O.box(0,0,.12,.78,.74,.26,'#3f6f7a','cloth',.08);O.box(0,-.34,.20,.80,.18,.86,'#3f6f7a','cloth',.09);[O.box(q*.42,.02,.12,.17,.74,.46,'#36606a','cloth',.07) for q in(-1,1)];O.box(0,.06,.38,.60,.56,.10,'#4d8390','cloth',.05);[O.box(a*.33,b*.30,0,.06,.06,.13,'#5a3524','wood',.01) for a in(-1,1) for b in(-1,1)]
    shelf(K,1.95,2.36,1.72,1.35,6,11,'kitab');[(B(x,2.485,z,w,.03,h,'#8a5a3c','wood',.01),B(x,2.465,z+.03,w-.07,.012,h-.06,c,bevel=0),K.ball(x,2.455,z+h*.55,.055,'#fff6ea',sub=2,sq=(1,.1,1)),B(x,2.455,z+.05,.15,.008,.10,d,bevel=.0)) for x,z,w,h,c,d in((.62,1.30,.30,.36,'#d9c49a','#4a4668'),(1.02,1.42,.26,.32,'#c9d6d0','#c8643c'),(.78,1.78,.34,.28,'#e6d3b0','#3f6f7a'))]
    wall_clock(K,-1.95,2.46,2.05,.19);[K.cyl(2.65,-1.55+i*.17,.0,.07,.62-.06*i,('#5a3524','#33304a')[i%2],n=12) for i in range(2)];K.cyl(2.72,.95,0,.20,.34,'#c8643c',n=20,r2=.24);bush(K,2.72,.95,.42,5)
    K.lamp((0,-1.4,2.4),13);K.lamp((.2,.6,2.2),12);B(0,7,-7.3,18,8,.3,'#6cc93a','asphalt',0);[house(K,-6+i*6.2,9.5+(i%2),-6.5,5.6,4,3,seed=i+4,balcony=False) for i in range(3)];return K

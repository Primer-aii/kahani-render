"""MINAR_TOP: on the roof of the old clock tower, high above the whole city. Roof floor z=14.7, 4.4 x 4.4 m around (0,0); parapet with rails at +-2.05 (rail z 15.25), snow on it, a wooden hatch open at (-1.2,1.1).
Town 14.7 m below all around, houses (windows light up with the light setting) out to 60 m, harbour and dark sea at y>62. Camera on the roof or in the air near it."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=26
def build():
    K=Kit();B=K.box;r=random.Random(7);B(0,0,-.30,220,220,.30,'#8d9ab8','asphalt',0);S_='#f4f7ff'
    B(0,0,0,3.9,3.9,14.4,'#d9b48a','plaster',.08);B(0,0,14.35,4.6,4.6,.35,'#f3e3c0','plaster',.05);B(0,0,14.70,4.0,4.0,.012,'#cfc6b4','paver',0)
    for a in(-1,0,1):
        for b in(-1,0,1):
            if a or b:B(a*2.05,b*2.05,14.7,.30,.30,.72,'#f3e3c0',bevel=.03);B(a*2.05,b*2.05,15.42,.34,.34,.07,S_,bevel=.03)
    for q in(-1,1):B(0,q*2.05,15.18,4.2,.13,.13,'#f3e3c0',bevel=.02);B(0,q*2.05,15.31,4.1,.14,.04,S_,bevel=.02);B(q*2.05,0,15.18,.13,4.2,.13,'#f3e3c0',bevel=.02);B(q*2.05,0,15.31,.14,4.1,.04,S_,bevel=.02);[K.tube([(q*2.05,-1.8+i*.4,14.7),(q*2.05,-1.8+i*.4,15.2)],.025,'#e6d4ae',6) for i in range(10)];[K.tube([(-1.8+i*.4,q*2.05,14.7),(-1.8+i*.4,q*2.05,15.2)],.025,'#e6d4ae',6) for i in range(10)]
    for x,y,w,d in((-1.5,-1.6,.9,.5),(1.5,1.55,1.0,.6),(1.6,-1.2,.5,1.1),(-1.65,.0,.4,.9)):K.ball(x,y,14.68,.5,S_,sub=4,sq=(w,d,.20),rough=.03)
    B(-1.2,1.15,14.71,.95,.85,.05,'#6b4630','wood',.02);B(-1.2,1.15,14.755,.75,.65,.01,'#120a24',bevel=0);O=On(K,(-1.2,1.58,14.76),0.);O.box(0,0,0,.90,.06,.80,'#8a5a3c','wood',.02);K.tube([(1.9,1.9,14.7),(1.9,1.9,17.4)],.03,'#5a6280',7);K.ball(1.9,1.9,17.45,.07,'#ffcf3a',sub=2)
    n=0
    for gx in range(-6,7):
        for gy in range(-6,7):
            x=gx*8.6+(gy%2)*1.8;y=gy*9.4;q=math.hypot(x,y)
            if q<9 or q>58:continue
            yaw=0. if y>0 else PI
            if q<34:house(K,x,y,yaw,r.uniform(5.2,6.6),4.6,2+(gx+gy)%2,seed=gx*7+gy*3+60,balcony=False)
            else:
                h=r.uniform(4.2,7.4);w=r.uniform(4.6,6.6);O=On(K,(x,y,0),yaw);O.box(0,2,0,w,4,h,WALL[(gx+gy)%len(WALL)],'plaster',.03)
                for f in range(int(h/2.4)):
                    for j in range(3):O.box(-w*.32+j*w*.32,-.03,1.0+f*2.3,.75,.05,1.05,'#8fc3e6',bevel=0,em=.77)
                roof(O,w,4,h,1.2,ROOF[(gx*3+gy)%3],cy=2)
            K.ball(x+r.uniform(-1,1),y+2.3*(1 if y>0 else -1),6.9 if q<34 else 7.0,1.0,S_,sub=2,sq=(2.0,1.0,.16)) if False else None;n+=1
    [tree(K,x,y,1.,i,('#7f9fb0','#95b3c0','#6d8f9e')) for i,(x,y) in enumerate(((-9,-8),(9.5,-6),(-7,11),(8,12),(0,-12)))]
    B(0,110,-.05,240,90,.10,'#24407f','tile',0);hills(K,96,14,('#8fa6bd','#a7bccf','#7d94ad'),z=-7);return K

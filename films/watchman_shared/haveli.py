"""HAVELI: a huge white modern house on a hill, seen from its garden path. Front wall at y=4.6, 15 m wide, two floors; porch y 3.0..4.6 at z=.24 with two steps in front (y 2.4..3.0).
The front door is a loose prop at (0,4.52,.24). People stand on the path (z=0, y<2.3) or the porch (z=.24, y 3.1..4.2). Camera from y=-6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=30
def build():
    K=Kit();B=K.box;grass_ground(K);W_='#f4f3f8';G_='#cfd4e4';D_='#3b4366'
    B(0,7.1,0,15,5.,6.6,W_,'plaster',.05);B(0,7.0,6.6,15.6,5.6,.22,G_,bevel=.05);B(0,4.56,3.25,15.2,.22,.20,G_,bevel=.03);B(-5.9,6.6,0,3.2,5.4,7.6,W_,'plaster',.05);B(-5.9,6.5,7.6,3.6,5.9,.22,G_,bevel=.05)
    for x in(-3.3,3.0,5.6):
        for z in(.85,3.9):B(x,4.50,z,1.70,.14,1.75,D_,bevel=.02);B(x,4.44,z+.08,1.54,.06,1.59,'#ffe9b0',bevel=0,em=.70);B(x,4.40,z+.08,.05,.04,1.59,D_,bevel=0);B(x,4.40,z+.85,1.54,.04,.05,D_,bevel=0)
    for z in(1.0,4.4):B(-5.9,3.84,z,1.7,.14,1.9,D_,bevel=.02);B(-5.9,3.78,z+.08,1.54,.06,1.74,'#ffe9b0',bevel=0,em=.70);B(-5.9,3.74,z+.08,.05,.04,1.74,D_,bevel=0)
    B(0,4.50,3.9,2.6,.14,1.75,D_,bevel=.02);B(0,4.44,3.98,2.44,.06,1.59,'#ffe9b0',bevel=0,em=.55);[B(q*.42,4.40,3.98,.05,.04,1.59,D_,bevel=0) for q in(-1,1)]
    B(0,3.8,.0,4.4,1.7,.24,G_,'concrete',.03);B(0,2.80,0,3.6,.40,.12,G_,'concrete',.03);[K.cyl(q*1.75,3.25,.24,.17,2.85,'#ffffff',n=24) for q in(-1,1)];[B(q*1.75,3.25,.24,.50,.50,.14,G_,bevel=.03) for q in(-1,1)];B(0,3.75,3.05,4.5,1.8,.20,W_,bevel=.04)
    paving(K,-1.3,1.3,-9,2.6,'#dcd6e6',.02)
    for q in(-1,1):
        [K.ball(q*2.1,-6+i*1.5,.42,.46,('#3f9a2f','#57b53a')[i%2],'leaf',3,rough=.03) for i in range(6)];K.lathe(q*2.05,2.85,0,[(.26,0),(.34,.46)],'#ffffff',n=20);[K.ball(q*2.05,2.85,.70+.42*j,.36-.09*j,'#3f9a2f','leaf',3,rough=.03) for j in range(3)]
        K.cyl(q*1.18,3.95,2.55,.05,.12,D_,n=12);K.ball(q*1.18,3.95,2.50,.11,'#fff1c9',sub=3,em=1.3);K.lamp((q*1.18,3.5,2.45),14,(1,.93,.78))
        B(q*5.6,-7.2,0,7.8,.30,1.5,W_,'plaster',.04);B(q*1.65,-7.2,0,.5,.5,2.1,W_,'plaster',.04)
    [tree(K,x,y,s,i+2) for i,(x,y,s) in enumerate(((-9.6,3.2,1.3),(9.8,3.4,1.35),(-10.6,-3.,1.),(8.8,-2.8,1.05),(4.4,11.8,1.3)))];flowers(K,-6,-2.8,-4,3,70,3,('#ffffff','#b9a5ff','#ffd23a'));flowers(K,2.8,6.5,-4,3,70,5,('#ffffff','#b9a5ff','#ffd23a'));grass(K,-9,9,-6,3.4,260,3)
    far_town(K,44,18);hills(K,64,12);[cloud(K,x,y,z,s,i) for i,(x,y,z,s) in enumerate(((-12,30,15,2.2),(13,34,18,2.6),(0,44,24,3.2)))];return K

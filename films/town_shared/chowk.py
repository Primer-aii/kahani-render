"""CHOWK: the town square, paved, 26 m wide, y -6..9. Houses at the back (y 11..13) with a gap in the middle for the loose clock tower at (0,13.5). Town hall on the right: front at x=8.6, y=8.0, looks toward -y, steps in front; its sign hangs at (8.6,7.05,3.05).
Loose things (not here): tower, fountain (-3.6,3.2), bench (3.6,3.6), bakery (-9.2,7.0). Camera from y=-7 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=32
def build():
    K=Kit();grass_ground(K);K.box(0,1.6,-.02,40,17,.03,'#ecc9a6','paver',0);K.box(0,-9.2,-.015,60,4.6,.03,'#a39db4','paver',0)
    for i in range(3):K.cyl(-3.6,3.2,.010+.003*i,2.6-.7*i,.004,('#f7e3c4','#e0a98a','#f7e3c4')[i],n=60)
    x=-24.
    for i,(w,f,sh) in enumerate(((6.4,2,None),(6.,3,None),(5.8,2,'#2f9e8f'))):house(K,x+w/2,11.4,0,w-.05,4.8,f,seed=i+3,shop=sh,balcony=f==3);x+=w
    house(K,-3.9 -.6,13.2,0,3.6,4.,2,seed=9,balcony=False);house(K,4.9,13.4,0,3.8,4.,3,seed=12,balcony=False)
    x=14.2
    for i,(w,f) in enumerate(((6.,3),(6.4,2))):house(K,x+w/2,11.6,0,w-.05,4.8,f,seed=i+21,balcony=f==3);x+=w
    # town hall
    O=On(K,(8.6,8.0,0),0);B=O.box;B(0,2.6,0,7.6,5.2,5.6,'#fbe3b6','plaster',.03);B(0,-.02,0,7.7,.2,.6,'#e3d3bc','concrete',.02);B(0,-.05,5.45,8.1,.6,.28,'#ffffff',bevel=.04);roof(O,7.6,5.2,5.6,1.5,'#4f7fc4',.35,True,0.,2.6)
    B(0,-.55,0,4.0,1.5,.16,'#eadfc6','concrete',.03);B(0,-.35,.16,3.5,1.1,.16,'#eadfc6','concrete',.03)
    for q in(-1.45,1.45):O.cyl(q,-.62,.3,.17,2.35,'#ffffff',n=20);O.box(q,-.62,.3,.46,.46,.12,'#ffffff',bevel=.03)
    B(0,-.55,2.65,3.7,.9,.22,'#ffffff',bevel=.04);B(0,-.02,.32,1.5,.10,2.15,'#6b3f2a','wood',.03);[B(q*.36,-.09,.36,.66,.05,2.05,'#9a5a34','wood',.03) for q in(-1,1)];[O.ball(q*.09,-.15,1.35,.045,'#ffcf3a',sub=2) for q in(-1,1)]
    for x_ in(-2.7,2.7):window(O,x_,1.0,.9,1.5,'#4f7fc4');window(O,x_,3.55,.9,1.4,'#4f7fc4',box=False)
    O.cyl(0,2.6,7.0,.05,2.2,'#cfd6e2',n=10);K.ring([[(8.65+i*.2,10.6+.07*math.sin(i*.9),z) for i in range(8)]+[(8.65+i*.2,10.63+.07*math.sin(i*.9),z) for i in range(7,-1,-1)] for z in(8.3,8.7,9.1)],'#e5383b','cloth')
    for i,(a,b) in enumerate(((-6.4,8.6),(3.0,9.6),(13.4,6.6),(-12.6,8.6))):K.cyl(a,b,.0,.42,.05,'#7a5a42',n=22);tree(K,a,b,1.,i+3,h=2.1)
    [lamp_post(K,a,b,lit=False) for a,b in((-6.6,-.6),(6.0,-.4),(12.6,2.0),(-12.8,2.6))]
    [bollard(K,-13+i*2.0,-6.4) for i in range(14)]
    bunting(K,(-12.5,8.6,5.),(-6.3,8.8,5.4),.5,18,1);bunting(K,(-6.6,-.6,3.3),(-6.4,8.6,4.2),.5,22,2)
    [K.box(a,b,0,1.5,.55,.42,'#c97050','plaster',.04) for a,b in((-11,5.6),(13.2,3.9))];flowers(K,-22,-14,-4,7,90,3) if False else None
    for sg in(-1,1):
        for j in range(2):house(K,sg*23.5,-1+j*8.,-sg*PI/2,7.4,5,3-j,seed=30+j+sg,balcony=False)
    [house(K,-21+i*8.4,-17,PI,7,5,2+(i%2),seed=i+4,balcony=False) for i in range(6)];[tree(K,-17+i*6.9,-12.8,1.15,i+20) for i in range(6)]
    far_town(K,44,18);hills(K,64,13);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-22,42,24),3.2),((9,50,31),4.2),((32,36,22),2.8),((-46,8,25),3.2),((10,-46,26),3.6),((-20,-44,22),3.)))];return K

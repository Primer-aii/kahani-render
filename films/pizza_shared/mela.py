"""MELA: the summer fair on a green hill. Lane for the big wheel along x at y=3 (free from x=-16 to 17), race track of light sand along y -1.2..1.2. Tents and stalls behind at y 8..10, river at x 17.5..30 (blue), bandstand, haystacks at (-6,-2.4).
Camera from y=-7 toward +y. The wheel, the table, people and the finish are loose."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=30
def tamboo(K,x,y,r,c1,c2,h=2.2):
    n=16
    for i in range(n):
        a,b=i*2*PI/n,(i+1)*2*PI/n;c=c1 if i%2 else c2;p=lambda q,R,z:(x+math.cos(q)*R,y+math.sin(q)*R,z);K.quads([p(a,r,0),p(b,r,0),p(b,r,h),p(a,r,h)],[(0,1,2,3)],c);K.quads([p(a,r*1.12,h-.12),p(b,r*1.12,h-.12),p(b,.06,h+1.5*r**.5),p(a,.06,h+1.5*r**.5)],[(0,1,2,3)],c)
    K.box(x,y-r*.98,0,.9,.12,1.7,'#4a3a66',bevel=.02);K.cyl(x,y,h+1.5*r**.5,.03,.7,'#ffffff',n=8);K.box(x+.24,y,h+1.5*r**.5+.42,.46,.03,.26,c1,bevel=0)
def dukan(K,x,y,col,kind):
    O=On(K,(x,y,0),0);O.box(0,0,0,2.3,.9,.80,'#c98a4a','wood',.03);O.box(0,0,.80,2.4,1.,.06,'#fff6e6',bevel=.02);[O.box(-.9+i*.6,-.47,.12,.52,.03,.54,col if i%2 else '#fff1d6',bevel=.02) for i in range(4)];[O.cyl(a*1.16,b*.45,0,.045,2.35,'#ffffff',n=10) for a in(-1,1) for b in(-1,1)];awning(O,0,2.45,2.7,1.5,col,y=.5)
    for i in range(5):
        if kind==0:O.cyl(-.8+i*.4,0,.86,.012,.30,'#fff6e6',n=6);O.ball(-.8+i*.4,0,1.30,.20,('#ff9fd0','#9fdcff')[i%2],sub=3,rough=.08)
        elif kind==1:O.ball(-.8+i*.4,0,1.0,.13,('#e5383b','#ff9f43','#7bc950')[i%3],sub=3)
        else:O.box(-.8+i*.4,0,.86,.26,.22,.30,('#ffc21a','#e5383b','#2f7dc0')[i%3],bevel=.03)
def build():
    K=Kit();B=K.box;grass_ground(K,150,'#6cc93a');B(0,0,0,44,2.6,.014,'#f0d9a0','paver',0);[B(0,q*1.34,0,34,.10,.05,'#ffffff',bevel=.01) for q in(-1,1)]
    B(24.5,0,.004,13.,70,.02,'#3f9fe0','flat',0);[B(18.0+ (i%5)*2.4+.6*math.sin(i),-16+i*1.5,.026,1.5,.10,.006,'#cfeeff',bevel=0) for i in range(24)];B(17.9,0,.0,.7,70,.05,'#e8d9a8','flat',.01)
    for i,(x,y,r,c1,c2) in enumerate(((-13.5,11.5,2.4,'#e5383b','#ffffff'),(-7.2,13.0,2.9,'#2f7de0','#ffd23a'),(7.2,12.6,2.7,'#e5383b','#ffd23a'),(13.0,11.6,2.2,'#2f9e8f','#ffffff'),(0,15.5,3.4,'#ff8a2a','#ffffff'))):tamboo(K,x,y,r,c1,c2)
    [dukan(K,x,8.4,c,k) for x,c,k in((-10.2,'#ff6f91',0),(-3.6,'#2f9e8f',1),(3.4,'#ffc21a',2),(10.2,'#e5383b',1))]
    for i in range(6):K.cyl(-15+i*6,6.4,0,.07,4.4,'#ffffff',n=12);K.ball(-15+i*6,6.4,4.45,.13,'#ffcf3a',sub=3)
    [bunting(K,(-15+i*6,6.4,4.3),(-9+i*6,6.4,4.3),.7,16,i) for i in range(5)]
    hedge(K,-22,18.5,16,18.5,1.);[tree(K,x,20+(i%2)*1.6,1.35,i+4) for i,x in enumerate((-21,-15.5,-9,-3,3.5,9.5,15))];[tree(K,-19.5,-6+i*6.,1.2,i+12) for i in range(3)]
    fence(K,-18,-9.4,16,-9.4,'#ffffff',.95);[tree(K,-15+i*6.2,-12.5-(i%2)*1.5,1.3,i+30) for i in range(5)];grass(K,-16,16,-6,-2,700,3);flowers(K,-16,16,5.0,6.2,90);flowers(K,-16,16,-4.5,-2.5,60,4)
    [house(K,34+(i%2)*3,-22+i*9,-PI/2,6.6,5,2,seed=i+1,balcony=False) for i in range(5)];far_town(K,46,14);hills(K,64,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,44,22),3.6),((14,50,27),4.4),((36,30,20),3.),((-48,8,24),3.4),((6,-48,24),3.6),((-26,-44,20),3.)))];return K

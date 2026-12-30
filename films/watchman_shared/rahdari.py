"""RAHDARI: third-floor corridor of an old building, wall at y=1.2 with an OPEN doorway at x=0 (1.0 wide, 2.05 high, dark hole behind; the loose door leaf hinges at (.5,1.25)).
Closed doors at x=-2.7 and 2.7, stairs going down on the left (x<-4), wall lamps. People stand at y -.6..0.7. Camera from y=-3.2 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.9,.92,1.);SPP=40
SPOTS=[(0,-.2,0)]
def build():
    K=Kit();B=K.box;h=2.9;LO,UP='#8a5560','#ecd3a4'
    for i in range(24):
        for j in range(14):B(-6+i*.52,-4.6+j*.52,-.02,.51,.51,.03,('#e4d2b4','#7f97a0')[(i+j)%2],'tile',0)
    def wall(x0,x1,z0=0.):
        for a,b,c in((0,1.05,LO),(1.05,h,UP)):
            u=max(z0,a)
            if b>u:B((x0+x1)/2,1.30,u,x1-x0,.20,b-u,c,'plaster',0)
    wall(-6.2,-.55);wall(.55,6.2);wall(-.55,.55,2.08);[B(q*3.38,1.18,1.0,5.6,.05,.09,'#f7ead0',bevel=.01) for q in(-1,1)];[B(q*3.38,1.18,0,5.6,.05,.15,'#6b3f48',bevel=.01) for q in(-1,1)]
    [B(q*.60,1.22,0,.13,.30,2.16,'#f7ead0','wood',.02) for q in(-1,1)];B(0,1.22,2.07,1.33,.30,.13,'#f7ead0','wood',.02);B(0,1.9,-.01,1.3,1.2,.02,'#1a1030',bevel=0);B(0,2.4,0,1.5,.05,2.3,'#120a24',bevel=0);[B(q*.70,1.8,0,.05,1.1,2.3,'#120a24',bevel=0) for q in(-1,1)];B(0,1.8,2.2,1.5,1.1,.05,'#120a24',bevel=0)
    for x,c in((-2.7,'#3f8f7a'),(2.7,'#c8643c')):door(On(K,(x,1.20,0),0),0,col=c);K.cyl(x+.0,1.03,1.62,.10,.03,'#ffcf3a',axis='y',n=20);B(x,-.0+.80,.01,.80,.40,.02,'#a8713f','cloth',.01)
    for x in(-1.45,1.45,4.2):K.cyl(x,1.15,1.90,.05,.10,'#ffcf3a',axis='y',n=12);K.lathe(x,1.02,1.86,[(.06,0),(.13,.20)],'#fff1c9',em=1.0,n=20);K.lamp((x,.80,2.0),7.)
    poster(K,-1.47,1.185,1.18,.42,.50,'pahad');B(1.9-.35,.92,0,.30,.30,.42,'#c8643c',bevel=.05) if False else None;K.cyl(1.55,.90,0,.17,.32,'#c8643c',n=20,r2=.21);bush(K,1.55,.90,.46,3)
    B(-6.2,-1.,0,.2,6.,h,UP,'plaster',0);[B(-4.45-i*.28,.35,-.02-.17*i,.30,1.5,.10,'#c98a4a','wood',.01) for i in range(6)];[K.tube([(-4.2-i*.30,-.45,-.1),(-4.2-i*.30,-.45,.85-.0*i)],.022,'#5a3524',7) for i in range(6)];K.tube([(-4.15,-.45,.86),(-5.9,-.45,.86)],.035,'#5a3524',8)
    B(0,-1.5,h,12.6,6.,.14,'#fbf4e6','plaster',0);[K.tube([(-6+i*4.,1.12,2.6),(-2+i*4.,1.12,2.6)],.035,'#8d98ad',8) for i in range(3)];K.lamp((0,-1.8,2.5),11);K.lamp((-3.4,-.6,2.5),8);K.lamp((3.4,-.6,2.5),8);return K

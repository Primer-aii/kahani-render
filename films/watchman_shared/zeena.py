"""ZEENA: the stairs inside the old clock tower. Stone steps go up from x=-4.2 (z=0) to x=4.2 (z=5.2): 26 steps, rise .20, run .323, y 0..1.5. Brick wall behind at y=1.6 with narrow windows and huge old brass gears.
A person on the stairs stands at z=.20*floor((x+4.2)/.323+1). Camera from y=-4 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.8,.86,1.);SPP=40
SPOTS=[(-2.5,-1,1.),(0,-1,2.6),(2.5,-1,4.2)]
def gear(K,x,y,z,r,n,c):
    K.cyl(x,y,z,r,.10,c,axis='y',n=36);K.cyl(x,y-.05,z,r*.72,.08,'#3a2a3a',axis='y',n=30);K.cyl(x,y-.09,z,r*.20,.10,c,axis='y',n=20)
    for i in range(n):a=i*2*PI/n;K.box(x+math.cos(a)*r*1.05,y,z+math.sin(a)*r*1.05-r*.07,r*.16,.10,r*.16,c,bevel=.012,ry=-a)
    for i in range(5):a=i*2*PI/5;K.tube([(x,y-.09,z),(x+math.cos(a)*r*.78,y-.09,z+math.sin(a)*r*.78)],r*.055,c,7)
def build():
    K=Kit();B=K.box;B(0,1.75,-1.2,12,.30,10.2,'#b06a4e','brick',0)
    for i in range(26):x=-4.2+i*.323;z=(i+1)*.20;B(x+.16,.75,z-1.6,.33,1.55,1.6,'#b9ab9c','concrete',.015);B(x+.16,.75,z-.004,.34,1.58,.03,'#d6c9b6','concrete',.012)
    for x,z in((-3.,3.0),(.2,5.1),(3.1,7.0)):B(x,1.62,z,.62,.10,1.30,'#d6c9b6','plaster',.03);B(x,1.56,z+.10,.42,.05,1.08,'#8fc3e6',bevel=0,em=.77);B(x,1.52,z+.10,.04,.05,1.08,'#5a4a4a',bevel=0)
    for x,z,r,n,c in((-1.5,3.6,.85,14,'#c98a3a'),(-.35,2.7,.50,10,'#e0a54a'),(1.7,5.3,.95,16,'#c98a3a'),(2.75,4.55,.42,9,'#e0a54a'),(-3.9,2.1,.55,11,'#b8783a')):gear(K,x,1.50,z,r,n,c)
    K.tube([(-4.6,-.02,.95),(4.6,-.02,6.62)],.045,'#5a3524',9,'wood');[K.tube([(-4.0+i*.97,-.02,.32+i*.60),(-4.0+i*.97,-.02,1.32+i*.60)],.022,'#4a4458',7) for i in range(9)]
    [K.tube([(x,1.35,z),(x,1.35,z+2.6)],.02,'#cbb08a',5) for x,z in((-2.4,3.6),(.9,4.6))];K.lamp((-2.6,-1.4,2.8),12,(1,.9,.75));K.lamp((.2,-1.4,4.4),12,(1,.9,.75));K.lamp((2.8,-1.4,5.9),12,(1,.9,.75));return K

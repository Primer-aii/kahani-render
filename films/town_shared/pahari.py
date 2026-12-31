"""PAHARI: the hill above the town. Grass, a sand path coming up from the front right (x 5,y -7) to the door of the old mill. Mill: round stone tower at (-2.6,4.6), r 2.0, door toward -y at (-2.6,2.62), loose sails centre (-2.6,2.35,5.6). Town far below on the right side and behind. Camera from y=-7 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=30
def build():
    K=Kit();B=K.box;K.box(0,0,-.30,46,34,.30,'#6cc93a','asphalt',0)
    P=[(6.5,-9.),(5.6,-6.4),(3.6,-4.0),(1.0,-1.6),(-1.2,.4),(-2.6,2.2)]
    for i in range(46):
        u=i/45*(len(P)-1);j=min(int(u),len(P)-2);f=u-j;x=P[j][0]*(1-f)+P[j+1][0]*f;y=P[j][1]*(1-f)+P[j+1][1]*f;K.cyl(x,y,.004+.0004*(i%3),.72,.006,'#ecd29c',n=22)
    X,Y=-2.6,4.6;K.lathe(X,Y,0,[(2.15,0),(2.05,.5),(1.72,4.6),(1.70,5.2)],'#efe0c4',n=40);r=random.Random(4)
    for i in range(60):
        a=PI+r.uniform(.15,PI-.15);z=r.uniform(.3,4.8);R=2.09-.36*(z/5.);B(X+math.cos(a)*R,Y+math.sin(a)*R,z,.34,.10,.18,('#d9c6a4','#cdb893','#e6d5b4')[i%3],bevel=.03,rz=a+PI/2)
    K.lathe(X,Y,5.2,[(2.0,0),(1.4,.9),(.25,1.9),(.0,2.0)],'#8a4a3a',n=40);B(X,Y-2.08,0,1.35,.30,2.30,'#c9a878','plaster',.04);B(X,Y-2.22,0,1.05,.06,2.08,'#1a1030',bevel=0)
    [B(X+q,Y-2.0,3.0,.62,.18,.72,'#33405e',bevel=.03) for q in(-.0,)];B(X,Y-2.10,2.92,.80,.10,.08,'#ffffff',bevel=.01)
    K.cyl(X,Y-1.2,5.6,.16,1.0,'#6b4a30',axis='y',n=16) if False else K.tube([(X,Y-1.0,5.6),(X,Y-2.2,5.6)],.13,'#6b4a30',10)
    [tree(K,a,b,s,i+3) for i,(a,b,s) in enumerate(((-9,6,1.3),(5.4,7.4,1.2),(-11,-2,1.1),(9.5,3.0,1.15)))];fence(K,1.2,6.4,9.5,6.4,'#d9a566',.8,True);grass(K,-14,12,-6,6,900,3);flowers(K,-13,-4.5,-4,3,70);flowers(K,3.5,11,.5,5.5,70,5)
    B(5.2,3.0,0,.9,.9,.5,'#c9b48c','concrete',.1)
    _a=K.add;K.add=lambda P,*q,**k:_a(np.asarray(P,float)-[0,0,5.0],*q,**k)
    for i in range(6):[house(K,-26+i*10.5,30+j*9,0,7.5,5,2+(i+j)%2,seed=i*2+j,balcony=False) for j in range(2)]
    K.add=_a
    K.box(0,60,-5.3,300,90,.3,'#7fce5a','asphalt',0);hills(K,66,14);far_town(K,48,20);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,40,21),3.4),((12,46,26),4.2),((32,30,19),2.9),((-40,8,24),3.2),((6,-46,24),3.6)))];return K

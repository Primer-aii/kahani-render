"""CAMGHAR: Mister Crane's camera building at the lowest point of the city: a dark glass tower, front wall at y=4.6, 11 m wide, 12 m high, huge camera-eye sign above the door. The glass front door is a loose prop at (0,4.52,0).
A sunken plaza in front (z=0) with ramps going up left and right (x beyond +-7), lamp posts, small trees. Camera from y=-6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=30
def build():
    K=Kit();B=K.box;B(0,0,-.30,120,120,.30,'#7f86a6','asphalt',0);paving(K,-7,7,-6,4.6,'#b9bdd2',.01);D_='#2b3760'
    B(0,7.6,0,11,6,12,'#34426f','plaster',.05)
    for i in range(7):
        for j in range(5):
            x=-4.5+i*1.5;z=.35+j*2.35
            if abs(x)<1.0 and j==0:continue
            if j==1 and abs(x)<2.0:continue
            B(x,4.56,z,1.32,.10,2.1,'#6f93c9',bevel=.02);B(x,4.50,z+.05,.05,.04,2.0,D_,bevel=0);B(x,4.50,z+1.0,1.32,.04,.05,D_,bevel=0)
    B(0,4.45,2.75,3.6,.30,2.1,'#121a34',bevel=.08);K.cyl(0,4.27,3.80,.86,.10,'#38b6ff',axis='y',n=44);K.cyl(0,4.21,3.80,.70,.08,'#121a34',axis='y',n=40);K.cyl(0,4.16,3.80,.42,.08,'#38b6ff',axis='y',n=36);K.cyl(0,4.11,3.80,.18,.06,'#ffffff',axis='y',n=24)
    B(0,7.5,12,11.4,6.4,.25,D_,bevel=.05);[K.tube([(x,6.,12.2),(x,6.,14.)],.05,D_,7) for x in(-3.,3.4)];[(K.lathe(x,6.,14.,[(.05,0),(.55,.35)],'#cfd4e4',n=20)) for x in(-3.,3.4)]
    [B(q*1.05,4.50,0,.16,.24,2.55,'#cfd4e4',bevel=.02) for q in(-1,1)];B(0,4.50,2.45,2.26,.26,.16,'#cfd4e4',bevel=.02)
    for q in(-1,1):
        [B(q*(7.4+i*.5),-.5,i*.16,.52,11,.18,'#a7abc4','concrete',.01) for i in range(9)];tree(K,q*5.6,2.6,.8,3+q);lamp_post(K,q*3.6,1.2,3.4);[K.cyl(q*2.2,1.0+i*1.5,0,.09,.8,D_,n=16) for i in range(2)]
    [house(K,x,y,yaw,6,4.5,2,seed=i+11,balcony=False) for i,(x,y,yaw) in enumerate(((-14,7.5,0),(14.5,7.8,0),(-15,-9,PI),(14,-10,PI),(-4,-13,PI),(5,-13,PI)))];far_town(K,46,18);hills(K,66,12);return K

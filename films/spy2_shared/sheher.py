"""SHEHER: the city at night from the air, flat ground z=0, houses to 62 m around; the middle (r<9) is free: the Glass Tower (loose, 36 m high, 9 m wide) stands there."""
import math,random
from engine.kit import Kit
from sets.parts import *
from tower import shehr
SKY=(.50,.60,1.);SPP=26
def build():
    K=Kit();K.box(0,0,-.30,240,240,.30,'#4f6a5a','asphalt',0);shehr(K,0.,10.5);K.box(0,0,-.02,17,17,.06,'#8d98b8','paver',.02);[lamp_post(K,x,y) for x in(-7.4,7.4) for y in(-7.4,7.4)];[tree(K,x,y,1.1,i) for i,(x,y) in enumerate(((-7,0),(7,0),(-3.5,-7.5),(3.5,-7.5)))]
    hills(K,98,14,('#4f7f6a','#5a8a74','#46725f'),z=-7);return K

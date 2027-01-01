"""BACCHA: the baby's room, 7.6 m wide. Two open windows in the back wall (y 2.7): left x=-2.5, right x=2.5, each 1.3 wide, z .80..2.35. Dresser in the middle of the back wall (0,2.35), top z .82.
Shelf above it. Star wallpaper, round rug at (0,.1). The crib and the armchair are loose. Camera from y=-3.6 toward +y, under z 2.9."""
import math,random
from engine.kit import Kit
from sets.parts import *
from khol import *
SKY=(.95,.96,1.);SPP=40
SPOTS=[(0,.1,0),(-1.5,-.4,0),(1.6,.8,0)]
def build():
    K=Kit();B=K.box;kamra_khula(K,7.6,5.2,3.05,'#d9a06a','#5f8fc4','#d6e6f5',win=[(-2.5,.80,1.3,1.55),(2.5,.80,1.3,1.55)]);r=random.Random(5)
    for i in range(44):
        x,z=r.uniform(-3.6,3.6),r.uniform(1.25,2.9)
        if abs(abs(x)-2.5)<.95 and z<2.55:continue
        K.ball(x,2.595,z,.045 if i%3==0 else .026,'#ffffff' if i%2 else '#ffd76a',sub=2,sq=(1,.2,1))
    for i in range(20):y,z=r.uniform(-2.,2.4),r.uniform(1.25,2.85);[K.ball(sg*3.79,y,z,.032,'#ffffff',sub=1,sq=(.25,1,1)) for sg in(-1,1)]
    for x in(-2.5,2.5):curtains(K,x,.80,1.5,1.55,2.56,'#ff9f6a')
    B(0,2.36,0,1.7,.46,.80,'#ffffff','wood',.03);B(0,2.34,.80,1.8,.52,.05,'#e0a765','wood',.02);[(B(q*.42,2.115,.08+i*.24,.78,.02,.21,('#bfe0ff','#ffd9a0','#c9e8b0')[i],bevel=.015),K.ball(q*.42,2.09,.185+i*.24,.024,'#ffffff',sub=2)) for q in(-1,1) for i in range(3)]
    desk_lamp(K,-.62,2.34,.85,'#e5533d',8.);shelf(K,.0,2.52,1.86,1.9,7,3,'khilone')
    rug(K,0,.1,1.55,('#fbf1dc','#ff9f6a','#fbf1dc','#5f8fc4'));poster(K,-3.76,.5,1.35,.95,.95,'rocket',PI/2);poster(K,3.76,.6,1.35,.95,.95,'pahad',-PI/2)
    B(3.35,-.6,0,.70,1.3,.95,'#ffe3b3','wood',.03);[B(2.99,-.92+i*.60,.10+j*.27,.02,.52,.23,('#7bc950','#ffb52e','#5f8fc4')[(i+j)%3],bevel=.012) for i in range(2) for j in range(3)];K.ball(3.35,-.3,.95+.17,.17,'#ffd23a',sub=3);B(3.35,-.9,.95,.28,.28,.20,'#e5383b',bevel=.03)
    K.ball(-3.2,1.9,.34,.34,'#c98a5a',sub=4);K.ball(-3.2,1.86,.80,.24,'#c98a5a',sub=4);[K.ball(-3.2+q*.18,1.86,1.00,.09,'#c98a5a',sub=3) for q in(-1,1)];K.ball(-3.2,1.64,.75,.09,'#f0d0a8',sub=3);K.ball(-3.2,1.55,.78,.03,'#33304a',sub=2);[K.ball(-3.2+q*.09,1.655,.87,.028,'#33304a',sub=2) for q in(-1,1)];[K.ball(-3.2+q*.30,1.72,.42,.11,'#c98a5a',sub=3) for q in(-1,1)];[K.ball(-3.2+q*.20,1.50,.13,.13,'#f0d0a8',sub=3) for q in(-1,1)]
    hanging(K,0,.3,2.42,3.05,'#ffd23a',17.);K.lamp((0,-1.6,2.5),17);bagicha(K);return K

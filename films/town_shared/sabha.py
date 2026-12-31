"""SABHA: the meeting hall in the town hall at night, 10 m wide. Big green board at the back (x -2.1..2.1, z 1.15..2.75, y 3.25), small stage z .22 in front of it (y 1.9..3.3). Three rows of benches (y .6, -.6, -1.8) with an aisle at x 0. Camera from y=-4 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.45,.52,.85);SPP=44
SPOTS=[(0,0,0)]
def build():
    K=Kit();B=K.box;room(K,10.,7.4,3.7,'#b9794a','#6b4a7a','#e9d6b8',win=[(-3.8,1.3,1.,1.7),(3.8,1.3,1.,1.7)])
    B(0,2.75,0,6.4,1.7,.22,'#9a5f38','wood',.03);B(0,3.42,1.02,4.7,.08,1.9,'#e0a13c','wood',.04);B(0,3.37,1.12,4.4,.03,1.70,'#23694e',bevel=0)
    [curtains(K,x,1.3,1.,1.7,3.62,'#8e3f5a') for x in(-3.8,3.8)]
    for y in(.5,-.75,-2.0):
        for q in(-1,1):B(q*2.45,y,.38,3.7,.42,.07,'#c98a4a','wood',.02);B(q*2.45,y-.22,.55,3.7,.06,.34,'#c98a4a','wood',.02);[B(q*2.45+a*1.6,y,0,.09,.40,.38,'#8a5a3c','wood',.01) for a in(-1,0,1)]
    B(2.75,2.75,.22,.62,.46,1.0,'#8a4a2c','wood',.03);B(2.75,2.72,1.22,.74,.58,.05,'#b06a3a','wood',.02)
    for x in(-2.6,0,2.6):K.tube([(x,.2,3.7),(x,.2,2.95)],.014,'#33304a',5);K.lathe(x,.2,2.70,[(.34,0),(.28,.12),(.05,.26)],'#ffcf3a',n=26);K.ball(x,.2,2.72,.13,'#fff3c4',sub=3,em=1.3);K.lamp((x,.2,2.5),34,(1.,.88,.68))
    K.lamp((0,1.9,2.9),40,(1.,.88,.66));poster(K,-4.94,.6,1.5,.9,1.1,'pahad',PI/2);poster(K,4.94,.6,1.5,.9,1.1,'pahad',-PI/2);B(0,8,-.3,22,8,.3,'#4f8f4a','asphalt',0);return K

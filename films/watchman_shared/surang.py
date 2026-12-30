"""SURANG: brick tunnel under the old town. One huge old green water pipe along x at y=.9, centre z=1.25, radius .62, with flanges and a valve wheel at x=1.9. The crack is at x=0 on its front side (0,.28,1.25). Walkway z=0 at y -2.5..0. Camera from y=-3.6 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.8,.86,1.);SPP=40
SPOTS=[(0,-1,0)]
def build():
    K=Kit();B=K.box;B(0,2.4,-.6,14,.30,4.6,'#a5644c','brick',0);B(0,0,-.12,14,6,.12,'#8d8397','concrete',0)
    for i in range(15):a=i/14*PI*.5;B(0,2.3-1.35*(1-math.cos(a))*2.,2.4+1.2*math.sin(a),14,.42,.24,('#a5644c','#b5725a')[i%2],'brick',0)
    K.cyl(-7,.9,1.25,.62,14,'#4d8f7a',axis='x',n=44) if False else K.tube([(-7,.9,1.25),(-3,.9,1.25),(3,.9,1.25),(7,.9,1.25)],.62,'#4d8f7a',40)
    for x in(-4.6,-2.2,2.6,5.0):K.tube([(x-.10,.9,1.25),(x+.10,.9,1.25)],.74,'#3f7a68',40);[K.ball(x-.12,.9-.68*math.cos(a),1.25+.68*math.sin(a),.05,'#cfd6e2',sub=2) for a in [j*PI/6 for j in range(12)]]
    for x in(-3.4,-.9,1.4,3.8):B(x,.9,0,.34,1.0,.62,'#8d8397','concrete',.03)
    K.tube([(1.9,.9,1.8),(1.9,.9,2.15)],.05,'#cfd6e2',8);K.tube([(1.9+.32*math.cos(a),.9+.32*math.sin(a),2.18) for a in [j*PI/10 for j in range(21)]],.035,'#e5383b',8);[K.tube([(1.9,.9,2.18),(1.9+.32*math.cos(a),.9+.32*math.sin(a),2.18)],.022,'#e5383b',6) for a in(0,PI/2,PI,3*PI/2)]
    [(B(x,2.2,2.35,.22,.10,.30,'#33304a',bevel=.03),K.ball(x,2.08,2.42,.10,'#ffd98a',sub=3,em=1.4),K.lamp((x,1.2,2.35),9,(1,.85,.6))) for x in(-3.2,0.,3.2)];K.lamp((0,-2.2,2.4),14,(.9,.92,1.));return K

"""STUDIO: television news studio, 9 m wide. Desk across (0,.55), top z=.66; people stand behind it at (x,1.25). Big screen on the back wall: centre (0,2.86,1.95), 3.4 x 1.55 (corners x +-1.7, z 1.18..2.73);
two side screens at x=-3.0 and 3.0 (1.5 x 1.1, z 1.35..2.45). Camera from y=-3.6 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
SKY=(.9,.95,1.);SPP=40
SPOTS=[(0,-1,0)]
def build():
    K=Kit();B=K.box;B(0,-.4,3.6,10,7.4,.15,'#16244f','plaster',0);B(0,0,-.12,10,10,.12,'#2a4a8f','tile',0);[K.cyl(0,.3,.002+.004*i,3.2-.7*i,.006,c,n=60) for i,c in enumerate(('#3f7de0','#dff1ff','#2f5fc0'))];B(0,3.1,0,10,.2,3.6,'#24407f','plaster',0);[B(q*4.8,-.5,0,.2,7.4,3.6,'#24407f','plaster',0) for q in(-1,1)]
    [B(-4.5+i*.5,2.98,.0,.10,.06,3.5,('#3f7de0','#335fb5')[i%2],bevel=.02) for i in range(19)];B(0,2.95,.96,9.6,.08,.10,'#6fd8ff',bevel=.02,em=.9);B(0,2.95,3.05,9.6,.08,.10,'#ff5a6e',bevel=.02,em=.8)
    B(0,2.92,1.08,3.7,.10,1.78,'#12182e',bevel=.03);B(0,2.865,1.18,3.4,.01,1.55,'#1f3f86',bevel=0,em=.25);[(B(q*3.0,2.92,1.27,1.68,.10,1.27,'#12182e',bevel=.03),B(q*3.0,2.865,1.35,1.5,.01,1.1,'#1f3f86',bevel=0,em=.25)) for q in(-1,1)]
    B(0,.55,0,3.6,.60,.60,'#e8ecf8',bevel=.05);B(0,.55,.60,3.9,.80,.06,'#ffffff',bevel=.025);B(0,.235,.12,3.3,.02,.38,'#d1335b',bevel=.01);[B(x,.22,.20,.28,.02,.22,'#ffffff',bevel=.01) for x in(-1.2,1.2)];B(0,.232,.06,3.5,.02,.035,'#6fd8ff',bevel=0,em=.9);[K.cyl(x,.45,.66,.045,.13,'#6fd8ff',n=16) for x in(-1.35,1.45)];[B(x,.50,.662,.34,.24,.012,'#ffffff',bevel=0) for x in(-.75,.55)]
    [(K.tube([(x,-1.2,3.6),(x,-1.2,3.2)],.02,'#12182e',6),K.lathe(x,-1.2,3.0,[(.20,0),(.12,.24)],'#12182e',n=18),K.cyl(x,-1.2,2.985,.17,.02,'#fff6dc',n=18,em=1.4)) for x in(-2.6,-.9,.9,2.6)];[K.lamp((x,-1.2,2.9),22,(1,.96,.9)) for x in(-2.6,-.9,.9,2.6)];K.lamp((0,1.9,3.1),14,(.7,.85,1.));K.lamp((0,-3.,2.4),16,(1,.97,.93));return K

"""HOSPITAL: bright room, 7 m wide. Baby bed in the middle at (0,.75): white mattress 1.5 x .85, top z=.70. Door on the RIGHT wall at y=.4 (loose). Window x=-1.9. People stand at y -.1 or 1.5. Camera from y=-3.6 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.95,.98,1.);SPP=40
SPOTS=[(1.4,.4,0)]
def build():
    K=Kit();B=K.box;room(K,7.,5.4,3.1,'#cfe3ea','#6fc3c9','#f2fbff',ftex='tile',win=[(-1.9,1.1,1.5,1.35)]);curtains(K,-1.9,1.1,1.5,1.35,2.65,'#ff9fb8')
    B(0,.75,.50,1.5,.85,.20,'#ffffff','cloth',.06);B(0,.75,.42,1.6,.95,.08,'#9fd0e8',bevel=.02);[K.cyl(a*.70,.75+b*.38,0,.035,.42,'#cfd6e2',n=12) for a in(-1,1) for b in(-1,1)];B(0,.75,.30,1.3,.06,.04,'#cfd6e2',bevel=.01);B(-.52,.80,.69,.34,.60,.10,'#bfe4ff','cloth',.05)
    [B(a*.79,.75,.46,.05,.95,.50,'#ffb84d','wood',.02) for a in(-1,)]
    B(1.95,2.35,0,1.1,.5,.80,'#ffffff',bevel=.03);B(1.95,2.35,.80,1.2,.6,.05,'#9fd0e8',bevel=.02);[B(1.70+i*.5,2.09,.12,.42,.02,.56,'#eaf6fb',bevel=.02) for i in range(2)];K.cyl(1.7,2.3,.85,.09,.20,'#6fc3c9',n=20);[K.ball(1.7+.09*math.cos(i*1.3),2.3+.07*math.sin(i*1.3),1.14+.05*(i%2),.075,('#ff6f91','#ffd23a','#ffffff')[i%3],sub=3) for i in range(6)];B(2.25,2.3,.85,.26,.20,.18,'#ff9fb8',bevel=.02)
    poster(K,.55,2.68,1.45,.70,.85,'pahad');B(0.0,2.66,2.45,.9,.03,.34,'#ffffff',bevel=.02);B(0,2.635,2.57,.24,.02,.08,'#e5383b',bevel=0);B(0,2.635,2.49,.08,.02,.24,'#e5383b',bevel=0)
    K.tube([(-2.9,1.9,0),(-2.9,1.9,1.9),(-2.7,1.9,1.9)],.02,'#cfd6e2',8);B(-2.7,1.9,1.55,.14,.06,.26,'#bfe4ff',bevel=.03);[K.ball(-1.0+i*.5,2.1+.1*(i%2),2.62,.10,('#ff9fb8','#ffd23a','#8fd0ff')[i%3],sub=3) for i in range(3)]
    hanging(K,0,.6,2.5,3.1,'#ffffff',18.);K.lamp((0,-1.8,2.6),18);return K

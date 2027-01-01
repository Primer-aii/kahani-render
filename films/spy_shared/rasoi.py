"""RASOI: the free kitchen wall. Same colours as GHAR. Back wall front at y 1.10; free white lower wall x -2.9..-.5 (here the baby draws, z .05..1.15). Fridge at x=-3.7, counter with jars from x .1 to 1.5, armchair spot (2.3,.3). Camera from y=-4 toward +y."""
import math
from engine.kit import Kit
from sets.parts import *
from khol import *
SKY=(1.,.97,.92);SPP=40
SPOTS=[(-1.7,0,0)]
def build():
    K=Kit();B=K.box;kamra_khula(K,9.4,2.2,3.0,'#e8dcc6','#fbf1d8','#f7e2b2',ftex='tile',win=[(2.55,1.25,1.2,1.2)],split=1.24,gaps=());curtains(K,2.55,1.25,1.2,1.2,1.08,'#e5533d')
    [B(x,1.085,1.27,.44,.02,.19,('#3aa88a','#2f9678','#45b596')[i%3],bevel=.008) for i,x in enumerate(np.arange(-4.5,4.6,.46)) if not 1.8<x<3.3]
    B(-3.75,.72,0,.92,.72,2.05,'#7fd0c8',bevel=.09);B(-3.75,.34,1.30,.88,.03,.02,'#4aa79c',bevel=0);[B(-3.40,.31,z,.05,.07,h,'#ffffff',bevel=.02) for z,h in((.55,.55),(1.42,.40))];[B(-3.75+a,.345,b,.18,.012,.15,c,bevel=0) for a,b,c in((-.10,1.62,'#ffffff'),(-.20,.90,'#ffe08a'),(.08,1.02,'#ffb3c1'))]
    B(.75,.80,0,1.4,.58,.80,'#f4c65a','wood',.02);B(.75,.78,.80,1.5,.66,.06,'#fbf6ea',bevel=.02);[(B(.42+i*.66,.49,.10,.60,.03,.62,'#e8b13f','wood',.015),K.ball(.62+i*.25,.455,.60,.026,'#ffffff',sub=2)) for i in range(2)];K.lathe(.45,.80,.86,[(.12,0),(.14,.03),(.13,.16),(.05,.20),(.03,.23)],'#cfd6e2',n=24);[K.cyl(.85+i*.24,.86,.86,.08,.20+.04*(i%2),c,n=18,bevel=.015) for i,c in enumerate(('#e5383b','#ffb52e','#7bc950'))]
    shelf(K,.75,1.0,1.80,1.5,6,4);wall_clock(K,-1.7,1.07,2.2,.22);B(0,4,-.3,14,5,.3,'#6cc93a','asphalt',0);tree(K,2.9,4.6,.8,2);house(K,1.5,7.5,0,6,4,2,seed=3,balcony=False)
    hanging(K,-1.7,-.5,2.5,3.0,'#e5533d',18.);hanging(K,1.6,-.5,2.5,3.0,'#2f8a5a',14.);K.lamp((0,-1.8,2.6),20);return K

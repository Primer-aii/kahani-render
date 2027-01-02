"""GALI: the long hallway of the house, 10 m wide as seen, 2.4 m deep. Back wall y 1.2. Openings in it: left x=-3.4 (kitchen), right x=3.4 (living room), each 1.2 wide, 2.1 high; closed baby-room door in the middle x=0. Floor free from y -1.6 to 1.0.
Photos on the wall at x=-1.7 and 1.7. Camera from y=-4 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
from khol import *
SKY=(1.,.96,.9);SPP=40
SPOTS=[(0,-.2,0)]
def build():
    K=Kit();B=K.box;kamra_khula(K,10.4,2.2,3.0,'#c98a52','#b5566a','#f6dfc0',gaps=[(-3.4,1.2,2.12),(3.4,1.2,2.12)])
    O=On(K,(0,1.10,0),0);O.box(0,0,0,1.06,.10,2.16,'#ffffff','wood',.02);O.box(0,-.04,0,.90,.06,2.06,'#5f8fc4','wood',.02);[O.box(0,-.08,z,.62,.02,h,'#7fabdb',bevel=.02) for z,h in((.22,.62),(1.06,.76))];O.ball(-.36,-.12,1.02,.05,'#ffd23a',sub=3);[O.ball(x,-.10,1.92-.02*abs(x)*10,.035,c,sub=2) for x,c in((-.2,'#ffd23a'),(0,'#ffffff'),(.2,'#ffd23a'))]
    for x,c,l in((-3.4,'#2f8f76','#f7e2b2'),(3.4,'#7a5bb0','#f3cfc0')):
        B(x,3.3,0,3.,.1,3.,l,'plaster',0);B(x,2.2,-.02,3.,2.4,.03,'#d9b48a','wood',0);[B(x+q*1.45,2.34,0,.1,1.9,3.,l,'plaster',0) for q in(-1,1)];B(x,2.2,3.,3.,2.4,.1,'#fbf4e6',bevel=0);K.lamp((x,2.0,2.5),12)
    B(-3.55,3.0,0,1.3,.5,.85,'#f4c65a','wood',.02);B(-3.55,3.0,.85,1.4,.56,.05,'#fbf6ea',bevel=.01);B(3.5,3.0,0,1.5,.5,.9,'#a8713f','wood',.03);K.ball(3.3,3.0,1.1,.2,'#57b53a',sub=3,rough=.1)
    for x,a in((-1.75,'pahad'),(1.75,'phal')):poster(K,x,1.08,1.45,.72,.78,a)
    [(K.cyl(x,1.05,2.18,.05,.10,'#ffcf3a',axis='y',n=12),K.lathe(x,.93,2.14,[(.06,0),(.13,.20)],'#fff1c9',em=1.0,n=20),K.lamp((x,.72,2.3),8.)) for x in(-1.0,1.0)]
    K.lamp((-3.,-1.2,2.6),10);K.lamp((3.,-1.2,2.6),10);K.lamp((0,-1.8,2.6),10);return K

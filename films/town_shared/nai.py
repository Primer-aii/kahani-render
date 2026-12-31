"""NAI: the barber's shop, 6.4 m wide. Mirror wall at the back (y 2.5) with a shelf z .86; the loose barber's chair stands at (0,.55). Red-white pole left of the door. Camera from y=-3.2 toward +y, under z 2.9."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(1.,.97,.93);SPP=40
SPOTS=[(0,0,0)]
def build():
    K=Kit();B=K.box;room(K,6.4,5.2,3.05,'#e9e2f0','#d1495b','#fff0dc',ftex='tile')
    for x in(-1.7,0,1.7):
        B(x,2.56,1.0,1.36,.06,1.42,'#e0a13c','wood',.03);B(x,2.53,1.06,1.22,.02,1.30,'#cfeaf6',bevel=0,em=.08);B(x-.30,2.515,1.25,.10,.006,.9,'#eefaff',bevel=0,ry=.35);B(x-.10,2.515,1.25,.04,.006,.9,'#eefaff',bevel=0,ry=.35);[K.ball(x+q*.62,2.50,1.15+j*.27,.05,'#fff3c4',sub=2,em=1.2) for q in(-1,1) for j in range(5)]
    B(0,2.38,.78,5.4,.42,.07,'#ffffff',bevel=.02);B(0,2.42,0,5.3,.34,.78,'#8fd0c8','wood',.03);[B(-2.3+i*.92,2.24,.10,.80,.03,.58,'#ffffff',bevel=.02) for i in range(6)]
    r=random.Random(2)
    for i in range(13):
        x=-2.5+i*.41
        if abs(x)<.32:continue
        K.cyl(x,2.36,.85,.05,.14+.10*(i%3)*.6,('#e5383b','#ffc21a','#2f7de0','#7bc950','#ff8fa3')[i%5],n=16,bevel=.01);K.cyl(x,2.36,.99+.10*(i%3)*.6,.022,.05,'#33304a',n=10)
    for x in(-2.75,2.75):
        K.cyl(x,1.9,.55,.13,1.25,'#ffffff',n=22);[K.tube([(x+.135*math.cos(a+b),1.9+.135*math.sin(a+b),.60+b*.19) for b in np.linspace(0,6.1,30)],.030,c,6) for a,c in((0,'#e5383b'),(PI,'#2f6fe0'))];K.ball(x,1.9,1.90,.15,'#ffffff',sub=3,em=.6);K.cyl(x,1.9,.42,.17,.13,'#e0a13c',n=22)
    poster(K,-3.14,.4,1.4,.8,1.,'phal',PI/2);[chair(K,2.55,-.4+i*.75,PI/2,'#d1495b') for i in range(2)];hanging(K,-1.2,.3,2.3,3.05,'#e5383b',16.);hanging(K,1.2,.3,2.3,3.05,'#e5383b',16.);K.lamp((0,-1.6,2.6),20);return K

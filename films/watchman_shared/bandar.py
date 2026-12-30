"""BANDAR: small harbour. Wooden pier along x at y -1.6..1.8 (z=0), blue water around (z=-.55), red-white fishing boat behind at (-2.4,3.5), crates and nets at (3.4,1.0),
lighthouse far right, town and hills behind. Camera from y=-5 toward +y."""
import math,random
from engine.kit import Kit
from sets.parts import *
SKY=(.62,.76,1.);SPP=32
SPOTS=[(0,0,0)]
def crate(K,x,y,z,s=.5,yaw=0.):
    O=On(K,(x,y,z),yaw);O.box(0,0,0,s,s*.8,s*.62,'#d9984f','wood',.015);[O.box(0,-s*.41,s*(.08+.20*i),s*1.02,.02,s*.13,'#b9783a','wood',.006) for i in range(3)]
def build():
    K=Kit();B=K.box;r=random.Random(5);B(0,20,-.85,150,90,.30,'#2f86c8','flat',0)
    for i in range(170):x,y=r.uniform(-32,32),r.uniform(-7,42);B(x,y,-.55,r.uniform(.5,1.8),.07,.012,('#6fc0ea','#a8dcf4','#4fa4dc')[i%3],bevel=0)
    for i in range(62):B(-15.5+i*.5,.1,-.10,.47,3.4,.10,('#c98a4a','#bd7f42','#d2955a')[i%3],'wood',.012)
    [B(0,y,-.18,31,.16,.10,'#8a5a3c','wood',.01) for y in(-1.5,1.7)];[K.cyl(-14+i*2.8,y,-1.2,.14,1.5+(.35 if y>0 else 0),'#7a4f34',n=14) for i in range(11) for y in(-1.68,1.88)];[K.cyl(-14+i*2.8,1.88,.30,.155,.10,'#ffffff',n=14) for i in range(11)]
    O=On(K,(-2.4,3.6,-.62),.06)
    sh=lambda P:[(x-2.4,y+3.6,z-.62) for x,y,z in P]
    K.ring([sh(P) for P in([(-1.9,-.55,0),(1.4,-.55,0),(2.1,0,0),(1.4,.55,0),(-1.9,.55,0)],[(-2.1,-.85,.75),(1.6,-.85,.80),(2.75,0,.98),(1.6,.85,.80),(-2.1,.85,.75)])],'#e5383b');K.ring([sh(P) for P in([(-2.12,-.87,.62),(1.61,-.87,.67),(2.78,0,.86),(1.61,.87,.67),(-2.12,.87,.62)],[(-2.16,-.90,.86),(1.64,-.90,.90),(2.86,0,1.06),(1.64,.90,.90),(-2.16,.90,.86)])],'#ffffff')
    O.box(-.75,0,.80,1.35,1.10,.95,'#ffffff','plaster',.05);O.box(-.75,0,1.75,1.60,1.35,.10,'#2f7dc0',bevel=.03);[O.box(-1.1+i*.62,-.56,1.15,.42,.03,.36,'#ffd98a',bevel=.02,em=.5) for i in range(2)];O.tube([(.55,0,.8),(.55,0,3.1)],.05,'#8a5a3c',9);O.tube([(.55,0,3.0),(2.6,0,1.0)],.012,'#33304a',5);O.poly([(.55,2.7),(1.15,2.88),(.55,3.06)],.02,'#ffc21a')
    for x,y,z,s,a in((3.3,1.05,0,.62,.1),(3.95,1.15,0,.60,-.12),(3.6,1.05,.385,.56,.3),(-5.6,1.1,0,.6,.2),(-5.0,1.2,0,.55,-.1),(6.6,1.1,0,.6,0)):crate(K,x,y,z,s,a)
    [K.cyl(5.1+.0*i,1.1,.05+.05*i,.30-.02*(i%2),.05,'#e8d3a0',n=22) for i in range(4)];K.cyl(-3.9,1.2,0,.24,.58,'#2f9e8f',n=20,bevel=.02);[lamp_post(K,x,1.45,2.7) for x in(-7.4,1.6,8.4)];bunting(K,(-7.4,1.45,2.6),(1.6,1.45,2.6),.55,26,3);bunting(K,(1.6,1.45,2.6),(8.4,1.45,2.6),.45,20,6)
    L=On(K,(15.5,24,-.6),0);L.lathe(0,0,0,[(3.4,0),(3.,.8),(0,.9)],'#8d879c');[L.cyl(0,0,.8+i*1.5,1.15-.09*i,1.5,('#ffffff','#e5383b')[i%2],n=26,r2=1.06-.09*i) for i in range(5)];L.cyl(0,0,8.3,.62,1.0,'#fff1c9',n=20,em=1.0);L.lathe(0,0,9.3,[(.95,0),(0,.9)],'#e5383b')
    hills(K,60,9,z=-7,arc=(.15*PI,.85*PI));[house(K,-24+i*6.6,30+(i%2)*2,-.6,6.,4.4,2+(i%2),seed=i+20,balcony=False) for i in range(6)];[tree(K,-20+i*7.,26.5,1.1,i+4) for i in range(5)];B(-6,30,-.72,46,9,.20,'#6cc93a','asphalt',0);[cloud(K,x,40,z,2.,i) for i,(x,z) in enumerate(((-18,14),(4,17),(24,13)))];return K

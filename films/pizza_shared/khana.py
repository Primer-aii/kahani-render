"""KHANA: the dining room of Gino's, 11 m wide. Free lane for walking along y -1.0..0. Four round tables at x=-3.9,-1.3,1.3,3.9 ; y=1.35, top z .62; guests sit behind them at y=2.05, seat z .32, facing the camera.
Camera from y=-4 toward +y, under z=3.2."""
from pizzeria import *
SPOTS=[(0,-.4,0)]
def build():
    K=Kit();room(K,11.,6.,3.4,'#e8d3b0','#2f8f76','#ffe9c0',ftex='tile',win=[(-2.6,1.2,1.5,1.3),(2.6,1.2,1.5,1.3)]);curtains(K,-2.6,1.2,1.5,1.3,2.95,'#e5383b');curtains(K,2.6,1.2,1.5,1.3,2.95,'#e5383b')
    for x in(-3.9,-1.3,1.3,3.9):mez(K,x,1.35,.58);chair(K,x,2.05,0.,'#ffb52e');hanging(K,x,1.2,2.45,3.4,'#e5383b',9.)
    poster(K,0,2.98,1.35,.8,1.0,'phal');wall_clock(K,0,2.98,2.75,.22);poster(K,-4.9,2.98,1.4,.6,.8,'pahad');poster(K,4.9,2.98,1.4,.6,.8,'pahad');bunting(K,(-5.4,2.3,3.2),(5.4,2.3,3.2),.35,34,4,('#e5383b','#ffffff','#2f9e4f'));K.lamp((0,-1.8,2.8),18);return K

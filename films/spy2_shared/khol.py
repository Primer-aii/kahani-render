"""room with open windows (no bars), used by the other places of the spy film"""
import random,math
from sets.parts import *
from sets.parts import _dk
def kamra_khula(K,w,d,h,floor,lo,up,trim='#ffffff',ftex='wood',win=(),split=1.05,ceil='#fbf4e6',gaps=()):
    """like parts.room, but the windows are only frames and gaps=[(x,w,h)] are openings down to the floor"""
    cuts=[(x-a/2,x+a/2,z,z+b,1) for x,z,a,b in win]+[(x-a/2,x+a/2,0,b,0) for x,a,b in gaps];cuts.sort();B=K.box;n=int((d+3.6)/.24)
    B(0,0,-.12,w+.6,d+4,.12,floor,'flat',0)
    if ftex=='wood':
        r=random.Random(4);[B(-w/2+(j+.5)*w/3+(i%2)*.4,-d/2-1.6+i*.24,-.005,w/3-.015,.225,.012,_dk(floor,r.uniform(.90,1.04)),'wood',.0) for i in range(n) for j in range(-1,4)]
    else:B(0,-.8,-.01,w+.5,d+3.6,.014,floor,ftex,0)
    Y=d/2+.10;edge=[-w/2]+[q for c in cuts for q in c[:2]]+[w/2]
    def wall(x0,x1,z0,z1):
        if x1-x0<.01 or z1-z0<.01:return
        for a,b,c in((0,split,lo),(split,h,up)):
            u,v=max(z0,a),min(z1,b)
            if v>u:B((x0+x1)/2,Y,u,x1-x0,.20,v-u,c,'plaster',0)
    for i in range(0,len(edge),2):
        a,b=edge[i],edge[i+1];wall(a,b,0,h)
        if b-a>.02:B((a+b)/2,Y-.115,split-.04,b-a,.05,.09,trim,bevel=.01);B((a+b)/2,Y-.115,0,b-a,.05,.15,trim,bevel=.01)
    for a,b,z0,z1,win_ in cuts:
        wall(a,b,0,z0);wall(a,b,z1,h);W,Z=b-a,z1-z0;m=(a+b)/2;[B(q,Y-.06,z0-(.04 if win_ else 0),.10,.22,Z+.08,trim,bevel=.02) for q in(a,b)];B(m,Y-.06,z1-.03,W+.14,.22,.09,trim,bevel=.02)
        if win_:B(m,Y-.06,z0-.05,W+.14,.22,.09,trim,bevel=.02);B(m,Y-.17,z0-.09,W+.34,.34,.06,trim,bevel=.02)
    for sg in(-1,1):
        for a,b,c in((0,split,lo),(split,h,up)):B(sg*(w/2+.10),-1.,a,.20,d+2.4,b-a,c,'plaster',0)
        B(sg*(w/2-.02),-1.,split-.04,.05,d+2.4,.09,trim,bevel=.01);B(sg*(w/2-.02),-1.,0,.05,d+2.4,.15,trim,bevel=.01)
    B(0,-.8,h,w+.6,d+3.2,.14,ceil,'plaster',0)
def bagicha(K,seed=2):
    """garden and houses behind the windows"""
    K.box(0,9,-.3,30,12,.3,'#4fae3a','asphalt',0);[house(K,-7.5+i*7.4,11.5+(i%2),0,5.8,4,2,seed=seed+i,balcony=False) for i in range(3)];[tree(K,x,y,1.,i+seed) for i,(x,y) in enumerate(((-4.,7.2),(3.9,7.6),(8.5,8.)))];hedge(K,-10,5.6,10,5.6,.7)

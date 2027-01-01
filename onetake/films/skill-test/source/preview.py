"""python preview.py out.jpg width t0 t1 step cols   - contact sheet from the real timeline"""
import sys
from show import *;import art;from brand import mark
from PIL import Image,ImageDraw
def join(*bs):
    o={}
    for i,b in enumerate(bs):
        for k,v in b.freeze(i==1).items():o.setdefault(k,[]).append(v)
    return {k:np.concatenate(v) for k,v in o.items()}
def shot(E,fx,t,word=True):
    d,T,C,(eye,at,fov,bank),st=frame(t);w,s=caption(t) if word else ('',0);return E.render(fx,join(d,C),T.freeze(),(eye,at,fov),st,t,w,s)
if __name__=='__main__':
    out,w=sys.argv[1],int(sys.argv[2]);E=Engine(w,art.load());fx=static()
    ts=[float(x) for x in sys.argv[3].split(',')] if ',' in sys.argv[3] else list(np.arange(float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])));c=int(sys.argv[6]) if len(sys.argv)>6 else 8
    im=Image.new('RGB',(w*min(c,len(ts)),E.H*(-(-len(ts)//c))));D=ImageDraw.Draw(im)
    for i,t in enumerate(ts):
        E.prev=None
        if '-m' in sys.argv:shot(E,fx,t-1/60)
        im.paste(Image.frombytes('RGBA',(w,E.H),mark(shot(E,fx,t),w,E.H)).convert('RGB'),(i%c*w,i//c*E.H));D.text((i%c*w+6,i//c*E.H+4),f'{t:.2f}',fill='yellow',stroke_width=2,stroke_fill='black',font_size=22)
    im.save(out,quality=88)

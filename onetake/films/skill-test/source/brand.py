"""MIKU FILMS watermark: on every frame of every Short, same place, same size.
  from brand import mark;  px = mark(px,w,h)          RGBA bytes in, RGBA bytes out
  python brand.py in.mp4 out.mp4                      stamp a film that was rendered without it (re-encodes the picture, copies the sound)
Top left, under the search bar of the Shorts player, clear of captions (71% down) and of the buttons on the right."""
import sys,pathlib,subprocess as sp,numpy as np
from PIL import Image
LOGO=pathlib.Path(__file__).with_name('miku-films.png')
WIDTH,LEFT,TOP,ALPHA=.27,.045,.095,.88                 # shares of the frame; change here only
_c={}
def logo(w):
    im=Image.open(LOGO).convert('RGBA');k=round(w*WIDTH);a=np.asarray(im,'f4')/255;a[...,:3]*=a[...,3:]      # premultiplied, so the edge stays clean when it shrinks
    ch=[Image.fromarray(a[...,i]).resize((k,round(k*im.height/im.width)),Image.LANCZOS) for i in range(4)];return np.clip(np.stack([np.asarray(c) for c in ch],-1),0,1)*ALPHA
def mark(px,w,h):
    if w not in _c:_c[w]=logo(w)
    L=_c[w];x,y=round(w*LEFT),round(h*TOP);im=np.frombuffer(px,'u1').reshape(h,w,-1).copy();r=im[y:y+L.shape[0],x:x+L.shape[1],:3];r[:]=np.clip(r*(1-L[...,3:])+255*L[...,:3]+.5,0,255).astype('u1');return im.tobytes()
if __name__=='__main__':
    src,out=sys.argv[1:3];w,h=map(int,sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',src],text=True).strip().split(','))
    L=logo(w);a=L[...,3:];p='/tmp/miku-mark.png';Image.fromarray((np.concatenate([np.where(a>1e-4,L[...,:3]/np.maximum(a,1e-4),0),a],-1)*255+.5).clip(0,255).astype('u1'),'RGBA').save(p)
    sp.check_call(['ffmpeg','-v','error','-y','-i',src,'-i',p,'-filter_complex',f'[0:v][1:v]overlay={round(w*LEFT)}:{round(h*TOP)}:format=auto,format=yuv420p[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','medium','-crf','18','-maxrate','26M','-bufsize','40M','-profile:v','high','-level','5.2','-g','60','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',out])

"""Hand-coded vector artwork: mouth shapes, banners and signs (pycairo)."""
import cairo,numpy as np
from PIL import Image,ImageDraw,ImageFont
from engine import HERE
INK=(.10,.045,.06)
def canvas(w,h):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(s);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND);return s,c
def pil(s):
    a=np.ndarray((s.get_height(),s.get_width(),4),'u1',s.get_data()).copy();b=a[...,[2,1,0,3]].astype('f');al=np.maximum(b[...,3:],1)/255;b[...,:3]=np.clip(b[...,:3]/al,0,255)
    im=Image.fromarray(b.astype('u1'));return im
def mouth(kind):
    s,c=canvas(640,400);c.translate(320,200)
    def shape(pts):
        c.move_to(*pts[0])
        for i in range(1,len(pts),3):c.curve_to(*pts[i],*pts[i+1],*pts[i+2])
        c.close_path()
    def cavity(pts,teeth=0,low=0,tongue=0,gap=False):
        shape(pts);c.set_source_rgb(.30,.04,.07);c.fill_preserve();c.save();c.clip();ys=[p[1] for p in pts];y0,y1=min(ys),max(ys)
        if tongue:
            c.save();c.translate(10,y1-tongue*.25);c.scale(150,tongue);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.90,.32,.33);c.fill();c.move_to(10,y1-tongue*.9);c.line_to(10,y1);c.set_source_rgb(.72,.2,.24);c.set_line_width(8);c.stroke()
        c.set_source_rgb(1,.98,.92)
        if teeth:c.rectangle(-320,y0-20,640,teeth+20);c.fill()
        if low:c.rectangle(-320,y1-low,640,low+20);c.fill()
        c.set_source_rgba(.45,.3,.3,.55);c.set_line_width(6)
        if teeth:
            for i in range(-4,5):c.move_to(i*58,y0-20);c.line_to(i*58,y0+teeth-6);c.stroke()
            if gap:c.rectangle(-29,y0-20,58,teeth+22);c.set_source_rgb(.30,.04,.07);c.fill()
        c.restore();shape(pts);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke()
    def line(pts,w=22):
        c.move_to(*pts[0]);c.curve_to(*pts[1],*pts[2],*pts[3]);c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
    k=kind
    if k=='smile':line([(-170,-20),(-90,70),(90,70),(170,-20)]);line([(-190,-34),(-180,-26),(-168,-12),(-150,-8)],16);line([(190,-34),(180,-26),(168,-12),(150,-8)],16)
    if k=='smirk':line([(-130,34),(-30,50),(90,40),(190,-50)]);line([(170,-72),(192,-60),(206,-44),(204,-24)],16)
    if k=='flat':line([(-130,10),(-50,0),(50,14),(130,4)])
    if k=='frown':line([(-140,50),(-70,-30),(70,-30),(140,50)])
    if k=='worry':
        cavity([(-170,-10),(-120,-62),(120,-62),(170,-10),(150,60),(80,34),(0,36),(-80,34),(-150,62),(-170,-10)][:1]+[(-130,-66),(130,-66),(170,-8),(176,64),(90,40),(0,42),(-90,40),(-176,64),(-170,-10)],teeth=118)
    if k=='grin':cavity([(-215,-55),(-100,-20),(100,-20),(215,-55),(190,90),(95,120),(0,120),(-95,120),(-190,90),(-215,-55)],teeth=200)
    if k=='gap':cavity([(-205,-50),(-100,-15),(100,-15),(205,-50),(180,100),(95,130),(0,130),(-95,130),(-180,100),(-205,-50)],teeth=92,tongue=62,gap=True)
    if k=='laugh':cavity([(-210,-85),(-100,-55),(100,-55),(210,-85),(205,90),(110,165),(0,165),(-110,165),(-205,90),(-210,-85)],teeth=62,tongue=92)
    if k=='A':cavity([(-150,-70),(-90,-110),(90,-110),(150,-70),(165,60),(90,145),(0,145),(-90,145),(-165,60),(-150,-70)],teeth=54,tongue=76)
    if k=='E':cavity([(-180,-40),(-90,-62),(90,-62),(180,-40),(170,50),(90,78),(0,78),(-90,78),(-170,50),(-180,-40)],teeth=58,tongue=36)
    if k=='O':cavity([(0,-100),(75,-100),(100,-50),(100,5),(100,65),(60,110),(0,110),(-60,110),(-100,65),(-100,5),(-100,-50),(-75,-100),(0,-100)],tongue=50)
    if k=='M':line([(-105,8),(-40,20),(40,20),(105,8)],24)
    if k=='yell':cavity([(-185,-120),(-100,-160),(100,-160),(185,-120),(225,60),(130,180),(0,180),(-130,180),(-225,60),(-185,-120)],teeth=62,low=36,tongue=105)
    if k=='gasp':cavity([(0,-130),(85,-130),(120,-70),(120,5),(120,85),(75,140),(0,140),(-75,140),(-120,85),(-120,5),(-120,-70),(-85,-130),(0,-130)],tongue=60)
    if k=='chewL':line([(-120,0),(-60,34),(20,-22),(120,22)],24);line([(118,-24),(150,-6),(152,30),(124,48)],14)
    if k=='chewR':line([(-120,22),(-20,-22),(60,34),(120,0)],24);line([(-118,-24),(-150,-6),(-152,30),(-124,48)],14)
    return pil(s)
MOUTHS='smile smirk flat frown worry grin gap laugh A E O M yell gasp chewL chewR'.split()
def board(text,w,h,bg,fg,size,border=None,sub=None):
    im=Image.new('RGBA',(w,h),bg);d=ImageDraw.Draw(im);f=ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),size)
    if border:d.rounded_rectangle((14,14,w-15,h-15),26,outline=border,width=12);d.rounded_rectangle((36,36,w-37,h-37),18,outline=border,width=4)
    lines=text.split('\n');H=size*1.12;y=h/2-H*(len(lines)-1)/2
    for i,l in enumerate(lines):d.text((w/2,y+i*H),l,font=f,fill=fg,anchor='mm')
    return im
def five():
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((4,4,508,508),fill='#FFF0D2');f=lambda s:ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),s)
    d.text((256,215),'5',font=f(300),fill='#7A1F3B',anchor='mm');d.text((256,390),'MPH',font=f(96),fill='#E5483A',anchor='mm');return im
def target():
    im=Image.new('RGBA',(768,768),'#FFF0D2');d=ImageDraw.Draw(im)
    for r,c in((360,'#E5483A'),(275,'#FFF0D2'),(190,'#E5483A'),(105,'#FFF0D2'),(48,'#E5483A')):d.ellipse((384-r,384-r,384+r,384+r),fill=c)
    return im
def no():
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im)
    for w,c in((104,'#2A1018'),(76,'#FF3B30')):d.line((80,80,432,432),fill=c,width=w);d.line((432,80,80,432),fill=c,width=w)
    for w,c in((52,'#2A1018'),(38,'#FF3B30')):
        for p in((80,80),(432,432),(432,80),(80,432)):d.ellipse((p[0]-w,p[1]-w,p[0]+w,p[1]+w),fill=c)
    return im
def steep():
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im);d.polygon([(110,200),(400,335),(110,335)],fill='#2A1018');d.rounded_rectangle((215,150,335,205),18,fill='#2A1018')
    d.text((256,390),'STEEP',font=ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),64),fill='#2A1018',anchor='mm');return im
def quest():
    im=Image.new('RGBA',(400,512),(0,0,0,0));ImageDraw.Draw(im).text((200,256),'?',font=ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),440),fill='#FFE23A',stroke_width=26,stroke_fill='#2A1018',anchor='mm');return im
def load():
    A={'@'+m:mouth(m) for m in MOUTHS}
    A['@no']=no();A['@q']=quest();A['@mat']=board('GO AWAY',1024,460,'#C2603F','#FFF0D2',190,'#FFF0D2')
    return A

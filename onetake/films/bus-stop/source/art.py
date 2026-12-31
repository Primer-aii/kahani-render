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
F_=lambda s:ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),s)
def hsign():
    im=Image.new('RGBA',(640,640),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((4,4,636,636),fill='#F7C621');d.ellipse((26,26,614,614),fill='#1E8A4C');d.ellipse((74,74,566,566),fill='#F7C621');d.text((320,318),'H',font=F_(400),fill='#1E8A4C',anchor='mm');return im
def pic(k,bg):
    im=Image.new('RGBA',(256,256),bg);d=ImageDraw.Draw(im)
    if k==0:d.rectangle((40,90,216,220),fill='#E9B08A');d.polygon([(30,92),(128,36),(226,92)],fill='#B5533C');[d.rectangle((62+i*50,112+j*46,90+i*50,142+j*46),fill='#FFF0B8') for i in range(3) for j in range(2)]
    if k==1:s=hsign().resize((210,210));im.paste(s,(23,23),s)
    if k==2:d.rectangle((66,120,190,222),fill='#FFE2B0');d.polygon([(48,124),(128,50),(208,124)],fill='#C8322E');d.rectangle((110,158,146,222),fill='#6B3A22');d.ellipse((170,60,200,90),fill='#FFFFFF')
    if k==3:d.ellipse((58,50,198,200),fill='#F2BC94');d.pieslice((50,34,206,170),180,360,fill='#5B2C16');d.ellipse((94,112,110,132),fill='#222');d.ellipse((146,112,162,132),fill='#222');d.arc((96,124,160,176),20,160,fill='#222',width=7)
    if k==4:d.rounded_rectangle((60,80,170,206),18,fill='#FFFFFF');d.arc((146,104,214,174),270,90,fill='#FFFFFF',width=16);[d.line((86+i*30,66,96+i*30,34),fill='#FFFFFF',width=8) for i in range(3)]
    if k==5:d.rounded_rectangle((82,30,174,226),16,fill='#22283A');d.rectangle((94,52,162,192),fill='#7CF0C8')
    if k==6:d.ellipse((44,82,122,160),outline='#F3B53C',width=20);d.line((116,122,220,122),fill='#F3B53C',width=20);d.line((196,122,196,164),fill='#F3B53C',width=16)
    if k==7:d.rectangle((44,60,212,190),fill='#FFFFFF');[d.line((62,88+i*24,194,88+i*24),fill='#8E9BB0',width=8) for i in range(4)]
    if k==8:d.ellipse((66,110,190,234),fill='#E5483A');d.line((128,120,150,40),fill='#4E8A4A',width=10);d.ellipse((60,40,140,90),fill='#4E8A4A')
    return im
def load():
    A={'@'+m:mouth(m) for m in MOUTHS};A['@hsign']=hsign();A['@staff']=board('STAFF',384,256,'#FFFFFF','#E5483A',104,'#25304A')
    for k in range(9):A['@p%d'%k]=pic(k,['#8FD0EA','#FFF0D2','#F6D27A','#BFE3C8','#B58AD8','#F58FA8','#6FA8D8','#E9A06A','#CFE8F0'][k])
    A['@home']=board('LINDEN HOUSE',1536,300,'#FFF0D2','#1E6E66',150,'#1E6E66');A['@police']=board('POLICE',900,220,'#2B4E8C','#FFFFFF',170);A['@station']=board('STATION',1100,260,'#25304A','#FFF0D2',180,'#F3B53C')
    A['@bus']=board('BUS',420,260,'#1E8A4C','#FFFFFF',170)
    return A

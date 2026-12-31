"""Storyboard, environment and prop sheets, drawn from the film's own scene.  python board.py <parts dir or master>"""
import sys,subprocess as sp
from show import *;from show import _up;import art;from preview import join,shot
from PIL import Image,ImageDraw,ImageFont
O=HERE.parent;F=lambda s,b=True:ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf') if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
B=[(0.6,'hook','Otis smirks and points straight up','Tight face, tilt up his arm','Sneaky pizzicato'),(1.9,'hook','Gus shoulders a big axe beside the rope','Whip up, orbit right','Bassoon, axe swish'),(3.6,'hook','Otis alone on the deck','Slide down the rope, pull back','Rope creak'),(4.75,'thirty','He glances over the edge','Crane over the top, look down 9 m','Low tremolo'),(6.35,'pancake','Barnaby heckles from the floor','Free-fall dive to his face','Whoosh, oom-pah band'),(10.1,'eat','He lifts his hat: the bet','Slow push-in','Clarinet, tap'),(11.2,'deal','Wink and thumbs-up','Rocket back up','Harp run, brass stab'),(12.5,'year','The Crystal Palace, full house','Fast orbit, banked','Waltz'),(14.4,'crates','A freight hoist, no safety','Track to second hoist','Timber creak'),(15.95,'snap','Strands part','Push to the rope','Twang, crowd gasp'),(17.6,'goes','The load drops','Fall with the crates','Falling whistle'),(18.3,'goes','Smash: planks and oranges','Low, shake','Crash'),(20.6,'breath','Otis inflates','Slow push-in','Drum roll'),(21.6,'cut','"Cut it!"','Low, tight','Music stops dead'),(22.5,'freeze','Axe passes the rope, time freezes','Whip up, then bullet-time orbit','Chop, low boom'),(24.7,'look','Otis frozen mid-gasp under the spring','Sink from rope to spring','Clockwork celesta'),(27.9,'wagon','Wagon spring glows','Quarter orbit','Celesta'),(30.3,'bent','Rewind: rope tight, bow stays bent','Settle square','Reverse whoosh, creak'),(32.2,'bent','Iron hook tucked in, clear of the teeth','Slide to the right rail','Two small clinks'),(34.6,'kicks','Rope gone, spring straightens','Pull back to centre','Boing, strings build'),(36.6,'kicks','Hook drives into the teeth','Macro push','Ratchet clicks'),(37.56,'drops','CLANG: sparks, sudden stop','Impact shake, drop to Otis','Huge metal hit'),(39.95,'stops','One eye opens','Creep in','Near silence'),(41.6,'safe','"All safe, gentlemen."','Sweep left to right','Harp, cheer'),(43.9,'years','Out through the open gallery','Fly 25 m in one move','Triumphant brass'),(45.4,'years','Shoppers ride up on Broadway','Rise with the car','Motor hum, ding'),(47.3,'cities','Towers spring up','Climb over the roof','Rising thuds'),(48.95,'hat','Barnaby, hatless, with a fork','Dive back through the dome','Comic bassoon'),(50.6,'salt','"Needs salt."','Dead-on push-in','Silence, one crunch'),(52.2,'salt','Otis obliges, and winks','Ease back to a two-shot','Shaker, button ending')]
B=[(AT(q[0]),*q[1:]) for q in B]
def grab(src,t,w):
    p=Path(src);i=int(t*60)
    if p.is_dir():f=p/f'p{i//160*160:05d}.mkv';s=(i%160)/60
    else:f=p;s=i/60
    r=sp.run(['ffmpeg','-v','error','-ss',f'{s+.002:.4f}','-i',str(f),'-frames:v','1','-vf',f'scale={w}:-1:flags=lanczos','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    import io;return Image.open(io.BytesIO(r)).convert('RGB')
def wrap(d,s,f,w):
    o=[];c=''
    for x in s.split():
        if d.textlength((c+' '+x).strip(),font=f)>w:o.append(c);c=x
        else:c=(c+' '+x).strip()
    return o+[c]
def storyboard(src):
    cols=5;cw,iw=560,520;ih=924;ch=ih+330;pages=[]
    for pg in range(0,len(B),15):
        P=B[pg:pg+15];im=Image.new('RGB',(cols*cw+40,150+3*ch),'#F4E8D2');d=ImageDraw.Draw(im);d.text((40,36),f'ALL SAFE - STORYBOARD {pg//15+1}/2   one camera, no cuts, {DUR:.1f} s',font=F(56),fill='#3A1D2A')
        for i,(t,id,act,cam,snd) in enumerate(P):
            x,y=40+i%cols*cw,150+i//cols*ch;im.paste(grab(src,t,iw).resize((iw,ih)),(x,y));q=y+ih+12;d.text((x,q),f'{pg+i+1:02d}   {t:05.2f}s',font=F(28),fill='#8E1F2B');q+=40
            for lab,s in(('VO',' '.join(w[0] for w in LN[id]['words'])),('Action',act),('Camera',cam),('Sound',snd)):
                for l in wrap(d,f'{lab}: {s}',F(21,0),iw):d.text((x,q),l,font=F(21,0),fill='#3A1D2A');q+=27
        im.save(O/f'boards/storyboard_{pg//15+1}.jpg',quality=90);pages.append(im)
    pages[0].save(O/'boards/storyboard.pdf',save_all=True,append_images=pages[1:],resolution=150)
    (O/'boards/shot_list.md').write_text('# Shot list (one continuous take)\n\n| # | Time | Narration | Action | Camera | Sound |\n|---|---|---|---|---|---|\n'+''.join(f"| {i+1} | {t:.2f} | {' '.join(w[0] for w in LN[id]['words'])} | {a} | {c} | {s} |\n" for i,(t,id,a,c,s) in enumerate(B)),encoding='utf8')
def sheets():
    W,H=720,1000;E=Engine(W,art.load(),H);fx=static();ST=frame(41.)[4];ST=dict(ST,freeze=0,flash=0,motion=0,bank=0,rad=9,dof=.3)
    def scene(eye,at,fov,t=2.,only=None,st=None):
        d,T,C,_,_=frame(t);E.prev=None;px=E.render(fx if only is None else {},join(d,C) if only is None else only[0].freeze(),T.freeze() if only is None else only[1].freeze(),(V(*eye),V(*at),fov),st or ST,t);return Image.frombytes('RGBA',(W,H),px).convert('RGB')
    def page(name,title,cells,cols):
        rows=-(-len(cells)//cols);im=Image.new('RGB',(cols*(W+30)+30,140+rows*(H+80)),'#F4E8D2');d=ImageDraw.Draw(im);d.text((30,34),title,font=F(58),fill='#3A1D2A')
        for i,(l,c) in enumerate(cells):x,y=30+i%cols*(W+30),140+i//cols*(H+80);im.paste(c,(x,y));d.text((x+W/2,y+H+34),l,font=F(28),fill='#3A1D2A',anchor='mm')
        im.save(O/'art'/name,quality=90)
    page('environment_sheet.jpg','WORLD - NEW YORK CRYSTAL PALACE, 1854',[('Rotunda and hoist',scene((3.5,7.5,10.2),(0,8.4,0),62)),('Show floor',scene((1.5,2.2,8.6),(-1.,3.2,0),58)),('Dome',scene((2.,3.,6.),(0,14,0),74)),('Platform, 9 m up',scene((1.5,P0+2.4,4.4),(0,P0+1.3,0),52)),('Gallery and showcases',scene((-4,4.5,3),(-13,4.6,1),60)),('Broadway store',scene((sin(SA)*13.6,8.,cos(SA)*13.6),(sin(SA)*27,7.8,cos(SA)*27),64,45.4,st=dict(ST,rad=16,mist=.007)))],3)
    def prop(f,eye,at,fov):
        d,T=Batch(),Batch();f(d,T);d.cyl(0,-.05,0,9,.1,9,'C99E6B');d.q(0,3,-6,40,40,.1,'E9D9BE',1.);return scene(eye,at,fov,0.,(d,T),dict(sun=(-.5,.8,.6),amb=(.5,.5,.6),key=(.95,.8,.62),mist=0.,fog=(.5,.4,.5),rad=4,lamps=[((-1.5,3,3),(.6,.42,.25))],dof=0.,motion=0.,ink=.0021))
    R0=_up((0,1,0),(1,0,.15))
    def mech(be,k):
        def f(d,T):
            y=-HEAD+.75;top=mechanism(T,y,be,k,0,0,d);d.b(0,.35,0,2.56,.22,.30,OAK,WOOD)
            for s in(-1,1):
                d.b(s*RX,1.1,0,.26,2.2,.30,'8E4F26',WOOD)
                for i in range(1,12):d.put('tooth',s*(RX-.21),(i+.5)*PITCH,0,.10,PITCH*.94,.17,'8C98A8',METAL,yaw=0 if s<0 else pi)
            if be>.5:rope(d,(0,top,0),(0,3.2,0))
        return f
    page('props_sheet.jpg','PROPS AND MECHANISM',[('Rope tight: spring bent, hooks in',prop(mech(1,0),(.6,1.5,4.6),(0,1.05,0),50)),('Rope gone: spring flat, hooks out',prop(mech(0,1),(.6,1.5,4.6),(0,1.05,0),50)),("Gus' axe (1.2 m)",prop(lambda d,T:axe(T,V(0,.55,0),R0),(.3,1.1,3.2),(.1,.85,0),36)),('Freight',prop(lambda d,T:(crate(d,-.5,0,0,.95,.82,.95,.3,mark=True),crate(d,-.45,.82,0,.6,.5,.6,-.2),barrel(d,.6,0,.2,1.)),(.8,1.3,4.6),(0,.65,0),36)),("Barnaby's hat, before",prop(lambda d,T:(T.put('tophat',0,.6,0,1,1,1,'5A2460',CLOTH),T.cyl(0,.695,0,.594,.085,.594,'F2B233',CLOTH),d.cyl(0,.3,0,.5,.6,.5,OAK,WOOD)),(.4,1.3,2.8),(0,.75,0),36)),('...and after',prop(lambda d,T:(T.put('bitten',0,.6,0,1,1,1,'6A2B70',CLOTH),T.cyl(0,.695,0,.594,.085,.594,'F2B233',CLOTH),d.cyl(0,.3,0,.5,.6,.5,OAK,WOOD)),(.4,1.5,2.8),(0,.75,0),36))],3)
    b=[]
    for w,y in(('O',.0),('G',.0),('B',.0)):b.append(w)
    def line(d,T):
        import sheets as SH
        for i,w in enumerate('OBG'):person(T,w,dict(pos=((i-1)*1.25,0,0),yaw=0,**SH.POSE[w]))
        d.b(-2.1,.99,0,.05,1.98,.05,'34424E')
        for j in range(5):d.b(-2.0,j*.5,0,.22,.03,.05,'8E1F2B')
    page('size_lineup.jpg','CAST LINE-UP (ticks every 0.5 m)',[('Otis   Barnaby   Gus',prop(line,(0,1.4,6.6),(-.25,1.25,0),44))],1)
if __name__=='__main__':
    if len(sys.argv)>2:sheets()
    storyboard(sys.argv[1]);print('ok')

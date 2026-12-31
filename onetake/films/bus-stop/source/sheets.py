"""Model sheets rendered from the same rig as the film."""
import sys
from rig import *;import art
from PIL import Image,ImageDraw,ImageFont
OUT=Path(sys.argv[1]) if __name__=='__main__' else Path('.');OUT.mkdir(exist_ok=True);W,H=720,1100
E=Engine(W,art.load(),H) if __name__=='__main__' else None;F=lambda s:ImageFont.truetype(str(HERE/'Poppins-ExtraBold.ttf'),s)
ST=dict(sun=(-.5,.8,.6),amb=(.50,.50,.62),key=(.95,.80,.62),mist=0.,fog=(.5,.4,.5),rad=3,lamps=[((-1.5,2.4,2.5),(.6,.42,.25)),((2.,1.5,-1.5),(.5,.7,.9))],dof=0.,motion=0.,ink=.0021)
def shot(who,p,yaw=0,eye=(0,1.15,5.2),at=(0,1.12,0),fov=30,bg='E9D9BE'):
    b=Batch();p=dict(pos=(0,0,0),**p);p['yaw']=yaw;person(b,who,p);f=Batch();f.cyl(0,-.03,0,1.5,.06,1.5,'C99E6B');f.q(0,1,-4,30,30,.1,bg,1.)
    E.prev=None;px=E.render(f.freeze(),{},b.freeze(),(eye,at,fov),ST,0.);return Image.frombytes('RGBA',(W,H),px).convert('RGB')
def sheet(name,title,cells,cols,cw=480,ch=733):
    rows=-(-len(cells)//cols);im=Image.new('RGB',(cols*cw,130+rows*(ch+56)),'#F4E8D2');d=ImageDraw.Draw(im);d.text((40,30),title,font=F(56),fill='#3A1D2A')
    for i,(l,c) in enumerate(cells):
        x,y=i%cols*cw,130+i//cols*(ch+56);im.paste(c.resize((cw,ch),3),(x,y));d.text((x+cw/2,y+ch+26),l,font=F(26),fill='#3A1D2A',anchor='mm')
    im.save(OUT/name,quality=92)
POSE=dict(O=dict(hands={-1:((-.30,.10,.16),'mitt',(0,0,0)),1:((.30,.10,.16),'mitt',(0,0,0))},face=dict(mouth='smile',lid=.15)),
 B=dict(hands={-1:((-.26,.12,.20),'mitt',(0,0,0)),1:((.34,.16,.10),'mitt',(0,0,0))},face=dict(mouth='smirk',lid=(.35,.2),brow=(.4,.2))),
 G=dict(hands={-1:((-.32,.08,.12),'mitt',(0,0,0)),1:((.32,.08,.12),'mitt',(0,0,0))},face=dict(mouth='gap',lid=.05)))
NAMES=dict(O='ELISHA OTIS',B='BARNABY CRISP (fictional)',G='GUS (fictional)')
EXP=dict(O=[('Confident',dict(mouth='smirk',lid=.3,brow=(.2,.5),gaze=(.4,.2))),('Deep breath',dict(mouth='O',lid=0.,brow=(1,-.2),mw=.8,wide=.3)),('Yelling',dict(mouth='yell',lid=.1,brow=(-.2,1.),mw=1.1,mh=1.25)),('Terror',dict(mouth='worry',wide=1.,lid=0,brow=(1.2,-1.2))),('Relief',dict(mouth='laugh',lid=1.,brow=(.9,-.3))),('Calm bow',dict(mouth='smile',lid=1.,brow=(.4,0)))],
 B=[('Smug',dict(mouth='smirk',lid=(.45,.3),brow=(.3,.3),gaze=(.5,.3))),('Heckling',dict(mouth='yell',lid=.1,brow=(.2,.9),gaze=(.4,.8))),('Startled',dict(mouth='gasp',wide=1.,lid=0,brow=(1.2,-.6))),('Dismay',dict(mouth='worry',wide=.6,lid=.05,brow=(1.,-1.2),gaze=(.2,.7))),('Chewing',dict(mouth='chewL',lid=.45,brow=(-.2,-.4))),('Deadpan',dict(mouth='flat',lid=.5,brow=(-.3,0)))],
 G=[('Cheerful',dict(mouth='gap',lid=0.)),('Doubtful',dict(mouth='flat',lid=.2,brow=(.5,-.8),gaze=(-.4,-.8))),('Effort',dict(mouth='grin',lid=.7,brow=(-.5,1.1))),('Shock',dict(mouth='gasp',wide=1.,lid=0,brow=(1.3,-.4))),('Relief',dict(mouth='laugh',lid=1.,brow=(1,0))),('Proud',dict(mouth='smile',lid=.3,brow=(.6,0)))])
if __name__=='__main__':
    for w in(sys.argv[2] if len(sys.argv)>2 else 'OBG'):
        sheet(f'character_{NAMES[w].split()[-1 if w=="O" else 0].lower()}_turnaround.jpg',NAMES[w]+' - TURNAROUND',[(l,shot(w,POSE[w],a)) for l,a in(('Front',0),('3/4',.7),('Side',pi/2),('Back',pi))],4)
        sheet(f'character_{NAMES[w].split()[-1 if w=="O" else 0].lower()}_expressions.jpg',NAMES[w]+' - EXPRESSIONS',[(l,shot(w,dict(POSE[w],face=f),.12,(0,1.68,4.2),(0,1.62,0),21)) for l,f in EXP[w]],3,480,733)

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
POSE=dict(D=dict(hands={-1:((-.32,.10,.14),'mitt',(0,0,0)),1:((.32,.10,.14),'mitt',(0,0,0))},face=dict(mouth='smirk',lid=.3,brow=(.3,.3))),R=dict(hands={-1:((-.27,.10,.20),'mitt',(0,0,-.5),(-1,-.1,-.2)),1:((.27,.10,.20),'mitt',(0,0,.5),(1,-.1,-.2))},face=dict(mouth='smile',lid=.25)))
POSE['DW']=dict(POSE['D'],suit=True);POSE['RW']=dict(POSE['R'],suit=True,face=dict(mouth='smile',lid=.3,veil=1))
NAMES=dict(D='DALE (fictional)',R='ROSIE (fictional)')
EXP=dict(D=[('Overconfident',dict(mouth='smirk',lid=.35,brow=(.4,.4),gaze=(.4,.1))),('Complaining',dict(mouth='A',lid=.05,brow=(.2,.8))),('Uh oh',dict(mouth='worry',wide=.6,brow=(1,-1))),('Impact',dict(mouth='yell',wide=1.,brow=(1.2,-.8))),('Alive',dict(mouth='flat',lid=.1,brow=(.8,-.8),gaze=(-.5,-.3))),('Embarrassed',dict(mouth='worry',lid=.35,brow=(.4,-1.2),gaze=(-.6,-.5)))],
 R=[('Cool',dict(mouth='smile',lid=.35)),('Deal',dict(mouth='smirk',lid=(.1,.95),brow=(.4,.2))),('Countdown',dict(mouth='E',lid=.1,brow=(.4,.3))),('Told you',dict(mouth='grin',lid=.4,brow=(.6,0))),('Laughing',dict(mouth='laugh',lid=1.,brow=(.8,0))),('Deadpan bride',dict(mouth='flat',lid=.5,veil=1))])
if __name__=='__main__':
    for w in 'DR':
        n=NAMES[w].split()[0].lower();sheet(f'character_{n}_turnaround.jpg',NAMES[w],[(l,shot(w,POSE[k],a)) for l,k,a in(('Front',w,0),('3/4',w,.7),('Side',w,pi/2),('Back',w,pi),('Wedding',w+'W',.25))],5)
        sheet(f'character_{n}_expressions.jpg',NAMES[w]+' - EXPRESSIONS',[(l,shot(w,dict(POSE[w],face=f),.12,(0,1.68,4.4),(0,1.60,0),22)) for l,f in EXP[w]],3,480,733)

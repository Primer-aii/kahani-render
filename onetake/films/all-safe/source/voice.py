"""Narration: open-source Kokoro voice, timed per clause, words force-aligned with PocketSphinx."""
import json,re,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder
M=sys.argv[1];OUT=sys.argv[2]
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
g=k.get_voice_style
N=g('am_puck')*.6+g('am_fenrir')*.4       # narrator, bright young American
B=g('am_michael')*.45+g('am_onyx')*.55    # Barnaby, pompous
O=g('am_fenrir')*.6+g('am_michael')*.4    # Otis, warm
# id, voice, spoken text, caption text, speed, pause before, gain
L=[
('hook',N,"This guy just told a man with an axe, to cut the only rope holding him up!",None,1.12,.12,1),
('thirty',N,"Thirty feet up.",None,1.05,.16,1),
('purpose',N,"On purpose.",None,.98,.14,1),
('pancake',B,"You're gonna be a pancake!",'“You’re gonna be a pancake!”',1.1,.22,1.1),
('yells',N,"yells the guy in the top hat.",None,1.14,.03,1),
('eat',B,"If you live, I'll eat my hat!",'“If you live, I’ll eat my hat!”',1.04,.14,1.1),
('deal',O,"Deal!",'“Deal.”',.95,.32,1.1),
('year',N,"It's eighteen fifty-four, New York.",'It’s 1854, New York.',1.12,.28,1),
('crates',N,"Elevators haul crates, not people.",None,1.12,.08,1),
('snap',N,"Because ropes, snap!",'Because ropes snap.',1.1,.12,1),
('goes',N,"And when the rope goes, everything goes!",'And when the rope goes, everything goes.',1.1,.5,1),
('breath',N,"So Elisha Otis takes a deep breath, and yells.",'So Elisha Otis takes a deep breath, and yells:',1.1,.45,1),
('cut',O,"Cut it!",'“Cut it!”',.92,.22,1.25),
('freeze',N,"Now, freeze.",'Now freeze.',.95,1.15,1),
('look',N,"Look above his head.",None,1.02,.22,1),
('tied',N,"That rope isn't tied straight to the platform.",None,1.1,.2,1),
('wagon',N,"It's pulling on an old wagon spring!",'It’s pulling on an old wagon spring.',1.08,.12,1),
('tight',N,"Rope tight?",None,1.0,.24,1),
('bent',N,"The spring stays bent, and two iron hooks stay tucked in.",None,1.13,.08,1),
('gone',N,"Rope gone?",None,.98,.26,1),
('kicks',N,"The spring snaps straight, and kicks both hooks into the teeth on the rails!",'The spring snaps straight, and kicks both hooks into the teeth on the rails.',1.12,.08,1),
('drops',N,"He drops a few inches.",'He drops a few inches…',1.05,.75,1),
('stops',N,"And stops.",'and stops.',.92,.3,1),
('safe',O,"All safe, gentlemen. All safe.",'“All safe, gentlemen. All safe.”',.98,.45,1.05),
('years',N,"Three years later, his safety elevator was lifting shoppers on Broadway.",None,1.15,.3,1),
('cities',N,"And cities, started growing up!",'And cities started growing up.',1.08,.1,1),
('hat',N,"Oh, and the hat?",'Oh, and the hat?',1.0,.42,1),
('salt',B,"Needs salt.",'“Needs salt.”',.86,.95,1),
]
def align(a,sr,text):
    x=resample_poly(a,2,3) if sr==24000 else a
    pcm=(np.clip(x/max(abs(x).max(),1e-6)*.8,-1,1)*32767).astype('<i2')
    pad=np.zeros(3200,'<i2');pcm=np.concatenate([pad,pcm,pad])
    words=re.sub("[^a-z' -]","",text.lower()).replace('-',' ').split()
    fix={'otis':'otis','elisha':'elisha'}
    d=Decoder(samprate=16000,bestpath=False,loglevel='FATAL')
    for w,p in [('otis','OW T IH S'),('elisha','IH L AY SH AH'),('axe','AE K S'),('gonna','G AA N AH')]:
        if d.lookup_word(w) is None:d.add_word(w,p,True)
    for w in words:
        assert d.lookup_word(w),w
    d.set_align_text(' '.join(words));d.start_utt();d.process_raw(pcm.tobytes(),full_utt=True);d.end_utt()
    out=[]
    for s in d.seg():
        w=re.sub(r'\(\d+\)','',s.word)
        if w[0]=='<' or w=='(NULL)' or w[0]=='[':continue
        out.append([w,s.start_frame/100-.2,(s.end_frame+1)/100-.2])
    assert [o[0] for o in out]==words,(words,out)
    return out
SR=48000;t=0.;chunks=[];lines=[]
for id,v,txt,cap,sp,pre,gain in L:
    a,sr=k.create(txt,voice=v,speed=sp,lang='en-us')
    idx=np.where(abs(a)>.012)[0];a=a[max(0,idx[0]-300):idx[-1]+900]
    al=align(a,sr,txt)
    y=resample_poly(a,2,1).astype('f');n=len(y);f=min(240,n//8);y[:f]*=np.linspace(0,1,f);y[-480:]*=np.linspace(1,0,480)
    y*=gain*.11/np.sqrt((y[abs(y)>.01]**2).mean())
    t+=pre;cap=(cap or txt).split()
    if id=='year':al=[al[0],['1854',al[1][1],al[3][2]]]+al[4:]
    assert len(cap)==len(al),(cap,al)
    lines.append(dict(id=id,t0=round(t,3),t1=round(t+n/SR,3),who='N' if v is N else 'B' if v is B else 'O',
      words=[[c,round(t+max(0,w[1]),3),round(t+w[2],3)] for c,w in zip(cap,al)]))
    chunks.append((int(t*SR),y));t+=n/SR
END=t+1.75
out=np.zeros(int(END*SR),'f')
for i,y in chunks:out[i:i+len(y)]+=y
sos=butter(2,75,'hp',fs=SR,output='sos');out=sosfilt(sos,out)
sos=butter(1,[3200,9000],'bp',fs=SR,output='sos');out=out+.35*sosfilt(sos,out)
env=np.sqrt(np.convolve(out**2,np.ones(960)/960,'same'))+1e-5
out=out*np.minimum(1,(.16/env))**.45
out=np.tanh(out*2.1)/2.1*1.6;out*=.89/abs(out).max()
sf.write(OUT+'/voice.wav',out.astype('f'),SR,subtype='PCM_16')
json.dump(dict(duration=round(END,3),lines=lines),open(OUT+'/timing.json','w'),indent=0,ensure_ascii=False)
for l in lines:print(l['id'],l['t0'],l['t1'],' '.join(w[0] for w in l['words']))
print(END)

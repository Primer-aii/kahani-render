"""Take the creator's own voiceover and time every word of the script to it.
   python align.py ../script.json recording.mp3 ../sound [--tail 1.75] [--max 60]
Needs: pocketsphinx soundfile scipy numpy ffmpeg.  Optional: phonemizer-fork espeakng-loader (names not in the dictionary)
script.json: [{id, who, text}]  who = N narrator, or a character key that lip-syncs.  1854{eighteen fifty four} = caption{spoken}.
             optional "pause": seconds of air the picture needs before that line
Writes voice.wav (48 kHz mono, cleaned), timing.json, align_report.txt.  Never edits, stretches or replaces the performance."""
import sys,json,re,subprocess as sp,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import resample_poly,butter,sosfilt
from pocketsphinx import Decoder
arg=lambda k,d:float(sys.argv[sys.argv.index(k)+1]) if k in sys.argv else d
SC=json.load(open(sys.argv[1]));SRC=sys.argv[2];OUT=Path(sys.argv[3]);SR=48000
raw=sp.run(['ffmpeg','-v','error','-i',SRC,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;x=np.frombuffer(raw,'<f4').astype('d')
x=sosfilt(butter(2,70,'hp',fs=SR,output='sos'),x);e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'));th=max(np.percentile(e,97)*.045,2e-4);on=np.where(e>th)[0];x=x[max(0,on[0]-int(.10*SR)):on[-1]+int(.25*SR)]
def spoken(w):
    m=re.match(r'(.*?)\{(.*?)\}(.*)',w);return (m[1]+m[3],m[2]) if m else (w,w)
tok=[]                                                   # (line index, caption, [spoken words])
for i,l in enumerate(SC):
    for w in re.findall(r'\S*\{[^}]*\}\S*|\S+',l['text']):
        c,s=spoken(w);s=re.sub(r"[^a-z' ]",'',s.lower().replace('’',"'").replace('-',' ')).split();s=[q.strip("'") or q for q in s]
        if s:tok.append((i,c,s))
        else:raise SystemExit(f'write numbers as 1854{{eighteen fifty four}}: {w}')
I2A={'eɪ':'EY','aɪ':'AY','ɔɪ':'OY','aʊ':'AW','oʊ':'OW','tʃ':'CH','dʒ':'JH','ɜː':'ER','ɚ':'ER','iː':'IY','uː':'UW','ɑː':'AA','ɔː':'AO','æ':'AE','ʌ':'AH','ə':'AH','ɛ':'EH','ɪ':'IH','ʊ':'UH','i':'IY','ɐ':'AH','b':'B','d':'D','ð':'DH','f':'F','ɡ':'G','h':'HH','k':'K','l':'L','m':'M','n':'N','ŋ':'NG','p':'P','ɹ':'R','s':'S','ʃ':'SH','t':'T','ɾ':'T','θ':'TH','v':'V','w':'W','j':'Y','z':'Z','ʒ':'ZH','o':'OW','e':'EY','a':'AA','u':'UW','ɔ':'AO','ɑ':'AA'}
def guess(w):
    import espeakng_loader;from phonemizer.backend import EspeakBackend;from phonemizer.backend.espeak.wrapper import EspeakWrapper
    EspeakWrapper.set_library(espeakng_loader.get_library_path());getattr(EspeakWrapper,'set_data_path',lambda p:0)(espeakng_loader.get_data_path())
    p=EspeakBackend('en-us').phonemize([w])[0].strip();o=[];i=0
    while i<len(p):
        for n in(2,1):
            if p[i:i+n] in I2A:o.append(I2A[p[i:i+n]]);i+=n;break
        else:i+=1
    return ' '.join(o)
def decode(a,words):
    d=Decoder(samprate=16000,bestpath=False,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    for w in set(words):
        if d.lookup_word(w) is None:d.add_word(w,guess(w),True)
    d.set_align_text(' '.join(words));d.start_utt();d.process_raw((np.clip(a/max(abs(a).max(),1e-6)*.8,-1,1)*32767).astype('<i2').tobytes(),full_utt=True);d.end_utt();o=[]
    for s in d.seg() or []:
        w=re.sub(r'\(\d+\)','',s.word)
        if w[0] not in '<[(':o.append((w,s.start_frame/100,(s.end_frame+1)/100))
    return o if [q[0] for q in o]==list(words) else None
y=resample_poly(x,1,3);pad=np.zeros(4800);W_=[w for t in tok for w in t[2]];r=decode(np.r_[pad,y,pad],W_)
if r is None:raise SystemExit('ALIGN FAILED: the recording does not match script.json word for word. Compare them, then fix script.json to what was actually said.')
r=[(w,a-.3,b-.3) for w,a,b in r]
lines=[dict(id=l['id'],who=l['who'],words=[]) for l in SC];k=0
for i,c,s in tok:q=r[k:k+len(s)];k+=len(s);lines[i]['words'].append([c,round(max(0,q[0][1]),3),round(q[-1][2],3)])
# snap word starts to where sound begins; a word that sits wholly in silence was not spoken: it gets no caption
hop=int(.01*SR);en=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'))[::hop];q_=np.percentile(en,95)*.03;unheard=[]
for l in lines:
    for j in range(len(l['words'])-1,-1,-1):
        w,a,b=l['words'][j];i0,i1=int(a*100),max(int(a*100)+1,int(b*100));hot=np.where(en[i0:i1]>q_)[0]
        if len(hot)<2 and j+1<len(l['words']):n=l['words'][j+1][1];l['words'][j]=[w,round(n-.012,3),round(n-.002,3)];unheard.append(f"{w} (line {l['id']})")
        elif len(hot) and hot[0]>5:l['words'][j][1]=round(min(a+hot[0]*.01-.03,b-.05),3)
for l in lines:l['t0'],l['t1']=l['words'][0][1],l['words'][-1][2]
# dramatic beats: "pause": 1.1 on a line guarantees that much air before it, by adding silence only
add=0.;parts=[];cut=0;ins=[]
for p,l in zip([None]+lines,lines):
    want=next(q.get('pause',0) for q in SC if q['id']==l['id']);gap=l['t0']-(p['t1'] if p else 0)
    more=max(0.,want-gap)
    if more>.02:
        c=int((l['t0']-min(gap*.5,.06))*SR) if p else 0;parts+=[x[cut:c],np.zeros(int(more*SR))];cut=c;ins.append((l['t0'],int(more*SR)/SR,l['id']))
x=np.concatenate(parts+[x[cut:]])
for l in lines:
    d=sum(m for t,m,_ in ins if t<=l['t0']+1e-6);l['words']=[[w,round(a+d,3),round(b+d,3)] for w,a,b in l['words']];l['t0'],l['t1']=l['words'][0][1],l['words'][-1][2]
if ins:print('added silence:',', '.join(f'{m:.2f}s before {i}' for _,m,i in ins))
rms=lambda a,b:np.sqrt((x[int(max(0,a)*SR):max(int(a*SR)+10,int(b*SR))]**2).mean()+1e-12)
loud=np.sqrt((x[np.abs(x)>th]**2).mean());bad=[]
for l in lines:
    for w,a,b in l['words']:
        if b-a<.02:continue
        if b-a<.05 or b-a>1.3 or rms(a,b)<loud*.06:bad.append(f"{a:6.2f}-{b:5.2f} {w}  (line {l['id']})")
dur=lines[-1]['t1']+arg('--tail',1.75);n=int(dur*SR);v=np.zeros(n);v[:min(n,len(x))]=x[:n]
ev=np.sqrt(np.convolve(v**2,np.ones(960)/960,'same'))+1e-5;v=v*np.minimum(1,(np.percentile(ev,95)*.9/ev))**.35;v*=.89/abs(v).max()
OUT.mkdir(exist_ok=True,parents=True);sf.write(OUT/'voice.wav',v.astype('f'),SR,subtype='PCM_16')
json.dump(dict(duration=round(dur,3),lines=[dict(id=l['id'],t0=l['t0'],t1=l['t1'],who=l['who'],words=l['words']) for l in lines]),open(OUT/'timing.json','w'),indent=0,ensure_ascii=False)
noise=20*np.log10(np.percentile(ev,5)/np.percentile(ev,95));rep=[f'words {len(tok)}  speech ends {lines[-1]["t1"]:.2f}s  film {dur:.2f}s  noise floor {noise:.0f} dB',f'suspicious words: {len(bad)}']+bad+([f'not heard, no caption: {", ".join(unheard)}'] if unheard else [])
if dur>arg('--max',60):rep.append(f'TOO LONG: over {arg("--max",60):.0f}s. Ask the creator before trimming.')
(OUT/'align_report.txt').write_text('\n'.join(rep));print('\n'.join(rep))

#!/usr/bin/env python3
"""Cloud render helper. One film = one folder in films/ with film.py (and mix.wav or MP3).
FILM may be several parts in order, with commas:  watchman-1,watchman-2,watchman-3
  plan  FILM SIZE PIECES   checks every part, writes matrix + places for the workflow
  prep  FILM               builds the places once, makes voice and sound if missing
  piece PART SIZE i/n      draws piece i of n of one part -> pieces/PART-0001.mp4
  preview FILM SIZE        small 640x360 copy of the finished film -> preview/
  join  FILM SIZE          joins the pieces of each part, adds its sound, then joins the parts -> out/"""
import sys,os,re,json,glob,math,subprocess
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));SCR=os.path.join(ROOT,'toi-histoire','scripts');sys.path.insert(0,SCR)
SIZES={'1080p':'1920x1080','4k':'3840x2160','test-360p':'640x360'};KAHANI=os.path.join(SCR,'kahani.py');FPS=30
def folder(film):
    if not re.fullmatch(r'[A-Za-z0-9_-]+',film):sys.exit(f'Film ka naam ghalat hai: {film!r} (sirf a-z 0-9 - _)')
    d=os.path.join(ROOT,'films',film)
    if not os.path.exists(os.path.join(d,'film.py')):sys.exit(f'films/{film}/film.py nahi mili. Maujood films: '+', '.join(sorted(os.path.basename(x) for x in glob.glob(ROOT+'/films/*'))))
    return d
def load(film):
    import kahani;m=kahani.load(folder(film));F=m.Kahani;end=getattr(F,'END',0) or F.cuts[-1][1];return m,int(round(end*FPS))
def shared(d):
    """folders films/*_shared that this film uses (own places, props and cast for all parts)"""
    src=open(os.path.join(d,'film.py'),encoding='utf-8').read();return [p for p in sorted(glob.glob(ROOT+'/films/*_shared')) if os.path.basename(p) in src]
def places(d):
    sh=shared(d);own=[p for q in [d]+sh for p in glob.glob(q+'/*.py') if os.path.basename(p)!='film.py'];known=[os.path.basename(p)[:-3] for p in glob.glob(SCR+'/sets/*.py')]+[os.path.basename(p)[:-3] for p in own if re.search(r'^def build',open(p,encoding='utf-8').read(),re.M)]
    src=open(os.path.join(d,'film.py'),encoding='utf-8').read();return [p for p in sorted(set(known)-{'__init__'}) if re.search(r'''['"]%s['"]'''%re.escape(p),src)]
def run(*c,cwd=None):
    print('+',*c,flush=True);r=subprocess.run(c,cwd=cwd)
    if r.returncode:sys.exit(r.returncode)
def ff():
    from engine import sound;return sound.ff()
def parts(film):
    p=[x.strip() for x in film.split(',') if x.strip()]
    if not p or len(set(p))!=len(p):sys.exit('Parts ki list khaali hai ya koi part do dafa likha hai')
    [folder(x) for x in p];return p
def frames(film):
    """length of a part, read in its own process because every part has its own film.py and lines.py"""
    r=subprocess.run([sys.executable,os.path.abspath(__file__),'_len',film],capture_output=True,text=True)
    if r.returncode:sys.exit(f'{film}: film.py nahi khuli\n'+r.stderr[-1500:])
    return int(r.stdout.split()[-1])
def _len(film):print(load(film)[1])
def share(T,k):
    """k machines shared between the parts by length, at least one each"""
    n=[1]*len(T)
    while sum(n)<k:
        i=max(range(len(T)),key=lambda j:T[j]/n[j])
        if T[i]/n[i]<=15:break
        n[i]+=1
    return n
def patch_of(film):
    """films/X/patch.json with PATCH=yes: draw only the changed frames, take the rest from the finished film of an earlier run"""
    f=os.path.join(folder(film),'patch.json') if ',' not in film else '';return json.load(open(f)) if f and os.environ.get('PATCH')=='yes' and os.path.exists(f) else None
def plan(film,size,pieces):
    pt=patch_of(film)
    if pt:
        m=[]
        for k,(w,a,b) in enumerate(pt['segments']):
            if w!='new':continue
            n=max(1,round((b-a)/110));m+=[dict(part=film,piece=f'{a+(b-a)*i//n}:{a+(b-a)*(i+1)//n}',id=f'{film}-{k:02d}-{i:02d}') for i in range(n)]
        if len(m)>40:sys.exit('Patch bohat bara hai, poora render karo')
        pl=places(folder(film));print('PATCH',pt['segments'],len(m),'machines');open(os.environ['GITHUB_OUTPUT'],'a').write(f'matrix={json.dumps(m)}\nplaces={"-".join(pl) or "none"}\nname={film}\nold={pt["run"]}\n');return
    P=parts(film);T=[frames(p) for p in P];k=max(len(P),min(20,int(pieces) if pieces.isdigit() and int(pieces)>0 else 20));n=share(T,k)
    m=[dict(part=p,piece=f'{i}/{c}',id=f'{p}-{i:02d}') for p,c in zip(P,n) for i in range(1,c+1)];pl=sorted({x for p in P for x in places(folder(p))})
    for p,t,c in zip(P,T,n):print(f'{p}: {t/FPS:.1f} second, {t} frames, {c} hisse')
    print('jaghein:',' '.join(pl),'| kul',len(m),'machines')
    if os.environ.get('GITHUB_OUTPUT'):open(os.environ['GITHUB_OUTPUT'],'a').write(f'matrix={json.dumps(m)}\nplaces={"-".join(pl) or "none"}\nname={P[0] if len(P)==1 else P[0]+"-full"}\n')
def prep(film):
    for p in parts(film):run(sys.executable,os.path.abspath(__file__),'_prep',p)
def _prep(film):
    import importlib;d=folder(film);load(film);from engine import studio
    for p in places(d):
        if hasattr(importlib.import_module('sets.'+p if os.path.exists(f'{SCR}/sets/{p}.py') else p),'build'):studio.ensure(p);print('jagah tayyar:',p,flush=True)
    if not os.path.exists(d+'/mix.wav'):
        if not os.path.exists(d+'/awaaz.json'):run(sys.executable,KAHANI,'awaaz',d)
        run(sys.executable,KAHANI,'sound',d)
def piece(film,size,part):
    d=folder(film);m,T=load(film);H=int(SIZES[size].split('x')[1]);lo,hi=map(int,part.split(':')) if ':' in part else (T*(int(part.split('/')[0])-1)//int(part.split('/')[1]),T*int(part.split('/')[0])//int(part.split('/')[1]));i=lo if ':' in part else int(part.split('/')[0]);fr=f'{d}/frames{H}';need=lambda:[f for f in range(lo,hi) if not os.path.exists(f'{fr}/{f:06d}.jpg')]
    for _ in range(3):
        if not need():break
        run(sys.executable,KAHANI,'render',d,'--size',SIZES[size],'--tukda',part,'--budget','19000')
    if need():sys.exit(f'{len(need())} frames nahi bane')
    os.makedirs(ROOT+'/pieces',exist_ok=True);run(ff(),'-y','-v','error','-framerate',str(FPS),'-start_number',str(lo),'-i',fr+'/%06d.jpg','-frames:v',str(hi-lo),'-c:v','libx264','-preset','medium' if H<=1080 else 'fast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-video_track_timescale','15360',f'{ROOT}/pieces/{film}-{i:04d}.mp4')
def count(f):
    import cv2;c=cv2.VideoCapture(f);g=0
    while c.grab():g+=1
    return g
def _patch(film,size,pt):
    d=folder(film);m,T=load(film);old=glob.glob(ROOT+'/old/*.mp4')[0];P=sorted(glob.glob(f'{ROOT}/pieces/{film}-[0-9][0-9][0-9][0-9].mp4'));I=[];F=[];tot=0
    for w,a,b in pt['segments']:
        L=[(old,a,b)] if w=='old' else [];
        if w=='new':
            for p in P:
                lo=int(p[-8:-4]);c=count(p)
                if a<=lo<b:L.append((p,0,c))
            if sum(x[2] for x in L)!=b-a:sys.exit(f'{film}: naye hisse {a}-{b} poore nahi')
        for f,x,y in L:F.append(f'[{len(I)}:v]trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS,setsar=1[v{len(I)}]');I.append(f);tot+=y-x
    if tot!=T:sys.exit(f'{film}: {tot} frames, {T} hone chahiye')
    os.makedirs(ROOT+'/out',exist_ok=True);out=f'{ROOT}/out/{film}-{size}.mp4';n=len(I);c=[ff(),'-y','-v','error'];[c.extend(['-i',f]) for f in I]
    run(*c,'-i',d+'/mix.wav','-filter_complex',';'.join(F)+';'+''.join(f'[v{k}]' for k in range(n))+f'concat=n={n}:v=1:a=0[v]','-map','[v]','-map',f'{n}:a','-r',str(FPS),'-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360','-c:a','aac','-b:a','256k','-t',f'{T/FPS:.4f}','-movflags','+faststart',out)
    if count(out)!=T:sys.exit(f'{film}: {count(out)} frames, {T} hone chahiye')
    print('PATCH TAYYAR',out,T/FPS)
def join(film,size):
    pt=patch_of(film)
    if pt:return _patch(film,size,pt)
    P=parts(film);out=[]
    for p in P:
        run(sys.executable,os.path.abspath(__file__),'_join',p,size);out.append(open(f'{ROOT}/pieces/{p}.done').read())
    if len(P)==1:return
    lst=ROOT+'/pieces/parts.txt';open(lst,'w').write(''.join(f"file '{o}'\n" for o in out));full=f'{ROOT}/out/{P[0]}-full-{size}.mp4'
    run(ff(),'-y','-v','error','-f','concat','-safe','0','-i',lst,'-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',full)
    a,b=count(full),sum(count(o) for o in out)
    if a!=b:sys.exit(f'Poori film mein {a} frames, {b} hone chahiye')
    print(f'POORI FILM: {full} | {a/FPS:.1f} s | {os.path.getsize(full)/1e6:.1f} MB')
def preview(film,size):
    """small copy (640x360) of the finished film, for checking"""
    P=parts(film);n=P[0] if len(P)==1 else P[0]+'-full';os.makedirs(ROOT+'/preview',exist_ok=True)
    run(ff(),'-y','-v','error','-i',f'{ROOT}/out/{n}-{size}.mp4','-vf','scale=640:-2','-c:v','libx264','-preset','medium','-crf','24','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{ROOT}/preview/{n}.mp4')
def _join(film,size):
    d=folder(film);m,T=load(film);P=sorted(glob.glob(f'{ROOT}/pieces/{film}-[0-9][0-9][0-9][0-9].mp4'));got=sum(map(count,P))
    if got!=T:sys.exit(f'{film}: {got} frames mile, {T} hone chahiye. Koi hissa kam hai.')
    os.makedirs(ROOT+'/out',exist_ok=True);lst=f'{ROOT}/pieces/{film}.txt';open(lst,'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in P));out=f'{ROOT}/out/{film}-{size}.mp4'
    run(ff(),'-y','-v','error','-f','concat','-safe','0','-i',lst,'-i',d+'/mix.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','256k','-c:v','copy','-t',f'{T/FPS:.4f}','-movflags','+faststart',out)
    if count(out)!=T:sys.exit(f'{film}: jorne ke baad frames ghalat')
    open(f'{ROOT}/pieces/{film}.done','w').write(out);print(f'PART TAYYAR: {out} | {T/FPS:.1f} s | {os.path.getsize(out)/1e6:.1f} MB')
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2 or a[0] not in('plan','prep','piece','join','preview','_len','_prep','_join') or (len(a)>2 and a[2] not in SIZES):sys.exit(__doc__)
    globals()[a[0]](*a[1:])

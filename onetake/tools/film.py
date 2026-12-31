"""OneTake cloud helper.  plan <film> <pieces> | piece <film> <a-b> <out.mp4> <width> | join <film> <width>"""
import sys,json,subprocess as sp,os
from pathlib import Path
R=Path(__file__).resolve().parent.parent;D=lambda f:R/'films'/f
def out(k,v):
    print(k,v)
    if os.getenv('GITHUB_OUTPUT'):open(os.environ['GITHUB_OUTPUT'],'a').write(f'{k}={v}\n')
c=sys.argv[1];f=sys.argv[2]
if not all(x.isalnum() or x in '-_' for x in f) or not (D(f)/'scene/camera.json').exists():raise SystemExit(f'film nahi mili: {f}')
N=len(json.load(open(D(f)/'scene/camera.json')))
if c=='plan':
    p=max(1,min(20,int(sys.argv[3])));e=[round(N*i/p) for i in range(p+1)];out('matrix',json.dumps([dict(id=f'{i:02d}',span=f'{a}-{b}') for i,(a,b) in enumerate(zip(e,e[1:])) if b>a]))
if c=='piece':
    a,b=sys.argv[3].split('-');o=Path(sys.argv[4]).resolve();o.parent.mkdir(exist_ok=True,parents=True)
    sys.exit(sp.call([sys.executable,'-W','ignore','render.py','frames',a,b,str(o),sys.argv[5],'final'],cwd=D(f)/'source'))
if c=='join':
    w=int(sys.argv[3]);P=sorted(Path('pieces').glob('p*.mp4'));Path('out').mkdir(exist_ok=True);Path('list.txt').write_text(''.join(f"file '{p.resolve()}'\n" for p in P))
    snd=next(D(f).glob('sound/mixed.*'));o=f'out/{f}-{"2K60" if w==1440 else str(w)}.mp4'
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i',str(snd),'-map','0:v','-map','1:a','-c:v','copy','-bsf:v','setts=pts=round(PTS/256)*256:dts=round(DTS/256)*256','-c:a','aac','-b:a','256k','-ar','48000','-t',f'{N/60:.6f}','-movflags','+faststart',o],check=True)
    q=json.loads(sp.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate,nb_read_packets','-of','json',o],capture_output=True,text=True,check=True).stdout)['streams'][0]
    print(q);assert int(q['nb_read_packets'])==N and q['width']==w and q['avg_frame_rate']=='60/1',('frames',N)
    sp.run(['ffmpeg','-v','error','-i',o,'-f','null','-'],check=True)
    Path('preview').mkdir(exist_ok=True);sp.run(['ffmpeg','-v','error','-y','-i',o,'-vf','scale=360:-2,fps=30','-c:v','libx264','-crf','27','-c:a','aac','-b:a','96k',f'preview/{f}.mp4'],check=True);out('file',o)

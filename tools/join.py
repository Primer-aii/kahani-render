"""join.py IN OUT name.mp4 : IN/1/*.mp4, IN/2/*.mp4 ... one after another. Pictures are copied as they are, the sound is joined exactly to the frame."""
import sys,glob,os,subprocess as sp
I,O,N=sys.argv[1:4];os.makedirs(O,exist_ok=True);L=[]
def out(*c):return sp.run(c,check=True,capture_output=True,text=True).stdout.strip()
for i in range(1,99):
    q=glob.glob(f'{I}/{i}/*.mp4')
    if not q:break
    assert len(q)==1,q;L.append(q[0])
assert len(L)>1,L
info=[];tot=0
for p in L:
    d=dict(x.split('=') for x in out('ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=codec_name,width,height,pix_fmt,nb_read_packets','-of','default=nw=1',p).split('\n'));n,w,h,c,pf=[d[k] for k in('nb_read_packets','width','height','codec_name','pix_fmt')]
    info.append((int(n),w,h,c,pf));tot+=int(n)
print(info);assert len({x[1:] for x in info})==1,'parts are not of one kind'
open('list.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in L))
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-map','0:v','-c','copy','-an','v.mp4'],check=True)
f=''.join(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{x[0]/30:.6f},asetpts=N/SR/TB[a{i}];' for i,x in enumerate(info))+''.join(f'[a{i}]' for i in range(len(L)))+f'concat=n={len(L)}:v=0:a=1[a]'
sp.run(['ffmpeg','-v','error','-y',*sum((['-i',p] for p in L),[]),'-filter_complex',f,'-map','[a]','-c:a','pcm_s16le','a.wav'],check=True)
sp.run(['ffmpeg','-v','error','-y','-i','v.mp4','-i','a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',f'{O}/{N}'],check=True)
k=int(out('ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'{O}/{N}').strip(','));assert k==tot,(k,tot)
t=0;T=[]
for x in info:T.append(f'{int(t//60)}:{int(t%60):02d}');t+=x[0]/30
open(f'{O}/info.txt','w').write(f'frames {k} seconds {k/30:.2f} parts start {" ".join(T)}\n');print(open(f'{O}/info.txt').read())

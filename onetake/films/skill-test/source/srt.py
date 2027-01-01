import json;from pathlib import Path
S=Path(__file__).resolve().parent.parent;D=json.load(open(S/'sound/timing.json'));f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
c=[]
for l in D['lines']:
    w=l['words'];g=[w] if len(w)<=7 else [w[:len(w)//2],w[len(w)//2:]]
    for q in g:c.append((q[0][1],q[-1][2],' '.join(x[0] for x in q)))
c=[(a,min(max(b,a+.45),c[i+1][0]-.02 if i+1<len(c) else D['duration']),t) for i,(a,b,t) in enumerate(c)]
(S/'delivery/Knocker-Upper.srt').write_text(''.join(f'{i}\n{f(a)} --> {f(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(c,1)),encoding='utf8')
W=[x for l in D['lines'] for x in l['words']];(S/'delivery/Knocker-Upper-word-by-word.srt').write_text(''.join(f'{i}\n{f(a)} --> {f(min(b+.12,W[i][1] if i<len(W) else 1e9))}\n{t}\n\n' for i,(t,a,b) in enumerate(W,1) if b-a>.03),encoding='utf8');print(len(c),'cues')

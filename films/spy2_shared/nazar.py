"""nazar.py (V2): the camera's eye. Soft background behind the people, a pool of light on the main person, film grade.
Laid over every shot by Nazar.scene; a shot can pass nz=dict(blur=,pool=,warm=,near=) to change it, nz=0 switches it off."""
import math,numpy as np,cv2
from engine.studio import look
from engine.render import cam,project
def smooth(x,a,b):u=min(max((x-a)/(b-a),0.),1.);return u*u*(3-2*u)
_M={}
def _grid(W,H):
    if (W,H) not in _M:y,x=np.mgrid[0:H//4,0:W//4].astype('f4');_M[W,H]=((x*4+2)/W,(y*4+2)/W)
    return _M[W,H]
def _lut(c,g,lo,hi):
    """deep shadows, soft shoulder: faces keep their colour"""
    x=np.linspace(0,1,256);y=x**g;y=y-c*y*(1-y)**2;return np.clip((lo+(hi-lo)*y)*255,0,255)
#                 depth gamma  shadow rgb          light rgb        saturation  light  edge  warm side         cool side
ND=dict(ghar_raat=(.55,.95,(.014,.006,.050),(1.,.985,.985),1.08,.07,.25,(1.09,1.00,.87),(.88,.91,1.06)),raat=(.50,.95,(.010,.010,.055),(1.,.99,.99),1.10,.06,.18,(1.06,1.,.90),(.90,.94,1.05)),ghar_din=(.48,.97,(.016,.008,.028),(1.,.99,.975),1.08,.05,.12,(1.04,1.,.93),(.93,.94,1.0)),din=(.36,.97,(.012,.008,.03),(1.,.995,.985),1.08,.04,.10,(1.03,1.,.95),(.96,.97,1.0)))
def grade(im,kind,px,py,r,k=None):
    k=k or {};H,W=im.shape[:2];c,g,lo,hi,sat,pool,edge,warm,cool=ND.get(kind,ND['ghar_din' if 'din' in kind else 'ghar_raat'])
    pool*=k.get('pool',1.);edge*=k.get('edge',1.);X,Y=_grid(W,H);d=np.sqrt(((X-px)/.66)**2+((Y-py)/.50)**2);f=np.exp(-d*d*1.9)[...,None];sd=k.get('side',-1)
    u=np.clip(.5+sd*(X-px)*1.15-(Y-py)*.35,0,1)[...,None];u=u*u*(3-2*u);m=((1-edge)+(edge+pool)*f)*(np.array(cool,'f4')*(1-u)+np.array(warm,'f4')*u);m=cv2.resize(m.astype('f4'),(W,H),interpolation=cv2.INTER_LINEAR)
    q=im.astype('f4')*m;s=cv2.resize(q,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);s=s*np.clip((l-205)/60,0,1);b=cv2.GaussianBlur(s,(0,0),W/260)*.45+cv2.GaussianBlur(s,(0,0),W/70)*.55;b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*np.array((.20,.14,.09),'f4')*k.get('bloom',1.)
    q=np.clip(q,0,262);q=q+b*(1-np.clip(q/255,0,1));y=q@np.array((.3,.59,.11),'f4');q=y[...,None]+(q-y[...,None])*sat;q=np.clip(q,0,255).astype(np.uint8);T=np.stack([_lut(c,g,lo[i],hi[i]) for i in range(3)],1).round().astype(np.uint8)
    return cv2.LUT(q,T.reshape(1,256,3))
LAMP=dict(baccha=(-.62,2.34,1.15),baithak=(3.3,1.9,.95))
class Nazar:
    """put before the film's base class"""
    def stage(s,place):
        st=super().stage(place)
        if not hasattr(st,'_post0'):
            st._post0=st.post
            def post(rgb,dep,C,L,focus=None,ap=0.,seed=1,fade=1.):
                z=getattr(s,'_nz',None)
                if not z:return st._post0(rgb,dep,C,L,focus,ap,seed,fade)
                f,far,a,near=z;q=np.where(dep<1/far,dep+(1/f-1/far),1/f);q=np.where(dep>1/(f*.72),1/f+(dep-1/(f*.72))*near,q).astype('f4')
                return st._post0(rgb,q,C,L,f,a,seed,fade)
            st.post=post
        return st
    def scene(s,place,cam_,light='din',actors=(),props=(),W=1920,H=1080,nz=None,main=None,**k):
        L=look(light) if isinstance(light,str) else light;kind=L['kind'];wide=abs(W/H-16/9)<.06
        if nz==0 or not wide:s._nz=None;return super().scene(place,cam_,L,actors,props,W,H,main=main,**k)
        nz=nz or {}
        if main:cam_=s.frame_head(cam_,main,[(a if len(a)>4 else (*a,math.pi)) for a in actors],W,H);
        C=cam(cam_[0],cam_[1],cam_[2],W,H,roll=cam_[3] if len(cam_)>3 else 0.);P=[]
        for a in actors:
            x,t,b,r,z=s.head_box(C,a if len(a)>4 else (*a,math.pi))
            if r>0:P.append((smooth(x,-.12,.03)*smooth(-x,-1.12,-.97)*smooth(b,-.05,.12),x,(t+b)/2,r,z))
        e=np.array(cam_[0],float);l=np.array(cam_[1],float);D=float(np.linalg.norm(l-e));Q=[p for p in P if p[0]>0]
        if Q:
            f=min(p[4]+(1-p[0])*6 for p in Q);far=f+max([0.]+[p[0]*(p[4]-f) for p in Q]);R=max(p[0]*p[3] for p in Q);w=sum(p[0]*p[3]**2 for p in Q);px=sum(p[0]*p[3]**2*p[1] for p in Q)/w;py=sum(p[0]*p[3]**2*p[2] for p in Q)/w*H/W
        else:f=far=D;R=.16 if D<2.6 else .09 if D<5 else .0;px,py=.5,.5*H/W
        f=nz.get('focus',f);far=max(far,f)+nz.get('room',.30);B=np.interp(R,[.035,.09,.17,.30],[0,.0026,.0066,.0100])*nz.get('blur',1.)
        s._nz=(f,far,float(2*f*B),nz.get('near',0.)) if B>2e-4 else None
        if place in LAMP and 'side' not in nz:
            lx,ly,lz=project(C,LAMP[place]);nz={**nz,'side':float(np.clip((lx/W-px)*4,-1,1)) if lz>.1 else -1.}
        im=super().scene(place,cam_,L,actors,props,W,H,**k);s._nz=None
        return grade(im,kind,px,py,R,nz)

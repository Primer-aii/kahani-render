"""Blender owns the camera; ModernGL draws the look.
  python render.py camera ../scene/camera.json          bake the one tracking camera in bpy, read it back
  python render.py frames 0 800 part0.mkv [width]       render a frame range through that camera
"""
import sys,json,subprocess as sp,time
from show import *
CJ=HERE.parent/'scene'/'camera.json'
to_bl=lambda v:(float(v[0]),-float(v[2]),float(v[1]));to_gl=lambda v:V(v[0],v[2],-v[1])
def bake():
    import bpy
    from mathutils import Vector,Quaternion
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    ca=bpy.data.cameras.new('OneTake vertical');ca.sensor_fit='VERTICAL';ca.sensor_height=36;ca.clip_start=.05;ca.clip_end=400
    ob=bpy.data.objects.new('OneTake tracking camera',ca);sc.collection.objects.link(ob);sc.camera=ob;ob.rotation_mode='QUATERNION';sc.render.fps=60;sc.frame_start=1;sc.frame_end=N;old=None;D=[]
    for i in range(N):
        eye,at,fov,bank=camera(to_choreo((i+.5)/60));ob.location=to_bl(eye);q=(Vector(to_bl(at))-ob.location).to_track_quat('-Z','Y')@Quaternion((0,0,1),bank)
        if old is not None and q.dot(old)<0:q.negate()
        ob.rotation_quaternion=q;old=q.copy();ca.lens=18/tan(fov*pi/360);D.append(float(np.linalg.norm(at-eye)))
        for o,k in((ob,'location'),(ob,'rotation_quaternion'),(ca,'lens')):o.keyframe_insert(data_path=k,frame=i+1)
    out=[]
    for i in range(N):
        sc.frame_set(i+1);m=ob.matrix_world;e=to_gl(m.translation);f=to_gl(m.to_3x3()@Vector((0,0,-1)));out.append([*e,*(e+f*D[i]),2*atan2(18,ca.lens)*180/pi,camera(to_choreo((i+.5)/60))[3]])
        a=camera(to_choreo((i+.5)/60))[1];assert np.linalg.norm(out[-1][3:6]-a)<2e-3
    return out
if __name__=='__main__':
    if sys.argv[1]=='camera':
        o=bake();json.dump([[round(float(x),6) for x in r] for r in o],open(CJ,'w'));print('camera frames',len(o));sys.exit()
    import art;from preview import join
    a,b,out=int(sys.argv[2]),min(N,int(sys.argv[3])),sys.argv[4];w=int(sys.argv[5]) if len(sys.argv)>5 else 1440;FINAL='final' in sys.argv;C=json.load(open(CJ));E=Engine(w,art.load());fx=static()
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{E.H}','-r','60','-i','-','-c:v','libx264',*(['-preset','medium','-crf','19','-maxrate','26M','-bufsize','40M','-profile:v','high','-level','5.2','-g','60','-flags','+cgop','-video_track_timescale','15360'] if FINAL else ['-preset','ultrafast','-crf','8','-threads','1']),'-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',out],stdin=sp.PIPE);T=time.time()
    for i in range(max(0,a-1),b):
        t=to_choreo((i+.5)/60);d,TT,Cw,_,st=frame(t);c=C[i];wd,s=caption(t);px=E.render(fx,join(d,Cw),TT.freeze(),(V(*c[:3]),V(*c[3:6]),c[6]),st,t,wd,s)
        if i>=a:p.stdin.write(px)          # one warm-up frame primes the shutter matrix
        if i%60==0:print(i,round(time.time()-T,1),flush=True)
    p.stdin.close();assert p.wait()==0;print('done',a,b,round(time.time()-T,1),flush=True)

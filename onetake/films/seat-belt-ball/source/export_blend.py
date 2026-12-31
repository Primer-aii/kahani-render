"""Editable .blend: baked single camera, keyed cast and props, packed art and soundtrack.
   python export_blend.py ../scene/All-Safe.blend [frame step]"""
import sys,json,collections
from show import *;import art,bpy
from mathutils import Matrix,Quaternion,Vector
OUT=Path(sys.argv[1]).resolve();STEP=int(sys.argv[2]) if len(sys.argv)>2 else 5;CJ=HERE.parent/'scene'/'camera.json'
class Tag(Batch):                       # every instance gets an id from its call site, so it stays one object for the whole film
    def __init__(s):super().__init__();s.n=collections.Counter();s.ids={}
    def put(s,k,*a,**kw):
        f=sys._getframe(1);c=[]
        while f and len(c)<7:
            if f.f_code.co_name=='frame':break
            if f.f_code.co_name not in('b','q','ball','cyl','cone'):c.append((f.f_code.co_name,f.f_lineno))
            f=f.f_back
        i=(k,tuple(c));s.n[i]+=1;super().put(k,*a,**kw);s.ids[(k,c[-1][0] if c else '',tuple(c),s.n[i])]=s.data[k][-1]
import show as S
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.name='The Convincer'
sc.render.fps=60;sc.frame_start=1;sc.frame_end=N;sc.render.resolution_x,sc.render.resolution_y=1440,2560;sc.render.filepath='//render/';sc.view_settings.view_transform='Standard'
Q=Matrix(((1,0,0),(0,0,-1),(0,1,0)))
bl=lambda v:(float(v[0]),-float(v[2]),float(v[1]))
def enamel():
    m=bpy.data.materials.new('Enamel (object colour)');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];i=nt.nodes.new('ShaderNodeObjectInfo');g=nt.nodes.new('ShaderNodeAttribute');g.attribute_type='OBJECT';g.attribute_name='glow'
    nt.links.new(i.outputs['Color'],b.inputs['Base Color']);nt.links.new(i.outputs['Color'],b.inputs['Emission Color']);nt.links.new(g.outputs['Fac'],b.inputs['Emission Strength']);b.inputs['Roughness'].default_value=.55;return m
EN=enamel();ART=art.load();TMP=OUT.parent/'textures';TMP.mkdir(exist_ok=True)
@lru_cache(None)
def geo(k):
    k={'box':'cube','ballL':'ball','cylL':'cyl','torsoL':'torso'}.get(k,k);v=mesh(k)[:,:3].astype('d');p,j=np.unique(v.round(5),axis=0,return_inverse=True);F=[tuple(map(int,t)) for t in j.reshape(-1,3) if len(set(t))==3]
    m=bpy.data.meshes.new(k);m.from_pydata(p.tolist(),[],F);m.validate()
    if k[0]!='@' and k not in('cube','tooth','axehead'):m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if k[0]=='@':
        uv=m.uv_layers.new()
        for l in m.loops:c=m.vertices[l.vertex_index].co;uv.data[l.index].uv=(c.x+.5,c.y+.5)
        f=TMP/(k[1:]+'.png');ART[k].convert('RGBA').save(f);mm=bpy.data.materials.new('art '+k[1:]);mm.use_nodes=True;nt=mm.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(f));b=nt.nodes['Principled BSDF'];nt.links.new(t.outputs['Color'],b.inputs['Base Color']);nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']);m.materials.append(mm)
    else:m.materials.append(EN)
    m.update();return m
def quat(r):return (Q@Matrix(np.array(r[6:15]).reshape(3,3).T)).to_quaternion()
def new(name,k,r,col):
    o=bpy.data.objects.new(name,geo(k));col.objects.link(o);o.rotation_mode='QUATERNION';o.location=bl(r[:3]);o.scale=[max(float(x),1e-5) for x in r[3:6]];o.rotation_quaternion=quat(r);c=np.array(r[15:18],'d')**2.2;o.color=(*c,1);o['glow']=float(max(0,min(3,r[18])));return o
def coll(n):c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
C0=coll('01 County fair (static)')
for k,a in static().items():
    for i,r in enumerate(a):new(f'set {k} {i}',k,r,C0)
CR=coll('02 Crowd (posed)');b=Batch();crowd(b,0.,V(0,99,0),0.,0.,.05,False);crowd(b,0.,V(0,99,0),0.,0.,.05,True)
for k,a in b.freeze().items():
    for i,r in enumerate(a):new(f'crowd {k} {i}',k,r,CR)
print('static',len(bpy.data.objects),flush=True)
GR=collections.defaultdict(lambda:None);names=dict(dale='03 Dale and sled',rosie='04 Rosie',mort='05 Hill and neighbour',hill_static='05 Hill and neighbour',wedding='06 Wedding',melon_fly='07 Watermelon',wheel='08 Ferris wheel')
fr=list(range(0,N,STEP));fr+=[N-1] if fr[-1]!=N-1 else [];TR=collections.defaultdict(dict);S.crowd=lambda *a:None;S.Batch=Tag
for n,i in enumerate(fr):
    d,T,_,_,_=S.frame((i+.5)/60)
    for bb in(d,T):
        for q,r in bb.ids.items():TR[q][n]=r
print('tracks',len(TR),flush=True);X=np.array(fr)+1.;keys=0
def curve(act,path,ix,ys,xs,tol,const=False):
    global keys
    if np.ptp(ys)<tol:return False
    keep=[0];                                   # drop keys that linear interpolation already reproduces
    a=0
    for j in range(2,len(ys)):
        t=(xs[a+1:j]-xs[a])/(xs[j]-xs[a]);e=np.abs(ys[a]+(ys[j]-ys[a])*t-ys[a+1:j]).max()
        if e>tol:a=j-1;keep.append(a)
    keep.append(len(ys)-1);f=act.fcurves.new(path,index=ix);p=f.keyframe_points;p.add(len(keep));p.foreach_set('co',np.column_stack([xs[keep],ys[keep]]).astype('f').ravel());p.foreach_set('interpolation',[0 if const else 1]*len(keep));f.update();keys+=len(keep);return True
for qi,(q,tr) in enumerate(TR.items()):
    k,who=q[0],q[1];cn=names.get(who,'06 Safety elevator')
    if GR[cn] is None:GR[cn]=coll(cn)
    ns=sorted(tr);A=np.array([tr[n] for n in ns],'d');o=new(f'{cn[3:]} {q[2][0][0] if q[2] else k} {k} {qi}',k,A[0],GR[cn]);x=X[ns];act=bpy.data.actions.new(o.name);hit=False
    if len(ns)>1:
        L=np.column_stack([A[:,0],-A[:,2],A[:,1]]);qs=[];old=None
        for r in A:
            z=quat(r)
            if old is not None and z.dot(old)<0:z.negate()
            qs.append(tuple(z));old=z
        qs=np.array(qs);col=np.clip(A[:,15:18],0,1)**2.2
        for path,M,tol in(('location',L,.002),('rotation_quaternion',qs,.003),('scale',np.maximum(A[:,3:6],1e-5),.002),('color',col,.02)):
            for c in range(M.shape[1]):hit|=curve(act,path,c,M[:,c],x,tol)
    vis=np.zeros(len(fr),bool);vis[ns]=True
    if not vis.all():
        for p in('hide_viewport','hide_render'):
            f=act.fcurves.new(p);ch=[0]+[j for j in range(1,len(vis)) if vis[j]!=vis[j-1]]
            for j in ch:z=f.keyframe_points.insert(X[j],float(not vis[j]));z.interpolation='CONSTANT'
        hit=True
    if hit:
        o.animation_data_create();o.animation_data.action=act
        if act.slots:act.slots[0].target_id_type='OBJECT' if act.slots[0].target_id_type=='UNSPECIFIED' else act.slots[0].target_id_type;o.animation_data.action_slot=act.slots[0]
    else:bpy.data.actions.remove(act)
print('objects',len(bpy.data.objects),'keys',keys,flush=True)
ca=bpy.data.cameras.new('OneTake vertical');ca.sensor_fit='VERTICAL';ca.sensor_height=36;ca.clip_start=.05;ca.clip_end=400;ob=bpy.data.objects.new('OneTake tracking camera',ca);sc.collection.objects.link(ob);sc.camera=ob;ob.rotation_mode='QUATERNION';old=None;P=[];Z=[];F=[]
for r in json.load(open(CJ)):
    e,a=V(*r[:3]),V(*r[3:6]);z=(Vector(bl(a))-Vector(bl(e))).to_track_quat('-Z','Y')@Quaternion((0,0,1),r[7])
    if old is not None and z.dot(old)<0:z.negate()
    old=z;P.append(bl(e));Z.append(tuple(z));F.append(18/tan(r[6]*pi/360))
xs=np.arange(1,N+1.)
def full(idb,path,M):
    act=(idb.animation_data or idb.animation_data_create()).action
    if act is None:act=idb.animation_data.action=bpy.data.actions.new(idb.name)
    M=np.array(M).reshape(N,-1)
    for c in range(M.shape[1]):f=act.fcurves.new(path,index=c);f.keyframe_points.add(N);f.keyframe_points.foreach_set('co',np.column_stack([xs,M[:,c]]).astype('f').ravel());f.keyframe_points.foreach_set('interpolation',[1]*N);f.update()
def bind(idb):
    ad=idb.animation_data;sl=ad.action.slots[0]
    if sl.target_id_type=='UNSPECIFIED':sl.target_id_type=idb.id_type if hasattr(idb,'id_type') else 'OBJECT'
    ad.action_slot=sl
full(ob,'location',P);full(ob,'rotation_quaternion',Z);full(ca,'lens',F);bind(ob);bind(ca)
for n,d,p,c in(('Key',(-.45,.85,.55),3.2,(1,.80,.56)),('Sky fill',(.3,.8,-.6),1.1,(.65,.70,1))):
    l=bpy.data.lights.new(n,'SUN');l.energy=p;l.color=c;o=bpy.data.objects.new(n,l);sc.collection.objects.link(o);o.rotation_euler=Vector(bl(d)).to_track_quat('Z','Y').to_euler()
for i,(p,e) in enumerate((((1.05,13.3,-1.5),180),((-3.,3.4,4.6),260),((6.1,3.,.8),260),((0,11.4,4.5),320))):
    l=bpy.data.lights.new('Gas lamp %d'%i,'POINT');l.energy=e;l.color=(1,.62,.32);l.shadow_soft_size=.3;o=bpy.data.objects.new(l.name,l);sc.collection.objects.link(o);o.location=bl(p)
l=bpy.data.lights.new('Face fill (rides the camera)','AREA');l.energy=45;l.size=1.6;l.color=(1,.86,.70);o=bpy.data.objects.new(l.name,l);sc.collection.objects.link(o);o.parent=ob;o.location=(-.7,.7,.2)
w=bpy.data.worlds.new('Dusk');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.20,.17,.34,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.
for l in TM['lines']:sc.timeline_markers.new(l['id'],frame=round(l['t0']*60)+1)
se=sc.sequence_editor_create();se.strips.new_sound('Final mix',str(SND/'mixed.wav'),1,1);sc.render.use_sequencer=False
for f in sorted(HERE.glob('*.py')):t=bpy.data.texts.load(str(f));t.name=f.name
for s_ in bpy.data.screens:
    for a in s_.areas:
        if a.type=='VIEW_3D':v=a.spaces.active;v.shading.type='MATERIAL';v.shading.color_type='OBJECT';v.overlay.show_overlays=False;v.region_3d.view_perspective='CAMERA'
sc.frame_set(1);bpy.ops.file.pack_all();bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(OUT),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(OUT));sc=bpy.context.scene;print('REOPENED cameras',[o.name for o in sc.objects if o.type=='CAMERA'],'active',sc.camera.name,'frames',sc.frame_end,'objects',len(sc.objects),'camera markers',sum(bool(m.camera) for m in sc.timeline_markers),'sound packed',bool(bpy.data.sounds[0].packed_file),'images packed',sum(bool(i.packed_file) for i in bpy.data.images),'size MB',round(OUT.stat().st_size/1e6,1))

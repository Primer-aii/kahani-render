"""Shared cast and props of the film: every part imports this file, so nobody ever changes."""
from engine.studio import *
PI=math.pi
def cast():
    school=dict(top='school',top_col='#ffffff',trim='#2f7dc0')
    return dict(
     leo=Toon('leo',size=.84),                                            # one curl, marigold hoodie
     leo0=Toon('leo0',size=.44,head=1.25,top='sweater',top_col='#8fd0ff',trim='#ffffff',bottom='pyjama',bottom_col='#8fd0ff'),
     leo5=Toon('leo5',size=.66,top='coat',top_col='#b98a55',trim='#7a4f28',inner='#ff9f1c'),
     dad=Toon('dad',size=1.04,hair='side',hair_col='#5a3524',top='coat',top_col='#9a6b3f',trim='#5f3d22',inner='#f3e3c0',bottom='suit',bottom_col='#4d5f78',mooch='badi',mooch_col='#5a3524',shoe='#5f3d22',hat='hat',hat_col='#5f3d22',wide=1.05),
     dadz=Toon('dadz',size=1.04,hair='side',hair_col='#5a3524',top='coat',top_col='#9a6b3f',trim='#5f3d22',inner='#a97746',bottom='suit',bottom_col='#4d5f78',mooch='badi',mooch_col='#5a3524',shoe='#5f3d22',hat='hat',hat_col='#5f3d22',wide=1.05),
     dadp=Toon('dadp',size=1.04,hair='side',hair_col='#5a3524',top='shirt',top_col='#dfe8f7',pattern='dhari_khadi',pat_col='#6f8fc4',bottom='pyjama',bottom_col='#dfe8f7',mooch='badi',mooch_col='#5a3524',wide=1.05),
     dads=Toon('dads',size=1.04,hair='side',hair_col='#5a3524',top='coat',top_col='#9a6b3f',trim='#ffffff',inner='#e5383b',bottom='suit',bottom_col='#4d5f78',mooch='badi',mooch_col='#5a3524',shoe='#5f3d22',hat='oon',hat_col='#e5383b',wide=1.05,acc=('gamcha',)),
     leob=Toon('leob',size=.84,acc=('basta',)),
     mom=Toon('mom',hair='ponytail',hair_col='#b5562a',top='sweater',top_col='#2f9e8f',trim='#f3e3c0',bottom='jeans',lash=True),
     maya=Toon('maya',size=.84,hair='curly',hair_col='#2a1a3e',top='jacket',top_col='#8e5fc0',inner='#ffe45c',trim='#ffffff',bottom='jeans',bottom_col='#33304a',lash=True,glasses='#e5383b'),
     tyler=Toon('tyler',size=.88,hair='spiky',hair_col='#f2c14e',top='jersey',top_col='#e5383b',trim='#ffffff',bottom='shorts',bottom_col='#33304a'),
     tylerp=Toon('tylerp',size=.88,hair='spiky',hair_col='#f2c14e',top='shirt',top_col='#3f6fc4',pattern='phool',pat_col='#ffe45c',trim='#ffffff',bottom='pyjama',bottom_col='#3f6fc4'),
     teacher=Toon('teacher',hair='juda',hair_col='#4a3a66',top='shirt',top_col='#ff8fa3',bottom='skirt',bottom_col='#4a4668',lash=True,glasses='#33304a'),
     novak=Toon('novak',size=.95,hair='ganja',hair_col='#cfcade',age='boodha',top='tshirt',top_col='#eef1f7',trim='#9fb4d0',bottom='pyjama',bottom_col='#9fb4d0',mooch='badi',mooch_col='#cfcade'),
     bell=Toon('bell',size=.90,hair='bowl',hair_col='#e6e0f0',age='boodha',top='shirt',top_col='#ffd9a0',acc=('apron',),bottom='skirt',bottom_col='#8a5a3c',lash=True),
     crane=Toon('crane',size=1.08,hair='side',hair_col='#1f1a33',top='suit',top_col='#2b3350',inner='#ffffff',trim='#6fd8ff',bottom='suit',bottom_col='#2b3350',shoe='#1f1a33'),
     chief=Toon('chief',size=1.02,hair='chhote',hair_col='#6b5a4a',top='jacket',top_col='#2f4f9e',inner='#cfe0ff',trim='#ffcf3a',bottom='suit',bottom_col='#22366e',mooch='chhoti',hat='cap',hat_col='#22366e',wide=1.18,badge='#ffcf3a'),
     news=Toon('news',hair='lambe',hair_col='#7a3f1c',top='suit',top_col='#d1335b',inner='#ffffff',bottom='skirt',bottom_col='#d1335b',lash=True),
     rose=Toon('rose',size=.90,hair='juda',hair_col='#f0ecf8',age='boodha',top='sweater',top_col='#e58fb1',trim='#ffffff',bottom='skirt',bottom_col='#8e6fb0',glasses='#8e5fc0',lash=True),
     mum2=Toon('mum2',hair='afro',hair_col='#3a1f14',top='tshirt',top_col='#ffc21a',bottom='pyjama',bottom_col='#e58fb1',lash=True),
     fisher=Toon('fisher',size=1.02,hair='chhote',hair_col='#8d86a0',top='sweater',top_col='#3f6fc4',trim='#ffffff',bottom='suit',bottom_col='#4a4668',beard='chhoti',mooch='badi',mooch_col='#8d86a0',hat='oon',hat_col='#e5533d'),
     kid1=Toon('kid1',size=.84,hair='choti',lash=True,bottom='skirt',bottom_col='#2c3a86',**school),kid2=Toon('kid2',size=.84,hair='bowl',hair_col='#7a3a14',bottom='shorts',bottom_col='#2c3a86',**school))
def keyring(n=26,seed=4):
    """the huge ring, hangs from the origin"""
    T=Thing();r=np.random.default_rng(seed);C=('#ffcf3a','#cfd6e2','#d9a566','#b8c4d6','#ffb52e');R=.17
    T.tube([(math.sin(a)*R,0,-R+math.cos(a)*R) for a in np.linspace(0,2*PI,30)],.013,'#e8ecf4',7)
    for i in range(n):
        a=PI+(i/(n-1)-.5)*4.4;x,z=math.sin(a)*R,-R+math.cos(a)*R;y=r.uniform(-.05,.05);L=r.uniform(.11,.19);t=(i/(n-1)-.5)*1.1+r.uniform(-.1,.1);c='#3f8fe0' if i==9 else C[i%5];d=np.array([-math.sin(t),0,-math.cos(t)]);p=np.array([x,y,z]);T.tube([tuple(p+d*.02+np.array([math.cos(b)*.026,0,math.sin(b)*.026])) for b in np.linspace(0,2*PI,11)],.009,c,6);q=p+d*L;T.tube([tuple(p+d*.045),tuple(q)],.0085,c,6);s=np.array([d[2],0,-d[0]])*.028;[T.tube([tuple(q-d*o),tuple(q-d*o+s)],.008,c,5) for o in(.004,.03)]
    return T

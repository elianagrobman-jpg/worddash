from kit import *
L=2.6
def rail_tile(bed='#7d6a5a',tie='#5b4030',rail='#c9d1da',edge='#9aa3b5',mode='rail',seed=0):
    """10 m of three tracks, top of bed at y=0"""
    m=Mesh(); r=np.random.default_rng(seed)
    if mode=='rail':
        m.box((8.8,.5,10),(0,-.25,-5),grad(mixc(bed,'#000',.35),bed,-.3,0),r=0,sub=(1,1,1),skip='y-z+z-')
        for x in(-L,0,L):
            for i in range(10): m.box((1.9,.12,.36),(x,.03,-.5-i),tie,r=.03,skip='y-')
            for d in(-.62,.62):
                m.box((.1,.14,10),(x+d,.15,-5),rail,METAL,r=0,skip='y-z+z-'); m.box((.2,.05,10),(x+d,.09,-5),mixc(rail,'#5b3a28',.5),r=0,skip='y-z+z-')
        for x in(-4.35,4.35): m.box((.5,.45,10),(x,.0,-5),edge,r=.08,skip='z+z-y-')
        for x in(-L/2,L/2): m.box((.34,.1,10),(x,.02,-5),mixc(edge,bed,.35),r=.04,skip='z+z-y-')
    return m
def coin():
    m=Mesh(); g='#ffc21a'
    m.lathe([(0,.05),(.24,.05),(.27,.09),(.34,.09),(.36,.05),(.36,-.05),(.34,-.09),(.27,-.09),(.24,-.05),(0,-.05)][::-1],color=g,mat=METAL,n=20,rot=(90,0,0))
    # an A on both faces
    for sg in(1,-1):
        ry=0 if sg>0 else 180
        m.push((0,0,.055*sg),(0,ry,0))
        m.poly([(-.17,-.17),(-.045,.18),(.045,.18),(.17,-.17),(.095,-.17),(.063,-.075),(-.063,-.075),(-.095,-.17)],.05,'#ffe27a',METAL); m.poly([(-.043,-.012),(0,.115),(.043,-.012)],.056,'#d98a00',MATTE)
        m.pop()
    return m
def gem(c='#35d6ff'):
    m=Mesh(); m.lathe([(0,-.42),(.32,.05),(.32,.1),(.2,.26),(0,.26)],color=lambda p,n:hx(c)*(.65+.55*np.clip(n[:,1:2]*.5+.6+.3*n[:,0:1],0,1)),mat=GLOSS,n=8,flat=True); return m
def heart():
    m=Mesh(); t=np.linspace(0,2*math.pi,40,endpoint=False); x=16*np.sin(t)**3;y=13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)
    m.poly(np.stack([x,y],1)*.024,.24,'#ff3d6e',GLOSS,bev=.07,smooth=60); return m
def magnet():
    m=Mesh(); t=np.radians(np.linspace(180,360,16)); o=[(math.cos(a)*.38,math.sin(a)*.38) for a in t]; i=[(math.cos(a)*.17,math.sin(a)*.17) for a in t[::-1]]
    m.poly(o+i,.24,'#ff3b4e',GLOSS,bev=.04,smooth=50)
    for x in(-.275,.275): m.box((.21,.16,.24),(x,.08,0),'#ff3b4e',GLOSS,r=.03); m.box((.215,.2,.25),(x,.25,0),'#eef3fa',METAL,r=.04)
    m.box((.1,.03,.05),(0,.36,0),'#fff27a',GLOW,r=0,rot=(0,0,50)); return m
def star2x():
    m=Mesh(); p=[]
    for i in range(10): a=math.pi/2+i*math.pi/5; r=.44 if i%2==0 else .23; p.append((math.cos(a)*r,math.sin(a)*r))
    m.poly(p,.22,'#ffd02e',GLOSS,bev=.06,smooth=20); return m
def boots():
    m=Mesh()
    for x in(-.17,.17):
        m.box((.22,.3,.24),(x,.12,.08),'#39e07a',GLOSS,r=.08); m.box((.24,.18,.44),(x,-.08,-.03),'#39e07a',GLOSS,r=.09); m.box((.26,.08,.48),(x,-.18,-.03),'#fff',r=.035); m.torus(.075,.022,(x,-.3,.05),'#c9d1da',METAL,12,6); m.torus(.075,.022,(x,-.38,.05),'#c9d1da',METAL,12,6)
        m.poly([(0,-.05),(.18,.02),(.24,.16),(.1,.12),(.02,.1)],.04,'#fff',GLOSS,(x+(.1 if x>0 else -.1),.1,.12),(0,90 if x>0 else 90,0))
    return m
def jet():
    m=Mesh()
    for x in(-.17,.17):
        m.lathe([(0,-.3),(.1,-.3),(.15,-.2),(.15,.18),(.1,.32),(0,.38)],(x,0,0),lambda p,n:np.where((p[:,1:2]>.17),hx('#ff4a3d'),hx('#eef3fa')),GLOSS,14); m.lathe([(.05,-.3),(.12,-.42)],(x,0,0),'#5a6480',METAL,12); m.lathe([(.12,-.42),(.04,-.3)][::1],(x,0,0),'#ffb52e',GLOW,12)
    m.box((.2,.3,.12),(0,0,0),'#5a6480',r=.04); m.ball(.05,(0,.08,.07),'#5df2ff',GLOW,10); return m
def board(c1='#ff4f8b',c2='#ffd23d',glow='#4df3ff'):
    m=Mesh(); t=np.linspace(0,2*math.pi,32,endpoint=False); p=[(math.copysign(abs(math.cos(a))**.8,math.cos(a))*.3,math.copysign(abs(math.sin(a))**.62,math.sin(a))*.82) for a in t]
    m.poly(p,.09,lambda P,n:np.where(np.abs(P[:,2:3]+P[:,0:1]*.6)<.16,hx(c2),hx(c1)),GLOSS,(0,.0,0),(-90,0,0),bev=.03,smooth=60)
    for z in(-.5,.5): m.cyl(.13,.08,(0,-.07,z),'#38405c',METAL,14); m.cyl(.1,.03,(0,-.12,z),glow,GLOW,14)
    m.box((.04,.02,1.1),(0,.05,0),glow,GLOW,r=0); return m
def gate():
    """answer gate, 2.4 wide; the glowing trim is tinted per lane at runtime"""
    m=Mesh(); d='#2b2f55'
    for x in(-1.16,1.16):
        m.box((.2,3.5,.34),(x,1.75,0),grad('#1d2142','#3d4585',0,3.5),GLOSS,r=.06,sub=(1,5,1)); m.box((.34,.3,.5),(x,.15,0),d,r=.06); m.box((.07,3.0,.02),(x,1.8,.18),'#ffffff',TINTG,r=0); m.box((.02,3.0,.1),(x-math.copysign(.105,x),1.8,0),'#ffffff',TINTG,r=0)
    m.box((2.62,1.42,.24),(0,3.75,0),d,GLOSS,r=.16,seg=2)
    m.torus(.09,.05,(-1.16,4.5,0),'#ffffff',TINTG,10,6,rot=(90,0,0)); m.torus(.09,.05,(1.16,4.5,0),'#ffffff',TINTG,10,6,rot=(90,0,0))
    return m
def letterbox():
    m=Mesh(); m.box((.86,.86,.86),(0,0,0),'#ffffff',TINTG,r=.14,seg=2); return m
def mysterybox():
    m=Mesh(); m.box((.7,.6,.7),(0,-.06,0),'#7b3df0',GLOSS,r=.07); m.box((.78,.18,.78),(0,.28,0),'#9a5cff',GLOSS,r=.06); m.box((.16,.68,.8),(0,.02,0),'#ffd23d',GLOSS,r=.03);m.box((.8,.68,.16),(0,.02,0),'#ffd23d',GLOSS,r=.03)
    for s in(-1,1): m.torus(.13,.045,(s*.13,.47,0),'#ffd23d',GLOSS,14,6,rot=(90,0,s*35))
    return m
def ring(): m=Mesh(); m.torus(1,.09,color='#fff',mat=TINTG,n=48,m=8,rot=(90,0,0)); return m
def build():
    it={'coin':coin(),'gem':gem(),'heart':heart(),'magnet':magnet(),'x2':star2x(),'boots':boots(),'jet':jet(),'board':board(),'board2':board('#2ad1c9','#fff','#ffe14d'),'board3':board('#6a3df0','#ff8a2e','#ff5df0'),'gate':gate(),'cube':letterbox(),'gift':mysterybox(),'ring':ring()}
    for k,m in it.items():
        if k not in('coin','gem','cube'): m.ao(.6,.6,ground=k=='gate')
    save('../models/common.txt',it)
if __name__=='__main__': build()

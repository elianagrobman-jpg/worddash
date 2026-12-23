"""More monsters, hats, the rescue balloon and the picture bubble of Monster Run (monsters/)."""
import sys; sys.argv=['x','none']
from chars import *
MO={'blink':dict(shape='blob',c='#ffc93a',c2='#e8871a',belly='#fff0b8',eyes=1,teeth='one'),'drip':dict(shape='tall',c='#4fe0c0',c2='#1b8f8a',belly='#d4fff2',eyes=2,horns=False,ant=True,teeth='fangs',pat='spots'),'shadow':dict(shape='fuzz',c='#6f8fd8',c2='#33447f',belly='#c4d6ff',eyes=4,teeth='fangs',pat='stripes'),'sparkle':dict(shape='pear',c='#e79bff',c2='#a348d8',belly='#ffe6ff',eyes=2,horns=False,teeth='one',pat='spots')}
def party(): m=Mesh(); m.lathe([(.36,0),(.3,.02),(0,.85)],color=lambda P,n:np.where(np.sin(P[:,1:2]*22+np.arctan2(P[:,2:3],P[:,0:1])*2)>0,hx('#ff4f8b'),hx('#ffe14d')),mat=GLOSS,n=28); m.ball(.14,(0,.88,0),'#5fd8ff',GLOSS,12); m.torus(.35,.05,(0,.02,0),'#5fd8ff',GLOSS,24,8); return m
def tophat(): m=Mesh(); m.cyl(.62,.07,(0,.03,0),'#30285e',GLOSS,28,bev=.02); m.cyl(.36,.7,(0,.4,0),'#30285e',GLOSS,26,r2=.41,bev=.03); m.cyl(.385,.15,(0,.16,0),'#ff4f5e',GLOSS,26); return m
def propel():
    m=Mesh(); [m.lathe([(.48*math.cos(a),.36*math.sin(a)) for a in np.linspace(0,1.5,8)]+[(0,.36)],color=(lambda P,n:np.where(np.sin(np.arctan2(P[:,2:3],P[:,0:1])*3)>0,hx('#ff4b55'),hx('#ffd23d'))),mat=GLOSS,n=36)]; m.box((.5,.05,.34),(0,.04,-.52),'#2f8fff',GLOSS,r=.02); m.cyl(.035,.2,(0,.44,0),'#dfe6ee',METAL,8); [m.ball((.3,.025,.09),(s*.27,.55,0),'#3ccf6e',GLOSS,12,rot=(s*12,0,0)) for s in(-1,1)]; m.ball(.06,(0,.56,0),'#ffd23d',GLOSS,8); return m
def flower(): m=Mesh(); [(m.ball((.17,.08,.17),(math.cos(a)*.24,.16,math.sin(a)*.24-.05),'#ff8ac8',GLOSS,12)) for a in np.linspace(0,2*math.pi,6,endpoint=False)]; m.ball((.15,.12,.15),(0,.18,-.05),'#ffd23d',GLOSS,12); m.torus(.4,.05,(0,.0,0),'#3fae58',MATTE,24,6); [m.ball((.09,.05,.16),(math.cos(a)*.4,.03,math.sin(a)*.4),'#5fd070',n=8,rot=(0,math.degrees(-a),0)) for a in np.linspace(.3,6,7)]; return m
def crown():
    m=Mesh(); m.cyl(.42,.24,(0,.1,0),'#ffc21a',METAL,28); m.torus(.42,.05,(0,.0,0),'#ffc21a',METAL,28,8)
    for a in np.linspace(0,2*math.pi,7,endpoint=False): m.lathe([(.12,0),(0,.36)],(math.cos(a)*.38,.2,math.sin(a)*.38),'#ffc21a',METAL,8); m.ball(.06,(math.cos(a)*.38,.58,math.sin(a)*.38),'#ff3d6e',GLOSS,8); m.ball(.06,(math.cos(a+.45)*.43,.1,math.sin(a+.45)*.43),'#4fd0ff',GLOSS,8)
    return m
def unihorn(): m=Mesh(); m.lathe([(.17,0),(0,.95)],color=lambda P,n:hx('#ffe9a8')*(.8+.2*np.sign(np.sin(P[:,1:2]*30+np.arctan2(P[:,2:3],P[:,0:1])))),mat=GLOSS,n=18); [m.ball(.13,(x,.06,z),c,GLOSS,10) for x,z,c in((-.26,0,'#ff8ac8'),(.26,0,'#8ad8ff'),(0,-.26,'#c9a2ff'),(0,.26,'#ffe14d'),(-.4,.08,'#9df0b0'),(.4,.08,'#ffb06a'))]; return m
def balloon():
    m=Mesh(); [(m.ball((.52,.62,.52),(x,y,z),c,GLOSS,20),m.lathe([(.1,-.12),(0,.02)],(x,y-.6,z),c,GLOSS,8),m.tube([(x,y-.7,z),(x*.4,.9,z*.4),(0,0,0)],.018,'#fff',GLOSS,4,smooth=8)) for x,y,z,c in((0,2.75,0,'#ff4f5e'),(-.72,2.3,.1,'#ffcb2e'),(.72,2.3,.1,'#3fb4ff'),(.1,2.05,.45,'#4fd67a'))]; return m
def frame():
    """a floating picture frame, tinted at runtime"""
    m=Mesh(); m.torus(1.0,.13,(0,0,0),'#ffffff',TINTG,44,10,rot=(90,0,0)); m.cyl(.97,.1,(0,0,-.02),'#fffdf6',GLOSS,44,rot=(90,0,0)); [m.ball(.13,(math.cos(a)*1.0,math.sin(a)*1.0,.0),'#ffe14d',GLOSS,10) for a in np.linspace(0,2*math.pi,8,endpoint=False)]; return m
def sign():
    """picture gate: the board of the big gate, taller, with room for a picture"""
    m=Mesh(); d='#2b2f55'
    for x in(-1.16,1.16): m.box((.2,2.5,.34),(x,1.25,0),'#3d4585',GLOSS,r=.06); m.box((.36,.3,.5),(x,.15,0),d,r=.06); m.box((.08,2.2,.02),(x,1.3,.18),'#ffffff',TINTG,r=0); m.ball(.17,(x,4.62,0),'#ffffff',TINTG,12)
    m.box((2.52,2.36,.24),(0,3.42,0),'#ffffff',TINTG,r=.2,seg=3); m.box((2.2,2.04,.1),(0,3.42,.1),'#fffdf6',GLOSS,r=.05,seg=2); return m
it={};meta={}
for k,o in MO.items():
    b,h,a,l,me=monster(**o); b._cat(); M0=b.M0; b.ao(.7,.55,24,ground=False); b.M0=M0; h.ao(.3,.4,16,ground=False); a.ao(.4,.4,16,ground=False); l.ao(.4,.4,16,ground=False); it[k+'_body']=b;it[k+'_hard']=h;it[k+'_arm']=a;it[k+'_leg']=l; meta[k]=me
for k,f in dict(party=party,tophat=tophat,propel=propel,flower=flower,crown=crown,horn=unihorn,balloon=balloon,frame=frame,sign=sign).items(): m=f(); m.ao(.3,.35,16,ground=False); it['x_'+k]=m
save('../monsters/models/pals.txt',it,meta)

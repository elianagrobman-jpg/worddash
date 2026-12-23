from common import *
from city import foliage
ST='#9aa38c';MO='#5f9a3a';WD='#9a6236';WL='#c98a4e'
def stone(P,n): return hx(ST)*(.78+.22*np.clip(P[:,1:2]/3,0,1))*(1+.07*noise3(P,3)[:,None])+(hx(MO)-hx(ST))*np.clip(n[:,1:2]-.35,0,1)*.9
def track():
    m=rail_tile('#8a6a45','#6b4426','#b8a48c','#7f8c6a',seed=3); r=np.random.default_rng(1)
    for i in range(26): x=r.choice([-1.3,1.3,-4.3,4.3])+r.uniform(-.25,.25); z=-r.uniform(.2,9.8); [m.poly([(-.05,0),(.05,0),(0,.34)],.01,['#5fae3a','#7cc94a'][k%2],pos=(x+(k-1)*.06,.02,z),rot=(0,k*60,(k-1)*18)) for k in range(3)]
    return m
def cart(L=12.):
    m=Mesh(); z=-L/2; m.box((1.9,.25,L-.5),(0,.42,z),'#4b3626',r=.04)
    m.box((2.2,2.2,L-.2),(0,1.65,z),lambda P,n:hx(WD)*(.8+.22*np.sin(P[:,1:2]*14+np.floor(P[:,2:3])*2)),r=.05,sub=(1,12,10))
    for i in range(7): 
        zz=-.12-i*(L-.24)/6; [m.box((.12,2.4,.26),(s*1.12,1.62,zz),'#6b4426',r=.03) for s in(-1,1)]; m.box((2.36,.14,.26),(0,2.8,zz),'#6b4426',r=.03)
    m.box((2.3,.16,L-.1),(0,3.0,z),lambda P,n:hx(WL)*(.9+.12*np.sin(P[:,2:3]*9)),r=.04,sub=(1,1,24)); 
    for i in range(4): m.rock((.5,.12,.4),(-.7+i*.45,3.08,-1.5-i*2.6),MO,i,.3,1)
    for zz in(-1.3,-3.6,-L+3.6,-L+1.3): [m.cyl(.38,.14,(s*.86,.38,zz),'#5a5148',METAL,14,rot=(0,0,90)) for s in(-1,1)]
    for z0,ry in((0,0),(-L,180)):
        m.push((0,0,z0),(0,ry,0)); m.cyl(.62,.12,(0,1.75,0),'#e8c35a',GLOSS,24,rot=(90,0,0)); m.cyl(.5,.14,(0,1.75,.01),'#b5802a',GLOSS,24,rot=(90,0,0)) # sun mask
        for a in range(10): t=a*math.pi/5; m.poly([(-.1,0),(.1,0),(0,.24)],.08,'#e8c35a',GLOSS,(-math.sin(t)*.62,1.75+math.cos(t)*.62,0),(0,0,math.degrees(t)))
        for s in(-1,1): m.ball((.1,.12,.05),(s*.19,1.85,.09),'#5dffb0',GLOW,12); m.cyl(.13,.1,(s*.85,2.45,.02),'#ffb52e',GLOW,12,rot=(90,0,0))
        m.box((.5,.14,.05),(0,1.5,.09),'#3d2a18',r=.03); [m.box((.07,.09,.06),(-.17+i*.115,1.52,.1),'#fff7dc',r=.01) for i in range(4)]; m.pop()
    return m
def slab(L=12.):
    m=Mesh(); m.box((2.2,3.0,L-.1),(0,1.55,-L/2),stone,r=.12,sub=(2,4,10)); m.box((2.3,.22,L),(0,3.0,-L/2),stone,r=.06,sub=(2,1,10)); m.box((2.34,.4,L+.04),(0,.2,-L/2),stone,r=.08,sub=(1,1,8))
    for s in(-1,1):
        for i in range(5):
            zz=-1.3-i*2.35; m.box((.06,1.3,1.5),(s*1.1,1.65,zz),mixc(ST,'#30402c',.45),r=.02)
            for q in range(3): m.box((.05,.12,1.0-.3*q),(s*1.135,1.3+q*.33,zz),'#5dffc8',GLOW,r=0)
    for z0,ry in((0,0),(-L,180)):
        m.push((0,0,z0),(0,ry,0)); [m.box((.5,.3,.12),(s*.5,2.15,0),mixc(ST,'#30402c',.6),r=.03) or m.box((.3,.16,.08),(s*.5,2.13,.05),'#5dffc8',GLOW,r=.02) for s in(-1,1)]; m.box((.4,.7,.3),(0,1.75,.05),stone,r=.08); m.box((1.4,.5,.14),(0,1.0,0),mixc(ST,'#30402c',.6),r=.04); [m.box((.2,.2,.1),(-.55+i*.275,1.12,.05),stone,r=.03) for i in range(5)]; m.box((1.7,.16,.2),(0,2.45,.03),stone,r=.05); m.pop()
    return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.push((0,1.55,-3),(math.degrees(a),0,0)); [m.box((2.2,.14,.52),(0,0,ln/2-.3-i*.56),WL if i%2 else WD,r=.03) for i in range(12)]; [m.cyl(.11,ln,(s*1.08,.08,0),'#6b4426',n=8,rot=(90,0,0)) for s in(-1,1)]
    for i in range(5): [m.box((.18,.03,.85),(s*.3,.09,ln/2-.8-i*1.25),'#ffd23d',GLOSS,r=0,rot=(0,s*45,0)) for s in(-1,1)]
    m.pop(); [m.cyl(.13,y,(s*.9,y/2,z),'#6b4426',n=8) for s in(-1,1) for y,z in((1.2,-2.6),(2.7,-5.5))]; return m
def low():
    m=Mesh(); m.cyl(.42,2.35,(0,.5,0),lambda P,n:hx('#8a5a34')*(.8+.25*np.sin(np.arctan2(P[:,1:2]-.5,P[:,2:3])*9)),n=18,rot=(0,0,90)); [m.cyl(.36,.03,(s*1.18,.5,0),'#e8c08a',n=18,rot=(0,0,90)) or m.cyl(.2,.034,(s*1.18,.5,0),'#c9935a',n=14,rot=(0,0,90)) for s in(-1,1)]
    [m.rock((.3,.12,.24),(-.7+i*.5,.9,.05),MO,i,.3,1) for i in range(4)]; [(m.cyl(.05,.2,(-.5+i*.9,1.0,.15),'#fff3da',n=8),m.lathe([(.17,0),(.13,.1),(0,.15)],(-.5+i*.9,1.08,.15),'#ff4f5e',GLOSS,12)) for i in range(2)]; [m.box((.35,.22,.7),(s*.8,.1,0),stone,r=.06) for s in(-1,1)]; return m
def high():
    m=Mesh(); [m.box((.36,2.9,.4),(s*1.02,1.45,0),stone,r=.07,sub=(1,4,1)) or m.box((.5,.24,.54),(s*1.02,.1,0),stone,r=.05) for s in(-1,1)]; m.box((2.6,1.35,.5),(0,1.9,0),stone,r=.1,sub=(5,2,1)); m.poly([(-.16,.4),(.16,.4),(.16,0),(.38,0),(0,-.42),(-.38,0),(-.16,0)],.05,'#ffd23d',GLOW,(0,1.92,.27))
    for i in range(9): x=-1+i*.25; l=.12+.12*((i*7)%3); m.tube([(x,1.3,.2),(x+.03,1.24-l,.2)],[.035,.02],MO,n=5); m.ball((.08,.05,.05),(x+.03,1.22-l,.2),'#7cc94a',n=6)
    return m
def block():
    m=Mesh(); cs=['#e8604c','#36b5a0','#ffc13d']
    for i in range(3):
        y=.6+i*1.1; m.cyl(.72-.04*i,1.06,(0,y,0),lambda P,n:mixc(WD,cs[i],.35)*np.ones((len(P),1)),n=14,bev=.08); [m.cyl(.17,.08,(s*.28,y+.2,.68-.04*i),'#fff7dc',n=14,rot=(90,0,0)) or m.cyl(.09,.1,(s*.28,y+.2,.7-.04*i),'#2a1a10',n=10,rot=(90,0,0)) for s in(-1,1)]; m.box((.2,.3,.3),(0,y,.72),cs[i],GLOSS,r=.06); m.box((.7,.2,.12),(0,y-.28,.64),'#3d2415',r=.05); [m.box((.1,.1,.13),(-.22+k*.145,y-.24,.66),'#fff7dc',r=.02) for k in range(4)]
    for s in(-1,1): m.poly([(0,0),(.9,.35),(1.0,.0),(.7,-.05),(.75,-.3),(.4,-.2),(0,-.4)],.12,cs[1],GLOSS,(s*.55,2.9,0),(0,0 if s>0 else 180,0))
    m.box((2.2,.3,1.4),(0,.1,0),stone,r=.08); return m
def leaf(m,p,L,w,ry,rz,c,droop=.5,mat=MATTE):
    n=6;V=[];F=[]
    for i in range(n+1):
        t=i/n; ww=w*math.sin(math.pi*min(1,t*.9+.1))**.8; x=L*t; y=L*(.35*t-droop*t*t); V+=[[x,y+.12*ww,-ww],[x,y-.03,0],[x,y+.12*ww,ww]]
    for i in range(n):
        for k in(0,1): a=i*3+k;F+=[[a,a+1,a+3],[a+1,a+4,a+3]]
    V=np.array(V);F=np.array(F); F2=F[:,::-1]+len(V); col=lambda P,nn:hx(c)*(.62+.5*np.clip(nn[:,1:2],0,1)); rot=(0,ry,rz)
    m.raw(V,F,col,mat,p,rot,180); m.raw(V-[0,.01,0],F[:,::-1],mixc(c,'#0a3020',.35),mat,p,rot,180)
def palm(seed=0,h=6.):
    m=Mesh(); r=np.random.default_rng(seed); b=r.uniform(-.8,.8); pts=[(0,0,0),(b*.2,h*.35,0),(b*.6,h*.7,.1),(b*1.2,h,.2)]; m.tube(pts,[.3,.2,.17,.15],lambda P,n:hx('#a87444')*(.8+.2*np.sin(P[:,1:2]*15)),n=9,smooth=26)
    for i in range(10): leaf(m,(b*1.2,h,.2),r.uniform(2.3,3.1),.42,i*36+r.uniform(-9,9),r.uniform(-4,24),['#3fae4a','#5cc94f','#2f9a50'][i%3],.62)
    for i in range(3): m.ball(.17,(b*1.2+.2*math.cos(i*2.1),h-.15,.2+.2*math.sin(i*2.1)),'#8a5230',GLOSS,10)
    return m
def bigtree(seed):
    m=Mesh(); m.tube([(0,0,0),(.1,2.5,0),(-.1,5,.1),(0,8,0)],[.7,.42,.38,.3],'#7a5434',n=10,smooth=9); [m.tube([(math.cos(a)*1.3,-.05,math.sin(a)*1.3),(math.cos(a)*.5,.5,math.sin(a)*.5),(0,1.7,0)],[.1,.22,.2],'#7a5434',n=7,smooth=6) for a in(.4,1.9,3.3,4.8)]; r=np.random.default_rng(seed)
    foliage(m,('#176b45','#4fc25a'),[((0,8.6,0),2.5),((2,7.7,.5),1.7),((-2,7.8,-.4),1.8),((.4,7.4,1.8),1.6),((-.4,7.3,-1.7),1.5)],0,seed) if 0 else foliage(m,None,[((0,8.6,0),2.5),((2,7.7,.5),1.7),((-2,7.8,-.4),1.8),((.4,7.4,1.8),1.6)],('#176b45','#5fd05c'),seed)
    for i in range(6): a=i*1.05; m.tube([(math.cos(a)*1.6,7.2,math.sin(a)*1.6),(math.cos(a)*1.7,5.4-i%3*.7,math.sin(a)*1.6)],.045,'#3f9a45',n=5)
    return m
def temple():
    m=Mesh(); 
    for i in range(6): w=13-i*2; m.box((w,1.7,w*.8),(0,.85+i*1.7,-5.5),stone,r=.12,sub=(5,1,4))
    m.box((3.2,.5,11*.55),(0,10.6,-5.5),stone,r=.1); m.box((2.8,2.6,3),(0,11.6,-5.5),stone,r=.1); m.box((1.2,1.8,.2),(0,11.4,-3.98),'#5dffc8',GLOW,r=.05); m.box((3.8,.5,3.8),(0,13.1,-5.5),stone,r=.1)
    for i in range(14): m.box((3,.75,.62),(0,.35+i*.73,-.55-i*.37),mixc(ST,'#fff',.12),r=.04)
    [m.box((.7,10.8,.7),(s*1.9,5.2,-3.0),stone,r=.08,rot=(-27,0,0)) for s in(-1,1)]; [m.rock((1.1,.5,.9),(x,y,z),MO,k,.3,1) for k,(x,y,z) in enumerate([(-4.6,1.8,-1.2),(4.4,3.5,-2.2),(-3.0,5.2,-2.6),(3.4,1.8,-1)])]; return m
def head():
    m=Mesh(); m.box((3.0,3.4,2.4),(0,1.9,-1.2),stone,r=.5,seg=3,sub=(3,4,2)); m.box((3.4,.6,2.7),(0,3.4,-1.2),stone,r=.15); [m.box((.8,.35,.3),(s*.7,2.5,.02),'#30402c',r=.08) or m.box((.5,.16,.1),(s*.7,2.48,.12),'#5dffc8',GLOW,r=.03) for s in(-1,1)]; m.box((.6,1.3,.8),(0,1.95,.1),stone,r=.18,seg=2); m.box((1.7,.4,.3),(0,.95,.05),'#30402c',r=.1); m.box((1.9,.24,.5),(0,1.25,.1),stone,r=.1); m.box((1.9,.24,.5),(0,.65,.1),stone,r=.1); [m.rock((.8,.3,.6),(x,3.8,-1),MO,k,.3,1) for k,x in enumerate((-.9,.6))]; return m
def column(seed):
    m=Mesh(); h=[4.6,2.8,3.6][seed%3]; m.box((1.3,.4,1.3),(0,.2,0),stone,r=.06); k=int(h/.9); [m.cyl(.45,.88,(.02*(i%2),.85+i*.9,0),stone,n=12,bev=.05) for i in range(k)]; 
    if seed%3==0: m.box((1.4,.4,1.4),(0,.6+k*.9,0),stone,r=.08); m.rock((.6,.25,.6),(0,.9+k*.9,0),MO,2,.3,1)
    return m
def bush(seed):
    m=Mesh(); r=np.random.default_rng(seed); [leaf(m,(0,.05,0),r.uniform(1.0,1.6),.3,i*40+r.uniform(-10,10),r.uniform(25,55),['#2f9a50','#4fbf4a','#76d04a'][i%3],.55) for i in range(9)]
    if seed%2:
        for i in range(3): a=i*2.1; p=(math.cos(a)*.45,.95+.15*i,math.sin(a)*.45); m.tube([(0,.1,0),p],.03,'#3f9a45',n=5); [m.ball((.17,.06,.1),(p[0]+math.cos(k*1.257)*.15,p[1],p[2]+math.sin(k*1.257)*.15),['#ff5d9e','#ffb52e','#b46bff'][i],n=7,rot=(0,-k*72,0)) for k in range(5)]; m.ball(.08,p,'#ffe27a',n=8)
    return m
def shroom(): m=Mesh(); [(m.lathe([(.3*s,0),(.2*s,.6*s),(.17*s,1.3*s)],(x,0,z),'#fff0d8',n=12),m.lathe([(.1*s,1.15*s),(1.0*s,1.1*s),(1.05*s,1.25*s),(.75*s,1.75*s),(0,2.0*s)],(x,0,z),c,GLOSS,20),[m.ball((.16*s,.05*s,.16*s),(x+math.cos(a)*.68*s,1.66*s,z+math.sin(a)*.68*s),'#fff7dc',n=9,rot=(0,0,0)) for a in np.linspace(0,6.28,6)[:-1]]) for x,z,s,c in((0,0,1.5,'#ff4f7a'),(1.6,.6,.8,'#8d5bff'),(-1.3,.7,.65,'#36c9c6'))]; return m
def fall():
    m=Mesh(); [m.rock((3.4,5.5+i%2,2.8),(x,4.6,-3.6-abs(x)*.2),lambda P,n:hx('#7f8f74')*(.7+.35*np.clip(P[:,1:2]/9,0,1))+(hx(MO)-hx('#7f8f74'))*np.clip(n[:,1:2]-.4,0,1),i+3,.22,2) for i,x in enumerate((-5,-2.4,2.6,5.2))]; m.rock((3,5,2.6),(0,3.9,-4.4),'#7f8f74',9,.15,2)
    m.poly([(-1.3,0),(1.3,0),(1.1,9),(-1.1,9)],.4,lambda P,n:hx('#7fe0ff')*(.75+.35*np.sin(P[:,0:1]*9)**2),GLOSS,(0,.0,-1.7),(-4,0,0)); m.cyl(2.6,.3,(0,.1,-.4),'#4fc3ee',GLOSS,24); [m.ball(.5,(math.cos(a)*1.4,.2,-1.0+math.sin(a)*.5),'#f4fdff',n=8) for a in np.linspace(0,3.14,6)]; [m.rock(.6,(math.cos(a)*2.7,.15,-.3+math.sin(a)*2.5),'#8b9a80',int(a*9),.25,1) for a in np.linspace(0,3.14,7)]; return m
def fence():
    m=Mesh(); m.box((.6,.7,10),(0,.25,-5),stone,r=.1,sub=(1,1,8),skip='z+z-'); r=np.random.default_rng(3); [m.box((.75,r.uniform(.3,.8),1.1),(0,.6,-.8-i*1.7),stone,r=.1) for i in range(6)]; [m.rock((.45,.2,.6),(0,.75+.2*(i%2),-1.4-i*2.1),MO,i,.35,1) for i in range(5)]; return m
def ground(): 
    m=Mesh(); m.box((14,.4,10),(-7,-.05,-5),lambda P,n:hx('#6fb23f')*(.86+.14*noise3(P,1.3)[:,None]),r=0,sub=(8,1,6),skip='y-z+z-'); r=np.random.default_rng(6)
    for i in range(60): x,z=-r.uniform(.6,13),-r.uniform(.1,9.9); [m.poly([(-.05,0),(.05,0),(.02*(k-1),.42)],.01,['#58a336','#8ed14e','#4c9634'][k],pos=(x+(k-1)*.07,.12,z),rot=(0,k*50,(k-1)*16)) for k in range(3)]
    return m
def bridge():
    m=Mesh(); [m.box((2.2,8,2.6),(s*6.2,4,0),stone,r=.15,sub=(1,5,1)) for s in(-1,1)]; m.box((15.5,1.4,3),(0,8.4,0),stone,r=.15,sub=(8,1,1)); m.box((4,1.4,2.6),(0,9.7,0),stone,r=.12); m.cyl(.75,.3,(0,9.7,1.3),'#e8c35a',GLOSS,24,rot=(90,0,0)); m.cyl(.42,.36,(0,9.7,1.3),'#5dffc8',GLOW,20,rot=(90,0,0))
    for i in range(13): x=-6+i; l=.5+.7*((i*5)%4)/3; m.tube([(x,7.8,1.4),(x+.05,7.7-l,1.4)],[.06,.03],MO,n=5); leaf(m,(x,7.8,1.45),.6,.16,-90,-30,'#5cc94f',.7)
    return m
def sky():
    o=[]
    for i,(w,h) in enumerate([(26,24),(34,32),(22,40)]): m=Mesh(); m.rock((w*.6,h,w*.45),(0,0,0),lambda P,n:mixc('#3f8f78','#8fd0b0',.3)*np.ones((len(P),1))*(.7+.3*np.clip(n[:,1:2]+.3,0,1)),i+1,.2,2); o.append(m)
    return o
def build():
    it={'track':track(),'t1':cart(),'t2':slab(),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':temple(),'b2':fall(),'b3':bigtree(1),'b4':bigtree(4),'b5':head(),'tree':palm(1),'tree2':palm(2,7.2),'p1':column(0),'p2':column(1),'p3':bush(0),'p4':bush(1),'p5':shroom(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(2.2 if k[0]=='b' else .9,.75,20,ground=k!='track')
    save('../models/jungle.txt',it)
if __name__=='__main__': build()

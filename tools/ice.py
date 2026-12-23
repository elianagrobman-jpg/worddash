from common import *
from city import train,lamp
SN='#f3f9ff';SH='#a9c6ee';IC='#8fdcff';IC2='#3f9be0'
snow=lambda P,n:hx(SH)+(hx(SN)-hx(SH))*np.clip(n[:,1:2]*.6+.45,0,1)
ice=lambda P,n:hx(IC2)+(hx('#c9f4ff')-hx(IC2))*np.clip(n[:,1:2]*.4+.35+P[:,1:2]*.12,0,1)
def cap_(m,size,pos,seed=0):
    V=np.array(size); m.box(size,pos,snow,r=min(size)*.48,seg=2,sub=(5,1,6))
def track():
    m=rail_tile('#dfeafa','#7a5a48','#b9cbe0','#c4d8f2'); r=np.random.default_rng(2); [m.rock((r.uniform(.2,.5),.1,r.uniform(.2,.5)),(r.choice([-1.3,1.3,-4.2,4.2])+r.uniform(-.2,.2),.03,-r.uniform(.3,9.7)),snow,i,.25,1,flat=False) for i in range(22)]; return m
def itrain(c1,c2,c3):
    m=train(c1,c2,c3,roof=SN); m.box((2.1,.22,11.6),(0,3.04,-6),snow,r=.1,seg=2,sub=(3,1,12)); r=np.random.default_rng(3)
    for i in range(20): 
        s=1 if i%2 else -1; m.lathe([(0,-r.uniform(.2,.5)),(.06,0)],(s*1.12,2.92,-.5-i*.58),ice,GLOSS,6)
    return m
def iceblock(L=12.):
    m=Mesh(); m.box((2.2,2.9,L-.1),(0,1.5,-L/2),ice,GLOSS,r=.25,seg=2,sub=(2,3,8)); m.box((2.3,.3,L),(0,3.0,-L/2),snow,r=.14,seg=2,sub=(3,1,10))
    for s in(-1,1): [m.box((.05,r0,.12),(s*1.1,1.6,-1-i*1.3),'#e6fbff',GLOSS,r=0,rot=(25,0,0)) for i,r0 in enumerate([1.2,.6,1.5,.8,1.1,.5,1.3,.9])]
    # a frozen fish and a mammoth silhouette for fun
    for z0 in(.0,): m.ball((.5,.3,.05),(0,1.7,z0-.01),'#ff8a4a',GLOSS,16); m.poly([(.4,0),(.75,.25),(.75,-.25)],.06,'#ff8a4a',GLOSS,(0,1.7,z0)); m.ball(.07,(-.25,1.78,z0+.04),'#1a2a44',GLOSS,8)
    [m.lathe([(0,-.5),(.09,0)],(x,2.9,.0),ice,GLOSS,6) for x in(-.9,-.55,-.1,.4,.85)]; return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.poly([(0,0),(6,0),(6,3.05)],2.1,ice,GLOSS,rot=(0,90,0)); m.push((0,1.55,-3),(math.degrees(a),0,0)); m.box((2.3,.2,ln),(0,.0,0),snow,r=.09,seg=2,sub=(2,1,6)); [m.box((.18,.03,.85),(s*.3,.11,ln/2-.8-i*1.2),'#ff5d73',GLOSS,r=0,rot=(0,s*45,0)) for s in(-1,1) for i in range(5)]; m.pop(); return m
def low():
    m=Mesh(); m.box((2.3,.8,.7),(0,.4,0),ice,GLOSS,r=.16,seg=2,sub=(3,1,1)); m.box((2.4,.26,.85),(0,.85,0),snow,r=.12,seg=2,sub=(4,1,1)); [m.box((.34,.3,.72),(-.85+i*.57,.42,.02),mixc(IC,'#fff',.3),GLOSS,r=.05) for i in range(4)]; return m
def high():
    m=Mesh(); [m.lathe([(.34,0),(.24,.6),(.2,2.8)],(s*1.05,0,0),ice,GLOSS,9,flat=True) for s in(-1,1)]; m.box((2.7,1.2,.55),(0,2.0,0),ice,GLOSS,r=.18,seg=2,sub=(4,1,1)); m.box((2.8,.3,.7),(0,2.66,0),snow,r=.14,seg=2,sub=(4,1,1)); [m.lathe([(0,-(.12+.16*((i*3)%4)/3)),(.1,.02)],(-1+i*.25,1.42,.05),ice,GLOSS,6) for i in range(9)]; m.poly([(-.15,.38),(.15,.38),(.15,0),(.36,0),(0,-.4),(-.36,0),(-.15,0)],.05,'#ff5d73',GLOSS,(0,2.05,.29)); return m
def block():
    m=Mesh(); m.ball((.95,.85,.9),(0,.75,0),snow,n=20); m.ball(.66,(0,1.95,0),snow,n=18); m.ball(.48,(0,2.85,0),snow,n=16); [m.ball(.07,(s*.17,2.97,.42),'#1a2238',GLOSS,8) for s in(-1,1)]; m.lathe([(.085,0),(0,.5)],(0,2.83,.44),'#ff8a2e',GLOSS,9,rot=(90,0,0)); [m.ball(.04,(math.sin(a)*.24,2.72-math.cos(a)*.1,.44),'#1a2238',n=6) for a in np.linspace(-1.1,1.1,5)]
    m.torus(.44,.12,(0,2.5,0),'#ff4f5e',MATTE,22,8); m.box((.24,.75,.12),(.25,2.1,.6),'#ff4f5e',r=.04,rot=(-10,0,8)); [m.ball(.08,(0,1.7+i*.3,.66-.05*i),'#1a2238',GLOSS,8) for i in range(3)]; m.cyl(.6,.07,(0,3.2,0),'#2f3a5c',n=20); m.cyl(.4,.55,(0,3.5,0),'#2f3a5c',n=18,bev=.03); m.cyl(.415,.12,(0,3.3,0),'#ff4f5e',n=18); [m.tube([(s*.6,2.1,0),(s*1.05,2.45,.1),(s*1.25,2.75,.12)],[.05,.04,.02],'#6b4426',n=6) for s in(-1,1)]; return m
def pine(seed,h=6.):
    m=Mesh(); m.cyl(.24,1.2,(0,.6,0),'#6b4a34',n=8); k=4; r=np.random.default_rng(seed)
    for i in range(k):
        y=1.0+i*h*.2; w=1.9*(1-i/(k+.9)); t=np.linspace(0,2*math.pi,19); hh=h*.34
        m.lathe([(w*.35,0),(w,-.12),(w*.92,.08),(w*.25,hh*.75),(0,hh)],(0,y,0),lambda P,n:hx('#1f6f6a')*(.7+.4*np.clip(n[:,1:2],0,1)),n=12,ang=60); m.lathe([(w*.98,.0),(w*.9,.16),(w*.27,hh*.8),(0,hh+.08)],(0,y+.05,0),lambda P,n:snow(P,n),n=9,ang=60,rot=(0,r.uniform(0,40),0),scale=(.96,1,.96)) if i%1==0 else 0
    return m
def igloo():
    m=Mesh(); 
    for i in range(6): a0,a1=i*math.pi/12,(i+1)*math.pi/12; R0=3.0; m.lathe([(R0*math.cos(a0),R0*math.sin(a0)+.02),(R0*math.cos(a1),R0*math.sin(a1)-.02)],(0,0,-3),lambda P,n:snow(P,n)*(.93+.07*((i%2)*2-1)),n=24); m.lathe([(R0*math.cos(a1)-.04,0),(R0*math.cos(a1)-.02,.05)],(0,R0*math.sin(a1)-.025,-3),SH,n=24)
    m.torus(1.05,.34,(0,.2,.1),snow,MATTE,18,8,rot=(90,0,0)); m.cyl(1.0,.3,(0,.2,-.1),'#ffc56b',GLOW,20,rot=(90,0,0)); [m.box((.05,.8,.1),(x,2.9+.2,-3),'#6b4426',r=0) for x in(.0,)]; m.poly([(0,0),(.9,.22),(0,.45)],.03,'#ff4f5e',GLOSS,(0,3.1,-3)); return m
def cabin(c,c2,seed):
    m=Mesh(); m.box((6,3.4,5),(0,1.7,-2.7),lambda P,n:hx(c)*(.84+.16*np.sin(P[:,1:2]*15)),r=.06,sub=(1,18,1)); m.poly([(-3.0,3.2),(3.0,3.2),(0,6.0)],4.9,c,pos=(0,0,-2.7))
    for s in(-1,1): m.box((4.7,.24,6.0),(s*1.85,4.75,-2.7),c2,r=.05,rot=(0,0,-s*43)); m.box((4.75,.32,6.1),(s*1.9,4.98,-2.7),snow,r=.15,seg=2,sub=(4,1,4),rot=(0,0,-s*43))
    m.box((1.3,2.3,.14),(-1.3,1.2,-.18),c2,r=.04); m.ball(.07,(-.85,1.2,-.08),'#ffd23d',METAL,8); m.torus(.35,.1,(-1.3,1.75,-.08),'#2f9a50',MATTE,16,6,rot=(90,0,0)); [m.ball(.05,(-1.3+math.cos(a)*.35,1.75+math.sin(a)*.35,.02),'#ff4f5e',GLOSS,6) for a in np.linspace(0,6.28,7)[:-1]]
    for x,y in((1.3,1.8),(0,4.2)): m.box((1.4,1.25,.16),(x,y,-.2),SN,r=.04); m.box((1.15,1.0,.2),(x,y,-.18),'#ffcf6b',GLOW,r=0); m.box((.09,1.0,.24),(x,y,-.17),SN,r=0); m.box((1.15,.09,.24),(x,y,-.17),SN,r=0); m.box((1.5,.16,.4),(x,y-.68,-.1),snow,r=.07)
    m.box((.8,1.8,.8),(1.8,5.7,-3.6),'#a8604a',r=.04); m.box((.95,.25,.95),(1.8,6.65,-3.6),snow,r=.1); [m.ball(.09,(-2.9+i*.58,3.15-.12*math.sin(i*math.pi/2.5)**2,-.02),['#ff4f5e','#ffd23d','#4dd0ff','#6fe04a'][i%4],GLOW,7) for i in range(11)]; return m
def crystals(seed):
    m=Mesh(); r=np.random.default_rng(seed); [m.lathe([(0,0),(.45*s,0),(.55*s,1.6*s),(0,2.6*s)],(x,-.05,z),lambda P,n:mixc(IC2,'#9a7bff',seed%2*.6)*(.6+.6*np.clip(n[:,1:2]*.4+n[:,0:1]*.3+.5,0,1)),GLOSS,6,rot=(rx,0,rz),flat=True) for x,z,s,rx,rz in((0,0,1.5,0,4),(.8,.3,1.0,8,-24),(-.8,.2,1.1,6,22),(.2,.8,.7,28,-6),(-.3,-.6,.8,-20,10))]; [m.rock((.7,.25,.6),(math.cos(a)*1.0,.0,math.sin(a)*.9),snow,int(a*5),.2,1,flat=False) for a in(0,1.5,3,4.6)]; return m
def drift(): m=Mesh(); [m.ball((w,h,d),(x,-.1,z),snow,n=16) for x,z,w,h,d in((0,0,1.8,.8,1.2),(1.4,.4,1.1,.5,.9),(-1.3,.2,1.2,.55,.8))]; return m
def penguin(): m=Mesh(); [(m.push((x,0,z),(0,a,0),s),m.ball((.36,.5,.32),(0,.52,0),'#26345e',GLOSS,14),m.ball((.27,.4,.2),(0,.48,.15),SN,n=12),m.ball((.27,.25,.25),(0,1.05,0),'#26345e',GLOSS,14),m.ball((.17,.15,.1),(0,1.02,.18),SN,n=10),[m.ball(.045,(t*.09,1.1,.25),'#10162c',GLOSS,8) for t in(-1,1)],m.lathe([(.06,0),(0,.16)],(0,1.0,.25),'#ffb02e',GLOSS,8,rot=(95,0,0)),[m.ball((.13,.05,.18),(t*.15,.05,.1),'#ffb02e',n=8) for t in(-1,1)],[m.ball((.06,.28,.14),(t*.37,.55,0),'#26345e',GLOSS,8,rot=(0,0,t*18)) for t in(-1,1)],m.torus(.24,.06,(0,.86,0),c,MATTE,14,6),m.pop()) for x,z,a,s,c in((0,0,10,1.15,'#ff4f5e'),(.9,.35,-25,.85,'#36c9c6'),(-.85,.2,30,.75,'#ffd23d'))]; return m
def fence():
    m=Mesh(); m.box((.7,.6,10),(0,.2,-5),snow,r=.24,seg=2,sub=(1,1,9),skip='z+z-'); [m.lathe([(.06,0),(.06,1.5),(.09,1.6),(0,1.72)],(0,0,-1-i*2),lambda P,n:np.where((np.sin(P[:,1:2]*14)>0),hx('#ff4f5e'),hx('#ffffff')),GLOSS,8) for i in range(5)]
    for i in range(5): z=-1-i*2; m.tube([(0,1.5,z),(0,1.15,z-1),(0,1.5,z-2)],.02,'#2f3a5c',n=4,smooth=6); [m.ball(.08,(0,1.42-.28*math.sin((k+1)*math.pi/4),z-(k+1)*.5),['#ff4f5e','#ffd23d','#4dd0ff'][(i+k)%3],GLOW,6) for k in range(3)]
    return m
def ground(): 
    m=Mesh(); r=np.linspace(0,14,15);V=[];F=[]
    zs=np.linspace(0,-10,9)
    for i,x in enumerate(r):
        for z in zs: V.append([-x,.12+.22*math.sin(x*.8)*(x>1)*math.sin(z*math.pi/5)**2+.05*x*(x>1),z])
    for i in range(14):
        for j in range(8): a=i*9+j;F+=[[a,a+1,a+9],[a+1,a+10,a+9]]
    V=np.array(V);F=np.array(F); m.raw(V,F,snow,MATTE,ang=180); m.box((.3,.5,10),(0,-.05,-5),SN,r=.05,skip='y-z+z-'); return m
def bridge():
    m=Mesh(); t=np.linspace(0,math.pi,15); o=[(math.cos(a)*7.4,math.sin(a)*9.2) for a in t]; i=[(math.cos(a)*5.5,math.sin(a)*7.3) for a in t[::-1]]; m.poly(o+i,2.6,ice,GLOSS,bev=.2,smooth=40); [m.rock((1.4,.6,1.6),(math.cos(a)*7.2,math.sin(a)*9.1+.1,0),snow,int(a*7),.15,1,flat=False) for a in np.linspace(.5,2.64,8)]; [m.lathe([(0,-(.6+.5*((k*3)%4)/3)),(.16,.1)],(math.cos(a)*5.6,math.sin(a)*7.35,.6*((k%2)*2-1)),ice,GLOSS,6) for k,a in enumerate(np.linspace(.7,2.44,12))]; return m
def sky():
    o=[]
    for i,(w,h) in enumerate([(30,38),(24,28),(36,50)]):
        m=Mesh(); m.lathe([(w*.62,-2),(w*.36,h*.45),(w*.17,h*.72),(0,h)],color=lambda P,n:np.where(P[:,1:2]>h*.5+noise3(P,.25)[:,None]*h*.12,hx('#f6fbff'),hx('#8fb0e0'))*(.82+.18*np.clip(n[:,0:1]+.5,0,1)),n=9,flat=True); o.append(m)
    return o
def build():
    it={'track':track(),'t1':itrain('#e8455e','#ffffff','#ffd23d'),'t2':iceblock(),'t3':itrain('#2f8fe0','#ffffff','#ff5d73'),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':cabin('#b5653a','#2f9a78',1),'b2':igloo(),'b3':cabin('#c9563f','#2f5fb0',2),'b4':crystals(2),'tree':pine(1),'tree2':pine(2,8.),'p1':crystals(1),'p2':drift(),'p3':penguin(),'lamp':lamp(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(1.8 if k[0]=='b' else .8,.6,20,ground=k!='track')
    save('../models/ice.txt',it)
if __name__=='__main__': build()

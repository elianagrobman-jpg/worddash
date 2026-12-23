from common import *
W='#eef2fb';N='#2c3566';CY='#4df3ff';PK='#ff5db8';YE='#ffd23d';GY='#8f9cc4'
def track():
    m=Mesh(); m.box((8.8,.5,10),(0,-.25,-5),grad('#1a2048','#343f7c',-.4,0),GLOSS,r=0,skip='y-z+z-')
    for i in range(5): m.box((8.5,.05,1.86),(0,.0,-1-i*2),'#3d4a8e',GLOSS,r=.02,sub=(1,1,1))
    for x,c in((-L,CY),(0,PK),(L,CY)):
        for d in(-.7,.7): m.box((.1,.08,10),(x+d,.06,-5),c,GLOW,r=0,skip='y-z+z-')
        m.box((1.1,.06,10),(x,.02,-5),'#2a3368',GLOSS,r=0,skip='y-z+z-'); [m.poly([(-.3,-.12),(0,.1),(.3,-.12),(.3,.03),(0,.25),(-.3,.03)],.02,'#5a6bc0',GLOSS,(x,.06,-1.2-i*2.5),(-90,0,0)) for i in range(4)]
    [m.box((.5,.45,10),(x,0,-5),W,GLOSS,r=.08,skip='z+z-y-') or m.box((.08,.06,10),(x,.24,-5),CY,GLOW,r=0,skip='z+z-') for x in(-4.35,4.35)]; return m
def shuttle(c1,c2,L=12.):
    m=Mesh(); z=-L/2; m.box((2.2,2.3,L-.1),(0,1.75,z),W,GLOSS,r=.45,seg=3,sub=(1,1,6)); m.box((2.26,.5,L-1.2),(0,1.25,z),c1,GLOSS,r=.12,sub=(1,1,4)); m.box((1.7,.2,L-.3),(0,3.0,z),'#cdd6ee',GLOSS,r=.06,sub=(1,1,5)); [m.box((1.2,.05,.9),(0,3.12,-1.6-i*2.9),'#8f9cc4',GLOSS,r=.02) for i in range(4)]; m.box((1.6,.4,L-1.5),(0,.45,z),N,r=.1); [m.box((.5,.14,1.6),(s*.7,.2,zz),CY,GLOW,r=.04) for s in(-1,1) for zz in(-2.2,-L+2.2)]
    for s in(-1,1): [m.cyl(.36,.08,(s*1.1,2.15,-1.8-i*2.1),c2,GLOSS,18,rot=(0,0,90)) or m.cyl(.27,.1,(s*1.1,2.15,-1.8-i*2.1),'#20305e',WINDOW,18,rot=(0,0,90)) for i in range(5)]; m.poly([(0,0),(2.4,0),(1.9,1.0),(1.1,1.0)],.12,c2,GLOSS,(s*1.12,1.0,-L+3.4),(0,90,0))
    for z0,ry in((0,0),(-L,180)): m.push((0,0,z0),(0,ry,0)); m.box((1.7,.75,.12),(0,2.15,-.02),'#17224a',WINDOW,r=.2,seg=2) if ry==0 else [m.cyl(.42,.3,(s*.5,1.8,.05),N,METAL,18,rot=(90,0,0)) or m.cyl(.32,.1,(s*.5,1.8,.18),'#7fd8ff',GLOW,16,rot=(90,0,0)) for s in(-1,1)]; [m.cyl(.15,.1,(s*.72,1.25,.0),'#fff6cf',GLOW,14,rot=(90,0,0)) for s in(-1,1)]; m.box((.9,.2,.12),(0,1.25,.0),c2,GLOSS,r=.05); m.pop()
    return m
def cargo(L=12.):
    m=Mesh(); cs=['#ff7a4a','#36c9c6','#8d5bff']
    for i in range(3):
        z=-2-i*4; m.box((2.2,2.7,3.8),(0,1.65,z),cs[i],GLOSS,r=.12,sub=(1,1,1)); [m.box((2.26,2.76,.16),(0,1.65,z+k*1.5),W,GLOSS,r=.04) for k in(-1,1)]; [m.box((.06,1.2,1.7),(s*1.1,1.7,z),mixc(cs[i],'#fff',.3),GLOSS,r=.03) for s in(-1,1)]; [m.box((.08,.18,.9),(s*1.12,1.0,z),YE,GLOW,r=0) for s in(-1,1)]
    m.box((2.0,.35,L-.2),(0,.28,-L/2),N,r=.08); m.box((2.1,.14,L-.1),(0,3.04,-L/2),'#cdd6ee',GLOSS,r=.05,sub=(1,1,6)); m.box((1.4,.7,.06),(0,1.8,0-.08),YE,GLOSS,r=.05); m.poly([(-.28,-.22),(.28,-.22),(0,.28)],.05,N,pos=(0,1.78,-.04)); return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.poly([(0,0),(6,0),(6,3.05)],2.0,grad('#252e62','#5a6bc0',0,3),GLOSS,rot=(0,90,0)); m.push((0,1.55,-3),(math.degrees(a),0,0)); m.box((2.24,.15,ln),(0,0,0),'#3d4a8e',GLOSS,r=.05); [m.box((.1,.08,ln),(s*1.05,.1,0),PK,GLOW,r=0) for s in(-1,1)]; [m.box((.18,.03,.85),(s*.3,.09,ln/2-.8-i*1.2),CY,GLOW,r=0,rot=(0,s*45,0)) for s in(-1,1) for i in range(5)]; m.pop(); return m
def low():
    m=Mesh(); [m.box((.36,1.15,.5),(s*1.0,.57,0),W,GLOSS,r=.1,seg=2) or m.box((.38,.12,.52),(s*1.0,.95,0),PK,GLOSS,r=.03) or m.ball(.1,(s*1.0,1.22,0),PK,GLOW,10) for s in(-1,1)]; [m.cyl(.06,1.75,(0,y,0),'#ff4f8b',GLOW,8,rot=(0,0,90)) for y in(.3,.58,.86)]; return m
def high():
    m=Mesh(); [m.box((.34,2.8,.46),(s*1.05,1.4,0),W,GLOSS,r=.1,seg=2) or m.box((.1,2.2,.02),(s*1.05,1.4,.24),CY,GLOW,r=0) for s in(-1,1)]; m.box((2.5,1.2,.4),(0,1.95,0),N,GLOSS,r=.12,seg=2); m.box((2.2,.9,.42),(0,1.95,0),'#1a2148',GLOSS,r=.08); m.poly([(-.14,.36),(.14,.36),(.14,0),(.34,0),(0,-.38),(-.34,0),(-.14,0)],.04,CY,GLOW,(0,1.97,.22)); [m.cyl(.04,.06,(-.95+i*.38,1.3,0),PK,GLOW,8) for i in range(6)]; m.cyl(.045,1.8,(0,1.24,0),PK,GLOW,8,rot=(0,0,90)); return m
def block():
    m=Mesh(); m.cyl(1.05,.3,(0,.15,0),N,GLOSS,20,bev=.06); m.torus(.95,.06,(0,.32,0),PK,GLOW,24,6); m.ball((.95,.9,.95),(0,1.75,0),W,GLOSS,22); m.torus(.98,.09,(0,1.75,0),'#ff7a4a',GLOSS,26,8); m.cyl(.45,.2,(0,1.85,.82),N,GLOSS,20,rot=(80,0,0)); m.cyl(.32,.1,(0,1.87,.92),'#ff4f5e',GLOW,18,rot=(80,0,0)); [m.tube([(s*.6,2.4,0),(s*.9,3.0,0)],.04,GY,METAL,6) or m.ball(.12,(s*.92,3.05,0),YE,GLOW,10) for s in(-1,1)]; return m
def tower(seed,c,h):
    m=Mesh(); m.lathe([(2.6,0),(2.3,.6),(1.5,h*.35),(1.35,h*.7),(2.4,h*.78),(2.6,h*.86),(2.2,h*.94),(.6,h),(0,h)],(0,0,-3),W,GLOSS,22); m.lathe([(2.45,h*.785),(2.66,h*.86),(2.42,h*.905)],(0,0,-3),'#17224a',WINDOW,22,scale=(1.01,1,1.01)); [m.torus(r0,.12,(0,h*y,-3),c,GLOW if k else GLOSS,24,6) for k,(r0,y) in enumerate(((1.62,.3),(1.46,.5),(2.4,.775)))]; m.cyl(.05,3,(0,h+1.4,-3),GY,METAL,6); m.ball(.18,(0,h+2.9,-3),c,GLOW,10)
    for i in range(5): [m.box((.5,.7,.1),(math.sin(a)*1.5,h*.42+i*.0+.9*(i%3),-3+math.cos(a)*1.5),YE,GLOW,r=.05,rot=(0,math.degrees(a),0)) for a in(i*1.3-.6,)]
    return m
def dome(c):
    m=Mesh(); m.cyl(4.2,.9,(0,.45,-4.2),W,GLOSS,30,bev=.12); m.torus(4.2,.12,(0,.75,-4.2),c,GLOW,32,6); m.lathe([(3.8,.9),(3.6,2.0),(2.8,3.2),(1.5,4.1),(0,4.4)],(0,0,-4.2),'#5aa6e8',WINDOW,24,ang=60); [m.tube([(math.cos(a)*3.84,.9,-4.2+math.sin(a)*3.84),(math.cos(a)*3.63,2.0,-4.2+math.sin(a)*3.63),(math.cos(a)*2.84,3.25,-4.2+math.sin(a)*2.84),(0,4.46,-4.2)],.07,W,GLOSS,5,smooth=9) for a in np.linspace(0,6.283,9)[:-1]]; m.box((1.8,2.0,1.2),(0,1.0,-.1),W,GLOSS,r=.2,seg=2); m.box((1.1,1.4,.1),(0,.95,.5),c,GLOW,r=.05); return m
def rocket():
    m=Mesh(); m.lathe([(0,1.2),(.9,1.2),(1.35,2.4),(1.45,5),(1.1,8),(.5,9.8),(0,10.4)],(0,0,-2.5),lambda P,n:np.where(P[:,1:2]>7.9,hx('#ff4f5e'),np.where((P[:,1:2]>2.38)&(P[:,1:2]<2.42),hx('#ff4f5e'),hx(W))),GLOSS,22); m.torus(1.46,.1,(0,4.9,-2.5),'#ff4f5e',GLOSS,26,8); m.torus(.6,.12,(0,6.2,-1.24),YE,METAL,20,8,rot=(82,0,0)); m.cyl(.55,.12,(0,6.2,-1.26),'#17224a',WINDOW,20,rot=(82,0,0)); [m.poly([(.9,2.8),(2.5,.3),(2.5,0),(1.9,0),(1.0,1.3)],.2,'#ff4f5e',GLOSS,(0,0,-2.5),(0,a,0),bev=.04) for a in(30,120,210,300)]; m.lathe([(.55,1.2),(.9,.45),(.7,.45)],(0,0,-2.5),N,METAL,18); m.cyl(2.8,.24,(0,.1,-2.5),GY,GLOSS,24); return m
def dish(): m=Mesh(); m.lathe([(1.0,0),(.8,.3),(.3,.5),(.25,2.2)],color=W,mat=GLOSS,n=14); m.push((0,2.6,0),(48,25,0)); m.lathe([(.2,0),(1.2,.3),(1.9,.95),(2.0,1.0),(1.15,.42),(0,.12)],color=W,mat=GLOSS,n=24); m.torus(1.97,.06,(0,.98,0),PK,GLOW,26,6); m.cyl(.04,1.4,(0,.8,0),GY,METAL,6); m.ball(.15,(0,1.5,0),YE,GLOW,10); m.pop(); return m
def cryst(seed): m=Mesh(); c=[CY,PK][seed%2]; [m.lathe([(0,0),(.3*s,0),(.38*s,1.5*s),(0,2.3*s)],(x,-.05,z),lambda P,n:hx(c)*(.35+.6*np.clip(n[:,1:2]*.4+n[:,0:1]*.3+.5,0,1)),GLOW,6,rot=(rx,0,rz),flat=True) for x,z,s,rx,rz in((0,0,1.4,0,4),(.7,.2,.9,8,-24),(-.7,.1,1.0,6,22),(.1,.6,.6,28,-6))]; m.rock((1.2,.3,1.0),(0,0,0),'#5a4a94',seed,.2,1); return m
def rover(): m=Mesh(); m.box((1.7,.5,2.6),(0,.85,0),W,GLOSS,r=.14,seg=2); m.box((1.74,.16,2.4),(0,.75,0),'#ff7a4a',GLOSS,r=.04); [m.cyl(.42,.32,(s*1.0,.42,z),N,n=16,rot=(0,0,90)) or m.cyl(.2,.35,(s*1.0,.42,z),YE,GLOSS,12,rot=(0,0,90)) for s in(-1,1) for z in(-1,0,1)]; m.ball((.6,.5,.7),(0,1.3,.2),'#5aa6e8',WINDOW,16); m.tube([(0,1.1,-.9),(0,2.2,-.9)],.05,GY,METAL,6); m.box((.6,.35,.3),(0,2.35,-.9),W,GLOSS,r=.08); [m.cyl(.09,.08,(s*.15,2.37,-.74),CY,GLOW,10,rot=(90,0,0)) for s in(-1,1)]; return m
def lampn(): m=Mesh(); m.lathe([(.3,0),(.26,.2),(.08,.4),(.07,3.8)],color=W,mat=GLOSS,n=10); m.torus(.45,.07,(0,4.2,0),CY,GLOW,20,6,rot=(90,0,0)); m.ball(.2,(0,4.2,0),PK,GLOW,12); return m
def fence(): m=Mesh(); m.box((.4,.6,10),(0,.2,-5),W,GLOSS,r=.12,seg=2,skip='z+z-'); m.box((.44,.1,10),(0,.3,-5),PK,GLOW,r=0,skip='z+z-'); [m.box((.3,1.3,.3),(0,.75,-1.25-i*2.5),W,GLOSS,r=.08) or m.ball(.13,(0,1.5,-1.25-i*2.5),CY,GLOW,9) for i in range(4)]; m.box((.05,.5,10),(0,.95,-5),'#6fc8ff',WINDOW,r=0,skip='z+z-'); return m
def ground():
    m=Mesh(); m.box((14,.4,10),(-7,-.05,-5),lambda P,n:hx('#6a5cc0')*(.84+.16*noise3(P,.9)[:,None]),r=0,sub=(8,1,6),skip='y-z+z-'); r=np.random.default_rng(3); [m.lathe([(s*1.2,0),(s*.95,.16*s+.05),(s*.75,.05),(0,.02)],(x,.14,z),lambda P,n:hx('#8576dc')*(.7+.3*np.clip(n[:,1:2],0,1)),n=16) for x,z,s in((-4,-2.5,.9),(-9,-6,1.4),(-6.5,-8.2,.6),(-2,-6.8,.5),(-12,-2.4,.8))]; [m.rock(r.uniform(.12,.35),(-r.uniform(1,13),.15,-r.uniform(.4,9.6)),'#8576dc',i,.25,0) for i in range(12)]; m.box((.4,.5,10),(0,0,-5),'#8f9cc4',GLOSS,r=.05,skip='y-z+z-'); return m
def bridge(): m=Mesh(); m.torus(8.0,.55,(0,1.5,0),W,GLOSS,44,10,rot=(90,0,0)); m.torus(7.4,.12,(0,1.5,0),CY,GLOW,44,6,rot=(90,0,0)); [m.box((1.3,1.6,1.7),(math.cos(a)*8,1.5+math.sin(a)*8,0),'#ff7a4a' if i%2 else '#8d5bff',GLOSS,r=.2,seg=2,rot=(0,0,math.degrees(a))) for i,a in enumerate(np.linspace(.0,math.pi,7))]; return m
def sky():
    o=[]; m=Mesh(); m.ball(16,(0,34,0),lambda P,n:hx('#ff9a5a')*(.85+.22*np.sin(P[:,1:2]*.7+np.sin(P[:,0:1]*.2)))+0,MATTE,36); m.torus(24,1.6,(0,34,0),'#ffd9a0',MATTE,48,4,rot=(18,0,14)); m.torus(28,.8,(0,34,0),'#ff8fc0',MATTE,48,4,rot=(18,0,14)); o.append(m)
    for w,h,c in((18,16,'#5a4ab8'),(26,24,'#4a3ca0')): m=Mesh(); m.rock((w,h,w*.6),(0,-2,0),c,int(w),.28,2); o.append(m)
    return o
def build():
    it={'track':track(),'t1':shuttle('#ff5d8f','#8d5bff'),'t2':cargo(),'t3':shuttle('#36c9c6',YE),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':tower(1,CY,17),'b2':dome(PK),'b3':rocket(),'b4':tower(2,PK,23),'b5':dome(CY),'tree':cryst(0),'tree2':cryst(1),'p1':dish(),'p2':rover(),'lamp':lampn(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(1.8 if k[0]=='b' else .8,.55,16,ground=k!='track')
    save('../models/space.txt',it)
if __name__=='__main__': build()

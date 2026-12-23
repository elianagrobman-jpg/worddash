from common import *
from city import train
PU='#6d4fa8';DK='#3a2a63';GL='#ffb347';GR='#7dff9b'
def pumpkin(m,p,s=1.,face=True,lit=True):
    for i in range(8): a=i*math.pi/4; m.ball((.24*s,.36*s,.3*s),(p[0]+math.cos(a)*.24*s,p[1]+.34*s,p[2]+math.sin(a)*.24*s),'#ff8a1f',GLOSS,9,rot=(0,-math.degrees(a),0))
    m.tube([(p[0],p[1]+.6*s,p[2]),(p[0]+.03*s,p[1]+.8*s,p[2]),(p[0]+.14*s,p[1]+.9*s,p[2])],[.07*s,.05*s,.04*s],'#4f8a2e',n=6)
    if face:
        for sg in(-1,1): m.poly([(-.1*s,-.05*s),(.1*s,-.05*s),(0,.13*s)],.08*s,'#ffe14d',GLOW,(p[0]+sg*.17*s,p[1]+.42*s,p[2]+.5*s))
        m.poly([(-.26*s,.05*s),(-.14*s,0),(-.09*s,.05*s),(0,-.01*s),(.09*s,.05*s),(.14*s,0),(.26*s,.05*s),(.12*s,-.12*s),(-.12*s,-.12*s)],.08*s,'#ffe14d',GLOW,(p[0],p[1]+.22*s,p[2]+.52*s))
def ghost(m,p,s=1.):
    m.push(p,(0,0,0),s); m.lathe([(.36,0),(.42,.12),(.38,.6),(.27,.95),(0,1.12)],color='#eef0ff',mat=GLOSS,n=16,ang=80); [m.ball(.12,(math.cos(a)*.34,.02,math.sin(a)*.34),'#eef0ff',GLOSS,7) for a in np.linspace(0,6.28,8)[:-1]]; [m.ball((.065,.1,.04),(t*.13,.72,.32),'#2a1e4a',GLOSS,9) for t in(-1,1)]; m.ball((.06,.08,.04),(0,.5,.38),'#2a1e4a',GLOSS,9); [m.ball((.1,.07,.05),(t*.24,.6,.3),'#ffb0dc',n=7) for t in(-1,1)]; m.pop()
def track():
    m=rail_tile('#4d4168','#33264d','#9a8fc4','#6a5b94'); r=np.random.default_rng(4); [m.rock((r.uniform(.1,.22),.1,r.uniform(.1,.22)),(r.choice([-1.3,1.3,-4.2,4.2])+r.uniform(-.2,.2),.05,-r.uniform(.3,9.7)),'#75689c',i,.25,0) for i in range(18)]; return m
def gtrain(c1,c2,c3):
    m=train(c1,c2,c3,roof='#5a4a86')
    m.push((0,0,.1)); m.poly([(-.95,.0),(-.7,.32),(-.45,.12),(-.2,.36),(0,.14),(.2,.36),(.45,.12),(.7,.32),(.95,0)],.12,c3,GLOSS,(0,2.95,-.05)); [m.lathe([(.07,0),(0,-.26)],(-.72+i*.29,1.62,.1),'#fff7e0',GLOSS,6) for i in range(6)]; m.pop()
    for i in range(3):
        for s in(-1,1): m.box((.12,.34,.12),(s*1.0,3.15,-2-i*4),'#2a1e4a',r=.02); m.ball(.13,(s*1.0,3.4,-2-i*4),GR,GLOW,8)
    return m
def coffin(L=12.):
    m=Mesh(); m.poly([(-.75,0),(-1.1,1.7),(-.6,2.95),(.6,2.95),(1.1,1.7),(.75,0)],L-.1,lambda P,n:hx('#7a4a2e')*(.82+.2*np.sin(P[:,1:2]*13)),pos=(0,.15,-L/2),bev=.08); m.box((2.2,.2,L),(0,3.02,-L/2),'#5b3522',r=.05); m.box((1.9,.25,L-.3),(0,.15,-L/2),'#33264d',r=.04)
    for s in(-1,1):
        for i in range(5): m.box((.1,.22,.6),(s*1.02,1.75,-1.4-i*2.3),'#ffd23d',METAL,r=.04); m.ball(.09,(s*1.12,1.75,-1.4-i*2.3),GR,GLOW,8)
    for z,ry in((0,0),(-L,180)): m.push((0,0,z),(0,ry,0)); m.cyl(.62,.12,(0,1.75,0),'#ffd23d',METAL,24,rot=(90,0,0)); [m.cyl(.13,.16,(t*.24,1.9,0),'#2a1e4a',n=12,rot=(90,0,0)) for t in(-1,1)]; m.box((.6,.12,.16),(0,1.45,0),'#2a1e4a',r=.03); [m.box((.1,.14,.18),(-.2+q*.2,1.5,0),'#ffd23d',GLOSS,r=.0) for q in range(3)]; [m.cyl(.13,.1,(s*.62,.75,-.0),'#fff0a0',GLOW,12,rot=(90,0,0)) for s in(-1,1)]; m.pop()
    return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.poly([(0,0),(6,0),(6,3.05)],2.0,grad('#4a3a78','#7a66b0',0,3),rot=(0,90,0)); m.push((0,1.55,-3),(math.degrees(a),0,0)); [m.box((2.25,.15,.5),(0,0,ln/2-.28-i*.56),'#8a6aa0' if i%2 else '#75578c',r=.03) for i in range(12)]; [m.box((.18,.03,.85),(s*.3,.1,ln/2-.8-i*1.2),GR,GLOW,r=0,rot=(0,s*45,0)) for s in(-1,1) for i in range(5)]; m.pop(); return m
def low():
    m=Mesh(); [m.box((.1,1.0,.1),(-1.05+i*.3,.5,0),'#2a1e4a',METAL,r=.02) or m.lathe([(.09,0),(0,.22)],(-1.05+i*.3,.98,0),'#2a1e4a',METAL,6) for i in range(8)]; [m.box((2.3,.08,.08),(0,y,0),'#2a1e4a',METAL,r=.02) for y in(.25,.85)]; pumpkin(m,(-.62,0,.25),.75); pumpkin(m,(.15,0,.3),.95); pumpkin(m,(.85,0,.25),.65); return m
def high():
    m=Mesh(); [m.tube([(s*1.1,0,0),(s*1.0,1.2,.05),(s*1.12,2.7,0),(s*.7,3.3,0)],[.2,.13,.12,.05],'#3a2a4d',n=8,smooth=9) or m.tube([(s*1.05,2.2,0),(s*.5,2.8,0),(s*.1,2.85,0)],[.09,.06,.03],'#3a2a4d',n=6,smooth=6) for s in(-1,1)]
    c=(0,1.95); A=np.linspace(0,2*math.pi,11)[:-1]; rx=lambda a,k:(c[0]+math.cos(a)*1.02*k,c[1]+math.sin(a)*.82*k,0)
    for a in A: m.tube([(c[0],c[1],0),rx(a,1.08)],.018,'#f2eeff',GLOSS,4)
    for k in(.28,.5,.74,1.0):
        for i in range(10): p,q=rx(A[i],k),rx(A[(i+1)%10],k); mid=((p[0]+q[0])/2*.93+c[0]*.07,(p[1]+q[1])/2*.93+c[1]*.07,0); m.tube([p,mid,q],.018,'#f2eeff',GLOSS,4,smooth=5)
    m.ball((.24,.2,.18),(0,1.98,.12),'#2a1e4a',GLOSS,12); m.ball(.15,(0,1.78,.2),'#2a1e4a',GLOSS,10); [m.ball(.045,(s*.06,1.77,.33),'#ff5d5d',GLOW,7) for s in(-1,1)]; [m.tube([(s*.15,1.95,.15),(s*.38,2.12-.13*k,.25),(s*.5,1.88-.15*k,.12)],.022,'#2a1e4a',n=5,smooth=6) for s in(-1,1) for k in range(4)]
    m.poly([(-.12,.3),(.12,.3),(.12,0),(.3,0),(0,-.32),(-.3,0),(-.12,0)],.05,GL,GLOW,(0,2.95,.05)); return m
def tomb(m,p,s,ry=0,c='#8f86b5',k=0):
    m.push(p,(0,ry,0),s); t=np.linspace(0,math.pi,9); m.poly([(-.5,0),(.5,0)]+[(math.cos(a)*.5,.95+math.sin(a)*.42) for a in t],.26,grad(mixc(c,'#201638',.35),c,0,1.2),bev=.04); m.box((1.25,.18,.5),(0,.08,0),c,r=.04)
    if k==0: [m.cyl(.085,.05,(t*.16,1.0,.13),DK,n=10,rot=(90,0,0)) for t in(-1,1)]; m.poly([(-.18,.78),(-.06,.72),(.06,.72),(.18,.78),(.06,.66),(-.06,.66)],.05,DK,pos=(0,0,.14))
    else: m.box((.6,.09,.05),(0,.98,.14),DK,r=0);m.box((.46,.07,.05),(0,.78,.14),DK,r=0)
    m.pop()
def block(): m=Mesh(); tomb(m,(0,0,0),2.1,0,'#a59cd0',1); ghost(m,(-.75,2.3,.4),.8); m.rock((.4,.3,.35),(.9,.15,.5),'#75689c',3); return m
def house(seed,c,c2,roof,w=6.5,h=8.):
    r=np.random.default_rng(seed); m=Mesh(); g=grad(mixc(c,'#1a1033',.5),c,0,h); m.push((0,0,0),(0,0,[-2.2,2.4][seed%2]))
    m.box((w,h,5.4),(0,h/2,-2.8),lambda P,n:g(P,n)*(.9+.1*np.sin(P[:,1:2]*12)),r=.05,sub=(2,24,1),skip='y-')
    t=[(w*.62,0),(w*.36,1.3),(w*.18,3.2),(.06,6.2),(0,6.3)]; m.lathe(t,(0,h,-2.8),lambda P,n:hx(roof)*(.8+.25*np.sin(P[:,1:2]*9)),n=4,rot=(0,45,0),flat=True,scale=(1.1,1,1.0))
    s=1 if seed%2 else -1; m.box((2.4,h*1.25,2.4),(s*w*.5,h*.62,-1.6),lambda P,n:g(P,n)*(.9+.1*np.sin(P[:,1:2]*12)),r=.05,sub=(1,24,1)); m.lathe([(2.0,0),(1.1,1.0),(.45,2.8),(0,5.2)],(s*w*.5,h*1.25,-1.6),roof,n=8,flat=True); m.ball(.16,(s*w*.5,h*1.25+5.2,-1.6),GL,GLOW,8)
    def win(x,y,z,ww=1.0,hh=1.5):
        t=np.linspace(0,math.pi,9); p=[(-ww/2,0),(ww/2,0)]+[(math.cos(a)*ww/2,hh*.62+math.sin(a)*hh*.38) for a in t]; m.poly([(a*1.25,b*1.12-.08) for a,b in p],.14,c2,pos=(x,y,z)); m.poly(p,.2,GL if r.random()<.75 else GR,GLOW,(x,y,z)); m.box((.08,hh,.24),(x,y+hh/2,z),c2,r=0); m.box((ww,.08,.24),(x,y+hh*.5,z),c2,r=0); m.box((ww*1.4,.12,.4),(x,y-.1,z+.05),c2,r=.03)
    for f in range(int(h//2.8)):
        for x in(-w*.22,w*.18): 
            if f or x<0: win(x,1.0+f*2.7,-.05)
    win(s*w*.5,h*.95,-.35,.8,1.3); win(s*w*.5,h*.5,-.35,.8,1.3); m.poly([(-.65,0),(.65,0),(.65,1.7),(0,2.3),(-.65,1.7)],.2,'#2a1a3d',pos=(w*.2,0,-.05)); m.ball(.08,(w*.2+.4,1.05,.1),GL,GLOW,7); m.box((2.2,.2,1.2),(w*.2,.1,.4),c2,r=.04); [m.box((w+.25,.18,.2),(0,y,-.05),c2,r=0) for y in(.0,h*.99)]; m.pop(); return m
def deadtree(seed,h=5.5):
    m=Mesh(); r=np.random.default_rng(seed); c=grad('#241738','#5a4280',0,h)
    def br(p,d,L,rad,k):
        d=d/np.linalg.norm(d); q=p+d*L*.5+r.normal(size=3)*L*.06; e=p+d*L+np.array([0,L*.08,0]); m.tube([p,q,e],[rad,rad*.75,rad*.45 if k else .02],c,n=7 if rad>.12 else 5,smooth=5)
        if k: [br(e,d+r.normal(size=3)*.75+np.array([0,.25,0]),L*.68,rad*.5,k-1) for _ in range(2)]
    br(np.array([0,0,0.]),np.array([.1,1,0]),h*.45,.34,3); [m.tube([(math.cos(a)*.9,-.05,math.sin(a)*.9),(math.cos(a)*.35,.18,math.sin(a)*.35),(0,.6,0)],[.04,.12,.2],c,n=6,smooth=5) for a in(.3,2.2,4.1)]
    if seed%2: m.lathe([(.28,0),(.36,.1),(.36,.5),(.1,.7)],(.9,h*.42,.3),GL,GLOW,8); m.tube([(.9,h*.5,.3),(.7,h*.68,.15)],.02,'#241738',n=4)
    return m
def graves(seed): m=Mesh(); tomb(m,(-1.2,0,.1),1.0,-10,k=0); tomb(m,(.3,0,-.3),1.2,6,'#a59cd0',k=1); tomb(m,(1.6,0,.3),.85,14,k=seed%2); (pumpkin(m,(-.3,0,.8),.6) if seed%2 else ghost(m,(1.0,.7,.6),.9)); return m
def pumps(): m=Mesh(); pumpkin(m,(0,0,0),1.7); pumpkin(m,(1.3,0,.5),1.0); pumpkin(m,(-1.1,0,.6),.8); return m
def lampost():
    m=Mesh(); m.lathe([(.28,0),(.26,.15),(.1,.35),(.06,.6),(.055,3.4)],color='#2a1e4a',mat=METAL,n=8); m.tube([(0,3.3,0),(.05,3.8,0),(.5,4.0,0),(.8,3.75,0)],.045,'#2a1e4a',METAL,6,smooth=9); m.lathe([(.12,0),(.24,.12),(.24,.55),(.0,.8)],(.8,2.9,0),'#2a1e4a',METAL,6); m.lathe([(.1,0),(.22,.1),(.22,.5),(.1,.58)],(.8,2.93,0),GL,GLOW,6,scale=1.12); m.ball((.1,.09,.1),(-.05,3.45,.05),'#2a1e4a',n=8); return m
def cauldron():
    m=Mesh(); m.lathe([(.4,.2),(.85,.5),(.95,1.0),(.75,1.4),(.85,1.5),(.7,1.5)],color='#2a2440',mat=METAL,n=18); m.cyl(.72,.1,(0,1.42,0),GR,GLOW,18); [m.ball(r0,(x,1.5,z),GR,GLOW,9) for x,z,r0 in((.2,.1,.2),(-.3,.2,.14),(-.05,-.3,.17),(.4,-.25,.1))]; [m.tube([(math.cos(a)*1.2,.05,math.sin(a)*1.2),(math.cos(a)*.1,.2,math.sin(a)*.1)],.09,'#6b4426',n=6) for a in np.linspace(0,6.28,6)[:-1]]; m.ball((.5,.2,.5),(0,.2,0),'#ff8a1f',GLOW,8); return m
def fence():
    m=Mesh(); m.box((.4,.4,10),(0,.15,-5),'#6a5b94',r=.06,sub=(1,1,6),skip='z+z-'); [m.box((.07,1.25,.07),(0,.9,-.3-i*.45),'#2a1e4a',METAL,r=0) or m.lathe([(.09,0),(0,.24)],(0,1.5,-.3-i*.45),'#2a1e4a',METAL,5) for i in range(22)]; [m.box((.07,.08,10),(0,y,-5),'#2a1e4a',METAL,r=0) for y in(.6,1.35)]; [m.box((.5,1.9,.5),(0,.9,z),'#8a7cb8',r=.06) or m.box((.65,.16,.65),(0,1.9,z),'#a59cd0',r=.05) for z in(-2.5,-7.5)]; pumpkin(m,(0,1.95,-2.5),.6); m.ball(.24,(0,2.2,-7.5),GR,GLOW,12); return m
def ground():
    m=Mesh(); m.box((14,.4,10),(-7,-.05,-5),lambda P,n:hx('#5a4a94')*(.82+.18*noise3(P,1.2)[:,None]),r=0,sub=(8,1,6),skip='y-z+z-'); r=np.random.default_rng(6)
    for i in range(46): x,z=-r.uniform(.6,13),-r.uniform(.1,9.9); [m.poly([(-.05,0),(.05,0),(.02*(k-1),.45)],.01,['#4a3a84','#7d6ac4','#3f7a78'][k],pos=(x+(k-1)*.07,.12,z),rot=(0,k*50,(k-1)*18)) for k in range(3)]
    return m
def bridge():
    m=Mesh(); t=np.linspace(0,math.pi,13); m.poly([(7.6,0),(7.6,8.8)]+[(6.4,9.6),(-6.4,9.6),(-7.6,8.8),(-7.6,0),(-5.5,0)]+[(-math.cos(a)*5.5,3.5+math.sin(a)*3.8) for a in t]+[(5.5,0)],2.8,grad('#4a3a78','#8a7cb8',0,9),bev=.1,smooth=40); [m.box((1.2,1.0,3),(-6.6+i*2.2,10,0),'#8a7cb8',r=.08) for i in range(7)]; [m.box((1.0,1.3,.2),(-4+i*8,8.2,1.4),GL,GLOW,r=.1) for i in range(2)]; pumpkin(m,(0,8.0,1.3),1.2); return m
def sky():
    o=[]
    for i,(w,h) in enumerate([(16,34),(12,46),(20,28)]):
        m=Mesh(); c=lambda P,n:mixc('#4a3a8c','#2a1e5a',.4)*np.ones((len(P),1)); m.box((w,h*.6,w*.6),(0,h*.3,0),c,r=0,skip='y-'); [m.box((w*.24,hh,w*.24),(x*w,hh/2,w*.2),c,r=0,skip='y-') or m.lathe([(w*.2,0),(0,h*.32)],(x*w,hh,w*.2),'#3a2a78',n=8,flat=True) for x,hh in((-.42,h*.75),(.1,h*.95),(.44,h*.62))]; [m.box((1.0,1.8,.2),(x*w,y*h,w*.33),GL,GLOW,r=0) for x,y in((-.42,.55),(.1,.7),(.1,.45),(.44,.45),(-.2,.3),(.25,.25))]; o.append(m)
    return o
def build():
    it={'track':track(),'t1':gtrain('#7a3fc4','#4f2a94',GL),'t2':coffin(),'t3':gtrain('#2f8f8a','#1c5f6e',GR),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':house(1,'#7a5fc0','#2f2055','#4a2f8a'),'b2':house(2,'#5a86b8','#22305a','#7a3f8a',7,6.5),'b3':house(3,'#b0628f','#4a2050','#3a3f8a',6,10),'b4':house(4,'#6aa08a','#23404a','#5a2f7a',7.4,8),'tree':deadtree(1),'tree2':deadtree(4,7),'p1':graves(1),'p2':graves(2),'p3':pumps(),'p4':cauldron(),'lamp':lampost(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(1.8 if k[0]=='b' else .8,.65,16,ground=k!='track')
    save('../models/haunt.txt',it)
if __name__=='__main__': build()

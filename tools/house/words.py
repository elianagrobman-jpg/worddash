"""One 3D model for every word of Monster House."""
from base import *
# ---------------------------------------------------------------- animals
def quad(c,belly,head=(0,1.36,.26),hr=(.5,.46,.44),body=(.42,.44,.6),legc=None,paw=None,muzz=None,mc='#fff',tail=None,extra=None,colr=None,ears=(),tris=3000):
    """sitting toy animal; one smooth skin"""
    m=Mesh(); hx_,hy,hz=head
    f=lambda P:su(.07,su(.14,sph(P,(0,.62,-.12),body),sph(P,head,hr),cap(P,(0,.8,0),(0,1.05,.1),.26)),*[cap(P,(s*.24,.6,.2),(s*.25,.13,.36),.14,.125) for s in(-1,1)],*[sph(P,(s*.4,.26,-.02),(.22,.27,.34)) for s in(-1,1)],*[sph(P,(s*.42,.1,.3),(.14,.1,.2)) for s in(-1,1)],*([sph(P,(0,hy-.13,hz+hr[2]*.86),muzz)] if muzz else []))
    base=shade(c); wb=shade(belly,k=.12); pw=shade(paw or c)
    def col(P,n):
        k=base(P,n) if colr is None else colr(P,n); w=np.clip(1.5-np.hypot(P[:,0]/.3,(P[:,1]-.68)/.4)*1.5,0,1)*(P[:,2]>.05)*(P[:,1]<1.05); w=np.clip(w*2,0,1)
        if muzz: w=np.maximum(w,np.clip((1-np.hypot(P[:,0]/(muzz[0]*1.12),(P[:,1]-hy+.13)/(muzz[1]*1.2)))*7,0,1)*(P[:,2]>hz))
        k=k*(1-w[:,None])+wb(P,n)*w[:,None]; q=np.clip((.17-P[:,1])*14,0,1)*(P[:,2]>.12); return k*(1-q[:,None])+pw(P,n)*q[:,None]
    sd(m,f,col,tris); 
    for t in(-1,1):
        for x in(-.05,.05): m.tube([(t*.25+x,.13,.49),(t*.25+x,.06,.5)],.012,mixc(paw or c,'#2a1040',.6),GLOSS,5)
    if tail: sd(m,tail[0],tail[1],500)
    if extra: extra(m)
    return m
def dog():
    def ex(m):
        for s in(-1,1): sd(m,lambda P:su(.05,cap(P,(s*.4,1.66,.2),(s*.6,1.42,.24),.13,.15),cap(P,(s*.6,1.42,.24),(s*.6,1.1,.3),.15,.12)),shade('#8a4b22'),420)
        eyes(m,.2,1.46,.62,.095); m.ball((.115,.085,.08),(0,1.36,.93),K_,GLOSS,14); m.ball((.035,.02,.02),(-.03,1.4,.99),'#fff',GLOW,6); line(m,[(0,1.3,.93),(0,1.24,.92)],.014); smile(m,0,1.24,.87,.14,.07,.016); m.ball((.07,.12,.03),(.02,1.1,.87),'#ff6f8e',GLOSS,12,rot=(-14,0,0))
        m.torus(.32,.055,(0,.98,.1),'#ff3d5a',GLOSS,28,8,rot=(14,0,0)); m.cyl(.09,.035,(0,.85,.47),'#ffc93c',METAL,16,rot=(80,0,0),bev=.01); [m.ball(.028,(s*.16,1.26,.83),'#8a4b22',GLOSS,6) for s in(-1,1)]
    return quad('#e09a55','#fff0d8',muzz=(.23,.17,.22),tail=(lambda P:path(P,[(0,.35,-.6),(.12,.62,-.86),(.2,.9,-.84)],[.1,.09,.06]),shade('#e09a55')),extra=ex,paw='#fff0d8',colr=two('#e09a55','#a35c2a',lambda P:np.hypot((P[:,0]-.22)/.21,(P[:,1]-1.5)/.24)-1+(P[:,2]<.3)*9))
def cat_(mood='',c='#ff9f43',c2='#e0701a',hold=None):
    def ex(m):
        for s in(-1,1): sd(m,lambda P:np.maximum(cap(P,(s*.3,1.6,.2),(s*.42,2.0,.18),.2,.03),-(P[:,2]-.09)),shade(c),260); m.lathe([(.1,0),(.0,.27)],(s*.32,1.7,.31),'#ffb7c8',GLOSS,10,rot=(4,0,-s*16),scale=(1,1,.35))
        y=1.42
        if mood=='happy': [line(m,[(s*.2-.1,y,.63),(s*.2,y+.1,.69),(s*.2+.1,y,.63)],.028) for s in(-1,1)]; grin(m,0,1.26,.74,.12,.13,teeth=False)
        elif mood=='sad': eyes(m,.2,y,.62,.11,'#3f9b4f'); line(m,[(-.1,1.17,.73),(0,1.23,.76),(.1,1.17,.73)],.018); [m.lathe([(0,-.11),(.06,-.02),(.045,.05),(0,.14)],(s*.27,1.2,.7),'#6fd0ff',GLOSS,12) for s in(-1,1)]; [line(m,[(s*.1,1.63,.63),(s*.3,1.55,.6)],.02,c2) for s in(-1,1)]
        elif mood=='wow': eyes(m,.21,y+.02,.61,.1,'#3f9b4f',white=True); m.ball((.075,.1,.04),(0,1.16,.76),'#6b1026',GLOSS,14)
        else: eyes(m,.2,y,.62,.115,'#46a24f'); smile(m,-.065,1.25,.77,.065,.05,.015); smile(m,.065,1.25,.77,.065,.05,.015)
        m.ball((.055,.04,.04),(0,1.3,.79),'#ff6f8e',GLOSS,12)
        for s in(-1,1): [m.tube([(s*.17,1.27+i*.05,.71),(s*.42,1.29+i*.1,.72),(s*.62,1.25+i*.16,.6)],[.009,.008,.003],'#fff6e8',GLOSS,5,smooth=7) for i in(-1,0,1)]
        [m.tube([(x*.1,1.8,.42),(x*.09,1.66,.6)],[.03,.012],c2,GLOSS,6) for x in(-1,0,1)]; [m.tube([(s*.47,1.38+i*.13,.3),(s*.4,1.36+i*.13,.52)],[.028,.01],c2,GLOSS,6) for s in(-1,1) for i in(0,1)]
        cheeks(m,.33,1.27,.58,.07); m.torus(.31,.045,(0,.97,.1),'#2fb8c9',GLOSS,28,8,rot=(14,0,0)); m.ball(.075,(0,.85,.44),'#ffd23d',METAL,14)
    stripes=lambda P:np.where(P[:,2]<-.1,.5-np.sin(P[:,1]*13)*1.,1.)
    return quad(c,'#fff3e0',muzz=(.17,.115,.12),extra=ex,paw='#fff3e0',tail=(lambda P:path(P,[(.1,.2,-.62),(.55,.18,-.7),(.78,.5,-.55),(.7,.86,-.5),(.82,1.02,-.5)],[.09,.09,.085,.08,.05]),two(c,c2,lambda P:-np.sin(P[:,1]*17)+.3)),colr=two(c,c2,stripes,.3))
def lion():
    def ex(m):
        r=np.random.default_rng(3)
        for ring,(n,R0,z,rr,cc) in enumerate(((16,.62,.12,.17,'#b5541a'),(14,.52,.26,.15,'#d2691e'))): [m.ball((rr,rr*1.25,rr*.9),(math.sin(a)*R0,1.38+math.cos(a)*R0*.96,z),cc,GLOSS,12,rot=(0,0,-math.degrees(a))) for a in np.linspace(0,2*math.pi,n,endpoint=False)+ring*.2]
        [(m.ball((.13,.13,.07),(s*.38,1.8,.36),'#f6b440',GLOSS,12),m.ball((.075,.075,.05),(s*.38,1.8,.41),'#ffb7a0',GLOSS,10)) for s in(-1,1)]
        eyes(m,.18,1.45,.64,.09); m.ball((.11,.075,.07),(0,1.34,.88),'#7a3020',GLOSS,14); line(m,[(0,1.29,.88),(0,1.22,.87)],.014); smile(m,-.08,1.23,.85,.08,.055,.016); smile(m,.08,1.23,.85,.08,.055,.016); cheeks(m,.31,1.28,.62); m.ball((.14,.18,.14),(.82,.95,-.5),'#b5541a',GLOSS,12)
    return quad('#f9bd4b','#fff0c8',muzz=(.22,.15,.18),extra=ex,tail=(lambda P:path(P,[(.1,.2,-.6),(.6,.2,-.66),(.82,.5,-.55),(.82,.86,-.5)],[.07,.06,.055,.05]),shade('#f9bd4b')))
def fox():
    def ex(m):
        for s in(-1,1): sd(m,lambda P:np.maximum(cap(P,(s*.31,1.6,.18),(s*.45,2.06,.14),.2,.02),-(P[:,2]-.06)),two('#ff7a2e','#3a2430',lambda P:1.9-P[:,1]),260); m.lathe([(.1,0),(0,.28)],(s*.34,1.71,.29),'#ffe0cf',GLOSS,10,rot=(4,0,-s*16),scale=(1,1,.35))
        eyes(m,.19,1.45,.61,.095,'#8a5a12'); m.ball((.075,.06,.06),(0,1.27,.99),K_,GLOSS,12); smile(m,0,1.2,.84,.12,.055,.016); cheeks(m,.34,1.28,.54,.065)
    return quad('#ff7a2e','#fff6ec',muzz=(.2,.13,.3),extra=ex,paw='#3a2430',tail=(lambda P:su(.08,cap(P,(.2,.25,-.6),(.72,.4,-.62),.12,.2),cap(P,(.72,.4,-.62),(.86,.98,-.5),.21,.05)),two('#ff7a2e','#fff6ec',lambda P:.78-P[:,1])),colr=two('#ff7a2e','#fff6ec',lambda P:np.where((P[:,2]>.35)&(P[:,1]<1.33),(.17-np.abs(P[:,0]))*-1*9 if 0 else np.where(np.abs(P[:,0])>.12,-.5,.5)*(np.abs(P[:,0])<.42)+(np.abs(P[:,0])>=.42),1.)))
def elephant():
    m=Mesh(); c='#7fa3cf'; k=shade(c); f=lambda P:su(.1,su(.16,sph(P,(0,.78,-.2),(.6,.56,.68)),sph(P,(0,1.34,.28),(.48,.46,.43))),*[cap(P,(s*.32,.6,z),(s*.33,.14,z),.19,.2) for s in(-1,1) for z in(.16,-.5)],path(P,[(0,1.28,.64),(0,1.0,.86),(0,.68,.93),(.05,.48,1.06),(.1,.52,1.24)],[.19,.155,.125,.11,.1]))
    sd(m,f,k,3600)
    for s in(-1,1): sd(m,lambda P:sph((P-np.array((s*.66,1.4,.14)))@R(0,s*28,s*8),(0,0,0),(.42,.46,.075)),two(c,'#ffb9cf',lambda P:-P[:,2]+.12+np.hypot((P[:,0]-s*.63)/1.2,P[:,1]-1.4)*1.0-.16,.05),700); m.lathe([(.062,0),(.055,.15),(0,.36)],(s*.24,1.1,.66),'#fffbe8',GLOSS,10,rot=(118,s*14,0)); [m.ball((.055,.05,.03),(s*.33+x*.1,.1,.35),'#e8f0fa',GLOSS,8) for x in(-1,0,1)]
    [line(m,[(-.09+i*0,1.0-i*.13,1.0+i*.022),(0,.99-i*.13,1.03+i*.022),(.09,1.0-i*.13,1.0+i*.022)],.012,mixc(c,'#2a1040',.4)) for i in range(4)]
    eyes(m,.25,1.47,.63,.085,'#38507a',ry=24); cheeks(m,.34,1.25,.6,.07,ry=35); m.tube([(0,.95,-.85),(.05,.7,-1.0),(.02,.5,-1.0)],[.04,.03,.03],c,GLOSS,7,smooth=8); m.ball(.07,(.02,.46,-1.0),'#4a6288',GLOSS,8); [line(m,[(s*.18,1.63,.66),(s*.3,1.63,.6)],.018,'#4a6288') for s in(-1,1)]; return m
def monkey():
    def ex(m):
        for s in(-1,1): m.ball((.2,.2,.09),(s*.53,1.42,.2),shade('#8a5230'),GLOSS,16,rot=(0,s*14,0)); m.ball((.13,.13,.06),(s*.54,1.42,.26),'#ffd3a6',GLOSS,14,rot=(0,s*14,0))
        sd(m,lambda P:su(.05,sph(P,(-.13,1.5,.56),(.18,.19,.15)),sph(P,(.13,1.5,.56),(.18,.19,.15)),sph(P,(0,1.23,.6),(.29,.19,.2))),shade('#ffd9ad',k=.12),800); eyes(m,.14,1.5,.71,.08,ry=10); [m.ball((.02,.028,.02),(s*.04,1.33,.8),'#7a4a2c',GLOSS,6) for s in(-1,1)]; grin(m,0,1.24,.79,.15,.11); cheeks(m,.25,1.28,.7,.06); [m.tube([(x*.05,1.78,.25),(x*.09,1.96,.27),(x*.17,1.98,.3)],[.05,.04,.01],'#6d3f22',GLOSS,7,smooth=6) for x in(-1,0,1)]
        m.push((.36,.42,.58),(0,-20,70)); banana_(m,.34); m.pop()
    return quad('#8a5230','#ffd9ad',body=(.38,.44,.46),extra=ex,paw='#ffd3a6',tail=(lambda P:path(P,[(0,.25,-.5),(.4,.15,-.72),(.86,.32,-.6),(.98,.72,-.5),(.78,.96,-.5),(.6,.8,-.5)],[.07,.065,.06,.055,.05,.05]),shade('#8a5230')))
def rabbit(c='#f4f0fb'):
    def ex(m):
        for s in(-1,1): sd(m,lambda P:sph((P-np.array((s*.2,2.06,.16)))@R(-6,0,-s*11),(0,0,0),(.125,.44,.085)),two(c,'#ffb0c6',lambda P:-(P[:,2]-.2)+np.hypot((P[:,0]-s*.21)*1.8,(P[:,1]-2.04)*.5)*.4-.06,.02),520)
        eyes(m,.21,1.42,.62,.105,'#c23a63'); m.ball((.06,.045,.04),(0,1.3,.74),'#ff6f8e',GLOSS,10); line(m,[(0,1.26,.745),(0,1.2,.74)],.012); smile(m,0,1.2,.735,.1,.05,.015); m.box((.09,.1,.04),(0,1.12,.72),'#ffffff',GLOSS,r=.015); cheeks(m,.33,1.27,.57,.08); m.ball(.17,(0,.3,-.68),'#ffffff',GLOSS,12)
        m.lathe([(0,-.3),(.1,.12),(.075,.2),(0,.22)],(.02,.62,.6),'#ff8a2e',GLOSS,14,rot=(8,0,20)); [m.tube([(-.05,.82,.6),(-.06+x*.07,.98,.6+abs(x)*.02)],[.03,.012],'#4fc65a',GLOSS,6) for x in(-1,0,1)]
    return quad(c,'#ffffff',muzz=(.17,.12,.1),extra=ex,body=(.4,.44,.5))
def zebra():
    def ex(m):
        for s in(-1,1): m.ball((.11,.19,.06),(s*.32,1.84,.14),shade('#fbfbff'),GLOSS,12,rot=(0,0,-s*22)); m.ball((.06,.12,.04),(s*.32,1.84,.185),'#ffb7c8',GLOSS,10,rot=(0,0,-s*22))
        [m.ball((.07,.16,.12),(0,1.86-i*.03-max(0,i-1)**2*.06,.3-i*.17),K_,GLOSS,10,rot=(-30-i*20,0,0)) for i in range(5)]; eyes(m,.21,1.5,.6,.1); [m.ball((.03,.035,.02),(s*.08,1.22,.98),'#ffb7c8',GLOSS,8) for s in(-1,1)]; smile(m,0,1.13,.9,.13,.05,.018,'#ffd6de'); m.ball((.08,.13,.08),(.66,.2,-.62),K_,GLOSS,10)
    z=lambda P:-np.sin(P[:,1]*17+np.abs(P[:,0])*7*(P[:,1]>1.05))+.15
    def cz(P,n): w=np.clip(.5-z(P)/.35,0,1)*(np.hypot(P[:,0],P[:,1]-.68)>.0); w=np.maximum(w,(np.clip((P[:,2]-.78)*9,0,1))); return shade('#fbfbff')(P,n)*(1-w[:,None])+hx('#221a30')*w[:,None]
    m=quad('#fbfbff','#fbfbff',muzz=(.2,.16,.34),mc=K_,colr=cz,extra=ex,paw='#221a30',tail=(lambda P:path(P,[(.1,.3,-.6),(.5,.35,-.7),(.66,.24,-.62)],[.06,.05,.05]),shade('#fbfbff')),tris=5200); return m
def bird(c='#39a8f0',belly='#fff3c4'):
    m=Mesh(); sd(m,lambda P:su(.12,sph(P,(0,.82,0),(.56,.58,.6)),sph(P,(0,1.42,.12),(.43,.41,.41)),cap(P,(0,.7,-.4),(0,.62,-.85),.16,.1)),two(c,belly,lambda P:np.hypot(P[:,0]/.4,(P[:,1]-.74)/.44)-1+(P[:,2]<.1)*9,.12),2400)
    for s in(-1,1): sd(m,lambda P:su(.05,*[cap(P,(s*.52,1.02,-.04),(s*(.74+i*.07),.86-i*.2,-.18-i*.05),.13,.07) for i in range(3)]),shade('#1f78d0'),520); m.tube([(s*.18,.3,.08),(s*.18,.06,.1)],.035,'#ff9a2e',GLOSS,7); [m.tube([(s*.18,.05,.1),(s*.18+x*.1,.035,.28)],[.036,.024],'#ff9a2e',GLOSS,6) for x in(-1,0,1)]
    [m.ball((.06,.05,.24),(x*.12,.62,-.98),'#1f78d0',GLOSS,8,rot=(10,x*14,0)) for x in(-1,0,1)]; m.lathe([(.15,0),(.09,.16),(0,.27)],(0,1.38,.49),'#ff9a2e',GLOSS,14,rot=(96,0,0),scale=(1,1,.75)); eyes(m,.19,1.52,.47,.1,ry=24); cheeks(m,.31,1.32,.44,.07,ry=38); [m.tube([(0,1.78,.1),(x*.06,2.0,.04),(x*.16,2.08,-.02)],[.045,.035,.01],'#1f78d0',GLOSS,7,smooth=6) for x in(-1,0,1)]; return m
def fish(c='#ff8a2e',c2='#ffffff'):
    m=Mesh(); st=lambda P:np.minimum(np.abs(P[:,0]-.2)-.085,np.abs(P[:,0]+.42)-.075)
    sd(m,lambda P:su(.1,sph(P,(0,1.,0),(.82,.62,.4)),sph(P,(-.6,1.,0),(.36,.3,.2))),two(c,c2,st,.05),2800); fin=lambda a,b,r0,r1:(lambda P:np.maximum(cap(P,a,b,r0,r1),np.abs(P[:,2]-a[2])-.05))
    fc=two(c,'#ffd23d',lambda P:.12-np.abs(np.sin(P[:,0]*9+P[:,1]*9))*.3,.2)
    for a,b,r0,r1 in(((-.82,1.02,0),(-1.18,1.42,0),.1,.2),((-.82,.98,0),(-1.18,.58,0),.1,.2),((-.1,1.5,0),(-.32,1.82,0),.24,.1),((-.02,.48,0),(-.24,.26,0),.18,.08)): sd(m,fin(a,b,r0,r1),shade('#ff6a1a'),260)
    [m.ball((.2,.11,.04),(-.02,.86,s*.41),'#ff6a1a',GLOSS,12,rot=(0,s*-22,-24)) for s in(-1,1)]
    for s in(-1,1): m.push((.46,1.14,s*.31),(0,(0 if s>0 else 180)+s*22,0)); eye(m,0,0,0,.12,white=True); m.pop()
    line(m,[(.72,.86,.17),(.79,.8,0),(.72,.86,-.17)],.026,'#a8341a'); m.ball((.05,.035,.1),(.8,.92,0),'#ff9f8a',GLOSS,10); [m.ball(r,(x,y,.1),'#cfefff',GLOSS,12) for x,y,r in((1.0,1.35,.08),(1.12,1.58,.055),(.98,1.74,.04))]; return m
# ---------------------------------------------------------------- food
def apple():
    m=Mesh(); r=lambda P:np.hypot(P[:,0],P[:,2]); f=lambda P:np.hypot((r(P)-.25)/1.0,(P[:,1]-.86)*.78)*1.-(.56-.12*np.clip((.86-P[:,1]),0,1)+.02*np.cos(np.arctan2(P[:,0],P[:,2])*5)*np.clip(.5-P[:,1],0,1))
    sd(m,f,lambda P,n:hx('#ffffff')*(.78+.22*np.clip(.5+.5*n[:,1:2],0,1))-np.array([0,.0,.0]),2600,TINTG); m.tube([(0,1.22,0),(.02,1.5,0),(.1,1.72,0)],[.035,.04,.055],'#7a4a24',MATTE,8,smooth=8); m.push((.12,1.52,0),(0,-20,28)); sd(m,lambda P:np.maximum(sph(P,(.3,0,0),(.33,.05,.17)),-9),shade('#4fc64a','#1f8a3a'),260,lo=(-.1,-.1,-.25),hi=(.7,.1,.25)); m.pop(); m.ball((.09,.17,.03),(-.42,1.12,.63),'#ffffff',GLOW,10,rot=(-18,-34,18)); return m
def banana_(m,s=1.,c='#ffd62e'):
    m.push((0,0,0),(0,0,0),s); t=np.linspace(-1.05,1.05,9); p=[(math.sin(a)*1.0,1.05-math.cos(a)*1.0,0) for a in t]; m.tube(p,[.07,.17,.25,.29,.3,.29,.25,.17,.09],lambda P,n:mixc(c,'#e8a500',.0)*(.84+.16*np.clip(n[:,1:2]+.6,0,1))*(1-.10*(np.sin(np.arctan2(n[:,2:3],n[:,1:2])*5)>.9)),GLOSS,10,smooth=26); m.tube([p[-1],(p[-1][0]+.06,p[-1][1]+.2,0)],[.09,.07],'#9a7a2a',MATTE,8); m.ball(.075,p[0],'#5a3f1c',MATTE,8); m.pop()
def banana():
    m=Mesh(); [(m.push((0,.12,(i-1)*.36),((i-1)*16,0,(i-1)*6),.95),banana_(m),m.pop()) for i in range(3)]; return m
def milk():
    m=Mesh(); m.lathe([(0,0),(.42,0),(.46,.05),(.46,1.05),(.44,1.18),(.2,1.55),(.2,1.75)],color=lambda P,n:np.where(P[:,1:2]>1.32,hx('#d6eefc'),hx('#ffffff')),mat=GLOSS,n=32); m.cyl(.25,.17,(0,1.82,0),'#2f8fff',GLOSS,24,bev=.03); m.cyl(.475,.44,(0,.62,0),'#7cc7ff',GLOSS,32); [m.lathe([(0,-.17),(.1,-.1),(.13,-.01),(.09,.09),(0,.24)],(math.sin(a)*.46,.6,math.cos(a)*.46),'#ffffff',GLOSS,14,rot=(0,math.degrees(a),0),scale=(1,1,.4)) for a in(-1.05,0,1.05)]
    m.push((.82,0,.24)); m.lathe([(0,0),(.25,0),(.33,.78),(.3,.78),(.28,.7),(0,.7)],color=lambda P,n:np.where((P[:,1:2]>.69)&(n[:,1:2]>.5),hx('#ffffff'),hx('#eaf6ff')),mat=GLOSS,n=26); m.tube([(.05,.4,0),(.12,1.0,0),(.3,1.12,0)],.035,lambda P,n:np.where(np.sin(P[:,1:2]*34)>0,hx('#ff4f6d'),hx('#ffffff')),GLOSS,8,smooth=14); m.pop(); return m
def bread():
    m=Mesh(); f=lambda P:su(.12,rbox(P,(0,.46,0),(.86,.42,.48),.2),*[sph(P,(x,.84,0),(.36,.3,.5)) for x in(-.52,0,.52)]); sd(m,f,lambda P,n:mixc('#f2c078','#b8661f',0)+(hx('#b8661f')-hx('#f2c078'))*np.clip(n[:,1:2]*1.1+.35,0,1),2600); [m.tube([(x-.12,1.06,-.26),(x,1.14,0),(x+.12,1.06,.26)],[.02,.06,.02],'#ffe3ac',MATTE,7,smooth=8) for x in(-.52,0,.52)]
    sl=[(.38*x,.36+.5*y) for x,y in((-1,-.72),(1,-.72),(1.02,.3),(1.2,.6),(1.05,.95),(.6,1.1),(0,1.14),(-.6,1.1),(-1.05,.95),(-1.2,.6),(-1.02,.3))]
    for i in(0,1): m.push((.92+i*.12,.0,.5+i*.14),(-10,34,0)); m.poly(sl,.14,'#c9782e',GLOSS,bev=.03,smooth=70); m.poly([(x*.86,(y-.36)*.86+.36) for x,y in sl],.17,'#fff0cf',GLOSS,bev=.02,smooth=70); m.pop()
    return m
def egg(): m=Mesh(); m.lathe([(0,-.05)]+[(math.sin(a)*(.56+.0*a),.72-math.cos(a)*(.72 if a<1.57 else .98)) for a in np.linspace(.05,math.pi-.02,22)]+[(0,1.7)],(0,.16,0),lambda P,n:hx('#ffe9cf')*(.9+.1*np.clip(n[:,1:2]+.6,0,1)),GLOSS,36,ang=80); m.lathe([(.2,0),(.34,.05),(.4,.3),(.47,.42),(.43,.46),(.3,.32)],color='#ff6f9f',mat=GLOSS,n=30); [m.ball(.045,(math.sin(a)*.4,.22,math.cos(a)*.4),'#ffffff',GLOSS,8) for a in np.linspace(0,6.28,12,endpoint=False)]; m.ball((.09,.15,.03),(-.24,1.32,.42),'#ffffff',GLOW,10,rot=(-25,-28,14)); return m
def drip(m,R0,y,c,n,seed=1,ln=.3): q=np.random.default_rng(seed); [m.tube([(math.cos(a)*R0,y,math.sin(a)*R0),(math.cos(a)*R0*1.01,y-ln*(.4+.8*q.random()),math.sin(a)*R0*1.01)],.085,c,GLOSS,8) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
def cake():
    m=Mesh(); m.cyl(1.0,.07,(0,.035,0),'#ffffff',GLOSS,36,bev=.02)
    for y,r,h,c in((.07,.84,.62,'#ff9ccf'),(.69,.58,.52,'#fff0d6')): m.cyl(r,h,(0,y+h/2,0),c,GLOSS,36,bev=.07); [m.ball(.09,(math.cos(a)*r,y+.05,math.sin(a)*r),'#ffffff' if r>.7 else '#ff6fae',GLOSS,10) for a in np.linspace(0,2*math.pi,int(r*24),endpoint=False)]
    m.cyl(.86,.1,(0,.68,0),'#ffffff',GLOSS,36,bev=.045); drip(m,.83,.7,'#ffffff',18); m.cyl(.6,.1,(0,1.2,0),'#8a4a2c',GLOSS,36,bev=.045); drip(m,.57,1.22,'#8a4a2c',13,4,.26)
    q=np.random.default_rng(2); [m.box((.09,.035,.035),(math.cos(a)*(.62+.15*(i%2)),.755,math.sin(a)*(.62+.15*(i%2))),['#ff4f6d','#2f8fff','#ffd23d','#3ccf6e'][i%4],GLOSS,r=.012,rot=(0,q.random()*360,0)) for i,a in enumerate(np.linspace(0,6.28,26))]
    for i,(x,z) in enumerate(((-.24,.1),(0,-.16),(.24,.1))): m.cyl(.045,.34,(x,1.42,z),lambda P,n,i=i:np.where(np.sin(P[:,1:2]*46+np.arctan2(P[:,0:1]-x,P[:,2:3]-z))>0,hx(['#ff4f6d','#2f8fff','#3ccf6e'][i]),hx('#fff')),GLOSS,12); m.lathe([(0,-.05),(.05,.0),(.035,.07),(0,.17)],(x,1.66,z),'#ffb52e',GLOW,10)
    [m.ball(.11,(math.cos(a)*.42,1.33,math.sin(a)*.42),'#ff2e4d',GLOSS,12) for a in(.5,1.57,2.64,4.0,5.4)]; return m
def cheese():
    m=Mesh(); a=np.radians(np.linspace(-26,26,9)); p=[(-.95,0)]+[(-.95+math.cos(t)*1.95,math.sin(t)*1.95) for t in a]; holes=[((.62,.5,.62),.17),((.1,.68,.42),.12),((.96,.42,.05),.2),((-.2,.42,.33),.12),((.3,1.0,.0),.17),((.72,1.0,-.35),.13),((.98,.75,.42),.12),((.45,.25,.62),.1),((-.2,1.0,.1),.09),((.95,.22,-.4),.13)]
    P2=np.array(p); e=np.roll(P2,-1,0)-P2; nn=np.stack([e[:,1],-e[:,0]],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    def f(P): d=np.max([(P[:,[0,2]]-P2[i])@nn[i] for i in range(len(P2))],0); d=np.maximum(d,np.abs(P[:,1]-.5)-.5)+.03; return np.max([d]+[r-np.linalg.norm(P-np.array(c),axis=1) for c,r in holes],0)-.02
    sd(m,f,lambda P,n:np.where(np.min([np.linalg.norm(P-np.array(c),axis=1)-r for c,r in holes],0)[:,None]<.03,hx('#f0a51a'),hx('#ffd23d'))*(.86+.14*np.clip(n[:,1:2]+.5,0,1)),5200,res=.028); return m
def water():
    m=Mesh(); m.lathe([(0,0),(.42,0),(.44,.04),(.56,1.42),(.52,1.44),(.5,1.2),(0,1.2)],color=lambda P,n:np.where(P[:,1:2]<1.215,hx('#1f8cf0')+(hx('#7cd2ff')-hx('#1f8cf0'))*np.clip(P[:,1:2]/1.25,0,1),hx('#eaf8ff')),mat=GLOSS,n=36); [m.torus(.47+y*.1,.018,(0,y,0),'#eaf8ff',GLOSS,36,6) for y in(.08,)]; [m.box((.24,.24,.24),(x,1.2,z),'#dff6ff',GLOSS,r=.05,seg=2,rot=(20,r,14)) for x,z,r in((-.2,.12,20),(.18,-.1,50),(.1,.26,-10))]; m.ball((.05,.4,.02),(-.27,.72,.44),'#ffffff',GLOW,10,rot=(-5,-32,4))
    m.push((.86,.02,.2),(0,0,0),.75); m.lathe([(0,0)]+[(math.sin(a)*.4,.42-math.cos(a)*.42) for a in np.linspace(.2,2.1,10)]+[(.0,1.25)],color=lambda P,n:hx('#2f9bff')+(hx('#9fe2ff')-hx('#2f9bff'))*np.clip(P[:,1:2],0,1),mat=GLOSS,n=24,ang=70); eyes(m,.14,.46,.37,.07,'#1c3a6a',ry=18); smile(m,0,.34,.41,.09,.05,.018); cheeks(m,.25,.36,.33,.05); m.pop(); return m
# ---------------------------------------------------------------- toys
def ball():
    m=Mesh(); cs=['#ff4b55','#ffffff','#2f8fff','#ffffff','#ffcb2e','#ffffff']
    def c(P,n): a=(np.arctan2(P[:,0],P[:,2])/(2*math.pi)*6)%6; k=np.stack([hx(x) for x in cs])[np.floor(a).astype(int)%6]; return np.where((np.abs(P[:,1:2]-.86)>.794),hx('#ffcb2e'),k)
    m.push((0,0,0)); V=np.linspace(-math.pi/2,math.pi/2,33); m.lathe([(max(0,math.cos(a))*.86,.86+math.sin(a)*.86) for a in V],color='#fff',mat=GLOSS,n=48,ang=80); m.pop()
    P,N,F=m.P[0],m.N[0],m.F[0]; ce=P[F].mean(1); C=c(ce,ce); m2=Mesh(); m2.add(P[F].reshape(-1,3),N[F].reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),lambda p,n:np.repeat(C,3,0),GLOSS,rot=(24,18,-20)); m2.P[0][:,1]-=m2.P[0][:,1].min(); return m2
def balloon():
    m=Mesh(); m.lathe([(0,-.0)]+[(math.sin(a)*.66*(1-.13*(a<1.3)*(1.3-a)),1.52-math.cos(a)*(.86 if a<1.57 else .72)) for a in np.linspace(.1,math.pi-.01,22)],color=lambda P,n:hx('#ffffff')*(.8+.2*np.clip(n[:,1:2]+.5,0,1)),mat=TINTG,n=32,ang=80,pos=(0,.0,0)); m.P[0][0:0]; m.lathe([(.12,.55),(.03,.68)],color='#ffffff',mat=TINTG,n=12); m.tube([(0,.62,0),(.07,.4,0),(-.06,.18,0),(.03,0,0)],.014,'#ffffff',GLOSS,5,smooth=16); m.ball((.09,.2,.03),(-.32,1.82,.47),'#ffffff',GLOW,10,rot=(-28,-32,20)); return m
def car():
    m=Mesh(); c='#ff3d5a'; sd(m,lambda P:su(.12,rbox(P,(0,.5,0),(.6,.26,1.05),.2),rbox(P,(0,.92,-.12),(.47,.28,.52),.2)),shade(c),2400)
    for z,rx in((.36,-34),(-.6,34)): m.box((.74,.36,.05),(0,.95,z),'#bfe8ff',GLOSS,r=.05,seg=2,rot=(rx,0,0))
    for s in(-1,1):
        m.box((.05,.3,.36),(s*.475,.95,.08),'#bfe8ff',GLOSS,r=.05); m.box((.05,.3,.34),(s*.475,.95,-.36),'#bfe8ff',GLOSS,r=.05)
        for z in(-.62,.62): m.cyl(.27,.2,(s*.58,.27,z),'#2a2740',GLOSS,26,rot=(0,0,90),bev=.05); m.cyl(.15,.23,(s*.585,.27,z),'#f3f6ff',METAL,20,rot=(0,0,90),bev=.02); m.ball(.06,(s*.7,.27,z),'#ffcb2e',GLOSS,10)
        m.push((s*.34,.6,1.0),(-6,s*8,0)); m.ball((.15,.17,.09),(0,0,0),'#ffffff',GLOSS,16); m.ball((.08,.1,.05),(-s*.02,0,.07),K_,GLOSS,12); m.ball(.03,(-.04,.05,.115),'#fff',GLOW,6); m.pop()
    m.box((1.12,.14,.14),(0,.3,1.05),'#ffffff',GLOSS,r=.06,seg=2); smile(m,0,.47,1.05,.18,.07,.026,'#7a1026'); m.box((1.12,.14,.14),(0,.32,-1.05),'#ffffff',GLOSS,r=.06,seg=2); [m.ball((.09,.07,.04),(s*.4,.58,-1.03),'#ffb52e',GLOW,10) for s in(-1,1)]; m.box((.2,.012,1.1),(0,1.2,-.12),'#ffffff',GLOSS,r=0) if 0 else None; m.ball((.14,.07,.14),(0,1.22,-.12),'#ffcb2e',GLOSS,14); return m
def train():
    m=Mesh(); R1='#2f8fff'; m.box((.96,.18,2.1),(0,.4,-.1),'#ff4b55',GLOSS,r=.06,seg=2); m.cyl(.44,1.15,(0,.92,.35),R1,GLOSS,30,rot=(90,0,0),bev=.06); [m.torus(.445,.035,(0,.92,z),'#ffcb2e',METAL,30,8,rot=(90,0,0)) for z in(-.05,.4,.8)]; m.box((.94,1.05,.72),(0,1.0,-.66),'#ff4b55',GLOSS,r=.08,seg=2); m.box((1.12,.13,.92),(0,1.58,-.66),'#ffcb2e',GLOSS,r=.05,seg=2); [m.box((.98,.4,.42),(0,1.18,-.66),'#bfe8ff',GLOSS,r=.05)]; m.box((.5,.36,.8),(0,1.2,-.68),'#bfe8ff',GLOSS,r=.05)
    m.lathe([(.12,0),(.1,.22),(.2,.4),(.2,.45),(.13,.45)],(0,1.3,.68),'#2a2740',GLOSS,18); m.lathe([(.12,0),(.12,.08),(0,.18)],(0,1.33,.2),'#ffcb2e',METAL,16); [m.ball(r,(x,y,z),'#ffffff',GLOSS,14) for x,y,z,r in((.02,1.95,.66,.17),(.17,2.12,.55,.2),(-.03,2.2,.46,.16))]
    for s in(-1,1): [(m.cyl(r,.14,(s*.5,r,z),'#ffcb2e',GLOSS,24,rot=(0,0,90),bev=.03),m.cyl(r*.5,.17,(s*.5,r,z),'#ff4b55',GLOSS,16,rot=(0,0,90),bev=.02)) for r,z in((.24,.62),(.24,.1),(.34,-.62))]; m.box((.05,.07,1.3),(s*.6,.3,-.02),'#eef3fa',METAL,r=.02)
    m.cyl(.4,.05,(0,.92,.95),'#fff0d6',GLOSS,30,rot=(90,0,0),bev=.02); eyes(m,.15,1.0,.99,.08,'#1c3a6a',ry=0); smile(m,0,.86,.985,.14,.07,.022); cheeks(m,.26,.86,.975,.05,ry=0); m.poly([(-.5,0),(.5,0),(.32,.26),(-.32,.26)],.2,'#ffcb2e',GLOSS,(0,.05,1.05),(-20,0,0),bev=.02); return m
def kite():
    m=Mesh(); m.push((0,1.25,0),(0,0,-14)); q=[(0,.86),(-.62,.12),(0,-.86),(.62,.12)]; cs=['#ff4b55','#ffcb2e','#2f8fff','#3ccf6e']
    for i in range(4): a,b=np.array(q[i]),np.array(q[(i+1)%4]); m.poly([(0,.12),tuple(a),tuple(b)],.07,cs[i],GLOSS,bev=.012)
    m.tube([(0,.88,.05),(0,-.88,.05)],.025,'#ffffff',GLOSS,7); m.tube([(-.64,.12,.05),(.64,.12,.05)],.025,'#ffffff',GLOSS,7); eyes(m,.17,.3,.06,.085,ry=0); smile(m,0,.03,.08,.16,.09,.025); m.pop()
    p=[(-.2,.42,0),(-.42,.3,0),(-.2,.14,0),(.06,.1,0),(.3,.2,0),(.55,.08,0)]; m.tube(p,.018,'#ffffff',GLOSS,6,smooth=24); [(m.lathe([(.1,-.13),(.0,0)],(x,y,0),c,GLOSS,8,rot=(0,0,90)),m.lathe([(.1,-.13),(.0,0)],(x,y,0),c,GLOSS,8,rot=(0,0,-90))) for (x,y,_),c in zip(p[1:],['#ff7fc0','#ffcb2e','#2f8fff','#3ccf6e','#ff4b55'])]; return m
def teddy(c='#c98545',c2='#f3d7a6',bow='#ff4b55'):
    m=Mesh(); sd(m,lambda P:su(.07,sph(P,(0,.72,0),(.54,.56,.46)),sph(P,(0,1.46,.04),(.5,.45,.43)),*[sph(P,(s*.4,1.82,0),(.18,.18,.12)) for s in(-1,1)],*[cap(P,(s*.44,.96,.1),(s*.62,.62,.34),.16,.15) for s in(-1,1)],*[cap(P,(s*.3,.28,.16),(s*.42,.22,.56),.2,.19) for s in(-1,1)],sph(P,(0,1.36,.42),(.23,.18,.17))),two(c,c2,lambda P:np.minimum(np.hypot(P[:,0]/.33,(P[:,1]-.72)/.36)-1+(P[:,2]<.2)*9+(P[:,2]>.52)*9,np.hypot(P[:,0]/.25,(P[:,1]-1.36)/.2)-1+(P[:,2]<.3)*9),.1),3400)
    [(m.ball((.1,.1,.05),(s*.4,1.82,.1),c2,GLOSS,12),m.ball((.12,.12,.04),(s*.44,.2,.74),c2,GLOSS,12)) for s in(-1,1)]; eyes(m,.19,1.54,.41,.085); m.ball((.09,.065,.05),(0,1.43,.59),K_,GLOSS,12); line(m,[(0,1.38,.6),(0,1.31,.59)],.014); smile(m,0,1.31,.58,.1,.05,.016); cheeks(m,.32,1.38,.38,.06)
    [m.lathe([(.16,-.26),(.12,-.2),(.03,0)],(0,1.06,.42),bow,GLOSS,14,rot=(0,0,s*90),scale=(1,1,.55)) for s in(-1,1)]; m.ball((.08,.08,.07),(0,1.06,.45),'#ffcb2e',GLOSS,10); return m
# ---------------------------------------------------------------- people
def person(skin='#ffcfa6',hair='#6b3f22',style='short',top='#2f8fff',bottom='#39406a',shoe='#ff4b55',iris='#4a2c17',skirt=False,h=1.,lash=False,armL=None,armR=None,mouth='smile',extra=None,specs=False,brow=None,trim='#ffffff',stripe=None):
    """chibi person, about 2 units tall; arms given as path of elbow and hand"""
    m=Mesh(); y0=0; H=1.38
    for s in(-1,1): m.ball((.15,.1,.22),(s*.17,.1,.05),shoe,GLOSS,14); m.ball((.16,.045,.23),(s*.17,.045,.05),'#ffffff',GLOSS,14)
    if skirt: sd(m,lambda P:su(.06,cap(P,(0,.6,0),(0,.78,0),.2,.17),np.maximum(np.hypot(P[:,0],P[:,2]*1.1)-(.44-.42*(P[:,1]-.28)+.02*np.cos(np.arctan2(P[:,0],P[:,2])*9)),np.abs(P[:,1]-.46)-.17)),shade(top),1500); band(m,lambda P:np.hypot(P[:,0],P[:,2]*1.1)-(.44-.42*(P[:,1]-.28)+.02*np.cos(np.arctan2(P[:,0],P[:,2])*9)),shade(trim),lambda P:P[:,1]-.345,.032,.012,700); [m.tube([(s*.16,.4,0),(s*.17,.14,.02)],.085,skin,GLOSS,10) for s in(-1,1)]
    else:
        sd(m,lambda P:su(.05,*[cap(P,(s*.12,.5,0),(s*.17,.2,.01),.13,.115) for s in(-1,1)],sph(P,(0,.52,0),(.25,.15,.2))),shade(bottom),900)
        sd(m,lambda P:cap(P,(0,.6,0),(0,.8,0),.25,.2),shade(top),900); [band(m,lambda P:cap(P,(0,.6,0),(0,.8,0),.25,.2),shade(stripe),lambda P:P[:,1]-y,.026) for y in((.56,.67,.78) if stripe else ())]
    sk_=shade(skin,mixc(skin,'#c0503a',.35)); sd(m,lambda P:su(.03,su(.05,sph(P,(0,H,0),(.5,.47,.45)),sph(P,(0,H-.16,.06),(.42,.3,.38))),*[sph(P,(s*.5,H-.06,-.02),(.08,.11,.07)) for s in(-1,1)],sph(P,(0,H-.09,.46),(.055,.045,.05))),sk_,2000); m.cyl(.11,.16,(0,.9,0),skin,GLOSS,14)
    for s,a in((-1,armL),(1,armR)):
        a=a or [(s*.36,.62,.06),(s*.38,.46,.14)]; sd(m,lambda P:path(P,[(s*.2,.84,0),a[0],tuple(np.array(a[0])*.35+np.array(a[1])*.65)],[.1,.095,.09]),shade(top if not stripe else top),420); m.ball((.095,.1,.095),a[1],skin,GLOSS,12)
    ey=H-.02
    if mouth=='closed': [line(m,[(s*.18-.08,ey,.43),(s*.18,ey+.07,.465),(s*.18+.08,ey,.43)],.02) for s in(-1,1)]
    else: eyes(m,.185,ey,.43,.082,iris,ry=20)
    if lash: [m.tube([(s*.27,ey+.05,.4),(s*.34,ey+.11,.37)],[.014,.005],K_,GLOSS,5) for s in(-1,1)]
    [line(m,[(s*.27,ey+.155,.395),(s*.18,ey+.19,.44),(s*.1,ey+.165,.46)],.018,brow or hair) for s in(-1,1)]; cheeks(m,.31,H-.16,.36,.075,ry=36)
    grin(m,0,H-.17,.44,.11,.1,teeth=True) if mouth in('grin','closed') else smile(m,0,H-.2,.455,.1,.06,.017,'#a83a3a')
    hc=shade(hair,k=.35); HH=H
    cap_=lambda P,g=.0:np.maximum(sph(P,(0,HH+.03,-.03),(.545+g,.52+g,.5+g)),-(P[:,1]-(HH+.2-.55*np.clip(.2-P[:,2],0,.75)+.06*np.cos(P[:,0]*9)*(P[:,2]>0))))
    if style!='none':
        fr={'short':[((-.3,.42,.3),(.2,.36,.42),.12,.05),((-.1,.5,.2),(.36,.33,.33),.12,.05)],'bob':[((-.34,.4,.3),(-.02,.3,.48),.13,.05),((.05,.45,.28),(.36,.28,.36),.13,.05)]}.get(style,[((-.3,.42,.28),(.18,.33,.44),.13,.05),((.05,.46,.24),(.37,.27,.34),.12,.05)])
        f=lambda P:su(.05,cap_(P),*[cap(P,tuple(np.array(a)+[0,H,0]),tuple(np.array(b)+[0,H,0]),r0,r1) for a,b,r0,r1 in fr],*({'bob':[cap(P,(s*.46,H+.1,-.06),(s*.44,H-.36,.04),.17,.13) for s in(-1,1)],'long':[cap(P,(s*.45,H+.1,-.1),(s*.42,H-.62,-.1),.17,.14) for s in(-1,1)]+[cap(P,(0,H,-.34),(0,H-.6,-.26),.3,.26)],'pony':[path(P,[(s*.5,H+.2,-.08),(s*.76,H+.06,-.08),(s*.76,H-.36,-.02)],[.12,.17,.06]) for s in(-1,1)],'bun':[sph(P,(0,H+.6,-.12),(.24,.22,.23))],'spike':[cap(P,(x*.2,H+.4,.12),(x*.3,H+.66,.2-abs(x)*.1),.14,.03) for x in(-1,0,1)]}.get(style,[])))
        sd(m,f,hc,2200)
        if style=='pony': [m.torus(.1,.05,(s*.56,H+.2,-.08),'#ff4b9a',GLOSS,16,8,rot=(0,0,60*s)) for s in(-1,1)]
        if style=='bun': m.torus(.17,.045,(0,H+.45,-.1),'#ff7fc0',GLOSS,20,8)
    if specs: [m.torus(.125,.018,(s*.18,ey,.485),'#ffc21a',METAL,24,6,rot=(90,s*14,0)) for s in(-1,1)]; line(m,[(-.06,ey+.02,.52),(0,ey+.045,.525),(.06,ey+.02,.52)],.015,'#ffc21a',METAL)
    if extra: extra(m,H)
    return m
def mommy(): return person(hair='#7a3f1d',style='long',top='#ff5f9e',skirt=True,trim='#ffd23d',shoe='#ff3d6e',lash=True,armR=[(.4,.72,.12),(.26,.62,.36)],armL=[(-.4,.72,.12),(-.26,.62,.36)],extra=lambda m,H:(m.poly(heartpts(.0125),.12,'#ff2e4d',GLOSS,(0,.64,.44),bev=.03,smooth=60),[m.ball(.035,(s*.52,H-.2,.0),'#ffd23d',METAL,8) for s in(-1,1)]))
def daddy():
    def ex(m,H): sd(m,lambda P:np.maximum(su(.04,sph(P,(0,H-.26,.1),(.45,.27,.38)),sph(P,(0,H-.42,.3),(.18,.12,.14))),-(-(P[:,1]-(H-.12-.0*P[:,0])))) if 0 else np.maximum(sph(P,(0,H-.22,.07),(.475,.33,.42)),np.maximum(P[:,1]-(H-.1),.17-np.hypot(P[:,0]*.8,P[:,1]-(H-.14)))),shade('#3a2418'),1100); m.box((.09,.3,.04),(0,.7,.24),'#ff4b55',GLOSS,r=.02); m.poly([(-.07,.05),(.07,.05),(.035,-.05),(-.035,-.05)],.05,'#ff4b55',GLOSS,(0,.89,.22),bev=.01)
    return person(hair='#3a2418',style='short',top='#2f7fe0',bottom='#4a4f7a',shoe='#5a3a24',armR=[(.42,.9,.05),(.62,1.12,.1)],extra=ex,mouth='grin')
def baby():
    m=Mesh(); sk_='#ffd6b4'; f=lambda P:su(.05,sph(P,(0,.5,0),(.4,.4,.34)),*[cap(P,(s*.24,.26,.12),(s*.4,.16,.44),.15,.14) for s in(-1,1)]); sd(m,f,shade('#8fe0ff'),2000); [dot(m,f,(0,.5,0),(x,y,1),.05,'#ffffff',.015) for x,y in((.55,.1),(-.55,.1),(.3,-.35),(-.3,-.35),(.75,.55),(-.75,.55),(0,.75))]
    sd(m,lambda P:su(.03,sph(P,(0,1.16,.02),(.52,.47,.46)),*[sph(P,(s*.51,1.1,0),(.08,.1,.07)) for s in(-1,1)]),shade(sk_,'#f0a080'),1600); [(m.tube([(s*.3,.66,.06),(s*.46,.56,.24),(s*.3,.52,.42)],[.12,.11,.1],'#8fe0ff',GLOSS,12,smooth=8),m.ball(.1,(s*.27,.53,.45),sk_,GLOSS,12),m.ball((.13,.13,.09),(s*.42,.17,.58),sk_,GLOSS,12)) for s in(-1,1)]
    eyes(m,.2,1.16,.44,.1,'#3a6ab0',ry=20); m.ball((.05,.04,.04),(0,1.07,.5),'#ffb890',GLOSS,8); cheeks(m,.33,1.0,.37,.09,ry=36); m.ball((.13,.09,.05),(0,.93,.48),'#ffffff',GLOSS,14); m.torus(.055,.02,(0,.92,.55),'#ff6fae',GLOSS,16,6,rot=(90,0,0)); m.tube([(0,1.58,.05),(.02,1.76,.1),(.12,1.78,.16),(.1,1.68,.18)],[.05,.04,.03,.01],'#c98a4a',GLOSS,8,smooth=10); m.cyl(.06,.12,(0,.55,.52),'#ff8a2e',GLOSS,14,rot=(0,0,90)); [m.ball(.1,(s*.13,.55,.52),['#ffcb2e','#ff4b55'][s>0],GLOSS,12) for s in(-1,1)]; return m
def sister(): return person(skin='#ffd2ac',hair='#c05a22',style='pony',top='#8d5bff',skirt=True,trim='#ffd23d',shoe='#36c9c6',iris='#3c7a4a',lash=True,mouth='grin',armL=[(-.44,.92,.06),(-.58,1.18,.12)])
def brother(): return person(skin='#eeb284',hair='#2e1c14',style='spike',top='#3ccf6e',bottom='#2f5fc0',shoe='#ff4b55',mouth='grin',stripe='#fff',armR=[(.44,.9,.06),(.6,1.14,.12)],extra=lambda m,H:None)
def grandma(): return person(skin='#ffd9bd',hair='#e6e8f2',style='bun',top='#b06ad0',skirt=True,trim='#fff0fa',shoe='#7a4a9a',specs=True,brow='#c9ccd8',lash=True,armR=[(.4,.7,.14),(.24,.58,.38)],armL=[(-.4,.7,.14),(-.24,.58,.38)],extra=lambda m,H:(m.ball((.2,.2,.2),(0,.54,.5),lambda P,n:hx('#ff6f9f')*(.86+.14*np.sign(np.sin(P[:,0:1]*60+P[:,1:2]*40))),GLOSS,16),[m.tube([(-s*.2,.74,.52),(s*.16,.36,.52)],.018,'#ffcb2e',METAL,6) for s in(-1,1)]))
def queen():
    def ex(m,H): m.cyl(.3,.12,(0,H+.5,0),'#ffc21a',METAL,24); [(m.lathe([(.1,0),(0,.26)],(math.cos(a)*.26,H+.54,math.sin(a)*.26),'#ffc21a',METAL,8),m.ball(.045,(math.cos(a)*.26,H+.82,math.sin(a)*.26),'#ff3d6e',GLOSS,8)) for a in np.linspace(.3,6.58,7)[:-1]]; m.tube([(.6,.1,.3),(.6,1.0,.3)],.03,'#ffc21a',METAL,8); m.ball(.11,(.6,1.06,.3),'#4fd0ff',GLOSS,12)
    return person(skin='#8a5636',hair='#2a1620',style='long',top='#e0357a',skirt=True,trim='#ffc21a',shoe='#ffc21a',lash=True,armR=[(.42,.74,.14),(.6,.62,.3)],extra=ex)
# ---------------------------------------------------------------- body
SK='#ffc79e'
def eye_():
    m=Mesh(); m.ball((.92,.92,.6),(0,1,0),'#ffffff',GLOSS,36); m.ball((.5,.5,.2),(0,1,.47),lambda P,n:hx('#2f9bff')*(.75+.35*np.abs(np.sin(np.arctan2(P[:,1:2]-1,P[:,0:1])*11))),GLOSS,44,m=10); m.ball((.27,.27,.12),(0,1,.6),K_,GLOSS,24); m.ball((.11,.12,.05),(-.17,1.2,.71),'#ffffff',GLOW,12); m.ball((.05,.05,.03),(.14,.84,.71),'#fff',GLOW,8)
    for s,c in((1,SK),(-1,mixc(SK,'#f0a080',.3))): sd(m,lambda P:np.maximum(np.abs(sph(P,(0,1,0),(1.0,1.0,.68)))-.07,.5+(.0 if s>0 else .12)-s*(P[:,1]-1)-.18*(P[:,0])**2),shade(c),900)
    [m.tube([(x,1.5-.16*x*x,.62-.3*abs(x)),(x*1.1,1.68-.14*x*x,.86-.3*abs(x)),(x*1.3,1.92-.2*x*x,.86-.3*abs(x))],[.045,.035,.008],K_,GLOSS,7,smooth=8) for x in(-.72,-.4,-.1,.2,.5,.8)]; return m
def ear():
    m=Mesh(); f=lambda P:sub(.05,su(.08,sph(P,(.05,1.22,0),(.62,.68,.26)),sph(P,(-.1,.5,0),(.34,.36,.22))),su(.06,sph(P,(.0,1.2,.24),(.4,.46,.2)),cap(P,(-.12,.9,.26),(-.12,.72,.26),.13)))
    sd(m,f,shade(SK,'#e88a66'),3000,res=.03); sd(m,lambda P:path(P,[(-.2,1.5,.12),(.12,1.58,.14),(.28,1.3,.14),(.16,1.02,.14),(-.06,.92,.12)],[.06,.08,.085,.08,.06]),shade(SK),500); m.ball(.1,(-.16,.3,.22),'#ffd23d',METAL,14); [m.torus(.18+i*.17,.025,(1.0+i*.13,1.2,.0),'#7ad7ff',GLOSS,14,6,rot=(90,0,58),arc=64) for i in range(3)]; return m
def nose(): m=Mesh(); sd(m,lambda P:sub(.05,su(.16,cap(P,(0,1.75,-.12),(0,.72,.28),.18,.36),*[sph(P,(s*.42,.5,.1),(.3,.26,.3)) for s in(-1,1)]),*[su(.01,*[sph(P,(s*.27,.24,.22),(.15,.16,.17)) for s in(-1,1)])]),lambda P,n:np.where((n[:,1:2]<-.2)&(P[:,1:2]<.44)&(np.abs(np.abs(P[:,0:1])-.27)<.17),hx('#b8553c'),shade(SK,'#f09a74')(P,n)),2800,res=.032); return m
def mouth():
    m=Mesh(); t=np.linspace(0,2*math.pi,41); up=[(math.cos(a)*.92,.92+(math.sin(a)*.2 if math.sin(a)>0 else math.sin(a)*.66)) for a in t]
    p=[(x*.98,y) for x,y in up[:-1]]; m.poly(p,.1,'#6b1026',GLOSS,(0,0,-.12)); m.ball((.5,.3,.14),(0,.48,-.03),'#ff6f8e',GLOSS,20); m.poly([(-.76,.98),(.76,.98),(.66,.76),(-.66,.76)],.16,'#ffffff',GLOSS,bev=.04); [m.box((.012,.2,.17),(x,.87,.005),'#dfe6f2',GLOSS,r=0) for x in(-.4,-.2,0,.2,.4)]
    m.tube([(x,y,.02) for x,y in up],[.115 if True else 0]*41,'#ff3d6e',GLOSS,12,cap=False); [m.ball((.1,.1,.08),(s*.98,.92,.0),'#e02558',GLOSS,10) for s in(-1,1)]; m.ball((.2,.035,.03),(-.3,.2,.12),'#ffc2d2',GLOW,10,rot=(0,0,-16)); return m
def hand(m=None,c=SK,cuff='#2f8fff'):
    r=m is None; m=m or Mesh(); sd(m,lambda P:su(.06,rbox(P,(0,.72,0),(.42,.4,.2),.19),*[cap(P,(x,1.0,0),(x*1.42,h,.02),.135,.125) for x,h in((-.3,1.5),(-.1,1.72),(.12,1.7),(.32,1.46))],path(P,[(.3,.6,.04),(.62,.86,.1),(.78,1.08,.12)],[.17,.145,.125])),shade(c,mixc(c,'#e0705a',.4)),2800,res=.03); m.cyl(.36,.24,(0,.24,0),cuff,GLOSS,26,bev=.07); m.torus(.37,.05,(0,.35,0),'#ffffff',GLOSS,26,8); [line(m,[(x*1.0-.05,1.03,.17),(x+.05,1.03,.17)],.012,mixc(c,'#c0503a',.5)) for x in(-.3,-.1,.12,.3)]; smile(m,-.02,.72,.225,.2,.1,.014,mixc(c,'#c0503a',.5)); return m
def foot(): m=Mesh(); sd(m,lambda P:su(.09,cap(P,(0,1.5,-.42),(0,.42,-.4),.26,.25),cap(P,(0,.24,-.42),(.02,.2,.42),.27,.26),sph(P,(.02,.17,.42),(.35,.17,.3)),*[sph(P,(-.24+i*.135+(.03 if i==0 else 0),.14,.74-.045*i-(.02 if i==0 else 0)),[(.13,.12,.14),(.085,.09,.11),(.08,.085,.1),(.075,.08,.095),(.07,.075,.09)][i]) for i in range(5)]),shade(SK,'#f09a74'),2800,res=.032); [m.ball((.07-.008*i,.02,.05),(-.21+i*.135,.235-.022*i,.8-.05*i),'#ffe6d8',GLOSS,8,rot=(28,0,0)) for i in range(5)]; m.cyl(.33,.34,(0,1.62,-.42),'#3ccf6e',GLOSS,26,bev=.07); m.torus(.33,.05,(0,1.47,-.42),'#ffffff',GLOSS,26,8); m.pop() if 0 else None; return m
def head():
    m=Mesh(); H=.92; sd(m,lambda P:su(.03,su(.08,sph(P,(0,H,0),(.76,.78,.7)),sph(P,(0,H-.3,.08),(.62,.46,.56))),*[sph(P,(s*.77,H-.08,-.02),(.12,.17,.1)) for s in(-1,1)],sph(P,(0,H-.12,.72),(.09,.075,.08))),shade(SK,'#f09a74'),2600); eyes(m,.28,H+.02,.66,.13,'#3c7a4a',ry=22); [line(m,[(s*.42,H+.24,.6),(s*.28,H+.31,.67),(s*.14,H+.26,.71)],.028,'#6b3f22') for s in(-1,1)]; grin(m,0,H-.3,.67,.2,.17); cheeks(m,.48,H-.22,.55,.12,ry=38)
    sd(m,lambda P:su(.05,np.maximum(sph(P,(0,H+.05,-.05),(.84,.84,.78)),-(P[:,1]-(H+.36-.6*np.clip(.2-P[:,2],0,.9)))),cap(P,(-.4,H+.62,.42),(.3,H+.52,.66),.17,.06),cap(P,(0,H+.72,.3),(.6,H+.42,.48),.17,.05)),shade('#6b3f22',k=.35),1900); return m
def hair():
    m=Mesh(); H=1.1; c='#ff9a2e'; sd(m,lambda P:sph(P,(0,H,.0),(.5,.52,.46)),shade('#ffe0c8'),900); strands=lambda P,n:shade(c,k=.35)(P,n)*(.88+.16*np.sin(np.arctan2(P[:,0:1],P[:,2:3]+.0)*30+P[:,1:2]*5))
    sd(m,lambda P:su(.06,np.maximum(sph(P,(0,H+.06,-.06),(.66,.62,.6)),-(P[:,1]-(H+.24-.7*np.clip(.24-P[:,2],0,.9)))),*[path(P,[(s*.52,H+.2,-.02),(s*.68,H-.3,.02),(s*.6,H-.78,.08),(s*.76,H-1.0,.12)],[.2,.22,.2,.06]) for s in(-1,1)],path(P,[(0,H,-.42),(0,H-.5,-.44),(0,H-.92,-.38)],[.42,.4,.26]),cap(P,(-.28,H+.46,.34),(.3,H+.28,.48),.16,.07),cap(P,(.0,H+.52,.28),(.5,H+.14,.36),.16,.06)),strands,4600)
    [m.lathe([(.2,-.3),(.15,-.24),(.04,0)],(.42,H+.6,.18),'#ff3d8f',GLOSS,14,rot=(0,0,s*90-20),scale=(1,1,.5)) for s in(-1,1)]; m.ball(.09,(.42,H+.6,.2),'#ffd23d',GLOSS,10); return m
# ---------------------------------------------------------------- clothes
def shirt():
    m=Mesh(); sd(m,lambda P:sub(.03,su(.06,rbox(P,(0,.86,0),(.56,.76,.24),.17),*[cap(P,(s*.42,1.42,0),(s*.92,1.12,0),.24,.22) for s in(-1,1)]),sph(P,(0,1.74,.06),(.27,.24,.4))),shade('#2f8fff'),2800); [m.torus(.225,.045,(s*.93,1.115,0),'#ffffff',GLOSS,24,8,rot=(0,0,s*57)) for s in(-1,1)]; band(m,lambda P:rbox(P,(0,.86,0),(.56,.76,.24),.17),shade('#ffffff'),lambda P:P[:,1]-.3,.05,.012,500); m.torus(.26,.05,(0,1.56,.02),'#ffcb2e',GLOSS,30,8,rot=(10,0,0)); star(m,(0,.92,.26),.3); return m
def star(m,p,r,c='#ffd02e',d=.12,ry=0,mat=GLOSS,rx=0): q=[(math.cos(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.52),math.sin(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.52)) for i in range(10)]; m.poly(q,d,c,mat,p,(rx,ry,0),bev=min(.04,d*.3),smooth=20)
def dress():
    m=Mesh(); sk=lambda P:np.hypot(P[:,0],P[:,2]*1.25)-(.86-.62*np.clip(P[:,1],0,1.1)+.035*np.cos(np.arctan2(P[:,0],P[:,2])*10)*np.clip(1.1-P[:,1],0,1)); f=lambda P:sub(.02,su(.05,cap(P,(0,1.2,0),(0,1.44,0),.27,.26),np.maximum(sk(P),np.abs(P[:,1]-.6)-.54),*[sph(P,(s*.34,1.5,0),(.2,.17,.18)) for s in(-1,1)]),sph(P,(0,1.8,.05),(.2,.25,.3)))
    sd(m,f,shade('#ff5fae'),3600); band(m,sk,shade('#fff0fa'),lambda P:P[:,1]-.15,.07,.014,900); band(m,sk,shade('#ffd23d'),lambda P:P[:,1]-.3,.022,.014,500); [dot(m,sk,(0,y,0),(math.sin(a+o),0,math.cos(a+o)),.05,'#fff0fa',.02) for y,o in((.45,0),(.62,.35),(.8,0)) for a in np.linspace(0,2*math.pi,9)[:-1]]
    m.torus(.3,.06,(0,1.12,0),'#ffd23d',GLOSS,30,8); [m.lathe([(.16,-.26),(.1,-.2),(.03,0)],(0,1.12,.33),'#ffd23d',GLOSS,14,rot=(0,0,s*90),scale=(1,1,.5)) for s in(-1,1)]; m.ball(.07,(0,1.12,.36),'#ff9a2e',GLOSS,10); return m
def hat(): m=Mesh(); m.push((0,.12,0),(8,0,-7)); m.cyl(1.0,.1,(0,.05,0),'#4a3aa8',GLOSS,44,bev=.045); m.lathe([(.58,0),(.54,.5),(.6,1.2),(.57,1.27),(0,1.27)],(0,.08,0),'#4a3aa8',GLOSS,40); m.cyl(.605,.26,(0,.24,0),'#ff4b55',GLOSS,40,bev=.03); star(m,(.2,.26,.6),.2,ry=18); m.pop(); return m
def shoes():
    m=Mesh()
    for s in(-1,1):
        m.push((s*.42,0,s*.12),(0,-s*8,0)); sd(m,lambda P:sub(.03,su(.07,rbox(P,(0,.34,-.3),(.29,.3,.36),.2),sph(P,(0,.28,.36),(.32,.24,.46))),sph(P,(0,.78,-.32),(.2,.36,.24))),shade('#ff3d5a'),1600); sd(m,lambda P:np.maximum(su(.05,np.hypot(P[:,0]/1.0,(P[:,2]+.28)*.9)-.33,np.hypot(P[:,0]/1.0,(P[:,2]-.38)*.8)-.36,np.maximum(np.abs(P[:,0])-.32,np.abs(P[:,2])-.35)),np.abs(P[:,1]-.08)-.08),'#ffffff',700); [line(m,[(-.17,.5-i*.07,.12+i*.13),(0,.56-i*.075,.12+i*.13),(.17,.5-i*.07,.12+i*.13)],.03,'#ffffff') for i in range(3)]; m.ball((.16,.05,.1),(0,.62,-.02),'#ffffff',GLOSS,10); [m.ball((.1,.05,.04),(x*.1,.63,.1),'#ffffff',GLOSS,8,rot=(0,0,x*25)) for x in(-1,1)]; [star(m,(x*.3,.3,-.3),.12,d=.05,ry=90) for x in(-1,1)]; m.pop()
    return m
def pants(): m=Mesh(); sd(m,lambda P:sub(.02,su(.05,rbox(P,(0,1.42,0),(.52,.28,.27),.16),*[cap(P,(s*.25,1.25,0),(s*.34,.2,0),.27,.25) for s in(-1,1)]),sph(P,(0,1.86,0),(.4,.22,.2))),shade('#3f78e0'),2800); [m.cyl(.268,.2,(s*.337,.1,0),'#a9ccff',GLOSS,28,bev=.06) for s in(-1,1)]; m.box((1.02,.16,.56),(0,1.58,0),'#8a4b22',GLOSS,r=.07,seg=2); m.box((.22,.2,.06),(0,1.58,.29),'#ffc21a',METAL,r=.03); [m.tube([(s*.45,1.4,.2),(s*.3,1.28,.27),(s*.2,1.42,.28)],.016,'#ffd98a',GLOSS,6,smooth=8) for s in(-1,1)]; m.box((.24,.24,.05),(-.33,.66,.25),'#ff8a2e',GLOSS,r=.03,rot=(0,0,8)); return m
def socks():
    m=Mesh(); f=lambda P:sub(.02,su(.09,cap(P,(0,1.4,-.2),(0,.4,-.2),.24,.22),cap(P,(0,.24,-.18),(0,.2,.46),.23,.2)),sph(P,(0,1.72,-.2),(.17,.2,.17)))
    for s in(-1,1):
        m.push((s*.42,.0,0),(0,60 if s<0 else 48,0)); c='#ff4b8f' if s<0 else '#36c9c6'; sd(m,f,shade(c),1500); m.torus(.24,.065,(0,1.52,-.2),'#ffcb2e',GLOSS,26,8)
        if s<0: [band(m,f,shade('#fff3c4'),lambda P:P[:,1]-y,.05,.01,420) for y in(.62,.88,1.14,1.38)]; band(m,f,shade('#fff3c4'),lambda P:P[:,2]-.42,.05,.01,420)
        else: [dot(m,f,(0,y,-.2),(math.sin(a+o),0,math.cos(a+o)),.055,'#ffffff',.02) for y,o in((.72,0),(.98,.5),(1.24,0)) for a in np.linspace(0,2*math.pi,7)[:-1]]
        sd(m,lambda P:np.maximum(f(P)-.01,.36-P[:,2]) if s>0 else f(P)+9,shade('#ffcb2e'),500,lo=(-.35,-.05,.3),hi=(.35,.5,.8)) if s>0 else None; m.pop()
    return m
# ---------------------------------------------------------------- home
def house():
    m=Mesh(); m.box((1.5,1.05,1.2),(0,.55,0),'#fff0d2',GLOSS,r=.06,seg=2); m.poly([(-1.0,0),(1.0,0),(0,.86)],1.5,lambda P,n:np.where(n[:,1:2]>.3,hx('#ff5a4d')*(.9+.12*np.sign(np.sin(P[:,1:2]*30))),hx('#fff0d2')),GLOSS,(0,1.05,0),bev=.03,smooth=5); [m.box((1.38,.1,1.62),(s*.52,1.47,0),'#ff5a4d',GLOSS,r=.045,seg=2,rot=(0,0,-s*40.7)) for s in(-1,1)]
    [m.box((1.36,.02,.05),(s*(.53),1.54,z),'#d93a30',GLOSS,r=0,rot=(0,0,-s*40.7)) for s in(-1,1) for z in(-.6,-.3,0,.3,.6)]; m.box((.24,.5,.24),(.5,1.78,-.2),'#c9603a',GLOSS,r=.03); m.box((.3,.08,.3),(.5,2.05,-.2),'#ffffff',GLOSS,r=.03)
    m.box((.44,.72,.08),(0,.4,.6),'#ffffff',GLOSS,r=.03); m.box((.36,.66,.1),(0,.38,.61),'#2f8fff',GLOSS,r=.03); m.ball(.035,(.1,.38,.68),'#ffd23d',METAL,8); m.box((.6,.08,.3),(0,.04,.76),'#c9ced9',GLOSS,r=.03)
    for x in(-.5,.5): m.box((.36,.36,.06),(x,.68,.6),'#ffffff',GLOSS,r=.02); m.box((.28,.28,.08),(x,.68,.605),'#ffe08a',GLOW,r=.01); m.box((.03,.3,.1),(x,.68,.605),'#ffffff',GLOSS,r=0); m.box((.3,.03,.1),(x,.68,.605),'#ffffff',GLOSS,r=0); m.box((.4,.09,.14),(x,.46,.66),'#8a5a2c',GLOSS,r=.02); [m.ball(.06,(x+i*.11,.54,.67),['#ff6fae','#ffd23d','#ff4b55'][i+1],GLOSS,8) for i in(-1,0,1)]
    m.cyl(.14,.06,(0,1.42,.77),'#ffffff',GLOSS,20,rot=(90,0,0)); m.cyl(.1,.08,(0,1.42,.77),'#ffe08a',GLOW,20,rot=(90,0,0)); [m.ball((.24,.2,.2),(x,.16,.72),shade('#4fc65a','#1f8a3a'),GLOSS,12) for x in(-.76,.76)]; return m
def door():
    m=Mesh(); m.box((1.3,2.1,.2),(0,1.05,0),'#fff6e6',GLOSS,r=.05,seg=2); m.box((1.02,1.88,.24),(0,.96,.02),'#c9713a',GLOSS,r=.05,seg=2); [m.box((.36,h,.28),(x,y,.02),'#e2914f',GLOSS,r=.05,seg=2) for x in(-.24,.24) for y,h in((.5,.66),(1.4,.62))]; m.ball(.085,(.4,.95,.2),'#ffc21a',METAL,14); m.box((1.5,.1,.5),(0,.05,.1),'#b8bfd0',GLOSS,r=.03); m.torus(.21,.06,(0,1.44,.2),shade('#3fae58'),GLOSS,24,8,rot=(90,0,0)); [m.ball(.045,(math.cos(a)*.21,1.44+math.sin(a)*.21,.27),'#ff4b55',GLOSS,8) for a in np.linspace(0,6.28,7)[:-1]]; return m
def window():
    m=Mesh(); [m.box((.14,1.5,.2),(x,1,0),'#ffffff',GLOSS,r=.05,seg=2) for x in(-.75,0,.75)]; [m.box((1.64,.14,.2),(0,y,0),'#ffffff',GLOSS,r=.05,seg=2) for y in(.3,1,1.7)]; m.box((1.5,1.4,.05),(0,1,0),grad('#fff0b8','#4fb4ff',.4,1.6),GLOSS,r=0,sub=(1,6,1)); m.box((1.9,.12,.44),(0,.2,.08),'#ffcb2e',GLOSS,r=.05,seg=2); m.ball(.17,(.4,1.36,.02),'#ffd23d',GLOW,14); [m.ball((.17,.1,.03),(x,y,.03),'#ffffff',GLOSS,12) for x,y in((-.42,1.3),(-.3,1.38),(-.5,.62),(.38,.56))]
    for s in(-1,1): sd(m,lambda P:np.maximum(np.abs(P[:,0]-s*(.86-.22*np.clip((P[:,1]-.85),0,1)))-(.2+.16*np.clip(P[:,1]-.8,0,1)),np.maximum(np.abs(P[:,1]-1.08)-.82,np.abs(P[:,2]-.17-.035*np.sin(P[:,0]*26))-.045)),shade('#ff6f9f'),1100); m.torus(.22,.04,(s*.86,.8,.17),'#ffcb2e',GLOSS,18,6,rot=(0,0,0))
    m.cyl(.05,2.2,(0,1.94,.17),'#c9713a',GLOSS,12,rot=(0,0,90)); [m.ball(.09,(s*1.12,1.94,.17),'#ffc21a',METAL,12) for s in(-1,1)]; return m
def bed():
    m=Mesh(); w='#c9713a'; m.push((0,0,0),(0,0,0)); m.poly([(-.8,0),(.8,0),(.8,.9),(.5,1.16),(0,1.26),(-.5,1.16),(-.8,.9)],.16,w,GLOSS,(0,.12,-1.05),bev=.05,smooth=50); m.box((1.6,.62,.16),(0,.42,1.05),w,GLOSS,r=.06,seg=2); m.box((1.5,.22,2.0),(0,.36,0),'#a8582a',GLOSS,r=.04); [m.ball(.11,(x,y,z),'#ffc21a',METAL,12) for x in(-.78,.78) for y,z in((.82,1.05),(1.1,-1.05))]; sd(m,lambda P:rbox(P,(0,.58,0),(.72,.16,.96),.13),'#ffffff',900)
    sd(m,lambda P:rbox(P,(0,.66,.3),(.78,.15+.012*0,.7),.13)+.012*np.sin(P[:,0]*12)*np.sin(P[:,2]*9),shade('#4f8dff'),2000); [star(m,(x*.42,.825,.0+z*.3),.09,'#ffd84d',.02,rx=-90) for x in(-1,0,1) for z in(0,1,2)]; m.box((1.5,.07,.26),(0,.83,-.36),'#ffffff',GLOSS,r=.03,seg=2); sd(m,lambda P:rbox(P,(0,.84,-.72),(.52,.13,.24),.12)-.02*np.cos(P[:,0]*3),shade('#ffd6ea',k=.1),700); m.push((.28,.8,-.34),(-58,0,8),.3); m.merge(teddy()); m.pop(); m.pop(); return m
def chair(): m=Mesh(); w='#e2914f'; [m.cyl(.075,.8,(x,.4,z),w,GLOSS,14,rot=(z*-6,0,x*6)) for x in(-.42,.42) for z in(-.38,.38)]; m.box((1.1,.14,1.0),(0,.84,0),w,GLOSS,r=.06,seg=2); m.box((.94,.13,.86),(0,.95,.02),'#ff4b55',GLOSS,r=.06,seg=2); [m.cyl(.07,1.1,(x,1.4,-.42),w,GLOSS,14,rot=(-7,0,0)) for x in(-.42,.42)]; m.box((1.08,.3,.12),(0,1.86,-.48),w,GLOSS,r=.055,seg=2,rot=(-7,0,0)); m.box((.9,.14,.1),(0,1.42,-.42),w,GLOSS,r=.045,seg=2,rot=(-7,0,0)); m.poly(heartpts(.0105),.06,'#ff4b55',GLOSS,(0,1.87,-.4),(-7,0,0),bev=.015,smooth=60); return m
def key(): m=Mesh(); g='#ffc21a'; m.push((0,0,0),(0,0,-28)); [m.torus(.3,.1,(math.cos(a)*.27,1.58+math.sin(a)*.27,0),g,METAL,26,10,rot=(90,0,0)) for a in np.radians([90,210,330])]; m.cyl(.105,1.25,(0,.72,0),g,METAL,18); m.torus(.13,.055,(0,1.2,0),g,METAL,20,8); m.box((.34,.13,.14),(.2,.2,0),g,METAL,r=.03); m.box((.26,.13,.14),(.17,.42,0),g,METAL,r=.03); m.ball(.12,(0,1.6,0),'#ff3d6e',GLOSS,14); m.pop(); return m
# ---------------------------------------------------------------- feelings
def feel(c,arms,extra,mouth=None,eyeh=1.0,squash=1.):
    m=Mesh(); a=arms; sd(m,lambda P:su(.09,sph(P,(0,.98,0),(.74,.72*squash,.66)),*[cap(P,(s*.27,.34,0),(s*.29,.12,.06),.14,.13) for s in(-1,1)],*[sph(P,(s*.29,.1,.14),(.17,.1,.23)) for s in(-1,1)],*[path(P,[(s*.62,.98,0),(s*a[0][0],a[0][1],a[0][2]),(s*a[1][0],a[1][1],a[1][2])],[.13,.115,.13]) for s in(-1,1)]),shade(c),3200); extra(m); return m
def happy(): return feel('#ffc928',[(.92,1.24,.05),(1.02,1.62,.08)],lambda m:([line(m,[(s*.24-.12,1.14,.58),(s*.24,1.27,.62),(s*.24+.12,1.14,.58)],.036) for s in(-1,1)],grin(m,0,.98,.655,.3,.3),cheeks(m,.46,.98,.52,.1,ry=40),[star(m,(x,y,z),r,'#fff27a',.08,mat=GLOW) for x,y,z,r in((-.62,1.9,.1,.13),(.55,2.02,.0,.16),(0,2.1,-.1,.11))]))
def sad(): return feel('#4f9dff',[(.86,.66,.1),(.8,.4,.2)],lambda m:(eyes(m,.24,1.08,.59,.13,'#1c3a7a',ry=20),[line(m,[(s*.4,1.27,.53),(s*.26,1.36,.57),(s*.12,1.42,.58)],.03) for s in(-1,1)],line(m,[(-.17,.76,.61),(0,.85,.65),(.17,.76,.61)],.032),[m.lathe([(0,-.15),(.085,-.03),(.06,.07),(0,.2)],(s*.34,.8-.12*(s>0),.62),'#c4ecff',GLOSS,14) for s in(-1,1)],m.cyl(.36,.02,(0,.012,.42),'#8fd4ff',GLOSS,26)))
def sleepy(): return feel('#a98bff',[(.8,.78,.3),(.42,.62,.66)],lambda m:([line(m,[(s*.24-.13,1.1,.58),(s*.24,1.03,.63),(s*.24+.13,1.1,.58)],.034) for s in(-1,1)],m.ball((.09,.12,.05),(0,.84,.65),'#5a1a4a',GLOSS,14),cheeks(m,.45,.93,.53,.09,ry=40),sd(m,lambda P:path(P,[(0,1.5,0),(.12,1.95,-.05),(.55,2.08,0),(.82,1.78,.1)],[.42,.27,.13,.06]),two('#3f5fe0','#ffffff',lambda P:-np.sin(P[:,1]*11+P[:,0]*8)+.35,.3),1200),m.torus(.47,.09,(0,1.52,0),'#ffffff',GLOSS,30,10),m.ball(.13,(.84,1.7,.12),'#ffffff',GLOSS,12),[text(m,'z',(-.62-i*.17,1.62+i*.24,.2),.34+.12*i,.1,'#fff27a',GLOW,.02,res=2) for i in range(3)]))
def hungry():
    def ex(m): eyes(m,.24,1.14,.59,.13,ry=20); grin(m,0,.98,.655,.27,.26); m.ball((.13,.2,.05),(.06,.7,.7),'#ff6f8e',GLOSS,14); cheeks(m,.47,.98,.52,.09,ry=40); m.tube([(-.92,.75,.4),(-.92,1.75,.4)],.035,'#e8eef8',METAL,8); [m.tube([(-.92+x*.09,1.62,.4),(-.92+x*.09,1.9,.4)],.024,'#e8eef8',METAL,6) for x in(-1,0,1)]; m.tube([(-.92-.1,1.63,.4),(-.92+.1,1.63,.4)],.024,'#e8eef8',METAL,6); m.tube([(.92,.75,.4),(.92,1.62,.4)],.035,'#e8eef8',METAL,8); m.ball((.13,.19,.05),(.92,1.75,.4),'#e8eef8',METAL,14); m.poly([(-.34,.12),(.34,.12),(.1,-.3),(-.1,-.3)],.05,'#ffffff',GLOSS,(0,.5,.62),(16,0,0),bev=.015)
    return feel('#ff9336',[(.9,.9,.2),(.92,1.08,.36)],ex)
def angry(): return feel('#ff4338',[(.98,.86,.05),(.76,.6,.3)],lambda m:(eyes(m,.24,1.06,.58,.12,'#5a1010',ry=20),[m.tube([(s*.44,1.34,.52),(s*.1,1.17,.65)],[.045,.055],'#5a1010',GLOSS,8) for s in(-1,1)],m.poly([(-.24,-.07),(.24,-.07),(.2,.09),(-.2,.09)],.06,'#ffffff',GLOSS,(0,.78,.63),bev=.015),line(m,[(-.24,.7,.62),(-.21,.88,.63),(0,.9,.67),(.21,.88,.63),(.24,.7,.62),(0,.7,.67),(-.24,.7,.62)],.026,'#5a1010'),line(m,[(-.23,.79,.655),(.23,.79,.655)],.012,'#5a1010',smooth=0) if 0 else None,[m.lathe([(.1,0),(0,.34)],(x,1.62-abs(x)*.12,0),'#ffb52e',GLOW,10,rot=(0,0,-x*30)) for x in(-.3,0,.3)],[(m.ball(.13,(s*.98,1.36,0),'#ffffff',GLOSS,12),m.ball(.17,(s*1.12,1.52,0),'#ffffff',GLOSS,12)) for s in(-1,1)]))
def scared(): return feel('#7be0c4',[(.92,.86,.3),(.56,1.0,.62)],lambda m:(eyes(m,.25,1.2,.56,.13,'#2a4a5a',white=True,ry=18),line(m,[(-.2,.78,.62),(-.12,.86,.65),(-.04,.76,.67),(.04,.86,.67),(.12,.76,.65),(.2,.84,.62)],.034,K_,smooth=24),[line(m,[(s*.4,1.5,.42),(s*.26,1.56,.46),(s*.14,1.6,.46)],.028) for s in(-1,1)],[m.tube([(x*.22,1.62,.0),(x*.3,1.92,.02)],[.06,.015],'#5fc4a8',GLOSS,7) for x in(-1,-.33,.33,1)],[m.lathe([(0,-.1),(.055,-.02),(.04,.04),(0,.13)],(x,y,.3),'#c4ecff',GLOSS,12) for x,y in((-.86,1.55),(.86,1.55),(-.96,1.25),(.96,1.25))]))
# ---------------------------------------------------------------- greetings
def bubble(m,p,t,c='#ffffff',tc='#2f6fe0',w=.56,h=.36,s=.42): m.push(p); sd(m,lambda P:np.maximum(su(.03,rbox(P,(0,0,0),(w,h,.3),.29),cap(P,(-.3,-.25,0),(-.52,-.52,0),.13,.02)),np.abs(P[:,2])-.09),c,900); text(m,t,(0,-.16,.12),s,.08,tc,GLOSS,.02,res=3); m.pop()
def hello(): return person(skin='#eeb284',hair='#2e1c14',style='spike',top='#ffcb2e',bottom='#2f5fc0',shoe='#ff4b55',mouth='grin',armL=[(-.46,.94,.06),(-.6,1.24,.14)],extra=lambda m,H:(bubble(m,(.86,1.98,.1),'Hi!')))
def morning():
    m=Mesh(); m.ball((.66,.66,.4),(0,1.02,0),'#ffc928',GLOSS,30); [m.lathe([(.12,0),(0,.36)],(math.cos(a)*.7,1.02+math.sin(a)*.7,0),'#ff9a1f',GLOSS,10,rot=(0,0,math.degrees(a)-90)) for a in np.linspace(0,2*math.pi,14,endpoint=False)]; eyes(m,.2,1.16,.34,.09,ry=14); grin(m,0,1.02,.38,.2,.17); cheeks(m,.38,1.0,.31,.09,ry=30)
    sd(m,lambda P:su(.1,sph(P,(-.55,.05,.22),(.72,.5,.5)),sph(P,(.6,0,.18),(.75,.42,.5))),shade('#5fd05a','#2a9a4a'),1500); [(m.tube([(x,.3,z),(x,.62,z)],.02,'#2a9a4a',GLOSS,5),[m.ball((.06,.06,.03),(x+math.cos(a)*.08,.64+math.sin(a)*.08,z+.01),c,GLOSS,8) for a in np.linspace(0,6.28,6)[:-1]],m.ball(.045,(x,.64,z+.03),'#fff27a',GLOSS,8)) for x,z,c in((-.72,.5,'#ff6fae'),(.72,.46,'#ffffff'),(-.3,.62,'#8a6bff'))]; [(m.ball((.24,.16,.14),(x,1.72,.05),'#ffffff',GLOSS,14),m.ball((.17,.13,.12),(x+.2,1.68,.05),'#ffffff',GLOSS,12),m.ball((.17,.12,.12),(x-.2,1.67,.05),'#ffffff',GLOSS,12)) for x in(-.86,.9)]; return m
def thanks():
    m=Mesh(); m.box((1.15,.92,1.05),(0,.47,0),'#36c9c6',GLOSS,r=.06,seg=2); m.box((1.28,.24,1.18),(0,1.02,0),'#2bb0ae',GLOSS,r=.06,seg=2); m.box((.24,1.18,1.2),(0,.6,0),'#ffcb2e',GLOSS,r=.03); m.box((1.3,1.16,.24),(0,.6,0),'#ffcb2e',GLOSS,r=.03); [m.torus(.24,.085,(s*.26,1.32,0),'#ffcb2e',GLOSS,22,10,rot=(90,0,0)) for s in(-1,1)]; m.ball(.13,(0,1.22,0),'#ff9a1f',GLOSS,14); m.poly(heartpts(.02),.16,'#ff2e4d',GLOSS,(0,1.92,0),bev=.05,smooth=60); m.poly(heartpts(.014),.1,'#ffffff',GLOSS,(-.33,.44,.56),bev=.03,smooth=60); return m
def please(): return person(skin='#ffd2ac',hair='#ffcf5a',style='bob',top='#ff7a4a',skirt=True,trim='#fff',shoe='#2f8fff',iris='#2f6fd0',lash=True,armL=[(-.36,.68,.2),(-.05,.82,.46)],armR=[(.36,.68,.2),(.05,.82,.46)],extra=lambda m,H:[m.poly(heartpts(.007),.05,'#ff5f9e',GLOW,(x,y,.2),bev=.01,smooth=60) for x,y in((-.72,1.72),(.72,1.72),(0,2.12))])
def byebye(): return person(skin='#ffcfa6',hair='#7a3f1d',style='pony',top='#36c9c6',bottom='#8d5bff',shoe='#ffcb2e',lash=True,mouth='closed',armL=[(-.46,.94,.06),(-.62,1.26,.14)],armR=[(.4,.66,.1),(.6,.62,.16)],extra=lambda m,H:(m.box((.62,.5,.26),(.72,.29,.18),'#ff9a2e',GLOSS,r=.07,seg=2),m.torus(.11,.03,(.72,.56,.18),'#7a4a24',GLOSS,16,6,rot=(90,0,0)),star(m,(.72,.3,.33),.12,'#ffffff',.04),[m.box((.08,.52,.28),(.72+x*.2,.29,.18),'#7a4a24',GLOSS,r=.02) for x in(-1,1)],bubble(m,(.9,1.98,.1),'Bye!',w=.66,s=.4)))
def love():
    m=Mesh(); sd(m,lambda P:su(.05,*[cap(P,(s*.4,1.36,0),(0,.42,0),.47,.2) for s in(-1,1)]),shade('#ff2e55'),3000); eyes(m,.26,1.24,.42,.12,ry=12); grin(m,0,1.06,.43,.2,.18); cheeks(m,.5,1.12,.37,.1,'#ffb0c0',ry=20); m.ball((.12,.2,.05),(-.56,1.6,.33),'#ffd0da',GLOW,12,rot=(-30,-22,28)); [m.poly(heartpts(r),.09,c,GLOSS,p,(0,0,a),bev=.025,smooth=60) for r,p,a,c in((.0135,(-1.05,1.75,0),16,'#ff8ab8'),(.017,(1.08,1.8,-.1),-14,'#ff6fae'),(.009,(.8,.5,.2),-10,'#ffb0d0'))]; return m
# ---------------------------------------------------------------- colours, numbers, letters, extras
def paint_():
    """a paint pot tipped over by its own colour; tinted at runtime"""
    m=Mesh(); sd(m,lambda P:np.maximum(su(.12,sph(P,(0,.02,.1),(.95,.13,.72)),sph(P,(.62,.02,.52),(.4,.12,.3)),sph(P,(-.72,.02,.4),(.34,.12,.34)),sph(P,(.1,.02,.82),(.3,.11,.24))),-P[:,1]),'#ffffff',1500,TINTG); m.lathe([(0,.1),(.52,.1),(.55,.14),(.55,1.1)],color='#eef2fa',mat=METAL,n=36); m.lathe([(.555,.3),(.565,.32),(.565,.9),(.555,.92)],color='#ffffff',mat=TINTG,n=36); m.torus(.55,.05,(0,1.1,0),'#f6f8ff',METAL,36,8); m.cyl(.53,.05,(0,1.06,0),'#ffffff',TINTG,34)
    q=np.random.default_rng(5); [m.tube([(math.sin(a)*.57,1.1,math.cos(a)*.57),(math.sin(a)*.61,1.12-.02,math.cos(a)*.61),(math.sin(a)*.6,1.05-l,math.cos(a)*.6)],[.09,.1,.09],'#ffffff',TINTG,9,smooth=8) for a,l in((-.62,.42),(-.36,.62),(-.08,.34),(.2,.72),(.46,.5),(.74,.3))]; sd(m,lambda P:np.maximum(sph(P,(0,1.1,0),(.62,.12,.62)),-(P[:,1]-1.04)),'#ffffff',900,TINTG)
    m.push((.16,1.12,-.05),(10,0,-24)); m.cyl(.07,.95,(0,.72,0),'#e2914f',GLOSS,14,r2=.05); m.cyl(.11,.22,(0,.2,0),'#dfe6ee',METAL,16); sd(m,lambda P:cap(P,(0,.12,0),(0,-.12,0),.13,.1),'#ffffff',240,TINTG); m.pop(); star(m,(0,.62,.575),.0001) if 0 else None; m.ball((.05,.2,.02),(-.27,.66,.5),'#ffffff',GLOW,8,rot=(0,-28,0)); return m
NC=['#ff4b55','#ff8a2e','#f5b400','#3cc45a','#1fb8a8','#2f8fff','#8d5bff','#ff5fae','#e0452e','#ffb51f']
def num(n):
    def f():
        m=Mesh(); text(m,str(n),(0,.52,0),2.1,.5,NC[n-1],GLOSS,.08 if n==8 else .12); k=min(n,5); rows=[k,n-k]
        for r,c in enumerate(rows): [(m.ball(.145,((i-(c-1)/2)*.34,.15,.28+r*.32),'#ffd23d' if NC[n-1]!='#ffb51f' else '#ff5fae',GLOSS,16),m.ball((.04,.05,.02),((i-(c-1)/2)*.34-.05,.21,.28+r*.32+.12),'#ffffff',GLOW,6)) for i in range(c)]
        return m
    return f
def letter(ch):
    def f(): m=Mesh(); u=Mesh(); text(u,ch,(0,0,0),2.2,.5,'#ffffff',TINTG,.11,res=3); l=Mesh(); base=text(Mesh(),'x',(0,0,0),2.2,.5); text(l,ch.lower(),(0,0,0),2.2,.5,'#ffffff',TINTG,.11,res=3); u._cat(); l._cat(); d=(.0 if ch not in 'GJPQY' else -.45); a=u.P0[:,0]; b=l.P0[:,0]; t=np.ptp(a)+np.ptp(b)+.14; m.merge(u,(-t/2-a.min(),0,0)); m.merge(l,(t/2-b.max(),d,0)); m.P=[p-[0,min(0,d),0] for p in m.P]; return m
    return f
def igloo(): m=Mesh(); sd(m,lambda P:np.maximum(sub(.02,su(.05,sph(P,(0,.0,0),(1.05,1.1,1.05)),np.maximum(np.hypot(P[:,0],P[:,1]-.1)-.52,np.abs(P[:,2]-.95)-.36)),np.maximum(np.hypot(P[:,0],P[:,1]-.08)-.34,-(P[:,2]-.7))),-P[:,1])+.0,lambda P,n:np.where((np.abs(np.sin(P[:,1:2]*12.5))<.16)|(np.abs(np.sin(np.arctan2(P[:,0:1],P[:,2:3])*6+np.floor(P[:,1:2]*3.98)*1.57))<.1),hx('#a9d4f5'),hx('#f4fbff'))*(.9+.1*np.clip(n[:,1:2]+.5,0,1)),8000,res=.03); m.cyl(.33,.02,(0,.08,.72),'#33507a',GLOSS,26,rot=(90,0,0)); m.cyl(1.35,.06,(0,.0,.15),'#ffffff',GLOSS,36,bev=.03); m.tube([(.3,1.0,0),(.3,1.6,0)],.025,'#c9713a',GLOSS,7); m.poly([(0,0),(.46,.14),(0,.3)],.04,'#ff4b55',GLOSS,(.3,1.3,0),bev=.01); return m
def juice(): m=Mesh(); m.box((.95,1.35,.62),(0,.68,0),'#ff9a2e',GLOSS,r=.05,seg=2); m.poly([(-.31,0),(.31,0),(0,.3)],.95,'#ffb75a',GLOSS,(0,1.35,0),(0,90,0),bev=.02,smooth=5); m.box((.95,.14,.06),(0,1.68,0),'#ffb75a',GLOSS,r=.02); m.cyl(.36,.05,(0,.66,.31),'#ffffff',GLOSS,30,rot=(90,0,0),bev=.015); m.ball((.24,.24,.09),(0,.63,.34),'#ff7a1a',GLOSS,18); m.ball((.13,.05,.04),(.1,.9,.38),'#3cc45a',GLOSS,10,rot=(0,0,30)); m.tube([(.25,1.4,0),(.28,1.95,0),(.55,2.1,0)],.045,lambda P,n:np.where(np.sin(P[:,1:2]*24)>0,hx('#ff4b55'),hx('#fff')),GLOSS,10,smooth=14); return m
def orange(): m=Mesh(); m.ball(.8,(0,.8,0),lambda P,n:hx('#ff8f1f')*(.9+.1*np.clip(n[:,1:2]+.5,0,1)),GLOSS,40); m.ball((.09,.03,.09),(0,1.6,0),'#5a9a3a',MATTE,10); m.push((.05,1.6,0),(0,-20,24)); sd(m,lambda P:sph(P,(.28,0,0),(.32,.045,.16)),shade('#4fc64a','#1f8a3a'),260,lo=(-.1,-.1,-.25),hi=(.7,.1,.25)); m.pop(); m.push((.95,.42,.45),(0,20,0)); m.cyl(.44,.16,(0,0,0),'#ff8f1f',GLOSS,34,rot=(90,0,0),bev=.03); m.cyl(.39,.18,(0,0,0),'#fff0c8',GLOSS,34,rot=(90,0,0)); [m.poly([(.05*math.cos(a),.05*math.sin(a)),(.36*math.cos(a-.3),.36*math.sin(a-.3)),(.37*math.cos(a),.37*math.sin(a)),(.36*math.cos(a+.3),.36*math.sin(a+.3))],.21,'#ffab3a',GLOSS,bev=.01) for a in np.linspace(0,6.283,9)[:-1]]; m.pop(); m.ball((.1,.16,.03),(-.36,1.1,.63),'#fff',GLOW,10,rot=(-22,-28,18)); return m
def sun(): m=Mesh(); m.ball((.62,.62,.46),(0,1,0),'#ffc928',GLOSS,32); [m.lathe([(.14,0),(0,.42 if i%2 else .3)],(math.cos(a)*.66,1+math.sin(a)*.66,0),'#ff9a1f' if i%2 else '#ffd84d',GLOSS,10,rot=(0,0,math.degrees(a)-90)) for i,a in enumerate(np.linspace(0,2*math.pi,16,endpoint=False))]; eyes(m,.2,1.1,.4,.1,ry=14); grin(m,0,.95,.44,.22,.18); cheeks(m,.38,.94,.35,.09,ry=30); return m
def umbrella():
    m=Mesh(); m.push((0,0,0),(8,0,-10)); n=8
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; V=[];F=[]; Q=7
        for j in range(Q+1):
            t=j/Q; r=1.02*math.sin(t*1.35)/math.sin(1.35); y=1.22+.62*math.cos(t*1.5)
            for k in range(5): a=a0+(a1-a0)*k/4; q=1-.09*math.sin(k/4*math.pi)*t; V.append((math.sin(a)*r*q,y+.05*math.sin(k/4*math.pi)*t,math.cos(a)*r*q))
        for j in range(Q):
            for k in range(4): b=j*5+k; F+=[[b,b+5,b+1],[b+1,b+5,b+6]]
        V=np.array(V);F=np.array(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); F=np.where((fn[:,1]<0)[:,None],F[:,::-1],F); c=['#ff4b55','#ffcb2e','#2f8fff','#3ccf6e'][i%4]; m.raw(V,F,c,GLOSS,ang=180); m.raw(V-[0,.02,0],F[:,::-1],mixc(c,'#1a0a30',.35),GLOSS,ang=180)
    m.cyl(.03,1.75,(0,.95,0),'#eef3fa',METAL,10); m.tube([(0,.2,0),(0,.0,0),(.1,-.1,0),(.22,-.02,0),(.22,.08,0)],.055,'#c9713a',GLOSS,10,smooth=14); m.ball(.06,(0,1.9,0),'#ffc21a',METAL,10); m.pop(); return m
def violin(): m=Mesh(); m.push((0,0,0),(0,0,-16)); prof=lambda y:np.interp(y,[0,.12,.36,.6,.74,.96,1.12,1.18],[.0,.38,.46,.27,.27,.36,.24,.0]); sd(m,lambda P:np.maximum(np.abs(P[:,0])-prof(P[:,1]),np.abs(P[:,2])-.13+.05*(np.abs(P[:,0])/.45)**2)*.8,shade('#c9561f','#8a2f10'),2200,res=.024); m.box((.12,1.0,.07),(0,1.36,.15),'#2a1a20',GLOSS,r=.02); m.box((.13,.62,.1),(0,1.5,.08),'#a8461a',GLOSS,r=.03); m.torus(.09,.055,(0,1.9,.06),'#a8461a',GLOSS,16,8,rot=(0,0,90)); [m.tube([(x,.16,.2),(x,.52,.27),(x*.7,1.8,.2)],.007,'#ffffff',METAL,4) for x in(-.045,-.015,.015,.045)]; m.box((.24,.12,.05),(0,.52,.2),'#ffd9a0',GLOSS,r=.015); [m.tube([(s*.2,.72,.14),(s*.17,.6,.155),(s*.23,.48,.145),(s*.2,.36,.13)],.02,K_,GLOSS,6,smooth=10) for s in(-1,1)]; [m.tube([(-.16,1.72+i*.1,.08),(.16,1.72+i*.1,.08)],.022,K_,GLOSS,6) for i in(0,1)]; m.pop(); m.tube([(.95,.05,.2),(.62,1.75,.2)],.03,'#c9713a',GLOSS,8); m.tube([(.88,.08,.24),(.55,1.75,.24)],.012,'#ffffff',GLOSS,5); return m
def table(): m=Mesh(); w='#e2914f'; m.box((1.9,.14,1.2),(0,1.0,0),w,GLOSS,r=.06,seg=2); [m.cyl(.09,.96,(x,.48,z),w,GLOSS,16,r2=.11) for x in(-.78,.78) for z in(-.42,.42)]; m.box((1.7,.1,1.0),(0,.9,0),'#c9713a',GLOSS,r=.03); return m
def carton(): m=Mesh(); c='#d9a05c'; m.box((1.1,.9,1.0),(0,.45,0),c,GLOSS,r=.03); m.box((1.12,.92,.2),(0,.45,0),'#f3d7a6',GLOSS,r=.01); m.poly(heartpts(.014),.04,'#ff4b55',GLOSS,(.3,.42,.5),bev=.01,smooth=60) ; return m
def glasses(): m=Mesh(); [(m.torus(.4,.075,(s*.5,.75,0),'#ff3d6e',GLOSS,34,10,rot=(90,0,0)),m.cyl(.38,.03,(s*.5,.75,0),'#bfe8ff',GLOSS,30,rot=(90,0,0)),m.tube([(s*.9,.8,0),(s*1.02,.82,-.3),(s*1.0,.7,-.9)],.05,'#ff3d6e',GLOSS,8,smooth=10),m.ball((.16,.05,.02),(s*.5-.1,.92,.03),'#fff',GLOW,8,rot=(0,0,30))) for s in(-1,1)]; m.tube([(-.12,.78,0),(0,.86,.03),(.12,.78,0)],.06,'#ff3d6e',GLOSS,8,smooth=8); return m
PACKS={
 'animals':dict(dog=dog,cat=lambda:cat_(),bird=bird,fish=fish,lion=lion,elephant=elephant,monkey=monkey,rabbit=rabbit,cat_happy=lambda:cat_('happy'),cat_sad=lambda:cat_('sad'),cat_wow=lambda:cat_('wow')),
 'colors':dict(paint=paint_),
 'numbers':{f'n{n}':num(n) for n in range(1,11)},
 'food':dict(apple=apple,banana=banana,milk=milk,bread=bread,egg=egg,cake=cake,cheese=cheese,water=water),
 'toys':{'ball':ball,'balloon':balloon,'car':car,'train':train,'kite':kite,'teddy-bear':teddy},
 'body':dict(eye=eye_,ear=ear,nose=nose,mouth=mouth,hand=hand,foot=foot,head=head,hair=hair),
 'family':dict(mommy=mommy,daddy=daddy,baby=baby,sister=sister,brother=brother,grandma=grandma),
 'clothes':dict(shirt=shirt,dress=dress,hat=hat,shoes=shoes,pants=pants,socks=socks),
 'home':dict(house=house,door=door,window=window,bed=bed,chair=chair,key=key),
 'feelings':dict(happy=happy,sad=sad,sleepy=sleepy,hungry=hungry,angry=angry,scared=scared),
 'greetings':{'hello':hello,'good-morning':morning,'thank-you':thanks,'please':please,'bye-bye':byebye,'i-love-you':love},
 'position':dict(table=table,carton=carton),
 'abc':{**{'l'+c:letter(c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'},'igloo':igloo,'juice':juice,'orange':orange,'queen':queen,'sun':sun,'umbrella':umbrella,'violin':violin,'fox':fox,'zebra':zebra}}
if __name__=='__main__':
    for p in sys.argv[1].split(','): finish(PACKS[p],'w_'+p,only=sys.argv[2].split(',') if len(sys.argv)>2 else None)

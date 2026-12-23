"""Candy Land: the first world of Monster Run (monsters/)."""
from common import *
import city
CR='#fff3df';PK='#ff8cc6';MT='#8df0cf';CH='#7a4526';WF='#e9a95c';YL='#ffd84a';BL='#6fc7ff';RD='#ff4f6d';PU='#a77bff'
RB=['#ff4f6d','#ff9d3b','#ffd84a','#57d98a','#4fb4ff','#a77bff']
def swirl(a,b,k=3,f=3.2):
    return lambda P,n:np.where(np.sin(np.arctan2(P[:,1:2]-P[:,1:2].mean(),P[:,0:1])*k+np.hypot(P[:,0:1],P[:,1:2]-P[:,1:2].mean())*f*2)>0,hx(a),hx(b))
def cane(a='#ff4f6d',b='#ffffff',f=9,t=1.): return lambda P,n:np.where(np.sin(P[:,1:2]*f+np.arctan2(n[:,2:3],n[:,0:1])*t)>0,hx(a),hx(b))
frost=lambda c:(lambda P,n:hx(c)*(.86+.18*np.clip(n[:,1:2],0,1)))
def drips(m,w,z,y,c,n,seed=0,ln=.5,r=.16):
    q=np.random.default_rng(seed)
    for i in range(n):
        x=-w/2+w*(i+.5)/n; l=ln*(.45+.9*q.random()); m.ball((r*1.15,l,r*.8),(x,y-l*.35,z),frost(c),GLOSS,10)
def sprink(m,pts,s=.16,seed=0):
    q=np.random.default_rng(seed)
    for i,p in enumerate(pts): m.box((s,.05,.05),p,RB[(i+seed)%6],GLOSS,r=.02,rot=(0,q.uniform(0,180),0))
def track():
    m=rail_tile('#f7c9dc','#8a4f2c','#fff6e6','#fff3df'); q=np.random.default_rng(3)
    for i in range(34): m.box((.2,.05,.06),(q.choice([-1.3,1.3,-4.1,4.1,0,2.6,-2.6])+q.uniform(-.25,.25),.035,-q.uniform(.2,9.8)),RB[i%6],GLOSS,r=.02,rot=(0,q.uniform(0,180),0))
    return m
def ctrain(c1,c2,c3,ic):
    m=city.train(c1,c2,c3,roof=ic); m.box((2.2,.3,11.6),(0,3.02,-6),frost(ic),GLOSS,r=.14,seg=2,sub=(3,1,10)); q=np.random.default_rng(5)
    for s in(-1,1):
        for i in range(20): l=q.uniform(.16,.5); m.ball((.09,l,.2),(s*1.12,2.95-l*.3,-.5-i*.58),frost(ic),GLOSS,8)
    drips(m,2.1,.06,2.98,ic,8,2,.42); sprink(m,[(q.uniform(-.95,.95),3.19,-q.uniform(.4,11.6)) for _ in range(34)],.2); return m
def choco():
    """a chocolate bar in a half open wrapper"""
    m=Mesh(); m.box((2.2,2.9,11.7),(0,1.5,-6),frost(CH),GLOSS,r=.14,seg=2,sub=(1,1,2)); m.box((2.26,1.3,11.8),(0,.75,-6),lambda P,n:np.where(np.abs(np.sin(P[:,2:3]*1.6))<.22,hx('#fff'),hx(RD)),GLOSS,r=.08,sub=(1,1,60))
    for i in range(8):
        for x in(-.52,.52): m.box((.92,.16,1.3),(x,3.0,-.85-i*1.47),frost('#8f5430'),GLOSS,r=.07,seg=2)
    for s in(-1,1): [m.box((.1,1.0,1.28),(s*1.1,2.2,-.85-i*1.47),frost('#8f5430'),GLOSS,r=.045) for i in range(8)]
    for x in(-.52,.52): m.box((.9,1.05,.12),(x,2.2,-.14),frost('#8f5430'),GLOSS,r=.05)
    for i in range(9): m.poly([(-.14,0),(.14,0),(0,.26)],.06,RD if i%2 else '#fff',GLOSS,(-.98+i*.245,1.36,-.06))
    return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.poly([(0,0),(6,0),(6,3.05)],2.1,lambda P,n:hx(WF)*(.85+.15*np.sign(np.sin(P[:,2:3]*7)*np.sin(P[:,1:2]*7))),MATTE,rot=(0,90,0)); m.push((0,1.55,-3),(math.degrees(a),0,0)); m.box((2.26,.18,ln),(0,0,0),frost(PK),GLOSS,r=.08,seg=2,sub=(2,1,6))
    for i in range(5):
        for s in(-1,1): m.box((.2,.04,.9),(s*.32,.1,ln/2-.8-i*1.2),'#fff',GLOSS,r=.01,rot=(0,s*45,0))
    for s in(-1,1): m.tube([(s*1.08,.1,ln/2),(s*1.08,.1,-ln/2)],.1,lambda P,n:np.where(np.sin(P[:,2:3]*7+P[:,1:2]*9)>0,hx(RD),hx('#fff')),GLOSS,8,smooth=40)
    m.pop(); return m
def low():
    m=Mesh(); m.cyl(.36,2.2,(0,.42,0),lambda P,n:np.where(np.sin(P[:,0:1]*8+np.arctan2(P[:,2:3],P[:,1:2]-.42)*2)>0,hx(PK),hx('#fff')),GLOSS,22,rot=(0,0,90),bev=.08)
    for s in(-1,1): m.lathe([(.12,0),(.46,.5),(.4,.55),(0,.2)],(s*1.0,.42,0),PK,GLOSS,12,rot=(0,0,-s*90))
    return m
def high():
    m=Mesh(); c=cane()
    for s in(-1,1): m.tube([(s*1.08,0,0),(s*1.08,1.4,0),(s*1.08,2.75,0)],.13,c,GLOSS,12,smooth=30); m.ball(.2,(s*1.08,2.82,0),RD,GLOSS,14)
    m.torus(.52,.27,(-.52,1.86,0),frost('#c98545'),MATTE,26,12,rot=(90,0,0)); m.torus(.52,.28,(-.52,1.86,.04),frost(PK),GLOSS,26,12,rot=(90,0,0)); m.torus(.52,.27,(.52,1.86,0),frost('#c98545'),MATTE,26,12,rot=(90,0,0)); m.torus(.52,.28,(.52,1.86,.04),frost(MT),GLOSS,26,12,rot=(90,0,0))
    for k,x in enumerate((-.52,.52)):
        for i in range(12): a=i*.52+k; m.box((.15,.05,.05),(x+math.cos(a)*.52,1.86+math.sin(a)*.52,.32),RB[i%6],GLOSS,r=.02,rot=(0,0,a*97))
    m.tube([(-1.08,2.6,0),(1.08,2.6,0)],.08,c,GLOSS,8,smooth=4); return m
def block():
    """a wobbly jelly bear"""
    m=Mesh(); c=lambda P,n:mixc('#ff3d8a','#ff9ac8',np.clip(P[:,1:2]/3,0,1)); m.ball((.88,.95,.72),(0,1.02,0),c,GLOSS,24); m.ball((.72,.66,.62),(0,2.25,0),c,GLOSS,24)
    for s in(-1,1): m.ball(.27,(s*.52,2.78,0),c,GLOSS,14); m.ball((.27,.42,.27),(s*.82,1.35,.3),c,GLOSS,12,rot=(30,0,s*35)); m.ball((.36,.34,.44),(s*.5,.3,.42),c,GLOSS,14); m.ball(.09,(s*.25,2.4,.56),'#3a1030',GLOSS,10); m.ball(.03,(s*.25+.03,2.44,.64),'#fff',GLOW,6)
    m.ball((.26,.19,.16),(0,2.12,.55),'#ffc4e0',GLOSS,14); m.ball((.08,.06,.06),(0,2.2,.7),'#3a1030',GLOSS,8); m.ball((.5,.55,.16),(0,1.0,.62),'#ffc4e0',GLOSS,16); return m
def cake(seed,tiers,cs,w=8.):
    m=Mesh(); y=0
    for i,(c,h) in enumerate(zip(cs,tiers)):
        r=w/2*(1-.2*i); m.cyl(r,h,(0,y+h/2,-w/2),lambda P,n,c=c:hx(c)*(.88+.12*np.sign(np.sin(np.arctan2(P[:,0:1],P[:,2:3]+w/2)*22))),MATTE,40,bev=.08); m.cyl(r+.16,.4,(0,y+h,-w/2),CR,GLOSS,40,bev=.16); n=int(r*4.4)
        for k in range(n):
            a=math.pi*2*k/n; l=.45+.5*((k*7+seed)%5)/4; m.ball((.28,l,.2),(math.cos(a)*(r+.04),y+h-l*.35,-w/2+math.sin(a)*(r+.04)),frost(CR),GLOSS,8,rot=(0,90-math.degrees(a),0))
        for k in range(n): a=math.pi*2*(k+.5)/n; (m.ball(.24,(math.cos(a)*r*.93,y+h+.3,-w/2+math.sin(a)*r*.93),RB[(k+i+seed)%6],GLOSS,10)) if k%2 else None
        y+=h
    z0=.02
    m.box((1.5,2.4,.3),(0,1.2,z0),CH,GLOSS,r=.1,seg=2); m.box((1.2,2.05,.36),(0,1.15,z0),frost('#9b5c33'),GLOSS,r=.06); m.ball(.11,(.4,1.2,z0+.22),YL,GLOSS,8)
    for s in(-1,1): m.cyl(.6,.3,(s*2.1,2.0,-.62),CR,GLOSS,18,rot=(90,s*28,0)); m.cyl(.46,.36,(s*2.1,2.0,-.62),'#ffe28a',GLOW,18,rot=(90,s*28,0))
    m.ball(.75,(0,y+.7,-w/2),'#ff2f52',GLOSS,18); m.tube([(0,y+1.3,-w/2),(.2,y+2.0,-w/2),(.7,y+2.4,-w/2)],.06,'#4c8a35',n=6,smooth=8); return m
def ginger(c,seed):
    m=Mesh(); g='#c9803f'; m.box((6.4,3.9,5.4),(0,1.95,-2.9),frost(g),r=.1,sub=(2,2,2)); m.poly([(-3.2,3.8),(3.2,3.8),(0,7.2)],5.3,g,pos=(0,0,-2.9))
    for s in(-1,1): m.box((5.1,.34,6.4),(s*1.9,5.65,-2.9),frost(CR),GLOSS,r=.15,seg=2,sub=(4,1,4),rot=(0,0,-s*46.5)); [m.ball(.3,(s*(.35+k*.62),7.25-k*.66,.12),RB[(k+seed)%6],GLOSS,12) for k in range(6)]
    for x in(-3.2,3.2): m.tube([(x,0,-.12),(x,2,-.12),(x,3.9,-.12)],.17,cane(),GLOSS,10,smooth=26)
    m.box((1.5,2.5,.2),(0,1.25,-.12),CH,GLOSS,r=.1); m.poly([(math.cos(a)*.75,math.sin(a)*.75) for a in np.linspace(0,math.pi,14)],.2,CH,GLOSS,(0,2.45,-.12)); m.torus(.42,.12,(0,2.0,.05),MT,GLOSS,18,8,rot=(90,0,0)); m.ball(.09,(.5,1.1,.05),YL,GLOSS,8)
    for x in(-2.05,2.05): m.box((1.35,1.35,.16),(x,2.0,-.15),CR,GLOSS,r=.06); m.box((1.08,1.08,.2),(x,2.0,-.13),'#ffdf7a',GLOW,r=.02); m.box((.12,1.1,.26),(x,2.0,-.13),CR,GLOSS,r=.02); m.box((1.1,.12,.26),(x,2.0,-.13),CR,GLOSS,r=.02); m.ball((.8,.2,.25),(x,1.2,-.05),c,GLOSS,12)
    m.cyl(.62,.25,(0,5.0,-.1),c,GLOSS,20,rot=(90,0,0),bev=.05); m.tube([(-2.6,3.8,-.05),(-1.3,3.5,.02),(0,3.8,-.05),(1.3,3.5,.02),(2.6,3.8,-.05)],.09,CR,GLOSS,8,smooth=20)
    m.cyl(.42,1.8,(1.9,6.5,-3.6),RD,GLOSS,14); m.ball(.6,(1.9,7.55,-3.6),frost(CR),GLOSS,14); return m
def cone(c,c2,seed):
    m=Mesh(); m.lathe([(0,0),(2.9,0),(3.0,.5),(2.5,.6),(2.2,3.6),(2.6,4.1),(0,4.1)],(0,0,-3),lambda P,n:hx(WF)*(.84+.16*np.sign(np.sin(np.arctan2(P[:,0:1],P[:,2:3]+3)*9+P[:,1:2]*3)*np.sin(np.arctan2(P[:,0:1],P[:,2:3]+3)*9-P[:,1:2]*3))),n=36)
    y=4.6
    for i,r in enumerate((2.9,2.35,1.7,1.0)): m.torus(r*.62,r*.5,(0,y,-3),frost(c if i%2==0 else c2),GLOSS,28,12); y+=r*.56
    m.lathe([(.85,0),(.5,.6),(0,1.3)],(0,y-.3,-3),frost(c),GLOSS,14); m.box((1.4,2.4,.3),(0,1.2,-.42),CH,GLOSS,r=.12,seg=2); [m.cyl(.36,.2,(s*1.35,2.4,-.75),'#ffe28a',GLOW,14,rot=(90,s*25,0)) for s in(-1,1)]; [m.box((.5,.12,.12),(math.cos(a)*2.7,4.7+.4*math.sin(a*3),-3+math.sin(a)*2.7),RB[k%6],GLOSS,r=.04,rot=(0,0,a*70)) for k,a in enumerate(np.linspace(0,6.1,16))]
    m.tube([(1.2,y-2,-3),(2.3,y+1.6,-3.2)],.28,cane(CH,'#c98545',3),GLOSS,10,smooth=16); return m
def lolly(c1,c2,h=4.2,r=1.35):
    m=Mesh(); m.cyl(.1,h,(0,h/2,0),'#fff',GLOSS,8); m.cyl(r,.42,(0,h+r*.8,0),None or (lambda P,n:np.where(np.sin(np.arctan2(P[:,1:2]-h-r*.8,P[:,0:1])*2+np.hypot(P[:,0:1],P[:,1:2]-h-r*.8)*6)>0,hx(c1),hx(c2))),GLOSS,40,rot=(90,0,0),bev=.12)
    for k in(1,2,3,4): # rings carry the swirl on the flat faces
        for s in(-1,1): m.tube([(math.cos(a)*r*.9*a/(5*math.pi),h+r*.8+math.sin(a)*r*.9*a/(5*math.pi),s*.2) for a in np.linspace(.4,5*math.pi,64)],.1,c2,GLOSS,6) if k==1 else None
    m.poly([(-.5,.28),(0,0),(-.5,-.28)],.1,c1,GLOSS,(0,h-.35,.1)); m.poly([(.5,.28),(0,0),(.5,-.28)],.1,c1,GLOSS,(0,h-.35,.1)); return m
def cotton(c,c2,seed):
    m=Mesh(); m.tube([(0,0,0),(.06,1.2,0),(0,2.6,0)],[.17,.14,.12],cane('#fff',PK,6),GLOSS,9,smooth=14); city.foliage(m,c,[((0,3.4,0),1.25),((.8,3.0,.2),.85),((-.8,3.05,-.1),.9),((.1,4.3,.1),.85),((.1,2.9,.7),.75)],(c,c2),seed); return m
def gumdrops(seed): m=Mesh(); q=np.random.default_rng(seed); [m.lathe([(.55*s,0),(.55*s,.3*s),(.42*s,.75*s),(.18*s,1.0*s),(0,1.04*s)],(x,0,z),(lambda P,n,c=RB[(i*2+seed)%6]:hx(c)*(.85+.3*(noise3(P,26,3)[:,None]>.25))),GLOSS,16,ang=70) for i,(x,z,s) in enumerate(((0,0,1.1),(.95,.25,.75),(-.85,.3,.85),(.2,.9,.6)))]; return m
def candies(): m=Mesh(); [(m.ball((.45,.45,.45),(x,.45,z),lambda P,n,c=c,x=x:np.where(np.sin(np.arctan2(P[:,2:3]-z,P[:,0:1]-x)*6)>0,hx(c),hx('#fff')),GLOSS,20),[m.lathe([(.05,0),(.34,.42),(0,.3)],(x+s*.38,.45,z),c,GLOSS,9,rot=(0,0,-s*90)) for s in(-1,1)]) for x,z,c in((0,0,RD),(1.2,.5,BL),(-1.1,.6,YL))]; return m
def cupcake(): m=Mesh(); m.lathe([(0,0),(.7,0),(.95,.95),(0,.95)],color=lambda P,n:np.where(np.sin(np.arctan2(P[:,2:3],P[:,0:1])*16)>0,hx(BL),hx('#e8f7ff')),mat=GLOSS,n=48); [m.torus(r*.6,r*.5,(0,y,0),frost(PK),GLOSS,22,10) for r,y in((1.0,1.15),(.74,1.6),(.44,1.98))]; m.ball(.24,(0,2.36,0),'#ff2f52',GLOSS,12); sprink(m,[(math.cos(a)*r,y,math.sin(a)*r) for a,r,y in((.3,.9,1.55),(1.4,.95,1.5),(2.6,.9,1.55),(3.9,.95,1.5),(5.2,.9,1.55),(.9,.62,1.98),(2.9,.62,1.98),(4.8,.62,1.98))],.2); return m
def gingerman():
    m=Mesh(); g=frost('#c9803f'); m.push((0,.0,0),(0,0,0)); m.ball((.55,.52,.2),(0,2.15,0),g,n=18); m.box((.8,1.0,.34),(0,1.25,0),g,r=.15,seg=2); [m.ball((.55,.2,.18),(s*.62,1.5,0),g,n=12,rot=(0,0,s*22)) for s in(-1,1)]; [m.ball((.24,.5,.2),(s*.27,.48,0),g,n=12,rot=(0,0,-s*8)) for s in(-1,1)]; [m.ball(.07,(s*.2,2.25,.2),'#fff',GLOSS,8) for s in(-1,1)]; m.tube([(-.22,2.02,.2),(0,1.92,.22),(.22,2.02,.2)],.035,'#fff',GLOSS,6,smooth=8); [m.ball(.08,(0,1.55-k*.28,.19),RB[k],GLOSS,8) for k in range(3)]; [m.tube([(s*.95,1.62,.19),(s*1.02,1.44,.19)],.04,'#fff',GLOSS,6) for s in(-1,1)]; m.pop(); return m
def lamp(): m=Mesh(); c=cane(); m.tube([(0,0,0),(0,2.5,0),(0,4.4,0),(.35,5.1,0),(1.0,5.2,0),(1.35,4.7,0)],.13,c,GLOSS,10,smooth=50); m.ball(.34,(1.35,4.4,0),'#fff0b8',GLOW,14); m.ball(.36,(0,.12,0),frost(MT),GLOSS,14); return m
def fence():
    m=Mesh(); m.box((.36,.32,10),(0,.12,-5),frost(CR),GLOSS,r=.12,seg=2,sub=(1,1,8),skip='z+z-')
    for i in range(10): c=RB[i%6]; m.lathe([(.26,0),(.26,.55),(.2,.85),(0,1.0)],(0,.24,-.5-i),(lambda P,n,c=c:hx(c)*(.9+.1*np.clip(n[:,1:2],0,1))),GLOSS,14,ang=70)
    return m
def ground():
    m=Mesh(); r=np.linspace(0,14,15);V=[];F=[]; zs=np.linspace(0,-10,9)
    for x in r:
        for z in zs: V.append([-x,.12+.2*math.sin(x*.8)*(x>1)*math.sin(z*math.pi/5)**2+.05*x*(x>1),z])
    for i in range(14):
        for j in range(8): a=i*9+j;F+=[[a,a+1,a+9],[a+1,a+10,a+9]]
    m.raw(np.array(V),np.array(F),lambda P,n:mixc('#a8f0c8','#d6ffe6',np.clip(.5+noise3(P,1.3,2)[:,None],0,1)),MATTE,ang=180); q=np.random.default_rng(1); sprink(m,[(-q.uniform(.5,6),.2,-q.uniform(.2,9.8)) for _ in range(18)],.24); m.box((.34,.5,10),(0,-.03,-5),frost(PK),GLOSS,r=.08,skip='y-z+z-'); return m
def bridge():
    m=Mesh(); t=np.linspace(0,math.pi,34)
    for i,c in enumerate(RB): R0=7.6-i*.42; m.tube([(math.cos(a)*R0,math.sin(a)*R0*1.22,0) for a in t],.27,c,GLOSS,8)
    for s in(-1,1): [m.ball((r,r*.8,r),(s*(6.6+dx),.4+dy,dz),frost('#ffffff'),n=14) for dx,dy,dz,r in((0,0,0,1.0),(.8,.1,.3,.8),(-.6,0,.35,.6),(.3,.7,0,.75))]
    return m
def sky():
    o=[]
    for i,(w,h,c) in enumerate([(30,30,'#ffb3dc'),(26,24,'#b9a2ff'),(34,36,'#9fe6ff')]):
        m=Mesh(); t=np.linspace(0,math.pi/2,9); m.lathe([(w*.6*math.cos(a)**.8,h*math.sin(a)-2) for a in t[:-1]]+[(0,h-2)],color=lambda P,n,c=c:np.where(P[:,1:2]>h*.52+noise3(P,.22)[:,None]*h*.1,hx('#fff8ee'),hx(c)),n=18,ang=80); m.ball(w*.07,(0,h-1,0),'#ff4f6d',n=10); o.append(m)
    return o
def build():
    it={'track':track(),'t1':ctrain('#ff6fb0','#fff3df','#ffd84a','#fff3fa'),'t2':choco(),'t3':ctrain('#5cc9e8','#fff3df','#ff6fb0','#ff9ed0'),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':cake(1,(3.6,3.0,2.4),(PK,'#ffe0a8',MT)),'b2':ginger(PK,1),'b3':cone(PK,CR,1),'b4':ginger(BL,3),'b5':cake(4,(4.2,3.4),(BL,CR),7.4),'b6':cone(MT,'#fff0a8',2),'tree':cotton('#ff7fc0','#ffd9ee',1),'tree2':cotton('#7fc8ff','#e2f4ff',4),'p1':lolly(RD,'#fff'),'p2':gumdrops(1),'p3':lolly(PU,YL,3.4,1.15),'p4':candies(),'p5':cupcake(),'p6':gingerman(),'lamp':lamp(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(1.8 if k[0]=='b' else .8,.5,18,ground=k!='track')
    save('../monsters/models/candy.txt',it)
if __name__=='__main__': build()

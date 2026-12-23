"""Toy Town: a playroom world of Monster Run (monsters/)."""
from common import *
import city
R_='#ff4b55';B_='#2f8fff';Y_='#ffcb2e';G_='#3ccf6e';O_='#ff8f35';P_='#9a6bff';W_='#fff6e6';WD='#e2b077';K_='#ff7fc0'
C6=[R_,Y_,B_,G_,O_,P_]
wood=lambda c=WD:(lambda P,n:hx(c)*(.9+.1*np.sin(P[:,0:1]*3+P[:,1:2]*9+np.sin(P[:,2:3]*4)*1.4)))
LET={'A':[[(-.3,-.4),(0,.4),(.3,-.4)],[(-.16,-.08),(.16,-.08)]],'B':[[(-.22,-.4),(-.22,.4),(.1,.36),(.2,.2),(.08,.03),(-.2,.02),(.12,-.02),(.26,-.2),(.1,-.38),(-.22,-.4)]],'C':[[(.26,.26),(0,.4),(-.26,.18),(-.26,-.18),(0,-.4),(.26,-.26)]]}
def letter(m,ch,pos,rot,c,s=1.,r=.07):
    m.push(pos,rot,s); [m.tube([(x,y,0) for x,y in l],r,c,GLOSS,6) for l in LET[ch]]; m.pop()
def cube(m,pos,s,c,ch,ry=0):
    m.push(pos,(0,ry,0)); m.box((s,s,s),(0,s/2,0),W_,GLOSS,r=s*.08,seg=2)
    for a in range(4): m.push((0,s/2,0),(0,a*90,0)); m.box((s*.84,s*.84,.05),(0,0,s*.5),c,GLOSS,r=.02); m.box((s*.68,s*.68,.05),(0,0,s*.515),W_,GLOSS,r=.02); letter(m,ch,(0,0,s*.55),(0,0,0),c,s*.72,.09); m.pop()
    m.box((s*.84,.05,s*.84),(0,s,0),c,GLOSS,r=.02); m.pop()
def brick(m,pos,n,k,c,h=.96,u=.8,ry=0):
    """studded brick, n x k studs"""
    m.push(pos,(0,ry,0)); m.box((n*u-.03,h,k*u-.03),(0,h/2,0),c,GLOSS,r=.05); [m.cyl(u*.3,.17,((i-(n-1)/2)*u,h+.08,(j-(k-1)/2)*u),c,GLOSS,12,bev=.03) for i in range(n) for j in range(k)]; m.pop()
def track():
    m=Mesh(); m.box((8.8,.5,10),(0,-.25,-5),lambda P,n:hx('#8fd0ff')*(.93+.09*np.sign(np.sin(P[:,0:1]*math.pi/2.2)*np.sin(P[:,2:3]*math.pi/2.5))),r=0,sub=(24,1,24),skip='y-z+z-')
    for x in(-2.6,0,2.6):
        for i in range(10): m.box((1.95,.12,.42),(x,.03,-.5-i),C6[(i+int(x>0)*2+int(x<0)*4)%6],GLOSS,r=.04,skip='y-')
        for d in(-.62,.62): m.box((.18,.16,10),(x+d,.15,-5),wood(),r=.03,skip='y-z+z-')
    for x in(-4.35,4.35): m.box((.5,.45,10),(x,0,-5),Y_,GLOSS,r=.08,skip='z+z-y-')
    return m
def ttrain(c1,c2,c3):
    """wooden toy train: three carriages of blocks"""
    m=Mesh(); L=12.
    for k in range(3):
        z=-2-4*k; a=[c1,c2,c3][k]; m.box((2.2,.5,3.9),(0,.62,z),wood(),r=.1,seg=2); m.box((2.1,2.05,3.7),(0,1.85,z),a,GLOSS,r=.16,seg=2); m.box((2.24,.28,3.9),(0,2.98,z),wood('#f0c890'),r=.1,seg=2)
        for s in(-1,1):
            for zz in(-1.15,1.15): m.cyl(.5,.24,(s*1.02,.52,z+zz),R_ if a!=R_ else Y_,GLOSS,22,rot=(0,0,90),bev=.05); m.cyl(.2,.3,(s*1.04,.52,z+zz),W_,GLOSS,14,rot=(0,0,90),bev=.03)
            m.box((.08,1.0,1.1),(s*1.05,2.1,z+.95),W_,GLOSS,r=.03); m.box((.08,.8,.9),(s*1.07,2.1,z+.95),'#234a80',WINDOW,r=.02); m.box((.08,1.0,1.1),(s*1.05,2.1,z-.95),W_,GLOSS,r=.03); m.box((.08,.8,.9),(s*1.07,2.1,z-.95),'#234a80',WINDOW,r=.02); m.ball(.17,(s*1.06,1.2,z),Y_,GLOSS,10)
        for x in(-.6,0,.6): m.cyl(.2,.1,(x,3.14,z+.9),a,GLOSS,12); m.cyl(.2,.1,(x,3.14,z-.9),a,GLOSS,12)
    # a friendly face at the near end
    m.cyl(.86,.3,(0,1.85,.0),W_,GLOSS,30,rot=(90,0,0),bev=.08); [(m.ball((.2,.27,.1),(s*.3,2.05,.16),'#fff',GLOSS,14),m.ball((.1,.15,.07),(s*.28,2.03,.24),'#1c2050',GLOSS,10),m.ball((.13,.09,.05),(s*.55,1.68,.14),'#ff9ab0',GLOSS,8)) for s in(-1,1)]; m.tube([(-.3,1.6,.17),(0,1.44,.18),(.3,1.6,.17)],.05,'#1c2050',GLOSS,6,smooth=10); m.box((1.9,.3,.26),(0,.62,.06),R_,GLOSS,r=.08); return m
def bricks():
    m=Mesh(); 
    for l,(cs) in enumerate(((R_,B_,Y_),(G_,O_,R_),(B_,Y_,P_))):
        off=[0,1.3,0][l]; 
        for k in range(4 if off else 3):
            z0=-4*k+(off if k else 0); z1=max(-12,-4*(k+1)+off); 
            if z1<z0: m.box((2.2,.93,z0-z1-.05),(0,.5+l*.97,(z0+z1)/2-(.03 if k==0 else 0)),cs[k%3],GLOSS,r=.06)
    [m.cyl(.3,.17,(x,3.06,-.6-i*1.2),[B_,Y_,P_][min(2,i//4)] if 0 else '#ffffff' if 0 else [B_,B_,B_,B_,Y_,Y_,Y_,P_,P_,P_][i],GLOSS,14,bev=.03) for x in(-.55,.55) for i in range(10)]; return m
def ramp():
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6); m.poly([(0,0),(6,0),(6,3.05)],2.1,wood(),MATTE,rot=(0,90,0)); m.push((0,1.55,-3),(math.degrees(a),0,0)); m.box((2.2,.16,ln),(0,0,0),B_,GLOSS,r=.06)
    for i in range(5):
        for s in(-1,1): m.box((.2,.04,.9),(s*.32,.09,ln/2-.8-i*1.2),Y_,GLOSS,r=.01,rot=(0,s*45,0))
    [m.box((.2,.36,ln),(s*1.05,.1,0),R_,GLOSS,r=.07) for s in(-1,1)]; m.pop(); return m
def low():
    m=Mesh()
    for i in range(5): m.cyl(.21,.44-.0,(-.9+i*.45,.45,0),C6[i],GLOSS,20,rot=(0,0,90)) if 0 else None
    m.cyl(.3,1.75,(-.12,.62,0),R_,GLOSS,6,rot=(0,0,90)); m.cyl(.31,.3,(.72,.62,0),'#dfe6ee',METAL,16,rot=(0,0,90)); m.cyl(.3,.34,(1.0,.62,0),K_,GLOSS,16,rot=(0,0,90),bev=.08); m.lathe([(.3,0),(.09,.36),(0,.46)],(-.99,.62,0),lambda P,n:np.where(P[:,0:1]<-1.25,hx('#3a2a3a'),hx('#f3d3a4')),MATTE,6,rot=(0,0,90)); [m.box((.2,.36,.9),(x,.18,0),wood(),r=.05) for x in(-.7,.6)]; return m
def high():
    m=Mesh(); [(m.cyl(.2,2.6,(s*1.06,1.3,0),lambda P,n:np.where(np.sin(P[:,1:2]*7)>0,hx(Y_),hx(R_)),GLOSS,16) ,m.ball(.27,(s*1.06,2.75,0),B_,GLOSS,14),m.cyl(.4,.16,(s*1.06,.08,0),wood(),MATTE,18)) for s in(-1,1)]
    m.box((2.3,.95,.36),(0,1.8,0),W_,GLOSS,r=.1,seg=2)
    for i in range(11): m.box((.18,.6 if i%7 in(1,2,4,5,6) else .9,.1),(-.98+i*.196,1.8+(-.15 if i%7 in(1,2,4,5,6) else 0),.19),'#fff',GLOSS,r=.02); (m.box((.12,.52,.16),(-.98+i*.196+.098,1.99,.2),'#1c2050',GLOSS,r=.02) if i%7 in(0,1,3,4,5) else None)
    m.tube([(-1.06,2.6,0),(0,2.75,0),(1.06,2.6,0)],.07,G_,GLOSS,8,smooth=12); return m
def bear(m,pos=(0,0,0),s=1.,ry=0,c='#c98545',c2='#f0cf9a',bow=R_):
    m.push(pos,(0,ry,0),s); f=lambda P,n:hx(c)*(.85+.2*np.clip(n[:,1:2]*.5+.5+.12*noise3(P,30,1)[:,None],0,1)); m.ball((.8,.86,.7),(0,.9,0),f,n=20); m.ball((.7,.64,.6),(0,2.05,0),f,n=20); m.ball((.5,.56,.16),(0,.9,.58),c2,n=16); m.ball((.3,.23,.24),(0,1.92,.55),c2,n=14); m.ball((.11,.08,.07),(0,2.03,.78),'#33201a',GLOSS,10)
    for t in(-1,1): m.ball(.26,(t*.54,2.58,0),f,n=12); m.ball(.15,(t*.54,2.58,.17),c2,n=10); m.ball((.24,.5,.24),(t*.86,1.12,.24),f,n=12,rot=(38,0,t*30)); m.ball((.32,.32,.52),(t*.52,.32,.6),f,n=14); m.ball((.2,.2,.06),(t*.52,.34,1.1),c2,n=12); m.ball(.085,(t*.24,2.2,.52),'#1c1420',GLOSS,10); m.ball((.24,.18,.09),(t*.22,1.5,.55),bow,GLOSS,10,rot=(0,0,t*20))
    m.ball(.09,(0,1.5,.63),Y_,GLOSS,8); m.pop()
def block(): m=Mesh(); bear(m,(0,0,0),1.12); return m
def blockhouse(seed,cs,rows,w=3):
    m=Mesh(); u=2.45; q=np.random.default_rng(seed); k=0
    for y in range(rows):
        for x in range(w):
            c=cs[(x+y*2+seed)%len(cs)]; xx=(x-(w-1)/2)*u; k+=1; m.box((u-.08,u-.08,4.2),(xx,u*(y+.5),-2.1),c,GLOSS,r=.12,seg=2); door=y==0 and x==w//2
            if door: m.box((1.3,1.9,.14),(xx,1.0,.02),W_,GLOSS,r=.06); m.box((1.05,1.65,.18),(xx,.9,.04),R_ if c!=R_ else B_,GLOSS,r=.05); m.ball(.1,(xx+.32,.9,.16),Y_,GLOSS,8)
            elif (x+y+seed)%2: m.box((1.5,1.5,.12),(xx,u*(y+.5),.02),W_,GLOSS,r=.05); m.box((1.2,1.2,.16),(xx,u*(y+.5),.04),'#ffe08a' if (x+y)%3 else '#7cc7ff',GLOW if (x+y)%3 else WINDOW,r=.02); m.box((.12,1.2,.22),(xx,u*(y+.5),.04),W_,GLOSS,r=.01); m.box((1.2,.12,.22),(xx,u*(y+.5),.04),W_,GLOSS,r=.01)
            else: letter(m,'ABC'[(k+seed)%3],(xx,u*(y+.5),.04),(0,0,0),W_,1.7,.09)
    H=rows*u; ww=w*u
    if seed%2: m.poly([(-ww/2-.3,0),(ww/2+.3,0),(0,2.9)],4.4,R_,GLOSS,(0,H,-2.1),bev=.1); m.cyl(.5,.2,(0,H+1.1,.12),Y_,GLOSS,20,rot=(90,0,0))
    else: [(m.cyl(1.05,1.7,(x,H+.85,-2.1),[Y_,G_,B_][i%3],GLOSS,22,bev=.08),m.lathe([(1.35,0),(0,2.0)],(x,H+1.7,-2.1),[B_,R_,P_][i%3],GLOSS,22),m.ball(.2,(x,H+3.8,-2.1),Y_,GLOSS,10)) for i,x in enumerate((-ww/2+1.2,ww/2-1.2))]
    return m
def brickhouse(seed):
    m=Mesh(); q=np.random.default_rng(seed); u=.8
    for y in range(9):
        w=8-(y>5)*2-(y>7)*2; k=0; x=-w/2*u+(0 if y%2 else -.0)
        while x<w/2*u-.01:
            n=int(min(q.choice([2,3,4]),round((w/2*u-x)/u))); c=C6[int(q.integers(0,6))]; brick(m,(x+n*u/2,y*.96,-1.7),n,4 if y in(5,7,8) else 1,c) if y in(5,7,8) else m.box((n*u-.03,.93,3.2),(x+n*u/2,y*.96+.48,-1.7),c,GLOSS,r=.05); x+=n*u
    m.box((1.5,2.3,.2),(-1.4,1.15,.0),W_,GLOSS,r=.05); m.box((1.2,2.0,.26),(-1.4,1.05,.0),G_,GLOSS,r=.05); m.box((1.8,1.5,.2),(1.4,2.2,0),W_,GLOSS,r=.05); m.box((1.5,1.2,.26),(1.4,2.2,0),'#ffe08a',GLOW,r=.02); m.box((.1,1.2,.32),(1.4,2.2,0),W_,GLOSS,r=.01); return m
def toybox():
    m=Mesh(); m.box((6.4,3.4,4),(0,1.7,-2.1),lambda P,n:np.where(np.abs(np.sin(P[:,0:1]*1.47))<.06,hx('#a8743c'),wood()(P,n)),r=.12,sub=(40,1,1)); m.box((6.8,.4,4.4),(0,3.5,-2.1),R_,GLOSS,r=.12,seg=2); m.box((6.6,.35,4.2),(0,5.2,-4.6),R_,GLOSS,r=.12,seg=2,rot=(68,0,0)); [letter(m,c,(-1.9+i*1.9,1.75,0),(0,0,0),[B_,Y_,G_][i],2.2,.12) for i,c in enumerate('ABC')]
    bear(m,(-1.6,3.2,-2.0),1.35); m.ball(1.25,(1.5,4.6,-2.0),lambda P,n:np.where(np.abs(np.sin(np.arctan2(P[:,2:3]+2,P[:,0:1]-1.5)*3))>.5,hx(R_),hx('#fff')),GLOSS,30); m.lathe([(.8,0),(.9,2.4),(.55,3.4),(0,4.1)],(3.0-.4,3.1,-3.0),lambda P,n:np.where(P[:,1:2]>6.0,hx(R_),hx('#eef3fa')),GLOSS,18); m.cyl(.3,.1,(2.6,5.2,-2.1),B_,GLOW,14,rot=(90,0,0)); return m
def crayons(seed):
    m=Mesh(); m.box((3.0,2.6,1.6),(0,1.3,0),Y_,GLOSS,r=.08); m.box((3.04,.7,1.64),(0,1.4,0),G_,GLOSS,r=.05)
    for i in range(6):
        for j in range(2): c=C6[(i+j*2+seed)%6]; h=3.2+.5*((i*3+j+seed)%4)/3; m.cyl(.21,h,(-1.2+i*.48,h/2+.3,-.35+j*.7),c,GLOSS,12); m.lathe([(.21,0),(.09,.4),(0,.42)],(-1.2+i*.48,h+.3,-.35+j*.7),c,MATTE,12)
    return m
def pencil(c,h=6.4): m=Mesh(); m.cyl(.42,h,(0,h/2,0),c,GLOSS,6,flat=True); m.lathe([(.42,0),(.13,.8),(.12,.8),(0,1.15)],(0,h,0),lambda P,n:np.where(P[:,1:2]>h+.72,hx('#2b2540'),hx('#f3d3a4')),MATTE,6,flat=True); m.cyl(.44,.36,(0,.6,0),'#dfe6ee',METAL,16); m.cyl(.43,.45,(0,.22,0),K_,GLOSS,16); return m
def stackr(): m=Mesh(); m.cyl(1.0,.22,(0,.11,0),wood(),MATTE,24,bev=.05); m.cyl(.14,2.6,(0,1.3,0),W_,GLOSS,10); [m.torus(.86-.13*i,.29-.02*i,(0,.48+i*.46,0),C6[i],GLOSS,26,10) for i in range(5)]; m.ball(.3,(0,2.85,0),R_,GLOSS,14); return m
def duck(): m=Mesh(); m.ball((.8,.62,1.0),(0,.62,0),Y_,GLOSS,20); m.ball(.52,(0,1.5,.5),Y_,GLOSS,18); m.ball((.3,.1,.32),(0,1.42,1.05),O_,GLOSS,12); [(m.ball((.1,.13,.06),(s*.2,1.65,.93),'#1c2050',GLOSS,10),m.ball((.16,.34,.55),(s*.74,.75,-.1),mixc(Y_,O_,.25),GLOSS,12)) for s in(-1,1)]; m.lathe([(.3,0),(0,.6)],(0,.9,-.8),Y_,GLOSS,10,rot=(-50,0,0)); return m
def blocks3(): m=Mesh(); cube(m,(-.62,0,0),1.15,R_,'A',12); cube(m,(.72,0,.1),1.15,B_,'B',-14); cube(m,(0,1.15,.0),1.1,G_,'C',5); return m
def top_(): m=Mesh(); m.lathe([(0,0),(.12,.25),(1.0,1.0),(1.05,1.15),(.8,1.45),(.2,1.65),(.12,2.2),(0,2.25)],color=lambda P,n:np.where(np.sin(P[:,1:2]*14)>0,hx(R_),hx(Y_)),mat=GLOSS,n=30); m.ball(.2,(0,2.3,0),B_,GLOSS,10); return m
def lamp(): m=Mesh(); m.cyl(.5,.2,(0,.1,0),R_,GLOSS,20,bev=.05); [m.cyl(.16,.55,(0,.45+i*.55,0),C6[i%6],GLOSS,14) for i in range(8)]; m.tube([(0,4.7,0),(.4,5.2,0),(1.1,5.2,0)],.1,W_,GLOSS,8,smooth=10); m.lathe([(.55,-.5),(.18,.05),(0,.08)],(1.2,5.1,0),B_,GLOSS,18); m.ball(.27,(1.2,4.65,0),'#fff0b8',GLOW,12); return m
def fence():
    m=Mesh(); m.box((.16,.18,10),(0,.42,-5),W_,GLOSS,r=.04,skip='z+z-'); m.box((.16,.18,10),(0,.85,-5),W_,GLOSS,r=.04,skip='z+z-')
    for i in range(10): c=C6[i%6]; m.cyl(.2,1.05,(0,.55,-.5-i),c,GLOSS,10); m.lathe([(.2,0),(.08,.32),(0,.34)],(0,1.07,-.5-i),c,MATTE,10)
    return m
def ground():
    m=Mesh(); m.box((14,.4,10),(-7,-.05,-5),lambda P,n:hx('#ffe2a6')*(1+.0*P[:,0:1]),r=0,skip='y-z+z-')
    for i in range(6): # foam puzzle mat
        for j in range(4): c=['#ffb3c7','#b8e6ff','#c9f2c0','#ffe9a0','#dccbff'][(i*2+j*3)%5]; m.box((2.26,.06,2.44),(-1.35-i*2.34,.17,-1.25-j*2.5),c,r=.03)
    m.box((.3,.5,10),(0,0,-5),W_,GLOSS,r=.05,skip='y-z+z-'); return m
def bridge():
    m=Mesh()
    for s in(-1,1): [m.box((1.7,1.7,1.7),(s*6.2,.88+i*1.72,0),[R_,Y_,B_,G_][i] if s>0 else [B_,G_,R_,Y_][i],GLOSS,r=.12,seg=2) for i in range(4)]; [letter(m,'ABC'[(i+(s>0))%3],(s*6.2,.88+i*1.72,.9),(0,0,0),W_,1.3,.09) for i in range(4)]
    m.box((14.6,.8,2.0),(0,7.3,0),wood(),r=.12); m.poly([(math.cos(a)*3.6,math.sin(a)*2.4) for a in np.linspace(0,math.pi,20)]+[(math.cos(a)*1.9,math.sin(a)*1.1) for a in np.linspace(math.pi,0,16)],1.6,R_,GLOSS,(0,7.7,0),bev=.1); [m.lathe([(1.0,0),(0,1.9)],(s*6.2,7.7,0),[P_,O_][s>0],GLOSS,20) for s in(-1,1)]; return m
def sky():
    o=[]
    for i,(w,h) in enumerate([(12,30),(16,22),(11,38)]):
        m=Mesh(); n=[3,2,4][i]; [m.box((w*(1-.12*k),h/n*.97,w*(1-.12*k)),(k%2*1.2-.6,h/n*(k+.5),0),mixc(C6[(i*2+k)%6],'#ffffff',.42),r=.4,skip='y-') for k in range(n)]; (m.lathe([(w*.45,0),(0,h*.32)],(0,h,0),mixc(R_,'#fff',.35),n=14) if i!=1 else m.ball(w*.33,(0,h+w*.28,0),mixc(Y_,'#fff',.35),n=12)); o.append(m)
    return o
def build():
    it={'track':track(),'t1':ttrain(R_,Y_,B_),'t2':bricks(),'t3':ttrain(G_,O_,P_),'ramp':ramp(),'low':low(),'high':high(),'block':block(),'b1':blockhouse(1,(B_,Y_,G_,O_),3),'b2':blockhouse(2,(R_,Y_,P_,B_),4),'b3':brickhouse(3),'b4':toybox(),'b5':blockhouse(3,(K_,W_,B_,Y_),2),'b6':brickhouse(8),'tree':pencil(Y_),'tree2':pencil(G_,5.2),'p1':crayons(1),'p2':stackr(),'p3':duck(),'p4':blocks3(),'p5':top_(),'p6':(lambda m:(bear(m,c='#ff9ccf',c2='#ffe3f3',bow=B_),m)[1])(Mesh()),'lamp':lamp(),'fence':fence(),'ground':ground(),'bridge':bridge()}
    for i,m in enumerate(sky()): it['sky%d'%i]=m
    for k,m in it.items():
        if k[:3]!='sky' and k!='ground': m.ao(1.8 if k[0]=='b' else .8,.5,18,ground=k!='track')
    save('../monsters/models/toys.txt',it)
if __name__=='__main__': build()

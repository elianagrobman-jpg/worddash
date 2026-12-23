from common import *
def train(c1,c2,c3='#ffffff',L=12.,roof='#dfe6ee'):
    """origin at the near end; body runs to z=-L; roof walkable at y=3.1"""
    m=Mesh(); W=2.24; z=-L/2
    body=lambda p,n:np.where((p[:,1:2]>1.12)&(p[:,1:2]<1.3),hx(c3),np.where(p[:,1:2]>2.56,hx(c2),hx(c1)*(.8+.2*np.clip((p[:,1:2]-.3)/1.5,0,1))))
    m.box((W-.3,.34,L-.6),(0,.36,z),'#2a2f42',r=0,skip='y+')
    # shell as stacked bands so stripe edges stay crisp
    m.box((W,.74,L-.1),(0,.8,z),grad(mixc(c1,'#000',.25),c1,.4,1.1),GLOSS,r=.1,sub=(1,1,6),skip='y+')
    m.box((W+.02,.16,L-.08),(0,1.2,z),c3,GLOSS,r=0,sub=(1,1,6))
    m.box((W,1.3,L-.1),(0,1.92,z),c1,GLOSS,r=0,sub=(1,2,6),skip='y+y-')
    m.box((W,.6,L-.1),(0,2.72,z),c2,GLOSS,r=.22,seg=2,sub=(1,1,6),skip='y-')
    m.box((W-.55,.1,L-.5),(0,3.05,z),roof,r=.04,sub=(1,1,5)); 
    for i in range(3): 
        zz=-2.2-i*(L-4.4)/2; m.box((1.0,.14,1.3),(0,3.06,zz),mixc(roof,'#7f8aa0',.35),r=.05); [m.box((.86,.02,.06),(0,3.14,zz-.4+j*.2),'#59637a',r=0) for j in range(5)]
    n=4; sp=(L-2)/n
    for s in(-1,1):
        x=s*(W/2+.005)
        for i in range(n):
            c=-1-sp*(i+.5)
            if i in(1,2) and True:
                for d in(-.36,.36): m.box((.04,1.95,.66),(x,1.62,c+d),mixc(c2,'#fff',.12),GLOSS,r=.015); m.box((.03,.8,.44),(x+s*.012,2.08,c+d),'#20304e',WINDOW,r=.012)
                m.box((.05,.06,1.5),(x,2.64,c),'#2a2f42',r=0)
            else:
                m.box((.05,1.0,sp*.78),(x,1.98,c),'#e9eef6',GLOSS,r=.02); m.box((.05,.84,sp*.72),(x+s*.012,1.98,c),'#20304e',WINDOW,r=.02)
        for zz in(-1.5,-3,-L+3,-L+1.5):
            m.cyl(.34,.14,(s*.86,.36,zz),'#4a5168',METAL,14,rot=(0,0,90)); m.cyl(.14,.17,(s*.86,.36,zz),'#aab3c4',METAL,8,rot=(0,0,90))
        m.box((.1,.3,3.4),(s*1.0,.42,-2.25),'#39405a',r=.03);m.box((.1,.3,3.4),(s*1.0,.42,-L+2.25),'#39405a',r=.03)
    for e,ry in((0,0),(-L,180)): # cab face
        m.push((0,0,e),(0,ry,0))
        m.box((W-.08,2.35,.16),(0,1.75,-.02),c1,GLOSS,r=.07,seg=2); m.box((W-.3,.95,.08),(0,2.12,.05),'#17223a',WINDOW,r=.06,seg=2); m.box((.05,.95,.1),(0,2.12,.06),c1,GLOSS,r=.01)
        m.box((W-.06,.2,.14),(0,1.24,.03),c3,GLOSS,r=.03); m.box((1.1,.24,.1),(0,2.76,.05),'#151a2c',r=.04); m.box((.9,.13,.03),(0,2.76,.1),'#ffb52e',GLOW,r=0)
        for s in(-1,1):
            m.cyl(.17,.1,(s*.74,.95,.06),'#dfe6ee',METAL,16,rot=(90,0,0)); m.cyl(.125,.04,(s*.74,.95,.11),'#fff6cf' if ry==0 else '#ff3d3d',GLOW,14,rot=(90,0,0)); m.cyl(.07,.08,(s*.42,.95,.07),'#ff5b3d',GLOSS,10,rot=(90,0,0))
            m.tube([(s*.1,1.66,.1),(s*.5,2.0,.12)],.015,'#0c1120',n=4)
        m.box((1.9,.34,.3),(0,.45,.06),'#39405a',r=.08); m.box((.36,.2,.4),(0,.45,.16),'#7f8aa0',METAL,r=.05)
        for i in range(5): m.box((.12,.3,.02),(-.72+i*.36,.45,.22),'#ffc93d',r=0,rot=(0,0,-25))
        m.pop()
    return m
def ramp(c1='#ffb52e',c2='#39405a'):
    """drives you onto a roof: rises from z=0 to y=3.1 at z=-6"""
    m=Mesh(); a=math.atan2(3.1,6); ln=math.hypot(3.1,6)
    m.poly([(0,0),(6,0),(6,3.08)],2.1,grad('#4a5370','#6d789a',0,3),pos=(0,0,0),rot=(0,90,0)) ; m.push((0,1.55,-3),(math.degrees(a),0,0))
    m.box((2.24,.14,ln),(0,.0,0),c2,r=.04,sub=(1,1,6))
    for i in range(6): 
        zz=ln/2-.7-i*1.05
        for s in(-1,1): m.box((.2,.03,.95),(s*.33,.085,zz),c1,GLOSS,r=0,rot=(0,s*45,0))
    for s in(-1,1): m.box((.14,.24,ln),(s*1.05,.08,0),c1,GLOSS,r=.04)
    m.pop(); return m
def low():
    """jump over"""
    m=Mesh()
    for s in(-1,1): m.box((.13,1.02,.13),(s*.92,.5,0),'#e8edf5',r=.03); m.box((.24,.09,.8),(s*.92,.05,0),'#39405a',r=.03); m.cyl(.11,.1,(s*.92,1.1,0),'#ffb52e',GLOW,12,rot=(90,0,0))
    for y in(.82,.42):
        m.box((2.2,.3,.1),(0,y,.06),'#fff',GLOSS,r=.03)
        for i in range(5): m.poly([(-.12,-.145),(.1,-.145),(.24,.145),(.02,.145)],.02,'#ff3d4a',GLOSS,(-.88+i*.42,y,.115))
    return m
def high():
    """roll under: clear below 1.05"""
    m=Mesh()
    for s in(-1,1): m.box((.16,2.7,.16),(s*1.08,1.35,0),'#e8edf5',GLOSS,r=.03,sub=(1,4,1)); m.box((.34,.14,.5),(s*1.08,.07,0),'#39405a',r=.04)
    m.box((2.36,1.25,.18),(0,1.78,0),'#2d7ff0',GLOSS,r=.08,seg=2); m.box((2.18,1.07,.2),(0,1.78,0),'#fff',GLOSS,r=.05); m.box((2.08,.97,.215),(0,1.78,0),'#2d7ff0',GLOSS,r=.04)
    m.poly([(-.14,.34),(.14,.34),(.14,0),(.34,0),(0,-.36),(-.34,0),(-.14,0)],.03,'#fff',GLOSS,(0,1.78,.115))
    for i in range(6): m.box((.2,.06,.19),(-.95+i*.38,1.19,0),'#ffc93d' if i%2 else '#2a2f42',r=0)
    return m
def signal():
    m=Mesh(); m.box((2.2,.9,.7),(0,.45,0),'#b9c2d4',r=.08); 
    for i in range(5): m.poly([(-.12,-.2),(.1,-.2),(.28,.2),(.06,.2)],.02,'#ffc93d',GLOSS,(-.9+i*.42,.5,.355))
    m.box((.2,1.7,.2),(0,1.6,0),'#39405a',r=.04); m.box((.62,1.4,.3),(0,2.6,0),'#232842',GLOSS,r=.1,seg=2)
    for i,c in enumerate(['#ff3d4a','#ff3d4a']): m.cyl(.2,.1,(0,2.95-i*.62,.14),'#11152a',n=16,rot=(90,0,0)); m.cyl(.16,.06,(0,2.95-i*.62,.18),c,GLOW,14,rot=(90,0,0))
    return m
def building(seed,w,h,d,base,trim,style,win='#2b4368',shop=None):
    """front at z=0 facing +z; caller rotates to face the track"""
    r=np.random.default_rng(seed); m=Mesh(); fl=int((h-3.6)//2.6); h=3.6+fl*2.6+.4
    m.box((w,h,d),(0,h/2,-d/2),grad(mixc(base,'#5a3a78',.28),base,0,h*.7),r=0,sub=(3,max(3,fl+1),2),skip='y-z-')
    n=max(2,int(w//2.1)); sp=(w-.8)/n
    for f in range(fl):
        y=3.9+f*2.6
        if style!='glass': m.box((w+.16,.14,.2),(0,y-.22,.04),trim,r=0,skip='z-')
        for i in range(n):
            x=-w/2+.4+sp*(i+.5); ww=min(1.25,sp*.66)
            if style=='glass': m.box((sp-.12,2.2,.1),(x,y+1.05,.03),win,WINDOW,r=.02); continue
            m.box((ww+.24,1.76,.12),(x,y+1.02,.04),trim,r=.03,skip='z-'); m.box((ww,1.5,.1),(x,y+1.02,.07),win,WINDOW,r=0,skip='z-'); m.box((.07,1.5,.13),(x,y+1.02,.07),trim,r=0,skip='z-'); m.box((ww,.07,.13),(x,y+1.15,.07),trim,r=0,skip='z-'); m.box((ww+.36,.12,.3),(x,y+.12,.12),trim,r=0,skip='z-')
            k=r.random()
            if style=='brick' and k<.3: 
                m.box((ww+.1,.26,.3),(x,y+.32,.24),'#b5542e',r=.04); [m.rock(.17,(x-ww/2+.18+j*.3,y+.52,.26),['#3faa4e','#55c25a','#ff6fa0'][j%3],seed=j+f,amp=.2,n=0) for j in range(int(ww/.3))]
            elif style=='plaster' and k<.28:
                m.box((ww+.6,.1,.8),(x,y+.1,.45),trim,r=.03); [m.cyl(.025,.75,(x-ww/2-.2+j*(ww+.4)/5,y+.5,.8),'#39405a',n=5) for j in range(6)]; m.box((ww+.56,.06,.06),(x,y+.88,.8),'#39405a',r=0)
            elif k>.86: m.box((.7,.5,.4),(x,y-.05,.3),'#e3e8f0',r=.05); m.cyl(.17,.03,(x-.1,y-.05,.51),'#7f8aa0',n=12,rot=(90,0,0))
    # shopfront
    c=shop or trim; m.box((w+.1,.5,.4),(0,3.35,.12),c,GLOSS,r=.08); m.box((w-.5,2.3,.1),(0,1.45,.02),'#ffd9a0' if seed%2 else '#22344f',WINDOW if not seed%2 else MATTE,r=.02); m.box((w,.35,.24),(0,.18,.06),mixc(base,'#000',.45),r=.03)
    for i in range(3): m.box((.16,2.9,.2),(-w/2+.12+i*(w-.24)/2,1.6,.08),trim,r=.03)
    m.box((1.1,2.2,.12),(w*.25,1.2,.1),mixc(c,'#000',.35),GLOSS,r=.04); m.box((.8,1.5,.13),(w*.25,1.4,.12),win,WINDOW,r=.03)
    k=int((w-.6)/.5) # striped awning
    for i in range(k): 
        x=-w/2+.55+i*.5; cc=c if i%2 else '#fff'
        m.poly([(0,0),(1.1,-.55),(1.1,-.75),(0,-.12)],.5,cc,pos=(x,3.1,.25),rot=(0,-90,0))
    # roof
    m.box((w+.3,.4,d+.2),(0,h+.05,-d/2+.05),trim,r=.06); m.box((w-.5,.1,d-.5),(0,h+.26,-d/2),mixc(base,'#444',.5),r=0)
    k=seed%4
    if k==0: # water tower
        x=w*.18; [m.cyl(.07,1.4,(x+a*.6,h+.9,-d/2+b*.6),'#5b4030',n=6) for a in(-1,1) for b in(-1,1)]; m.cyl(.95,1.7,(x,h+2.4,-d/2),lambda p,n:hx('#a8683c')*(.85+.2*np.sin(p[:,0:1]*22)),n=16); m.lathe([(1.08,0),(0,.8)],(x,h+3.25,-d/2),'#7a4326',n=16)
    elif k==1: m.box((1.6,1.0,1.4),(-w*.2,h+.7,-d/2),'#cfd6e2',r=.08); m.cyl(.5,.1,(-w*.2,h+1.24,-d/2),'#59637a',n=16); m.box((1.0,1.5,1.0),(w*.25,h+.9,-d*.6),trim,r=.05)
    elif k==2: 
        for a in(-1,0,1): m.box((1.5,.08,1.0),(a*1.8,h+.75,-d/2),'#24407a',GLOSS,r=.02,rot=(-30,0,0))
    else: m.cyl(.05,3,(0,h+1.6,-d/2),'#e8edf5',n=6); m.ball(.13,(0,h+3.1,-d/2),'#ff3d4a',GLOW,8); [m.box((1.2-j*.3,.05,.05),(0,h+1.6+j*.4,-d/2),'#e8edf5',r=0) for j in range(3)]
    return m
def foliage(m,c,pts,col,seed=0):
    for i,(p,r) in enumerate(pts):
        import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); V=np.array([v.co for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free()
        V=V*(1+.10*noise3(V,5,seed+i)+.06*noise3(V,11,seed+i+9))[:,None]*r; hi,lo=hx(col[1]),hx(col[0])
        m.raw(V,F,lambda P,n:lo+(hi-lo)*np.clip(n[:,1:2]*.55+.5,0,1),MATTE,p,None,180)
def tree(seed=0,c=('#1f7a3d','#7ed348')):
    m=Mesh(); m.tube([(0,0,0),(.05,.9,0),(-.03,1.8,.04),(0,2.6,0)],[.2,.13,.12,.1],'#7a4a2b',n=8,smooth=6); m.tube([(0,1.5,0),(.5,2.2,.1)],[.08,.05],'#7a4a2b',n=6); foliage(m,c,[((0,3.3,0),1.15),((.75,2.8,.2),.75),((-.7,2.75,-.15),.8),((.1,2.7,.75),.65)],c,seed); return m
def lamp():
    m=Mesh(); m.lathe([(.22,0),(.22,.12),(.1,.3),(.07,.5),(.06,4.6)],color='#2f3a5c',mat=GLOSS,n=10); m.tube([(0,4.5,0),(0,5.0,0),(.35,5.25,0),(1.0,5.2,0)],.05,'#2f3a5c',GLOSS,n=6,smooth=8); m.box((.62,.14,.3),(1.2,5.16,0),'#2f3a5c',GLOSS,r=.05); m.box((.5,.05,.2),(1.2,5.07,0),'#fff0c2',GLOW,r=0)
    m.box((.05,1.2,.7),(0,3.4,.4),'#ff4f8b',r=.02); m.cyl(.02,.8,(0,4.0,.4),'#2f3a5c',n=5,rot=(90,0,0)); return m
def fence():
    m=Mesh(); m.box((.3,1.1,10),(0,.5,-5),grad('#8c97b5','#d5dcea',0,1),r=.05,sub=(1,1,8),skip='z+z-')
    for i in range(5): m.box((.42,1.35,.42),(0,.62,-1-i*2),'#aeb8cf',r=.06); m.box((.5,.12,.5),(0,1.32,-1-i*2),'#e8edf5',r=.04)
    for i in range(5): m.box((.34,.5,1.2),(0,.6,-2-i*2+.0),['#ff6f91','#ffc93d','#36c9c6','#8d6bff','#ff8a3d'][i],r=.04)
    return m
def ground(): m=Mesh(); m.box((14,.4,10),(-7,-.05,-5),grad('#b8a9c8','#d9cfe4',-.2,.2),r=0,sub=(2,1,1),skip='y-z+z-'); [m.box((14,.02,.05),(-7,.155,-i*2.5),'#a797bb',r=0) for i in range(4)]; m.box((.3,.5,10),(0,0,-5),'#f2edf7',r=.05,skip='y-z+z-'); return m
def bench(): m=Mesh(); [m.box((1.8,.07,.14),(0,.5,-.2+i*.17),'#c9743a',r=.02) for i in range(3)]; [m.box((1.8,.14,.06),(0,.72+i*.2,-.32),'#c9743a',r=.02) for i in range(2)]; [m.box((.08,.95,.5),(s*.75,.46,-.1),'#2f3a5c',r=.03) for s in(-1,1)]; return m
def hydrant(): m=Mesh(); m.lathe([(.2,0),(.2,.08),(.14,.1),(.14,.5),(.18,.52),(.18,.58),(.12,.68),(0,.74)],color='#ff3d4a',mat=GLOSS,n=12); m.cyl(.07,.44,(0,.38,0),'#ffc93d',GLOSS,10,rot=(0,0,90)); return m
def kiosk():
    m=Mesh(); m.box((2.4,1.1,1.6),(0,.55,0),'#36c9c6',GLOSS,r=.08); m.box((2.6,.1,1.9),(0,1.12,.05),'#fff',r=.03); [m.box((.1,1.4,.1),(sx*1.1,1.8,sz*.7),'#fff',r=.02) for sx in(-1,1) for sz in(-1,1)]
    for i in range(6): m.poly([(-1.1,0),(1.1,0),(.55,.55),(-.55,.55)],.46,'#ff6f91' if i%2 else '#fff',pos=(-1.15+i*.46,2.5,0),rot=(0,90,0))
    for i in range(5): m.lathe([(.05,0),(.1,.22)],(-.8+i*.4,1.17,.6),'#f2b66d',n=8); m.ball(.12,(-.8+i*.4,1.45,.6),['#ff9ccf','#fff3c9','#8d5a3b','#a8f0c0','#ffd23d'][i],n=10)
    m.lathe([(.12,0),(.34,.8)],(0,3.1,0),'#f2b66d',n=12); m.ball(.38,(0,4.0,0),'#ff9ccf',GLOSS,14); m.ball(.09,(0,4.4,0),'#ff3d4a',GLOSS,8); return m
def bus():
    m=Mesh(); c='#ffc21a'; m.box((2.0,1.0,5.2),(0,.95,0),c,GLOSS,r=.14,seg=2); m.box((1.96,1.1,4.6),(0,1.9,.25),c,GLOSS,r=.2,seg=2); m.box((2.04,.6,4.0),(0,1.95,.25),'#20304e',WINDOW,r=.05); m.box((1.6,.6,4.75),(0,1.95,.22),'#20304e',WINDOW,r=.05)
    for i in range(4): m.box((2.07,.64,.12),(0,1.95,-1.2+i),c,GLOSS,r=.02)
    m.box((2.05,.08,5.0),(0,1.1,0),'#2a2f42',r=0); [m.cyl(.4,.3,(sx*.88,.4,sz*1.7),'#22263a',n=16,rot=(0,0,90)) for sx in(-1,1) for sz in(-1,1)]; [m.cyl(.18,.33,(sx*.88,.4,sz*1.7),'#dfe6ee',METAL,10,rot=(0,0,90)) for sx in(-1,1) for sz in(-1,1)]
    [m.cyl(.14,.06,(sx*.7,.95,sz*2.6),'#fff6cf' if sz<0 else '#ff3d3d',GLOW,12,rot=(90,0,0)) for sx in(-1,1) for sz in(-1,1)]; return m
def bridge():
    m=Mesh(); 
    for s in(-1,1): m.box((1.4,7,2.6),(s*5.9,3.5,0),grad('#8a6fa8','#c4a7d6',0,6),r=.12,sub=(1,4,1)); m.box((1.7,.4,2.9),(s*5.9,6.7,0),'#f2edf7',r=.08)
    m.box((14.5,1.2,3.0),(0,7.5,0),'#ff8a5c',GLOSS,r=.12,sub=(8,1,1)); m.box((14.6,.25,3.2),(0,8.2,0),'#fff',r=.05); [m.box((.12,.9,.12),(-7+i,8.7,s*1.45),'#fff',r=.02) for i in range(15) for s in(-1,1)]; [m.box((14.6,.1,.16),(0,9.15,s*1.45),'#fff',r=.02) for s in(-1,1)]
    for i in range(7): m.box((.9,.5,.06),(-4.5+i*1.5,7.5,1.52),['#fff','#ffd23d'][i%2],GLOW if i%2 else MATTE,r=0)
    return m
def ball_tower(): # skyline block, cheap
    out=[]
    for i,(w,h,c) in enumerate([(9,34,'#8fa4d8'),(7,46,'#a9a0dc'),(11,26,'#e3a4b8'),(8,38,'#7fb8d8')]):
        m=Mesh(); m.box((w,h,w),(0,h/2,0),grad(mixc(c,'#d8b8d8',.6),c,0,h),r=0,skip='y-'); m.box((w*.6,h*.12,w*.6),(0,h*1.06,0),c,r=0,skip='y-'); 
        k=int(h//3); [m.box((w+.06,1.1,w+.06),(0,2+j*3,0),mixc(c,'#ffffff',.35),r=0,skip='y+y-') for j in range(k)]; out.append(m)
    return out
def build():
    it={'track':rail_tile(),'t1':train('#ff4f5e','#ffffff','#ffd23d'),'t2':train('#1fb5a8','#0f8a90','#ffffff'),'t3':train('#4a6cf0','#3450c8','#ffd23d'),'ramp':ramp(),'low':low(),'high':high(),'block':signal(),
     'b1':building(1,8.6,17,7,'#f2795c','#fff0dc','brick',shop='#2a9d8f'),'b2':building(2,7.4,21,7,'#4fb6c9','#f4fbff','plaster',shop='#ff5d73'),'b3':building(3,9.2,14,7,'#ffc857','#fff8e6','plaster',shop='#7b4fd0'),'b4':building(4,8,26,7,'#8d7be0','#e9e4ff','glass','#4a78c8',shop='#ff8a3d'),'b5':building(5,7.8,17,7,'#f08fb4','#fff','brick',shop='#3a78e0'),'b6':building(6,9,22,7,'#e8604c','#ffe6cf','brick',shop='#ffb52e'),
     'tree':tree(1),'tree2':tree(5,('#c2417a','#ffb0d0')),'lamp':lamp(),'fence':fence(),'ground':ground(),'bench':bench(),'hydrant':hydrant(),'kiosk':kiosk(),'bus':bus(),'bridge':bridge()}
    for i,m in enumerate(ball_tower()): it['sky%d'%i]=m
    for k,m in it.items():
        if k=='ground' or k[:3]=='sky': continue
        m.ao({'b':2.2,'t':1.2}.get(k[0],1.2) if k!='track' else .5,.8,24,ground=k!='track')
    save('../models/city.txt',it)
if __name__=='__main__': build()

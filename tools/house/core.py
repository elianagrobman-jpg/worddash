"""Monster parts, hats, the monster mansion, the floating island and the game props of Monster House."""
from base import *
import importlib
# ---- monster parts: fur colour is stored as weights (r main colour, g belly, b baked shade), so one body can take any colour
SH={'round':lambda P:sph(P,(0,1.25,0),(.98,.95,.9)),'tall':lambda P:cap(P,(0,.95,0),(0,1.95,0),.68,.62),'wide':lambda P:su(.3,sph(P,(0,1.15,0),(1.12,.8,.82)),sph(P,(0,.85,.05),(1.0,.55,.78))),'blob':lambda P:su(.35,sph(P,(0,.98,0),(1.0,.76,.86)),sph(P,(0,1.8,0),(.62,.62,.58)))}
MY={'round':1.1,'tall':1.5,'wide':.98,'blob':1.22}; EY={'round':1.62,'tall':2.07,'wide':1.62,'blob':1.98}; MW={'round':.45,'tall':.4,'wide':.56,'blob':.44}; SX={'round':.82,'tall':.58,'wide':.92,'blob':.72}
def flip(m): # models are drawn facing -z like the older monsters; turn them round
    for i in range(len(m.P)): m.P[i]=m.P[i]*[-1,1,-1]; m.N[i]=m.N[i]*[-1,1,-1]
    return m
def friend(k):
    S=SH[k]; my,ey,mw=MY[k],EY[k],MW[k]; mh=mw*.62; zf=lambda x,y:next((z for z in np.linspace(-1.2,0,400) if S(np.array([[x,y,z]]))[0]<0),0.); mz=zf(0,my); b=Mesh(); h=Mesh()
    def col(P,n): d=np.exp(-((P[:,0]/.55)**2+((P[:,1]-.6)/.36)**2)*1.2)*(n[:,2]<.1)*.9; t=np.clip(.55+.5*n[:,1]+.1*noise3(P,9,3),0,1); return np.stack([t*(1-d),d,np.ones(len(P))],1)
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); D=np.array([v.co for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free(); ct=np.array([0,1.15,.0]); a0=np.zeros(len(D));a1=np.full(len(D),2.4)
    for _ in range(26): mid=(a0+a1)/2; q=S(ct+D*mid[:,None])<0; a0=np.where(q,mid,a0);a1=np.where(q,a1,mid)
    V=ct+D*a0[:,None]; rq=lambda V:np.hypot(V[:,0]/mw,(V[:,1]-my)/mh); q=rq(V); near=(V[:,2]<0)&(np.abs(q-1)<.2); T=V.copy(); T[near,0]=V[near,0]/q[near]; T[near,1]=my+(V[near,1]-my)/q[near]
    for i in np.where(near)[0]: T[i,2]=zf(T[i,0],T[i,1])
    V=T; ce=V[F].mean(1); fi=(rq(ce)<.985)&(ce[:,2]<0); f2=F[~fi]; u,iv=np.unique(f2,return_inverse=True); v2=V[u]; e=.02; N=np.stack([S(v2+np.eye(3)[i]*e)-S(v2-np.eye(3)[i]*e) for i in range(3)],1); b.add(v2,N,iv.reshape(-1,3),col,FUR)
    P=[];Fc=[]
    for r0,d0 in zip([1.03,.97,.8,.5,0],[0,.05,.2,.3,.34]):
        for t in np.linspace(0,2*math.pi,41): x=mw*min(r0,1.)*math.cos(t);y=my+mh*min(r0,1.)*math.sin(t); P.append([x*max(1,r0),y,(zf(mw*math.cos(t),my+mh*math.sin(t)) if r0>.5 else mz+.06)+d0])
    for i in range(4):
        for j in range(40): a=i*41+j;Fc+=[[a,a+1,a+41],[a+1,a+42,a+41]]
    P=np.array(P);Fc=np.array(Fc); fn=np.cross(P[Fc[:,1]]-P[Fc[:,0]],P[Fc[:,2]]-P[Fc[:,0]]); Fc=np.where((fn[:,2]>0)[:,None],Fc[:,::-1],Fc); h.raw(P,Fc,lambda P,n:mixc('#8c2040','#1d0410',np.clip((P[:,2:3]-mz)/.3,0,1)),MATTE,ang=180)
    h.tube([(mw*math.cos(t),my+mh*math.sin(t),zf(mw*math.cos(t),my+mh*math.sin(t))+.01) for t in np.linspace(0,2*math.pi,41)],.05,'#ffffff',TINT,8,cap=False); h.ball((mw*.55,mh*.34,.2),(0,my-mh*.55,mz+.1),'#ff6f86',GLOSS,18)
    def tooth(m,x,up,s=1.): y=my+(1 if up else -1)*mh*.93*math.sqrt(max(0,1-(x/mw)**2)); m.lathe([(.0,-.17*s),(.045*s,-.07*s),(.07*s,.03),(.0,.06)],(x,y,mz+.03+.12*(x/mw)**2),'#fffbea',GLOSS,10,rot=(0,0,0) if up else (180,0,0))
    t1=Mesh();t2=Mesh();t3=Mesh(); [tooth(t1,x,True,1.05) for x in np.linspace(-mw*.72,mw*.72,6)]; [tooth(t1,x,False,.8) for x in np.linspace(-mw*.6,mw*.6,5)]
    for i in range(-2,2): x=(i+.5)*mw*.36; t2.box((mw*.33,.17,.08),(x,my+mh*.8-abs(i+.5)*.02,mz+.04+.1*(x/mw)**2),'#fffbea',GLOSS,r=.03,seg=2)
    t3.box((.2,.2,.08),(.0,my+mh*.76,mz+.03),'#fffbea',GLOSS,r=.035,seg=2)
    # scarf that follows the body
    sy=my-mh-.13; sc=Mesh(); ring=[]; 
    for a in np.linspace(0,2*math.pi,41):
        d=np.array([math.sin(a),0,-math.cos(a)]); o=np.array([0,sy,0]); rr=next(t for t in np.linspace(.2,1.6,500) if S((o+d*t)[None])[0]>0); ring.append(o+d*(rr+.09)+[0,.04*math.cos(a*2),0])
    st=lambda P,n:np.where(np.sin(np.arctan2(P[:,0:1],-P[:,2:3])*13)>0,hx('#ff4f6d'),hx('#fff3d6')); sc.tube(ring,.13,st,MATTE,10,cap=False,smooth=160); ez=ring[3]; sc.tube([ez+[0,-.02,-.04],ez+[.05,-.26,-.08],ez+[.07,-.5,-.02]],[.11,.14,.15],lambda P,n:np.where(np.sin(P[:,1:2]*34)>0,hx('#ff4f6d'),hx('#fff3d6')),MATTE,12,smooth=26); sc.ball((.16,.15,.13),ez+[0,0,-.06],'#ff4f6d',MATTE,14)
    eyes={}
    for n in(1,2,3):
        ex={1:[0],2:[-.3,.3],3:[-.44,0,.44]}[n]; er={1:.4,2:.29,3:.235}[n]; eyes[n]=[]
        for i,x in enumerate(ex): y=ey+(.16 if n==3 and i==1 else 0); y=min(y,EY[k]+.2); z=zf(x,y)+er*.42; eyes[n].append([round(float(v),4) for v in(-x,y,-z,er)])
    top=max(y for y in np.linspace(1,2.9,300) if S(np.array([[0.,y,0]]))[0]<0); side=lambda y:next((x for x in np.linspace(1.5,0,300) if S(np.array([[x,y,0]]))[0]<0),0.)
    return dict(body=flip(b),mouth=flip(h),sharp=flip(t1),square=flip(t2),one=flip(t3),scarf=flip(sc)),dict(arm=[SX[k],1.25 if k!='tall' else 1.55,0],leg=[.42,.55,0],top=float(top),mouth=[0,my,float(-mz),mw,mh],eyes=eyes,ear=[float(side(top-.42)),float(top-.42)])
def limbs():
    cl=lambda P,n:np.stack([np.clip(.5+.5*n[:,1],0,1),np.zeros(len(P)),np.ones(len(P))],1); arm=Mesh(); leg=Mesh()
    sdf(arm,lambda P:su(.07,path(P,[(0,0,0),(.32,-.32,0),(.42,-.72,-.08)],[.17,.15,.14]),sph(P,(.44,-.86,-.1),(.19,.2,.2)),*[cap(P,(.44+x,-.92,-.16),(.45+x*1.5,-1.08,-.26),.075,.06) for x in(-.12,0,.12)],cap(P,(.3,-.85,-.2),(.22,-.92,-.34),.065,.05)),(-.3,-1.3,-.55),(.85,.3,.3),cl,FUR,res=.033,tris=1000)
    for x in(-.12,0,.12): arm.lathe([(.045,0),(0,.13)],(.45+x*1.55,-1.1,-.28),'#fff0cf',GLOSS,8,rot=(200,0,0))
    sdf(leg,lambda P:su(.08,cap(P,(0,.1,0),(0,-.3,0),.24,.2),sph(P,(0,-.4,-.13),(.27,.16,.36)),*[sph(P,(x,-.45,-.42),.105) for x in(-.16,0,.16)]),(-.4,-.65,-.7),(.4,.45,.35),cl,FUR,res=.033,tris=800); [leg.lathe([(.045,0),(0,.1)],(x,-.47,-.5),'#fff0cf',GLOSS,8,rot=(-100,0,0)) for x in(-.16,0,.16)]
    ear=Mesh(); sdf(ear,lambda P:np.maximum(cap(P,(0,-.1,0),(0,.5,0),.27,.1),np.abs(P[:,2])-.11),(-.4,-.45,-.2),(.4,.75,.2),lambda P,n:np.stack([np.clip(.55+.45*n[:,1],0,1),np.zeros(len(P)),np.ones(len(P))],1),FUR,res=.035,tris=500); return flip(arm),flip(leg),ear
def eyeball(): m=Mesh(); m.ball((1,1,.8),(0,0,0),'#ffffff',GLOSS,30); return m
def iris(): m=Mesh(); m.ball((.56,.56,.09),(0,0,.71),'#ffffff',TINTG,26); m.ball((.56*.9,.56*.9,.09),(0,0,.725),lambda P,n:hx('#ffffff')*(.62+.4*np.abs(np.sin(np.arctan2(P[:,1:2],P[:,0:1])*9))),TINTG,38); m.ball((.34,.34,.07),(0,0,.79),K_,GLOSS,24); m.ball((.13,.15,.04),(-.17,.2,.85),'#ffffff',GLOW,12); m.ball((.06,.06,.03),(.16,-.17,.85),'#ffffff',GLOW,8); return m
def lid():
    m=Mesh(); V=[];F=[]; n=26;k=8
    for i in range(k+1):
        for j in range(n+1): a=math.pi*j/n; b=math.pi/2*i/k; V.append((math.cos(a)*1.07*math.cos(b),math.sin(b)*1.07*1.0,math.sin(a)*.90*math.cos(b)) if 0 else (math.cos(a)*1.07,math.sin(a)*1.07*math.cos(b),math.sin(a)*.9*math.sin(b)))
    for i in range(k):
        for j in range(n): a=i*(n+1)+j;F+=[[a,a+n+1,a+1],[a+1,a+n+1,a+n+2]]
    V=np.array(V);F=np.array(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); F=np.where(((fn*V[F].mean(1)).sum(1)<0)[:,None],F[:,::-1],F); m.raw(V,F,'#ffffff',TINT,ang=180); m.tube([(math.cos(a)*1.08,0,math.sin(a)*.92) for a in np.linspace(0,math.pi,24)],.05,'#d8d8d8',TINT,7); return m
def horns(): m=Mesh(); [m.tube([(x*.0,-.1,0),(x*.2,.2,.0),(x*.26,.56,.08)],[.17,.12,.012],lambda P,n:hx('#fff0cf')*(.8+.2*np.sin(P[:,1:2]*48)),GLOSS,14,smooth=12) for x in(1,)]; return m
def antenna(): m=Mesh(); m.tube([(0,-.1,0),(.06,.24,0),(.2,.5,.05)],.036,'#ffffff',TINT,9,smooth=9); m.ball(.13,(.22,.56,.05),'#ff6f9f',GLOSS,18); m.ball((.03,.04,.02),(.17,.62,.17),'#fff',GLOW,6); return m
def bow(): m=Mesh(); [m.lathe([(.26,-.46),(.2,-.4),(.05,0)],(0,0,0),'#ff3d8f',GLOSS,18,rot=(0,0,s*90),scale=(1,1,.55)) for s in(-1,1)]; m.ball((.13,.13,.12),(0,0,.02),'#ffd23d',GLOSS,14); [m.ball(.045,(s*.28,y,.13),'#ffffff',GLOSS,8) for s in(-1,1) for y in(-.07,.08)]; return m
def specs(): m=Mesh(); m.torus(1.16,.15,(0,0,0),'#ff3d6e',GLOSS,36,10,rot=(90,0,0)); return m
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pals.py')).read(); exec(src[src.index('def party'):src.index('def balloon')])
def tophat2(): m=Mesh(); m.cyl(.66,.08,(0,.03,0),'#4a3aa8',GLOSS,36,bev=.03); m.lathe([(.37,0),(.35,.35),(.42,.82),(.39,.86),(0,.86)],(0,.04,0),'#4a3aa8',GLOSS,32); m.cyl(.385,.17,(0,.16,0),'#ff4b55',GLOSS,32,bev=.02); q=[(math.cos(math.pi/2+i*math.pi/5)*(.14 if i%2==0 else .073),math.sin(math.pi/2+i*math.pi/5)*(.14 if i%2==0 else .073)) for i in range(10)]; m.poly(q,.06,'#ffd02e',GLOSS,(0,.17,.39),bev=.015,smooth=20); return m
# ---- places
def island(seed,R0=6.4):
    m=Mesh(); K=160; q=lambda P:np.arctan2(P[:,0],P[:,2]); rad=lambda a:R0*(1+.05*np.sin(a*3+seed)+.035*np.sin(a*5+seed*2.3)); a=np.linspace(math.pi,3*math.pi,K+1); r=rad(a)
    sc=.34+.30*np.abs(np.sin(a*11+seed))**.8+.12*np.sin(a*5+seed*3)+.05*np.sin(a*23)
    prof=[(0,0,0)]+[(t,0,0) for t in(.15,.3,.45,.6,.72,.82,.9)]+[(1,-.55+.55*math.sin(b),0) for b in ()]
    rows=[]
    for t in(0,.2,.4,.6,.75,.86,.93): rows.append(np.stack([np.sin(a)*(r-.5)*t/.93,.05*np.sin(a*4+seed)*np.sin(t*3.1)*.6-.02+0*a,np.cos(a)*(r-.5)*t/.93],1))
    for b in np.linspace(10,90,7): c=math.radians(b); rr=r-.5+.5*math.sin(c); rows.append(np.stack([np.sin(a)*rr,-.5+.5*math.cos(c)+0*a-.02,np.cos(a)*rr],1))
    for u in(.35,.7,.92,1.): rr=r+.05*math.sin(u*3.1); rows.append(np.stack([np.sin(a)*rr,-.52-sc*u,np.cos(a)*rr],1))
    for d,y in((.12,.07),(.3,-.02),(.55,-.3)): rows.append(np.stack([np.sin(a)*(r-d),-.52-sc-y*(-1 if y<0 else 1)*(1 if y>0 else -1),np.cos(a)*(r-d)],1))
    V=np.concatenate(rows); n=K+1; F=[]
    for i in range(len(rows)-1):
        for j in range(K): A=i*n+j; F+=[[A,A+n,A+1],[A+1,A+n,A+n+1]]
    F=np.array(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-9; F=F[ok]
    m.raw(V,F,lambda P,n:hx('#ffffff')*(.60+.40*np.clip((P[:,1:2]+1.0)/1.0,0,1))*(1+.045*noise3(P,.9,seed)[:,None]+.03*noise3(P,2.6,seed+2)[:,None]),TINT,ang=180)
    rk=lambda P:np.maximum(np.hypot(P[:,0],P[:,2])-rad(q(P))*.93*np.clip(1+(P[:,1]+.6)/5.6,0.02,1)**.75-.32*noise3(P*[1,.5,1],1.5,seed)-.12*noise3(P,4,seed+3),P[:,1]+.6)
    def rc(P,n): b=np.floor((P[:,1]+.25*noise3(P,1.2,seed+5))*1.35)%3; c=np.stack([hx('#b9866a'),hx('#9c6a58'),hx('#d0a07c')])[b.astype(int)]; return c*(.6+.4*np.clip((P[:,1:2]+6)/5,0,1))*(1+.10*noise3(P,3,seed)[:,None])
    sd(m,rk,rc,7000,MATTE,lo=(-R0*1.15,-6.6,-R0*1.15),hi=(R0*1.15,-.4,R0*1.15),res=R0/34); return m
def leafy(m,pts,seed,sub=4):
    import bmesh
    for i,(p,r) in enumerate(pts):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); V=np.array([v.co for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free()
        V=V*(1+.07*noise3(V,3,seed+i)+.055*noise3(V,7,seed+i+9)+.03*noise3(V,14,seed+i+4))[:,None]*r; m.raw(V,F,lambda P,n:hx('#8a8a8a')+(hx('#ffffff')-hx('#8a8a8a'))*np.clip(n[:,1:2]*.6+.5,0,1),TINT,p,None,180)
def mansion():
    """the monster house: a face of a house with horns, eyes that glow and a mouth for a door"""
    m=Mesh(); wall='#7a55d6'; w2='#5b3bb4'; roof='#2fc4b2'; r2='#1f9a90'; tr='#ffd98a'
    def tiles(m,rad,h,pos,c,c2,k=7,n=26):
        prof=[]; 
        for i in range(k): t=i/k; u=(i+1)/k; ra=rad*(1-t)**.85; prof+= [(ra,h*t),(rad*(1-u)**.85+.05*rad*(1-u)+.0,h*u-.02*h)]
        prof.append((0,h*1.0)); m.lathe(prof,pos,lambda P,n_:hx(c)+(hx(c2)-hx(c))*(((np.floor((P[:,1:2]-pos[1])/h*k+.02))%2)),GLOSS,n,ang=30)
    def tower(x,z,r,h,rh,tilt=0,c=wall,win=2):
        m.push((x,0,z),(0,0,tilt)); m.lathe([(r*1.1,0),(r*1.1,.25),(r,.3),(r*.94,h*.5),(r*1.02,h-.3),(r*1.2,h-.18),(r*1.2,h)],color=lambda P,n:hx(c)*(.86+.14*np.sign(np.sin(P[:,1:2]*9+np.floor(np.arctan2(P[:,0:1],P[:,2:3])*3)*1.6))),mat=GLOSS,n=28); m.torus(r*1.18,.07,(0,h-.02,0),tr,GLOSS,28,8); tiles(m,r*1.42,rh,(0,h,0),roof,r2); m.ball(.13,(0,h+rh+.05,0),'#ffd23d',GLOSS,14)
        for i in range(win): y=h*(.36+.36*i); m.push((0,y,r*.93),(0,0,0)); m.cyl(r*.36,.14,(0,0,0),tr,GLOSS,24,rot=(90,0,0),bev=.03); m.cyl(r*.28,.18,(0,0,0),'#ffe27a',GLOW,24,rot=(90,0,0)); m.box((.05,r*.58,.2),(0,0,0),tr,GLOSS,r=.01); m.box((r*.58,.05,.2),(0,0,0),tr,GLOSS,r=.01); m.pop()
        m.pop()
    m.box((3.5,2.9,2.8),(0,1.45,0),lambda P,n:hx(wall)*(.88+.12*np.sign(np.sin(P[:,1:2]*8.5)*1.)),GLOSS,r=.16,seg=3,sub=(1,16,1)); m.box((3.8,.3,3.1),(0,.12,0),'#8f86b5',GLOSS,r=.08,seg=2); m.box((3.8,.2,3.1),(0,2.9,0),tr,GLOSS,r=.08,seg=2)
    # curved roof with horns
    prof=[(-2.25,0),(2.25,0),(1.75,.42),(1.2,1.05),(.62,1.75),(0,2.05),(-.62,1.75),(-1.2,1.05),(-1.75,.42)]; m.poly(prof,3.2,lambda P,n:np.where(np.abs(n[:,2:3])>.7,hx(wall)*1.02,hx(roof)*(.86+.14*np.sign(np.sin(P[:,2:3]*9)*np.sin(P[:,1:2]*12)))),GLOSS,(0,2.95,0),bev=.09,smooth=50)
    for s in(-1,1):
        m.tube([(s*1.0,4.2,.35),(s*1.6,4.75,.35),(s*1.72,5.6,.25)],[.3,.22,.02],lambda P,n:hx('#fff0cf')*(.82+.18*np.sin(P[:,1:2]*26)),GLOSS,16,smooth=16)
        # window eyes
        m.push((s*.72,3.62,1.62)); m.ball((.52,.56,.16),(0,0,0),tr,GLOSS,26); m.ball((.43,.47,.18),(0,0,.03),'#fff8d8',GLOW,26); m.ball((.2,.24,.08),(-s*.07,-.05,.19),'#2a1850',GLOSS,18); m.ball((.06,.07,.03),(-s*.07-.06,.05,.26),'#fff',GLOW,8); m.tube([(-.5,.5+s*.0,.08),(0,.72,.12),(.5,.5,.08)],.07,w2,GLOSS,8,smooth=10); m.pop()
        for y in(1.75,): m.box((.62,.74,.12),(s*1.24,y,1.42),tr,GLOSS,r=.05,seg=2); m.box((.48,.6,.16),(s*1.24,y,1.42),'#ffe27a',GLOW,r=.02); m.box((.05,.62,.2),(s*1.24,y,1.42),tr,GLOSS,r=.01); m.box((.5,.05,.2),(s*1.24,y,1.42),tr,GLOSS,r=.01); m.box((.72,.16,.3),(s*1.24,y-.44,1.52),'#ff7a4a',GLOSS,r=.05); [m.ball(.1,(s*1.24+(i-1.5)*.17,y-.3,1.56),['#ff6fae','#ffd23d','#ffffff','#ff6fae'][i],GLOSS,10) for i in range(4)]
    # mouth door
    t=np.linspace(0,math.pi,20); arch=[(math.cos(a)*.82,.95+math.sin(a)*.8) for a in t]+[(-.82,0),(.82,0)]; m.poly(arch,.24,'#ff5f8f',GLOSS,(0,.12,1.42),bev=.06,smooth=60); m.poly([(x*.82,y*.86) for x,y in arch],.3,'#3a1040',GLOSS,(0,.12,1.42),bev=.02,smooth=60); [m.box((.58,1.36,.06),(s*.32,.72,1.58),'#c9713a',GLOSS,r=.03,seg=1) for s in(-1,1)]; [m.lathe([(0,-.24),(.06,-.08),(.085,.04),(0,.08)],(x,1.55-.5*x*x-.02,1.63),'#fffbea',GLOSS,10) for x in(-.48,-.24,0,.24,.48)]; [m.ball(.055,(s*.1,.8,1.63),'#ffc21a',METAL,10) for s in(-1,1)]
    [m.box((2.0-.3*i,.14,.42),(0,.1+.0*i-.03*i,1.95-.0*i+(.35*i-.3)),'#b8b0d8',GLOSS,r=.05) for i in range(2)]
    tower(-2.35,-.35,.82,4.3,2.5,4); tower(2.4,-.2,.72,3.4,2.0,-5,c='#e0629a'); tower(1.0,-1.1,.55,5.6,1.7,-3,c='#ff9a4a',win=1)
    m.lathe([(.26,0),(.24,.9),(.34,.95),(.34,1.1)],(-1.05,4.0,-.7),'#c9603a',GLOSS,14);
    m.box((1.5,.5,.12),(0,2.42,1.5),'#ffcb2e',GLOSS,r=.12,seg=2); text(m,'ABC',(0,2.24,1.57),.5,.08,'#5b3bb4',GLOSS,.02); return m
def lantern(): m=Mesh(); m.tube([(0,0,0),(0,1.4,0),(.1,2.1,0),(.55,2.35,0),(.85,2.1,0)],[.1,.07,.06,.05,.04],'#4a3f8a',GLOSS,10,smooth=20); m.cyl(.22,.12,(0,.06,0),'#4a3f8a',GLOSS,18,bev=.04); m.lathe([(.05,.3),(.22,.18),(.22,.12)],(.85,1.75,0),'#4a3f8a',GLOSS,14); m.ball((.2,.24,.2),(.85,1.72,0),'#ffe27a',GLOW,16); m.cyl(.14,.06,(.85,1.47,0),'#4a3f8a',GLOSS,14); return m
def tree(seed,tall=1.):
    m=Mesh(); m.tube([(0,0,0),(.08,.8*tall,0),(-.04,1.7*tall,.04)],[.24,.15,.12],'#9a6644',GLOSS,12,smooth=10); leafy(m,[((0,2.4*tall,0),1.05),((.72,1.95*tall,.2),.7),((-.68,1.95*tall,-.1),.74),((.1,1.85*tall,.66),.6),((0,2.0*tall,-.6),.6)],seed); return m
def pine(seed): m=Mesh(); m.cyl(.14,.8,(0,.4,0),'#8a5a3a',GLOSS,10); [m.lathe([(1.0-.26*i,0),(.86-.26*i,.06),(.0,1.15-.1*i)],(0,.55+i*.68,0),lambda P,n:hx('#ffffff')*(.6+.4*np.clip(n[:,1:2]+.5,0,1)),TINT,18) for i in range(3)]; return m
def bush(): m=Mesh(); leafy(m,[((0,.35,0),.55),((.5,.25,.1),.4),((-.48,.26,.05),.42)],7,3); return m
def flowers():
    m=Mesh(); q=np.random.default_rng(4)
    for i in range(7): a=i*2.4; r=.16*math.sqrt(i)*1.1; x,z=math.cos(a)*r,math.sin(a)*r; h=.28+.18*q.random(); m.tube([(x,0,z),(x*1.15,h,z*1.15)],.018,'#3fae58',MATTE,5); [m.ball((.07,.03,.07),(x*1.15+math.cos(b)*.075,h,z*1.15+math.sin(b)*.075),'#ffffff',TINTG,8) for b in np.linspace(0,2*math.pi,6)[:-1]]; m.ball(.05,(x*1.15,h+.015,z*1.15),'#ffe14d',GLOSS,8)
    return m
def shroom(): m=Mesh(); [(m.lathe([(.2*s,0),(.13*s,.4*s),(.12*s,.75*s)],(x,0,z),'#fff3dc',GLOSS,14),m.lathe([(.16*s,.66*s),(.5*s,.62*s),(.46*s,.84*s),(.26*s,1.06*s),(0,1.12*s)],(x,0,z),'#ffffff',TINTG,22),[m.ball((.07*s,.03*s,.07*s),(x+math.cos(a)*.33*s,.95*s,z+math.sin(a)*.33*s),'#fffbe8',GLOW,8,rot=(0,0,0)) for a in np.linspace(0,6.28,7)[:-1]]) for x,z,s in((0,0,1),(.55,.25,.6),(-.42,.35,.45))]; return m
def crystal(): m=Mesh(); [m.lathe([(0,0),(.2*s,.1),(.24*s,.9*s),(0,1.3*s)],(x,0,z),lambda P,n:hx('#ffffff')*(.6+.5*np.clip(n[:,1:2]+.4*n[:,0:1]+.4,0,1)),TINTG,6,rot=(rx,0,rz),flat=True) for x,z,s,rx,rz in((0,0,1.1,0,0),(.32,.1,.75,8,-20),(-.3,.1,.85,6,18),(.05,.32,.55,26,-4),(-.08,-.3,.6,-22,4))]; return m
def cloud(): m=Mesh(); sd(m,lambda P:su(.25,*[sph(P,c,r) for c,r in(((0,.5,0),(.9,.75,.7)),((.95,.35,.1),(.7,.5,.55)),((-.95,.38,0),(.72,.55,.55)),((1.6,.22,0),(.4,.3,.35)),((-1.6,.24,.05),(.42,.3,.35)),((.3,.4,.5),(.6,.5,.4)))]),lambda P,n:hx('#cfd4ff')+(hx('#ffffff')-hx('#cfd4ff'))*np.clip(n[:,1:2]*.7+.5,0,1),1500,MATTE,b=2.3); return m
def bridge():
    """rainbow bridge, 1 unit long along z, stretched at runtime"""
    m=Mesh(); cs=['#ff4b55','#ff9a2e','#ffd23d','#3ccf6e','#2f9bff','#8d5bff']; [m.box((.2,.12,1.0),((i-2.5)*.21,-.06,0),c,GLOSS,r=.03,skip='z+z-') for i,c in enumerate(cs)]; [m.box((.09,.2,1.0),(s*.68,.02,0),'#ffffff',GLOSS,r=.03,skip='z+z-') for s in(-1,1)]; return m
# ---- game props
def pedestal(): m=Mesh(); m.lathe([(1.0,0),(1.0,.1),(.86,.16),(.8,.34),(.9,.42),(.9,.52),(0,.52)],color='#fff6e6',mat=GLOSS,n=44); m.torus(.97,.055,(0,.1,0),'#ffffff',TINTG,44,8); m.cyl(.8,.03,(0,.53,0),'#ffffff',TINTG,40,bev=.01); [m.ball(.055,(math.cos(a)*.86,.26,math.sin(a)*.86),'#ffe27a',GLOW,8) for a in np.linspace(0,6.28,17)[:-1]]; return m
def disc(): m=Mesh(); m.lathe([(2.6,0),(2.6,.14),(2.45,.22),(0,.22)],color=lambda P,n:np.where(np.hypot(P[:,0:1],P[:,2:3])>2.5,hx('#ffd98a'),hx('#fff3dc')),mat=GLOSS,n=64); m.torus(2.55,.06,(0,.18,0),'#ffffff',TINTG,64,8); [m.torus(r,.03,(0,.225,0),'#ffffff',TINTG,60,6) for r in(1.0,1.9)]; return m
def star3(): m=Mesh(); q=[(math.cos(math.pi/2+i*math.pi/5)*(1. if i%2==0 else .54),math.sin(math.pi/2+i*math.pi/5)*(1. if i%2==0 else .54)) for i in range(10)]; m.poly(q,.42,'#ffc928',GLOSS,bev=.14,smooth=20); [m.ball((.07,.13,.04),(s*.2,.12,.21),K_,GLOSS,10) for s in(-1,1)]; smile(m,0,-.08,.225,.14,.08,.028); cheeks(m,.36,-.06,.2,.07,ry=8); return m
def coin(): m=Mesh(); m.lathe([(0,-.07),(.4,-.07),(.44,-.11),(.56,-.11),(.6,-.06),(.6,.06),(.56,.11),(.44,.11),(.4,.07),(0,.07)],color='#ffc21a',mat=METAL,n=32,rot=(90,0,0)); q=[(math.cos(math.pi/2+i*math.pi/5)*(.26 if i%2==0 else .13),math.sin(math.pi/2+i*math.pi/5)*(.26 if i%2==0 else .13)) for i in range(10)]; m.poly(q,.22,'#ffe27a',METAL,bev=.02,smooth=20); return m
def cardm():
    """memory card: picture side faces +z, purple back with a monster face"""
    m=Mesh(); m.box((1.7,2.1,.12),(0,0,.0),'#ffffff',GLOSS,r=.055,seg=2); m.box((1.5,1.9,.02),(0,0,.06),'#ffffff',TINTG,r=.0); m.box((1.52,1.92,.02),(0,0,-.06),'#7a4fe0',GLOSS,r=0); m.push((0,0,-.08),(0,180,0)); [m.ball(.05,(x*.3-.0,y*.36,.0),'#9a78f5',GLOSS,8) for x in(-2,-1,0,1,2) for y in(-2,2)]; m.ball((.5,.5,.09),(0,0,0),'#4fdc7a',GLOSS,26); [(m.ball((.13,.15,.04),(s*.19,.13,.08),'#fff',GLOSS,14),m.ball((.07,.08,.03),(s*.18,.12,.115),K_,GLOSS,10),m.lathe([(.08,0),(0,.24)],(s*.32,.4,0),'#fff0cf',GLOSS,10,rot=(0,0,-s*24))) for s in(-1,1)]; grin(m,0,-.06,.085,.2,.18); m.pop(); return m
def padlock(): m=Mesh(); m.torus(.36,.1,(0,.72,0),'#dfe6ee',METAL,24,10,rot=(90,0,0)); m.box((1.1,.9,.46),(0,.2,0),'#ffc21a',GLOSS,r=.14,seg=3); m.cyl(.12,.1,(0,.26,.22),K_,GLOSS,16,rot=(90,0,0)); m.box((.1,.28,.1),(0,.1,.22),K_,GLOSS,r=.02); return m
def stepstone(): m=Mesh(); m.lathe([(.62,0),(.66,.08),(.6,.18),(0,.2)],color='#ffffff',mat=TINTG,n=30); m.torus(.6,.05,(0,.14,0),'#ffffff',GLOSS,30,8); return m
def zed(): return text(Mesh(),'Z',(0,0,0),1.,.24,'#fff27a',GLOW,.05)
def moon(): m=Mesh(); sd(m,lambda P:sub(.05,sph(P,(0,1,0),(1.,1.,.4)),cap(P,(.62,1.2,-1),(.62,1.2,1),.8,.8)),shade('#ffe27a','#ffb84d'),1800); [line(m,[(x-.07,1.0,.36),(x,.94,.39),(x+.07,1.0,.36)],.024) for x in(-.62,-.36)]; smile(m,-.46,.78,.36,.1,.05,.022); return m
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'all'
    def put(name,it,meta=None):
        for k,m in it.items(): m._cat(); M0=m.M0; fur=(M0==FUR); C=m.C0.copy(); m.ao(1.6 if k in('mansion',) else .6 if k[:3]!='isl' else 2.,.55,22,ground=False); m.C0[fur]=np.stack([C[fur,0],C[fur,1],m.A[fur,0]],1)
        save(OUT+name+'.txt',it,meta or {})
    if w in('all','mon'):
        it={};meta={}
        for k in SH: p,me=friend(k); meta[k]=me; it.update({k+'_'+a:b for a,b in p.items()})
        a,l,e=limbs(); it.update(arm=a,leg=l,ear=e,eyeball=eyeball(),iris=iris(),lid=lid(),horn=horns(),antenna=antenna(),bow=bow(),specs=specs(),h_hat=tophat2(),h_crown=crown(),h_party=party(),h_propel=propel(),h_flower=flower(),h_uni=unihorn()); put('monster',it,meta)
    if w in('all','place'):
        put('core',dict(isl0=island(1),isl1=island(4),mansion=mansion(),lantern=lantern(),tree=tree(3),tree2=tree(8,1.25),pine=pine(1),bush=bush(),flowers=flowers(),shroom=shroom(),crystal=crystal(),cloud=cloud(),bridge=bridge(),pedestal=pedestal(),disc=disc(),star=star3(),coin=coin(),card=cardm(),lock=padlock(),step=stepstone(),zed=zed(),moon=moon()))

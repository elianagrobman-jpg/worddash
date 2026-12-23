from kit import *
from skimage.measure import marching_cubes
import sys
# --- signed distance helpers (P: Nx3)
def sph(P,c,r): 
    r=np.ones(3)*np.asarray(r,float); q=(P-np.array(c))/r; k=np.linalg.norm(q,axis=1); return (k-1)*r.min() if np.ptp(r)<1e-9 else k*(k-1)/np.maximum(np.linalg.norm(q/r,axis=1),1e-6)
def cap(P,a,b,r0,r1=None):
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; d=b-a; t=np.clip((P-a)@d/(d@d),0,1); return np.linalg.norm(P-a-t[:,None]*d,axis=1)-(r0+(r1-r0)*t)
def rbox(P,c,h,r,rot=None):
    q=P-np.array(c); q=q if rot is None else q@R(*rot); q=np.abs(q)-(np.array(h)-r); return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def tor(P,c,R0,r,rot=None,sq=1):
    q=P-np.array(c); q=q if rot is None else q@R(*rot); return np.hypot(np.hypot(q[:,0],q[:,2]*sq)-R0,q[:,1])-r
def su(k,*a):
    d=a[0]
    for b in a[1:]: h=np.clip(.5+.5*(b-d)/k,0,1); d=b*(1-h)+d*h-k*h*(1-h)
    return d
def sub(k,a,b): h=np.clip(.5-.5*(a+b)/k,0,1); return a*(1-h)-b*h+k*h*(1-h)
def path(P,pts,rs): return np.min([cap(P,pts[i],pts[i+1],rs[i],rs[i+1]) for i in range(len(pts)-1)],0)
def decimate(V,F,n):
    if len(F)<=n: return V,F
    me=bpy.data.meshes.new('m'); me.from_pydata(V.tolist(),[],F.tolist()); o=bpy.data.objects.new('m',me); bpy.context.collection.objects.link(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=n/len(F)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); V=np.array([v.co for v in e.vertices]);F=np.array([t.vertices for t in e.loop_triangles]); bpy.data.objects.remove(o); return V,F
def sdf(m,fn,lo,hi,col,mat=MATTE,res=.014,tris=2000,skin=None):
    lo,hi=np.array(lo,float),np.array(hi,float); n=np.ceil((hi-lo)/res).astype(int)+1; ax=[lo[i]+np.arange(n[i])*res for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3); D=fn(G).reshape(n)
    V,F,_,_=marching_cubes(D,0,spacing=(res,)*3); V=V+lo; V,F=decimate(V,F,tris); e=res*.6; N=np.stack([fn(V+np.eye(3)[i]*e)-fn(V-np.eye(3)[i]*e) for i in range(3)],1); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    fnm=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); s=(fnm*N[F].mean(1)).sum(1); F=np.where((s<0)[:,None],F[:,::-1],F)
    J,W=(None,None) if skin is None else skin(V); m.add(V,N,F,col,mat,J=J,W=W)
B=[('hips',-1,(0,.66,0)),('spine',0,(0,.80,0)),('chest',1,(0,.95,0)),('head',2,(0,1.14,0)),('armL',2,(-.19,1.06,0)),('foreL',4,(-.265,.86,0)),('handL',5,(-.32,.67,0)),('armR',2,(.19,1.06,0)),('foreR',7,(.265,.86,0)),('handR',8,(.32,.67,0)),('thighL',0,(-.1,.62,0)),('shinL',10,(-.112,.36,0)),('footL',11,(-.118,.1,0)),('thighR',0,(.1,.62,0)),('shinR',13,(.112,.36,0)),('footR',14,(.118,.1,0)),('eyeL',3,(-.115,1.42,-.23)),('eyeR',3,(.115,1.42,-.23)),('mouth',3,(0,1.3,-.25)),('tail',3,(0,1.5,.24)),('pack',2,(0,1.0,.15))]
BI={b[0]:i for i,b in enumerate(B)}; BP=np.array([b[2] for b in B],float)
SEG={'hips':((0,.62,0),(0,.76,0)),'spine':((0,.78,0),(0,.92,0)),'chest':((0,.94,0),(0,1.08,0)),'head':((0,1.2,0),(0,1.6,0))}
for s,x in(('L',-1),('R',1)):
    SEG['arm'+s]=((x*.19,1.06,0),(x*.265,.86,0));SEG['fore'+s]=((x*.265,.86,0),(x*.32,.67,0));SEG['hand'+s]=((x*.32,.67,0),(x*.34,.58,0));SEG['thigh'+s]=((x*.1,.62,0),(x*.112,.36,0));SEG['shin'+s]=((x*.112,.36,0),(x*.118,.12,0));SEG['foot'+s]=((x*.118,.06,.02),(x*.12,.05,-.12))
def sk(names,s=.022):
    names=names.split()
    def f(V):
        D=np.stack([cap(V,*SEG[n],0) if n in SEG else np.zeros(len(V)) for n in names],1); w=np.exp(-(D-D.min(1,keepdims=True))/s)
        for k,n in enumerate(names): # left/right parts never cross
            if n[-1]=='L' and n!='head' : w[:,k]*=V[:,0]<.02
            if n[-1]=='R': w[:,k]*=V[:,0]>-.02
        o=np.argsort(-w,1)[:,:4]; W=np.take_along_axis(w,o,1); J=np.array([BI[n] for n in names])[o]
        if W.shape[1]<4: p=4-W.shape[1]; W=np.pad(W,((0,0),(0,p)));J=np.pad(J,((0,0),(0,p)))
        return J,W/W.sum(1,keepdims=True)
    return f
def rig(m,bone,build):
    """add kit primitives bound rigidly to one bone"""
    t=Mesh(); build(t); t._cat(); c=t.C0; J=np.zeros((len(t.P0),4),int); J[:,0]=BI[bone]; m.add(t.P0,t.N0,t.F0,lambda p,n:c,t.M0,J=J,W=np.tile([1.,0,0,0],(len(t.P0),1)))
def face(m,iris='#6b4226',skin='#f0b58c',brow='#4a2a1a',mouth='smile',lash=False,ey=1.42,ex=.115):
    for s,b in((-1,'eyeL'),(1,'eyeR')):
        def e(t):
            z=-.232; t.push((s*ex,ey,z),(0,-s*17,0)); t.ball((.068,.086,.04),(0,0,0),'#ffffff',GLOSS,18); t.ball((.045,.058,.02),(-s*.008,-.004,-.031),iris,GLOSS,16); t.ball((.027,.036,.012),(-s*.008,-.004,-.044),'#120c14',GLOSS,14); t.ball((.013,.016,.006),(-.018,.024,-.053),'#ffffff',GLOW,8); t.ball((.006,.007,.004),(.014,-.022,-.053),'#ffffff',GLOW,6)
            if lash: t.tube([(s*-.06,.06,-.02),(0,.093,-.028),(s*.066,.055,-.012),(s*.088,.06,.0)],[.007,.011,.011,.004],'#1a1016',n=6,smooth=8)
            t.pop()
        rig(m,b,e)
    rig(m,'head',lambda t:[t.tube([(s*(ex-.055),ey+.125,-.238),(s*ex,ey+.145,-.232),(s*(ex+.06),ey+.12,-.2)],[.008,.014,.007],brow,n=6,smooth=7) for s in(-1,1)])
    def mo(t):
        if mouth=='smile': t.tube([(-.055,1.315,-.247),(0,1.292,-.262),(.055,1.315,-.247)],[.007,.011,.007],'#5a1f28',n=6,smooth=8)
        else:
            p=[(-.075,.02),(.075,.02),(.06,-.025),(.03,-.052),(0,-.058),(-.03,-.052),(-.06,-.025)]; t.push((0,1.312,-.246),(8,180,0)); t.poly(p,.03,'#5a1322',bev=.004); t.poly([(-.06,.018),(.06,.018),(.052,-.002),(-.052,-.002)],.034,'#fff',GLOSS); t.ball((.034,.018,.012),(0,-.04,.012),'#ff6f86',GLOSS,10); t.pop()
    rig(m,'mouth',mo)
def head_skin(m,c,ears=True,tris=1500):
    f=lambda P:su(.03,su(.06,sph(P,(0,1.43,0),(.268,.265,.255)),sph(P,(0,1.33,-.03),(.21,.165,.2))),*( [sph(P,(s*.268,1.4,.01),(.04,.066,.05)) for s in(-1,1)] if ears else []),sph(P,(0,1.375,-.262),(.03,.026,.03)))
    def col(P,n): 
        b=hx(c)*np.ones((len(P),1)); k=np.exp(-(((np.abs(P[:,0])-.165)/.05)**2+((P[:,1]-1.335)/.036)**2))*(P[:,2]<-.1); return b*(1-.42*k[:,None])+hx('#ff5a5a')*.42*k[:,None]
    sdf(m,f,(-.33,1.12,-.31),(.33,1.72,.28),col,res=.0125,tris=tris,skin=sk('head')); sdf(m,lambda P:cap(P,(0,1.02,0),(0,1.24,0),.07),(-.1,.92,-.1),(.1,1.33,.1),mixc(c,'#a04a30',.18),res=.02,tris=120,skin=sk('chest head',.05))
def hands(m,c,r=1.):
    for s,x in(('L',-1),('R',1)):
        f=lambda P:su(.02,sph(P,(x*.335,.605,-.005),(.044*r,.058*r,.055*r)),cap(P,(x*.318,.62,-.045),(x*.312,.585,-.075),.018*r),*[cap(P,(x*.338,.575,-.034+i*.028),(x*.33,.535,-.036+i*.028),.0175*r) for i in range(3)])
        sdf(m,f,(min(x*.25,x*.42),.47,-.13),(max(x*.25,x*.42),.7,.1),c,res=.009,tris=420,skin=sk('hand'+s))
def torso(m,c,c2=None,sleeve=None,stripe=None,fat=1.,hood=True,short=False):
    sl=sleeve or c; A=.80 if short else .68; c2=c2 or c; shade=lambda k:(lambda P,n:hx(k)*(.8+.2*np.clip((P[:,1:2]-.7)/.3,0,1)))
    bd=lambda P:su(.05,cap(P,(0,.75,0),(0,1.0,0),.168*fat,.15*fat),rbox(P,(0,1.02,0),(.17,.09,.11),.08))
    S='hips spine chest'
    sdf(m,bd,(-.3,.52,-.24),(.3,1.2,.24),shade(c),res=.0135,tris=1500,skin=sk(S))
    if stripe is not None: sdf(m,lambda P:np.maximum(bd(P)-.005,np.abs(P[:,1]-.925)-.036),(-.3,.86,-.24),(.3,1.0,.24),stripe,res=.0125,tris=500,skin=sk(S))
    sdf(m,lambda P:tor(P,(0,.70,0),.142*fat,.034),(-.26,.64,-.26),(.26,.76,.26),shade(c2),res=.0125,tris=420,skin=sk(S))
    if hood: sdf(m,lambda P:su(.02,sub(.03,sph(P,(0,1.12,.085),(.165,.12,.12)),sph(P,(0,1.2,.03),(.125,.13,.12))),tor(P,(0,1.125,0),.115,.035,(12,0,0))),(-.24,.95,-.2),(.24,1.3,.28),shade(c),res=.013,tris=700,skin=sk('chest'))
    for s,x in(('L',-1),('R',1)):
        e=(x*(.265+(.055 if not short else .012)),A,0); lo=(min(x*.08,x*.46),A-.1,-.14);hi=(max(x*.08,x*.46),1.2,.14)
        sdf(m,lambda P:path(P,[(x*.17,1.055,0),(x*.265,.86,0),e],[.084,.077,.074]),lo,hi,shade(sl),res=.0125,tris=700,skin=sk('chest arm%s fore%s'%(s,s)))
        sdf(m,lambda P:tor(P,(e[0],A+.004,0),.052,.026,(0,0,x*16)),lo,(hi[0],A+.1,.14),shade(c2),res=.0105,tris=260,skin=sk('fore'+s if not short else 'arm%s fore%s'%(s,s)))
def forearms(m,c):
    for s,x in(('L',-1),('R',1)): sdf(m,lambda P:cap(P,(x*.265,.86,0),(x*.325,.65,0),.047,.04),(min(x*.2,x*.4),.58,-.07),(max(x*.2,x*.4),.94,.07),c,res=.014,tris=260,skin=sk('arm%s fore%s hand%s'%(s,s,s)))
def legs(m,c,c2=None,end=.16,r=1.,skin=None):
    sh=lambda k:(lambda P,n:hx(k)*(.78+.22*np.clip((P[:,1:2]-.1)/.5,0,1)))
    f=lambda P:su(.04,sph(P,(0,.67,0),(.172,.11,.135)),*[path(P,[(x*.092,.62,0),(x*.112,.36,0),(x*.118,end,0)],[.098*r,.083*r,.08*r]) for x in(-1,1)])
    sdf(m,f,(-.27,.03,-.2),(.27,.83,.2),sh(c),res=.0145,tris=1500,skin=sk('hips thighL shinL thighR shinR'))
    for s,x in(('L',-1),('R',1)):
        sdf(m,lambda P:rbox(P,(x*.118,end,0),(.098*r,.034,.098*r),.032)if False else np.maximum(np.hypot(P[:,0]-x*.118,P[:,2])-.092*r,np.abs(P[:,1]-end)-.034),(min(0,x*.26),end-.06,-.13),(max(0,x*.26),end+.06,.13),sh(c2 or c),res=.0115,tris=260,skin=sk('shin'+s))
        if skin: sdf(m,lambda P:cap(P,(x*.112,.4,0),(x*.118,.1,0),.05,.042),(min(x*.05,x*.2),.02,-.09),(max(x*.05,x*.2),.48,.09),skin,res=.016,tris=200,skin=sk('thigh%s shin%s foot%s'%(s,s,s)))
def shoes(m,c,sole='#ffffff',c2='#ffffff',mat=GLOSS):
    for s,x in(('L',-1),('R',1)):
        f=lambda P:np.maximum(su(.04,sph(P,(x*.122,.085,-.085),(.072,.066,.095)),sph(P,(x*.12,.1,.02),(.064,.085,.07))),.03-P[:,1])
        sdf(m,f,(min(x*.02,x*.24),0,-.21),(max(x*.02,x*.24),.22,.12),lambda P,n:np.where((np.abs(P[:,2]+.04-.35*(P[:,1]-.08))<.02)[:,None],hx(c2),hx(c)),mat,res=.0105,tris=560,skin=sk('foot'+s))
        def so(t): t.poly([(math.cos(a)*(.078 if math.sin(a)<0 else .072)+0,math.sin(a)*(.118 if math.sin(a)>0 else .1)) for a in np.linspace(0,2*math.pi,22,endpoint=False)],.042,sole,MATTE,(x*.121,.025,-.045),(-90,0,0),bev=.01,smooth=60); [t.box((.075,.012,.012),(x*.121,.128-i*.012,-.075-i*.026),sole,r=0,rot=(-25,0,0)) for i in range(3)]
        rig(m,'foot'+s,so)
def pack(m,c,c2,c3='#ffd23d'):
    def b(t):
        t.box((.3,.34,.15),(0,.98,.215),c,r=.06,seg=3,sub=(2,2,1)); t.box((.31,.13,.16),(0,1.1,.215),c2,r=.055,seg=3); t.box((.22,.15,.07),(0,.9,.29),c2,r=.03,seg=2); t.box((.2,.014,.02),(0,.955,.32),c3,METAL,r=0); t.torus(.035,.01,(0,1.18,.2),c3,MATTE,12,6,rot=(90,0,0)); t.box((.05,.05,.03),(0,1.06,.3),c3,GLOSS,r=.012)
        for x in(-1,1): t.tube([(x*.1,1.13,.14),(x*.115,1.17,.02),(x*.12,1.1,-.135),(x*.125,.96,-.168),(x*.15,.84,-.12),(x*.17,.8,.0),(x*.13,.83,.13)],.02,c2,n=6,smooth=14)
    rig(m,'pack',b)
def headset(m,c,c2):
    def b(t):
        t.torus(.295,.02,(0,1.44,.0),c,GLOSS,22,8,rot=(90,0,0),arc=-180 if False else 180)
        for x in(-1,1): t.cyl(.075,.05,(x*.295,1.41,.0),c,GLOSS,16,rot=(0,0,90),bev=.012); t.cyl(.052,.07,(x*.3,1.41,0),c2,GLOW,14,rot=(0,0,90))
    rig(m,'head',b)
def hairfn(c,hi):
    return lambda P,n:hx(c)+(hx(hi)-hx(c))*(np.clip(n[:,1:2]*.6+.25,0,1)*(.75+.25*np.sin(np.arctan2(P[:,0:1],P[:,2:3])*16)))
cut=lambda P,y=1.5,s=.55:-(P[:,2]+.13+ (P[:,1]-y)*-s) # remove hair in front of the face
def girl(o):
    m=Mesh(); head_skin(m,o['skin']); face(m,o['iris'],o['skin'],o['hair'],'open',True); hands(m,o['skin']); torso(m,o['top'],o['trim'],o.get('sleeve'),o.get('stripe')); legs(m,o['pants'],o.get('cuff')); shoes(m,o['shoe'],c2=o['trim'])
    h=o['hair'];hi=o['hi']
    def base(P):
        d=su(.03,sph(P,(0,1.465,.03),(.295,.28,.27)),sph(P,(0,1.36,.12),(.25,.2,.18))); fr=sph(P,(.0,1.33,-.32),(.235,.235,.27)); d=sub(.03,d,fr)
        fringe=su(.02,path(P,[(.06,1.7,-.12),(-.08,1.63,-.245),(-.2,1.52,-.23)],[.05,.052,.02]),path(P,[(.06,1.7,-.12),(.13,1.63,-.235),(.225,1.5,-.19)],[.05,.05,.018])); return su(.03,d,fringe)
    sdf(m,base,(-.36,1.1,-.36),(.36,1.82,.36),hairfn(h,hi),res=.014,tris=2200,skin=sk('head'))
    st=o['style']
    if st=='pony':
        f=lambda P:su(.03,path(P,[(0,1.56,.25),(0,1.6,.4),(0,1.45,.52),(0,1.24,.54),(0,1.08,.47)],[.05,.095,.105,.08,.015]),path(P,[(0,1.55,.36),(.05,1.4,.47),(.07,1.2,.5)],[.05,.08,.02]))
        sdf(m,f,(-.22,.98,.16),(.22,1.76,.7),hairfn(h,hi),res=.015,tris=900,skin=lambda V:(np.tile([BI['tail'],0,0,0],(len(V),1)),np.tile([1.,0,0,0],(len(V),1)))); rig(m,'head',lambda t:t.torus(.06,.027,(0,1.57,.285),o['tie'],GLOSS,14,8,rot=(70,0,0)))
    if st=='puffs':
        for x in(-1,1):
            rr=np.random.default_rng(3+x); pts=rr.normal(size=(26,3)); pts/=np.linalg.norm(pts,axis=1,keepdims=True); c0=np.array([x*.25,1.72,.05])
            f=lambda P:su(.02,sph(P,c0,.115),*[sph(P,c0+q*.105,.042) for q in pts]); sdf(m,f,c0-.2,c0+.2,hairfn(h,hi),res=.014,tris=900,skin=sk('head')); rig(m,'head',lambda t:t.torus(.07,.024,(x*.185,1.645,.035),o['tie'],GLOSS,14,8,rot=(0,0,-x*42)))
    if o.get('phones'): headset(m,*o['phones'])
    pack(m,*o['pack']); return m
def boy(o):
    m=Mesh(); head_skin(m,o['skin']); face(m,o['iris'],o['skin'],o['hair'],'open'); hands(m,o['skin']); torso(m,o['top'],o['trim'],o.get('sleeve'),o.get('stripe'),short=True,hood=False); forearms(m,o['skin']); legs(m,o['pants'],o.get('cuff'),end=.33,r=1.12,skin=o['skin']); shoes(m,o['shoe'],c2=o['trim'])
    for s,x in(('L',-1),('R',1)): rig(m,'shin'+s,lambda t:t.cyl(.052,.1,(x*.118,.18,0),'#ffffff',n=12)); 
    r=np.random.default_rng(5); cs=[]
    for i in range(34):
        a=r.uniform(0,2*math.pi); y=r.uniform(1.4,1.5) if i<20 else r.uniform(1.42,1.5)
        z=math.sin(a)*.25+.02; x=math.cos(a)*.27
        if z<-.12: y=1.5
        cs.append((x*(1 if y<1.5 else .96),y,z))
    f=lambda P:su(.022,sub(.03,sph(P,(0,1.47,.03),(.285,.262,.262)),sph(P,(0,1.33,-.33),(.24,.24,.27))),*[sph(P,c,.052) for c in cs]); sdf(m,f,(-.36,1.15,-.34),(.36,1.8,.36),hairfn(o['hair'],o['hi']),res=.014,tris=2200,skin=sk('head'))
    # cap worn backwards
    g=lambda P:np.maximum(sph(P,(0,1.5,.01),(.338,.3,.325)),1.525+(P[:,2])*-.08-P[:,1])
    sdf(m,g,(-.38,1.45,-.38),(.38,1.86,.38),lambda P,n:np.where((np.abs(P[:,0])<.012)[:,None]|(np.abs(np.abs(np.arctan2(P[:,0],P[:,2]))-1.05)<.03)[:,None],mixc(o['cap'],'#000',.25),hx(o['cap'])),res=.014,tris=900,skin=sk('head'))
    rig(m,'head',lambda t:(t.poly([(math.cos(a)*.2,math.sin(a)*.2) for a in np.linspace(0,math.pi,14)],.022,o['cap2'],GLOSS,(0,1.515,.27),(82,0,0),bev=.008),t.ball(.024,(0,1.8,.01),o['cap2'],GLOSS,8),t.torus(.33,.017,(0,1.525,.0),o['cap2'],MATTE,26,6)))
    pack(m,*o['pack']); return m
def ninja():
    m=Mesh(); c='#2b3158';r='#ff3d5a'; f=lambda P:su(.05,sph(P,(0,1.44,0),(.29,.285,.275)),sph(P,(0,1.32,-.02),(.23,.18,.215)))
    head_skin(m,'#f3c19a',False,700)
    sdf(m,lambda P:np.maximum(f(P),-rbox(P,(0,1.425,-.3),(.225,.085,.16),.07)),(-.36,1.1,-.34),(.36,1.78,.32),lambda P,n:hx(c)*(.7+.5*np.clip(n[:,1:2],0,1)),res=.013,tris=1700,skin=sk('head')); face(m,'#2f8f5b','#f3c19a','#1b1b2a','smile')
    hands(m,c); torso(m,c,r,hood=False); legs(m,c,r); shoes(m,'#1d2140',r,r)
    rig(m,'head',lambda t:(t.torus(.287,.03,(0,1.545,.0),r,MATTE,26,8,rot=(-6,0,0)),t.box((.17,.075,.02),(0,1.55,-.3),'#dfe6ee',METAL,r=.01),t.ball(.045,(0,1.55,.31),r,MATTE,10)))
    def tl(V): return np.tile([BI['tail'],0,0,0],(len(V),1)),np.tile([1.,0,0,0],(len(V),1))
    for x,dy in((-1,0),(1,-.06)): sdf(m,lambda P:rbox(P@np.eye(3),(x*.07,1.4+dy,.42),(.045,.2,.014),.012,(42,0,x*14)),(-.25,1.05,.2),(.25,1.7,.75),r,res=.011,tris=260,skin=tl)
    rig(m,'chest',lambda t:(t.torus(.13,.05,(0,1.13,.0),r,MATTE,20,8),))
    def sw(t):
        t.push((0,1.0,.2),(0,0,38)); t.box((.055,.62,.035),(0,-.05,0),'#1a1c30',GLOSS,r=.012); t.box((.13,.03,.07),(0,.27,0),'#ffc93d',METAL,r=.01); t.box((.045,.22,.04),(0,.39,0),r,r=.012); t.ball(.03,(0,.51,0),'#ffc93d',METAL,8); t.pop()
    rig(m,'pack',sw); rig(m,'hips',lambda t:(t.torus(.155,.035,(0,.72,0),r,MATTE,20,8),)); return m
def robot():
    m=Mesh(); w='#eef3fb';b='#ff8a2e';d='#2f3a5c'
    def h(t):
        t.box((.54,.44,.44),(0,1.44,0),w,GLOSS,r=.13,seg=4,sub=(2,2,2)); t.box((.45,.29,.06),(0,1.43,-.205),'#141a30',GLOSS,r=.09,seg=3)
        for x in(-1,1): t.cyl(.075,.07,(x*.29,1.44,0),b,GLOSS,18,rot=(0,0,90),bev=.02); t.cyl(.04,.09,(x*.295,1.44,0),d,METAL,14,rot=(0,0,90))
        t.tube([(0,1.64,0),(0,1.76,.01),(.02,1.83,.02)],.014,d,METAL,6); t.ball(.045,(.02,1.86,.02),'#5df2ff',GLOW,12); t.box((.4,.05,.3),(0,1.655,.0),b,GLOSS,r=.025); t.cyl(.07,.1,(0,1.18,0),d,METAL,14)
        for i in range(3): t.box((.22,.022,.02),(0,1.38+i*.055,.215),d,r=.005)
    rig(m,'head',h)
    for s,bn in((-1,'eyeL'),(1,'eyeR')): rig(m,bn,lambda t:t.ball((.046,.062,.02),(s*.105,1.455,-.235),'#5df2ff',GLOW,16))
    rig(m,'mouth',lambda t:t.tube([(-.06,1.355,-.236),(0,1.335,-.24),(.06,1.355,-.236)],.009,'#5df2ff',GLOW,6,smooth=7))
    rig(m,'chest',lambda t:(t.box((.38,.3,.28),(0,1.0,0),w,GLOSS,r=.09,seg=3,sub=(2,1,1)),t.box((.2,.14,.03),(0,1.02,-.135),d,GLOSS,r=.03),[t.cyl(.018,.02,(-.055+i*.055,1.05,-.155),c,GLOW,10,rot=(90,0,0)) for i,c in enumerate(['#ff5b6e','#ffd23d','#5dff9b'])],t.box((.14,.025,.02),(0,.99,-.152),'#5df2ff',GLOW,r=.005)))
    rig(m,'spine',lambda t:[t.torus(.1,.03,(0,.8+i*.045,0),d,METAL,16,6) for i in range(3)]); rig(m,'hips',lambda t:t.box((.3,.15,.23),(0,.68,0),b,GLOSS,r=.06,seg=3))
    for s,x in(('L',-1),('R',1)):
        rig(m,'arm'+s,lambda t:(t.ball(.078,(x*.21,1.06,0),b,GLOSS,14),t.tube([(x*.21,1.06,0),(x*.262,.88,0)],.036,d,METAL,10))); rig(m,'fore'+s,lambda t:(t.ball(.05,(x*.265,.86,0),d,METAL,12),t.tube([(x*.27,.84,0),(x*.318,.69,0)],[.052,.068],w,GLOSS,14)))
        rig(m,'hand'+s,lambda t:(t.ball(.05,(x*.325,.65,0),d,METAL,12),[t.tube([(x*(.33+.01*k),.63,z),(x*(.335+.02*k),.575,z*1.35),(x*.335,.54,z*.9)],.02,b,GLOSS,8) for k,z in((1,-.035),(1,.035),(-3,0))]))
        rig(m,'thigh'+s,lambda t:(t.ball(.066,(x*.1,.62,0),d,METAL,12),t.tube([(x*.1,.6,0),(x*.112,.4,0)],.045,d,METAL,10))); rig(m,'shin'+s,lambda t:(t.ball(.06,(x*.112,.36,0),b,GLOSS,12),t.tube([(x*.112,.35,0),(x*.118,.12,0)],[.06,.082],w,GLOSS,14)))
        rig(m,'foot'+s,lambda t:(t.box((.16,.1,.27),(x*.12,.05,-.045),b,GLOSS,r=.04,seg=3),t.box((.165,.03,.28),(x*.12,.015,-.045),d,r=.01)))
    rig(m,'pack',lambda t:(t.box((.24,.24,.12),(0,1.0,.19),b,GLOSS,r=.05,seg=3),[t.cyl(.045,.2,(x*.075,.93,.21),d,METAL,12) for x in(-1,1)],[t.cyl(.035,.03,(x*.075,.82,.21),'#5df2ff',GLOW,12) for x in(-1,1)])); return m
def astro():
    m=Mesh(); w='#f4f6fb';a='#7b4fff';s2='#ff6fae'; head_skin(m,'#8a5636',True,900); face(m,'#2f6fd0','#8a5636','#2a1710','open',True)
    sdf(m,lambda P:su(.03,sub(.03,sph(P,(0,1.47,.03),(.283,.262,.262)),sph(P,(0,1.33,-.33),(.24,.24,.27))),*[sph(P,(math.cos(k)*.2,1.68-.02*(i%2),math.sin(k)*.17),.07) for i,k in enumerate(np.linspace(0,6.28,9))]),(-.33,1.2,-.33),(.33,1.8,.33),hairfn('#1d1220','#5b3a66'),res=.017,tris=900,skin=sk('head'))
    rig(m,'head',lambda t:(t.torus(.24,.05,(0,1.165,0),w,GLOSS,26,10),t.torus(.255,.022,(0,1.2,0),a,GLOSS,26,8),[t.cyl(.08,.05,(x*.335,1.45,.0),a,GLOSS,18,rot=(0,0,90),bev=.015) for x in(-1,1)],t.tube([(.34,1.48,0),(.36,1.68,.02)],.01,'#aab3c4',METAL,6),t.ball(.03,(.36,1.7,.02),s2,GLOW,10)))
    hands(m,a,1.12); torso(m,w,a,stripe=s2,fat=1.08,hood=False); legs(m,w,a,r=1.08); shoes(m,a,'#dfe6ee',s2)
    rig(m,'chest',lambda t:(t.box((.18,.11,.04),(0,.98,-.17),'#dfe6ee',GLOSS,r=.02),[t.cyl(.015,.02,(-.05+i*.05,.99,-.195),c,GLOW,8,rot=(90,0,0)) for i,c in enumerate(['#ff5b6e','#ffd23d','#5dff9b'])]))
    rig(m,'pack',lambda t:(t.box((.32,.38,.16),(0,.99,.22),w,GLOSS,r=.06,seg=3),t.box((.2,.05,.02),(0,1.06,.305),s2,GLOW,r=.01),[t.cyl(.06,.3,(x*.12,.94,.3),a,GLOSS,14,bev=.03) for x in(-1,1)])); return m
def fluffkid():
    m=Mesh(); c='#ff9ccf';d='#ff6fb6'; 
    col=lambda P,n:hx(d)+(hx('#ffd0ea')-hx(d))*np.clip(.45+.5*n[:,1:2]+.12*noise3(P,38,2)[:,None],0,1)
    r=np.random.default_rng(8); q=r.normal(size=(60,3));q/=np.linalg.norm(q,axis=1,keepdims=True); q=q[(q[:,2]>-.35)|(q[:,1]>.55)]
    f=lambda P:su(.03,su(.06,sph(P,(0,1.42,0),(.3,.285,.27)),sph(P,(0,1.33,-.02),(.25,.18,.22))),*[cap(P,np.array([0,1.42,0])+k*[.27,.255,.24],np.array([0,1.40,0])+k*[.335,.315,.305],.035,.006) for k in q])
    sdf(m,f,(-.42,1.06,-.36),(.42,1.8,.38),col,res=.0135,tris=3000,skin=sk('head')); face(m,'#2fb59a',c,'#b8307c','open')
    def horns(t): [t.tube([(x*.17,1.64,-.02),(x*.26,1.75,-.02),(x*.27,1.86,-.05)],[.055,.04,.008],lambda P,n:hx('#fff3da')*(.72+.28*np.sin(P[:,1:2]*110)*.5+.14),GLOSS,10,smooth=9) for x in(-1,1)]; [t.poly([(-.016,0),(.016,0),(0,-.045)],.018,'#fff',GLOSS,(x*.04,1.325,-.268)) for x in(-1,1)]
    rig(m,'head',horns); hands(m,d,1.2); torso(m,'#36c9c6','#ffd23d',sleeve='#36c9c6',stripe='#fff',fat=1.06); legs(m,d,d,end=.2,r=1.1); 
    for s,x in(('L',-1),('R',1)): sdf(m,lambda P:su(.03,sph(P,(x*.122,.075,-.05),(.09,.075,.12)),*[sph(P,(x*.122+k*.05,.05,-.155),.036) for k in(-1,0,1)]),(min(0,x*.26),-.02,-.24),(max(0,x*.26),.2,.12),col,res=.012,tris=480,skin=sk('foot'+s))
    pack(m,'#ffb52e','#ff6f4a','#fff'); return m
CH={'noa':lambda:girl(dict(skin='#f4bd94',iris='#7a4a25',hair='#5a2f1c',hi='#a8623a',top='#ff5d73',trim='#ffffff',sleeve='#ff5d73',stripe='#ffd23d',pants='#3f6fd0',cuff='#8fb4f5',shoe='#ffd23d',style='pony',tie='#36c9c6',pack=('#2bb7b0','#18918f','#ffd23d'),phones=('#ffffff','#ffb52e'))),
 'leo':lambda:boy(dict(skin='#e2a06f',iris='#3c7a4a',hair='#2a1b16',hi='#6b4332',top='#ffc93d',trim='#2f3a5c',sleeve='#2f8fff',stripe='#2f8fff',pants='#2f3a5c',cuff='#46558a',shoe='#ff4f5e',cap='#2f8fff',cap2='#ffffff',pack=('#ff6f4a','#d9472a','#ffd23d'))),
 'maya':lambda:girl(dict(skin='#9a5f3c',iris='#3a2416',hair='#1f1418',hi='#5e3f52',top='#8d5bff',trim='#ffd23d',sleeve='#ffffff',stripe=None,pants='#ffb52e',cuff='#fff',shoe='#36e0c0',style='puffs',tie='#ff6fae',pack=('#ff6fae','#d9468a','#fff'))),
 'kai':ninja,'bit':robot,'luna':astro,'fluff':fluffkid}
def monster(shape,c,c2,belly,eyes=2,horns=True,teeth='many',H=1.,pat=None,crown=False,ant=False,ghost=False):
    """returns fur body, hard parts, arm, leg. Body centre at y~1.3, faces -z"""
    b=Mesh();h=Mesh();arm=Mesh();leg=Mesh()
    S={'wide':lambda P:su(.3,sph(P,(0,1.15,0),(1.12,.8,.82)),sph(P,(0,.85,.05),(1.0,.55,.78))),'blob':lambda P:su(.3,sph(P,(0,1.3,0),(.82,.95,.74)),sph(P,(0,.75,0),(.92,.5,.8))),'tall':lambda P:cap(P,(0,.95,0),(0,1.95,0),.68,.62),'pear':lambda P:su(.35,sph(P,(0,.98,0),(1.0,.76,.86)),sph(P,(0,1.8,0),(.62,.62,.58))),'fuzz':lambda P:sph(P,(0,1.25,0),(.98,.95,.9)),'ghost':lambda P:np.maximum(cap(P,(0,.7,0),(0,1.7,0),.8,.72),.42+.12*np.sin(np.arctan2(P[:,0],P[:,2])*7)-P[:,1])}[shape]
    def mouthy(P): return S(P)
    lo,hi=(-1.4,.1,-1.2),(1.4,2.75,1.2); my={'wide':.98,'blob':1.12,'tall':1.5,'pear':1.22,'fuzz':1.1,'ghost':1.35}[shape]; ey={'wide':1.66,'blob':1.7,'tall':2.05,'pear':1.98,'fuzz':1.6,'ghost':1.85}[shape]
    zf=lambda x,y:next(z for z in np.linspace(-1.2,0,240) if S(np.array([[x,y,z]]))[0]<0)
    mw={'wide':.62,'blob':.44,'tall':.4,'pear':.46,'fuzz':.45,'ghost':.3}[shape]; mh=mw*.62; mz=zf(0,my)
    hole=lambda P:sph(P,(0,my,mz-.05),(mw,mh,.34))
    def col(P,n):
        k=hx(c2)+(hx(c)-hx(c2))*np.clip(.55+.5*n[:,1:2]+.1*noise3(P,9,3)[:,None],0,1); d=np.exp(-((P[:,0]/.55)**2+((P[:,1]-.62)/.36)**2)*1.2)*(n[:,2]<.1); k=k*(1-d[:,None]*.85)+hx(belly)*d[:,None]*.85
        if pat=='stripes': s=np.clip((np.sin(P[:,1]*11)-.3)*4,0,1)[:,None]*np.clip(1-d*2,0,1)[:,None]; k=k*(1-.55*s)
        if pat=='spots':
            r=np.random.default_rng(4); q=r.normal(size=(26,3)); q=q/np.linalg.norm(q,axis=1,keepdims=True)*[1,.95,.9]+[0,1.2,0]; w0=np.min([np.linalg.norm(P-x,axis=1) for x in q],0); w=np.clip((.2-w0)/.06,0,1)[:,None]; k=k*(1-w)+mixc(c,'#fff',.45)*w
        return k
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); D=np.array([v.co for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free()
    ct=np.array([0,1.15 if shape!='ghost' else 1.3,.0])
    def proj(D):
        a0=np.zeros(len(D));a1=np.full(len(D),2.4)
        for _ in range(26): mid=(a0+a1)/2; q=S(ct+D*mid[:,None])<0; a0=np.where(q,mid,a0);a1=np.where(q,a1,mid)
        return ct+D*a0[:,None]
    V=proj(D); rq=lambda V:np.hypot(V[:,0]/mw,(V[:,1]-my)/mh); q=rq(V); near=(V[:,2]<0)&(np.abs(q-1)<.2); T=V.copy(); T[near,0]=V[near,0]/q[near]; T[near,1]=my+(V[near,1]-my)/q[near]
    for i in np.where(near)[0]: T[i,2]=zf(T[i,0],T[i,1])
    V=T; ce=V[F].mean(1); fi=(rq(ce)<.985)&(ce[:,2]<0); f2=F[~fi]; u,iv=np.unique(f2,return_inverse=True); v2=V[u]; e=.02; N=np.stack([S(v2+np.eye(3)[i]*e)-S(v2-np.eye(3)[i]*e) for i in range(3)],1); b.add(v2,N,iv.reshape(-1,3),col,FUR)
    P=[];Fc=[];rs=[1.03,.97,.8,.5,0]; dp=[-.0,.05,.2,.3,.34]
    for r0,d0 in zip(rs,dp):
        for t in np.linspace(0,2*math.pi,33): x=mw*min(r0,1.0)*math.cos(t);y=my+mh*min(r0,1.0)*math.sin(t); P.append([x*max(1,r0),y,(zf(mw*math.cos(t),my+mh*math.sin(t)) if r0>.5 else mz+.06)+d0])
    for i in range(4):
        for j in range(32): a_=i*33+j;Fc+=[[a_,a_+1,a_+33],[a_+1,a_+34,a_+33]]
    P=np.array(P);Fc=np.array(Fc); n0=np.cross(P[Fc[40][1]]-P[Fc[40][0]],P[Fc[40][2]]-P[Fc[40][0]]); Fc=Fc if n0[2]<0 or True else Fc
    fn=np.cross(P[Fc[:,1]]-P[Fc[:,0]],P[Fc[:,2]]-P[Fc[:,0]]); Fc=np.where((fn[:,2]>0)[:,None],Fc[:,::-1],Fc); h.raw(P,Fc,lambda P,n:mixc('#8c2040','#1d0410',np.clip((P[:,2:3]-mz)/.3,0,1)),MATTE,ang=180)
    th=np.linspace(0,2*math.pi,33); lp=[(mw*1.0*math.cos(t),my+mh*1.0*math.sin(t)) for t in th]; h.tube([(x,y,zf(x,y)+.01) for x,y in lp],.05,mixc(c2,'#200',.35),MATTE,7,cap=False)
    h.ball((mw*.55,mh*.34,.2),(0,my-mh*.55,mz+.1),'#ff6f86',GLOSS,14)
    def tooth(x,up,s=1.): 
        y=my+(1 if up else -1)*mh*.93*math.sqrt(max(0,1-(x/mw)**2)); h.lathe([(.0,-.17*s),(.045*s,-.07*s),(.07*s,.03),(.0,.06)],(x,y,mz+.03+.12*(x/mw)**2),'#fffbea',GLOSS,8,rot=(0,0,0) if up else (180,0,0))
    if teeth=='many': [tooth(x,True) for x in np.linspace(-mw*.72,mw*.72,6)]; [tooth(x,False,.8) for x in np.linspace(-mw*.6,mw*.6,5)]
    elif teeth=='fangs': tooth(-mw*.55,True,1.4); tooth(mw*.55,True,1.4)
    elif teeth=='one': h.box((.17,.17,.07),(.06,my+mh*.72,mz+.03),'#fffbea',GLOSS,r=.03)
    ex={1:[0],2:[-.29,.29],3:[-.42,0,.42],4:[-.5,-.17,.17,.5]}[eyes]; er={1:.36,2:.26,3:.21,4:.18}[eyes]; eyesp=[]
    for i,x in enumerate(ex):
        y=ey+(.14 if eyes==3 and i==1 else 0)+(.1 if eyes==4 and i in(1,2) else 0); z=zf(x,min(y,hi[1]))+er*.35; eyesp.append([x,y,z]); ir=['#2fb59a','#2d7ff0','#e8922e','#8e44d6'][i%4]
        h.ball((er,er,er*.8),(x,y,z),'#fff',GLOSS,20); h.push((x,y,z),(0,x*-14,0)); h.ball((er*.56,er*.56,.05),(0,-.0,-er*.7),ir,GLOSS,18); h.ball((er*.33,er*.33,.04),(0,0,-er*.82),'#120c14',GLOSS,14); h.ball((er*.12,er*.14,.02),(-er*.17,er*.2,-er*.94),'#fff',GLOW,8); h.pop()
        if not ghost: h.tube([(x-er*.9,y+er*(1.0 if x>0 else 1.25),z-er*.5),(x,y+er*1.2,z-er*.72),(x+er*.9,y+er*(1.25 if x>0 else 1.0),z-er*.5)],[.03,.055,.03],mixc(c2,'#000',.55),n=6,smooth=7)
    top=max(y for y in np.linspace(1,2.7,200) if S(np.array([[0.,y,0]]))[0]<0)
    if horns: [h.tube([(x*.42,top-.24,0),(x*.68,top+.08,-.02),(x*.7,top+.42,-.1)],[.17,.12,.015],lambda P,n:hx('#fff0cf')*(.8+.2*np.sin(P[:,1:2]*48)),GLOSS,12,smooth=10) for x in(-1,1)]
    if ant: [(h.tube([(x*.2,top-.1,0),(x*.3,top+.3,0),(x*.5,top+.5,-.05)],.035,c2,MATTE,8,smooth=9),h.ball(.13,(x*.52,top+.55,-.05),'#ff6f9f',GLOSS,14)) for x in(-1,1)]
    if crown:
        h.cyl(.36,.2,(0,top+.03,0),'#ffc21a',METAL,24); [(h.lathe([(.09,0),(0,.3)],(math.cos(a)*.32,top+.1,math.sin(a)*.32),'#ffc21a',METAL,8),h.ball(.05,(math.cos(a)*.32,top+.42,math.sin(a)*.32),'#ff3d6e',GLOW,8)) for a in np.linspace(0,2*math.pi,8,endpoint=False)]
    cl=lambda P,n:hx(c2)+(hx(c)-hx(c2))*np.clip(.5+.5*n[:,1:2],0,1)
    if ghost: sdf(arm,lambda P:cap(P,(0,0,0),(.5,-.1,-.1),.17,.13),(-.3,-.5,-.4),(.8,.3,.3),cl,FUR,res=.04,tris=300)
    else:
        sdf(arm,lambda P:su(.07,path(P,[(0,0,0),(.32,-.32,0),(.42,-.72,-.08)],[.17,.15,.14]),sph(P,(.44,-.86,-.1),(.19,.2,.2)),*[cap(P,(.44+x,-.92,-.16),(.45+x*1.5,-1.08,-.26),.075,.06) for x in(-.12,0,.12)],cap(P,(.3,-.85,-.2),(.22,-.92,-.34),.065,.05)),(-.3,-1.3,-.55),(.85,.3,.3),cl,FUR,res=.035,tris=900)
        for x in(-.12,0,.12): arm.lathe([(.045,0),(0,.13)],(.45+x*1.55,-1.1,-.28),'#fff0cf',GLOSS,7,rot=(200,0,0))
        sdf(leg,lambda P:su(.08,cap(P,(0,.1,0),(0,-.3,0),.24,.2),sph(P,(0,-.4,-.13),(.27,.16,.36)),*[sph(P,(x,-.45,-.42),.105) for x in(-.16,0,.16)]),(-.4,-.65,-.7),(.4,.45,.35),cl,FUR,res=.035,tris=700)
        for x in(-.16,0,.16): leg.lathe([(.045,0),(0,.1)],(x,-.47,-.5),'#fff0cf',GLOSS,7,rot=(-100,0,0))
    sx={'wide':.92,'blob':.7,'tall':.58,'pear':.72,'fuzz':.82,'ghost':.62}[shape]
    meta=dict(arm=[sx,1.25 if shape!='tall' else 1.55,0],leg=[.42,.55,0],top=float(top),mouth=[0,my,float(mz)],furless=ghost)
    return b,h,arm,leg,meta
MO={'chompa':dict(shape='wide',c='#ff7a4a',c2='#d03a1e',belly='#ffc79a',eyes=2),'gloop':dict(shape='blob',c='#6fe04a',c2='#279a35',belly='#c9ffa0',eyes=3,horns=False,ant=True,teeth='one',pat='spots'),'fluffy':dict(shape='fuzz',c='#ffb0dc',c2='#e0559f',belly='#ffe3f3',eyes=2,teeth='fangs'),'creaky':dict(shape='tall',c='#a57df0',c2='#6238b8',belly='#d9c6ff',eyes=3,pat='stripes'),'king':dict(shape='pear',c='#9fd63a',c2='#4f8a1e',belly='#e6ffae',eyes=1,horns=False,crown=True)}
def build(which):
    if which in('all','chars'):
        it={}
        for k,f in CH.items():
            m=f(); m.ao(.22,.62,26,ground=False); it[k]=(m,{'bones':1})
        save('../models/heroes.txt',it,{'bones':[[n,p,list(q)] for n,p,q in B]})
    if which in('all','mon'):
        it={};meta={}
        for k,o in MO.items():
            b,h,a,l,me=monster(**o); b._cat(); M0=b.M0; b.ao(.7,.55,24,ground=False); b.M0=M0; h.ao(.3,.4,16,ground=False); a.ao(.4,.4,16,ground=False); it[k+'_body']=b;it[k+'_hard']=h;it[k+'_arm']=a
            if l.P: l.ao(.4,.4,16,ground=False); it[k+'_leg']=l
            meta[k]=me
        save('../models/monsters.txt',it,meta)
build(sys.argv[1] if len(sys.argv)>1 else 'all')

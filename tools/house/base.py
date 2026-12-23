"""Shared helpers for the models of Monster House (house/). y up, models face +z, feet at y=0, about 2 units tall."""
import sys,os; A=sys.argv; sys.argv=['x','none']; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from chars import *
sys.argv=A; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../house/models/')
FONT=os.environ.get('HOUSE_FONT','/tmp/claude-0/s/308606021379/scratchpad/fred.ttf')
W_='#fffaf0';K_='#1b1424';PK='#ff8fab'
def sd(m,f,c,tris=1400,mat=GLOSS,b=1.7,res=None,lo=None,hi=None):
    """solid from a distance function; finds its own bounds"""
    if lo is None:
        g=np.linspace(-b,b,34); G=np.stack(np.meshgrid(g,g+b*.72,g,indexing='ij'),-1).reshape(-1,3); q=G[f(G)<b*.075]; lo,hi=q.min(0)-b*.05,q.max(0)+b*.05
    lo,hi=np.array(lo,float),np.array(hi,float); sdf(m,f,lo,hi,c,mat,res=res or float((hi-lo).max())/62,tris=tris)
def shade(c,c2=None,k=.22):
    a=hx(c); d=mixc(c,'#2a1040',k) if c2 is None else hx(c2)
    return lambda P,n:d+(a-d)*np.clip(.62+.5*n[:,1:2],0,1)
def two(c,c2,fn,soft=.04,k=.2):
    """colour c, with c2 where fn(P)<0"""
    s1,s2=shade(c,k=k),shade(c2,k=k)
    def f(P,n): w=np.clip(.5-fn(P)/soft,0,1)[:,None]; return s1(P,n)*(1-w)+s2(P,n)*w
    return f
def eye(m,x,y,z,r=.13,iris='#4a2c17',rx=0,ry=0,white=False,look=(0,0)):
    m.push((x,y,z),(rx,ry,0))
    if white: m.ball((r*1.25,r*1.35,r*.6),(0,0,0),'#ffffff',GLOSS,18)
    d=r*.55 if white else 0; lx,ly=look
    m.ball((r,r*1.12,r*.45),(lx,ly,d),iris,GLOSS,16); m.ball((r*.66,r*.78,r*.36),(lx,ly,d+r*.16),K_,GLOSS,14); m.ball((r*.3,r*.33,r*.14),(lx-r*.28,ly+r*.42,d+r*.42),'#ffffff',GLOW,8); m.ball((r*.14,r*.14,r*.1),(lx+r*.3,ly-r*.32,d+r*.42),'#ffffff',GLOW,6); m.pop()
def eyes(m,x,y,z,r=.13,iris='#4a2c17',ry=16,**k): [eye(m,s*x,y,z,r,iris,ry=s*ry,**k) for s in(-1,1)]
def line(m,pts,r,c=K_,mat=GLOSS,n=7,smooth=10): m.tube(pts,r,c,mat,n,smooth=smooth)
def smile(m,x,y,z,w=.12,d=.07,r=.022,c=K_): line(m,[(x-w,y,z-.03),(x-w*.5,y-d*.8,z),(x,y-d,z+.012),(x+w*.5,y-d*.8,z),(x+w,y,z-.03)],[r*.7,r,r,r,r*.7],c)
def grin(m,x,y,z,w=.17,h=.15,rx=0,teeth=True):
    p=[(math.cos(a)*w,math.sin(a)*h) for a in np.linspace(math.pi,2*math.pi,14)]; m.push((x,y,z),(rx,0,0)); m.poly(p,.05,'#6b1026',GLOSS,bev=.012,smooth=60); m.ball((w*.5,h*.34,.02),(0,-h*.66,.02),'#ff6f8e',GLOSS,12)
    if teeth: m.poly([(-w*.82,-.012),(w*.82,-.012),(w*.7,-h*.28),(-w*.7,-h*.28)],.07,'#ffffff',GLOSS,bev=.01)
    m.pop()
def cheeks(m,x,y,z,r=.075,c='#ff7f9c',ry=28): [m.ball((r,r*.7,r*.2),(s*x,y,z),c,GLOSS,12,rot=(0,s*ry,0)) for s in(-1,1)]
def band(m,f,c,g,w,off=.008,tris=400,mat=GLOSS):
    """a crisp stripe on the skin of f, where |g(P)|<w"""
    sd(m,lambda P:np.maximum(f(P)-off,np.abs(g(P))-w),c,tris,mat)
def onskin(f,o,d,t0=0.,t1=2.):
    o,d=np.array(o,float),np.array(d,float); d/=np.linalg.norm(d); t=np.linspace(t0,t1,400); k=f(o+d*t[:,None]); i=np.where(k>0)[0]; p=o+d*t[i[0] if len(i) else -1]; e=.01; n=np.array([f((p+np.eye(3)[j]*e)[None])[0]-f((p-np.eye(3)[j]*e)[None])[0] for j in range(3)]); return p,n/np.linalg.norm(n)
def dot(m,f,o,d,r,c,th=.03):
    p,n=onskin(f,o,d); m.ball((r,r,th),p,c,GLOSS,12,rot=(-math.degrees(math.asin(n[1])),math.degrees(math.atan2(n[0],n[2])),0))
def heartpts(s=.024): t=np.linspace(0,2*math.pi,44,endpoint=False); return np.stack([16*np.sin(t)**3,13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)],1)*s
def text(m,t,pos=(0,0,0),size=1.,depth=.3,c='#fff',mat=GLOSS,bev=.05,rot=None,res=5):
    """3D text from the Fredoka font, centred in x, standing on y=0"""
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=bpy.data.fonts.load(FONT,check_existing=True); cu.size=size; cu.extrude=max(.001,depth/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=2; cu.resolution_u=res; cu.align_x='CENTER'; cu.offset=-bev*.35
    o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); me.calc_loop_triangles(); V=np.array([v.co for v in me.vertices]); F=np.array([q.vertices for q in me.loop_triangles]); e.to_mesh_clear(); bpy.data.objects.remove(o)
    V[:,1]-=V[:,1].min(); V[:,0]-=(V[:,0].min()+V[:,0].max())/2
    # weld, then smooth across the bevel only
    k=np.round(V*1e4).astype(int); _,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); V=V[ix]; F=inv.ravel()[F]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); L=np.linalg.norm(fn,axis=1); F=F[L>1e-12]; fn=fn[L>1e-12]/L[L>1e-12][:,None]; ar=L[L>1e-12][:,None]
    by=[[] for _ in V]; [by[v].append(i) for i,f in enumerate(F) for v in f]
    P=V[F].reshape(-1,3); N=np.zeros_like(P); c50=math.cos(math.radians(48))
    for i,f in enumerate(F):
        for j,v in enumerate(f): q=by[v]; w=(fn[q]@fn[i])>c50; N[i*3+j]=(fn[q][w]*ar[q][w]).sum(0)
    m.add(P,N,np.arange(len(P)).reshape(-1,3),c,mat,pos,rot); return m
def finish(it,name,meta=None,only=None):
    out={}
    for k,f in it.items():
        if only and k not in only: continue
        m=f(); m.ao(.45,.6,24,ground=k[0]!='~'); out[k.lstrip('~')]=m
    save(OUT+name+'.txt',out,meta or {})

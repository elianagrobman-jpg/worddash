"""Modelling kit: y-up, forward = -z. Builds vertex-coloured meshes with baked AO and packs them to a small binary."""
import bpy, numpy as np, json, math, struct
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
MATTE,GLOSS,METAL,GLOW,WINDOW,TINT,TINTG,FUR=0,1,2,3,4,5,6,7
def hx(c):
    if isinstance(c,str):
        c=c.lstrip('#'); c=c if len(c)==6 else ''.join(x*2 for x in c); s=np.array([int(c[i:i+2],16)/255 for i in(0,2,4)]); return np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4)
    return np.asarray(c,float)
def mixc(a,b,t): return hx(a)*(1-t)+hx(b)*t
def R(rx=0,ry=0,rz=0):
    a,b,c=np.radians([rx,ry,rz]); X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Y@X@Z
def grad(lo,hi,y0,y1):
    lo,hi=hx(lo),hx(hi)
    return lambda p,n:lo+(hi-lo)*np.clip((p[:,1]-y0)/(y1-y0),0,1)[:,None]
def noise3(p,f=1.,seed=0):
    r=np.random.default_rng(seed); s=np.zeros(len(p))
    for i in range(6):
        d=r.normal(size=3); d/=np.linalg.norm(d); s+=np.sin(p@d*f*(1+i*.45)+r.uniform(0,9))/(1+i*.3)
    return s/3
class Mesh:
    def __init__(s): s.P=[];s.N=[];s.C=[];s.M=[];s.F=[];s.n=0;s.J=[];s.W=[];s.T=[np.eye(4)]
    def add(s,P,N,F,color,mat=MATTE,pos=(0,0,0),rot=None,scale=1,J=None,W=None):
        P=np.asarray(P,float);N=np.asarray(N,float);F=np.asarray(F,int).reshape(-1,3)
        sc=np.ones(3)*np.asarray(scale,float); P=P*sc; N=N/sc
        if np.prod(sc)<0: F=F[:,::-1]
        r=np.eye(3) if rot is None else (R(*rot) if not isinstance(rot,np.ndarray) else rot)
        P=P@r.T+np.asarray(pos,float); N=N@r.T; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
        t=s.T[-1]; P=P@t[:3,:3].T+t[:3,3]; N=N@t[:3,:3].T; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
        if len(F):
            fl=(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])*(N[F[:,0]]+N[F[:,1]]+N[F[:,2]])).sum(1)<0; F=np.where(fl[:,None],F[:,::-1],F)
        c=color(P,N) if callable(color) else np.repeat(hx(color)[None],len(P),0)
        s.P.append(P);s.N.append(N);s.C.append(c);s.M.append(np.full(len(P),mat) if np.isscalar(mat) else mat);s.F.append(F+s.n);s.n+=len(P)
        s.J.append(np.zeros((len(P),4),int) if J is None else J); s.W.append(np.tile([1.,0,0,0],(len(P),1)) if W is None else W); return s
    def push(s,pos=(0,0,0),rot=(0,0,0),scale=1):
        m=np.eye(4); m[:3,:3]=R(*rot)*scale; m[:3,3]=pos; s.T.append(s.T[-1]@m)
    def pop(s): s.T.pop()
    # --- primitives
    def box(s,size,pos=(0,0,0),color='#fff',mat=MATTE,r=.04,rot=None,seg=1,sub=(1,1,1),skip=''):
        h=np.array(size,float)/2; r=min(r,h.min()*.98); V=[];N=[];F=[]
        def axis(a):
            c=h[a]-r; m=np.linspace(-c,c,sub[a]+1) if c>1e-6 else np.array([0.])
            if r<=1e-6: return m
            e=[r*math.tan(math.radians(45*(i+1)/seg)) for i in range(seg)]
            return np.concatenate([[-c-x for x in e[::-1]],m,[c+x for x in e]])
        n=0
        for a in range(3):
            for sg in(1,-1):
                if 'xyz'[a]+('+' if sg>0 else '-') in skip: continue
                b,c=(a+1)%3,(a+2)%3; A,B=axis(b),axis(c); g=np.stack(np.meshgrid(A,B,indexing='ij'),-1).reshape(-1,2); p=np.zeros((len(g),3)); p[:,a]=sg*h[a]; p[:,b]=g[:,0]; p[:,c]=g[:,1]
                q=np.clip(p,-(h-r),h-r); d=p-q
                if r<=1e-6: d=np.zeros_like(p); d[:,a]=sg; nn=d; pp=p
                else: nn=d/np.linalg.norm(d,axis=1,keepdims=True); pp=q+nn*r
                V.append(pp);N.append(nn); la,lb=len(A),len(B)
                i,j=np.meshgrid(np.arange(la-1),np.arange(lb-1),indexing='ij'); i=i.ravel();j=j.ravel(); q0=n+i*lb+j;q1=n+(i+1)*lb+j;q2=q1+1;q3=q0+1
                f=np.concatenate([np.stack([q0,q1,q2],1),np.stack([q0,q2,q3],1)]); F.append(f if sg>0 else f[:,::-1]); n+=len(pp)
        return s.add(np.concatenate(V),np.concatenate(N),np.concatenate(F),color,mat,pos,rot)
    def lathe(s,prof,pos=(0,0,0),color='#fff',mat=MATTE,n=16,rot=None,scale=1,ang=40,flat=False):
        """prof: [(radius,y)...] bottom to top"""
        prof=[np.array(p,float) for p in prof]; m=len(prof); dirs=[]
        for i in range(m-1): d=prof[i+1]-prof[i]; L=np.linalg.norm(d) or 1; dirs.append(np.array([d[1],-d[0]])/L)
        rows=[] # (r,y,nr,ny)
        for i in range(m-1):
            a,b=dirs[i],dirs[i]
            if i>0 and dirs[i]@dirs[i-1]>math.cos(math.radians(ang)): a=dirs[i]+dirs[i-1]
            if i<m-2 and dirs[i]@dirs[i+1]>math.cos(math.radians(ang)): b=dirs[i]+dirs[i+1]
            rows.append((prof[i],a,prof[i+1],b))
        V=[];N=[];F=[];k=0
        for p,a,q,b in rows:
            if flat:
                for j in range(n):
                    t0,t1=2*math.pi*j/n,2*math.pi*(j+1)/n; tm=(t0+t1)/2; nn=[a[0]*math.cos(tm),a[1],a[0]*math.sin(tm)]
                    V+=[[p[0]*math.cos(t0),p[1],p[0]*math.sin(t0)],[q[0]*math.cos(t0),q[1],q[0]*math.sin(t0)],[q[0]*math.cos(t1),q[1],q[0]*math.sin(t1)],[p[0]*math.cos(t1),p[1],p[0]*math.sin(t1)]];N+=[nn]*4;F+=[[k,k+1,k+2],[k,k+2,k+3]];k+=4
                continue
            t=np.linspace(0,2*math.pi,n+1); c,sn=np.cos(t),np.sin(t)
            V+=np.stack([p[0]*c,np.full(n+1,p[1]),p[0]*sn],1).tolist()+np.stack([q[0]*c,np.full(n+1,q[1]),q[0]*sn],1).tolist()
            N+=np.stack([a[0]*c,np.full(n+1,a[1]),a[0]*sn],1).tolist()+np.stack([b[0]*c,np.full(n+1,b[1]),b[0]*sn],1).tolist()
            for j in range(n): 
                if p[0]>1e-6: F.append([k+j,k+n+1+j,k+j+1])
                if q[0]>1e-6: F.append([k+j+1,k+n+1+j,k+n+2+j])
            k+=2*(n+1)
        return s.add(V,N,F,color,mat,pos,rot,scale)
    def cyl(s,r,h,pos=(0,0,0),color='#fff',mat=MATTE,n=16,r2=None,rot=None,bev=0,flat=False):
        r2=r if r2 is None else r2; b=bev
        pr=[(0,-h/2),(r-b,-h/2)]+([(r,-h/2+b),(r2,h/2-b)] if b else [(r2,h/2)])+([(r2-b,h/2)] if b else [])+[(0,h/2)]
        return s.lathe(pr,pos,color,mat,n,rot,flat=flat)
    def ball(s,r,pos=(0,0,0),color='#fff',mat=MATTE,n=14,rot=None,m=None):
        m=m or max(5,n//2); r=np.ones(3)*np.asarray(r,float)
        t=np.linspace(-math.pi/2,math.pi/2,m+1); return s.lathe([(max(0,math.cos(a)),math.sin(a)) for a in t],pos,color,mat,n,rot,scale=r,ang=80)
    def torus(s,R0,r,pos=(0,0,0),color='#fff',mat=MATTE,n=20,m=8,rot=None,arc=360):
        P=[];N=[];F=[];cl=arc>=360
        for i in range(n+1):
            a=math.radians(arc)*i/n
            for j in range(m+1):
                b=2*math.pi*j/m; nx=[math.cos(a)*math.cos(b),math.sin(b),math.sin(a)*math.cos(b)]; P.append([math.cos(a)*(R0+r*math.cos(b)),r*math.sin(b),math.sin(a)*(R0+r*math.cos(b))]);N.append(nx)
        for i in range(n):
            for j in range(m): a=i*(m+1)+j;b=a+m+1;F+=[[a,a+1,b],[b,a+1,b+1]]
        return s.add(P,N,F,color,mat,pos,rot)
    def tube(s,path,rad,color='#fff',mat=MATTE,n=8,pos=(0,0,0),rot=None,cap=True,J=None,smooth=0):
        path=np.array(path,float)
        rad=np.array(rad if np.ndim(rad) else [rad]*len(path),float)
        if smooth:
            from scipy.interpolate import CubicSpline
            t=np.linspace(0,1,len(path)); u=np.linspace(0,1,smooth); path=CubicSpline(t,path)(u); rad=np.interp(u,t,rad)
        T=np.gradient(path,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
        up=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([1.,0,0]); P=[];N=[];F=[]; u=np.cross(T[0],up)
        for i in range(len(path)):
            u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u)
            for j in range(n+1): a=2*math.pi*j/n; d=u*math.cos(a)+v*math.sin(a); P.append(path[i]+d*rad[i]);N.append(d)
        for i in range(len(path)-1):
            for j in range(n): a=i*(n+1)+j;b=a+n+1;F+=[[a,b,a+1],[b,b+1,a+1]]
        if cap:
            for e,sg in((0,-1),(len(path)-1,1)):
                if rad[e]<1e-4: continue
                k=len(P);P.append(path[e]+T[e]*sg*rad[e]*.5);N.append(T[e]*sg)
                for j in range(n): a=e*(n+1)+j; F.append([a,a+1,k] if sg>0 else [a+1,a,k])
        return s.add(P,N,F[:],color,mat,pos,rot)
    def poly(s,pts,depth,color='#fff',mat=MATTE,pos=(0,0,0),rot=None,smooth=30,bev=0,side=None,smat=None):
        """extrude an xy polygon (CCW) along z, centred"""
        pts=np.array(pts,float); m=len(pts); a=sum(pts[i][0]*pts[(i+1)%m][1]-pts[(i+1)%m][0]*pts[i][1] for i in range(m))
        if a<0: pts=pts[::-1]
        tri=tessellate_polygon([[Vector((x,y,0)) for x,y in pts]]); d=depth/2
        e=np.roll(pts,-1,0)-pts; e/=np.maximum(np.linalg.norm(e,axis=1,keepdims=True),1e-9); en=np.stack([e[:,1],-e[:,0]],1)
        vn=en+np.roll(en,1,0); vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-9)
        ins=pts-vn*bev
        def tr(t):
            p=[ins[i] for i in t]; ar=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[2][0]-p[0][0])*(p[1][1]-p[0][1]); return list(t) if ar>0 else list(t)[::-1]
        tri=[tr(t) for t in tri]
        V=[[*p,d] for p in ins]+[[*p,-d] for p in ins];N=[[0,0,1]]*m+[[0,0,-1]]*m;F=[t for t in tri]+[[m+t[2],m+t[1],m+t[0]] for t in tri]
        s.add(V,N,F,color,mat,pos,rot)
        V=[];N=[];F=[];c=math.cos(math.radians(smooth))
        for i in range(m):
            j=(i+1)%m; n0=vn[i] if en[i]@en[i-1]>c else en[i]; n1=vn[j] if en[i]@en[j]>c else en[i]
            rings=[(d,ins,1),(d-bev,pts,0),(-d+bev,pts,0),(-d,ins,-1)] if bev else [(d,pts,0),(-d,pts,0)]; k=len(V)
            for z,q,w in rings: V+=[[*q[i],z],[*q[j],z]];N+=[[*(n0*(1 if not w else .7)),w*.7],[*(n1*(1 if not w else .7)),w*.7]]
            for g in range(len(rings)-1): a=k+g*2;F+=[[a,a+2,a+1],[a+1,a+2,a+3]]
        return s.add(V,N,F,side or color,mat if smat is None else smat,pos,rot)
    def rock(s,r,pos=(0,0,0),color='#888',seed=0,amp=.25,n=1,mat=MATTE,flat=True,rot=None):
        import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=n+1,radius=1); V=np.array([v.co for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free()
        V=V*(1+amp*noise3(V,2.2,seed))[:,None]
        return s.raw(V*np.ones(3)*np.asarray(r,float),F,color,mat,pos,rot,ang=0 if flat else 180)
    def raw(s,V,F,color,mat=MATTE,pos=(0,0,0),rot=None,ang=30,**k):
        V=np.asarray(V,float);F=np.asarray(F,int); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); 
        if ang<=0:
            P=V[F].reshape(-1,3); N=np.repeat(fn,3,0); return s.add(P,N,np.arange(len(P)).reshape(-1,3),color,mat,pos,rot,**k)
        N=np.zeros_like(V); [np.add.at(N,F[:,i],fn) for i in range(3)]; return s.add(V,N,F,color,mat,pos,rot,**k)
    def merge(s,o,pos=(0,0,0),rot=None,scale=1):
        o._cat(); c=o.C0; return s.add(o.P0,o.N0,o.F0,lambda p,n:c,o.M0,pos,rot,scale,o.J0,o.W0)
    def _cat(s): s.P0=np.concatenate(s.P);s.N0=np.concatenate(s.N);s.C0=np.concatenate(s.C);s.M0=np.concatenate(s.M);s.F0=np.concatenate(s.F);s.J0=np.concatenate(s.J);s.W0=np.concatenate(s.W)
    def ao(s,dist=1.5,strength=.75,rays=28,ground=True,gy=0.):
        s._cat(); P,N,F=s.P0,s.N0,s.F0; V=P.tolist(); T=F.tolist()
        if ground: b=len(V);g=60;V+=[[-g,gy-.001,-g],[g,gy-.001,-g],[g,gy-.001,g],[-g,gy-.001,g]];T+=[[b,b+2,b+1],[b,b+3,b+2]]
        t=BVHTree.FromPolygons(V,T); key=np.round(np.concatenate([P,N],1)*200).astype(int); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
        r=np.random.default_rng(1); i=np.arange(rays)+.5; ph=2*math.pi*i*.618034; z=np.sqrt(1-i/rays*.96); D=np.stack([np.cos(ph)*np.sqrt(1-z*z),np.sin(ph)*np.sqrt(1-z*z),z],1); out=np.ones(len(ix))
        for q,k in enumerate(ix):
            if s.M0[k]==GLOW or not (N[k]@N[k]>.5): continue
            n=N[k]; a=np.array([1,0,0.]) if abs(n[0])<.8 else np.array([0,1.,0]); u=np.cross(n,a);u/=np.linalg.norm(u);v=np.cross(n,u); o=P[k]+n*.006*max(1,dist); d=D[:,:1]*u+D[:,1:2]*v+D[:,2:]*n; hit=0.
            for w in d:
                h=t.ray_cast(Vector(o),Vector(w),dist)
                if h[3] is not None: hit+=1-h[3]/dist*.8
            out[q]=1-strength*min(1,hit/rays*1.35)
        a=out[inv][:,None]; s.C0=s.C0*(a+(1-a)*np.array([.10,.03,.14])*a); s.A=a; return s
    def pack(s):
        if not hasattr(s,'P0'): s._cat()
        return s.P0,s.N0,s.C0,s.M0,s.F0,s.J0,s.W0
def save(path,items,meta=None):
    """items: name -> Mesh or (Mesh, extra dict)"""
    buf=bytearray();H={'items':{},'meta':meta or {}}
    def put(a): 
        while len(buf)%4: buf.append(0)
        o=len(buf); buf.extend(a.tobytes()); return o
    tot=0
    for name,it in items.items():
        m,ex=it if isinstance(it,tuple) else (it,{}); P,N,C,M,F,J,W=m.pack()
        lo,hi=P.min(0),P.max(0); e=np.maximum(hi-lo,1e-6); q=np.round((P-lo)/e*65535).astype(np.uint16); nn=np.round(N*127).astype(np.int8); cc=np.round(np.sqrt(np.clip(C,0,1))*255).astype(np.uint8)
        col=[q,nn,cc,M[:,None].astype(np.uint8)]
        if ex.get('bones'): col+=[J.astype(np.uint8),np.round(W*255).astype(np.uint8)]
        key=np.concatenate([x.astype(np.int64) for x in col],1); u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); F=inv.ravel()[F]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
        order=np.full(len(ix),-1);k=0
        import itertools
        seen=F.ravel(); _,first=np.unique(seen,return_index=True); o=seen[np.sort(first)]; order[o]=np.arange(len(o)); ix=ix[o]; F=order[F]
        g={'n':len(ix),'t':len(F),'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist()}
        g['p']=put(np.concatenate([q[ix],np.zeros((len(ix),1),np.uint16)],1)); g['nr']=put(np.concatenate([nn[ix],np.zeros((len(ix),1),np.int8)],1)); g['c']=put(np.concatenate([cc[ix],(M[ix,None]*32).astype(np.uint8)],1))
        if ex.get('bones'): 
            g['j']=put(J[ix].astype(np.uint8)); w=np.round(W[ix]*255).astype(int); w[:,0]+=255-w.sum(1); g['w']=put(w.astype(np.uint8))
        g['i']=put(F.astype(np.uint32 if len(ix)>65535 else np.uint16)); g['i32']=int(len(ix)>65535)
        g.update(ex); H['items'][name]=g; tot+=len(F); print(f'  {name}: {len(F)} tris {len(ix)} verts')
    h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*(-len(h)%4)
    import base64; b=base64.b64encode(b'WDM1'+struct.pack('<I',len(h))+h+bytes(buf)).decode(); open(path,'w').write('\n'.join(b[i:i+60000] for i in range(0,len(b),60000))); print(path,len(buf)//1024,'KB',tot,'tris')

"""Original music and sound effects, synthesised from scratch."""
import numpy as np, sys, os, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=32000; rng=np.random.default_rng(7); S=sys.argv[1]
def filt(x,f,k='low',o=2): return sosfilt(butter(o,np.clip(np.array(f)/(SR/2),1e-4,.99),k,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
def env(n,a,d,s=0.,r=.02,hold=0):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4)); e*=s+(1-s)*np.exp(-np.maximum(0,t-a-hold)/d); q=int(r*SR); 
    if q and q<n: e[-q:]*=np.linspace(1,0,q)
    return e
hz=lambda m:440*2**((m-69)/12)
def saw(f,t,p=0): x=(f*t+p)%1; return 2*x-1
def sq(f,t,w=.5): return np.where((f*t)%1<w,1.,-1.)
def kick(): t=T(.32); return np.sin(2*np.pi*(48*t+ (150/28)*(1-np.exp(-28*t))))*np.exp(-t*11)*1.1+filt(rng.normal(size=len(t)),3000,'high')*np.exp(-t*300)*.3
def snare(): t=T(.22); return filt(rng.normal(size=len(t)),[900,8000],'band')*np.exp(-t*20)*.8+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.6
def clap(): 
    t=T(.25); n=filt(rng.normal(size=len(t)),[900,5000],'band'); e=sum(np.where(t>=d,np.exp(-(t-d)*90),0) for d in(0,.011,.022))+np.where(t>.03,np.exp(-(t-.03)*22),0)*.7; return n*e*.75
def hat(o=0): t=T(.25 if o else .06); return filt(rng.normal(size=len(t)),7000,'high')*np.exp(-t*(14 if o else 75))*.35
def tom(f): t=T(.35); return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-20*t))))*np.exp(-t*9)*.8+filt(rng.normal(size=len(t)),2000)*np.exp(-t*60)*.3
def shaker(): t=T(.09); return filt(rng.normal(size=len(t)),5000,'high')*np.sin(np.pi*t/.09)**2*.22
def bass(m,d,kind): 
    t=T(d); f=hz(m)
    if kind=='slap': x=filt(saw(f,t)*.6+sq(f,t,.3)*.4,900)*env(len(t),.004,.22,.35)+np.sin(2*np.pi*f*t)*.5*env(len(t),.004,.3,.5)
    elif kind=='walk': x=np.sin(2*np.pi*f*t+1.2*np.exp(-t*12)*np.sin(2*np.pi*f*2*t))*env(len(t),.005,.35,.2)
    else: x=filt(saw(f,t)+saw(f*1.006,t,.3)+sq(f/2,t)*.5,[1400,700][kind=='dark'])*.4*env(len(t),.004,.25,.55)
    return x*.75
def pluck(m,d,kind):
    d=max(d,.35);t=T(d);f=hz(m)
    if kind=='marimba': return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*f*9.8*t)*np.exp(-t*40))*.75
    if kind=='bell': return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*4)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*3.2))*.55
    if kind=='harps': return filt(sum(sq(f*k,t,.22)/k for k in(1,2)),[200,6000],'band')*np.exp(-t*7)*.42
    if kind=='brass': return filt(saw(f,t)+saw(f*1.008,t,.2)+saw(f*.994,t,.6),2600)*.28*env(len(t),.02,.18,.45,.06)
    return filt(saw(f,t)+sq(f*1.004,t,.4),3200)*np.exp(-t*8)*.38
def lead(m,d,kind):
    t=T(d);f=hz(m); v=1+.006*np.sin(2*np.pi*5.5*t)*np.clip(t*4,0,1); ph=np.cumsum(f*v)/SR
    if kind=='theremin': return (np.sin(2*np.pi*ph)+.25*np.sin(4*np.pi*ph))*env(len(t),.06,1,.8,.09)*.45
    if kind=='flute': return (np.sin(2*np.pi*ph)+.18*np.sin(4*np.pi*ph)+filt(rng.normal(size=len(t)),[1500,5000],'band')*.05)*env(len(t),.03,.6,.7,.06)*.5
    if kind=='whistle': return np.sin(2*np.pi*ph)*env(len(t),.02,.6,.7,.05)*.45
    return filt(np.where(ph%1<.5,1.,-1.)*.5+(2*(ph*1.005%1)-1)*.5,3600)*env(len(t),.01,.5,.6,.05)*.36
def pad(ms,d): 
    t=T(d); x=sum(saw(hz(m)*(1+q),t,rng.random()) for m in ms for q in(-.006,0,.006)); return filt(x,1500)*env(len(t),.12,9,1,.18)*.045
SC={'maj':[0,2,4,5,7,9,11],'min':[0,2,3,5,7,8,10],'dor':[0,2,3,5,7,9,10],'harm':[0,2,3,5,7,8,11],'phr':[0,1,4,5,7,8,10],'lyd':[0,2,4,6,7,9,11]}
def song(name,bpm,root,scale,prog,mel,leadk,pl,bk,drum,pat,sw=0.,arp=True):
    b=60/bpm; bars=len(prog)*8; M=[0,1,None,2,3,0,None,3]; n=int(bars*4*b*SR); L=np.zeros((n+SR*3,2)); sc=SC[scale]; deg=lambda d,o=0:root+12*o+12*(d//7)+sc[d%7]; dk=np.ones(n+SR*3)
    def put(x,t,g=1,p=0.): i=int(t*SR); x=x[:len(L)-i]; L[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4)*1.2; L[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)*1.2
    K,SN,CL,H,HO=kick(),snare(),clap(),hat(),hat(1); TM=[tom(95),tom(130),tom(175)]; SHK=shaker()
    st=b/4
    for bar in range(bars):
        t0=bar*4*b; c=prog[bar%len(prog)]; sec=bar//len(prog); full=sec%4 in(1,2,3); tri=[deg(c+k) for k in(0,2,4)]
        for i in range(16):
            t=t0+i*st+(sw*st if i%2 else 0)
            if drum=='four':
                if i%4==0: put(K,t,.95); q=int(t*SR); e=int(.22*SR); dk[q:q+e]=np.minimum(dk[q:q+e],np.linspace(.35,1,e))
                if i in(4,12): put(CL,t,.7); put(SN,t,.25)
                if full: put(HO if i%4==2 else H,t,.8 if i%4==2 else .4,.25)
            elif drum=='funk':
                if i in(0,6,10): put(K,t,.95)
                if i in(4,12): put(SN,t,.65); put(CL,t,.45)
                if i==15 and bar%4==3: put(SN,t,.5)
                put(H,t,.65 if i%2==0 else .35,.25); 
                if i==14 and full: put(HO,t,.6,.25)
            elif drum=='tribal':
                if i in(0,8,11): put(K,t,.85)
                for k,h in enumerate(['x..x..x...x.x...','..x...x..x....x.','.....x.......x.x']): 
                    if h[i]=='x' : put(TM[k],t,.55,(k-1)*.5)
                put(SHK,t,1.0 if i%4==2 else .55,.4)
                if i in(4,12) and full: put(CL,t,.45)
            elif drum=='spook':
                if i in(0,8): put(K,t,.85)
                if i in(4,12): put(SN,t,.5)
                if i%4==0 or i%4==3: put(H,t,.6,.25)
                if i in(6,14) and full: put(TM[2],t,.3,-.4)
            if pat[i%len(pat)]!='.': d={'0':0,'5':4,'8':7,'3':2}[pat[i%len(pat)]]; put(bass(deg(c+d,-2 if root>55 else -1),st*1.8,bk),t,.8*(dk[int(t*SR)] if drum=='four' else 1))
            if arp and full and (i%2==0 or drum=='four'): k=[0,2,4,7,4,2,7,4][(i//(1 if drum=='four' else 2))%8]; put(pluck(deg(c+k,1),st*2,pl),t,.32 if sec%4!=3 else .42,.55 if i%4<2 else -.55)
        for off,g in((0,.9),(6*st,.6),(10*st,.6)) if drum=='funk' else ((0,.9),):
            for m in tri: put(pluck(m+(12 if m<60 else 0),.5,pl),t0+off,.26*g,-.3)
        put(pad([m+(12 if m<58 else 0) for m in tri],4*b),t0,1.0 if full else .8)
        if M[sec] is not None:
            ph=mel[M[sec]][bar%4]; t=t0
            for tok in ph.split():
                d,l=tok.split(':'); l=float(l)*b
                if d!='r': put(lead(deg(int(d),1),l*.94,leadk),t,.62,.05); 
                t+=l
    L[:,0]*=1;x=L
    ir=rng.normal(size=(int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*4.2)[:,None]; ir=np.stack([filt(ir[:,i],[300,6000],'band') for i in(0,1)],1); w=np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1); x=x+w*.018
    y=x[:n].copy(); y[:len(x)-n]+=x[n:]; y=np.tanh(y*.9/np.percentile(np.abs(y),99.6))*.8; pre=int(.2*SR); out=np.concatenate([y[-pre:],y,y[:pre]]); sf.write(f'{S}/wav/mus/{name}.wav',out,SR); print(name,round(n/SR,2),'s',flush=True)
os.makedirs(S+'/wav/mus',exist_ok=True); os.makedirs(S+'/wav/sfx',exist_ok=True)
A={
'city':lambda:song('city',116,60,'maj',[0,4,5,3],[['4:.5 4:.5 2:.5 4:1 r:.5 5:.5 4:.5','r:.5 1:.5 1:.5 2:.5 4:1.5 r:.5','5:.5 5:.5 4:.5 5:1 r:.5 7:.5 5:.5','4:1 3:.5 2:.5 1:1 r:1'],['4:.5 4:.5 2:.5 4:1 r:.5 7:.5 5:.5','r:.5 6:.5 5:.5 4:.5 6:1.5 r:.5','7:.5 7:.5 5:.5 7:1 r:.5 9:.5 7:.5','8:.5 7:.5 5:.5 4:.5 7:2'],['7:1 9:.5 8:.5 7:1 4:1','6:1 8:.5 7:.5 6:1 4:1','5:1 7:.5 9:.5 7:1 5:1','5:.5 5:.5 6:.5 6:.5 7:1 r:1'],['7:1 9:.5 8:.5 11:1 9:1','8:1 6:.5 7:.5 8:1 6:1','9:1 7:.5 9:.5 12:1 9:1','10:.5 9:.5 8:.5 6:.5 7:2']],'lead','brass','slap','funk','0..0..5.0..85.3.'),
'jungle':lambda:song('jungle',112,62,'dor',[0,0,3,6],[['0:.5 2:.5 4:.5 2:.5 4:.5 6:.5 4:1','r:.5 4:.5 2:.5 1:.5 0:1 r:1','3:.5 5:.5 7:.5 5:.5 6:.5 5:.5 3:1','6:.5 5:.5 4:.5 2:.5 1:1 r:1'],['7:.75 6:.25 4:.5 2:.5 4:1 r:1','4:.5 4:.5 6:.5 7:.5 6:1 4:1','5:.75 6:.25 7:.5 5:.5 3:1 r:1','4:.5 2:.5 1:.5 -1:.5 0:2'],['4:1 7:1 6:.5 4:.5 2:1','4:.5 6:.5 7:1.5 r:.5 4:1','5:1 7:1 9:.5 7:.5 5:1','8:.5 6:.5 4:.5 6:.5 7:2'],['7:.5 9:.5 7:.5 6:.5 4:1 2:1','0:.5 2:.5 4:1.5 r:.5 6:1','7:.5 5:.5 3:.5 5:.5 7:1 9:1','8:.5 6:.5 4:.5 1:.5 0:2']],'flute','marimba','walk','tribal','0..0..0.5..0..3.'),
'ice':lambda:song('ice',122,65,'lyd',[0,1,5,4],[['4:1.5 2:.5 4:1 7:1','8:1.5 6:.5 5:1 3:1','7:1.5 5:.5 9:1 7:1','8:.5 6:.5 4:1 6:2'],['4:.5 7:.5 9:1 8:.5 7:.5 4:1','5:.5 8:.5 10:1 8:.5 6:.5 5:1','7:.5 9:.5 11:1 9:.5 7:.5 5:1','6:1 8:1 11:2'],['11:1 9:1 7:.5 9:.5 11:1','10:1 8:1 5:.5 8:.5 10:1','9:1 7:1 5:.5 7:.5 9:1','8:.5 9:.5 8:.5 6:.5 4:2'],['7:.5 9:.5 11:.5 14:1.5 11:1','8:.5 10:.5 12:.5 15:1.5 12:1','9:.5 11:.5 12:.5 14:1.5 11:1','11:.5 10:.5 8:.5 6:.5 7:2']],'whistle','bell','synth','four','0.0.0.0.5.5.0.0.'),
'haunt':lambda:song('haunt',118,57,'harm',[0,5,3,4],[['0:.5 2:.5 4:1 4:.5 5:.5 4:1','5:.5 7:.5 9:1 7:.5 5:.5 2:1','3:.5 5:.5 7:1 7:.5 8:.5 7:1','6:.5 4:.5 6:.5 8:.5 4:2'],['7:.5 6:.5 7:.5 4:1.5 r:1','9:.5 8:.5 9:.5 7:1.5 r:1','10:.5 9:.5 10:.5 7:1.5 5:1','8:.5 6:.5 4:.5 6:.5 7:2'],['7:2 4:1 7:1','9:2 7:1 5:1','10:1.5 9:.5 7:1 5:1','6:1 8:1 11:2'],['11:1 9:1 7:1 4:1','12:1 9:1 7:1 5:1','10:1 9:1 7:1 3:1','6:.5 7:.5 8:.5 6:.5 7:2']],'theremin','harps','walk','spook','0...5...0...5.3.',.25),
'space':lambda:song('space',126,57,'min',[0,5,2,6],[['4:1.5 4:.5 7:1 6:.5 4:.5','5:1.5 4:.5 2:1 0:1','4:1.5 4:.5 9:1 8:.5 6:.5','8:1 6:1 4:2'],['7:1.5 9:.5 11:1 9:.5 7:.5','9:1.5 7:.5 5:1 7:1','6:1.5 8:.5 9:1 11:1','10:.5 8:.5 6:1 8:2'],['11:1 9:.5 7:.5 9:1 7:1','12:1 9:.5 7:.5 9:1 5:1','11:1 9:.5 6:.5 9:1 13:1','13:.5 12:.5 10:1 8:2'],['7:.5 7:.5 9:.5 11:1 r:.5 11:1','7:.5 7:.5 9:.5 12:1 r:.5 11:1','9:.5 9:.5 11:.5 13:1 r:.5 11:1','10:.5 11:.5 10:.5 8:.5 7:2']],'lead','saw','synth','four','0.00.00.0.00.080'),
'candy':lambda:song('candy',120,67,'maj',[0,3,4,0],[['4:.5 2:.5 4:.5 2:.5 4:1 7:1','5:.5 3:.5 5:.5 3:.5 5:1 7:1','6:.5 4:.5 6:.5 8:.5 6:1 4:1','4:.5 3:.5 2:.5 1:.5 0:2'],['7:.5 7:.5 r:.5 4:.5 7:1 9:1','8:.5 7:.5 5:.5 7:.5 5:2','6:.5 6:.5 r:.5 4:.5 6:1 8:1','7:.5 6:.5 5:.5 6:.5 7:2'],['9:1 7:.5 9:.5 11:1 9:1','10:1 7:.5 10:.5 12:1 10:1','11:.5 10:.5 9:.5 8:.5 6:1 8:1','7:.5 9:.5 11:.5 9:.5 7:2'],['7:.5 4:.5 7:.5 9:.5 11:1 r:1','10:.5 7:.5 10:.5 12:.5 14:1 r:1','13:.5 11:.5 10:.5 8:.5 11:1 8:1','9:.5 8:.5 7:.5 4:.5 7:2']],'whistle','bell','slap','funk','0..0..5.0..85.3.'),
'toys':lambda:song('toys',126,64,'maj',[0,5,3,4],[['0:.5 2:.5 4:.5 2:.5 0:.5 2:.5 4:1','2:.5 4:.5 5:.5 4:.5 2:1 r:1','3:.5 5:.5 7:.5 5:.5 3:.5 5:.5 7:1','8:.5 7:.5 6:.5 5:.5 4:2'],['7:.75 7:.25 7:.5 4:.5 7:1 r:1','9:.75 9:.25 9:.5 7:.5 5:1 r:1','10:.75 9:.25 7:.5 5:.5 7:1 5:1','6:.5 7:.5 8:.5 6:.5 7:2'],['11:1 9:.5 7:.5 4:1 7:1','9:1 7:.5 5:.5 2:1 5:1','7:1 5:.5 7:.5 10:1 7:1','8:.5 8:.5 9:.5 10:.5 11:2'],['7:.5 9:.5 11:.5 9:.5 7:.5 9:.5 11:1','9:.5 11:.5 12:.5 11:.5 9:1 7:1','10:.5 12:.5 14:.5 12:.5 10:1 7:1','8:.5 9:.5 8:.5 6:.5 7:2']],'flute','marimba','walk','funk','0..0..5.0..0.35.',.12),
'boss':lambda:song('boss',142,52,'phr',[0,1,0,4],[['0:.5 0:.5 1:.5 2:.5 1:.5 0:.5 -2:1','1:.5 1:.5 2:.5 4:.5 2:1 1:1','4:.5 4:.5 5:.5 4:.5 2:.5 1:.5 2:1','4:.5 5:.5 6:.5 8:.5 4:2'],['7:.5 7:.5 8:.5 9:.5 8:.5 7:.5 5:1','8:.5 8:.5 9:.5 11:.5 9:1 8:1','7:1 9:1 8:.5 7:.5 5:1','6:.5 5:.5 4:.5 1:.5 0:2']]*2,'lead','brass','dark','four','0.0000.00.0080.0')}
def snd(n,x): x=x/max(np.abs(x).max(),1e-6)*.85; sf.write(f'{S}/wav/sfx/{n}.wav',x,SR)
def tone(f,d,a=.004,k=8,h=(1,.3,.1)): t=T(d); return sum(g*np.sin(2*np.pi*f*(i+1)*t) for i,g in enumerate(h))*np.exp(-t*k)*np.minimum(1,t/a)
def seq(l,d): 
    x=np.zeros(int(d*SR))
    for t,y in l: i=int(t*SR); y=y[:len(x)-i]; x[i:i+len(y)]+=y
    return x
def sweep(f0,f1,d,k=2): t=T(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
def nz(d,lo,hi): return filt(rng.normal(size=int(d*SR)),[lo,hi],'band')
def whoosh(d,f0,f1): 
    n=int(d*SR); x=rng.normal(size=n); o=np.zeros(n); q=12
    for i in range(q): f=f0*(f1/f0)**(i/q); a,b=int(i*n/q),int((i+1)*n/q); w=np.zeros(n); w[max(0,a-n//q):min(n,b+n//q)]=np.hanning(min(n,b+n//q)-max(0,a-n//q)); o+=filt(x,[f*.6,f*1.6],'band')*w
    return o*np.sin(np.pi*np.arange(n)/n)
def sfx():
    snd('coin',seq([(0,tone(1568,.12,k=22)),(.05,tone(2093,.35,k=11))],.42)); snd('gem',seq([(i*.055,tone(f,.4,k=8)) for i,f in enumerate((1047,1319,1568,2093,2637))],.75)); snd('jump',sweep(260,760,.24,5)+whoosh(.24,500,2500)*.4); snd('land',(lambda t:np.sin(2*np.pi*70*t)*np.exp(-t*25)+nz(.18,200,1500)*np.exp(-t*35))(T(.18))); snd('swipe',whoosh(.2,700,2600)); snd('roll',whoosh(.42,300,1400)+sweep(420,170,.42,5)*.25)
    snd('good',seq([(0,tone(784,.5,k=6)),(.07,tone(988,.5,k=6)),(.14,tone(1175,.5,k=6)),(.21,tone(1568,.8,k=5)),(.21,tone(1976,.8,k=6)*.5)],1.05)); snd('bad',seq([(0,filt(sq(196,T(.2)),1400)*.5),(.17,filt(sq(147,T(.42)),1100)*np.exp(-T(.42)*4)*.6)],.62)); snd('power',sweep(300,1500,.5,1.5)*.5+seq([(i*.06,tone(f,.3,k=10)) for i,f in enumerate((523,659,784,1047,1319,1568))],.5+0)[:int(.5*SR)]); snd('click',tone(900,.07,k=60)+tone(1500,.07,k=90)*.5)
    t=T(.7); snd('crash',nz(.7,80,5000)*np.exp(-t*8)+np.sin(2*np.pi*(55*t))*np.exp(-t*9)*1.4+sweep(500,60,.7,5)*.6); snd('bump',(lambda t:np.sin(2*np.pi*120*t)*np.exp(-t*22)+nz(.22,300,2500)*np.exp(-t*30)*.7)(T(.22))); t=T(1.1); snd('horn',filt(sum(saw(f,t)*.3 for f in(311,370,466,311.8)),2300)*env(len(t),.05,9,1,.25)); snd('star',seq([(0,tone(1319,.6,k=5)),(.08,tone(1976,.8,k=4)),(.08,tone(2637,.8,k=6)*.4)],.9)); snd('tick',tone(660,.12,k=25)); snd('letter',seq([(0,tone(880,.25,k=12)),(.06,tone(1319,.4,k=9))],.5))
    snd('fan',seq([(tt,sum(pluck(m,d,'brass') for m in ch)) for tt,ch,d in((0,(60,64,67),.16),(.16,(60,64,67),.16),(.32,(60,64,67),.16),(.48,(65,69,72),.4),(.9,(67,71,74),.35),(1.25,(72,76,79,84),1.1))],2.4)); snd('lose',seq([(i*.22,lead(m,.24 if i<3 else .8,'lead')) for i,m in enumerate((67,65,62,55))],1.6)); snd('unlock',seq([(i*.07,pluck(m,.9,'bell')) for i,m in enumerate((72,76,79,84,88,91,96))],1.5))
    t=T(.95); f=95*(1+.25*np.sin(2*np.pi*3*t))*np.exp(-t*.35); x=np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR+2.5*np.sin(2*np.pi*np.cumsum(f*.5)/SR)))+nz(.95,100,900)*.8; snd('roar',(filt(x,[250,700],'band')*1.5+filt(x,[90,250],'band')+filt(x,[1100,1700],'band')*.6)*np.sin(np.pi*np.clip(t/.95,0,1))**.6*(1+.4*np.sin(2*np.pi*27*t)))
    t=T(.3); snd('stomp',np.sin(2*np.pi*(45*t+1.5*(1-np.exp(-30*t))))*np.exp(-t*13)+nz(.3,60,400)*np.exp(-t*20)); snd('splat',nz(.35,200,3000)*np.exp(-T(.35)*14)*(1+np.sin(2*np.pi*40*T(.35)))+sweep(300,80,.35,10)); snd('portal',whoosh(1.1,200,3500)+seq([(i*.09,tone(f,.5,k=5)*.4) for i,f in enumerate((392,494,587,784,988,1175))],1.1)); snd('pass',whoosh(.7,1800,220)); t=T(1.0); snd('jetloop',filt(rng.normal(size=len(t)),[90,1300],'band')*(1+.2*np.sin(2*np.pi*30*t))); snd('shield',seq([(0,sweep(1400,200,.35,4)),(0,nz(.4,2000,9000)*np.exp(-T(.4)*12)*.8)],.45)); snd('go',tone(1320,.5,k=6)); snd('hit',seq([(0,nz(.3,100,4000)*np.exp(-T(.3)*16)),(0,sweep(700,120,.3,6)),(.05,tone(1568,.5,k=7)*.6)],.6)); print('sfx ok')
if len(sys.argv)<3: sfx(); [f() for f in A.values()]
elif sys.argv[2]=='sfx': sfx()
else: [A[k]() for k in sys.argv[2].split(',')]

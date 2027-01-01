# A small studio: parts are played by FluidSynth (samples) or by the synthesisers below, every part has its own chain of effects, then a mix by loudness and a master.
import numpy as np, subprocess, os, re, struct, random, tempfile, sys, json
from numba import njit
from scipy import signal, fft as sfft
import soundfile as sf, pyloudnorm as pyln
SR=44100; SF='/usr/share/sounds/sf2/MuseScore_General_Full.sf2'
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):
    m=re.match(r'([A-G])(##|#|bb|b|)(-?\d)$',s); assert m,s; return N[m[1]]+{'':0,'#':1,'b':-1,'##':2,'bb':-2}[m[2]]+12*(int(m[3])+1)
Q={'':[0,4,7],'m':[0,3,7],'5':[0,7],'7':[0,4,7,10],'m7':[0,3,7,10],'M7':[0,4,7,11],'sus4':[0,5,7],'sus2':[0,2,7],'7sus4':[0,5,7,10],'dim':[0,3,6],'m7b5':[0,3,6,10],'6':[0,4,7,9],'69':[0,4,9,14],'m6':[0,3,7,9],'add9':[0,4,7,14],'madd9':[0,3,7,14],'9':[0,4,10,14],'m9':[0,3,10,14],'M9':[0,4,11,14],'13':[0,4,10,21],'7b9':[0,4,10,13],'7#5':[0,4,8,10],'7#9':[0,4,10,15],'m11':[0,3,10,17],'dim7':[0,3,6,9],'aug':[0,4,8],'mM7':[0,3,7,11],'M7x':[4,7,11],'7no5':[0,4,10]}
def ch(s):
    b=None
    if '/' in s and not s.endswith('/9'): s,b=s.split('/')
    m=re.match(r'([A-G](?:#|b)?)(.*)$',s); r=nt(m[1]+'0')%12; return r,[(r+i)%12 for i in Q[m[2]]],(nt(b+'0')%12 if b else r)
SIMP={'M7':'M7x','M9':'M7x','m9':'m7','9':'7','13':'7','69':'6','add9':'','madd9':'m','7b9':'7','7#9':'7','m11':'m7'}
def simp(s):   # what a pad may hold: no root beside a major seventh, no ninths
    m=re.match(r'([A-G](?:#|b)?)([^/]*)(/.*)?$',s); return m[1]+SIMP.get(m[2],m[2])+(m[3] or '')
def near(pc,c):
    d=(pc-c)%12; return c+(d-12 if d>6 else d)
def fifth(s):  # the perfect or altered fifth of the chord, as a pitch class
    r,p,b=ch(s); return next((x for x in p if (x-r)%12 in (7,6,8)),(r+7)%12)
class V:  # voicings that move as little as possible
    def __init__(s,lo,hi,n=4,root=True): s.lo,s.hi,s.n,s.root,s.p=lo,hi,n,root,None
    def __call__(s,c):
        r,p,b=ch(c); q=[x for x in p if s.root or x!=r or len(p)<=s.n-0] if not s.root and len(p)>3 else p
        import itertools; c0=(s.lo+s.hi)/2; best=None; cand=[[x for x in range(s.lo,s.hi+1) if x%12==k] for k in q]
        if len(q)<s.n: cand+= [[x for x in range(s.lo,s.hi+1) if x%12 in q]]*(s.n-len(q))
        for t in itertools.product(*cand[:max(s.n,1)]):
            t=sorted(set(t))
            if len(t)<min(s.n,len(t)+1) and len(t)<s.n: continue
            gap=min((b-a for a,b in zip(t,t[1:])),default=3); k=(0 if gap>2 else 1 if gap==2 else 9)+(max(t)-min(t))*.05
            k+= sum(abs(a-b) for a,b in zip(t,s.p))*1.0 if s.p and len(s.p)==len(t) else abs(sum(t)/len(t)-c0)*1.5
            if best is None or k<best[0]: best=(k,t)
        s.p=best[1] if best else sorted(near(x,int(c0)) for x in q); return s.p
def parse(txt,tr=0):
    """melody: 'A4:1.5 B4:.5 r:1 (C5+E5):2' -> [(t,d,[p])]; '|' is ignored, '~' after a length means tied over (legato), '!' accent"""
    o=[];t=0.0
    for w in txt.split():
        if w in('|','||'): continue
        a,d=w.split(':'); k=1.0
        if d.endswith('!'): d=d[:-1];k=1.18
        d=float(d.replace('~',''))
        if a!='r': o.append((t,d,[nt(x)+tr for x in a.strip('()').split('+')],k))
        t+=d
    return o,t
class Song:
    def __init__(s,name,bpm,seed=1,swing=0.0,sub=.5,tempo=None): s.name,s.bpm,s.sw,s.sub=name,bpm,swing,sub; s.P={}; s.r=random.Random(seed); s.np=np.random.default_rng(seed); s.tempo=tempo; s.end=0; s.auto=[]
    # beats -> seconds; swing pushes the second half of every pair of subdivisions
    def T(s,b):
        if s.sw:
            k=b/(2*s.sub); i=np.floor(k+1e-9); f=k-i; h=.5+s.sw/2; f=f/0.5*h if f<.5 else h+(f-.5)/.5*(1-h); b=(i+f)*2*s.sub
        if s.tempo is None: return b*60/s.bpm
        t=0.0; L=s.tempo
        for j,(b0,bp) in enumerate(L):
            b1=L[j+1][0] if j+1<len(L) else 1e9
            if b<=b1 or j+1==len(L): return t+(b-b0)*60/bp
            t+=(b1-b0)*60/bp
    def part(s,name,prog=0,bank=0,syn=None,lv=-20,pan=0,eq=None,fx=None,rev=.15,dly=0,hum=.008,vel=.06,width=1,kit=None,side=0,hp=None,raw=None,gain=None):
        s.P[name]=dict(name=name,prog=prog if kit is None else kit,bank=bank if kit is None else 128,syn=syn,lv=lv,pan=pan,eq=eq,fx=fx,rev=rev,dly=dly,hum=hum,velr=vel,width=width,side=side,hp=hp,ev=[],cc=[],raw=raw,gain=gain); return name
    def n(s,p,t,d,q,v=80):
        P=s.P[p]; h=max(-2.2*P['hum'],min(2.2*P['hum'],s.r.gauss(0,P['hum']))); a=s.T(max(0,t))+h; e=s.T(max(0,t)+d)+h
        if isinstance(q,str): q=nt(q)
        P['ev'].append((max(0,a),max(.02,e-a),q,max(4,min(127,v*(1+s.r.uniform(-P['velr'],P['velr'])))))); s.end=max(s.end,e)
    def cc(s,p,t,num,val): s.P[p]['cc'].append((s.T(t),num,int(max(0,min(127,val)))))
    def bend(s,p,t,semi): s.P[p]['cc'].append((s.T(t),'b',semi))
    def mel(s,p,t,txt,v=84,leg=.97,tr=0,dyn=True,expr=False):
        L,n=parse(txt,tr); hi=max((max(x[2]) for x in L),default=60); lo=min((min(x[2]) for x in L),default=60)
        for a,d,q,k in L:
            w=v*k*(1.05 if abs((t+a)%1)<1e-6 else .95)*(1+.10*((max(q)-lo)/(hi-lo+1e-9)-.5)) if dyn else v*k
            for x in q: s.n(p,t+a,d*leg,x,w)
            if expr and d>=1.4:   # a long note opens up and dies away
                for i in range(7): s.cc(p,t+a+d*i/7,11,92+30*np.sin(np.pi*(.2+.75*i/6)))
                s.cc(p,t+a+d*.99,11,108)
        return t+n
    def dur(s): return s.end
# ---------------------------------------------------------------- samples
def render_sf(P,total,transp=0):
    TPQ=960; SP=TPQ*2; ev=[]; dr=P['bank']==128; c=9 if dr else 0       # 120 bpm: a second is two quarters
    def A(t,o,b): ev.append((max(0,int(round(t*SP))),o,b))
    if not dr: A(0,0,bytes([0xB0|c,0,P['bank']]))
    A(0,1,bytes([0xC0|c,P['prog']])); A(0,2,bytes([0xB0|c,7,110])); A(0,2,bytes([0xB0|c,11,110])); A(0,2,bytes([0xB0|c,91,0])); A(0,2,bytes([0xB0|c,93,0])); A(0,2,bytes([0xB0|c,101,0])); A(0,2,bytes([0xB0|c,100,0])); A(0,2,bytes([0xB0|c,6,12]))
    for t,k,v in P['cc']:
        if k=='b': x=int(max(0,min(16383,8192+v/12*8191))); A(t,3,bytes([0xE0|c,x&127,x>>7]))
        else: A(t,3,bytes([0xB0|c,k,v]))
    # a note of the same pitch that starts again cuts the one before it
    E=sorted(P['ev']); last={}
    for i,(t,d,q,v) in enumerate(E):
        if q in last and E[last[q]][0]+E[last[q]][1]>t-.004: j=last[q]; x=E[j]; E[j]=(x[0],max(.015,t-.006-x[0]),x[2],x[3])
        last[q]=i
    for t,d,q,v in E: A(t,5,bytes([0x90|c,int(q),int(v)])); A(t+d,4,bytes([0x80|c,int(q),0]))
    ev=[e for e in ev if e[0]<total*SP]; A(total,6,bytes([0xB0|c,64,0])); A(total,7,bytes([0xB0|c,120,0]))   # nothing may ring for ever: the renderer would wait for it
    ev.sort(key=lambda e:(e[0],e[1])); o=b'\x00\xff\x51\x03'+(500000).to_bytes(3,'big'); l=0
    for t,_,b in ev:
        x=t-l;l=t;q=[x&127];x>>=7
        while x: q.append(x&127|128);x>>=7
        o+=bytes(reversed(q))+b
    o+=b'\x00\xff\x2f\x00'; T=tempfile.mkdtemp(prefix='rd'); m=T+'/a.mid'; w=T+'/a.wav'
    open(m,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(o))+o)
    subprocess.run(['fluidsynth','-ni','-q','-g','0.4','-r',str(SR),'-O','float','-T','wav','-R','0','-C','0','-o','synth.dynamic-sample-loading=1','-o','synth.midi-bank-select=gs','-o','synth.polyphony=512','-F',w,SF,m],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    x,_=sf.read(w,dtype='float32',always_2d=True); os.remove(m);os.remove(w);os.rmdir(T); n=int(total*SR); y=np.zeros((n,2),np.float32); k=min(n,len(x)); y[:k]=x[:k]; return y
# ---------------------------------------------------------------- synthesisers
@njit(cache=True,fastmath=True)
def _poly(ev,N_,wave,uni,det,spread,fc,fenv,fdec,fsus,res,a,d,su,r,glide,vib,sub,pw,seed):
    L=np.zeros(N_,np.float32);R=np.zeros(N_,np.float32);sr=44100.0;np.random.seed(seed);pf=0.0
    for e in range(ev.shape[0]):
        t0=int(ev[e,0]*sr);ng=int(ev[e,1]*sr);f0=440.0*2.0**((ev[e,2]-69)/12);vel=ev[e,3]/127.0;nr=int(r*sr*5);n=min(N_-t0,ng+nr)
        if n<=0: continue
        ph=np.random.random(uni);lo=np.zeros(4);hi=np.zeros(4);z=np.zeros(8);ps=0.0;env=0.0;stage_s=0.0;dets=np.zeros(uni);pl=np.zeros(uni);pr=np.zeros(uni);g0=pf if glide>0 and pf>0 else f0
        for u in range(uni):
            x=0.0 if uni==1 else 2.0*u/(uni-1)-1.0;dets[u]=2.0**(x*det/1200);pp=(x if u%2==0 else -x)*spread;pl[u]=np.sqrt(.5*(1-pp));pr[u]=np.sqrt(.5*(1+pp))
        norm=1/np.sqrt(uni);rel=1.0;relk=np.exp(-1/(r*sr));ic1l=0.0;ic2l=0.0;ic1r=0.0;ic2r=0.0;lastamp=0.0;gk=1-np.exp(-1/(max(glide,1e-4)*sr));f=g0;g=0.0;k=2-2*res
        for i in range(n):
            t=i/sr
            if i<ng:
                if t<a: env=t/a
                else: env=su+(1-su)*np.exp(-(t-a)/d)
                lastamp=env
            else: lastamp*=relk;env=lastamp
            if i%16==0:
                fe=fsus+(1-fsus)*np.exp(-t/fdec);cf=min(16000.0,max(40.0,fc*2.0**(fenv*fe*(.6+.4*vel))));g=np.tan(np.pi*cf/sr)
            f+=(f0-f)*gk;ff=f*(1+vib*np.sin(6.2832*5.3*t)*min(1.0,max(0.0,(t-.25)/.4)));sl=0.0;srr=0.0
            for u in range(uni):
                dt=ff*dets[u]/sr;p=ph[u]+dt
                if p>=1:p-=1
                ph[u]=p
                if wave==0:
                    y=2*p-1
                    if p<dt: q=p/dt;y-=q+q-q*q-1
                    elif p>1-dt: q=(p-1)/dt;y-=q*q+q+q+1
                elif wave==1:
                    y=1.0 if p<pw else -1.0
                    if p<dt: q=p/dt;y+=q+q-q*q-1
                    elif p>1-dt: q=(p-1)/dt;y+=q*q+q+q+1
                    p2=p-pw+1
                    if p2>=1:p2-=1
                    if p2<dt: q=p2/dt;y-=q+q-q*q-1
                    elif p2>1-dt: q=(p2-1)/dt;y-=q*q+q+q+1
                elif wave==2: y=4*abs(p-.5)-1
                else: y=np.sin(6.28318*p)
                sl+=y*pl[u];srr+=y*pr[u]
            if sub>0:
                ps+=ff*.5/sr
                if ps>=1:ps-=1
                q=np.sin(6.28318*ps)*sub;sl+=q;srr+=q
            sl*=norm;srr*=norm
            a1=1/(1+g*(g+k));a2=g*a1;a3=g*a2
            v3=sl-ic2l;v1=a1*ic1l+a2*v3;v2=ic2l+a2*ic1l+a3*v3;ic1l=2*v1-ic1l;ic2l=2*v2-ic2l;ol=v2
            v3=srr-ic2r;v1=a1*ic1r+a2*v3;v2=ic2r+a2*ic1r+a3*v3;ic1r=2*v1-ic1r;ic2r=2*v2-ic2r;orr=v2
            am=env*vel*vel*.35;L[t0+i]+=ol*am;R[t0+i]+=orr*am
        pf=f0
    return L,R
W={'saw':0,'sq':1,'tri':2,'sin':3}
def poly(wave='saw',uni=1,det=12,spread=.7,fc=800,fenv=2,fdec=.3,fsus=.2,res=.2,a=.005,d=.3,s=.7,r=.15,glide=0,vib=0,sub=0,pw=.5):
    def f(P,total):
        ev=np.array(sorted(P['ev']),np.float64).reshape(-1,4); L,R=_poly(ev,int(total*SR),W[wave],uni,det,spread,fc,fenv,fdec,fsus,res,a,d,s,r,glide,vib,sub,pw,7); return np.stack([L,R],1)
    return f
@njit(cache=True,fastmath=True)
def _fm(ev,N_,ratio,idx,idec,dec,rel,tine):
    o=np.zeros(N_,np.float32);sr=44100.0
    for e in range(ev.shape[0]):
        t0=int(ev[e,0]*sr);ng=int(ev[e,1]*sr);f=440.0*2.0**((ev[e,2]-69)/12);v=ev[e,3]/127.0;n=min(N_-t0,ng+int(rel*sr*5));am=1.0;rk=np.exp(-1/(rel*sr));g=0.0;kd=dec*(440.0/f)**.5
        for i in range(max(0,n)):
            t=i/sr;ix=idx*v*(.25+.75*np.exp(-t/idec))*min(1.0,(500/f)**.5+.2);x=np.sin(6.28318*f*t+ix*np.sin(6.28318*f*ratio*t))+tine*v*np.sin(6.28318*f*14*t)*np.exp(-t/.05)
            if i<ng: g=np.exp(-t/kd)*min(1.0,t/.002)
            else: g*=rk
            o[t0+i]+=x*g*v*v*.4
    return o
def fm(ratio=1,idx=1.6,idec=.5,dec=1.8,rel=.15,tine=.12):
    def f(P,total): x=_fm(np.array(sorted(P['ev']),np.float64).reshape(-1,4),int(total*SR),ratio,idx,idec,dec,rel,tine); return np.stack([x,x],1)
    return f
# drums of a machine: the usual key numbers (36 kick, 38 snare, 39 clap, 42 and 46 hats, 49 crash, 41 45 48 toms, 70 shaker, 37 rim)
def machine(kick='80',snare='gate',tune=0):
    rng=np.random.default_rng(5)
    def tt(d): return np.arange(int(d*SR))/SR
    def nz(d,lo,hi):
        x=rng.standard_normal(int(d*SR)); S=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); S*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6); return np.fft.irfft(S,len(x))*.9
    K={}
    def kick_(p0,p1,pd,ad,cl): t=tt(.6); ph=2*np.pi*np.cumsum(p1+(p0-p1)*np.exp(-t/pd))/SR; return np.tanh(1.6*np.sin(ph)*np.exp(-t/ad))*.8+cl*np.pad(nz(.012,1500,9000)*np.exp(-tt(.012)/.003),(0,len(t)-int(.012*SR)))
    K[36]={'80':kick_(190,49,.035,.16,.35),'house':kick_(230,47,.03,.22,.25),'soft':kick_(120,52,.03,.13,.1),'deep':kick_(150,42,.045,.32,.12)}[kick]
    t=tt(.5)
    if snare=='gate': b=np.sin(2*np.pi*(190+70*np.exp(-t/.02))*t)*np.exp(-t/.09)*.6; w=nz(.5,900,9000)*(np.exp(-t/.05)*.7+.55*(t<.21)*np.exp(-t/.5)); K[38]=np.tanh(1.4*(b+w))
    elif snare=='lofi': b=np.sin(2*np.pi*(175+50*np.exp(-t/.02))*t)*np.exp(-t/.07)*.8; K[38]=np.tanh(1.2*(b+nz(.5,700,6500)*np.exp(-t/.075)*.8))
    else: b=np.sin(2*np.pi*(185+60*np.exp(-t/.015))*t)*np.exp(-t/.06)*.6; K[38]=b+nz(.5,1100,11000)*np.exp(-t/.085)*.75
    c=nz(.35,900,7500);t=tt(.35); K[39]=c*(sum(np.where(t>=o,np.exp(-(t-o)/.006),0) for o in(0,.011,.022))*.7+np.where(t>=.03,np.exp(-(t-.03)/.07),0)*.8)
    def hat(d,dec): t=tt(d); m=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(2340,3520,4130,5390,6170,8210))/6; x=m*.5+rng.standard_normal(len(t))*.5; S=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); S*=1/(1+(7200/np.maximum(f,1))**8); return np.fft.irfft(S,len(x))*np.exp(-t/dec)*1.1
    K[42]=hat(.14,.03);K[44]=K[42]*.8;K[46]=hat(.6,.17);t=tt(2.2);K[49]=nz(2.2,2600,15000)*np.exp(-t/.55)*.8;K[51]=hat(1.2,.3)*.6
    t=tt(.12);K[37]=(np.sin(2*np.pi*1700*t)*.5+nz(.12,1500,6000)*.5)*np.exp(-t/.014);K[70]=nz(.12,5000,13000)*np.minimum(1,t/.02)*np.exp(-t/.035)*.8
    for k,f0 in((41,85),(45,115),(48,150)): t=tt(.6); K[k]=np.tanh(1.3*np.sin(2*np.pi*np.cumsum(f0*(1+.6*np.exp(-t/.05)))/SR)*np.exp(-t/.2))+nz(.6,800,5000)*np.exp(-t/.05)*.18
    PAN={42:.25,46:.25,44:.25,49:-.3,51:.35,70:-.35,41:.4,45:0,48:-.4,37:-.15,39:.08}
    def f(P,total):
        y=np.zeros((int(total*SR)+3*SR,2),np.float32)
        for t,d,q,v in P['ev']:
            x=K[int(q)];i=int(t*SR);p=PAN.get(int(q),0);g=(v/127)**1.6
            if q==42 or q==46: g*=1+rng.uniform(-.08,.08)
            y[i:i+len(x),0]+=(x*g*np.sqrt(.5*(1-p))*1.41).astype(np.float32);y[i:i+len(x),1]+=(x*g*np.sqrt(.5*(1+p))*1.41).astype(np.float32)
        return y[:int(total*SR)]
    return f
# ---------------------------------------------------------------- effects (arrays n x 2)
def eq(x,pts):
    n=len(x); m=sfft.next_fast_len(n+4096); f=np.fft.rfftfreq(m,1/SR); lf=np.log2(np.maximum(f,10)); g=10**(np.interp(lf,[np.log2(p[0]) for p in pts],[p[1] for p in pts])/20); X=np.fft.rfft(x,m,axis=0); return np.fft.irfft(X*g[:,None],m,axis=0)[:n].astype(np.float32)
def hp(f,sl=24): return [(f/4,-sl*2),(f/2,-sl),(f,-3),(f*1.5,0)]
def lp(f,sl=24): return [(f/1.5,0),(f,-3),(f*2,-sl),(f*4,-sl*2)]
def hplp(a,b,sl=18): return hp(a,sl)+lp(b,sl)
@njit(cache=True,fastmath=True)
def _comp(det,thr,ratio,att,rel,knee):
    n=det.shape[0];g=np.zeros(n,np.float32);e=0.0;ka=np.exp(-1/(att*44100));kr=np.exp(-1/(rel*44100))
    for i in range(n):
        x=20*np.log10(det[i]+1e-9)-thr
        y=0.0 if x<-knee else (x+knee)**2/(4*knee) if x<knee else x
        y*=1-1/ratio;k=ka if y>e else kr;e=y+(e-y)*k;g[i]=e
    return g
def comp(x,thr=-18,ratio=3,att=.008,rel=.12,knee=4,make=True):
    d=np.abs(x).max(1).astype(np.float64); g=_comp(d,thr,ratio,att,rel,knee); y=x*(10**(-g/20))[:,None]; return (y*10**(np.percentile(g,90)*.5/20)).astype(np.float32) if make else y.astype(np.float32)
def os_(x,f,k=4): u=signal.resample_poly(x,k,1,axis=0); return signal.resample_poly(f(u),1,k,axis=0)[:len(x)].astype(np.float32)
def sat(x,dr=1.5): p=np.percentile(np.abs(x),99.7)+1e-9; return os_(x/p,lambda u:np.tanh(u*dr)/np.tanh(dr),2)*p
def amp(x,gain=14,mid=3,tone=4300,bright=0,mono=True):
    """a guitar: tight lows, two soft-clipping stages, a closed loudspeaker box"""
    if mono: x=np.repeat(x.mean(1,keepdims=True),2,1)
    x=comp(x/(np.percentile(np.abs(x),99.5)+1e-9)*.5,-24,3,.004,.1,make=False); x=eq(x,[(30,-40),(70,-14),(120,-5),(250,0),(700,mid),(1600,mid+1),(4000,mid),(9000,-6),(16000,-20)])
    y=os_(x,lambda u:np.tanh(1.1*np.tanh(u*gain+.12)+.25*np.tanh(u*gain*2.2))-np.tanh(1.1*np.tanh(.12)),4)
    return eq(y,[(40,-30),(80,-5),(110,2),(200,0),(420,-3.5),(900,-1),(2200,2.5+bright),(3200,3+bright),(tone,0),(tone*1.35,-11),(tone*2,-30),(16000,-55)])
def crunch(x,gain=4): return amp(x,gain,2,5200,1)
def clean(x): return eq(sat(comp(x,-26,2.5),1.3),[(40,-24),(90,-2),(200,1),(500,-1.5),(2500,2.5),(5000,2),(8000,-5),(14000,-18)])
_IR={}
def reverb(x,t60=1.8,pre=.02,damp=5500,lo=250,seed=3,size=1):
    k=(t60,pre,damp,lo,seed)
    if k not in _IR:
        n=int(SR*(t60*1.15+pre)); rng=np.random.default_rng(seed); t=np.arange(n)/SR; ir=np.zeros((n,2))
        for c in range(2):
            for f0,f1,k2 in((lo*.5,500,1.05),(500,1500,1.0),(1500,4000,.8),(4000,9000,.5),(9000,16000,.3)):
                w=rng.standard_normal(n);S=np.fft.rfft(w);f=np.fft.rfftfreq(n,1/SR);S*=((f>=f0)&(f<f1))/(1+(f/damp)**2);ir[:,c]+=np.fft.irfft(S,n)*np.exp(-6.91*t/(t60*k2))
            ir[:,c]*=np.minimum(1,t/.018)
            for j in range(9): q=int(SR*(.006+.045*rng.random())); ir[q,c]+=rng.choice([-1,1])*.9*np.exp(-q/SR*18)*3
        p=int(pre*SR); ir=np.concatenate([np.zeros((p,2)),ir])[:n]; _IR[k]=ir/np.sqrt((ir**2).sum(0).mean())
    ir=_IR[k]; return np.stack([signal.oaconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1).astype(np.float32)
def delay(x,sec,fb=.35,cut=3500,pp=True,n=6):
    y=np.zeros_like(x);m=x.mean(1);cur=np.stack([m,m],1).astype(np.float32);g=1.0
    for i in range(1,n+1):
        d=int(i*sec*SR);cur=eq(cur,[(120,-9),(300,0),(cut,-2),(cut*3,-20)]);g=fb**(i-1)
        if d>=len(x): break
        w=(1,.25) if (i%2 and pp) else (.25,1) if pp else (1,1); y[d:,0]+=cur[:len(x)-d,0]*g*w[0];y[d:,1]+=cur[:len(x)-d,1]*g*w[1]
    return y
def _warp(x,pos): i=np.clip(pos,0,len(x)-2);a=i.astype(np.int64);f=(i-a).astype(np.float32)[:,None];return x[a]*(1-f)+x[a+1]*f
def chorus(x,rate=.6,depth=.0035,base=.011,mix=.5):
    t=np.arange(len(x));o=np.zeros_like(x)
    for c,ph in((0,0),(1,np.pi/2)): pos=t-SR*(base+depth*np.sin(2*np.pi*rate*t/SR+ph)); o[:,c]=_warp(x[:,c:c+1],pos)[:,0]
    return ((1-mix*.4)*x+mix*o).astype(np.float32)
def trem(x,rate=5,dep=.4,pan=True):
    t=np.arange(len(x))/SR;s=np.sin(2*np.pi*rate*t); return np.stack([x[:,0]*(1-dep/2+dep/2*s),x[:,1]*(1-dep/2+(-1 if pan else 1)*dep/2*s)],1).astype(np.float32)
def rotary(x): return chorus(trem(x,6.4,.25),6.4,.0009,.004,.6)
def tape(x,wow=.0011,flut=.00012):
    t=np.arange(len(x))/SR;rng=np.random.default_rng(2);d=wow*(np.sin(2*np.pi*.55*t)+.5*np.sin(2*np.pi*.83*t+1))+flut*np.sin(2*np.pi*6.3*t);return _warp(x,(t-.004-d)*SR).astype(np.float32)
def crackle(n,lv=-46,seed=4):
    rng=np.random.default_rng(seed);x=np.zeros((n,2));k=int(n/SR*7);i=rng.integers(0,n-60,k);a=rng.exponential(1,k)
    for j,q in zip(i,a):
        p=rng.random();w=np.exp(-np.arange(50)/rng.uniform(2,9))*rng.choice([-1,1]);x[j:j+50,0]+=w*q*p;x[j:j+50,1]+=w*q*(1-p)
    h=rng.standard_normal((n,2))*.05;y=eq((x+h).astype(np.float32),[(60,-30),(400,-6),(2500,0),(7000,-3),(12000,-18)]);return y/np.sqrt((y**2).mean())*10**(lv/20)
def duck(n,times,dep=.6,rel=.22):
    g=np.ones(n,np.float32);t=np.arange(int(rel*2.2*SR))/SR;c=1-dep*np.exp(-(t/rel)**1.6*1.8)
    for q in times: i=int(q*SR);k=min(len(c),n-i);g[i:i+k]=np.minimum(g[i:i+k],c[:k]) if k>0 else 1
    return g[:,None]
def widen(x,w): m=x.mean(1,keepdims=True);return m+(x-m)*w
def panf(x,p):
    if not p: return x
    a=(p+1)*np.pi/4; return np.stack([x[:,0]*np.cos(a)*1.41,x[:,1]*np.sin(a)*1.41],1).astype(np.float32)
@njit(cache=True,fastmath=True)
def _lim(d,ceil,look,rel):
    n=len(d);g=np.ones(n,np.float32);kr=np.exp(-1/(rel*44100));m=np.ones(n,np.float32)
    for i in range(n): m[i]=min(1.0,ceil/(d[i]+1e-9))
    # the smallest gain of the window ahead
    q=np.zeros(n,np.int64);h=0;t=0;w=np.ones(n,np.float32)
    for i in range(n):
        while t>h and m[q[t-1]]>=m[i]: t-=1
        q[t]=i;t+=1
        while q[h]<i-look: h+=1
        if i-look>=0: w[i-look]=m[q[h]]
    for i in range(max(0,n-look),n): w[i]=m[i]
    e=1.0
    for i in range(n):
        e=w[i] if w[i]<e else 1-(1-e)*kr if 1-(1-e)*kr<w[i] else w[i];g[i]=e
    s=np.zeros(n,np.float32);a=0.0
    for i in range(n):
        a+=g[i];
        if i>=look: a-=g[i-look]
        s[i]=a/min(i+1,look)
    return s
def limit(x,ceil=.84,look=.004,rel=.09):
    u=np.maximum(np.abs(signal.resample_poly(x,2,1,axis=0)).max(1).reshape(-1,2).max(1),np.abs(x).max(1)); k=int(look*SR); g=_lim(u.astype(np.float64),ceil,k,rel); y=np.zeros_like(x);y[k:]=x[:-k]; return y*g[:,None] if k==0 else (y*np.concatenate([np.ones(0),g])[:,None]).astype(np.float32)
# ---------------------------------------------------------------- the mix
METER=pyln.Meter(SR)
def lufs(x):
    try: v=METER.integrated_loudness(x.astype(np.float64)); return v if np.isfinite(v) else -70
    except Exception: return -70
BANDS=[31.5*2**(i/3) for i in range(28)]
def spect(x):
    f,p=signal.welch(x.mean(1),SR,nperseg=8192); return np.array([10*np.log10(p[(f>=b/2**(1/6))&(f<b*2**(1/6))].sum()+1e-14) for b in BANDS])
TARGET={'pop':[(31,-8),(50,-1),(80,0),(125,-1),(250,-4),(500,-6.5),(1000,-9),(2000,-11.5),(4000,-15),(8000,-20),(12500,-25),(16000,-31)],'rock':[(31,-12),(50,-3),(80,0),(125,-.5),(250,-2.5),(500,-4.5),(1000,-6.5),(2000,-8),(4000,-12),(8000,-18),(12500,-24),(16000,-31)],'soft':[(31,-12),(50,-4),(80,-1),(125,0),(250,-2),(500,-4),(1000,-8),(2000,-13),(4000,-19),(8000,-27),(12500,-35),(16000,-42)],'acou':[(31,-18),(50,-9),(80,-3),(125,-1),(250,0),(500,-1.5),(1000,-4.5),(2000,-8.5),(4000,-14),(8000,-21),(12500,-28),(16000,-35)]}
def match(x,tgt,k=.6,mx=4):
    s=spect(x); lb=np.log2(BANDS); t=np.interp(lb,[np.log2(a) for a,_ in TARGET[tgt]],[b for _,b in TARGET[tgt]]); w=(np.array(BANDS)>55)&(np.array(BANDS)<9000); d=t-s; d-=d[w].mean(); d=np.convolve(np.pad(d,1,mode='edge'),[.25,.5,.25],'valid'); d=np.clip(d*k,-mx,mx); d[~w]=np.clip(d[~w],-mx,1); return eq(x,list(zip(BANDS,d))),d
def build(S,total,rev=(1.8,.02,5500),dlyb=.75,tgt='pop',glue=(-16,2),loud=-15,fade=None,tail=None,post=None,verbose=True,stems=False,kicks=None,mk=.6):
    n=int(total*SR); dry=np.zeros((n,2),np.float32); rs=np.zeros((n,2),np.float32); ds=np.zeros((n,2),np.float32); rep=[]
    if kicks is None: kicks=[t for p in S.P.values() for t,d,q,v in p['ev'] if (p['bank']==128 or p['name'].startswith('dr')) and q in(35,36)]
    for nm,p in S.P.items():
        if p['raw'] is not None: x=p['raw'](n)
        elif not p['ev']: continue
        elif p['syn']: x=p['syn'](p,total)
        else: x=render_sf(p,total)
        x=np.ascontiguousarray(x,dtype=np.float32)
        if p['fx']:
            for f in (p['fx'] if isinstance(p['fx'],(list,tuple)) else [p['fx']]): x=f(x)
        if p['eq']: x=eq(x,p['eq'])
        if p['width']!=1: x=widen(x,p['width'])
        if p['side']: x=x*duck(n,kicks,p['side'])
        L=lufs(x); g=10**((p['lv']-L)/20) if p['gain'] is None else p['gain']; x=panf(x*g,p['pan']); rep.append((nm,round(float(p['lv']),1),round(float(np.abs(x).max()),2)))
        dry+=x; 
        if p['rev']: rs+=x*p['rev']
        if p['dly']: ds+=x*p['dly']
        if stems: sf.write(f'{S.name}_{nm}.wav',x,SR)
    if ds.any(): d=delay(ds,dlyb*60/S.bpm); dry+=d; rs+=d*.3
    w=reverb(eq(rs,[(80,-24),(200,-4),(400,0),(7000,0),(12000,-8)]),*rev) if rs.any() else 0
    x=dry+w
    if post: x=post(x)
    x=eq(x,[(15,-40),(28,-9),(38,0)]); x,d=match(x,tgt,mk); L0=lufs(x); x*=10**((-18-L0)/20); x=comp(x,glue[0],glue[1],.02,.18,6) if glue else x
    for _ in range(3): x=x*10**((loud-lufs(x))/20); x=limit(x)
    f0=int(.01*SR); x[:f0]*=np.linspace(0,1,f0)[:,None]
    if fade: k=int(fade*SR); x[-k:]*=(np.linspace(1,0,k)**1.5)[:,None]
    sf.write(S.name+'.wav',x,SR,subtype='PCM_16')
    if verbose: print(f"{S.name}: {total:.0f}s loud {lufs(x):.1f} peak {20*np.log10(np.abs(x).max()):.1f} crest {20*np.log10(np.abs(x).max()/np.sqrt((x**2).mean())):.1f} eqfix {d.min():.1f}..{d.max():.1f} corr {np.corrcoef(x[:,0],x[:,1])[0,1]:.2f} | "+' '.join(f'{a}:{b}' for a,b,c in rep),flush=True)
    return x
def mp3(name,abr=96,sr=32000): subprocess.run(['lame','--quiet','--abr',str(abr),'--resample',str(sr/1000),'-m','j','-q','0',name+'.wav',name+'.mp3'],check=True); return os.path.getsize(name+'.mp3')

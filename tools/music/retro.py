from sty import *
def under(txt,P,tr=0,lo=3,hi=9,mind=.75):
    """a second voice: the nearest note of the chord a third to a sixth below"""
    L,n=parse(txt,tr);o=[];t=0
    nm=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
    for a,d,q,k in L:
        if a>t+1e-6: o.append(f'r:{a-t}')
        pc=[(x+tr)%12 for x in ch(at(P,a))[1]]; y=max(q); c=[z for z in range(y-hi,y-lo+1) if z%12 in pc]; z=c[-1] if c and d>=mind else None; o.append(f"{nm[z%12]}{z//12-1}:{d}" if z is not None else f'r:{d}'); t=a+d
    return ' '.join(o)
def orch(S,ac=21,acb=0):
    S.part('bn',ac,acb,lv=-16.8,rev=.16,hum=.012,pan=-.06,width=.7); S.part('b2',ac,acb,lv=-22.5,rev=.16,hum=.014,pan=.12); S.part('lh',23,lv=-24,rev=.1,pan=-.25,hum=.008); S.part('ba',32,lv=-20,rev=.08,hum=.008); S.part('gt',24,lv=-23,rev=.14,pan=.35,hum=.012)
    S.part('vn',40,lv=-19.5,rev=.35,pan=.2,hum=.014); S.part('st',48,lv=-24,rev=.4); S.part('cl',71,lv=-20,rev=.28,pan=-.3,hum=.012); S.part('md',25,16,lv=-20,rev=.18,pan=.3,hum=.007); S.part('vc',42,lv=-22,rev=.3,pan=-.15); S.part('dr',kit=40,lv=-25,rev=.12); S.part('gl',9,lv=-27,rev=.4,pan=.4)
def oom(S,t,P,v=78,g=True,lh=True,d=.38,vc=None,bar=3,drm=True,bv=1):
    a1=vc or V(55,69,3); a2=V(52,67,4)
    for i,(a,l,x) in enumerate(P):
        for m in range(int(round(l/bar))):
            b=near(ch(x)[2],40); f=near(fifth(x),b-5); f=f if f>=33 else f+12; T=t+a+m*bar; odd=(int(round((a+m*bar)/bar))%2)==1 and m>0
            S.n('ba',T,bar*.5,f if odd else b,v*1.1*bv)
            if lh:
                for y in a1(x): [S.n('lh',T+k,d,y,v*(1 if k==1 else .9)) for k in range(1,bar)]
            if g:
                for j,y in enumerate(a2(x)): [S.n('gt',T+k+j*.012,.7,y,v*.9*(1 if k==1 else .92)) for k in range(1,bar)]
            if drm: S.n('dr',T,.2,36,v*.7); [S.n('dr',T+k,.2,38,v*(.72 if k==1 else .6)) for k in range(1,bar)]
def trem_(S,p,t,txt,v=84,tr=0,st=1/6):   # the tremolo of a domra
    L,n=parse(txt,tr)
    for a,d,q,k in L:
        m=max(1,int(round(d/st))) if d>=.9 else 1
        for j in range(m): [S.n(p,t+a+j*d/m,d/m*.95,y,v*k*(1 if j%2==0 else .82)*(.86+.2*np.sin(np.pi*j/max(1,m-1)))) for y in q]
def up(P,k):
    nm=['C','Db','D','Eb','E','F','F#','G','Ab','A','Bb','B']; o=[]
    for a,d,c in P:
        m=re.match(r'([A-G](?:#|b)?)(.*)$',c); rest=m[2]
        if '/' in rest: q,b=rest.split('/'); rest=q+'/'+nm[(nt(b+'0')+k)%12]
        o.append((a,d,nm[(nt(m[1]+'0')+k)%12]+rest))
    return o
def fin(S,t,rit=True,**k): build(S,S.T(t)+2.2,(1.9,.02,5200),.75,'acou',fade=k.pop('fade',1.5),loud=-15.5,mk=.5,**k)
def opera():
    S=Song('opera',172,31); orch(S); E8=3
    A=prog('Am|Am|Dm|Dm|E7|E7|Am|Am|Am|A7|Dm|Dm|Am|E7|Am|Am',3); B=prog('C|C|G7|G7|G7|G7|C|C|F|F|C|A7|Dm|E7|Am|E7',3)
    MA='E5:2 D#5:1 E5:2 C5:1 F5:2 E5:1 D5:3 D5:2 C#5:1 D5:2 B4:1 E5:2 D5:1 C5:3 C5:1 E5:1 A5:1 G5:2 E5:1 F5:2 E5:1 D5:2 A4:1 C5:2 B4:1 E5:1 D5:1 B4:1 A4:3 A4:2 r:1'
    MB='G5:2 E5:1 C5:1 E5:1 G5:1 F5:2 D5:1 B4:3 F5:2 D5:1 B4:1 D5:1 F5:1 E5:2 D#5:1 E5:3 A5:2 F5:1 C5:1 F5:1 A5:1 G5:2 E5:1 C#5:1 E5:1 G5:1 F5:2 D5:1 B4:1 D5:1 G#5:1 A5:3 B5:1 G#5:1 E5:1'
    CV='A3:3 C4:3 D4:3 F4:3 E4:3 G#3:3 A3:3 C4:3 E4:3 C#4:3 D4:3 F4:3 E4:3 D4:3 C4:2 B3:1 A3:3'; CB='E4:3 G4:3 D4:3 G4:3 B3:3 D4:3 C4:3 E4:3 C4:3 A3:3 E4:3 C#4:3 D4:3 E4:3 C4:3 D4:3'
    oom(S,0,prog('Am|Dm|E7|Am',3),70); S.mel('bn',0,'r:3 A4:1 D5:1 F5:1 E5:1 D5:1 B4:1 A4:3',76); t=12
    oom(S,t,A,76); S.mel('bn',t,MA,88); S.mel('bn',t,under(MA,A),66); t+=48
    oom(S,t,B,80); S.mel('bn',t,MB,92); S.mel('bn',t,under(MB,B),70); S.mel('vc',t,CB,74,expr=True); t+=48
    oom(S,t,A,74,lh=False); S.mel('vn',t,MA,88,expr=True); S.mel('cl',t,CV,76,tr=12,expr=True); pads(S,'st',t,A,V(55,72,3),54); t+=48
    oom(S,t,B,84); S.mel('bn',t,MB,92); trem_(S,'md',t,MB,78,tr=0); S.mel('vn',t,CB,80,tr=12,expr=True); pads(S,'st',t,B,V(55,74,3),62); t+=48
    A2=up(A,2); oom(S,t,A2,88); S.mel('bn',t,MA,98,tr=2); S.mel('bn',t,under(MA,A,),76,tr=2); S.mel('vn',t,MA,88,tr=14,expr=True); S.mel('vc',t,CV,84,tr=2,expr=True); pads(S,'st',t,A2,V(57,76,3),70); S.mel('gl',t,'r:42 F#6:1 E6:1 C#6:1 B5:3',70); t+=48
    S.mel('bn',t,'B4+D5+F#5+B5:2',92,tr=0); S.n('ba',t,2,35,90); S.n('gt',t,2,59,80); S.n('st',t,2,59,70); t+=2; fin(S,t)
def katok():
    S=Song('katok',186,32); orch(S,21,8); S.part('tr',56,lv=-19,rev=.3,pan=.15); S.part('tb',58,lv=-20.5,rev=.15); S.part('hn',60,lv=-23,rev=.3,pan=-.3); S.part('sb',syn=sleigh(),lv=-29,rev=.2,pan=.3)
    A=prog('C|C|F|C|G7|G7|C|C|C|C|F|A7|Dm|G7|C|C',3); B=prog('G|G|D7|D7|D7|D7|G|G|G|G7|C|Cm|G|D7|G|G7',3)
    MA='G4:1 C5:1 E5:1 G5:2 E5:1 A5:2 F5:1 G5:3 F5:2 D5:1 B4:2 G4:1 E5:2 D5:1 C5:3 G4:1 C5:1 E5:1 G5:2 E5:1 A5:2 C6:1 A5:2 G5:1 F5:1 A5:1 F5:1 D5:1 F5:1 B4:1 C5:3 C5:2 r:1'
    MB='D5:1 B5:2 A5:1 G5:2 F#5:1 A5:2 F#5:3 C6:1 A5:2 G5:1 F#5:2 A5:1 G5:2 B5:3 D5:1 B5:2 B5:1 D6:2 C6:1 B5:1 A5:1 G5:1 Eb5:2 D5:1 G5:1 B5:1 A5:1 C5:1 F#5:1 G5:3 F5:3'
    SB='x.x.x.'
    def bell(t,bars):
        for b in range(bars): [S.n('sb',t+b*3+k,.2,70,(96,70,70)[k]) for k in range(3)]
    oom(S,0,prog('C|G7|C|G7',3),74); S.mel('gl',0,'C6:1 E6:1 G6:1 F6:1 D6:1 B5:1 C6:1 E6:1 G6:1 B5:3',74); bell(0,4); t=12
    oom(S,t,A,82); S.mel('bn',t,MA,92); S.mel('bn',t,under(MA,A),72); bell(t,16); t+=48
    oom(S,t,A,84); S.mel('cl',t,MA,86,tr=0); S.mel('gl',t,MA,62,tr=12); pads(S,'hn',t,A,V(55,70,3),60); t+=48
    oom(S,t,B,90); S.mel('tr',t,MB,92); S.mel('bn',t,MB,80); S.mel('bn',t,under(MB,B),66); S.mel('hn',t,'B3:3 D4:3 C4:3 D4:3 F#4:3 D4:3 B3:3 D4:3 D4:3 F4:3 E4:3 Eb4:3 D4:3 C4:3 B3:3 B3:3',76); bell(t,16); t+=48
    oom(S,t,A,76,lh=False); S.mel('vn',t,MA,88,tr=0,expr=True); S.mel('cl',t,'E5:3 C5:3 C5:3 E5:3 D5:3 F5:3 E5:1 G5:1 E5:1 C5:3 E5:3 C5:3 C5:3 C#5:3 D5:3 B4:3 C5:1 E5:1 G5:1 E5:3',66); pads(S,'st',t,A,V(55,72,3),58); t+=48
    oom(S,t,B,92); S.mel('tr',t,MB,96); S.mel('bn',t,MB,84); S.mel('bn',t,under(MB,B),70); pads(S,'hn',t,B,V(55,70,3),70); bell(t,16); t+=48
    oom(S,t,A,96); S.mel('bn',t,MA,98); S.mel('bn',t,under(MA,A),78); S.mel('vn',t,MA,86,tr=12,expr=True); S.mel('tr',t,under(MA,A),74); S.mel('gl',t,MA,66,tr=12); pads(S,'hn',t,A,V(55,70,3),72); bell(t,16); t+=48
    S.mel('bn',t,'C5+E5+G5+C6:1 r:1 r:1 C5+E5+G5+C6:2',98); S.mel('tr',t,'G5:1 r:2 C6:2',90); S.n('ba',t,1,36,94);S.n('ba',t+3,2,36,94); pads(S,'hn',t,[(0,.9,'C'),(3,2,'C')],V(55,70,3),76); t+=5; fin(S,t)
def sleigh():
    rng=np.random.default_rng(8);t=np.arange(int(.3*SR))/SR;x=sum(np.sin(2*np.pi*f*t+rng.random()*6)*np.exp(-t/d) for f,d in((4310,.05),(5240,.06),(6120,.05),(7030,.04),(8350,.04),(3650,.03)))*.18;x=x*(1+.5*np.sin(2*np.pi*31*t))
    def f(P,total):
        y=np.zeros((int(total*SR)+SR,2),np.float32)
        for a,d,q,v in P['ev']: i=int(a*SR);y[i:i+len(x)]+=(x*(v/127)**1.4)[:,None]
        return y[:int(total*SR)]
    return f
def perron():   # tango
    S=Song('perron',118,33); orch(S,23); S.part('pn',0,lv=-20,rev=.16,pan=.2,hum=.01); S.part('cb',32,lv=-19,rev=.08)
    A=prog('Dm|Dm|A7|A7|A7|A7|Dm|Dm|D7|D7|Gm|Gm|Dm|A7|Dm|A7'); B=prog('D|D|A7|A7|Em|A7|D|D|D|D7|G|Gm|D|A7|D|A7')
    MA='r:1 A4:.5 D5:.5 F5:1 E5:.5 D5:.5 A5:3 G5:.5 F5:.5 E5:1.5 F5:.5 G5:1 Bb5:1 A5:3 r:1 r:1 E5:.5 G5:.5 C#6:1 Bb5:.5 A5:.5 G5:2 F5:1 E5:1 F5:1.5 E5:.5 D5:1 C#5:1 D5:3 r:1 r:1 D5:.5 F#5:.5 A5:1 C6:1 C6:1.5 Bb5:.5 A5:1 F#5:1 G5:1.5 A5:.5 Bb5:1 D6:1 D6:2 Bb5:1 G5:1 F5:1 A5:1 D5:1 F5:1 E5:1.5 G5:.5 C#5:1 E5:1 D5:3 A4:1 C#5:1 E5:1 A4:2'
    MB='F#5:2 E5:.5 D5:.5 A4:1 B4:1 D5:1 F#5:2 E5:2 C#5:.5 B4:.5 A4:1 G5:1 E5:1 C#5:2 G5:2 F#5:.5 E5:.5 B4:1 C#5:1 E5:1 A5:2 F#5:2 E5:1 D5:1 F#5:3 r:1 A5:2 F#5:.5 E5:.5 D5:1 C5:1 D5:1 F#5:1 A5:1 B5:2 A5:1 G5:1 Bb5:2 A5:1 G5:1 F#5:1.5 E5:.5 D5:1 A4:1 C#5:1 E5:1 G5:1 E5:1 D5:3 r:1 C#5:1 E5:1 A4:2'
    def tango(t,P,v=86,st=True):
        vc=V(52,69,4)
        for a,d,x in P:
            b=near(ch(x)[2],38); f=near(fifth(x),b+5)
            for k,w in((0,1),(1.5,.8),(2,.95),(3,.9)): S.n('cb',t+a+k,.5,b if k!=3 else f,v*w)
            q=vc(x)
            for k,w in((0,1),(1,.72),(2,.9),(3,.8),(3.5,.62)): [S.n('pn',t+a+k,.28,y,v*w) for y in q]; [S.n('lh',t+a+k,.24,y,v*w*.9) for y in q[:3]]
    tango(0,prog('Dm|Gm|A7|Dm')); S.mel('vn',0,'D5:2 A5:1.5 G#5:.5 G5:2 Bb5:2 A5:1 G5:1 E5:1 C#5:1 D5:4',80,expr=True); t=16
    tango(t,A); S.mel('bn',t,MA,92,leg=.9); S.mel('vc',t,'D3:4 A3:4 G3:4 E3:4 C#3:4 E3:4 D3:4 F3:4 F#3:4 A3:4 G3:4 Bb3:4 A3:4 G3:4 F3:4 E3:4',72,expr=True); t+=64
    tango(t,B,82); S.mel('vn',t,MB,90,expr=True); S.mel('cl',t,under(MB,B),66); pads(S,'st',t,B,V(55,74,3),58); t+=64
    tango(t,A[:8]+[(a,d,c) for a,d,c in A[8:]],92); S.mel('bn',t,MA,98,leg=.88); S.mel('bn',t,under(MA,A),76,leg=.88); S.mel('vn',t,'r:4 D6:2 C6:1 Bb5:1 A5:4 G5:4 E5:4 G5:4 F5:4 A5:4 A5:4 F#5:4 G5:4 Bb5:4 A5:4 G5:4 F5:4 E5:4',74,expr=True); pads(S,'st',t,A,V(55,74,3),62); t+=64
    tango(t,prog('Dm|Gm|A7|Dm'),94); S.mel('bn',t,'D5+F5+A5:2 A5:1.5 G#5:.5 G5+Bb5:2 D6:2 C#6:1 Bb5:1 A5:.5 G5:.5 E5:.5 C#5:.5 D5:2 r:2',98); t+=16
    for p,L in(('bn',(69,74,77)),('pn',(50,57,62,65)),('cb',(38,))): [S.n(p,t-.0,.4,y,100) for y in((69,73,76) if p=='bn' else (45,55,61,64) if p=='pn' else (33,))]; [S.n(p,t+1,.45,y,108) for y in L]
    t+=2; fin(S,t)
def bor():
    S=Song('bor',126,34); orch(S); S.part('fl',73,lv=-18.5,rev=.4,pan=.1,hum=.014); S.part('hp',46,lv=-21,rev=.35,pan=-.35)
    A=prog('G|D/F#|Em|Bm|C|G|Am|D7|G|D/F#|Em|Bm|C|D7|G|G',3); B=prog('Em|Em|Am|Am|D7|D7|G|G|C|C|G|Em|Am|D7|G|D7',3)
    MA='D5:2 G5:1 F#5:2 D5:1 E5:2 G5:1 D5:3 C5:2 E5:1 D5:2 B4:1 C5:2 B4:1 A4:3 D5:2 G5:1 A5:2 F#5:1 G5:2 B5:1 F#5:3 E5:2 G5:1 F#5:1 E5:1 D5:1 G5:3 G5:2 r:1'
    MB='B5:2 A5:1 G5:2 E5:1 C6:2 B5:1 A5:3 A5:2 G5:1 F#5:2 D5:1 B5:2 A5:1 G5:3 E5:2 G5:1 C6:2 G5:1 B5:2 G5:1 E5:3 C5:1 E5:1 A5:1 F#5:1 A5:1 D5:1 G5:3 A5:1 F#5:1 D5:1'
    def ar(t,P,p='gt',v=72):
        vc=V(55,72,3)
        for a,d,x in P:
            b=near(ch(x)[2],43); T=vc(x); [S.n(p,t+a+k*.5,1.0,y,v*(1.05 if k==0 else .85)) for k,y in enumerate((b,T[0],T[1],T[2],T[1],T[0]))]; S.n('ba',t+a,2.5,near(ch(x)[2],36),v*.9)
    S.P['gt']['lv']=-19.5; ar(0,prog('G|C|G|D7',3),v=64); t=12
    ar(t,A); S.mel('fl',t,MA,82,expr=True); t+=48
    ar(t,A); S.mel('bn',t,MA,80); S.mel('bn',t,under(MA,A),60); S.mel('fl',t,'r:9 B5:1 A5:1 F#5:1 r:9 E5:1 F#5:1 A5:1 r:9 D6:1 C#6:1 B5:1 r:6 D6:3 B5:3',66); S.mel('vc',t,'B3:3 A3:3 G3:3 F#3:3 E3:3 G3:3 A3:3 C4:3 B3:3 A3:3 G3:3 F#3:3 G3:3 C4:3 B3:3 B3:3',70,expr=True); t+=48
    ar(t,B); ar(t,B,'hp',60); S.mel('vn',t,MB,86,expr=True); S.mel('cl',t,under(MB,B),66); pads(S,'st',t,B,V(55,74,3),58); t+=48
    oom(S,t,A,70); S.mel('bn',t,MA,86); S.mel('bn',t,under(MA,A),66); S.mel('fl',t,MA,74,tr=12,expr=True); S.mel('vc',t,'B3:3 A3:3 G3:3 F#3:3 E3:3 G3:3 A3:3 C4:3 B3:3 A3:3 G3:3 F#3:3 G3:3 C4:3 B3:3 B3:3',74,expr=True); pads(S,'st',t,A,V(55,74,3),60); t+=48
    ar(t,prog('C|D7|G|G',3),v=62); S.mel('fl',t,'E5:2 G5:1 F#5:1 E5:1 D5:1 G5:6',72,expr=True); t+=12; fin(S,t,fade=2)
def pismo():   # a foxtrot of the thirties
    S=Song('pismo',176,35,swing=.22,sub=.5); orch(S); S.part('tb',58,lv=-19.5,rev=.1); S.part('bj',105,lv=-22.5,rev=.12,pan=.35); S.part('mt',59,lv=-18.5,rev=.22,pan=.1); S.part('pn',0,lv=-21,rev=.15,pan=-.3); S.part('tn',57,lv=-21,rev=.25,pan=-.2); S.P['dr']['lv']=-22; S.P['dr']['prog']=32; S.P['cl']['lv']=-18
    A=prog('Gm|Gm|D7|D7|D7|D7|Gm|Gm|G7|G7|Cm|Cm|Gm|D7|Gm|D7'); A2=prog('Gm|Gm|D7|D7|D7|D7|Gm|Gm|G7|G7|Cm|Cm|Gm|D7|Gm|Gm'); B=prog('Bb|Bb|F7|F7|F7|F7|Bb|Bb|Eb|Ebm|Bb|G7|C7|F7|Bb|D7')
    MA='D5:1 Bb4:1 G4:1 Bb4:1 D5:3 C#5:1 D5:1 C5:1 A4:1 F#4:1 C5:4 C5:1 A4:1 F#4:1 A4:1 C5:2 Eb5:1 D5:1 Bb4:3 A4:1 G4:3 r:1 B4:1 D5:1 F5:1 G5:1 F5:2 Eb5:1 D5:1 Eb5:3 D5:1 C5:3 r:1 Bb4:1 D5:1 G5:1 Bb5:1 A5:1.5 F#5:.5 D5:1 C5:1 Bb4:1 A4:1 G4:2 r:4'
    MB='F5:1.5 D5:.5 Bb4:1 D5:1 F5:3 G5:1 Eb5:1.5 C5:.5 A4:1 C5:1 Eb5:3 F5:1 A4:1 C5:1 Eb5:1 G5:1 F5:2 Eb5:1 C5:1 D5:3 C#5:1 D5:3 r:1 G5:1.5 Eb5:.5 Bb4:1 Eb5:1 Gb5:2 Eb5:1 Gb5:1 F5:1.5 D5:.5 Bb4:1 D5:1 B4:1 D5:1 F5:1 Ab5:1 G5:1 E5:1 C5:1 E5:1 Eb5:1 C5:1 A4:1 F5:1 Bb4:2 D5:1 F5:1 F#5:1 D5:1 A4:2'
    def rh(t,P,v=84):
        for a,d,x in P: b=near(ch(x)[2],36); f=near(fifth(x),b-5); f=f if f>=29 else f+12; S.n('tb',t+a,.8,b,v);S.n('tb',t+a+2,.8,f,v*.92)
        stab(S,'bj',t,P,V(55,70,4),'x.x.X.x.',v*.9,.5,.3,.012); stab(S,'pn',t,P,V(52,67,3),'..X...X.',v*.8,.5,.35)
        for b in range(int(plen(P)/4)):
            T=t+b*4; [S.n('dr',T+k,.2,51,70 if k%2 else 82) for k in range(4)]; S.n('dr',T+1.5,.2,51,54);S.n('dr',T+3.5,.2,51,58); [S.n('dr',T+k,.2,44,70) for k in(1,3)]; S.n('dr',T,.2,36,70);S.n('dr',T+2,.2,36,60); b%8==7 and [S.n('dr',T+2+k*.5,.2,38,60+k*10) for k in range(4)]
    rh(0,prog('Gm|Cm|D7|Gm')); S.mel('cl',0,'D5:1 G5:1 Bb5:1 D6:1 C6:2 Eb5:2 D5:.5 F#5:.5 A5:.5 C6:.5 Eb6:1 D6:.5 C6:.5 Bb5:2 r:2',86); t=16
    rh(t,A); S.mel('cl',t,MA,90); S.mel('tn',t,'G3:4 Bb3:4 A3:4 F#3:4 A3:4 C4:4 Bb3:4 G3:4 B3:4 D4:4 C4:4 G3:4 Bb3:4 A3:4 G3:4 F#3:4',70,tr=0); t+=64
    rh(t,B,88); S.mel('mt',t,MB,94); S.mel('cl',t,'r:6 Bb5:1 A5:1 r:6 A5:1 G5:1 r:6 A5:1 C6:1 r:4 F5:.5 G5:.5 A5:.5 Bb5:.5 D6:1 r:1 r:6 Bb5:1 Gb5:1 r:6 F5:1 G5:1 r:6 Bb5:1 G5:1 r:6 D6:1 C6:1',72); t+=64
    rh(t,A2,92); S.mel('bn',t,MA,90); S.mel('bn',t,under(MA,A),70); S.mel('vn',t,MA,78,tr=12,expr=True); S.mel('mt',t,'r:6 D5:1 G4:1 r:6 A4:1 D5:1 r:6 A4:1 F#4:1 r:4 G4:1 Bb4:1 D5:2 r:6 B4:1 G4:1 r:6 C5:1 Eb5:1 r:6 D5:1 C5:1 r:8',72); t+=64
    rh(t,prog('Cm|D7|Gm|Gm'),90); S.mel('cl',t,'Eb5:1 G5:1 C6:1 Eb6:1 D6:1 C6:1 A5:1 F#5:1 G5:2 r:2',94); S.mel('mt',t,'C5:2 Eb5:2 D5:2 C5:2 Bb4:2 r:2',84); t+=12
    for p,L in(('cl',(79,)),('mt',(70,)),('tb',(31,)),('bj',(62,67,70)),('pn',(55,58,62))): [S.n(p,t,.3,y,104) for y in L];
    t+=1; S.end=0; fin(S,t)
def tram():   # a polka
    S=Song('tram',228,36); orch(S,21,8); S.part('tb',58,lv=-19.5,rev=.1); S.part('xy',13,lv=-22,rev=.2,pan=.35); S.part('pc',72,lv=-22,rev=.25,pan=-.2); S.part('be',113,lv=-28,rev=.25,pan=.2); S.P['dr']['lv']=-22.5; S.P['dr']['prog']=0
    A=prog('F|F|C7|C7|C7|C7|F|F|F|F7|Bb|Bb|F|C7|F|F'); B=prog('Dm|Dm|A7|A7|A7|A7|Dm|Dm|Bb|Bb|F|D7|Gm|C7|F|C7')
    MA='C5:.5 F5:.5 A5:.5 F5:.5 C6:1 A5:1 G5:.5 F5:.5 E5:.5 F5:.5 A5:1 F5:1 E5:.5 G5:.5 Bb5:.5 G5:.5 C6:1 Bb5:1 A5:.5 G5:.5 F#5:.5 G5:.5 Bb5:1 G5:1 E5:.5 G5:.5 C6:.5 Bb5:.5 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 E5:.5 F5:.5 G5:.5 A5:.5 Bb5:.5 G5:.5 E5:.5 F5:1 A5:1 C6:1 A5:1 F5:2 r:2 C5:.5 F5:.5 A5:.5 F5:.5 C6:1 A5:1 Eb6:1.5 D6:.5 C6:1 A5:1 Bb5:.5 A5:.5 Bb5:.5 C6:.5 D6:1 Bb5:1 G5:.5 A5:.5 Bb5:.5 G5:.5 D5:2 C5:.5 F5:.5 A5:.5 C6:.5 D6:.5 C6:.5 A5:.5 F5:.5 E5:.5 G5:.5 Bb5:.5 D6:.5 C6:.5 Bb5:.5 G5:.5 E5:.5 F5:1 A5:1 F5:1 r:1 F5:1 r:3'
    MB='D5:1 F5:1 A5:1 F5:1 D6:1.5 C#6:.5 D6:1 A5:1 G5:1 E5:1 C#5:1 E5:1 A5:3 r:1 A5:1 G5:1 E5:1 C#5:1 Bb5:1.5 A5:.5 G5:1 E5:1 F5:1 A5:1 D5:1 F5:1 D5:3 r:1 D5:1 F5:1 Bb5:1 D6:1 F6:1.5 D6:.5 Bb5:2 C6:1 A5:1 F5:1 A5:1 F#5:1 A5:1 C6:1 D6:1 Bb5:1 G5:1 D5:1 G5:1 E5:1 G5:1 Bb5:1 C6:1 A5:1 F5:1 C5:1 F5:1 G5:1 E5:1 C5:2'
    def rh(t,P,v=88):
        for a,d,x in P: b=near(ch(x)[2],36); f=near(fifth(x),b-5); f=f if f>=29 else f+12; S.n('tb',t+a,.7,b,v);S.n('tb',t+a+2,.7,f,v*.92); S.n('ba',t+a,.9,b,v*.8);S.n('ba',t+a+2,.9,f,v*.75)
        stab(S,'lh',t,P,V(55,70,3),'..X...X.',v*.9,.5,.3); stab(S,'gt',t,P,V(55,70,4),'..X...X.',v*.9,.5,.35,.01)
        for b in range(int(plen(P)/4)): T=t+b*4; S.n('dr',T,.2,36,74);S.n('dr',T+2,.2,36,66); [S.n('dr',T+k,.2,38,60) for k in(1,3)]; S.n('dr',T+3.5,.1,38,40); [S.n('dr',T+k,.1,42,48) for k in(1,3)]
    S.mel('be',0,'A5:.5 A5:.5 A5:1 r:2 A5:.5 A5:.5 A5:1 r:2',90); rh(8,prog('F|C7')); S.mel('bn',8,'C5:.5 D5:.5 E5:.5 F5:.5 G5:.5 A5:.5 Bb5:.5 B5:.5 C6:1 C5:1 C5:1 r:1',90); t=16
    rh(t,A); S.mel('bn',t,MA,96,leg=.85); t+=64; rh(t,B,92); S.mel('bn',t,MB,96,leg=.88); S.mel('bn',t,under(MB,B),76,leg=.85); S.mel('cl',t,'D4:4 F4:4 E4:4 C#4:4 E4:4 G4:4 F4:4 D4:4 D4:4 F4:4 F4:4 F#4:4 G4:4 E4:4 F4:4 E4:4',70,tr=12); t+=64
    rh(t,A,92); S.mel('xy',t,MA,92); S.mel('pc',t,MA,80); S.mel('bn',t,under(MA,A,mind=.9),72,leg=.5); t+=64
    G=up(A,2); S.mel('be',t-2,'B5:.5 B5:.5 B5:1',92); rh(t,G,98); S.mel('bn',t,MA,102,tr=2,leg=.85); S.mel('bn',t,under(MA,A,mind=.9),80,tr=2,leg=.6); S.mel('vn',t,MA,80,tr=2); S.mel('xy',t,MA,84,tr=2); t+=64; fin(S,t-2)
def kalinka():   # the famous refrain, faster each time; the verses between are made for the game
    tm=[(0,76),(16,84),(32,100),(64,104),(80,128),(112,150),(144,176),(176,204),(208,216),(216,120)]
    S=Song('kalinka',120,37,tempo=tm); orch(S); S.part('ch',52,lv=-19.5,rev=.4); S.part('bl',25,16,lv=-20.5,rev=.14,pan=-.3,hum=.006); S.part('cb',32,lv=-19,rev=.06); S.part('tm',syn=machine('80','tight'),lv=-27,pan=.3,rev=.15); S.P['md']['lv']=-18.5
    R=prog('E7|E7|E7|Am|E7|E7|E7|Am',4); MR='E5:1 D5:1 B4:.5 C5:.5 D5:1 B4:.5 C5:.5 D5:1 C5:.5 B4:.5 A4:1 E4:1 E5:1 D5:1 B4:.5 C5:.5 D5:1 B4:.5 C5:.5 D5:1 C5:.5 B4:.5 A4:2'.split()
    M0='r:3 E5:1 D5:2 B4:1 C5:1 D5:2 B4:1 C5:1 D5:2 C5:1 B4:1 A4:2 E4:1 E5:1 D5:2 B4:1 C5:1 D5:2 B4:1 C5:1 D5:2 C5:1 B4:1 A4:4'   # an upbeat bar, then four and four
    P0=prog('Am|E7no5|E7no5|E7|Am|E7no5|E7no5|E7|Am')
    VS='A4:1.5 C5:.5 E5:2 F5:1 E5:1 D5:2 D5:1.5 C5:.5 B4:1 D5:1 C5:1 B4:1 A4:2 A4:1.5 C5:.5 E5:2 G5:1 F5:1 E5:1 D5:1 C5:1 E5:1 B4:1 G#4:1 A4:4'; PV=prog('Am|Dm|E7|Am|Am|Dm|E7|Am')
    def rh(t,P,v=84,st='two'):
        bass(S,'cb',t,P,'two',38,v); stab(S,'gt',t,P,V(55,70,4),'..x...x.',v*.85,.5,.4,.01); stab(S,'lh',t,P,V(55,69,3),'..x...x.',v*.8,.5,.3)
    # slow choir
    S.mel('ch',-0,'E4+A4:4',60); pads(S,'st',0,P0[:1],V(52,69,3),50); MM=lambda p,t,v,tr=0,leg=.96:S.mel(p,t,M0.replace('r:3 ','r:3 '),v,tr=tr,leg=leg)
    t=-0; S.mel('ch',0,'r:3 E4:1 D4+G#4:2 B3+G#4:1 C4+A4:1 D4+B4:2 B3+G#4:1 C4+A4:1',66) if 0 else None
    def ref(t,ps,v): [S.mel(p,t,M0.split(' ',2)[2] if False else ' '.join(M0.split()[1:]) ,v*w,tr=tr,leg=lg) for p,w,tr,lg in ps]   # from the upbeat
    # first time: 9 bars, upbeat on the fourth beat of the first
    t=0; ref(t+3,[('bn',.95,0,.97),('ch',.8,0,.98),('ch',.7,-12,.98)],84); pads(S,'st',t+4,P0[1:] and [(a-4,d,c) for a,d,c in P0[1:]],V(52,69,3),56); bass(S,'cb',t+4,[(a-4,d,c) for a,d,c in P0[1:]],'hold',38,70); t=36
    Q=[(a-4,d,c) for a,d,c in P0[1:]]
    S.mel('vn',t,VS,84,expr=True); pads(S,'st',t,PV,V(52,69,3),58); stab(S,'gt',t,PV,V(52,69,4),'x.x.x.x.',64,.5,.5,.02); bass(S,'cb',t,PV,'half',38,74); S.mel('cl',t,under(VS,PV),62,expr=True); t+=32
    def full(t,lev,ps):
        rh(t,Q,lev); ref(t-1,ps,lev+10); n=8
        for b in range(n): [S.n('tm',t+b*4+k,.1,39 if k%2 else 70,80) for k in range(4)]; [S.n('dr',t+b*4+k*.5,.1,70,44) for k in range(8)]
    full(t,80,[('bn',1,0,.9),('md',.9,0,.95)]); t+=32
    rh(t,PV,84); trem_(S,'md',t,VS,84); S.mel('bn',t,under(VS,PV),68); t+=32
    full(t,90,[('bn',1,0,.85),('bl',.95,0,.9),('vn',.8,12,.9)]); pads(S,'ch',t,Q,V(55,72,3),60); t+=32
    full(t,98,[('bn',1.02,0,.8),('md',.95,0,.9),('vn',.85,12,.85),('ch',.8,0,.8)]); t+=32
    full(t,106,[('bn',1.02,0,.75),('md',.98,0,.9),('bl',.9,12,.9),('vn',.9,12,.8),('ch',.86,0,.75)]); t+=32
    for p,L in(('bn',(69,72,76,81)),('ch',(57,64,69)),('cb',(33,)),('gt',(52,57,60,64)),('md',(81,))): [S.n(p,t,.5,y,110) for y in L]
    t+=1.5; print('beats',t); fin(S,t)
ALL=dict(opera=opera,katok=katok,perron=perron,bor=bor,pismo=pismo,tram=tram,kalinka=kalinka)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

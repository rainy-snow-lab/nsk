from sty import *
def lo(x,cut=6500): return eq(tape(sat(x,1.25)),[(40,-12),(70,0),(cut,-1.5),(cut*1.6,-9),(cut*2.4,-24)])
K1={36:'X......x..x.....',38:'....X.......X...',42:'x.xox.xox.xox.xo'};K2={36:'X..x......x..o..',38:'....X..o....X...',42:'xoxox.xoxoxox.xo'};K3={36:'X.........x.....',38:'....X.......X..o',42:'x.x.x.x.x.x.x.x.',46:'..............o.'}
def base(S,kick='soft',ep=4,bassp=35,kit=True):
    S.part('dr',syn=machine(kick,'lofi'),lv=-18,rev=.06,hum=.011,fx=lambda x:sat(x,1.7)); S.part('ba',bassp,lv=-18.5,rev=0,fx=lambda x:sat(x,1.4),eq=[(40,0),(90,2),(300,-2),(1500,-8),(4000,-20)])
    S.part('ep',ep,lv=-19,rev=.18,hum=.014,fx=lambda x:trem(chorus(x),4.2,.3),side=.35,eq=[(60,-20),(140,-3),(300,0),(4000,0),(8000,-10)]); S.part('pd',syn=poly('saw',5,14,fc=420,fenv=.6,fdec=3,fsus=.7,a=.6,d=2,s=.9,r=.8),lv=-27,rev=.3,side=.4); S.part('vy',raw=lambda n:crackle(n),lv=-43,rev=0)
def fin(S,t,**k): build(S,S.T(t)+2,(1.4,.015,4200),.75,'soft',fade=k.pop('fade',3.5),loud=-15.5,post=lo,mk=.5,**k)
def chai():
    S=Song('chai',78,21,swing=.22,sub=.25); base(S); S.part('gt',26,lv=-17.5,rev=.2,hum=.016); S.part('fl',73,lv=-20.5,rev=.35,pan=.2,hum=.016)
    A=prog('FM9|Em7|Dm9|CM9|FM9|Em7 A7b9|Dm9|G13'); B=prog('Am9|D13|Dm9|G13|Em7|A7#5|Dm9|G13'); v=V(52,70,4,False)
    MA='r:.5 A4:.5 C5:.5 E5:.5 D5:1 C5:.5 A4:.5 B4:1.5 G4:.5 E4:2 r:.5 F4:.5 A4:.5 C5:.5 B4:1 A4:.5 G4:.5 E4:3 r:1 r:.5 A4:.5 C5:.5 E5:.5 G5:1 E5:.5 C5:.5 D5:1.5 B4:.5 C#5:1 A4:1 F4:.5 A4:.5 C5:1 E5:1 D5:1 B4:1.5 A4:.5 G4:2'
    MB='E5:1.5 D5:.5 C5:1 A4:1 B4:1 C5:.5 D5:.5 F#4:2 F5:1.5 E5:.5 D5:1 C5:1 B4:1 D5:1 E5:2 G5:1.5 F5:.5 E5:1 D5:1 C#5:1 F5:1 A4:2 F5:1 E5:.5 D5:.5 C5:1 A4:1 B4:3 r:1'
    stab(S,'ep',0,A[:4],v,'X-----.x--......',72); t=16
    for r in range(2): stab(S,'ep',t,A,v,'X-----.x--......',74); drums(S,'dr',t,8,K2 if r else K1,92,FILLS,crash=False); bass(S,'ba',t,A,'lofi',38,88); S.mel('gt',t,MA,82); pads(S,'pd',t,A,V(57,74,3),54); r and S.mel('fl',t,'r:6 G5:.5 E5:.5 D5:1 r:6 G4:.5 C5:.5 E5:1 r:6 A5:.5 G5:.5 E5:1 r:6 D5:.5 E5:.5 G5:1',72); t+=32
    stab(S,'ep',t,B,v,'X---x-.x--..x...',76); drums(S,'dr',t,8,K2,96,FILLS,crash=False); bass(S,'ba',t,B,'lofi',38,90); S.mel('fl',t,MB,84,expr=True); pads(S,'pd',t,B,V(57,74,3),60); t+=32
    stab(S,'ep',t,A[:4],v,'X-------x-------',66); S.mel('gt',t,'E5:1 C5:.5 A4:.5 G4:2 B4:1 G4:.5 E4:.5 D4:2 C5:1 A4:.5 F4:.5 E4:2 G4:4',78); pads(S,'pd',t,A[:4],V(57,74,3),56); t+=16
    stab(S,'ep',t,A,v,'X-----.x--......',74); drums(S,'dr',t,8,K2,94,FILLS,crash=False); bass(S,'ba',t,A,'lofi',38,88); S.mel('gt',t,MA,86); S.mel('fl',t,'C5:3 A4:1 B4:4 A4:3 F4:1 G4:4 C5:3 E5:1 D5:2 C#5:2 D5:2 C5:2 B4:4',60); pads(S,'pd',t,A,V(57,74,3),58); t+=32
    stab(S,'ep',t,prog('FM9|Em7|Dm9|CM9'),v,'X-----.x--......',66); S.mel('gt',t,'r:.5 A4:.5 C5:.5 E5:.5 D5:1 C5:.5 A4:.5 B4:1.5 G4:.5 E4:2 r:.5 F4:.5 A4:.5 C5:.5 B4:1 A4:.5 G4:.5 E4:4',72); bass(S,'ba',t,A[:4],'lofi',38,80); t+=16; fin(S,t)
def dvor():
    S=Song('dvor',72,22,swing=.26,sub=.25); base(S,ep=5); S.part('pn',0,8,lv=-17.5,rev=.28,hum=.018,eq=[(80,-6),(250,0),(3500,0),(7000,-8)]); S.part('wp',raw=wipers,lv=-36,rev=0); S.part('cl',71,lv=-21,rev=.35,pan=-.2,hum=.016)
    A=prog('Cm9|Fm9|Bb13|EbM9|AbM7|Dm7b5 G7b9|Cm9|G7#5'); B=prog('AbM7|Bb|Gm7|Cm9|Fm9|Bb13|EbM9|G7b9'); v=V(51,69,4,False)
    MA='G4:.5 C5:.5 D5:.5 Eb5:1.5 D5:.5 C5:.5 C5:1.5 Ab4:.5 F4:2 D5:.5 C5:.5 D5:.5 F5:1.5 Eb5:.5 D5:.5 Bb4:3 G4:1 C5:.5 Eb5:.5 G5:.5 F5:1.5 Eb5:.5 C5:.5 D5:1 F5:1 B4:1 Ab4:1 G4:1.5 C5:.5 Eb5:2 D5:1 B4:3'
    MB='Eb5:1.5 C5:.5 G5:1 Eb5:1 F5:1.5 D5:.5 Bb4:2 D5:1.5 Bb4:.5 F5:1 D5:1 Eb5:3 C5:1 Ab5:1.5 G5:.5 F5:1 C5:1 D5:1 F5:1 G5:1 D5:1 Bb4:1 G4:1 D5:2 B4:1 D5:1 F5:2'
    stab(S,'ep',0,A[:4],v,'X-------..x-....',66); t=16
    for r in range(2): stab(S,'ep',t,A,v,'X-------..x-....',70); drums(S,'dr',t,8,K3 if r==0 else K1,92,FILLS,crash=False); bass(S,'ba',t,A,'lofi',36,88); S.mel('pn',t,MA,80); r and S.mel('cl',t,'r:2 G4:2 Ab4:4 r:2 Bb4:2 G4:4 r:2 Eb5:2 F5:2 D5:2 Eb5:4 D5:4',66,expr=True); pads(S,'pd',t,A,V(56,73,3),54); t+=32
    stab(S,'ep',t,B,v,'X---..x-..x-....',74); drums(S,'dr',t,8,K2,96,FILLS,crash=False); bass(S,'ba',t,B,'lofi',36,90); S.mel('cl',t,MB,84,expr=True); pads(S,'pd',t,B,V(56,73,3),62); S.mel('pn',t,'r:3 C5:.5 Eb5:.5 r:3 D5:.5 F5:.5 r:3 Bb4:.5 D5:.5 r:3 G4:.5 Bb4:.5 r:3 Ab4:.5 C5:.5 r:3 D5:.5 F5:.5 r:3 G5:.5 F5:.5 r:4',62); t+=32
    stab(S,'ep',t,A,v,'X-------..x-....',70); drums(S,'dr',t,8,K1,92,FILLS,crash=False); bass(S,'ba',t,A,'lofi',36,88); S.mel('pn',t,MA,84); S.mel('pn',t,MA,48,tr=-12); pads(S,'pd',t,A,V(56,73,3),58); t+=32
    stab(S,'ep',t,A[:4],v,'X-------..x-....',60); S.mel('pn',t,'G4:.5 C5:.5 D5:.5 Eb5:1.5 D5:.5 C5:.5 C5:1.5 Ab4:.5 F4:2 D5:1 Bb4:1 G4:6',66); t+=16; fin(S,t)
def wipers(n):   # the wipers of a car, one sweep every two seconds
    y=np.zeros((n,2),np.float32); k=int(.55*SR); w=eq(np.random.default_rng(3).standard_normal((k,2)).astype(np.float32),[(150,-20),(500,-3),(1200,0),(3000,-10),(8000,-30)])*np.sin(np.linspace(0,np.pi,k))[:,None]**1.5
    for i,t in enumerate(np.arange(.4,n/SR-1,60/72*2)):
        a=int(t*SR); p=(-.5,.5)[i%2]; m=min(k,n-a); y[a:a+m,0]+=w[:m,0]*(1-p);y[a:a+m,1]+=w[:m,1]*(1+p)
    return y
def prosp():
    S=Song('prosp',84,23,swing=.2,sub=.25); base(S,ep=4,bassp=33); S.part('sx',65,lv=-18.5,rev=.35,hum=.018); S.part('vb',11,lv=-19.5,rev=.3,pan=.25,hum=.014)
    A=prog('DM9|C#m7 F#7#5|Bm9|Am9 D13|GM9|F#m7 B7b9|Em9|A13'); B=prog('GM9|A13|F#m7|Bm9|Em9|A13|Am9|D13'); v=V(52,70,4,False)
    MA='F#5:1 E5:.5 C#5:.5 A4:1 C#5:1 B4:1 E5:.5 C#5:.5 A#4:1 D5:1 C#5:1.5 B4:.5 F#4:2 G4:.5 B4:.5 E5:1 D5:.5 C5:.5 B4:1 B4:1 D5:.5 F#5:.5 A5:1 F#5:1 E5:1 C#5:1 D#5:1 C5:1 B4:1.5 G4:.5 F#5:1 D5:1 E5:2 C#5:1 B4:1'
    MB='B5:1.5 A5:.5 F#5:1 D5:1 E5:1.5 F#5:.5 C#5:2 A5:1.5 G5:.5 E5:1 C#5:1 D5:3 B4:1 G5:1.5 F#5:.5 E5:1 B4:1 C#5:1 E5:1 F#5:2 E5:1.5 D5:.5 C5:1 B4:1 F#5:2 E5:1 C5:1'
    stab(S,'ep',0,prog('DM9|Bm9|Em9|A13'),v,'X--x--.x--..x-..',70); drums(S,'dr',8,2,K3,84,None,crash=False); t=16
    for r in range(2): stab(S,'ep',t,A,v,'X--x--.x--..x-..' if r==0 else 'X---x-.x--......',72); drums(S,'dr',t,8,K1 if r==0 else K2,94,FILLS,crash=False); bass(S,'ba',t,A,'lofi',38,90); S.mel('vb' if r==0 else 'sx',t,MA,84,expr=r==1); pads(S,'pd',t,A,V(57,74,3),54); t+=32
    stab(S,'ep',t,B,v,'X--x--.x--..x-..',76); drums(S,'dr',t,8,K2,98,FILLS,crash=False); bass(S,'ba',t,B,'lofi',38,92); S.mel('sx',t,MB,88,expr=True); S.mel('vb',t,'r:3 D5:1 r:3 E5:1 r:3 C#5:1 r:3 F#5:1 r:3 B4:1 r:3 E5:1 r:3 C5:1 r:2 F#5:1 E5:1',70); pads(S,'pd',t,B,V(57,74,3),62); t+=32
    stab(S,'ep',t,A,v,'X-------x-----..',66); drums(S,'dr',t,8,K3,90,FILLS,crash=False); bass(S,'ba',t,A,'lofi',38,86); S.mel('vb',t,MA,80); pads(S,'pd',t,A,V(57,74,3),56); t+=32
    stab(S,'ep',t,B,v,'X--x--.x--..x-..',76); drums(S,'dr',t,8,K2,98,FILLS,crash=False); bass(S,'ba',t,B,'lofi',38,92); S.mel('sx',t,MB,90,expr=True); pads(S,'pd',t,B,V(57,74,3),62); t+=32
    stab(S,'ep',t,prog('DM9|Bm9|Em9|DM9'),v,'X-----.x--......',62); S.mel('vb',t,'F#5:1 E5:.5 C#5:.5 A4:2 B4:1 D5:1 F#5:2 E5:1 B4:1 G4:2 A4:4',68); t+=16; fin(S,t)
def okna():   # three in a bar, in the manner of an old piano piece
    S=Song('okna',66,24,swing=.0); base(S,ep=4); S.part('pn',0,8,lv=-17,rev=.35,hum=.02,eq=[(80,-6),(250,0),(3000,0),(6500,-9)]); S.part('ob',71,lv=-20.5,rev=.4,pan=.15,hum=.016)
    A=prog('GM7|DM7|GM7|DM7|GM7|DM7|GM7|DM7',3); B=prog('F#m7|Bm7|Em9|A7|D|Bm7|Em7|A7sus4',3); v=V(54,71,3)
    MA='r:1 F#5:1 A5:1 G5:1 F#5:1 C#5:1 B4:1 C#5:1 D5:1 A4:3 F#4:3 r:3 r:1 F#5:1 A5:1 G5:1 F#5:1 C#5:1'
    MA='r:1 E5:1 F#5:1 A5:2 F#5:1 D5:1 E5:1 B4:1 A4:3 r:1 B4:1 D5:1 F#5:2 E5:1 D5:1 B4:1 G4:1 A4:3'
    MB='C#5:1 E5:1 A5:1 F#5:2 D5:1 G5:1 F#5:1 E5:1 C#5:3 F#5:1 E5:1 D5:1 B4:2 D5:1 G4:1 B4:1 E5:1 D5:3'
    def w(t,P,v_=64):
        for a,d,x in P:
            b=near(ch(x)[2],40); S.n('ba',t+a,2.6,b,82); q=v(x)
            for y in q: S.n('ep',t+a+1,1.9,y,v_)
    D3={36:'X.........x.',38:'........X...',42:'x.x.x.x.x.x.'}
    def dr(t,bars,v_=90):
        for b in range(bars):
            for k,s in D3.items():
                for i,c in enumerate(s):
                    if c in AC: S.n('dr',t+b*3+i*.25,.2,k,v_*AC[c])
    w(0,A[:4],58); t=12
    for r in range(2): w(t,A); w(t+24,B); S.mel('pn',t,MA,80); S.mel('pn',t+24,MB,84); r and dr(t,16); r and S.mel('ob',t,'F#4:6 E4:6 D4:6 F#4:6 E4:3 D4:3 G4:3 E4:3 F#4:3 D4:3 E4:3 D4:3',62,expr=True); pads(S,'pd',t,A+[(a+24,d,c) for a,d,c in B],V(57,74,3),50 if r==0 else 58); t+=48
    w(t,B); dr(t,8,94); S.mel('ob',t,MB,86,expr=True); S.mel('pn',t,'r:1 A5:.5 F#5:.5 C#5:1 r:1 F#5:.5 D5:.5 B4:1 r:1 G5:.5 E5:.5 B4:1 r:1 E5:.5 C#5:.5 A4:1 '*2,66); pads(S,'pd',t,B,V(57,74,3),62); t+=24
    w(t,A); dr(t,8); S.mel('pn',t,MA,82); pads(S,'pd',t,A,V(57,74,3),56); t+=24; w(t,prog('GM7|DM7|GM7|DM7',3),54); S.mel('pn',t,'r:1 E5:1 F#5:1 A5:2 F#5:1 D5:1 E5:1 B4:1 D5:3',66); t+=12; fin(S,t)
def pelm():
    S=Song('pelm',88,25,swing=.24,sub=.25); base(S,ep=4,bassp=32); S.part('tp',59,lv=-18.5,rev=.3,hum=.016,pan=-.1); S.part('gt',26,lv=-21,rev=.15,pan=.3,hum=.014); S.part('og',16,lv=-26,rev=.2,pan=-.3,fx=rotary)
    A=prog('Bbm9|Eb13|AbM9|DbM9|Gm7b5|C7#9|Fm9|F7#5'); B=prog('DbM9|Eb13|Cm7|Fm9|Bbm9|Eb13|AbM9|F7#5'); v=V(51,69,4,False)
    MA='r:.5 F4:.5 Ab4:.5 C5:1 Bb4:.5 Ab4:.5 Bb4:.5 G4:1.5 C5:.5 Bb4:2 r:.5 Eb4:.5 G4:.5 C5:1 Bb4:.5 G4:.5 Ab4:.5 F4:3 r:1 r:.5 F4:.5 Bb4:.5 Db5:1 C5:.5 Bb4:.5 G4:.5 E4:1 G4:1 Bb4:1 C5:1 Ab4:1.5 G4:.5 F4:1 C5:1 C#5:1 A4:3'
    MB='C5:1.5 Ab4:.5 F4:1 Ab4:1 G4:1 C5:.5 Db5:.5 F5:2 Eb5:1.5 C5:.5 Bb4:1 G4:1 Ab4:3 C5:1 F5:1.5 Eb5:.5 Db5:1 C5:1 Bb4:1 Db5:1 C5:2 Bb4:1 G4:1 Eb5:2 Db5:1 A4:3'
    stab(S,'ep',0,A[:4],v,'..x-..x-..x-..x-',70); bass(S,'ba',8,A[2:4] and [(0,4,'AbM9'),(4,4,'DbM9')],'lofi',36,84); t=16
    for r in range(2): stab(S,'ep',t,A,v,'..x-..x-..x-..x-',72); stab(S,'gt',t,A,V(56,74,3,False),'X...........x...' if r else '............x...',70); drums(S,'dr',t,8,K2 if r else K1,96,FILLS,crash=False); bass(S,'ba',t,A,'lofi',36,92); S.mel('tp',t,MA,86); pads(S,'og',t,A,V(56,73,3),56); t+=32
    stab(S,'ep',t,B,v,'X--x..x-..x-..x-',76); stab(S,'gt',t,B,V(56,74,3,False),'X.....x.....x...',70); drums(S,'dr',t,8,K2,100,FILLS,crash=False); bass(S,'ba',t,B,'lofi',36,94); S.mel('tp',t,MB,92); pads(S,'og',t,B,V(56,73,3),64); t+=32
    stab(S,'ep',t,A,v,'X-------x-----..',66); drums(S,'dr',t,8,K3,90,FILLS,crash=False); bass(S,'ba',t,A,'lofi',36,88); S.mel('gt',t,MA,88,tr=0); pads(S,'og',t,A,V(56,73,3),56); t+=32
    stab(S,'ep',t,B,v,'X--x..x-..x-..x-',76); drums(S,'dr',t,8,K2,100,FILLS,crash=False); bass(S,'ba',t,B,'lofi',36,94); S.mel('tp',t,MB,92); pads(S,'og',t,B,V(56,73,3),64); t+=32
    stab(S,'ep',t,A[:4],v,'..x-..x-..x-..x-',62); S.mel('tp',t,'r:.5 F4:.5 Ab4:.5 C5:1 Bb4:.5 Ab4:.5 Bb4:.5 G4:1.5 C5:.5 Bb4:2 C5:1 G4:1 Eb4:6',70); t+=16; fin(S,t)
def trol():
    S=Song('trol',80,26,swing=.18,sub=.25); base(S,ep=4); S.part('ka',108,lv=-18.5,rev=.3,hum=.012); S.part('gt',24,lv=-20,rev=.2,pan=-.25,hum=.014); S.part('mb',10,lv=-24,rev=.4,pan=.3); S.part('hu',raw=hum,lv=-38,rev=0)
    A=prog('EM9|G#m7|AM9|F#m7 B7|EM9|C#m9|AM9|B7sus4'); B=prog('AM9|B7|G#m7|C#m9|F#m9|B7|EM9|E7'); v=V(52,70,4,False)
    MA='G#4:.5 B4:.5 E5:.5 D#5:.5 B4:1 G#4:1 F#4:.5 B4:.5 D#5:3 C#5:.5 E5:.5 G#5:.5 E5:.5 C#5:1 B4:1 A4:1 C#5:1 B4:2 G#4:.5 B4:.5 E5:.5 F#5:.5 G#5:1 E5:1 D#5:1 E5:.5 D#5:.5 B4:2 C#5:.5 E5:.5 A5:1 G#5:1 E5:1 F#5:3 r:1'
    MB='C#5:1 E5:1 G#5:1.5 F#5:.5 F#5:1 D#5:1 B4:2 B4:1 D#5:1 F#5:1.5 E5:.5 E5:3 D#5:1 C#5:1 E5:1 A5:1.5 G#5:.5 F#5:1 D#5:1 B5:2 G#5:2 F#5:1 E5:1 D5:2 B4:2'
    def ng(t,P,v_=68):
        for a,d,x in P:
            r,pc,b=ch(x); bt=near(b,45); T=v(x)
            for k,i in enumerate((None,1,2,3,1,2,3,2)[:int(d*2)]): S.n('gt',t+a+k*.5,.9,bt if i is None else T[min(i,len(T)-1)],v_*(1 if k%4==0 else .82))
    ng(0,A[:4],60); S.mel('mb',8,'r:2 B5:.5 G#5:.5 E5:1 r:2 A5:.5 F#5:.5 D#5:1',60); t=16
    for r in range(2): ng(t,A); stab(S,'ep',t,A,v,'X-------..x-....',64); drums(S,'dr',t,8,K1 if r==0 else K2,92,FILLS,crash=False); bass(S,'ba',t,A,'lofi',36,88); S.mel('ka',t,MA,88); r and S.mel('mb',t,MA,60,tr=12); pads(S,'pd',t,A,V(56,73,3),54); t+=32
    ng(t,B,72); stab(S,'ep',t,B,v,'X---..x-..x-....',72); drums(S,'dr',t,8,K2,96,FILLS,crash=False); bass(S,'ba',t,B,'lofi',36,90); S.mel('ka',t,MB,92); S.mel('mb',t,MB,66,tr=12); pads(S,'pd',t,B,V(56,73,3),64); t+=32
    ng(t,A[:4],64); S.mel('ka',t,'G#4:1 B4:1 E5:2 D#5:1 B4:1 F#4:2 E4:1 G#4:1 C#5:2 C#5:1 A4:1 B4:2',76); pads(S,'pd',t,A[:4],V(56,73,3),58); t+=16
    ng(t,B,72); stab(S,'ep',t,B,v,'X---..x-..x-....',72); drums(S,'dr',t,8,K2,96,FILLS,crash=False); bass(S,'ba',t,B,'lofi',36,90); S.mel('ka',t,MB,94); S.mel('mb',t,MB,66,tr=12); pads(S,'pd',t,B,V(56,73,3),64); t+=32
    ng(t,prog('EM9|G#m7|AM9|EM9'),58); S.mel('ka',t,'G#4:.5 B4:.5 E5:.5 D#5:.5 B4:1 G#4:1 F#4:.5 B4:.5 D#5:3 C#5:1 E5:1 G#5:2 E5:4',72); t+=16; fin(S,t)
def hum(n): t=np.arange(n)/SR; f=110+14*np.sin(2*np.pi*t/23)+9*np.sin(2*np.pi*t/9.1); x=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR); return np.stack([x,x],1).astype(np.float32)   # the motor of a trolleybus far below
ALL=dict(chai=chai,dvor=dvor,prosp=prosp,okna=okna,pelm=pelm,trol=trol)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

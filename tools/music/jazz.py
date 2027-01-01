from sty import *
import mido
SC={'M':[0,2,4,6,7,9,11],'m':[0,2,3,5,7,9,10],'7':[0,2,4,5,7,9,10],'alt':[0,1,4,5,7,8,10],'loc':[0,1,3,5,6,8,10]}
def scale(c):
    m=re.match(r'([A-G](?:#|b)?)([^/]*)',c);q=m[2];r=nt(m[1]+'0')%12
    k='loc' if q=='m7b5' else 'm' if q.startswith('m') and not q.startswith('mM') else 'alt' if q in('7b9','7#5','7#9') else '7' if q[:1] in('7','9') or q=='13' else 'M'
    if q in('','6'): return r,[(r+x)%12 for x in(0,2,4,5,7,9,11)]
    return r,[(r+x)%12 for x in SC[k]]
def solo(S,p,t,P,lo,hi,v=88,seed=1,dens=.8,motif=None,leg=.95,three=False):
    """improvised eighths: chord tones on the beat, steps and approaches between them, phrases with breath, a bow-shaped contour"""
    R=random.Random(seed); n=int(round(plen(P)*2)); y=R.randint((lo+hi)//2-3,(lo+hi)//2+3); i=0; dr=1; out=[]; bar=6 if three else 8
    while i<n:
        ph=R.choice((7,9,11,13,15) if R.random()<dens else (3,5,6)); ph=min(ph,n-i)
        for j in range(ph):
            tt=(i+j)*.5; c=at(P,tt); r,sc=scale(c); pc=ch(c)[1]; g=[q for q in pc if q!=r] or pc
            if y>hi-4: dr=-1
            if y<lo+4: dr=1
            if R.random()<.13: dr=-dr
            if (i+j)%2==0:   # on the beat: a chord tone near by, mostly a third or a seventh
                C=[z for z in range(lo,hi+1) if z%12 in pc]; z=min(C,key=lambda z:abs(z-(y+dr*(2 if R.random()<.7 else 5)))+(0 if z%12 in g else .8)+(2 if z==y else 0)+R.random()*.6)
            else:            # between: a step of the scale, or a semitone under the next one
                nx=at(P,min(tt+.5,plen(P)-.01)); T=[z for z in range(lo,hi+1) if z%12 in ch(nx)[1]]; tg=min(T,key=lambda z:abs(z-(y+dr*3))); z=tg-1 if R.random()<.22 and abs(tg-1-y)<5 else min([z for z in range(lo,hi+1) if z%12 in sc and z!=y],key=lambda z:abs(z-(y+dr*2))+R.random()*.5)
            d=.5*leg if j<ph-1 else R.choice((.45,1.0,1.5)); acc=1.0 if (i+j)%2==0 else 1.07; out.append((tt,d,z)); S.n(p,t+tt,min(d,plen(P)-tt),z,v*acc*(.92+.14*np.sin(np.pi*(j+.5)/ph))*(1.08 if j==ph-1 else 1)); y=z
        i+=ph; i+=R.choice((1,2,3,4) if ph>6 else (1,1,2))
        if i%2 and R.random()<.5: i+=1
    return out
RT=lambda:V(50,66,4,False)   # rootless chords of the left hand
def trio(S,pn=0,brush=False,dl=-20):
    S.part('pn',pn,8 if pn==0 else 0,lv=-19.5,rev=.16,pan=-.22,hum=.01); S.part('ba',32,lv=-18.5,rev=.06,hum=.009,eq=[(40,-3),(80,1),(700,1),(2500,-2),(6000,-12)]); S.part('dr',kit=40 if brush else 32,lv=dl,rev=.14,pan=.12,hum=.008)
def swing(S,t,bars,v=84,ride=51,bar=4,kick=True):
    for b in range(bars):
        T=t+b*bar
        if bar==4: R=[(0,1),(1,.96),(1.5,.6),(2,.92),(3,.98),(3.5,.62)]; H=(1,3)
        else: R=[(0,1),(1,.85),(1.5,.55),(2,.9)]; H=(1,)
        for k,w in R: S.n('dr',T+k,.3,ride,v*w)
        for k in H: S.n('dr',T+k,.2,44,v*.8)
        if kick: S.n('dr',T,.2,36,v*.42); S.n('dr',T+2,.2,36,v*.36)
        if S.r.random()<.45: S.n('dr',T+S.r.choice((1.5,2.5,3.5) if bar==4 else (1.5,2.5)),.1,38,v*S.r.uniform(.35,.55))
        if b%8==7: [S.n('dr',T+bar-2+k*.5,.1,S.r.choice((38,48,45)),v*(.6+.12*k)) for k in range(4)]; S.n('dr',T+bar,.3,49,v*.72)
def compg(S,p,t,P,v=70,vc=None,seed=3):
    R=random.Random(seed); vc=vc or RT(); CH=('X.......x.......','....x.x.........','..x-....x-......','......x-....x...','X-......x.......','..........x-..x.','x...............','....x-......x-..'); n=int(round(plen(P)/4)); last=None;q=[]
    for b in range(n):
        s=R.choice(CH)
        for i,c in enumerate(s):
            if c in AC:
                x=at(P,b*4+i*.25); 
                if x!=last: q=vc(x);last=x
                d=.95 if i+1<16 and s[i+1]=='-' else .3
                for z in q: S.n(p,t+b*4+i*.25,d,z,v*AC[c])
def fin(S,t,**k): build(S,S.T(t)+2.2,k.pop('rev',(1.5,.018,5600)),.75,'acou',fade=k.pop('fade',1.6),loud=-15.5,mk=.5,**k)
def vokzal():
    S=Song('vokzal',188,41,swing=.28,sub=.5); trio(S); S.part('sx',66,lv=-16.8,rev=.2,hum=.014,pan=.1); S.part('tp',59,lv=-20,rev=.25,pan=-.1,hum=.012)
    A1=prog('Bb6 G7b9|Cm7 F7|Dm7 G7b9|Cm7 F7|Bb6 Bb7|Eb6 Ebm6|Dm7 G7|Cm7 F7'); A2=prog('Bb6 G7b9|Cm7 F7|Dm7 G7b9|Cm7 F7|Bb6 Bb7|Eb6 Ebm6|Cm7 F7|Bb6'); B=prog('D7|D7|G7|G7|C7|C7|F7|F7')
    sh=lambda P,t0:[(a+t0,d,c) for a,d,c in P]; F=sh(A1,0)+sh(A2,32)+sh(B,64)+sh(A2,96)
    HA='r:.5 F4:.5 Bb4:.5 D5:.5 F5:1 D5:.5 B4:.5 C5:.5 Eb5:.5 r:.5 C5:.5 A4:1 r:1 r:.5 F4:.5 A4:.5 C5:.5 D5:1 B4:.5 Ab4:.5 G4:1.5 C5:.5 A4:2 Bb4:1 D5:.5 F5:.5 Ab5:1 F5:.5 D5:.5 Eb5:.5 G5:.5 Bb5:1 Gb5:1 Eb5:1'
    H1=HA+' F5:1.5 D5:.5 B4:1 D5:1 C5:.5 Eb5:.5 D5:.5 C5:.5 A4:1 F4:1'; H2=HA+' D5:.5 C5:.5 Bb4:.5 C5:.5 A4:1 F4:1 Bb4:2 r:2'
    HB='r:.5 A4:.5 C5:.5 D5:.5 F#5:1.5 E5:.5 D5:1 C5:1 A4:2 r:.5 G4:.5 B4:.5 D5:.5 F5:1.5 E5:.5 D5:1 B4:1 G4:2 r:.5 G4:.5 Bb4:.5 C5:.5 E5:1.5 D5:.5 C5:1 Bb4:1 G4:2 r:.5 A4:.5 C5:.5 Eb5:.5 G5:1 F5:1 Eb5:.5 D5:.5 C5:.5 A4:.5 F4:2'
    swing(S,0,4,76); walk(S,'ba',0,prog('Cm7|F7|Bb6|F7'),40,86); stab(S,'pn',0,prog('Cm7|F7|Bb6|F7'),RT(),'X.....x.....x...',74); t=16
    def head(t,v=92): swing(S,t,32,84); walk(S,'ba',t,F,40,90); compg(S,'pn',t,F,68); [S.mel('sx',t+k,x,v) for k,x in((0,H1),(32,H2),(64,HB),(96,H2))]
    head(t); S.mel('tp',t+64,HB,70,tr=0) ; t+=128
    swing(S,t,16,88); walk(S,'ba',t,F[:0]+sh(A1,0)+sh(A2,32),40,92); compg(S,'pn',t,sh(A1,0)+sh(A2,32),66,seed=8); solo(S,'sx',t,sh(A1,0)+sh(A2,32),56,80,92,5); t+=64
    Q=sh(B,0)+sh(A2,32); swing(S,t,16,86); walk(S,'ba',t,Q,40,92); compg(S,'pn',t,Q,58,V(46,60,3,False),seed=9); solo(S,'pn',t,Q,62,88,92,11); t+=64
    Q=sh(A2,0); swing(S,t,8,92); walk(S,'ba',t,Q,40,94); compg(S,'pn',t,Q,72,seed=4); S.mel('sx',t,H2,98); S.mel('tp',t,H2,80); t+=32
    for p,L in(('sx',(70,)),('tp',(77,)),('pn',(50,57,60,65)),('ba',(34,)),('dr',(49,36))): [S.n(p,t,3,y,92) for y in L]
    t+=3; fin(S,t)
def kamen():   # bossa nova
    S=Song('kamen',136,42); trio(S,4,True,-22); S.P['pn']['fx']=lambda x:chorus(x); S.P['pn']['lv']=-23; S.part('gt',24,lv=-18.5,rev=.14,pan=-.12,hum=.011); S.part('fl',73,lv=-17.5,rev=.32,hum=.015,pan=.1); S.part('st',48,lv=-25,rev=.45); S.part('pc',syn=machine('soft','tight'),lv=-26,pan=.3,rev=.15)
    A=prog('Dm9|Dm9|Gm9|C13|FM9|BbM7|Em7b5|A7b9|Dm9|Dm9|Gm9|C13|FM9|BbM7|Em7b5 A7b9|Dm9'); B=prog('Cm9|F13|BbM9|BbM9|Bbm9|Eb13|AM7|A7b9')
    MA='A4:1.5 D5:1.5 F5:1 E5:3 D5:1 D5:1.5 Bb4:1.5 D5:1 E5:3 r:1 C5:1.5 A4:1.5 G4:1 A4:2 D5:2 Bb4:1.5 G4:1.5 Bb4:1 C#5:1 E5:1 G5:2 A5:1.5 F5:1.5 D5:1 E5:3 D5:1 Bb5:1.5 A5:.5 G5:1 D5:1 E5:3 r:1 G5:1.5 E5:1.5 C5:1 D5:1.5 F5:.5 A5:2 G5:1 Bb4:1 C#5:1 E5:1 D5:4'
    MB='D5:1 Eb5:1 G5:1 Bb5:1 A5:1.5 F5:.5 D5:2 C5:1 D5:1 F5:1 A5:1 G5:3 F5:1 Db5:1 F5:1 Ab5:1 C6:1 Bb5:1.5 G5:.5 C5:2 C#5:1 E5:1 G#5:2 G5:1 E5:1 C#5:1 Bb4:1'
    def g(t,P,v=78):
        vc=V(55,71,4,False); last=None
        for b in range(int(round(plen(P)/4))):
            for k,l in(((0,.9),(1.5,.4),(2.5,.9),(3.5,.4)) if b%2==0 else ((.5,.9),(1.5,.9),(3,.9))):
                x=at(P,b*4+k); 
                if x!=last: q=vc(x);last=x
                for j,y in enumerate(q): S.n('gt',t+b*4+k+j*.006,l,y,v*(1 if k<1 else .86))
            for k,l in((0,1.4),(1.5,.45),(2,1.4),(3.5,.45)):
                x=at(P,b*4+k); r=near(ch(x)[2],38); f=near(fifth(x),r+5); S.n('ba',t+b*4+k,l,r if k in(0,3.5) else f if f-r<8 else f-12,v*(1.1 if k in(0,2) else .8))
    def d(t,bars,v=72):
        for b in range(bars): grid(S,'pc',t+b*4,37,'x..x..x...x..x..' if b%2==0 else 'x..x..x...x.x...',v); grid(S,'pc',t+b*4,70,'x.ox.ox.ox.ox.ox'.replace('x.ox.ox.ox.ox.ox','xoxoxoxoxoxoxoxo'),v*.8); grid(S,'dr',t+b*4,36,'x.....o.x.....o.',v*.7); S.n('dr',t+b*4+1,.2,44,v*.6);S.n('dr',t+b*4+3,.2,44,v*.6)
    g(0,prog('Dm9|Dm9|Gm9|A7b9')); d(8,2); t=16
    g(t,A); d(t,16); S.mel('fl',t,MA,84,expr=True); t+=64
    g(t,B,82); d(t,8,78); S.mel('fl',t,MB,88,expr=True); pads(S,'st',t,B,V(58,76,3),60); compg(S,'pn',t,B,64,V(60,76,3,False)); t+=32
    g(t,A); d(t,16,76); solo(S,'gt',t,A,64,86,92,21,.7); pads(S,'st',t,A,V(58,76,3),50); compg(S,'pn',t,A,58,V(60,76,3,False),5); t+=64
    g(t,B,82); d(t,8,78); S.mel('fl',t,MB,90,expr=True); pads(S,'st',t,B,V(58,76,3),62); t+=32
    Q=[(a,l,c) for a,l,c in A if a>=32]; Q=[(a-32,l,c) for a,l,c in Q]; g(t,Q); d(t,8); S.mel('fl',t,' '.join(MA.split()[24:]) if 0 else 'A5:1.5 F5:1.5 D5:1 E5:3 D5:1 Bb5:1.5 A5:.5 G5:1 D5:1 E5:3 r:1 G5:1.5 E5:1.5 C5:1 D5:1.5 F5:.5 A5:2 G5:1 Bb4:1 C#5:1 E5:1 D5:4',86,expr=True); pads(S,'st',t,Q,V(58,76,3),58); t+=32
    [S.n('gt',t+j*.05,4,y,76) for j,y in enumerate((50,57,60,64,69,74))]; S.n('ba',t,4,38,84); S.n('fl',t,4,81,70); t+=4; fin(S,t,fade=2.2)
def barr():   # a ballad
    S=Song('barr',62,43,swing=.3,sub=.5); trio(S,0,True,-24); S.part('tp',59,lv=-17,rev=.35,hum=.02); S.part('st',49,lv=-23,rev=.5); S.part('sx',65,lv=-19,rev=.35,pan=.2,hum=.02)
    A=prog('EbM9 Cm9|Fm9 Bb13|Gm7 C7b9|Fm9 Bb7#5|EbM9 Eb7|AbM9 Abm6|Gm7 C7b9|Fm9 Bb13'); B=prog('Bbm9 Eb13|AbM9|Abm9 Db13|GbM7|Gm7b5 C7b9|Fm9|F13|Bb7sus4 Bb7b9'.replace('7sus4','7sus4'))
    MA='Bb4:1 D5:.5 F5:.5 Eb5:1 C5:1 Ab4:.5 C5:.5 Eb5:1 D5:1.5 C5:.5 D5:1 Bb4:.5 F5:.5 E5:1 Db5:1 C5:1.5 Ab4:.5 F#4:1 D5:1 Bb4:.5 G5:1 F5:.5 Db5:1 G4:1 C5:.5 Eb5:.5 G5:1 F5:1.5 Eb5:.5 D5:1 Bb4:1 Db5:.5 E5:.5 Bb4:1 Ab4:1 C5:1 G4:2'
    MB='C5:.5 Db5:.5 F5:1 Eb5:1 C5:1 Eb5:1 G5:1 C5:2 Bb4:.5 Cb5:.5 Eb5:1 Db5:1 Bb4:1 Db5:1 F5:1 Bb4:2 Db5:1 F5:1 E5:1 Db5:1 C5:1.5 Ab4:.5 G4:2 A4:1 D5:1 G5:1 F5:1 Eb5:1 Ab5:1 G5:1 Cb5:1'.replace('Cb5','B4')
    def bk(t,P,v=70):
        vc=V(52,69,4,False)
        for a,d,x in P:
            b=near(ch(x)[2],38); S.n('ba',t+a,d*.95,b,v*1.15); q=vc(x); [S.n('pn',t+a+j*.02,d*.97,y,v*(.9+.03*j)) for j,y in enumerate(q)]; d>=2 and [S.n('pn',t+a+1.5,.6,y,v*.6) for y in q[2:]]
        for b in range(int(plen(P)/4)):
            T=t+b*4; [S.n('dr',T+k,.9,40 if k%2==0 else 39,v*.8) for k in range(0)]; [S.n('dr',T+k,.4,51,v*w) for k,w in((0,.7),(1,.75),(1.5,.45),(2,.7),(3,.75),(3.5,.45))]; [S.n('dr',T+k,.2,44,v*.7) for k in(1,3)]; [S.n('dr',T+k,.3,38,v*.42) for k in(1,3)]
    bk(0,prog('EbM9 Cm9|Fm9 Bb13'),60); S.mel('pn',0,'r:1 G5:.5 F5:.5 D5:1 Bb4:1 C5:1 G5:1 F5:1 D5:1',66); t=8
    bk(t,A); S.mel('tp',t,MA,84,expr=True); t+=32; bk(t,B,74); S.mel('sx',t,MB,86,expr=True); pads(S,'st',t,B,V(56,75,3),62); t+=32
    bk(t,A,72); S.mel('tp',t,MA,88,expr=True); pads(S,'st',t,A,V(56,75,3),58); S.mel('sx',t,'r:3 G4:1 r:3 F4:1 r:3 E4:1 r:3 F#4:1 r:3 G4:1 r:3 F4:1 r:3 E4:1 r:2 Ab4:1 F4:1',62,expr=True); t+=32
    bk(t,prog('Fm9 Bb13|EbM9'),60); S.mel('tp',t,'C5:1 Eb5:.5 G5:.5 F5:1 D5:1 D5:4',74,expr=True); S.mel('pn',t+4,'r:1 G5:.5 Bb5:.5 D6:2',56); t+=8; fin(S,t,fade=2.5,rev=(2.2,.025,4800))
def fonari():   # a jazz waltz
    S=Song('fonari',164,44,swing=.2,sub=.5); trio(S); S.part('vb',11,lv=-17,rev=.3,pan=.18,hum=.01,fx=lambda x:trem(x,5.2,.25)); S.part('ss',64,lv=-18.5,rev=.3,pan=-.1,hum=.014)
    A=prog('Em9|Em9|Am9|Am9|D13|D13|GM7|GM7|CM7|CM7|F#m7b5|F#m7b5|B7b9|B7b9|Em9|Em9',3); B=prog('Am9|D13|GM7|CM7|F#m7b5|B7b9|Em9|E7#9|Am9|D13|GM7|CM7|F#m7b5|B7b9|Em9|Em9',3)
    MA='B4:1.5 E5:1.5 G5:2 F#5:1 E5:1.5 C5:1.5 B4:3 F#4:1.5 A4:1.5 C5:1 D5:1 E5:1 D5:3 B4:3 G4:1.5 B4:1.5 E5:2 D5:1 C5:1.5 A4:1.5 E5:3 D#5:1.5 F#5:1.5 A5:1 G5:1 D#5:1 F#5:1.5 E5:1.5 B4:3'
    MB='C5:1 E5:1 G5:1 F#5:1.5 E5:1.5 D5:1 B4:1 F#5:1 E5:3 A4:1 C5:1 E5:1 D#5:1.5 C5:1.5 B4:1 G4:1 D5:1 B4:3 C5:1 E5:1 B5:1 A5:1.5 F#5:1.5 G5:1 F#5:1 D5:1 E5:3 A5:1 G5:1 E5:1 D#5:1 F#5:1 C5:1 B4:3 E5:3'
    def rh(t,P,sd=1,v=86,cm=True):
        n=int(round(plen(P)/3)); swing(S,t,n,v*.9,bar=3); walk(S,'ba',t,P,40,v)
        vc=RT(); R=random.Random(sd); last=None
        if cm:
            for b in range(n):
                for k,d in R.choice((((0,.8),(1.5,.3)),((.5,.9),),((1,.9),),((0,2.2),),((1.5,.9),))):
                    x=at(P,b*3+k); 
                    if x!=last: q=vc(x);last=x
                    [S.n('pn',t+b*3+k,d,y,66) for y in q]
    rh(0,prog('Em9|Em9|Am9|B7b9',3)); t=12
    rh(t,A); S.mel('vb',t,MA,90); t+=48; rh(t,B,2,90); S.mel('ss',t,MB,90,expr=True); S.mel('vb',t,'B5:3 r:3 D5:3 r:3 E5:3 r:3 D5:3 r:3 E5:3 r:3 B5:3 r:3 C5:3 r:3 G5:3 r:3',60); t+=48
    rh(t,A,3); solo(S,'vb',t,A,62,86,92,33,.75,three=True); t+=48; rh(t,B,4); solo(S,'ss',t,B,60,82,90,35,.75,three=True); t+=48
    rh(t,B,5,92); S.mel('ss',t,MB,96,expr=True); S.mel('vb',t,MB,72,tr=0); t+=48; rh(t,A,6); S.mel('vb',t,MA,90); S.mel('ss',t,'G4:3 B4:3 E4:3 G4:3 C5:3 A4:3 B4:3 D5:3 B4:3 G4:3 A4:3 C5:3 A4:3 D#5:3 G4:3 B4:3',66,expr=True); t+=48
    for p,L in(('vb',(71,76,78,83)),('pn',(52,55,62,66)),('ba',(28,)),('dr',(49,36))): [S.n(p,t,4,y,84) for y in L]
    t+=4; fin(S,t)
def blues():
    S=Song('blues',112,45,swing=.32,sub=.5); S.part('og',16,lv=-20.5,rev=.14,pan=-.2,fx=rotary,hum=.01); S.part('ba',32,lv=-18.5,rev=.05,hum=.009,eq=[(40,-3),(80,1),(700,1),(2500,-2),(6000,-12)]); S.part('dr',kit=32,lv=-19.5,rev=.14,hum=.008); S.part('gt',26,lv=-16.8,rev=.2,pan=.15,hum=.013,fx=lambda x:sat(comp(x,-24,2.5),1.5)); S.part('sx',66,lv=-17.5,rev=.22,pan=-.08,hum=.015)
    B=prog('F9|Bb9|F9|F9|Bb9|Bb9|F9|D7#9|Gm9|C13|F9 D7#9|Gm9 C13')
    H='r:.5 C5:.5 Eb5:.5 F5:1 Eb5:.5 C5:.5 B4:.5 Bb4:.5 Ab4:.5 F4:1 r:2 r:.5 C5:.5 Eb5:.5 F5:1 Ab5:.5 F5:.5 Eb5:.5 C5:3 r:1 r:.5 Bb4:.5 Db5:.5 D5:1 F5:.5 D5:.5 Bb4:.5 Ab4:.5 Bb4:.5 F4:1 r:2 r:.5 C5:.5 Eb5:.5 F5:1 Eb5:.5 C5:.5 A4:.5 F#4:1 A4:.5 C5:.5 F5:1 D5:1 Bb4:1 D5:.5 F5:.5 A5:1 G5:.5 F5:.5 E5:1 Bb4:.5 A4:.5 G4:1 D5:1 A4:.5 C5:.5 Eb5:1 C5:1 F5:1 D5:1 Bb4:1 A4:.5 G4:.5 E4:1'
    def rh(t,sd,v=86): swing(S,t,12,v); [S.n('dr',t+b*4+k,.2,38,v*.72) for b in range(12) for k in(1,3)]; walk(S,'ba',t,B,40,92); compg(S,'og',t,B,74,V(52,68,4,False),sd)
    S.mel('gt',0,'r:.5 C5:.5 Eb5:.5 E5:.5 F5:1 Eb5:.5 C5:.5 Bb4:.5 Ab4:.5 F4:2 r:1',88); S.n('ba',0,4,29,88); S.n('dr',7,.3,38,80); t=8
    rh(t,1); S.mel('gt',t,H,90); t+=48; rh(t,2); S.mel('sx',t,H,92); S.mel('gt',t,'r:6 C5:.5 Eb5:.5 C5:1 '*6,58); t+=48
    rh(t,3,90); solo(S,'sx',t,B,56,80,94,51,.72); t+=48; rh(t,4,88); solo(S,'gt',t,B,58,82,94,57,.7); t+=48
    rh(t,5,92); S.mel('gt',t,H,92); S.mel('sx',t,H,92,tr=-12); t+=48
    S.mel('gt',t,'F5:1 D5:.5 Bb4:.5 Ab4:1 F4:1 F4:3',92); S.mel('sx',t,'F4:1 D4:.5 Bb3:.5 Ab3:1 F3:1 F4:3',90); [S.n('og',t+4,3,y,84) for y in(51,57,62,67)]; S.n('ba',t,1,29,90);S.n('ba',t+4,3,29,94);S.n('dr',t+4,2,49,88); t+=7; fin(S,t)
def frommid(S,fn,MAP,scale_=1.0,t0=0,cut=None,shift=0,top=1.14,hum=True):
    """notes of a score: MAP(track index, pitch, seconds) -> [(part, transposition, loudness), ...]; the upper voice sings, the time breathes a little"""
    m=mido.MidiFile(fn); tp=m.ticks_per_beat; tm=sorted((a,e.tempo) for tr in m.tracks for a,e in absd(tr) if e.type=='set_tempo') or [(0,500000)]
    def sec(k):
        t=0;l=0;q=500000
        for a,b in tm:
            if a>k: break
            t+=(a-l)*q/tp/1e6;l=a;q=b
        return t+(k-l)*q/tp/1e6
    N=[]
    for i,tr in enumerate(m.tracks):
        on={}
        for a,e in absd(tr):
            if e.type=='note_on' and e.velocity: on.setdefault((e.channel,e.note),[]).append((a,e.velocity))
            elif e.type in('note_off','note_on') and on.get((e.channel,e.note)): s,v=on[(e.channel,e.note)].pop(0); N.append((sec(s)*scale_,sec(a)*scale_,e.note,v,i))
    N.sort(); hi={}
    for a,b,q,v,i in N: k=(round(a,2),i); hi[k]=max(hi.get(k,0),q)
    end=0; R=random.Random(4); wob=lambda t:.035*np.sin(t*.9)+.02*np.sin(t*2.3+1)
    for a,b,q,v,i in N:
        if cut and a>=cut: continue
        for p,tr,w in MAP(i,q,a) or []:
            s=a+t0+(wob(a) if hum else 0); S.P[p]['ev'].append((max(0,s+R.gauss(0,.006)),max(.05,(b-a)*.98),q+tr,max(8,min(122,v*w*(top if hi[(round(a,2),i)]==q else .88)*R.uniform(.95,1.05)*(1+.07*np.sin(a*.7)))))); end=max(end,s+b-a)
    return end,N
def absd(tr):
    t=0
    for e in tr: t+=e.time; yield t,e
def pedal(S,p,N,step,t0=0):   # the sustaining pedal, changed with the bass
    last=-9
    for a,b,q,v,i in N:
        if q<53 and a-last>step: S.P[p]['cc']+= [(a+t0-.01,64,0),(a+t0+.06,64,127)]; last=a
def entert():
    S=Song('entert',100,46); S.part('pn',3 and 1,lv=-16,rev=.14,hum=.004,eq=[(60,-3),(200,0),(1000,1),(3500,2),(9000,-2)]); m=mido.MidiFile('mid/entert.mid')
    e,N=frommid(S,'mid/entert.mid',lambda i,q,a:[('pn',0,1.0 if i==1 else .78)],1.0); import collections
    print('dur',e,'notes',len(N)); return S,N
ALL=dict(vokzal=vokzal,kamen=kamen,barr=barr,fonari=fonari,blues=blues)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

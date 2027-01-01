from sty import *
def band(S,kit=16,g=16,lead=18,ld=-17.5,tone=4300,bassg=2.2,gl=-19.5,drl=-16.5):
    S.part('dr',kit=kit,lv=drl,rev=.10,hum=.006,eq=[(40,0),(65,2),(110,0),(350,-3),(900,-1),(3500,2),(9000,2)],fx=lambda x:comp(x,-20,3,.012,.09))
    S.part('ba',34,lv=-18.5,rev=0,fx=lambda x:sat(comp(x,-22,4),bassg),eq=[(35,-12),(60,1),(120,1),(300,-2),(900,1),(2500,0),(5000,-12)])
    for n,p in(('gl',-.85),('gr',.85)): S.part(n,27,lv=gl,pan=p,rev=.05,hum=.011,fx=lambda x:amp(x,g,3,tone))
    for n,p in(('ml',-.85),('mr',.85)): S.part(n,28,lv=gl-.5,pan=p,rev=.03,hum=.008,fx=lambda x:amp(x,g,3,tone))
    S.part('ld',27,lv=ld,pan=.08,rev=.22,dly=.2,hum=.01,fx=lambda x:amp(x,lead,5,5200,1)); S.part('l2',27,lv=ld-3,pan=-.3,rev=.22,dly=.15,hum=.012,fx=lambda x:amp(x,lead,5,5000))
    S.part('cl',27,lv=-22,pan=-.35,rev=.3,dly=.15,fx=lambda x:clean(chorus(x))); S.part('c2',25,lv=-24,pan=.5,rev=.2); S.part('or',18,lv=-24,rev=.2,fx=rotary)
def bendin(S,p,t,semi=-2,d=.18):
    for i in range(7): S.bend(p,t+d*i/6,semi*(1-i/6))
def vibr(S,p,t,d,dep=.28,rate=5.4):
    n=int(d*16)
    for i in range(n): S.bend(p,t+i/16,dep*min(1,i/8)*np.sin(2*np.pi*rate*(i/16)*60/S.bpm))
    S.bend(p,t+d,0)
def lead(S,p,t,txt,v=100,tr=0,leg=.99):
    L,n=parse(txt,tr)
    for a,d,q,k in L:
        for y in q: S.n(p,t+a,d*leg,y,v*k)
        if d>=1.5: vibr(S,p,t+a+.5,d-.55)
    return t+n
R1={36:'X.....x.X.x.....',38:'....X.......X...',42:'X.x.X.x.X.x.X.x.'};R2={36:'X.....x.X.x...x.',38:'....X.......X...',51:'X.x.X.x.X.x.X.x.'};R3={36:'X...x...X.x.x...',38:'....X.......X...',49:'................',46:'X...X...X...X...'}
PK={36:'X.x...x.X.x...x.',38:'....X.......X...',42:'X.X.X.X.X.X.X.X.'};PKC={36:'X.x...x.X.x...x.',38:'....X.......X...',46:'X...X...X...X...'}
def levyi():
    S=Song('levyi',132,11); band(S)
    RF=prog('Em|C|G|D'); CH=prog('C|D|Em|Em|C|D|G|B'); V1=prog('Em|Em|C|D|Em|Em|C|D')
    RL='E4:.5 G4:.5 A4:.5 B4:1 A4:.5 G4:1 E4:.5 G4:.5 A4:.5 C5:1 B4:.5 A4:1 B4:.5 D5:.5 B4:.5 A4:1 G4:.5 A4:1 F#4:.5 A4:.5 D5:.5 C5:.5 B4:.5 A4:.5 F#4:1'
    MV='r:1 E5:.5 D5:.5 B4:1 G4:1 A4:1.5 B4:.5 G4:2 r:1 E5:.5 D5:.5 C5:1 E5:1 D5:3 r:1 r:1 E5:.5 D5:.5 B4:1 G4:1 A4:1.5 B4:.5 D5:2 E5:1 D5:.5 C5:.5 G4:1 C5:1 A4:2 D5:1 F#5:1'
    MC='G5:1.5 F#5:.5 E5:1 C5:1 F#5:1.5 E5:.5 D5:1 A4:1 B4:.5 E5:.5 G5:3 F#5:1 E5:1 B4:2 G5:1.5 F#5:.5 E5:1 G5:1 A5:1.5 G5:.5 F#5:1 D5:1 B5:2 A5:1 G5:1 F#5:2 D#5:1 B4:1'
    HC='E5:1.5 D5:.5 C5:1 G4:1 D5:1.5 C5:.5 A4:1 F#4:1 G4:.5 B4:.5 E5:3 D5:1 B4:1 G4:2 E5:1.5 D5:.5 C5:1 E5:1 F#5:1.5 E5:.5 D5:1 A4:1 G5:2 F#5:1 D5:1 D#5:2 B4:1 F#4:1'
    t=0; lead(S,'cl',0,RL,90); grid(S,'dr',12,38,'....x.x.X.X.XXXX',96); t=16
    for k in(0,1): power(S,t,RF,'X--x--x-'); lead(S,'ld',t,RL,104); bass(S,'ba',t,RF,'r8',33,100); drums(S,'dr',t,4,R3,104,FILLT,4); t+=16
    power(S,t,V1,'o,,o,,o,' 'X-,,o,,,','gl','gr','ml','mr'); bass(S,'ba',t,V1,'r8',33,92); drums(S,'dr',t,8,R1,96,FILL); lead(S,'ld',t,MV,92); stab(S,'cl',t,V1,V(55,74,4),'x-----..x-----..',58); t+=32
    def c(t): power(S,t,CH,'X--x--x-'); bass(S,'ba',t,CH,'r8w',33,102); drums(S,'dr',t,8,R3,108,FILLT); lead(S,'ld',t,MC,106); lead(S,'l2',t,HC,100); pads(S,'or',t,CH,V(55,74,3),70)
    c(t); t+=32; power(S,t,RF,'X--x--x-'); lead(S,'ld',t,RL,104); bass(S,'ba',t,RF,'r8',33,100); drums(S,'dr',t,4,R3,104,FILL,4); t+=16
    power(S,t,V1,'o,,o,,o,' 'X-,,o,,,','gl','gr','ml','mr'); bass(S,'ba',t,V1,'r8',33,94); drums(S,'dr',t,8,R2,98,FILLT); lead(S,'ld',t,MV,94); lead(S,'l2',t+16,MV.split(' r:1 E5:.5 D5:.5 B4:1 G4:1 A4:1.5 B4:.5 D5:2')[-1],80,tr=-5) if 0 else None; t+=32
    c(t); t+=32
    BR=prog('Em|C|G|D|Em|C|D|D'); strum(S,'cl',t,BR,'D...u.D.U.D.U.D.',.25,70); pads(S,'or',t,BR,V(55,72,3),54); bass(S,'ba',t,BR,'hold',33,80); drums(S,'dr',t+16,4,{36:'X...X...X...X...',48:'x.x.x.x.x.x.x.x.'},82,{38:'x.x.x.x.xxxxXXXX','from':0},4,False); lead(S,'ld',t+16,'E5:1 G5:1 B5:2 C6:1.5 B5:.5 G5:2 F#5:1 A5:1 D6:2 D6:1.5 C6:.5 A5:2',96); t+=32
    c(t); t+=32; c(t); t+=32; power(S,t,RF,'X--x--x-'); lead(S,'ld',t,RL,106); bass(S,'ba',t,RF,'r8',33,102); drums(S,'dr',t,4,R3,106,FILL,4); t+=16
    power(S,t,prog('Em'),'X-------'); S.n('ba',t,4,28,104); S.n('dr',t,1,49,118);S.n('dr',t,1,36,118); S.n('ld',t,4,76,104); t+=4
    build(S,S.T(t)+1.5,(1.5,.015,6000),.75,'rock',fade=1.6,loud=-14.5)
def garage():
    S=Song('garage',178,12); band(S,0,20,16,tone=4800,drl=-16)
    A=prog('A|A|E|E|F#m|F#m|D|E'); C=prog('D|D|A|A|E|E|F#m|E|D|D|A|A|E|E|A|A')
    MA='C#5:1 E5:1 A5:1.5 G#5:.5 F#5:1 E5:3 B4:1 E5:1 G#5:1.5 F#5:.5 E5:4 A4:1 C#5:1 F#5:1.5 E5:.5 C#5:1 A4:3 B4:.5 C#5:.5 D5:1 F#5:1 D5:1 E5:3 r:1'
    MC='F#5:1.5 F#5:.5 A5:1 F#5:1 D5:2 F#5:2 E5:1.5 E5:.5 A5:1 E5:1 C#5:4 B4:1.5 B4:.5 E5:1 G#5:1 B5:2 G#5:2 A5:1.5 G#5:.5 F#5:1 C#5:1 E5:4 F#5:1.5 F#5:.5 A5:1 F#5:1 B5:2 A5:2 A5:1.5 G#5:.5 A5:1 E5:1 C#5:4 E5:1.5 E5:.5 G#5:1 B5:1 D6:1 B5:1 G#5:2 A5:6 r:2'
    t=0; power(S,0,prog('A|A|D|E'),'X-xxX-xx'); grid(S,'dr',12,38,'x.x.x.x.X.X.XXXX',104); t=16
    power(S,t,prog('A|A|D|E'),'X-xxX-xx'); bass(S,'ba',t,prog('A|A|D|E'),'r8',33,106); drums(S,'dr',t,4,PK,106,FILL,4); t+=16
    for k in(0,1): power(S,t,A,'oooooooo' if k==0 else 'X-xxX-xx','gl','gr','ml','mr'); bass(S,'ba',t,A,'r8w',33,104); drums(S,'dr',t,8,PK,104,FILL); lead(S,'ld',t,MA,98); t+=32
    def c(t): power(S,t,C,'XxxxXxxx',add=12); bass(S,'ba',t,C,'r8w',33,108); drums(S,'dr',t,16,PKC,110,FILLT); lead(S,'ld',t,MC,106); lead(S,'l2',t,MC,98,tr=-12)
    c(t); t+=64; power(S,t,prog('A|A|D|E'),'X-xxX-xx'); bass(S,'ba',t,prog('A|A|D|E'),'r8',33,106); drums(S,'dr',t,4,PK,106,FILL,4); t+=16
    power(S,t,A,'oooooooo','gl','gr','ml','mr'); bass(S,'ba',t,A,'r8w',33,104); drums(S,'dr',t,8,PK,104,FILL); lead(S,'ld',t,MA,98); t+=32; c(t); t+=64
    B=prog('F#m|F#m|D|D|A|A|E|E'); bass(S,'ba',t,B,'r8',33,100); grid(S,'dr',t,36,'X...X...X...X...'*8,96); grid(S,'dr',t,42,'X.x.X.x.X.x.X.x.'*8,80); strum(S,'cl',t,B,'D.DUD.DU',.5,72); lead(S,'ld',t,'A4:1 C#5:1 F#5:2 E5:1 C#5:1 A4:2 A4:1 D5:1 F#5:2 A5:1 F#5:1 D5:2 E5:1 C#5:1 A4:2 C#5:1 E5:1 A5:2 G#5:4 B5:4',92); grid(S,'dr',t+28,38,'x.x.x.x.xxxxXXXX',108); t+=32
    c(t); t+=64; power(S,t,prog('D|E|A'),'X-------'); bass(S,'ba',t,prog('D|E|A'),'hold',33,108)
    for k in(0,4,8): S.n('dr',t+k,1,49,118);S.n('dr',t+k,1,36,118)
    lead(S,'ld',t,'F#5:4 G#5:4 A5:4',104); t+=12; build(S,S.T(t)+1.2,(1.1,.01,6500),.5,'rock',fade=1.2,loud=-14)
def metel():
    S=Song('metel',152,13); band(S,16,20,20)
    R=prog('Dm|Bb|C|Dm|Dm|Bb|C|A'); G='o,,o,,o,'; C=prog('Dm|F|C|Gm|Dm|F|A|A')
    MA='D5:1 E5:.5 F5:1.5 E5:.5 D5:.5 F5:1 E5:.5 D5:1.5 Bb4:1 C5:1 D5:.5 E5:1.5 D5:.5 C5:.5 A4:1 D5:1.5 A4:1.5 D5:1 E5:.5 F5:1.5 G5:.5 A5:.5 Bb5:1 A5:.5 G5:1.5 F5:1 E5:1 F5:.5 G5:1.5 E5:.5 C5:.5 C#5:1 E5:1 A5:2'
    HA='A4:1 C5:.5 D5:1.5 C5:.5 A4:.5 D5:1 C5:.5 Bb4:1.5 F4:1 G4:1 Bb4:.5 C5:1.5 Bb4:.5 G4:.5 F4:1 A4:1.5 F4:1.5 A4:1 C5:.5 D5:1.5 E5:.5 F5:.5 G5:1 F5:.5 D5:1.5 D5:1 C5:1 D5:.5 E5:1.5 C5:.5 G4:.5 A4:1 C#5:1 E5:2'
    MC='A5:2 F5:1 D5:1 C5:1 F5:1 A5:2 G5:2 E5:1 C5:1 D5:1 G5:1 Bb5:2 A5:2 F5:1 D5:1 C6:1.5 Bb5:.5 A5:1 F5:1 E5:2 C#5:1 E5:1 A5:4'
    HC='F5:2 D5:1 A4:1 A4:1 C5:1 F5:2 E5:2 C5:1 G4:1 Bb4:1 D5:1 G5:2 F5:2 D5:1 A4:1 A5:1.5 G5:.5 F5:1 C5:1 C#5:2 A4:1 C#5:1 E5:4'
    GAL={36:'X.xxX.xxX.xxX.xx',38:'....X.......X...',42:'X...X...X...X...'};GR={36:'X.xxX.xxX.xxX.xx',38:'....X.......X...',51:'X.x.X.x.X.x.X.x.'}
    t=0; S.part('wi',raw=lambda n:__import__('night').wind(n),lv=-36,rev=0); strum(S,'cl',0,prog('Dm|Bb|C|A'),'D.u.D.u.',.5,66); lead(S,'cl',0,'r:2 A5:2 r:2 F5:2 r:2 G5:2 r:2 E5:2',70); grid(S,'dr',12,38,'x.x.x.x.xxxxXXXX',100); t=16
    def gallop(t,P,v=98):
        for a,d,x in P:
            r=near(ch(x)[2],40); r=r+12 if r<38 else r
            for k in range(int(d)):
                for o,l,w in((0,.42,1),(.5,.2,.8),(.75,.2,.85)): S.n('ml',t+a+k+o,l,r,v*w);S.n('mr',t+a+k+o,l,r,v*w);S.n('ml',t+a+k+o,l,r+7,v*w*.9);S.n('mr',t+a+k+o,l,r+7,v*w*.9);S.n('ba',t+a+k+o,l,r-12 if r>=40 else r,v*w)
    gallop(t,R); drums(S,'dr',t,8,GAL,104,FILLT); t+=32
    for k in(0,1): gallop(t,R); drums(S,'dr',t,8,GR if k else GAL,104,FILLT); lead(S,'ld',t,MA,104); k and lead(S,'l2',t,HA,102); t+=32
    def c(t): power(S,t,C,'X---x-x-'); bass(S,'ba',t,C,'r8w',33,106); drums(S,'dr',t,8,{36:'X.x.x.x.X.x.x.x.',38:'....X.......X...',46:'X...X...X...X...'},108,FILLT); lead(S,'ld',t,MC,108); lead(S,'l2',t,HC,104); pads(S,'or',t,C,V(55,74,3),76)
    c(t); t+=32; gallop(t,R); drums(S,'dr',t,8,GR,104,FILLT); lead(S,'ld',t,MA,104); lead(S,'l2',t,HA,102); t+=32
    SO=prog('Dm|C|Bb|A|Dm|C|Bb|A'); gallop(t,SO,92); drums(S,'dr',t,8,GR,102,FILLT)
    lead(S,'ld',t,'D5:.5 F5:.5 A5:.5 D6:.5 C6:.5 A5:.5 F5:.5 D5:.5 E5:.5 G5:.5 C6:.5 E6:.5 D6:.5 C6:.5 G5:.5 E5:.5 D5:.5 F5:.5 Bb5:.5 D6:.5 C6:.5 Bb5:.5 F5:.5 D5:.5 C#5:.5 E5:.5 A5:.5 C#6:.5 E6:1 D6:.5 C#6:.5 D6:1.5 C6:.5 A5:1 F5:1 G5:1.5 A5:.5 C6:2 Bb5:1 A5:.5 G5:.5 F5:1 D5:1 E5:1 A5:1 C#6:2',104); t+=32
    c(t); t+=32; c(t); t+=32; power(S,t,prog('Dm'),'X-------'); S.n('ba',t,4,26,106); S.n('dr',t,1,49,118);S.n('dr',t,1,36,118); S.n('ld',t,4,74,104); t+=4
    build(S,S.T(t)+1.6,(1.6,.015,6000),.75,'rock',fade=1.8,loud=-14.3)
def led():
    S=Song('led',94,14,swing=.06,sub=.25); band(S,17,24,18,tone=3900,bassg=3,gl=-18.5)
    RF='E2:.75 E2:.25 G2:.5 A2:.75 A2:.25 Bb2:.5 A2:.5 G2:.5 E2:.75 E2:.25 D2:.5 E2:1.5 r:1 E2:.75 E2:.25 G2:.5 A2:.75 A2:.25 Bb2:.5 A2:.5 G2:.5 C3:1 B2:1 D3:.5 B2:.5 A2:.5 G2:.5'
    def riff(t,v=104):
        L,n=parse(RF)
        for a,d,q,k in L:
            r=q[0]+12 if q[0]<40 and False else q[0]
            for p in('gl','gr'):
                for y in(r+12,r+19): S.n(p,t+a,d*.9,y,v)
            S.n('ba',t+a,d*.92,r if r>=28 else r+12,v)
    C=prog('Em|G|D|A|Em|G|C|B'); V1=prog('Em|Em|C|D')
    H1={36:'X..x..x...x.....',38:'....X.......X...',42:'x.x.x.x.x.x.x.x.'};H2={36:'X..x..x.x.x.....',38:'....X.......X..o',46:'X...X...X...X...'}
    MV='B4:1 D5:.5 E5:2.5 r:.5 G5:.5 E5:.5 D5:.5 B4:2 E5:1 G5:.5 E5:2.5 D5:1.5 E5:.5 F#5:1 A5:1'
    MC='B5:2 G5:1 E5:1 D5:1.5 G5:.5 B5:2 A5:2 F#5:1 D5:1 E5:1.5 C#5:.5 A4:2 B5:2 G5:1 E5:1 D6:1.5 C6:.5 B5:1 G5:1 E5:1.5 G5:.5 C6:2 B5:2 F#5:1 D#5:1'
    riff(0,98); grid(S,'dr',0,42,'x...x...x...x...'*4,80); grid(S,'dr',12,38,'........XX.XX.XX',104); t=16
    riff(t);drums(S,'dr',t,4,H1,106,FILLT,4); t+=16
    for k in(0,1): power(S,t,V1,'o,o,o,oo','gl','gr','ml','mr',40); bass(S,'ba',t,V1,'r8',31,98); drums(S,'dr',t,4,H1,100,FILL,4); lead(S,'ld',t,MV,98); t+=16
    def c(t): power(S,t,C,'X---x-x-',c=42); bass(S,'ba',t,C,'r8',31,106); drums(S,'dr',t,8,H2,110,FILLT); lead(S,'ld',t,MC,106); pads(S,'or',t,C,V(55,74,4),84)
    c(t); t+=32; riff(t);drums(S,'dr',t,4,H2,106,FILLT,4); t+=16; power(S,t,V1,'o,o,o,oo','gl','gr','ml','mr',40); bass(S,'ba',t,V1,'r8',31,98); drums(S,'dr',t,4,H1,100,FILL,4); lead(S,'ld',t,MV,98); t+=16
    c(t); t+=32; B=prog('C|D|Em|Em'); pads(S,'or',t,B,V(55,74,4),80); bass(S,'ba',t,B,'hold',31,90); grid(S,'dr',t,42,'x...x...x...x...'*4,84); grid(S,'dr',t,36,'X.......X.......'*4,100); lead(S,'ld',t,'E5:1 G5:1 C6:2 D6:1.5 C6:.5 A5:2 B5:3 G5:1 E5:4',100); grid(S,'dr',t+12,38,'x.x.x.x.xxxxXXXX',108); t+=16
    c(t); t+=32; riff(t); drums(S,'dr',t,4,H2,108,FILLT,4); t+=16
    for p in('gl','gr'): S.n(p,t,4,40,110);S.n(p,t,4,47,110)
    S.n('ba',t,4,28,110);S.n('dr',t,1,49,120);S.n('dr',t,1,36,120); t+=4; build(S,S.T(t)+1,(1.4,.015,5500),.75,'rock',fade=1.8,loud=-14.5)
def transsib():
    S=Song('transsib',150,15,swing=.30,sub=.5); band(S,0,8,12,tone=5200,bassg=1.8,gl=-20); S.part('hm',22,lv=-17.5,rev=.2,fx=lambda x:crunch(x,3),hum=.014); S.part('pn',0,8 and 0,lv=-22,pan=.3,rev=.12); S.part('sh',syn=machine('80','tight'),lv=-30,pan=-.3,rev=.05)
    B=prog('E|E|E|E7|A|A|E|E|B7|A|E|B7'); TR={36:'X...X...X...X...',38:'o.o.x.o.o.o.x.ox'.replace('o.o.x.o.o.o.x.ox','o.oxX.oxo.oxX.ox'),42:'x.x.x.x.x.x.x.x.'}
    def boogie(t,P,v=96):
        for a,d,x in P:
            r=near(ch(x)[2],42); r=r+12 if r<40 else r
            for k in range(int(d*2)):
                s=(7,7,9,9,10,10,9,9)[k%8]
                for p in('gl','gr'): S.n(p,t+a+k*.5,.42 if k%2==0 else .3,r,v*(1 if k%2==0 else .8)); S.n(p,t+a+k*.5,.42 if k%2==0 else .3,r+s,v*(1 if k%2==0 else .8))
    def boo(t,P,v=94):
        for a,d,x in P:
            r=near(ch(x)[2],33); L=[r,r+4,r+7,r+9,r+10,r+9,r+7,r+4]
            for k in range(int(d)): S.n('ba',t+a+k,.9,L[(k+int(a)%8)%8],v)
    def train(t,bars,v=96,f=FILL): drums(S,'dr',t,bars,{36:'X...X...X...X...',38:'o.oxX.oxo.oxX.ox',44:'..x...x...x...x.'},v,None,12); grid(S,'sh',t,70,'x.xxx.xxx.xxx.xx'*bars,70)
    M1='G4:.5 B4:.5 E5:1.5 D5:.5 B4:1 G4:.5 A4:.5 Bb4:.5 A4:.5 G4:.5 E4:1.5 G4:.5 B4:.5 E5:1.5 G5:.5 E5:1 D5:.5 E5:.5 D5:.5 B4:.5 G4:2 C#5:.5 E5:.5 A5:1.5 G5:.5 E5:1 C5:.5 C#5:.5 E5:.5 C5:.5 A4:2 G4:.5 B4:.5 E5:1.5 D5:.5 B4:1 G4:.5 A4:.5 G4:.5 E4:2.5 F#5:1 D#5:1 B4:1 A4:1 G5:1 E5:1 C#5:1 A4:1 G4:.5 A4:.5 Bb4:.5 B4:.5 D5:1 B4:1 B4:1 A4:.5 F#4:.5 B4:2'
    M2='E5:3 G5:1 B5:1.5 G5:.5 E5:2 D5:.5 E5:.5 G5:1 E5:1 D5:1 B4:4 A5:3 G5:1 E5:1.5 C#5:.5 A4:2 B4:1 D5:1 E5:1 G5:1 E5:4 B5:1.5 A5:.5 F#5:1 D#5:1 A5:1.5 G5:.5 E5:1 C#5:1 B4:1 D5:1 E5:1 G5:1 F#5:2 B5:2'
    train(0,4,84); t=16
    for k in range(5):
        train(t,12,96 if k<1 else 102); boogie(t,B,92 if k!=3 else 84); boo(t,B)
        if k==0: lead(S,'hm',t,M1,92)
        if k==1: lead(S,'hm',t,M2,98); stab(S,'pn',t,B,V(56,76,4),'....x.......x..x',80)
        if k==2: lead(S,'ld',t,'B4:.5 D5:.5 E5:1 E5:.5 G5:.5 E5:.5 D5:.5 E5:.5 G5:.5 A5:.5 Bb5:.5 B5:1 G5:.5 E5:.5 D5:.5 E5:.5 D5:.5 B4:.5 A4:.5 G4:.5 E4:1 E5:2 D5:1 G#4:1 A4:.5 C5:.5 C#5:.5 E5:.5 G5:1 A5:1 C6:1.5 A5:.5 G5:.5 E5:.5 C#5:1 B4:.5 D5:.5 E5:1 G5:1.5 E5:.5 D5:.5 B4:.5 G4:.5 E4:2.5 F#5:.5 A5:.5 B5:1.5 A5:.5 F#5:1 E5:.5 G5:.5 A5:1.5 G5:.5 E5:1 B5:1 G5:.5 E5:.5 D5:.5 B4:.5 G4:1 F#4:1 A4:1 B4:2',104); stab(S,'pn',t,B,V(56,76,4),'x..x..x...x..x..',78)
        if k==3: stab(S,'pn',t,B,V(56,76,4),'x-..x-..x-..x.xx',86); S.mel('pn',t,M1,92,tr=12)
        if k==4: lead(S,'hm',t,M2,100); lead(S,'ld',t,M2,84,tr=-12); stab(S,'pn',t,B,V(56,76,4),'....x.......x..x',80)
        grid(S,'dr',t+44,38,'........XX.XX.XX',104); S.n('dr',t,1,49,104); t+=48
    boogie(t,prog('E|E'),92); boo(t,prog('E|E')); train(t,2,90); lead(S,'hm',t,'E5:1 D5:.5 B4:.5 G4:1 A4:1 E4:4',92); t+=8
    for p in('gl','gr'):
        for y in(40,47,52,56,62): S.n(p,t,3,y,100)
    S.n('ba',t,3,28,104);S.n('dr',t,1,49,112);S.n('dr',t,1,36,112); t+=3; build(S,S.T(t)+1.2,(1.2,.012,6000),.5,'rock',fade=1.4,loud=-14.5)
def korob():   # surf
    S=Song('korob',168,16); band(S,1,3.5,4.5,ld=-16.5,tone=6500,bassg=1.5,gl=-21); S.P['ld']['fx']=lambda x:trem(crunch(x,2.6),8.4,.25,False); S.P['ld']['rev']=.55; S.P['gl']['rev']=.4;S.P['gr']['rev']=.4; S.part('tb',syn=machine('80','tight'),lv=-29,rev=.2)
    A=prog('E|Am|E7|Am|Dm|C|E7|Am'.replace('E|Am|E7|Am','Am|Am|E7|Am')); MA='E5:1 B4:.5 C5:.5 D5:1 C5:.5 B4:.5 A4:1 A4:.5 C5:.5 E5:1 D5:.5 C5:.5 B4:1.5 C5:.5 D5:1 E5:1 C5:1 A4:1 A4:2'; MB='r:.5 D5:1 F5:.5 A5:1 G5:.5 F5:.5 E5:1.5 C5:.5 E5:1 D5:.5 C5:.5 B4:1 B4:.5 C5:.5 D5:1 E5:1 C5:1 A4:1 A4:2'
    SR_={36:'X...x...X.x.....',38:'....X..x....X...',51:'x.x.x.x.x.x.x.x.'}; SB={36:'X...x...X.x.....',38:'....X.X.....X...',42:'x.x.x.x.x.x.x.x.'}
    def pick(t,txt,v=96,tr=-12):   # every note picked twice as fast as it is written
        L,n=parse(txt,tr)
        for a,d,q,k in L:
            m=max(1,int(round(d*4)))
            for j in range(m): S.n('ld',t+a+j*.25,.24,q[0],v*(1 if j%2==0 else .84))
    def rh(t,P,v=82): stab(S,'gl',t,P,V(55,74,4),'..x...x...x...x.',v,d=.16); stab(S,'gr',t,P,V(52,70,4),'..x...x...x...xx',v,d=.16); bass(S,'ba',t,P,'r8w',33,98)
    for i in range(16): S.n('ld',i*.25,.24,40+(0 if i<8 else 1 if i<12 else 3),100-i%2*12)
    for i,y in enumerate((52,50,48,47,45,43,41,40)): S.n('ld',4+i*.5,.25,y,100);S.n('ld',4+i*.5+.25,.24,y,84)
    grid(S,'dr',4,48,'X.x.X.x.........',104); grid(S,'dr',4,45,'........X.x.X.XX',104); t=8
    F=MA+' '+MB
    drums(S,'dr',t,4,SB,104,FILLT,4); rh(t,prog('Am|Am|F|E7')); lead(S,'ld',t,'A3:.5 C4:.5 E4:.5 A4:.5 G4:.5 E4:.5 C4:.5 A3:.5 A3:.5 C4:.5 E4:.5 A4:.5 G4:.5 E4:.5 C4:.5 E4:.5 F3:.5 A3:.5 C4:.5 F4:.5 E4:.5 C4:.5 A3:.5 F3:.5 E3:.5 G#3:.5 B3:.5 D4:.5 E4:1 r:1',98); t+=16
    for r in(0,1): lead(S,'ld',t,F,100,tr=0 if r else -12); rh(t,A); drums(S,'dr',t,8,SR_ if r else SB,104,FILLT); r and grid(S,'tb',t,70,'..x...x...x...x.'*8,90); t+=32
    B=prog('F|C|Dm|Am|F|C|E7|E7'); rh(t,B,88); drums(S,'dr',t,8,SR_,106,FILLT); lead(S,'ld',t,'A4:1 C5:1 F5:2 E5:1 G5:1 C5:2 D5:1 F5:1 A5:2 G5:.5 F5:.5 E5:1 C5:2 A4:1 C5:1 F5:2 G5:1 E5:1 C5:2 B4:1 D5:1 G#5:1 B5:1 E5:4',102); t+=32
    pick(t,F,100,0); rh(t,A); drums(S,'dr',t,8,SR_,106,FILLT); t+=32
    D=prog('Am|G|F|E7|Am|G|F|E7'); stab(S,'gl',t,D,V(55,74,4),'X---------------',80); bass(S,'ba',t,D,'hold',33,92); grid(S,'dr',t,45,'X..X..X.X..X..X.'*8,92); grid(S,'dr',t,48,'................'*8); lead(S,'ld',t,'A4:3 E5:1 D5:3 B4:1 C5:3 A4:1 B4:2 G#4:2 A4:1 C5:1 E5:1 A5:1 G5:3 D5:1 F5:1 E5:1 C5:1 A4:1 G#4:1 B4:1 E5:2',98); t+=32
    for r in(0,1): (pick if r else lead)(*((t,F,102,0) if r else (S,'ld',t,F,102))); rh(t,A,88); drums(S,'dr',t,8,SR_,108,FILLT); grid(S,'tb',t,70,'..x...x...x...x.'*8,90); t+=32
    rh(t,prog('Am|E7|Am|E7')); drums(S,'dr',t,4,SB,104,FILLT,4); lead(S,'ld',t,'A4:1 C5:.5 B4:.5 A4:1 E4:1 G#4:1 B4:.5 A4:.5 G#4:1 E4:1 A4:1 C5:.5 E5:.5 A5:2 G#5:1 E5:1 B4:1 G#4:1',100); t+=16
    for y in(45,52,57,60,64,71): S.n('gl',t,4,y,96);S.n('gr',t,4,y,96)
    S.n('ld',t,4,57,104);S.n('ba',t,4,33,104);S.n('dr',t,1,49,110);S.n('dr',t,1,36,110); t+=4; build(S,S.T(t)+2,(2.6,.02,5200),.5,'rock',fade=2,loud=-14.7)
ALL=dict(levyi=levyi,garage=garage,metel=metel,led=led,transsib=transsib,korob=korob)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

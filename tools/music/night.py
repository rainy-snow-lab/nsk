from sty import *
LEAD=lambda **k:poly('saw',3,9,spread=.35,fc=900,fenv=2.2,fdec=.5,fsus=.6,res=.15,a=.012,d=.5,s=.8,r=.22,glide=.035,vib=.006,**k)
PAD=lambda **k:poly('saw',7,15,spread=.9,fc=k.pop('fc',700),fenv=1.1,fdec=3,fsus=.55,res=.05,a=k.pop('a',.35),d=2,s=.9,r=.7,**k)
BS=lambda fc=170,**k:poly('saw',1,fc=fc,fenv=2.6,fdec=.13,fsus=.18,res=.35,a=.003,d=.25,s=.75,r=.05,sub=.55,**k)
PLUCK=lambda **k:poly('sq',2,7,spread=.6,fc=700,fenv=2.6,fdec=.12,fsus=.06,res=.25,a=.002,d=.22,s=.15,r=.12,pw=.35,**k)
def most():
    S=Song('most',104,1); S.part('dr',syn=machine('80','gate'),lv=-17,rev=.06); S.part('ba',syn=BS(),lv=-18.5,rev=0,side=.45); S.part('pad',syn=PAD(),lv=-24,rev=.35,side=.5)
    S.part('arp',syn=PLUCK(),lv=-24.5,pan=.25,rev=.2,dly=.35); S.part('ld',syn=LEAD(),lv=-18,rev=.18,dly=.22); S.part('ld2',syn=LEAD(),lv=-23.5,pan=-.35,rev=.25,dly=.2); S.part('be',syn=fm(3.5,1.2,.3,1.4),lv=-26,pan=-.3,rev=.5,dly=.3)
    A=prog('Am|F|C|G|Am|F|C|G'); B=prog('F|G|Am|Em|F|G|C|E'); v=V(54,72,4)
    MA='E5:1.5 D5:.5 C5:1 A4:1 C5:1.5 B4:.5 A4:2 G4:.5 C5:.5 E5:1.5 D5:.5 C5:1 D5:3 r:1 E5:1.5 D5:.5 C5:1 E5:1 F5:1.5 E5:.5 C5:2 G5:1 E5:.5 D5:.5 C5:1 E5:1 D5:1.5 B4:.5 G4:2'
    MB='A5:1.5 G5:.5 F5:1 C5:1 B5:1.5 A5:.5 G5:1 D5:1 C6:1.5 B5:.5 A5:1 E5:1 G5:2 E5:1 G5:1 A5:1.5 G5:.5 F5:1 A5:1 G5:1.5 F5:.5 D5:1 G5:1 E5:2 D5:.5 C5:.5 D5:1 E5:2 G#5:1 B5:1'
    H='F5:1.5 E5:.5 C5:1 A4:1 G5:1.5 F5:.5 D5:1 B4:1 A5:1.5 G5:.5 E5:1 C5:1 B4:2 B4:1 B4:1 F5:1.5 E5:.5 C5:1 F5:1 D5:1.5 D5:.5 B4:1 D5:1 C5:2 B4:.5 G4:.5 G4:1 B4:2 E5:1 G#5:1'
    K={36:'X.......x.......',38:'....X.......X...',42:'x.o.x.o.x.o.x.o.'};K2={36:'X.....x.x.......',38:'....X.......X...',39:'....o.......o...',42:'xoxoxoxoxoxoxoxo',46:'..............x.'}
    arp(S,'arp',0,A,57,84,'0213124 3'.replace(' ',''),.25,70); pads(S,'pad',0,A,v,60); grid(S,'dr',28,46,'............X...',80)
    t=32
    for r in range(2): arp(S,'arp',t,A,57,84,'02131243',.25,72); pads(S,'pad',t,A,v,64); bass(S,'ba',t,A,'r16' if r else 'r8',36,92); drums(S,'dr',t,8,K if r==0 else K2,98,FILLT if r else FILL); S.mel('ld',t,MA,88); t+=32
    def cho(t,h=True): arp(S,'arp',t,B,60,88,'02134321',.25,74); pads(S,'pad',t,B,v,78); bass(S,'ba',t,B,'r16',36,98); drums(S,'dr',t,8,K2,104,FILLT); S.mel('ld',t,MB,96); h and S.mel('ld2',t,H,86)
    cho(t); t+=32
    pads(S,'pad',t,A,v,74); arp(S,'arp',t,A,57,84,'0.1.2.3.',.25,66); S.mel('be',t,'E6:3 C6:1 A5:4 G5:3 E6:1 D6:4 E6:3 C6:1 F6:4 E6:2 D6:1 C6:1 B5:4',82); bass(S,'ba',t,A,'hold',36,70); grid(S,'dr',t+16,36,'X...............'*4,90); drums(S,'dr',t+28,1,{},98,FILLT,1,False); t+=32
    cho(t); t+=32; cho(t); t+=32
    arp(S,'arp',t,A[:4],57,84,'02131243',.25,64); pads(S,'pad',t,A[:4],v,62); S.mel('be',t,'E6:3 C6:1 A5:4 G5:2 C6:2 D6:4',74); S.n('pad',t+16,4,45,60);S.n('pad',t+16,4,64,60);S.n('pad',t+16,4,60,60); t+=20
    build(S,S.T(t)+2.2,(2.2,.02,5200),.75,'pop',fade=3.2)
def minus():
    S=Song('minus',82,2,swing=.08,sub=.25); S.part('dr',syn=machine('deep','lofi'),lv=-19,rev=.12); S.part('ba',syn=poly('sin',1,fc=900,fenv=0,a=.012,d=1,s=.9,r=.12),lv=-19,rev=0,fx=lambda x:sat(x,1.8),side=.4); S.part('pad',syn=PAD(fc=520,a=1.1),lv=-22,rev=.55,side=.35); S.part('ch',52,lv=-25,rev=.7,width=1.2)
    S.part('be',syn=fm(3.5,1.5,.25,1.9),lv=-19.5,rev=.55,dly=.4); S.part('ce',98,lv=-26,pan=.35,rev=.6,dly=.5); S.part('pl',syn=PLUCK(),lv=-25,pan=-.3,rev=.3,dly=.5); S.part('wi',raw=lambda n:wind(n),lv=-38,rev=0)
    A=prog('Em9|CM9|Am9|Bm7|Em9|CM9|Am9|Bm7'); B=prog('CM7|D|Bm7|Em|CM7|D|G|B7'); v=V(52,71,4)
    MA='B5:1.5 A5:.5 G5:1 E5:1 D5:3 E5:1 G5:1.5 A5:.5 B5:1 C6:1 B5:4 B5:1.5 A5:.5 G5:1 B5:1 D6:3 B5:1 A5:1.5 G5:.5 E5:1 G5:1 F#5:4'
    MB='G5:1 B5:1 E6:1.5 D6:.5 D6:1 A5:1 F#5:2 F#5:1 A5:1 D6:1.5 C#6:.5 B5:4 G5:1 B5:1 E6:1.5 F#6:.5 F#6:1 D6:1 A5:2 B5:1 D6:1 G6:2 F#6:2 D#6:2'
    K={36:'X.........x.....',38:'........X.......',42:'x.x.x.xxx.x.x.x.'};K2={36:'X.....x...x.....',38:'........X.......',42:'x.xxx.x.xox.xxx.',37:'...o.......o..o.'}
    pads(S,'pad',0,A[:4],v,62); S.mel('be',8,'B5:2 G5:2 D6:3 B5:1',56); t=16
    pads(S,'pad',t,A,v,66); S.mel('be',t,MA,78); bass(S,'ba',t+16,A[:4],'tres',28,86); drums(S,'dr',t+16,4,K,86,None); t+=32
    for a in(0,1): pads(S,'pad',t,A,v,68); S.mel('be',t,MA,84); bass(S,'ba',t,A,'tres',28,92); drums(S,'dr',t,8,K2 if a else K,94,FILLS); pads(S,'ch',t,A,V(60,76,3),52); arp(S,'pl',t,A,64,86,'0.2.1.3.',.5,62); t+=32
    pads(S,'pad',t,B,v,78); bass(S,'ba',t,B,'tres',28,96); drums(S,'dr',t,8,K2,98,FILLS); S.mel('be',t,MB,92); S.mel('ce',t,MB,70,tr=12); pads(S,'ch',t,B,V(60,76,3),64); t+=32
    pads(S,'pad',t,A[:4],v,60); S.mel('ce',t,'B5:4 D6:4 G5:4 F#5:4',66); t+=16
    pads(S,'pad',t,B,v,80); bass(S,'ba',t,B,'tres',28,96); drums(S,'dr',t,8,K2,100,FILLS); S.mel('be',t,MB,94); S.mel('ce',t,MB,70,tr=12); pads(S,'ch',t,B,V(60,76,3),66); arp(S,'pl',t,B,64,88,'0213',.5,64); t+=32
    pads(S,'pad',t,prog('Em9|Em9'),v,56); S.mel('be',t,'B5:1.5 A5:.5 G5:1 E5:5',62); t+=8
    build(S,S.T(t)+2.5,(3.0,.03,4200),.75,'pop',fade=4,loud=-15.5)
def wind(n):
    x=np.random.default_rng(1).standard_normal((n,2)).astype(np.float32); x=eq(x,[(60,-40),(200,-8),(500,0),(900,-6),(2500,-24),(9000,-50)]); t=np.arange(n)/SR; return x*(.35+.3*np.sin(2*np.pi*t/11)+.2*np.sin(2*np.pi*t/4.7+1))[:,None].astype(np.float32)
def train():
    S=Song('train2',126,3); S.part('dr',syn=machine('house','tight'),lv=-17.5,rev=.05); S.part('ba',syn=BS(150),lv=-18,rev=0,side=.5); S.part('sq',syn=poly('saw',2,8,fc=420,fenv=2.4,fdec=.09,fsus=.1,res=.5,a=.002,d=.12,s=.3,r=.06),lv=-21,pan=.15,rev=.1,dly=.3); S.part('pad',syn=PAD(fc=600),lv=-23.5,rev=.3,side=.6)
    S.part('ld',syn=poly('sq',2,6,spread=.3,fc=1000,fenv=1.8,fdec=.4,fsus=.5,a=.008,d=.4,s=.75,r=.15,glide=.02,vib=.005,pw=.4),lv=-18.5,rev=.15,dly=.25); S.part('st',50,lv=-24,rev=.35,side=.4); S.part('tr',syn=machine('80','tight'),lv=-29,pan=-.35,rev=.15)
    A=prog('Dm|Dm|Bb|Bb|F|F|C|C'); B=prog('Gm|Gm|Bb|C|Dm|Dm|A|A'); v=V(55,73,4)
    MA='D5:1 F5:.5 A5:1.5 G5:.5 F5:.5 E5:1 D5:.5 E5:.5 F5:1 D5:1 D5:1 F5:.5 Bb5:1.5 A5:.5 G5:.5 F5:3 r:1 C5:1 F5:.5 A5:1.5 G5:.5 F5:.5 G5:1 A5:.5 G5:.5 F5:1 C5:1 E5:1 G5:.5 C6:1.5 Bb5:.5 A5:.5 G5:3 r:1'
    MB='D5:.5 G5:.5 Bb5:2 A5:1 G5:1.5 F5:.5 G5:2 F5:.5 Bb5:.5 D6:2 C6:1 Bb5:1 A5:1 G5:2 A5:.5 D5:.5 F5:2 A5:1 G5:1.5 F5:.5 D5:2 E5:1 C#5:1 E5:1 A5:1 G5:1.5 F5:.5 E5:2'
    K={36:'X...X...X...X...',42:'..x...x...x...x.',39:'....x.......x...'};K2={36:'X...X...X...X...',38:'....x.......X...',46:'..x...x...x...x.',42:'xo.oxo.oxo.oxo.o',70:'xxxxxxxxxxxxxxxx'}
    T={37:'x.x.....x.x.....',70:'o.oo..o.o.oo..o.'}   # wheels over the joints of the rails
    drums(S,'tr',0,8,T,80,crash=False); arp(S,'sq',0,A,50,76,'0010201002103010',.25,74); pads(S,'pad',16,A[4:],v,54); t=32
    arp(S,'sq',t,A,50,76,'0010201002103010',.25,80); pads(S,'pad',t,A,v,60); drums(S,'dr',t,8,K,98,FILLS); drums(S,'tr',t,8,T,70,crash=False); bass(S,'ba',t,A,'off',36,96); t+=32
    for r in(0,1): arp(S,'sq',t,A,50,76,'0010201002103010',.25,74); pads(S,'pad',t,A,v,64); drums(S,'dr',t,8,K2 if r else K,100,FILL); bass(S,'ba',t,A,'off' if r==0 else 'r16',36,98); S.mel('ld',t,MA,90); r and pads(S,'st',t,A,V(64,82,3),54); t+=32
    def c(t): arp(S,'sq',t,B,50,79,'0120213201202132',.25,74); pads(S,'pad',t,B,v,76); drums(S,'dr',t,8,K2,106,FILLT); bass(S,'ba',t,B,'r16',36,100); S.mel('ld',t,MB,98); pads(S,'st',t,B,V(66,84,3),66)
    c(t); t+=32
    drums(S,'tr',t,8,T,84,crash=False); pads(S,'pad',t,A,v,66); arp(S,'sq',t,A,50,76,'0...2...1...3...',.25,64); pads(S,'st',t,A,V(64,82,3),50); drums(S,'dr',t+16,4,{36:'X...X...X...X...'},84,{38:'x.x.x.x.xxxxXXXX','from':0},4,False); t+=32
    c(t); t+=32; c(t); t+=32
    arp(S,'sq',t,A,50,76,'0010201002103010',.25,70); drums(S,'tr',t,8,T,76,crash=False); drums(S,'dr',t,4,K,90); pads(S,'pad',t,A,v,54); bass(S,'ba',t,A[:4],'off',36,86); t+=32
    build(S,S.T(t)+1,(1.8,.02,5200),.75,'pop',fade=6)
def snow():
    S=Song('snow2',74,4,swing=.06,sub=.25); S.part('pn',8 and 0,8,lv=-17,rev=.35,eq=[(60,-6),(200,0),(3000,0),(9000,-4)],hum=.014); S.part('pad',syn=PAD(fc=480,a=1.3),lv=-22.5,rev=.5); S.part('dr',syn=machine('soft','lofi'),lv=-22,rev=.15); S.part('ba',35,lv=-20,rev=.03); S.part('vc',42,lv=-22,rev=.5,pan=-.2); S.part('be',syn=fm(3.5,1,.3,1.8),lv=-27,pan=.35,rev=.6,dly=.5); S.part('wi',raw=wind,lv=-40)
    A=prog('DM9|Bm7|GM7|A|DM9|F#m7|GM7|Asus4'); B=prog('Em7|A|DM7|Bm7|Em7|A/G|F#m7 Bm7|Em7 A'); v=V(57,73,3)
    MA='F#5:1.5 E5:.5 D5:1 A4:1 B4:.5 D5:.5 F#5:3 D5:1 B4:.5 D5:.5 F#5:1 G5:1 E5:3 r:1 F#5:1.5 E5:.5 D5:1 F#5:1 A5:1.5 G5:.5 E5:2 D5:.5 E5:.5 F#5:1 B5:1 A5:1 E5:3 r:1'
    MB='G5:1.5 F#5:.5 E5:1 B4:1 C#5:.5 E5:.5 A5:3 F#5:1.5 E5:.5 D5:1 A4:1 B4:.5 D5:.5 F#5:3 G5:1.5 F#5:.5 E5:1 G5:1 C#6:1 B5:.5 A5:.5 E5:2 A5:1 C#5:1 D5:2 G5:1 F#5:1 E5:2'
    def lh(t,P,v_=56):
        for a,d,x in P:
            r,pc,b=ch(x); bt=near(b,40); f=near(fifth(x),bt+7); th=near(pc[1],bt+15); L=[bt,f,bt+12,th,bt+19 if False else near(fifth(x),bt+19),th,bt+12,f]
            for k in range(int(d*2)): S.n('pn',t+a+k*.5,1.2,L[k%8],v_*(1.1 if k==0 else .86))
    pads(S,'pad',0,A[:4],v,54); lh(0,A[:4],50); t=16
    lh(t,A); S.mel('pn',t,MA,80); pads(S,'pad',t,A,v,58); t+=32
    K={36:'X......x..x.....',38:'........x.......',42:'o.x.o.x.o.x.o.x.'}
    lh(t,A); S.mel('pn',t,MA,84); pads(S,'pad',t,A,v,62); drums(S,'dr',t,8,K,88,None,crash=False); bass(S,'ba',t,A,'lofi',38,82); S.mel('vc',t,'A3:4 D4:4 B3:4 C#4:4 F#3:4 A3:4 G3:2 B3:2 A3:4',70,expr=True); t+=32
    lh(t,B,58); S.mel('pn',t,MB,90); pads(S,'pad',t,B,v,70); drums(S,'dr',t,8,K,94,None,crash=False); bass(S,'ba',t,B,'lofi',38,86); S.mel('vc',t,'B3:4 C#4:4 A3:4 D4:4 G3:4 A3:4 A3:2 B3:2 B3:2 A3:2',76,expr=True); S.mel('be',t,'r:2 B5:2 r:2 C#6:2 r:2 A5:2 r:2 F#5:2 r:2 B5:2 r:2 E6:2 C#6:2 D6:2 B5:2 C#6:2',64); t+=32
    pads(S,'pad',t,A[:4],v,56); S.mel('vc',t,'F#4:3 E4:1 D4:3 C#4:1 B3:3 D4:1 C#4:4',82,expr=True); lh(t,A[:4],48); t+=16
    lh(t,B,58); S.mel('pn',t,MB,92); pads(S,'pad',t,B,v,72); drums(S,'dr',t,8,K,94,None,crash=False); bass(S,'ba',t,B,'lofi',38,86); S.mel('vc',t,'B3:4 C#4:4 A3:4 D4:4 G3:4 A3:4 A3:2 B3:2 B3:2 A3:2',78,expr=True); t+=32
    lh(t,prog('DM9|Bm7|GM7'),48); S.mel('pn',t,'F#5:1.5 E5:.5 D5:1 A4:1 B4:.5 D5:.5 F#5:3 D5:1.5 E5:.5 F#5:2',70); pads(S,'pad',t,prog('DM9|Bm7|GM7|D'),v,52); S.n('pn',t+12,5,38,54);S.n('pn',t+12.1,5,57,50);S.n('pn',t+12.2,5,66,56);S.n('pn',t+12.35,5,74,58); t+=17
    build(S,S.T(t)+2,(2.8,.03,4800),.75,'soft',fade=2.5,loud=-16)
def akadem():
    S=Song('akadem',121,5); S.part('dr',syn=machine('house','tight'),lv=-17.5,rev=.05); S.part('ba',syn=poly('tri',1,fc=300,fenv=2,fdec=.15,fsus=.3,a=.004,d=.3,s=.7,r=.06,sub=.5),lv=-18,rev=0,side=.45); S.part('pl',syn=poly('saw',3,10,spread=.7,fc=520,fenv=2.6,fdec=.16,fsus=.05,res=.2,a=.002,d=.3,s=.1,r=.15),lv=-20.5,rev=.25,dly=.35,side=.3); S.part('pad',syn=PAD(fc=420,a=.8),lv=-23,rev=.4,side=.65)
    S.part('ep',4,lv=-21.5,rev=.25,fx=lambda x:chorus(x),pan=-.1); S.part('ld',syn=poly('tri',2,5,spread=.3,fc=1800,fenv=1,a=.01,d=.6,s=.8,r=.25,glide=.05,vib=.006),lv=-18.5,rev=.3,dly=.4); S.part('vo',54,lv=-26,rev=.5,side=.4)
    A=prog('Gm9|EbM7|Cm9|F|Gm9|EbM7|Cm9|D7'); B=prog('EbM7|F|Dm7|Gm|EbM7|F|Bb|D7'); v=V(55,72,4)
    MA='D5:1.5 C5:.5 Bb4:1 G4:1 G4:.5 Bb4:.5 D5:3 C5:1.5 D5:.5 Eb5:1 D5:1 C5:1 A4:3 D5:1.5 C5:.5 Bb4:1 D5:1 G5:1.5 F5:.5 D5:2 Eb5:1 D5:.5 C5:.5 Bb4:1 C5:1 A4:2 C5:1 F#5:1'
    MB='G5:2 F5:1 Eb5:1 C5:.5 F5:.5 A5:3 F5:2 E5:1 D5:1 Bb4:.5 D5:.5 G5:3 G5:2 A5:1 Bb5:1 C6:1.5 Bb5:.5 A5:1 F5:1 D5:1 F5:1 Bb5:2 A5:2 F#5:1 D5:1'.replace('E5:1 D5:1 Bb4','Eb5:1 D5:1 Bb4')
    K0={36:'X...X...X...X...'};K={36:'X...X...X...X...',46:'..x...x...x...x.',39:'....x.......x...'};K2={**K,42:'xo.oxo.oxo.oxo.o',70:'oxoxoxoxoxoxoxox',37:'...o..o....o..o.'}
    PL='x..x..x.x..x..x.'
    stab(S,'pl',0,A,V(60,79,3),PL,66); drums(S,'dr',0,8,K0,92,crash=False); t=32
    stab(S,'pl',t,A,V(60,79,3),PL,72); drums(S,'dr',t,8,K,98,FILLS); bass(S,'ba',t,A,'tres',36,96); pads(S,'pad',t,A,v,54); t+=32
    for r in (0,1): stab(S,'pl',t,A,V(60,79,3),PL,66); drums(S,'dr',t,8,K2 if r else K,100,FILLS); bass(S,'ba',t,A,'tres',36,98); pads(S,'pad',t,A,v,62); S.mel('ld',t,MA,86); stab(S,'ep',t,A,v,'X-----......x---',66); t+=32
    def c(t): stab(S,'pl',t,B,V(60,80,3),'x.xx.xx.x.xx.xx.',72); drums(S,'dr',t,8,K2,104,FILL); bass(S,'ba',t,B,'oct',36,98); pads(S,'pad',t,B,v,76); S.mel('ld',t,MB,96); pads(S,'vo',t,B,V(67,84,3),60)
    c(t); t+=32
    pads(S,'pad',t,A,v,72); stab(S,'ep',t,A,v,'X-------x-------',72); S.mel('ld',t,MA,70,tr=-12); drums(S,'dr',t+16,4,{39:'....o.......o...'},88,{38:'x...x...x.x.xxxx','from':0},4,False); t+=32
    c(t); t+=32; stab(S,'pl',t,A,V(60,79,3),PL,66); drums(S,'dr',t,8,K,96); bass(S,'ba',t,A,'tres',36,92); pads(S,'pad',t,A,v,54); t+=32
    build(S,S.T(t)+1,(2.2,.02,5000),.75,'pop',fade=7)
def pusto():
    S=Song('pusto',92,6); S.part('dr',syn=machine('80','gate'),lv=-17,rev=.1); S.part('ba',syn=BS(150),lv=-18.5,rev=0,side=.35); S.part('pad',syn=PAD(),lv=-23,rev=.4,side=.4); S.part('ep',5,lv=-21,rev=.25,fx=lambda x:chorus(x),pan=-.15); S.part('sx',66,lv=-17.5,rev=.4,dly=.2,hum=.014); S.part('gt',28,8,lv=-26,pan=.4,fx=clean,rev=.15,dly=.2); S.part('br',syn=poly('saw',5,18,fc=700,fenv=2,fdec=.4,fsus=.4,a=.02,d=.5,s=.7,r=.25),lv=-23,rev=.3)
    A=prog('Dm7|BbM7|Gm7|Am7|Dm7|BbM7|Gm7|A7'); B=prog('BbM7|C|Am7|Dm|Gm7|C|F|A7'); v=V(53,71,4)
    MA='r:1 A4:.5 D5:.5 F5:1.5 E5:.5 D5:3 r:1 r:1 G4:.5 Bb4:.5 D5:1 F5:1 E5:3 r:1 r:1 A4:.5 D5:.5 F5:1 G5:1 A5:2 F5:1 D5:1 Bb4:1 D5:1 G5:1 F5:1 E5:2 C#5:1 A4:1'
    MB='D5:1 F5:1 A5:1.5 G5:.5 G5:1 E5:1 C5:2 C5:1 E5:1 G5:1.5 F5:.5 F5:1 E5:1 D5:2 D5:1 G5:1 Bb5:1.5 A5:.5 G5:1 E5:1 C5:1 D5:1 F5:2 A5:2 G5:1 E5:1 C#5:2'
    K={36:'X......x..X.....',38:'....X.......X...',42:'x.x.x.x.x.x.x.x.'};K2={36:'X......x..X..x..',38:'....X.......X...',42:'xoxoxoxoxoxoxoxo',46:'......x.........'}
    stab(S,'ep',0,A[:4],v,'X-----x---x-----',70); pads(S,'pad',0,A[:4],v,56); drums(S,'dr',12,1,{},96,FILLT,1,False); t=16
    for r in(0,1): stab(S,'ep',t,A,v,'X-----x---x-----',70); pads(S,'pad',t,A,v,60); drums(S,'dr',t,8,K2 if r else K,98,FILL); bass(S,'ba',t,A,'r8',36,92); stab(S,'gt',t,A,V(60,76,3),'..x...x..x.x..x.',70); S.mel('sx',t,MA,88,expr=True); t+=32
    def c(t): stab(S,'ep',t,B,v,'X-----x---x-----',74); pads(S,'pad',t,B,v,76); drums(S,'dr',t,8,K2,104,FILLT); bass(S,'ba',t,B,'r8',36,98); stab(S,'gt',t,B,V(60,76,3),'..x...x..x.x..x.',74); S.mel('sx',t,MB,98,expr=True); stab(S,'br',t,B,V(62,80,3),'X--.............',76)
    c(t); t+=32
    pads(S,'pad',t,A[:4],v,70); stab(S,'ep',t,A[:4],v,'X-------x-------',66); bass(S,'ba',t,A[:4],'hold',36,76); drums(S,'dr',t+12,1,{},96,FILLT,1,False); t+=16
    c(t); t+=32; c(t); t+=32; stab(S,'ep',t,A[:4],v,'X-----x---x-----',62); pads(S,'pad',t,A[:4],v,54); S.mel('sx',t,'r:1 A4:.5 D5:.5 F5:1.5 E5:.5 D5:4',74,expr=True); S.n('ba',t,3.5,38,80); t+=16
    build(S,S.T(t)+1.5,(2.0,.02,5200),.75,'pop',fade=5)
ALL=dict(most=most,minus=minus,train=train,snow=snow,akadem=akadem,pusto=pusto)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

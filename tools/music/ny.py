from sty import *
from retro import under,trem_,up,sleigh
from jazz import swing,compg,RT,solo,frommid
from night import LEAD,PAD,PLUCK,BS
def bells(S,t,beats,v=92,two=False): [S.n('sb',t+k*(.5 if two else 1),.2,70,v*(1 if k%(4 if two else 2)==0 else .74)) for k in range(int(beats*(2 if two else 1)))]
def fin(S,t,tgt='acou',**k): build(S,S.T(t)+2.5,k.pop('rev',(2.0,.02,5400)),k.pop('dl',.75),tgt,fade=k.pop('fade',1.6),loud=-15.2,mk=.5,**k)
def jingle():   # a big band
    S=Song('jingle',196,61,swing=.24,sub=.5); S.part('tp',56,lv=-18,rev=.2,pan=.15); S.part('t2',56,lv=-21,rev=.2,pan=.3); S.part('tb',57,lv=-20,rev=.2,pan=.35); S.part('as',65,lv=-19,rev=.18,pan=-.25); S.part('ts',66,lv=-20,rev=.18,pan=-.35); S.part('bs',67,lv=-22,rev=.15,pan=-.3); S.part('pn',0,lv=-22,rev=.14,pan=-.15); S.part('ba',32,lv=-18.5,rev=.05); S.part('gt',26,lv=-26,rev=.08,pan=.2); S.part('dr',kit=32,lv=-18.5,rev=.14); S.part('sb',syn=sleigh(),lv=-28,rev=.15,pan=.35); S.part('gl',9,lv=-26,rev=.3); S.part('cl',71,lv=-18,rev=.25,pan=-.1)
    V1=prog('G6|G6|G6|C6|Am7|D7|D7|G6|G6|G6|G7|C6|Am7|D7|D7|G6 D7'); C=prog('G6|G6|G7|G7|C6|G6|A7|D7|G6|G6|G7|G7|C6|G6|D7|G6')
    MV='D5:1 B5:1 A5:1 G5:1 D5:3 D5:.5 D5:.5 D5:1 B5:1 A5:1 G5:1 E5:3 r:1 E5:1 C6:1 B5:1 A5:1 F#5:3 r:1 D6:1 D6:1 C6:1 A5:1 B5:3 r:1 D5:1 B5:1 A5:1 G5:1 D5:3 r:1 D5:1 B5:1 A5:1 G5:1 E5:3 E5:1 E5:1 C6:1 B5:1 A5:1 D6:1 D6:1 D6:1 D6:1 E6:1 D6:1 C6:1 A5:1 G5:2 D6:2'
    MC='B5:1 B5:1 B5:2 B5:1 B5:1 B5:2 B5:1 D6:1 G5:1.5 A5:.5 B5:4 C6:1 C6:1 C6:1.5 C6:.5 C6:1 B5:1 B5:1 B5:.5 B5:.5 B5:1 A5:1 A5:1 B5:1 A5:2 D6:2 B5:1 B5:1 B5:2 B5:1 B5:1 B5:2 B5:1 D6:1 G5:1.5 A5:.5 B5:4 C6:1 C6:1 C6:1.5 C6:.5 C6:1 B5:1 B5:1 B5:.5 B5:.5 D6:1 D6:1 C6:1 A5:1 G5:4'
    def rh(t,P,v=86): n=int(plen(P)/4); swing(S,t,n,v); walk(S,'ba',t,P,38,92); stab(S,'gt',t,P,V(50,64,3),'x...X...x...X...',70,d=.5); bells(S,t,n*4,86); compg(S,'pn',t,P,64,seed=int(t)%97)
    def sect(t,txt,P,v=92,tr=0,leg=.9):   # the block of the saxophones under the tune
        S.mel('as',t,txt,v,tr=tr-12+0,leg=leg); S.mel('ts',t,under(txt,P,tr-12,mind=.4),v*.9,leg=leg); S.mel('bs',t,under(txt,P,tr-12,8,14,mind=.4),v*.85,leg=leg)
    def brass(t,txt,P,v=96,leg=.86): S.mel('tp',t,txt,v,leg=leg); S.mel('t2',t,under(txt,P,0,3,6,.4),v*.9,leg=leg); S.mel('tb',t,under(txt,P,-12,3,9,.4),v*.95,leg=leg)
    rh(0,prog('G6|E7|Am7|D7')); S.mel('gl',0,'B6:1 B6:1 B6:2 B6:1 B6:1 B6:2 r:4 D6:1 C6:1 A5:1 F#5:1',80); brass(8,'r:1.5 A5:.5 r:1 A5:1 r:.5 F#5:.5 A5:.5 C6:.5 D6:2',[(a-8,d,c) for a,d,c in prog('G6|E7|Am7|D7') if a>=8]); t=16
    rh(t,V1); sect(t,MV,V1); S.mel('tp',t,'r:13 r:.5 G5:.5 A5:1 B5:1 r:13.5 B5:.5 A5:1 G5:1 '*1+'r:16 r:16',70) ; t+=64
    rh(t,C,92); brass(t,MC,C); stab(S,'as',t,C,V(58,70,1),'............x.x.',70); t+=64
    K=prog('G6|G6|G7|G7|C6|G6|A7|D7'); rh(t,K,88); solo(S,'cl',t,K,62,86,94,71,.8); S.mel('tb',t,'r:6 B3:1 D4:1 '*4,70); t+=32; rh(t,K,90); solo(S,'pn',t,K,66,90,92,73,.8); t+=32
    C2=up(C,1); rh(t,C2,96); brass(t,MC,C,100); [S.P[p]['ev'].__setitem__(slice(None),[(a,d,q+1 if a>=S.T(t)-.05 else q,v) for a,d,q,v in S.P[p]['ev']]) for p in('tp','t2','tb')]; sect(t,MC,C,90,tr=1); S.mel('gl',t,MC,70,tr=13); t+=64
    E=prog('C#7|F#7|B7 E7|Ab6') if 0 else prog('Db6|Ab6|Eb7|Ab6'); rh(t-16,[(a,d,c) for a,d,c in E][:0]) if 0 else None
    for p,L in(('tp',(80,)),('t2',(75,)),('tb',(68,)),('as',(72,)),('ts',(63,)),('bs',(56,)),('pn',(56,60,63,68)),('ba',(32,)),('dr',(49,36))): [S.n(p,t,.4,y,104) for y in L]; [S.n(p,t+2,2.5,y,104) for y in L]
    t+=5; fin(S,t)
def yolka():   # «В лесу родилась ёлочка»
    S=Song('yolka',126,62); S.part('ce',8,lv=-19,rev=.35,pan=-.15); S.part('mb',10,lv=-22,rev=.4,pan=.2); S.part('fl',73,lv=-19.5,rev=.3,pan=.2); S.part('pz',45,lv=-21,rev=.3,pan=.1); S.part('st',48,lv=-21.5,rev=.35); S.part('v1',48,20,lv=-19,rev=.35,pan=-.3); S.part('hn',60,lv=-22,rev=.3,pan=-.2); S.part('bn',21,8,lv=-20,rev=.18,pan=.15); S.part('ba',32,lv=-19.5,rev=.06); S.part('gt',25,lv=-23,rev=.15,pan=.35); S.part('sb',syn=sleigh(),lv=-28,rev=.2,pan=.3); S.part('dr',kit=0,lv=-21.5,rev=.12); S.part('tp',56,lv=-20,rev=.25); S.part('ch',52,lv=-22,rev=.45); S.part('gl',9,lv=-26,rev=.35)
    P=prog('C|C|C G7|C|F|G7 C|C G7|C'); M='E5:1 E5:1 D5:1 E5:1 C5:1 G4:1 G4:1 G4:1 E5:1 E5:1 F5:1 D5:1 G5:3 G4:1 A4:1 A4:1 F5:1 E5:1 D5:1 C5:1 G4:1 G4:1 E5:1 E5:1 D5:1 E5:1 C5:3 G4:1'; ML=M[:-4]+'r:1'
    D_={36:'X.......X.x.....',38:'....X.......X...',42:'x.x.x.x.x.x.x.x.'}
    def acc(t,P,v=80,dr=True,st='tres'): bass(S,'ba',t,P,'two',38,v+6); stab(S,'gt',t,P,V(55,71,4),'x...x.x.x...x.x.',v*.85,d=.3,roll=.012); bells(S,t,plen(P),88,True); dr and drums(S,'dr',t,int(plen(P)/4),D_,v,FILLS,crash=False)
    arp(S,'mb',0,prog('C|F|G7|C'),72,96,'02132413',.5,70); S.mel('ce',12,'r:3 G5:1',80); bells(S,8,8,70); t=16
    S.mel('ce',t,ML,88,tr=12); S.mel('ce',t,under(ML,P,12),62); stab(S,'pz',t,P,V(52,67,3),'x...x...x...x...',72,d=.3); bass(S,'ba',t,P,'half',38,72); bells(S,t,32,76); S.mel('fl',t+28,'r:3 G4:1',70,tr=12); t+=32
    acc(t,P); S.mel('fl',t,ML,88,tr=12); S.mel('bn',t,ML,84); S.mel('bn',t,under(ML,P),64); S.mel('v1',t,'E5:4 C5:4 D5:4 E5:4 F5:4 E5:4 D5:4 E5:4',62); t+=32
    BR=prog('Am|Em|F|C|Dm|Am|D7|G7'); acc(t,BR,84); S.mel('v1',t,'C6:2 B5:1 A5:1 G5:2 E5:2 A5:2 G5:1 F5:1 E5:3 C5:1 F5:2 E5:1 D5:1 C5:2 E5:2 F#5:1 A5:1 D6:1 C6:1 B5:2 G5:2',88); pads(S,'st',t,BR,V(55,72,4),66); S.mel('hn',t,'A4:4 G4:4 F4:4 E4:4 D4:4 E4:4 D4:4 G4:4',74); S.mel('gl',t,'r:2 E6:1 C6:1 r:2 B5:1 G5:1 r:2 C6:1 A5:1 r:2 G5:1 E5:1 r:2 A5:1 F5:1 r:2 C6:1 A5:1 r:2 A5:1 F#5:1 r:1 G5:1 B5:1 D6:1',70); t+=32
    acc(t,P,86); S.mel('v1',t,ML,90,tr=12); S.mel('v1',t,ML,80); pads(S,'st',t,P,V(55,72,4),66); pads(S,'ch',t,P,V(60,76,3),62); S.mel('hn',t,under(ML,P,-12+12),76); S.mel('ce',t,ML,72,tr=12); t+=32
    Q=up(P,2); S.mel('tp',t-2,'E5:.5 F#5:.5 G5:.5 A5:.5',92); acc(t,Q,94); S.mel('tp',t,ML,94,tr=2); S.mel('bn',t,ML,88,tr=2); S.mel('bn',t,under(ML,P,2),70); S.mel('v1',t,ML,92,tr=14); pads(S,'st',t,Q,V(55,74,4),76); pads(S,'ch',t,Q,V(60,78,3),74); S.mel('hn',t,under(ML,P,2),82); S.mel('gl',t,ML,72,tr=14); t+=32
    E=prog('G|A7|D|D'); acc(t,E[:3],92); S.mel('v1',t,'B5:1 B5:1 G6:1 F#6:1 E6:1 D6:1 C#6:1 A5:1 D6:4',92); S.mel('tp',t,'G5:2 B5:2 A5:2 G5:2 F#5:4',88); pads(S,'st',t,E,V(55,74,4),74); pads(S,'ch',t,E,V(60,78,3),72); S.mel('ce',t+12,'D6:.5 F#6:.5 A6:.5 D7:2.5',76); S.n('ba',t+12,4,38,80); t+=16; fin(S,t)
def shch():   # «Щедрик»
    S=Song('shch',168,63); S.part('ce',8,lv=-18.5,rev=.4,pan=-.2); S.part('pz',45,lv=-20,rev=.35,pan=.2); S.part('v1',48,20,lv=-18.5,rev=.35,pan=-.3); S.part('st',48,lv=-21,rev=.4); S.part('vc',48,40,lv=-19,rev=.3,pan=.3); S.part('cb',48,50,lv=-20,rev=.25); S.part('ch',52,lv=-19,rev=.5); S.part('tb',14,lv=-24,rev=.5); S.part('hn',60,lv=-20,rev=.35,pan=-.15); S.part('dr',kit=17,lv=-18,rev=.18,fx=lambda x:comp(x,-20,3)); S.part('ti',47,lv=-21,rev=.3); S.part('hh',syn=machine('deep','gate'),lv=-24,rev=.1); S.part('gl',9,lv=-24,rev=.35,pan=.25)
    O='Bb5:1 A5:.5 Bb5:.5 G5:1 '; 
    def pat(t,n,ps):
        for p,v,tr in ps: S.mel(p,t,O*n,v,tr=tr,leg=.9)
    H1=prog('Gm|Gm|Gm|Gm',3); H2=prog('Gm|Gm/F|Eb|D',3); H3=prog('Gm|F|Eb|D',3)
    def low(t,P,p='vc',v=84,sus=True,oct_=0): [S.n(p,t+a,d*.97,near(ch(x)[2],48)+oct_,v) for a,d,x in P]
    def dr(t,n,v=96,big=False):
        for b in range(n):
            T=t+b*3; S.n('dr',T,.3,36,v); b%2==1 and S.n('dr',T,.3,38,v*.95); S.n('dr',T+1.5,.2,36,v*.6); big and S.n('dr',T+2.5,.2,38,v*.5); [S.n('hh',T+k*.5,.1,42,80 if k%2==0 else 56) for k in range(6)]; b%8==0 and S.n('dr',T,1,49,v)
            if b%8==7: [S.n('dr',T+1+k*.5,.2,(48,48,45,41)[k],v*.95) for k in range(4)]
    t=0; pat(0,4,[('ce',80,12)]); t=12; pat(t,4,[('ce',82,12),('pz',62,0)]); low(t,H1[:1]*0+[(0,12,'Gm')],'vc',60); t+=12
    pat(t,8,[('ce',80,12),('v1',78,0)]); [low(t+k*12,H2,'vc',78) for k in(0,1)]; S.mel('ch',t,'G4:3 F4:3 Eb4:3 D4:3 G4:3 F4:3 Eb4:3 D4:3',66); t+=24
    # the second voice comes in
    MID='D5:1 D5:.5 D5:.5 C5:.5 Bb4:.5 A4:1 A4:.5 A4:.5 G4:.5 F4:.5 G4:1 G4:.5 G4:.5 A4:.5 Bb4:.5 D4:.5 E4:.5 F#4:.5 G4:.5 A4:.5 Bb4:.5'
    def verse(t,v,big=True):
        pat(t,8,[('v1',v,12),('ce',v-10,12)]); [low(t+k*12,H2,'vc',v) for k in(0,1)]; [low(t+k*12,H2,'cb',v,oct_=-12) for k in(0,1)]; [pads(S,'st',t+k*12,H2,V(55,72,4),v-22) for k in(0,1)]; big and dr(t,8,v+8)
        S.mel('hn',t,'G4:3 A4:3 Bb4:3 A4:3 G4:3 D5:3 C5:3 A4:3',v-8)
    verse(t,88); t+=24
    M3=prog('Bb|F|Gm|D7|Bb|F|Gm|D7',3); S.mel('v1',t,MID+' '+MID,96,tr=12); S.mel('ch',t,MID+' '+MID,84); pads(S,'st',t,M3,V(55,72,4),72); low(t,M3,'vc',90); low(t,M3,'cb',90,oct_=-12); dr(t,8,100,True); S.mel('gl',t,'r:2.5 F6:.5 D6:3 r:3 F#6:3 '*2,70); t+=24
    TOP='G6:1 G6:.5 G6:.5 F6:.5 Eb6:.5 D6:1 D6:.5 D6:.5 C6:.5 Bb5:.5 C6:1 C6:.5 C6:.5 D6:.5 C6:.5 G5:3 '; HT=prog('Gm|Gm|Cm|Gm|Eb|Bb|Cm|D',3)
    S.mel('v1',t,TOP+'G6:1 G6:.5 G6:.5 F6:.5 Eb6:.5 D6:1 D6:.5 D6:.5 C6:.5 Bb5:.5 C6:1 C6:.5 D6:.5 Eb6:.5 C6:.5 D6:3',100); pat(t,8,[('ch',78,0),('ce',80,12)]); pads(S,'st',t,HT,V(55,74,4),80); low(t,HT,'vc',96); low(t,HT,'cb',96,oct_=-12); dr(t,8,106,True); S.mel('hn',t,'D5:3 Bb4:3 C5:3 D5:3 Eb5:3 D5:3 C5:3 A4:3',88); [S.n('ti',t+b*3,.5,43 if b%2==0 else 38,90) for b in range(8)]; t+=24
    pat(t,8,[('ce',72,12),('pz',70,0)]); low(t,[(0,6,'Gm'),(6,6,'Eb'),(12,6,'Cm'),(18,6,'D')],'vc',66); S.mel('ch',t,'D5:6 Bb4:6 C5:6 A4:6',72); [S.n('ti',t+21+k*.25,.25,38,50+k*4) for k in range(12)]; t+=24
    verse(t,98); t+=24; S.mel('v1',t,MID+' '+MID,102,tr=12); S.mel('ch',t,MID+' '+MID,92); pads(S,'st',t,M3,V(55,72,4),80); low(t,M3,'vc',96); low(t,M3,'cb',96,oct_=-12); dr(t,8,106,True); t+=24
    for r in(0,1):
        S.mel('v1',t,TOP+'G6:1 G6:.5 G6:.5 F6:.5 Eb6:.5 D6:1 D6:.5 D6:.5 C6:.5 Bb5:.5 C6:1 C6:.5 D6:.5 Eb6:.5 C6:.5 D6:3',106); pat(t,8,[('ch',90,0),('ce',84,12),('gl',66,12)]); pads(S,'st',t,HT,V(55,74,4),88); low(t,HT,'vc',102); low(t,HT,'cb',102,oct_=-12); dr(t,8,112,True); S.mel('hn',t,'D5:3 Bb4:3 C5:3 D5:3 Eb5:3 D5:3 C5:3 A4:3',96); [S.n('ti',t+b*3,.5,43 if b%2==0 else 38,96) for b in range(8)]; [S.n('tb',t+b*6,5,67 if b%2==0 else 62,80) for b in range(4)]; t+=24
    pat(t,4,[('ce',78,12)]); low(t,[(0,12,'Gm')],'vc',70); S.mel('ch',t,'D5:12',66); S.n('dr',t,1,49,100);S.n('dr',t,1,36,110); t+=12; pat(t,2,[('ce',64,12)]); S.n('ce',t+6,4,79,60);S.n('tb',t+6,5,67,64); t+=9; fin(S,t,'pop',rev=(2.6,.03,5000))
def auld():
    S=Song('auld',84,64); S.part('pn',0,8,lv=-18.5,rev=.28); S.part('vn',18 and 40,lv=-18,rev=.4,pan=-.1,hum=.014); S.part('st',49,lv=-21,rev=.45); S.part('vc',42,lv=-20,rev=.35,pan=.25); S.part('ch',52,lv=-20.5,rev=.5); S.part('gt',25,lv=-22,rev=.2,pan=.35); S.part('ba',35,lv=-20,rev=.05); S.part('dr',kit=8,lv=-21,rev=.2); S.part('hn',60,lv=-21,rev=.4,pan=-.25); S.part('wh',78,lv=-20,rev=.45,pan=.15,hum=.014); S.part('be',14,lv=-27,rev=.5)
    P=prog('F|C7|F F7|Bb|F|C7|Dm Bb|F'); M='F4:1.5 F4:.5 F4:1 A4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 F4:.5 A4:1 C5:1 D5:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 D5:1'; C=M[:0]+'C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 D5:1 C5:1.5 A4:.5 A4:1 C5:1 D5:3 F5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 r:1'
    def pno(t,P,v=62):
        vc=V(53,70,3)
        for a,d,x in P: b=near(ch(x)[2],41); T=vc(x); L=[b,near(fifth(x),b+7),T[0],T[1],T[2],T[1],T[0],T[1]]; [S.n('pn',t+a+k*.5,1.1,L[k],v*(1.08 if k==0 else .84)) for k in range(int(d*2))]
    DR={36:'X.......x.x.....',38:'....x.......x...',42:'x.x.x.x.x.x.x.x.'}
    pno(0,prog('F|Bb|F|C7'),54); S.mel('be',0,'C5:4 D5:4 C5:4 E5:3',60); S.mel('wh',15,'C4:1',76,tr=12); t=16
    pno(t,P); S.mel('wh',t,M,84,tr=12,expr=True); t+=32
    pno(t,P,66); S.mel('vn',t,C,86,tr=12,expr=True); S.mel('vc',t,'F3:4 E3:4 C3:2 Eb3:2 D3:4 F3:4 E3:4 D3:2 F3:2 F3:4',78,expr=True); pads(S,'st',t,P,V(55,74,4),58); strum(S,'gt',t,P,'D...D.DU',.5,62); t+=32
    pno(t,P,70); S.mel('vn',t,M,90,tr=12,expr=True); S.mel('wh',t,under(M,P,12),70); pads(S,'st',t,P,V(55,74,4),68); strum(S,'gt',t,P,'D.DUD.DU',.5,68); bass(S,'ba',t,P,'half',36,86); drums(S,'dr',t,8,DR,84,FILLS,crash=False); S.mel('hn',t,'C4:4 Bb3:4 A3:2 Eb4:2 D4:4 C4:4 Bb3:4 A3:2 F3:2 A3:4',72); t+=32
    Q=up(P,2); [pno(t,Q,76)]; S.mel('ch',t,C,92,tr=2); S.mel('ch',t,under(C,P,2),76); S.mel('ch',t,C,70,tr=-10); S.mel('vn',t,C,94,tr=14,expr=True); pads(S,'st',t,Q,V(55,76,4),80); strum(S,'gt',t,Q,'D.DUD.DU',.5,74); bass(S,'ba',t,Q,'r8',36,90); drums(S,'dr',t,8,DR,98,FILL); S.mel('hn',t,under(C,P,2),84); S.mel('be',t,'D5:4 A4:4 D5:4 E5:4 D5:4 A4:4 E5:4 D5:4',70); t+=32
    pno(t,Q,80); S.mel('ch',t,M.replace('F4:3 D5:1','F4:4'),96,tr=14); S.mel('ch',t,M.replace('F4:3 D5:1','F4:4'),84,tr=2); S.mel('vn',t,M.replace('F4:3 D5:1','F4:4'),96,tr=14,expr=True); pads(S,'st',t,Q,V(55,76,4),86); strum(S,'gt',t,Q,'D.DUD.DU',.5,76); bass(S,'ba',t,Q,'r8',36,94); drums(S,'dr',t,8,DR,104,FILL); S.mel('hn',t,under(M,P,2),90); S.mel('be',t,'D5:4 A4:4 D5:4 E5:4 D5:4 A4:4 E5:4 D5:4',74); t+=32
    pno(t,prog('G|C|G|G'),58); S.mel('wh',t,'D5:1.5 B4:.5 B4:1 G4:1 E5:2 C5:2 B4:1 A4:1 G4:6',76,tr=12,expr=True); pads(S,'st',t,prog('G|C|G|G'),V(55,76,4),58); t+=16; fin(S,t,rev=(2.5,.03,4800),fade=2)
def deck():   # two carols by a brass band in the street
    S=Song('deck',168,65)
    for n,p,pan,lv in(('t1',56,-.3,-18),('t2',56,-.1,-20.5),('hn',60,.15,-20.5),('tb',57,.3,-20),('tu',58,.05,-20)): S.part(n,p,lv=lv,pan=pan,rev=.28,hum=.01)
    S.part('ch',14,lv=-26,rev=.4); S.part('gl',9,lv=-25,rev=.3,pan=-.3); S.part('dr',kit=56 and 0,lv=-23,rev=.2); S.part('sb',syn=sleigh(),lv=-27,rev=.2,pan=.3); S.part('og',19,lv=-27,rev=.4)
    PD=prog('F|F|C7|F|F|F|C7|F|C7|F|F|C|F|F|Bb|F'); MD='C5:1.5 Bb4:.5 A4:1 G4:1 F4:1 G4:1 A4:1 F4:1 G4:.5 A4:.5 Bb4:.5 G4:.5 A4:1.5 G4:.5 F4:1 E4:1 F4:2 '; MD2='G4:1.5 A4:.5 Bb4:1 G4:1 A4:1.5 Bb4:.5 C5:1 G4:1 A4:.5 B4:.5 C5:1 D5:.5 E5:.5 F5:1 E5:1 D5:1 C5:2 '; MD3='C5:1.5 Bb4:.5 A4:1 G4:1 F4:1 G4:1 A4:1 F4:1 D5:.5 D5:.5 D5:.5 D5:.5 C5:1.5 Bb4:.5 A4:1 G4:1 F4:2 '
    D4_=MD+MD+MD2+MD3; PD=prog('F|F|C7 F|C7 F|F|F|C7 F|C7 F|C7|F|F C|G7 C|F|F|Bb F|C7 F'); 
    def band(t,txt,P,v=92,tr=0,drs=True,sd=.8):
        S.mel('t1',t,txt,v,tr=tr,leg=.9); S.mel('t2',t,under(txt,P,0,3,7,.45) if tr==0 else ' '.join(under(txt,P,0,3,7,.45).split()),v*.88,leg=.9,tr=tr); S.mel('hn',t,under(txt,P,0,8,12,.45),v*.86,leg=.92,tr=tr); S.mel('tb',t,under(txt,P,-12,3,9,.45),v*.9,leg=.92,tr=tr); PP=up(P,tr) if tr else P; n=int(plen(P)/4)
        for a,d,x in PP: b=near(ch(x)[2],38); [S.n('tu',t+a+k,.8,b if k%2==0 else (near(fifth(x),b-5)),v) for k in range(int(d))]
        if drs: [grid(S,'dr',t+b*4,38,'X.x.xxx.X.x.xxxx' if b%4==3 else 'X.x.xxx.X.x.x.x.',v*sd*.8) for b in range(n)]; [S.n('dr',t+b*4+k,.3,36,v*.8) for b in range(n) for k in(0,2)]; bells(S,t,n*4,88)
    S.mel('ch',0,'C6:2 A5:2 Bb5:2 G5:2 A5:2 F5:2 C5:4',78); bells(S,8,8,80); t=16
    band(t,D4_,PD); t+=64; band(t,D4_,PD,96); S.mel('gl',t,D4_,70,tr=24); t+=64
    # We wish you a merry Christmas, three in a bar
    W='C4:1 F4:1 F4:.5 G4:.5 F4:.5 E4:.5 D4:1 D4:1 D4:1 G4:1 G4:.5 A4:.5 G4:.5 F4:.5 E4:1 C4:1 C4:1 A4:1 A4:.5 Bb4:.5 A4:.5 G4:.5 F4:1 D4:1 C4:.5 C4:.5 D4:1 G4:1 E4:1 F4:2'; W2='C4:1 F4:1 F4:1 F4:1 E4:2 E4:1 F4:1 E4:1 D4:1 C4:2 G4:1 A4:1 G4:.5 G4:.5 F4:.5 F4:.5 C5:1 C4:1 C4:.5 C4:.5 D4:1 G4:1 E4:1 F4:2'
    PW=prog('F|Bb|G7|C|A7|Dm|Bb C7|F',3); PW2=prog('F|C|G7|C|C7|F C7|Bb C7|F',3)
    def w3(t,txt,P,v=94,tr=12):
        x=' '.join(txt.split()[1:]); S.mel('t1',t-1,txt.split()[0],v,tr=tr); S.mel('t1',t,x,v,tr=tr,leg=.9); S.mel('t2',t,under(x,P,tr,3,7,.45),v*.88,leg=.9); S.mel('hn',t,under(x,P,tr,8,12,.45),v*.86,leg=.9); S.mel('tb',t,under(x,P,0,3,9,.45),v*.9,leg=.9)
        for a,d,c in P: b=near(ch(c)[2],38); S.n('tu',t+a,.9,b,v); d>=3 and [S.n('tu',t+a+k,.7,near(fifth(c),b-5),v*.8) for k in(1,2)]
        for b in range(int(plen(P)/3)): S.n('dr',t+b*3,.3,36,v*.85); [S.n('dr',t+b*3+k,.1,38,v*.6) for k in(1,2,2.5)]; [S.n('sb',t+b*3+k,.1,70,84 if k==0 else 66) for k in range(3)]
    t+=1; w3(t,W,PW); t+=24; w3(t,W2,PW2); t+=24; w3(t,W,PW,100); S.mel('gl',t,' '.join(W.split()[1:]),72,tr=36-12); t+=24
    for p,L in(('t1',(77,)),('t2',(72,)),('hn',(69,)),('tb',(65,)),('tu',(41,)),('dr',(49,36)),('ch',(65,))): [S.n(p,t,3.5,y,100) for y in L]
    t+=4; fin(S,t)
def silent():
    S=Song('silent',54,66); S.part('gt',24,lv=-18.5,rev=.28,pan=-.2); S.part('mb',10,lv=-22,rev=.5,pan=.25); S.part('ch',52,lv=-19.5,rev=.55); S.part('st',49,lv=-21.5,rev=.5); S.part('vc',42,lv=-19,rev=.4,pan=.15,hum=.016); S.part('ob',68,lv=-19.5,rev=.4,hum=.016,pan=-.1); S.part('ba',32,lv=-21,rev=.1); S.part('hp',46,lv=-22,rev=.4,pan=.35)
    P=prog('Bb|Bb|F7|Bb|Eb|Bb|Eb|Bb|F7|Bb|Bb F7|Bb',3); M='F5:.75 G5:.25 F5:.5 D5:1.5 F5:.75 G5:.25 F5:.5 D5:1.5 C6:1 C6:.5 A5:1.5 Bb5:1 Bb5:.5 F5:1.5 G5:1 G5:.5 Bb5:.75 A5:.25 G5:.5 F5:.75 G5:.25 F5:.5 D5:1.5 G5:1 G5:.5 Bb5:.75 A5:.25 G5:.5 F5:.75 G5:.25 F5:.5 D5:1.5 C6:1 C6:.5 Eb6:.75 C6:.25 A5:.5 Bb5:1.5 D6:1.5 Bb5:.5 F5:.5 D5:.5 F5:.75 Eb5:.25 C5:.5 Bb4:3'
    def ar(t,P,p,v=70,c=45,lo=55,hi=72):
        vc=V(lo,hi,3)
        for a,d,x in P:
            b=near(ch(x)[2],c); T=vc(x); L=[b,T[0],T[1],T[2],T[1],T[0]]; [S.n(p,t+a+k*.5,min(1.3,d-k*.5+.05),L[k%6],v*(1.06 if k%3==0 else .84)) for k in range(int(d*2))]
    ar(0,prog('Bb|Eb|F7|Bb',3),'gt',62); S.mel('mb',0,'F6:1 D6:.5 Bb5:1.5 G6:1 Eb6:.5 Bb5:1.5 A5:1 C6:.5 Eb6:1.5 D6:3',62); t=12
    ar(t,P,'gt'); S.mel('ob',t,M,82,expr=True); t+=36
    ar(t,P,'gt',74); S.mel('ch',t,M,84); S.mel('ch',t,under(M,P,mind=.2),68); pads(S,'st',t,P,V(53,72,4),56); S.mel('vc',t,'D4:3 D4:3 C4:3 D4:3 Eb4:3 D4:3 Eb4:3 D4:3 C4:3 Bb3:3 D4:1.5 C4:1.5 Bb3:3',72,expr=True); [S.n('ba',t+a,d*.95,near(ch(x)[2],36),78) for a,d,x in P]; t+=36
    Q=up(P,2); ar(t,Q,'gt',78); ar(t,Q,'hp',66,57,67,84); S.mel('ch',t,M,94,tr=2); S.mel('ch',t,under(M,P,2,mind=.2),78); S.mel('ch',t,M,70,tr=-10); pads(S,'st',t,Q,V(53,74,4),72); S.mel('vc',t,M,80,tr=-10,expr=True); S.mel('mb',t,M,62,tr=14); [S.n('ba',t+a,d*.95,near(ch(x)[2],36),84) for a,d,x in Q]; t+=36
    ar(t,prog('C|F|C',3),'gt',58); S.mel('mb',t,'G6:1 E6:.5 C6:1.5 A6:1 F6:.5 C6:1.5 E6:1 D6:.5 C6:1.5',60); t+=9; fin(S,t,rev=(2.8,.03,4600),fade=2)
def snego():   # an own tune: dance music of the eighties for the holiday
    S=Song('snego',116,67); S.part('dr',syn=machine('80','gate'),lv=-17,rev=.08); S.part('ba',syn=BS(170),lv=-18.5,rev=0,side=.35); S.part('pad',syn=PAD(),lv=-23.5,rev=.35,side=.4); S.part('pl',syn=PLUCK(),lv=-23,rev=.25,dly=.3,pan=.25); S.part('ld',syn=LEAD(),lv=-19,rev=.2,dly=.2); S.part('be',14,lv=-22,rev=.45,pan=-.2); S.part('gl',9,lv=-20.5,rev=.35,dly=.2); S.part('sb',syn=sleigh(),lv=-25,rev=.15,pan=.3); S.part('ch',52,lv=-23,rev=.45); S.part('br',62,lv=-22,rev=.2)
    A=prog('C|Am|F|G|C|Am|Dm|G'); B=prog('F|G|Em|Am|F|G|C|C7'); B2=prog('F|G|Em|Am|F|G|C|C'); v=V(54,72,4)
    MA='G5:1 E5:.5 G5:.5 C6:1.5 B5:.5 A5:1 C6:.5 A5:.5 E5:2 F5:1 A5:.5 F5:.5 C6:1.5 A5:.5 B5:1 A5:.5 G5:.5 D5:2 G5:1 E5:.5 G5:.5 C6:1.5 D6:.5 E6:1 D6:.5 C6:.5 A5:2 F5:1 A5:.5 C6:.5 D6:1.5 C6:.5 B5:3 r:1'
    MB='A5:1.5 C6:.5 F6:1 E6:1 D6:1.5 B5:.5 G5:2 G5:1.5 B5:.5 E6:1 D6:1 C6:3 B5:1 A5:1.5 C6:.5 F6:1 G6:1 D6:1.5 E6:.5 F6:1 D6:1 E6:3 D6:1 C6:2 E5:1 G5:1'; MB2=' '.join(MB.split()[:-3])+' C6:4'.replace('C6:4','C6:2 r:2') if 0 else MB
    K={36:'X...X...X...X...',38:'....X.......X...',42:'..x...x...x...x.'};K2={36:'X...X...X...X.x.',38:'....X.......X...',39:'....o.......o...',46:'..x...x...x...x.',42:'xo.oxo.oxo.oxo.o'}
    arp(S,'pl',0,A[:4],60,88,'02131243',.25,70); S.mel('gl',0,'G6:1 E6:1 C6:2 A6:1 E6:1 C6:2 F6:1 C6:1 A5:2 B5:1 D6:1 G6:2',80); bells(S,0,16,84,True); t=16
    for r in(0,1): arp(S,'pl',t,A,60,88,'02131243',.25,70); pads(S,'pad',t,A,v,64); bass(S,'ba',t,A,'oct',36,94); drums(S,'dr',t,8,K2 if r else K,100,FILL); bells(S,t,32,84,True); S.mel('gl',t,MA,86); r and S.mel('ld',t,MA,74,tr=-12); t+=32
    def c(t,P,tr=0): Q=up(P,tr) if tr else P; arp(S,'pl',t,Q,60,90,'02134321',.25,74); pads(S,'pad',t,Q,v,80); pads(S,'ch',t,Q,V(62,80,3),66); bass(S,'ba',t,Q,'oct',36,100); drums(S,'dr',t,8,K2,106,FILLT); bells(S,t,32,92,True); S.mel('ld',t,MB,96,tr=tr); S.mel('gl',t,MB,78,tr=tr); stab(S,'br',t,Q,V(60,77,3),'X-....x.....x...',78); [S.n('be',t+a,3,near(ch(x)[0],72),70) for a,d,x in Q]
    c(t,B); t+=32; pads(S,'pad',t,A[:4],v,70); S.mel('be',t,'G5:2 C6:2 E6:2 C6:2 A5:2 C6:2 B5:2 D6:2',80); bells(S,t,16,80,True); drums(S,'dr',t+12,1,{},100,FILLT,1,False); arp(S,'pl',t,A[:4],60,88,'0.1.2.3.',.25,64); t+=16
    c(t,B); t+=32; drums(S,'dr',t-1,0,{}); c(t,B2,2); t+=32; c(t,B2,2); t+=32; Z=up(A[:4],2); arp(S,'pl',t,Z,60,88,'02131243',.25,64); pads(S,'pad',t,Z,v,60); S.mel('gl',t,'A6:1 F#6:1 D6:2 B6:1 F#6:1 D6:2 G6:1 D6:1 B5:2 C#6:1 E6:1 A6:2',74); bells(S,t,16,80,True); S.n('be',t+16,4,74,70); S.n('pad',t+16,3,62,60);S.n('pad',t+16,3,66,60);S.n('pad',t+16,3,69,60); t+=19; fin(S,t,'pop',fade=3)
ALL=dict(jingle=jingle,yolka=yolka,shch=shch,auld=auld,deck=deck,silent=silent,snego=snego)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

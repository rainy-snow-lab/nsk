from sty import *
from jazz import frommid,pedal,absd
import mido
def hall(S,total,**k): build(S,total+2.8,k.pop('rev',(2.3,.03,5200)),.75,'acou',fade=k.pop('fade',1.2),loud=-16.5,mk=k.pop('mk',.4),glue=k.pop('glue',(-20,1.6)),**k)
def warp(S,f):   # an accelerando: f(seconds of the score) -> seconds of the piece
    for p in S.P.values(): p['ev']=[(f(t),max(.04,f(t+d)-f(t)),q,v) for t,d,q,v in p['ev']]; p['cc']=[(f(max(0,t)),a,b) for t,a,b in p['cc']]
def swell(S,f):  # the loudness of the whole along the piece
    for p in S.P.values(): p['ev']=[(t,d,q,max(6,min(124,v*f(t)))) for t,d,q,v in p['ev']]
def ramp(pts): a,b=zip(*pts); return lambda t:float(np.interp(t,a,b))
def maslen():
    S=Song('maslen',116,51); S.part('pn',0,lv=-16,rev=.2,hum=0,vel=.04); e,N=frommid(S,'mid/maslen.mid',lambda i,q,a:[('pn',0,.92 if i==1 else .74)],.62); pedal(S,'pn',N,.5); hall(S,e)
def neap():
    S=Song('neap',100,52); S.part('tp',56,lv=-17,rev=.3,pan=.12,hum=0); S.part('fl',73,lv=-22,rev=.35,pan=-.15,hum=0); S.part('hp',46,lv=-21,rev=.3,pan=-.3,hum=0); S.part('pz',45,lv=-18.5,rev=.3,pan=.1,hum=0); S.part('cb',50 and 43,lv=-21,rev=.25,hum=0); S.part('pc',kit=48,lv=-27,rev=.3,hum=0)
    def M(i,q,a):
        if i==1: return [('tp',0,.95)]+([('fl',12,.8)] if a>40 else [])
        if i==2: return [('pc',54-q,.8)]
        return [('pz',0,.8),('hp',0,.66)]+([('cb',-12 if q>50 else 0,.8)] if q<55 else [])
    e,N=frommid(S,'mid/neap.mid',M,.9); hall(S,e)
def album():   # two pieces from the Children's Album
    S=Song('album',70,53)
    for n,p,pan,lv in(('ob',68,-.15,-18),('fl',73,-.2,-19),('cl',71,.15,-20),('bn',70,.25,-21),('vn',48,-.3,-20),('vc',42,.3,-20),('pz',45,.1,-21),('tp',56,.15,-21),('hn',60,-.1,-23),('gl',9,.3,-27)): S.part(n,p,lv=lv,pan=pan,rev=.35,hum=0)
    S.part('pc',kit=48,lv=-26,rev=.25,hum=0)
    e,N=frommid(S,'mid/french.mid',lambda i,q,a:([('ob',0,.9)] if a<18 or a>43 else [('vn',0,.95),('fl',12 if q<76 else 0,.7)]) if i==1 else ([('vc',0,.8)] if q<55 else [('cl',0,.68)])+([('vn',0,.6)] if 18<=a<=43 else []),1.06,hum=True)
    t1=e+1.4; e2,N2=frommid(S,'mid/march.mid',lambda i,q,a:([('fl',12,.85),('cl',0,.8)] if a<11 or 20<a<31 else [('vn',0,.95),('tp',0,.8),('fl',12,.7),('gl',12,.7)]) if i==1 else [('pz',0,.85),('bn',0,.72)]+([('hn',0,.6)] if 11<=a<=20 or a>31 else []),1.0,t0=t1,hum=False)
    b=60/140
    for k in range(int((e2-t1)/b)): S.P['pc']['ev'].append((t1+k*b,.1,38,54 if k%2==0 else 40)); k%4==3 and S.P['pc']['ev'].append((t1+(k+.5)*b,.1,38,36))
    hall(S,e2)
def gymn():
    S=Song('gymn',60,54); S.part('pn',0,8,lv=-16.5,rev=.35,hum=0,vel=.03,eq=[(1200,0),(3500,4),(10000,7)]); S.part('st',49,lv=-25,rev=.6,hum=0,width=1.2); S.part('fl',73,lv=-25,rev=.5,pan=.2,hum=0); e,N=frommid(S,'mid/gymn.mid',lambda i,q,a:[('pn',0,.82 if i==1 else .6)]+([('st',0,.7)] if i==2 else [])+([('fl',0,.6)] if i==1 and a>72 and q>65 else []),1.12); pedal(S,'pn',N,1.5); hall(S,e,rev=(3.0,.035,4200))
def anitra():
    S=Song('anitra',160,55); L=[('v1',48,20,-.45,-18),('v2',48,25,-.2,-21),('va',48,30,.15,-22),('vc',45,40,.35,-20),('vz',45,20,-.3,-20),('cb',45,50,.3,-21)]
    for n,p,b,pan,lv in L: S.part(n,p,b,lv=lv,pan=pan,rev=.3,hum=0)
    S.part('tr',kit=48,lv=-31,rev=.4,hum=0); m=mido.MidiFile('mid/anitra.mid'); R=[]
    for i,t in enumerate(m.tracks): q=[e.note for a,e in absd(t) if e.type=='note_on' and e.velocity]; R.append((i,t.name[:12],len(q),min(q or [0]),max(q or [0])))
    print(R); e,N=frommid(S,'mid/anitra.mid',lambda i,q,a:{1:[('v1',0,.95)],2:[('v2',0,.8)],3:[('v2',0,.7)],4:[('va',0,.75)],5:[('vc',0,.85)],6:[('vc',0,.8)],7:[('cb',0,.85)],8:[('tr',81-q,.7)]}.get(i,[]),1.06,hum=False); hall(S,e)
def king():
    S=Song('king',138,56)
    for n,p,b,pan,lv in(('cz',45,40,.3,-18),('bz',45,50,.35,-19.5),('bn',70,0,.15,-20),('vz',45,20,-.35,-19),('ob',68,0,-.1,-21),('cl',71,0,.1,-22),('v1',48,20,-.4,-18),('va',48,30,.1,-21),('vc',48,40,.3,-20),('tb',57,0,.2,-20),('tu',58,0,.25,-20.5),('tp',56,0,-.1,-20),('hn',60,0,-.25,-21.5),('pi',72,0,-.2,-24)): S.part(n,p,b,lv=lv,pan=pan,rev=.28,hum=0)
    S.part('ti',47,lv=-21,rev=.25,hum=0); S.part('pc',kit=48,lv=-20.5,rev=.3,hum=0); T=146.0; B=60/138
    def M(i,q,a):
        x=a/T; lo=q<57
        if x<.235: return [('cz' if q>43 else 'bz',0,.85),('bn',0,.62)] if lo else [('cz',-12,.55)] if x<.12 else [('vz',0,.6)]
        if x<.47: return [('bz',0,.8),('cz',0,.7)] if lo else [('vz',0,.85),('ob' if (a/B/16)%2<1 else 'cl',0,.72)]
        if x<.70: return [('vc',0,.85),('bz',0,.8),('bn',0,.7)] if lo else [('v1',0,.9),('va',-12,.7),('cl',0,.7),('hn',-12,.6)]
        return [('vc',0,.95),('tu',0 if q>32 else 12,.85),('tb',0 if q>40 else 12,.85)] if lo else [('v1',0,1.0),('tp',0 if q<84 else -12,.85),('hn',-12 if q>64 else 0,.8),('pi',12 if q<92 else 0,.75)]
    e,N=frommid(S,'mid/king.mid',M,1.0,hum=False)
    for k in range(int(e/B)):
        x=k*B/T; t=k*B
        if x>.47 and k%2==0: S.P['ti']['ev'].append((t,.3,42 if k%4==0 else 47,62+50*(x-.47)))
        if x>.60 and k%2==1: S.P['pc']['ev'].append((t,.2,57 if x>.8 and k%4==3 else 38,60+70*(x-.6)))
        if x>.60 and k%4==0: S.P['pc']['ev'].append((t,.3,36,88))
        if x>.70 and k%16==0: S.P['pc']['ev'].append((t,1,49,96))
    g=ramp([(0,.92),(40,1.0),(75,1.22),(110,1.5),(146,1.68)]); G=np.linspace(0,150,3001); C=np.concatenate([[0],np.cumsum((G[1]-G[0])/np.array([g(x) for x in G[:-1]]))]); w=lambda t:float(np.interp(t,G,C))
    swell(S,ramp([(0,.72),(36,.84),(70,.95),(100,1.08),(146,1.18)])); warp(S,w); hall(S,w(e),rev=(1.9,.025,5600),glue=(-18,1.8))
def arab():
    S=Song('arab',76,57); S.part('pn',0,0,lv=-16.5,rev=.28,hum=0,vel=.03,eq=[(1500,0),(4000,3),(10000,5)]); S.part('hp',46,lv=-24,rev=.4,pan=-.3,hum=0); e,N=frommid(S,'mid/arab.mid',lambda i,q,a:[('pn',0,.84 if i==1 else .66)]+([('hp',0,.6)] if i==2 else []),.94); pedal(S,'pn',N,.8); hall(S,e,rev=(2.6,.03,4800))
def entert():
    S=Song('entert',82,46); S.part('pn',1,lv=-16,rev=.12,hum=0,eq=[(60,-3),(200,0),(1000,1),(3500,2),(9000,-2)]); S.part('ba',58,lv=-24,rev=.12,hum=0); q=60/72*.86
    e,N=frommid(S,'mid/entert.mid',lambda i,y,a:[('pn',0,.9 if i==1 else .7)]+([('ba',0 if y>33 else 12,.7)] if i==2 and y<50 else []),.86,cut=168*q-.05,hum=False); build(S,e+2,(1.2,.015,5600),.75,'acou',fade=1.2,loud=-15.5,mk=.5)
ALL=dict(maslen=maslen,neap=neap,album=album,gymn=gymn,anitra=anitra,king=king,arab=arab,entert=entert)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): ALL[k]()

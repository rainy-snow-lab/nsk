# python chk.py module [names]: notes that fight (a semitone or a minor ninth held together for a quarter of a second or more), and lengths of the tunes
import sys,importlib,eng,sty,collections
M=importlib.import_module(sys.argv[1]); names=sys.argv[2:] or list(M.ALL); NM=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']; nn=lambda y:NM[int(y)%12]+str(int(y)//12-1); LOG=[]
o=eng.Song.mel
def mel(s,p,t,txt,*a,**k): n=sty.parse(txt)[1]; LOG.append((p,t,n)); return o(s,p,t,txt,*a,**k)
eng.Song.mel=mel
def fake(S,total,*a,**k):
    E=[]
    for nm,P in S.P.items():
        if P['bank']==128 or nm in('dr','tr','tb','tm','sh','sb') and P['syn'] or nm=='be' and P['prog']==113: continue
        E+=[(t,t+d,q,nm) for t,d,q,v in P['ev'] if d>.18]
    E.sort(); act=[]; C=collections.Counter(); ex={}
    for e in E:
        act=[x for x in act if x[1]>e[0]+.02]
        for x in act:
            ov=min(x[1],e[1])-max(x[0],e[0]); i=abs(x[2]-e[2])
            if ov>.24 and i in(1,13,25) and x[3]!=e[3]: 
                k=tuple(sorted((x[3],e[3]))); C[k]+=ov; ex.setdefault(k,[]).append((round(ov,1),round(e[0],1),nn(x[2])+'/'+nn(e[2])))
        act.append(e)
    print(f'== {S.name} {total:.0f}s', '; '.join(f"{a}+{b} {v:.1f}s "+' '.join(f'{t}:{n}' for o_,t,n in sorted(ex[(a,b)],reverse=True)[:3]) for (a,b),v in C.most_common(7)))
    bad=[(p,t,n) for p,t,n in LOG if abs(n/4-round(n/4))>1e-6 and abs(n/3-round(n/3))>1e-6]; print('   odd lengths:',bad[:12]); LOG.clear()
for m in(M,sty,eng): m.build=fake
for k in names: M.ALL[k]()

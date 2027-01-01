# patterns: how a rhythm section plays a row of chords
from eng import *
def prog(txt,bar=4):
    """'Am|F|C G|E7' -> [(t, length, chord)]"""
    o=[];t=0
    for b in txt.replace('\n','').split('|'):
        c=b.split()
        if not c: continue
        for x in c: o.append((t,bar/len(c),x)); t+=bar/len(c)
    return o
def plen(P): return P[-1][0]+P[-1][1]
def at(P,t):
    for a,d,c in P:
        if a<=t+1e-6<a+d: return c
    return P[-1][2]
AC={'X':1.0,'x':.82,'o':.5,',':.34}
def grid(S,p,t,key,s,v=100,step=.25,d=None):
    s=s.replace(' ','').replace('|','')
    for i,c in enumerate(s):
        if c in AC: S.n(p,t+i*step,d or step*.9,key,v*AC[c])
def drums(S,p,t,bars,kit,v=100,fill=None,every=8,crash=True,skip=()):
    """kit: {key: one or two bars of sixteenths}; the last bar of every group gets the fill"""
    for b in range(bars):
        f=fill and (b+1)%every==0
        for k,s in kit.items():
            s=s.replace(' ',''); L=len(s)//16 or 1; w=s[(b%L)*16:(b%L)*16+16]
            if f and k not in(36,35): w=w[:fill.get('from',8)]+'.'*16 if k!=49 else w
            grid(S,p,t+b*4,k,w[:16],v)
        if f:
            for k,s in fill.items():
                if k!='from': grid(S,p,t+b*4,k,s,v)
        if crash and b%every==0: S.n(p,t+b*4,.3,49,v*.92)
FILL={38:'........x.xXX.XX','from':8}
FILLT={38:'........XX......',48:'..........XX....',45:'............XX..',41:'..............XX','from':8}
FILLS={38:'............xxXX','from':12}
def bass(S,p,t,P,st='r8',c=36,v=92,bar=4):
    for i,(a,d,x) in enumerate(P):
        b=near(ch(x)[2],c); b=b+12 if b<c-5 else b; r=b; f=near(fifth(x),r+5); nx=near(ch(P[(i+1)%len(P)][2])[2],c); T=t+a
        if st=='r8':
            for k in range(int(d*2)): S.n(p,T+k*.5,.44,r,v*(1 if k%4==0 else .86))
        elif st=='r8w':   # eighths that walk into the next chord
            n=int(d*2)
            for k in range(n): q=r if k<n-2 else (r+near(nx-r,0)//2 if False else (nx+(2 if nx<r else -2) if k==n-2 else nx+(1 if nx<r else -1))); S.n(p,T+k*.5,.44,q,v*(1 if k%4==0 else .86))
        elif st=='r16':
            for k in range(int(d*4)): S.n(p,T+k*.25,.2,r+(12 if k%8 in(6,) else 0),v*(1 if k%4==0 else .78))
        elif st=='oct':
            for k in range(int(d*2)): S.n(p,T+k*.5,.4,r+(12 if k%2 else 0),v*(1 if k%2==0 else .8))
        elif st=='off':
            for k in range(int(d)): S.n(p,T+k+.5,.36,r,v)
        elif st=='hold': S.n(p,T,d*.97,r,v)
        elif st=='half':
            for k in range(0,int(d),2): S.n(p,T+k,1.8,r if k==0 else f,v*(1 if k==0 else .88))
        elif st=='lofi':
            S.n(p,T,1.4 if d>=4 else d*.6,r,v)
            if d>=4: S.n(p,T+1.75,.5,r,v*.7); S.n(p,T+2.5,1.1,f if f-r<9 else f-12,v*.85); S.n(p,T+3.75,.25,nx+(1 if nx<r else -1),v*.6)
            elif d>=2: S.n(p,T+1.5,.45,f if f-r<9 else f-12,v*.75)
        elif st=='tres':
            for k,l in((0,1.4),(1.5,1.4),(3,.9)):
                if k<d: S.n(p,T+k,min(l,d-k),r,v*(1 if k==0 else .88))
        elif st=='two':   # root and fifth of a polka or a march
            for k in range(int(d)): S.n(p,T+k,.55,r if k%2==0 else (f-12 if f-12>=c-9 else f),v*(1 if k%2==0 else .88))
        elif st=='waltz': S.n(p,T,.9,r if (a/bar)%2<1 else (f-12 if f-12>=c-9 else f),v)
        elif st=='walk': S.r.random()
def walk(S,p,t,P,c=40,v=88,lo=28,hi=52):
    """a walking bass: the root on one, chord tones and steps between, a semitone or a step into the next root"""
    cur=near(ch(P[0][2])[2],c)
    for i,(a,d,x) in enumerate(P):
        r,pc,b=ch(x); nx=P[(i+1)%len(P)][2]; n=int(round(d)); q=near(b,cur) if i else cur; q=q+12 if q<lo else q-12 if q>hi else q; L=[q]
        tg=near(ch(nx)[2],q); tg=tg+12 if tg<lo else tg-12 if tg>hi else tg; ap=tg+(1 if S.r.random()<.45 and tg<q else -1 if tg>=q else 2 if S.r.random()<.5 else 1)
        if n>=4:
            up=tg>q or (tg==q and q<c); tones=sorted(y for y in range(lo,hi+1) if y%12 in pc); ab=[y for y in tones if y>q] if up else [y for y in tones if y<q][::-1]
            if len(ab)<2: ab=[y for y in tones if y<q][::-1] if up else [y for y in tones if y>q]
            a1=ab[0]; a2=ab[1] if abs(ab[1]-tg)<9 else ab[0]; 
            if a2==ap: a2=a1;a1=(q+a2)//2 if abs(q-a2)>2 else a1
            L+=[a1,a2]+[ap]*(n-3) if n==4 else [a1,a2]+[ab[0]]*(n-4)+[ap]
        elif n==3: L+=[sorted([y for y in range(lo,hi+1) if y%12 in pc],key=lambda y:abs(y-(q+tg)/2)-(y!=q)*.5)[0],ap]
        elif n==2: L+=[ap if ap!=q else near(fifth(x),q)]
        for k,y in enumerate(L):
            S.n(p,t+a+k,.92,y,v*(1 if k%2==0 else .93))
            if S.r.random()<.10 and k<n-1: S.n(p,t+a+k+.5,.3,y,v*.5)
        cur=L[-1]
def pads(S,p,t,P,vc,v=70,leg=.99):
    for a,d,x in P:
        for q in vc(simp(x)): S.n(p,t+a,d*leg,q,v)
def stab(S,p,t,P,vc,s,v=80,step=.25,d=.3,roll=0):
    """chords in a rhythm; the row of steps goes round and round"""
    s=s.replace(' ','').replace('|',''); n=int(round(plen(P)/step)); last=None;q=[]
    for i in range(n):
        c=s[i%len(s)]
        if c not in AC and c!='-': continue
        x=at(P,i*step)
        if x!=last: q=vc(x);last=x
        k=1
        if c in AC:
            while i+k<n and s[(i+k)%len(s)]=='-': k+=1
            for j,y in enumerate(q): S.n(p,t+i*step+j*roll,max(d,k*step*.95) if k>1 else d,y,v*AC[c]*(1-.03*(len(q)-1-j)))
def arp(S,p,t,P,lo,hi,s='0123',step=.25,v=80,d=None,vel='X,o,'):
    for a,l,x in P:
        r,pc,_=ch(x); T=[y for y in range(lo,hi+1) if y%12 in pc]; f=next((i for i,y in enumerate(T) if y%12==r),0)
        for k in range(int(round(l/step))):
            c=s[(int(round(a/step))+k)%len(s)]
            if c=='.': continue
            i=f+int(c,16); y=T[i] if i<len(T) else T[i%len(T)]+12*(i//len(T)) if False else T[min(i,len(T)-1)]
            S.n(p,t+a+k*step,d or step*.9,y,v*AC.get(vel[k%len(vel)],.7))
def power(S,t,P,pat,pl='gl',pr='gr',ml=None,mr=None,c=45,v=96,step=.5,add=12):
    """two guitars: X and x long power chords, o palm-muted ones (on the muted parts)"""
    pat=pat.replace(' ','').replace('|',''); n=int(round(plen(P)/step))
    for i in range(n):
        q=pat[i%len(pat)]
        if q not in 'Xxo,': continue
        x=at(P,i*step); r0,pc,b=ch(x); r=near(b if b!=r0 else r0,c); r=r+12 if r<40 else r; k=1
        while i+k<n and pat[(i+k)%len(pat)]=='-': k+=1
        mu=q in 'o,' and ml; notes=[r] if mu and q==',' else [r,r+7 if b==r0 else near(r0,r+5)]+([r+add] if add and not mu else [])
        for a,b_ in((pl,ml),(pr,mr)):
            for j,y in enumerate(notes): S.n(b_ if mu else a,t+i*step+j*.006,(k*step*.97 if not mu else step*.55),y,v*AC[q if q!='o' else 'x'])
def strum(S,p,t,P,pat='D.DU.UDU',step=.5,v=78,lo=45,hi=69,d=None):
    """an open guitar: the strings one after another, down and up"""
    n=int(round(plen(P)/step))
    for i in range(n):
        q=pat[i%len(pat)]
        if q not in 'DUdu': continue
        x=at(P,i*step); r,pc,b=ch(x); bt=near(b,lo+2); bt=bt+12 if bt<lo-5 else bt; L=[bt]+[y for y in range(bt+4,hi) if y%12 in pc][:5]; L=L if q in 'Dd' else L[::-1][:4]; k=1
        while i+k<n and pat[(i+k)%len(pat)] in '-.': k+=1
        for j,y in enumerate(L): S.n(p,t+i*step+j*.018,d or k*step*.95,y,v*(1 if q in 'DU' else .66)*(1-.04*j)*(1 if q in 'Dd' else .86))
def copyp(S,t0,t1,to,only=None):
    raise NotImplementedError
def clash(S,mel,P0,t0,tol=1.0):
    """long melody notes that fight with the chord: semitone against a chord tone above or below it"""
    L,_=parse(mel); bad=[]
    for a,d,q,k in L:
        x=at(P0,a); pc=ch(x)[1]
        for y in q:
            if d>=tol and y%12 not in pc and any((y-z)%12 in(1,) for z in pc): bad.append((round(a,2),y,x))
    return bad

"""Independent check of Theorem 4, Corollary 2 and Table 2 of The Grammar of Actuality.

Written by Claude (Opus 5.6) on December 31, 2026, apart from grammar_recovery.py, ChatGPT's script, and without its code.
Python 3, standard library only, assertions on (no -O). About one minute.

A term is a nonzero bit mask, a support a frozenset of terms. For every support on n = 2, 3, 4 pins it computes the
answers after every restriction (S required, D forbidden) and groups the supports by them. In each group it asserts
that the formula of Theorem 4 gives one and the same support, that this support is in the group, and that it is
contained in every other member. It then takes every pair of bounds r, b from 0 to n and asserts that the answers tell
all supports apart exactly when r and b meet the bounds of Corollary 2.
"""
def fam(n): return list(range(1,1<<n))
def resp(F,S,D,five):
    k=[q for q in F if q&S==S and not q&D]
    if not k: return None
    u=0;i=-1;s=0
    for q in k:
        u|=q;i&=q
        if q&(q-1)==0: s|=q
    return (u,i,s) if five else (u,i)
pc=lambda x:bin(x).count('1')
def core(F,b,five,n):
    out=set()
    for T in range(1<<n):
        if pc(T)<=b+1:
            G=[q for q in F if not q&T]
            out|={q for q in G if not any(r!=q and r&q==q for r in G)}
    if five: out|={q for q in F if q&(q-1)==0}
    return frozenset(out)
for n in (2,3,4):
    T=fam(n); full=1<<n
    allF=[frozenset(t for i,t in enumerate(T) if c>>i&1) for c in range(1,1<<len(T))]
    table=[]
    for five in (0,1):
        for b in range(0,n-1):
            R=[(S,D) for S in range(full) for D in range(full) if not S&D and pc(D)<=b]
            cls={}
            for F in allF: cls.setdefault(tuple(resp(F,S,D,five) for S,D in R),[]).append(F)
            for v in cls.values():
                c={core(F,b,five,n) for F in v}; assert len(c)==1; c=c.pop()
                assert c in v and all(c<=F for F in v)      # least support, in the class itself
            table.append((five,b,len(cls)))
        # joint bounds, all pairs (r,b)
        for r in range(n+1):
            for b in range(n+1):
                R=[(S,D) for S in range(full) for D in range(full) if not S&D and pc(S)<=r and pc(D)<=b]
                seen=set(); ok=True
                for F in allF:
                    k=tuple(resp(F,S,D,five) for S,D in R)
                    if k in seen: ok=False;break
                    seen.add(k)
                assert ok==(r>=n-1 and b>=max(0,n-2-five)),(n,five,r,b)
    for five,b,c in table: print(f'n={n}, forbidden pins up to {b}, '+('all five tests' if five else 'basic answers')+f': {c:,} groups')
    print(f'n={n}: least supports as in Theorem 4; bounds as in Corollary 2 for every r, b up to {n}')
print('All checks passed.')

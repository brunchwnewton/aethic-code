#!/usr/bin/env python3
"""softwall_paired_summary.py: combine output files of softwall_paired (runs with different seeds) and print t^(1/4) F_t with its
standard error at each step size, the paired differences between step sizes, and the paired changes from t = 100.
Run: python3 softwall_paired_summary.py paired_0_3_seed154501.txt paired_0_3_seed154502.txt"""
import sys,math
T=[25,50,100,200,400,800,1600,3200,6400]; H=['0.0025','0.005','0.01','0.02']
tot={}
for f in sys.argv[1:]:
    for l in open(f):
        if not l.startswith('R'): continue
        a=l.split(); k=(int(a[1]),int(a[2])); v=[float(x) for x in a[3:]]
        tot[k]=[x+y for x,y in zip(tot.get(k,[0]*7),v)]
def ms(s,q,n): m=s/n; return m,math.sqrt(max(q/n-m*m,0)/n)
n=tot[(0,0)][6]; print('paths',int(n))
for l in (0,1,2,3):
    print('step',H[l],' '.join('%.4f(%.4f)'%ms(tot[(l,q)][0],tot[(l,q)][1],n) for q in range(9)))
for l in (1,2,3):
    print('step',H[l],'minus 0.0025 (paired):',' '.join('%+.1e(%.0e)'%ms(tot[(l,q)][2],tot[(l,q)][3],n) for q in range(9)))
print('change from t=100, paired, step 0.0025:',' '.join('%d: %+.4f(%.4f)'%((T[q],)+ms(tot[(0,q)][4],tot[(0,q)][5],n)) for q in range(9)))

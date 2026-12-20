"""Prepare derived quantities from the two public SPARC viewer tables or the original table.
CSV header order: name,T,D,dD,method,i,di,L,dL,Re,Se,h,S0,HI,Rhi,V,dV,Q
Also reads a space-separated SPARC_Lelli2016c.mrt with the 18 fields followed by references.
No fits. The output is a table of derived coordinates, not the original catalog.
"""
import csv,math,sys
from pathlib import Path
from collections import Counter
fn=Path(sys.argv[1])
rows=[]
for l in fn.read_text(encoding='utf8',errors='replace').splitlines():
    if fn.suffix=='.csv':
        a=next(csv.reader([l]))
    elif '|' in l:
        a=[x.strip().replace(',','') for x in l.strip().strip('|').split('|')]
    else:
        a=l.split()
    if len(a)<18 or a[0] in ('galaxy','name'): continue
    name=a[0]
    try: T,D,dD,method,i,di,L,dL,Re,Se,h,S0,HI,Rhi,V,dV,Q=map(float,a[1:18])
    except ValueError: continue
    assert 0<i<=90 and 1<=Q<=3 and D>0 and h>0 and L>0
    rows.append((name,D,i,L,h,HI,V,dV,int(Q),int(method),Rhi))
assert len(rows)==len(set(r[0] for r in rows))==175
print('All rows',len(rows),'positive flat speed',sum(r[6]>0 for r in rows),'quality',dict(Counter(r[8] for r in rows)))
# Cross-check all eight pilot tuples preserved in the archive, if a path is supplied.
if len(sys.argv)>2:
    import ast,re
    block=re.search(r'(?ms)^_V36_SPARC_T1 = (\{.*?^\})',Path(sys.argv[2]).read_text()).group(1)
    pilot=ast.literal_eval(block)
    assert len(pilot)==8
    t={r[0]:r[1:9] for r in rows}
    assert all(t[k]==v for k,v in pilot.items())
    print('Matched',len(pilot),'pilot tuples in v46.2')
selected=[r for r in rows if r[8]<=2 and r[2]>=30]
print('Inclination >= 30, quality 1/2:',len(selected))
log=math.log10
with open('diagnostics.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['galaxy','quality','distance_class','sini','log_V','log_M','log_h','log_L36','gas_fraction','theta_HI_arcmin','log_D','log_V4_over_GM_a0','log_h_over_V2','log_M_over_h2','log_L_over_h2','d_min_deg','split_min_kms'])
    vmax=max(r[6] for r in selected)
    for name,D,i,L,h,HI,V,dV,Q,method,Rhi in selected:
        if V<=0: continue
        M=(.5*L+1.33*HI)*1e9
        v,m,H,g=log(V),log(M),log(h),log(L*1e9)
        theta=math.degrees(math.atan(Rhi/(1000*D)))*60 if Rhi>0 else None
        G=4.30091e-6 # kpc (km/s)^2 / solar mass, a0=1.2e-10 m/s^2 expressed in (km/s)^2/kpc
        a0=1.2e-10*3.085677581491367e13
        vals=[math.sin(math.radians(i)),v,m,H,g,1.33*HI*1e9/M,theta,log(D),4*v-m-log(G*a0),H-2*v,m-2*H,g-2*H,math.degrees(math.acos(V/vmax)),2*math.sqrt(vmax**2-V**2)]
        w.writerow([name,Q,method]+[format(x,'.14g') if x is not None else '' for x in vals])

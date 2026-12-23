"""Verify the six short-edition catalogue RMS entries by reaggregation, without refitting."""
from pathlib import Path
import csv,math,statistics
source=Path(__file__).resolve().parents[1]/"short-replay"
with (source/"replay.csv").open() as f:
    rows=list(csv.DictReader(f))
with (source/"gas.csv").open() as f:
    gas=list(csv.DictReader(f))
targets={'F3_j3False':46.21,'F0_j3False':47.49,
         'F3_j0False':23.19,'F0_j0False':20.91,'F3_j0True':23.12,'F0_j0True':20.86}
assert set(targets)=={r['k'] for r in rows}
for k, target in targets.items():
    pts=[r for r in rows if r['k']==k]
    count=sum(int(r['nt']) for r in pts)
    assert count==1079 and len({r['n'] for r in pts})==len(pts)==132
    val=math.sqrt(math.fsum(float(r['sse']) for r in pts)/count)
    assert round(val,2)==target,(k,val,target)
    print(f'{k} pooled RMS from {count} points: {val:.2f} km/s')
ratio=statistics.median(float(r['half_ratio']) for r in gas)
assert len(gas)==132 and round(100*ratio)==53
print(f'Median gas half-mass radius ratio: {ratio:.4f}')
print('These are checks on the archived forecast summaries. No new fits or new test sample.')


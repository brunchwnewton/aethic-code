#!/usr/bin/env python3
"""gold_risk_tables.py -- turns the output files of gold_risk_sim.py into the table of the paper and a text summary.
Usage: python3 gold_risk_tables.py <directory with cell_*.json> <output .tex> <output .txt> [<pairs_landmark.json from gold_risk_pairs.py>]
With the fourth argument the two Pairs columns of the table are those of the landmark check (R1394); the text summary keeps the
idealized check of the first draft, and adds 95% Wilson intervals for the selection frequencies the paper quotes."""
import sys, json, glob, os
import numpy as np

d, out_tex, out_txt = sys.argv[1], sys.argv[2], sys.argv[3]
LM = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else None
from scipy import stats
wil = lambda k, n: tuple(100 * v for v in stats.binomtest(int(k), int(n)).proportion_ci(0.95, method='wilson'))
extra = []; null_wrong = null_n = 0
cells = {}
for p in sorted(glob.glob(os.path.join(d, 'cell_*.json'))):
    J = json.load(open(p)); cells.setdefault((J['truth'], J['r'], J['N']), []).extend(J['res'])

rows, txt = [], []
txt.append('truth r N reps fail% | chose F1 F2 F3 | stepwise rule F1 F2 F3 | F3b over F2 | median of the median gains F2-F1, F3-F2; share of replications with a mean gain below -1 | median kappa(F2) omega(F3) | matched pairs share, pairs per replication, sign-test power')
for key in sorted(cells):
    truth, r, N = key; R = cells[key]; n = len(R)
    ch = [sum(x['chosen'] == f for x in R) / n for f in ('F1', 'F2', 'F3')]
    chs = [sum(x['chosen_step'] == f for x in R) / n for f in ('F1', 'F2', 'F3')]
    mpw, mpn = sum(x['mp_w'] for x in R), sum(x['mp_n'] for x in R)
    # power of a one-sided sign test at 5% within each replication
    from scipy import stats
    pw = np.mean([ (x['mp_n'] > 0 and stats.binomtest(x['mp_w'], x['mp_n'], 0.5, alternative='greater').pvalue < 0.05) for x in R])
    kap = np.median([x['par_F2'][4] for x in R]); om = np.median([x['par_F3'][5] for x in R])
    b3b = np.mean([x['b3b2'] for x in R]); d21 = np.median([x['m21'] for x in R]); d32 = np.median([x['m32'] for x in R])
    wild = np.mean([x['d21'] < -1 or x['d32'] < -1 for x in R])
    fs = 100 * np.mean([x['fail_share'] for x in R])
    txt.append('%d %.1f %4d %d %.1f | %.3f %.3f %.3f | step %.3f %.3f %.3f | %.3f | %+.4f %+.4f wild %.3f | %.2f %.2f | %.3f %.1f %.3f' % (truth, r, N, n, fs, ch[0], ch[1], ch[2], chs[0], chs[1], chs[2], b3b, d21, d32, wild, kap, om, mpw / max(mpn, 1), mpn / n, pw))
    if LM is not None:
        m = LM['%d_%.1f_%d' % (truth, r, N)]; rows.append((truth, r, N, ch, b3b, kap, om, m['share'], m['power']))
    else:
        rows.append((truth, r, N, ch, b3b, kap, om, mpw / max(mpn, 1), pw))
    k1 = sum(x['chosen'] != 'F1' for x in R); k3 = sum(x['chosen'] == 'F3' for x in R)
    if truth == 1:
        null_wrong += k1; null_n += n
        extra.append('truth 1 r %.1f N %4d: a larger family chosen in %d of %d = %.1f%% (95%% Wilson %.2f%% to %.2f%%)' % ((r, N, k1, n, 100 * k1 / n) + wil(k1, n)))
    if truth == 2:
        extra.append('truth 2 r %.1f N %4d: F3 chosen, with no timing effect present, in %d of %d = %.1f%% (95%% Wilson %.2f%% to %.2f%%)' % ((r, N, k3, n, 100 * k3 / n) + wil(k3, n)))

names = {1: 'capacity alone', 2: 'with protective scalar', 3: 'with prerequisite timing'}
L = []
last = None
for truth, r, N, ch, b3b, kap, om, mps, pw in rows:
    if last is not None and last != (truth, r): L.append(r'\addlinespace')
    lead = (names[truth] if last is None or last[0] != truth else '') 
    rr = ('%.1f' % r) if last != (truth, r) else ''
    z = lambda v: ('%.2f' % v).replace('-0.00', '0.00')
    L.append('%s & %s & %d & %.1f & %.1f & %.1f & %.1f & %s & %s & %.2f & %.1f \\\\' % (lead, rr, N, 100 * ch[0], 100 * ch[1], 100 * ch[2], 100 * b3b, z(kap), z(om), mps, 100 * pw))
    last = (truth, r)
open(out_tex, 'w').write('\n'.join(L) + '\n')
extra.append('truth 1, six rows pooled: a larger family chosen in %d of %d = %.2f%% (95%% Wilson %.2f%% to %.2f%%; the rows differ, so the pooled interval is descriptive)' % ((null_wrong, null_n, 100 * null_wrong / null_n) + wil(null_wrong, null_n)))
txt += ['', 'Monte Carlo intervals for the frequencies quoted in the paper'] + extra
open(out_txt, 'w').write('\n'.join(txt) + '\n')
print('\n'.join(txt))

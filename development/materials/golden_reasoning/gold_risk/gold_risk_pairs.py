#!/usr/bin/env python3
"""gold_risk_pairs.py -- the matched-pairs check of "Does Capacity Predict Failure?" (gold_risk.tex), in two versions.

Usage: python3 gold_risk_pairs.py <directory with cell_*.json> <output .txt> [<output .json, read by gold_risk_tables.py>]

Added in R1394 (Dec 18 2026) after the review of that day asked that the check distinguish level from slope and use a landmark.

The populations of gold_risk_sim.py are regenerated from the recorded seeds, without refitting any model (the fits draw no random
numbers, so the stream is the same).  For each population the script
  (a) recomputes the idealized check of the first draft, pairs formed on the TRUE growth rates and the TRUE protective slopes from year 1,
      and compares the counts with those stored in the cell files, which confirms that the regeneration is exact;
  (b) computes the landmark check that an analyst could run: only held-out systems still running after year L = 5 are eligible; the level
      and the slope of each system's log reading are estimated by least squares from its NOISY readings of years 1..L; systems are sorted
      by growth of capacity and paired with a neighbour, each system in at most one pair, when the growth rates are within five percent;
      a pair is kept when one member is lower in fitted level at year L by at least 0.1 and lower in fitted slope by at least 0.02
      (so that the fitted paths do not cross after the landmark); the pair is dropped if both fail in the same year or neither fails
      by year 25; a member that does not fail by year 25 is counted as outlasting one that does.
Reported for each cell: the pooled share of kept pairs in which the lower member fails first, the mean number of kept pairs per
population, and the share of populations in which a one-sided sign test at 0.05 rejects one half.

Changed in R1396 (Dec 18 2026) after the second review of that day.  (1) The match is stated on both quantities that the paper names, the
capacity at the landmark x_L and the mean growth of capacity up to it, each within five percent in the sense that the logarithm of the ratio
is at most 0.05 in absolute value; the systems are ordered by x_L and taken two at a time in that order.  In these simulations x_t = g t, so
x_L = g L, the two conditions are one, the order is the order by g, and the pairs are those of the R1394 version (the summary's shares, pair
counts and rejection rates are unchanged, which the run confirms against pairs_landmark.json when that file is present).  (2) The counts the
review asked for are reported: per population, the systems eligible at the landmark, the pairs offered, the pairs matched, the matched pairs
ordered in level and slope, the ordered pairs dropped because both members fail in the same year, those dropped because neither fails by
year 25, and the pairs kept.  No record is censored before year 25 in these simulations.
"""
import sys, json, glob, os, math
import numpy as np
from scipy import stats
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_risk_sim as S

L = 5
def landmark_pairs(D, idx):
    g, first, lt = D['g'][idx], D['first'][idx], D['ltaur'][idx]
    t = np.arange(1, L + 1); tc = t - t.mean()
    slope = (lt[:, :L] * tc).sum(axis=1) / (tc ** 2).sum()
    level = lt[:, :L].mean(axis=1) + slope * (L - t.mean())             # fitted log reading at year L
    ok = np.where(first >= L)[0]                                         # still running after year L (first is the 0-based failing year)
    xL = g * L; growth = g                                               # capacity at the landmark and mean growth up to it (x_t = g t here)
    order = ok[np.argsort(xL[ok], kind='stable')]; wins = n = 0
    c = dict(eligible=len(ok), offered=0, matched=0, ordered=0, tie_same_year=0, neither_fails=0)
    for a, b in zip(order[0::2], order[1::2]):
        c['offered'] += 1
        if abs(math.log(xL[a] / xL[b])) > 0.05 or abs(math.log(growth[a] / growth[b])) > 0.05: continue
        c['matched'] += 1
        dl, ds = level[a] - level[b], slope[a] - slope[b]
        if not ((dl <= -0.1 and ds <= -0.02) or (dl >= 0.1 and ds >= 0.02)): continue
        c['ordered'] += 1
        lo, hi = (a, b) if dl < 0 else (b, a)
        if first[lo] == first[hi]:
            c['neither_fails' if first[lo] >= S.T else 'tie_same_year'] += 1; continue
        n += 1; wins += first[lo] < first[hi]
    return wins, n, c

d, out = sys.argv[1], sys.argv[2]
out_json = sys.argv[3] if len(sys.argv) > 3 else None; store = {}
lines = ['truth r N | idealized check reproduced from the seeds | landmark check: pooled share, pairs per population, sign-test rejections (95% Wilson interval) | per population: eligible, offered, matched, ordered, same-year ties, neither fails, kept']
allok = True
prev = json.load(open(out_json)) if out_json and os.path.exists(out_json) else None; unchanged = True
for p in sorted(glob.glob(os.path.join(d, 'cell_*.json'))):
    J = json.load(open(p)); rng = np.random.default_rng(J['seed'])
    same = True; W = Nn = 0; rej = 0; C = {}
    for rep in J['res']:
        D = S.simulate(J['N'], J['truth'], J['r'], rng)
        perm = rng.permutation(J['N']); te = perm[J['N'] // 2:]
        w0, n0 = S.matched_pairs(D, te)
        same &= (int(w0) == rep['mp_w'] and int(n0) == rep['mp_n'] and abs(float((D['first'] < S.T).mean()) - rep['fail_share']) < 1e-12)
        w, n, c = landmark_pairs(D, te); W += w; Nn += n
        for k, v in c.items(): C[k] = C.get(k, 0) + v
        rej += (n > 0 and stats.binomtest(int(w), int(n), 0.5, alternative='greater').pvalue < 0.05)
    R = len(J['res']); allok &= same
    lo, hi = stats.binomtest(int(rej), R).proportion_ci(0.95, method='wilson')
    lines.append('%d %.1f %4d | %s | %.3f %.1f %.3f (%.3f to %.3f) | %.1f %.1f %.1f %.1f %.2f %.2f %.1f' % (J['truth'], J['r'], J['N'], 'identical' if same else 'DIFFERENT', W / max(Nn, 1), Nn / R, rej / R, lo, hi,
                 C['eligible'] / R, C['offered'] / R, C['matched'] / R, C['ordered'] / R, C['tie_same_year'] / R, C['neither_fails'] / R, Nn / R))
    key = '%d_%.1f_%d' % (J['truth'], J['r'], J['N'])
    store[key] = dict(share=W / max(Nn, 1), pairs=Nn / R, power=rej / R)
    if prev is not None: unchanged &= (key in prev and all(abs(prev[key][k] - store[key][k]) < 1e-12 for k in ('share', 'pairs', 'power')))
    store[key]['counts'] = {k: v / R for k, v in C.items()}
lines.append('ALL CELLS REPRODUCED' if allok else 'SOME CELL NOT REPRODUCED')
if prev is not None: lines.append('SHARES, PAIR COUNTS AND REJECTION RATES UNCHANGED FROM THE STORED SUMMARY' if unchanged else 'SOME FIGURE DIFFERS FROM THE STORED SUMMARY')
open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
if out_json: json.dump(store, open(out_json, 'w'), indent=0, sort_keys=True)

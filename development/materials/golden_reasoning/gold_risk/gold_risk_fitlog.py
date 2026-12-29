#!/usr/bin/env python3
"""gold_risk_fitlog.py -- what the optimizer reported for the fits of "Does Capacity Predict Failure?" (gold_risk.tex).

Usage: python3 gold_risk_fitlog.py run <cell_*.json> <output .json>        refit one stored cell and log the optimizer
       python3 gold_risk_fitlog.py collect <output .txt> <directory with cell_*.json> <fitlog_*.json...>  the summary quoted in the paper

Added in R1396 (Dec 18 2026) after the second review of that day asked that optimizer failures and boundary solutions be reported
separately.  gold_risk_sim.py keeps the best of two or three starts whether or not the optimizer reports convergence and stores only the
parameters.  This script regenerates each population from the recorded seed, repeats every fit with the same calls, and records for each
family (a) whether the kept fit reported convergence, (b) how many of its starts did not, and (c) which parameters of the kept fit lie at a
bound.  It also checks that the refitted parameters equal the stored ones exactly, so that what is logged belongs to the fits in the cells.
The fits draw no random numbers, so the random stream is the one gold_risk_sim.py used.
"""
import sys, json, os
import numpy as np
from scipy.optimize import minimize
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_risk_sim as S

FAMS = ('F1', 'F2', 'F3', 'F3b')
NAMES = ['B', 's', 'G', 'theta', 'kappa', 'last']        # last: omega for F3, delta for F3b

def fit_logged(fam, D, idx):
    f = lambda p: -S.loglik_rows(p, fam, D, idx).sum()
    best = None; nfail = 0
    for st in S.STARTS[fam]:
        res = minimize(f, np.array(st, dtype=float), method='L-BFGS-B', bounds=S.BOUNDS[fam])
        nfail += (not res.success)
        if best is None or res.fun < best.fun: best = res
    at = [NAMES[i] + ('_lo' if abs(v - lo) < 1e-9 else '_hi') for i, (v, (lo, hi)) in enumerate(zip(best.x, S.BOUNDS[fam]))
          if abs(v - lo) < 1e-9 or abs(v - hi) < 1e-9]
    return best.x, bool(best.success), int(nfail), at

def run(cell, out):
    J = json.load(open(cell)); rng = np.random.default_rng(J['seed']); log = []; same = True
    for rep in J['res']:
        D = S.simulate(J['N'], J['truth'], J['r'], rng)
        perm = rng.permutation(J['N']); tr = perm[: J['N'] // 2]
        row = {}
        for fam in FAMS:
            x, ok, nfail, at = fit_logged(fam, D, tr)
            same &= ([float(v) for v in x] == rep['par_' + fam])
            row[fam] = dict(converged=ok, starts_not_converged=nfail, at_bound=at)
        log.append(row)
    json.dump(dict(truth=J['truth'], N=J['N'], r=J['r'], seed=J['seed'], identical_to_stored=bool(same), log=log), open(out, 'w'))
    print(os.path.basename(cell), 'refitted parameters identical to the stored ones:', same)

def collect(out, celldir, paths):
    lines = ['truth r N | refit identical to stored | per family: kept fits that reported no convergence / kept fits with a parameter at a bound (of 200), then the bounds met']
    tot = {f: [0, 0, 0] for f in FAMS}; allsame = True
    for p in sorted(paths):
        J = json.load(open(p)); allsame &= J['identical_to_stored']; parts = []
        for f in FAMS:
            nc = sum(not r[f]['converged'] for r in J['log']); nb = sum(bool(r[f]['at_bound']) for r in J['log'])
            which = {}
            for r in J['log']:
                for a in r[f]['at_bound']: which[a] = which.get(a, 0) + 1
            tot[f][0] += nc; tot[f][1] += nb; tot[f][2] += len(J['log'])
            parts.append('%s %d/%d %s' % (f, nc, nb, ' '.join('%s:%d' % kv for kv in sorted(which.items()))))
        lines.append('%d %.1f %4d | %s | %s' % (J['truth'], J['r'], J['N'], 'identical' if J['identical_to_stored'] else 'DIFFERENT', ' ; '.join(parts)))
    lines.append('TOTAL over %d populations per family: ' % tot['F1'][2] + ' ; '.join('%s no convergence %d, at a bound %d' % (f, tot[f][0], tot[f][1]) for f in FAMS))
    lines.append('share of kept fits with a parameter at a bound: ' + ' ; '.join('%s %.1f%%' % (f, 100.0 * tot[f][1] / tot[f][2]) for f in FAMS))
    # the figures the paper quotes
    def cnt(J, f, pred): return sum(any(pred(a) for a in r[f]['at_bound']) for r in J['log'])
    Js = [json.load(open(p)) for p in sorted(paths)]
    for f in ('F2', 'F3'):
        lines.append('%s: kappa at a bound in %d of %d kept fits' % (f, sum(cnt(J, f, lambda a: a.startswith('kappa')) for J in Js), sum(len(J['log']) for J in Js)))
    lines.append('F3: omega at a bound in %d of %d kept fits; under the third truth omega at its upper bound 1 in %d of %d' % (
        sum(cnt(J, 'F3', lambda a: a.startswith('last')) for J in Js), sum(len(J['log']) for J in Js),
        sum(cnt(J, 'F3', lambda a: a == 'last_hi') for J in Js if J['truth'] == 3), sum(len(J['log']) for J in Js if J['truth'] == 3)))
    gen = {1: 'F1', 2: 'F2', 3: 'F3'}
    for J in Js:
        f = gen[J['truth']]; k = cnt(J, f, lambda a: a[0] in 'BsG' or a.startswith('theta'))
        lines.append('generating family %s under truth %d, r %.1f, N %4d: B, s, G or theta at a bound in %d of %d = %.1f%%' % (f, J['truth'], J['r'], J['N'], k, len(J['log']), 100.0 * k / len(J['log'])))
    # where G or theta is at a bound in the generating family: is the ratio G/theta^2 still where the interior fits have it?
    lines.append('generating family, median of log(G/theta^2) over the kept fits: G at its upper bound or theta at its upper bound | G at its lower bound | G and theta interior')
    for J in Js:
        f = gen[J['truth']]; C = json.load(open(os.path.join(celldir, 'cell_t%d_n%d_r%s.json' % (J['truth'], J['N'], ('%.1f' % J['r']).replace('.', '')))))
        up, lo, mid = [], [], []
        for rep, row in zip(C['res'], J['log']):
            v = rep['par_' + f][2] - 2 * rep['par_' + f][3]; at = row[f]['at_bound']
            (lo if 'G_lo' in at else up if ('G_hi' in at or 'theta_hi' in at) else mid).append(v)
        med = lambda v: ('%.2f (n=%d)' % (float(np.median(v)), len(v))) if v else 'none'
        lines.append('%s under truth %d, r %.1f, N %4d: %s | %s | %s' % (f, J['truth'], J['r'], J['N'], med(up), med(lo), med(mid)))
    lines.append('ALL REFITS IDENTICAL TO THE STORED CELLS' if allsame else 'SOME REFIT DIFFERS FROM THE STORED CELL')
    open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))

if __name__ == '__main__':
    if sys.argv[1] == 'run': run(sys.argv[2], sys.argv[3])
    else: collect(sys.argv[2], sys.argv[3], sys.argv[4:])

#!/usr/bin/env python3
"""softwall_table.py (R1394) -- builds mc_table.tex for softwall_gold.tex from the output files of softwall_mc (run_all.sh).
Usage: python3 softwall_table.py <directory with run_*.txt> <output .tex> <output summary .txt>"""
import sys, re, os
d, out_tex, out_txt = sys.argv[1], sys.argv[2], sys.argv[3]
ROWS = [('run_-1_1.txt', '$(-1, 1)$'), ('run_0_0.txt', '$(0, 0)$'), ('run_0_1.txt', '$(0, 1)$'), ('run_1_1.txt', '$(1, 1)$'), ('run_0_3.txt', '$(0, 3)$'),
        ('run_0_1_halfstep.txt', '$(0, 1)$, step $0.01$'), ('run_0_3_halfstep.txt', '$(0, 3)$, step $0.01$')]
def parse(p):
    L = open(p).read().strip().split('\n')
    head = L[0]; vals = []
    for l in L[1:7]:
        m = re.search(r't\^\(1/4\) F_t = ([0-9.]+) \(se ([0-9.]+)\)', l); vals.append((float(m.group(1)), float(m.group(2))))
    m = re.search(r'= ([+-][0-9.]+) \(se ([0-9.]+)\)', L[7]); paired = (float(m.group(1)), float(m.group(2)))
    return head, vals, paired
tex = [r'\begin{table}[ht]', r'\centering', r'\small',
       r'\caption{Monte Carlo estimates of $t^{1/4}F_t(\mu, d)$ at $\sigma = 1$, with standard errors in units of the last digit in parentheses. The start $(0, 1)$ uses $10^6$ paths at the step $0.02$ and every other row $2 \times 10^5$. The six horizons of a row are read off the same paths, so the entries of a row are not independent. The last two rows repeat two starts on independent paths with the step halved.}',
       r'\label{tab:mc}', r'\begin{tabular}{@{}lcccccc@{}}', r'\toprule', r'Start $(\mu, d)$ & $t = 25$ & $50$ & $100$ & $200$ & $400$ & $800$ \\', r'\midrule']
txt = []
for i, (f, name) in enumerate(ROWS):
    head, vals, paired = parse(os.path.join(d, f))
    if i == 5: tex.append(r'\addlinespace')
    cells = ' & '.join('$%.3f\\,(%d)$' % (v, max(1, int(round(se * 1000)))) for v, se in vals)
    tex.append('%s & %s \\\\' % (name, cells))
    txt.append('%s | %s | paired 800 minus 100: %+.4f (se %.4f), that is %.1f standard errors' % (head, '  '.join('%.4f(%.4f)' % v for v in vals), paired[0], paired[1], paired[0] / paired[1]))
tex += [r'\bottomrule', r'\end{tabular}', r'\end{table}']
import math
for full, half, name in (('run_0_1.txt', 'run_0_1_halfstep.txt', '(0, 1)'), ('run_0_3.txt', 'run_0_3_halfstep.txt', '(0, 3)')):
    _, a, pa = parse(os.path.join(d, full)); _, b, pb = parse(os.path.join(d, half))
    z = [(x[0] - y[0]) / math.hypot(x[1], y[1]) for x, y in zip(a, b)]
    txt.append('start %s, step 0.02 minus step 0.01 at the six horizons, in standard errors of the difference: %s (the horizons of a run share paths, so this is one comparison and not six)' % (name, ' '.join('%+.1f' % v for v in z)))
    if name == '(0, 3)':
        m = (pa[0] + pb[0]) / 2; se = math.hypot(pa[1], pb[1]) / 2
        txt.append('start (0, 3): mean of the two paired differences 800 minus 100: %+.4f (se %.4f), that is %.1f standard errors' % (m, se, m / se))
open(out_tex, 'w').write('\n'.join(tex) + '\n'); open(out_txt, 'w').write('\n'.join(txt) + '\n'); print('\n'.join(txt))

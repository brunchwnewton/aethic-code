"""r520_ring_diagnosis.py -- R1431: why the reading by rings fails, and whether a principle rather than a patch can mend it.

Uses the fit script's data, kernels and cached readout controls (run r520_sparc_leaf_fits.py first) and prints:
 1. how concentrated the failure of the reading by rings (ro_F3_j3, radius fitted) is, and the radii of its worst galaxies;
 2. the reading by rings at the arena radius ell = C sqrt(G M_b / A), nothing fitted per galaxy, and its worst galaxies;
 3. a scan of one population scale s on the arena radius: the calibrators' last speed against their flat speed Vf, and the
    pooled outer error, showing that no common scale reaches the flat speeds;
 4. the reading point to point with no renormalization (surface brightness kept, as conservation of light along rays gives),
    at the arena radius and self-consistently with the mass the leaf keeps;
 5. the same reading with the radius fitted (ro_F3_j0): the mass it keeps, its radius, and the baryonic Tully-Fisher scatter
    if the lost mass is read as a magnification.

Run:  python3 r520_ring_diagnosis.py --data DATA --cache CACHE   (seconds, after the fit script has filled CACHE)
"""
import argparse, math, os, pickle, sys
import numpy as np
from scipy.stats import spearmanr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r520_sparc_leaf_fits as M

ap = argparse.ArgumentParser()
ap.add_argument('--data', default=os.path.join(HERE, 'data'))
ap.add_argument('--cache', default=os.path.join(HERE, 'cache'))
a = ap.parse_args()

gals = M.load(a.data)
byname = {g['name']: g for g in gals}
KI = M.KernelImg(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz'))))
KRs = {'F3_j3': M.KernelReadout(dict(np.load(os.path.join(a.cache, 'r520_kernel_img.npz'))))}
for n in ('F0_j3', 'F3_j0', 'F0_j0'):
    KRs[n] = M.KernelReadout(dict(np.load(os.path.join(a.cache, 'r520_kernel_readout_%s.npz' % n))))
RO = pickle.load(open(os.path.join(a.cache, 'r520_readout_controls.pkl'), 'rb'))
calib = [c for c in gals if c['calib']]
fc = [g for g in gals if g['ntrain'] is not None]
pre = {g['name']: None for g in gals}
for g in gals:
    basis = M.baryon_basis(g)
    pre[g['name']] = (basis, M.decompose_baryons(KI, g, basis))


def A_wo(g):
    return 10 ** float(np.mean([math.log10(c['Vf'] ** 4 / (M.G * c['Mb'])) for c in calib if c['name'] != g['name']]))


def curve(g, ell, name, jac, renorm=False):
    basis, D = pre[g['name']]
    gas, star, Ms = M.readout_curves(KRs[name], jac, g, D, basis, ell, renorm)
    return np.sqrt(np.clip(gas + star, 0, None)), Ms


def pooled(res):
    v = np.concatenate(list(res.values()))
    return math.sqrt(float(np.mean(v ** 2))), float(v.mean())


# 1
r = RO['ro_F3_j3']
tot = sum(float(np.sum(x ** 2)) for x in r.values())
rows = sorted(((float(np.sum(x ** 2)) / tot, k) for k, x in r.items()), reverse=True)
worst = [k for _, k in rows]
print('1. reading by rings, radius fitted: pooled %.2f km/s; the worst 5 / 10 / 20 galaxies carry %.2f / %.2f / %.2f of the squared error'
      % (pooled(r)[0], sum(s for s, _ in rows[:5]), sum(s for s, _ in rows[:10]), sum(s for s, _ in rows[:20])))
for kd in (5, 10):
    drop = set(worst[:kd])
    print('   without its worst %2d: ' % kd + '; '.join('%s %.2f' % (key, pooled({n: v for n, v in RO[key].items() if n not in drop})[0])
                                                    for key in ('ro_F3_j3', 'ro_F3_j0_norm', 'ro_F0_j0_norm')))
for s, k in rows[:5]:
    g = byname[k]
    print('   %-10s share %.3f  fitted ell %5.1f kpc = %.2f of the last radius  mean outer residual %+6.1f km/s'
          % (k, s, RO['info']['ro_F3_j3'][k]['ell'], RO['info']['ro_F3_j3'][k]['ell'] / g['R'][-1], float(np.mean(r[k]))))

# 2
ar, arl = {}, {}
for name, C in (('F3_j3', 3.0), ('F0_j3', 4 / math.pi)):
    ar[name] = {}
    for g in fc:
        ell = C * math.sqrt(M.G * g['Mb'] / A_wo(g))
        arl[(name, g['name'])] = ell
        ar[name][g['name']] = curve(g, ell, name, 3)[0][g['ntrain']:] - g['V'][g['ntrain']:]
    print('2. reading by rings at the arena radius, %s: pooled %.2f km/s, mean signed outer residual %+.1f' % ((name,) + pooled(ar[name])))
for k in worst[:5]:
    print('   %-10s fitted ell %5.1f -> mean residual %+6.1f;  arena ell %5.1f -> %+6.1f'
          % (k, RO['info']['ro_F3_j3'][k]['ell'], float(np.mean(r[k])), arl[('F3_j3', k)], float(np.mean(ar['F3_j3'][k]))))

# 3
A_all = 10 ** float(np.mean([math.log10(c['Vf'] ** 4 / (M.G * c['Mb'])) for c in calib]))
best = (1e9, None, None)
print('3. one population scale s on the arena radius, reading by rings with F3:')
for s in np.geomspace(0.3, 3.0, 25):
    mis = np.mean([math.log10(max(curve(c, s * 3 * math.sqrt(M.G * c['Mb'] / A_all), 'F3_j3', 3)[0][-1], 1e-3) / c['Vf']) for c in calib])
    p = pooled({g['name']: curve(g, s * 3 * math.sqrt(M.G * g['Mb'] / A_all), 'F3_j3', 3)[0][g['ntrain']:] - g['V'][g['ntrain']:] for g in fc})[0]
    print('   s %.2f: calibrators mean log10(v_last / Vf) %+.3f; forecast pooled %.2f km/s' % (s, mis, p))
    if mis > best[0] or best[1] is None:
        best = (mis, s, p) if best[1] is None or mis > best[0] else best
print('   the calibrators come closest to their flat speeds at s = %.2f, still %+.3f dex short' % (best[1], best[0]))

# 4
for name, C in (('F3_j0', 3.0), ('F0_j0', 4 / math.pi)):
    for mode in ('catalogue mass', 'kept mass'):
        res, mr = {}, []
        for g in fc:
            A = A_wo(g)
            ell = C * math.sqrt(M.G * g['Mb'] / A)
            if mode == 'kept mass':
                for _ in range(60):
                    new = C * math.sqrt(M.G * curve(g, ell, name, 0)[1] / A)
                    if abs(new / ell - 1) < 1e-6:
                        break
                    ell = 0.5 * (ell + new)
            v, Ms = curve(g, ell, name, 0)
            res[g['name']] = v[g['ntrain']:] - g['V'][g['ntrain']:]
            mr.append(Ms / g['Mb'])
        print('4. point to point, not renormalized, %s, arena radius from the %s: pooled %.2f km/s; leaf mass / M_b median %.3f'
              % (name, mode, pooled(res)[0], float(np.median(mr))))

# 5
inf = RO['info']['ro_F3_j0']
ks = list(inf)
mr = np.array([inf[k]['mass_ratio'] for k in ks])
erd = np.array([inf[k]['ell'] / byname[k]['Rd'] for k in ks])
Mb = np.array([byname[k]['Mb'] for k in ks])
Vf = np.array([byname[k]['Vf'] for k in ks])
ok = Vf > 0


def btf(m):
    x, y = np.log10(Vf[ok]), np.log10(m[ok])
    A_ = np.vstack([x, np.ones_like(x)]).T
    c = np.linalg.lstsq(A_, y, rcond=None)[0]
    return float(np.std(y - A_ @ c)), float(c[0])


print('5. point to point, not renormalized, radius fitted (ro_F3_j0): pooled %.2f km/s; leaf mass / M_b median %.3f (quartiles %.3f-%.3f);'
      ' ell / Rd median %.2f' % (pooled(RO['ro_F3_j0'])[0], np.median(mr), *np.percentile(mr, [25, 75]), np.median(erd)))
print('   baryonic Tully-Fisher scatter / slope: catalogue masses %.3f dex / %.2f; masses divided by the implied magnification %.3f dex / %.2f'
      % (*btf(Mb), *btf(Mb * mr)))
rho, p = spearmanr(np.log10(1 / mr[ok]), np.log10(Mb[ok]))
print('   Spearman(log magnification, log M_b) = %.2f (p %.1e)' % (rho, p))

# 6. the reading of a thin layer: a disk of finite thickness, read as a volume density of projective degree q, carries the surface
#    factor sec^j chi with j = -(q + 1): a measure in three dimensions (q = -4) gives j = 3, the reading by rings; a function on the
#    events (q = 0) gives j = -1; the surface density read as a function (j = 0) ignores that the chart also maps the thickness.
import sympy as sp
X, Y, Z, l = sp.symbols('X Y Z ell', positive=True)
rr = sp.sqrt(X ** 2 + Y ** 2 + Z ** 2 + l ** 2)
print('6. leaf thickness per image thickness at the plane: %s (cos chi); image area per leaf area on the plane: sec^3 chi'
      % sp.simplify(sp.diff(l * Z / rr, Z).subs(Z, 0)))
_, rar, _ = M.algebraic_forecast(gals, M.nu_rar, M.A0_UNIT / M.KPC_TO_MS2)
RW = pickle.load(open(os.path.join(a.cache, 'r520_readout_weights.pkl'), 'rb'))
for key in ('rw_F0_jm1', 'rw_F3_jm1'):
    alt = RW[key]
    ks = sorted(set(alt) & set(rar))
    ge = M.bootstrap_gain({k: rar[k] for k in ks}, {k: alt[k] for k in ks})
    inf = RW['info'][key]
    print('   %s (radius fitted, renormalized): pooled %.2f km/s; against the empirical relation %+.1f%% [%+.1f, %+.1f]; radius at a bound in %d'
          % (key, pooled(alt)[0], 100 * ge[0], *(100 * ge[1]), sum(x['at_lo'] or x['at_hi'] for x in inf.values())))
for n in ('F3_jm1', 'F0_jm1'):
    KRs[n] = M.KernelReadout(dict(np.load(os.path.join(a.cache, 'r520_kernel_readout_%s.npz' % n))))
for name, C in (('F3_jm1', 3.0), ('F0_jm1', 4 / math.pi)):
    for rn in (True, False):
        res, mr = {}, []
        for g in fc:
            v, Ms = curve(g, C * math.sqrt(M.G * g['Mb'] / A_wo(g)), name, -1, rn)
            res[g['name']] = v[g['ntrain']:] - g['V'][g['ntrain']:]
            mr.append(Ms / g['Mb'])
        ks = sorted(set(res) & set(rar))
        ge = M.bootstrap_gain({k: rar[k] for k in ks}, {k: res[k] for k in ks})
        print('   %s at the arena radius, nothing fitted per galaxy, %s: pooled %.2f km/s; leaf mass / M_b median %.3f; against the empirical relation %+.1f%% [%+.1f, %+.1f]'
              % (name, 'renormalized' if rn else 'not renormalized', pooled(res)[0], float(np.median(mr)), 100 * ge[0], *(100 * ge[1])))

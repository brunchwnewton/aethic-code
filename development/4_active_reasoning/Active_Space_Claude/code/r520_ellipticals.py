#!/usr/bin/env python3
"""r520_ellipticals.py -- a check of Paper III, Section 3 (December 22, 2026).

Paper III's law of galaxies on the inner parts of massive elliptical galaxies (the SLACS strong lenses), nothing fitted.

Stars: a Hernquist sphere of mass M and scale a = R_e/1.8153.
Law, compact form at every radius (variant A; for an extended round body the paper defines no rays' part, so this is an approximation):
    V^2(r) = G M(<r)/r + (G M/l) g(r/l),    l = 3 sqrt(G M/(c H0)),    H0 = 70 km/s/Mpc.
Spread source, variant B: the compact form at the field radius for the stellar mass inside it, V^2_add = (G M(<r)/l) g(r/l).
Spread source, variant C: the paper's rule for a disk (eq. eventsrays) applied to the projected Hernquist body.
Light is taken to be deflected by the added part as by a mass: M_eff(r) = r V^2/G, a sphere in flat space, projected along the line of sight.
Dynamics: spherical Jeans equation, isotropic orbits, Hernquist tracer, dispersion inside a round aperture (the SDSS fiber of radius
1.5 arcsec at the lens), no seeing.
gamma' "emulated": the exponent of the power-law density that has the model's projected mass inside R_Ein and the model's aperture
dispersion (the SLACS method, Koopmans et al. 2009), found with the same Jeans routine.

Data (read on December 22, 2026 through a web fetch tool that extracts text from the ar5iv HTML of the arXiv versions; not checked
digit by digit against the journal): Auger et al. 2009 (SLACS IX, arXiv:0911.2471) Table 3 and the appendix table of lensing and
stellar-population properties, 85 rows each; Auger et al. 2010 (SLACS X, arXiv:1007.2880) Table 1, the first 25 rows.

Run:  python3 -I r520_ellipticals.py        (NumPy and SciPy; a few seconds; writes r520_ellipticals_output.txt and r520_ellipticals_lenses.csv next to itself)
"""
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ellipe, ellipkm1, elliprd, gammainc, gammaln

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
G, C, H0, OM = 4.30091e-6, 299792.458, 70.0, 0.3      # kpc (km/s)^2/Msun as in r520_sparc_leaf_fits.py; km/s; km/s/Mpc; Omega_m of SLACS
CH0 = C * H0 / 1000.0                                 # (km/s)^2/kpc
KH = 1.8153                                           # R_e/a of a Hernquist sphere
OUT = []


def p(s=''):
    print(s)
    OUT.append(s)


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


# ------------------------------------------------------------------------------------------------ the law
def g(t):
    """g(t) = (2/pi)[E + t^2 (K - E)] at m = 1/(1+t^2). K - E = (m/3) R_D(0, 1-m, 1) keeps the sum exact far out."""
    t = np.asarray(t, float)
    n = t * t / (1.0 + t * t)
    return 2 / math.pi * (ellipe(1.0 - n) + n / 3 * elliprd(0.0, n, 1.0))


def dg(t):
    """dg/dt = (2/pi) t [(2+m)(K-E) - m E]."""
    t = np.asarray(t, float)
    m = 1.0 / (1.0 + t * t)
    return 2 / math.pi * t * m * ((2 + m) / 3 * elliprd(0.0, 1.0 - m, 1.0) - ellipe(m))


def leaf(M):
    return 3 * math.sqrt(G * M / CH0)


# ------------------------------------------------------------------------------------------------ the stars
def hern_m3(r, a):
    return (r / (r + a)) ** 2


def hern_nu(r, a):
    return a / (2 * math.pi * r * (r + a) ** 3)


def hern_m2(R, a):
    """Share of a Hernquist sphere projected inside R (Hernquist 1990)."""
    s = np.atleast_1d(np.asarray(R, float) / a)
    out = np.full(s.shape, 1.0 / 3.0)
    q = np.abs(s - 1) > 1e-6
    lo, hi = q & (s < 1), q & (s > 1)
    X = np.ones(s.shape)
    X[lo] = np.arccosh(1 / s[lo]) / np.sqrt(1 - s[lo] ** 2)
    X[hi] = np.arccos(1 / s[hi]) / np.sqrt(s[hi] ** 2 - 1)
    out[q] = (X[q] - 1) / (1 - s[q] ** 2)
    return s * s * out


def hm2(R, a):
    return float(hern_m2(R, a)[0])


def hern_sd(R, a):
    """Surface density of a Hernquist sphere of unit mass (R > 0, R != a)."""
    s = np.asarray(R, float) / a
    X = np.where(s < 1, np.arccosh(1 / np.minimum(s, 1.0)) / np.sqrt(np.abs(1 - s * s)), np.arccos(1 / np.maximum(s, 1.0)) / np.sqrt(np.abs(s * s - 1)))
    return ((2 + s * s) * X - 3) / (2 * math.pi * a * a * (1 - s * s) ** 2)


def dev(x):
    """de Vaucouleurs: share of the light projected inside x = R/R_e."""
    return gammainc(8.0, 7.669 * np.asarray(x, float) ** 0.25)


# ------------------------------------------------------------------------------------------------ the added part
def v2_disk(r, M, a, l):
    """Eq. (eventsrays) for the projected Hernquist body: rings between the nodes r, weight (1+R^2/l^2)^-2, brought back to M."""
    m2 = M * hern_m2(r, a)
    rm = np.sqrt(r[1:] * r[:-1])
    dm = np.diff(m2) * (1 + (rm / l) ** 2) ** -2
    dm[0] += m2[0]
    dm *= M / dm.sum()
    dk = np.arctan(rm / l)
    sk, ck = np.sin(dk) ** 2, np.cos(dk) ** 2
    Pp = 2 / math.pi * (2 * ellipe(sk) - ellipkm1(ck))                    # P_1/2(cos 2d')
    Pm = 2 / math.pi * (2 * ellipe(ck) - ellipkm1(sk))                    # P_1/2(-cos 2d')
    Iin = np.concatenate([[0.0], np.cumsum(Pp * dm)])
    Iout = np.concatenate([np.cumsum((Pm * dm)[::-1])[::-1], [0.0]])
    d = np.arctan(r / l)
    s2, c2 = np.sin(d) ** 2, np.cos(d) ** 2
    A = 4 / math.pi * (np.cos(2 * d) * ellipe(c2) + s2 * ellipkm1(s2)) / np.sin(2 * d)      # d/dd of P(-cos 2d)
    B = 4 / math.pi * (np.cos(2 * d) * ellipe(s2) - c2 * ellipkm1(c2)) / np.sin(2 * d)      # d/dd of P(cos 2d)
    return G / l * np.tan(d) * (A * Iin + B * Iout)


def added(kind, r, M, a, l):
    """Added part of the effective mass, r V^2_add/G."""
    if kind == 'A':
        return M / l * r * g(r / l)
    if kind == 'B':
        return M * hern_m3(r, a) / l * r * g(r / l)
    return r * v2_disk(r, M, a, l) / G


def model(M, Re, kind, n=3200):
    a, l = Re / KH, leaf(M)
    r = np.geomspace(1e-4 * a, 1e4 * a, n)
    return dict(M=M, Re=Re, a=a, l=l, r=r, Ms=M * hern_m3(r, a), Ma=added(kind, r, M, a, l))


def proj(r, Mc, R):
    """Projected mass inside R of the spherical cumulative mass Mc on the nodes r (nothing beyond the last node). A shell r > R lies
    in the cylinder with the share 1 - sqrt(1 - R^2/r^2); W is its integral over r, so each cell gets its exact mean share."""
    x = np.maximum(r, R)
    W = np.where(r < R, r, x - np.sqrt(x * x - R * R) + R * np.arccos(R / x))
    return float(Mc[0] + np.sum(np.diff(Mc) * np.diff(W) / np.diff(r)))


def me_pred(M, Re, R, kind, n=1600):
    m = model(M, Re, kind, n)
    return M * hm2(R, m['a']) + proj(m['r'], m['Ma'], R)


# ------------------------------------------------------------------------------------------------ dynamics
def jeans(r, Mc, a):
    """nu sigma_r^2 on the nodes: isotropic orbits, Hernquist tracer of unit mass, total mass Mc(r)."""
    f = hern_nu(r, a) * G * Mc / r
    seg = 0.5 * (f[1:] + f[:-1]) * np.diff(np.log(r))
    return np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])


def sigma_ap(r, Mc, a, Rap):
    """Light-weighted line-of-sight dispersion inside the projected radius Rap. For isotropic orbits the aperture sum of
    Sigma sigma_los^2 is the volume integral of nu sigma_r^2 over the cylinder; a shell r > Rap lies in it with the share 1 - sqrt(1 - Rap^2/r^2)."""
    w = 1 - np.sqrt(np.clip(1 - (Rap / r) ** 2, 0.0, None))
    return math.sqrt(trap(4 * math.pi * r ** 3 * jeans(r, Mc, a) * w, np.log(r)) / hm2(Rap, a))


def cpl(gam):
    """M_3D(r)/M_2D(r) of the density r^-gam."""
    return 2 * math.exp(gammaln(gam / 2) - gammaln((gam - 1) / 2)) / math.sqrt(math.pi)


def sigma_pl(r, a, Rap, ME, RE, gam):
    return sigma_ap(r, ME * cpl(gam) * (r / RE) ** (3 - gam), a, Rap)


def gamma_emul(r, a, Rap, ME, RE, sig):
    f = lambda q: sigma_pl(r, a, Rap, ME, RE, q) - sig
    if f(1.05) * f(2.95) > 0:
        return float('nan')
    return brentq(f, 1.05, 2.95, xtol=1e-5)


def lens(M, Re, RE, Rap, kind):
    m = model(M, Re, kind)
    r, a = m['r'], m['a']
    Mt = m['Ms'] + m['Ma']
    sE, sh = M * hm2(RE, a), M * hm2(Re / 2, a)
    ME, Mh = sE + proj(r, m['Ma'], RE), sh + proj(r, m['Ma'], Re / 2)
    lr, lrho = np.log(r), np.log(np.gradient(Mt, np.log(r)) / (4 * math.pi * r ** 3))
    slope = -(np.interp(math.log(2 * RE), lr, lrho) - np.interp(math.log(RE / 2), lr, lrho)) / math.log(4.0)
    sig = sigma_ap(r, Mt, a, Rap)
    return dict(l=m['l'], ME=ME, fE=1 - sE / ME, Mh=Mh, fh=1 - sh / Mh, slope=slope, sig=sig, sigh=sigma_ap(r, Mt, a, Re / 2),
                gam=gamma_emul(r, a, Rap, ME, RE, sig))


# ------------------------------------------------------------------------------------------------ distances (SLACS: flat, Omega_m 0.3, h 0.7)
def dc(z):
    x = np.linspace(0.0, z, 4001)
    return C / H0 * 1000.0 * trap(1 / np.sqrt(OM * (1 + x) ** 3 + 1 - OM), x)                # kpc


def scale(z):
    return dc(z) / (1 + z) * math.pi / 648000.0                                              # kpc per arcsec


def m_ein(rE, zl, zs):
    dl, ds, dls = dc(zl) / (1 + zl), dc(zs) / (1 + zs), (dc(zs) - dc(zl)) / (1 + zs)
    return C * C * rE * rE * ds / (4 * G * dl * dls)


# ------------------------------------------------------------------------------------------------ data
# Auger et al. 2009, Table 3: name, z_lens, z_src, sigma_ap (km/s, SDSS fiber), error, morphology, r_e B, V, I (arcsec, observed bands)
T3 = """SDSSJ0008-0004,0.440,1.192,193,36,E,nan,1.82,1.71
SDSSJ0029-0055,0.227,0.931,229,18,E,nan,2.58,2.16
SDSSJ0037-0942,0.195,0.632,279,10,E,2.87,2.68,1.80
SDSSJ0044+0113,0.120,0.197,266,13,E,nan,3.25,1.92
SDSSJ0109+1500,0.294,0.525,251,19,E,nan,nan,1.38
SDSSJ0157-0056,0.513,0.924,295,47,E,nan,1.21,1.84
SDSSJ0216-0813,0.332,0.523,333,23,E,2.49,2.97,2.40
SDSSJ0252+0039,0.280,0.982,164,12,E,nan,1.36,1.39
SDSSJ0330-0020,0.351,1.071,212,21,E,nan,1.52,0.91
SDSSJ0405-0455,0.075,0.810,160,7,E,nan,nan,1.36
SDSSJ0728+3835,0.206,0.688,214,11,E,nan,2.01,1.78
SDSSJ0737+3216,0.322,0.581,338,16,E,2.22,3.38,1.80
SDSSJ0808+4706,0.219,1.025,236,11,E,nan,4.53,2.42
SDSSJ0819+4534,0.194,0.446,225,15,E,2.91,2.80,1.98
SDSSJ0822+2652,0.241,0.594,259,15,E,nan,2.43,1.82
SDSSJ0841+3824,0.116,0.657,225,8,S,nan,8.67,4.21
SDSSJ0903+4116,0.430,1.065,223,27,E,nan,2.19,1.78
SDSSJ0912+0029,0.164,0.324,326,12,E/S0,4.51,4.29,4.01
SDSSJ0935-0003,0.347,0.467,396,35,E,5.59,4.12,2.15
SDSSJ0936+0913,0.190,0.588,243,11,E,nan,2.50,2.11
SDSSJ0946+1006,0.222,0.609,263,21,E,nan,2.77,2.35
SDSSJ0955+0101,0.111,0.316,192,13,S,1.82,1.98,1.47
SDSSJ0956+5100,0.241,0.470,334,15,E,2.54,2.32,2.19
SDSSJ0959+4416,0.237,0.531,244,19,S0,nan,2.04,1.98
SDSSJ0959+0410,0.126,0.535,197,13,E,1.56,1.51,1.29
SDSSJ1016+3859,0.168,0.439,247,13,E,nan,1.65,1.46
SDSSJ1020+1122,0.282,0.553,282,18,E,nan,1.52,1.59
SDSSJ1023+4230,0.191,0.696,242,15,E,nan,2.07,1.77
SDSSJ1029+0420,0.104,0.615,210,9,S0,nan,2.15,1.56
SDSSJ1029+6115,0.157,0.251,228,14,E,nan,2.75,2.52
SDSSJ1032+5322,0.133,0.329,296,14,S,nan,1.19,0.81
SDSSJ1100+5329,0.317,0.858,187,23,E,2.90,2.96,2.20
SDSSJ1103+5322,0.158,0.735,196,12,S0/SA,nan,2.61,2.85
SDSSJ1106+5228,0.095,0.407,262,9,E,1.79,2.54,1.39
SDSSJ1112+0826,0.273,0.629,320,20,E,nan,1.83,1.32
SDSSJ1134+6027,0.153,0.474,239,11,E,nan,2.15,2.02
SDSSJ1142+1001,0.222,0.504,221,22,E,nan,2.11,1.24
SDSSJ1143-0144,0.106,0.402,269,5,E,nan,5.41,2.66
SDSSJ1153+4612,0.180,0.875,226,15,E,nan,1.43,1.16
SDSSJ1204+0358,0.164,0.631,267,17,E,1.43,1.65,1.09
SDSSJ1205+4910,0.215,0.481,281,13,E,2.61,2.59,1.79
SDSSJ1213+6708,0.123,0.640,292,11,E,nan,3.36,1.50
SDSSJ1218+0830,0.135,0.717,219,10,E,nan,3.77,2.70
SDSSJ1250+0523,0.232,0.795,252,14,E,1.93,1.91,1.32
SDSSJ1250-0135,0.087,0.353,246,9,S0/SA,4.56,4.01,2.03
SDSSJ1251-0208,0.224,0.784,233,23,S,3.61,5.34,2.61
SDSSJ1259+6134,0.233,0.449,253,16,E,1.78,nan,1.81
SDSSJ1306+0600,0.173,0.472,237,17,E,nan,2.34,1.25
SDSSJ1313+4615,0.185,0.514,263,18,E,nan,2.15,1.59
SDSSJ1313+0506,0.144,0.339,221,17,S,nan,1.53,0.97
SDSSJ1318-0313,0.240,1.300,213,18,E,nan,4.18,2.51
SDSSJ1319+1504,0.154,0.606,235,14,E/S0,nan,1.44,0.77
SDSSJ1330-0148,0.081,0.711,185,9,S0,1.00,1.36,0.96
SDSSJ1402+6321,0.205,0.481,267,17,E,2.56,2.62,2.29
SDSSJ1403+0006,0.189,0.473,213,17,E,nan,1.87,1.14
SDSSJ1416+5136,0.299,0.811,240,25,E,nan,1.38,0.98
SDSSJ1420+6019,0.063,0.535,205,4,S0,2.35,2.12,2.25
SDSSJ1430+4105,0.285,0.575,322,32,E,nan,2.71,2.55
SDSSJ1432+6317,0.123,0.664,199,8,S,nan,6.21,3.04
SDSSJ1436+3640,0.185,0.758,281,19,E,nan,4.64,nan
SDSSJ1436-0000,0.285,0.805,224,17,E,nan,2.94,1.63
SDSSJ1443+0304,0.134,0.419,209,11,S0,1.13,1.38,0.70
SDSSJ1451-0239,0.125,0.520,223,14,E,3.49,2.64,1.54
SDSSJ1525+3327,0.358,0.717,264,26,E,nan,3.40,2.42
SDSSJ1531-0105,0.160,0.744,279,12,E,nan,3.32,1.97
SDSSJ1538+5817,0.143,0.531,189,12,E,nan,1.59,1.00
SDSSJ1614+4522,0.178,0.811,182,13,E,nan,2.93,2.58
SDSSJ1618+4353,0.199,0.666,292,29,E,2.53,nan,1.80
SDSSJ1621+3931,0.245,0.602,236,20,E,2.85,2.77,1.51
SDSSJ1627-0053,0.208,0.524,290,14,E,2.02,2.05,1.98
SDSSJ1630+4520,0.248,0.793,276,16,E,1.81,2.05,1.65
SDSSJ1636+4707,0.228,0.675,231,15,E,1.76,1.84,1.68
SDSSJ1644+2625,0.137,0.610,229,12,E,nan,2.32,1.55
SDSSJ1709+2324,0.347,0.719,286,30,E,nan,2.06,nan
SDSSJ1718+6424,0.090,0.737,273,16,E,4.69,4.51,1.70
SDSSJ1719+2939,0.181,0.578,286,15,E/S0,nan,1.83,1.46
SDSSJ2141-0001,0.138,0.713,181,14,S,nan,nan,1.81
SDSSJ2238-0754,0.137,0.713,198,11,E,3.19,2.41,1.82
SDSSJ2300+0022,0.228,0.463,279,17,E,1.86,1.93,1.52
SDSSJ2302-0840,0.090,0.222,237,8,E,nan,3.18,1.70
SDSSJ2303+1422,0.155,0.517,255,16,E,4.28,3.54,2.94
SDSSJ2321-0939,0.082,0.532,249,8,E,5.54,4.79,4.11
SDSSJ2341+0000,0.186,0.807,207,13,E,nan,4.52,2.36
SDSSJ2343-0030,0.181,0.463,269,11,E/S0,nan,2.74,nan
SDSSJ2347-0005,0.417,0.714,404,59,E,1.81,1.80,1.14"""

# Auger et al. 2009, appendix table: name, r_Ein (kpc), log M_Ein, f*_Ein Chabrier, error, f*_Ein Salpeter, error, sixth column,
# log M* Chabrier, error, log M* Salpeter, error
T5 = """SDSSJ0008-0004,6.59,11.55,0.27,0.09,0.50,0.16,0.79,11.38,0.14,11.64,0.14
SDSSJ0029-0055,3.48,11.08,0.50,0.14,0.89,0.26,0.56,11.33,0.13,11.58,0.13
SDSSJ0037-0942,4.95,11.47,0.40,0.06,0.71,0.10,0.78,11.48,0.06,11.73,0.06
SDSSJ0044+0113,1.72,10.96,0.37,0.08,0.64,0.13,0.40,11.23,0.09,11.47,0.09
SDSSJ0109+1500,3.05,11.12,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ0157-0056,4.89,11.41,0.51,0.12,0.90,0.20,0.84,11.50,0.10,11.74,0.10
SDSSJ0216-0813,5.53,11.69,0.36,0.06,0.61,0.10,0.56,11.79,0.07,12.03,0.07
SDSSJ0252+0039,4.40,11.25,0.40,0.12,0.71,0.21,0.86,11.21,0.13,11.46,0.13
SDSSJ0330-0020,5.45,11.40,0.41,0.08,0.69,0.15,0.93,11.35,0.09,11.58,0.09
SDSSJ0405-0455,1.14,10.41,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ0728+3835,4.21,11.30,0.56,0.16,1.00,0.29,0.82,11.44,0.12,11.69,0.12
SDSSJ0737+3216,4.66,11.46,0.41,0.07,0.73,0.12,0.46,11.72,0.07,11.96,0.07
SDSSJ0808+4706,nan,nan,nan,nan,nan,nan,nan,11.26,0.16,11.51,0.15
SDSSJ0819+4534,2.73,11.04,0.32,0.06,0.57,0.11,0.49,11.15,0.08,11.40,0.08
SDSSJ0822+2652,4.45,11.38,0.41,0.12,0.73,0.22,0.71,11.43,0.13,11.69,0.13
SDSSJ0841+3824,2.96,11.12,0.31,0.10,0.54,0.18,0.32,11.41,0.15,11.65,0.14
SDSSJ0903+4116,7.23,11.66,0.35,0.11,0.62,0.20,0.81,11.59,0.14,11.84,0.14
SDSSJ0912+0029,4.58,11.60,0.34,0.05,0.60,0.09,0.53,11.71,0.07,11.96,0.07
SDSSJ0935-0003,4.26,11.60,0.20,0.03,0.35,0.05,0.31,11.72,0.07,11.96,0.07
SDSSJ0936+0913,3.45,11.17,0.57,0.16,1.03,0.29,0.63,11.43,0.12,11.68,0.12
SDSSJ0946+1006,4.95,11.46,0.26,0.07,0.46,0.13,0.68,11.34,0.12,11.59,0.12
SDSSJ0955+0101,1.83,10.83,0.36,0.05,0.64,0.09,0.82,10.77,0.07,11.02,0.06
SDSSJ0956+5100,5.05,11.57,0.35,0.07,0.62,0.12,0.72,11.56,0.09,11.81,0.08
SDSSJ0959+4416,3.61,11.23,0.55,0.15,0.99,0.28,0.64,11.47,0.12,11.72,0.12
SDSSJ0959+0410,2.24,10.88,0.42,0.07,0.73,0.11,0.78,10.91,0.07,11.15,0.06
SDSSJ1016+3859,3.13,11.17,0.48,0.13,0.84,0.23,0.82,11.23,0.12,11.48,0.12
SDSSJ1020+1122,5.12,11.54,0.45,0.13,0.81,0.22,0.89,11.54,0.12,11.80,0.12
SDSSJ1023+4230,4.50,11.37,0.38,0.11,0.67,0.19,0.85,11.33,0.12,11.57,0.12
SDSSJ1029+0420,1.92,10.78,0.69,0.19,1.23,0.32,0.76,11.04,0.12,11.29,0.11
SDSSJ1029+6115,nan,nan,nan,nan,nan,nan,nan,11.49,0.08,11.73,0.08
SDSSJ1032+5322,2.44,11.05,0.42,0.11,0.77,0.20,1.18,10.90,0.11,11.16,0.11
SDSSJ1100+5329,7.02,11.67,0.33,0.05,0.58,0.09,0.79,11.59,0.07,11.84,0.07
SDSSJ1103+5322,2.78,10.98,0.73,0.13,1.28,0.23,0.71,11.29,0.08,11.54,0.08
SDSSJ1106+5228,2.17,10.96,0.54,0.07,0.95,0.13,0.73,11.13,0.06,11.37,0.06
SDSSJ1112+0826,6.19,11.65,0.33,0.07,0.59,0.11,0.97,11.48,0.09,11.73,0.08
SDSSJ1134+6027,2.93,11.10,0.50,0.13,0.89,0.24,0.69,11.26,0.12,11.51,0.12
SDSSJ1142+1001,3.52,11.22,0.39,0.07,0.68,0.13,0.64,11.30,0.08,11.55,0.08
SDSSJ1143-0144,3.27,11.29,0.26,0.05,0.46,0.10,0.45,11.36,0.09,11.60,0.09
SDSSJ1153+4612,3.18,11.05,0.47,0.13,0.84,0.25,0.87,11.08,0.13,11.33,0.13
SDSSJ1204+0358,3.68,11.24,0.40,0.06,0.71,0.10,0.88,11.20,0.07,11.45,0.06
SDSSJ1205+4910,4.27,11.40,0.36,0.05,0.63,0.09,0.61,11.48,0.06,11.72,0.06
SDSSJ1213+6708,3.13,11.16,0.38,0.08,0.66,0.14,0.62,11.24,0.10,11.49,0.09
SDSSJ1218+0830,3.47,11.21,0.41,0.08,0.72,0.13,0.60,11.35,0.08,11.59,0.08
SDSSJ1250+0523,4.18,11.26,0.68,0.11,1.20,0.19,0.73,11.53,0.07,11.77,0.07
SDSSJ1250-0135,nan,nan,nan,nan,nan,nan,nan,11.13,0.06,11.37,0.06
SDSSJ1251-0208,3.03,10.98,0.34,0.07,0.59,0.11,0.36,11.26,0.08,11.50,0.08
SDSSJ1259+6134,nan,nan,nan,nan,nan,nan,nan,11.50,0.09,11.75,0.09
SDSSJ1306+0600,3.87,11.33,0.27,0.05,0.47,0.08,0.75,11.19,0.08,11.43,0.08
SDSSJ1313+4615,4.25,11.38,0.34,0.07,0.61,0.11,0.77,11.33,0.09,11.58,0.08
SDSSJ1313+0506,nan,nan,nan,nan,nan,nan,nan,10.92,0.08,11.16,0.08
SDSSJ1318-0313,6.01,11.50,0.24,0.05,0.42,0.08,0.57,11.43,0.09,11.67,0.09
SDSSJ1319+1504,nan,nan,nan,nan,nan,nan,nan,10.94,0.08,11.19,0.08
SDSSJ1330-0148,1.32,10.52,0.39,0.06,0.69,0.10,0.97,10.43,0.06,10.67,0.06
SDSSJ1402+6321,4.53,11.46,0.40,0.06,0.70,0.10,0.65,11.55,0.07,11.79,0.06
SDSSJ1403+0006,2.62,10.98,0.54,0.10,0.94,0.18,0.65,11.20,0.08,11.44,0.08
SDSSJ1416+5136,6.08,11.56,0.35,0.06,0.61,0.11,1.01,11.40,0.08,11.64,0.08
SDSSJ1420+6019,1.26,10.59,0.69,0.10,1.22,0.17,0.63,10.93,0.06,11.17,0.06
SDSSJ1430+4105,6.53,11.73,0.33,0.09,0.59,0.16,0.75,11.68,0.12,11.93,0.11
SDSSJ1432+6317,2.78,11.05,0.39,0.07,0.69,0.13,0.30,11.46,0.08,11.71,0.09
SDSSJ1436+3640,nan,nan,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ1436-0000,4.80,11.36,0.37,0.07,0.65,0.13,0.60,11.45,0.08,11.69,0.09
SDSSJ1443+0304,1.93,10.78,0.50,0.07,0.90,0.13,0.83,10.87,0.06,11.12,0.06
SDSSJ1451-0239,2.33,10.92,0.47,0.07,0.80,0.12,0.54,11.17,0.07,11.39,0.06
SDSSJ1525+3327,6.55,11.68,0.38,0.08,0.66,0.13,0.60,11.78,0.09,12.02,0.09
SDSSJ1531-0105,4.71,11.43,0.37,0.08,0.66,0.13,0.75,11.43,0.09,11.68,0.09
SDSSJ1538+5817,2.50,10.95,0.48,0.08,0.84,0.15,0.80,11.03,0.08,11.28,0.08
SDSSJ1614+4522,2.54,10.86,0.48,0.15,0.88,0.25,0.44,11.21,0.13,11.47,0.12
SDSSJ1618+4353,nan,nan,nan,nan,nan,nan,nan,11.14,0.09,11.39,0.09
SDSSJ1621+3931,4.97,11.47,0.34,0.05,0.60,0.09,0.70,11.45,0.06,11.70,0.07
SDSSJ1627-0053,4.18,11.36,0.46,0.09,0.80,0.16,0.73,11.45,0.09,11.70,0.09
SDSSJ1630+4520,6.91,11.69,0.39,0.07,0.69,0.11,0.93,11.61,0.07,11.86,0.07
SDSSJ1636+4707,3.96,11.25,0.53,0.10,0.95,0.18,0.78,11.38,0.08,11.63,0.08
SDSSJ1644+2625,3.07,11.12,0.46,0.09,0.81,0.15,0.79,11.18,0.09,11.43,0.08
SDSSJ1709+2324,4.94,11.43,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ1718+6424,nan,nan,nan,nan,nan,nan,nan,10.89,0.06,11.13,0.06
SDSSJ1719+2939,3.89,11.28,0.40,0.08,0.71,0.14,0.94,11.22,0.08,11.46,0.08
SDSSJ2141-0001,nan,nan,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ2238-0754,3.08,11.11,0.41,0.06,0.73,0.11,0.67,11.20,0.06,11.45,0.06
SDSSJ2300+0022,4.51,11.47,0.33,0.05,0.58,0.09,0.77,11.40,0.07,11.65,0.07
SDSSJ2302-0840,nan,nan,nan,nan,nan,nan,nan,11.04,0.10,11.27,0.10
SDSSJ2303+1422,4.35,11.42,0.34,0.05,0.59,0.09,0.61,11.47,0.06,11.71,0.06
SDSSJ2321-0939,2.47,11.08,0.48,0.09,0.84,0.15,0.52,11.35,0.08,11.60,0.08
SDSSJ2341+0000,4.50,11.35,0.38,0.07,0.67,0.13,0.57,11.48,0.08,11.73,0.08
SDSSJ2343-0030,4.62,11.49,nan,nan,nan,nan,nan,nan,nan,nan,nan
SDSSJ2347-0005,6.10,11.67,0.35,0.07,0.62,0.12,0.86,11.58,0.09,11.83,0.08"""

# Auger et al. 2010, Table 1, first 25 rows (the page was cut after SDSSJ1142+1001): name, r_e (kpc, rest-frame V), sigma_e/2 (km/s), error,
# log M* Chabrier, error, log M* Salpeter, error, log M(r_e/2) (projected total), error, f_DM Chabrier, error, f_DM Salpeter, error, gamma', error
TX = """SDSSJ0029-0055,08.36,231,18,11.33,0.13,11.58,0.13,11.13,0.03,0.47,0.15,0.04,0.28,2.38,0.23
SDSSJ0037-0942,07.44,282,10,11.48,0.06,11.73,0.06,11.36,0.02,0.57,0.07,0.25,0.11,2.14,0.07
SDSSJ0044+0113,06.12,267,13,11.23,0.09,11.47,0.09,11.13,0.07,0.59,0.10,0.29,0.18,2.31,0.24
SDSSJ0216-0813,13.19,334,23,11.79,0.07,12.03,0.07,11.76,0.02,0.65,0.06,0.40,0.11,2.09,0.20
SDSSJ0252+0039,05.68,170,12,11.21,0.13,11.46,0.13,10.97,0.03,0.42,0.18,-0.03,0.32,1.57,0.12
SDSSJ0330-0020,06.23,220,21,11.35,0.09,11.58,0.09,11.14,0.05,0.46,0.12,0.09,0.21,1.91,0.18
SDSSJ0728+3835,05.86,219,11,11.44,0.12,11.69,0.12,11.12,0.02,0.31,0.19,-0.23,0.37,1.86,0.10
SDSSJ0737+3216,14.10,338,16,11.72,0.07,11.96,0.07,11.52,0.03,0.49,0.09,0.10,0.16,2.68,0.12
SDSSJ0819+4534,07.63,227,15,11.15,0.08,11.40,0.08,11.16,0.04,0.68,0.07,0.43,0.12,2.16,0.25
SDSSJ0822+2652,07.64,263,15,11.43,0.13,11.69,0.13,11.32,0.02,0.56,0.13,0.21,0.23,2.12,0.14
SDSSJ0912+0029,11.69,322,12,11.71,0.07,11.96,0.07,11.71,0.02,0.67,0.06,0.43,0.09,1.98,0.09
SDSSJ0935-0003,20.09,391,35,11.72,0.07,11.96,0.07,11.81,0.14,0.73,0.09,0.53,0.15,2.44,0.36
SDSSJ0936+0913,07.00,246,11,11.43,0.12,11.68,0.12,11.18,0.02,0.40,0.17,-0.07,0.30,2.24,0.12
SDSSJ0946+1006,09.08,265,21,11.34,0.12,11.59,0.12,11.43,0.02,0.73,0.07,0.51,0.14,2.01,0.18
SDSSJ0956+5100,08.58,338,15,11.56,0.09,11.81,0.08,11.52,0.02,0.64,0.07,0.36,0.13,2.30,0.09
SDSSJ0959+0410,03.34,203,13,10.91,0.07,11.15,0.06,10.76,0.02,0.54,0.08,0.20,0.13,2.05,0.15
SDSSJ0959+4416,07.27,248,19,11.47,0.12,11.72,0.12,11.23,0.02,0.42,0.17,-0.03,0.30,2.14,0.21
SDSSJ1016+3859,04.38,254,13,11.23,0.12,11.48,0.12,11.04,0.02,0.48,0.15,0.08,0.26,2.19,0.11
SDSSJ1020+1122,06.23,290,18,11.54,0.12,11.80,0.12,11.34,0.03,0.46,0.16,0.04,0.28,2.08,0.12
SDSSJ1023+4230,05.97,247,15,11.33,0.12,11.57,0.12,11.19,0.03,0.55,0.13,0.20,0.23,2.01,0.11
SDSSJ1029+0420,03.02,215,9,11.04,0.12,11.29,0.11,10.71,0.02,0.28,0.19,-0.28,0.34,2.28,0.10
SDSSJ1106+5228,03.61,266,9,11.13,0.06,11.37,0.06,10.91,0.02,0.47,0.08,0.07,0.13,2.40,0.07
SDSSJ1112+0826,06.48,328,20,11.48,0.09,11.73,0.08,11.43,0.03,0.63,0.08,0.34,0.13,2.21,0.10
SDSSJ1134+6027,05.26,243,11,11.26,0.12,11.51,0.12,11.06,0.02,0.48,0.14,0.06,0.25,2.20,0.11
SDSSJ1142+1001,06.99,225,22,11.30,0.08,11.55,0.08,11.22,0.02,0.60,0.08,0.31,0.13,1.90,0.23"""


def rows(text, n):
    out = {}
    for line in text.strip().splitlines():
        q = [x.strip() for x in line.split(',')]
        assert len(q) == n, line
        out[q[0]] = q[1:]
    return out


def num(x):
    try:
        return float(x)
    except ValueError:
        return float('nan')


def load():
    t3, t5, tx = rows(T3, 9), rows(T5, 12), rows(TX, 16)
    L = []
    for name, v in t3.items():
        w = [num(x) for x in t5[name]]
        d = dict(name=name, zl=num(v[0]), zs=num(v[1]), sig=num(v[2]), esig=num(v[3]), morph=v[4], reV=num(v[6]), reI=num(v[7]),
                 rE=w[0], lME=w[1], fC=w[2], fS=w[4], c6=w[6], mC=w[7], emC=w[8], mS=w[9], emS=w[10], reX=float('nan'))
        if name in tx:
            x = [num(y) for y in tx[name]]
            d.update(reX=x[0], sigX=x[1], mCX=x[3], mSX=x[5], lMh=x[7], fdC=x[9], fdS=x[11], gam=x[13], egam=x[14])
        L.append(d)
    return L


def st(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return np.median(x), x.mean(), x.std(ddof=1), len(x)


# ------------------------------------------------------------------------------------------------ 1
def checks():
    p('1  IDENTITIES AND NUMERICS')
    t = np.geomspace(1e-3, 1e3, 61)
    OF = None
    try:
        sys.path.insert(0, HERE)
        import r520_one_function as OF
        p('   g(t) against r520_one_function.g at 61 radii from 0.001 l to 1000 l: largest relative difference %.1e' % np.max(np.abs(g(t) / OF.g(t) - 1)))
    except Exception as e:                                                                   # the project script is optional
        p('   r520_one_function not imported (%s): g and the disk rule are not compared with it' % type(e).__name__)
    h = 1e-4
    fd = (g(t * (1 + h)) - g(t * (1 - h))) / (2 * h * t)
    p('   dg/dt = (2/pi) t [(2+m)(K-E) - m E], m = 1/(1+t^2), against a central difference: largest relative difference %.1e' % np.max(np.abs(dg(t) / fd - 1)))
    p('   g(1e-6) = %.6f (2/pi = %.6f), g(1e6) = %.6f' % (g(1e-6), 2 / math.pi, g(1e6)))
    a = 1.0
    r = np.geomspace(1e-4, 1e4, 3200)
    p('   Hernquist: projected share inside R_e %.5f, inside R_e/2 %.4f; de Vaucouleurs inside R_e/2 %.4f' % (hm2(KH, a), hm2(KH / 2, a), dev(0.5)))
    R = np.array([0.1, 0.5, 1.0, 2.0, 5.0])
    num_ = np.array([proj(r, hern_m3(r, a), x) for x in R])
    p('   projection on the grid against the closed form at 5 radii: largest relative difference %.1e' % np.max(np.abs(num_ / hern_m2(R, a) - 1)))
    for gam in (2.0, 2.5):
        Mc = r ** (3 - gam)
        tail = (3 - gam) / (2 * (gam - 1)) * r[-1] ** (1 - gam)                               # beyond the last node, R = 1
        p('   density r^-%.1f: projected over enclosed mass on the grid %.5f, closed form 1/cpl %.5f' % (gam, proj(r, Mc, 1.0) + tail, 1 / cpl(gam)))
    # the small-radius limit of the added part: an isothermal sphere, projected mass (M/l) R
    M, l = 3e11, leaf(3e11)
    rr = np.geomspace(1e-7 * l, 1e6 * l, 6000)
    for x in (1e-4, 1e-2, 0.1, 0.2):
        p('   compact form, projected added mass inside R = %g l over (M/l) R: %.4f' % (x, proj(rr, M / l * rr * g(rr / l), x * l) / (M / l * x * l)))
    # Jeans: a self-gravitating Hernquist sphere (Hernquist 1990, eq. 10), G M = 1, a = 1
    I = jeans(r, hern_m3(r, a) / G, a)
    x = np.array([0.1, 1.0, 10.0])
    an = 1 / 12.0 * (12 * x * (x + 1) ** 3 * np.log((x + 1) / x) - x / (x + 1) * (25 + 52 * x + 42 * x ** 2 + 12 * x ** 3))
    p('   Jeans on the grid against Hernquist\'s closed form for sigma_r^2 at r = 0.1, 1, 10 a: largest relative difference %.1e' % np.max(np.abs(np.interp(x, r, I / hern_nu(r, a)) / an - 1)))
    # the cylinder weight against the direct double integral, one case
    Rap = KH / 2
    li = lambda q: np.exp(np.interp(np.log(q), np.log(r[:-1]), np.log(I[:-1])))
    los = lambda Rp: 2 * quad(lambda u: li(Rp * math.cosh(u)) * Rp * math.cosh(u), 0.0, math.acosh(r[-2] / Rp), limit=200)[0]
    direct = quad(lambda Rp: 2 * math.pi * Rp * los(Rp), 0.0, Rap, limit=100)[0]
    p('   aperture dispersion inside R_e/2 by the shell weight %.5f, by the double integral along the lines of sight %.5f (G M/a = 1)' % (sigma_ap(r, hern_m3(r, a) / G, a, Rap), math.sqrt(direct / hm2(Rap, a))))
    for g0 in (1.8, 2.0, 2.3):
        s0 = sigma_pl(r, a, Rap, 1.0 / G, 1.0, g0)
        p('   power law %.1f through the emulation returns %.4f' % (g0, gamma_emul(r, a, Rap, 1.0 / G, 1.0, s0)))
    # the disk rule: a compact source returns g; and against the project's rays()
    M, Re = 4e11, 7.0
    l = leaf(M)
    rr = np.geomspace(1e-6 * l, 1e4 * l, 4000)
    v = v2_disk(rr, M, 1e-5 * l, l)
    x = np.array([0.1, 1.0, 10.0])
    p('   disk rule (variant C) for a source of scale 1e-5 l against (G M/l) g at 0.1, 1, 10 l: largest relative difference %.1e' % np.max(np.abs(np.interp(x * l, rr, v) / (G * M / l * g(x)) - 1)))
    if OF is not None:
        a = Re / KH
        X = np.concatenate([[0.0], np.geomspace(1e-4, 3e3, 12000)])
        S = np.concatenate([[0.0], hern_sd(X[1:], a) * X[1:]])
        at = np.array([1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0])
        ref = OF.rays(at, X, {'s': S}, {'s': M}, l)
        rr = np.geomspace(1e-4 * a, 1e4 * a, 3200)
        mine = np.interp(at, rr, v2_disk(rr, M, a, l))
        p('   disk rule (variant C) against r520_one_function.rays for a Hernquist surface density at 1 to 64 kpc: largest relative difference %.1e' % np.max(np.abs(mine / ref - 1)))


# ------------------------------------------------------------------------------------------------ 2
def data():
    p('')
    p('2  DATA (Auger et al. 2009, 2010; flat cosmology, Omega_m 0.3, h 0.7 as in the papers)')
    L = load()
    has = [d for d in L if np.isfinite(d['rE']) and np.isfinite(d['lME'])]
    dl = np.array([math.log10(m_ein(d['rE'], d['zl'], d['zs'])) - d['lME'] for d in has])
    bad = [has[i]['name'] for i in np.where(np.abs(dl) > 0.03)[0]]
    p('   log M_Ein from r_Ein and the two redshifts minus the tabulated log M_Ein, %d lenses: median %+.4f, largest |difference| %.4f; beyond 0.03: %s' % (len(has), np.median(dl), np.max(np.abs(dl)), bad or 'none'))
    full = [d for d in L if np.isfinite(d['rE'] + d['lME'] + d['mC'] + d['mS'] + d['c6'] + d['fC'] + d['fS'])]
    dr = np.array([math.log10(d['fS'] / d['fC']) - (d['mS'] - d['mC']) for d in full])
    p('   log(f*_Salpeter/f*_Chabrier) minus (log M*_Salpeter - log M*_Chabrier), %d lenses: median %+.3f, largest |difference| %.3f' % (len(full), np.median(dr), np.max(np.abs(dr))))
    p('   log M*_Salpeter - log M*_Chabrier: median %.3f' % np.median([d['mS'] - d['mC'] for d in full]))
    X = [d for d in full if np.isfinite(d['reX'])]
    d6 = np.array([2 * dev(d['rE'] / d['reX']) - d['c6'] for d in X])
    p('   sixth column minus twice the de Vaucouleurs share inside r_Ein, with r_e of Auger 2010, %d lenses: median %+.4f, largest |difference| %.4f' % (len(X), np.median(d6), np.max(np.abs(d6))))
    for d in full:
        d['re6'] = d['rE'] / brentq(lambda x: 2 * dev(x) - d['c6'], 1e-3, 50.0)
        d['re'] = d['reX'] if np.isfinite(d['reX']) else d['re6']
    q = np.array([d['re6'] / d['reX'] for d in X])
    p('   r_e inverted from the sixth column over r_e of Auger 2010, %d lenses: median %.3f, range %.3f to %.3f' % (len(X), np.median(q), q.min(), q.max()))
    ds = np.array([math.log10(d['fC'] * 10 ** d['lME'] / (10 ** d['mC'] * dev(d['rE'] / d['re']))) for d in full])
    p('   log[f*_Ein M_Ein / (M* x de Vaucouleurs share inside r_Ein)], Chabrier, %d lenses: median %+.3f, largest |difference| %.3f' % (len(full), np.median(ds), np.max(np.abs(ds))))
    dm = np.array([abs(d['mCX'] - d['mC']) + abs(d['mSX'] - d['mS']) for d in X])
    df = np.array([1 - 0.32 * 10 ** (d['mC'] - d['lMh']) - d['fdC'] for d in X])
    p('   Auger 2010 against Auger 2009 for the %d lenses read in both: stellar masses differ in %d rows; f_DM minus [1 - 0.32 M*/M(r_e/2)], Chabrier: largest |difference| %.3f; sigma_e/2 over sigma_ap: median %.3f' % (len(X), int(np.sum(dm > 1e-9)), np.max(np.abs(df)), np.median([d['sigX'] / d['sig'] for d in X])))
    S = [d for d in full if d['morph'] != 'S']
    for d in S:
        d['Rap'] = 1.5 * scale(d['zl'])
    SX = [d for d in S if np.isfinite(d['reX'])]
    p('   sample: %d lenses with r_Ein, M_Ein and both stellar masses; %d left without the %d of morphology S; r_e read for %d (Auger 2010), inverted for %d' % (len(full), len(S), len(full) - len(S), len(SX), len(S) - len(SX)))
    med = lambda k, T=S: float(np.median([d[k] for d in T]))
    p('   medians of the %d: log M* Chabrier %.2f, Salpeter %.2f; r_e %.2f kpc; r_Ein %.2f kpc; r_Ein/r_e %.2f; log M_Ein %.2f; sigma_ap %.0f km/s; z_lens %.3f, z_src %.3f; fiber radius %.2f kpc' % (
        len(S), med('mC'), med('mS'), med('re'), med('rE'), float(np.median([d['rE'] / d['re'] for d in S])), med('lME'), med('sig'), med('zl'), med('zs'), med('Rap')))
    p('   ranges: log M* Chabrier %.2f to %.2f; r_e %.1f to %.1f kpc; r_Ein %.2f to %.2f kpc; sigma_ap %.0f to %.0f km/s' % (
        min(d['mC'] for d in S), max(d['mC'] for d in S), min(d['re'] for d in S), max(d['re'] for d in S), min(d['rE'] for d in S), max(d['rE'] for d in S), min(d['sig'] for d in S), max(d['sig'] for d in S)))
    p('   measured, stellar share inside r_Ein (de Vaucouleurs), %d lenses: Chabrier mean %.3f (sd %.3f), Salpeter mean %.3f (sd %.3f); so dark share %.3f and %.3f' % (
        len(S), np.mean([d['fC'] for d in S]), np.std([d['fC'] for d in S], ddof=1), np.mean([d['fS'] for d in S]), np.std([d['fS'] for d in S], ddof=1), 1 - np.mean([d['fC'] for d in S]), 1 - np.mean([d['fS'] for d in S])))
    p('   measured, Auger 2010 Table 1, the %d rows read: f_DM inside r_e/2 Chabrier mean %.3f (sd %.3f), median %.2f; Salpeter mean %.3f (sd %.3f), median %.2f; gamma\' mean %.3f, sd %.3f, median %.2f' % (
        len(SX), np.mean([d['fdC'] for d in SX]), np.std([d['fdC'] for d in SX], ddof=1), med('fdC', SX), np.mean([d['fdS'] for d in SX]), np.std([d['fdS'] for d in SX], ddof=1), med('fdS', SX),
        np.mean([d['gam'] for d in SX]), np.std([d['gam'] for d in SX], ddof=1), med('gam', SX)))
    p('   published for the whole sample (Auger 2010, abstract): gamma\' = 2.078 +- 0.027, intrinsic scatter 0.16 +- 0.02')
    return S, SX


# ------------------------------------------------------------------------------------------------ 3
def typical(S):
    p('')
    p('3  THE TYPICAL LENS (the medians of section 2)')
    med = lambda k: float(np.median([d[k] for d in S]))
    Re, RE, Rap, lME = med('re'), med('rE'), med('Rap'), med('lME')
    MEz = m_ein(RE, med('zl'), med('zs'))
    p('   R_e %.2f kpc, R_Ein %.2f kpc, fiber %.2f kpc; measured log M_Ein: median of the table %.2f, from R_Ein and the median redshifts %.2f' % (Re, RE, Rap, lME, math.log10(MEz)))
    p('   IMF       var    l    R_Ein/l  slope   gamma\'  gamma\'   dark share   dark share   log M_Ein  M_pred/  sigma   sigma')
    p('                   kpc            2-pt   (fiber) (R_e/2)  in R_e/2     in R_Ein     predicted  M_meas   fiber   R_e/2')
    out = {}
    for imf, k in (('Chabrier', 'mC'), ('Salpeter', 'mS')):
        M = 10 ** med(k)
        for kind in 'ABC':
            q = lens(M, Re, RE, Rap, kind)
            m = model(M, Re, kind)
            gh = gamma_emul(m['r'], m['a'], Re / 2, q['ME'], RE, q['sigh'])
            out[imf, kind] = q
            p('   %-9s %s  %6.2f  %6.3f  %6.3f  %6.3f  %6.3f   %6.3f       %6.3f       %6.3f    %6.3f   %5.1f   %5.1f' % (
                imf, kind, q['l'], RE / q['l'], q['slope'], q['gam'], gh, q['fh'], q['fE'], math.log10(q['ME']), q['ME'] / 10 ** lME, q['sig'], q['sigh']))
    for imf in ('Chabrier', 'Salpeter'):
        ad = {k: out[imf, k]['fE'] * out[imf, k]['ME'] for k in 'ABC'}
        p('   %s: projected added mass inside R_Ein, spread over compact: B/A %.3f, C/A %.3f; predicted Einstein mass B/A %.3f, C/A %.3f' % (
            imf, ad['B'] / ad['A'], ad['C'] / ad['A'], out[imf, 'B']['ME'] / out[imf, 'A']['ME'], out[imf, 'C']['ME'] / out[imf, 'A']['ME']))
    M = 10 ** med('mS')
    m = model(M, Re, 'A')
    r, a, l = m['r'], m['a'], m['l']
    lr = np.log(r)
    loc = lambda Mc, x: float(3 - np.interp(math.log(x), lr, np.gradient(np.log(np.gradient(Mc, lr)), lr)))
    p('   Salpeter, local slope -dln(rho)/dln(r) at r/R_Ein = 0.25, 0.5, 1, 2, 4:')
    for name, kind in (('total A', 'A'), ('total B', 'B'), ('total C', 'C')):
        mm = model(M, Re, kind)
        p('      %-8s %s' % (name, '  '.join('%.3f' % loc(mm['Ms'] + mm['Ma'], x * RE) for x in (0.25, 0.5, 1, 2, 4))))
    p('      %-8s %s' % ('stars', '  '.join('%.3f' % loc(m['Ms'], x * RE) for x in (0.25, 0.5, 1, 2, 4))))
    p('      %-8s %s' % ('added A', '  '.join('%.3f' % loc(m['Ma'], x * RE) for x in (0.25, 0.5, 1, 2, 4))))
    cut = np.minimum(m['Ma'], np.interp(300.0, r, m['Ma']))
    p('   Salpeter, A: projected added mass inside R_Ein with nothing added beyond 300 kpc, over the full value: %.4f; over (M/l) R_Ein: %.4f' % (proj(r, cut, RE) / proj(r, m['Ma'], RE), proj(r, m['Ma'], RE) / (M / l * RE)))
    p('   Salpeter, A: added part near the center, sigma^2 = G M/(pi l): sigma = %.1f km/s; deflection 4 G M/(l c^2) = %.3f arcsec' % (math.sqrt(G * M / (math.pi * l)), 4 * G * M / (l * C * C) * 206264.806))
    sg = float(np.median([d['sig'] for d in S]))
    p('   the same emulation fed with the measured medians (log M_Ein %.2f, sigma_ap %.0f km/s): gamma\' = %.3f' % (lME, sg, gamma_emul(r, a, Rap, 10 ** lME, RE, sg)))
    gs = [sigma_pl(r, a, Rap, 1e11, RE, q) for q in np.linspace(1.1, 2.9, 19)]
    p('   the aperture dispersion of the power law rises with its exponent throughout 1.1 to 2.9: %s' % bool(np.all(np.diff(gs) > 0)))
    return out


# ------------------------------------------------------------------------------------------------ 4
def individual(S, SX):
    p('')
    p('4  THE INDIVIDUAL LENSES (%d; in brackets the %d with r_e and gamma\' read from Auger 2010)' % (len(S), len(SX)))
    res = {}
    for imf, k in (('Chabrier', 'mC'), ('Salpeter', 'mS')):
        for kind in 'ABC':
            res[imf, kind] = [lens(10 ** d[k], d['re'], d['rE'], d['Rap'], kind) for d in S]
    isx = np.array([np.isfinite(d['reX']) for d in S])
    MEo = np.array([10 ** d['lME'] for d in S])
    sgo = np.array([d['sig'] for d in S])
    p('   IMF       var  log(M_pred/M_Ein)        sigma_pred/sigma_ap      gamma\' emulated         slope 2-pt   dark share, median')
    p('                  median  mean   sd        median  mean   sd        median  mean   sd       median       R_e/2   R_Ein')
    for (imf, kind), q in res.items():
        a = np.log10(np.array([x['ME'] for x in q]) / MEo)
        b = np.array([x['sig'] for x in q]) / sgo
        c = np.array([x['gam'] for x in q])
        s = np.array([x['slope'] for x in q])
        fh, fE = np.array([x['fh'] for x in q]), np.array([x['fE'] for x in q])
        p('   %-9s %s   %+.3f %+.3f %.3f       %.3f  %.3f  %.3f       %.3f  %.3f  %.3f      %.3f        %.3f   %.3f' % (
            imf, kind, np.median(a), a.mean(), a.std(ddof=1), np.median(b), b.mean(), b.std(ddof=1), np.nanmedian(c), np.nanmean(c), np.nanstd(c, ddof=1), np.median(s), np.median(fh), np.median(fE)))
        p('   %-9s %s  [%+.3f %+.3f %.3f]     [%.3f  %.3f  %.3f]     [%.3f  %.3f  %.3f]    [%.3f]      [%.3f   %.3f]   emulation failed for %d' % (
            '', '', np.median(a[isx]), a[isx].mean(), a[isx].std(ddof=1), np.median(b[isx]), b[isx].mean(), b[isx].std(ddof=1), np.nanmedian(c[isx]), np.nanmean(c[isx]), np.nanstd(c[isx], ddof=1),
            np.median(s[isx]), np.median(fh[isx]), np.median(fE[isx]), int(np.sum(~np.isfinite(c)))))
    gd = []
    for d in S:
        a = d['re'] / KH
        r = np.geomspace(1e-4 * a, 1e4 * a, 3200)
        gd.append(gamma_emul(r, a, d['Rap'], 10 ** d['lME'], d['rE'], d['sig']))
    gd = np.array(gd)
    go = np.array([d['gam'] for d in SX])
    ok = np.isfinite(gd[isx])
    p('   the same emulation fed with the measured M_Ein and sigma_ap: gamma\' median %.3f, mean %.3f, sd %.3f (%d lenses, failed for %d)' % (np.nanmedian(gd), np.nanmean(gd), np.nanstd(gd, ddof=1), len(gd), int(np.sum(~np.isfinite(gd)))))
    p('      the %d: mean %.3f; minus the published gamma\': mean %+.3f, sd %.3f, correlation %+.2f' % (int(isx.sum()), np.nanmean(gd[isx]), np.nanmean(gd[isx] - go), np.nanstd(gd[isx] - go, ddof=1), np.corrcoef(gd[isx][ok], go[ok])[0, 1]))
    for (imf, kind), q in res.items():
        c = np.array([x['gam'] for x in q]) - gd
        p('   %-9s %s   gamma\' emulated from the law minus gamma\' emulated from the measurements: median %+.3f, mean %+.3f, sd %.3f, error of the mean %.3f' % (
            imf, kind, np.nanmedian(c), np.nanmean(c), np.nanstd(c, ddof=1), np.nanstd(c, ddof=1) / math.sqrt(np.sum(np.isfinite(c)))))
    fo = {'Chabrier': np.array([d['fdC'] for d in SX]), 'Salpeter': np.array([d['fdS'] for d in SX])}
    Mh = np.array([10 ** d['lMh'] for d in SX])
    dens = np.array([d['mS'] - 2 * math.log10(d['re']) for d in S])
    cm = np.array([x['gam'] for x in res['Salpeter', 'A']])
    p('   correlations over the %d lenses: gamma\' from the measurements with log(M*/r_e^2) %+.2f; gamma\' of the law (Salpeter, A) with log(M*/r_e^2) %+.2f; gamma\' of the law with gamma\' from the measurements %+.2f' % (
        len(S), np.corrcoef(gd, dens)[0, 1], np.corrcoef(cm, dens)[0, 1], np.corrcoef(cm, gd)[0, 1]))
    p('   the %d lenses of Auger 2010, lens by lens:' % len(SX))
    for (imf, kind), q in res.items():
        c = np.array([x['gam'] for x in q])[isx]
        fh = np.array([x['fh'] for x in q])[isx]
        mh = np.log10(np.array([x['Mh'] for x in q])[isx] / Mh)
        ok = np.isfinite(c)
        p('   %-9s %s   gamma\' emulated - measured: mean %+.3f, sd %.3f, correlation %+.2f; dark share in R_e/2 predicted - measured: mean %+.3f, sd %.3f; log[M(R_e/2) predicted/measured]: median %+.3f' % (
            imf, kind, (c - go)[ok].mean(), (c - go)[ok].std(ddof=1), np.corrcoef(c[ok], go[ok])[0, 1], (fh - fo[imf]).mean(), (fh - fo[imf]).std(ddof=1), np.median(mh)))
    p('')
    p('5  THE STELLAR MASS THAT THE EINSTEIN MASS ASKS FOR (one factor per lens on the Salpeter mass; R_e and R_Ein kept)')
    need = {}
    for kind in 'ABC':
        qs = []
        for d in S:
            f = lambda q: me_pred(10 ** (d['mS'] + q), d['re'], d['rE'], kind) - 10 ** d['lME']
            qs.append(brentq(f, -1.5, 1.5, xtol=1e-4))
        qs = np.array(qs)
        need[kind] = qs
        full = [lens(10 ** (d['mS'] + q), d['re'], d['rE'], d['Rap'], kind) for d, q in zip(S, qs)]
        b = np.array([x['sig'] for x in full]) / sgo
        c = np.array([x['gam'] for x in full])
        fE, fh = np.array([x['fE'] for x in full]), np.array([x['fh'] for x in full])
        dm = np.array([d['mS'] - d['mC'] for d in S])
        p('   %s  log10 factor on Salpeter: median %+.3f, mean %+.3f, sd %.3f (error of the mean %.3f); on Chabrier: median %+.3f   [the %d: median %+.3f]' % (
            kind, np.median(qs), qs.mean(), qs.std(ddof=1), qs.std(ddof=1) / math.sqrt(len(qs)), np.median(qs + dm), int(isx.sum()), np.median(qs[isx])))
        p('      at that mass: sigma_pred/sigma_ap median %.3f, mean %.3f, sd %.3f; gamma\' emulated median %.3f, mean %.3f, sd %.3f [the %d: mean %.3f, minus measured %+.3f, correlation %+.2f]; dark share in R_Ein median %.3f, in R_e/2 %.3f' % (
            np.median(b), b.mean(), b.std(ddof=1), np.nanmedian(c), np.nanmean(c), np.nanstd(c, ddof=1), int(isx.sum()), np.nanmean(c[isx]), np.nanmean(c[isx] - go), np.corrcoef(c[isx], go)[0, 1], np.median(fE), np.median(fh)))
        lg = np.log10(sgo)
        rng = np.random.default_rng(521)
        bs = []
        for _ in range(2000):
            i = rng.integers(0, len(qs), len(qs))
            bs.append(np.polyfit(lg[i], qs[i], 1)[0])
        p('      slope of the log factor with log sigma_ap: %+.2f (bootstrap over lenses: sd %.2f, 95%% from %+.2f to %+.2f); with log M*_Salpeter: %+.2f; median tabulated error of log M*: %.2f' % (
            np.polyfit(lg, qs, 1)[0], np.std(bs), np.percentile(bs, 2.5), np.percentile(bs, 97.5), np.polyfit([d['mS'] for d in S], qs, 1)[0], np.median([d['emS'] for d in S])))
    with open(os.path.join(HERE, 'r520_ellipticals_lenses.csv'), 'w') as f:
        f.write('name,morph,z_lens,z_src,r_e_kpc,r_e_from,r_Ein_kpc,logM_Ein,sigma_ap,logMs_Chab,logMs_Salp,gamma_published,gamma_from_measurements,'
                + ','.join('%s_%s_%s' % (x, imf[:4], kind) for (imf, kind) in res for x in ('dlogM', 'sigma', 'gamma', 'fdark_Re2', 'fdark_REin')) + ',need_A,need_B,need_C\n')
        for i, d in enumerate(S):
            row = [d['name'], d['morph'], '%.3f' % d['zl'], '%.3f' % d['zs'], '%.2f' % d['re'], 'A10' if np.isfinite(d['reX']) else 'col6', '%.2f' % d['rE'], '%.2f' % d['lME'], '%.0f' % d['sig'],
                   '%.2f' % d['mC'], '%.2f' % d['mS'], '%.2f' % d.get('gam', float('nan')), '%.3f' % gd[i]]
            for key, q in res.items():
                x = q[i]
                row += ['%+.3f' % math.log10(x['ME'] / 10 ** d['lME']), '%.1f' % x['sig'], '%.3f' % x['gam'], '%.3f' % x['fh'], '%.3f' % x['fE']]
            row += ['%+.3f' % need[k][i] for k in 'ABC']
            f.write(','.join(row) + '\n')
    p('   lens by lens: r520_ellipticals_lenses.csv (%d rows)' % len(S))
    p('')
    p('6  THE NUMBERS IN PLAIN FORM (medians over the %d lenses)' % len(S))
    for (imf, kind), q in res.items():
        a = np.median(np.log10(np.array([x['ME'] for x in q]) / MEo))
        b = np.median(np.array([x['sig'] for x in q]) / sgo)
        p('   %-9s %s   Einstein mass predicted/measured %.3f (%+.1f%%); dispersion predicted/measured %.3f (%+.1f%%)' % (imf, kind, 10 ** a, 100 * (10 ** a - 1), b, 100 * (b - 1)))
    dm = np.array([d['mS'] - d['mC'] for d in S])
    for kind in 'ABC':
        p('   %s   stellar mass asked for: %.3f times Salpeter, %.3f times Chabrier' % (kind, 10 ** np.median(need[kind]), 10 ** np.median(need[kind] + dm)))
    return res, need


def main():
    t0 = time.time()
    p('r520_ellipticals.py: the law of Paper III on the SLACS lens ellipticals, H0 = %.0f km/s/Mpc, nothing fitted' % H0)
    p('NumPy %s, Python %s' % (np.__version__, sys.version.split()[0]))
    p('')
    checks()
    S, SX = data()
    typical(S)
    individual(S, SX)
    p('')
    p('done in %.0f s' % (time.time() - t0))
    with open(os.path.join(HERE, 'r520_ellipticals_output.txt'), 'w') as f:
        f.write('\n'.join(OUT) + '\n')


if __name__ == '__main__':
    main()

# Part L. Which part of gravity belongs to a whole galaxy?

## 65. The reference and the source

Hold the two null lines $[(0,\pm 1,1)^t]$ fixed and move the normalized reference to $(\sinh\rho,0,\cosh\rho)^t$. In the returning frame the two unit lifts become $(-\tanh\rho,\pm 1/\cosh\rho)^t$. Their signed overlap $2\tanh^2\rho-1$ vanishes at $\rho=\log(1+\sqrt2)$. The ray fidelity is its square. The same fidelity in $(0,1)$ therefore corresponds to two rapidities on the positive half-line. A record retaining the sign distinguishes them. Moving everything together preserves all comparisons.

This example in Paper I gives a precise meaning to the distinction between changing a description and changing what is read. It motivates looking for a common galactic reference. It does not derive a galactic force or a velocity calibration. A shared galaxy centre is a further assumption. To connect it to the active-space program one needs an extraction that moves with the source, a prescription for joining or separating two galaxies, and independent information fixing the speed readout.

The antipodal identification already constrains any solution. If $K(x,-y)=K(x,y)$, moving mass between $y$ and $-y$ leaves the field invariant at fixed pair sum. Differentiating with respect to $x$ preserves the result wherever the kernel is regular. Adding another copy changes the source budget. The same observation applies to the gravitational field of an even source after projection. Multiple paths can still affect image brightness.

For example, two superposed streams of signed radial speeds $\pm u$ and intensities proportional to $1\pm q$ have mean $qu$ and variance $(1-q^2)u^2$. A vanishing mean can coincide with maximal broadening. After projecting to a sight line the variance is multiplied by the square of the projection factor. This offers a test of an apparent return branch, conditional on overlap, line formation, random velocities and viewing geometry.

## 66. The control that changes the question

The supplied R1423 companion reports 13.96 km/s pooled outer RMS with two adjustable radial profiles, 12.53 with a population prior, 34.72 if all mass follows the stars, and 46.21 with the reconstructed stellar and gas components. Allowing a common stellar mass-to-light multiplier gives 50.34 and hits its upper bound in 53 galaxies. A parameter chosen to improve inner speeds can hurt extrapolation. The bound alone cannot determine whether it caused the errors. The quoted halo forecasts are 26.87 and 27.40, or 17.21 and 21.42 with the population prior.

The r520 control scripts and source reconstructions were absent from the supplied files. These are reported results. The recovered earlier fit gives 13.99 and 12.55 for the flexible disks. Its independent verification from saved speeds is in the research directory. The new tests below start from the catalogue component forces and masses. They do not invert those forces into a unique surface density. The entire radial baryon template is supplied at prediction time. The withheld quantities are rotation speeds.

The archive already considered where to put the projection. See Entry 542 and v46.2 §§XXXVIII.42(d), XXXVIII.46–49 on projecting light, keeping flux, and comparing radial profiles. Goodness of fit using the full curve there cannot be substituted for a withheld-speed error. Here the old hybrid idea is to retain the measured Newtonian response and add the difference between a smooth leaf disk and its matching image. In a grid of 801 log-spaced leaf scales fitted on the inner radii this gives 31.73 for the sine profile and 32.97 for the tangent profile. The training population penalty gives 31.55 and 32.61. These are additional trials in trials.py. A simple multiplicative point gain on the catalogue force gives 25.28 fixed and 32.06 after inner scaling. The extra parameter can worsen a forecast even in this simpler experiment.

## 67. The regular field of a shared centre

Define $b(R)$ by the signed component sum in Paper II §6.5. The potential kernels with uniform compensation and compensation following the potential have, respectively, the regular squared-speed responses

$$
D_0(t)=\frac2\pi\left(1-\frac{\arctan t}{t}\right)+t\left(1-\frac2\pi\arctan t\right),\qquad
D_3(t)=\frac{1+3t^2}{t\sqrt{1+t^2}}-\frac1t .
$$

They follow by subtracting the shared $1/t$ from $-\tan\chi\,F'_j(\chi)$ with $t=\tan\chi=R/\ell$. The labels 0 and 3 refer to the original kernels. Their projective degrees are 0 and 1. Mean subtraction suffices for the Newtonian Poisson problem at weight zero. In the relativistic perfect-fluid realization the same degree requires $c_s^2=-1/3$, which is unstable. A successful fit would leave the relativistic support question open.

**Proposed reduction.** Let one common centre carry the regular part. For fixed centre and scale this part is a linear operator of rank one in the source, since it depends only on the total mass $M_b$. Put $C_0=4/\pi$, $C_3=3$ and $\ell=C_j\sqrt{GM_b/A}$. Then

$$
V^2(R)=b(R)+\frac{GM_b}{\ell}D_j(R/\ell).
$$

The pole recombines exactly for an isolated point. The extension to a disk is new in this comparison. At fixed total mass, centre and scale the difference between two radial profiles is exactly their Newtonian difference in squared speed. This predicts the signature of a gas ring without tailoring where the gas is. The rule for $\ell$ makes the whole family nonlinear across masses. The outer fourth power follows from that rule and the limit of $D_j$.

**Mechanical consistency.** With a mass-weighted centre $X$ and distances $s_i=|x_i-X|$, add $\sum_i m_i\phi(s_i)$ to the Newtonian potential energy, where

$$
\phi(s)=\frac{GM_b}{\ell}\int_0^{s/\ell}D_j(u)\frac{du}{u}.
$$

Varying the centre together with the particles gives each acceleration the extra term $-f_i+\sum m_k f_k/M_b$, with $f_i$ the spatial gradient of the radial potential evaluated relative to $X$. Summing gives zero net force and the radial terms give zero torque about $X$. The second term vanishes for an inversion-symmetric population, and cancels from relative accelerations even away from symmetry. This derivation lives on a chosen Newtonian image. It does not derive a spacetime metric, light deflection or an active-space centre.

**Finite centre.** The unsmoothed correction leaves a nonzero acceleration as $R\to0$ from any chosen direction. Replace $\phi(R)$ by $\phi(S)$, $S=\sqrt{R^2+h^2}$, with $h$ the measured exponential stellar disk scale. The chain rule gives

$$
\Delta V_h^2=\frac{GM_b}{\ell}\frac{R^2}{S^2}D_0(S/\ell).
$$

Thus the extra central force is linear in radius and the far plateau is unchanged. Changing $h$ requires changing the light distribution in this prescription. At fixed $h$ and total mass the ring test above still applies. In the small-radius limit $\Delta V_h^2/R^2\to GM_b D_0(h/\ell)/(\ell h^2)$. This number is a useful independent test in resolved cores, where beam smearing matters. A single speed scale cancels from speed ratios, so comparing ratios at several inner radii also tests the assumed shape without that nuisance parameter.

## 68. The comparison to repeat on new galaxies

All entries are pooled outer-speed RMS in km/s. For each galaxy with at least nine radii fit only the first $\lfloor2N/3\rfloor$ if fitting is allowed. Forecast the remaining 1,079 measurements across 132 galaxies. Calibrate $A$ on the 123 flat-speed labels excluding the target when present. Use the empirical relation at its published constant. The scaled column permits the same one velocity multiplier for each method, regularized about one by the training scatter converted to fractional speed units. Paper II §6.5 gives the analytic minimizer.

| Rule | Fixed | Inner scale |
|---|---:|---:|
| Empirical acceleration relation |20.98|13.88|
| Local point law, weight one |24.43|16.76|
| Local point law, weight zero |21.58|14.86|
| Shared centre, weight one |24.53|15.11|
| Shared centre, weight zero |21.47|14.23|
| Shared centre, weight zero, disk scale |21.76|13.41|
| Shared centre, weight zero, effective radius |21.95|14.78|

The local point rule is obtained by replacing $GM$ throughout by $R\max(b,0)$. One can also write it as a radial rescaling. With $p=R\max(b,0)/(GM_b)$ substitute $t/\sqrt p$ in the regular part and multiply its amplitude by $\sqrt p$. Thus a radial change can conceal a change in the effective mass. The code verifies agreement with the direct weight-one local formula on all outer predictions. This is a diagnostic for disks, with no new interpolation fitted.

A paired galaxy bootstrap gives the finite-centre scaled rule a change in total squared error of −6.6% relative to the scaled empirical relation, with a 95% percentile interval from −18.9% to +8.6%. It wins 72 individual comparisons. Fixed, it wins 77 yet has higher pooled error. The weights matter. In galaxies with gas fraction at least one half it scores 14.20 fixed and 9.45 scaled against 15.00 and 11.83. Below one half it scores 24.35 and 14.82 against 23.12 and 14.69. This split was examined after looking at the sample.

Thirty-two repeated five-fold splits of the calibration labels give 21.56–22.03 fixed and 13.33–13.50 scaled for the finite centre. Replacing the acceleration scale by $cH_0/(2\pi)$ gives 25.92 and 13.50. The multiplier largely absorbs the calibration, so the scaled score provides little evidence for a Hubble origin. Its 5th and 95th percentiles are 0.69 and 1.31. These large changes need independent constraints on distance, inclination and reference transport.

**Verdict.** The observed-gas control rules against the particular extension tested in r520. The shared regular field admits competitive predictions without moving the measured gas. This is an existence test. Many variants were explored on the same outer radii. The bootstrap holds predictions fixed and omits search uncertainty. A decisive comparison needs an untouched sample, the same observational allowances for every competitor, a specified method of locating the centre before using a speed, and an independent account of the extra potential in Law I. The first comparison to freeze is the weight-zero finite centre with the catalogue disk scale, reporting both fixed and scaled results and a resolved gas-ring residual test.

**Reproduction.** Run trials.py, validate_trials.py, check_core.py and core_plot.py from the packaged research directory. The first writes per-radius forecasts and galaxy residuals, including the unsuccessful variants. The second resamples the fixed prescriptions and makes Figure 9. The third separately reconstructs the masses and kernel using angular coordinates, checks every finite-centre forecast and the numerical minimum of the speed calibration, then repeats the calibration folds. The last draws the eight forecast examples.

---


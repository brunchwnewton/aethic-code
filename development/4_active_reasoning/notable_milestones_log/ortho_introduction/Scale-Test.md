# Do the weak angle and the Higgs relation work at one scale?

*Projective Gravity P1 · 18 December 2026 · Scalar normalization and running-coupling tests*

**The simplest locked version misses this test.** The [single-line response](Line-Records.html#phase) gives a possible boundary value $\sin^2\theta_W=1/4$. A Standard Model running benchmark reaches it near 4 TeV. At the same scale the smooth, locked Higgs potential gives a considerably larger quartic than the benchmark. This matters because inserting a low-energy angle and the physical Z mass in a tree formula had looked remarkably close.

The calculation below fixes conventions, separates three possible scalar costs and tests the consequences of a single shared agreement parameter. It uses measured masses indirectly through published running couplings. It is a consistency exercise. It makes no new determination of the Higgs mass.

## 1. From the square of two sines to a measurable response

Let $\vartheta$ be the scalar angle and $\beta$ its vacuum value. Write the gauge doublet radius as $\rho=f_H\sin\vartheta$, with $v_H=f_H\sin\beta$ and $s=\Phi^\dagger\Phi=\rho^2/2$. Take the fluctuation $h=f_H(\vartheta-\beta)$ to be canonical. We choose the equal-weight comparison of the common gauge direction and the selected photon. It gives $\beta=\theta_W/2$ if the resulting angle is the scalar angle. This last identification needs a dynamical explanation.

The archived literal square $(\sin\vartheta-\sin\beta)^2$ is a square in the radius. The smooth trial potential is instead a square in its invariant squared norm,

$$
V=\lambda_{\mathrm{pot}}(s-v_H^2/2)^2
=\frac{\lambda_{\mathrm{pot}} f_H^4}{4}(\sin^2\vartheta-\sin^2\beta)^2 .
$$

The two shapes can share a curvature and differ in their cubic interaction. The literal version has a term linear in $\sqrt{s}$ at the origin for a nonzero vacuum radius. See the [shape comparison](Connection-and-Angle.html#higgs).

Differentiating the potential twice at $h=0$, only the square of $ds/dh=v_H\cos\beta$ survives. With $g_Z^2=g^2+g'^2$,

$$
m_h^2=2v_H^2\lambda_{\mathrm{pot}}\cos^2\beta,\qquad
m_Z^2=g_Z^2 v_H^2/4,\qquad
\lambda_{\mathrm{curv}}\equiv m_h^2/(2v_H^2)=\lambda_{\mathrm{pot}}\cos^2\beta.
$$

This separates a coefficient in the action from the local mass response. The same radius in the gauge mass term gives the tree-level single-Higgs coupling to W or Z, relative to a linear doublet, $\kappa_V=\cos\beta$. For the smooth square, $v_H V'''(0)/(3m_h^2)=\cos(2\beta)/\cos\beta$. At the quarter boundary these two ratios are 0.966 and 0.897. They are conditional values at the boundary. Running and additional operators would be needed for a collider comparison.

### The earlier moment cost

For a unit scalar direction $n$ the four gauge moments are $n^\dagger G_A n$, with $G_A=(-g'I,g\boldsymbol\sigma)/2$. Their squared sum is $g_Z^2/4$ because the Bloch vector is unit. Counting half this cost per squared change of magnitude gives $g_Z^2/8$. Letting the second magnitude respond with the [variational coefficient](Line-Records.html#finite) $L$ yields

$$
\lambda_{\mathrm{pot}}=\frac{g_Z^2}{8}(1+L),\qquad
\frac{m_h^2}{m_Z^2}=(1+L)\cos^2\beta .
$$

The second magnitude carries a potential cost and no additional independent gauge kinetic term in this calculation. Two independent equally charged active directions generally fail the [photon test](Paired-Electroweak.html#photon). Lossless exchange with both costs counted gives $L=1$ and the familiar $1+\cos\theta_W$. Independent relaxation gives $L=0$. Neither the half factor nor the relative normalization of scalar and gauge costs follows from the photon angle.

## 2. A single trace can fix the angle and still leave the Higgs free

The [exterior representation](Line-Records.html#matter) suggests a different action. On $\mathbb C\oplus V\oplus\det V$ let $C(\varphi)$ be exterior multiplication by the doublet $\varphi$ plus its adjoint. It connects the even and odd states, and $C^2=(\varphi^\dagger\varphi)I_4$. Let $F$ be the unscaled curvature in the two-dimensional representation and $d\Gamma(F)$ its induced action on all four states. Consider a positive Euclidean norm with a common coefficient $a_0>0$,

$$
a_0 \operatorname{Tr}\!\left[
D_u\left\{\tfrac12 d\Gamma(F_{\mu\nu})d\Gamma(F_{\mu\nu})
+(D_\mu C)^2+(C^2-s_* I)^2\right\}\right],\qquad
D_u=\operatorname{diag}(u,1,1,1).
$$

Here $u>0$ weights only the neutral singlet. The diagonal weight commutes with every gauge transformation. $D_\mu C$ is the covariant derivative on endomorphisms, including the induced connection on the determinant line. This is a trial relative normalization of the three terms.

* The first term gives $Z_W=a_0$ and $Z_B=3a_0$. The neutral singlet has **zero** generator, so changing its weight cannot change this ratio.
* Covariance gives $D_\mu C=C(D_\mu\varphi)$. Thus the second term is $a_0(u+3)|D\varphi|^2$. Set $\Phi=\sqrt{a_0(u+3)}\,\varphi$.
* The third term is $a_0(u+3)(\varphi^\dagger\varphi-s_*)^2$. In canonical variables the quartic is therefore

$$
\boxed{\lambda_{\mathrm{trace}}=\frac{g^2}{u+3}.}
$$

The equal trace gives $g^2/4$. The locked moment prescription gives $g_Z^2/4=g^2/3$ at the quarter. The difference survives even though each construction has one doublet and one photon. A gauge-neutral sector can change the Higgs response through the scalar transition map while leaving the gauge trace untouched. This is an explicit counterexample to extracting a unique Higgs coefficient from the kinetic angle alone.

The trace as written has an ordinary radial kinetic term. Recovering a canonical **angle** additionally requires changing that term. In the patch $\rho<f_H$, adding $(\partial_\mu s)^2/[2(f_H^2-2s)]$ to the Euclidean density changes $\tfrac12(\partial\rho)^2$ into $\tfrac12 f_H^2(\partial\vartheta)^2$. The extra operator is an important qualification to a Standard Model comparison.

## 3. Running the two tests together

Use a reproducible historical reference in the modified minimal subtraction scheme. At $\mu_0=173.34$ GeV take

$$
(g',g,g_s,y_t,\lambda)=(0.35830,0.64779,1.1666,0.93690,0.12604).
$$

These central inputs and beta functions are from [Buttazzo et al., §3 and Appendix B](https://arxiv.org/pdf/1307.3536). Use conventional $Q=T_3+Y$ and $g'$ without the grand-unified rescaling. Retain only the top Yukawa, use the same starting values in both tests, and run the Standard Model alone. We omit new thresholds and running of higher-dimensional operators. At one loop $d g_i/d\log\mu=b_i g_i^3/(16\pi^2)$ with $b_Y=41/6$, $b_2=-19/6$. The analytic check on the numerical gauge crossing is

$$
\log(\mu_q/\mu_0)=
\frac{8\pi^2[g'(\mu_0)^{-2}-3g(\mu_0)^{-2}]}{b_Y-3b_2}.
$$

The crossing sets $g^2=3g'^2$. The scalar has still had to run to that same scale.

| At $\mu_q$ | One loop | Two loops |
|---|---:|---:|
| Gauge crossing, TeV | 3.830 | 3.961 |
| Standard Model $\lambda$ | 0.07647 | 0.07782 |
| Relaxed moment cost, curvature | 0.06202 | 0.06208 |
| Locked moment cost, curvature | 0.12405 | 0.12417 |
| Locked moment cost, potential coefficient | 0.13295 | 0.13308 |
| Equal trace, linear doublet | 0.09971 | 0.09981 |
| $L$ required by curvature comparison | 0.233 | 0.253 |
| $L$ required by coefficient comparison | 0.150 | 0.169 |

<!--SCALE_PLOT-->

**Two-loop diagnostic.** Comparing curvature directly, the locked model would need an additive change $0.07782-0.12417\simeq-0.04635$. Matching the coefficient of $(\Phi^\dagger\Phi)^2$ would need about $-0.05527$. The equal trace also overshoots. Adjusting its neutral weight to $u\simeq2.13$ would fit the coefficient, illustrating the freedom rather than explaining it. These numbers quantify the missing effect. Neither comparison is a one-loop matching calculation for the nonlinear theory.

A crossing of two running couplings always depends on the assumed light degrees of freedom and matching convention. A similar scale for the same gauge ratio occurs in [other weak-sector constructions](https://arxiv.org/abs/1304.6092). The calculation here supplies no evidence that a physical state appears at that energy.


## 4. Eliminate the agreement parameter before comparing data

For the shared variance rule let $x=\sin^2\theta_W$, $d=1$ for one plane per record and $d=6$ for a whole two-form. The [record minimization](Line-Records.html#finite) and equal-weight angular rule give

$$
k=\frac{12(4x-1)}{d(1-2x)},\qquad
L=\frac{6(4x-1)}{d(1-2x)+6(4x-1)},\qquad
\cos^2\beta=\frac{1+\sqrt{1-x}}2 .
$$

This is a curve in the space of couplings. At $x=1/4$ it gives $k=L=0$. Exact reversible exchange is a different scalar hypothesis. For any allowed $k$ the curve has $x\ge1/4$, so the earlier low-energy illustrative input $0.23129$ cannot lie on it. At a single tree scale the largest squared mass ratio on the curve is about 1.729 for $d=1$ or 1.707 for $d=6$. For comparison the earlier locked formula near the low-energy input gave about 1.877. This rules out using the common variance rule as a direct low-energy tree fit.

Now allow the scale to vary. At each scale above the crossing the running $x$ fixes $k$. Use that value in the scalar relation and seek equality with the running benchmark. The two diagnostics compare $\lambda$ with either the local curvature or the coefficient of the invariant quartic.

| Record and matching choice | One-loop scale, TeV | Two-loop scale, TeV | Two-loop $k$ | Two-loop $L$ |
|---|---:|---:|---:|---:|
| One plane, curvature | 6.80 | 7.67 | 0.330 | 0.142 |
| One plane, coefficient | 5.55 | 6.15 | 0.218 | 0.098 |
| Whole two-form, curvature | 10.94 | 13.79 | 0.105 | 0.050 |
| Whole two-form, coefficient | 7.71 | 9.33 | 0.072 | 0.035 |

Two unknowns, $k$ and the scale, have been selected by two input-dependent relations. These are **conditional fits**. They use a Higgs-dependent input. The range between the rows is a sensitivity to the definition of a record and to matching, with no statistical interpretation.

For the first two-loop example, halving the weight of scalar agreement relative to gauge agreement moves the intersection to 9.82 TeV. Doubling it moves the intersection to 6.13 TeV. Varying the reference $y_t$ by $+0.005$ or $-0.005$ instead moves it to 7.08 or 8.33 TeV. These variations are deliberate stress tests. Changing the assumed spectrum could have a larger effect.

## 5. What could settle the scalar question?

1. **Specify what one realization preserves.** The [oriented overlap rule](Line-Records.html#overlap) fixes a kinetic ratio under stated conditions. Its even response cannot determine the neutral singlet weight. An independent calculation of the cost of changing a scalar transition into that singlet would discriminate between trace models.
2. **Distinguish exchange from relaxation.** Transport a local scalar and reverse the same path with its record intact. Compare this with changing the first magnitude while allowing the unused one to re-equilibrate. These protocols measure a reversible map and a susceptibility, respectively.
3. **Match the action, including the derivative operator.** A real prediction requires a microscopic spectrum, normalization of the scalar kinetic term, finite threshold corrections, scale evolution with those operators and conversion to pole observables. The scalar self-coupling and the single-Higgs coupling to vectors then provide tests beyond the two masses.

The gauge part is more constrained than it was. The Higgs calculation shows exactly where another principle has to enter. No part of this running test changes the conditional gravity equations or establishes ultraviolet consistency of the eight-dimensional theory.

### Reproduce the calculation

Run [record_running.py](checks/record_running.py) with Python, NumPy and SciPy. The code integrates in $\log(\mu/\mu_0)$, checks the analytic one-loop crossing, and prints both comparison tables and the sensitivity tests. [line_records.py](checks/line_records.py) checks the weighted exterior algebra independently. The Particle Data Group reviews of the [electroweak sector](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) and [Higgs sector](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-higgs-boson.pdf) give the conventional context. All quoted numerical runs here use the explicitly listed historical inputs.


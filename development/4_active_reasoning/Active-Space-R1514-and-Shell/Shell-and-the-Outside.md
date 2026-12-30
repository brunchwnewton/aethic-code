# How much of the inertial background belongs to the shell?

**Companion to “Gravity before the mean”, §5 · 30 December 2026**

Entries 244, 476, 489, 540, 557 and 772 ask what else is being imposed when one says that the only body is a rotating shell. This note separates a relativistic result, a useful rewrite and a proposal for a variable outer reference. The key question is what supplies an independent angular comparison after exterior matter has been removed.

## 1. What vacuum leaves open

Take a stationary thin spherical shell at fixed **areal** radius $R$, ADM mass $M$, regular flat interior and Schwarzschild vacuum exterior at zero order. Work to first order in its angular velocity, to all orders in the static compactness, and use the asymptotically normalized time. Let $\Omega_s$ describe the shell, $\omega$ the interior inertial axes, and $\Omega_b$ the reference at infinity, using a common angular coordinate. Only differences are used.

The regular rotational dipole is constant in the cavity. In the connected exterior vacuum its stationary field obeys $(r^4\omega')'=0$ in areal coordinates. With angular momentum $J$ the solution and its boundary value are

$$
\omega(r)-\Omega_b=\frac{2GJ}{c^2r^3},\qquad
\boxed{J=I_{\rm vac}(\omega-\Omega_b),\quad
I_{\rm vac}=\frac{c^2R^3}{2G}.}
$$

Vacuum removes the local matter current from this equation. The homogeneous solution still has a constant and an angular momentum coefficient. Choosing the exterior, its regularity and its boundary condition supplies physical information. A coordinate rotation changes all three rates equally, so this is no claim for an absolute direction given by the coordinates.

There is a variational way of reading the same equation. Minimize the positive quadratic functional $c^2\int_R^\infty r^4(\omega')^2 dr/(12G)$ at fixed endpoint rates. Substitution gives $I_{\rm vac}(\omega-\Omega_b)^2/2$. Its derivative with respect to the inner endpoint value is the angular momentum. This is a response functional normalized by the vacuum angular momentum law. It is not a calculation of the entire relativistic energy at second order in rotation.

**The mass scale the question suggested.** $I_{\rm vac}/R^2=c^2R/(2G)$. This equals the mass whose Schwarzschild radius would be $R$. Conversion to the mass of an equivalent Newtonian thin shell uses $I=(2/3)M_{\rm eq}R^2$ and gives $3c^2R/(4G)$ instead. Both describe a boundary response. Neither measures a mass of unseen exterior material. In this GR calculation the relevant length is the shell's areal radius. Replacing it by the leaf radius $\ell$ would require deriving a different boundary problem. Even if $R=\ell$, the first convention gives only $4/(3\pi)$ of the archive's $M_{\rm complete}=3\pi c^2\ell/(8G)$ on the full sphere.

## 2. The exact interpolation within the slow-rotation problem

Put $C=GM/(Rc^2)$ and $\alpha=\sqrt{1-2C}$. For a static supported shell with surface rest energy density $\sigma$ and tangential surface pressure $p$, the junction conditions give

$$
\sigma=\frac{c^4}{4\pi GR}(1-\alpha),\qquad
\frac p\sigma=\frac{1-\alpha}{4\alpha}.
$$

The proper relative speed is $R\sin\theta(\Omega_s-\omega)/\alpha$. The angular momentum integral uses the surface momentum density $(\sigma+p)v/c^2$ and the lever arm $R\sin\theta$. Hence

$$
J=I_s(\Omega_s-\omega),\qquad
I_s=\frac{8\pi R^4}{3c^2\alpha}(\sigma+p)
=\frac{c^2R^3}{6G}\frac{(1-\alpha)(1+3\alpha)}{\alpha^2}.
$$

Matching the two expressions for $J$ gives a weighted average and its exact fraction,

$$
\omega=\frac{I_s\Omega_s+I_{\rm vac}\Omega_b}{I_s+I_{\rm vac}},
\qquad
\boxed{f=\frac{\omega-\Omega_b}{\Omega_s-\Omega_b}
=1-\frac{3\alpha^2}{1+2\alpha}.}
$$

Equivalently, $\omega$ minimizes $[I_s(\Omega_s-\omega)^2+I_{\rm vac}(\omega-\Omega_b)^2]/2$. This restates Brill and Cohen. In their isotropic radius convention put $a=GM/(2c^2)$ and $R=\bar R(1+a/\bar R)^2$. Then $\alpha=(\bar R-a)/(\bar R+a)$ and $f=4a(2\bar R-a)/[(3\bar R-a)(\bar R+a)]$.

| $GM/(Rc^2)$ | Interior fraction of shell rate relative to the outer frame | $p/\sigma$ |
|---:|---:|---:|
| 0.01 | 1.34% | 0.00254 |
| 0.10 | 13.94% | 0.0295 |
| 0.25 | 37.87% | 0.1036 |
| 0.40 | 68.33% | 0.3090 |
| 0.48 | 91.43% | 1 |
| 0.495 | 97.50% | 2.25 |

For small $C$, $I_s$ tends to $2MR^2/3$ and $f=4C/3+O(C^2)$. The approach to $f=1$ is formal for this particular static support. Indeed the dominant energy condition $\sigma\ge |p|$ requires $\alpha\ge1/5$, so here $C\le12/25$ and **$f\le32/35$**. This bound does not apply to arbitrary thick, moving or differently supported shells. Perfect dragging in this limit should not be advertised as an attainable ordinary material shell.

## 3. Four meanings of “there is nothing outside”

| What is imposed | What remains |
|---|---|
| Vacuum matter stress outside, asymptotically flat end | The exterior dipole response above. Even an arbitrarily light shell has an independent comparison to infinity. |
| Vacuum to a finite boundary at $L>R$ whose rotation is prescribed | $I_{\rm vac}(R,L)=c^2/[2G(R^{-3}-L^{-3})]$. Moving this boundary to infinity leaves the finite response of §1. |
| A freely varying exterior rotation with no imposed angular momentum and no other angular momentum reservoir | Within this one-mode stationary variational problem, stationarity sets $J=0$. The shell rate equals the inertial rate. A common rate can be removed and no independent nonzero spin has been realized. |
| A closed slice without a boundary | The global momentum constraint must be checked. For an exact axial Killing field $\xi$ of the spatial metric, integrate the divergence of the symmetric canonical momentum contracted with $\xi$. The boundary term vanishes and the contraction with $D_{(i}\xi_{j)}$ vanishes. The integrated axial matter current must sum to zero. One uncompensated shell current is inadmissible under those assumptions. Existence of the static closed background itself requires separate constraints. |

The third case is a change of boundary data. General relativity does not require free variation of the asymptotic frame when matter vanishes. A vacuum can also contain waves, a horizon or other boundary data. A gyro, a time history, the shell's support or a light circuit may provide independent angular information even when no exterior stars are present. Rotational dipole dragging does not settle centrifugal effects at higher order, the choice of absolute angle or the full inertial structure.

## 4. Two different ways of getting close to one

Here is a model for the question that goes beyond the original solution. Let a boundary at $L$ have rate $b$ with finite resistance $K$ to moving away from a reference rate $\Omega_0$. In a common time convention compare

$$
\mathcal E=\tfrac12 I_s(\Omega_s-\omega)^2+
\tfrac12 I_{\rm vac}(R,L)(\omega-b)^2+\tfrac12 K(b-\Omega_0)^2.
$$

For shorthand take $I_v=I_{\rm vac}(R,L)$. First minimize over $b$, then $\omega$. The exterior weights combine reciprocally,

$$
I_{\rm out}=\frac{I_vK}{I_v+K},\qquad
f_*=\frac{I_s}{I_s+I_{\rm out}},\qquad
\min\mathcal E=\frac12 I_{\rm rel}(\Omega_s-\Omega_0)^2,\quad
I_{\rm rel}=\frac{I_s I_{\rm out}}{I_s+I_{\rm out}} .
$$

This is an effective boundary model. It is not an exact two-shell Einstein solution. The two independent limits are decisive.

| Operation | $f_*$ | $I_{\rm rel}$ | Meaning |
|---|---:|---:|---|
| Increase $I_s$ without bound at fixed positive $I_{\rm out}$ | $\to1$ | $\to I_{\rm out}$ | The shell carries the axes along while a relative comparison survives. |
| Remove the last independent anchor, $K\to0$, at finite positive $I_s$ | $\to1$ | $\to0$ | The comparison itself loses weight. Exactly at zero, the unused $\Omega_0$ no longer defines a physical dragging fraction. |

For example $I_s=99,I_{\rm out}=1$ and $I_s=1,I_{\rm out}=1/99$ both give $f_*=0.99$. Their relative stiffnesses are $0.99$ and $0.01$. A measurement of the fraction alone cannot distinguish them. Measuring the angular momentum response $J/(\Omega_s-\Omega_0)$ would distinguish them while the comparison is available.

This is where agreeing structure adds a precise qualification. Setting $T_{\rm outside}=0$ does not set $K=0$. An absence of exterior *matter* and an absence of independent angular *comparisons* are different constraints. Also $K=0$ can make “the shell rotates at this nonzero rate relative to the outside” itself unavailable. It is inconsistent to delete the last thing through which the prescribed rate is meaningful and still use that same rate as an independently fixed input.

## 5. A test for deriving the anchor from records

In *Gravity-Before-the-Mean.md*, §5, the relative quantum Fisher information of $n$ shell markers and $m$ independent comparison markers is $nm/(n+m)$. Under elimination of the common angle its weights combine exactly like $I_{\rm rel}$. To give $K$ the same origin would require a law converting information to mechanical inertia and identifying which records couple to this rotational mode. A bare number of markers is dimensionless. GR's $I_{\rm vac}$ already has the required dimensions, but invoking it uses $G$ as an input.

An explicit conditional prediction can nevertheless be stated. If all three angular comparisons admit a common calibration of stiffness and distinguishability, then at fixed shell the normalized relative stiffness obeys $I_{\rm rel}/I_s=1-f_*$. In the shell-marker example the corresponding identity is $\mathcal I_\delta/n=m/(n+m)$. Loss of an independent reference and loss of a distinguishable angle must occur together in the zero-anchor limit. A proposed active reduction which still distinguishes that lost angle through some other output has retained another comparison, and its $K$ must be recalculated. This is a way to ask which other mappings the shell Aethus changes without assuming the answer.

The strongest presently defensible inference is that a scale of order $c^2R/G$ arises as the mass equivalent of exterior rotational response in ordinary gravity. Deriving $G$, or identifying this response with the leaf's complete mass, would need a calculation of $K$ and the exterior operator from the active constraints without first inserting Einstein's vacuum normalization.

## References and audit

- [Brill and Cohen, Rotating Masses and Their Effect on Inertial Frames](https://doi.org/10.1103/PhysRev.143.1011).
- [Bræck, Grøn and Farup's shell derivation in The Cosmic Causal Mass, Appendix A, especially A26–A28 and A50–A56](https://doi.org/10.3390/universe3020038). The equations above use areal radius.
- [Schmid, Mach's principle and frame dragging in perturbed cosmology](https://arxiv.org/abs/0801.2907) for a distinct cosmological boundary problem.

The two-weight rewrite and the pressure bound are direct consequences of the stated shell solution. The third adjustable weight is a proposed comparison model. None of the equalities between its coefficients and a physical record measure is asserted as an established result.


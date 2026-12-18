# From common records to corrected lepton masses

*Projective Gravity P1 · 17 December 2026 · Companion to Entries 354, 767 and 768*

**A leading square and a shared correction can be tested separately.** The older field guide already performed the exact-angle finite-gap test in §XXXIV.14. Here the question is whether the newer comparison model gives a reason to use those two different factors, how it could be supplied by the same records as frame selection, and what else the correction would imply.

The strongest conditional result is that one unitary extension of the comparison and one consistency requirement fix the leading overlap at $|h|^2=1/2$. The phase $2/9$ remains an independent hypothesis. With that phase, the two different factors pass the external tau check at the current precision. The same mass correction also measures an integrated admixture of the heavy fields.

The [Higgs coupling test](Paired-Electroweak.html#lepton) distinguishes which of the two mixings can follow the observed Higgs.

[Entry 782](Spindles-782.html#matrix) tests whether two record ensembles giving the same gravitational metric can produce different internal transport.

[Entry 785](Cubic-785-787.html#matching) compares the fitted mass gap with the scale of the weak-angle boundary.

**Related derivation** · [A stationarity test with the full corrected response](Inside-the-Cubic.html#mass).

## 1. A frame and its uncertainty from the same records

Work **after** a trial real form and clock have been supplied by the [complex construction](Modes-and-Centrades.html). Each frame in the two rows then has a spatial triad. Suppose four directed records $a_i,b_i$ are available in these frames, with three admissible cyclic associations $\pi_j$ of the labels other than one anchor. Choosing directed records is extra information. A simultaneous sign reversal of a paired comparison is immaterial.

For equal positive weight $w$ set

$$
C_j(R)=w\sum_{i=1}^4(1-a_i^T R b_{\pi_j(i)})
=4w-\operatorname{tr}(R^T M_j),\qquad
M_j=w\sum_i a_i b_{\pi_j(i)}^T .
$$

$R\in SO(3)$ aligns the frames. With normalized Haar measure define $Z_j=\int e^{-C_j(R)}dR$ and, for equal priors, $\rho_j=Z_j/\sum Z_k$. This is the matrix Fisher model of rotation conditional on an association. It specifies a probability measure beyond the existential validity rule in the [many-body chapter](Many-Centrades.html#conjunction).

For $M_j=U\Sigma V^T$ with descending singular values the optimum is $R_*=U\operatorname{diag}(1,1,\det(UV^T))V^T$. Put $S=M_jR_*^T$, $K=\operatorname{tr}(S)I-S$. For a relative unit quaternion $q=(q_0,\mathbf q)$, $R=R(q)R_*$, the exact cost increase is

$$
C_j(R)-C_j(R_*)=2\mathbf q^T K\mathbf q .
$$

This follows from the quaternion rotation formula since $S$ is symmetric. The quadratic angular stiffness is $K$. With unit bare stiffness, response to a force along $e$ gives the earlier trial $e^T(I+K)^{-1}e$. The data have now specified both the best alignment and its stiffness.

A different candidate for a projective filter uses the second moment $Q=\langle q q^T\rangle$ of unit quaternion coordinates, insensitive to the sign of the lift. Use the same absolute frame when pooling different branches. Set $D=(Q/\lambda_{\max}(Q))^{1/2}$. Its principal attenuation factors squared are the ratios of eigenvalues. An isotropic branch gives exactly the *form* $\operatorname{diag}(1,\varepsilon,\varepsilon,\varepsilon)$ in adapted coordinates. Haar randomness gives $I$, a single sharp frame gives a rank-one limit. This filter and static force susceptibility are different observables. Applying either to the complementary Hamiltonian remains a physical matching assumption.

## 2. Sharp localization can leave several associations alive

Let the four sign columns be $(+++),(+--),(-+-),(--+)$. Denote them by $s_i$. Put $a_i=\operatorname{diag}(a)s_i$, $b_i=\operatorname{diag}(b)s_i$ for positive unit triples $a,b$. Let $P$ rotate the three coordinate axes cyclically about $n=(1,1,1)/\sqrt3$, with $s_{\pi_j(i)}=P^js_i$. Then

$$
M_j=4w\operatorname{diag}(a)P^{-j}\operatorname{diag}(b),\qquad
R_j=P^{-j},\qquad C_{j,\min}=2w|a-P^{-j}b|^2.
$$

For $a=b=n$, the stiffness is $8wI/3$ in each branch and the associations have equal weights. The three peak quaternions are $q_j=(\cos(\pi j/3),-n\sin(\pi j/3))$. Each conditional moment has form $B I+(A-B)q_j q_j^T$. Pooling gives eigenvalues $((A+B)/2,(A+B)/2,B,B)$. One plane retains equal leading weights however sharply each branch is selected.

| Record weight $w$ | Conditional attenuation | Two largest pooled eigenvalues |
|---:|---:|---:|
| 1 | 0.402918 | 0.390827 each |
| 20 | 0.069120 | 0.495290 each |
| 500 | 0.013698 | 0.499812 each |

The pooled uncertainty can be resolved by learning the association. It does not imply that the actual frame can rotate freely within a selected branch.

### A limiting regime with unequal weights

Let $a=\widehat{n+w^{-\nu}u}$ and $b=\widehat{n+w^{-\nu}v}$, with $u,v\perp n$, $\nu>0$. Hats denote unit normalization. The cost difference is of order $w^{1-2\nu}$ while all three Hessian prefactors agree asymptotically. For $\nu>1/2$ the weights become equal. For $\nu<1/2$ a unique best association wins if there is no tie. At $\nu=1/2$ all three widths go to zero but the association weights have a finite limit,

$$
\rho_j=\frac{\exp[\kappa\cos(\beta+2\pi j/3)]}
{\sum_k\exp[\kappa\cos(\beta+2\pi k/3)]},
\qquad \kappa=4|u||v|.
$$

Here $\beta$ is the oriented angle from $v$ to $u$. The result follows by expanding $2|u-P^{-j}v|^2$. In particular, sharply localized frame data can still have a three-way ambiguity.

Write $\omega=e^{2\pi i/3}$ and $h=\sum_j\rho_j\omega^{-j}=c e^{i\delta}$. In the limit the pooled quaternion moment on the plane spanned by the scalar axis and $n$ is

$$
Q_{\mathrm{plane}}=\tfrac12
\begin{pmatrix}1+\operatorname{Re}h&\operatorname{Im}h\\
\operatorname{Im}h&1-\operatorname{Re}h\end{pmatrix}.
$$

Its eigenvalues are $(1\pm c)/2$ and the two remaining eigenvalues vanish. The leading axis turns by $\delta/2$ in quaternion coordinates. With $c=1/\sqrt2$ the residual ratio of principal amplitudes is $\sqrt2-1$. This is an unresolved comparison across associations, not the within-branch mobility.

### A test of whether a mass comparison could determine access

Use the [two-block experiment](Modes-and-Centrades.html#p1) with three normalized axes proportional to $(1,2,4),(1,3,-2),(-1,2,1)$. Set $m_i=P^{-j_i}n_i$. In all 27 assignments both lists span. Their Gram matrices agree exactly in the three cases $j_1=j_2=j_3$. With independent assignments of the same marginal $\rho$, the chance of the larger control algebra is

$$
1-\sum_j\rho_j^3=\frac{8-6c^2-2c^3\cos 3\delta}{9}.
$$

At the ideal mass parameters this is $0.4938104$. With one association shared across all three bodies it is zero at the **same** marginal $h$. This is a discriminating example. A one-site spectrum cannot by itself determine the correlations that enable hopping. This particular control experiment allows real split rotations outside the complex-linear group.

## 3. Where the phase and the three eigenvalues enter

Supply an oriented comparison phase by $L_k(j)=\sqrt{\rho_j}\,\omega^{-jk}$. Its Gram matrix is

$$
X=I+hC+\bar h C^\dagger,\qquad
(Cv)_k=v_{k+1},\qquad x_j=1+2c\cos(\delta+2\pi j/3)=3\rho_j .
$$

Thus the very same $h$ can describe the pooled direction and the comparison. A classical probability distribution alone does not enforce this coherent phase assignment. The three-cycle is a permutation of associations. Neither the row exchange nor the antipodal operation on a single chosen grouping generates it.

In [Entry 768](Flavor-768.html#comparison) the same weights are $(pq+(1-p)(1-q),p(1-q),(1-p)q)$. At the ideal parameters $c=1/\sqrt2$, $\delta=2/9$ the values are $(0.793146057,0.013449969,0.193403973)$ in $(\tau,e,\mu)$ order. One pair of seeds is $p=0.80330266,q=0.98325666$. A common rescaling of both spinor ratios preserves the circular mass ratio at leading order. That operation cannot cure its small discrepancy.

### Inverting the target is a diagnostic

Every positive triple can be written in the limiting exponential family. The identity

$$
\kappa e^{i\beta}=\tfrac23\sum_j(\log\rho_j)\omega^{-j}
$$

gives $\kappa=2.39073444$, $\beta=40.0741343^\circ$ for the ideal target. Equal perturbation lengths $|u|=|v|=0.77310000$ suffice. These are inferred inputs. Rounding the angle to a tempting exact $40^\circ$ and solving $\sum\rho_j^2=2/3$ gives $\kappa=2.38396321$ and $\delta=0.22180560$. The leading electron-to-muon ratio is then $0.00495020$, about $2.35\%$ too high. The small common correction below pushes this ratio further upward near zero coupling. The simple angular guess fails.

For reproduction, if $S$ has diagonal entries $s_i\ge0$ the normalized rotation integral after removing $e^{-C_{\min}}$ is

$$
\frac12\int_0^2 e^{-(s_3+\min(s_1,s_2))t}
I_{0e}((s_1+s_2)(2-t)/2)\,
I_{0e}(|s_1-s_2|t/2)\,dt ,
$$

where $I_{0e}(x)=e^{-|x|}I_0(x)$. Use $t=1-R_{33}$ in the relative rotation and integrate the two remaining circular angles. The accompanying code also integrates the quaternion moments. For the inferred inputs, the weights at $w=100$ are $(0.790945,0.013895,0.195159)$, approaching the target at large $w$.

## 4. Why two different steps could produce the square

Set $H=(e^{i\delta}C+e^{-i\delta}C^\dagger)/2$, so $X=I+2cH$. Suppose that a directed comparison is the visible part of a norm-preserving step with one extra binary channel. Require a common diagonal amplitude $h$ and symmetry under exchange of the two internal channels. The step has form $C\otimes B$ with

$$
B=hI+z\sigma_x,\qquad |z|^2=1-c^2,\qquad
\operatorname{Re}(\bar h z)=0.
$$

For $0<c<1$ this forces, up to exchanging signs,

$$
B=e^{i\delta}(cI+i\sqrt{1-c^2}\,\sigma_x).
$$

The two exchange parities therefore see phases $\delta\pm\alpha$, where $\cos\alpha=c$. In each channel add the identity to the Hermitian part of the directed step,

$$
A_\pm=I+\tfrac12(e^{i(\delta\pm\alpha)}C+e^{-i(\delta\pm\alpha)}C^\dagger).
$$

On a Fourier mode the factors are $1+\cos(\theta_j\pm\alpha)$ with $\theta_j=\delta+2\pi j/3$. Their product is exactly $(\cos\theta_j+c)^2$. Thus

$$
A_+A_-=(H+cI)^2.
$$

**A useful consistency condition.** Ask that resolving the binary channel and taking the two different steps give the same leading mass ratios as squaring the unresolved comparison. At three distinct cosine values equality up to an overall factor is a polynomial identity. Comparing coefficients in $(H+cI)^2=k(I+2cH)^2$ yields

$$
\boxed{c^2=\tfrac12,\qquad \alpha=\pi/4,\qquad A_+A_-=X^2/2.}
$$

The requirement survives an extra common contrast $0<t\le1$ multiplying the Hermitian part in both steps while holding $X$ fixed. The product has coefficients $1-t^2(1-c^2),2tc,t^2$. Matching yields $k=t/2$, $t=2c^2$ and $(1-c^2)(1-4c^4)=0$, again giving $t=1$ in the interior.

For a positive spectrum the leading Koide ratio is $(1+2c^2)/3$, hence $2/3$. This derivation uses **two premises**, the particular unitary completion and agreement of leading mass ratios. Unitarity alone gives a family of $c$. No step fixes $\delta$. The extra channel has no demonstrated identification with electric charge, a physical heavy particle or the P1 exchange.

## 5. The square is the first term

Keep $c=1/\sqrt2$ and $\delta=2/9$ exact in the input. Let $a_\pm=1+\cos(\theta_j\pm\pi/4)$ in mode $j$. They obey

$$
a_+a_-=x_j^2/2,\qquad a_++a_-=1+x_j,\qquad
a_+^2+a_-^2=1+2x_j .
$$

Use the archived finite-gap construction with one coupling scale $g$ and gap $\Lambda>0$,

$$
\mathcal M_j=\begin{pmatrix}0&g a_+\\ g a_-&\Lambda\end{pmatrix},
\qquad D_\pm=\sqrt{\Lambda^2+g^2(a_+\pm a_-)^2}.
$$

These are Dirac mass blocks. The light and heavy masses are the singular values

$$
m_j=\frac{2g^2 a_+a_-}{D_++D_-},\qquad M_j=\frac{D_++D_-}{2}.
$$

The determinant fixes $m_j M_j$. Define $\epsilon=(g/\Lambda)^2$, $k=g^2/(2\Lambda)$ and $W_j=1+2x_j$. Expanding the exact light mass gives

$$
m_j=k x_j^2
\left[1-\frac{\epsilon W_j}{2}
+\frac{\epsilon^2}{8}(3W_j^2+x_j^4)+O(\epsilon^3)\right].
$$

**After absorbing the common scale change the first new additive term is proportional to $-x_j^3$.** Repeating the same step $a_+=a_-=x_j/\sqrt2$ instead gives $W_j=x_j^2$ and a quartic correction. The two constructions agree on the leading square, then disagree in a measurable direction.

There is a possible reason to test equal couplings. Let $F$ interchange sites 1 and 2, so $FCF=C^\dagger$, and put $\mathcal F=\operatorname{diag}(F,F)$. In the full matrix with off-diagonal blocks $g_LA_+,g_RA_-$ impose $\mathcal M(\delta)=\mathcal F\mathcal M(-\delta)^\dagger\mathcal F^\dagger$. With real orientation-independent constants this forces $g_L=g_R$. A covariance rule allowing the couplings to depend on the orientation would only relate opposite readings. The stronger rule is a hypothesis.

### One external mass check

Use the [2026 Particle Data Group lepton summary](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf), with masses in MeV. The inputs for fitting are $m_e=0.51099895069(16)$ and $m_\mu=105.6583755(23)$. Reserve $m_\tau=1776.93(9)$.

The ideal ratio is $0.004836284141$, versus $0.004836331699$ measured. Its required fractional increase is $9.83354$ parts per million. Calibrating the uncorrected square with the electron alone gives $m_\mu=105.6594145$ MeV. Fit $\epsilon$ on the small-coupling branch to the ratio, then $k$ to the electron. Use the exact singular values throughout.

| Order of comparisons | $\epsilon$ | Gap in TeV | Tau in MeV | Difference in measured standard deviations |
|---|---:|---:|---:|---:|
| Same twice | $5.87052\times10^{-5}$ | 10.69 | 1776.68984 | −2.67 |
| Opposite parities | $1.82154\times10^{-5}$ | 34.46 | 1776.90927 | −0.23 |

For opposite parities $g=147.08$ GeV and $k=313.86232$ MeV in this normalization. The propagated uncertainty of the tau estimate from the two fitted masses is about $0.00017$ MeV under independent input errors. This accounts for no theory uncertainty. The gap and couplings are model parameters. A direct light mass, freely split couplings or radiative matching could change the test.

### Do the same terms move both offsets?

Define $\mathcal K=\sum m/(\sum\sqrt m)^2$ and $\delta_{\mathrm{eff}}=\arg(\sqrt{m_\tau}+\bar\omega\sqrt{m_e}+\omega\sqrt{m_\mu})$ in this ordering.

| Spectrum | $10^6(\mathcal K-2/3)$ | $10^6(\delta_{\mathrm{eff}}-2/9)$ in radians |
|---|---:|---:|
| Leading square | 0 | 0 |
| Opposite parities | −3.374 | +3.982 |
| Same twice | −15.762 | +19.248 |
| Reported masses | −2.203 ± 5.081 | +2.540 ± 6.261 |

Yes, one finite gap moves both in the observed directions, with the first model compatible with their joint size. It does not hit both central values exactly. The two empirical offsets have a linearized correlation about $-0.999999998$ under independent input errors. They mostly describe the same uncertain tau mass. With two fitted parameters and three masses there is **one independent consistency check**. This is a retrospective test of a model already discussed in the archive. A physical pole prediction would need the scale dependence and radiative corrections under control.

## 6. What the correction says about the heavy channel

Let $P_L,P_R$ be the squared heavy-field components of the normalized left and right **light** singular vectors. Spectral decomposition of the two diagonal products gives

$$
P_L=\frac{g^2a_+^2-m^2}{M^2-m^2},\qquad
P_R=\frac{g^2a_-^2-m^2}{M^2-m^2}.
$$

Since $M^2-m^2=D_+D_-$ and $mM=g^2a_+a_-$, put $m_0=g^2a_+a_-/\Lambda$ and differentiate at fixed $g,a_\pm$,

$$
\boxed{P_L+P_R=1-\frac{\Lambda^2}{M^2-m^2}
=\frac{\partial\log(m/m_0)}{\partial\log\Lambda}.}
$$

Integrating gives $\log(m_0/m)=\int_\Lambda^\infty(P_L+P_R)\,d\Lambda'/\Lambda'$. At first order the fractional mass deficit is half the summed admixture. The exact correction is therefore tied to a response of the state vectors. It need not be a freely chosen correction for each particle.

| Mode | $P_L$ in parts per million | $P_R$ in parts per million | Mass deficit in parts per million |
|---|---:|---:|---:|
| Electron | 0.000011 | 19.685 | 9.843 |
| Muon | 39.111 | 0.240 | 19.676 |
| Tau | 42.849 | 62.034 | 52.445 |

The labels interchange if the two factors are reversed. Relating the entries to a measured weak current needs a representation assignment and a coupling to detectors. They are internal probabilities, distinct from the detector residue in [Entry 767](Celestial-767.html#residue). The calculation suggests an additional observable if a physical completion specifies those couplings.

### Source trail and reproducibility

* The supplied brief, Entries 141–142, 288, 354–355, 377, 385–386, 642, 668, 709 and 767–768. Field guide v45.6, XXXIV.9–10, .14, .16 and .23 for the dual factors, exact-angle test and split-coupling caveat, XXXV.40 for the finite record kernel, and XLII.152, .163–164 for residues and comparison mechanisms.
* For rotation distributions see [Lee on the matrix Fisher distribution](https://arxiv.org/abs/1710.03746). For sensitivity to radiative effects in a lepton mass relation see [Sumino](https://arxiv.org/abs/0812.2090). These references provide context for the techniques.
* Run [records_masses.py](checks/records_masses.py) with NumPy and SciPy. It checks the exact rotation cost, integrates the evidence, verifies both matrix factorizations, fits the two masses, compares with a direct singular value decomposition, differentiates the correction and integrates the state admixtures. No heavy partner or exact flavor phase has been observed or derived by these computations.


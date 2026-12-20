# Active space · Fields and review

*Part J, §§57–62 · Companion to the galaxy study and the v0.13 foundation.*

## 57. Several centrades, one ordinary solution

*Answers to Entries 920–931 and review of v0.12. Conventions here use $G=c=1$, $F=dA$, $\nabla_b F^{ab}=4\pi j^a$. Reversing the Maxwell index order reverses the charge sign at fixed potential. The metric and electromagnetic stress are unchanged.*

The ordinary–ortho splitting and the ray–event reductions coexist. At a regular point of an imported metric we can choose an orthonormal coframe and embed its Lorentzian plane in the split trace form, then complete the complementary plane. That is a local realization. A global selection of the plane, the matter response and an antipodally compatible topology remain additional problems. The negative reference line, the positive stationary Einstein–Maxwell line and the calibrated event line have different roles. A single spotlight does not select a universal real section.

In a null basis put $J=E_{13}+E_{22}+E_{31}$, $w=(V,1,0)^t$, $P=ww^\dagger J$, $X=P-I/3$. Direct multiplication gives

$$
P=E_{22}+V(E_{12}+E_{23})+V^2 E_{13},\quad
[P,dP]=-(E_{12}-E_{23})dV,\quad
(dX(\xi))^2=(\xi V)^2E_{13}.
$$

Thus the map has rank at most one, dropping to zero at a critical point. It follows one null direction in the target while tracing a parabola in matrix entries. The line comparison is flat. Its matrix element $P_{13}$ includes all the terms $2m_i m_j/(r_i r_j)$ for $V=1+\sum_i m_i/r_i$. These are pair terms even in a flat comparison connection. Two field points at equal $V$ need not have equal derivatives.

**A discriminating example.** At the midpoint of two equal flat-space Majumdar–Papapetrou poles at $\pm b e_1$, the electric field vanishes. The Hessian is $(2m/b^3)\operatorname{diag}(2,-1,-1)$. The electric Weyl tensor is $-V_{ij}/V^3+(3V_iV_j-\delta_{ij}|\nabla V|^2)/V^4$. Hence $W^2=192m^2/(b^6 V^6)$ there. The geometry still knows the axis. In the harmonic exterior there is also the identity

$$
V^2 E_4=8\,\partial_i\left(\frac{V_{ij}V_j}{V^4}-\frac{|\nabla V|^2 V_i}{V^5}\right).
$$

For positive simple poles and $V\to1$ with ordinary monopole falloff the limiting fluxes vanish. The spatial integral per coordinate time of $V^2 E_4$ vanishes while that of $V^2 W^2$ equals $8\int |\nabla V|^4/V^6\,d^3x$. A local anomaly and its integrated value are different tests.

**Where holonomy can enter.** For $w=(a+ib,1,0)^t$, the curvature of $d+[P,dP]$ is $-2i\,da\wedge db\,E_{13}$. It acts on the complementary frame, annihilating the selected line. Nonzero curvature here, a nonzero twist flux through a sphere and a singular spacetime are three separate claims. On the closed leaf the argument using $\operatorname{Im}(\bar V\Delta V)$ alone has a loophole when the total complex source vanishes. A stronger conditional result follows if $V=R e^{i\varphi}$ never vanishes, the phase is single-valued and bounded and $\operatorname{div}(R^2\nabla\varphi)=0$ off the poles. Multiply by $\varphi$ and integrate. At each simple pole with regular remainder the phase tends to a constant with $O(r)$ error, and zero individual twist flux kills the constant boundary term. Thus $\int R^2|\nabla\varphi|^2=0$. This forces one phase under those hypotheses. Zeros, periods, boundary currents and failure of the assumed twist equation remain genuine exceptions.

**A variational bridge.** For amplitudes $V$ use $\frac12\int|\nabla V|^2-\int JV$ on a compact reference with $\int J=0$, fixing the constant mode. For orientation records add $\sum_{i<j}k_{ij}[1-\cos(\theta_i-\theta_j)]$. Positive weights on a connected graph make every global minimum aligned up to one common phase. The Hessian there is the graph Laplacian, with only the common mode free. This constructs an aligned harmonic solution if those costs are supplied. The existing compromise of planes alone does not imply either cost. Frustrated offsets around a loop are the immediate test for a wider model.

## 58. The closed source and Law I

For $g=-V^{-2}dt^2+V^2\bar h$, $A=V^{-1}dt$, $\bar h$ of sectional curvature $K$, put $D=\bar\Delta V$, $s=|\bar\nabla V|^2$. Direct tensor calculation gives

$$
8\pi\rho=3K/V^2-2D/V^3,\quad8\pi p=-K/V^2,\quad4\pi\rho_q=-D/V^3 .
$$

These are the material terms after subtracting electromagnetism. A freely prescribed *coordinate* source $-D$ gives a linear equation. A prescribed *proper* density gives a nonlinear equation through $V^3$. Signed compensation and the total energy condition $KV\ge D$ are compatible. A pole is an excised end with flux in this exterior description.

On the projective events use $F_0=(1-2\chi/\pi)\cot\chi$ or $F_3=\cos(2\chi)/\sin\chi$. Both have unit pole strength and antipodal symmetry. In $V=v_0+\sum(m_i/\ell)F_j$, the exterior Laplacians are $4\sum m_i/(\pi\ell^3)$ and $-3K(V-v_0)$ respectively. The coefficients of the weak plateaus are $4/\pi$ and $3$. Even with the same local mass and same topology the compensation law affects the predicted rotation. The exact conformastatic circular speed obeys $v^2/c^2=P/(V-P)$, $P=-\tan\chi\,V'$. It follows from the log derivatives of $1/V$ and $V\sin\chi$. It differs beyond leading order from P1 with lapse squared $1-2\mu F_3$.

For the first kernel with $D=D_0>0$, a single charged barotropic fluid can supply the total material terms. Take charge $-q$, $b=qK/D_0$, chemical potential $\mu_f=bV-q>0$, and pressure $p=-Kb^2/[8\pi(\mu_f+q)^2]$. Then $p'=D_0/(4\pi qV^3)$, $\rho=\mu_f p'-p$, but $dp/d\rho=-(\mu_f+q)/(3\mu_f)<0$. Staticity is possible at the cost of a short-wavelength instability in this realization. The physical scaffolding needs more structure.

The two calibrated lanes give $\mathbb T=2s/V^4-6K/V^2$ and $2\nabla\cdot v=-2D/V^3+2s/V^4$. Their difference reproduces the Ricci scalar with $R=-\mathbb T+2\nabla\cdot v$. A common shift contributes the same drag square to both stationary adapted frames. The integrated difference reduces to boundary flux and can only be dropped under corresponding boundary conditions. The identity rewrites the quotient Einstein action. It does not supply the missing stationarity of the quotient or the descent of a general material stress. The positive charge bound excludes spin when $|Q|=M$ with Kerr–Newman parameters. A rotating *extremal* object with $M^2=Q^2+a^2$ and $|Q|<M$ is a counterexample to the broader wording in v0.12.

## 59. Radiation, phase and the naive field test

A wave with $F=du\wedge(a(u)dx+b(u)dy)$ and $g=-2du\,dv+dx^2+dy^2+Hdu^2$ solves the equations for $H=-(a^2+b^2)(x^2+y^2)+H_0$, $\Delta_\perp H_0=0$. The sole Ricci component is $R_{uu}=2(a^2+b^2)$. All three scalars $R,W^2,E_4$ vanish. This is an exact propagating example. A wave added linearly to arbitrary moving Kerr–Newman poles would need a new solution of the constraints.

The round lane one-forms are co-closed curl eigenmodes of opposite signs with $|\omega|=2/\ell$. These are classical Maxwell modes available for quantization. A photon requires an occupation prescription. In a monochromatic null beam with stress $\mathcal I k\otimes k$ and $\omega_u=Q_u(o)/2$, energy is $\mathcal I Q_u^2/4$ and number density is $\mathcal I Q_u/(2\hbar)$. Doubled intensity at fixed wavevector doubles the count without changing the momentum spinor. A broadband field needs a spectrum. Electromagnetic duality has a helicity generator in the source-free setting. An identification with every column phase, Berry holonomy or gauge transformation needs a specified representation. Phase invariance permits any function of the squared norm and cannot fix the Born rule by itself.

The leading Stefan–Boltzmann coefficient is the same per volume on the events and lifts. The curved-space energy has subleading terms. The round conformal trace can vanish with nonzero vacuum energy. On P1 the Euler term can enter at first order before the Weyl square. The free-field exercise tests consistency under an imported dynamics. A state, renormalization prescription and descent of its stress are still needed for feedback.

## 60. A simultaneous lepton test and the weak angle

Separate error bars on Koide's ratio and the angle hide a correlation because both vary mostly with the same uncertain tau mass. Impose the ideal square $y_n=[1+\sqrt2\cos(2/9+2\pi n/3)]^2$, sorted by increasing mass. Matching the electron alone predicts $m_\mu=105.659414$ MeV, compared to $105.6583755\pm0.0000023$. Varying the tau cannot repair this ratio. A single correction applied after taking the square, $m_n=B y_n/(1+\gamma y_n)$, makes $1/m_n$ affine in $1/y_n$. Fitting the electron and muon gives $\gamma=2.93523\times10^{-5}$ and predicts 1776.690 MeV for the tau, about 2.67 quoted tau errors low. This particular correction has tension. The exercise does not bound every possible correction.

The weak angle has a similar useful separation. In a two-coupling toy with leading $g'^2/g^2=1/3$, the required relative change is $3s^2/(1-s^2)$ as a multiplicative factor, about 0.902 for $s^2=0.23122$. A normalized lift transforms as a ratio. Under $\operatorname{diag}(e^{it},e^{it},e^{-2it})$ it has weight three, while the unnormalized doublet has weight one. Neither the compact particle group nor its kinetic normalizations follow from the noncompact ambient group. Momentum transfer, renormalization scale and the localization of records are distinct variables. The running data constrain a specific identification of them. They do not say where an ontological localization angle must equal 30 degrees.

A proposed quark or gluon interpretation should first furnish a positive Hermitian three-channel comparison preserved by transport. Then its trace-free anti-Hermitian curvature is a candidate colour connection. Neither three labels nor the indefinite comparison algebra guarantees that transport, confinement or the observed representations. A neutrino is categorically neutral only if the selected electric generator annihilates its whole accessible subspace.

## 61. The scale of the gravitational action

With a tuned static dust cylinder the closure mass is $\pi\ell c^2/(2G)$ on the covering sphere and $\pi\ell c^2/(4G)$ on the projective events, using the same local density. The curvature contribution alone on events has energy $3\pi\ell c^4/(8G)$. Consequently the proposed gravitational action unit $M_fc\ell$ on the dust events gives $\hbar_B/\hbar=(\pi/4)(\ell/l_P)^2$. Its ratio to the comparison de Sitter entropy in units of $k_B$ is $1/12$. No count of states has been performed.

Replacing a constant by a closure mass **after** selection is consistent. Varying $G(a)$ inside the action changes the equations. There is also a cross-check with the galaxy argument. At fixed $M_f$, interpreting every inferred $K_*^2\ell$ as a new physical radius and imposing $G\propto\ell$ would turn $V\propto K_*$ into $V\propto K_*^2$ at fixed shape. The fourth power would become a second power. The clean compatible reading uses a fixed underlying gravitational calibration and variable image lengths. Tiny self-gravity of a localized particle does not remove an external gravitational field.

## 62. Editorial and verification record

The split is worth keeping. In a comparison with R1407, 380 of 446 long noncomment body lines reappear literally in the R1413 pair. That simple check cannot attribute prose quality to a particular language model. The dark-port example works especially well because the reader can predict the answer before seeing the general formula. The cosmological motivation needs an explicit route to observations. The status labels help most at the transitions from identities to physical assumptions. The declarations should retain the author's 2024 interference motivation and the more specific early-2026 Bloch formulation. The author's concepts, assistant-generated conjectures, numerical implementation and independent verification are different contributions.

The supplied v0.12 contains the full r516–r518 reproduction material. The three local replays matched the embedded output byte for byte in this environment. The R1414 description was supplied in prose. The editable pair available for this revision is R1413, so the paper edits are independent proposed revisions. The new exact checks are in geometry.py and closed.py. The galaxy scripts and source tables are listed in the package. The original Appendix R is retained verbatim, including historical wording corrected in the body.

Reference checks include [Einstein–Maxwell reduction](https://arxiv.org/abs/1205.6112), [charged dust](https://arxiv.org/abs/gr-qc/0406053), [regularity hypotheses for IWP black holes](https://arxiv.org/abs/gr-qc/0512116), [electromagnetic waves](https://arxiv.org/abs/1809.04309), [PDG lepton table](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf) and [PDG electroweak review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf).


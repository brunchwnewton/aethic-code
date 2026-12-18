# Charge, flux and the choice of a rendering

*17 December 2026 · Research note for P1 · The models below test interpretations of Law I. They add no new law.*

**Can choosing which row supplies space also decide which lepton is neutral and which weak current is visible?** There is a precise way to let one choice do all three jobs in the algebra of the field guide. The test is whether the same choice follows from the dynamics. First we need to separate three operations that can look like a swap.

| Operation | What changes |
|---|---|
| Change the normalized representative $Z\to-Z$ | Same gravitational line. The aligned Maxwell field changes sign under the partner map. |
| Exchange the event and source rows | The radial variable of one rendering becomes the charge parameter of the other. The chamber changes. |
| Rotate $F$ into $\star F$ on a Lorentzian leaf | Electric and magnetic fluxes mix. Maxwell stress stays fixed. |

The working sources are the *Projective Gravity* v45.6 field guide §§X.5, XXII.8–9, XXIII.6–10, XXXVII.10, XLI.32, XLI.36, XLII.144 and XLII.153–154, the foundations summary on heterogeneous matter and brief entries 592, 675–678 and 690. The [metric](Doubled-Leaf-Metric.html) and [four-dimensional Maxwell calculation](Mass-Descent.html#moments) supply the P1 equations. Quantities below use $\ell=1$ unless shown.

The [metric weight](Doubled-Leaf-Metric.html#references) is $\lambda=\cosh^2(\xi/2)$ on the primary branch. Its mass coefficient is $2\lambda-1$.

## 1. Put the charge in the other row

In the advanced chart let $S=\sin^2\sigma+\sinh^2 y$, $T=\sin^2\alpha+\sinh^2\eta$, $k=d\tau+\sinh^2 y\,d\varphi$, $\tilde k=d\tilde\tau+\sinh^2\eta\,d\tilde\varphi$. Choose a positive electric orientation in each local chart. The two aligned potentials are

$$
\mathcal A_1=-\sin\alpha\,\frac{\sin2\sigma}{2S}\,k,\qquad
\mathcal A_2=-\sin\sigma\,\frac{\sin2\alpha}{2T}\,\tilde k.
$$

Each satisfies the exterior Maxwell equations when the opposite row is fixed. This follows from the arbitrary radial function calculation, with the two blocks exchanged for the second calculation. The inverse angular coefficient changes sign in the other block. The local divergence identity is algebraic and continues wherever the block is regular.

**Three experiments give different results.**

1. Freeze the source and move the event. The ordinary flux charge on a regular enclosing sphere is $Q_1=\ell\sin\alpha$.
2. Freeze the event and move the complementary row. The second potential has amplitude $\ell\sin\sigma$. In the original chamber the complementary background is hyperbolic. A compact enclosing sphere and a conventional charge measurement there require separate justification.
3. Exchange **all** labels including the selection. Then $q_2(Ez)=q_1(z)$, so the reading of the transported apparatus stays the same. The other amplitude $q_2(z)=\sin\sigma$ is obtained by changing which row one reads at a fixed pair. For a compact ordinary-type realization of that reading with the same normalization the corresponding flux would be $\ell\sin\sigma$.

The second coefficient varies across a family of frozen problems. It is constant in each of those problems. Simply replacing $\sin\alpha$ by $\sin\sigma$ in the **first** potential changes its field. For example the spherical potential becomes $-\cos\sigma\,dt$ instead of $-\sin\alpha\cot\sigma\,dt$. Its normalized flux is $\sin^3\sigma$ instead of a constant. Section 4 constructs exactly this profile from a source-free extension.

At 45° the complementary electric amplitude is $1/\sqrt2$ while the complementary signed mass coefficient $(2\lambda-1)\sin\sigma\cos2\sigma$ vanishes. At 90° the electric amplitude reaches one. The ordinary spherical electrostatic potential vanishes there in the displayed gauge, but its field persists.

## 2. Why a magnetic monopole is different

On a single exterior the metric and source-free Maxwell equations allow a constant duality rotation $F_\beta=F\cos\beta+\star F\sin\beta$. Starting with purely electric flux $Q$, the charges in a consistent orientation are $(Q\cos\beta,Q\sin\beta)$. The stress sees their sum of squares. The spatial antipode on $S^3$ preserves orientation, so the sign rule $A^*F=-F$ holds for $\star F$ as well. Neither the row swap nor the antipodal sign selects an electric duality frame.

**A test using the whole family.** Suppose the measured fields are pullbacks of one closed two-form $\mathbb F$. Suppose the linking spheres at different $\alpha$ sweep out a regular three-chain $C$ in its domain, with a consistent sign convention along that chain. On the cover,

$$
4\pi[P_{\mathrm{mag}}(\alpha_2)-P_{\mathrm{mag}}(\alpha_1)]
=\int_{\partial C}\mathbb F=\int_C d\mathbb F=0.
$$

Thus a magnetic period cannot track a continuously changing $\sin\alpha$. If the same family reaches a zero-flux member or a zero-flux limit, the magnetic period vanishes throughout it. Even without access to zero, a **fixed** duality rotation of a varying purely electric family must have $\sin\beta=0$ to admit that closed lift. An independent constant magnetic period would need its own boundary condition.

Electric flux uses $\star_4 i_\alpha^*\mathbb F$, with $i_\alpha$ a leaf inclusion. This two-form generally depends on the selected metric. The ambient $\star_8\mathbb F$ is a six-form. The preceding integral cannot constrain the electric reading in the same way.

The sphere hypothesis matters. Full P1 has a possible curvature singularity at $U=0$, including directions needed to close polar spheres. A family of intrinsically regular spheres need not furnish a regular chain in the eight-dimensional metric. One can test the argument on an abstract smooth family of completed leaves. It is conditional for the proposed ambient geometry. A stronger sufficient assumption from §XLI.36 is a globally defined potential on each enclosing sphere, in a consistent local electric orientation. Then $\int F=0$ by exactness. A Hopf connection by itself can carry magnetic flux, as §X.5 stresses.

## 3. Does the obvious eight-dimensional field work?

Take $\mathbb A=\mathcal A_1+\mathcal A_2$ in the displayed gauges and differentiate before conditioning. The extra field is

$$
\mathbb F_{\mathrm{mix}}=-a\,d\alpha\wedge k-b\,d\sigma\wedge\tilde k,\qquad
a=\frac{\cos\alpha\sin2\sigma}{2S},\quad b=\frac{\cos\sigma\sin2\alpha}{2T}.
$$

The eight-dimensional divergence $\mathbb J^B=\nabla_A\mathbb F^{AB}$ has the following components for **any** common radial coefficient $D$ of P1. Put $N=D+\sinh^2y$, $V=D+\sinh^2\eta$, $W=TbV-SaN$, $X=\cos\sigma\cos2\alpha$, $Y=\cos\alpha\cos2\sigma$. In the metric's coordinate order,

$$
ST\,\mathbb J=
(\sin^2\sigma X,\partial_\alpha W,0,X,\;
\sin^2\alpha Y,-\partial_\sigma W,0,Y).
$$

For example $ST\mathbb F^{\alpha\varphi}=Tb$ and $ST\mathbb F^{\sigma\tilde\varphi}=Sa$. Differentiating these two terms already detects the obstruction. At 45° only the second angular current necessarily vanishes. The radial curl ensures conservation. A conserved current can be nonzero.

This extends the earlier double-potential test to P1. Neither changing the mass profile nor choosing another nonconstant amplitude of the same separated form fixes it. For amplitudes $f(\alpha),g(\sigma)$ the two angular numerators become $g'(\sigma)\cos2\alpha$ and $f'(\alpha)\cos2\sigma$. Vacuum on an open product region forces both amplitudes locally constant in this ansatz. Mixed potentials, other field equations and a physical current remain distinct possibilities.

## 4. Restore transverse flux on a complex line

**What the line supplies.** Law I(a) leaves two normalized representatives. Two points alone carry no continuous divergence. Retain the nonzero vectors of the line before normalization, writing $e^{u+i\psi}Z$ with log scale $u$ and periodic phase $\psi$. Use the pairing

$$
(n,u,\psi)\sim(-n,u,\psi+\pi).
$$

Here $n\in S^3$ and time is unchanged. The two sides describe the same vector using opposite representatives. The following six-real-dimensional test uses the round spacetime plus these two directions. Its product metric is an assumption, independent of the split-signature eight-dimensional metric.

$$
ds^2=-dt^2+d\Omega_3^2+du^2+d\psi^2,\qquad
\mathcal A=-\Phi\,dt,\quad
\Phi=q\,e^{2u}\cos\psi\cos\sigma.
$$

Both cosines change sign in the pairing, so the potential is well defined upstairs. Since $\Delta_{S^3}\cos\sigma=-3\cos\sigma$,

$$
(\Delta_{S^3}+\partial_u^2+\partial_\psi^2)\Phi
=(-3+4-1)\Phi=0.
$$

This is a smooth source-free Maxwell solution at every finite $u$. On the representative leaf $u=\psi=0$ the electric field and its flux are

$$
E_\sigma=q\sin\sigma,\qquad
\frac{1}{4\pi}\int_{S^2_\sigma}\star_4F=q\sin^3\sigma,\qquad
4\pi\rho_{\mathrm{eff}}=3q\cos\sigma .
$$

The visible divergence equals the negative of the transverse divergence pointwise. Integrating over a northern ball gives exactly the flux through its boundary. Opposite hemispheres read opposite total effective charges. Under the antipodal map the leaf field changes sign, so a local choice of electric orientation or a sign bundle is needed on the projective base. Gravity sees the same stress. This realizes the balance proposed in §XLI.32 with two transverse directions. For a curved fiber of varying volume the divergence includes the volume factor.

**Why retain the scale?** Phase alone would give $-3-1$ in this static round product. On compact $S^3\times S^1$ every globally smooth harmonic scalar is constant by integration by parts. The scale direction supplies the missing term. The price is exponential growth toward large $u$. A physical model needs boundary conditions, a different metric, or a dynamical mechanism. Averaging uniformly over phase would also erase this signed field. The observation here is a restriction.

### Concentrate the apparent charge near the poles

The simple mode is distributed. There is a controlled sequence approaching the Coulomb profile. Set $z=\cos\sigma$ and

$$
p_N(z)=\sum_{k=0}^N \frac{\binom{2k}{k}}{4^k}z^{2k+1}
\ \longrightarrow\ \frac{z}{\sqrt{1-z^2}}=\cot\sigma.
$$

Expand $p_N=\sum_l c_l U_l(z)$ in Chebyshev polynomials of the second kind. Only odd $l$ occur. Their round Laplacian eigenvalues are $-l(l+2)$. Lift the polynomial to

$$
\Phi_N=q\cos\psi\sum_l c_l e^{(l+1)u}U_l(\cos\sigma).
$$

Each term satisfies the ambient vacuum equation because $(l+1)^2-1=l(l+2)$. At $u=\psi=0$ the enclosed charge in units of $q$ is $(1-z^2)^{3/2}p_N'(z)$. It converges to one on compact intervals away from the poles. The effective density is proportional to $z^{2N+1}$.

| Truncation $N$ | 15° | 30° | 45° | 90° |
|---|---:|---:|---:|---:|
| 0 | 0.017338 | 0.125000 | 0.353553 | 1 |
| 4 | 0.133036 | 0.610149 | 0.935501 | 1 |
| 16 | 0.504779 | 0.980740 | 0.999974 | 1 |
| 64 | 0.971342 | 1.000000 | 1.000000 | 1 |

Rounded values. Each finite field is smooth on the normalized sphere. The point limit is singular at the poles. The increasingly rapid transverse growth precludes inferring a regular ambient limit from this leaf convergence. Setting $q=\sin\alpha$ matches the P1 amplitude for each fixed source. These equations do not predict that normalization.

## 5. Can the choice of space select a weak current?

The brief asks whether taking one radial degree of freedom as space uses up an alternative that might have appeared as charge. The field guide already supplies a demanding test. The neutral state must be in an exact kernel. The charged weak current must take the same handedness for both members of a doublet in a common frame.

### Attach the guide's two readings to the P1 chambers

On regular patches let $\epsilon=\operatorname{sgn}U$, $U=\sinh^2\eta-\sinh^2y$. Exchanging the rows reverses $\epsilon$. On the selected ordinary branch $U=(a/\ell)^2\sin^2\theta$. Thus this sign labels the rendering for the whole doublet. It cannot by itself label one particle as charged. At zero spin or on the axis, use a chosen branch label by continuation if available. The sign function at zero supplies no selector.

**Proposed bridge.** Take the guide's lepton grading $\Gamma=\operatorname{diag}(1,-1)$ in the order $(\nu,e)$. Use the chamber to choose which channel is retained,

$$
P_0^{(\epsilon)}=\frac{I+\epsilon\Gamma}{2},\qquad
P_c^{(\epsilon)}=I-P_0^{(\epsilon)},\qquad Q_\epsilon=-P_c^{(\epsilon)}.
$$

The entries are charges in units of the positive elementary charge. They are generators on matter states. The geometrized flux parameter of a classical exterior is a different quantity.

| Fixed state labels | Ordinary $Q_+$ | Ortho $Q_-$ |
|---|---:|---:|
| Neutrino channel | 0 | −1 |
| Charged-lepton channel | −1 | 0 |

The charge operators satisfy $Q_++Q_-=-I$, $Q_+Q_-=0$. A simultaneous exchange of rows and sheet labels conjugates one into the other. Changing the observer while holding the state labels fixed and relabeling the entire system are different experiments. A bare row permutation has no specified action on fermions until we supply it.

The guide's wider reading is $Q_\epsilon=X+\epsilon T_3$ on a doublet with $X=(B-L)/2$. Quarks with $X=1/6$ exchange $2/3$ and $-1/3$. The lepton kernel depends on $X=-1/2$. Supplying a radial coordinate alone does not fix this central charge.

### Use the same projectors to align the spin frames

Take the parity-conjugate sheet actions of §§XXIII.6–8. In standard particle spinor conventions let $B^2=1$ and $B\gamma^5B^{-1}=-\gamma^5$, for instance $B=\gamma^0$ in mostly-minus conventions. Use the guide's invariant gate and an alignment made from the very same charge projectors,

$$
\Pi=\frac{I+\Gamma\otimes\gamma^5}{2},\qquad
R_\epsilon=P_c^{(\epsilon)}\otimes I+P_0^{(\epsilon)}\otimes B.
$$

The neutral channel acquires the parity intertwiner. The charged channel supplies the reference frame. Conjugation gives

$$
\boxed{R_\epsilon\Pi R_\epsilon^{-1}
= I\otimes\frac{1-\epsilon\gamma^5}{2}.}
$$

The ladder $|\nu\rangle\langle e|\otimes B$ commutes with $\Pi$ and aligns to $|\nu\rangle\langle e|\otimes I$. The ordinary reading therefore gives a left-chiral charged current and the complementary reading a right-chiral one in their respective conventions. The statement concerns the interaction vertex. A massive $W$ still has its spin polarizations.

This calculation specializes the guide's existing gate to a P1 chamber label. It needs the parity-conjugate spin actions and a chiral parent coupling. Replacing $\Pi$ by $I-\Pi$ reverses the result. Replacing it by $I$ gives a vectorlike current. Both also respect the simultaneous exchange. An operational prediction of parity violation needs dynamics selecting a gate and specifying which current a detector couples to. A change of frame alone cannot remove a physical interaction.

### What the Higgs sector would have to do

In the guide's supplied $SU(2)_L\times SU(2)_R\times U(1)_X$ parent (§XLII.153), condensates $v_i$ define the map $C(a)_i=\sum_A a_Ag_AT_Av_i$. For real gauge coefficients the mass matrix is $2\operatorname{Re}(C^\dagger C)$ in that normalization. Its null directions annihilate every condensate. The surviving photon is the gauge direction in that kernel. The right lepton charge operator is $nn^\dagger-I$ for a selected unit spinor $n$.

The proposed matching condition is therefore

$$
nn^\dagger=P_0^{(\epsilon)}.
$$

This is testable. A common phase of $n$ is immaterial. A physically distinct misalignment can lift the photon in the guide's parent. The gravitational line $[Z]$ lives in a four-component complex space, while $[n]$ belongs to a two-component internal one. There is no given map between them. Any map must respect $Z\to-Z$, commute with row exchange up to the corresponding internal transformation and preserve the same charge under transport. A universal vacuum should not depend on the position of a probe around a particular spinning body.

The two ordinary and ortho readings need not supply two massless photons in one vacuum. In §XLII.154 the ortho photon projects onto both $Z$ and $Z'$ in the ordinary massive sector. In that benchmark the squared weights are about 0.3024 and 0.6976. They depend on the supplied couplings. An independent long-range ortho field would need a separate source and force analysis.

## 6. Categorical neutrality and inherited mass

Entry 676 and §XLII.144 require exact absence of the charge response and allow a continuous mass residue. In a two-state neutral sector take

$$
Q_{\mathrm{em}}=0,\qquad M_{\mathrm{neutral}}=
\begin{pmatrix}0&\delta\\\delta&M_*\end{pmatrix}.
$$

For real $\delta$ and $M_*>0$, the lighter physical mass is $(\sqrt{M_*^2+4\delta^2}-M_*)/2\simeq\delta^2/M_*$ for small mixing. Electric charge is exactly zero at every mixing strength. The heavy partner must be neutral under the surviving photon. In a larger left-handed Weyl basis the mass test is $Q^T M+M Q=0$. A full model also needs gauge-compatible interactions and anomaly cancellation. An unbroken ortho charge would constrain a Majorana mass for the same state.

**What the loop idea needs.** Fixing $\alpha$ erases the mixed field sampled by an ordinary–ortho rectangle. It does so for electrons too. For the neutrino the stronger condition is trivial action of the ordinary electromagnetic generator on the entire accessible neutral sector. Then its minimal electric Wilson phase is one for every ordinary loop. This leaves weak interactions and possible higher electromagnetic moments as separate questions. If the sector varies across events, its connection must preserve the neutral subspace or the complete effective theory must explain the protection.

**A direct obstruction from the one-body dictionary.** For a fixed finite coupling the charged branch gives

$$
m=(2\lambda-1)\sin\alpha\cos\alpha
=(2\lambda-1) |q|\sqrt{1-q^2}.
$$

Setting the classical monopole parameter $q$ to zero at fixed finite $\lambda$ also sets $m=0$. A massive neutral particle cannot be explained by setting $\alpha=0$ in that dictionary alone. A limiting family, additional neutral stress or a separate microscopic mass mechanism is necessary. Projecting a detector onto a neutral channel also does not erase the stress of hidden fields.

### What the two readings can share

[Bi-electromagnetism](Bi-Electromagnetism.html) constructs a two-mode connection from the ordered configurations. It counts the long-range modes in the guide's neutral example and tests whether more general mixed terms can cancel the current in §3.

### What would move the proposal forward?

1. Derive a covariant map from the selected geometric data to the Higgs projector. Test the same map on a whole doublet, around a closed path and on exchanged data.
2. Compute the **gauge-invariant** response of the two charged currents. Check whether a physical constraint removes the opposite gate while leaving an electromagnetic coupling for both chiralities of the electron.
3. Find boundary conditions for a transverse flux solution of controlled energy, and compare its induced stress with the P1 exterior. Match its measured charge to the surviving generator. A closed lift with the required magnetic periods is an independent test.

[Run the symbolic checks](checks/exchange_em.py) · [Motion and selection](Leaf-Dynamics.html) · [Canonical Law I](Foundations-P1.html#law)

For external context see [Maxwell duality](https://arxiv.org/abs/1810.08085), [the electroweak interaction](https://pdg.lbl.gov/2014/download/rpp2014-Chin.Phys.C.38.090001.pdf), [mirror parity and its vacuum choices](https://arxiv.org/abs/hep-ph/0006027) and [neutral gauge mixing](https://arxiv.org/abs/1409.2082). These references give comparisons. The P1 chamber assignment and the transverse model above are proposed tests.

# An action for the paired electromagnetic field

*Projective Gravity · 17 December 2026 · A classical construction on a fixed P1 background*

**Yes, there is a local variational model for the proposed field.** The earlier [row action](Bi-Electromagnetism.html#dynamics) admits the two profiles but leaves their amplitudes independent. The model below adds two scalar fields that select the neutral directions, and one term coupling the two rows. In the stationary aligned sector its equations determine the angular shape, the complementary charge channels and a common slope for the two charge laws.

There is also an [equivalent description of the exchange-related diagonal sector](#ordered) using **one Abelian potential on ordered pairs** and one complex scalar. Its new kinetic term samples both orders of the same pair. This is why the old vacuum Maxwell obstruction and the new construction can both hold.

The construction tests whether the equations can fit together. The mixed term is a proposal chosen to express reciprocity. It is not implied by Law I. The result leaves the full radiation problem, stability and the physical identification of the neutral state open.

The [weak sector continuation](Paired-Electroweak.html#current) evaluates a gauge-invariant neutral current on this solution, then separates the trace and traceless kinetic coefficients.

See [the geometric origin of the numerator](Connection-and-Angle.html#product), the [curvature derivation](Connection-and-Angle.html#field) and the [clock-offset test](Connection-and-Angle.html#unique). For an introduction to the variation, use the [flux meter](From-Psi-to-Maxwell.html).

[The signed metric reflection](Spindles-782.html#does-the-minus-sign-correspond-to-an-actual-reflection) tests the paired potential and the mixed comparison under a change of source chart.

[The frame rotation](Cubic-785-787.html#field) has an exact alignment with one of these potentials and a different Maxwell divergence.

For the embedding of a matter functional in a single-base variational problem see [the common lift and effective stress](Matter-and-Gravity.html#variation). The paired gauge stress still needs its own variation.

## 1. The result and the inputs

Write $x=\sigma$, $p=\alpha$, $v=\eta$, $r=\sin x$ and $b=\sin p$. Use the [advanced P1 chart](Doubled-Leaf-Metric.html#line) and units $\ell=1$. In this note $b$ is a radial scale. Write the two metric blocks as $g_1,g_2$.

$$
\begin{gathered}
s=r^2,\quad h=\sinh^2 y,\quad j=\sinh^2 v,\qquad
S=s+h,\quad T=b^2+j,\quad U=j-h,\\
k=d\tau+h\,d\varphi,\qquad
\tilde k=d\tilde\tau+j\,d\tilde\varphi .
\end{gathered}
$$

Work on $S,T>0$, $U\ne0$. In the ordered basis $(\nu,e)$ write $P_\nu=\operatorname{diag}(1,0)$ and $P_e=\operatorname{diag}(0,1)$. The desired Hermitian connection, in the convention $D=d-i e\mathcal A$, is

$$
\boxed{\mathcal A_\star=
rb\begin{pmatrix}
\dfrac{\cos p}{T}\tilde k &0\\
0&\dfrac{\cos x}{S}k
\end{pmatrix}.}
$$

With $A_1=-rb\cos x\,k/S$ and $A_2=-rb\cos p\,\tilde k/T$, this is precisely $-P_e A_1-P_\nu A_2$ from [the two readings](Bi-Electromagnetism.html#transport). There are two levels to the result.

- **Existence.** The field displayed above, together with constant orthogonal scalar vectors of the chosen length, solves the full matter Euler equations of §2. All components can vary in deriving those equations.
- **Selection within a class.** In a gauge with the scalar pair at its orthogonal minimum, assume cyclic symmetry and the two P1 principal one-forms $k,\tilde k$. Allow both Hermitian numerator matrices to depend on all four noncyclic coordinates. Sections 4–5 derive the profiles up to a common slope and offsets. Vanishing amplitude at zero opposite scale and a single charge calibration give the displayed solution.

| Supplied to the model | What the equations then determine |
|---|---|
| Two rows, the gauge group $U(2)$, one scalar vector differentiated along each row | A parallel neutral vector for each row on this branch |
| Orthogonality of the vacuum pair, supplied by its potential | Complementary charged directions, up to a shared gauge choice |
| Stationarity and principal alignment | The $\sin x\cos x$ and $\sin p\cos p$ numerator shapes |
| A weighted mixed term, motivated by radial dilations | A common generating function with reciprocal charge derivatives |
| Vanishing offsets and one normalization | $\Psi=rb$ up to an additive constant, with a common electric orientation |

## 2. The action

Let $\mathcal A$ be one Hermitian matrix-valued one-form on the paired chart. Use its full curvature and two complex scalar doublets $\Phi_1,\Phi_2$,

$$
\mathcal F=d\mathcal A-i e\mathcal A\wedge\mathcal A,\qquad
D\Phi_i=d\Phi_i-i e\mathcal A\Phi_i.
$$

Write $\mathcal F_{ii}$ for the components with both legs in row $i$, and $D_i$ for the derivative along that row. Let $\rho=\sqrt{|\det\mathbb G|}=ST$. Choose $\epsilon_1=\operatorname{sgn}U$, $\epsilon_2=-\epsilon_1$, so the scalar contractions use a mostly-plus convention on each Lorentzian block. This convention does not give the full split-signature space a single time.

Define one real scalar made from the mixed components,

$$
\boxed{\mathcal C=
 bS\,\operatorname{tr}\mathcal F_{p\tau}
 -rT\,\operatorname{tr}\mathcal F_{x\tilde\tau}.}
$$

With indices on each row raised using its metric block, the proposed action is

$$
\begin{aligned}
I=\int d^8z\,\rho\,\bigg[&
-\frac14\sum_{i=1}^2\operatorname{tr}
\big(\mathcal F_{ii\,\mu\nu}\mathcal F_{ii}^{\mu\nu}\big)
+\frac{\zeta}{2}\mathcal C^2\\
&-\sum_{i=1}^2\epsilon_i(D_{i\mu}\Phi_i)^\dagger D_i^\mu\Phi_i
-\mathcal V\bigg],
\end{aligned}
$$

$$
\mathcal V=
\lambda_H\sum_{i=1}^2(\Phi_i^\dagger\Phi_i-f_0^2)^2
+\beta|\Phi_1^\dagger\Phi_2|^2 .
$$

Take $f_0,\lambda_H,\beta,e>0$ and constant $\zeta\ne0$. The sign of $\zeta$ drops out of the stationary profile test. Stability would require a separate analysis. Each field transforms with the same local $U(2)$ frame. The trace removes commutators from $\mathcal C$. Exchanging the rows and the scalar labels reverses $\mathcal C$, leaving the action unchanged. The row split and the specified radial and clock vector fields are part of the background data. The metric alone would not prescribe these contractions.

The potential is minimized by an orthogonal pair of vectors of length $f_0$. A local gauge can bring them to $\Phi_1=f_0 e_\nu$ and $\Phi_2=f_0 e_e$. That choice names the axes. A physical identification with leptons would require their matter couplings.

### Why these particular derivatives?

For the unit round spatial metric $d\chi^2+\sin^2\chi\,d\Omega^2$, a radial vector $w(\chi)\partial_\chi$ rescales radial and angular distances equally exactly when $w'=w\cot\chi$. Thus the radial conformal generator is proportional to

$$
R_\chi=\sin\chi\,\partial_\chi
=\partial_{\log\tan(\chi/2)} .
$$

The last expression is a dilation of stereographic radius. We carry this background choice into the interacting chart. The mixed term compares the response of the ordinary clock along the opposite radial dilation with the exchanged response. The factors $S,T$ strip the denominators from the aligned potentials. Choosing this weighting is a model input. Section 6 changes it to test the dependence of the answer on that choice.

### Why two scalar vectors?

Fixing a ray allows an arbitrary phase on it. Fixing a vector also fixes its phase. A single nonzero doublet in the fundamental representation has a $U(1)$ stabilizer on its orthogonal line. Two independent vectors held fixed by the **same** connection directions would leave no continuous stabilizer. Here each doublet is differentiated along its own row. This distinction is essential to the construction.

The vectors are bosonic selectors. If the lepton frame has central weight $-1$, the same variables can be written as conjugates of selector doublets of weight $+1$. For $J=i\sigma_2$, $\Phi_i=J\overline{H_i}$ transforms as the lepton frame if $H_i$ transforms by $U_0/\det U_0$ for $U_0\in U(2)$. The distinction between a vector and its ray, and between the two central characters, is the one emphasized in field guide §XXII.14.

### A single Abelian potential on ordered pairs {#ordered}

The original construction used one connection read in two orders. We can retain that feature in the action. Work on a regular patch together with its image under the exchange $E$. For a real one-form $A$ and a complex scalar $\phi$ on this ordered space, set

$$
\mathcal A=\operatorname{diag}(E^* A,A),\qquad
\Phi_1=(E^*\phi)e_\nu,\qquad
\Phi_2=\phi\, e_e .
$$

Write $F=dA$ and $F^+=F+E^* F$. The trace of the matrix curvature is $F^+$. Define

$$
C_E=bS F^+_{p\tau}-rT F^+_{x\tilde\tau}.
$$

Denote the second-row part of $A$ by $A_{(2)}$. Half of the matrix action on this sector is

$$
\begin{aligned}
I_{\mathrm{ord}}[A,\phi]=\int d^8z\,\rho\,\bigg[&
-\frac14(F_{11}^2+F_{22}^2)
+\frac{\zeta}{4}C_E^2\\
&-\epsilon_2 |(d_2-i e A_{(2)})\phi|_{g_2}^2
-\lambda_H(|\phi|^2-f_0^2)^2\bigg].
\end{aligned}
$$

The squared norms are metric contractions. In the integral, the two diagonal kinetic contributions agree after changing variables by $E$. The two scalar terms match for the same reason, and the orthogonality penalty vanishes. The trace comparison occurs only once before dividing by two. This gives the coefficient $\zeta/4$. The Abelian gauge change $A\mapsto A+d\chi$, $\phi\mapsto e^{i e\chi}\phi$ induces the two phases on the diagonal, evaluated in the corresponding orders.

**Why varying this smaller action is sufficient.** First restrict to arbitrary diagonal potentials with the two scalars along their indicated axes. The gauge currents are diagonal there. The scalar equations have no component transverse to the indicated axes because the vectors are orthogonal and the connection is diagonal. Hence all discarded variations already give zero. Within this diagonal space the exchange of rows, axes and scalar labels defines an involution $\mathscr E$ preserving the action. The fields displayed above are its fixed configurations. At any such configuration the first variation in an arbitrary diagonal direction $\delta$ equals the first variation in $(\delta+\mathscr E\delta)/2$ by invariance. This average is an allowed variation of the reduced variables. Stationarity of $I_{\mathrm{ord}}$ therefore implies the full equations. The converse follows by restriction.

In particular the desired background is just

$$
A=-A_1=\frac{rb\cos x}{S}k,\qquad \phi=f_0.
$$

Its other reading is $E^* A=-A_2$. One Abelian gauge variable suffices on the ordered cover. The cost is explicit dependence on the exchanged point in $C_E$, a nonstandard kinetic term and a charged scalar. The action is local when both orders are kept as components at a pair. On the ordered cover $z$ and $Ez$ are generally distinct. This reduction does not turn every fluctuating $U(2)$ solution into an Abelian one, or count the propagating photons.

## 3. Why the loop phase vanishes

On the stated solution the ordinary potential annihilates $e_\nu$. Its complementary counterpart annihilates $e_e$. Equivalently,

$$
D_1\Phi_1=0,\qquad D_2\Phi_2=0 .
$$

Parallel transport along a closed path in one row therefore returns its selected vector **exactly**, phase included. In the displayed gauge, for loops on fixed representatives,

$$
\begin{aligned}
\mathcal U_1(C_1)&=\operatorname{diag}\left(1,\exp[-i e\oint_{C_1} A_1]\right),\\
\mathcal U_2(C_2)&=\operatorname{diag}\left(\exp[-i e\oint_{C_2} A_2],1\right).
\end{aligned}
$$

A gauge transformation conjugates the transport and carries the parallel vector with it. The fixed-vector property is gauge independent. Changing the magnitude of a charged field cannot turn the eigenvalue one into a small nonzero phase on this branch.

An ordinary spatial loop therefore gives a particularly sharp test. Even where the ordinary electric field is large, the first state acquires exactly zero electromagnetic phase. Freezing the opposite coordinates alone would also allow a connection proportional to $I_2$ on this loop, in which case both states would acquire the same phase. Here the scalar equations and the matrix form of the field exclude that possibility on the aligned branch.

The physical statement is conditional. A test state identified with the first parallel vector has zero ordinary minimal electromagnetic charge. The field equations do not identify this state with a measured neutrino, fix its weak representation, or guarantee that arbitrary matter interactions preserve this neutral channel. A loop that also moves through the opposite row need not have this property. On the projective quotient one still needs a compatible sign rule and a prescription for suppressing vertical couplings.

## 4. Vary first, then select the stationary sector

The variation is taken with compact support on a regular patch, holding the geometry fixed. In particular the two matrix numerators below are **not** inserted into the action before variation. The null one-forms would otherwise hide some equations.

For $\mu$ in row $i$, the gauge equation in density form is

$$
\begin{aligned}
0={}&\mathcal D_\nu(\rho\mathcal F_{ii}^{\nu\mu})
-i e\epsilon_i\rho\left[(D_i^\mu\Phi_i)\Phi_i^\dagger
-\Phi_i(D_i^\mu\Phi_i)^\dagger\right]+j^\mu I_2,
\end{aligned}
$$

where $\nu$ runs over the same row and $\mathcal D$ is the adjoint gauge derivative acting on an antisymmetric density. The mixed term contributes

$$
\begin{aligned}
j^\tau&=-\zeta\partial_p(\rho bS\mathcal C),&
j^p&=\zeta\partial_\tau(\rho bS\mathcal C),\\
j^{\tilde\tau}&=\zeta\partial_x(\rho rT\mathcal C),&
j^x&=-\zeta\partial_{\tilde\tau}(\rho rT\mathcal C).
\end{aligned}
$$

All other components are zero. This contribution has identically zero ordinary divergence. It is an internal term in the Euler equation. No external eight-dimensional current is prescribed. The scalar equations are

$$
\epsilon_i\,\rho^{-1}D_{i\mu}(\rho D_i^\mu\Phi_i)
-\frac{\partial\mathcal V}{\partial\Phi_i^\dagger}=0 .
$$

### Allow arbitrary matrix numerators

Work in the constant orthogonal vacuum gauge and assume invariance under $\tau,\varphi,\tilde\tau,\tilde\varphi$ translations. Set

$$
\mathcal A=\frac{H(x,y,p,v)}{S}k+
\frac{L(x,y,p,v)}{T}\tilde k
$$

with unrestricted Hermitian matrices $H,L$ in this ansatz. There is no assumption of diagonal matrices, of a sine law for the charge or of the absence of polar dependence. The following first-row calculation repeats on exchange.

The identities $k^\sharp=\partial_x$ and $k^2=0$ in the inverse metric reduce the first scalar equation to $H_x e_\nu=0$. The scalar gauge current points only in the $x$ direction. The connection commutator in the pure row equation also points only in that direction. This follows from contracting the raised field with $k$, as checked in the script. The mixed contribution in the stationary sector can act only in the two clock equations.

Put $s_x=\sin2x$, $s_{xx}=2\cos2x$, $h_y=\sinh2y$ and $u=H_y/S$. The polar and azimuthal equations, entry by entry, give

$$
\partial_x u=0,\qquad
-SH_{xx}+2s_x H_x-4(1+h-s)H+h_y H_y=0.
$$

Here $U\ne0$ has been used. In the column along $e_\nu$, $H_x e_\nu=0$ and $\partial_x(H_y/S)=0$ force $H_y e_\nu=0$ by varying $x$. The remaining azimuthal equation forces $H e_\nu=0$. Hermiticity then gives

$$
H=a\,P_e,\qquad L=d\,P_\nu
$$

for real functions $a,d$. This is the step where the desired charge slots follow from the field equations in the chosen vacuum. The scalar current and the row commutators now vanish, and the scalar equations are satisfied.

### Separate the central and charged equations

In the first clock equation the pure divergence is proportional to $P_e$, while the mixed contribution is proportional to $I_2$. The two are linearly independent. Both coefficients must vanish. The second clock equation works with $P_\nu$ instead. We have the full intrinsic vacuum Maxwell equations in each row, together with

$$
\partial_p(\rho\,b S\,\mathcal C)=0,\qquad
\partial_x(\rho\,r T\,\mathcal C)=0.
$$

The matrix distinction matters. A single scalar equation could allow its two contributions to cancel.

### Recover the familiar radial shape

Write $u=a_y/S$ in the active component. The radial equation and the clock equation minus $s$ times the azimuthal equation reduce to

$$
\partial_y(Uu)=0,\qquad
s_x a_x-s_{xx}a+h_y a_y=0 .
$$

Differentiate the latter in $y$ and use $u_x=0$. This gives $h_y u_y+4(1+2h)u=0$. Combining the two equations yields

$$
4[j(1+2h)-h^2]u=0 .
$$

The bracket cannot vanish on an open polar interval. Continuity therefore gives $u=0$. We are left with $s_x a_x=s_{xx}a$. Away from the turning points $a/s_x$ is constant in $x$, and smoothness matches the two sides across a simple zero. Substitution also satisfies the remaining azimuthal equation. In both rows,

$$
\boxed{a=r\cos x\, f(p,v),\qquad d=b\cos p\,g(x,y).}
$$

The P1 radial coefficient $D$ has dropped out. The result works for either of the two P1 profiles on its regular patches. At this stage the opposite-row amplitudes $f$ and $g$ are still independent.

## 5. How the product follows from variation

On the branch derived in §4, the mixed scalar is

$$
\mathcal C=b\,\partial_p a-r\,\partial_x d
=rb(\cos x\,f_p-\cos p\,g_x).
$$

We must establish that it vanishes. Simply setting a square in a Lorentzian action to zero would not justify that conclusion.

### The integration function vanishes

Since $\rho=ST$, the two mixed Euler equations integrate to

$$
rbST\,\mathcal C=K(y,v).
$$

Work first where $rb\ne0$. The explicit expression for $\mathcal C$ is a sum of a term independent of $y$ and a term independent of $v$. Thus $\partial_y\partial_v\mathcal C=0$. Apply this to $K/(rbST)$ and clear denominators to get

$$
ST K_{yv}-S j_v K_y-T h_y K_v+h_y j_v K=0 .
$$

Vary $r^2$ and $b^2$ independently. For fixed $y,v$, this is a polynomial identity in $S,T$. The constant coefficient requires $h_y j_v K=0$. On a regular open patch the product of the two derivatives is nonzero on a dense set. Continuity gives $K=0$ throughout. This argument uses variation over the full paired patch even when the final reading is at the equator or at a polar symmetry point.

### Reciprocity and its normalization

On a monotone radial patch, $\mathcal C=0$ gives

$$
\frac{f_p}{\cos p}=\frac{g_x}{\cos x}=c .
$$

The first expression depends on $p,v$ and the second on $x,y$. Equality on a product neighborhood makes $c$ constant. The general local amplitudes are

$$
q_1=f=c b+f_*(v),\qquad q_2=g=c r+g_*(y).
$$

The functions $f_*(v),g_*(y)$ here denote integration offsets. Requiring a neutral limit at zero opposite scale for each opposite polar coordinate removes both offsets. This boundary condition refers to a continued family and need not be imposed at a singular point of the eight-dimensional chart. One source normalization and a common orientation fix $c=1$. These data can instead be supplied by matching to the charge sector of the selected metric with the stated Maxwell normalization.

On this normalized branch the common primitive has a direct meaning,

$$
d\Psi=q_1\,dr+q_2\,db=b\,dr+r\,db,\qquad
\boxed{\Psi=rb=\sin\sigma\sin\alpha}
$$

up to a constant. Equivalently, if $u_1=\log\tan(x/2)$ and $u_2=\log\tan(p/2)$, then $\partial_{u_1}\Psi=a$ and $\partial_{u_2}\Psi=d$. The primitive generates this stationary family. It is distinct from the action and from a propagating gauge potential.

**Direct substitution.** With these amplitudes each intrinsic curvature is a Maxwell solution times a constant projector. Each commutator in the gauge equations vanishes. The two selected covariant derivatives and the gradient of the potential vanish, as do $\mathcal C$ and its derivatives. Hence the full equations of §4 hold, including all off-diagonal and noncyclic variations. The action has the desired solution even if one makes no uniqueness claim.

**Check at 45°.** For $x=45^\circ$, $p=30^\circ$, the two amplitudes are $1/2$ and $1/\sqrt2$. The scalar is $1/(2\sqrt2)$. The first row's neutral loop still has eigenvalue one, independently of these nonzero amplitudes.

## 6. What the action really selects

### A control that fails

With $\zeta=0$ the two row Maxwell equations admit independent amplitudes, including $q_1=b^3$, $q_2=r^3$. This cubic choice respects exchange. For the proposed mixed term,

$$
\mathcal C=3rb\cos x\cos p\,(b^2-r^2).
$$

At the example in §5 it is $-3\sqrt3/32$. It cannot vanish throughout the regular patch, as the full equations require. Testing the diagonal $x=p$ alone would miss this failure.

### What came from the radial weighting?

Replace the two weights $b,r$ in $\mathcal C$ by $w(b),w(r)$ using the same positive function on the interior. For amplitudes depending on the opposite scale, the corresponding zero condition becomes

$$
\frac{w(b)}b\frac{dq_1}{db}
=\frac{w(r)}r\frac{dq_2}{dr}=c.
$$

| Weight used in the mixed term | Charge law after zero offset and unit endpoint normalization |
|---|---|
| $w(z)=z$, radial conformal flow | $q(z)=z$ |
| $w(z)=1$, unweighted angular flow | $q(z)=z^2$ |
| $w(z)=\sqrt z$ | $q(z)=z^{3/2}$ |

The sine law therefore carries information about the chosen transport. The field equations enforce it once that input is made. Finding a reason for the P1 geometry or a more fundamental action to select the conformal weighting remains open.

### The coupling is real but incomplete

The mixed term vanishes on the solution. Its quadratic response to perturbations contains a cross term. In the two variables $X=\operatorname{tr}\mathcal F_{p\tau}$ and $Y=\operatorname{tr}\mathcal F_{x\tilde\tau}$ the Hessian of the mixed density is

$$
\zeta\rho\begin{pmatrix}
(bS)^2&-rbST\\
-rbST&(rT)^2
\end{pmatrix}.
$$

This matrix has rank one. It compares one combination of mixed fields. Many others cost no action here. For example add $P_e\,d_1\chi$ to $\mathcal A_\star$ for a smooth cyclically invariant scalar $\chi(x,y,p,v)$, with $d_1$ differentiating along the first row only. The two intrinsic curvatures, $\mathcal C$ and both scalar equations stay unchanged. Yet $P_e d_2 d_1\chi$ can change mixed curvature. This gives inequivalent solutions outside the aligned ansatz. One can see this explicitly with $\chi=\gamma xp$. The added potential is $\gamma p\,dx\,P_e$ and the added curvature is $\gamma\,dp\wedge dx\,P_e$. Around a rectangle in the $(p,x)$ plane, oriented first along increasing $p$ and then increasing $x$, the electron entry of the transport acquires the factor

$$
\exp(i e\gamma\,\Delta p\,\Delta x).
$$

The trace of the mixed curvature changes, so an ordinary $U(2)$ gauge transformation cannot remove the difference. Measurements confined to one row miss it entirely.

The ambiguity even survives the restriction to one ordered potential. Add $\gamma p\,dx$ to $A$ in §2. The other diagonal entry changes by $\gamma x\,dp$. The two new curvature components have opposite signs and cancel in the trace. Around the same rectangle the two transport eigenvalues are $\exp(\pm i e\gamma\Delta p\,\Delta x)$ instead of the original pair $(1,1)$.

## 7. Scope of the construction

**Why the earlier obstruction survives.** On analytic P1, near $x=p=\pi/4$, $y=0$ and $v\ne0$, the obstruction assumes all four cyclic symmetries and both prescribed intrinsic curvatures on a neighborhood. It allows arbitrary smooth closed mixed corrections. The [double quarter-turn calculation](Bi-Electromagnetism.html#proof) requires ordinary source-free Maxwell equations for the entire eight-dimensional curvature with every index raised by the full metric. Here the action uses the two intrinsic kinetic terms and a single weighted mixed comparison. It changes the field law. The old obstruction remains an independent test that the conventional vacuum lift fails.

**What the model establishes.** We have a gauge-invariant, exchange-symmetric local action on fixed P1 data with the exact paired connection as a classical solution. In the orthogonal vacuum and stationary aligned sector its equations restrict the two fields to the derived family. This is a stronger result than checking the two leaf fields separately. The scalar-vector convention respects the distinction between a line and a vector made in the older field guide.

**What is still physical input.** A choice of observed row, a coupling of actual leptons to these slots, boundary data, the background vectors in the mixed term and a global rule on the projective base are still required. Each row separately has a one-dimensional stabilizer of its scalar vector. Their common stabilizer is trivial. A propagation or pole count for the full system cannot be inferred from those stabilizers. The previous [three-neutral-field calculation](Bi-Electromagnetism.html#photon) is a different conditional benchmark.

The action is a matter model on the specified geometry. A stable time evolution, the removal or interpretation of the undetermined mixed modes, quantization, the observed weak interaction and a self-consistent gravitational source for the varying eight-dimensional fields are unproved. The action does not amend Law I.

For a model of how conditioning can restrict the available loops while changing a neutral detector response, see [Entry 767](Celestial-767.html#residue). It tests a separate kinetic proposal.

[The flavor comparison](Flavor-768.html#tests) tests whether these orthogonal selectors can also supply the two internal records of a three-mode mass operator. The direct identification fails, while separate comparison and charge indices preserve ordinary neutrality.

### Verification and background

- [bi_em_action.py](checks/bi_em_action.py) checks the inverse blocks, differential identities of the stationary variation, scalar-vector algebra, mixed derivatives, radial law, ordered reduction and loop controls. [bi_em.py](checks/bi_em.py) checks the earlier vacuum obstruction and photon benchmark. The proof above supplies the arguments about local independence and boundary conditions.
- The project's v45.6 field guide §§XXII.9, XXII.14, XXIII.9–10 and XLII.144, 153–154 motivate the two-component connection, the use of vectors for selection and the distinction between neutral coupling and inherited mass.
- For conventional context see the [Particle Data Group electroweak review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf) and [Hehl and Obukhov on constitutive laws](https://arxiv.org/abs/physics/0411038). The weighted mixed term and P1 derivation here are proposals for this project.

# What a sharply curved return can hide

**Active reasoning · Research note following R1501 · 27 December 2026**

The question is whether the structure that makes one mode spacious can also determine which field is long ranged, and whether a much more sharply curved part of that structure can drop out of the ordinary description. The construction below works locally as a mathematical model. The choices connecting the pieces are explicit so they can be changed or disproved.

**Main result.** A very curved return can be completely invisible to one family of displacements and leave a large shear on another. In the comparison geometry of Paper I there is a natural way to supply exactly three real mismatch components. With one additional identification these components are the two real charged weak directions and the neutral weak direction. The photon is the one turn producing no mismatch. The same calculation shows why increasing curvature alone does not explain the large weak masses.

**Reading order.** For the closest match to the centrade blow-up idea, start with **§9**. Sections 1–2 give the curved return and identify the three directions. Sections 3–5 build the actual potentials and their field strengths, including an obstruction and a way around it. Sections 6–8 give the equations, the finite leaf, a possible directional effect and the gravitational response. Section 9 derives three comparison metrics from one network and tests a quark analogy. Section 10 gives editorial recommendations.

## 1. Closing a region that is still strongly curved

A cylinder alone can curve in an embedding while having zero intrinsic curvature. To implement the proposed hierarchy intrinsically, let a path of comparisons have proper coordinate $u$ of period $L$. The three directions transverse to that path form a round family of lifts whose radius changes around the circuit. Use the auxiliary positive metric

$$
d\sigma^2=du^2+R(u)^2 d\Omega_3^2,\qquad
R(u)=\frac{\ell}{\sqrt{1+[(\ell/b)^2-1]\sin^4(\pi u/L)}}.
$$

Take $0<b\leq\ell$. The ordinary end $u=0=L$ has $R=\ell$ and $R'=R''=0$. The far end $u=L/2$ has $R=b$ and $R'=0$. This is a metric on a model of comparisons. It does not add a macroscopic spatial dimension to the gravitational base. The same local calculation works on sign-identified cross sections.

The sectional curvatures in a cross section and in a plane containing the return direction are respectively

$$
K_{\mathrm{tan}}=\frac{1-(R')^2}{R^2},\qquad K_{\mathrm{ret}}=-\frac{R''}{R}.
$$

They follow from $\Gamma^u_{ij}=-RR'\gamma_{ij}$ and $\Gamma^i_{uj}=R'\delta^i_j/R$ with $\gamma$ the unit sphere metric. Thus the ratio of the two end values of $K_{\mathrm{tan}}$ is $(\ell/b)^2$. The radius and curvature refer to different quantities. A tenfold smaller radius gives a hundredfold larger curvature.

### 1.1 What comes back unchanged

Track a transverse separation $j(u)$ in a parallel orthonormal frame along the circuit. The Jacobi equation and a change of variable give

$$
j''+K_{\mathrm{ret}}j=0,\qquad
j=\frac{R}{\ell}y,\qquad
(wy')'=0,\qquad w=(R/\ell)^2.
$$

Put $\sigma(u)=\int_0^u w^{-1}dv$ and $S=\sigma(L)$. Then $j(u)=(R(u)/\ell)[j(0)+\sigma(u)j'(0)]$. At closure,

$$
\boxed{
\begin{pmatrix}j(L)\\j'(L)\end{pmatrix}
=\begin{pmatrix}1&S\\0&1\end{pmatrix}
\begin{pmatrix}j(0)\\j'(0)\end{pmatrix},\qquad
S=L\left[\frac58+\frac38\left(\frac{\ell}{b}\right)^2\right].}
$$

The two rows are separation and relative slope. For $j'(0)=0$ the separation contracts to $bj(0)/\ell$ and expands back exactly. The net change of slope vanishes because $\int K_{\mathrm{ret}}R\,du=-[R']_0^L=0$. A relative slope survives as a net displacement $Sj'(0)$. The return matrix has a nilpotent shear part whose square vanishes. The large curvature remains locally real in this auxiliary geometry.

This is one precise meaning of “closing the sides up.” It is stronger than saying that an average curvature is small. It is also restricted. Periodicity protects this particular Jacobi field in a warped family. A general curved space with arbitrary focusing need not return it. Closing the common displacement does not set a curvature scalar, an Einstein tensor or every fluctuation determinant to zero.

### 1.2 A fixed mismatch costs the inverse of the shear

For comparison stiffness $\kappa>0$ the second variation of the geodesic energy in these transverse directions has an exact factorization,

$$
I[j]=\frac{\kappa}{2}\int_0^L
\left(\|j'\|^2-K_{\mathrm{ret}}\|j\|^2\right)du
=\frac{\kappa}{2}\int_0^L w\,\|y'\|^2du .
$$

The discarded boundary term is $\kappa[R'\|j\|^2/R]_0^L/2=0$. Fix two boundary values, in the same calibrated frame, on the two banks of a cut through the circuit. Integrating the solution or using Cauchy–Schwarz gives

$$
\boxed{I_{\min}=\frac{\kappa}{2S}\|j(L)-j(0)\|^2.}
$$

A common change on both banks costs zero. With a difference $2B$, the cost is $2\kappa\|B\|^2/S$. The two boundary forces are equal and opposite. A relative displacement is a defect across the cut, or a comparison of two histories. A single smooth periodic field with no such defect has no imposed mismatch. A mere coordinate sign convention cannot generate this cost.

| $\ell/b$ | Curvature ratio at the ends | $S/L$ | Cost relative to the constant-radius case |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 4 | 2.125 | 0.471 |
| 5 | 25 | 10 | 0.100 |
| 10 | 100 | 38.125 | 0.0262 |
| 25 | 625 | 235 | 0.00426 |

There are two experiments here. Fix an initial kick, and a narrow region magnifies the displacement at return. Fix the discrepancy to be closed, and the same region makes accommodating it cheaper. A large weak mass would require large stiffness, a sufficiently short effective return or a different response law. No mass scale is predicted by curvature alone.

## 2. Why precisely one direction can be exempt

Paper I gives a positive complex two-dimensional space at a negative reference line $T$,

$$
E_T=\operatorname{Hom}(\mathbb CT,T^\perp).
$$

A normalized lift in it lies on $S^3$. Suppose the shared alignment selects a normalized lift $h$ against which neighboring comparisons are made. This is more data than choosing the reference line itself. The comparison at one edge of the record network is a unitary map $U_{ji}:E_i\to E_j$. The mismatch is $h_j-U_{ji}h_i$. Its norm is independent of separate frame choices at the ends. In a smooth patch this becomes $D h=dh+i\mathcal A h$, where $\mathcal A$ is Hermitian. Since $\operatorname{Re}(h^\dagger Dh)=0$, it is tangent to the unit three-sphere.

**The proposed physical bridge** is to take this tangent as the half-difference $B$ in §1, with any conversion of units absorbed in $\kappa$. One can formulate it on links before there is a spacetime metric. The independent assumptions are that a common lift is selected, the two banks can differ, and their difference couples in this way. The cubic does not yet force these assumptions.

In the frame $h=(1,0)^T$, for each comparison direction,

$$
X=\begin{pmatrix}a&c\\\bar c&b_0\end{pmatrix},
\qquad iXh=(ia,i\bar c)^T.
$$

Only $b_0$ is absent. Equivalently the kernel is the one-dimensional algebra generated by $Q=-\operatorname{diag}(0,1)$. This result uses a lift compared with a phase standard. It does not require a physically observable absolute gauge phase.

| What the alignment compares | Remaining continuous stabilizer | Consequence for the quadratic cost |
|---|---|---|
| No distinguished direction | $U(2)$ | All four turns cost zero |
| Only the ray $hh^\dagger$ | $U(1)\times U(1)$ | Two diagonal turns cost zero |
| One coherent lift, including relative phase | $U(1)$ | One photon direction costs zero |
| Two independent lifts fixed separately | Trivial | No protected photon |

This directly addresses the original bi-electromagnetism idea in Entry 153. A ray specifies two diagonal phase channels. Comparing the lift across the closing relation removes one freedom. If that relative phase comparison is absent, a second long-range neutral mode becomes possible in this model. Identifying the two diagonal channels with the two older fields would still require matching their currents and equations.

### 2.1 The photon of an alternative rendering

Use the phase-response metric of R1501, II.30. For $X=x_0I+\mathbf x\cdot\boldsymbol\sigma$ let

$$
K_s(X,X)=x_0^2+\frac{s^2}{3}|\mathbf x|^2,\qquad
y=\sin^2\theta_W=\frac{s^2}{3+s^2}.
$$

This assumes isotropy and averaging the phase rates of unresolved alternatives before squaring. Here $0<s\le1$. The overall normalization is separate. Write $P_1=hh^\dagger$, $P_2=I-P_1$, $T_3=(P_1-P_2)/2$. Our convention on this doublet is $Y=-I/2$, so $Q=T_3+Y=-P_2$. It is the conjugate-Higgs convention.

If the other component is selected, its residual photon generator is $\widetilde Q=-P_1$. Direct calculation gives

$$
\frac{K_s(Q,\widetilde Q)}{K_s(Q,Q)}
=1-2y=\cos(2\theta_W),\qquad
\boxed{T_Z=T_3-yQ=-\frac12\big[\widetilde Q-(1-2y)Q\big].}
$$

Thus **the neutral weak generator is proportional to the part of the other possible photon perpendicular to ours**. In a pure isotropic comparison the two candidate photons stand $60^\circ$ apart. A literal exchange of the photon and $Z$ would require a right angle. There is a more accurate version of the swap in Entries 620, 675 and 678. With canonical normalization of the gauge potentials,

$$
\widetilde A=\cos(2\theta_W)A-\sin(2\theta_W)Z.
$$

The change is physically meaningful only if some other record, current or comparison is held fixed. Rotating the entire system, including the observer and all labels, is a gauge relabeling. The algebra alone does not establish two observable universes.

The alternative can contribute to the comparison metric without being a second independently fixed vacuum. Indeed $\sum_i w_i\|Xh_i\|^2=0$ requires $X$ to annihilate every positively weighted $h_i$. Two independent vectors span the doublet. A literal average of separate locking energies generally gives the photon a mass. This constraint matters for the mixed-rendering interpretation of the Weinberg angle.

## 3. Constructing all the potentials from comparisons

### 3.1 The connection already present in the papers

In an orthonormal moving frame $E=(e_1,e_2)$ for $T^\perp$ with $\langle T,T\rangle=-1$, use $J=\operatorname{diag}(1,1,-1)$ and $\langle x,y\rangle=x^\dagger Jy$. The connection on $E_T$ in the convention $D=d+i\mathcal A$ is

$$
\boxed{\mathcal A=-i\left[E^\dagger J\,dE+(T^\dagger J\,dT)I_2\right]
=\begin{pmatrix}a&c\\\bar c&b_0\end{pmatrix}.}
$$

The second term subtracts the connection of the negative line when taking the space of maps from it. A local change of doublet frame $U$ gives $\mathcal A'=U^\dagger\mathcal A U-iU^\dagger dU$. For a moving spinor of components $z$, the relative connection in the appendix of Paper I is $\operatorname{Im}z^\dagger dz+z^\dagger\mathcal A z$. This matrix is the polarized version of that scalar comparison.

For example, evaluate the scalar with fixed coordinate probes $e_1,e_2,(e_1+e_2)/\sqrt2,(e_1+i e_2)/\sqrt2$. Denote the four one-forms by $q_1,q_2,q_x,q_y$. Then $a=q_1$, $b_0=q_2$ and

$$
c=q_x-\frac{a+b_0}{2}-i\left(q_y-\frac{a+b_0}{2}\right).
$$

There is a direct connection to the harmonic in the previous review. For $N=T+Ez$, take the two probes $f=Ee_j$ and the real planes with basis $\cosh t\,T+\sinh t\,f$ and $-i(\cosh t\,T-\sinh t\,f)$. The coefficient of $e^{-2i\phi}$ in $\log|e^{i\phi}N|_P^2$ is $-\tanh(t)\overline{z_j}$. Thus two calibrated complex coefficients recover a transported column. Transport two input columns and one recovers the link matrix. Retaining the powers of these coefficients alone loses relative phase information. The angle statistic and the field are different amounts of information.

These identities construct a connection on the space of comparisons. To use it as weak isospin, the doublet must act on internal labels independently of physical spin. One possible implementation has a spin factor and a separate comparison doublet per spin state. Acting on the spacetime spin index alone would give the wrong physical transformation. The independent internal interpretation is an added hypothesis.

### 3.2 A restriction on one moving reference

It is tempting to take the preceding canonical connection as an arbitrary gauge field. In fact, by itself it cannot even describe an isolated nonflat photon on an open patch under the lift locking just proposed.

Write $s_0=E^\dagger J\,dT=(p,q)^T$, a column of complex one-forms. Applying the Maurer–Cartan equation to the frame $(E,T)$ gives

$$
d s_0+i\mathcal A\wedge s_0=0,\qquad
\mathcal F=d\mathcal A+i\mathcal A\wedge\mathcal A
=H+\operatorname{tr}(H)I,\quad H=i s_0\wedge s_0^\dagger .
$$

For a pure photon in the chosen frame, $\mathcal A=\operatorname{diag}(0,b_0)$, hence $dp=0$, $dq+i b_0\wedge q=0$, $p\wedge\bar q=0$ and $2p\wedge\bar p+q\wedge\bar q=0$. Wherever $p\wedge\bar p\ne0$ these imply $q=C\bar p$ with $|C|^2=2$. Substitution now gives $(d\arg C+b_0)\wedge\bar p=0$. A real one-form proportional to $\bar p$ must vanish there because the real and imaginary parts of $p$ are independent. Hence $db_0=0$, contradicting $\mathcal F_{22}=-3i p\wedge\bar p\ne0$. Elsewhere both diagonal curvature entries vanish directly. This proves local flatness. Flat global holonomies are a separate matter.

The restriction applies specifically to a pullback of this one canonical connection with a parallel selected vector. It does not invalidate the earlier Einstein–Maxwell solutions. Paper II uses the positive or negative Ernst line in a symmetry reduction, and the spinor square for free radiation. A scalar Ernst coordinate, a Maxwell field strength and a gauge connection have distinct mathematical roles.

### 3.3 Several references and one common comparison

Entry 806 explicitly asks that the compromise arise across centrades. Introduce reference families $T_j$, nonnegative weights $w_j$ summing to one and unitary identifications $V_j$ from a common doublet into each comparison space. The isometry $\iota\xi=(\sqrt{w_j}V_j\xi)_j$ induces

$$
D_{\mathrm{com}}=\iota^\dagger(\oplus_j D_j)\iota,\qquad
\mathcal A_{\mathrm{com}}=\sum_jw_j\left(V_j^\dagger\mathcal A_jV_j-i V_j^\dagger dV_j\right).
$$

The derivatives of the square roots cancel because the weights sum to one. The identifications matter. Averaging matrix entries in arbitrary unrelated gauges is meaningless. This formula follows from one shared subspace inside the direct sum. The physical rule choosing that subspace remains open.

For one complex disk let the negative reference be $T=\cosh\rho\,T_0+\sinh\rho\,e^{i\phi}f$, with $f$ a fixed unit positive direction. Complete it by the corresponding boost and the untouched orthogonal vector. Substitution in §3.1 gives

$$
\mathcal A_f=(I+P_f)\eta,\qquad \eta=\sinh^2\rho\,d\phi,\quad P_f=ff^\dagger .
$$

The $2:1$ turn is the same relative-phase factor as in Paper I’s complex-line loop. Now take orthogonal directions $e_1,e_2$ with opposite phase motion and the same $\rho$. Choose the common frames supplied by these boosts. Then

$$
\mathcal A(w)=\big[w(I+P_1)-(1-w)(I+P_2)\big]\eta
=\operatorname{diag}(3w-1,3w-2)\eta .
$$

For a constant common lift $h$ let $t=|\langle e_1,h\rangle|^2$. The part of the closing cost multiplying $\|\eta\|^2$ is

$$
t(3w-1)^2+(1-t)(3w-2)^2=(3w-2+t)^2+t(1-t).
$$

Minimizing over $w,t\in[0,1]$ gives exactly two zero-cost branches for nonzero comparison strength.

| Selected line | Weight $w$ | Common potential |
|---|---:|---|
| $e_1$ | $1/3$ | $-P_2\,\eta$ |
| $e_2$ | $2/3$ | $P_1\,\eta$ |

The first is precisely an electromagnetic connection, with $e_{\mathrm{em}} A=\eta$. Its field is $e_{\mathrm{em}}dA=\sinh(2\rho)d\rho\wedge d\phi$, generically nonzero. Each reference alone failed the pure photon test. The two together pass it. Opposite rotations, equal profiles, common calibration and the specified minimization are assumptions. No universal $1:2$ mass ratio follows. A field-dependent total action can shift the optimum.

A small change of weight about the first branch gives $a=3\,\delta w\,\eta$. A tilt $e_2\mapsto e_2+\epsilon e_1$ gives $c=-2\epsilon\eta/3$ at first order. The weight changes the neutral response, and the real and imaginary parts of the tilt give the charged pair. A varying weight generally changes the photon too. These perturbations have tied profiles in the two-disk example.

Notice the order of operations. At $w=1/3$ the separate squared mismatches on $e_1$ average to $(4/3+2/3)\|\eta\|^2=2\|\eta\|^2$. The common mismatch squared vanishes. The proposal charges only what remains in the selected common comparison. Giving physical energy to the discarded variance is a different theory, with potentially different gravity.

### 3.4 Four potential one-forms and all nonlinear field strengths

Assume a constant kinetic normalization on the patch and write $g,g'$ for the two gauge couplings, $g_Z=\sqrt{g^2+g'^2}$, $s_W=g'/g_Z$, $c_W=g/g_Z$, $e_{\mathrm{em}}=gs_W$ and $y=s_W^2$. With the same scalar factor multiplying the phase form on the generators $T_i=\sigma_i/2$ and $Y=-I/2$, canonical normalization gives $g'^2/g^2=s^2/3$ as in the R1501 review. This is a possible gauge kinetic law.

In the aligned frame the full potential and its inverse read

$$
\mathcal A=
\begin{pmatrix}
g_Z Z/2 & g W^+/\sqrt2\\
g W^-/\sqrt2 & -e_{\mathrm{em}} A+g_Z(y-1/2)Z
\end{pmatrix},
$$

$$
\boxed{
Z=\frac{2a}{g_Z},\quad
W^+=\frac{\sqrt2\,c}{g},\quad W^-=\frac{\sqrt2\,\bar c}{g},
\quad A=\frac{(2y-1)a-b_0}{e_{\mathrm{em}}} .}
$$

Equivalently $gW^3=a-b_0$, $g'B_Y=-(a+b_0)$. These are four **real** one-forms in all. The charged pair are conjugates. Expanding $d\mathcal A+i\mathcal A\wedge\mathcal A$ in this basis gives

$$
\begin{aligned}
\mathcal F^\gamma &=dA+i e_{\mathrm{em}} W^+\wedge W^-,\\
\mathcal F^Z &=dZ+i g c_W W^+\wedge W^-,\\
\mathcal F^\pm &=dW^\pm\ \pm i(e_{\mathrm{em}}A+g c_W Z)\wedge W^\pm .
\end{aligned}
$$

The Abelian curvature of the unbroken potential is $dA$. Its component in the full non-Abelian curvature also has the charged-pair term shown above. The signs use $D=d+i\mathcal A$. Derivatives of a varying frame or varying normalization must be kept if one leaves this convention and patch.

On a left lepton doublet this couples the off-diagonal entries to $\bar\nu_L\gamma^\mu e_L$ and its conjugate. On the determinant representation the potential is the trace, $-e_{\mathrm{em}}A+g_ZyZ$. It carries the right electron charge. The scalar exterior-power representation sees zero. The chiral assignments are additional physics. This is a lepton-level construction. It does not derive the quark hypercharges, the anomaly cancellation of a full generation or the fermion Yukawa matrices.

### 3.5 Can the construction accommodate arbitrary local potentials?

Yes, if enough independently aligned reference families are available. Here is a constructive local check. Choose four unit Bloch vectors $\mathbf n_j$ pointing to the vertices of a regular tetrahedron and set $P_j=(I+\mathbf n_j\cdot\boldsymbol\sigma)/2$. Then

$$
x_0I+\mathbf x\cdot\boldsymbol\sigma
=\sum_{j=1}^4(I+P_j)
\left(\frac{x_0}{6}+\frac32\mathbf n_j\cdot\mathbf x\right).
$$

It follows by summing $\mathbf n_j$ and $\mathbf n_j\mathbf n_j^T$. It works coefficient by coefficient for real one-forms. In a $d$-dimensional local comparison chart every coefficient $F\,dx^\mu$ can be made with two opposite disk phases $\pm x^\mu$ in dimensionless coordinates. Give all $8d$ slots equal weight. Use $\sinh^2\rho_\pm=(\sqrt{1+(8d F)^2}\pm8d F)/2$. Both profiles are smooth and positive, and the signed weighted difference equals $F$. Four dimensions require at most 32 slots in this deliberately redundant construction.

This proves local representability and gives a local right inverse for variations of the connection. If the profiles enter an action only through this connection and all these variations are free, the profile equations imply the connection equations. Additional selection costs change this inference. Encoding a prescribed field does not explain which field occurs. Global bundle patching is also separate. The general idea of representing a connection by projection has a classical antecedent in the universal connection theorem.

## 4. Before the gravitational metric

The link variables, relative phases, comparison norm, selected lift, and the map $X\mapsto iXh$ require no Lorentzian spacetime. They can live on a graph of comparisons. For a closed route take the ordered product of links. To quadratic order in a small loop, a possible gauge cost uses the square of $\arg\operatorname{tr}(\rho U_{\mathrm{loop}})$. In a smooth local limit this reads the square of $\operatorname{tr}(\rho\mathcal F)$ times the squared area. A collection of such comparisons supplies the internal form $K_s$. Converting them into spacetime contractions requires more data.

In a positive static comparison problem, give the retained links a Laplacian $\mathcal L$ and sites a positive measure. On a common eigenmode of $\mathcal L$ with eigenvalue $\lambda$, the kinetic cost of the four canonical potentials is proportional to $\lambda$ times their norm squared. Add the minimized cost from the return. In the simplest local limit, with $h$ aligned,

$$
\frac{2\kappa}{S}\|Xh\|^2=\frac{v^2}{2}\|Xh\|^2,\qquad
v^2=\frac{4\kappa}{S}.
$$

Here $X$ is a component of the common connection and $v$ includes the conversion between comparison and physical units. Per unit canonical field the three nonzero stiffnesses are

$$
\boxed{m_W^2=\frac{g^2\kappa}{S},\qquad
m_Z^2=\frac{(g^2+g'^2)\kappa}{S},\qquad m_\gamma^2=0 .}
$$

At this stage these numbers are eigenvalues of a quadratic form relative to a kinetic norm. They become particle masses in units $\hbar=c=1$ only with the appropriate wave dynamics. In the neutral basis $(W^3,B_Y)$ the closing matrix is

$$
\frac{\kappa}{S}\begin{pmatrix}g^2&-gg'\\-gg'&g'^2\end{pmatrix}.
$$

The common mode is the null direction. The relative mode pays for the failure to close. This implements the common-cause idea of Entries 673–678 without requiring the weak force to be invisible to gravity.

For a source $J$ the linear static problem in canonical coordinates is $(\mathcal L I+\mathsf M^2)X=J$. Thus the resolvent, its poles and the split into common and relative responses already exist as a problem about comparisons. A Lorentzian kinetic law, a source normalization and a selection of physical distances are still required for empirical predictions.

**One useful restriction on where to put the sharp curvature.** If the two real changes of ray use shear $S_\perp$ and the phase change uses $S_\parallel$, then for the same $\kappa$,

$$
\frac{m_W^2}{m_Z^2\cos^2\theta_W}=\frac{S_\parallel}{S_\perp}.
$$

The familiar tree-level relation requires equal effective shears. A sharply curved **common return behind all three mismatches** is compatible with this. Putting a dramatically different effective scale in the neutral sector alone generally spoils it. Equal shears do not require identical curvature profiles.

### 4.1 What this would mean for the Higgs

With $H=vh/\sqrt2$, the local closing cost is the static orientation part of $\|D H\|^2$. A fixed length gives a nonlinear sigma model. It has no propagating radial Higgs particle. To include one, the stiffness or length must be dynamical. One possible low-energy extension is $H=(v+\varphi)h/\sqrt2$ with a canonical radial kinetic term and a potential $V(H^\dagger H)$. A standard quartic benchmark $\lambda_H(H^\dagger H-v^2/2)^2$ gives $m_\varphi^2=2\lambda_H v^2$.

Entry 175's alternative has the exact factorization

$$
(1+\cos(\alpha+\beta))(1-\cos(\alpha-\beta))=(\sin\alpha-\sin\beta)^2.
$$

For a canonically normalized angle $f\alpha$ and potential $\Lambda_H^4(\sin\alpha-\sin\beta)^2$ the radial curvature at $\alpha=\beta$ is $2\Lambda_H^4\cos^2\beta/f^2$. This is compatible with an adjustable closing scale. It does not fix the embedding $v(\alpha)$, $\beta=\theta_W/2$, the Higgs mass or its couplings. A scalar self-potential, a fermion Yukawa coupling and a screened Yukawa spatial profile are three separate objects.

## 5. From the comparison to fields around sources

### 5.1 A precise benchmark for the local equations

To compare with physics in one regular rendering, take a Lorentzian kinetic law, signature $+---$, and use the standard gauge-invariant field action with the foregoing coefficients. In a notation with the couplings absorbed into the connection, set $\langle\, ,\,\rangle_K$ to give unit norms to the canonically normalized basis. Equivalently $\langle T_i,T_j\rangle_K=\delta_{ij}/g^2$ and $\langle Y,Y\rangle_K=1/g'^2$. The benchmark integrand is

$$
-\tfrac14\langle\mathcal F_{\mu\nu},\mathcal F^{\mu\nu}\rangle_K
+(D_\mu H)^\dagger D^\mu H-V(H^\dagger H)+\mathcal L_{\mathrm{sources}}.
$$

For a test generator $X$ define $J_X^\nu=-\delta\mathcal L_{\mathrm{sources}}/\delta\mathcal A_\nu^X$. Varying the connection gives

$$
\left\langle X,D_\mu\mathcal F^{\mu\nu}\right\rangle_K
+2\operatorname{Im}\left(H^\dagger X D^\nu H\right)=J_X^\nu .
$$

This follows from $\delta\mathcal F_{\mu\nu}=D_\mu\delta\mathcal A_\nu-D_\nu\delta\mathcal A_\mu$ and $\delta(D_\mu H)=i\delta\mathcal A_\mu H$. The covariant derivative on spacetime indices uses the selected metric. The homogeneous identity is $D\mathcal F=0$. This is the conventional tree-level dynamical benchmark, not a deduction of Lorentz invariance or of the full Standard Model. The construction above specifies how its connection and mass form could be realized.

If the scalar stays at its vacuum, there are no weak currents, and $\mathcal A=e_{\mathrm{em}}A Q$, then $DH=0$ and the equations reduce to Maxwell. In an exterior electrovac region this accommodates the Kerr–Newman one-form in a conventional gauge,

$$
A=-\frac{Q_{\mathrm{el}}r}{r^2+a_{\mathrm{KN}}^2\cos^2\vartheta}
\left(dt-a_{\mathrm{KN}}\sin^2\vartheta\,d\phi\right).
$$

The earlier Ernst data encode $\Phi=Q_{\mathrm{el}}/(r-i a_{\mathrm{KN}}\cos\vartheta)$. The real part gives the indicated electric coefficient up to sign. The tangent factor uses the rotating geometry. The two-disk construction represents a local $F\,dt$ directly by taking $\sinh^2\rho$ proportional to $|F|$ and choosing the phase orientation on a patch of fixed sign. A second pair supplies the $d\phi$ coefficient, with weights rescaled. This recovers the prescribed field and its derivative. It does not independently deduce the Kerr–Newman source parameters, nor does a free Maxwell wave require a rotating source.

### 5.2 The electric field of a finite projective leaf

For the static response take the round reference leaf with antipodes identified, radius $\ell$, volume $\pi^2\ell^3$. Let the separation be $r=\ell\chi$ for $0\leq\chi\leq\pi/2$. This is a particular choice of the selected comparison Laplacian. It is not a universal electrostatic law of all curved spacetimes. Neglect nonlinear interactions, backreaction and time dependence. For the time components in the static product with trivial internal holonomy we need the scalar Green kernels.

For a unit pole define $(-\Delta+\zeta/\ell^2)G_\zeta=\delta$. Away from the pole use $\Delta f=\ell^{-2}(f''+2\cot\chi\,f')$. Set $u=\sin\chi\,G$. Then $u''=(\zeta-1)u$. Smooth reflection at the equator gives $u'(\pi/2)=0$ and unit local flux gives $u(0)=1/(4\pi\ell)$. Thus

$$
\boxed{G_\zeta(\chi)=
\frac{\cosh[\nu(\pi/2-\chi)]}
{4\pi\ell\sin\chi\,\cosh(\nu\pi/2)},\qquad \nu^2=\zeta-1 .}
$$

Use cosines for imaginary $\nu$. At zero use the finite part below. Other excluded values are negatives of even-degree spherical eigenvalues. No explicit system of extra masses was chosen to interpolate these cases.

| Parameter | Interpretation and domain |
|---|---|
| $\zeta=m_Z^2\ell^2>0$ | Static neutral weak response to $J_Z^0$ |
| $\zeta=m_W^2\ell^2>0$ | The same kernel applied to the two charged-current components |
| $\zeta=m_\varphi^2\ell^2>0$ | Small radial Higgs response if a scalar mode is supplied |
| $\zeta=0$ | Electric response after removal of the constant mode |
| $\zeta=-3$ | The $F_3$ gravity constraint kernel of Paper III, with its own gravitational source normalization |

For a distributed source integrate the kernel against the corresponding current and volume measure. $W^\pm$ exchange changes the internal state of the source. A universal classical force of one sign between static bodies would be the wrong interpretation. The scalar formula is a linear response for the time component with a consistent source. It does not describe all spin, spatial current and non-Abelian terms.

For $\zeta=m^2\ell^2>0$, $m^2\int G\,dV=1$. The closing response carries the integrated balance. At fixed $r$ with $\ell\to\infty$, $G\to e^{-mr}/(4\pi r)$. For $\zeta=-3$ substitute $\nu=2i$ to get $\cos(2\chi)/(4\pi\ell\sin\chi)$ exactly. The dangerous degree-one mode is odd and is absent from the projective problem. This value is a constraint, not evidence of a propagating tachyon.

For the photon, a closed space requires zero total source. Choose a pole with uniform compensating charge for the Green function. Arbitrary neutral distributions are obtained by superposition. Subtracting the constant $1/(m^2\pi^2\ell^3)$ before taking $m\to0$ gives

$$
G_0(\chi)=\frac{1}{4\pi\ell}
\left[\left(1-\frac{2\chi}{\pi}\right)\cot\chi-\frac1\pi\right].
$$

This is the paper’s $F_0$ plus the constant that sets the mean to zero. The measured orthonormal radial electric field of a pole $q$ in this benchmark and its flux are

$$
\boxed{
 E_{\hat r}=\frac{q}{4\pi\ell^2}
 \left[\left(1-\frac{2\chi}{\pi}\right)\csc^2\chi+
 \frac2\pi\cot\chi\right],\quad
 \frac{\Phi_E(\chi)}{q}=1-\frac{2\chi}{\pi}+\frac{\sin2\chi}{\pi}.}
$$

Near the pole $E_{\hat r}\sim q/(4\pi r^2)$. At the equator it vanishes for this compensation. Gauss’s law holds at every intermediate radius. The flux subtracts exactly the fraction of the total uniform background inside the ball. A compensating point charge elsewhere gives a different field. This qualification is essential to the early “no monopole in the whole” proposal. In the image coordinate $R_{\mathrm{gn}}=\ell\tan\chi$, substitute $\chi=\arctan(R_{\mathrm{gn}}/\ell)$ in the orthonormal field. Differentiating the potential with respect to the picture coordinate alone changes the ruler.

## 6. How a neutral weak field could see the leaf differently

An angularly uniform return changes a mass scale. Direction dependence requires some record of *which way* the discrepancy extends. The following version keeps one such record. It is a model of static comparisons. A relativistic completion would have to specify causal evolution and how a preferred direction becomes unobservable at ordinary scales.

### 6.1 The return as a filter

Let $\mathscr D$ be a positive semidefinite operator comparing the mismatches on neighboring records. For an eigenvalue $\lambda\ge0$ define

$$
\mathcal H_R(\lambda)=\frac S4
\min_{f(0)=1,\,f(L)=-1}\int_0^L w(u)\big[(f')^2+\lambda f^2\big]du .
$$

The endpoint values here are the two opposite deviations about their common mean. This is an extra cost on the relative part. It is not a twist of the entire gauge algebra. The minimizing equation is $(wf')'=w\lambda f$. It gives $\mathcal H_R(0)=1$, and differentiation at the minimum gives

$$
\mathcal H_R'(0)=\frac S4\int_0^L w(u)
\left[1-\frac{2\sigma(u)}S\right]^2 du>0 .
$$

For constant radius $\mathcal H_R(\lambda)=x\coth x$, $x=L\sqrt\lambda/2$. It is the solution proportional to $\sinh(\sqrt\lambda(L/2-u))$. A plain compact circle is not needed to open a gap. The gap came from comparing the two banks, and this filter tells us how the gap depends on the comparison pattern. For $L\sqrt\lambda=2$, the expression is $1.313$ at constant radius and $9.492$ for the profile in §1 with $\ell/b=10$. These compare responses relative to their own zero-mode cost, which decreases with increasing $\ell/b$.

The real scalar one-form $\zeta=-i h^\dagger D h$ is invariant when the frame and lift transform together. In the aligned frame it is $a=g_Z Z/2$. A filter on this component alone changes the neutral response and leaves the photon kernel intact. A filter on the charged components would require transport of their relative phases between sites. Directly declaring $Z$ to flip while the photon remains fixed is in general not an automorphism of the full electroweak algebra. It would mix its central hypercharge generator with an $SU(2)$ generator. Acting on the gauge-invariant comparison avoids that shortcut.

### 6.2 A smooth directional model

On the unit sphere of lifts let $\xi$ generate $z\mapsto e^{i\beta}z$. Choose $\mathscr D=-\xi^2/\ell^2$ for the static neutral component. Harmonics of degree $n$ with phase number $k=-n,-n+2,\ldots,n$ have eigenvalues $n(n+2)$ of the negative unit-sphere Laplacian and $k^2$ of $-\xi^2$. These labels follow by counting the holomorphic and antiholomorphic powers in harmonic polynomials. Even $n$ descend to the sign quotient. The inverse propagator becomes

$$
\frac{n(n+2)}{\ell^2}+m_Z^2\mathcal H_R(k^2/\ell^2).
$$

To lowest order the extra coefficient of $k^2/\ell^2$ is $\epsilon=m_Z^2\mathcal H_R'(0)$. The effective radius along this direction is $\ell/\sqrt{1+\epsilon}$ in the differential operator, while the transverse one stays $\ell$. Locally the corresponding low-wavenumber approximation has a Yukawa profile with distance $\sqrt{r_\perp^2+r_\parallel^2/(1+\epsilon)}$ and prefactor $1/\sqrt{1+\epsilon}$. This approximation needs the relevant wave numbers to lie in the derivative expansion. A large leaf does not automatically make anisotropy invisible at fixed physical momentum.

### 6.3 An exactly solvable closing comparison

The nontrivial half period on an event phase circle is $J[z]=[iz]$. It preserves the ray and generally changes the event. Because $[-z]=[z]$, it squares to the identity. Compare the neutral mismatch at these two events using the operator $\mathscr D=\Omega^2 P_-$, with $U_J f=f\circ J$ and $P_\pm=(1\pm U_J)/2$. The two masses in this static operator obey $m_+=m_Z$ and $m_-^2=m_Z^2\mathcal H_R(\Omega^2)$. They label response sectors, not two established particles.

The Laplacian commutes with $U_J$, so the inverse splits exactly. For unit lifts $x,y$, let

$$
\chi=\arccos|\operatorname{Re} x^\dagger y|,\qquad
\chi_*=\arccos|\operatorname{Im} x^\dagger y|,\qquad
\cos^2\chi+\cos^2\chi_*=|x^\dagger y|^2.
$$

Writing $G_\pm=G_{m_\pm^2\ell^2}$, the answer for a unit source is

$$
\boxed{G_{\mathrm{close}}(x,y)=
\tfrac12[G_+(\chi)+G_-(\chi)]
+\tfrac12[G_+(\chi_*)-G_-(\chi_*)].}
$$

The first distance is the one used by the round gravitational base. The second is the distance to the phase partner. The absolute squared complex overlap is the same kind of statistic that occurred in the angle calculation. A physical identification between the mechanical lift and the internal weak doublet still needs a rule.

The second term disappears when $\Omega=0$. At the partner point its singularities cancel, leaving a finite extra response. For example with $m_+\ell=2$ and $m_-^2\ell^2=8$, the values below are $4\pi\ell G$. The choices make the phenomenon visible on a plot and have no status as measured weak masses.

| $\chi$ | Round weak kernel | Along the phase circle | Perpendicular to the phase circle |
|---:|---:|---:|---:|
| $15^\circ$ | 2.4708 | 2.2572 | 2.2524 |
| $45^\circ$ | 0.3851 | 0.3851 | 0.3323 |
| $60^\circ$ | 0.2180 | 0.3090 | 0.1973 |
| $90^\circ$ | 0.1311 | 0.5449 | 0.1311 |

The rise near the remote partner is a **liability as well as a possible test**. The operator compares separated records directly. A static formula is not a causal signal law. Its companion contribution is not generically small just because $\ell$ is large. In the locally flat limit the direct response is an average of two Yukawa functions unless the splitting also goes to zero or an appropriate selection suppresses one. The smooth model in §6.2 avoids an explicit remote partner. Treat these as alternatives.

## 7. How Law I sees the result

Let $\Xi$ include all reference families, links, amplitudes, the closing profiles and retained records. Let $\Pi$ select an admissible rendering and let its inverse metric be $\mathcal G^{ab}(\Xi,\Pi)$ on a regular four-dimensional quotient. The proposed order is to build the comparison problem first and vary it jointly with gravity. It does not require a chronological sequence of universes.

On a branch where the bases can be compared in a common chart one formulation is

$$
S_{\mathrm{tot}}=S_{\mathrm{up}}[\Xi,\Pi]
+\frac{1}{16\pi G_N}\int_{\mathcal B_\Pi}(R-2\Lambda)dV_g
-\frac12\int_{\mathcal B_\Pi}\tau_{ab}
(g^{ab}-\mathcal G^{ab}[\Xi,\Pi])dV_g .
$$

Use curvature and action signs giving $G_{ab}+\Lambda g_{ab}=8\pi G_N T_{ab}$. On the constraint surface the equations are

$$
g^{ab}=\mathcal G^{ab},\qquad
G_{ab}+\Lambda g_{ab}=8\pi G_N\tau_{ab},\qquad
\delta S_{\mathrm{up}}+\tfrac12\int\tau_{ab}\delta\mathcal G^{ab}dV_g=0
$$

for all upstream variations, including changes in selection. Here the upstream term does not depend separately on the auxiliary $g$. If it is instead written directly using the retained metric, include its explicit variation once. The multiplier is the stress enforcing the extraction. Where metric variations lift freely and the other directions are stationary, this agrees with Paper II’s effective stress formula. A restricted extraction can leave an undetermined part of the multiplier. Covariant conservation is required of the total source.

- **Law I(a).** On this branch the two sign representatives describe one gravitational event. A quarter turn changes the event in general. The weak comparison can use both events without forcing the gravitational identity to collapse the whole circle.
- **Law I(b).** One Einstein–Hilbert term belongs to the selected base. A duplicated local term on the two-sheeted lift counts with factor one half. The comparison action can retain considerably more information.
- **Law I(c).** A change of rendering carries the observers, currents, alignments, source weights, event pairs and boundary data with it. If the quotient topology or dimension changes, the local variation above does not by itself compare those branches.

### A direct way to ask whether a weak residue gravitates

For the return cost, on shell with fixed mismatch normalization,

$$
\delta I_{\min}=
\frac{\kappa}{S}\operatorname{Re}\langle \Delta j,\delta\Delta j\rangle
+\frac{\|\Delta j\|^2}{2}\delta(\kappa/S)
$$

plus the change of the norm and measure. A closed solution with $\Delta j=0$ has no first variation from this term. A perturbation can change the weak potential linearly while contributing to this energy quadratically. If the narrowing or the return length depends on the selected metric, that dependence contributes too.

For the full static quadratic action $\frac12 X^\dagger\mathcal O X-\operatorname{Re}J^\dagger X$, eliminating $X$ gives $-\frac12J^\dagger\mathcal O^{-1}J$. Its variation is

$$
\tfrac12X^\dagger(\delta\mathcal O)X-\operatorname{Re}(\delta J^\dagger X).
$$

A detector that sees no long-range $Z$ pole can still see gravity respond to weak binding energy, changed currents or a changed comparison operator. Cancellation of a field amplitude is insufficient to cancel this derivative. A freely propagating real $Z$ in an ordinary metric-coupled electroweak sector carries stress. No result here exempts it. The shared cause proposed in Entry 674 can explain a missing leading response around a perfectly closed background. It has not established universal gravitational blindness to the weak interaction.

## 8. Where these choices came from

The brief’s Entries 15, 174, 415, 450 and 575–576 connect Gauss balance, alignment failure, the RN field and gravitational data. Entries 150, 153 and 162 ask for two electromagnetic readings and a common theory. Entries 175–177, 349 and 778 motivate the angular potential. Entries 620, 653 and 673–678 give the swap, the quotient action, the common-cause question and the proposed role of the photon. Entries 762, 776, 797, 804, 806 and 840 emphasize incomplete readings, the variable base and the need for several centrades. Entries 1126 and 1176–1178 replace a rigid ordinary/ortho pairing by neighboring admissible realizations.

In R1501 the main ingredients are Paper I’s “Moves of the reference,” its Law I remark and relative connection appendix, Paper II’s retained-source variation, its charged-body lines and Propositions 29–31, and Paper III’s two Green kernels. The older common prepotential for the two diagonal fields was not specified in these TeX files. The construction here supplies a candidate relation to those diagonal channels. An identity with the older prepotential has not been assumed.

### External checks and precedents

- The [PDG electroweak review, §10](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) supplies the normalizations for the standard doublet theory, the neutral rotation and charged currents. These are benchmarks.
- [Xavier Calmet](https://arxiv.org/abs/1008.3780) discuss a reformulation in terms of fields adapted to the Higgs direction. [Massamba and Thompson](https://arxiv.org/abs/math/0311198) discuss the Narasimhan–Ramanan universal connection. The comparison-space construction uses a specific family of boosts.
- [The Kerr–Newman potential in Boyer–Lindquist coordinates](https://arxiv.org/pdf/1606.08913#page=2) fixes the exterior benchmark. [Notes on massive exchange](https://www.nbi.dk/~dam/fys323/2005/Propagator.pdf) give the usual Yukawa limit.
- The hyperbolic boundary functions in §6 are elementary interval calculations. Related boundary spectra appear in [work on the Steklov problem](https://arxiv.org/pdf/1711.03075#page=7). No priority claim is made for the geometric or field-theory ingredients.

## 9. A closer match to the centrade proposal, using the network itself

This section can be read first. The actual blow-ups in *One Network Behind Matter and Curvature* give an exact way to obtain a sphere and a cylinder from the same two sources. This is independent of the auxiliary return in §1. The two constructions have different dimensions. It would be premature to identify their small radii.

### 9.1 The two flat descriptions contain both geometries

Take the time-symmetric conformally round data from the network paper, with unit sphere metric $\gamma$, $G_i=1/|x-x_i|$, $\psi_\pm=\sum_i p_{i\pm}G_i$ and $h=(\psi_+\psi_-)^2\gamma$. Suppose $a_i=p_{i+}p_{i-}>0$ for the ends used. The two shares are $u_i=p_{i+}G_i/\psi_+$ and $v_i=p_{i-}G_i/\psi_-$. Each end has its own flat metric,

$$
h_i=(u_iv_i)^2h=\lambda_i^2\gamma,\qquad
\lambda_i=a_iG_i^2=\frac{a_i}{2(1-x\cdot x_i)} .
$$

Each chart sends its own pole to infinity. The rest data and these blow-ups are already in the papers. What follows is a proposed comparison of their **length factors**.

In coordinates placing two ends at the poles, write $t=\log\tan(\chi/2)$ and $t_c=\tfrac12\log(a_1/a_2)$. Since $\sin\chi=\operatorname{sech}t$ and $d\chi=\sin\chi\,dt$, the unit metric is $\operatorname{sech}^2 t\,(dt^2+d\Omega_2^2)$. Define $b_{12}=\sqrt{a_1 a_2}/2$. The two flat length factors relative to this product chart are

$$
\lambda_1\sin\chi=b_{12}e^{-(t-t_c)},\qquad
\lambda_2\sin\chi=b_{12}e^{t-t_c}.
$$

Their relative magnification is reciprocal. There are now two especially simple comparisons.

**Retain the whole relative direction.** Require invariance under opposite magnifications $(l_1,l_2)\mapsto(e^\beta l_1,e^{-\beta}l_2)$ and common degree-one scaling, with $F(l,l)=l$. Applying the magnification that makes the two equal uniquely gives $F=\sqrt{l_1l_2}$. Its metric is

$$
\boxed{h_{\mathrm{cyl}}=\lambda_1\lambda_2\gamma
=b_{12}^2(dt^2+d\Omega_2^2).}
$$

This cylinder has a genuinely curved two-sphere of sectional curvature $1/b_{12}^2$, and zero curvature in a plane containing the axial direction. One can move indefinitely along its axis.

**Combine the inverse scales.** The network paper already keeps inverse conformal scales as components of its transported data. Suppose the selected common scale averages these components linearly, $\lambda_*^{-1}=w/\lambda_1+(1-w)/\lambda_2$, with $0<w<1$. Then

$$
\boxed{
h_*=\ell_*^2\operatorname{sech}^2(t-t_*)(dt^2+d\Omega_2^2),\quad
t_*=t_c+\frac12\log\frac{1-w}{w},\quad
\ell_*=\frac{b_{12}}{2\sqrt{w(1-w)}} .}
$$

Setting $\chi_*=2\arctan(e^{t-t_*})$ gives precisely the round sphere of radius $\ell_*$. Infinite axial length becomes finite pole-to-pole distance $\pi\ell_*$. Both ends admit smooth point completions. This is a literal mathematical realization of closing the sides. It does not require declaring the curvature of the first metric to have vanished.

The equality $\ell_*=b_{12}$ at $w=1/2$ is important. A large ratio requires small $w(1-w)$. For $\ell_*/b_{12}=10$, the smaller share is about $0.00251$. Using the weights $1/3,2/3$ from the gauge example would give only $1.061$. There is no justification to identify those two kinds of weights. A stationary rule must decide whether the strong hierarchy is available.

**Why these are distinct experiments.** An axial translation of the cylinder is an isometry. The closed sphere has a distinguished largest cross section at $t_*$. This supplies a location for an inertial reference in this restricted sense. It has not selected a timelike congruence, an orientation of every axis, or an inertial law. The sign quotient is taken with the antipode of the selected sphere. Pairing the two new ends as one gravitational event would require the corresponding transport of sources and boundary data. The two ends can already be the two asymptotic descriptions of a single bridge.

### 9.2 A third answer from the actual Einstein–Maxwell initial data

For exactly two ends in these coordinates, $m+q=p_{1+}p_{2-}$, $m-q=p_{2+}p_{1-}$, and $2b_{12}=\sqrt{m^2-q^2}$ in geometrized units. The physical metric at the moment of rest uses the product of the two sums, rather than either comparison in §9.1. An explicit multiplication gives

$$
h=r_{\mathrm{area}}(t)^2(dt^2+d\Omega_2^2),\qquad
r_{\mathrm{area}}(t)=m+2b_{12}\cosh(t-t_c).
$$

The narrowest sphere has radius $m+\sqrt{m^2-q^2}$. The electric scalar of the network satisfies

$$
\Phi_{\mathrm{net}}(t)=\ln\frac{p_{1+}+p_{2+}e^t}{p_{1-}+p_{2-}e^t},\qquad
\frac{d\Phi_{\mathrm{net}}}{dt}=-\frac{q}{r_{\mathrm{area}}(t)}.
$$

Dividing by the physical length factor gives an orthonormal electric field of magnitude $|q|/r_{\mathrm{area}}^2$ in the network normalization. This potential is the initial-data electric scalar. It need not equal the stationary four-potential component. There is no conflict with §5.2. The round leaf with uniform compensation and the two-ended throat have different metrics, sources and boundary conditions.

| Use of the same two end data | Radius of the two-sphere at position $t$ |
|---|---|
| Opposite magnifications cancel in the product | $b_{12}$ |
| Inverse length scales close into a shared sphere | $\ell_*\operatorname{sech}(t-t_*)$ |
| Einstein–Maxwell initial data with both ends | $m+2b_{12}\cosh(t-t_c)$ |

The initial-data metric is the one already certified by the constraints. The closed metric is a proposed **background selection**. Substituting it for the physical metric without re-solving the constraints would be incorrect. At exact extremality a weight product vanishes, and the two-flat-end derivation must be replaced by its appropriate limiting geometry.

There is a second route to a cylindrical region that uses the physical initial data directly. Write $\delta=\sqrt{m^2-q^2}$. For $\delta\ll m$, the region $\delta\cosh(t-t_c)\leq\varepsilon m$ has radius between $m$ and $(1+\varepsilon)m$ and coordinate length $2\operatorname{arcosh}(\varepsilon m/\delta)$. This length grows without bound in the near-extremal limit. The physical throat approaches a cylinder of radius $m$, while the geometric-mean radius $b_{12}=\delta/2$ shrinks. Confusing them would reverse an important scale inference. For any fixed nonextremal data the ends flare out again.

### 9.3 Several centrades give a candidate radius directly from the table

For normalized positive weights on regular ends the same prescription gives

$$
\lambda_*^{-1}=A-\mathbf B\cdot x,\quad
A=2\sum_i w_i/a_i,\quad \mathbf B=2\sum_i w_ix_i/a_i .
$$

If at least two distinct ends participate then $A>|\mathbf B|$. On the unit sphere a linear function $l=\mathbf B\cdot x$ satisfies $\nabla^2 l=-l\gamma$ as a Hessian and $|\nabla l|^2=|\mathbf B|^2-l^2$. Thus the conformally rescaled Ricci tensor has zero trace-free part, and the scalar curvature is $6(A^2-|\mathbf B|^2)$. In three dimensions the sectional curvature is constant. Using $M_{ij}=2G(x_i,x_j)p_{i+}p_{j-}$ gives

$$
\boxed{\frac{1}{\ell_*^2}
=A^2-|\mathbf B|^2
=16\sum_{i<j}\frac{w_iw_j}{M_{ij}M_{ji}}
=4\sum_{i<j}\frac{w_iw_j}{b_{ij}^2},\quad
b_{ij}=\tfrac12\sqrt{M_{ij}M_{ji}}.}
$$

One end alone gives a flat punctured chart. Several give a closed round representative. The normalized future vector $(A,\mathbf B)/\sqrt{A^2-|\mathbf B|^2}$ selects a conformal rest frame, up to rotations. In that frame the weighted dipole vanishes. This is a real conformal construction. It need not equal the narrower family of complex reference moves in I.45. A derivation that they agree would be valuable.

The weights are still free. A sharp constraint follows anyway. Every contributing pair obeys $b_{ij}/\ell_*\ge2\sqrt{w_iw_j}$. A tiny cylinder coupled with two large independent weights would collapse the proposed radius. For many tiny cylinders, the **sum** matters. If all $b_{ij}\le b_{\max}$ then $\ell_*\le b_{\max}/\sqrt{2(1-\sum_iw_i^2)}$. And the $M_{ij}$ here already use gravitational lengths. This does not determine Newton’s constant. A prescription that produces a microscopic radius for observed masses would fail the galaxy test regardless of the elegance of its closure.

### 9.4 Quarks and a short-range channel on the same cylinder

Entries 130, 678, 680 and 999 distinguish a particle readable on a single branch from one requiring a combination. There is a precise toy mechanism worth testing. On $\mathbb R_s\times S_b^2$, $s=b_{12}t$, $b=b_{12}$, put a flux field with energy $\int |E|^2/2$. Opposite charges of flux $\pm q$ separated by cylinder length $d$ require net flux $q$ through every intermediate cross section. With area $A_c=4\pi b^2$, Cauchy–Schwarz implies

$$
E_{\mathrm{between}}\ge\frac{q^2}{2A_c}d=\frac{q^2}{8\pi b^2}d.
$$

Uniformly spread end charges saturate the bound. A single charge with uncompensated flux continuing to infinity has infinite energy in this idealization. This is a fixed-flux experiment. It complements §1.2, which fixed a mismatch and obtained an inverse compliance.

For point charges the Green kernel for positive axial separation, up to the additive constant of its zero mode, is

$$
G_{\mathrm{cyl}}(d,\gamma)=
-\frac{|d|}{8\pi b^2}
+\sum_{j=1}^{\infty}\frac{2j+1}{8\pi b^2\mu_j}
P_j(\cos\gamma)e^{-\mu_j|d|},\qquad
\mu_j=\frac{\sqrt{j(j+1)}}b.
$$

Here $\gamma$ is the angle between the points on the cross section, and the formula also allows different angular directions. Expand in spherical harmonics and solve $(-\partial_s^2+\mu_j^2)G_j=\delta(s)$. For opposite charges use $V=-q^2G$ after dropping separation-independent self energies. At $\gamma=0$ the force magnitude is

$$
\frac{dV}{dd}=\frac{q^2}{8\pi b^2}
\sum_{j=0}^{\infty}(2j+1)e^{-\sqrt{j(j+1)}d/b}.
$$

At $d\ll b$ the sum is asymptotic to $2b^2/d^2$ from its leading integral, giving Coulomb behavior. At $d\gg b$ only $j=0$ remains, giving constant tension. If an internal comparison is required to have **zero transverse mean**, that entire constant-flux sector is absent. Its first possible mode instead decays as $e^{-\sqrt2 d/b}$. Thus one cylinder permits both a linear energy and a short-range response, depending on which transverse comparisons a source can excite. This one-dimensional exponential differs from the three-dimensional Yukawa Green function. Deriving a physical weak mass or a short-range three-dimensional response from it would require a map to the selected base.

**A severe scale check.** Near the widest part of the closed sphere, $d_{\mathrm{cyl}}\simeq(b/\ell_*)d_{\mathrm{round}}$ for motion along the same coordinate $t$. Hence $d_{\mathrm{cyl}}/b\simeq d_{\mathrm{round}}/\ell_*$. Making $b$ microscopic alone does not move the crossover to microscopic separations in the galaxy chart. The straight identification of the coordinates fails the intended separation of scales. A microscopic tube could instead describe an internal comparison between two nearby records. The theory must supply how its length changes with their ordinary separation. Choosing that conversion merely to fit confinement would hide the difficulty.

**Color needs more structure.** For a proposed three-component internal index, averaging over a common central phase of order three gives $(1+\omega^{n_q-n_{\bar q}}+\omega^{2(n_q-n_{\bar q})})/3$ with $\omega=e^{2\pi i/3}$. It rejects a single fundamental and keeps a quark–antiquark pair or three quarks. It also keeps nonsinglets of zero triality. Full singlet projection needs the color group and a rule for comparing colors across the intervening links. The active Hermitian form has signature $(2,1)$, which gives no automatic compact $SU(3)$ gauge dynamics. A tube carrying ordinary electromagnetism would confine electrons as well. The missing selection rule is why a color flux samples this longitudinal mode while ordinary electric flux spreads on the closed leaf. Dynamical quarks also allow [string breaking in QCD](https://arxiv.org/abs/1902.04006). An indefinitely growing unscreened potential cannot be the full answer.

## 10. What I would put into the papers

1. **Paper I or its mathematical appendix.** Give the four-comparison reconstruction of the connection together with the one-reference restriction. Include the common projection as a proposed extension.
2. **Network paper.** Put the two reciprocal flat scales, the exact cylinder, the round metric and the actual Einstein–Maxwell throat in a single proposition. Identify the inverse-scale averaging rule as a hypothesis. The radius formula from the table is the strongest immediate consistency check.
3. **Paper II.** Present the alternative photon decomposition, the choice between ray and lift alignment and the conditional mass matrix. Keep the explicit Maxwell sector. State separately what supplies the field kinetic term.
4. **Research notes.** Keep the warped return, directional weak kernel and flux-cylinder trial as models until a common selection action identifies the comparison radius, physical ruler and source couplings. The central unsolved problem is to determine those identifications without fitting a separate map to every particle.

The interactive companion compares the three geometries, the return, and the two possible weak responses. Its controls are independent dimensionless illustrations. The numerical companion checks the local transport, response harmonics, disk construction, curvature components, projective kernels, return map, and network identities. The mathematical tests exercise the postulates. They cannot determine whether nature selects them.

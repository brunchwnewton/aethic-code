# R1523 review | What can gravity reconstruct from the two lanes?

**For the author and Claude, 1 January 2027.** I reviewed the uploaded R1523 package against R1522. Sections 1–3 and 8–10 address the manuscripts. Sections 4–7 develop a proposed answer to the first open question in `records/R1523/what_gravity_counts_of_light.md`. I would circulate those sections as a research note for independent checking before adding a theorem to the series.

## 1. Editorial verdict

Keep the two photon pairs near the front of the network argument. They give the reader a reason to care what data a reference forgets. One can hold the entire comparison kernel fixed at one view, keep the same round initial leaf and the same constants, and reverse the sign of the initial acceleration of its shape. The example separates a choice of reference from a determination of stress.

The charged pair gives the converse lesson. Opposite fields can have identical stresses. In the two examples, different matter information can be invisible to Einstein's equation, and information invisible to a particular reference can still affect Einstein's equation. That combination is more informative than the broad claim that different records always have different geometries.

| Item | Recommendation |
|---|---|
| Network, “What gravity counts of light” | Keep the result. Specify how the integrated current is identified with the quantum rotation generators. Give the short proof in §2. |
| Network, “One lane or two” | Correct a spectral overstatement. The constant spinor can be beaten by a different mode on a squashed sphere. See §3. |
| Network, “Electrons”, and Paper II after the pair solution | Distinguish the nearby static solution from actual evolution after measurement. Give the marker bound an operational meaning. |
| Paper I, “Three events” and Prop. 38 | Add the exact relation between the angle and the inverse-square amplitude. It contains a step-count sign. Fix tests K1 and K3. |
| Records, “Why they are small” | Keep the response identity. Specify a common rescaling of the full heavy block, at a positive simple mass. |
| New work | One helicity on a round sphere, every level separately, followed by an explicit description of what different levels can still hide. A single extra spatial moment closes the gap in a specified sense. |

I would keep the pocket guide short. One sentence is enough. **Two pairs of photons can have the same weight for a reference and push the same initially round space in opposite directions.** Explain that the comparison is made at one view.

## 2. What the two pairs prove

Let $J_v$ be the spin-one component about a unit direction $v$, in units of $\hbar$. In the lowest sector of one helicity write $A=|0,0\rangle$ and $B=(|+,-\rangle+|-,+\rangle)/\sqrt2$. Use a normalized one-particle reduced density matrix, so that $\langle J_v^2\rangle$ means the **mean squared component per photon**. It is neither the spin Casimir nor the square of the sum.

| Quantity at the common axis | A | B |
|---|---:|---:|
| Reference weight at this view | $2+2=4$ | $3+1=4$ |
| Total axial spin | 0 | 0 |
| Mean $J_v^2$ per photon | 0 | 1 |
| $P_\parallel/\rho$ | $-1$ | $+1$ |
| $P_\perp/\rho$ for either transverse axis | 1 | 0 |
| Boosted energy density divided by $\rho$ | 1 | $\cosh 2y$ |
| $\ell^2\ddot u$ | $-1$ | $1/2$ |
| $\ell^2\ddot s$, with $s=e^{3u}$ | $-3$ | $3/2$ |

The axial pressures follow from $P_{vv}/\rho=2\langle J_v^2\rangle-1$. For the geometry, subtract the transverse Einstein equation from the parallel one at the initial round instant. With the paper's normalization $8\pi G\rho\ell^2=3/2$,

$$
3\ell^2\ddot u=\tfrac32(P_\parallel-P_\perp)/\rho,\qquad
\ell^2\ddot u=\tfrac32\langle J_v^2\rangle-1 .
$$

This uses the homogeneous axially symmetric ansatz, zero initial velocities and the stated constants. The isotropic pair has $\langle J_v^2\rangle=2/3$ and gives zero. A momentum-carrying one-photon test state supplies matrix elements of the matter law. The closed Einstein initial-value problem would also require the momentum constraint.

**Where the assumptions enter.** In a fixed field description, the complex vector $F=E+iB$ already supplies a spin-one space. A boost along $v$ gives the exponential moment $\rho\langle e^{-2yJ_v}\rangle$. With physical flux $q_v=T^{0v}$ in an orthonormal frame of signature $(-+++)$, the cross term is $-2q_v\sinh y\cosh y$. Use $q_v$ to avoid an index sign ambiguity. This calculation checks the Maxwell identity. It cannot by itself show that a quantum weight furnishes a local stress.

For the converse assume an affine map of one-particle density matrices into symmetric stresses, isometry covariance, dominant energy for every state and observer, and equality of the stress integrals with the assigned energy and circle charges. The last assumption is essential. A generator turning a wave and a spatial integral of energy current are different mathematical objects until a matching law connects them.

**A short proof without an independent trace assumption for light.** The highest state along any axis saturates the energy bound. In the lowest homogeneous modes its flux is null. A linear map carrying the future cone into itself, taking an interior point to a nonzero extreme ray, has its image in that ray's span. Indeed the images of $t+\epsilon w$ and $t-\epsilon w$ are causal and sum to twice the null image of $t$. Both are on that ray, for every $w$. Apply this to $-T^\mu{}_\nu$. Symmetry forces $T^{\mu\nu}=\rho k^\mu k^\nu$ with $k=(1,v)$. If the image vanishes the same argument gives zero stress.

The spin-one coherent projectors for all axes span the matrices on the triplet. The unique extension from the null states is

$$
q_i=\rho\langle J_i\rangle,\qquad
P_{ij}=\rho\langle J_iJ_j+J_jJ_i-\delta_{ij}I\rangle .
$$

These expressions take values $\rho n_i,\rho n_i n_j$ on the coherent state along $n$. Tracelessness follows. For spin one half, the absence of a rank-two spin moment makes the homogeneous spatial pressure isotropic. The numerical pressure $\rho/3$ still uses tracelessness. Vanishing rest mass alone is too broad a premise.

**The spin-two test.** On the assigned helicity tower the energy is $(d+s+1)/\ell$ and the largest matched charge along the appropriate unit circle field is $(d+2s)/\ell$, in $\hbar=c=1$ units. For any such unit field $X$,

$$
\left|\int q\cdot X\,dV\right|\leq\int|q|\,dV\leq\int\rho\,dV .
$$

Thus $s>1$ contradicts this set of hypotheses. No spatial homogeneity is needed. At $s=1$ equality is the key to §4. For spin two this result excludes a positive causal local stress realizing the particular generators. It leaves room for other notions of gravitational energy, including quasilocal or effective descriptions. The [Weinberg–Witten theorem](https://doi.org/10.1016/0370-2693(80)90212-9) uses Lorentz-covariant matrix elements and Poincaré massless states. The compact-leaf inequality has different premises. Cite the resemblance and keep the arguments separate.

## 3. A correction that survives all the existing checks

The R1523 note §4 is more precise than `active_network.tex` at “One lane or two”. D1–D3 compute the scalar curvature, a spinor **constant in the lane**, and the frequencies of invariant one-forms. They do not order the entire spectrum.

Take the lifted sphere with lengths $(1,1,t)$ and the sign convention giving the constant mode positive energy. Then

$$
\beta=\operatorname{diag}(2/t,2/t,2t),\qquad
\lambda_{\rm const}=\tfrac14\operatorname{tr}\beta=t^{-1}+t/2.
$$

On the first nonconstant spinor block the operator is

$$
D_1=\lambda_{\rm const} I+
\sigma_1\otimes\sigma_1+\sigma_2\otimes\sigma_2+
t^{-1}\sigma_3\otimes\sigma_3 .
$$

Its eigenvalues are $t/2+2/t$ twice and $t/2\pm2$. At $t=1/3$ there is a positive eigenvalue $13/6$, below $19/6$ for the constant spinor. The curvature $8-2t^2$ is positive. Rescaling to fixed volume preserves this ordering. The example is on the lifts. An imposed spin structure on the event quotient filters by parity, and the two blocks here have opposite parity. Do not extend the counterexample to a fixed parity sector.

Also $\operatorname{tr}\beta=4e^{-2u}+2e^{4u}$ for the volume-preserving lengths $(e^{-u},e^{-u},e^{2u})$. Its first derivative vanishes at the round point. It generally differs from zero elsewhere. The useful conclusion is that the constant massless spinor has zero first-order coupling to this shape change **at the round point**. Background for the spectral distinction is Kling and Schueth, [On the Dirac spectrum of homogeneous 3-spheres](https://arxiv.org/abs/2204.12990). The small matrix above is independently diagonalized in the kit.


## 4. Proposed theorem A | The two lanes determine the stress on each photon level

This is my main suggestion for the next round. The first lane determines the flow. The other lane then determines how much light travels on each of those circles. The proof uses two successive equality cases of positive inequalities.

### 4.1 Domain and hypotheses

Work on the static round $S^3_\ell=SU(2)$ of **lifts**, volume $V=2\pi^2\ell^3$, and use $c=\hbar=1$. Fix one helicity and one nonnegative integer $d$. The one-particle representation and energy are

$$
\mathcal H_d=V_j\otimes V_k,\qquad j=d/2,\quad k=j+1,\qquad
E_d=(d+2)/\ell ,
$$

where $V_j$ has spin $j$ and dimension $2j+1$. Write $L_i,R_i$ for the generators. We import the representation and energy in the same spirit as Paper II, Prop. 34. The proof works on a fixed spacetime before applying Einstein's equation.

For $e_i=-i\sigma_i$, use the group action $q\mapsto a q b^{-1}$. Write the two families of unit Hopf Killing fields as $Y_i=e_i q/\ell$ and $X_i=-q e_i/\ell$. Define $X_n=n_iX_i$ and $v_i(q,n)=Y_i(q)\cdot X_n(q)$. Thus $v=-\operatorname{Ad}_q n$ in these conventions and $|v|=1$. Using the actual vector fields to form $v$ avoids a spurious sign when changing conventions.

Assume the following.

1. The proposed stress is a continuous symmetric tensor field, affine on all normalized density matrices on this level, covariant under both group factors. Extend it homogeneously to unnormalized positive inputs.
2. It satisfies the dominant energy condition for every state. In particular, in the rest frame its physical flux $\mathbf p$ obeys $|\mathbf p|\le\rho$. All-observer causality is used when deducing the pressure.
3. The integrated density and the currents along **both** families of circles give the representation generators,

$$
\int\rho\,dV=E_d,\qquad
\int\mathbf p\cdot X_i\,dV=\frac2\ell\langle R_i\rangle,\qquad
\int\mathbf p\cdot Y_i\,dV=\frac2\ell\langle L_i\rangle .
$$

These are conditions on arbitrary one-particle inputs in the sector. Once only vanishing-total-momentum states are admitted as probes, this argument has less information and must be redone. A one-body additive rule is a further assumption when passing to several photons. The dominant energy condition here is a strong constraint on a one-particle model. It is unsafe to extend it to arbitrary renormalized quantum expectation values.

### 4.2 First equality fixes the flow

Choose any unit left state $a$ and the right coherent state $|k,n\rangle$ of highest magnetic weight about $n$. Then

$$
\int(\rho-\mathbf p\cdot X_n)\,dV= E_d-2k/\ell=0 .
$$

The integrand is nonnegative, so it vanishes everywhere. Hence $\mathbf p=\rho X_n$. The cone argument in §2 now gives

$$
T^{\mu\nu}(q)=\rho(q)\,K^\mu K^\nu,\qquad K=(1,X_n).
$$

At this step an arbitrary spatial density might still seem possible. This is the place where the second lane enters.

### 4.3 Second equality fixes the density

Write $d\mu=dV/V$ and $\rho(q)=(E_d/V)\langle a|F_n(q)|a\rangle$. By positivity and affinity $F_n(q)$ is a positive matrix. By the energy and opposite-lane charges, for all $a$,

$$
\int F_n\,d\mu=I,\qquad
\int v_i F_n\,d\mu=L_i/(j+1).
$$

The operator $jI-v\cdot L$ is positive, and its kernel is exactly the top spin line at $v$. Now

$$
\begin{aligned}
\int\operatorname{tr}[(jI-v\cdot L)F_n]\,d\mu
&=j(2j+1)-\frac{\operatorname{tr}\sum_i L_i^2}{j+1}\\
&=j(2j+1)-\frac{j(j+1)(2j+1)}{j+1}=0 .
\end{aligned}
$$

For two positive matrices $A,B$, $\operatorname{tr}(AB)=\|A^{1/2}B^{1/2}\|_{\rm HS}^2$. Thus the range of $F_n(q)$ lies in the indicated line pointwise. Left translation acts transitively and leaves the right state label fixed, making $\operatorname{tr}F_n$ constant. Its integral is $2j+1$. Consequently

$$
\boxed{\rho(q)=\frac{(d+1)E_d}{V}
     |\langle j,v(q,n)|a\rangle|^2 .}
$$

For $j=0$ this is the homogeneous result. For a left coherent state of axis $b$,

$$
\boxed{\frac{\rho(q)}{E_d/V}=(d+1)
       \left(\frac{1+b\cdot v(q,n)}2\right)^d .}
$$

The first excited profile ranges from zero to twice its spatial mean. The direction $v$ is constant on the integral curves of $X_n$, since $\operatorname{Ad}_{q\exp(-\tau e_n)}n=\operatorname{Ad}_q n$. Those curves are geodesics, and $X_n$ is divergence free. The null stress just constructed is therefore conserved in the static spacetime.

### 4.4 Why this determines every state on the level

For spin $k$ the diagonal coherent expectation, multiplied by $(1+|z|^2)^{2k}$ in a stereographic chart, is a polynomial in $z,\bar z$ with coefficients proportional to all matrix entries. If it vanishes identically every coefficient vanishes. So the right coherent projectors span the Hermitian matrices. The left input $a$ was arbitrary. Tensor products of these projectors determine the entire map by linearity, including its values on entangled inputs. Conservation extends with it.

A check on what has been gained is to drop the opposite-lane condition. A uniform density assigned to every left input, retaining only the right spin and using a positive covariant right-spin readout, can satisfy the first flux bound only if it reproduces the sharp null directions for every coherent state. For the right factor alone this is indeed possible. Realize $V_k$ as $2k$ symmetric spinors, trace to two, and use the spin-one stress in the $X$ frame, uniformly in space. Every coherent input gives pure flow along $X_n$ and its integrated right charge is correct. It gives zero left charge since $\int v\,d\mu=0$. Thus the second matching law does genuine work for $d>0$.

## 5. Existence and the free Maxwell equation

The uniqueness proof would be hollow without a stress satisfying all the hypotheses, including positivity for superposed states. Here is an explicit realization and an independent check of its dynamics.

At the identity the stabilizer acts diagonally. The addition of angular momenta gives $V_j\otimes V_{j+1}=V_1\oplus\cdots\oplus V_{2j+1}$. There is one spin-one summand. Let $C_d$ project onto it using orthonormal rows, $C_d C_d^\dagger=I_3$. Use the right frame for the output and set

$$
B_d(q)=\sqrt{\frac{(d+1)(d+3)}3}\,
 C_d[U_j(q)^\dagger\otimes I],\qquad
W_d(q)=\sqrt{E_d/V}\,B_d(q).
$$

For right weight $k$ along the third axis, only left weight $-j$ can reach total spin one. Its squared projection is $3/(d+3)$, since the partial trace of $C_d^\dagger C_d$ over the left factor is $3I/(2k+1)$. The image lies on the highest spin-one line. Rotating and translating gives exactly §4.3. Thus $N=W_d\varrho W_d^\dagger$ for input density matrix $\varrho$ realizes the local stress by

$$
\rho=\operatorname{tr}N,\qquad p_i=\operatorname{tr}(N S_i),\qquad
P_{ij}=\operatorname{tr}\big[N(\{S_i,S_j\}-\delta_{ij}I)\big],
$$

where $S_i$ act on the triplet. In a Cartesian spin-one basis, a rank-one output is a complex vector $E+iB$. These quadratic forms are the Maxwell stress up to the common normalization. Its flux is causal in each orthonormal frame by $2|E\times B|\le |E|^2+|B|^2$. Positive sums preserve causality. This proves existence without needing a field equation to obtain the original stress formula.

**A further payoff.** The evaluation map reconstructed above already has the right curl. For our oriented frame $[X_i,X_j]=-2\epsilon_{ijk}X_k/\ell$. Hence

$$
(\mathrm{curl}\,f)_a=\epsilon_{aib}X_i f_b+2f_a/\ell .
$$

With $(S_i)_{ab}=-i\epsilon_{iab}$ and $U_j(\exp(t e_i))=\exp(-2it L_i)$, differentiating $U_j(q)^\dagger$ along $X_i$ gives $-2i L_iU_j(q)^\dagger/\ell$. The intertwining equation $S_iC_d=C_d(L_i+R_i)$ implies

$$
\sum_i S_i C_d L_i
=\tfrac12[2+j(j+1)-(j+1)(j+2)] C_d=-j C_d .
$$

Consequently

$$
\mathrm{curl}\,W_d=\frac{2(j+1)}{\ell}W_d,
\qquad \mathrm{div}\,W_d=0 .
$$

The second equality follows by taking the divergence of a curl. With the assigned time evolution $\psi_d(t)=e^{-iE_dt}\psi_d(0)$, the field $F_d=W_d\psi_d(t)$ satisfies $i\partial_t F_d=\mathrm{curl}\,F_d$. Reversing orientation interchanges the helicities.

The standard spherical Maxwell modes and their frequencies are established mathematics. Compare [Lechtenfeld, Electromagnetic knots from de Sitter space, equations (30), (43)–(49)](https://arxiv.org/pdf/2102.13534). The question worth checking for originality is narrower. Given these representations and generator values, how much of the local source can be reconstructed from positivity and two sets of circle comparisons? This is a proposed characterization, with no priority claim.

**What entered the argument.** We used the sphere, helicity representation, energy, time evolution, a local stress with strong positivity, covariance and charge matching. No Maxwell action, electromagnetic coupling, sources, photon statistics, or quantum vacuum follows from these steps. The inequality in §2 gives only $E_d\ge(d+2)/\ell$ for the photon representation. Equality could instead be a minimum-energy postulate, but would still be a postulate.


## 6. Proposed theorem B | Exactly what the level-by-level reconstruction leaves free

Use the same one-helicity states and allow finite superpositions of levels on the lifts. Impose the assumptions on **all** such states. Work at one instant, with time evolution supplied by the stated energy operator when comparing instants. In particular the readout has no additional explicit time dependence. The finite-level domain avoids making assertions about divergent point evaluations of arbitrary infinite-energy states.

**Claim.** In a fixed phase convention, the remaining freedom is a positive semidefinite correlation matrix $C=(c_{de})$ with $c_{dd}=1$. For a pure state $\psi=\oplus_d\psi_d$ write $f_d=W_d(q)\psi_d$. Then the allowed stresses are obtained by using in §5

$$
N(q)=\sum_{d,e}c_{de}\, f_e f_d^\dagger .
$$

Here the energy cross term with bra $d$ and ket $e$ has coefficient $c_{de}$. In the following proof $C_d$ still denotes the spin projection of §5, distinct from this scalar correlation matrix.

1. **Energy.** At a point, the diagonal operator blocks for energy are $W_d^\dagger W_d$. Positivity on superpositions implies that every vector in a diagonal kernel is killed by all corresponding cross blocks, by the two-by-two Cauchy inequality. Thus each cross block factors as $W_d^\dagger A_{de}W_e$. At the identity the two range spaces are irreducible spin-one triplets of the same diagonal stabilizer. Covariance of scalar energy forces $A_{de}=c_{de}I$ by Schur's lemma. Transitivity gives the same constants everywhere. Surjectivity onto the triplets implies $C\succeq0$. Its diagonal is one.
2. **Flux and pressure.** A state with zero rest-frame energy has zero stress by the cone argument. All boosted energy quadratic forms are positive, so the same Cauchy argument factors every component through the individual triplet spaces. In the triplet coordinates put the same spin-one coherent vector of axis $n$ in any two slots, allowing arbitrary complex coefficients. The positive quadratic form $\rho-\mathbf p\cdot n$ vanishes on each slot and hence on their span. The stress on that span is null in direction $n$. Polarize in the coefficients of the slots and use completeness of spin-one coherent projectors. Each cross component must be $c_{de}$ times the corresponding spin-one quadratic form.
3. **Converse.** Write $c_{de}=\langle m_d|m_e\rangle$ for unit auxiliary vectors. The stress is a sum, over their components, of ordinary complex-vector stresses of superposed waves. It is causal, covariant and conserved. Integrated energy has no cross terms by inequivalence of levels. Integrated circle charges also have none, since a $(1,0)$ or $(0,1)$ tensor leaves one spin unchanged while changing $d$ changes both. Thus the matched global quantities are unchanged.

This class includes both a coherent sum ($c_{de}=1$) and complete loss of coherence between levels ($c_{de}=\delta_{de}$). They disagree locally. The auxiliary vectors are a mathematical realization. Treating them as actual records requires a further physical law.

There is also a compact local criterion. On $N$ included levels the energy form has rank $3\operatorname{rank}C$, since the direct sum of the $W_d$ is onto the $N$ triplets. If the local readout has just three complex components in total, then $C$ has rank one. Its phases can be absorbed into the conventions for each $W_d$. This criterion is attractive, but assuming the three-component readout from the start would build in an important part of the desired conclusion.

## 7. Three ways of asking for the missing coherence

### 7.1 One displaced reference and one number

The most direct test in the language of the papers uses the $K_3$ photon of Paper II. Fix the common axis and choose the phases of states $|d\rangle$ so that

$$
W_d(q)|d\rangle=\sqrt{\frac{(d+1)(d+2)}{\ell V}}\,z_1^d\,e_+,
$$

where $e_+$ is the local spin-one circular vector and $z_1$ is an aligned unit-sphere complex coordinate, conjugated if necessary for the orientation. This is the extremal product of §4, evaluated using the symmetric-power representation of $SU(2)$. Its norm check is $\int |z_1|^{2d}d\mu=1/(d+1)$.

For $0<r<1$, the normalized coherent state with the kernel's binomial coefficients is

$$
|\psi_r\rangle=\sum_{d\ge0}a_d|d\rangle,\qquad
a_d=(1-r^2)^{3/2}\sqrt{\binom{d+2}{2}}\,r^d .
$$

Here $r$ is displacement in the reference ball, not the physical radius $\ell$. These sums converge absolutely for the observables below. Define the dimensionless integrated energy $H_r=\ell\int\rho\,dV$ and complex moments $M_h=\ell\int z_1^h\rho\,dV$. Phase integration keeps only levels separated by $h$. Directly,

$$
H_r=\frac{2+r^2}{1-r^2},\qquad
M_h=r^h\sum_{d\ge0}a_d^2(d+h+2)c_{d+h,d}.
$$

Indeed the relevant off-diagonal integrated matrix element before multiplying by the $a$'s is

$$
\frac{\sqrt{(d+1)(d+2)(d+h+1)(d+h+2)}}{d+h+1}.
$$

Thus $|M_h|\le r^h(H_r+h)$. For the spatial centroid along the known displacement,

$$
\boxed{\frac{\int\operatorname{Re} z_1\,\rho\,dV}{\int\rho\,dV}
 \ \le\ \frac{3r}{2+r^2}.}
$$

The inequality is sharp. **Equality at one single nonzero $r$ for this oriented centroid forces every $c_{d+1,d}=1$.** All summands have positive weights and each real overlap is at most one. Unit vectors with overlap one coincide. The entire matrix is then coherent, and summing the amplitudes gives

$$
\boxed{\rho_r(q)=\frac{2}{\ell V}\frac{(1-r^2)^3}{|1-rz_1|^6}.}
$$

The extra demand is that the local source attains the prescribed first moment on this one probe. The fixed-level proof does not demand that. If only the magnitude saturates, all adjacent phases are equal, corresponding to a common phase rotation of the axis. A finite-precision measurement only bounds a weighted defect and is insensitive to sufficiently high levels.

### 7.2 What if gravity sees events and loses the sign?

This is central to the author's original concern. The first moment $z_1$ is **odd under $q\mapsto-q$**. It is unavailable to an observer given only $\mathbb{RP}^3$ with no choice of lift. The even second moment is available, and obeys

$$
\boxed{\frac{\int\operatorname{Re}(z_1^2)\rho\,dV}{\int\rho\,dV}
       \ \le\ \frac{r^2(4-r^2)}{2+r^2}.}
$$

This formula uses the pushforward of the full $K_3$ probe, retaining both parity sectors and summing over antipodes. A theory restricting states to a single parity from the beginning must renormalize its coefficients separately.

Equality aligns $m_{d+2}=m_d$ for every $d$. The even levels now share one vector and the odd levels another. Their mutual overlap remains arbitrary. Every even test of the stress loses that overlap because $W_d(-q)=(-1)^dW_d(q)$ in the lane frame. Thus the quadrupole condition fixes everything about this cross-level rule that the antipodal quotient can measure. The dipole condition would also fix information on the lifts.

For example, set the two marker vectors equal, opposite, or orthogonal. The energy profile upstairs is respectively $\rho_r(q)$, $\rho_r(-q)$, or their half-sum. All three agree pointwise after averaging over antipodes. The two solid curves in `photon-stress.pdf` are the first two cases and the dashed curve is the third. This is a distinct example from opposite Maxwell fields yielding identical stress already on the lifts.

**A connection to the extra direction.** If the two parity sectors are tagged by pure markers with overlap $c$, their two-state comparison has the length $L=\pi\sqrt{1-|c|^2}$ using the geometric rule of I.39(e) on that two-alternative family. Choose a real, aligned overlap. Then the surviving dipole is $c$ times its coherent value. The squared dipole fraction plus $(L/\pi)^2$ is one. Both the assignment of these markers and the use of that comparison metric are additional assumptions. A geometry obtained only from the even stress would be blind to this change. This gives a precise target for a localization theory, and a reason to separate information lost by gravity from information lost by every measurement.

### 7.3 An alternative condition from conformal comparisons

For a more structural test, let $\widehat H$ have eigenvalues $d+2$ and set $D_a=\ell\int x_a T^{00}\,dV$, where $x_a$ are the four real embedding coordinates of the unit sphere. These operators act on the one-photon space. Ask whether the integrated stress realizes the conformal time comparisons, in addition to the rotations.

On the unit cylinder the vector fields $\xi_a=x_a\cos t\,\partial_t+\sin t\,\nabla x_a$ are conformal Killing fields, since $\nabla_i\nabla_j x_a=-x_a g_{ij}$. At $t=0$ they are pure lapse. Their bracket $[\xi_a,[\partial_t,\xi_a]]=-\partial_t$ uses $x_a^2+|\nabla x_a|^2=1$. An anomaly-free implementation of the charge algebra with the stated normalization motivates the additional sum rule

$$
\sum_{a=1}^4[D_a,[\widehat H,D_a]]=4\widehat H .
$$

This is an **extra generator matching condition**. Conservation of a traceless stress gives conserved conformal charges and does not alone prove their operator algebra.

The vector representation $(1/2,1/2)$ takes a level only to its neighbors in this tower. Each transition has multiplicity one. To see its normalization, bundle the four real coordinates into the four entries of the unit quaternion matrix. The squared norms of those entries sum to twice the squared norm of the real four-vector. In symmetric powers the unique increasing tensor is proportional to creation of one spinor index in each factor. The extremal element from §7.1 with $h=1$ is $\sqrt{(d+1)(d+3)}$ before multiplying by its overlap. That is exactly the product of the two creation coefficients, fixing the proportionality up to phases. Summing the creation norms over the two indices on each side gives $(d+2)(d+4)$, and summing annihilation norms gives $d(d+2)$. Divide by two for real components. Hence for any unit vector in level $d$, putting $b_d=|c_{d+1,d}|^2$,

$$
\sum_a\|D_a^+\psi\|^2=\tfrac12(d+2)(d+4)b_d,\qquad
\sum_a\|D_a^-\psi\|^2=\tfrac12 d(d+2)b_{d-1}.
$$

Testing the double commutator on one level gives $(d+4)b_d-d b_{d-1}=4$. Start at zero to get $b_d=1$ for every level. This fixes the coherent sum up to level phases.

Even a single weighted trace equality suffices mathematically. For $0<t<1$, if $\mathcal D=4\widehat H-\sum_a[D_a,[\widehat H,D_a]]$, then shifting the lower-level sum with multiplicities $(d+1)(d+3)$ gives

$$
\operatorname{Tr}(t^{\widehat H}\mathcal D)
=(1-t)\sum_{d\ge0} t^{d+2}(d+1)(d+2)(d+3)(d+4)(1-b_d)\ge0 .
$$

This is a one-particle trace. Saturation for one $t$ fixes every neighboring modulus. An identification with a physical thermal selection law would need an independent justification. There is no such inference from the word “Boltzmannian” alone.

All four $D_a$ are odd. Even though the double commutator is even, it passes through intermediate lift information. Do not silently import it into an event-only theory. My first choice for the next paper is the second moment in §7.2. It asks exactly the question that the gravity quotient can answer.


## 8. Paper I | The actual phase of the route

On page 23 I would keep the geometric increment and show one more identity. It makes the distinction between the proposed worldline action and the actual amplitude precise.

### 8.1 The sign of a retained step

Use Paper I's $Z_i=(z_i,e^{-it_i})$, $h_{ij}=\langle Z_i,Z_j\rangle$, $\beta=t_j-t_i$ and $\Theta_{ij}=\arg(-ih_{ij})$. With damping removed and away from singularities, Prop. 38 gives

$$
1-\zeta=-e^{-i\beta}\overline{h_{ij}},
\qquad
A_{ji}=(1-\zeta)^{-2}
=-\frac{e^{2i(\beta+\Theta_{ij})}}{|h_{ij}|^2}.
$$

For a single retained stop the exact complex ratio is therefore

$$
\boxed{\frac{A_{32}A_{21}}{A_{31}}
=-\frac{|h_{13}|^2}{|h_{12}|^2|h_{23}|^2}\, e^{2ib_{123}} .}
$$

For two routes with the same endpoints and dates, their relative step-product phase is $2\Delta\sum\Theta+\pi\Delta N$ modulo $2\pi$, where $N$ counts steps. At equal slicing the sign cancels. A wait split at a fixed intermediate place has $b=0$ and a minus sign in the ratio. An **unreported** stop drops out after the intermediate amplitude is integrated as in Prop. 38, with the specified regularization. A fixed retained point and an integrated unreported stop are different operations.

This does not defeat a phase-circle description. It tells us which phase and which convention the inverse-square kernel actually implements. For real $k$, $k\Theta$ needs a continuous lift or another branch prescription. A single-valued character of the ordinary phase circle has integral weight. The infinitesimal expression is homogeneous of degree one in the increments but generally nonlinear in the direction, so avoid calling it a one-form on the base.

The R1523 record §7.1 says the routes all have one size. Prop. 38 supplies the log magnitude $-2\log|h_{ij}|$ per step and route strengths elsewhere may differ too. This log magnitude has not been identified with a historical $dr/r$. That is the accurate stopping point. Nor does the identity supply a general massive path measure or fix the numerical value of $\hbar$.

### 8.2 The test that passed for the wrong reason

The original K1 uses the angle formula and sidesteps the available event vectors. Both `Zv` and `ev3` used the opposite sign of the time exponential from Paper I. K3 then folded the angle modulo $\pi$ and took an absolute value. A wait of $\pi$ passed as zero. For the supplied off-axis example, the old raw choice gives about 2.95504 radians and the folded result about 0.18655. The paper's choice gives **0.1270203481 radians**. These disagree even after allowing a multiple of $\pi$.

The kit's `strict_K.patch` changes the two time signs, verifies the event-vector phase against the directional formula for each K1 step, tests K3 on the full circle, and adds the retained-stop sign check. The revised script passes **32/32**. The material point is the stronger test. The original paper's displayed time convention can remain as printed.

### 8.3 An exact answer for the free massive route on a curved leaf

Here is a proposal that stays closer to the author's original two-route question. It assumes the free proper-time action already established conditionally in Paper I. Set $c=1$ and work inside a normal timelike region of the initial event $A$. Let $\tau_A(x)$ be elapsed proper time on the direct maximizing geodesic and $U=-\nabla\tau_A$ its unit future tangent at $x$. For a piecewise smooth future-timelike comparison path $\gamma$ with velocity $u$ and rapidity $\eta$ relative to $U$,

$$
\frac{d\tau_A}{d\tau}=-g(U,u)=\cosh\eta .
$$

Integration with $S=-m\int d\tau$ gives

$$
\boxed{S[\gamma]-S_{\rm direct}
=m\int_\gamma(\cosh\eta-1)\,d\tau .}
$$

On the static spherical leaf $\tau_A(x)=\sqrt{(t-t_A)^2-\ell^2\chi(A,x)^2}$. For $\chi_{AB}<\beta_{AB}<2\pi-\chi_{AB}$ with time in radius units, a causal route through the spatial antipode of $A$ is too long. The endpoint limit at $A$ is understood. Do not extend the formula across general cut loci without choosing a branch.

Two histories with the same determinate ends therefore compare by the difference of **two nonnegative integrals**, each measuring departure from the direct free-fall flow selected by the same initial event. In the flat $0.6c$ out-and-back example the excess is $0.2mT$. In a curved test with $0\le t\le1$, $\chi=.4t+.12t(1-t)$ and $\phi=.6t$ on a unit great two-sphere, the direct and actual proper times are $0.9165151390$ and $0.9017824440$. Independent integration gives the excess per mass $0.0147326950$.

This identifies a precise comparison whose difference can enter the cosine. It is only for fixed-background timelike paths. The path-sum measure, interactions, null paths and the identification of the common initial event when two geometries differ remain separate issues.

## 9. What a recorded spin changes

### 9.1 Three operations to keep apart

For a fixed linear response $J\mapsto F[J]$ and the two equal alternatives $J,-J$, the field of the mean current vanishes while

$$
\tfrac12(T[F]+T[-F])=T[F].
$$

The common electromagnetic stress permits the same geometry for the two signs when the remaining total source, initial and boundary data also coincide. It alone cannot establish equality of the full spacetimes if the recorder or free gravitational data differ. A rotational singlet retains spin correlations and has unpolarized one-body marginals. “Neither has a direction of spin” should mean no individually preferred direction in those marginals.

For two pure marker states $|a\rangle,|b\rangle$ of overlap magnitude $s$, prior $p$ with $0<p<1$, and a POVM with outcome likelihoods $a_r,b_r$, put $q_r=pa_r+(1-p)b_r$ and $p_r=pa_r/q_r$. Omit zero-probability outcomes. The law of total variance gives

$$
1-\frac{\operatorname{Var}(p_r)}{p(1-p)}
=\sum_r\frac{a_r b_r}{q_r}
\ \ge\ \left(\sum_r\sqrt{a_r b_r}\right)^2\ \ge\ s^2 .
$$

The first inequality is Cauchy–Schwarz, and the second follows by applying it inside each POVM effect and then using the triangle inequality. The positive and negative eigenspaces of $p|a\rangle\langle a|-(1-p)|b\rangle\langle b|$ attain equality. On the two-dimensional span, the two posterior biases $2p_r-1$ have equal absolute value $\sqrt{1-4p(1-p)s^2}$ for nontrivial outcomes. Identical or orthogonal markers follow by continuity.

For opposite currents at equal priors, the conditional mean field is $(2p_r-1)F$. Its largest **average reconstructed energy fraction** is $1-s^2=(L/\pi)^2$. The mean of actual quadratic branch energies stays the same in this model. The reading produces information, and the identity does not say that measuring a marker supplies the field's physical energy.

For the photon singlet decomposition with $p_A=1/3$, the conditional dimensionless acceleration is $1/2-3p_r/2$ in the one-body model. Its mean is zero and its maximal variance is $\tfrac12(1-s^2)$. This is a useful bridge to I.39(e). It depends on the stress having no off-diagonal element between these two number states and on neglecting the recorder's own stress.

### 9.2 A small but important dynamical qualification

For $w=\alpha/\pi$ and $x$ the squared length ratio, the homogeneous static solution in §5.3 of the round record obeys $x(1-x)(4+x)=2w(2-x)$. Near the round solution, $\sqrt x=1-w/5+O(w^2)$. The same calculation shifts $G\Lambda$ by a relative $w/3+O(w^2)$. Thus at fixed constants a recording cannot simply transfer the unrecorded static solution into this new nearby static solution. The coefficient belongs to a comparison of equilibria. The optional edit in the network paper makes that visible.

The internal note should distinguish an instant of rest from a static solution. In the same reduced energy model, let the free equilibrium radius be one, and consider round initial geometry with radius $a$, zero extrinsic curvature, vanishing total flux and no additional recorder stress. The supplied potential energy on the round slice is $(3-w)/a$. Thus the Hamiltonian constraint alone at the old constants is

$$
3/a^2=3/2+(3/2)(1-w/3)/a^4,\quad
(a^2-1)^2=w/3 .
$$

For the script's $\alpha$ this gives $a=0.985989$ or $1.013817$. These are possible time-symmetric geometric initial sizes at the level of this constraint. They do not solve the static spatial equations. At $a=1$ a sudden substitution of the new energy would fail the constraint. This is a concrete place to specify what energy the recorder or radiation exchanges with the pair. It is not a model of the transition.

I have left the disputed external spinor-paper interpretation out of the suggested manuscript changes. A numerical check of a transcription cannot settle how the published action was normalized.

### 9.3 The neutrino response

For a complex symmetric seesaw matrix $\mathcal M=\begin{pmatrix}0&D\\ D^T&M\end{pmatrix}$ and normalized Takagi column $(x,y)$ of simple positive mass $m$, set $w=\|y\|^2$. The equations imply $x^TDy=m(1-w)$ and $y^TMy=m(2w-1)$. Singular-value differentiation at fixed $D$ under $M\mapsto e^\lambda M$ therefore gives

$$
\frac{d\log m}{d\lambda}=2w-1 .
$$

Likewise scaling $D$ alone gives $2(1-w)$. Their sum is one, as a common rescaling demands. The formula concerns a common scale of the entire heavy block. At zero mass the logarithmic derivative is undefined, and at degeneracy one must resolve the perturbation within the subspace. The identity measures mixing in this texture. It does not establish a Majorana origin in nature or predict the mass from electric neutrality.

## 10. Reproduction and next editorial step

- The supplied SHA-256 manifest verified for all 737 listed files. I reran the archived R1522 and R1523 scripts, obtaining 46/46 and 31/31. Numerical residuals differ slightly in their last digits across builds. This is not a claim of byte-identical numerical output.
- The four revised papers were rebuilt. Extracted text agrees page by page across 164 pages, 44 for I, 54 for II, 39 for the network paper, and 27 for records. The rebuilt copies have no unresolved cross-references or overfull boxes. All 1,127 internal page links checked in the four resolve. The supplied guide has six pages. I did not rebuild the other seven manuscripts this round.
- Two optional source revisions and their PDFs in `optional/` preserve 44 and 39 pages. They address the phase, energy and pressure language. They do not insert §§4–7 as settled results. The archive itself was left unchanged. The new scripts and the stricter K test are separate from the author's released tests.
- `check_extension.py` tests the intertwiners, charges, field pressure, curl and coherent-state tomography on $d=0,\ldots,6$. It also constructs the full dipole matrices by direct integration over the three-sphere for $d=0,\ldots,4$. The highest row is excluded when testing a commutator at a finite cutoff. The maximum error of that matrix test was about $1.4\times10^{-13}$. There are 23 test groups and 665 comparisons.
- `check_closure.py` tests the moment formulas, the sign quotient, partial coherence, the weighted trace and the timelike cost in ten groups. Numerical experiments check examples and normalizations. The all-level assertions rest on the arguments above.
- Minor production issues outside the mathematical patch include contact links encoded as local files on ten documents, and a BibTeX author/editor warning for `weizsacker2006structure` in I. For the former use `\href{mailto:address}{\nolinkurl{address}}`.

**What I would ask the next independent reader to attack.** First, can a different positive covariant one-particle stress satisfy both charge integrals in §4? Second, can a cross-level tensor evade the triplet support argument of §6 while respecting positivity for every superposition? Third, does the actual active-space selection rule give the even moment in §7.2 without postulating it? The first two are mathematical checks on the reconstruction. The last would turn a condition into a physical selection principle. It is the most valuable open question I see in this round.


# One metric for several projective sources

*Entry 811 · Third of three derivations · Law I, matter and the meaning of $M/\ell$*

In the original spotlight, $M/\ell$ is a single source setting. In the many-body example below, $M_i/\ell$ is the strength of one pole in a **shared scalar field**. Each $M_i$ can be measured at its own end. No mass label has to be chosen at the observation point. The observer reads the whole field there.

The model is static, electrically balanced at each end and supported by additional matter in the curved exterior. It gives one exact comparison with the original P1 shear and orbital law. It is a new trial of the wider Law I program. The canonical rotating one-source formula remains as stated in [Foundations](Foundations-P1.html).

[Mass in the matrix](#mass) · [Vary the quotient](#variation) · [Round field equations](#round) · [A trial matter action](#action) · [Several poles](#poles) · [Measure a pole](#flux) · [Change the bodies](#source-lab) · [Orbital prediction](#speed)

## 1. Where the old coefficient goes

In the calibrated P1 coframe the two entries $w,z$ are complex-valued **one-forms** applied to an arrow. On the primary charged branch

$$
\begin{aligned}
w&=\kappa+i\tilde\kappa,\quad z=\rho-i\tilde\rho,\\
z_\lambda-z_{1/2}&=\frac M\ell\,P(\sigma)\bar w,\qquad P(\sigma)=\sin\sigma\cos 2\sigma,\\
\frac M\ell&=(2\lambda-1)\sin\alpha\cos\alpha,\qquad |Q|=\ell\sin\alpha .
\end{aligned}
$$

$M$ is a geometrized length calibrating the signed mass term. In ordinary units a mass $m$ contributes $G_Nm/c^2$. The chart uses a common radius $\ell$. It also presupposes a source, a radial direction and an identification of the two rows. The midpoint still contains charge and spin. In the positive-mass neutral limit one takes $\alpha\to0$ with the product fixed. The $M$ here has no relation to a basis matrix named $M$, a positive frame matrix or a weight in a selection cost.

Here is the many-center answer in one frame. Take a round reference three-metric $h$ of radius $\ell$ and the field of §5,

$$
ds^2=-H^{-2}dt^2+H^2 h,\qquad
H=1+\sum_j \mu_j K_j,\quad \mu_j=M_j/\ell,\quad
K_j=\frac{\cos 2\chi_j}{\sin\chi_j}.
$$

In a local polar patch about center $i$ set $\tau=t/\ell$, $x_i=\sin\chi_i$, $k_i=d\tau+H^2 d\chi_i$. The radial and time terms of $ds^2/\ell^2$ are exactly

$$
2k_i\,d\chi_i-H^{-2}k_i^2=2\kappa_i\rho_i,\qquad
\kappa_i=k_i/x_i,\qquad
\rho_i=x_i d\chi_i-\frac{x_i^2}{2H^2}\kappa_i .
$$

The two angular rods are $H x_i$ times the orthonormal angular forms. Put these three spatial readings and the clock into the ordinary block of $L$ as in the [adapted construction](Ernst-Bridge.html#null). Here $z_i=\rho_i,w_i=\kappa_i$ on ordinary arrows in this frame. Split off the coefficient at unit lapse **holding this local null coframe fixed**,

$$
\boxed{z_i=\left(x_i d\chi_i-\tfrac12 x_i^2 w_i\right)+S_i w_i,\qquad
S_i=\frac{x_i^2}{2}\left[1-\left(1+\sum_j\mu_j K_j\right)^{-2}\right].}
$$

This is an exact local factorization. The bracketed expression depends on the chosen $w_i$, so it is no independent fixed background as $H$ varies. It is also distinct from the charged P1 midpoint. There is no chosen $\tilde\kappa_i$ here. Extending the same shear to the complementary row would require a new physical rule.

For $U=\sum_j\mu_j K_j$ with $|U|<1$,

$$
S_i=x_i^2\left(U-\tfrac32 U^2+2U^3+\cdots\right),\qquad
x_i^2\mu_i K_i=\mu_i\sin\chi_i\cos2\chi_i .
$$

**The self term gives exactly the old analytic radial coefficient at first order.** The other centers already enter at that order through their own distances. At the next order each unordered pair contributes $-3x_i^2\mu_j\mu_k K_jK_k$ to $S_i$. The corresponding cross term in $g_{tt}$ is $-6\mu_j\mu_k K_jK_k$. The exact coefficient responses at fixed observation point are

$$
\frac{\partial S_i}{\partial\mu_j}=x_i^2 H^{-3}K_j,\qquad
\frac{\partial^2 S_i}{\partial\mu_j\partial\mu_k}
=-3x_i^2 H^{-4}K_j K_k .
$$

Thus an additional body changes the sensitivity to the original one. These are coefficient derivatives. Vary $k_i$ and the rods too for the full field variation. Generically $dk_i=2H\,dH\wedge d\chi_i\ne0$. A single advanced time coordinate centered on one body then cannot absorb the other directions. At a radial zero of $K_i$, contributions from other bodies need not vanish. Dividing by $P(\chi_i)$ to infer an effective mass there would introduce a fictitious singularity.

In a small, approximately isolated matching region one may try assigning separate $(\alpha_i,\lambda_i)$ from measured $Q_i,M_i$. If one formally substitutes $|Q_i|=M_i<\ell$ from the balanced ends into the original relation, it gives $2\lambda_i-1=1/\sqrt{1-\mu_i^2}$. This is a translation of labels. The new ansatz neither imposes that relation on its matter nor computes the weights of the surrounding centrades. A neutral or spinning body needs different exterior data.

### Can a single inward weight label all the masses?

There is a sharp conditional test. Suppose every balanced end is required to obey the original charged calibration with $|Q_i|=M_i$, the same $\ell$ and a single signed contrast $\varpi=2\lambda-1$. Dividing the mass equation by $\mu_i>0$ forces

$$
1=\varpi\sqrt{1-\mu_i^2},\qquad
\mu_i=\sqrt{1-\varpi^{-2}} .
$$

Every nonzero mass would have to be equal. Unequal balanced residues therefore require distinct effective contrasts, different calibrations or abandonment of that extra matching assumption. If the matching is retained then
$\lambda_i=1+\mu_i^2/4+O(\mu_i^4)$ at small mass. The first-order geometry cannot distinguish these small weight shifts.

In particular the single scalar $1+2F_*/w_\Sigma$ from a [shared fit](Common-Reality.html#experiment) with one fixed phase factor cannot by itself encode a list of unequal balanced masses through that calibration. The same background could support different local responses. A useful output to seek from joint conditioning is the derivative with respect to each source record, with its local marking retained. Its equality to an electric or gravitational charge has yet to be derived.

## 2. The action when the gravity base can change

Choose one admissible closing. Pull all variations back to a common patch using the [moving quotient rule](Ernst-Bridge.html#descent). Denote collective material, frame and localization variables by $u$, and use $I_{\mathrm{up}}$ for matter, selection and constraints. If the metric can be varied independently, introduce a multiplier for the extraction $g=\mathcal E(u)$ when needed. For example with lower-index metric variables use

$$
I=I_{\mathrm{EH}}[g]+I_{\mathrm{up}}[u,g]+\langle\lambda_c,g-\mathcal E(u)\rangle .
$$

Here $\lambda_c$ is a symmetric contravariant density, unrelated to the mode weight. At a stationary $u$ and multiplier, the derivative of the reduced upstream functional is $\partial_g I_{\mathrm{up}}+\lambda_c$. Thus in the Einstein equation the source includes the constraint force. Equivalently with inverse metric variations use

$$
T^{\mathrm{eff}}_{ab}=-\frac{2}{\sqrt{-g}}\frac{\delta I_{\mathrm{up,constrained}}^*}{\delta g^{ab}} .
$$

A term involving a moving fiber measure, transport or boundary cannot be dropped if it changes at fixed allowed $g$. The envelope identity uses the full stationary equations, including the constraints. Differentiability can fail when the minimizing branch jumps. Matter on the opening must have a well-defined response on the quotient, for instance by a normalized integral over fibers with the correct variational measure. Equivalent event lifts must give the same result.

Alternatively suppose the metric variations are limited to $D\mathcal E\,\delta u$. After the other forces have been represented as a stress, the remaining statement is schematically

$$
(D\mathcal E)^*\{\sqrt{-g}\,(G+\Lambda g-8\pi T^{\mathrm{eff}})\}=0 .
$$

Use the same index convention in the pairing. A sufficiently rich image, including the constraints with appropriate boundary conditions, is needed to deduce the unrestricted equation. A pointwise tally of parameters is insufficient for a differential extraction. A familiar check in a spatially flat homogeneous truncation with lapse fixed before variation gives $2\dot H_c+3H_c^2=-8\pi p$ at $\Lambda=0$. Continuity implies $d[a^3(3H_c^2-8\pi\rho)]/dt=0$. Varying the lapse restores the missing constraint and removes the free dust-like constant. $H_c$ denotes cosmic expansion here.

### A stress that really comes from the comparison

A compatible transverse pair has zero minimized cost throughout an open neighborhood of cubic data. Its stiffness alone produces no first derivative there. For the [third comparison](Shared-Plane.html#third) let the effective action contain $-\int \sqrt{-g}\,F_*$, with $F_*=\epsilon^2 w(s)/[2(1+w(s))]$ and $s=g^{ab}\partial_a\phi\partial_b\phi$. An overall energy-density scale is understood. At fixed displacement,

$$
T_{ab}=-F_* g_{ab}+
\frac{\epsilon^2 w'(s)}{(1+w(s))^2}\partial_a\phi\,\partial_b\phi .
$$

The first term comes from the volume. A varied displacement or norm adds its own derivative. If $\phi$ is dynamical its shift equation is $\nabla_a(F_{*,s}\nabla^a\phi)=0$, which makes this stress conserved for constant $\epsilon$. With external records one must include their exchange of energy and momentum. Nothing here forces this scalar stress to be the matter of §4.

This preserves Law I(b). There is one Einstein–Hilbert term for the common base within this closing. Alternative bases can have different actions. A sum or statistical integral over them requires additional assumptions. Contributions of different sources to one matter action do not entail one gravity action per source.

## 3. The cost of replacing a flat reference by a round one

Use signature $(-+++)$, $k=\ell^{-2}$, $\operatorname{Ric}(h)=2k h$ and $\Delta_h=\nabla^i\nabla_i$. Take

$$
g=-H^{-2}dt^2+H^2h,\qquad
\mathcal A=(1-H^{-1})dt,\quad \mathcal F=d\mathcal A,\quad u=H\partial_t,\qquad H>0.
$$

Use $\nabla_\mu\mathcal F^{\mu\nu}=4\pi J^\nu$, $J^\nu=\rho_e u^\nu$, and $G+\Lambda g=8\pi(T_{\mathrm{EM}}+T_{\mathrm{mat}})$. With these signs positive poles have positive limiting charge. Reversing $\mathcal A$ reverses the electric current.

Since $\sqrt{-g}=H^2\sqrt h$ and $\mathcal F^{it}=-H^{-2}\nabla^iH$, Gauss's law gives $\rho_e=-\Delta_h H/(4\pi H^3)$. The spatial scalar curvature of $\gamma=H^2h$ is

$$
R_\gamma=6k/H^2-4\Delta_h H/H^3+2|\nabla H|_h^2/H^4.
$$

With static lapse $N=H^{-1}$ the normal Einstein component is $R_\gamma/2$. Subtract the electromagnetic energy $|\nabla H|_h^2/(8\pi H^4)$. In the spatial components use $R_{ij}(g)=R_{ij}(\gamma)-N^{-1}D_iD_jN$. The second derivatives with free indices cancel. The remaining gradient anisotropy is exactly the Maxwell stress. What must be supplied is an isotropic fluid,

$$
\boxed{\begin{aligned}
8\pi p&=\Lambda-k/H^2,\\
8\pi\rho&=3k/H^2-\Lambda-2\Delta_h H/H^3,\\
\rho_e&=-\Delta_h H/(4\pi H^3),\qquad
\rho+p=\frac{k}{4\pi H^2}+\rho_e .
\end{aligned}}
$$

This is consistent with the extended charged-fluid construction in [Varela, equations 19–28](https://arxiv.org/abs/gr-qc/0501106), after choices of sign and cosmological term. The round reference requires additional matter even in the exterior. For $k=\Lambda=0$ the formulas give charged dust and recover electrovac wherever $H$ is harmonic. For $H=1$ and $\Lambda=k$ they give the Einstein-static dust density $k/(4\pi)$ and zero pressure.


## 4. A covariant action with this exterior branch

Here is a concrete inverse construction. Introduce a clock $T$ with timelike gradient and a phase $\psi$, with

$$
X=-g^{ab}\partial_a T\partial_b T>0,\quad
u_a=-\partial_a T/\sqrt X,\quad
\xi=d\psi+\mathcal A,\quad Z=-u^a\xi_a.
$$

The symbol $X$ in this section is a scalar kinetic variable. The phase shifts by $-\zeta$ when the potential shifts by $d\zeta$. Try the single spacetime action

$$
\begin{aligned}
I&=\int\sqrt{-g}\left[\frac{R-2\Lambda-\mathcal F_{ab}\mathcal F^{ab}}{16\pi}
+\mathcal P(X,Z)\right]d^4x,\\
\mathcal P&=\frac{\Lambda-k/X}{8\pi}
+\nu(X)(Z-1)+\tfrac12 C(X)(Z-1)^2 .
\end{aligned}
$$

This deliberately uses the curvature scale of the desired branch in the material law. The constant cancels the bare cosmological term in the total action. Keeping the two terms explicit separates the background bookkeeping of §3. There is no prediction of the cosmological constant.

On $T=t$, $\psi=-t$ one has $X=H^2$, $\xi=u^\flat$, $Z=1$. Vary **before** substituting. On the aligned branch $\delta_g X=-X u_a u_b\delta g^{ab}$ and $\delta_g Z=-Z u_a u_b\delta g^{ab}/2$. Thus

$$
p=\mathcal P,\qquad \rho=2X\mathcal P_X+Z\mathcal P_Z-\mathcal P,
\qquad J^a=\mathcal P_Z u^a=\nu(X)u^a .
$$

The phase and clock currents point along the static time direction, with time-independent coefficients, so both divergence equations hold. $C(X)$ is invisible on this branch. Substitution in §3 gives exactly one remaining scalar equation,

$$
\boxed{\Delta_h H=-4\pi H^3\nu(H^2).}
$$

There is also a useful check in the [transverse Ernst variation](Ernst-Bridge.html#variation). With $v=(H,1,b)$, $n=1+2Hb$ and the same gauge, the reduced terms beyond the electrovac action are $(16\pi\mathcal P-2\Lambda)/F$, where $X=1/F$, $Z=1/\sqrt n$. The clock term leaves $-2k$. It yields $\operatorname{Ric}(h)=2kh$ on the null branch. The $b$ derivative of the matter term at zero is $-16\pi H^3\nu$. Added to the kinetic derivative $-4\Delta_h H$ it gives the same scalar equation. The independent four-dimensional check avoids relying on a truncated variation.

### A reason to test the coefficient three

One must still choose $\nu$. Near $H=1$ impose zero background charge and require the non-electromagnetic **proper energy density** to have zero linear response there. From §3 this fixes $d\nu(H^2)/dH|_1=3k/(4\pi)$. Maxwell energy begins at second order. Therefore the linearized equation is $(\Delta_h+3k)\delta H=0$ in the exterior.

For an exact superposable scalar equation impose the stronger modeling condition that $H^3\nu(H^2)$ be affine in $H$. Then the unique law within that class is

$$
\nu(X)=\frac{3k}{4\pi}\big(X^{-1}-X^{-3/2}\big),\qquad
(\Delta_h+3k)(H-1)=0 .
$$

This explains why the old coefficient appears in this model and which extra assumption preserves it at finite amplitude. Other functions with the same derivative generally give nonlinear corrections. For example adding $c(H-1)^2$ to $H^3\nu$ forces a second-order source $-4\pi c(\delta H)^2$.

**An important adverse test.** At fixed metric, static phase and positive homogeneous clock rate, $Z$ is unchanged while $X$ scales as $\dot T^2$ in proper time. The clock contribution has second derivative $-6k/(8\pi\dot T^4)$ with respect to that rate. For $k>0$ this is a wrong-sign kinetic direction in this test. Varying $C(X)$ cannot repair it along $Z=1$. A constrained perturbation analysis or a different material completion is needed before claiming stability. The action demonstrates existence of the stated branch and its stress. It is not a viable microscopic theory on the evidence here.

## 5. A closed multi-source formula on the projective sphere

Use a common clock slice of the [fitted sphere](Common-Reality.html#patch). Let $n,n_i$ be unit representatives, $c_i=n\cdot n_i$, and $0<\chi_i=\arccos|c_i|\le\pi/2$ the projective distance in units of $\ell$. Define

$$
K_i=\frac{2c_i^2-1}{\sqrt{1-c_i^2}}=\frac{1}{\sin\chi_i}-2\sin\chi_i,\qquad
H=1+\sum_i\frac{M_i}{\ell}K_i .
$$

Each term is smooth through its cut locus $c_i=0$. An arbitrary arrangement of centers preserves the simultaneous event partner $n\mapsto-n$ and every source sign independently. No shared axis of rotation or spherical symmetry of the sum is needed. With positive masses $\sum_i M_i/\ell<1$ is sufficient for $H>0$ since $K_i\ge-1$. A particular arrangement may permit a weaker bound.

Direct differentiation gives $K''+2\cot\chi\,K'+3K=0$ off a pole. The singularity is $1/\chi+O(\chi)$ and the small-sphere flux is $-4\pi$ for $K/\ell$. Consequently, as an equation for the **linear potential** on $\mathbb{RP}^3$,

$$
(\Delta_h+3k)(H-1)=-4\pi\sum_i M_i\,\delta_h(n,[n_i]).
$$

One pole on the quotient has two copies on the cover. There is no factor of two in the quotient source. The four-dimensional exterior calculation excises the poles as ends. It makes no distributional multiplication of a delta function by a singular physical metric.

### What fixes the constant mode?

On the round sphere the degree $l$ harmonics have $-\Delta_h=l(l+2)k$, by writing the flat four-dimensional Laplacian on homogeneous harmonic polynomials. Only even $l$ survive the projective identification. The potential resonance at $l=1$ is absent. A smooth homogeneous solution for $H-1$ on the whole projective sphere is therefore zero. With the given singular parts and smooth remainders after subtraction of their kernels the solution is unique.

The point-source law extends at the scalar level to a smooth prescribed source $\rho_*$ by integrating $K/\ell$ against $\rho_*\,dV_h$. A smooth source still needs its own material equation and consistent stress. It does not follow from the source-free action of §4 with fixed $\nu$. Integrating the scalar equation fixes the mean,

$$
\frac{1}{\operatorname{Vol}(h)}\int(H-1)dV_h=-\frac{4}{3\pi}\sum_i M_i/\ell,\qquad
\operatorname{Vol}(h)=\pi^2\ell^3.
$$

For smooth data the scalar quadratic functional with operator $-\Delta_h-3k$ has a negative constant direction. On the fixed-mean subspace its spectral gap is $5k$. Thus the equation can be a strict minimum under a global mean constraint and is a saddle without that constraint. The source term is $-4\pi\int\rho_*(H-1)dV_h$. For poles one must subtract the singular self-energies or work with excised boundaries. This is a controlled sense in which global inward conditioning could matter, distinct from the separate clock stability issue.

### If the sources themselves move

Take the quadratic scalar comparison above with the convention
$I_{\mathrm{sc}}=\langle U,(-\Delta_h-3k)U\rangle/2-4\pi\langle\rho_*,U\rangle$, $U=H-1$. At its stationary field $I_{\mathrm{sc}}=-2\pi\langle\rho_*,U\rangle$. For distinct poles with fixed strengths, subtract their position-independent self terms by identical round caps. The remaining pair term is

$$
I_{\mathrm{pair}}=-\frac{4\pi}{\ell}\sum_{i<j} M_i M_j K(\chi_{ij}) .
$$

Thus eliminating even a linear scalar equation can create a nonlocal positional comparison. For two positive sources, $K'=-\cos\chi(1/\sin^2\chi+2)$ so this energy grows strictly with separation on $0<\chi<\pi/2$. At orthogonality its second derivative is $-12\pi M_1 M_2/\ell$. At coincidence the separate-pole subtraction is singular. This particular cost supplies no stable separated two-body minimum. In the [variable-separation example](Common-Reality.html#experiment) the real-form minimum is constant along precisely this change, so simply adding it cannot stabilize the separation either.

This calculation concerns an auxiliary scalar comparison at prescribed strengths. It is **not** the force on an extremal charged body in the full Einstein–Maxwell problem. The null reduction, electric coupling, end boundary terms and material response can change or cancel the force. Geometry with prescribed ends and stationarity of the source positions are different requirements.

### An explicit map between the two kinds of line

At equal selected time $u$ the transformation $\cosh u\,I+i\sinh u\,J_0$ is complex orthogonal. On these synchronized event lines,

$$
c_i^2=\frac{(Z^T Z_i)^2}{(Z^T Z)(Z_i^T Z_i)},\qquad
[Z]\longmapsto [H([Z]),1,0]\quad\text{in }\mathbb C^{2,1}.
$$

The first expression is independent of the scale of each representative and uses the **bilinear** event product. The second is a **Hermitian** Ernst line with $F=1/H^2$. The map is generally many-to-one. It uses a common sphere, synchronization, source lines and their strengths. It neither identifies all events with equal potential nor defines a universal projection from arbitrary complex event lines. With the additional supports the field lies on the same line target but does not satisfy the source-free harmonic equation.

## 6. How to measure one mass when other bodies are present

Use $r_i=\ell\chi_i$ near an isolated pole. Then

$$
H=\frac{M_i}{r_i}+h_i+O(r_i),\qquad
h_i=1+\sum_{j\ne i}\mu_j K_j(n_i).
$$

The environment changes the regular part and higher tidal terms. It does not change the singular coefficient for fixed source data. The following three definitions agree **in this solution**,

$$
\boxed{
M_i=\lim_{r_i\to0} r_i H
=-\frac1{4\pi}\lim_{r_i\to0}\int_{S_i}\partial_{\hat n}H\,dA_h
=\lim_{r_i\to0}\sqrt{\frac{\operatorname{Area}_g(S_i)}{4\pi}} .
}
$$

The normal points away from the pole. The second quantity is the physical electric flux divided by $4\pi$ in this convention. Indeed the radial electric field measured by a static observer is $-\partial_{\hat n}H/H^2$ and the area is multiplied by $H^2$. The third follows since $H\ell\sin\chi_i\to M_i$. The leading throat metric is $-(r_i/M_i)^2dt^2+(M_i/r_i)^2dr_i^2+M_i^2 d\Omega^2$, as in extremal Reissner–Nordström. This asymptotic calculation gives no general theorem of smooth continuation across the end.

At finite distance, for a domain $D$ with regular boundary, Gauss's law reads

$$
Q(\partial D)=\sum_{i\in D}M_i+\frac{3k}{4\pi}\int_D(H-1)\,dV_h .
$$

The second term is the distributed exterior charge, since $\rho_e\,dV_{\mathrm{spatial}}=3k(H-1)dV_h/(4\pi)$. It cancels the sum of the end fluxes on the whole projective space. In a one-center ball of angle $\chi$ one gets explicitly

$$
Q(\chi)=M\cos\chi\,(1+2\sin^2\chi).
$$

The enclosed charge first increases, has a maximum at $\chi=\pi/4$, and returns to zero at the projective equator. The local exterior current changes sign at that same quarter turn. With several bodies the zeros are given by $\sum_i\mu_i K_i=0$ and generally move. This is a concrete flux balance **within the selected space**. A higher-dimensional transport of flux along the complex line would need its own conserved current.

At $\chi=\pi/4$ the isolated field is exactly $H=1$ and the scalar charge density vanishes. Yet $K'=-2\sqrt2$ and the enclosed charge is $\sqrt2 M$. A vanishing radial coefficient at a point can coexist with a strong derivative there. A second body can change both readings independently of the first residue.

As $\ell\to\infty$ with a finite cluster and fixed physical distances, one recovers $H=1+\sum M_i/r_i$ on a flat reference space. Its far-field $1/r$ coefficient is $\sum M_i$. In isotropic coordinates $\gamma_{ij}=(1+2\sum M_i/r)\delta_{ij}+O(r^{-2})$, so the asymptotically flat ADM integral gives that total. The compact projective reference has no comparable asymptotically flat outer end. No assertion about additivity of general relativistic masses with binding energy follows.

<!--SOURCE811-->

## 7. A distinguishable orbital prediction

For one pole put $x=\sin\chi$, $\mu=M/\ell$, $H=1+\mu(1/x-2x)$. The physical areal radius is $\mathcal R=\ell Hx$ and the lapse is $N=1/H$. For neighboring circular timelike geodesics measured by the static observer, the radial geodesic equation gives $v^2=d\log N/d\log\mathcal R$ wherever the radius derivative is nonzero. Hence

$$
v^2=-\frac{xH_x}{H+xH_x}
=\frac{\mu(1/x+2x)}{1-4\mu x},\qquad
\lim_{\chi\to\pi/2}v^2=\frac{3\mu}{1-4\mu}.
$$

This limiting branch is timelike at the outer end for $0<\mu<1/7$. The equatorial symmetry alone does not select a speed at the equator. The [neutral P1 analytic lapse](Foundations-P1.html) gives $3\mu/(1+2\mu)$. At the same reference parameter the difference is

$$
\frac{18\mu^2}{(1-4\mu)(1+2\mu)} .
$$

Both give the first-order curve $\mu(1/x+2x)$, including the old gnomonic plateau. The finite-amplitude discrepancy is measurable in principle once radii, units and matter are matched. Here even the charge assignments and areal radii differ. This comparison separates two realizations of the weak response. It does not claim a second-order correction to the very same charged solution. In a nonsymmetric arrangement a circular-speed law around every center is generally unavailable.

For the extra material the null energy test gives $\rho+p=k(4H-3)/(4\pi H^3)$. The sufficient bound $\sum\mu_i\le1/4$ makes this nonnegative throughout. Positivity of $H$ alone is weaker. This test does not settle dynamical stability.

## 8. From these poles to arbitrary matter

The scalar example answers a restricted existence question. A usable extension would need several further calculations.

1. **Local matching.** Give each body a buffer region. Extract its mass, current, spin and tidal moments with a specified clock and quasi-local prescription. Only in special limits is the mass simply the electric flux. A single isolated Kerr–Newman chart with changed parameters cannot represent an arbitrary tide.
2. **One shared geometry.** Solve the common constraints, with the [earlier initial-data experiment](Many-Centrades.html#einstein) as an independent check. Its prescribed density and conformal factor differ from the charged clock model. In a time-dependent setting solve evolution as well. An Ernst target generally requires symmetry.
3. **Collective origin.** Predict the source strengths and transports from stationary material data. The transverse variation explains an equation once a branch and action have been supplied. The comparison cost alone has yet to produce that action or fix the pole strengths. At a compatible two-family intersection the minimized cost can even vanish identically.
4. **Tests that could reject the branch.** Demand agreement of the extracted norm and interval, the correct slice and partner map, full stress conservation, stable matter and consistent overlap observables. A generic nonzero spin, opposite-sign charges or failure of the common time symmetry takes the solution outside the demonstrated family.

[Field checks](checks/gravity_811.py) · [Research brief](Entry-811.md) · [Walkthrough](Walkthrough.html)


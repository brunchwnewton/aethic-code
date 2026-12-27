# Active gravity, the action clock and neighboring renderings

**A derivation and adversarial check for Ajax Benander · 27 December 2026**  
Companion to the R1498 drafts. The manuscripts are unchanged. Section 11 gives specific edits for the next revision. The accompanying Python file checks the calculations independently of the papers' programs.

## The result in one page

There is a way to use **one and the same table of relations** to infer a spatial metric, read an electric field, and construct the spatial operator for a free matter wave. The crucial operation is to normalize a row as a transition rule, then ask what operator undoes the averaging. For a smooth neutral network of the type in the papers, in geometric units,

$$
 \boxed{2\pi\rho(P^{-1}-I)=-\Delta_h.}
$$

Here $P$ tells a body where its relations go, $h$ is the spatial metric, and $\rho$ is the density of ends in its physical volume. One can first infer $h$ from the short-distance behavior of the table. The equation above then gives an independent consistency check on its long-distance structure. The directed version has two opposite first-order terms, with the electric field as their coefficient. The normalization of the two rows gives exactly the Hamiltonian and electric Gauss constraints at rest under a specified rule for the inverse. See §§2–3.

There is a second connection. In the smooth neutral sector, the fixed-end likelihood equations of Count and the stationarity equations for the scale field of III have **the same positive solution**, using dual variables. This is stronger than finding the same scalar curvature in two completed calculations. The functionals differ off shell. That distinction becomes decisive as soon as the reference itself is allowed to vary.

I tried to break Proposition I.45(b). It holds for nonnegative weights. There is a short global proof and an exact account of when other planes tie. The geometric clock explanation is defensible once a time section and a clock origin have been specified. One sentence about the mean times is false for finite displacements. A further surprise is that the resistance to a change of reference can fall from quadratic to **quartic** when the geometry it selects relaxes. The leading coefficient is sensitive to when antipodal identification is made. See §§1 and 4.

For interference, **one unresolved relation must act as a quarter turn** if its exponential generating function is used as a coherent, norm-preserving scalar transport with a unit elementary response. On a moving worldline a proper-time count then gives the relativistic mass action. Separately, the inverse network above, a local linear evolution principle and the active phase give a free unitary propagator on a round leaf. Its winding expansion contains an explicit action difference divided by one action scale. This exhibits a mechanism and identifies its assumptions. A positive stochastic count by itself gives a different answer. See §§6–8.

For the weak interaction, the two families of frames in I.45 suggest two distinct kinetic geometries for a neighboring mode. The simplest complex-hyperbolic choice gives a serious precision problem at the proposed half angle. The real-hyperbolic choice preserves the tree-level mass ratio. There is also a way to obtain a nonzero order parameter from a **correlation between records** while each single record is completely isotropic. Both an internal symmetry and a physical law for turning conditioning into dynamics remain necessary. See §§9–10.

| Status used here | Meaning |
|---|---|
| Identity or proposition | Follows under the assumptions explicitly listed. |
| Conditional construction | I supply additional modeling choices, then derive their consequences. |
| Failure test | A concrete case in which a stronger statement fails. |
| Physical question | Requires a new derivation or observation. No inference of experimental confirmation is intended. |

**Reading order.** For the physical story start at §§2, 6 and 9. For the audit of Claude's changes start at §§1 and 4. For a decision about what the program actually explains, read §§5, 8 and 11. A particularly useful small experiment is at the end of §8.

[Clock](#part-1) · [Network](#part-2) · [Action](#part-3) · [Relaxation](#part-4) · [Gravity](#part-5) · [Phase](#part-6) · [Propagation](#part-7) · [Feedback](#part-8) · [Conditioning](#part-9) · [Weak sector](#part-10) · [Paper edits](#part-11)

### Inputs and conventions

I used the current top-level TeX in `active_space_papers (28).zip`, especially I, II, III, Count, Network, Event and Held, the accompanying note for the black-hole discussion and the author's journal. The motivating entries include 175, 360, 420, 444, 479, 487, 493, 620, 635–636, 767, 797, 853, 878, 994, 1001, 1123–1126 and 1171–1172. The R1498 README identifies the round. The older versions under `records` do not control the statements reviewed here.

Use $c=G_N=1$ in the geometry unless restored. The spatial Laplacian has nonpositive spectrum. The spacetime signature is $(-+++)$. $G_h$ denotes a Green kernel with normalization $4\pi$, and $G_N$ denotes Newton's constant. $P$ denotes a plane only in §1. Elsewhere it is an operator. In the quantum sections I use $\alpha>0$ for the initially unknown amount of physical action per radian, so the point at which $\hbar$ enters is visible.

<a id="part-1"></a>

## 1. Proposition 45 and the clock

### 1.1 A direct global proof, including degeneracies

Write $H=\operatorname{Re}\langle\, ,\,\rangle$ of real signature $(4,2)$, $e=T_0,\ f=iT_0$, and $Z_i=e+z_i$ with unit $z_i$ in the Euclidean four-plane. Fix the **real representatives** by the paper's normalization. Let $P$ be any negative real two-plane. It intersects $f^\perp$ in a negative line. Take its unit vector $T$ with future sign and complete it to an orthonormal negative pair $T,U$ in $P$. In particular

$$
 T=e\cosh t+n\sinh t,\quad x_i=H(n,z_i),\quad
 d_i=-H(T,Z_i)=\cosh t-x_i\sinh t>0 .
$$

Then, for weights $w_i\ge0$ adding to one,

$$
 F(P)=\sum_iw_i\log(d_i^2+H(U,Z_i)^2)
 \ \ge\ 2\sum_iw_i\log d_i
 \ =F(\operatorname{span}_{\mathbb R}\{T,f\}).
$$

This reduces the **whole** plane minimization to the ordinary real family, even for unbalanced data. Along a real boost, $(\log d_i)''=(1-x_i^2)/d_i^2$. At balance the weighted first derivative is zero in every direction. Thus $F(P)\ge0=F(P_0)$. This proves (b) without needing the full symmetric-space convexity theorem.

**The converse matters.** If the records are unbalanced, minimizing over all negative planes gives exactly the infimum of the real cost with its factor of two. It does not generically choose the complex-line minimum. Every real optimum is attained by the displayed plane. A mechanism selecting the complex family must still explain why the relevant plane is invariant under multiplication by $i$. The five-line test from the earlier review is useful here. Its ordinary optimal $\tanh t$ is $1/4$, and its complex-line optimum is about $0.169841$. They remain different after the new proposition.

**Equality cases at balance.** Unless all positive-weight lifts lie on one real diameter, the real optimum forces $T=e$. Then $U$ can be any unit timelike vector orthogonal to $e$ and every $z_i$. If the real span of the lifts has dimension $k$, there are $4-k$ continuous flat directions from this freedom. Full span gives a unique unoriented plane. For a balanced diameter the two total weights are equal and boosts along the diameter also cost zero. Equality in general requires $H(U,Z_i)=0$ on the support. In particular a ring of phases on a single complex ray selects a unique **complex reference** and still leaves other real planes tied.

For an independent expansion let $B=[u\ v]$ be the four-by-two graph of a plane over $e,f$, with $\|B\|_{\rm op}<1$. Then

$$
 |Z_i|_P^2=(e_1-B^T z_i)^T(I-B^TB)^{-1}(e_1-B^T z_i).
$$

Putting $M=\sum_i w_i z_i z_i^T$ in real coordinates, the balanced quadratic term is

$$
 F(P)=u^T(I-M)u+v^TMv+O(\|B\|^3).
$$

This verifies the published coefficient, including the absence of a mixed term. A complex-line graph has $v=Ju$, whereas the real subfamily has $v=0$. Evenness washes out direction in the restricted cost more readily than in the full plane problem.

### 1.2 What “lost simultaneity” can mean

In Paper I the positive-ray representative $(z,e^{-i\beta})$ describes a point on the conformal cylinder with line element proportional to $|dz|^2-d\beta^2$. A **complex line** additionally quotients a common phase, moving along a light ray. To compare times first specify which point on each light ray is meant. I.45 does this by taking the $T_0$ time-zero section, then keeping its representatives fixed up to positive scale.

Write $-\langle T,Z_i\rangle=R_i e^{i\chi_i}$ with $T$ phase-aligned with $T_0$. In the printed $e^{-i\beta}$ convention the new time coordinate is $-\chi_i$ modulo the clock period, up to the chosen time orientation and origin. On the local branch the real part $d_i$ is positive. The difference of costs is exactly

$$
 \Delta F=-2\sum_iw_i\log\cos\chi_i.
$$

This is an anchored cost of time offsets. Near zero it is the **second moment about the transported origin**. A pure measure of desynchronization would allow a common reset $\delta$ and minimize $-2\sum w_i\log\cos(\chi_i-\delta)$ on a shared positive-cosine branch. Its stationarity condition is $\sum w_i\tan(\chi_i-\delta)=0$. To lowest order the optimized cost is the variance. Without the reset even equal nonzero offsets cost something.

**Correction to the paragraph after I.45.** At balance $\sum w_i R_i\sin\chi_i=0$ exactly. The ordinary arithmetic mean of the angles vanishes to first order. For a finite boost take one complex ray and the three equal phases $\theta_j=\pi/6+2\pi j/3$. They balance with no atom as heavy as half. For $q=\tanh t$,

$$
 \frac13\sum_j\arg(1-qe^{i\theta_j})=
 \frac13\arg(1-iq^3)=-\frac13\arctan q^3.
$$

This is nonzero. Conversely the mean square can vanish identically in a direction for which all imaginary components vanish. Replace the sentence by “The first-order clock shifts have zero weighted mean at balance. Their mean square contributes to the stiffness in the directions they probe.”

The clock reading is geometrically supported in this marked conformal cylinder. It has no independent evidence here as a measured time delay, a stress tensor, or the proper time of a massive particle. A time-unwrapped worldline and an observer's calibrated clock require additional choices. A uniform record on a stationary worldline can give the phase circle of (c) under the line projection. The same projected measure also has spatial interpretations. One moving through those possibilities cannot infer the worldline history from the projected measure alone.

### 1.3 What the new action identity actually buys

For a reference change $\phi_T$, the volume Jacobian on the lift sphere is $|\langle T,Z\rangle|^{-4}$. In III.11 take $h=\phi_T^*q_0$, with $q_0$ a fixed round metric. The scalar-curvature integral is constant on this family of pullbacks. With $\lambda^3=dV_h/dV_{q_0}$,

$$
 J[h]-J[q_0]=\frac23 M_{\rm tot}\,\mathcal F(T)
$$

for the normalized mass weights, in the stated base convention. This repair works. The varying term is the **material log-volume term**. The curvature integral alone supplies no restoring force along a diffeomorphism orbit. The real conformal family has a different Jacobian power. The numerical factors must be aligned before taking the difference of the two costs.

This is a physical comparison if the source labels or records are held as the rendering changes. Transport all labels, sources, calibration, and equivalence relation together and a coordinate change is a redundancy. A generic $\phi_T$ also fails to preserve the original antipodal pairing. One must say whether gravity sees the old pairing, the transported pairing, or a newly selected pairing. Section 4 turns that choice into a calculation.

<a id="part-2"></a>

## 2. Reading the gravitational field from an ordinary table of relations

### 2.1 The inverse question

What would one have to record to find a geometry before deciding how to draw it? Assume a smooth three-dimensional space of labels is available, with a neighborhood topology and differentiable structure. No distances are supplied. Suppose a positive directed measure $d\mathcal R(x,y)$ of relations is given, including its absolute unit. Its two margins are $dm_+$ and $dm_-$. Use smooth strictly positive densities. Define the observable ratio and the two conditional averaging operators by

$$
 K(x,y)=\frac{d\mathcal R}{dm_+\,dm_-}(x,y),\qquad
 P_+f(x)=\int K(x,y)f(y)\,dm_-(y),\quad
 P_-f(x)=\int K(y,x)f(y)\,dm_+(y).
$$

Constants are preserved in both directions. The row rule in this section is a conditional frequency of **links**. It is not the probability that a quantum object moves from $x$ to $y$ in a unit of time.

**Proposition in the smooth Count model.** Let $q$ be the seed metric, $L_q=-\Delta_q+R_q/8$ and $L_q G_q=4\pi\delta_q$, with positive invertible Green operator. Set

$$
 \psi_\pm=G_qp_\pm,\quad \psi=(\psi_+\psi_-)^{1/2},
 \quad w=(\psi_+/\psi_-)^{1/2},\quad h=\psi^4q,\quad E=-2\,d\log w.
$$

An integral kernel applied to a density uses the volume of the indicated seed. Let the relation density in seed volumes be $2p_+(x)G_q(x,y)p_-(y)$, as in Count 1 and Network 4. Then

$$
 \boxed{K(x,y)=\frac12G_h(x,y)\frac{w(x)}{w(y)}.}
$$

Indeed the two marginal densities in seed volume are $2p_+\psi_-$ and $2p_-\psi_+$. Cancel the strengths, then use $G_h(x,y)=G_q(x,y)/[\psi(x)\psi(y)]$, which follows by substituting $L_h f=\psi^{-5}L_q(\psi f)$.

The consequence is a separation into a symmetric and a directed measurement,

$$
 2\sqrt{K(x,y)K(y,x)}=G_h(x,y),\qquad
 \log\frac{K(x,y)}{K(y,x)}=\int_x^y E.
$$

The second formula uses the exact electric one-form in this model. The line integral is independent of the route. The field is the derivative in the second argument of the logarithmic ratio at coincidence. An overall reciprocal rescaling of the two strength fields is invisible, exactly as it should be.

Since $G_h(x,y)=1/d_h(x,y)+O(1)$ at a smooth three-dimensional interior point, define for any curve with $\gamma(0)=x,\dot\gamma(0)=v$,

$$
 \boxed{h_x(v,v)=\lim_{\tau\to0}
 \frac{1}{4\tau^2K(x,\gamma(\tau))K(\gamma(\tau),x)}.}
$$

The leading singularity follows by integrating the Poisson equation over a small normal ball. Polarization gives the whole metric. This need not give geodesic distance at finite separation. It gives the **local ruler**. A mass calibration matters. Multiply every relation and both margins by $b$ and this ruler scales by $b$, while the conditional rows stay the same. Neither an absolute Newton constant nor an absolute length follows from dimensionless rows.

**Two opportunities to fail.** For any closed cycle the products of forward and reverse ratios must agree in the exact-electric sector. A nonzero loop logarithm would refute this factorized model. It would require a new law before it could be called magnetic flux. Also, directional short-distance readings must fit a positive quadratic form on tangent vectors. An arbitrary table of positive entries need not obey either test. An exact finite catalog with holes between points has no coincidence limit. There the inverse problem needs sampling hypotheses and a resolution analysis.

### 2.2 Undoing the averaging gives a local differential equation

Let $dm_\pm=\rho_\pm dV_h$ with $\rho_\pm=\rho\pm\rho_q$. Now work on functions smooth enough to belong to the inverse domains. The inverse of smoothing is unbounded in the continuum. For the forward row,

$$
 P_+=2\pi\,w L_h^{-1} w^{-1}\rho_-,\qquad
 2\pi\rho_-P_+^{-1}=w L_h w^{-1}.
$$

Multiplication and operator order matter. Reverse the arrows by interchanging $w$ and $w^{-1}$, and $\rho_-$ and $\rho_+$. Hence

$$
 \begin{aligned}
 2\pi\rho_-P_+^{-1}
 &=-\Delta_h-E\cdot\nabla+R_h/8-\tfrac12\operatorname{div}E-\tfrac14|E|^2,\\
 2\pi\rho_+P_-^{-1}
 &=-\Delta_h+E\cdot\nabla+R_h/8+\tfrac12\operatorname{div}E-\tfrac14|E|^2 .
 \end{aligned}
$$

Here the metric dual is used when a one-form acts on a gradient. Apply the two equations to the constant one. The left sides are the two measured marginal densities times $2\pi$. Their sum and difference give

$$
 \boxed{R_h-2|E|^2=16\pi\rho,\qquad \operatorname{div}E=4\pi\rho_q.}
$$

Those are precisely the Hamiltonian and electric Gauss constraints at a moment of rest, for no magnetic field and zero cosmological term. Integrating Gauss on the closed slice gives zero total charge. With zero matter momentum the momentum constraint is satisfied. No evolution equation has been inferred in this step.

There is more information in the same calculation. Define

$$
 A_+=2\pi\rho_-(P_+^{-1}-I),\qquad
 A_-=2\pi\rho_+(P_-^{-1}-I).
$$

Then the response to **nonconstant** probes separates perfectly,

$$
 \boxed{\frac{A_++A_-}{2}=-\Delta_h,\qquad
 \frac{A_--A_+}{2}=E\cdot\nabla.}
$$

The electric field is accessible both by a directed two-point ratio and by the drift difference of the inverse rows. The metric is accessible both by the short-distance ruler and by the second-order symbol of the mean. These tests use different parts of the data. In the neutral case the quadratic form is particularly transparent,

$$
 2\pi\langle f,(P^{-1}-I)g\rangle_{dm}
 =\int h^{ab}\partial_a\bar f\,\partial_b g\,dV_h.
$$

Thus localizing the form gives $C^{ab}=\sqrt{\det h}\,h^{ab}$ in coordinates. In three dimensions $\det C=\sqrt{\det h}$, so $h=(\det C)\,C^{-1}$. If one can measure the full response there is no need to start with an embedding into Euclidean space.

### 2.3 How much of the law can be forced?

The row normalization alone holds for any Markov kernel. It cannot select gravity. Here is a more precise conditional implication than simply prescribing the scalar equation.

Assume the neutral inverse with the measured density restored is a local, natural, scalar second-order operator with principal part $-\Delta_h$, built only from the metric to two derivatives, smooth at flat space, no added scale, and compatible with changing the seed representative $q\mapsto u^4q$ by endpoint factors. With the stated derivative restriction the curvature term is $\xi R$. In three dimensions,

$$
 (-\Delta_{u^4q}+\xi R_{u^4q})f
 =u^{-5}\{(-\Delta_q+\xi R_q)(uf)+(1-8\xi)f\Delta_q u\}.
$$

The endpoint law for arbitrary $u$ forces $\xi=1/8$. The $1/r$ pole together with the factor of two in the definition of relations fixes $2\pi$ in the inverse. For the two directed rows assume in addition reciprocal endpoint factors. The preceding computation then forces the Einstein–Maxwell constraint and Gauss law. Conversely, a smooth exact $E$, positive marginals and these constraints on a closed slice with invertible positive Green operator give back the normalized rows by the same formulas.

This is the trade. One can use an observable rule about the inverse of the table in place of a local curvature postulate. The rule has content independent of normalization. It selects locality, the two-derivative order, the conformal weights and a source normalization. A positive nonlocal kernel with the same pole plus a smooth perturbation of zero marginal integrals preserves the ruler and both row sums yet generally fails the inverse test. This is why merely knowing a chord at short distances does not prove Einstein gravity.

**A consequence for the “higher-order spaces” idea.** Split any finite positive quadratic response $L$ into retained and hidden coordinates. Eliminating the latter in the stationary approximation gives

$$
 L_{\rm eff}=L_{oo}-L_{oh}L_{hh}^{-1}L_{ho}.
$$

This term is generically nonlocal. Its presence can be tested by looking for residual couplings of functions with disjoint supports in the inferred inverse, after accounting for sampling and boundaries. A response that is local on a richer structure may fail this test after reduction. A nonlocal residual would not identify its cause uniquely, but it gives the “residue” proposal a concrete diagnostic.

<a id="part-3"></a>

## 3. One stationary network, two sets of variables

### 3.1 Why the logarithm of volume appears

Work on a compact smooth seed with positive $L_q$, for example the unit $S^3$ or its sign quotient. Ignore isolated punctures in this section. Write $\mu_\pm=dm_\pm/dV_q$ for the **fixed** measured endpoint densities, $M=\int\mu_+=\int\mu_-$, and $\langle f,g\rangle_q=\int fg\,dV_q$ for real fields. In a logarithm of a dimensional quantity a fixed positive calibration of the same units is understood.

The negative Poisson log likelihood of the strengths, multiplied by the count unit and with data-only terms dropped, is

$$
 \mathcal L[p]=2\langle p_+,G_qp_-\rangle_q-
 \int(\mu_+\log p_++\mu_-\log p_-)\,dV_q.
$$

Here $G_q=4\pi L_q^{-1}$ as an operator. Its likelihood equations are $2p_+\psi_-=\mu_+$, $2p_-\psi_+=\mu_-$. In the variables $\log p_\pm$ the Hessian is the link integral of the square of the sum of the two endpoint variations. It is nonnegative. For full support the single constant reciprocal rescaling is the expected null direction.

A useful **parent stationary functional** is

$$
 \mathcal B[p,\psi]=
 2\langle p_+,\psi_-\rangle_q+2\langle p_-,\psi_+\rangle_q
 -\frac{1}{2\pi}\langle\psi_+,L_q\psi_-\rangle_q
 -\int(\mu_+\log p_++\mu_-\log p_-)\,dV_q.
$$

Eliminating the two $\psi$'s by stationarity gives $\mathcal L$ exactly. Eliminating the two $p$'s gives a data-only constant **minus** the potential functional

$$
 \begin{aligned}
 \mathcal J[\psi_+,\psi_-]
 &=I[\psi_+,\psi_-]-\int(\mu_+\log\psi_-+\mu_-\log\psi_+)\,dV_q,\\
 I&=\frac{1}{2\pi}\langle\psi_+,L_q\psi_-\rangle_q
 =\frac1{16\pi}\int(R_h-2|E|^2)\,dV_h .
 \end{aligned}
$$

The last equality uses integration by parts on a closed smooth manifold. At punctures one needs the boundary and self-subtraction prescription. On the common stationary solution $I=M$ and

$$
 \mathcal L_*+\mathcal J_*=2M-\int\left(\mu_+\log\frac{\mu_+}{2}
                  +\mu_-\log\frac{\mu_-}{2}\right)dV_q
$$

in matched calibrations. Varying the labels, seed volume or calibrations can vary the right side. One cannot use this fixed-data equality to equate two ensembles of frames.

**This is the link to Paper III.** In the neutral case $\psi_+=\psi_-=\psi$, $h=\psi^4q$, $dm=\mu\,dV_q$. Then $(dV_h/dV_q)^{1/3}=\psi^2=\lambda$. The potential functional becomes

$$
 \boxed{\mathcal J[\psi]=\frac1{16\pi}\int R_h\,dV_h-\int\log\lambda\,dm.}
$$

This is precisely III.11, now obtained as the stationary dual of the endpoint problem. No additional volume constraint is used for this identity. The charge extension adds $2\int \log w\,dm_q$, where $dm_q=(dm_+-dm_-)/2$, and retains the electric term in $I$. The neutral $\mathcal J$ is strictly convex in positive $\psi$ for positive $L_q$. Its stationary equation is $L_q\psi=2\pi\mu/\psi$. The charged functional has a cross kinetic term. Treat it as a saddle. The sign in the elimination above is particularly important if using these functionals to assign probabilities or fluctuations.

So the gravitational logarithm and the counting logarithm have a common origin in this model. They are attached to opposite variables, namely the strength of an endpoint and the field arriving there from other endpoints. This supplies a precise version of the idea that a body and its background should be solved together.

### 3.2 What the counting correction does and does not imply

R1498 Count 2(b) corrects the factorial error. The exact finite-size term is a negative log probability of the prescribed margins at the fitted Poisson means. If a count vanishes one needs the appropriate boundary limit. The statement about a count with held strengths in the accompanying note is a different ensemble. With unnormalized weights $M_{ij}/\epsilon$ held fixed, free summation gives $\exp(\sum M_{ij}/\epsilon)$. With ends held fixed the coefficient instead contains the logarithms of the endpoint factors. Normalized Poisson probabilities always sum to one.

There is a direct response identity worth adding. In a finite fixed-margin model with link weights $B_{ij}$, write $Z$ for the coefficient sum with the factorials. For $b_{ij}=\log B_{ij}$,

$$
 \partial_{b_{ij}}\log Z=\langle N_{ij}\rangle,\qquad
 \partial_{b_{ij}}\partial_{b_{kl}}\log Z
 =\operatorname{Cov}(N_{ij},N_{kl}).
$$

A change $b_{ij}\mapsto b_{ij}+a_i+c_j$ changes the log coefficient by a known constant at fixed margins. The covariance annihilates these directions. A perturbation around a four-edge cycle, $+,-,+,-$, can be detected while every end count is fixed. The first response is a mean and the next is a connected comparison. Neither requires a gas of microscopic particles in thermal equilibrium.

For example, two row sites and two disjoint column sites with unit margins permit two matchings. Their weight ratio is $R=B_{11}B_{22}/(B_{12}B_{21})$. The probability of the first is $R/(1+R)$, and the derivative in $\log R$ is $R/(1+R)^2$. Endpoint rescalings cancel completely. If geometry changes only through such factors on a fixed catalog, there is no change in conditional network probabilities. To select a frame that way one needs changes in genuine ratios, in what is held, or in a separately specified evidence term.

This is one reason to keep the two classical limits of Entry 1124 separate. Fluctuations in relation counts, for example relative noise of order $1/\sqrt{\langle N\rangle}$ for an unconditioned Poisson edge, use a counting scale $\epsilon$. Destructive interference of routes uses an action scale $\alpha$. A statistical model may relate the two. Their units and roles do not identify them automatically.

<a id="part-4"></a>

## 4. If the geometry is allowed to settle with the reference

The following is a new conditional calculation. It tests the move from a prescribed leaf to a relaxed leaf. III.11(d) is a statement on a restricted family, and does not itself claim the relaxed result.

### 4.1 Set up a problem with no hidden scale adjustment

On the unit lift sphere let $\langle\cdot\rangle$ denote its uniform average and let $V_0=2\pi^2$. Take $M=3V_0/(8\pi)$ in geometric units so the unit round metric is stationary in scale as well as shape for uniform neutral matter. Use half of both integrals for duplicated even data on the quotient. Use $t$ for rapidity, $z_1=x+iy$. Moving to the new round coordinates, the old uniform marked mass has relative density

$$
 r_t(z)=|\cosh t+z_1\sinh t|^{-4},\qquad \langle r_t\rangle=1.
$$

Allow all smooth positive scale fields $h=\psi^4q$ in these coordinates. The source-volume calibration refers to the original uniform records. Transforming **both** terms in III.11 gives the dimensionless cost

$$
 j(\psi,r)=\mathcal J/M
 =\left\langle\psi^2+\frac43|\nabla\psi|^2-2r\log\psi+\frac13 r\log r\right\rangle .
$$

In fact the physical-to-record volume ratio in these coordinates is $\psi^6/r$. The last term would be lost by resetting the calibration after every move. At $\psi=1$, $j-1=\frac43\log\cosh t$ for this uniform example. That is the **frozen** price. The relaxed profile solves

$$
 (1-\tfrac43\Delta)\psi=r/\psi .
$$

Positive bounded $r$ near one gives a smooth positive solution by the invertible linearization, and strict convexity ensures it is the minimum. Constraining total volume to its baseline gives the same leading coefficient below because the linear perturbation in the reduced coordinates has zero mean.

**Global sign check.** Let $b=\langle\psi^6\rangle$ and $p=\psi^6/b$. By the sharp round-sphere Yamabe inequality [1],

$$
 j\ge b^{1/3}-\tfrac13\log b+\tfrac13 D_{\rm KL}(r\Vert p)\ \ge 1.
$$

Equality requires $b=1$, a round conformal extremizer and $p=r$. In particular, multiplying both $r$ and the metric volume by the appropriate pullback under a conformal diffeomorphism preserves the optimization. An ordinary round conformal push of a uniform population can be followed exactly at zero excess cost.

### 4.2 The transfer coefficient of each harmonic

Put $r=1+\delta,\ \psi=1+f$ with $\langle\delta\rangle=0$. To quadratic order

$$
 j-1=\left\langle 2f^2+\tfrac43|\nabla f|^2-2\delta f+\tfrac16\delta^2\right\rangle .
$$

On a degree $n$ harmonic with $-\Delta=\lambda_n=n(n+2)$, the best $f$ and the remaining cost coefficient are

$$
 f_n=\frac{\delta_n}{2+4\lambda_n/3},\qquad
 c_n=\frac16-\frac{1}{2+4\lambda_n/3}
     =\frac{\lambda_n-3}{3(2\lambda_n+3)}.
$$

The first harmonic costs zero after relaxation. All degrees $n\ge2$ cost something. This is also visible in the relation table. The uniform row operator has eigenvalue $p_n=3/(4\lambda_n+3)$. Thus $f_n=p_n\delta_n/(1+p_n)$ and $c_n=1/6-p_n/(1+p_n)$. The same spectrum will reappear in the free propagator.

### 4.3 The first surviving cost is quartic

Expansion gives

$$
 r_t=1-4tx+t^2(10x^2-2y^2-2)+O(t^3).
$$

The first-order change is precisely that of the ordinary conformal density

$$
 r_R=(\cosh(4t/3)+x\sinh(4t/3))^{-3}
 =1-4tx+t^2(32x^2/3-8/3)+O(t^3).
$$

Undo that conformal motion. The scalar-curvature integral and relative-entropy term are invariant under the simultaneous change of coordinates, and the space of conformal scale fields is preserved. The remaining relative density is

$$
 1+t^2D+O(t^3),\qquad D=\tfrac23(1-x^2-3y^2).
$$

It is a pure degree-two perturbation with $\langle D^2\rangle=2/9$, using $\langle x^2\rangle=1/4,\langle x^4\rangle=1/8,\langle x^2y^2\rangle=1/24$. Since $c_2=5/57$ and reflection makes the optimum even in $t$,

$$
 \boxed{\min_\psi j(\psi,r_t)-1=\frac{10}{513}t^4+O(t^6).}
$$

A first-order change in where the matter is read can be absorbed by the conformal response. The first remaining density distortion is a quadrupole of order $t^2$. Squaring that distortion costs order $t^4$. This is different from the phase-polygon fourth moment of the previous review.

### 4.4 Does the gravity base remember the signs?

There are distinct experiments. Let $r_e(z)=[r_t(z)+r_t(-z)]/2$ be the population available if the new observer retains only event counts. In the second row below both the source and its reference measure are taken on those events.

| What is allowed to settle | Excess over baseline, per unit mass |
|---|---:|
| All lifts, free conformal scale | $(10/513)t^4+O(t^6)$ |
| Event records only, with their own volume calibration, even scale | $(110/171)t^4+O(t^6)$ |
| Even metric, but the upstream matter action keeps the calibrated lift labels | $(2/3)t^2+O(t^4)$ |
| Frozen round leaf with calibrated lift records | $(4/3)\log\cosh t$ |

For the second row the degree-two coefficient is now $10x^2-2y^2-2$, of mean square $22/3$. For the third row the even metric sees exactly the same forcing as in the second. The **difference of their optimized costs** is exact,

$$
 \boxed{\min_{\psi\ {\rm even}}j(\psi,r_t)-\min_{\psi\ {\rm even}}j(\psi,r_e)
        =\tfrac13D_{\rm KL}(r_t\Vert r_e).}
$$

Indeed, the remaining terms pair only with even functions. This divergence lies between zero and $\log 2$ before division by three. It equals the mean information about the sign relative to a fair sign conditional on the event. It equals $2t^2+O(t^4)$ before division by three because $\langle(-4x)^2\rangle=4$.

**The point for Law I.** The same even geometry for a given trial $T$ can coexist with a different cost of choosing $T$. The missing sign information can influence which rendering settles while contributing no variation with respect to the even scale at fixed $T$ in this example. This is a calculable version of a distinction surviving in the selection action after it disappears from a particular gravitational source. Law I(a) by itself does not decide the upstream calibration. For the richer reading of Law I(b) I would investigate row three first, alongside row two as its control.

As a diagnostic, if one independently assigns a local frame weight proportional to $\exp[-\beta M(j-1)]$ with a smooth prior, typical small displacements scale as $(\beta M)^{-1/4}$ in the quartic cases, versus $(\beta M)^{-1/2}$ in the quadratic case. The statements concern scaling about this saddle, not global normalization over a noncompact family. The two readings of what gets discarded change an entire fluctuation law.

**Numerical check.** I minimized the full nonlinear functional using spherical harmonics through degree 12 in the symmetry sector. The first complex component of a uniform $S^3$ is uniform in a disk, so a radial polynomial and angular Fourier basis suffices. The code uses quadrature and Newton iteration, independently of the perturbative minimization.

| Rapidity | All lifts, excess divided by $t^4$ | Folded records, same quantity |
|---:|---:|---:|
| 0.120 | 0.01941443 | 0.61974327 |
| 0.060 | 0.01947344 | 0.63723477 |
| 0.030 | 0.01948824 | 0.64175464 |
| 0.015 | 0.01949194 | 0.64289416 |
| Analytic limit | 0.01949318 | 0.64327485 |

These are dimensionless model calculations. They apply to a reference displacement of a uniform **recorded** sphere, with the specified neutral action and normalization. They do not establish a universal quartic law for localized matter or for all perturbations of the cubic.

<a id="part-5"></a>

## 5. From one instantaneous leaf to Law I in spacetime

### 5.1 Where the full Einstein equations enter

With units restored write $\kappa_G=8\pi G_N/c^4$. For each unit timelike $u$ at $x$, exponentiate its orthogonal three-plane in a normal neighborhood. The resulting hypersurface has zero extrinsic curvature at $x$, regardless of distant expansion. The Gauss identity there is ${}^{(3)}R_u=2G_{ab}u^au^b$ [2].

**A possible closure.** Require the neutral inverse-row rule at the level of the local operator on every such rest slice, using the energy $T^{\rm eff}_{ab}u^au^b$ of the *same* material response. Include electromagnetic fields in this total if they have not been separated out. Allow a common constant volume term. In geometric units the multiplication term of the inverse is then required to be $2\pi T^{\rm eff}(u,u)+\Lambda/4$ after the normalization of §2. Equivalently

$$
 {}^{(3)}R_u=2\kappa_G T^{\rm eff}(u,u)+2\Lambda .
$$

With these premises, $B_{ab}=G_{ab}+\Lambda g_{ab}-\kappa_GT^{\rm eff}_{ab}$ satisfies $B(u,u)=0$. The ten components all follow. For example use the rest direction, the six boosts with velocities $\pm b e_i$, and three with velocities $b(e_i+e_j),\,i<j,\ 0<b<1/\sqrt2$. Undo the known Lorentz normalizations. Sums and differences fix the diagonal and time-space terms, then the last three fix the spatial cross terms. This gives a finite consistency test. Check further directions to test whether the data even come from a common tensor.

**What this adds to Count 5.** The proposed new premise is a test on the inverse of a conditional relation table. The polarization argument is already there. The link rule in a single conformal seed proves no theorem about the availability of these observers or the compatibility of all their tables. A germ of the metric does not determine a global Green function. In a finite region boundary sources or a boundary response are needed. A positive Markov representation with strictly positive density does not cover a vacuum hole, a signed expectation value or a vanishing denominator. An empty region of Ricci-flat spacetime can carry Weyl curvature and radiation. One cannot infer an absence of waves from an absence of ends. When there is a cosmological term it must either enter the normalization as a common background contribution or be put in the operator explicitly. It is not an output of the ordinary neutral row sum.

This is a **conditional derivation of the spacetime equations** and a more microscopic constraint model. General spacetime dynamics still needs a law for compatible time-dependent links, or a variational principle for an extracted Lorentzian metric. The ordinary initial-value formulation requires the momentum constraint and evolution as well as the Hamiltonian constraint. A local Lorentzian metric and all-observer compatibility are large inputs. No theorem here constructs them from one cubic.

### 5.2 A constrained action with a variable base

Use Law I as stated in I's remark `rem:lawI`. A determinant-normalized complex line gives two signs. The gravity integrand descends once to the selected base. An admissible change transports observer, sources, pairing and boundary conditions together. For a family of inequivalent choices, distinguish the following three operations.

1. **Relabeling** carries the whole experiment with it and is a gauge equivalence of that description.
2. **Selection** compares different renderings with stated data held. It can change the partition and the available spacetime.
3. **Averaging** over the selected options requires an ensemble or coherent combination rule. It is a further physical choice.

Work in a smooth sector with a regular four-dimensional base, pulled back to one comparison manifold. Denote the richer local data, network and clocks by $Y$, matter by $\Psi$, and the selection by $\Pi$. Let $\mathcal H^{ab}[Y,\Pi]$ be the inverse metric extracted after descent. In units $c=1$, a useful parent action is

$$
 S=S_{\rm up}[Y,\Psi,\Pi]+
 \frac{1}{16\pi G_N}\int\sqrt{-g}(R-2\Lambda)
 +\frac12\int\sqrt{-g}\,\tau_{ab}(\mathcal H^{ab}-g^{ab}).
$$

Boundary measures and the appropriate gravitational boundary term are understood. $S_{\rm up}$ contains all material and physical selection terms, with any metric dependence here routed through the displayed variables. For a piece explicitly depending on $g$, add its direct Hilbert stress. Duplicated local integrands on a two-sheeted lift carry one half. A relative sign or a global spin sector need not duplicate a scalar observable.

Varying $\tau,g^{ab}$ gives $g^{ab}=\mathcal H^{ab}$ and $G_{ab}+\Lambda g_{ab}=8\pi G_N\tau_{ab}$. Varying $Y,\Pi$ gives

$$
 \delta S_{\rm up}+\frac12\int\sqrt{-g}\,\tau_{ab}\delta\mathcal H^{ab}=0.
$$

In particular the same stress acts on the reference and on whatever changes the shape. This gives a force-balance equation for $\Pi$. If the extraction has an onto differential and the upstream equations vanish on its kernel, $\tau$ is the unique stress obtained by varying the retained action on the metric. If only a restricted set of metric variations is accessible, a component annihilating all such variations is undetermined by the upstream law. Keeping just the restricted variations cannot establish the full Einstein equation with a uniquely specified source.

For a single regular stationary option the envelope identity gives the first derivative of the eliminated action by holding the extremizing choice fixed. Its **second** derivative already sees neighboring options. With $y$ the adjustable variables and with gauge zero modes removed,

$$
 S_{\rm eff,gg}=S_{gg}-S_{gy}(S_{yy})^{-1}S_{yg}.
$$

A zero stiffness invalidates this expansion. Section 4 provides an example. If the base topology changes, use a separate sector. A stationary action doesn't put a proportion of gravitational force into each sector. That requires a measure and an observation rule.

The contracted Bianchi identity requires conservation of the complete source. Diffeomorphism invariance of the common action, including apparatus and conditioning fields on shell, is the route to it. An arbitrary prescribed series of postselections generally fails this test. An endpoint weight is a dimensionless number. To insert one into a spacetime action one must give its units, what interval or records it counts, its covariance, and how the records vary. Adding $J$, the network functional and the Einstein term as three independent copies of the same curvature would count it repeatedly. The parent functionals above are alternative roles or restrictions of the terms, not a prescription for summing them.

### 5.3 An explicit model for what holds the volume

This subsection is a proposal for the specific concern in Entries 1124 and 1171. It goes one step beyond the stationary calculation, and it also reveals a difficulty.

Take the spatial geometry to be round with scale $a$, unit coordinate volume $V_0$, lapse $N$, no $\Lambda$. Use $c=1$, now retaining $G_N$. Put $C=3V_0/(8\pi G_N)$. The time-symmetric integrated curvature in energy units is $Ca$. On the event quotient $V_0=\pi^2$. Let the scaffolding carry a held total count $k=M/\epsilon$. In a trial configuration assign the mean $Ca/\epsilon$. The cost of the observed total relative to its best Poisson fit, multiplied by $\epsilon$, is exactly

$$
 D(a)=Ca-M-M\log(Ca/M)\ge0 .
$$

This uses an **open** mean compared with a **held** total. Assigning the off-shell mean $Ca/\epsilon$ is an assumption. The on-shell equality of mass and curvature cannot establish it. It tests the total only. Conditioning on detailed spatial margins is stronger.

A particularly economical proposed homogeneous action is

$$
 S_{\rm hom}=\int dt\left[-Ca\dot a^2/N+N D(a)\right].
$$

The kinetic term is the ordinary closed Einstein kinetic term. The static potential is the above likelihood cost with the sign shown. The field of the lapse has to be varied. The two static equations are $D=0,\ D'=0$ and they agree automatically at $a_*=M/C$. The exact constraint $Ca(\dot a/N)^2+D(a)=0$ forces the held homogeneous sector to be static. This is a constrained sector, not a demonstration of damped return from arbitrary initial data. The sign, the kinetic term, the Poisson law and the identification of its mean are choices. With that choice no second adjustable value of $\Lambda$ is needed. It also predicts an extremely restrictive constraint on changing the scale if $M$ is strictly held.

**What stress did we really introduce?** Rewrite $D=Ca-U(a)$ with $U=M[1+\log(a/a_*)]$. The effective energy density is $U/(V_0a^3)$ and the isotropic pressure is $-U'/(3V_0a^2)$. Thus at the stationary solution

$$
 \rho_*=\frac{3}{8\pi G_Na_*^2},\qquad p_*=-\rho_*/3 .
$$

A variation of the scaffolding energy has supplied exactly the required pressure. It has a physical cost. In a neighborhood of the solution, treating this as a local single barotropic material gives $dp/d\rho=-1/2$ at the solution. That gives a short-wavelength instability in the naive fluid continuation. A global count constraint need not be a local fluid. One has to derive its response to inhomogeneous deformations.

A useful test if the relations carry shear is the short-wavelength isotropic elastic approximation [3]. With shear modulus $\mu_s$, $c_T^2=\mu_s/(\rho+p)$ and $c_L^2=dp/d\rho+4c_T^2/3$. At the above value, $3/8<c_T^2\le1$ makes both squared speeds positive and at most one. This interval is a **target** for a derivation from links, not a solution by stipulating a solid. In particular a pure log-volume cost cannot provide a static shear modulus at fixed volume. One can test a trial network under a volume-preserving strain $b_{ij}(\gamma)$ using

$$
 \partial_\gamma^2\log Z=
 \left\langle\sum N_{ij}b''_{ij}\right\rangle+
 \operatorname{Var}\!\left(\sum N_{ij}b'_{ij}\right).
$$

The sign of the physical modulus depends on the sign of the action and whether the network can relax. The stress must also be tested against III's lapse law. It is unsafe to keep $F_3$ unchanged if a new response modifies the clock or anisotropic stress.

**The hard scale test.** This construction predicts $a_*=8G_N M/(3\pi c^2)$ on the projective space when $M$ is a mass. It gives the linear closure law of III.11(e), not its desired mass–radius relation for the visible disk. It fixes a ratio involving $G_N$, not the gravitational constant. If $a^2=kG_NM_b/(cH_0)$ is used for the galaxy, the required count mass is $3\pi c^2 a/(8G_N)$, proportional to $\sqrt{M_b}$ at fixed $k,H_0$. In particular the two masses cannot coincide over a family. The drafts' own 505 AU versus 20.8 kpc comparison makes this a large discrepancy. Calling all of it “scaffolding” supplies no independent evidence that it is there. A calculation of the participating total from record statistics, before using the galaxy radius, is necessary.

For III.12 keep the exact equation from the clock variation, $\lambda K=0$. A volume can happen to be constant even where its reaction multiplier is zero. Only the active nonzero branch directly gives $K=0$. The new homogeneous toy and III's constrained clock have different off-shell actions and can have different perturbations.

<a id="part-6"></a>

## 6. Why a quarter turn, why action, and why a cosine?

The starting point is stronger than it might appear. Paper I already fixes a unique isotropic phase generator on its odd column up to rate. It already has a contact connection, a local Hamiltonian lift and a conditional refinement argument. Network 18(e) already gives the exponential of a rest phase by putting $-i$ on a link and $\epsilon=\hbar/t$. The missing question is why those choices work, and how a closed pair of moving routes acquires the right phase.

### 6.1 A unitary reading of unresolved counts

**Conditional proposition.** Suppose an unresolved element acts linearly on the active comparison column by $Q$, commuting with the full $U(2)$ stabilizer. It has no preferred polarization. Let $X\ge0$ count the dimensionless exposure of a history segment. Give $k$ indistinguishable insertions the same exponential weights as the open network expansion. Suppose the alternatives remain coherent. Their response is

$$
 U(X)=\sum_{k=0}^\infty\frac{X^kQ^k}{k!}=e^{XQ}.
$$

These weights also arise by integrating $k$ ordered insertion times with a constant local rate over a time simplex. They compose exactly when a segment is split into two. No frequency distribution has been assumed.

Require the response of the entire unresolved segment to preserve the recorded quadratic norm for every $X$. Differentiating at zero forces $Q^\dagger=-Q$. The real commutant in I is $aI+bJ$ with $J$ the active quarter turn. Consequently $a=0$. If an elementary insertion has unit response, $Q^\dagger Q=I$, so

$$
 \boxed{Q=\pm J,\qquad U(X)=\cos X\,I\ \pm\sin X\,J.}
$$

Equivalently absorb any nonzero $|b|$ into exposure. Time orientation and the positive-frequency convention choose the sign. This gives a reason for the factor $-i$ of Network 18(e) in this coherent exponential model. Norm preservation of the **sum** is the restrictive input. Norm preservation of each elementary factor alone allows any angle. With several noncommuting polarizations one obtains a time-ordered unitary matrix and extra comparison data.

**Failure test.** A Poisson random count with mean $X$ and a unit phase $e^{i\theta}$ per count instead has average $\exp[X(e^{i\theta}-1)]$, of modulus $\exp[X(\cos\theta-1)]$. At a quarter turn this loses contrast as $e^{-X}$. A truly normalized stochastic average of quarter turns destroys exactly the behavior one needs. There is no general justification for deleting that damping after doing an incoherent average. In the construction above the exponential series is the *coherent transport rule*. The statistical count of §3 weights possible scaffolds. The mathematical distinction is experimentally meaningful.

### 6.2 The exposure of a moving body

Now assume a pointlike massive probe, future timelike motion, a local additive real clock, reparametrization invariance and no additional vector, acceleration, curvature or spin couplings at leading order. A Lorentz scalar of its tangent that is homogeneous of degree one can only be a constant times $\sqrt{-g_{\mu\nu}\dot x^\mu\dot x^\nu}$. Thus a mass standard calibrated by rest energy $mc^2$ gives a trial history the exposure $X=mc^2\int d\tau/\alpha$, if response rate is linear in rest energy.

One reason for linearity is composition of coincident noninteracting clocks. If their phases multiply and a composite of energy $E_1+E_2$ is interchangeable with the product for all proper durations, its continuous frequency obeys $\omega(E_1+E_2)=\omega(E_1)+\omega(E_2)$. Hence $\omega(E)=E/\alpha$. An interaction that freely exchanges energy between species supplies a further test. A redistribution $(E_1,E_2)\mapsto(E_1+\delta,E_2-\delta)$ leaving the total clock unchanged for continuous $\delta$ forces equal slopes for the two. This conclusion needs the physical interchangeability premise. A species with no comparison channel need not be fixed by it.

With the negative phase convention the factor is

$$
 U[\gamma]=\exp\!\left(\frac{i}{\alpha}S_m[\gamma]\right),\qquad
 S_m=-mc^2\int_\gamma d\tau .
$$

The rule assigns a phase even to varied timelike trajectories away from the classical orbit. Extremizing $S_m$ gives geodesic motion. A weak metric with $g_{00}=-(1+2\Phi/c^2)$ in $x^0=ct$ gives, for slow motion,

$$
 S_m=\int dt\left[-mc^2+\tfrac12mv^2-m\Phi\right]+\text{higher orders}.
$$

The difference of two such clocks at the same coordinate endpoints eliminates the common rest term. Thus **the same mass** enters the kinetic and passive gravitational phases in this minimal model. A uniform shift of the potential changes both equally. The source mass, which is read from the full network and its stress, need not be an isolated propagator mass. The pair potential in a dynamical gravitational problem must be evaluated once, including the on-shell field action. Summing both test-body potential energies would count it twice.

One may add the gauge endpoint term $q\int A_\mu dx^\mu$ in a convention where it has action units. Additional local scalar couplings, including curvature, are possible when the assumptions are weakened. This construction does not give a photon a rest clock. Light needs a wave phase or a null, constrained first-order action. A relativistic field path integral also includes off-shell configurations not exhausted by timelike point trajectories.

### 6.3 The closed comparison and the unit of action

On the relative bundle of I, write $\mathcal A=d\theta+A$. For two rays carried along different routes and compared in a fixed final apparatus the invariant quantity is the overlap after transport. For a common scalar phase and a separate internal line with Berry one-form $A_{\rm int}$, the real interference term is

$$
 2a_1a_2 |s_{12}|\cos\left[
       (S_2-S_1)/\alpha-\oint_{\gamma_2-\gamma_1}A_{\rm int}
         +\arg s_{12}\right].
$$

Here $a_i$ are positive calibrated magnitudes. $s_{12}$ records any remaining endpoint and marker overlap, omitting the phase already shown. For a two-level ray the geometric term is half the oriented solid angle up to orientation and full turns. Reversing the two paths gives the conjugate. For equal internal transport, no markers and no extra propagation phases the kernel is precisely $\cos((S_2-S_1)/\alpha)$. For open paths use endpoint comparison vectors or parallel boundary frames. A chart-dependent phase on an open path is not an observable.

There is a second derivation of the *units* of this phase. If Hamiltonian evolution preserves the relative connection, take $\omega=\alpha\,dA$ and $H=-\alpha\mathcal A(\widetilde X)$. Cartan's identity yields $\iota_X\omega=dH$. In a Darboux patch $-\alpha A=p_i\,dq^i+dF$, so

$$
 \alpha\,\Delta\theta=\int(p_i\,dq^i-H\,dt)+\Delta F .
$$

One can extend to trial lifts by requiring $\mathcal A(\dot{\tilde\gamma})=-H/\alpha$ on every trial history. This agrees with I's Hamiltonian lifts on solutions. Count the orbital term either here or in $S_m$, never twice. The Hamiltonian formula is a version of prequantization [4]. Its connection does not select a Hamiltonian on its own.

On the fixed-reference spin sphere the circle bundle has one unit of curvature flux. If that is the primitive phase representation,

$$
 \left|\int_{S^2}\omega\right|=2\pi\alpha .
$$

For the ordinary spin orbit with angular momentum scale $j$, the oriented area form $j\sin\vartheta\,d\vartheta\wedge d\phi$ integrates to $4\pi j$. Thus $j=\alpha/2$. Comparing with a measured spin-half standard $j=\hbar/2$ calibrates $\alpha=\hbar$. A higher winding representation changes the integer flux. Alternatively calibrate with one energy-frequency measurement and use the same value in the spin and orbit tests. Geometry explains why the conversion has action units and why the factor of two accompanies the spin sphere. It does not predict a numerical value in joule seconds. Nor is $T^*\mathbb{RP}^3$ globally the six-dimensional space of reference-ray pairs. The former has exact canonical curvature, whereas the latter has the nonzero sphere flux.

### 6.4 Why the paired weights are positive in aggregate

The odd column gives a positive norm at a fixed reference. Suppose unresolved histories at a retained record $x$ contribute vectors $v_p$ and add constructively as vectors before being read. The calibrated terminal-refinement rule of I fixes output weight $m(r)=m(1)r^2$. Hence

$$
 D_x=\left\|\sum_{p\to x}v_p\right\|^2
    =\sum_{p,q\to x}\operatorname{Re}\langle v_p,v_q\rangle\ \ge0 .
$$

A destructive pair contribution can be negative. It is the entire agreeing class that carries the positive weight. For an exhaustive orthogonal terminal partition of an isometric propagation and a unit input, the $D_x$ sum to one. For an admitted subset one conditions on its nonzero total. In a balanced scalar two-arm device the output fractions are $\cos^2(\Delta/2)$ and $\sin^2(\Delta/2)$. A $\pi$-shift exchanges them. The old destructive-fringe question can be asked as a question about which port and which apparatus record are held.

This solves a conditional composition problem. Coherent addition and the equivalence of downstream refinements remain assumptions. The one-path limit removes observable relative phase in that record. It need not select the classical geodesic. A forced detour can be the only admitted path. Stationary phase in a family of admissible histories and loss of interference to records are different mechanisms.

<a id="part-7"></a>

## 7. An explicit propagator from the relation operator

### 7.1 A minimal matter evolution law

The same geometry as §2 supplies $L=2\pi\rho(P^{-1}-I)=-\Delta_h$ in the neutral case. Work on a time-independent regular slice. The natural spatial inner product here uses $dV_h$. $P$ itself is reversible in $dm=\rho\,dV_h$. This explains the position of the factor $\rho$. Omitting it in inhomogeneous matter gives a different generator.

Assume norm-preserving, linear, first-order time evolution. For a scalar free response require that its spatial generator use the local inverse-row form, be second order, with no drift, vanish on a constant and have one universal kinetic coefficient for a given species. This excludes other spectral functions of $P$, which generally give nonlocal or higher-order motion. Then $i\alpha\partial_t\Psi=(bL+V)\Psi$. A local plane wave has $p=\alpha k$ as the translation generator, $E=bk^2$ and velocity $2bk/\alpha$. Matching $v=p/m$ fixes $b=\alpha^2/(2m)$.

Equivalently an upstream order field on the active column can have the real action

$$
 I_{\rm wave}=\int dt\,dV_h
 \left[\frac{i\alpha}{2}(\Psi^\dagger\dot\Psi-\dot\Psi^\dagger\Psi)
 -\frac{\alpha^2}{2m}|\nabla\Psi|^2-V\Psi^\dagger\Psi\right].
$$

For $\Psi=\sqrt n\,e^{i\theta}u,\ u^\dagger u=1$, the first term is $-\alpha n(\dot\theta+\operatorname{Im}u^\dagger\dot u)$. The kinetic density separates into

$$
 |\nabla\sqrt n|^2+n|\nabla\theta+\operatorname{Im}u^\dagger\nabla u|^2
 +n\|(I-uu^\dagger)\nabla u\|^2.
$$

The first-order term is a population times the phase connection. The last term is a ray-space metric. The middle term measures the phase current. Thus a single field contains the density, the relative phase and the Bloch geometry. For constant $u$ the two real equations, with $S=\alpha\theta$, are

$$
 \partial_t n+\operatorname{div}(n\nabla S/m)=0,\qquad
 \partial_t S+\frac{|\nabla S|^2}{2m}+V-\frac{\alpha^2}{2m}
 \frac{\Delta_h\sqrt n}{\sqrt n}=0
$$

away from nodes. The amplitude-gradient coefficient follows from the quadratic kinetic form. A nonlinear density term would change the result. A real spinor on a curved spatial manifold needs a spin connection and the $D^2$ operator of II. The scalar calculation does not replace that spinor theory.

In a scalar channel the resulting propagator is

$$
 \boxed{U(T)=\exp\!\left[-\frac{iT}{\alpha}
   \left(\frac{\alpha^2}{2m}\,2\pi\rho(P^{-1}-I)+V\right)\right].}
$$

This equation exhibits the extra choice between a real smoothing and a coherent rotation generated by the same operator. A causal spacetime propagator would also need a choice of relativistic field equation and boundary condition. The exponential is the nonrelativistic initial-value propagator.

### 7.2 Phase of general trial routes in a flat patch

In a flat patch with scalar $V$, separate the kinetic and potential exponentials by time slicing. The Fourier transform of the free multiplier $\exp[-i\alpha k^2\delta t/(2m)]$ gives the free kernel, with a positive convergence regulator. Each step contributes

$$
 \left(\frac{m}{2\pi i\alpha\,\delta t}\right)^{3/2}
 \exp\!\left[\frac{i}{\alpha}
  \left(\frac{m|x_{j+1}-x_j|^2}{2\delta t}
    -V(x_j)\delta t\right)\right].
$$

Inserting the intermediate position resolutions gives a sum over **all intermediate choices**. It is not necessary to assume the action phase of every broken path separately. It follows from this generator, time slicing and the Fourier integral. At any fixed number of equal steps the common phase cancels in the paired weight. The remaining phase is the cosine of the discrete action difference divided by $\alpha$. For smooth bounded potentials the operator product limit supplies a precise version of the evolution. Oscillatory integrals, including the free prefactor, are not a uniform positive measure on paths. In curved charts the measure and additional propagation phases must be kept. There is no global claim that a bare cosine of the classical proper-time action exhausts every field-theory kernel.

### 7.3 A closed-leaf test that includes the long way around

One can avoid choosing a path measure on the curved leaf by first solving the spectral problem. For a round sphere of radius $\ell$, $\rho=3/(8\pi\ell^2)$ in the neutral static constraint model, and the row eigenvalues are as in §4. For the free scalar put $\tau=\delta+i\alpha T/(2m\ell^2)$, $\delta>0$. The exact kernel with respect to physical volume is

$$
 K(\chi;\tau)=\frac{1}{2\pi^2\ell^3\sin\chi}
 \sum_{n=0}^\infty (n+1)\sin((n+1)\chi)e^{-n(n+2)\tau}.
$$

The radial eigenfunctions are $\sin((n+1)\chi)/\sin\chi$. Their value at zero and the $(n+1)^2$ multiplicity fix the normalization. Orthogonal projection onto each mode gives the composition law immediately. Shift the index by one and differentiate the Poisson-summed Gaussian to obtain

$$
 \boxed{K(\chi;\tau)=\frac{e^\tau}{\ell^3(4\pi\tau)^{3/2}}
  \sum_{k\in\mathbb Z}\frac{\chi+2\pi k}{\sin\chi}
  \exp[-(\chi+2\pi k)^2/(4\tau)].}
$$

The code compares both sums at real and complex times. Continue to the real-time boundary in the regulated or distributional sense. The free action in the phase of term $k$ is $S_k=m\ell^2(\chi+2\pi k)^2/(2T)$. The common factor cancels from the relative phase, but the signed focusing factor remains. At a caustic take the full spectral limit. Individual terms can be singular.

For a scalar on the event quotient use $K(\chi)+K(\pi-\chi)$ integrated on one fundamental domain. An odd flat line sector uses the minus sign. These are different topological choices. The image sign is not an arbitrary probability weight. The winding index on the sphere distinguishes geodesic travel, not distinct homotopy classes of $S^3$.

**A simple direct prediction within this toy.** Resolve the shortest direct arc $\chi$ and the shortest antipodal image arc $\pi-\chi$, for $0<\chi<\pi/2$, using an apparatus that coherently selects the corresponding contributions. The difference is

$$
 \frac{\Delta S}{\alpha}=\frac{m\ell^2\pi(\pi-2\chi)}{2\alpha T}.
$$

Both short-arc prefactors are positive. The even and odd sectors interchange constructive and destructive cross terms. Unequal prefactors by themselves prevent complete cancellation. This is an explicit meeting of the projective identification, the spatial relation operator and the old closed-history question. The derivation did not quantize a fluctuating spacetime.

<a id="part-8"></a>

## 8. Does quantum phase feed back into gravity?

### 8.1 A source that knows the difference between a record and a weight

In the simplest kept-data model of II, $\Psi=\sum_i c_i|x_i\rangle|a_i\rangle$ gives the reduced matrix $\varrho_{ij}=c_i\bar c_j\langle a_j|a_i\rangle$. For a metric variation coupling only to $\hat T\otimes I$, the source is $\operatorname{tr}(\varrho\hat T)$ for a normalized state. The apparatus can erase the off-diagonal contributions. For a source diagonal in the two position alternatives the interference term is absent already. Orthogonality, records and the matrix elements of the source are three different reasons that a phase may fail to gravitate.

A more general route is to let the metric also change the marker, the comparison and the admissible preparation. An illustrative causal expectation prescription uses the comparison of two evolutions

$$
 \mathcal Z[g_+,g_-]=\operatorname{Tr}\left(U[g_+]\varrho_{\rm in}U[g_-]^\dagger\right),
 \qquad W=-i\alpha\log\mathcal Z .
$$

With a common normalized initial state and unitary dynamics, $\mathcal Z[g,g]=1$. Vary one metric **before** matching them. If $\delta S_m=-\tfrac12\int\sqrt{-g}T_{ab}\delta g^{ab}$, insertion on the forward history gives

$$
 -\frac{2}{\sqrt{-g}}\left.\frac{\delta W}{\delta g_+^{ab}}\right|_{g_+=g_-=g}
 =\langle T_{ab}\rangle_g.
$$

This is the closed-time-path expectation construction [5] applied to the present question. It uses the full retained dynamics, including the apparatus if it exchanges energy. The logarithm of a single postselected amplitude generally gives a complex conditional response. Inserting a terminal effect only on selected runs is a different problem. It need not give a real conserved source. A gravity theory conditioned on a record must give a rule for the other records and their energy transfer. None of the cosine identities establishes that rule.

### 8.2 A neighboring rendering can transmit a phase and return with no record

Held distinguishes a strictly additive common potential from an alternative-dependent relation. There is a useful third description to test. One **shared dynamical mode** can visit different configurations and return to the same final state. No lasting record of the alternative is required for a nonadditive phase.

Take one stable relative displacement $y$ of a selected frame, with inertia $\mathcal I>0$, frequency $\omega>0$, and $k=\mathcal I\omega^2$. Let two bodies have stationary alternatives $i,j\in\{0,1\}$ during a hold time $T$, with coupling $J_{ij}=A_i+B_j$. Consider

$$
 H_{ij}=\frac{p_y^2}{2\mathcal I}+\frac{k}{2}y^2-J_{ij}y.
$$

The inertia and the possibility of coherent evolution are new inputs. Completing the square moves the origin by $J_{ij}/k$ and lowers the energy by $J_{ij}^2/(2k)$. On a full number of oscillator periods, $T=2\pi n/\omega$, the shifted oscillator evolution is the same scalar $(-1)^n$ on every oscillator state. The remaining matter phase is $TJ_{ij}^2/(2k\alpha)$. In particular

$$
 \boxed{\Delta=\phi_{00}+\phi_{11}-\phi_{01}-\phi_{10}
 =\frac{T}{k\alpha}(A_0-A_1)(B_0-B_1).}
$$

It survives even though the mode has returned exactly. For an initial oscillator ground state at a general time the branch-overlap magnitude is

$$
 |s_{JJ'}|=\exp\left[-\frac{(J-J')^2}{2\mathcal I\alpha\omega^3}
 (1-\cos\omega T)\right].
$$

This follows from the separation of the two displaced coherent states. It generally gives correlated dephasing. The independent marker formula in Held applies only if the markers factor in the way assumed there.

A fixed classical potential with strictly additive phases gives $\Delta=0$. A classical random mixture of product unitaries cannot entangle a separable input. The example uses a coherent mediator, or equivalently a nonlocal effective two-body phase after elimination. The metric need never be in a superposition of distinct **final** recorded values. This is a concrete way to distinguish the questions “how many backgrounds are recorded?” and “what phase can a common background dynamics mediate?” It does not establish that a metric selection variable is quantum. A proposal with a single prescribed classical field has no right to this oscillator's phase without additional dynamics.

### 8.3 A test tied directly to the leaf

In a weak, static **pair-interaction** reading of III, for geodesic separations $\chi_{ij}$ between two compact sources and $F_3=\cos(2\chi)/\sin\chi$, the dynamical phases give

$$
 \Delta_{\rm leaf}=\frac{G_N m_A m_B T}{\alpha\ell}
 \left[F_3(\chi_{00})+F_3(\chi_{11})-F_3(\chi_{01})-F_3(\chi_{10})\right].
$$

This is a mixed finite difference. It cancels every arbitrary one-body phase and the constant mode of the potential. It respects $\chi\mapsto\pi-\chi$. For small separation $d=\ell\chi$, $F_3/\ell=1/d-11d/(6\ell^2)+O(d^3/\ell^4)$. In a collinear layout where all the $A$ positions lie to one side of all the $B$ positions the linear distance term is additive and cancels too. A transverse layout is more sensitive to that correction. At laboratory distances on a galactic leaf this effect would be tiny. The bigger question is which source prescription permits any mixed phase at all.

For equal initial amplitudes, concurrence without markers is $|\sin(\Delta/2)|$. With two independent equal marker overlaps $s$ it is $\max(0,s|\sin(\Delta/2)|-(1-s^2)/2)$, as in the updated Held. At $\Delta=\pi$ the threshold is $s>\sqrt2-1$. For a mode that returns after one period one can in principle arrange a large phase with its own final overlap equal to one. The measured outcome could still be degraded by external marks. The new experiment is to vary hold time and external marking independently and compare a fixed additive field, the smooth static pair law and a response with recurrences. One needs calibrated non-gravitational backgrounds before assigning any signal to gravity.

<a id="part-9"></a>

## 9. The Higgs question in the author's original terms

### 9.1 Recovering the angular formula

Entry 175 actually proposed a product. With $b=\theta_W/2$, it simplifies **exactly**,

$$
 (1+\cos(a+b))(1-\cos(a-b))=(\sin a-\sin b)^2.
$$

For the complementary angles this is $(\cos\theta-\cos\theta_*)^2$ with $\theta=\pi/2-a,\ \theta_*=\pi/2-b$. Keeping the very same $b$ after complementing the first argument would change the model. Entries 444, 487 and 493 ask whether an ordinary, persistent room conditions the choice of that potential. Entries 1123–1126 suggest retaining correlations with modes that never themselves become ordinary spatial dimensions.

The mass curvature explains the old numerical guess. With a canonically normalized small displacement $h=f(a-b)$ and potential density $\Lambda_H^4(\sin a-\sin b)^2$,

$$
 m_h^2=\frac{2\Lambda_H^4}{f^2}\cos^2 b
       =\frac{\Lambda_H^4}{f^2}(1+\cos\theta_W).
$$

Only when $\Lambda_H^4/f^2=m_Z^2$ is imposed does this become the proposed mass ratio. The potential alone has yet to say which orbit the gauge fields act upon. In conventional angular coordinates on a four-sphere with $ds^2=f^2(da^2+\sin^2a\,d\Omega_3^2)$, the weak orbit radius is $f\sin a$. The sine potential is then nonsmooth as a function of Cartesian doublet components at vanishing orbit radius for nonzero $\sin b$. If $a$ is a latitude with orbit radius $f\cos a$, smoothness and the derivative of the vector masses are different. One must specify both the potential and kinetic metric. Zero field, zero orbit radius, and zero vacuum energy are three different conditions.

For example if $\theta$ really is colatitude and $V=\Lambda_H^4(\cos\theta-\cos\theta_*)^2$, the ordinary round-orbit formulas give $m_h^2=2\Lambda_H^4\sin^2\theta_*/f^2$ and $m_Z^2=(g^2+g'^2)f^2\sin^2\theta_*/4$. Their ratio is independent of $\theta_*$. An attractive angular identity need not determine a dimensionless mass ratio.

### 9.2 Why the centered likelihood will not break the symmetry on its own

Use a central reference $T_0$ and a neighbor specified by $b=\tanh r\,\eta$ in the unit complex two-ball, with $\eta^\dagger\eta=1$. In this section $b$ is a vector, not the angle of §9.1. Write $s=b^\dagger b=\tanh^2 r$. A phase-mixed background according to I.45(c) has cost

$$
 C_0(r)=2\log\cosh r=-\log(1-s).
$$

It has its minimum at zero. Adding copies of this same background cannot produce a nonzero displacement. The $U(2)$ symmetry of a centered one-point rule does not by itself give the Higgs mechanism. A thermal distribution can have its radial histogram peaked away from zero merely because shells have more volume. This also does not establish an ordered field.

### 9.3 A constructive possibility from two-record conditioning

Here is an explicit way to make the question about stability of a room affect the outcome. It uses the actual likelihood of Paper I and a new choice of which record a persistent room requires.

1. Draw the neighboring orientation $\eta$ isotropically. At fixed $b$, draw two lifts independently from the I.42 likelihood, with a common phase standard within the pair,

$$
 d\mu_b(z)=\frac{(1-s)^2}{|1-b^\dagger z|^4}\,d\sigma(z).
$$

2. Retain a balanced binary comparison with conditional probabilities $(1\pm\operatorname{Re}z_1^\dagger z_2)/2$. A balanced recombination of two unit columns realizes these probabilities. The labels $1,2$ now index records. If each record loses an independent common phase before comparison, the signal used below disappears.
3. Let each pair share one neighbor. Different pairs can have different isotropically drawn orientations. This separates an unobserved direction from a correlation observable in the selected room.

**Identity.** $\mathbb E_b z=b$. Rotate $b$ to $q e_1$ with $q=\sqrt s$. The transverse mean is zero. Expand $(1-qz_1)^{-2}(1-q\bar z_1)^{-2}$ and use $\mathbb E_\sigma |z_1|^{2n}=1/(n+1)$. The first-component mean is $(1-q^2)^2\sum_{n\ge0}(n+1)q^{2n+1}=q$. Independence conditional on the common neighbor now gives

$$
 \boxed{\mathbb E\,\operatorname{Re}z_1^\dagger z_2=s,\qquad
        p_\pm=(1\pm s)/2.}
$$

After averaging the orientation **each single lift is exactly uniform**, by unitary invariance. Two lifts drawn from *independent* neighboring orientations instead have zero comparison mean. This is a simple experimental distinction between a hidden shared mode and independent randomization. It implements the blizzard picture at the level of a probability distribution.

Let a phase-mixed centering term have weight $a\ge0$ in units of $C_0$ and let $n_+,n_-$ be counts of these comparison outcomes. Define $A=a+n_-$, $B=n_+$, taking $A>0$. Ignoring constants the joint negative log weight is

$$
 V_{\rm sel}(s)=-A\log(1-s)-B\log(1+s),\quad 0\le s<1.
$$

The minimum can be found without fitting a double-well function,

$$
 \boxed{s_*=\begin{cases}0,&B\le A,\\ \frac{B-A}{B+A},&B>A.\end{cases}}
$$

Indeed $V'=[A-B+(A+B)s]/(1-s^2)$. Near the center the leading terms are $(A-B)|b|^2+(A+B)|b|^4/2$. Thus a sufficient excess of positive comparisons reverses the quadratic coefficient and gives a stabilizing quartic. If $A=0,B>0$, the minimum runs to the boundary. The original stable background supplies the opposing cost.

**The old squared difference returns locally.** Set $\cos\theta=\sqrt{1-s}=\operatorname{sech}r$. For an interior minimum,

$$
 V_{\rm sel}(s)-V_{\rm sel}(s_*)=
 \frac{2(A+B)}{1+s_*}(\cos\theta-\cos\theta_*)^2+
 O((\cos\theta-\cos\theta_*)^3).
$$

Exactly, the excess is $(A+B)$ times a binary relative entropy between success probabilities $(1+s_*)/2$ and $(1+s)/2$. This gives both a reason for the local square and an alternative prediction away from the minimum. It does not pick $\theta_W/2$.

**What has to be explained next.** The frequency excess is a condition. A completely unbiased comparison bath with $n_+\simeq n_-$ does not break the symmetry. One should derive how long-lived, mutually checking records generate such an excess, rather than read it off the desired boson masses. An isotropic law of noise with a nonzero variance and a coherent ordered field are physically different. To turn this result into a dynamical potential, one would need coarse-grained spatial cells, a coupling between neighboring cells favoring compatible orientations modulo gauge, a conversion of log weight to energy density and a time derivative term. An inferred parameter from static data is not yet a propagating degree of freedom.

This proposal addresses a **conditional** direction of explanation. It asks which field configurations support a stipulated class of persistent records, then how that field affects the stability of the same records. It does not require a future observer to cause a change in an earlier potential. “Low entropy” and nonzero order have no identity here. A hot equilibrium electroweak crossover is a separate result of thermal field theory [6]. A zero order parameter by itself need not imply an exclusively radiative universe or a particular entropy. The new model must specify what is held and what degrees of freedom are counted.

<a id="part-10"></a>

## 10. Can the photon be the surviving mode and the Z sample a neighbor?

### 10.1 The necessary distinction between a spatial and an internal doublet

The stabilizer of a complex reference acts on a relative displacement $b$ as a complex doublet. That is exactly the right **type** for the following test. There is a major obstruction to identifying it directly with the physical Higgs. If this very $SU(2)$ acts as spatial rotations on a spin column, the commuting complex-linear transformations of one irreducible column are just scalars. A second independent internal $SU(2)$ cannot act there and commute with those rotations. A nonzero actual spatial spinor order would also select a direction.

The cleaner hypothesis is a two-dimensional complex **multiplicity of neighboring responses** on which internal changes of basis act. For example, take two equivalent modes of a scalar network observable with space of responses $W$, and a physical spinning comparison in $S\otimes W$. Rotations act in $S$ and the internal group in $W$. A spin-independent displacement has the form of a map $v\mapsto v\otimes b$. This gives the neighbors an algebraic meaning without giving the Higgs a spatial spin. An eigenspace by itself gives a basis freedom. For physical weak interactions one additionally needs independent local comparison, a connection with nonzero curvature, gauge kinetic terms, charges and chiral couplings. A flat moving basis alone supplies none of those. The existence of an appropriate $W$ in the physical network is open.

### 10.2 The two frame geometries give different mass predictions

Make a **conditional effective-field model**. Let the neighbor variable have the same geometry as one of the two subfamilies in I.45. Use natural homogeneous metrics normalized to $dr^2$ in the radial direction. At fixed central clock the plane sharing $iT_0$ is parametrized by a real timelike unit vector in signature $(4,1)$. Its metric follows by differentiating $(\cosh r,\sinh r\,\eta)$. The complex negative line has the projective metric obtained by also projecting out the phase of the representative. Since this phase is timelike, projection adds a positive term,

$$
 \begin{aligned}
 ds_R^2 &=dr^2+\sinh^2 r\,|d\eta|^2,\\
 ds_C^2 &=dr^2+\sinh^2 r\,|d\eta|^2
                  +\sinh^4r\,|\eta^\dagger d\eta|^2 .
 \end{aligned}
$$

The second metric also follows by substituting $b=\tanh r\,\eta$ into $|db|^2/(1-s)+|b^\dagger db|^2/(1-s)^2$. If using an induced metric with a different overall constant, absorb it into the decay constant $f$. A relative coefficient between radial and angular terms must be specified. The statistical cost alone does not establish either kinetic law.

Choose canonical gauge kinetic terms, coupling constants $g,g'$, ordinary doublet hypercharge $Y=1/2$, and

$$
 D_\mu=\partial_\mu-i(gW_\mu^a\sigma_a+g'B_\mu I)/2.
$$

Take the positive internal metric above, a spacetime kinetic Lagrangian $-f^2g^{\mu\nu}G_{AB}D_\mu X^A D_\nu X^B/2$ with signature $(-+++)$, and a potential density. At a coherent vacuum orientation $\eta_0=(0,1)^T$ and $r=r_*$, set $v=f\sinh r_*$. Write $\xi=0$ for real and $\xi=1$ for complex geometry. The mass quadratic form, suppressing Lorentz contraction and its sign, is

$$
 \frac{v^2}{8}\left[g^2\{(W^1)^2+(W^2)^2\}
        +(1+\xi\sinh^2r_*)(gW^3-g'B)^2\right].
$$

The neutral eigenvectors and their masses are therefore

$$
 \begin{aligned}
 A_\gamma&=(g'W^3+gB)/g_Z,&m_\gamma^2&=0,\\
 Z&=(gW^3-g'B)/g_Z,&m_Z^2&=\tfrac14 g_Z^2v^2(1+\xi\sinh^2r_*),\\
 g_Z^2&=g^2+g'^2,&m_W^2&=\tfrac14g^2v^2 .
 \end{aligned}
$$

The generator $Q=T_3+Y$ annihilates the chosen order. The Z combination rotates its phase. The charged W directions change its ray. That is a precise realization of the intuition. The photon is the gauge direction that **leaves the selected relation untouched**. It is not the vacuum scalar itself. The other gauge directions must move the relation and pay its kinetic cost. Without a gauged connection there is no photon pole from this calculation.

The real target gives equal stiffness to all three directions on the unit sphere. In the complex target the Z direction is exactly the direction that sees the extra term. Define the tree ratio with $\tan\theta_W=g'/g$, independently of the masses,

$$
 \boxed{\rho_{\rm tree}=\frac{m_W^2}{m_Z^2\cos^2\theta_W}
 =\begin{cases}1&\text{real family},\\
 \operatorname{sech}^2r_*=1-s_*&\text{complex family}.\end{cases}}
$$

This offers an unusually sharp way of distinguishing the models. If $\theta_*$ of §9 is provisionally set to half a weak angle near $29^\circ$, the complex family gives roughly $0.94$. The PDG review [7], Eq. (10.87a), gives $1.00031\pm0.00019$ for its one-extra-parameter $\rho_0$ fit after separating Standard Model effects. The quantities require consistent matching beyond tree level. A new tree shift around minus six percent is far too large for that minimal interpretation without major additional contributions. It would be circular to define the mixing angle by this mass ratio and then declare a successful test. If the original **latitude** of Entry 175 is used instead, the complementary angle changes the match again.

Compare the successful real-family ratio with the negative-curvature Higgs effective theories already studied in [8]. The idea of a hyperbolic Higgs target is established literature. The proposed link here is to the distinction between the two selections, their separation of phase from ray motion, and the record statistic of §9. The real choice still has a test. For canonical radial fluctuation $h=f(r-r_*)$, the coupling to a vector pair relative to the ordinary doublet value is $\kappa_V=\cosh r_*$. It exceeds one. In the complex case $\kappa_W=\cosh r_*$, and $\kappa_Z=\cosh r_*+\sinh^2 r_*/\cosh r_*$ with normalization $v\,\partial_h\log m_Z$. Independent coupling measurements are needed. Neither family predicts the gauge couplings.

If the log weight in §9 is converted to an energy density by a constant $\mathcal E$ per coarse-grained unit, the tree curvature at the interior minimum is

$$
 m_h^2=\frac{4\mathcal E(A+B)s_*(1-s_*)}{f^2(1+s_*)}.
$$

This makes the scale still missing from the proposed reversed explanation explicit. A mass, an angle and a vacuum energy cannot all be inferred from the location of one minimum. A constant shift of the potential affects the gravitational equations and needs its own prescription.

### 10.3 Which neighboring spaces can coexist with a massless photon?

For several simultaneous ordered responses $\eta_k$ with positive kinetic weights, the mass of a gauge direction $X$ is a sum of nonnegative contributions proportional to $\|X\eta_k\|^2$, possibly with the extra positive phase term above. A zero eigenvalue requires $X\eta_k=0$ for **every** ordered response. In the defining two-dimensional complex representation, if two such vectors span the doublet then $X=0$. For aligned vectors with the same charges a one-dimensional stabilizer survives.

This is a restriction on the “basis of neighboring universes” idea. Adding many incoherently oriented **classical condensates** will generically give even the photon a mass. A family of unoccupied alternatives or ordinary virtual fluctuations need not act as many condensates. Quantum averaging must respect the gauge identities. A distribution of gauge-equivalent orientations is not a gas of physical ordered vectors. The viable options include a common aligned order, a genuinely shared unbroken symmetry, or different sectors selected in different contexts with a consistent law of comparison. The same protection must survive radiative corrections.

What would make the weak interaction a genuine residue? For retained gauge fields $A$ and latent response coordinates $y$ one can look for a quadratic kernel

$$
 \Gamma_{\rm ret}(p)=\Gamma_{AA}(p)-\Gamma_{Ay}(p)\Gamma_{yy}(p)^{-1}\Gamma_{yA}(p).
$$

The photon direction must stay protected in the full physical transverse two-point function at zero momentum. In a direction that changes the order, integrating out the corresponding phase can already leave a transverse mass term. For example the gauge-invariant local square $f_0^2(\partial_\mu\vartheta-g_Z Z_\mu)^2/2$ gives, after eliminating $\vartheta$ with specified boundary conditions, $f_0^2g_Z^2 Z_\mu(\eta^{\mu\nu}-\partial^\mu\partial^\nu/\Box)Z_\nu/2$, up to the signature sign. This is a familiar phase-compensator mechanism. It supplies no mass to a decoupled photon. A generic Schur complement of stable massive modes alone does not guarantee a positive vector mass or gauge invariance. A physical Z also requires the correct pole, residue, decay channels and couplings to left- and right-handed fields.

**Where I would look next.** Find two scalar response modes in a specified network whose degeneracy is protected and whose projectors vary with local records. Test whether the projected connection has curvature. Then calculate the kinetic coefficients for phase and transverse motion before inserting the observed weak angle. A successful model would have to explain why the internal comparison belongs to the real-family geometry or why the unwanted phase stiffness is suppressed. It should also predict something beyond a choice of the two gauge couplings. The above algebra does not yet deliver a chiral electroweak theory.

<a id="part-11"></a>

## 11. Proposed changes to the papers

### 11.1 A short reply to the R1498 author

> I get Proposition 45(b) as written, with nonnegative weights. Intersect the negative plane with the hyperplane perpendicular to $iT_0$ and call the resulting future unit vector $T$. Completing the plane adds a nonnegative square to each argument of the logarithm. Dropping those squares gives precisely the ordinary real-boost cost, and the plane of $T,iT_0$ attains the bound. Therefore balance minimizes over all planes. Conversely for unbalanced data the global plane optimization always admits a real-family optimum if a minimizer exists. The complex choice still needs a selection principle. Please keep both statements.
>
> The clock interpretation works for the chosen time-zero representatives. The ordinary mean of their finite clock angles need not vanish. On the balanced three-phase set $\pi/6+2\pi j/3$ its value is $-\arctan(\tanh^3t)/3$ in the argument convention. Say “the first-order mean vanishes.” Distinguish the clock anchored to the transported origin from a discrepancy minimized over common resets. Also distinguish a unique complex-line optimum from the degeneracies on the whole real plane space.
>
> The volume-Jacobian repair to III.11(d) works on the two restricted orbits. The curvature integral is constant on either. The log-volume term carries the selection cost. Qualify “one minimum among the round metrics” in the following prose by naming the orbit. For arbitrary round pullbacks and a fixed smooth nonuniform marked density, one can also rearrange volume by ordinary diffeomorphisms, with considerable nonuniqueness.

### 11.2 Which results to write up next

| Destination | Suggested insert | Restriction that should stay beside it |
|---|---|---|
| I, after Prop. 45 | Proof by plane intersection, equality cases, clock counterexample | Full plane minimization and complex-line selection can differ. |
| Network, after Prop. 4 and near Prop. 18 | Both kernel reconstructions, symmetric and directed inverse rows | Strictly positive smooth margins and an invertible Green problem. |
| Count, after Prop. 2 | Parent stationary functional and exact response of a fixed-margin count | Include calibration and boundary terms. End constraints matter. |
| III, after Prop. 11 | Relaxation experiment and the sign-information identity | Give the reference measure and the pairing held fixed in each test. |
| I, near the route law, and Network 18(e) | Unit-response insertion theorem, physical energy calibration, normalized-Poisson counterexample | Distinguish coherent histories from random phase kicks. |
| II, slow limit | Inverse-row scalar kinetic term and winding check | Curved spin transport needs $D^2$. |
| Held, gravity | One-mode return as a test of the additive assumption | A coherent mediator is an extra dynamics. |
| New exploratory note | Correlated records, candidate order potential and the two weak-sector tests | No demonstrated internal doublet, chiral theory, measured spectrum or selected weak angle. |

I would circulate §§2–4 first as one calculation, followed by §§6–8 as a second. The homogeneous scaffold and weak-sector constructions should stay visibly exploratory. The technology of the manuscripts is strongest where quantities can be computed independently from the same data, such as a metric inferred from short links and then tested against long ones.

### 11.3 What remains open even in the best reading

1. **Upstream choice of comparison.** Find the microscopic rule that makes the inverse local, and establish which observers' families of inverses coexist. A shared causal cone and a consistent smooth spacetime should be proved or kept as premises.
2. **Dynamics of the links.** Specify what carries momentum, what is held while the lapse varies, and how a gravitational wave is represented in regions without endpoint data. Verify propagation of the constraints. Determine if the count energy leads to a physically stable response.
3. **Quantum generation.** Derive the coherent sum, the unitary lifting principle and the energy-to-angle calibration from one dynamics of the records, or identify the minimum postulates needed. Equalities of positive likelihoods do not ensure complex propagation.
4. **Physical scale.** Determine an absolute ruler, the participating count mass and the kinetic normalization without fitting them to what they are supposed to predict. Dimensionless geometric statements do not remove the need for calibration.
5. **Particle physics.** Demonstrate an internal degeneracy distinct from spacetime spin, dynamics of its connection and the required gauge-protected zero. Test weak couplings, fermions, anomaly cancellation and the effective gravitational stress of the same selection.

### 11.4 Computational record and scope

I ran the supplied `checks_references_costs_counts.py` with the two supplied short-replay CSVs. It reported **34 of 34**. It checks the two underlying volume factors and many related statements. The new full-plane conclusion in §1 was checked separately. There is a small difference of wording with the informal galaxy summary. For the supplied script's $\cos^4$ ring weighting, 125 of 132 fall within 2% of the point speed and the smallest fourth-power ratio is about 0.872, a speed deficit of about 3.4%. That particular approximation supports “usually small.” It does not establish an absolute two-percent bound, or overrule a different integration with a different source rule.

My accompanying `Active-Checks.py` ran **31 checks** in Python 3.12 with NumPy 2.3.5, SciPy 1.17 and SymPy 1.14. Run `python Active-Checks.py`. No input data are needed. The checks include negative-plane projections, the finite clock counterexample, numerical volume Jacobians, nonlinear spectral relaxation, analytic charged constraint and inverse drift tests, ten independent observer directions, the winding kernel, the two gauge spectra, the log-conditional minimum, the parent functional, the sign-information gap, homogeneous stability and a truncated coherent oscillator. The example with a charged distribution uses smooth positive conformal factors $1+x/12$ and $1-x/15+x^2/80$ with $x$ a Cartesian coordinate of $S^3$. The exact symbolic checks use the radial differential operator on these functions. The numerical tests are examples and convergence checks. They supply no evidence that the proposed identification of matter and records occurs in nature.

### Selected external checks

The following establish background methods and physical comparisons. The derivations and proposed model choices above are worked out here. No novelty or priority claim is made.

1. J. M. Lee and T. H. Parker, [The Yamabe problem](https://users.math.msu.edu/users/parker/YamabeProblem.pdf), especially the round-sphere conformal inequality used in §4.
2. É. Gourgoulhon, [3+1 formalism and bases of numerical relativity](https://arxiv.org/abs/gr-qc/0703035). Hypersurface constraints, lapse, evolution and the distinction between them.
3. R. A. Battye and A. Moss, [Cosmological perturbations in elastic dark energy models](https://arxiv.org/abs/astro-ph/0703744). Reference for the elastic stability diagnostic, without importing their cosmology.
4. S. Bates and A. Weinstein, [Lectures on the Geometry of Quantization](https://ncatlab.org/nlab/files/BatesWeinstein-Lectures.pdf). Circle bundles, curvature and the lift of Hamiltonian dynamics.
5. B. L. Hu and E. Verdaguer, [Stochastic gravity, a primer with applications](https://arxiv.org/abs/gr-qc/0211090). Closed-time-path and stress-correlation methods.
6. M. D’Onofrio and K. Rummukainen, [Standard Model cross-over on the lattice](https://arxiv.org/abs/1508.07161). Physical thermal electroweak crossover.
7. Particle Data Group, [Electroweak Model and Constraints on New Physics](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-standard-model.pdf), especially the definition and fits of $\rho_0$ near (10.87). A named benchmark, not a new global fit.
8. R. Alonso, E. E. Jenkins and A. V. Manohar, [Sigma models with negative curvature](https://arxiv.org/abs/1602.00706). Precedent for a hyperbolic Higgs target with compact gauging.
9. R. Alonso and colleagues, [Sigma decomposition](https://arxiv.org/abs/1409.1589). Comparison of effective theories with and without custodial symmetry.

**Bottom line.** One can now ask a sharper question than whether geometry and quantum mechanics can share a vocabulary. Does a measured table whose inverse reconstructs gravity also give the kinetic operator, frame susceptibility and record dependence actually observed? The first two links can be computed under explicit assumptions. The clock and the weak-sector proposals identify further, separable tests. A result against one of those proposals would narrow the programme without invalidating the inverse identities.


# One particle, two histories and the source of gravity

*A derivation for Active Reasoning · 29 December 2026 · research extension to R1505*

## The central proposal

Take the **comparison of two possible passages between held records** as a primitive. A single open passage is what one obtains by cutting a comparison at its two records and choosing a phase reference. A loop is what one obtains by joining two such passages, using the endpoint identifications of the rendering. Only one particle need be prepared and detected.

The most useful test of that idea is to start without a worldline Lagrangian. Ask how much phase it costs to keep a bend in a passage instead of replacing the two legs by their direct chord. Demand that removing two intermediate points in either order give the same net phase. In a homogeneous, Lorentz-invariant free sector this determines the proper-time action up to one coefficient. The same operation in a curved geometry can be used to read the scalar curvature. A separate variation of the two sides recovers the ordinary stress expectation in a specified limit.

There are three distinct levels of claim.

| Claim | What is required |
|---|---|
| A closed comparison can be primary and open transport reconstructed | Complete coherent agreement, invertible scalar phase comparison and composition |
| A free massive action and its inertial limit can be reconstructed | Smooth local comparison on the future timelike cone, Lorentz symmetry, no preferred background tensor, subdivision consistency |
| Actual gravity is selected by the whole active comparison | Still a proposal. It requires a comparison across nearby renderings, vertical stationarity, a conserved source and a gravitational action |

The calculation takes seriously Entries 2, 99, 101, 206–208, 382, 387, 673, 682, 840, 994–995, 1001 and 1033. Entry 208 is especially sharp about the difference between a preferred route inferred from interference and a direction that gravity must see. In R1505 the relevant starting points are Paper I's localization frame, shared adjustment, quadratic-weight and joint-family results, Paper II's “What a source would receive” and *Unitarity in Response to Records* on the two sides of a held network. The papers already contain phase differences and a closed-time prescription. The results below are intended to connect and extend those steps.

## 1. What the rendering closes

Fix a localization frame $C$ in Paper I's sense. Let $\mathcal P$ denote fine histories. For a particular experiment let $r_C(p)$ report the source cell, terminal cell and **all the fine records relevant to agreement**, including any retained which-way information. In the ideal sharp case the eligible pairs are the fiber product

$$
 \mathcal R_C=\mathcal P\times_{r_C}\mathcal P
 =\{(p,q):r_C(p)=r_C(q)\}.
$$

It carries the elementary operations
$$
 (p,q)(q,r)=(p,r),\qquad (p,q)^{-1}=(q,p),\qquad 1_p=(p,p).
$$
This is the equivalence-relation groupoid of the report. One way to understand “association flattening” is that a rendering makes some distinct fine endpoints count as a single endpoint. It need not flatten distances or identify the interiors of the paths.

Two copies of an interval glued at their initial points and at their terminal points form a circle with two marked points. Traverse $p$ from source to destination and compare back along $q$. Both alternatives originally go forward. The reversed leg is dual transport or complex conjugation. A particle travelling backwards in physical time, a second detection, and a vacuum loop in a Feynman graph would each be additional claims.

There are important qualifications.

- If endpoint cells have finite extent, the endpoints coincide in the quotient by the cells. For a smooth path in the finer space one needs explicit connectors, or preparation and detection kernels. The apparatus specifies their phases. There is no canonical short connector under general curvature.
- A common display pixel need not mean agreement. An orthogonal record elsewhere removes the cross term even if no one consults it. Partial distinguishability uses a Gram kernel rather than a sharp equivalence relation.
- Paper I provides two different actual identifications. A path of spin lifts may close on $S^2$ when endpoints differ by any common phase. An event loop on $\mathbb{RP}^3$ may close when they differ by sign. A lift from $z$ to $-z$ is an example. A flat scalar character of the event fundamental group only gives signs, since that group is $\mathbb Z_2$. A continuously variable action phase needs more than event topology.
- A path integral concerns histories, potentially of an entire field. The histories can run through different upstream renderings. If their interior geometries are different, a literal closed curve in a single pre-existing spacetime is unavailable. The endpoint pairing can still be defined if there are calibrated maps to common preparation and record spaces. Supplying them is part of the theory.

### The inverse construction

Suppose the primary datum is a unit complex comparison $h(p,q)$ on each coherent class. Require
$$
 h(p,p)=1,\qquad h(q,p)=\overline{h(p,q)},\qquad
 h(p,q)h(q,r)=h(p,r).
$$
The third relation says the intermediate passage cancels when used once on each side. Fix any $o$ in that class and put $u_p=h(p,o)$. Then
$$
 h(p,q)=u_p\bar u_q .
$$
Changing $o$ multiplies every $u_p$ by the same phase. These are the open phases, reconstructed up to exactly the phase that the comparison cannot see. A family of endpoint classes needs smoothness and compatibility with cutting and joining to recover a global connection. Waldorf's work on fusion and holonomy gives a rigorous version for appropriate smooth thin-loop data. A general time-dependent action need not be a connection on configuration space. Phase space with time is often the appropriate domain.

With route magnitudes $a_p$, Paper I's common adjustment and area/refinement hypotheses give
$$
 W_C=\sum_{p,q}a_pa_q h(p,q)=\left|\sum_p a_p u_p\right|^2 .
$$
The real contributions are cosines because the reversed ordered pairs are conjugates. A positive matrix of marker overlaps can multiply this comparison entrywise. Such a comparison need not factor through a single complex number per route. Rank one is precisely the scalar fully coherent case. The general positive kernel has a Hilbert-space factorization by taking formal route labels, giving them this Gram form, quotienting null vectors and completing. Positivity is an input here unless obtained separately from a construction such as the shared adjustment.

**Why two?** An open amplitude transforms by independent endpoint phase conventions. The smallest nonconstant phase-neutral product for an open passage has one amplitude and one dual. Bilinearity makes this the whole elementary scalar readout. Phase symmetry by itself also allows fourth and higher powers. The quadratic rule still needs Paper I's refinement or an equivalent physical assumption. The number two counts the arguments of a comparison. An arbitrary number of routes can occur in the agreeing class.

A useful connection to the companion flavor note is
$$
 \operatorname{tr}(P_iY_aP_jY_b)=
 \operatorname{tr}\big[(P_iY_aP_j)(P_iY_bP_j)^\sharp\big],
 \qquad X^\sharp=JX^\dagger J .
$$
One factor is an open map from one spectral slot to another. The second closes the indices and the trace gives a scalar. Here the form is indefinite before the slot-sign convention is handled. This algebraic example illustrates the same cutting operation. It does not turn flavor labels into spacetime paths.

## 2. A free Lagrangian from a rule for removing a bend

### Statement

Work in a local flat four-dimensional inertial domain, signature $(-+++)$, with the time coordinate $ct$. Let $\mathcal V$ be its open future timelike cone and $\ell(a)=\sqrt{-\eta(a,a)}$ the proper length of a displacement. In this section $\ell(a)$ is a length function, distinct from the fixed radius of the round leaf. A triangle is the comparison between a passage with successive displacements $a,b\in\mathcal V$ and the single chord $a+b$. Write $F(a,b)$ for the oriented angle of that comparison. **No function of a single leg is assumed initially.**

Assume the following.

1. The free comparison depends only on the two displacements, is $C^3$, and is invariant under the proper orthochronous Lorentz group. This places us in an inertial rendering already. It excludes preferred external fields and extra spin data.
2. Subdividing an unbent passage changes nothing, so $F(\lambda v,\mu v)=0$ for $\lambda,\mu>0$.
3. Eliminating the two interior vertices of three consecutive legs gives the same phase in either order,
$$
 F(a,b)+F(a+b,c)=F(b,c)+F(a,b+c). \tag{1}
$$
A phase initially given modulo $2\pi$ can be lifted on the convex product of cones. Choose zero on collinear legs. By continuity any integer ambiguity in (1) is constant and vanishes there.

**Conditional theorem.** There is one real constant $\kappa$ of inverse-length dimension such that
$$
 \boxed{F(a,b)=\kappa\,[\ell(a+b)-\ell(a)-\ell(b)] .} \tag{2}
$$
The zero solution is allowed. The sign depends on the comparison orientation. The magnitude is not fixed by the rule.

### Proof

Take the derivative of (1) once in $a^\mu$ and once in $c^\nu$. For $K_{\mu\nu}(a,b)=\partial_{a^\mu}\partial_{b^\nu}F(a,b)$ this gives
$$
 K_{\mu\nu}(a+b,c)=K_{\mu\nu}(a,b+c).
$$
Thus the mixed Hessian only depends on the total $P=a+b$. Indeed, for two splittings of $P$ choose a sufficiently small future timelike vector $e$ that can be subtracted from either first leg while remaining in the cone. Both Hessians equal $K(e,P-e)$.

Write $\tau=\ell(P)$ and $P_\mu=\eta_{\mu\nu}P^\nu$. Rotational invariance in the rest frame leaves a time-time scalar and a spatial scalar. The mixed derivative on collinear rescalings kills the first. Covariantly,
$$
 K_{\mu\nu}(P)=f(\tau)
 \left(\eta_{\mu\nu}+P_\mu P_\nu/\tau^2\right).
$$
Mixed partials commute, so $\partial_\lambda K_{\mu\nu}=\partial_\mu K_{\lambda\nu}$. Substitution gives $\tau f'(\tau)+f(\tau)=0$. Thus $f=-\kappa/\tau$, and $K_{\mu\nu}=\kappa\,\partial_\mu\partial_\nu\ell(P)$. Subtract the right side of (2). The remainder has zero mixed derivative and is of the form $A(a)+B(b)$. Equation (1) now gives $A(a+b)=B(b+c)$. Taking $b$ small enough for arbitrary two outputs shows both functions are the same constant. The no-bend condition sets that constant to zero. This proves the claim.

### What this buys

Apply the rule successively to all bends of a polygon. The chord lengths telescope. In a comparison of two polygons with the same endpoints the final chord cancels. In the piecewise smooth timelike limit the angle is
$$
 \Theta[p,q]=-\kappa\int_p ds+\kappa\int_q ds .
$$
Once a common action-to-angle conversion $\hbar$ is adopted, a representative open action is
$$
 S_0[p]=-\hbar\kappa\int_p ds=-mc^2\int_p d\tau_{\rm proper},
 \quad m=\hbar\kappa/c,
 \quad L_0=-mc^2\sqrt{1-|\dot{\mathbf x}|^2/c^2}.
$$
Endpoint differences $B(y)-B(x)$ cancel in the loop. The nonrelativistic expansion gives the kinetic term $m|\dot{\mathbf x}|^2/2$. In particular a bend between velocities $\mathbf v,\mathbf w$ held for times $t_1,t_2$ has leading comparison
$$
 F=\frac{m}{2\hbar}\frac{t_1t_2}{t_1+t_2}|\mathbf v-\mathbf w|^2+O(c^{-2}).
$$
The comparison directly measures a squared velocity mismatch. In this sense inertia is a coefficient in a response to keeping a bend.

At a vertex an infinitesimal displacement of the joining point gives the phase gradient $(p_{\rm in}-p_{\rm out})/\hbar$, where $p_\mu=mc\,a_\mu/\ell(a)$ on a timelike leg. Stationarity restores momentum matching. This obtains the free mass shell $p^2=-m^2c^2$ with the same coefficient. A common $\hbar$, the masses of the species, the off-shell measure, arbitrary spacelike histories, spin transport and quantization remain outside the proof. In particular a null path has zero proper time. Formula (2) alone cannot give a photon propagator.

The contribution of the active program must be stated accurately. The Lorentzian tangent geometry and its cone were inputs. The theorem derives how a free comparison depends on that geometry. It has not derived those inputs from the bare cubic. A possible project-specific next step is to recover the hypotheses from the reference-pair construction and the admitted records.

### A bridge back to the flavor question

Now allow the passage to carry a finite set of internal names. Here is one additional assumption under which the same answer has a matrix version. In a free, fixed frame with spacetime spin transport factored out, suppose straight legs act on the internal space by a continuous unitary $U(a)$. Assume Lorentz scalar dependence on the displacement and composition along a straight line. The Lorentz group is transitive on the future timelike hyperboloid at fixed $\ell$, so $U(a)=V(\ell(a))$. Collinear composition gives $V(l_1+l_2)=V(l_1)V(l_2)$, and inverses extend it to the real line. Thus
$$
 U(a)=e^{-iK\ell(a)},\qquad K=K^\dagger,\qquad
 U(a+b)^\dagger U(b)U(a)=e^{iK[\ell(a+b)-\ell(a)-\ell(b)]}.
$$
Alternatively, for commuting unitary comparisons with fixed common eigenvectors one can apply the preceding scalar theorem to each eigenchannel. Neither argument gives arbitrary noncommuting transport between interactions.

Set $M_{\rm fam}=\hbar K/c$ and choose the positive-mass branch. Its eigenmodes are precisely the passages that pick up a single rate. At a weak vertex the endpoint basis can differ from that eigenbasis. The mismatch gives mixing. Nothing in the proof fixes the dimension of the internal space or the spectrum of $K$. The companion note supplies a three-slot candidate and a test of an ordered construction of this positive representative.

**Why mass here and mass squared in an oscillation?** Put $c=\hbar=1$. In an equal-energy relativistic beam the coherent components have $p_i=\sqrt{E^2-m_i^2}=E-m_i^2/(2E)+\cdots$. At a common detector the common energy phase cancels and the residual phase over distance $L$ is $-\Delta m_{ij}^2 L/(2E)$ to leading order. This is a separate propagation limit with overlapping wave packets. Assigning every mass its own classical arrival time would compare different detection events. In this restricted setting the generator before squaring has a direct kinematic role. The failure of one mass-squared construction in the flavor note consequently has a plausible interpretation, with no derivation yet of the ordered comparison rule itself.


## 3. Reading the scalar curvature with only timelike comparisons

In a convex normal neighborhood extend the free rule by using geodesic proper lengths on all three sides. This is a minimal coupling assumption. Nonminimal curvature terms would change what the experiment reads. Let $p$ be the origin, $x=\exp_p u,\ y=\exp_p v$, and take $u,v,v-u$ timelike future with fixed shapes as the size $r$ tends to zero. Define $\mathcal R(u,v)=R_{abcd}u^av^bu^cv^d$ in the convention where the round spatial sphere has positive sectional curvature. The signed squared geodesic interval obeys
$$
 2\sigma(x,y)=\eta(v-u,v-u)-\tfrac13\mathcal R(u,v)+O(r^5).
$$
For example, substitute the normal-coordinate metric into the energy of the straight connecting segment. The first-order path correction vanishes by stationarity of the flat segment. Antisymmetry in each curvature pair removes terms with two copies of the difference vector, leaving the displayed contraction.

Let $F_g$ compare the broken route $p\to x\to y$ with the direct route $p\to y$. Subtract the flat triangle with the same normal-coordinate vectors at $p$. Only the length from $x$ to $y$ changes. Consequently
$$
 F_g-F_{\rm flat}=-\frac{\kappa\,\mathcal R(u,v)}{6\ell(v-u)}+O(r^4). \tag{3}
$$
Choose a unit future timelike $B$, a unit spacelike $E\perp B$, $u=rB,\ v=r(2B+qE)$ with $0<q<1$. The observable
$$
 K(B,E)=\lim_{r\to0}
  \frac{-6\sqrt{1-q^2}}{\kappa q^2 r^3}\,[F_g-F_{\rm flat}]
 =R(B,E,B,E)
$$
uses only future timelike legs. One needs a calibrated nonzero $\kappa$ and signed phase information. A cosine alone loses the sign unless another setting supplies a phase reference.

### Why a change of reference matters on the round leaf

In an orthonormal tetrad let $K_{0j}=K(e_0,e_j)$. For $i\ne j$ spatial, set $B_\pm=\cosh\rho\,e_0\pm\sinh\rho\,e_i$, $\rho\ne0$. Averaging these two probes cancels the mixed component. The purely spatial contraction is
$$
 K_{ij}=\frac{\tfrac12[K(B_+,e_j)+K(B_-,e_j)]-\cosh^2\rho\,K_{0j}}{\sinh^2\rho}.
$$
Hence
$$
 \boxed{R=2\left(\sum_{1\le i<j\le3}K_{ij}-\sum_{j=1}^3K_{0j}\right).} \tag{4}
$$

For the product of time and a round three-sphere of radius $\ell_{\rm leaf}$, every rest probe $K_{0j}$ gives zero. Tilted probes give $\sinh^2\rho/\ell_{\rm leaf}^2$. Equation (4) returns $6/\ell_{\rm leaf}^2$. This is a local result and descends to the round sign quotient. The tilt is an ordinary change of timelike tangent direction. Identifying arbitrary changes of the active reference with such boosts would require more work.

The script computes actual geodesic intervals on the product using the spherical cosine law, rather than feeding the Taylor coefficient back into the estimator. For $\ell_{\rm leaf}=2.3,\ \rho=.73,\ q=.6$, the target is $1.134215500945$.

| Triangle size | Recovered scalar | Absolute error |
|---:|---:|---:|
| .20 | 1.1330783163 | .0011372 |
| .05 | 1.1341443977 | .00007110 |
| .0125 | 1.1342110569 | .00000444 |
| .00625 | 1.1342143899 | .00000111 |

Under an additional choice of a local parity-even scalar action linear in the recovered Riemann curvature, with the metric as the only contraction tensor, the only nonzero curvature contraction is proportional to $R$. A constant density is also allowed. With invariant volume and the usual normalization one obtains the Einstein–Hilbert expression
$$
 S_g=\frac{1}{16\pi G}\int_{\mathcal B}(R-2\Lambda)\,dV_g
$$
in units $c=1$, up to boundary terms. Equation (4) supplies a comparison representation of its integrand. It does not select linearity, the measure, $G$ or $\Lambda$. Higher-curvature terms and additional fields are possible. The lane identity in Paper II is a different representation of the same curvature under its frame and boundary assumptions.


## 4. How an ordinary worldline appears

There are two different ways to get down to one route.

**Only one alternative is admitted.** The remaining comparison is $h(p,p)=1$. Its common scalar phase vanishes from its weight. An open transport along that route can still be cut, joined, and probed. A selected route need not be classical.

**The sum itself constrains the motion.** For the nonrelativistic free action put $x_\pm=X\pm\xi/2$ and keep the endpoints common, so $\xi=0$ there. Then
$$
 S[x_+]-S[x_-]=m\int\dot X\cdot\dot\xi\,dt
 =-m\int\xi\cdot\ddot X\,dt .
$$
On a time lattice the interior difference variables occur linearly. The unrestricted oscillatory integrals over them are Fourier delta functions enforcing $X_{j+1}-2X_j+X_{j-1}=0$ up to the chosen normalization. The analogous identity is exact for quadratic potentials. For a smooth general potential one gets
$$
 \Delta S=-\int \xi\cdot(m\ddot X+\nabla V(X))\,dt
 -\frac1{24}\int D^3 V(X)[\xi,\xi,\xi]\,dt+\cdots .
$$
The extra terms obstruct the exact delta-function argument. Restricting the path ensemble, keeping records or imposing finite endpoint cells can alter the result as well. This is a formal free real-time comparison integral using the usual measure. It does not prove that every individual path followed the classical trajectory. A line in a Feynman diagram usually represents a propagator summing contributions, which is yet another meaning of “one line”.

## 5. A different derivative sees stress

An ordered pair carries the relative action $S[p;g_+]-S[q;g_-]$. For the moment suppose both metrics are variations of one identified base and the paths are held fixed. Suppress the metric indices and write
$$
 g_\pm=g\pm h/2 .
$$
For gravity these symbols denote inverse metrics. At $h=0$, evaluated on the same test perturbation,
$$
\begin{aligned}
 \partial_g(S_p-S_q)&=S'_p-S'_q,\\
 \partial_h(S_p-S_q)&=\tfrac12(S'_p+S'_q).
\end{aligned} \tag{5}
$$
Both lines are first variations. The second separates the two arguments. For a diagonal pair $p=q$, the first line is zero and the second is the entire one-particle response. There is no factor of two in its mass. This is the most direct answer to why the scalar phase of a lone path can become invisible without taking its gravitational coupling with it.

For example, in $c=1$ units vary $-m\int ds$ at fixed worldline with respect to $g^{ab}$. The source from the diagonal pair is
$$
 T_{ab}(y)=m\int u_a u_b\,
 \frac{\delta^{(4)}(y-x(\tau))}{\sqrt{|g(y)|}}\,d\tau .
$$
This is the point-particle test of (5). It does not impose that a selected electron must read its own field. Self-coupling requires the additional prescription discussed in Paper II.

### The normalized comparison and the ordinary expectation

For a fixed prepared state and a complete final sum, the usual quantum construction is
$$
 Z(g_+,g_-)=\operatorname{Tr}(U[g_+]\rho_{\rm in}U[g_-]^\dagger),
 \qquad W=-i\hbar\log Z .
$$
The logarithm is local near coincidence. When the evolution is unitary and the initial state normalized, $Z(g,g)=1$ and $W(g,g)=0$. Setting the two arguments equal **before** variation throws away the source. Vary first as in (5). With $T_{ab}=-2\,\delta S_m/(\sqrt{|g|}\delta g^{ab})$, the standard closed-time-path identity is
$$
 -\frac{2}{\sqrt{|g|}}\left.\frac{\delta W}{\delta h^{ab}(y)}\right|_{h=0}
 =\langle\widehat T_{ab}(y)\rangle .
 \tag{6}
$$
For QFT, the right side requires a state and renormalization prescription, and local gravitational counterterms must be treated consistently. This is established Schwinger–Keldysh physics. The proposed extension is to start with the comparison on the active structure and ask when its derivative has this form on the selected base.

A formulation starting from pairs needs no prior open wave function. Let $Z(X_+,X_-)$ be a normalized Hermitian, positive-type kernel on a small domain of upstream settings $X$. Thus $Z(X,X)=1$, and every finite matrix of comparisons is positive semidefinite. It admits a Gram realization $Z=\langle\Psi(X_-)|\Psi(X_+)\rangle$. Define the real response one-form
$$
 \alpha_X(v)=-i\hbar\left.\frac{d}{d\epsilon}
  \log Z(X+\epsilon v/2,X-\epsilon v/2)\right|_{\epsilon=0}
 =\hbar\operatorname{Im}\langle\Psi|d_v\Psi\rangle .
$$
The left expression is primary. The right is one representation. For a unitary realization and a source coupled only to the retained degrees of freedom it gives (6). General positive-type kernels need not describe causal quantum fields.

### Conditioning on a later detector outcome is different

A known source and a required later click are not the same boundary conditions as the complete final sum. For a fixed effect $E$ at the output use
$$
 Z_E=\operatorname{Tr}(E U_+\rho_{\rm in}U_-^\dagger),\qquad
 p_E=Z_E(g,g)>0 .
$$
For a variation $\delta U=(i/\hbar)UG_v$ with $G_v$ Hermitian and $E'=U^\dagger EU$, the relative derivative gives
$$
 \alpha_E(v)=\frac{\operatorname{Re}\operatorname{Tr}(E'G_v\rho_{\rm in})}
                   {\operatorname{Tr}(E'\rho_{\rm in})}.
$$
This is a real conditioned insertion, of weak-value form. A later effect that does not commute with the insertion can give values outside the operator's ordinary spectral range. If $E=I$ we recover the usual expectation. A record already prepared as a state on a slice with subsequent outputs summed is another legitimate way to use an ordinary expectation. A future postselection is not automatically that preparation. At a perfectly dark output the quotient is undefined.

For a complete set of effects on a *single fixed test background*, $\sum_E p_E\alpha_E=\alpha$. This algebraic identity is no instruction to average geometries of mutually exclusive clusters. It also gives no license to use a conditioned future click as a causal source of an earlier field. Such feedback requires a separate consistency and signaling analysis. If the apparatus or the identification of endpoint cells changes, its variation must be included in the comparison.

## 6. Varying the rendering itself under Law I

Let $X$ now include the active matter, the localization choice $\Pi$, comparison data and other variables. Let $R(X)=g^{ab}$ be the extracted inverse metric on a regular four-dimensional base. Here $R(X)$ denotes a map, distinct from the scalar curvature. Compare nearby settings using two copies serving as variational arguments. Assume their events, calibrations and boundaries have been identified.

One candidate doubled functional for one agreeing cluster is
$$
\begin{split}
 \Gamma[X_+,X_-]={}&S_g[R(X_+)]-S_g[R(X_-)]\\
 &+S_{\rm sel}[X_+]-S_{\rm sel}[X_-]-i\hbar\log Z_{\rm act}(X_+,X_-).
\end{split}
$$
The last term includes the upstream material comparison. A term already included there must not be added again. The two signed copies implement variation of one gravitational law. They do not assert two physical universes or a second independent Einstein–Hilbert term.

Define $\alpha_{\rm up}=dS_{\rm sel}+\alpha_{\rm act}$. Stationarity in the difference direction at coincidence says
$$
 \alpha_{\rm up}(v)+dS_g(DR\,v)=0\quad\text{for each allowed }v .
$$
This splits into two concrete tests.

1. **Selection at fixed metric.** For every change invisible to the base, $v\in\ker DR$, require $\alpha_{\rm up}(v)=0$. A change of $\Pi$ that moves the base also receives the gravitational term and is not vertical.
2. **Metric response.** If every allowed $\delta g^{ab}$ lifts, choose any $v$ with $DR\,v=\delta g$. The first test makes
$$
 \alpha_{\rm up}(v)=-\tfrac12\int_{\mathcal B}\sqrt{|g|}\,T^{\rm eff}_{ab}\,\delta g^{ab}\,d^4x
$$
independent of that lift. With the ordinary boundary prescription the remaining equation is $G_{ab}+\Lambda g_{ab}=8\pi G\,T^{\rm eff}_{ab}$. If only some metric variations lift, only their paired equations follow. A tensor distribution requires the usual continuity of the response. Covariance, the other equations and any apparatus exchanges must sustain covariant conservation.

This is a pointwise descent at a selected configuration. For one source law on the reduced space alone, responses must also agree across equivalent selected lifts of the same retained data. Possible dependence on the matter state is expected. In Law I(a) the sign pair on the complex line is the adopted gravitational identification. In (b) a duplicated integrand on a two-sheeted cover is counted once. That half is unrelated to the branch convention in (5). In (c) the transported experiment includes its endpoint pairings. A reference change that splits a former event can alter the domain of the comparison, so an active change must not be mistaken for a relabeling.

### When does gravity see only a reduced expectation?

In finite dimensions assume a linear insertion for a particular metric perturbation. It has identical expectation on **all** full density matrices with the same visible marginal if and only if it is $T_{\rm vis}\otimes I_{\rm hidden}$. Sufficiency is the partial trace. For necessity take any traceless Hermitian perturbation $D$ with $\operatorname{Tr}_{\rm hidden}D=0$. Add and subtract a small multiple from the maximally mixed state. The insertion must annihilate every such $D$. The orthogonal complement of the partial-trace kernel is the range of its adjoint, precisely the stated form. If the admissible preparations are restricted, the necessity statement applies only on the tested span.

A two-channel illustration uses
$$
 |\Phi_\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2,\qquad
 G=Z\otimes I+\lambda X\otimes X
$$
with Pauli $X,Z$. Both visible density matrices are $I/2$. The first insertion has zero expectation for both. The complete insertion gives $+\lambda$ and $-\lambda$. Thus the two states can be indistinguishable to all visible-only sources and distinguishable to a proposed upstream coupling. The example does not establish a coupling of this type in nature. In particular, an inaccessible recorded distinction that forbids the joint operation cannot simply be made accessible by declaring a new source.

### In precisely what sense is the variation richer?

It is helpful to distinguish three progressively weaker claims.

1. **An expectation of a fixed operator on the visible state suffices.** The partial-trace test tells us exactly when this works for all preparations in the finite model.
2. **An expectation on the full system suffices.** At fixed controls, a differentiable unitary realization gives a Hermitian generator $-i\hbar U^\dagger\delta U$ even when the first claim fails. The hidden-correlation example has precisely this form. Its extra content comes from the larger set of allowed couplings.
3. **An effective response is obtained only after the rendering settles.** A state-dependent stationary choice can make the resulting map nonlinear in the state. This needs a mechanism and is constrained by the operational meaning of mixtures.

For example, at a fixed metric control $u$ consider the auxiliary functional
$$
 S(u,y;\rho)=uy\,t(\rho)-\frac{k}{2}y^2,\qquad
 t(\rho)=\operatorname{Tr}(\rho O),\qquad k>0 .
$$
Here $y$ is a hidden choice and the sign corresponds to maximizing the stationary action or minimizing its negative. Stationarity gives $y_*=ut/k$, so $dS_*/du=u t^2/k$. At fixed $y$ the response is linear in $\rho$. After stationarity it is quadratic. For two eigenstates with $t=+1,-1$, the same nonzero response occurs for each, whereas their equal mixed input gives zero. No fixed one-copy operator has that expectation on all three inputs. Even on pure states of a qubit with $O=\sigma_z$, the response on the two opposite poles is the same and differs from that on both opposite equatorial states. A linear operator cannot do this because either antipodal pair has the same sum of projectors.

This example makes a choice of dynamics visible. Settling once on a joint input and settling separately on physically distinct records give different outcomes. A theory cannot identify those procedures with the same physical preparation and then let a remote choice of ensemble signal locally. The example illustrates the mathematical distinction, with no proposed nonlinear modification of laboratory quantum mechanics. The linear expectation reappears if the selector is held externally and the insertion acts only on the retained state.

Entry 208's loss of preferred direction requires its own condition. For instance if the allowed source comparison averages an unresolved direction $n$ isotropically relative to a held timelike frame, then $\langle n_i\rangle=0$ and $\langle n_i n_j\rangle=\delta_{ij}/3$. Momentum dipoles and traceless quadrupoles disappear from that average. Pressure can survive. A held displacement between endpoints itself breaks isotropy, so a real model must explain why the averaging remains admissible and where directed momentum is accounted for. Closed paths alone do not enforce that result.


## 7. A test inside Paper I's actual spin geometry

This example separates two different meanings of “disappearing”. A direction can lose distinguishable length and still occur in the phase response of a chosen lift. Conversely a direction can have full distinguishable length and zero first phase response.

Write the joint family of Paper I as
$$
 |\Psi_s(z)\rangle=\sqrt{(1+s)/2}\,z\otimes|+\rangle
 +\sqrt{(1-s)/2}\,\varepsilon\bar z\otimes|-\rangle ,
 \qquad \eta=\operatorname{Im}(z^\dagger dz).
$$
On a phase circle take $z=e^{i\theta}z_0$. The comparison for the two arguments $\theta\pm d/2$ is exactly
$$
 Z_s(d)=\cos d+i s\sin d,\qquad
 -i\hbar\log Z_s(d)=\hbar s d+\frac{i\hbar}{2}(1-s^2)d^2+O(d^3).
$$
The first term is the signed response of the chosen lift. The second measures the loss of overlap. At $s=1$ the phase direction is invisible to the ray, yet the chosen comparison has a full phase rate. At $s=0$ the rate vanishes and the phase direction has full length. Paper I already gives the metric and one-form at fixed $s$.

**Allow the marker itself to vary.** For $-1<s<1$ direct differentiation gives
$$
\begin{aligned}
 g_{\rm joint}&=g_{\rm Bloch}+(1-s^2)\eta^2+\frac{ds^2}{4(1-s^2)},\\
 \alpha&=\hbar s\eta,\qquad
 d\alpha=\hbar(ds\wedge\eta+s\,d\eta).
\end{aligned}
$$
Here $g_{\rm Bloch}=\|dz\|^2-\eta^2$ is the pullback with the Fubini–Study normalization. On the two-coordinate strip $(s,\theta)$ the metric determinant is $1/4$, the area element is $\tfrac12 ds\,d\theta$, and the response curvature is $\hbar\,ds\wedge d\theta$. Around a small rectangle the integrated response is $\hbar\,\Delta s\,\Delta\theta$ with orientation. Its dimensionless phase is twice the oriented area. The sign changes if one uses the opposite Berry-transport convention.

This yields a direct test for the proposed flattening. A phase convention can shift $\alpha$ by an exact differential. A one-form pulled back from data that forget $\theta$ must have curvature with zero contraction against $\partial_\theta$. Here that contraction is $-\hbar\,ds$. Thus **no choice of phase can make this response depend only on $s$ throughout an open strip**. One can hold the marker fixed, select a section, retain an extra comparison, or provide an opposing contribution. This is an obstruction to an off-shell reduction, not evidence of gravitational coupling to spin.

### An explicit stationary local example

At fixed $s$, let $g$ denote a metric control and let the retained structure prefer a relative direction $\Theta[g]$. Give the selection a periodic action $S_{\rm sel}=\kappa_s\cos(2(\theta-\Theta[g]))$ with positive $\kappa_s$ of action dimension, chosen to respect $\theta\sim\theta+\pi$. No such potential is derived by the preceding theorem.

For the joint response plus this term the coefficient of $d\theta$ is $\hbar s-2\kappa_s\sin(2(\theta-\Theta))$. Its vanishing is exactly vertical stationarity. A smooth local branch exists for $|\hbar s|<2\kappa_s$. The response left over on that branch is
$$
 \boxed{\alpha_{\rm up}=\hbar s\,d\Theta[g].}
$$
It is independent of how much a chosen lift moves $\theta$. At the boundary the local stiffness vanishes. Outside it no such stationary solution exists in this toy model. This is an example of a directional response disappearing from the list of independently varied data while leaving a weighted metric response. It does not determine the functional $\Theta[g]$. If $s$ is a dynamical variable one must also vary it. For freely varying $s$, $\hbar s\,d\Theta$ need not be the derivative of any single ordinary scalar action. The doubled formulation allows such response one-forms.

## 8. What is still missing from a pair-first theory

The following ambiguity is decisive. For any real functional $F[X]$, replace the proposed comparison by
$$
 Z'(X_+,X_-)=e^{i(F[X_+]-F[X_-])/\hbar}Z(X_+,X_-).
$$
It remains Hermitian and of positive type. The same-setting weights are unchanged. Every comparison of routes given the same extra phase on one background stays unchanged. Yet $\alpha'=\alpha+dF$. A common geometry-dependent phase can therefore change the proposed source. In a fixed total theory this may simply relocate a term between material and gravitational actions, provided one subtracts it from the other side. The total response must be fixed by additional physics. Even a volume term proportional to $\int\sqrt{|g|}$ illustrates why the absolute cosmological contribution cannot be read off an interference fringe.

This separates three problems that can now be worked on independently.

1. **Free motion.** Explain from active comparisons why an inertial domain obeys the bend assumptions. For multiple species, determine why action units are common and why the comparison coefficient has the observed species dependence.
2. **Interactions.** Dropping the no-background assumption allows a loop phase $(q/\hbar)\oint A$. On a small surface it reads the flux of $dA$. Matrix parallel transports replace scalar phases for internal multiplets. These are admissible extensions. Neither their field kinetic terms nor the gauge group is fixed by the free proof.
3. **Gravity.** Define the off-diagonal kernel for nearby active renderings, including how finite endpoint states are compared. The coincidence value gives normalization, the first relative derivative gives the source, and the quadratic magnitude term measures distinguishability. Test causality, the Ward identities for the total conserved stress and independence of arbitrary lifts before assigning the result physical status.

### Editorial placement and checks

- **Paper I** could put the reconstruction from a primary comparison immediately before the shared adjustment. The distinction between common endpoint identification and actual agreement belongs there. The variable-marker calculation extends the joint family.
- **Paper II** could present the free bend theorem as conditional on a local Lorentzian rendering, then give (5) and the vertical stationarity test alongside the current partial trace. Equations (3)–(4) belong with the comparison to lane curvature.
- **Unitarity in Response to Records** could distinguish the complete sum from a later conditional click using the two derivatives. This guards against silently replacing an initial-value problem by a boundary-conditioned source.

Run `python Active-Paths-Checks.py` with NumPy, SymPy and mpmath. The checks include symbolic derivatives, free limits, finite-dimensional conditioning, the stationary example, and an independent geodesic calculation on the round product. The script tests examples and identities. The general arguments and their assumptions are in the text.

### Mathematical and physical background

- [K. Waldorf, *Transgression to Loop Spaces and its Inverse I*](https://arxiv.org/abs/0911.3212) on loop fusion and bundle reconstruction. The finite reconstruction here is only the elementary phase case.
- [Relativistic action for free particles, Rice lecture notes](https://www.ruf.rice.edu/~baring/phys532/phys532_2023_lec_012723.pdf) for the standard action against which to compare the triangle calculation.
- [L. Brewin, *Riemann Normal Coordinate Expansions Using Cadabra*](https://arxiv.org/abs/0903.2087) for geodesic and normal-coordinate expansions. Equation (3) states the sign and timelike convention used here.
- [B. L. Hu and E. Verdaguer, *Stochastic Gravity: Theory and Applications*](https://arxiv.org/abs/0802.0658), especially §4 on the two-argument influence action and the renormalized stress. The gravitational difference variation and its relation to the quantum expectation are established methods.
- The supplied papers and entries are the source of the specific questions about the rendering, the grain of a node, the two reductions, the alignment of the frame and Law I. No priority claim is made for the mathematics in this note.


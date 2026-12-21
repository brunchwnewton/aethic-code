# What closes on the leaf? Photon modes, three comparisons and the cost of separating them

Research note for the active-space program · 21 December 2026

**Question from Ajax Benander.** Could the condition that makes ordinary radiation fit the entire leaf have a more restrictive counterpart when three contexts must be reconciled in a quark rendering?

**Working verdict.** The leaf fixes a return of the free Maxwell field. A separate three-channel comparison already in Paper I gives a precise way to distinguish a common phase from relative turns. A simple test identifies the information lost on passing to ordinary events. None of these results fixes a thermal occupation, turns a photon into a gluon or proves physical confinement.

The relevant antecedents are Entries 130, 150, 351, 479, 680–681 and 691 of the brief, the negative controls in archive v46.2 §XLII.177(c–d), foundations v0.14 §§46.6 and 60, and the interference edition of Paper I, Propositions 65 and 67, and Paper II, Proposition 27. The 2025 inspiration is the author's recollection. The calculations below are a later exploration of it.

## 1. Which potential has a linear term?

On a round sphere set $s=\ell\chi$ and use the stereographic coordinate $r=2\ell\tan(\chi/2)$. Then

$$
 \frac{\cot\chi}{\ell}=\frac1r-\frac{r}{4\ell^2},
 \qquad
 \frac{\csc\chi}{\ell}=\frac1r+\frac{r}{4\ell^2}.
$$

The distinction between the two kernels matters. An attractive potential $-\kappa\cot\chi/\ell$ gives the exact Cornell shape $-\kappa/r+\kappa r/(4\ell^2)$ in that chart. The opposite relative sign applies to the cosecant. In an old lapse $1-2GM\cot\chi/(c^2\ell)$ the same substitution is exact. A lapse is not automatically the interaction potential of two quarks.

There is a physical check. The cotangent solves the radial Laplace equation away from the two poles since $\sin^2\chi\,\partial_\chi\cot\chi=-1$. Its flux is that of a source at one pole and a sink at the other. In proper distance,

$$
 V(s)=-\frac{\kappa}{s}+\frac{\kappa s}{3\ell^2}+O(\kappa s^3/\ell^4),
 \qquad
 \frac{dV}{ds}=\frac{\kappa}{\ell^2\sin^2(s/\ell)} .
$$

The curvature correction is real. Its apparent coefficient changes with the ruler. The force has a minimum at the equator and grows toward a second pole at finite proper distance. The unbounded chart coordinate is approaching that pole. On the sign quotient the shortest distance is at most $\pi\ell/2$, and the odd cotangent cannot be an ordinary single-valued scalar there. A physical flux-tube tension requires an independent test against physical separation.

Paper III instead uses the even kernels $F_0$ and $F_3$. For example,

$$
 \frac{F_3}{\ell}=\frac1r+\frac{r}{4\ell^2}
 -\frac{2r/\ell^2}{1+r^2/(4\ell^2)}.
$$

A useful warning on scales is that the ratio of the two terms of the stereographic cotangent potential is $r^2/(4\ell^2)$. At one femtometre with the illustrative $\ell=23.77$ kpc from Paper III this is about $4.6\times10^{-73}$. A microscopic rendering needs its own scale or dynamics. The association between cotangent potentials and quark models has substantial [prior work](https://link.springer.com/article/10.1140/epja/i2007-10444-0).

## 2. Exact return and a free choice of occupation

Let $a$ be the spatial antipode on the round cover. A positive-frequency transverse Maxwell mode of index $n\ge2$ has angular frequency $nc/\ell$ and parity $(-1)^n$ (Paper II, Proposition 27). The negative-frequency factor has the same sign after a half-period. By superposition the entire freely evolving transverse field satisfies

$$
 U(\pi\ell/c)=a^*,\qquad U(2\pi\ell/c)=1 .
$$

In the ordinary even sector on the events, the first evolution is already the identity. This conclusion uses the *round static* geometry, with no scattering, sources, damping or backreaction. A generic perturbed spectrum need not have a common period.

A single mode of arbitrary amplitude, a vacuum, and a thermal field all pass this return test. For a thermal state one additionally takes

$$
 \overline N_n=(e^{n\hbar c/(\ell k_BT)}-1)^{-1}.
$$

The observed [FIRAS spectrum](https://lambda.gsfc.nasa.gov/product/cobe/firas_overview.html) and [temperature determination](https://arxiv.org/abs/0911.1955) demand far more than recurrence. At the illustrative radius above, $\hbar\omega_2/k_B\simeq6.24\times10^{-24}$ K. At $T=2.72548$ K the index with $\hbar\omega_n=k_BT$ is about $8.73\times10^{23}$. A calculation about the lowest triplet alone cannot account for that spectrum.

A plausible next question for the Boltzmannian proposal is what selects the occupations. Even maximizing bosonic entropy at fixed mean energy and unconstrained photon number leaves the energy input to be derived. A local energy scale, coupling to matter and a way of maintaining or preparing the state are indispensable.

## 3. The three comparisons already in Paper I

At a reference use a normalized lift $z\in\mathbb C^2$. Use the existing moment vector of Proposition 67 with unit normalization,

$$
 u(z)=\frac1{\sqrt3}\binom{1}{\sqrt2\,z},\qquad P_z=u(z)u(z)^\dagger,\qquad Q_z=P_z-\tfrac13I_3 .
$$

This is a positive comparison in a three-channel space. The original active-space null matrix $ZZ^\dagger J$ squares to zero and is a different object. This distinction keeps the indefinite geometry intact.

There is a reason for the factor $\sqrt2$. In an isotropic ensemble, $\langle z\rangle=0$ and $\langle zz^\dagger\rangle=I_2/2$. Requiring equal second moments in all three slots of $(a,bz)$ gives $|b|^2=2|a|^2$. Isotropy supplies a normalization conditional on this choice of slots.

For normalized nonnegative weights $w_i$, put $m=\sum_i w_i z_i$ and $\sum_i w_i z_i z_i^\dagger=(I+\mathbf b\cdot\boldsymbol\sigma)/2$. A direct block multiplication gives the exact residual

$$
 \left\|\sum_i w_i Q_{z_i}\right\|_F^2
 =\frac{4\|m\|^2+2|\mathbf b|^2}{9}.
$$

The reference-selection equation of Paper I kills the first term. A directional second moment can remain. Thus the candidate condition of complete closure, $\sum w_i Q_{z_i}=0$, is strictly stronger than reference selection. The archive's proposed galaxy normal from a nonzero second moment would be absent in a completely closed ensemble. One should specify whether the two calculations concern the same population and scale.

With exactly three contributors, form the square matrix with columns $\sqrt{3w_i}u_i$. Closure makes its product with its adjoint the identity. The matrix is therefore unitary. Each weight is $1/3$, and $z_i^\dagger z_j=-1/2$ for distinct indices. A real example is $z_k=(\cos(2\pi k/3),\sin(2\pi k/3))^t$.

## 4. A test of what the rendering loses

For three lifts define

$$
 C=|\det[\,u_1\ u_2\ u_3\,]|^2.
$$

Hadamard's inequality gives $0\le C\le1$. Saturation is exactly the three-channel orthogonality above. With independent signs $\epsilon_i=\pm1$ applied to the lifts, the determinant becomes
$$
 \frac{2}{3\sqrt3}
 \left(\epsilon_2\epsilon_3[z_2,z_3]+\epsilon_3\epsilon_1[z_3,z_1]
 +\epsilon_1\epsilon_2[z_1,z_2]\right),
$$
where the brackets are two-column determinants. At the real $120^\circ$ triple, all three minors are $\sqrt3/2$. Keeping all signs or flipping them together gives $C=1$. Flipping just one gives $C=1/9$. All three event labels stay fixed.

The equal average over independent signs is also exact. Cross terms vanish. Using $|[z_i,z_j]|^2=(1-\mathbf n_i\cdot\mathbf n_j)/2$ for unit Bloch vectors gives

$$
 \frac18\sum_{\epsilon} C(\epsilon_1z_1,\epsilon_2 z_2,\epsilon_3 z_3)
 =\frac{9-|\mathbf n_1+\mathbf n_2+\mathbf n_3|^2}{27}\le\frac13 .
$$

This is a mathematical averaging test. Forgetting the signs by itself supplies no physical distribution. In particular $C$ cannot be assigned to the three ordinary events alone. A physical use requires a comparison that retains relative lifts, or a rule for transporting them to one frame. A determinant of three columns is invariant under simultaneous $SU(3)$ action, as in the antisymmetric singlet contraction. Large overlap with a volume form is different from producing a quantum singlet. The fractions above are comparison scores, with no experimental probabilities assigned.

## 5. Which changes of context can generate eight directions?

For any chosen channel the traceless generator has eigenvalues $(2/3,-1/3,-1/3)$ by its rank and trace. These are not identifications of electric charge. Exactly,

$$
 e^{i\phi P_z}=e^{i\phi/3}e^{i\phi Q_z},\qquad
 e^{2\pi i Q_z}=e^{-2\pi i/3} I_3 .
$$

The order-three center factor cancels against the common factor in a full $2\pi$ projector turn. Treating the relative factor as independently measurable requires a physical coupling. A common central phase disappears from an isolated ray.

In one orthogonal triple $P_iP_j=0$ for $i\ne j$. All the shifts commute, even if their eigenvalues are permuted. If all the $iQ_z$ are allowed as infinitesimal generators, the answer changes. In blocks,

$$
 3Q_z=\begin{pmatrix}0&\sqrt2 z^\dagger\\ \sqrt2 z&2zz^\dagger-I_2\end{pmatrix}.
$$

The even combination under $z\mapsto-z$ spans three traceless Hermitian directions on the lower block. The odd combination spans four real off-diagonal directions. A commutator of the odd generators for $z$ and $iz$ has a nonzero top diagonal entry, supplying the missing eighth direction. Thus their Lie algebra is $\mathfrak{su}(3)$. Keeping only the even combinations gives $\mathfrak{su}(2)$ in this particular linear construction. This does not exclude other event-based constructions.

There is a distinct photon analogy. For one helicity at $n=2$ the three lane modes have equal frequencies. In an isotropic thermal ensemble their occupation matrix is $\overline N_2 I_3$. Every unitary mixing preserves that matrix. A passive mixing cannot extract a traceless signal from it. Moreover the moment vector transforms as a singlet plus a doublet under the natural $SU(2)$ acting on $z$, whereas the rotating lane triplet transforms as spin one. The central element $-I_2$ acts differently in the two representations. Matching dimensions does not yield an equivariant identification. A model must explain what extra reference structure could relate these actions.

## 6. The remaining cost of separation

Even a freely varying change of basis $U(x)$ gives a locally flat connection $U^{-1}dU$ by the Maurer–Cartan identity. One needs a physical comparison law with curvature and a dynamics. In particular, the determinant score above is invariant under rephasing entire columns. A cost depending only on that score cannot detect a central phase attached to a column.

For a precise benchmark, give each oriented edge of a finite connected graph a flux in $\mathbb Z_3$, impose divergence equal to prescribed vertex charges modulo three, and charge a positive energy $\tau$ per unit length of edges with nonzero flux. Assume static unscreened sources and positive edge lengths.

- One unit source on a closed graph is impossible since the divergences sum to zero.
- For $+1,-1$ the occupied edges must join the two sites. Otherwise one connected component would have nonzero total divergence. A shortest path realizes the lower bound $E_{\min}=\tau d$.
- For $+1,+1,+1$ all three sites must be connected. A shortest connecting tree attains the minimum. Prune unused branches, then each edge separates one source from two, so the required flux on every remaining edge is nonzero modulo three. This permits a common junction.

This is a static example of how a discrete obstruction with a local cost can evade the spreading problem of §XLII.177(d). It assumes both the flux law and the cost. A model of dynamical quarks must also handle screening and string breaking. See the [lattice gauge theory overview](https://www.scholarpedia.org/article/Lattice_gauge_theories), [QCD on the lattice](https://link.springer.com/chapter/10.1007/978-3-030-38207-0_5) and [center symmetry qualifications](https://arxiv.org/abs/hep-lat/0302023). For the physical color theory compare the [PDG review](https://pdg.lbl.gov/2017/reviews/rpp2017-rev-qcd.pdf).

**Next test.** Fix comparison maps between adjacent contexts from the active-space records themselves. Ask whether a closed circuit can carry an unavoidable relative center factor that cannot be removed by changing representatives. Then minimize the cost over the still-allowed intermediate comparisons. If it vanishes, stays bounded, or spreads at negligible cost, the proposed mechanism has not confined anything. If it grows over a physical separation range, the model must still determine its coefficient and explain which observable sees it.

## Calculation record

The identities are derived above. Numerical checks in this session gave real span and commutator-extended ranks $7,8$ for $iQ_z$ on 50 random normalized complex lifts (NumPy default generator seed 94), and $3,3$ after averaging opposite lifts. For the real triple the eight sign scores were two ones and six ninths. On 1,000 additional random triples (seed 117, with one initial draw replaced by the real triple), the largest absolute discrepancy in the sign-average identity was below $7\times10^{-16}$. These are algebra checks on synthetic inputs, with no observational fit.

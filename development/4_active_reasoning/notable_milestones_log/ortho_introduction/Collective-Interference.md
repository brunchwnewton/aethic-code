# What three centrades can remember

*Projective Gravity · Cubic foundation v0.9 · A finite interference model*

In §18.6, a quadratic cost for fitting local shear references reduced to a determinant of a covariance matrix. Can interference itself generate that same cost? This chapter gives a positive answer for a small patch of a specified coherent experiment. At large separation a sign around the loop changes the answer. A final calculation tests how the positive spin inner product could be calibrated in the indefinite spotlight space.

## 1. A measurement with one freely adjustable phase per location

Prepare alternatives $i$ with positive weights $w_i$ summing to one and normalized two-component records $z_i$. Assume coherent recombination into the same output with matching splitter weights. For example use path amplitudes $\sqrt{w_i}$ on preparation and the same amplitudes in the output bra. Leave the record unread. With one compensating phase $b_i$ per path, the selected port has probability

$$
I(b)=\left\|\sum_i w_i e^{-ib_i}z_i\right\|^2 .
$$

This is a possible quantum model of relationships among centrades. It requires an identification of records with physical alternatives and a common output. A gravitational base alone supplies neither.

Each pair could attain its individual best interference if allocated its own independent phase correction. Their sum gives an upper bound with entries $G_{ij}=z_i^\dagger z_j$,

$$
U=\sum_{ij}w_i w_j |G_{ij}|,\qquad I_*=\max_b I(b).
$$

The accessible difference $\mathcal D=U-I_*$ separates a joint phase disagreement from ordinary distinguishability. Even ideal phase agreement can leave $I_*<1$ because record directions differ. The total loss is $(1-U)+\mathcal D$. Pairwise overlaps are measurable in separate reference runs. A common phase standard across channels is needed to perform the optimization.

Expanding the squared norm gives the exact finite expression

$$
\boxed{\mathcal D=
\min_b\,2\sum_{i<j}w_iw_j |G_{ij}|
[1-\cos(\arg G_{ij}-b_j+b_i)].}
$$

Omit zero overlaps. At a stationary point the weighted sine residuals at every node sum to zero. A common phase is free. For any choices of the individual lifts $z_i\mapsto e^{i\eta_i}z_i$ a corresponding shift of $b_i$ leaves the experiment unchanged.

An independent way to compute the global optimum reduces any number of phases to a search on one sphere. Maximize the norm by taking its overlap with a unit analyzer $y$. For fixed $y$, choose the individual phases so all these scalar contributions agree. Interchanging the two maxima gives

$$
\boxed{\sqrt{I_*}=\max_{|n|=1}\sum_i w_i\sqrt{(1+n\cdot n_i)/2}.}
$$

Here $n$ is the analyzer Bloch vector and $n_i$ the record directions. This computation needs no search over all local phases at once.

## 2. The first irreducible loop

A single edge can always be aligned. On a tree each new vertex can be aligned with its parent. On any graph exact alignment requires that the product of unit overlap phases around every cycle of nonzero edges equal one. This also suffices by choosing phases along a spanning tree in each component.

For three pure qubit records, the oriented invariant is

$$
\begin{aligned}
B_{123}&=G_{12}G_{23}G_{31}=\operatorname{tr}(P_1P_2P_3)\\
&=\tfrac14[1+n_1\cdot n_2+n_2\cdot n_3+n_3\cdot n_1
+i n_1\cdot(n_2\times n_3)] .
\end{aligned}
$$

The Pauli product gives this identity. The complex conjugate occurs in the forward step convention of §20. For three nonorthogonal neighbors the shorter geodesic triangle on the Bloch sphere has Berry phase $-\arg B_{123}$, or minus half its signed solid angle modulo $2\pi$. One can see this by transporting each consecutive spinor in phase along its shortest great-circle arc. The leftover closing phase is the conjugate product. If an edge is orthogonal, no unique shortest arc or nonzero loop product exists. See [Wong, Cheng and Chu](https://arxiv.org/abs/quant-ph/0410053) for the projective phase construction.

### A sharp global condition for the complete comparison

For arbitrarily many qubit records with all pairs tested,

$$
\boxed{\mathcal D=0\quad\Longleftrightarrow\quad
\text{all Bloch directions fit on a closed semicircle of one great circle}.}
$$

**Proof.** Exact alignment gives representatives with real, nonnegative pairwise inner products. If the vectors span only one complex line, the statement is immediate. Otherwise take the first two independent representatives through Gram–Schmidt. Every coefficient of every record in that orthonormal basis is real since it is obtained from real overlaps. All representatives are therefore real unit two-vectors. Taking one as angle zero puts the others within $[-\pi/2,\pi/2]$. Pairwise nonnegativity then puts their total angular spread at most $\pi/2$. Passing to Bloch directions doubles these angles. Conversely rotate a containing semicircle onto a real meridian and use half-angle lifts. Every overlap is nonnegative. This proof includes zero edges.

The common real direction has become a **common real basis for the records with a sign constraint**. There is no preferred global basis. A mere common great circle is insufficient. For example three equatorial points spaced by $120^\circ$ have a real description but their product is $-1/8$. No choice of signs fixes all comparisons. If orthogonal edges are missing, a four-cycle can be obstructed even when every triangular product is zero. Four equally spaced equatorial points give such a cycle.

## 3. Recovering the earlier flattening functional

Work in one calibrated positive spin space near a reference state, with bounded complex coordinates $\zeta_i=x_i+iy_i$ and scale $\epsilon$,

$$
z_i=\frac{(1,\epsilon\zeta_i)^T}{\sqrt{1+\epsilon^2|\zeta_i|^2}},
\qquad \mu=\sum_iw_i\zeta_i .
$$

Then $G_{ij}$ has a positive real denominator and numerator $1+\epsilon^2\bar\zeta_i\zeta_j$. In particular

$$
\arg G_{ij}=\epsilon^2\operatorname{Im}(\bar\zeta_i\zeta_j)+O(\epsilon^4),
\qquad |G_{ij}|=1-\tfrac12\epsilon^2|\zeta_i-\zeta_j|^2+O(\epsilon^4).
$$

The first expression is exactly the earlier straight-edge shear at leading order. For a triangle its sum is twice the signed area times $\epsilon^2$. At zero scale all phases agree at the global optimum. Fixing the common phase leaves a positive-definite Hessian for the loss. Compactness and the implicit function theorem then put the global minimizer near that solution, with $b_i=\epsilon^2 c_i+O(\epsilon^4)$ in a continuous gauge.

Expand the cosine. With $a_{ij}=\operatorname{Im}(\bar\zeta_i\zeta_j)$ the optimized leading term is

$$
\begin{aligned}
\mathcal D&=\epsilon^4\min_c\sum_{i<j}w_iw_j(c_j-c_i-a_{ij})^2+O(\epsilon^6),\\
c_i-\bar c&=\operatorname{Im}(\bar\mu\,\zeta_i),\qquad \bar c=\sum_i w_i c_i.
\end{aligned}
$$

Write $u_i=\zeta_i-\mu$. The residuals are $-\operatorname{Im}(\bar u_i u_j)$ and have zero weighted sum at every vertex, proving optimality. Let $\Sigma$ be the weighted covariance of $(x_i,y_i)$. Expanding its determinant as a sum of squared two-row minors gives

$$
\boxed{\mathcal D=\epsilon^4\det\Sigma+O(\epsilon^6)
=4\epsilon^4\sum_{i<j<k}w_iw_jw_k\mathcal S_{ijk}^2+O(\epsilon^6).}
$$

For the last equality take the Gram determinant of the three columns $1,x,y$ with weights $w_i$. Its Schur complement is $\Sigma$ and each three-row determinant is twice an oriented triangle area $\mathcal S_{ijk}$. This recovers the coefficient of the [earlier comparison cost](Cubic-Transport.html#feedback) per unit $\kappa$ with the chart normalization fixed. It does not equate the full unipotent transport with a unitary phase.

The first distinguishability loss occurs earlier,

$$
1-U=\epsilon^2\operatorname{tr}\Sigma+O(\epsilon^4).
$$

Here are two effects with different leading powers. Pairwise loss measures spread. The extra loss from requiring one phase per location measures area. At fixed spread the determinant favors flattening. If points are allowed to coincide without penalty, collapse also wins. A measured intensity alone mixes both losses. Separately determining $U$ is essential to isolate the fourth-order term.

**Beyond the patch.** Points on an affine line in the coordinate chart have zero leading determinant. They need not belong to a single great circle. For $\zeta=-1+i,i,1+i$ one has $B_{123}$ proportional to $(1+\epsilon^2-i\epsilon^2)^2(1+2i\epsilon^2)$. Its imaginary part before normalization is $2\epsilon^4$. Thus the leading area vanishes but the finite phase obstruction survives for $\epsilon\ne0$. A line through the origin does map to a great circle. The semicircle test still applies.

## 4. Three records with an exact answer at every scale

Use equal weights and the three spinors $z_j=(1,r e^{2\pi i j/3})^T/\sqrt{1+r^2}$. Set $s=(1-r^2)/(1+r^2)$, their common Bloch height. The nearest-neighbor overlap in cyclic order and its magnitude are

$$
g=\tfrac12[(1+s)+(1-s)e^{2\pi i/3}],\qquad
|g|=\tfrac12\sqrt{1+3s^2}.
$$

Their average spin density is diagonal with eigenvalues $(1+s)/2,(1-s)/2$. Cauchy–Schwarz in the analyzer formula bounds $I_*$ by its largest eigenvalue. The corresponding pole saturates it because the three overlap magnitudes are equal. Thus

$$
U=\frac{1+\sqrt{1+3s^2}}3,\qquad I_*=\frac{1+|s|}2,\qquad
\boxed{\mathcal D=\frac{1+\sqrt{1+3s^2}}3-\frac{1+|s|}2.}
$$

The northern solution uses equal phases. The southern solution removes one turn of phase around the three sites. At $s=0$ both pole analyzers attain the maximum. Away from the poles and the equator, the sign of $s$ decides which is better. The kink comes from switching between these two optima.

| Bloch height | Pairwise bound | Best simultaneous output | Extra loss |
|---|---:|---:|---:|
| $1$ or $-1$ | $1$ | $1$ | $0$ |
| $1/2$ or $-1/2$ | $(2+\sqrt7)/6$ | $3/4$ | $(2\sqrt7-5)/12$ |
| $0$ | $2/3$ | $1/2$ | $1/6$ |

At the equator $g^3=-1/8$ and the closing phase is $\pi$. Near the north pole $\mathcal D=r^4/4+O(r^6)$, as predicted by the planar covariance $I_2/2$ of the unit equilateral input. The cyclic ordering here is a prepared comparison. This is not a derivation of three flavors. This $s$ labels the records' height. Identifying it with the signed imbalance of the joint state in §21 would require a preparation rule.

<!--TRIANGLE09-->

## 5. A positive spin comparison from indefinite spotlight data

The previous section used positive spin norms. In §18 the complex null chart lives in a space with a different metric. For the antidiagonal $J$ with $J_{13}=J_{31}=J_{22}=1$, all representatives $v(\zeta)=(\zeta,1,0)^T$ have $v_i^\dagger Jv_j=1$ for every pair. Using that overlap directly would erase the entire phase experiment. The nullity here concerns the induced directions on the projector orbit. The representatives themselves have positive $J$-norm.

### A reference that can supply the extra information

Take a negative line with $T^\dagger JT=-1$. Reverse the sign along that line to define

$$
H_T=J+2JTT^\dagger J,\qquad
v^\dagger H_T v=1+2|\bar T_3\zeta+\bar T_2|^2 .
$$

Orthogonally decomposing any vector into the negative line and its $J$-positive complement proves strict positivity. On our chart all of the $H_T$ overlaps are exactly those of the two-component vectors $(1,\sqrt2(\bar T_3\zeta+\bar T_2))^T$. Normalization therefore gives the spin chart used above, with origin, scale and phase supplied by $T$ up to basis choices. A fixed chart of this kind is one possible connection to the spatial lane. It does not identify the two bundles globally.

### Can the comparisons choose that line themselves?

Use the trial positive cost

$$
\mathcal C(T)=\sum_i w_i |T^\dagger Jv_i|^2 .
$$

This is half the excess summed positive norm above the fixed $J$-norms. It is covariant under simultaneous $J$-unitary changes of data and reference. It is not the original gravity action.

For one centered chart with nonzero variance $V$ the cost is $V|T_3|^2+|T_2|^2$. Sending $T_3\to0$ and choosing $T_1=-1/(2\bar T_3)$, $T_2=0$, drives the cost to zero. No negative line attains it. A single such family has a runaway even though it contains arbitrarily many points.

Now allow two centered collections $v=(\zeta,1,0)^T$ and $v'=(0,1,\eta)^T$ with positive total weights summing to one. Let $A$ and $B$ be their respective within-collection mean squared radii times their total weights. The complete cost is

$$
\mathcal C=A|T_3|^2+B|T_1|^2+|T_2|^2 .
$$

The constraint implies $2|T_1||T_3|\ge1+|T_2|^2$. The arithmetic–geometric mean inequality gives $\mathcal C\ge\sqrt{AB}+(1+\sqrt{AB})|T_2|^2$. For $A,B>0$ equality at the minimum fixes the relative phase and ratio. Up to a common phase,

$$
\boxed{T=\tfrac1{\sqrt2}((A/B)^{1/4},0,-(B/A)^{1/4})^T,\qquad
H_T=\operatorname{diag}(\sqrt{B/A},1,\sqrt{A/B}).}
$$

The two induced chart scales are reciprocal. At balance the standard positive metric is recovered. The reference follows the distribution of comparisons. Neither a single privileged location nor an absolute value of either variance is required. The assumption of two collections with these incidence relations is substantive.

### General stationary rule and the small-patch test

For arbitrary supplied representatives put $M=\sum_i w_i v_i v_i^\dagger$. With $M$ positive definite, set $K=JMJ$. Varying the cost gives $KT=-cJT$. Whiten with $y=K^{1/2}T$. The Hermitian matrix $K^{-1/2}JK^{-1/2}$ has exactly one negative eigenvalue $\nu$. Since $-1\ge\nu\|y\|^2$, the least cost is $-1/\nu$, reached only along that eigendirection. This proves uniqueness of the negative reference line for spanning data. Singular data require their own analysis. In particular, two non-centered populations need not follow the diagonal formula.

With a fixed centered calibration let $a^2=\sqrt{B/A}$. On the first chart the normalized spinor $(1,a\zeta)^T/\sqrt{1+a^2|\zeta|^2}$ has curvature

$$
F_T=-\frac{2a^2}{(1+a^2|\zeta|^2)^2}\,dx\wedge dy .
$$

The earlier shear for a loop is twice its signed planar area. For sufficiently small loops of ordinary shape near the origin the spin phase therefore approaches minus $a^2$ times the shear. A circle of radius $R$ makes the first correction exact. Its lifted phase is $-2\pi a^2R^2/(1+a^2R^2)$ while the shear remains $2\pi R^2$. The compact phase and the shear separate at finite radius. A nonidentity unipotent shear cannot itself be unitary in any fixed positive norm.

**A test that could fail.** The stationary calibration and the phase experiment are two consecutive constructions. If the records move, a changing $T$ also changes the spin basis and its connection. To combine them variationally one must vary the full cost, specify transport between the fitted positive planes and check whether the chosen negative reference survives. Even a unique negative line does not select an ordinary four-plane, a full common real slice or a spacetime stress tensor. This remains the gap between this model and a derivation of the shared spatial and quantum localization principle.

[Common geometry](Common-Geometry.html) · [Spin selection](Spin-Selection.html) · [Earlier shear](Cubic-Transport.html#area)

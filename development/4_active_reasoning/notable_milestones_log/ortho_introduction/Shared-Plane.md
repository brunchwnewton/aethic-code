# How two cubics can select one ordinary plane

*Entry 811 · Collective selection · First of three derivations*

A centrade in isolation has no distinguished ordinary plane in this model. Put two different cubic comparison laws on a common set of transported directions. Each now permits a family of planes. The two families can meet in a single plane locally. A cost for disagreement then has a strict minimum even though **neither centrade has a potential that chooses one member of its family**.

There is a second result. At that minimum, changing the relative weight of compatible records can change how firmly the plane is held without moving it at all. A third, incompatible record can move it and leave a calculable residue. This distinction matters for the proposal that the distribution of bodies generates gravity.

[Exact pair](#pair) · [Change the third weight](#pair-lab) · [Read the field from the plane](Ernst-Bridge.html) · [Test one metric for several sources](Projective-Sources.html)

## 1. What is allowed to exist before selection?

Entries 803–806 ask for a selection law that has no intrinsic application to an isolated spotlight. Keep the distinction between a local cubic, the family of possible ordinary readings of it and a comparison between localizations. The [earlier trial](Selecting-Pi.html#action) already had thirty prepared records, a reference and a comparison protocol. It describes the response **given** those surroundings.

Here is a different construction. Suppose an overlap permits the transport of two cubic tensors to one real eight-dimensional comparison space with a common trace pairing $B$ of signature $(4,4)$. Each transported cubic has its own product $\star_i$. For a candidate plane, both can ask what its directions generate under multiplication. No common ordinary plane, real conjugation of the three channels, clock axis or positive norm is given to the selector.

This is already a restriction of the opening. Common transport and agreement of the recovered eight-dimensional pairings are significant hypotheses. The real vector space here models infinitesimal comparisons **after** an overlap is available. It does not specify a real slice of the full complex opening, or require that opening to have eight dimensions. We also choose the local algebraic type of acceptable planes. Why the wider Aethus supports these overlaps and this type remains open.

The new working note, *Several spotlights, one metric*, reports a four-centrade positive Hessian using sums of individual scalar invariant costs, and a common flat for two within that test. Its r499–r501 scripts and four-centrade input matrices were not attached. Here the comparison is intrinsically mixed. The number two below is an existence result for this different action. It is neither a correction of those numerical eigenvalues nor a universal minimum count for the program.

## 2. The algebra and the one-centrade test

Let $\mathcal J_0$ be the traceless matrices self-adjoint for the Hermitian form $J$ interchanging axes 1 and 3. Write

$$
X=\begin{pmatrix}
 a+ib & u-it & m+n\\
 v+iy & -2a & u+it\\
 m-n & v-iy & a-ib
\end{pmatrix}.
$$

Use the coordinate order $(a,m,u,v\,;\,b,n,t,y)$ with unit matrices $(A,M,U,V\,;\,B_0,N,\widetilde U,\widetilde V)$. These are internal coordinates, distinct from the angular coordinates of P1. In particular $U=E_{12}+E_{23}$, $V=U^T$, $M=E_{13}+E_{31}$ and $N=E_{13}-E_{31}$.

$$
\begin{aligned}
 B(X,Y)&=\tfrac12\operatorname{tr}(XY),\qquad Q(X)=3a^2+m^2+2uv-b^2-n^2+2ty,\\
 X\star Y&=\tfrac12(XY+YX)-\tfrac23B(X,Y)I,\qquad D(X)=\det X.
\end{aligned}
$$

The [cubic and its recovered pairing](Inside-the-Cubic.html#recovery) already give this product by $B(X\star Y,Z)=3C(X,Y,Z)/2$. The following calculation uses no independent multiplication data.

Set $P_0=\operatorname{span}(A,M,U,V)$ as the model plane. Write $\Pi_P$ for the $B$-orthogonal projection onto a nondegenerate plane $P$. A nearby Lorentzian four-plane is the graph of a $4\times4$ real matrix $K:P_0\to P_0^\perp$, so there are 16 plane variations. The projector derivative, in these two blocks, is

$$
\dot\Pi=\begin{pmatrix}0&G_p^{-1}K^TG_q\\K&0\end{pmatrix},
$$

with $G_p,G_q$ the Gram matrices of $B$ on the blocks. A fixed-metric *change of cubic* has 20 parameters. At the model plane the 12 block rotations contribute six per side. No infinitesimal cubic automorphism stays within those blocks since the eight orbit maps below are independent. Modulo those automorphisms, eight further directions mix the blocks. This gives the local count $6+6+8$. A *change of plane* has 16. These are different variation problems.

### Why a scalar of one unmarked cubic cannot choose this plane

For a smooth cost built invariantly from one $B,D$ and an unoriented trial $P$, three symmetries fix $P_0$. Complex conjugation reverses all its normal directions except $N$. Thus an invariant first derivative could only see the row of $K$ pointing to $N$. Conjugation by $\operatorname{diag}(1,-1,1)$ removes the $U,V$ columns of that row. Conjugation by $J$ reverses $N$ and preserves $A,M$, removing what remains. The derivative must vanish. This argument assumes the full indicated symmetry, including the discrete operations.

Conjugating by $SU(2,1)$ sweeps out an eight-dimensional orbit $\mathcal O$ of planes, with the same cost throughout. Indeed the eight maps

$$
K_j(X)=\operatorname{pr}_{P_0^\perp}[iE_j,X],\qquad X\in P_0
$$

are independent for the eight coordinate matrices $E_j$ above. The Hessian at the stationary plane annihilates the orbit tangent. Even a cost breaking the discrete symmetries but preserving continuous conjugation cannot have an isolated minimum there.

The note's larger ten-dimensional flats concern particular quadratic forms. For an indefinite Hessian, $x^THx=0$ need not imply $Hx=0$. A direction along which the quadratic cost vanishes, a symmetry and a direction invisible to every record must be tested separately.

## 3. A way to recognize the allowed family without marking a clock

For each cubic, form the part of a product of two plane directions that escapes the plane,

$$
\ell_P(X,Y)=(I-\Pi_P)(X\star Y),\qquad X,Y\in P.
$$

In the model plane, $U^2=(M+N)/2$ and $V^2=(M-N)/2$. Every other basis product stays inside. Thus there is **one** direction of escape, with negative norm and zero determinant. Its sign is immaterial. We propose the following local admissibility rule,

$$
\boxed{\dim\operatorname{im}\ell_P=1,\quad B(n_P,n_P)<0,\quad D(n_P)=0,\qquad
0\ne n_P\in\operatorname{im}\ell_P.}
$$

Here the image is that of the induced linear map on symmetric pairs. Both the permitted plane and the missing real direction are allowed to vary. At the model plane, adjoining $N$ recovers the five-real-dimensional subspace of real matrices. Each conjugate recovers its own such real slice.

**Local proof.** Stack the ten leakage columns in the normal coordinates of a graph over $P_0$. Use the $UU$ column and the $N$ row as pivot. The minors imposing rank one have a differential of rank seven. Requiring that the actual orthogonal pivot vector have zero determinant adds one independent equation. To reproduce the ranks, let $p,q$ be the coordinate inclusions of the two blocks and $e_i$ the four plane basis columns. To first order the lower coordinates of the leakage vary by

$$
\delta\ell_{ij}=q^T[(qKe_i)\star(pe_j)+(pe_i)\star(qKe_j)]
-Kp^T[(pe_i)\star(pe_j)].
$$

Add the upper correction $-G_p^{-1}K^TG_q\ell_{ij}$ for the determinant derivative. In row-major order for $K$, the independent minors can be taken from the $B_0$ row at $AA,AU,AV,MU,MV,UV,VV$. The eighth derivative is $\operatorname{tr}((N/2)^2\delta\ell_{UU}^{\mathrm{full}})$. The [exact calculation](checks/collective_811.py) verifies all eight rows and their common kernel.

The orbit already supplies an eight-dimensional family satisfying every condition. The eight independent equations cut out a smooth eight-dimensional manifold near $P_0$. The orbit is open in it by equal tangent dimension. Thus these tests characterize the orbit **locally**. Other components or ranks far from it are outside the proof.

This is a replacement for supplying a preferred $Y$. The [single-record reconstruction](Selecting-Pi.html#plane) still works on its calibrated family. The admissibility test here covers the full local orbit. It supplies no individual rule choosing a plane on it.

## 4. An exact pair with one isolated common plane

Use the first cubic above. Define the second by $D_2(X)=D_1(R^{-1}X)$, where

$$
R=I_4\oplus R_q,\qquad
R_q=\frac1{19}\begin{pmatrix}
13&8&4&-16\\
-24&13&16&12\\
-16&-4&17&8\\
-12&16&8&25
\end{pmatrix}.
$$

$R$ preserves $B$ and has determinant one. It fixes the entire model plane. The two five-dimensional real slices containing it add respectively $N$ and $RN$. Since these are independent, their intersection is exactly $P_0$. This is an example with planted agreement, chosen so that we know the answer for verification. The test for candidate planes uses only the two transported products.

Put the vectorized $K_j$ of §2 in the columns of $O_1$ and the conjugated ones in $O_2$. In the stated order and row-major flattening,

$$
\boxed{\det[O_1\ O_2]=\frac{764411904}{130321}\ne0.}
$$

Thus the allowed variations of the two planes fill the 16-dimensional space with zero intersection. Equivalently, the two sets of eight local equations in §3 have combined rank 16. The common plane is isolated in this patch. Under sufficiently small independent changes of either transported cubic in its fixed-metric orbit there is still a unique nearby intersection, by the implicit function theorem. It generally moves. No global uniqueness is asserted.

### How the pair can supply its own positive comparison norm

The split form $B$ cannot be used directly to turn a mismatch into a positive penalty. For $L^{(i)}_x y=x\star_i y$ define a self-adjoint endomorphism $T$ by

$$
B(x,Ty)=\tfrac12\operatorname{Tr}_{8}
(L^{(1)}_xL^{(2)}_y+L^{(1)}_yL^{(2)}_x).
$$

Here the trace is on **eight** real components. Interchanging the cubics leaves $T$ unchanged. Identical cubics give $T=5I/3$ and no basis. For the pair above the eight eigenvalues are real and simple. The script isolates one exact characteristic root in each interval

$$
(0,.05),\ (.6,.7),\ (.9,1.1),\ (1.15,1.3),\
(2.3,2.45),\ (2.5,2.65),\ (3.4,3.55),\ (3.65,3.8).
$$

Distinct eigenlines are $B$-orthogonal and none can be null, since together they span a nondegenerate space. Choose real unit representatives $f_j$ with $|B(f_j,f_j)|=1$. Define

$$
H_{12}(x,y)=\sum_j B(f_j,x)B(f_j,y).
$$

Changing any eigenvector sign or order has no effect. This positive form is equivariant when both cubics and their transport move together. It is a comparison norm. The gravitational interval still uses $B$. For a general pair this particular construction can fail at a complex spectrum or an unresolved indefinite eigenspace. A simple real spectrum persists on an open set.

**Clock test.** Restrict $B$ and $H_{12}$ to the common plane. The generalized eigenvalues of $B_p v=\lambda H_{12,p}v$ are approximately $-0.93277,0.35742,0.78713,0.96551$. There is exactly one negative line by inertia. Thus the same pair gives a candidate rest axis without a supplied observer in this example. A time orientation, an integrable clock and an inertial background over a region require more. This local timelike line need not coincide with a stationary Killing vector.

## 5. An action term with no isolated-centrade version

Take one admissible $P_i$ from each orbit and compare the projectors,

$$
\boxed{
F_{12}=\tfrac12\|\Pi_{P_1}-\Pi_{P_2}\|_{H_{12}}^2,
\qquad
\|D\|_H^2=\operatorname{Tr}(H^{-1}D^THD).
}
$$

This is a positive scalar, invariant under simultaneous changes of comparison frame. The norm and the comparison both need the pair. No one-body restoring term appears. At agreement its Hessian is the Gram matrix of the difference of projector differentials. The determinant in §4 proves positive definiteness. In the exponential coordinates $iE_j$ for each copy the smallest and largest eigenvalues are approximately $0.08786$ and $439.82$. Their magnitudes depend on coordinates. Definiteness does not.

A version with an explicit common plane uses $\frac12\sum_i w_i\|\Pi_P-\Pi_{P_i}\|_{H}^2$ and minimizes over $P_i\in\mathcal O_i$. The norm can come from one retained pair or a specified average of available pair norms. At exact agreement either construction picks the same plane for two bodies. They give different fluctuation costs. A selected $P$ outside an individual orbit must pass a separate field test in the [next chapter](Ernst-Bridge.html#trace).

**Why this evades the two-centrade flat in the note.** A sum of scalars using only each centrade's own tensors has much more restricted individual Hessians. Here even the ruler for a mismatch contains both products. The mixed action supplies an existence proof under the hypotheses of §1. It does not derive this particular penalty, orbit type or overlap transport from a unique microscopic count.

**What the minimum cannot do.** If the two families intersect, multiplying their mismatch by any positive distance-dependent weight leaves the minimum at zero. Even the first derivative of this minimum with respect to the comparison data vanishes while intersection persists. Stiffness can be large at zero force. Assigning masses to these weights alone cannot generate a multi-body field in this case.

## 6. The first disagreement that survives adjustment

Use the common-plane version near a shared solution. Work in its 16-dimensional tangent space with the norm from projector variations. Let $x$ be the displacement of the common plane and $b_i$ the displacement of the individual family. Let $J_i$ have orthonormal rows spanning the normal to its eight orbit directions. Minimization over the directions in each family gives, through quadratic order,

$$
F(x)=\tfrac12\sum_i w_i|J_i(x-b_i)|^2
=\tfrac12\|Dx-d\|^2,\qquad
D_i=\sqrt{w_i}J_i,\quad d_i=\sqrt{w_i}J_i b_i.
$$

Stack the blocks $D_i,d_i$. If the rank is 16,

$$
\boxed{x_*=(D^TD)^{-1}D^Td,\qquad
F_*=\tfrac12\|(I-DD^+)d\|^2.}
$$

The superscript $+$ denotes the Moore–Penrose inverse. The surviving disagreement is the part that no change of common plane can absorb. When each orbit can be displaced freely the count of independent incompatible data is $8N-16$ for a full-rank stack. For two transverse families it is zero, for three it is eight. Restricted displacements or constraints on the gravity base can change those counts.

For equal pair weights the 16 Hessian eigenvalues are $1\pm\cos\alpha_j$, from the principal angles between the two normal spaces. To see this, use $DD^T$ with identity diagonal blocks and $J_1J_2^T$ off diagonal. A singular value decomposition gives eight two-by-two problems. The largest cosine in this example is about $0.990059$. Hence the softest common-plane variation has stiffness about $0.009941$ in these conventions. This sensitivity is distinct from the two-plane coordinates of §5.

### A solvable third comparison

Take $w_1=w_2=1$, $w_3=w$, and a third family whose normal coincides to leading order with the first, displaced by $\epsilon d$ in its own unit normal coordinates. Because $(J_1,J_2)$ is invertible as a stack, the two coordinates can be minimized independently. One obtains

$$
J_1x_*=\frac{w}{1+w}\epsilon d,\qquad J_2x_*=0,\qquad
\boxed{F_*=\frac{w}{2(1+w)}\epsilon^2.}
$$

These equations are exact in the quadratic model. For the projection of the identity graph variation into normal space one, normalized in the pair norm, $\|x_*\|/|\epsilon|=2.48659\,w/(1+w)$. The factor greater than one is a consequence of the angle between the two families. In a nearly parallel pair this amplification can be much larger.

<!--PAIR811-->

### When weights and geometry both settle

Assign normalized weights a positive prior $p_i$ and a cost $\beta^{-1}\sum_iw_i\log(w_i/p_i)$. In the separable linear benchmark $f_i(x)=|J_i(x-b_i)|^2/2$, eliminating the weights gives

$$
F_\beta(x)=-\beta^{-1}\log\sum_i p_i e^{-\beta f_i(x)},\qquad
\nabla^2F_\beta=\sum_iw_i\nabla^2 f_i-\beta\,\mathrm{Cov}_w(\nabla f_i).
$$

Thus disagreement in the forces can destabilize a compromise even when each fixed-weight stiffness is positive on its normal space. At exact agreement the covariance vanishes. Priors with no support on one necessary witness can remove stiffness. For genuinely interacting weights use the derivative of the total cost with respect to each weight, including any response of the comparison norm. These are statistical hypotheses. They do not turn the Lorentzian Einstein action into a positive energy.

There is a second statistical effect if the common plane is **integrated** in a local Gaussian approximation with a fixed flat measure. For a positive stiffness $K$, the extra free energy is $(2\beta)^{-1}\log\det K$ up to configuration-independent terms. For the pair with weights $w_1,w_2$ this determinant is $(w_1w_2)^8\prod_j\sin^2\alpha_j$. Thus two exactly compatible families may differ statistically. At a soft mode the Gaussian approximation loses control. A changed measure contributes its own term. Counting all closings is an extra choice beyond the [existential Aethus rule](Many-Centrades.html#conjunction).

## 7. Hopscotch, dimension and a nonlinear check

In the witness, the fixed-metric symmetries of the two cubics span two eight-dimensional Lie algebras with zero intersection. The 16 generators together with their first mixed commutators have rank **28**, the dimension of $\mathfrak{so}(4,4)$. This exact rank is a control on algebraic reach if each family may in turn be released. It gives no authority for such releases. Remaining in both symmetries simultaneously would give zero infinitesimal freedom. Hops restricted to the subgroup preserving the split stay in the 12-dimensional block algebra. Its brackets preserve the plane too.

Two actual reorientations also have a mixed response. In the graph coordinates above let $K=I_4$ and $K'=\operatorname{diag}(1,-1,1,-1)$. Exponentiate the $B$-skew block matrix with lower block $K$ and upper block $-G_p^{-1}K^TG_q$, and analogously for $K'$. Act on the first and second cubic separately. Solving their two orbit graphs for equality and taking a centered mixed derivative gives norms $16.88386$ and $16.88367$ at steps $0.0002$ and $0.0001$. This is a numerical local nonadditivity check in one chart. The coefficient changes with coordinates. It is not a gravitational curvature invariant.

| Question | Operation | In this example |
|---|---|---|
| What can each of two observers read separately in common? | Quotient by the sum of the two linear kernels | Dimension 0 for complementary orbit tangents used as kernels |
| What can they recover if both comparisons are retained? | Quotient by their intersection | Dimension 16 in the plane variation problem |
| What is reachable by ordered releases? | Lie closure of specified admissible generators | Dimension 28 in the ambient rotation algebra |
| What must a common readout forget if it is constant along every allowed motion? | Quotient by the integrable closure, on regular patches | Requires those motions to be declared unobservable |

The second line assumes the individual *normal readings* $J_i x$ can be compared. It is not the rank of the scalar cost at the minimum. Using ten-dimensional null subspaces of indefinite quadratic forms as which-path kernels would require a separate operational premise.

The older lane calculation gives a useful independent check. On a uniform unit sphere $\langle n_an_b\rangle=\delta_{ab}/3$. Two serial factors $(1+\xi a\cdot n)(1+\zeta n\cdot m)$ integrate to $1+\xi\zeta a\cdot m/3$. For $r$ simultaneous factors in one direction the variable $z=(1+n\cdot m)/2$ has density $(r+1)z^r$ on $[0,1]$. Its dipole and quadrupole are $r/(r+2)$ and $r(r-1)/[(r+2)(r+3)]$. Propagating a record and retaining all witnesses are different experiments.

A bracket of internal hops is not automatically the vertical bracket of horizontal spacetime lifts. Identifying the two requires an explicit connection and a map preserving the relevant brackets. [What must descend](Ernst-Bridge.html#descent) gives the gravity test.

## 8. What has actually emerged?

In this open class near the witness, two products can select a local plane, fix a rest line and leave no individually imposed restoring force. Their five-dimensional real slices intersect in the plane. The word *real* here refers to real matrices for two transported conjugations. This does not construct a single involution on the author's entire opening. It also leaves a global branch choice and the physical status of the mixed comparison norm open.

For Entry 803 and the scramble-verse of Entries 680–681, an operational proposal is to call a family's neighborhood relation shared when it passes these comparisons and the tests of gravitational descent over an extended patch. A neighboring choice may fail that test while leaving a residual force in §6. Neither experienced spaciousness nor a specific particle sector follows from a tangent-space rank.

[The common real slice](Common-Reality.html) · [Next · From the plane to stationary gravity](Ernst-Bridge.html) · [Computational certificate](checks/collective_811.py) · [Research record](Entry-811.md)

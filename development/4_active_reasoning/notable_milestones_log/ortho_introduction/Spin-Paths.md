# From the two lanes to a quantum spin

**Cubic foundation v0.9.** See the [Aethic record formulation](Aethic-Spin.html) for how the supplied finite path-kernel papers organize the assumptions of this construction, and [the mode test](Spin-Selection.html) for a proposed selection energy.

*Projective Gravity · Cubic foundation v0.8 · 19 December 2026*

**What is within reach?** A single round spotlight supports an exact spin-half propagator. The construction below starts with the lane, specifies which amplitudes we keep, then derives a sum over histories. The geometry fixes the Berry term once this sector is chosen. The choice of quantum amplitudes, dynamics and probabilities still has physical content.

## 1. Law I(a) and the two distinct quotients

**Foundational convention.** Gravitational identity belongs to the complex event line. On the connected determinant-normalized two-by-two group leaf we equivalently identify the points related by a symmetry preserving both calibrated lane coframes individually. This means fixed frames, with no compensating rotation of their labels.

Write the unit group point as $q$. Preserving $q^{-1}dq$ forces a map to have the form $q\mapsto aq$ with $a$ constant. Preserving $dq\,q^{-1}$ as well forces $a$ into the center. On $SU(2)$ and $SL(2,\mathbb C)$ the orbit is exactly $\{q,-q\}$, also the intersection of $\mathbb Cq$ with $\det=1$. The principle is adopted. The equality of the two orbits is proved. For a deformed leaf without these frames the event line remains primary. The complex cubic center is a separate threefold extension.

On the round leaf set $z=qe_1$, $z^\dagger z=1$, and $n_a=z^\dagger\sigma_a z$ with Pauli matrices $\sigma_a$. Then

$$
SU(2)\simeq S^3\longrightarrow\mathbb{RP}^3\longrightarrow S^2,
\qquad q\longmapsto[q]\longmapsto n .
$$

Gravity forgets a sign. The Bloch reading forgets an entire phase, since $q\mapsto q\exp(i\alpha\sigma_3)$ sends $z\mapsto e^{i\alpha}z$. The second map still has a circle as fiber. A phase change need not be a gravitational identification. Interpreting this Bloch sphere as an internal state **at** each event requires a local spin frame or an associated bundle. A spin history here does not prescribe a trajectory through physical positions.

## 2. How a two-state space can be selected

Consider complex scalar amplitudes on the unit cover. Take the odd sector $f(-q)=-f(q)$, equivalently sections with sign transport over the projective leaf. The least round gradient energy at fixed norm in this sector is the first odd harmonic. Indeed a homogeneous harmonic polynomial of degree $k$ has angular eigenvalue $k(k+2)$ by separating the flat four-dimensional Laplacian. Odd degrees start at 1. The first eigenspace is spanned over the complex numbers by

$$
z_1,\quad z_2,\quad\bar z_1,\quad\bar z_2.
$$

For radius $\ell$ the eigenvalue is $3/\ell^2$. Fix the phase character $f(e^{i\alpha}z)=e^{-i\alpha}f(z)$. It retains precisely the last two functions. Thus

$$
f_\xi(q)=\sqrt2\,z^\dagger\xi,\qquad
\int \bar f_\xi f_\eta\,d\nu=\xi^\dagger\eta ,
$$

where $\nu$ is normalized Haar measure. The norm identity follows from $\int zz^\dagger d\nu=I/2$ by symmetry and trace. Left translation $f(q)\mapsto f(g^{-1}q)$ acts by $\xi\mapsto g\xi$. We have a two-component spinor with a positive inner product. Opposite character gives the conjugate description. Higher absolute characters $k$ have lowest sector of dimension $k+1$ from symmetric degree-$k$ monomials, with antipodal sign $(-1)^k$.

This is a **conditional selection rule**. The gradient penalty, odd sector and one lane character are inputs. Law I(a) alone also admits even functions, including the constant. The round scalar Laplacian here differs from the spin Dirac operator in §19. This argument supplies a possible location for a doublet, with no claim about a particular particle.

## 3. Exact quantum propagation before a continuum limit

The rank-one projector and identity resolution are

$$
P(n)=zz^\dagger=\frac{I+n\cdot\sigma}{2},\qquad
\int_{S^2}P(n)\frac{d\Omega}{2\pi}=I.
$$

The factor is fixed by trace. For a sequence of unitary steps $U_j$ the kernel of the evolution projected onto the preceding two-mode space, with normalized cover measure, is $2z_f^\dagger U z_i$. Kernels compose exactly by the integral in §2. Equivalently insert the identity between successive matrices. The normalized spin transition amplitude is

$$
\boxed{
z_N^\dagger U_{N-1}\cdots U_0z_0
=\int\prod_{j=1}^{N-1}\frac{d\Omega_j}{2\pi}
\prod_{j=0}^{N-1}z_{j+1}^\dagger U_jz_j .}
$$

All intermediate phases cancel, including every independent sign flip. Endpoint phases transform the amplitude as required for a matrix element between rays. This is exact even for rapidly varying, noncommuting steps. For a time-dependent Hermitian $H$ take exact interval propagators or the convergent small-step product of $\exp(-iH_j\Delta t/\hbar)$. The rule that alternative amplitudes add coherently is part of the quantum construction.

**An exact finite substitute.** Choose four unit vectors along the tetrahedron $(\pm1,\pm1,\pm1)/\sqrt3$ with positive product. They sum to zero, so $\sum_a P_a/2=I$. Replace every intermediate integral by a sum over four directions, each with weight $1/2$. The result holds for any number of steps. This identity does not imply four physical directions. It gives a small direct experiment with destructive interference.

For example, take $U=I$ and orthogonal initial and final states. Via the two intermediate $x$ spin states the two histories have amplitudes $+1/2$ and $-1/2$. They sum to zero. Measuring and forgetting the intermediate outcome instead gives transition probability $1/2$ by the Born rule. The same geometry admits both experiments. A physical account of localization must specify when a record makes the alternatives distinguishable.

## 4. Berry phase as a lane integral

For smooth paths with neighboring overlaps nonzero the logarithm of one step is

$$
\log(z(t+\Delta t)^\dagger U z(t))=
-z^\dagger\dot z\,\Delta t-i\langle H\rangle\Delta t/\hbar+O(\Delta t^2).
$$

Thus the smooth-path phase is $S/\hbar$ with

$$
S=\int (\hbar A(\dot q)-\langle H\rangle)\,dt,\qquad
A=i z^\dagger dz=\theta^3 .
$$

The last equality uses the unit lane normalization of §8g. For the other lane use $-\tilde\theta^3$. In the north gauge $z=(\cos(\theta/2),e^{i\phi}\sin(\theta/2))^T$,

$$
A=-\frac{1-\cos\theta}{2}d\phi,\quad
dA=-\frac12\sin\theta\,d\theta\wedge d\phi .
$$

In the parallel lane frame $dA$ is the third torsion two-form in this normalization. The curvature integral divided by $2\pi$ is $-1$. Its nonzero value prevents a global smooth choice of spinor on the Bloch sphere. The discrete formula keeps the magnitude $|z'^\dagger z|^2=(1+n'\cdot n)/2$ for a free step. Dropping magnitudes or treating all paths as differentiable would lose the exact propagation rule. See the [coherent-state path integral discussion](https://arxiv.org/abs/hep-lat/0012014) for background.

**Closing the path matters.** For a closed Bloch loop with any continuous lift,

$$
\boxed{\gamma=\arg(z_0^\dagger z_T)+\int A
=-\frac{\Omega}{2}\pmod{2\pi}.}
$$

A change of lift by $e^{i\alpha}$ adds $\alpha_T-\alpha_0$ to the first term and subtracts it from the second. For $z_T=-z_0$ the first term is $\pi$. A bare integral without the endpoint data is ambiguous. With the spinor line retained the Berry phase has its full period. This corrects the modulo-$\pi$ reading in the earlier §8g.

Two paths illustrate why the distinction is essential. Starting from $e_1$, a $2\pi$ rotation about the third axis gives $z=e^{-it/2}e_1$ for $0\le t\le2\pi$. The Bloch point stays fixed and the geometric phase is zero. A $2\pi$ rotation about the first axis also ends at $-e_1$ but traces a great circle with $A(\dot q)=0$, giving geometric phase $\pi$. Both have the same endpoint sign. Their geometric phases differ. A relative phase is observable by recombining coherent alternatives.

## 5. Dynamics and the remaining physical question

For $H=E_0 I-\hbar B\cdot\sigma/2$, with $B$ an angular-frequency vector, variation of the smooth action gives $\dot n=n\times B$. For example $B$ along the third axis gives $\dot\phi=-B_3$. The same evolution follows exactly from the Pauli commutator. For an initial third-axis up state in a constant first-axis field, the exact propagator gives

$$
P_{\downarrow}(T)=\sin^2(|B|T/2)
$$

using the Born rule. A spinor changes sign on a full turn and returns after two turns. The path sum gives the amplitude at every intermediate time. A ray's precession alone cannot recover the common phase generated by $E_0$.

**A candidate link to localization records.** For alternatives carrying normalized record states $r_1,r_2$, tracing out the records multiplies the interference term by their overlap. At a balanced output,

$$
P_+=\tfrac12[1+\operatorname{Re}(e^{i\Delta}\langle r_1|r_2\rangle)] .
$$

If the records themselves are single lane spinors, the fringe visibility is $\sqrt{(1+n_1\cdot n_2)/2}$. Independent tensor-product records multiply these factors. A gravitational antipode does not erase fringes, since its two spinor representatives have unit overlap magnitude. Opposite Bloch directions do erase them. This gives a quantitative test for the proposed agreeing structure under the stated record model.

The next dynamical question is which interaction with several centrades selects a unit character and supplies a Hermitian generator while preserving coherent composition. The noncompact shear of §18 need not be unitary for this positive norm. A nonidentity unipotent matrix cannot itself act unitarily on a positive two-state space, since a unitary matrix is diagonalizable. A changing positive metric, a projected unitary part or additional record channels would need a physical derivation. The construction above does not derive the Born rule, the value of Planck's constant or a quantum theory of the entire cubic.

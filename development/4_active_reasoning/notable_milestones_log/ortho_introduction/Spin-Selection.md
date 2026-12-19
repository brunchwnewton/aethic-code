# Can localization choose a spin doublet?

*Projective Gravity · Cubic foundation v0.9 · Calculation on the proposed joint state*

The [earlier spin construction](Spin-Paths.html#doublet) imposed the odd sign, the lowest angular harmonic and one lane character. The [new joint state](Common-Geometry.html#state) lets us test how many of these choices can follow from one energy. At fixed nonzero imbalance the energy below favors a unique doublet as a subspace. When the imbalance becomes a coordinate, the two doublets tie in the symmetric model. Their direct sum also supplies an exact path integral.

## 1. What is being varied?

Use the joint ray $\Psi_s(q)$, its Fubini–Study metric $g$ and connection $A=-s\vartheta_3$ from the preceding chapter. We now **assume** amplitudes are sections transforming like $f_\xi=\langle\Psi|\xi\rangle$. If $\Psi\mapsto e^{i\beta}\Psi$, then $f\mapsto e^{-i\beta}f$ and $A\mapsto A-d\beta$. The derivative $D=d-iA$ transforms in the same way as $f$. In particular the chosen lift satisfies

$$
f(-q,s)=-f(q,s).
$$

The odd sector follows from using the unit dual amplitude of this ray. Choosing that line bundle is a quantum input. A scalar density on the gravitational base would not impose it.

Take the positive kinetic functional

$$
\mathcal K[f]=\frac{\int g^{ab}\overline{D_a f}\,D_b f\,dV_g}{\int |f|^2\,dV_g}.
$$

Vary $\bar f$ at fixed norm and integrate by parts on the compact smooth space. This gives $D^*D f=E f$. Use smooth sections at each collapsed fiber and their finite-energy completion. There is no wall with an independently chosen boundary value there. Energies are dimensionless eigenvalues. Using this operator for physical time evolution would require an energy scale and an equation of motion. Curvature couplings, another measure or another connection can change the result.

## 2. A held setting selects a character

First keep $-1<s<1$ constant and use only the three angular directions. Let $X_a$ generate $q\mapsto q\exp(i\alpha\sigma_a)$. Write $X_3 f=-im f$. The degree-$k$ round harmonics have eigenvalue $k(k+2)$, with $m=-k,-k+2,\ldots,k$, each of multiplicity $k+1$. To see the count, use polynomials of bidegree $(a,b)$ in the first column and its conjugate. The constraints are $a+b=k,\ b-a=m$. Removing multiples of the squared radius leaves $(a+1)(b+1)-ab=k+1$ harmonic polynomials. The sign condition keeps odd $k$.

The horizontal energy subtracts $m^2$ from the round value. The vertical derivative is $-i(m-s)$ and the inverse metric divides by $1-s^2$. Hence

$$
\boxed{E_{k,m}(s)=k(k+2)-m^2+\frac{(m-s)^2}{1-s^2}.}
$$

For fixed $m$ take $k=|m|$. The remaining expression $2|m|+(m-s)^2/(1-s^2)$ is minimized by the nearest odd integer of the favored sign. Thus

* $s>0$ selects $k=1,\ m=+1$, spanned by the two conjugate components of $q e_1$.
* $s<0$ selects $k=1,\ m=-1$, spanned by those of $q e_2$.
* $s=0$ leaves all four tied.

The splitting between these two doublets is $4|s|/(1-s^2)$. This is their separation, not always the gap to the closest excited level. The favored value is $2+(1-|s|)/(1+|s|)$ and tends to 2 at the selected pole. Holding $s$ near a pole makes the wrong character costly because it winds around a shrinking direction.

**Control experiment.** With the same squashed metric but $A=0$ in the odd trivialization, the formula is even in $m$. The metric alone never chooses a sign. The correlation between squeezing and connection is what gives this model its preference. A symmetric classical average over $s$ and $-s$ can remove it.

## 3. Let the localization setting move

Now include the $s$ coordinate. The shortening of the fiber exactly cancels the radial length factor in the volume element,

$$
dV_g=\tfrac12\,ds\,|\vartheta_1\wedge\vartheta_2\wedge\vartheta_3|,\qquad
d\mu=\frac{ds}{2}\,d\nu(q)
$$

with normalized Haar probability $\nu$ on the projective orbit. Functions even under $q\mapsto-q$ can equally be integrated over normalized Haar measure upstairs. Uniform $s$ is a property of this metric volume. It is not a claim about equilibrium probabilities in a galaxy.

Separate $f=R(s)Y_{k,m}(q)$. The full equation becomes

$$
-4\frac{d}{ds}\left((1-s^2)R'\right)
+\left[k(k+2)-m^2+\frac{(m-s)^2}{1-s^2}\right]R=ER .
$$

### Direct solution

Put $a=|m-1|/2$, $b=|m+1|/2$, $d=a+b=|m|$ for odd $m$. The regular endpoint factors are visible in the split

$$
\frac{(m-s)^2}{1-s^2}=
\frac{(m-1)^2}{2(1-s)}+\frac{(m+1)^2}{2(1+s)}-1.
$$

Write $R=(1-s)^{a/2}(1+s)^{b/2}Y$. Cancellation of the poles leaves

$$
(1-s^2)Y''+[b-a-(d+2)s]Y'+\frac{E-k(k+2)+m^2-d(d+2)+1}{4}Y=0 .
$$

A polynomial of degree $j$ requires the last coefficient to be $j(j+d+1)$, by comparing highest powers. The remaining coefficients follow successively. These are Jacobi polynomials $P_j^{(a,b)}$. They span the weighted space since the weight $(1-s)^a(1+s)^b$ is integrable and polynomials are dense. Singular endpoint solutions with logarithmic or inverse-power behavior are excluded by the kinetic form. The spectrum in this model is

$$
\boxed{E_{k,m,j}=k(k+2)-m^2+(|m|+2j)(|m|+2j+2)-1,\qquad j=0,1,\ldots .}
$$

The minimum $E=4$ occurs for $k=1,\ m=\pm1,\ j=0$. The four amplitudes are exactly the components of the bra of the **same joint state**,

$$
\sqrt{(1+s)/2}\,(qe_1)^\dagger,\qquad
\sqrt{(1-s)/2}\,(qe_2)^\dagger .
$$

The first excited value is 16, reached both by radial excitation at $k=1$ and by $k=3,\ |m|=1,\ j=0$. The dimensionless gap is 12. There is no built-in sign preference on the moving symmetric family. This calculation tests the consistency of the state used to build the metric. The state and the connection entered at the start.

## 4. The exact path sum and the surviving spread

The angular average obeys $\int q e_i e_j^\dagger q^\dagger d\nu=\delta_{ij}I/2$, by invariance and trace. Therefore

$$
\int |\Psi_s(q)\rangle\langle\Psi_s(q)|\,d\nu
=\tfrac12 I\otimes\operatorname{diag}(t,1-t),\qquad
4\int|\Psi\rangle\langle\Psi|\,d\mu=I_4 .
$$

In particular the normalized map $\xi\mapsto 2\langle\Psi|\xi\rangle$ realizes the four-dimensional ground space isometrically. Any normalized mixing of settings of mean $s=0$ gives this identity with the same scalar normalization. A single biased interior setting fails it on the full four-dimensional space. One can use dual frames instead or restrict to a selected sector. At an endpoint the two-dimensional rule of §20 applies.

For exact propagators $U_i$ acting within this four-dimensional model and $X_i=(s_i,[q_i])$ one obtains

$$
\langle\Psi_N|U_{N-1}\cdots U_0|\Psi_0\rangle
=\int\prod_{i=1}^{N-1}4\,d\mu(X_i)\,
\prod_{i=0}^{N-1}\langle\Psi_{i+1}|U_i|\Psi_i\rangle .
$$

This is a time-sliced resolution of a four-state evolution. The choices of intermediate lifts cancel. The full tower of radial and angular modes is a different Hilbert space. For an elementary quadrature choose $q\in\{I,i\sigma_1,i\sigma_2,i\sigma_3\}$ with equal weights and $s=\pm s_0$ with equal weights. The four rotations cancel each traceless Pauli matrix on averaging, giving the same identity with eight rays and weight $1/2$ each. This tests the integral without a limit of finely sampled trajectories.

### What is measured inside the lowest sector?

Let $\Pi_0$ be the ground projection, distinct from the ordinary-plane selector, and $Z$ act by $+1,-1$ on the two column sectors. A normalized state entirely in either doublet induces $p_\pm(s)=(1\pm s)/2$ relative to $ds$. For any bounded scalar profile $h$,

$$
\Pi_0 h(s)\Pi_0=
\tfrac12\int_{-1}^1 h(s)(I+sZ)\,ds
$$

as a four-dimensional operator. In particular

$$
\Pi_0s\Pi_0=Z/3,\qquad \Pi_0s^2\Pi_0=I/3,\qquad
\boxed{\Pi_0s(1-\Pi_0)s\Pi_0=2I/9.}
$$

The mean of $t=(1+s)/2$ is $2/3$ or $1/3$. Multiplication by $s$ takes a squared norm $2/9$ outside the four-mode space per normalized state. It goes entirely to the first radial excitation because $s$ times a degree-zero polynomial has degree one. This last value is the within-sector variance for a pure sign. A mixture of signs can have additional variance. For example the equal mixture has variance $1/3$.

There is an instructive numerical echo of [the three-slot comparison](Cubic-785-787.html#coherence). Here $2/9$ is a squared matrix element in a continuous coordinate. The flavor calculation needs a phase in radians. Neither a phase conversion nor a three-lepton spectrum is supplied by this identity. Even the value changes with the measure. An even density with second moment $v$ in place of $1/3$ would give $v-v^2$ for the analogous four-function compression.

## 5. Perturb the background and compare the two readings

As a test of selection put a small dimensionless bias $-h s$ into the full kinetic operator. It preserves each angular character. The two lowest doublets now have

$$
\boxed{E_\pm(h)=4\mp h/3-h^2/54+O(h^3).}
$$

The first-order term is the projected mean. The second comes from the squared coupling $2/9$ divided by the downward energy denominator $-12$. The first-order change in $\langle s\rangle_\pm$ is $h/27$ on either branch. Thus a weak bias selects a branch, yet its coordinate distribution remains broad. A collection of external records could supply $h$ only through an interaction. A symmetric sum of their signed biases is zero. This calculation gives a response law without presuming such a bias exists.

### Conditional test in P1

If the bounded mode weight is identified with $t$, keep all the other coframe entries fixed as the weight varies. Every affine metric reading projects to $\mathbb G_{2/3}$ or $\mathbb G_{1/3}$ in the corresponding sign sector. The determinant is quadratic in the weight. With $K=C_P^2|w|^2 f$ from the [fiber calculation](Common-Geometry.html#cubic),

$$
\boxed{\langle D_{3,t}\rangle_\pm-D_{3,\langle t\rangle_\pm}
=K\,\operatorname{Var}_\pm(t)=K/18.}
$$

For the archived example $C_P=1/2$, $|w|=1$, $f=1$, the mean determinant is $1/48$ and the determinant at the mean is $1/144$. The difference is $1/72$. The metric gives no such distinction for any affine reading. This is a concrete candidate for a higher comparison that survives averaging. It does not assert that evolving a mean metric solves averaged gravitational equations.

**What remains free.** The unit amplitude bundle, the positive gradient energy and the identification of an internal spin frame with a spatial frame are assumptions. The balanced state alone sets no direction for a preferred spin character. An essential next test is whether actual transported matter records couple to $s$ with a definite sign while respecting the spatial antipode.

For background on spectra under changes of fiber length see [Bettiol, Lauret and Piccione](https://arxiv.org/abs/2012.02349). The operator with moving $s$ and the Berry derivative above is derived here for the proposed family.

[Continue to collective interference](Collective-Interference.html) · [Return to quantum spin](Spin-Paths.html)

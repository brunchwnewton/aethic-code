# R1514 · How far a quantum extends and what a scaffold records

**Independent review and continuation · 30 December 2026**

**Reading order.** This note covers the new gravity edit and the second classical limit. *Gravity-Before-the-Mean.md* gives the Earth and shell examples, a variational test and short-distance thresholds. *Ortho-Charge-and-Handedness.md* and *Anomalies-and-Three-Records.md* address the particle questions. These are research supplements. The submitted archive is unchanged.

## 1. Verdict on the edit

I reran the supplied R1514 script. Its 19 checks pass and its text output reproduces the supplied file byte for byte. The independent script covers selected new and old identities. I did not rebuild every paper or redo the galaxy survey fit. In particular the change to 79.8 km/s is the archive's figure.

**Where the extra density changes sign.** On the projective leaf with $0<\chi\le\pi/2$ and $F_3=\cos(2\chi)/\sin\chi$, write $\Phi=-Gm F_3/\ell$. The field equation $(\Delta_h+3/\ell^2)\Phi=4\pi G\rho$ is equivalent to the Poisson equation with additional signed density $\rho_2=-3\Phi/(4\pi G\ell^2)$. The projective normalization counts one mass, not both lifted copies. Integration on a ball, or differentiating $F_3$, gives

$$
\frac{m_2(<\chi)}m=\cos\chi(1+2\sin^2\chi)-1,\qquad
\frac{g_{\rm inward}}{Gm/(\ell^2\sin^2\chi)}=1+\frac{m_2}m.
$$

The **local** density changes sign at $45^\circ$. That is where the **accumulated** extra mass is maximized at $(\sqrt2-1)m$. It becomes zero at $\arccos((\sqrt3-1)/2)=68.5293^\circ$, and finally reaches $-m$ at $90^\circ$. The total force stays inward until it vanishes at the equator. Hence “pushes like dark energy beyond 45 degrees” needs qualification. No independent fluid or cosmological equation of state follows.

**Stability.** The new proof works for any collision-free stationary configuration of at least two positive free point masses in the specified leaf dynamics. It excludes linear stability at rest. It allows exact rest solutions, including orthogonal lines with unequal masses. It does not exclude rotation, extra forces or constrained equilibria. For $p=q_i\cdot q_j$, summing the second variations of the potential energy over an orthonormal set of nine real symmetric traceless projective deformations gives

$$
-\frac{2G}{\ell}\sum_{i<j}m_i m_j
\frac{3-3p^2+2p^4}{\sqrt{1-p^2}}<0 .
$$

The scalar factor has minimum $(20/9)\sqrt{3/2}$ at $p^2=1/3$. The summed kinetic norm is $3M\ell^2/2$. At equilibrium the Rayleigh quotient therefore gives

$$
\lambda_{\rm fast}^2\ \ge\
\frac{40}{27}\sqrt{\frac32}\frac{GM}{\ell^3}
\left(1-\sum_i m_i^2/M^2\right).
$$

The sign is independent of the signs assigned to representatives. The proof says more than a search of balanced configurations would.

**One-body qualification.** In “The radial fibers”, replace “exactly outside its Schwarzschild radius” by “on the regular positive-gap part of the Schwarzschild foliation, up to the first zero of the normal gap”. For $\ell=10M$ with $G=c=1$, the inner turn is at $2.091488M$ and the gap $N$ first vanishes at $2.117454M$, strictly above $2M$. The independent integration starts at the outer turn with $N=(r-2M)/(r-3M)$, integrates $r''=M/r^2-r/\ell^2$ and $N''+2r'N'/r=3(1-N)/\ell^2$ and recovers the signed inner value. A local Schwarzschild solution can continue where a chosen positive-gap coordinate system fails.

**Integration along the fiber.** For the assumed umbilic, flux-free construction, let $u=\log(\ell/\ell_0)$, and $m(u)$ denote the measure on a transported bundle of fibers including the evolving leaf volume element. The source is $Nm-\partial_u m$. On a finite interval its integral is $\int Nm\,du+m(u_1)-m(u_2)$. Only at leading weak order can $Nm$ be replaced by $m$. A different radial weighting produces a bulk derivative of that weight after integration by parts. One should specify both the measure and the ends. Two objects on the same line have coincident quotient positions. The quotient by itself defines no Newtonian separation along that line.

### A useful action identity

For closed leaves with $\partial_\ell h=2Nh/\ell$ put $\widehat h=h/\ell^2$. Define $V=\int dV_h$, $M=\int \rho\,dV_h$ and

$$
\mathcal C=\frac14\int(\widehat R-2)dV_{\widehat h}.
$$

Gauss's equation $R=6/\ell^2+16\pi G\rho$ and the conformal derivative $\partial_u\widehat h=2(N-1)\widehat h$ give

$$
\boxed{\mathcal C=\frac{V}{\ell^3}+\frac{4\pi G}{\ell}M,\quad
\mathcal C'=\frac{4\pi G}{\ell}\int(N-1)\rho\,dV_h.}
$$

The Laplacian in the conformal variation integrates to zero. Thus the integrated lapse correction is already a derivative of a normalized spatial Einstein–Hilbert functional. Around the unit round sphere with $\widehat h=e^{2\psi}h_0$, integration by parts gives $\mathcal C=\pi^2+\frac12\int(|D\psi|^2-3\psi^2)dV_0+O(\psi^3)$ for a small smooth conformal family. The same shifted operator controls this quadratic form and the static potential. The full-sphere volume is used here. The constant halves on the antipodal quotient. This identity needs no identification of the normalized functional with the complete matter action.

## 2. Entry 609 and the second classical limit

Entry 609 describes an electron with access to more possible references than a macroscopic object. Entries 610, 621, 623, 625, 642 and 1121–1129 link the question to scaffold selection. The network paper already distinguishes two limits in “Two limits” and treats the reference integral in “One half” and “How far a quantum extends”.

* Suppressing interference away from stationary paths is a limit in the phase comparison.
* Replacing a distribution over compatible link tables by the prevailing scaffold is a limit in the number of relations.
* A distribution over references is another object. A model must specify how link counts give its weights. The following calculations do not silently equate these three operations.

### A sharp record can leave the entire radial distribution unchanged

At a chosen lowest-wave reference use ball coordinates $t\in\mathbb C^2$, $x=|t|^2=\tanh^2\rho$. The invariant volume is $d^4t/(1-x)^3$. Weight by $(1-x)^B$, where $B$ describes the background. For a sharp normalized lift $z$, the node of weight $k$ multiplies this law by $(1-x)^k/|1-t^\dagger z|^{2k}$. The network paper gives the partition

$$
Z(B,k)=\pi^2\frac{\Gamma(B+k-2)\Gamma(B-k)}{\Gamma(B)^2},
\quad B>k,\quad B+k>2.
$$

For $k=2$ the multiplier is precisely Paper I's normalized record likelihood $P_t(z)$. Its angular integral in $z$ is one. Isotropy makes the integral over the *direction of $t$ at each fixed radius* one as well. Thus for any isotropic radial prior the posterior law of radius is unchanged. This extends to one finite pixel by integration over its responses with a fixed measurement protocol. Here

$$
Z(B,2)=Z(B,0),\qquad
x\mid z\sim x\sim\operatorname{Beta}(2,B-2),\qquad
\mathbb E[t\mid z]=\frac2B z .
$$

To see the last identity, at fixed $x$ the mean of the unit direction of $t$ is $\sqrt{x}z$ by the analytic reproducing property. The posterior mode relative to invariant volume is also $2z/B$, by differentiating on the ray. So a determinate direction and a wide distribution of alternative reference distances can coexist **exactly**. This is the most direct realization I find for the old “vast extension” language.

A single lowest wave of total weight two has no normalizable bulk reference distribution with this volume. It has a well-defined boundary representation. With $B>2$ the posterior above is normalizable. Its $\mathbb E\sinh^2\rho=2/(B-3)$ exists only for $B>3$. The geodesic distance $\rho$ itself has finite polynomial moments for $B>2$. These statements concern reference comparisons, not the spatial size of an electron.

**How much information was gained?** In nats, the mean log likelihood relative to an even record is

$$
\mathcal I(t;z)=-2\mathbb E\log(1-x)=
2\left(\frac1{B-2}+\frac1{B-1}\right).
$$

The first equality follows by reproducing the holomorphic $\log(1-t^\dagger z)$ at $t$. The second follows by differentiating the beta integral. In the static calibration of the records paper, this is an average action advantage of $m\mathcal I/3$ for using the matched reference instead of the isotropic origin. The independent mass per record is still assumed.

**Harmonic content.** Expanding the normalized amplitude gives degree probabilities $(d+1)(1-x)^2 x^d$. Their marginal is $(d+1)(B-1)(B-2)\,\mathrm B(d+2,B)$ and the mean degree is $4/(B-3)$ for $B>3$. These are model degrees, not measured energy levels.

**A background need not concentrate uniformly near the half boundary.** For general $k$ its preferred reference is $t_*=(k/B)z$. Set $A_z=|1-t^\dagger z|^2/(1-x)$. The Mellin transform is $\mathbb E A_z^s=Z(B,k-s)/Z(B,k)$ where convergent. In particular $A_z$ has the beta-prime law with parameters $B-k,B+k-2$. Using $\mathbb E t=(k/B)z$ (integrate the first angular harmonic) and shifting $B$ by one to insert $(1-x)^{-1}$ gives

$$
\mathbb E\sinh^2 d(t,t_*)=
\frac{2B^2-2B-k^2-2k}{(B+k)(B-k-1)(B+k-3)}
$$

for $B-k>1,\ B+k>3$. This follows by inserting $|1-t_*^\dagger t|^2/[(1-x)(1-|t_*|^2)]-1$ and eliminating the squared inner product using $A_z$. If $k=B-d$ for fixed $d>1$, the expectation tends to $1/[4(d-1)]$ even as $B$ grows. The moments $Z(B+s,k)/Z(B,k)$ also show that $B(1-x)/2$ converges in law to a gamma variable of shape $d$ and unit rate. This is a large *marked block* approaching half, not the fixed-weight single-electron limit.


## 3. What a second record can recover

Suppose two lifted records are conditionally independent given the common reference. Their joint density is $K_B(z,w)=\mathbb E_t P_t(z)P_t(w)$. Both marginals are uniform, so the same kernel predicts $w$ from $z$. This is a probability model. A coherent intermediate amplitude is treated separately below.

For a homogeneous holomorphic polynomial of degree $j$, the prediction operator acts by

$$
a_j=\mathbb E x^j=\frac{(2)_j}{(B)_j}.
$$

Here $(a)_j$ is the rising factorial. Reproduction at the intermediate reference contributes $x^{j/2}$ in each direction. For integral $B$ the product $\prod_{i=2}^{B-1}i/(i+j)$ is the Laplace transform at $j$ of a sum of independent exponentials of rates $2,\ldots,B-1$. This equivalence holds for those harmonics only. No microscopic clock process is implied.

The Hopf observable $z^\dagger\boldsymbol\sigma z$ is mixed in $z,\bar z$. Its one-step response along the axis of $t$ is
$$
h(x)=\sum_{j\ge1}\frac{4x^j}{j(j+1)(j+2)}
=2x-1+\frac{2(1-x)^2}{x^2}[-\log(1-x)-x].
$$
For the derivation take $t=(\sqrt x,0)$, expand $P_t$ and integrate $2|z_1|^2-1$ with $|z_1|^2$ uniform on $[0,1]$. The phase integral leaves $(1-x)^2\sum_{j\ge0}j(j+1)x^j/(j+2)$. The two-step response is $\mathbb E h^2$, strictly between $4a_2/9$ and $a_2$ since $2x/3<h(x)<x$ for $0<x<1$.

| $B$ | Length of the posterior mean $\mathbb E[t\mid z]$ | Holomorphic degree two | Hopf response | Information in nats |
|---:|---:|---:|---:|---:|
| 2.5 | 0.80 | 0.6857 | 0.6002 | 5.333 |
| 3 | 0.6667 | 0.5000 | 0.3975 | 3.000 |
| 4 | 0.50 | 0.3000 | 0.2095 | 1.667 |
| 8 | 0.25 | 0.0833 | 0.0470 | 0.619 |

The prediction operator is positive and compact for finite $B>2$. To see compactness, truncate to $x$ bounded away from one. This gives a smooth kernel. The remainder has operator norm at most the omitted radial mass since every fixed-radius kernel is Markov and symmetric. It is also injective. A zero quadratic form would require $\int P_t(z) f(z)d\sigma=0$ for almost every $t$, hence everywhere by continuity. Divide out $(1-x)^2$ and expand in $t,\bar t$ to get every mixed polynomial moment zero. Those polynomials are dense. Thus finite background weight can make recovery ill-conditioned without literally erasing a harmonic. The exact antipodal quotient does erase odd harmonics.

### Two pinned ends

With $s,t$ internal ball points, the normalized coherent comparison is instead

$$
W(z)=\frac{(1-s^\dagger t)^2}
{(1-s^\dagger z)^2(1-z^\dagger t)^2}.
$$

It integrates to one and can be complex. For analytic $Y$ the integral of $YW$ is $Y(t)$ and that of $Y\bar W$ is $Y(s)$. Polarizing the preceding Hopf formula gives, with $c=s^\dagger t$,

$$
\int z^\dagger\boldsymbol\sigma z\, W(z)d\sigma
=\frac{h(c)}{c}s^\dagger\boldsymbol\sigma t ,
$$

with continuous value $h(c)/c=2/3$ at zero. For $t=0.6e_1,s=0.6e_2$ the vector is $(0.24,0.24i,0)$ even though the two endpoints have no transverse Bloch component. An intermediate factor $e^{-i\epsilon f(z)}$ changes the log amplitude by $-i\epsilon\int fW$ at first order. The real part of the integral controls phase and the imaginary part controls log magnitude. This is a possible way of distinguishing two pinned ends from an incoherent average. A gravitational coupling still needs a variational and conservation law.

## 4. Where the two record channels meet gravity

For a spherical harmonic of even degree $j$ set $\lambda_j=j(j+2)$. The static leaf equation gives total Poisson density relative to input density by the multiplier
$$
\frac{\rho_{\rm total,j}}{\rho_j}=\frac{\lambda_j}{\lambda_j-3}.
$$
It kills the uniform part. The largest positive gain is $8/5$ on the nine real quadratics at $j=2$. These are exactly the functions $q^T S q$ for real symmetric traceless $4\times4$ matrices. Under $q\mapsto e^{\epsilon S}q/|e^{\epsilon S}q|$ the uniform density changes to first order by $4\epsilon q^TSq$, since the velocity is half the sphere gradient of that quadratic. So **the same nine projective deformations in the instability proof span the strongest response sector of the static source equation**.

After choosing a complex structure these split into three Hopf components and the six real components of the symmetric complex matrix $zz^{\mathsf T}$. All survive the sign quotient. A phase average retains only the former three. The two-record law distinguishes them even before full phase averaging. If a predicted density is used as source, its two gains are $(8/5)\mathbb E h^2$ and $(8/5)a_2$. The input identification is conditional. The nine-dimensional identities themselves are exact.

## 5. A discrete scaffold sees five of the nine simplex modes

Use five oriented representatives of the regular simplex in $\mathbb R^4$, $q_i\cdot q_j=-1/4$ for $i\ne j$. On the projective leaf their signs are immaterial. The network weights here use a definite lifted simplex. Give each vertex one incoming and one outgoing end with no self links. The 44 derangements have equal weights at the symmetric point. Perturb by tangent vectors $v_i$ and set $d_{ij}=v_i\cdot q_j+q_i\cdot v_j$. The edge variations sum to zero.

The shape space has dimension nine after removing rotations. It has two components.

* Four modes $d_{ij}=a_i+a_j$ with $\sum a_i=0$,
* Five modes with $\sum_{j\ne i}d_{ij}=0$ at each vertex.

The first-order network log score is $(2/5)\sum_i d_{i,\pi(i)}$ from the inverse chord weight. It vanishes identically on the four modes, since each label is used twice. The first variation of the balance vector is $\sum_i v_i$, which vanishes on the other five, since $q_i\cdot\sum_jv_j=\sum_{j\ne i}d_{ij}$.

Let $P_4,P_5$ be the orthogonal projectors on the tangent shape modes in the ordinary equal-weight norm. The squared balance derivative and the Fisher form of the 44-way distribution are exactly
$$
G_{\rm bal}=\frac{15}{4}P_4,\qquad
F_{\rm links}=\frac3{11}P_5 .
$$

For a direct check let $D:v\mapsto d$ and $C$ be the unsigned vertex-edge incidence matrix. From the simplex inner products $DD^T=(5/2)I-(5/16)C^TC$. Since $CC^T=3I+\mathbf1\mathbf1^T$, the two nonzero eigenvalues of $DD^T$ are $25/16$ and $5/2$. Also $\sum q_i q_i^T=5I/4$. This gives the balance coefficient. On the zero-vertex-sum sector the invariant edge covariance is scalar because entries depend only on whether two edges coincide, touch or are disjoint. For a four-cycle with alternating entries $1/2,-1/2$, the permutation sums $-1.5,-1,-0.5,0,0.5,1,1.5$ occur $4,4,8,12,8,4,4$ times. Thus their variance is $15/22$, giving $(2/5)^2(15/22)(5/2)=3/11$.

The positive growth matrix, in units $Gm/\ell^3$ for individual mass $m$, is therefore reconstructible from these complementary measurements,

$$
\mathcal H=\frac{59\sqrt{15}}{90}P_4+\frac{512\sqrt{15}}{225}P_5.
$$

Indeed the negative potential Hessian in these units is $(1024\sqrt{15}/1125)D^TD-(46\sqrt{15}/225)G_{\rm bal}$. The proof gives an information decomposition, not a derivation of the force coefficients from the network. If all links are conditioned on their endpoint counts, variations equivalent to multiplying individual vertex weights drop out. That is exactly why the four missing directions matter.

**A finite-count correction.** With $n$ old vertices at equal edge weight $g$, let $D_n$ count derangements and let $h_i$ be the symmetric probe edge weights. For the one-end ensemble, deleting the row and column used by the probe gives
$$
\frac{Z_{\rm with}}{Z}=\frac1g\left[
\frac{(\sum h_i)^2}{n-1}+
\left(\frac{D_{n-1}}{D_n}-\frac1{n-1}\right)\sum h_i^2\right].
$$
Returning to the same old vertex leaves $D_{n-1}$ possibilities. For distinct vertices the cofactor is $D_n/(n-1)$ by symmetry of the old allowed edges. The extra diagonal coefficient at $n=4$ is $-1/9$. This explicit finite correction is another reason to keep the second limit conceptually separate from the first. The positive count for nonnegative weights does not make the polarized bilinear form a positive quantum inner product.

## Handoff

Keep the instability proof and distinguish a negative local density from the net force. Narrow the one-body domain to the regular part of the foliation. Add the radial invariance of one weight-two record to “How far a quantum extends”. I would keep the finite-scaffold decomposition and the static short-distance test together in research notes until a physical relation between the weights of the reference measure and the actual scaffold counts is derived.


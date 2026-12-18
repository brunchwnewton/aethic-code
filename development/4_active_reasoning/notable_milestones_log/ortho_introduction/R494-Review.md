# What survives the r494 checks?

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**Projective Gravity · Independent review of the doubled leaf · 16 December 2026**

The strongest positive result is a way to measure the proposed ordinary and ortho weights using the two sectors’ light cones. The strongest obstruction is a missing component of the eight-dimensional stress tensor. The two results fit together. The doubled metric already relates how the sectors can move, while an explanation of what sustains that metric still needs additional matter or different equations.

This review takes Ajax Benander’s placement of the doubled metric at Stage 2 as the working hypothesis. It uses the supplied provenance note through r494, the earlier doubled-leaf calculation and the charge–radial correspondence. The calculations here start from their displayed equations. The separate r494 program and its output were unavailable. The attached checks are independent.

| Claim in Part III | Finding |
|---|---|
| Two Pauli channels | The algebra works. The physical interpretation requires a choice of what is measured. |
| Neither time runs in the ergoregion | Both fixed-azimuth clocks fail. Each sector still has a timelike rotating direction. |
| The null directions sweep out a circle | Complex amplitudes give a circle. The real stationary plane contains two null lines in the open ergoregion. |
| Some choice of boost or transverse rotation might repair the pairing | A component of the Nijenhuis tensor is independent of both choices and generically nonzero. |
| Equal radii permit crossing at $U=0$ | The scalar has a finite restricted limit. Nearby limits disagree and a curvature derivative generally diverges even on the equal-radius path. |
| Two fluids account for the curvature on the null plane | They fit that plane. A three-by-three minor excludes any two perfect fluids as the whole source, even with the proposed Maxwell field. |
| A mixed spinor state describes the feedback | The determinant and purity formulas hold under the proposed rule. Normalizing the balanced spinors usually changes their statistical weights. |

The companion **Law I and the gravitational base** develops the quotient, an explicit action, and a separate test of feedback by averaging actual metrics. **Leaf reductions** is the short formula sheet. Section 8 below derives its measurements.

## 1. The geometry under test

Set $\ell=1$ through §7. Use $x=\sigma$, $p=\alpha$, $v=\eta$ and $\zeta=x+iy$, $Z=p+iv$. Write

$$
\begin{aligned}
s&=\sin^2x,\quad t=\sin^2p,\quad h=\sinh^2y,\quad j=\sinh^2v,\\
S&=s+h,\quad T=t+j,\quad U=j-h,\\
D&=s+t-2st-\tfrac{\varpi}{2}\sin2x\sin2p,\\
N&=D+h,\qquad V=D+j,\qquad V-N=U,\\
k&=d\tau+h\,d\varphi,\qquad l=d\tilde\tau+j\,d\tilde\varphi .
\end{aligned}
$$

In the ordinary chamber $S,T>0$, $U>0$, the metric $\mathbb G=g\oplus b$ is

$$
\begin{aligned}
g&=2k\,dx-\frac VS k^2+
 S\left[\frac{dy^2}{U}+U\left(d\varphi-\frac{k}{S}\right)^2\right],\\
b&=2l\,dp-\frac NT l^2-
 T\left[\frac{dv^2}{U}+U\left(d\tilde\varphi-\frac{l}{T}\right)^2\right].
\end{aligned}
$$

The two Lorentzian metrics with the same time convention are $g$ and $-b$. The total signature is $(4,4)$. Exchanging the two sets of four coordinates interchanges $N,V$ and flips $U$. This discrete isometry relates open chambers. Whether a trajectory can cross their common boundary is a separate issue.

**Doublet.** Write $\kappa=k/\sqrt S$, $\tilde\kappa=l/\sqrt T$. With $|\pm x\rangle=(1,\pm1)^t/\sqrt2$,

$$
\mathcal K=\kappa|+x\rangle+\tilde\kappa|-x\rangle,\qquad
\mathbb G_\lambda-\mathbb G_1
=\tfrac12(\varpi-1)\sin2x\sin2p\,
(\kappa^2+\tilde\kappa^2).
$$

Here a square denotes a symmetric tensor product. The internal contraction gives precisely that sum. Exchange acts by $\sigma_z$, distinction by $\sigma_x$, and their anticommutator vanishes. Freezing the whole opposite block implements the pure restriction. Projecting the deformation alone leaves the rest of the eight-dimensional background in place.

For the phased doublet $\kappa|+x\rangle+e^{i\beta}\tilde\kappa|-x\rangle$, contraction with $(I+\mathbf n\cdot\boldsymbol\sigma)/2$ gives

$$
\tfrac{1+n_x}{2}\kappa^2+
\tfrac{1-n_x}{2}\tilde\kappa^2+
(n_z\cos\beta-n_y\sin\beta)\,\kappa\tilde\kappa .
$$

One phase setting loses a transverse component. Two settings separated by $\pi/2$ would resolve both, if the setting were independently controllable. The resemblance to PG’s mirror-parity projectors is exact at the level of two complementary projectors. An identification with a charge operator would additionally require its coupling to a field.

## 2. Which clocks work?

The squared norms of the two coordinate time vectors in their own Lorentzian conventions are $-N/S$ and $V/T$. They are timelike for $N>0$ and $V<0$, respectively. Since $V=N+U$ the two conditions never overlap in this chamber. The sign test refers specifically to holding the azimuth fixed.

At a point with fixed noncyclic coordinates, let $X$ and $Y$ lie in the ordinary and complementary time–azimuth planes. Define the dimensionless angular rates

$$
z_O=S\frac{d\varphi(X)}{k(X)}-1,\qquad
z_\perp=T\frac{d\tilde\varphi(Y)}{l(Y)}-1.
$$

The denominators are nonzero for timelike directions. Completing the squares gives

$$
g(X,X)=\frac{k(X)^2}{S}(-V+Uz_O^2),\qquad
-b(Y,Y)=\frac{l(Y)^2}{T}(N+Uz_\perp^2).
$$

Consequently **both sectors admit circular timelike directions exactly in the open band $0<V<U$**. The centers $z_O=z_\perp=0$ work there. A fixed-azimuth clock has $z=-1$, outside both allowed intervals. These are local causal directions. A freely orbiting clock would also have to satisfy its equations of motion.

The squared half-widths of those two intervals are exactly

$$
\boxed{w_O=\frac VU,\qquad w_\perp=\frac{-N}{U},\qquad w_O+w_\perp=1.}
$$

This is a second derivation of the weights in the notes. The normalization matters. Ordinary coordinate angular speed is $d\varphi/d\tau=(1+z_O)/(s-hz_O)$, so raw coordinate-speed widths obey a different formula.

**How the circle arises.** In the rescaled stationary basis $\sqrt S\,\partial_\tau,\sqrt T\,\partial_{\tilde\tau}$ the negative Gram matrix is $\operatorname{diag}(N,V)$. Its real null lines have unit representatives $(\sqrt{w_O},\pm\sqrt{w_\perp})$. Allow complex amplitudes in a Hermitian extension and a relative phase is free. The corresponding pure Bloch states obey

$$
n_x=\frac{V+N}{U},\qquad n_y^2+n_z^2=\frac{-4VN}{U^2}.
$$

The circle shrinks to a point at either end and has unit radius when $V=-N$. Only two of its points are real projective directions in the original plane at an interior point. No detector probability follows from this geometric construction alone.

**Frozen versus full horizons.** Since $g^{xx}=V/S$ and $b^{pp}=N/T$, a regular zero of the frozen radial function is a Killing horizon in the appropriate block. In the full metric, direct differentiation gives

$$
\mathbb G^{-1}(dV,dV)\big|_{V=0}=-\frac UT(D_p^2+j_v^2),\qquad
\mathbb G^{-1}(dN,dN)\big|_{N=0}= \frac US(D_x^2+h_y^2).
$$

The swap of equations is exact. Their full-space level sets generally have non-null normals. This analysis is local and does not establish a global event horizon.

## 3. The whole family of principal-plane pairings

Let $K=\partial_x$, $P_0=\partial_p$ and

$$
L=\frac{s\partial_\tau+\partial_\varphi+(V/2)K}{S},\qquad
\tilde L=\frac{t\partial_{\tilde\tau}+\partial_{\tilde\varphi}+(N/2)P_0}{T}.
$$

These are the null frames of the notes. Write $E=\operatorname{span}(K,L)$ and $\tilde E=\operatorname{span}(P_0,\tilde L)$. The ordinary transverse plane is spanned by $\partial_y$ and $W=\partial_\varphi-h\partial_\tau$.

A pointwise isometry $A$ from $g$ to $-b$ gives $J(X,Y)=(-A^{-1}Y,AX)$. Then $J^2=-I$ and $\mathbb G(Ju,Jv)=-\mathbb G(u,v)$. An arbitrary choice of this kind is an almost complex structure. The principal directions motivate the additional restriction $JE=\tilde E$. They do not force it.

**Proposition.** No smooth block-exchanging pairing that preserves these principal planes is integrable on a generic open patch. This includes spacetime-dependent boosts, transverse rotations and the discrete frame choices.

Use the convention

$$
\mathcal N_J(K,L)=[JK,JL]-J[JK,L]-J[K,JL]-[K,L].
$$

The first bracket is entirely complementary. The middle two brackets before applying $J$ lie in $E+\tilde E$. To see this, the only opposite-block dependence of $L$ is in the coefficient of $K$, and that of $\tilde L$ is in the coefficient of $P_0$. Differentiating any pairing coefficients also gives vectors in those planes. Thus only the last bracket can contribute an ordinary transverse component. Since

$$
[K,L]=\frac{s_x}{S}(\partial_\tau-L)+\frac{V_x}{2S}K,
\qquad
\boxed{\operatorname{pr}_{E^\perp\cap T_O}\mathcal N_J(K,L)
=\frac{\sin2x}{S^2}W,}
$$

no choice of the two frame parameters removes the obstruction. The coordinate column $W$ has norm $SU>0$. Isolated zeros of $\sin2x$ cannot give an open integrable region. A pairing mixing principal and transverse directions, or a different lifted metric, lies outside this proof. An almost complex pairing can still be used pointwise without complex coordinates.

## 4. Can equal radii make a passage through $U=0$?

Here and below subscripts on scalars denote partial derivatives. The scalar curvature of the dimensionless full metric is

$$
\mathscr R=6\left(\frac NS+\frac VT\right)
 +\frac{2}{U}\left[\frac{j(1+j)}{t+j}-\frac{h(1+h)}{s+h}\right].
$$

For the physical metric multiply this expression by $\ell^{-2}$. A useful derivation starts with $\det g=-S^2$ and $\det b=-T^2$. Define $M_A=g^{-1}\partial_Ag$ and $L_i=b^{-1}\partial_i b$ for complementary indices $A$ and ordinary indices $i$. Both have zero trace. Contracting the block Christoffel symbols gives

$$
\mathscr R=R_g+R_b-\tfrac14 b^{AB}\operatorname{tr}(M_A M_B)
-\tfrac14g^{ij}\operatorname{tr}(L_i L_j).
$$

The radial variation is a null dyad whose square and mixed traces vanish. The two transverse eigenvalues of $M_v$ are $\pm j_v/U$ and those of $L_y$ are $\pm h_y/U$. Substitution of $b^{vv}=-U/T$, $g^{yy}=U/S$, $R_g=6N/S$ and $R_b=6V/T$ gives the formula. The same determinant argument gives zero mean curvature for the frozen foliations.

There are **three different limits** to check. Set $h\to h_0>0$ and $j=h+U$.

1. **Unequal radii.** The coefficient of $1/U$ tends to
   $2h_0(1+h_0)(s-t)/[(s+h_0)(t+h_0)]$.
2. **Equal radii maintained throughout.** The bracket divided by $U$ becomes a divided difference. At $s=t=s_0$ the cross term tends to
   $2[s_0(1+2h_0)+h_0^2]/(s_0+h_0)^2$.
   This reproduces the value in r494.
3. **A nearby approach to the same coordinates.** Take $s-t=cU+o(U)$. The limit in item 2 acquires the extra term
   $2c\,h_0(1+h_0)/(s_0+h_0)^2$. Different slopes therefore give different limits. A slower decay of $s-t$ can produce an actual divergence.

Even a trajectory kept exactly on $x=p$ normally sees a singular **scalar invariant evaluated on that trajectory**. First differentiate the ambient curvature, then restrict it. Define

$$
I=\mathbb G^{-1}(d\mathscr R,d\mathscr R)=
\frac VS\mathscr R_x^2+\frac NT\mathscr R_p^2
+\frac US\mathscr R_y^2-\frac UT\mathscr R_v^2 .
$$

On $x=p$ the angular derivatives stay bounded. The leading radial derivatives have opposite coefficients $\pm2h_0(1+h_0)\sin2x/(s+h_0)^2$ multiplying $1/U$. Thus, with $V_0=N_0=h_0+2(1-\varpi)s(1-s)$,

$$
\boxed{\lim_{U\to0} U^2 I
=\frac{8V_0\,h_0^2(1+h_0)^2\sin^22x}{(s+h_0)^5}.}
$$

For example take $\tan x=\tan p=3/5$, $\tanh y=1/5$ and $\varpi=1$. Then $\mathscr R\to7.7792$ while $U^2 I\to353736/1953125=0.181112832$. At the tuned value $V_0=0$ along fixed $x=p,y$ one has $N=0$, $V=U$ throughout and the radial $x$ term still produces a simple pole for $\sin2x\ne0$.

A smooth crossing through an ordinary common point is therefore unsupported. The special corner $h_0=0$, endpoints of the radial chart, and extensions that resolve distinct approach directions into distinct boundary data need separate analysis. The regular polar axis of a frozen four-dimensional metric is a different question.

## 5. What source does the doubled metric demand?

The plane $\mathcal L=\operatorname{span}(K,P_0)$ is totally null. Its two metric columns are $k,l$, independent of $x,p$. All Christoffel symbols with both lower entries in that plane vanish. In contrast,

$$
\operatorname{Ric}|_{\mathcal L}=2I_2 .
$$

One direct check uses $R_{xx}=-s_{xx}/S+(s_x^2+h_y^2)/(2S^2)=2$. Exchange gives the other diagonal entry. The mixed radial trace vanishes. This gives a positive inner product in the specified affine basis, with no preferred axes selected by that inner product alone.

### The component that the two-fluid fit misses

Put $H_c=h_yj_v/(2U^2)$. The following **rectangular selection** uses rows $(x,p,y)$ and columns $(x,p,v)$ of the same tensor,

$$
\boxed{
\operatorname{Ric}_{(x,p,y),(x,p,v)}
=\begin{pmatrix}2&0&0\\0&2&0\\0&0&H_c\end{pmatrix},
\qquad
\mathbb G_{(x,p,y),(x,p,v)}=0.}
$$

Here is a way to verify the less familiar last entry. The mixed block of the Ricci tensor for these trace-free variations is

$$
2R_{iA}=\nabla^g_r(M_A)^r{}_i+
\nabla^b_C(L_i)^C{}_A-(M_C)^r{}_i(L_r)^C{}_A.
$$

For $i=y,A=v$, the $y$ column of $M_v$ is $-(j_v/U)\partial_y$ and the $v$ column of $L_y$ is $(h_y/U)\partial_v$. Each covariant divergence vanishes. For example the first equals
$S^{-1}\partial_y(-S j_v/U)-\tfrac12\operatorname{tr}(M_vg^{-1}\partial_y g)=0$.
The product leaves $2R_{yv}=h_yj_v/U^2$. For $R_{xv}$ the columns vanish and the screen trace cancels because the radial derivative scales both transverse directions equally. Exchange gives $R_{yp}=0$. The same-block entries $R_{xy},R_{pv}$ vanish already on the frozen slices. Their cross corrections vanish since the radial metric column is independent of the opposite block and the radial dyad has zero trace against the screen variation.

For the proposed electromagnetic potential in §6, contractions of $\mathbb F$ with $K,P_0$ lie in the span of $k,l$. Contractions with $\partial_y,\partial_v$ annihilate both radial vectors and lie in separate blocks. Thus the Maxwell stress vanishes on the same rectangular selection. So does every scalar multiple of $\mathbb G$, including pressure, cosmological and trace terms.

Each perfect fluid contributes at most one outer product after its pressure term is removed. Two such products have rank at most two, for **any** velocities. The displayed minor has determinant $4H_c$, generically nonzero. This proves a local obstruction to the ordinary eight-dimensional Einstein equation with two perfect fluids, the specified Maxwell field and any cosmological constant. It remains valid if that field is omitted. Extra anisotropic stress, changed mixed fields or a different gravitational law could evade it. Matching the radial $2I_2$ is only one necessary condition.

### Why slice selection still matters

For a tangent $w$ on a frozen ordinary slice, its ambient normal acceleration on an intrinsic geodesic is $-\frac12 b^{AB}(\partial_Bg)(w,w)$. In particular

$$
(\partial_p g)(w,w)=-\frac{D_p}{S}k(w)^2.
$$

Where $D_p\ne0$, a freely confined null ray must be orthogonal to $K$, hence parallel to $K$ in the Lorentzian block. This ray actually works. A timelike tangent cannot satisfy that condition. The vanishing mean curvature is a trace condition and does not confine a generic body. An intrinsic four-dimensional matter equation can describe confinement directly. An eight-dimensional particle model must explain the force or constraint responsible for it.

## 6. Charge loops and what the projection removes

Take the proposed joint potential

$$
\mathbb A=-\sin p\,\frac{\sin2x}{2S}k
          -\sin x\,\frac{\sin2p}{2T}l .
$$

Its mixed components are
$-\cos p\,(\sin2x/2S)\,dp\wedge k-\cos x\,(\sin2p/2T)\,dx\wedge l$.
For the rectangle traversed first toward increasing $p$ and then increasing $\varphi$,

$$
\oint\mathbb A=-h\frac{\sin2x}{2S}(\sin p_2-\sin p_1)\Delta\varphi.
$$

For $\mathbb J^B=\nabla_A\mathbb F^{AB}$, two direct components are

$$
ST\,\mathbb J^\varphi=\cos x\cos2p,\qquad
ST\,\mathbb J^{\tilde\varphi}=\cos p\cos2x.
$$

For example $ST\,\mathbb F^{p\varphi}=\cos x\,\sin2p/2$ and the intrinsic Maxwell divergences vanish. Thus the simplest joining of the two slice fields requires current in the full space. Each slice separately retains a source-free exterior. The mixed loop spans nonzero field and one of its sides is null. It supplies neither a field-free Aharonov–Bohm experiment nor a derivation of particle neutrality.

**A decisive distinction for Entry 690.** Fixing $p$ removes that loop for every value of $p$, including charged sources. The ordinary electric flux remains $\ell\sin p$ on the positive branch. A rule for neutrino neutrality would have to eliminate coupling to the ordinary Maxwell mode, force its measured flux to vanish, or supply another explicit cancellation.

## 7. How much of the feedback model survives?

For $0<p<\pi/2$ define $q=\sin p$, $m=\varpi\sin p\cos p$ and $m_*^2=(j+q^2)(1+j-q^2)$. The threshold is

$$
\varpi_*=\frac{m_*}{\sin p\cos p}
=\sqrt{1+\frac{\sinh^22v}{\sin^22p}}.
$$

For $m\ge m_*>0$, $m/m_*=\varpi/\varpi_*=\cosh\chi$ defines a nonnegative $\chi$. It equals half the logarithm of the ratio of the two positive gnomonic horizon radii. The threshold already includes the cost of spin.

### What the comparison selects

Let $u_i+i\beta_i$ be transported demands with $w_i\ge0$, $\sum_i w_i=1$. These are inputs to the model. Define

$$
L_\pm=\sum_i w_i e^{\pm u_i},\quad
A_0=\sqrt{L_+L_-},\quad u_0=\tfrac12\log(L_+/L_-),\quad
R_0 e^{i\beta_0}=\sum_i w_i e^{i\beta_i}.
$$

The averaged comparison along a real radial coordinate $u$ is
$A_0\cosh(u-u_0)-\varpi R_0\cos\beta_0$.
Its first zero as $\varpi$ increases is a double root, for $R_0\cos\beta_0>0$. If the center matches $\log\tan Z$ and one passes that threshold value of $\varpi$ to a *single* body, then

$$
\cosh\chi=\frac{A_0}{R_0},\qquad
\sinh^2\chi=\frac{2}{R_0^2}\sum_{i<j}w_iw_j
[\cosh(u_i-u_j)-\cos(\beta_i-\beta_j)] .
$$

The pairwise identity follows by expanding $A_0^2-R_0^2$. The transmission rule is extra physics. Passing the coefficient after dividing the entire comparison by $A_0$ instead gives $\varpi R_0/A_0=\varpi_*$ at threshold, leaving the body extremal. At $R_0=0$ this rule fails. The model needs a physical specification of the demands, their transport and which coefficient gravity receives.

### The statistical weights after balancing

Use $z_i=(e^{-u_i/2},e^{u_i/2+i\beta_i})^t$ and $C_0=\sum_i w_i z_i z_i^\dagger$. Then

$$
\det C_0=A_0^2-R_0^2
=\sum_{i<j}w_iw_j|\det(z_i,z_j)|^2
=4\sum_{i<j}w_iw_j\cosh u_i\cosh u_j\,P_{ij},
$$

where $P_{ij}=1-|\langle\hat z_i,\hat z_j\rangle|^2$ uses unit rays. This proves the disagreement formula with its norm factors. For
$D_0=\operatorname{diag}(e^{u_0/2},e^{-u_0/2})$ the balanced matrix
$\rho=D_0 C_0 D_0^\dagger/(2A_0)$ has eigenvalues $(1\pm R_0/A_0)/2$. Under the proposed transmission rule,

$$
2\operatorname{tr}\rho^2-1=(R_0/A_0)^2=\operatorname{sech}^2\chi .
$$

To interpret this as a mixture of unit rays one must use

$$
\boxed{\rho=\sum_i \pi_i|\widehat{D_0 z_i}\rangle\langle\widehat{D_0 z_i}|,
\qquad \pi_i=\frac{w_i\cosh(u_i-u_0)}{A_0}.}
$$

The original $w_i$ weight unnormalized columns. For $e^{u_i}=(1,4,9)$ and $w=(1/2,1/3,1/6)$ the probabilities become $(51,28,25)/104$. Normalizing first and then mixing with the input weights generally changes the model. A density matrix here expresses a positive two-channel comparison. Quantum probabilities would require a measurement theory.

### Two competing histories

For offsets $\pm d,\pm\omega$, put $z=2w-1$ and $C_d=\sinh^2d+\sin^2\omega$. With zero bias,

$$
F(w)=4E_b C_d w(1-w)+\Theta[w\log w+(1-w)\log(1-w)] .
$$

Differentiating gives $z=\tanh(\Theta_c z/\Theta)$, $\Theta_c=2E_b C_d$. The second derivative at $w=1/2$ is $4(\Theta-\Theta_c)$ and the fourth derivative there is $32\Theta$. At positive $\Theta<\Theta_c$ the symmetric stationary point is unstable and the two nonzero solutions are minima. Above the threshold the unique minimum is symmetric. The exact squared mass gap is

$$
\frac{m^2}{m_*^2}-1=\frac{(1-z^2)C_d}{1-(1-z^2)\sin^2\omega}.
$$

For $d=0.6,\ \omega=0.4$ I get the following independently.

| $\Theta/\Theta_c$ | Positive branch or zero | Squared gap |
|---:|---:|---:|
| 0.30 | 0.997414 | 0.002879 |
| 0.60 | 0.907332 | 0.101155 |
| 0.90 | 0.525430 | 0.452930 |
| 0.99 | 0.172511 | 0.633627 |
| 1.00 and above | 0 | 0.656536 |

This reproduces r494’s rounded values. The bifurcation belongs to the chosen mean-field free energy. Its temperature and cost have no demonstrated identification with Hawking temperature or a microscopic PG interaction. The supplied record gives no secure entry number for the feedback suggestion.

## 8. How a frozen leaf becomes a black-hole metric

This section restores $\ell$ and uses the notation of **Leaf reductions**. In particular $s$ now means $\ell\sin\sigma$ and $v$ below is advanced time. Use geometric units and the azimuthal orientation with $g_{t\phi}<0$ for positive $a$ sufficiently far out in the asymptotically flat solution.

### The local identification and the coordinate changes

In [Mars’s Wahlquist–Newman solution, equations 13, 14 and 18](https://arxiv.org/pdf/gr-qc/0101021), work first in unit leaf radius. Set $\beta=1$, $Q_0=\sinh^2\eta$, $a_2=-2m$, $\alpha_r^2=q^2/2$, $\nu_0=1-q^2$, and $a_1=\mu_0=\gamma=\alpha_i=0$. Mars’s radial and angular variables are our $\sigma,y$. The two functions become $V_1=\sin^2\sigma+\sinh^2\eta-m\sin2\sigma+q^2\cos2\sigma$ and $U_1=\sinh^2\eta-\sinh^2y$. His stationary norm function is $N/S$. This establishes the local metric identification by substitution. Maxwell normalizations are fixed separately below.

Now set $r=\ell\sigma$, $s=\ell\sin\sigma$, $W=s\cos\sigma$, $\mu=\cos\theta$, $P=1-\mu^2$ and

$$
C=\cosh\eta,\quad a=\ell\sinh\eta,\quad b=a/C,\quad
D=1+a^2\mu^2/\ell^2,\quad \Sigma=s^2+a^2\mu^2,\quad B=s^2+a^2,
\quad \mathcal P=2MW-Q^2\cos2\sigma,\quad\Delta=B-\mathcal P.
$$

Here $M=\ell m$ and $Q=\ell q$ with sign supplied by electromagnetic orientation. The azimuth $\psi$ has period $2\pi$ for a regular axis. Substitute

$$
\sinh y=-\sinh\eta\,\mu,\qquad
\tau=v/\ell-\tanh\eta\,\psi,\qquad
\varphi=\psi/(\sinh\eta\,C).
$$

This is a transformation on a fixed-source slice. It makes $\ell k=K_v=dv-bP\,d\psi$ and $\ell^2 S=\Sigma$. It reverses the leaf azimuth used in §1 of the earlier doubled-leaf note. In physical units the regular metric and potential are

$$
ds^2=-dv^2+2K_v\,dr+\frac{BP}{C^2}d\psi^2+
\frac{\Sigma}{D}d\theta^2+\frac{\mathcal P}{\Sigma}K_v^2,\qquad
A=-\frac{QW}{\Sigma}K_v.
$$

Putting $v=t_{\mathrm{KS}}+r$ displays the Kerr–Schild time. For the circular Boyer–Lindquist chart take

$$
dv=dt+\frac B\Delta dr,\qquad
d\psi=d\phi+\frac{aC}{\Delta}dr,\qquad K_v=K+\frac{\Sigma}{\Delta}dr,\qquad K=dt-bP\,d\phi .
$$

Both radial cross terms cancel. The radial piece $-QW\,dr/\Delta$ in the potential is locally exact. After removing it,

$$
ds^2=-\frac{\Delta}{\Sigma}K^2+\frac{\Sigma}{\Delta}dr^2+
\frac{\Sigma}{D}d\theta^2+\frac{P}{\Sigma}\left(a\,dt-\frac B C d\phi\right)^2,
\quad A=-\frac{QW}{\Sigma}K,\quad
\sqrt{-g}=\frac{\Sigma\sin\theta}{C\sqrt D}.
$$

Set $a=0$ in this last expression or the regular form. The earlier $y,\varphi$ chart degenerates at zero spin.

With $R=\ell\tan\sigma$, the radial equation is

$$
(1+R^2/\ell^2)\Delta=
[1+(a^2-Q^2)/\ell^2]R^2-2MR+a^2+Q^2 .
$$

The stationary limit has $\Delta-a^2P=0$, so the same formula applies with $a^2\mapsto a^2\cos^2\theta$. The extremal threshold is
$M_*^2=a^2+Q^2+(a^4-Q^4)/\ell^2$.
For two positive roots, the inverse relations are
$2M=d(R_++R_-)$ and $a^2+Q^2=dR_+R_-$ with $d=1+(a^2-Q^2)/\ell^2$. At a regular horizon the Killing generator has angular velocity $\Omega_H=aC/B_H$ in this chart.

At fixed $M,a,Q,r$ one has $\eta=\operatorname{arsinh}(a/\ell)$, $\alpha=\arcsin(|Q|/\ell)$ and $y\sim-a\mu/\ell$. Thus $\ell\zeta\to r-ia\mu$, $\ell Z\to |Q|+ia$ in the positive source chart, and $s,W,R\to r$. The limiting $\Sigma,\Delta,K,A$ are exactly those in [Kerr–Newman](https://arxiv.org/abs/1410.6626). The fluid and cosmological term dilute as $\ell^{-2}$ at fixed regular points. This is a local limit. It does not justify taking a large-radius limit at fixed finite $\ell$.

### What becomes of the axis?

Let $n$ be the real source pole and $\hat{\mathbf s}$ a unit tangent there in the chosen direction. In the complexified round embedding the source is

$$
P_{\mathrm{src}}=\ell\cosh\eta\,n-i\ell\sinh\eta\,\hat{\mathbf s}.
$$

Its imaginary part selects the axial line. Rotations in the plane perpendicular to that line fix the source. Their generator is the axial Killing vector, with fixed points at the polar axis. The sign of $a$ requires a handedness convention and reversing both $\eta$ and $\hat{\mathbf s}$ leaves the displacement unchanged. The scalar $\eta$ alone cannot specify a direction in space.

The congruence makes this measurable. In the regular chart $K_v^\sharp=\partial_r$ and $dK_v=-2b\sin\theta\cos\theta\,d\theta\wedge d\psi$. Its screen area element is $\Sigma\sin\theta/(C\sqrt D)$. Half the logarithmic area derivative gives the expansion $W/\Sigma$. Half the signed transverse curl gives twist $-a\mu\sqrt D/\Sigma$ for this orientation. Equivalently,

$$
\frac{\cot\zeta}{\ell}=\frac W\Sigma+i\frac{a\mu\sqrt D}{\Sigma}
\ \longrightarrow\ \frac1{r-ia\mu}.
$$

Thus the imaginary displacement has two geometric readings, the direction of the axis and the strength of the twist. The Euclidean embedding radius of the background ring is $|b|=\ell|\tanh\eta|$, distinct from $|a|$ at finite $\ell$. The identification with a displacement along a PG time selection additionally requires its chosen complex structure and direction. The metric does not by itself explain why that displacement was selected.

### What charge and spin measurements actually return

Take $F=dA$ in the circular chart and orient the sphere so a positive electric source has positive outward flux. On a regular source-free shell, $dF=d\star F=0$. These equations are checked directly in the accompanying code. In particular,

$$
F_{rt}=\frac{Q(s^2-a^2\mu^2\cos2\sigma)}{\Sigma^2},\qquad
F_{\theta\phi}=\frac{2QW bB\mu\sin\theta}{\Sigma^2}.
$$

Raising both indices with the full rotating metric gives
$F^{tr}=BF_{rt}/\Sigma$. The determinant factor is essential. Using $\mu=\cos\theta$,

$$
\begin{aligned}
Q_{\mathrm{flux}}
&=\frac{1}{4\pi}\int_{S_r}\star F\\
&=\frac{QB}{2C}\int_{-1}^1
\frac{s^2-a^2\mu^2\cos2\sigma}{\sqrt D\,\Sigma^2}\,d\mu\\
&=\frac{QB}{2C}
\left[\frac{\mu\sqrt D}{\Sigma}\right]_{-1}^1
=\boxed{Q}.
\end{aligned}
$$

This calculation holds on any regular enclosing sphere on the indicated branch and extends by continuity to a regular horizon. Maxwell’s equation also makes the answer independent of smooth deformations of the sphere in the same source-free homology class. The identification $Q=\ell\sin\alpha$ uses the potential’s normalization. Maxwell’s equations alone do not predict the sine law. Pointwise, the geometry depends on $Q^2$ and cannot distinguish signs. Electromagnetic duality would also allow a magnetic monopole contribution to the same metric. Specifying zero magnetic monopole and choosing the electric orientation resolves that ambiguity.

Because $A_\phi$ vanishes at both poles, the total magnetic flux is zero. Stokes’ theorem on the northern cap gives a particularly simple second measurement,

$$
\boxed{\Phi_{\mathrm{N}}=\int_{\mathrm{north}}F=2\pi A_\phi(\pi/2)=\frac{2\pi Q b}{R}.}
$$

At nonzero $Q$ and finite $R$, one can recover $b=R\Phi_{\mathrm{N}}/(2\pi Q)$ and then $a=b/\sqrt{1-b^2/\ell^2}$. For example, $\ell=10$, $a=7.5$ gives $C=1.25$, $b=6$. With $Q=2$ and $R=12$ one obtains $Q_{\mathrm{flux}}=2$ and $\Phi_{\mathrm{N}}=2\pi$. These are geometric units. In the flat limit the cap coefficient becomes the standard magnetic dipole $Qa$. For $Q=0$ use the twist or the axial metric instead. Globally, integrating Gauss’ law on a smooth compact space without boundary forces zero net charge. A proposed completion has to account for other charges, punctures, boundaries or nontrivial flux sectors consistently.

**Enclosed angular momentum.** Let $\xi_\phi=\partial_\phi$, with $2\pi$ orbits, and write $F_g=\mathcal P/\Sigma$. Define the gravitational Komar integral by the sign giving $+Ma$ at infinity for positive Kerr spin. Raising the indices of $d\xi_\phi^\flat$ gives

$$
J_K(r)=\frac{1}{16\pi}\int_{S_r}\star d\xi_\phi^\flat
=\frac{a}{8C^2}\int_{-1}^1
\frac{1-\mu^2}{\sqrt D}\left(F_g\,B'-B\,\partial_r F_g\right)d\mu .
$$

Primes here mean $d/dr$. Define $J_{\mathrm{tot}}=J_K+(4\pi)^{-1}\int_{S_r}A_\phi\star F$ in the regular axial gauge. Differentiating these integrals and using the zero polar boundary term yields

$$
\boxed{\frac{dJ_{\mathrm{tot}}}{dr}
=-\frac{a\,\mathcal P}{2C^2\ell^2}
\int_{-1}^1\frac{1-\mu^2}{\sqrt D}\,d\mu .}
$$

The electromagnetic term accounts for field angular momentum. The residual variation records the leaf medium. In particular even when $Q=0$, the enclosed value changes at finite $\ell$ for a rotating massive body. In the flat limit the corrected integral is constant and equals $Ma$ with the usual asymptotic normalization. For comparison the uncorrected flat integral agrees with [Modak & Samanta, equation 25](https://arxiv.org/pdf/1006.3445). There is no asymptotically flat infinity on the compact leaf at which to impose that definition of total spin.

## 9. What to keep in the provenance record

- Retain the symmetric comparison, the two-channel algebra, the equal-radius divided difference, the mean-field calculations and the stationary-slice results with their stated domains.
- Replace “neither time runs” with the two fixed-azimuth sign conditions. Retain the normalized half-width result as an independent geometric reading of the Pauli weights.
- Remove the inference that equal radii furnish a smooth crossing. Restrict the two-fluid interpretation to the radial plane. The mixed stress and curvature derivative supply tests of any proposed repair.
- The principal-plane pairing is a useful almost complex structure. Seeking an integrable pairing requires relaxing the principal-plane condition or changing the lift.
- The spin axis has a geometric realization, and the source angle has a Maxwell flux reading. Particle charges, the origin of the axis, the choice of physical world and the transmission of feedback still require dynamics.

**Reproducibility.** The companion archive contains exact symbolic checks of the frozen equations and fluxes, direct rational evaluations of the full curvature, a polynomial test for the isometries, and feedback calculations. The analytic arguments specify what each result covers. Finite point checks provide independent checks on those arguments. No observations or astronomical fits enter the calculations.

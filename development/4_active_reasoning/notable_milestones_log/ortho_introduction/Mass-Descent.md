# The mass term on a projective leaf

*P1.0 · Derivation and checks · 17 December 2026*

**Question.** Can a smooth antipodal exterior carry a nonzero mass while retaining the local rotating solution and the old orbital benchmark? This note constructs examples, proves an obstruction with unchanged matter, and gives a test for candidate sources. Only [Law I(a–c)](Foundations-P1.md) is canonical. The matter choices below are alternatives to be tested.

Use $G=c=\ell=1$ throughout, with physical lengths divided by $\ell$. Thus $m=M/\ell$, $q=Q/\ell$, $a_*=a/\ell$, $t=t_{\mathrm{phys}}/\ell$, and $\Lambda=1$ in these equations. Curvatures and geometrized stresses acquire $\ell^{-2}$ in physical orthonormal units. The signature is $(-+++)$. The radial angle $\chi$ is measured from the chosen north pole. The antipodal map also reverses the angular direction on each two-sphere.

The [metric weight](Doubled-Leaf-Metric.html#references) is $\lambda=\cosh^2(\xi/2)$ on the primary branch. Its mass coefficient is $2\lambda-1$.

## 1. A static derivation with an independent matter assumption

**Hypothesis.** Retain the old rigid response outside a spherical body. The density is fixed at $\rho_0=1/(4\pi)$ and the pressure can adjust. This is different from the source of the old rotating solution. A local covariant clock action providing this stress has Lagrangian

$$
P(X)=\rho_0(\sqrt X-1),\qquad X=-g^{ab}\partial_a T\partial_b T>0 .
$$

Varying with respect to the metric gives $T_{ab}=2P_X\partial_aT\partial_bT+P g_{ab}$, so $2XP_X-P=\rho_0$. On the static solution $T=t$, $p=\rho_0(1/N-1)$ for positive lapse $N$. The clock equation $\nabla_a(P_X\nabla^a T)=0$ holds by stationarity. This is a constrained, incompressible model. No finite signal speed or stability is inferred.

### The radial equations

Use the dimensionless **areal** radius $z$ here. It varies monotonically only up to the outer turn. Write

$$
ds^2=-N(z)^2dt^2+\frac{dz^2}{D(z)}+z^2d\Omega_2^2 .
$$

Allow a radial electric field of magnitude $|q|/z^2$ on a patch. Its stress times $8\pi$ in mixed components is $(q^2/z^4)\operatorname{diag}(-1,-1,1,1)$. The time and radial Einstein equations give

$$
\frac{D-1}{z^2}+\frac{D'}z+1=-2-\frac{q^2}{z^4},
\qquad
\frac{D-1}{z^2}+\frac{2DN'}{zN}+1=2(1/N-1)-\frac{q^2}{z^4}.
$$

Here primes denote $z$ derivatives. Integrating the first and substituting into the second yields

$$
D=1-\frac{2m}z+\frac{q^2}{z^2}-z^2,\qquad
DN'-\tfrac12D'N=z.
$$

The angular equation follows by differentiation and is independently checked by substitution. The term $-z^2$ is the areal-coordinate form of the background spatial curvature. For $m=q=0$ we recover $N=1$, $z=\sin\chi$ in the near hemisphere.

### The outer turn selects the even solution

Let $e$ be a simple outer zero of $D$ with $D'(e)<0$ and $D>0$ immediately inside. For signed proper distance $l$ measured from the turn, $z=e+D'(e)l^2/4+O(l^4)$. The reflection $l\mapsto-l$ combined with the angular antipode acts freely. The homogeneous solution for $N$ on either side is proportional to $\sqrt D$. Its even continuation has a cusp and its smooth signed continuation is odd. Smoothness and parity together remove that ambiguity.

A regular solution analytic in $z$ at the turn has

$$
N_e=-\frac{2e}{D'(e)},\qquad
N'_e=\frac{D''(e)N_e+2}{D'(e)} .
$$

These follow by evaluating the first-order equation and its derivative. Existence follows also from $(N/\sqrt D)'=z/D^{3/2}$. Expanding the right-hand side in powers of $e-z$ starts at power $-3/2$. Integration and multiplication by $\sqrt D$ give integer powers plus the excluded homogeneous term.

For a continued family of nearby timelike circular orbits the local squared speed tends to

$$
v_e^2=e\frac{N'_e}{N_e}
=\frac{eD''(e)}{D'(e)}-1
=\frac{3me-4q^2}{e^4-me+q^2}.
$$

A physical family requires $0\le v^2<1$. For $q=0$, $e^3=e-2m$ gives $v_e^2=3m/(e-3m)=3m+O(m^2)$. For example, $m=0.02$ gives $e=0.979365733314$ and $v_e^2=0.065262384518$. The check script independently recovers the speed from a regularized quadrature for the lapse.

### What this recovers and where it stops

At fixed $0<z<1$ away from the source, the even neutral solution expands as

$$
N=1+m(-1/z+2z)+O(m^2).
$$

Indeed $(1-z^2)n'+zn=1/z^2$ for the first-order coefficient $n$. The displayed particular solution is regular at the outer turn. The homogeneous $\sqrt{1-z^2}$ term is excluded by the smooth even branch. To first order one can insert the background $z=\sin\chi$ in the perturbation. The v45.6 orbital potential follows from the matter action and Einstein equations in this model.

Suppose $D>0$ between two simple positive roots $z_b<e$. Then $N/\sqrt D$ increases strictly from $-\infty$ to $+\infty$, since $z/D^{3/2}$ has nonintegrable positive singularities at both ends. The positive-lapse solution encounters a unique zero before reaching the inner root. At that zero $p$ diverges and so does the curvature trace. A body can excise that region if matched outside it. This model alone cannot give a regular black-hole exterior down to the putative inner boundary. We now release the fixed-density assumption.

## 2. Keep the rotating geometry and allow a radial response

We now leave the rigid-fluid model. From here on $x=\sin\chi$ is a coordinate function in a **different metric family**. Primes denote $\chi$ derivatives. Define

$$
\begin{gathered}
z=-a_*\cos\theta,\quad S=x^2+z^2,\quad
B=x^2+a_*^2,\quad C=\sqrt{1+a_*^2},\\
D_\theta=1+z^2,\quad P=\sin^2\theta,\quad
K=dt-\frac{a_*}{C}P\,d\phi,\quad L=a_*dt-\frac B C\,d\phi,\\
W=q^2\cos2\chi+w(\chi),\qquad \Delta=B+W .
\end{gathered}
$$

Here $z$ now denotes the angular coordinate $\sinh y$, not the areal radius of §1. The symbol $W$ denotes the whole radial deformation in this note. In the older reduction sheet $W$ was a different, dimensional quantity. Use the circular chart on $S>0$, $\Delta\ne0$ and angular patches with $\phi$ of period $2\pi$:

$$
g=g_\parallel+g_\perp,\qquad
g_\parallel=-\frac{\Delta}{S}K^2+\frac S\Delta d\chi^2,\qquad
g_\perp=\frac S{D_\theta}d\theta^2+\frac P S L^2 .
$$

Take the aligned Maxwell potential and stationary norm to be

$$
\mathcal A=-\frac{q\,x\cos\chi}{S}K,\qquad
\xi=\partial_t,\quad f=-g(\xi,\xi)=1+\frac W S.
$$

In terms of the physical azimuth and $P$, $K=dt-a_*P\,d\phi/C$ stays fixed when the radial profile changes. In the regular ingoing chart a change $\delta w$ changes the metric by the single null square $-(\delta w/S)(dv-a_*P\,d\psi/C)^2$. This is why one radial function controls the test.

The previous finite-leaf solution is $w_0=-m\sin2\chi$. At zero deformation the circular chart has round spatial background in oblate coordinates. The rotational axis is regular with the displayed $C$. At $a_*=0$ the angular terms give $x^2d\Omega_2^2$.

### Parity and electric orientation

On the paired exterior take

$$
A:(t,\chi,\theta,\phi)\longmapsto
(t,\pi-\chi,\pi-\theta,\phi+\pi).
$$

On the round section the transverse pair changes sign through $\phi+\pi$ and the axial component through $\pi-\theta$. For the massive metric this is a specified lift of the partner map in circular coordinates. In ingoing coordinates transform the radial shifts as well. Holding the advanced time fixed would define a different map.

Here $x,S,K,L$ are unchanged. The squared radial and polar differentials are unchanged. Hence $A^*g=g$ precisely when $w(\pi-\chi)=w(\chi)$. Meanwhile $A^*\mathcal A=-\mathcal A$ and $A^*F=-F$ for $F=d\mathcal A$. Nonzero $F$ cannot descend as a single ordinary two-form with this rule. A sign line with charge conjugation on the overlap allows a twisted field, and the quadratic stress descends. Coupling charged matter globally requires this transition or an alternative consistent charge sector.

The circular metric is regular through the equator when $\Delta$ is nonzero there. At a radial root one uses regular coordinates locally, with $dv=dt+B\,d\chi/\Delta$ and $d\psi=d\phi+a_*C\,d\chi/\Delta$. The reflection exchanges ingoing and outgoing conventions. Existence of a maximal global quotient across all horizons, axes, disks and source interiors is a separate problem.

## 3. A field-equation obstruction and the exact price of descent

The following identities hold for an arbitrary twice differentiable $W$ on regular patches. Define two linear operators

$$
b[W]=\frac{\cos2\chi\,W-\tfrac12\sin2\chi\,W'}{S^2},
\qquad c[W]=-\frac{W''+4W}{2S}-b[W].
$$

Writing $\xi^\flat=g(\xi,\cdot)$, direct differentiation gives

$$
\mathrm{Ric}=2\xi^\flat\otimes\xi^\flat+2fg+
c[W]g_\parallel+b[W]g_\perp.
$$

Both submetrics have trace two. Hence $R=6f+2(b[W]+c[W])$ and the coefficients swap with a minus sign on passing to the Einstein tensor. The Maxwell equations are $dF=d\star F=0$ away from sources for arbitrary $W$. Its stress obeys

$$
8\pi T^{\mathrm{EM}}=\frac{q^2}{S^2}(g_\perp-g_\parallel).
$$

Indeed $b[q^2\cos2\chi]=q^2/S^2$ and $c[q^2\cos2\chi]=-q^2/S^2$. Thus with $\Lambda=1$ the material stress **in addition to Maxwell** is exactly

$$
8\pi T^{\mathrm{mat}}=
2\xi^\flat\otimes\xi^\flat+(1-f)g
-b[w]g_\parallel-c[w]g_\perp .
$$

The first two terms are the previous stationary medium evaluated on the new metric. In a region with $f>0$ this part alone has $8\pi\rho=3f-1$ and $8\pi p=1-f$. The remaining tensor is the additional response. Its divergence vanishes separately because the old tensor is conserved by the Killing identity and the Maxwell current vanishes. Here $T^{\mathrm{extra}}$ denotes the last two terms divided by $8\pi$. A useful differential check is $(S^2 b)'=S S'(b+c)$.

### How to reproduce the tensor calculation

For $a_*\ne0$ use $dT_0=dt-a_*d\phi/C$, $dP_0=d\phi/(a_* C)$, $U=a_*^2-z^2$. Then $K=dT_0+z^2dP_0$ and $L=a_*(dT_0-x^2dP_0)$. In the coframe $(K,L/a_*,dx,dz)$ the diagonal entries are

$$
-\frac{\Delta}{S},\quad \frac U S,\quad
\frac{S}{\Delta(1-x^2)},\quad \frac{S}{U(1+z^2)} .
$$

The coordinate volume density in $(T_0,P_0,x,z)$ is $S/\sqrt{(1-x^2)(1+z^2)}$. Differentiate the **coordinate** metric, then transform the Ricci tensor back to this coframe. Use $W''=(1-x^2)W_{xx}-xW_x$. The script [rotating_descent.py](checks/rotating_descent.py) performs these operations with independent symbols for $W,W_x,W_{xx}$ and checks the full tensor, Maxwell divergence and stress. Using $x$ for differentiation is local to one hemisphere. The original $\chi$ formulas extend by continuity wherever regular.

### No unchanged-medium solution in this family

For the excess stress to vanish, $b[w]=c[w]=0$. The trace condition first gives $w''+4w=0$. Of its two modes, $\cos2\chi$ carries nonzero $b$ and is already accounted for by charge. Only $\sin2\chi$ remains. It is odd under the antipode. Thus keeping the original material law, electromagnetic field, rotation functions and partner map simultaneously forces $w=0$. This conclusion is restricted to the radial family above.

### Two integrals that any replacement has to pass

Define $\mathcal J=w''+4w=-2S(b[w]+c[w])$. Equivalently $\mathcal J=8\pi S\,\operatorname{tr}_g(T^{\mathrm{extra}})$ where only the extra material part is traced. Put $e=\pi/2$ in this section. For any candidate with $w(0)=0$, $w'(0)=-2m$ and $w'(e)=0$, integration by parts gives

$$
\begin{aligned}
\int_0^e\mathcal J\cos2\chi\,d\chi
&=[w'\cos2\chi+2w\sin2\chi]_0^e=2m,\\
\int_0^e\mathcal J\sin2\chi\,d\chi
&=[w'\sin2\chi-2w\cos2\chi]_0^e=2w(e).
\end{aligned}
$$

The first identity also applies from any cap boundary still in the old north solution, since its lower bracket is $-2m$ throughout the cap. For a generic inner boundary use the displayed bracket there.

For the neutral static case $f=1+w/x^2$. The exact continuation speed satisfies

$$
v_e^2=-\frac{f''(e)}{2 f(e)}
=\frac{w(e)-\mathcal J(e)/2}{1+w(e)} .
$$

In particular, $w_1$ of §4 gives the two moments $2m$ and $4m$, with $\mathcal J(e)=-2m$. The formula above then gives $3m/(1+2m)$.

The mass fixes the cosine moment. The plateau tests the sine moment **and the local forcing at the turn**. Matching $3m$ at first order requires $\int_0^e\mathcal J\sin2\chi\,d\chi-\mathcal J(e)=6m+O(m^2)$ when $w=O(m)$. A scalar trace test alone cannot guarantee the remaining tensor equations.

Conversely, prescribing a radial $\mathcal J$ with the cosine moment determines

$$
w(\chi)=-m\sin2\chi+
\tfrac12\int_0^\chi\sin[2(\chi-u)]\,\mathcal J(u)\,du.
$$

This solves the radial equation with the prescribed pole data. An even smooth forcing about $e$ gives a smooth reflected profile when the moment holds. A matter theory proposed independently may now be tested without first fitting a lapse.

## 4. Two completions and their limitations

### A. Analytic response on the whole exterior

Take the lowest two reflection-even sine modes $w=A_1\sin\chi+A_3\sin3\chi$. The pole gives $A_1+3A_3=-2m$. Then $f=1-2m/x-4A_3 x$ at $q=a_*=0$. The first-order speed at the turn is $m-2A_3$. Taking the coefficients linear in $m$ and imposing $3m$ gives $A_3=-m$, $A_1=m$. Hence

$$
w_1=-2mx\cos2\chi,\qquad
b[w_1]=\frac{2mx^3(2x^2-3)}{S^2},\qquad
b[w_1]+c[w_1]=\frac{mx(10x^2-9)}{S}.
$$

This choice has $w_1(e)=2m$, $\mathcal J(e)=-2m$, so $v_e^2=3m/(1+2m)$ exactly in the neutral static model. It also reproduces the entire first-order spherical speed curve. Its equality to the rigid model ends at that order for the speed. The radial metric and stresses differ already at first order.

At fixed physical $r=\ell\chi$, $\ell^2\Delta\to r^2+a^2-2Mr+Q^2$. Indeed $w_1-w_0=3m\chi^3+O(m\chi^5)$ at the north pole. The other rotating coefficients have their usual Kerr–Newman limit. Relative error estimates for coefficients divided by $\Delta$ require a patch away from its roots. At finite radius use the actual $\Delta$ for this branch, rather than importing old horizon thresholds.

**Physical failure near a neutral horizon.** Set $a_*=q=0$. In units $8\pi$ times the material stresses one finds

$$
\begin{aligned}
8\pi\rho&=2+16mx-12m/x,\\
8\pi p_r&=8m(1/x-x),\\
8\pi p_t&=m(5/x-10x).
\end{aligned}
$$

The difference $8\pi(p_t-p_r)=-m(3/x+2x)$ is nonzero. For the horizon $f=0$, $m=x/[2(1-2x^2)]$ with $0<x<1/\sqrt2$. Approaching from the static exterior gives

$$
8\pi(\rho+p_t)\longrightarrow
-\frac{3+2x^2}{2(1-2x^2)}<0 .
$$

Thus ordinary matter obeying the null energy condition cannot supply this whole neutral exterior. This is a concrete reason to examine the next construction.

### B. Preserve the exact earlier solution near both poles

Choose $0<x_0<x_1<1$ and set $s=(x-x_0)/(x_1-x_0)$. Define $E(s)=\exp(-1/s)$ for $s>0$ and zero otherwise, $H=E(s)/(E(s)+E(1-s))$. Use

$$
w_2=-2mx\big[(1-H)\sqrt{1-x^2}+H(1-2x^2)\big].
$$

The first term vanishes on an open belt about the equator. At the joins all derivatives match and no thin shell appears. Where $x\le x_0$ on the north cap, $w_2=w_0$. On the south cap use the outward coordinate $\pi-\chi$ and the reversed electric orientation. The additional stress is zero inside both caps. For $x\ge x_1$ the full solution equals A. Both moments are unchanged. The intermediate orbital curve depends on the transition. No equality to the old galactic curve at every radius is claimed for B.

For $q^2<1/2$, $m>0$, the bound

$$
\Delta\ge(1-2q^2)x^2-2mx+a_*^2+q^2
$$

ensures $\Delta>0$ beyond the caps if $x_0>2m/(1-2q^2)$. This is a sufficient condition. The same bound without $a_*^2$ gives $f>0$ there. Any roots then lie in the unmodified caps. As a test, $m=0.02$, $x_0=0.12$, $x_1=0.32$ gives moments $0.04$ and $0.08$ under direct quadrature. These numbers test the mathematics only.

When the caps are fixed and $m,q,a_*$ tend to zero, the transition region stays away from the source. Its orthonormal stresses approach the background uniformly for a fixed smooth step. Narrowing a transition can instead enlarge derivatives. The earlier medium has its own density and stability problems. The construction isolates where extra matter is needed and makes no all-region stability claim.

### A compatible extension to the doubled chart

For the original dimensionless block formulas of [Doubled-Leaf.md](Doubled-Leaf.md), at $U>0$ replace the common $D$ by

$$
D_+=\sin^2\sigma+\sin^2\alpha\cos2\sigma+
w(\sigma;\tfrac12(2\lambda-1)\sin2\alpha).
$$

On $U<0$ use $D_-(X,Y)=D_+(Y,X)$, exchanging any further profile data. Keep $V=D+j$, $N=D+h$. Source conditioning and the translation quotient then give the displayed rotating family in the selected row. Exchange maps the two open chambers isometrically. This is one extension, with the mass prescription specified on the source branch. It need not be smooth at $U=0$ and does not impose the same field law on the inactive block at a fixed point. The [P1 metric page](Doubled-Leaf-Metric.md) now computes the shift of both blocks and the revised full scalar curvature. In the ordinary chamber the trace acquires a term $-\mathcal J/S$ in addition to the shifts of the two stationary norms. The complementary radial operator still has zero forcing for these profiles with fixed transition settings. Other results using derivatives of $D$ need separate checks. The antipodal quotient is imposed on the selected representation, not asserted to act isometrically on all eight dimensions.

### What survives of the separation formula?

At unit coupling the local choice $P=\sin\sigma\cos\sigma$ gives $D=\sin^2(\sigma-\alpha)$. This follows by combining the cross term with $\sin^2\sigma+\sin^2\alpha\cos2\sigma$. The analytic choice $P=(\sin3\sigma-\sin\sigma)/2$ breaks that global dependence on separation alone. For example, at $\sigma=\pi/4$ it gives $D=1/2$ independently of $\alpha$, while the separation formula varies with $\alpha$.

The second harmonic in the local mass term solves $w''+4w=0$. The first and third harmonics in the analytic profile generate extra stress even where their values cancel. The two-cap construction retains the local separation law on the northern cap at unit coupling and its reflected form on the southern cap. Both constructions preserve [affine coupling](Doubled-Leaf-Metric.html#references), the determinant and row exchange between chambers. The extra structure is radial and comes with a matter requirement.

## 5. Can the extra stress come from a variation?

**A local inverse construction.** It matters whether the stress can actually be obtained by varying the metric. The following example is deliberately an inverse problem. It gives a covariant realization for each prescribed response, with reference data chosen to reproduce it. It has no independent predictive power for $w$.

Use a locally invertible set of four scalar reference fields $Y^I$ mapping to a material chart. Supply on that chart a vector $v_0$, a covariant two-tensor $H_0$ and two scalars $b_0,c_0$. Transport them by the reference fields to $v=(dY)^{-1}v_0$, $H=Y^*H_0$, $b=Y^*b_0$, $c=Y^*c_0$. All are independent of the metric during its variation. Put $f_v=-g(v,v)$. In the same units as above use

$$
8\pi\mathcal L_{\mathrm{mat}}
=1-f_v-b+\frac{c-b}{2}\big(g^{ab}H_{ab}-2\big).
$$

Include this density with the invariant volume, the Einstein–Hilbert term with $\Lambda=1$ and the Maxwell Lagrangian $-F_{ab}F^{ab}/(16\pi)$. Vary the inverse metric at fixed $Y$ first. Since $\delta f_v=v_a v_b\,\delta g^{ab}$, the matter source is

$$
8\pi T_{ab}=2v_a v_b+8\pi\mathcal L_{\mathrm{mat}}g_{ab}+(b-c)H_{ab}.
$$

Now choose reference data in the solution chart such that $v=\partial_t$, $H=g_\perp$, $b=b[w]$, $c=c[w]$. This is possible because $g_\perp$ in §2 depends only on chart labels and the spin parameter. The prescribed material functions are held fixed off shell. The trace of $H$ is two on the solution. Thus §3 follows exactly.

Diffeomorphism invariance of the material action yields $\nabla^a T_{ab}=\mathcal E_I\partial_bY^I$ with $\mathcal E_I$ the scalar variational derivatives in the corresponding sign convention. On the displayed solution the Einstein identity and source-free Maxwell equation ensure conservation. Invertibility of $dY$ therefore gives all four reference-field equations locally. The reference data can transform with the partner map on overlapping exterior charts. A single global set of real coordinate labels is unnecessary.

**Limit of the argument.** This action prescribes the stress profiles through $b_0,c_0$ and uses a material frame. It proves local variational realizability, with the known cost in supplied functions. It does not derive a universal medium, preferred frame, causal dynamics or stability. A microscopic replacement has to predict the response using less input.

## 6. Verification and provenance

Run from the unzipped folder using Python with assertions enabled, SymPy 1.14 and mpmath.

- [rotating_descent.py](checks/rotating_descent.py) computes Ricci using coordinate differentiation, Maxwell divergence, stress, parity and the metric variation. It makes no numerical choice for spin, charge or the radial function.
- [static_descent.py](checks/static_descent.py) checks the static field equations, the turn, conservation, the energy-condition failure and both source moments. It also uses high-precision quadrature on the two examples.
- [projective_base.py](checks/projective_base.py) covers the earlier weak kernel, an alternative even seed, the original parity failure and the unmodified exchange.

The earlier [Law I calculation](Law-I.md) supplies the original frozen medium and the source conventions. The [reduction sheet](Leaf-Reductions.md) gives the earlier rotating solution. The rigid benchmark follows the supplied field guide §§XXV.2–5 and XXIX.13. The present results concern these stated models. No empirical fit or claim of priority is implied.

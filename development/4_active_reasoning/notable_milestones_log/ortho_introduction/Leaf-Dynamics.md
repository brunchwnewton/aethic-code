# Motion on the doubled leaf

*Projective Gravity · P1.0 · Analytic profile · 17 December 2026*

At **45°** an ordinary stationary clock has its background rate for every source in the regular ordinary chamber. Does the source then become invisible? Release the clock, change its initial direction, or read the complementary row. The three experiments give different answers.

This guide uses the [full eight-dimensional metric](Doubled-Leaf-Metric.html#line). It distinguishes a scan through configurations, an affinely parametrized geodesic of the paired metric, and physical test motion after conditioning. P1 specifies gravity on the conditional base. Using the split-signature metric to guide a moving event–source pair is a geometric experiment here. A physical rule selecting such paths remains open.

The [metric weight](Doubled-Leaf-Metric.html#references) is $\lambda=\cosh^2(\xi/2)$ on the primary branch. Its mass coefficient is $2\lambda-1$.

## 1. Turn the radial angle

Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. The eight **real** coordinates include two translation pairs $(\tau,\varphi)$ and $(\tilde\tau,\tilde\varphi)$. The real part of $X$ sweeps the leaf. Its imaginary part controls an angular displacement. At fixed source, $\sinh y=-\sinh\eta\cos\theta$ and $a/\ell=\sinh\eta$. Moving in $\eta$ can therefore change the spin and the meaning of a fixed $y$.

For the ordinary chamber define

$$
s=\sin^2\sigma,\quad t=\sin^2\alpha,\quad h=\sinh^2 y,\quad j=\sinh^2\eta,\quad
S=s+h,\quad T=t+j,\quad U=j-h>0.
$$

The shared coefficient takes a particularly useful form for the analytic profile,

$$
\boxed{D=\tfrac12+\cos2\sigma\left(-(2\lambda-1)\sin2\alpha\sin\sigma-\tfrac12\cos2\alpha\right).}
$$

Both rows respond to it. Set $N=D+h$, $V=D+j$. The ordinary stationary norm is $-N/S$ and the complementary translation norm is $-V/T$. A real ordinary stationary clock requires $N>0$. All quantities below use $\ell=1$.

<!--EXPLORER-->

**Try this.** Keep the cursor at 45° and vary the source angle. Watch the curves pivot through the same point. Tune the source to flatten the slope, then vary the spin. The remaining polar momentum response survives even at that setting. The plots sample the metric at fixed source, without evolving the sliders as a trajectory.

## 2. What happens to the complex background?

In the [complex sphere construction](Walkthrough.html#sphere) one starts with $Z\cdot Z=\ell^2$ in $\mathbb C^4$. One complex constraint leaves six real dimensions. Selecting an arrow along $Jn$ gives

$$
Z=\ell(\cosh u\,n+i\sinh u\,Jn),\qquad
\operatorname{Re}(dZ\cdot dZ)=\ell^2(dn\cdot dn-du^2).
$$

On the round section a free background trajectory travels along a great circle at constant angular speed while $u$ advances linearly. For a meridian one may take $n=(\cos\sigma,\sin\sigma\,\hat n)$ with $\hat n$ fixed. At 45° the two real components have equal magnitude. The round sphere itself has no preferred latitude. The chosen source and profile supply that distinction.

On the other section the transverse entries become imaginary. The constraint becomes $n_0^2+n_3^2-r_1^2-r_2^2=1$. In the complementary convention the three-dimensional section is locally anti-de Sitter and the extra direction is spacelike. These are two frozen backgrounds. The selected arrow parameter $u$ and the coordinate $y$ have different jobs.

### Watching both sections at once

After removing the respective field profiles, the squared transverse radii at a regular point with $h>0$ are

$$
\rho^2=\frac{U(s+j)}{j(1+j)},\qquad
\tilde\rho^2=-\frac{U(t+h)}{h(1+h)}.
$$

With $y,\alpha,\eta$ fixed, only the first radius changes as $\sigma$ advances. Yet the complementary *field* changes through $\tilde m_{\mathrm{eff}}=(2\lambda-1)\sin\sigma\cos2\sigma$. A fixed background radius can coexist with a changing metric. This signed coefficient alone carries no particle-mass interpretation.

Now move the spin too. The ordinary background clock form satisfies

$$
\Theta=d\tau-d\sigma+j\,d\varphi,\qquad d\Theta=dj\wedge d\varphi .
$$

Take a small rectangle, increasing $j$ first, then $\varphi$, then returning along the other edges. The integral of $\Theta$ is exactly $\Delta j\,\Delta\varphi$. Reversing the loop reverses the sign. This measures the failure of one frozen clock coordinate to work across the whole family. It is a line integral in configuration space, with no assumption that a physical observer traverses the loop.

## 3. The quarter turn and its neighbors

At $\sigma=\pi/4$ or $3\pi/4$, for any fixed $\lambda$,

$$
D=\tfrac12,\quad N=S,\quad
g_{\tau\tau}=-1,\quad b_{\tilde\tau\tilde\tau}=-\frac{1/2+j}{t+j}.
$$

The ordinary clock has lost all dependence on the source at this point. The other norm still depends on $t$ and $j$. The whole metric equals its midpoint value here. Its **derivatives** retain information.

$$
D_\alpha=\cos2\sigma(\sin2\alpha-2(2\lambda-1)\cos2\alpha\sin\sigma),\qquad
D_\sigma\big|_{\pi/4}=\cos2\alpha+\sqrt2\,(2\lambda-1)\sin2\alpha.
$$

In particular $D_\alpha=0$ at the quarter turn. At $\alpha_*=\tfrac12(\pi-\arctan[1/(\sqrt2(2\lambda-1))])$ both first derivatives vanish there. Even then $\partial_\sigma S=1$. A flat slope of $D$ alone does not give a stationary geodesic.

### Release a stationary clock

For the Killing vector $K=\partial_\tau$, a geodesic launched with velocity $K$ at 45° starts with coordinate acceleration $\tfrac12\operatorname{grad}(g_{\tau\tau})$ in this chart. Only the radial derivative of the norm survives there. Since $g^{\sigma\sigma}=V/S$,

$$
\left.\ddot\sigma\right|_{45^\circ}=
\frac{V}{2S^2}\left(1-\cos2\alpha-\sqrt2\,(2\lambda-1)\sin2\alpha\right).
$$

For $0<\alpha<\pi/2$ the sign changes at

$$
\boxed{\tan\alpha_{\mathrm{rest}}=\sqrt2\,(2\lambda-1).}
$$

Below that angle the released clock initially moves toward smaller $\sigma$. Above it the sign reverses. At equality the full gradient of $K^2$ vanishes. The entire stationary Killing orbit there is an **exact geodesic of the paired metric**, since the coefficients are independent of $\tau$. The same is true on the reflected surface. This is a local geometric statement. Stability, accessibility from a source exterior, and the physical meaning of such large charge require separate tests.

For $\lambda=1$, the rest angle is $54.736^\circ$ while the flat-$D$ angle is $72.368^\circ$. The reason becomes transparent on subtracting the background clock rate,

$$
\frac NS-1=\frac{\cos2\sigma}{S}\left(\sin^2\alpha-(2\lambda-1)\sin2\alpha\sin\sigma\right).
$$

The universal crossing at 45° meets a second crossing there exactly at the rest setting. Near 45° both factors then reverse sign together, so the clock rate touches its background value and turns back.

### Other landmarks

| Radial angle | What changes in the paired geometry |
|---|---|
| $\arcsin(1/\sqrt6)\simeq24.1^\circ$ | The complementary signed coefficient reaches its positive maximum on the near half. |
| $45^\circ$ | The coefficient crosses zero. The shared $D$ is independent of $\alpha$. |
| $\arcsin(3/\sqrt{10})\simeq71.6^\circ$ | The radial curvature forcing $J_\sigma$ changes sign. |
| $90^\circ$ | $D_\sigma=S_\sigma=0$. The complementary coefficient is $-(2\lambda-1)$. A varying source can still matter. |
| $135^\circ$ | The clock value repeats and the radial slope reverses. The full partner identification on the selected leaf includes the angular antipode. |

Here $m=(2\lambda-1)\sin2\alpha/2$ and $J_\sigma=2m\sin\sigma(9-10\sin^2\sigma)$. At 45° the scalar curvature shift from $\lambda=1/2$ is $-4\sqrt2\,m/S$ for both the full and ordinary frozen metrics. Their absolute values generally differ. The full scalar also contains

$$
\mathcal R_{\mathrm{mixed}}=\frac{1}{2U}
\left(\frac{\sinh^2 2\eta}{T}-\frac{\sinh^2 2y}{S}\right).
$$

The mixed component $\operatorname{Ric}_{y\eta}=\sinh(2y)\sinh(2\eta)/(2U^2)$ can survive even on the rest orbit. Neither cancellation erases the angular geometry.

## 4. Let all eight coordinates move

The paired metric supplies a precise candidate for free motion. Use its affine geodesic Hamiltonian $H=\mathbb G^{AB}p_Ap_B/2$, where $p$ is the metric dual of the velocity. Put

$$
L=p_\varphi-hp_\tau,\qquad
\tilde L=p_{\tilde\varphi}-jp_{\tilde\tau}.
$$

In the advanced coordinates of the [metric reference](Doubled-Leaf-Metric.html#line) the inverse gives

$$
\begin{aligned}
2H={}&2p_\sigma(p_\tau+L/S)
+\frac{Vp_\sigma^2+Up_y^2+L^2/U}{S}\\
&+2p_\alpha(p_{\tilde\tau}+\tilde L/T)
+\frac{Np_\alpha^2-Up_\eta^2-\tilde L^2/U}{T}.
\end{aligned}
$$

Use $\dot q^A=\partial H/\partial p_A$ and $\dot p_A=-\partial H/\partial q^A$. This is a closed system for arbitrary initial data on a regular patch. The four translation momenta and $H$ are conserved. The two lines of the formula can vary separately. Both contain $D$ and $U$, with opposite angular signs. In the other open chamber exchange the rows and profile prescription.

### An exact path through the plot

In these coordinates the metric vanishes on the plane spanned by $\partial_\sigma,\partial_\alpha$. Its two radial columns are $k=d\tau+h\,d\varphi$ and $\tilde k=d\tilde\tau+j\,d\tilde\varphi$. Neither depends on either radial angle. Thus every Christoffel symbol with two lower radial indices vanishes. The paths

$$
\sigma=\sigma_0+A z,\qquad \alpha=\alpha_0+B z
$$

with all six other coordinates constant are exact affine null geodesics on regular patches. In particular the slider scan at fixed source traces one such curve. It passes the quarter turn with constant coordinate slope even though curvature changes along it. Null in signature $(4,4)$ has no automatic interpretation as an observed photon.

The [six-dimensional transverse calculation](Celestial-767.html#optics) gives the exact Jacobi response for the fixed-source principal ray, including the complementary shear. The [conditioned null launch](Celestial-767.html#hold) shows how the motion changes when the source is progressively held.

### Can an initially frozen source stay frozen?

Start with all four complementary momenta zero. The block structure makes all complementary velocities zero at that instant. Hamilton's equations then give

$$
\dot p_\alpha=-\frac{D_\alpha p_\sigma^2}{2S},\qquad
\dot p_\eta=-\frac{\sinh2\eta}{2S}
\left(p_\sigma^2+p_y^2-\frac{L^2}{U^2}\right).
$$

At 45° the first response vanishes for every such launch. The second depends on **how the event moves**. Two unit negative-norm examples at the same point illustrate this.

- The stationary clock has $p_\sigma=1$, $p_y=0$, $L=-U$. Both responses vanish initially. Only at the rest tuning does the clock remain stationary on the charged branch.
- Choose $p_\sigma=1$, $p_y=L=0$, $p_\tau=-(1+V/S)/2$. This also has $2H=-1$. Now $\dot p_\eta=-\sinh(2\eta)/(2S)$, so $\ddot\eta=U\sinh(2\eta)/(2ST)$. With positive $\eta$ the spin coordinate starts increasing.

The second example proves that the fixed-source slice is generally **not totally geodesic**. A particle constrained to the selected spacetime follows its intrinsic geodesics. An unconstrained paired geodesic with the same initial tangent can leave it. In particular $\dot p_\eta$ is a canonical momentum derivative, not a measured force on an astrophysical source.

## 5. What an ordinary observer measures

For a separate benchmark take the neutral spherical limit **after selection** with $m$ held fixed. This entails a limiting source family. Simply setting $y=\eta=0$ in the paired chart would hit $U=0$. In units of $\ell$ the analytic line element is

$$
ds^2=-f\,dt^2+\frac{d\sigma^2}{f}+\sin^2\sigma\,d\Omega^2,
\qquad f=1-2m/x+4mx,\quad x=\sin\sigma.
$$

The areal radius is $\ell x$ and the near-side gnomonic radius is $\ell\tan\sigma$. The linear correction to the lapse leaves a curvature factor $1/(1-x^2)$ in the radial metric when using $x$.

For a massive geodesic with conserved energy $E$ and angular momentum $l$, proper-time motion satisfies

$$
\dot\sigma^2+f(1+l^2/x^2)=E^2.
$$

A radial release from rest has $\ddot\sigma=-m\cos\sigma(1/x^2+2)$. At 45° the rate $\sqrt f=1$ and $\ddot\sigma=-2\sqrt2\,m$. A radial trajectory with $E=1$ reaches its outer turning point there. To pass through 90° requires $E^2>1+2m$ for radial motion from the near side. Equality approaches the maximum asymptotically.

### Where the orbital dip moves

Setting the radial derivative of the effective potential to zero gives the squared circular speed measured by a static observer away from the equator,

$$
v^2=\frac{x f_x}{2f}=\frac{m(1+2x^2)}{x-2m+4mx^2}.
$$

Require $f>0$ and $0<v^2<1$. Existence is distinct from stability, which requires a local minimum of the effective potential at fixed $l$. At first order the speed squared is $m(1/x+2x)$ with its minimum at 45°. Exactly, the derivative has the sign of $2x^2-16mx-1$ for $m>0$. The interior minimum occurs at

$$
x_{\min}=4m+\sqrt{16m^2+1/2},\qquad 0<m<1/16.
$$

It reaches the equator at $m=1/16$. At 90° both radial derivatives vanish and the geodesic condition no longer selects a unique speed. The continued family has $v^2\to3m/(1+2m)$.

| Angle at $m=0.02$ | Clock rate | Radial release $\ddot\sigma$ | Circular $v^2$ |
|---|---|---|---|
| 30° | 0.97980 | −0.10392 | 0.06250 |
| 45° | 1.00000 | −0.05657 | 0.05657 |
| 52.34° | 1.00638 | −0.04394 | 0.05621 |
| 90° | 1.01980 | 0 | 0.05769 (limit) |
| 135° | 1.00000 | +0.05657 | 0.05657 |

The equator is an unstable radial equilibrium for a particle at rest. A tiny displacement sends it toward the nearer pole on the cover. The poles represent a single source under the projective identification.

## 6. What the model decides

### Does conditioning already identify antipodes?

**The translation quotient leaves the partners distinct.** On the fixed-source surface $C_{Y_0}$, write a point locally as $(p,z)$, with $p$ the ordinary event in circular coordinates and $z$ the two complementary translation labels. Let $H$ denote the group of those translations. Its orbits keep $p$ fixed. The two maps are

$$
C_{Y_0}\ \xrightarrow{\ q\ }\ \mathcal R_{Y_0}\
\xrightarrow{\ \pi\ }\ \mathcal B_{Y_0},\qquad
(p,z)\longmapsto p\longmapsto\{p,Ap\}.
$$

For example, every point in the first fiber over a 45° event still has $\sigma=45^\circ$. Its partner has $\sigma=135^\circ$, $\theta'=\pi-\theta$, and $\phi'=\phi+\pi$ at the same circular time. Even at 90° the angular antipode remains distinct. The first fiber is one translation orbit. The composite fiber contains **two**. A discrete free identification keeps the dimension four.

**One quotient can encode both rules.** On a regular product patch and its partner, lift $A$ by $\widehat A(p,z)=(Ap,z)$. This commutes with $H$, giving

$$
\mathcal B_{Y_0}\simeq C_{Y_0}/(H\times\langle\widehat A\rangle).
$$

This describes the event equivalence relation and descent of the ordinary block. It adds a discrete generator. It establishes no global isometry of the full varying-source metric. In advanced coordinates the lift must carry the time and azimuth shifts.

**What fixes the pair.** [Law I(a)](Foundations-P1.html#law) takes the complex line $[Z]$ as the gravitational identity. The bilinear normalization $(cZ)\cdot(cZ)=\ell^2$ leaves precisely $c=\pm1$ for normalized $Z$. On the round background $J^2=-I$, so $e^{\pi J}=-I$ realizes this sign change. Quotienting the entire continuous $J$ rotation would identify intermediate points too. The source translations alone do not implement the sign change.

The analytic profile makes the partner map an isometry of the selected metric. A symmetry allows identification. Law I(a) supplies the physical decision to identify, while Law I(b) requires the complete stress to respect it. Row exchange has a different role and changes the chamber.

### Scope of the dynamics

The shared coefficient, the clock experiment and the geodesic equations are geometric results for the analytic P1 extension. The two-cap profile agrees wherever it has an open analytic belt. At $U=0$ the chart can have divergent curvature and the two chamber formulas need not join. No crossing rule is assumed.

Law I assigns the field equations to the selected quotient with its [complete source](Mass-Descent.html#moments). The analytic example has a near-horizon energy-condition issue. A moving-source interpretation still needs a physical action or constraint explaining which paired paths are realized, how clocks are read, and when source parameters may vary. The two launches in §4 give a concrete test for such a proposal.

[Symbolic checks](checks/leaf_motion.py) · [Full curvature calculation](Doubled-Leaf-Metric.html#curvature) · [Walkthrough](Walkthrough.html)

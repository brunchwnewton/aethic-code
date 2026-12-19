# The eight-dimensional metric in P1

*Projective Gravity · P1.0 · Paired geometry and the selected gravitational base*

The P1 metric pairs an event with a source. Both can vary. Each row contributes four real coordinates, and both metric blocks share one radial coefficient $D$. Law I acts on the four-dimensional representation obtained by fixing the source.

In the [spotlight interpretation](Spotlight-Holonomy.html), this entire coupled metric belongs to one localization together with its blown-up inertial background. The local exchange acts inside that description. Comparing the exchange at different localizations requires an additional rule.

**Weight convention · Entry 782.** The index on $\mathbb G_\lambda$ is the weight of $\mathbb G_1$. The opposite signed reference is $\mathbb G_0$. Their midpoint $\mathbb G_{1/2}$ removes the mass contribution. The physical scale is $\ell^2=A\ell_\star^2$ with $A>0$. [Weight, scale and localization](Spindles-782.html#weights).

[The two metrics side by side](Cubic-785-787.html#what-are-the-two-reference-metrics) · [Clock experiment](Cubic-785-787.html#pair-lab) · [A cubic in the same frame](Cubic-785-787.html#frame)

**Related derivation** · [Reading this same interval as a trace square](Inside-the-Cubic.html#start).

**Collective extension** · [Several masses in the radial entry](Projective-Sources.html#mass) gives a separate static, ordinary-row trial for comparing the one-source coframe.

## 1. Coordinates and roles

| Row | Coordinates | Ordinary interpretation |
|---|---|---|
| First | $(\tau,\sigma,y,\varphi)$ | Event, with $r=\ell\sigma$ and $\ell\sinh y=-a\cos\theta$ on the rotating leaf |
| Second | $(\tilde\tau,\alpha,\eta,\tilde\varphi)$ | Source, with $|Q|=\ell\sin\alpha$, $a=\ell\sinh\eta$, $M=\ell(2\lambda-1)\sin(2\alpha)/2$ on the primary branch |

Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. The chart has eight real dimensions. Before conditioning, $y$ and $\eta$ vary independently. With $\eta$ fixed, $y$ encodes the ordinary polar angle. Use physical angular coordinates to take the zero-spin limit on the leaf.

$$
\begin{gathered}
s=\sin^2\sigma,\quad t=\sin^2\alpha,\quad
h=\sinh^2y,\quad j=\sinh^2\eta,\\
S=s+h,\qquad T=t+j,\qquad U=j-h .
\end{gathered}
$$

Work on $S,T>0$ and $U\ne0$. The ordinary chamber is $U>0$. Under row exchange $E$, $S$ and $T$ swap, and $U$ reverses sign. In the chamber $U<0$ read the second row as the selected row.

## 2. Two blocks, one interval

Define $k=d\tau+h\,d\varphi$, $\tilde k=d\tilde\tau+j\,d\tilde\varphi$. The next section specifies $D$. Set $N=D+h$ and $V=D+j$.

$$
\boxed{\frac{ds^2}{\ell^2}=\mathbb G_\lambda=\mathbb G[D]=g+b}
$$

$$
g=2k\,d\sigma-\frac{V}{S}k^2+
 S\left[\frac{dy^2}{U}
 +U\left(d\varphi-\frac{k}{S}\right)^2\right],
$$

$$
b=2\tilde k\,d\alpha-\frac{N}{T}\tilde k^2-
 T\left[\frac{d\eta^2}{U}
 +U\left(d\tilde\varphi-\frac{\tilde k}{T}\right)^2\right].
$$

The opposite sign is already included in $b$. Products of differentials are symmetric. Transform to circular coordinates **after fixing the source** to use the antipodal map of §4.

## 3. The radial coefficient

With $\lambda=\cosh^2(\xi/2)$, choose a profile $P$ and use the following coefficient in $U>0$.

$$
\boxed{D_+=s+t-2st-(2\lambda-1)\sin2\alpha\,P(\sigma).}
$$

In $U<0$ use $D_-(\sigma,\alpha)=D_+(\alpha,\sigma)$, carrying the profile settings along with the exchange. The common value in the chosen chamber supplies **both** $N$ and $V$.

| Profile | $P(\sigma)$ for $U>0$ | Meaning |
|---|---|---|
| Analytic | $\sin\sigma\cos2\sigma$ | A smooth, even profile with the spherical weak-field plateau. |
| Two caps | $\sin\sigma\,[(1-H)\lvert\cos\sigma\rvert+H\cos2\sigma]$ | Two reflected source regions joined smoothly to the analytic equatorial belt. |

In the two-cap solution $H(\sin\sigma)$ rises smoothly from zero to one between fixed radii $x_0,x_1$. The absolute-value term vanishes throughout a neighborhood of the equator. Both profiles satisfy $P(\pi-\sigma)=P(\sigma)$.

[Law I](Foundations-P1.html#law) permits both choices. Their stress requirements differ. The analytic example violates the tangential null energy condition near its neutral horizon. See [the two exterior solutions](Mass-Descent.html#profiles) for the conditions and limits of each.

## 4. The selected spacetime

On $U>0$ freeze $\alpha,\eta$ and quotient the two complementary translations. Let $q^2=t$, $a_*^2=j$, $m=(2\lambda-1)\sin2\alpha/2$. The radial coefficient of the selected metric is exactly

$$
V=\sin^2\sigma+a_*^2+q^2\cos2\sigma-2mP(\sigma).
$$

This is the dimensionless $\Delta$ of [the rotating derivation](Mass-Descent.html#rotating), with $w=-2mP$. For either P1 example $V(\pi-\sigma)=V(\sigma)$. In physical circular coordinates the partner map fixes the circular time, sends $(\sigma,\theta)$ to $(\pi-\sigma,\pi-\theta)$ and adds $\pi$ to the azimuth. The metric descends. The aligned electromagnetic field reverses sign and its stress descends.

**What does the other row see?** Keep $U>0$ and instead hold the first row fixed. Rewriting the same $D_+$ gives

$$
D_+=t+s\cos2\alpha-\tilde m_{\mathrm{eff}}\sin2\alpha,\qquad
\tilde m_{\mathrm{eff}}=(2\lambda-1) P(\sigma).
$$

At fixed profile settings the complementary row has a **signed mass coefficient**. In the analytic example the coefficient vanishes at $\sigma=\pi/4$ and is negative at the equator. This is a coefficient in a continued metric. It does not establish a negative physical mass. Exchanging the **whole configuration** also changes chamber and gives the P1 profile on the newly selected row.

Under [Law I(a)](Foundations-P1.html#law) the partners represent the same complex line. The map implements the sign exchange on the selected representation. A global line construction from the full interacting metric remains open. Exchanging rows acts on the entire configuration. P1 uses one gravitational action on the quotient and leaves the eight-dimensional extension open to further constraints.

## 5. Coupling between the rows

For the dimensionless tensor, the determinant is $S^2T^2$ and the signature is $(4,4)$. The time norms and inverse radial entries are

$$
g_{\tau\tau}=-N/S,\quad b_{\tilde\tau\tilde\tau}=-V/T,\qquad
g^{\sigma\sigma}=V/S,\quad b^{\alpha\alpha}=N/T .
$$

At $V=0$ the ordinary radial root coincides with the complementary stationary limit. A frozen Killing horizon need not be a null hypersurface in eight dimensions.

### Mixed curvature

The fixed-coordinate radial vectors span a totally null plane for the metric. On this plane the Ricci tensor has matrix $2I_2$ in the $(\partial_\sigma,\partial_\alpha)$ basis. There is also a generically nonzero mixed curvature component,

$$
\operatorname{Ric}_{y\eta}=\frac{\sinh2y\,\sinh2\eta}{2U^2}.
$$

Thus the two rows are coupled even though the metric has no mixed entries.

## 6. Scalar curvature

Hold $\lambda$ and any transition settings fixed. Write

$$
J_\sigma=\partial_\sigma^2 D+4D-2,\qquad
J_\alpha=\partial_\alpha^2 D+4D-2.
$$

The dimensionless scalar is

$$
\boxed{
\mathcal R_8=
\frac{6N-J_\sigma}{S}+\frac{6V-J_\alpha}{T}
+\frac{1}{2U}\left(\frac{\sinh^2 2\eta}{T}
-\frac{\sinh^2 2y}{S}\right).
}
$$

For the physical metric multiply by $\ell^{-2}$. In $U>0$, $J_\alpha=0$ for the stated profiles, whereas $J_\sigma=w''+4w$ is precisely the forcing from the four-dimensional mass integral. The roles exchange for $U<0$.

The first two terms are the scalar curvatures of the two frozen blocks. The last term measures how each block’s angular geometry varies across the other.

### Limits of the chart

At $U\to0$ with $h,j\to h_0>0$ the last term still generally diverges. The one-sided radial coefficients can disagree as well. At $\sigma=\pi/4$, $\alpha=\pi/6$, the analytic profile gives $D_+=1/2$ and $D_-=1/2-(2\lambda-1)/4$. Exchange relates distinct points in opposite chambers. It gives no smooth joining at the same point.

At $y,\eta\to0$ inside $U>0$ with $h/j=\cos^2\theta<1$ and $s,t>0$, the new radial terms have a common limit for every such direction. Subtracting the equatorial path therefore still gives $2\cot^2\theta\,(1/t-1/s)$, as in [observation 001](Projective-Gravity-Observations.html#obs1). The smooth spherical limit is a property of the selected four-dimensional metric.

[Verification script](checks/doubled_p1.py) · Direct differentiation at sample points in both chambers checks the determinant, inverse entries, mixed Ricci component, scalar curvature and row exchange.

## 7. Two reference weights and one scale

Hold the eight coordinates and profile settings fixed, including any cap radii. In $U>0$ put $C_P=\sin(2\alpha)P(\sigma)$. In $U<0$ exchange $\alpha$ and $\sigma$. Write

$$
\kappa=\frac{k}{\sqrt S},\qquad
\tilde\kappa=\frac{\tilde k}{\sqrt T},\qquad
\mathcal K^2=\kappa^2+\tilde\kappa^2 .
$$

The symmetric squares are taken in the shared advanced chart. Both $N$ and $V$ have slope $-2C_P$ in the new weight. Thus

$$
\mathbb G_\lambda=\mathbb G_{\lambda_0}
+2(\lambda-\lambda_0) C_P\,\mathcal K^2 .
$$

### The signed reference pair

**Step 2 supplies both modes.** $\mathbb G_+$ and $\mathbb G_-$ are two signed readings available within one opening, much as two lanes can describe a single celestial object. Each is a full tensor on the same spotlight. The signs label neither separate spacetimes nor the ordinary and ortho rows. **Step 3 selects the combination** through [joint inward conditioning](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes) across the participating centrades. The precise stationary rule is under investigation.

$$
\boxed{\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0},
\qquad
\lambda=\cosh^2(\xi/2),\quad 1-\lambda=-\sinh^2(\xi/2).
$$

$$
\mathbb G_{1/2}=\tfrac12(\mathbb G_1+\mathbb G_0),\qquad
\mathbb G_\lambda=\mathbb G_{1/2}+(2\lambda-1)C_P\,\mathcal K^2.
$$

| Reference | Meaning at fixed source angles |
|---|---|
| $\mathbb G_1$ | Positive unit mass coefficient, the primary endpoint |
| $\mathbb G_0$ | Negative unit mass coefficient, an algebraic continuation |
| $\mathbb G_{1/2}$ | Zero mass coefficient. Charge and angular coupling can remain |
| $\bar{\mathbb G}$ | Paired background with both gravitational profiles removed |

The primary branch has $\lambda\ge1$. The coefficients sum to one and their difference is $2\lambda-1=\cosh\xi$. Above one they describe signed extrapolation. The normalized family has one weight. In

$$
ds^2=\ell_\star^2 A\,\mathbb G_\lambda,\qquad
A=c_1+c_0>0,\qquad\lambda=c_1/A,
$$

the unnormalized coefficients are $c_1=A\lambda$ and $c_0=A(1-\lambda)$. A constant $A$ changes the radius relative to a fixed external standard. If $\ell$ is already free this is the same scale freedom. Varying the scale or weight over physical spacetime requires new derivative terms. Taking $Q\to0$ at fixed positive $M$ changes the source angle and takes $\lambda\to\infty$ on the ordinary charged branch.

When the comparison is about sign, use $\mathbb G_+\equiv\mathbb G_1$ and $\mathbb G_-\equiv\mathbb G_0$. Reference exchange acts by $\lambda\mapsto1-\lambda$. It fixes the midpoint and sends the contrast $\varpi=2\lambda-1$ to $-\varpi$. This [reflection of the family](Spindles-782.html#does-the-minus-sign-correspond-to-an-actual-reflection) also has a realization on the extended source chart. It is distinct from the antipodal identification of Law I.

$$
\mathbb G_\lambda=\lambda\mathbb G_++(1-\lambda)\mathbb G_-
=\tfrac12(\mathbb G_++\mathbb G_-)+\tfrac{\varpi}{2}(\mathbb G_+-\mathbb G_-).
$$

### Pauli doublet

In the eigenbasis of the exchange matrix $\sigma_x$, let $|\pm x\rangle=(1,\pm1)^T/\sqrt2$. The two-component one-form is

$$
\boldsymbol{\mathcal K}=\kappa|+x\rangle+\tilde\kappa|-x\rangle
=\frac1{\sqrt2}\begin{pmatrix}\kappa+\tilde\kappa\\ \kappa-\tilde\kappa\end{pmatrix}.
$$

Contracting only the internal index gives $\langle\boldsymbol{\mathcal K},\boldsymbol{\mathcal K}\rangle=\mathcal K^2$. The projectors $(I\pm\sigma_x)/2$ select the two channels. In the displayed column basis $\sigma_z$ exchanges their coefficients. The full row exchange also transports the coordinates and chamber.

$$
\mathbb G_\lambda=\mathbb G_1
+2\mathcal H\langle\boldsymbol{\mathcal K},\boldsymbol{\mathcal K}\rangle,\qquad
\mathcal H=(\lambda-1)\,C_P .
$$

## 8. The quarter-turn surface

For the analytic profile in $U>0$, $P(\sigma)=\tfrac12(\sin3\sigma-\sin\sigma)$. The two harmonics cancel at $\sigma=\pi/4$. At that surface, in the same advanced chart, $\mathbb G_\lambda=\mathbb G_{1/2}$ pointwise for all couplings. The complementary signed coefficient in §4 vanishes too.

Curvature probes derivatives across the surface. At fixed source with $m=(2\lambda-1)\sin(2\alpha)/2$,

$$
w=-2m\sin\sigma\cos2\sigma,\qquad
J_\sigma=w''+4w=2m\sin\sigma(9-10\sin^2\sigma).
$$

Thus $J_\sigma(\pi/4)=4\sqrt2\,m$. The algebraic terms in §6 agree there, and $J_\alpha=0$. In unit-radius conventions, with each difference taken relative to $\lambda=1/2$,

$$
\left.\Delta\mathcal R_8\right|_{\pi/4}
=\left.\Delta\mathcal R_4\right|_{\pi/4}
=-\frac{4\sqrt2\,m}{S}.
$$

The neutral spherical weak-field speed also reaches its minimum at this angle, where the gnomonic radius equals $\ell$. This is a coincidence in the analytic model. The exact relativistic minimum can move. The two-cap example inherits the local calculation if the angle lies in its analytic belt.

## 9. Which Einstein equations hold?

Let $\iota$ select a fixed-source representative and let $\pi$ identify the antipodal partners. The lifted four-dimensional metric is $\iota^*\mathbb G=\pi^*g_{\mathcal B}$ in leaf units. The two maps have different effects on curvature.

- **Source selection.** Compute the intrinsic connection of the selected metric. Generally $\operatorname{Ric}[\iota^*\mathbb G]\ne\iota^*\operatorname{Ric}[\mathbb G]$ because the ambient connection also differentiates across source directions.
- **Partner identification.** On a regular free isometric quotient, $\pi$ is a local isometry. The local field equations pass to the base when the complete stress descends.

In particular $\mathcal R_8=\mathcal R_4+\widetilde{\mathcal R}_4+\mathcal R_{\mathrm{mixed}}$ in §6. The last term belongs to the geometry of varying both rows. A divergent ambient term need not appear in a regular frozen polar chart.

With $G=c=1$ and physical lengths restored, P1 uses

$$
G^{(4)}_{ab}+\ell^{-2}g_{ab}=
8\pi(T^{\mathrm{EM}}_{ab}+T^{\mathrm{medium}}_{ab}+T^{\mathrm{extra}}_{ab}).
$$

For the rotating family the equations hold on regular exterior patches with the [calculated source](Mass-Descent.html#moments). The aligned Maxwell field obeys the source-free exterior equations. Its stress is invariant under the partner map even though the field changes sign. The [local material action](Mass-Descent.html#action) realizes the prescribed stress. A stable microscopic theory predicting it remains open. Law I places the Einstein–Hilbert term on the selected base. An independent eight-dimensional Einstein equation would require additional dynamics.

[Check the coupling and curvature identities](checks/coupling.py) · [Check the rotating field equations](checks/rotating_descent.py)

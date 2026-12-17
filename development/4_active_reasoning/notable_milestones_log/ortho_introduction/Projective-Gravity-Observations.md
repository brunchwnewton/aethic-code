# Projective Gravity · Research observations

Canonical record of observations across the program. Each entry has a stable number and separates established calculations from proposed interpretations.

## 001 · The polar angle as a projective ratio at zero spin

*17 December 2026 · Doubled leaf*

**Observation.** The Kerr–Newman polar angle is encoded by the direction of a pair of displacements. Their common scale can go to zero while their ratio stays fixed.

Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. On the ordinary rotating leaf, define $u=\sinh y$ and $v=\sinh\eta$. The coordinate dictionary gives

$$
v=\frac{a}{\ell},\qquad u=-v\cos\theta.
$$

Thus for $a\ne0$ the exact projective relation is

$$
\boxed{[u:v]=[-\cos\theta:1].}
$$

The signed spin parameter sets the scale through $v$. Reversing $a$ at fixed $\theta$ reverses both displacements and leaves the projective point unchanged. The ratio alone therefore cannot recover the spin sign.

**What survives at zero spin.** At fixed $\ell$ and $\theta$, both imaginary parts tend to zero as $a\to0$. The equator approaches along $u=0$, while $\theta=\pi/3$ approaches along $u=-v/2$. Both paths reach the same coordinate pair $(0,0)$, yet their limiting ratios differ. The ratio is undefined at the origin itself. The simpler expression $-y/\eta$ recovers $\cos\theta$ only in the limit, in general.

On each fixed-source leaf, $d\eta=0$ and $U=v^2-u^2$. Away from the axis,

$$
\frac{dy^2}{U}=\frac{d\theta^2}{\cosh^2 y}
\longrightarrow d\theta^2.
$$

This explains how a finite polar line element survives the collapse of the $y$ coordinate.

**Full-space check.** In eight dimensions $y$ and $\eta$ vary independently. Compare paths at the same $\eta$, holding $\sigma,\alpha,\lambda$ fixed. For $\sin\sigma\sin\alpha\ne0$ and $0<\theta<\pi$, the dimensionless scalar curvature obeys

$$
\lim_{\eta\to0}
\left[\mathcal R_8(\theta)-\mathcal R_8(\pi/2)\right]
=2\cot^2\theta\,(\csc^2\alpha-\csc^2\sigma).
$$

Substituting $h=v^2\cos^2\theta$ and $j=v^2$ into the scalar formula in *Doubled-Leaf.md*, §3, gives this difference. The curvature generically distinguishes approaches with different $|\cos\theta|$, though it cannot distinguish the two hemispheres.

**Open interpretation.** A real projective blow-up would retain the limiting directions $[u:v]$ over the origin. The ordinary patch $U>0$ selects $|u/v|<1$. Whether the complete metric admits a smooth extension on a space that retains these directions remains open.

*Sources in the companion folder* · [Coordinate dictionary](Leaf-Reductions.md) · [Eight-dimensional scalar curvature, §3](Doubled-Leaf.md) · [Full-space interpretation, §1](What-the-Full-Space-Is.md)

## 002 · Which variables can gravity forget?

*17 December 2026 · Entry 746 · Conditional quotient*

**Construction.** At fixed $(\alpha,\eta)$ the ordinary metric is invariant under shifts of $(\tilde\tau,\tilde\varphi)$ and annihilates those vertical directions. It descends to the four-dimensional orbit space. Freezing both translation labels gives a representative with the same induced metric. Changing $\eta$ generally changes the ordinary polar coefficient $S/U$, so sources cannot all be identified this way.

**Status.** The earlier Hopf and meridian quotients and the new restriction followed by a quotient both yield four dimensions. A derivation of the former fiber measure and matter source from the latter remains open. See [Walkthrough §§2–3](Walkthrough.html#base) and [Law I](Law-I.md).

## 003 · The sign that selects the complementary background

*17 December 2026 · Entry 746 · Frozen real sections*

**Calculation.** For $j>h>0$, exchanging the frozen readings changes the sign of the transverse squared radius through the factor $j-h$. An imaginary transverse pair realizes the exchanged embedding on the same complex quadric. In a common $(-+++)$ convention the ordinary background has an extra timelike direction over $S^3$. The complementary background has an extra spacelike direction over a locally $\mathrm{AdS}_3$ section.

**Scope.** These are profile-free pullbacks at fixed opposite coordinates. For example, the ordinary clock obeys $d\Theta=\sinh(2\eta)\,d\eta\wedge d\varphi$ when the opposite spin varies. A global product decomposition or derivation of the full metric from the old quadric would require a separate argument. See [Walkthrough §§4–6](Walkthrough.html#sphere) and [the explicit embeddings](What-the-Full-Space-Is.md).

## 004 · A discrete test for Law I

*17 December 2026 · Proposed reduction of the meridian requirement*

On the round representation the central sign change sends $Z_{\mathrm{sel}}(u,n)$ to $Z_{\mathrm{sel}}(u,-n)$ at fixed $u$. The gnomonic vector is already invariant. Quotienting by this pair after source selection realizes the original twin condition without a continuous fiber.

With the earlier $(\Delta+3)$ response law, parity eliminates the radial $\cos\chi$ mode. The normalized point source gives $v^2\to3GM/\ell$. The same parity with a different equation can give $4GM/(\pi\ell)$. The present neutral static lapse has an odd mass term under the round antipode. A global massive replacement and a source prescription are still needed. See [Walkthrough §8](Walkthrough.html#twins).

## 005 · Exchanging a selected world

*17 December 2026 · Exact metric symmetry and proposed use*

Exchanging rows maps the ordinary quotient in $U>0$ to its complementary counterpart in $U<0$. Selecting the row with a round frozen section commutes with this exchange. This admits a trial prescription using one conditional gravity action. Treating the exchange as gauge requires the matter, boundary data and observations to transform consistently. Two independently varied metrics would define a different theory. The origin of any observer selection remains open. See [Walkthrough §9](Walkthrough.html#exchange) and [symbolic checks](checks/projective_base.py).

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

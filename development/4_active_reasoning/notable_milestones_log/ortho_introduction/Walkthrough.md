# Projective Gravity · The doubled leaf

*Canonical walkthrough · 17 December 2026 · Entry 746*

**Where did the old complex sphere go?** It supplies a common construction for the two four-dimensional backgrounds. The doubled metric goes one step further. It lets the coordinates that specify one world vary as part of the other world. That makes the eight-dimensional space upstream of a *chosen spacetime*. Whether it also generates the earlier canonical space and its matter fibers is an open question.

There are two ways to take the construction apart. To see **where gravity acts**, keep the body's field and choose a source. To see **where the geometry comes from**, remove the gravitational profiles and examine one frozen background at a time.

## 1. What a point specifies

In the ordinary reading, a point records both an event and the source relative to which you describe it. The roles can be exchanged.

| Reading | Complex angle | Other real coordinates |
|---|---|---|
| Ordinary event | $X=\sigma+iy$ | $\tau,\varphi$ |
| Complementary reading | $Y=\alpha+i\eta$ | $\tilde\tau,\tilde\varphi$ |

Each row carries four real numbers. The full metric has signature $(4,4)$. Its two blocks are orthogonal in this chart, but each block's coefficients depend on the other row. Packaging the eight numbers into four complex pairs would still leave the question of which complex structure the metric selects.

For a Kerr–Newman reader, the dictionary on the charged branch $0<\alpha<\pi/2$ is

$$
r=\ell\sigma,\qquad \ell\sinh y=-a\cos\theta,
$$

$$
|Q|=\ell\sin\alpha,\qquad a=\ell\sinh\eta,\qquad
M=\tfrac12\ell\lambda\sin(2\alpha).
$$

Here $\ell$ is the background radius and $\lambda=\cosh\xi$ on the primary branch. The Maxwell orientation supplies the charge sign. At fixed $\ell,\lambda$, choosing the two source angles fixes all three displayed body parameters, with a constraint between mass and charge.

**Try changing just one coordinate.** Shift $\tilde\tau$ and the ordinary metric stays the same. Change $\eta$ and you change the spin. Already we can see why the four complementary coordinates play two different roles in the reduction.

## 2. How one spacetime emerges

A quotient declares which descriptions count as the same point. A restriction chooses which descriptions enter the comparison in the first place. Here we need both.

1. **Choose the body, $8\to6$.** Fix $\alpha=\alpha_0$ and $\eta=\eta_0$. Keep the ordinary event and both complementary translation labels.
2. **Identify copies, $6\to4$.** Two remaining points represent the same ordinary event when they agree on $(\tau,\sigma,y,\varphi)$, regardless of their complementary time and azimuth. Locally the base is

$$
\mathcal B_{Y_0}=
\{\alpha=\alpha_0,\ \eta=\eta_0\}/
\langle\partial_{\tilde\tau},\partial_{\tilde\varphi}\rangle .
$$

Why does a metric descend? The ordinary block has no differentials along the two discarded directions, and its coefficients are constant along them. Choose any fixed pair of translation labels as representatives and pull back the full metric. Every such choice gives the same $\ell^2g_{Y_0}$. The six-dimensional restricted tensor still has a vertical part. Only its ordinary block descends directly.

For a concrete test, take a small polar step. Write $h=\sinh^2y$, $j=\sinh^2\eta$, $U=j-h$ and $S=\sin^2\sigma+h$. Its squared length is

$$
dL^2=\ell^2\frac{S}{j-h}\,dy^2.
$$

Sliding along a complementary translation leaves the ruler unchanged. Changing $\eta$ generally changes its reading for the same coordinate step. Identifying every source would leave the base with conflicting answers for the length of that step. Quotienting all four time and azimuth symmetries would instead erase ordinary time and azimuth.

**What survives** is the four-dimensional gravitational field, including the body's deformation. The round spatial sphere appears in a further background calculation.

## 3. How this differs from the earlier Law I

In the v45.6 foundations, the canonical six-dimensional space $E^6$ first loses the Hopf circle to give the five-dimensional middle space $\mathcal M^5$. Each meridian of that middle space then counts as one gravitational event. Matter can vary around the meridian. Its contribution to the base source comes from the whole fiber. A separate representational bisection samples two crossings for the matter and light readout.

| Question | Earlier construction | Doubled leaf |
|---|---|---|
| How do we reach four dimensions? | Two successive circle quotients, $6\to5\to4$ | Fix two angles, then quotient two translations, $8\to6\to4$ |
| What is identified at the last step? | A whole meridian | Complementary translation copies at a chosen source |
| How does matter upstairs gravitate? | Reduce the source over the meridian with the chosen measure | Specify how retained matter couples to the base metric and vary its action |

The common principle is that a variable can contribute stress without becoming a spacetime direction. In the current proposal the Einstein–Hilbert term lives on $\mathcal B_{Y_0}$, and

$$
T^{\mathrm{eff}}_{\mu\nu}=-\frac{2}{\sqrt{-g}}
\frac{\delta I_{\mathrm{m}}}{\delta g^{\mu\nu}} .
$$

This tells us where to look for the contribution. Deriving the old meridian average would require an explicit map of fibers, a measure and a matter coupling. In particular, the six coordinates left after fixing the body have no established identification with $E^6$.

## 4. How the complex sphere gives a four-dimensional background

Start with a different six-dimensional object, the complex quadric

$$
\mathcal Q_\ell=\{Z\in\mathbb C^4:Z\cdot Z=\ell^2\}.
$$

The dot product is bilinear, without complex conjugation. One complex equation leaves three complex dimensions. Write $Z=P+iW$ with $P,W$ real. Then

$$
P\cdot W=0,\qquad |P|^2=\ell^2+|W|^2.
$$

So $n=P/|P|$ lies on the unit three-sphere and $W$ can be any tangent vector there. Picture three coordinates to choose a point and three more to choose an arrow at that point.

The old selection chooses one line of arrows at each point. Let $J$ rotate the $(0,3)$ and $(1,2)$ planes separately by a quarter turn. The vector $Jn$ is tangent to the sphere. Keep its signed displacement $u$ free.

$$
Z_{\mathrm{sel}}=\ell(\cosh u\,n+i\sinh u\,Jn).
$$

Since $n$ and $Jn$ are orthogonal unit vectors, the complex square stays $\ell^2$. Taking the real part of the induced metric gives

$$
\operatorname{Re}(dZ_{\mathrm{sel}}\cdot dZ_{\mathrm{sel}})
=\ell^2(dn\cdot dn-du^2).
$$

That is a **selection inside the quadric**. The other tangent directions have been excluded. This operation has a different purpose from identifying meridians in Law I.

## 5. Why the complementary side is hyperbolic

Now return to the doubled metric. Freeze the opposite row and remove the Kerr–Schild profile of the row being examined. This isolates its background. Setting $\lambda=1$ generally leaves a field, so that substitution alone would miss the background.

Work in the ordinary chamber $U=j-h>0$ with $h>0$. In the ordinary embedding, the squared radius in the transverse $(1,2)$ plane is

$$
\rho^2=\frac{(j-h)(\sin^2\sigma+j)}{j(1+j)}>0.
$$

Exchange the two readings while examining the complementary block at that same point. Its corresponding expression is

$$
\tilde\rho^2=\frac{(h-j)(\sin^2\alpha+h)}{h(1+h)}<0.
$$

**This sign is the reason to use the complex sphere.** No real pair has a negative sum of squares. But the pair $(ir_1,ir_2)$ has exactly that property. Keep $n_0,n_3$ real and the very same unit equation now reads

$$
n_0^2+n_3^2-r_1^2-r_2^2=1.
$$

Picture the circle in the $(0,3)$ plane. On the round sphere, making the transverse radius larger **shrinks** this circle. On the complementary section, making the transverse radius larger **expands** it. Its radius goes from $1$ to $\sqrt{1+r_1^2+r_2^2}$ and has no upper bound.

Set the transverse radius to $\sinh\chi$ and the circle radius to $\cosh\chi$. Call their respective angles $\Phi$ and $\gamma$. With the complementary block's overall sign reversed to use $(-+++)$, the three-dimensional metric in units of $\ell^2$ is

$$
-\cosh^2\chi\,d\gamma^2+d\chi^2+\sinh^2\chi\,d\Phi^2.
$$

This is locally $\mathrm{AdS}_3$. At fixed $\chi,\Phi$, motion around the $(0,3)$ circle has negative squared interval. **The section itself already carries a time direction.** The local calculation leaves open whether that angle is globally unwrapped.

## 6. Where the fourth direction goes

The same $J$ preserves both sections because it rotates within each plane. The selection formula of §4 works again. The overall sign reversal on the complementary side turns $-du^2$ into $+du^2$. This accounts for the different roles of the fourth direction.

| Frozen background | Three-dimensional section | Extra direction |
|---|---|---|
| Ordinary | Round $S^3$, or $\mathrm{SU}(2)$ | Timelike |
| Complementary in $(-+++)$ convention | Locally $\mathrm{AdS}_3$, or $\mathrm{SU}(1,1)$ locally | Spacelike |

Both group descriptions sit inside $\mathrm{SL}(2,\mathbb C)$ under the unit-quadric matrix map. The ordinary background is locally a time line times a round sphere. The complementary background is locally a space line times a Lorentzian quadric.

**Why can't we simply multiply the two answers together?** The ordinary background clock gives a quick test:

$$
\Theta=d\tau-d\sigma+j\,d\varphi,\qquad
d\Theta=\sinh(2\eta)\,d\eta\wedge d\varphi .
$$

At fixed spin, $\Theta=d(\tau-\sigma+j\varphi)$ locally. Allow the source to vary and the extra term generally survives. Each frozen map used constants that become variables in the full geometry. The two maps establish a common origin for the backgrounds, while a global reconstruction of the coupled eight-dimensional metric from the quadric remains open.

## 7. What survives when spin vanishes

For $a\ne0$, the polar angle has a projective description

$$
[\sinh y:\sinh\eta]=[-\cos\theta:1].
$$

As $a\to0$ at fixed $\theta$, both components vanish. The ratio survives along the approach, although $[0:0]$ itself is undefined. On a fixed-source leaf, $dy^2/U=d\theta^2/\cosh^2y$. After the corresponding azimuth change the ordinary angular metric tends to $\ell^2\sin^2\sigma\,d\Omega_2^2$.

The static lapse is $1-2M/R+Q^2/R^2-Q^2/\ell^2$, with $R=\ell\tan\sigma$. Taking $\ell\to\infty$ at fixed physical parameters gives Reissner–Nordström, or Schwarzschild in the neutral case. Keeping $M>0$ as $Q\to0$ requires a correlated limit of $\alpha$ and $\lambda$.

In the full metric, different ratios generally give different limiting scalar curvatures. Observation 001 records that calculation. Keeping directions over the origin is a candidate way to organize the limit. Smooth extension of the full metric remains an open problem.

## 8. Where to go next

The main unresolved question is **what selects a world**. A fixed source gives a precise one-body test. A dynamical source, a shared many-body spacetime and a derivation of the old matter average each require additional input.

| To investigate | Open in this folder |
|---|---|
| Metric, clocks and coordinates | [Doubled leaf](Doubled-Leaf-Metric.html) and [full-space derivation](What-the-Full-Space-Is.md) |
| Source parameters, horizons and limits | [Leaf reductions](Leaf-Reductions.html) and [thresholds](Doubled-Leaf-Thresholds.html) |
| Which observables survive projection | [Horizon and tilt lab](Horizon-and-Tilt-Lab.html) |
| Action and conditional quotient | [Law I](Law-I.md) |
| Curvature and full source | [Angular obstruction](Doubled-Leaf.md) and [tensor calculation](Doubled-Leaf-Source.md) |
| Dated findings and open interpretations | [Research observations](Projective-Gravity-Observations.md) |

**Provenance.** The earlier quotient follows *Projective Gravity v45.6 — Foundations*, §0, supplied separately. The two background pullbacks and clock identity are checked in [leaf_time.py](checks/leaf_time.py). For the conventional hyperboloid and its covering space see [hep-th/0112188, Appendix B, equations 86–89](https://arxiv.org/pdf/hep-th/0112188#page=18).

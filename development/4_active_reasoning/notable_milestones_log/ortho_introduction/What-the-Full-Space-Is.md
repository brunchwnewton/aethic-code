# What is the full space?

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**A geometric reading of the doubled leaf · Projective Gravity · 16 December 2026**

Imagine standing at an event and recording two things. One reading says where you are relative to a body. The other says which body you are using to define that relationship. In the ordinary description you move and the second reading stays fixed. In the full space you can compare configurations in which **either reading changes**.

I would call this the **doubled leaf**. More precisely, it is a space of ordered pairs of local readings, with a metric that lets each member set the geometry of the other. It has a particularly close connection to the old leaf. After removing the two gravitational profiles, each frozen background comes from a real section of the same complex sphere. One section gives the round three-sphere. The other gives a Lorentzian three-dimensional quadric. A single time-selection formula works on both.

That last statement is a local metric calculation. Calling the second reading an actual ortho world, or interpreting movement through the family as physical evolution, goes beyond what the calculation shows.

## 1. What did we double?

The original spatial leaf was a **real** round three-sphere of radius $\ell$, with a possible antipodal identification. Its complexification was a larger object,

$$
\mathcal Q_\ell=\{z\in\mathbb C^4:z\cdot z=\ell^2\}.
$$

The dot product is complex bilinear. One complex equation removes two real dimensions, so $\mathcal Q_\ell$ has six real dimensions. Writing $z=X+iY$ gives $X\cdot Y=0$ and $|X|^2=\ell^2+|Y|^2$. The point $X/|X|$ and its tangent vector $Y$ recover the tangent-bundle picture. Selecting a one-parameter family of these tangent vectors at each pole made a four-dimensional clocked leaf.

The doubled construction instead starts with eight real coordinates.

| Reading | Separation or source angle | Two cyclic coordinates | Role in an ordinary rendering |
|---|---|---|---|
| Ordinary | $\zeta=x+iy=\sigma+iy$ | $\tau,\varphi$ | Position and the remaining event coordinates |
| Complementary | $Z=p+iv=\alpha+i\eta$ | $\tilde\tau,\tilde\varphi$ | Body parameters and two translation labels |

Each row has four real coordinates. In the current model both rows have already been organized into geometrical readings. That is why Stage 2, after resolution but before selection, is a reasonable place for the construction.

A useful way to picture the same eight dimensions is **a four-dimensional family of four-dimensional worlds**. Hold all four complementary coordinates fixed and you get one world. Move the two complementary translation labels alone and you get another copy with the same ordinary metric. Move $p$ or $v$ and you generally get a physically different metric. This is a family with redundancies. Exchanging the rows supplies another description.

The total metric has signature $(4,4)$. It has a block-diagonal matrix, yet each block depends on the other row’s coordinates. For example its mixed Ricci component is

$$
\operatorname{Ric}_{yv}=\frac{\sinh2y\,\sinh2v}{2(\sinh^2v-\sinh^2y)^2}.
$$

A product of two independent geometries in these two foliations would have zero mixed Ricci tensor. Nor does one copy of the six-real-dimensional complex sphere have the right dimension. The formulas below identify exactly how the old sphere survives.

## 2. The same complex sphere has two useful real sections

Put $s=\sin^2x$, $t=\sin^2p$, $h=\sinh^2y$, $j=\sinh^2v$, $S=s+h$, $T=t+j$, $U=j-h$. Work first in the chamber $U>0$, away from coordinate degeneracies. Use unit radius in intermediate formulas.

### The ordinary background

Freeze the complementary coordinates. In the ordinary block remove the term $2Hk^2$ and define

$$
\Theta=d\tau-dx+j\,d\varphi,\qquad \beta=dx-U\,d\varphi.
$$

Then $k=\Theta+\beta$ and

$$
\bar g=-\Theta^2+\beta^2+S\left(\frac{dy^2}{U}+U\,d\varphi^2\right).
$$

Since $j$ is fixed here, $\Theta=d(\tau-x+j\varphi)$. To see the sphere itself, put $b=\sinh v$, $C=\cosh v$ and introduce four real embedding coordinates,

$$
\begin{aligned}
n_0&=\frac{\cos x\cosh y}{C},\qquad
n_3=\frac{\sin x\sinh y}{b},\\
\rho^2&=\frac{(j-h)(s+j)}{j(1+j)},\qquad
n_1+i n_2=\rho e^{i\Phi},\\
d\Phi&=bC\left(d\varphi-\frac{dx}{s+j}\right).
\end{aligned}
$$

Direct substitution gives $n_0^2+n_3^2+\rho^2=1$. More strongly,

$$
dn_0^2+dn_3^2+d\rho^2=\frac{S}{s+j}dx^2+\frac{S}{U}dy^2.
$$

Adding $\rho^2d\Phi^2$ gives the spatial part of $\bar g$ exactly. The actual ordinary background is therefore $-dt_O^2+\ell^2d\Omega_3^2$, with $t_O=\ell(\tau-x+j\varphi)$ locally. The original separation law also returns immediately. For the unit source $P=(C,0,0,-i b)$, $n\cdot P=\cos(x+iy)$.

### What the other row becomes

Freeze the ordinary coordinates and exchange the symbols in the same formulas. The exchanged squared radius is

$$
\tilde\rho^2=\frac{(h-j)(t+h)}{h(1+h)}<0
$$

on this chamber for $h>0$. This sign is the key. Take the other two coordinates imaginary, $\tilde n_1=i r_1$, $\tilde n_2=i r_2$, leaving $\tilde n_0,\tilde n_3$ real. The equation of the **same complex sphere** becomes

$$
\tilde n_0^2+\tilde n_3^2-r_1^2-r_2^2=1.
$$

In the sign convention in which each sector has one minus sign, the complementary background is

$$
-\bar{\tilde g}=d\tilde T^2+
\underbrace{(-d\tilde n_0^2-d\tilde n_3^2+dr_1^2+dr_2^2)}_{\text{on the quadric}},
\qquad \tilde T=\tilde\tau-p+h\tilde\varphi.
$$

Set $(\tilde n_0,\tilde n_3)=\cosh\chi\,(\cos\gamma,\sin\gamma)$ and $(r_1,r_2)=\sinh\chi\,(\cos\Phi,\sin\Phi)$. The underbraced term is

$$
-\cosh^2\chi\,d\gamma^2+d\chi^2+\sinh^2\chi\,d\Phi^2.
$$

This is locally the standard three-dimensional anti-de Sitter metric of unit radius. It is the complementary **background section** that has this geometry. The ordinary four-dimensional universe still has Einstein-static background. The calculation makes no choice about a periodic time, universal cover, or global topology. For the standard hyperboloid convention see [equations 88–89 of hep-th/0112188](https://arxiv.org/pdf/hep-th/0112188#page=18).

| Frozen background in the $U>0$ chamber | Extra selected direction | Three-dimensional section |
|---|---|---|
| Ordinary, $(-+++)$ | Timelike | Round $S^3$ |
| Complementary, after reversing its overall sign to $(-+++)$ | Spacelike | Lorentzian $\mathrm{AdS}_3$ with its time direction inside the quadric |

This is a precise sense in which the **place occupied by time changes**. The exchange carries the construction to the opposite chamber. The earlier curvature obstruction at $U=0$ prevents inferring a smooth physical passage from one to the other. The polar charts used in this calculation degenerate at zero displacement.

### A common selection formula

Choose $J$ to rotate the $(0,3)$ and $(1,2)$ planes separately through a quarter turn. It obeys $J^2=-I$ and preserves each of the two real bilinear forms just used. For either unit section $n$, set

$$
Z_{\mathrm{sel}}(u,n)=\ell(\cosh u\,n+i\sinh u\,Jn).
$$

Then $Z_{\mathrm{sel}}\cdot Z_{\mathrm{sel}}=\ell^2$. Since $n\cdot dn=0$ and $J$ is orthogonal on each section,

$$
\operatorname{Re}(dZ_{\mathrm{sel}}\cdot dZ_{\mathrm{sel}})
=\ell^2(dn\cdot dn-du^2).
$$

This gives the old selection on the compact side and the continued selection on the split side, before the latter’s sign convention is reversed. Equivalently, under the usual matrix map $n_0I+i\mathbf n\cdot\boldsymbol\sigma$, the two unit sections lie in $\mathrm{SU}(2)$ and $\mathrm{SU}(1,1)$ inside $\mathrm{SL}(2,\mathbb C)$. The first has two conjugate diagonal entries and off-diagonal entries related by negative conjugation. Making the two transverse coordinates imaginary changes that relation to positive conjugation.

**The limit of this identification matters.** Each coordinate map was made holding the other reading fixed. Differentiating both maps at once introduces extra terms. No isometry of the complete metric with a direct product of these two backgrounds has been assumed. The spacetime construction also has no demonstrated integrable complex structure pairing the two principal frames. Representing each background with complex coordinates does not require one.

## 3. Can mass be removed?

There are two different questions. Can the strength of the mass interaction be measured geometrically? Yes, generically. Can you set it to zero and still get a nondegenerate geometry? Also yes.

On the charged chart the two readings assign

$$
\frac{M_O}{\ell}=\frac{\varpi}{2}\sin2p,\quad
\frac{M_\perp}{\ell}=\frac{\varpi}{2}\sin2x,\qquad
\frac{Q_O}{\ell}=\sin p,\quad \frac{Q_\perp}{\ell}=\sin x .
$$

These are parameters of the respective frozen solutions. They are not two conserved masses measured at one common infinity. On the full space $M_O$ varies with $p$. On the selected ordinary world it is constant. What was an external number in the ordinary description has become a function of a coordinate and a shared coupling.

The full family obeys the exact identity

$$
\boxed{\mathbb G_\lambda=\mathbb G_{1/2}+
\frac{\varpi}{2}\sin2x\sin2p\left(\frac{k^2}{S}+\frac{l^2}{T}\right).}
$$

Thus the explicit mass contribution is a common coupling of two null directions. In particular **$\varpi=1$ is the agreement reference used in the notes, while $\varpi=0$ is the zero-mass reference.** Their geometric roles differ.

| Operation | What remains |
|---|---|
| $\varpi\to0$ with both readings fixed | Both mass coefficients vanish. The charge terms, null congruences, background curvature and mixed angular stress survive. |
| $p\to0$ at fixed finite $\varpi,v$ | The ordinary charge and mass vanish together. The ordinary metric becomes exactly the Einstein-static background in adapted coordinates. The opposite block generally remains deformed. |
| $Q_O\to0$ at fixed $M_O>0$ | The ordinary neutral solution is regular in the independent-parameter chart. In the doubled charged chart $\varpi$ has to diverge. A regular full-space neutral continuation needs its own construction. |
| Remove both $2Hk^2$ and $2\tilde H l^2$ by hand | The paired background $\bar{\mathbb G}$ remains. It still depends on both readings. This operation differs from setting $\varpi=0$. |
| Also send $\ell\to\infty$ in a body-free ordinary world, at fixed local distances | The selected four-dimensional background tends locally to Minkowski space. |

For example the ordinary profile at the midpoint is
$2H_0=-\sin^2p\cos2x/S$. It can remain large. The common radial comparison is then $D_0=s(1-t)+t(1-s)$, which is nonnegative. Hence $V=D_0+j$ and $N=D_0+h$ have no ordinary open ergoregion or regular pair of black-hole roots there. The determinant $S^2T^2$ is independent of $\varpi$. The loss of the horizon does not destroy the metric.

For a positive fixed source the horizons merge **before** the mass reaches zero, at
$M_*^2=(a^2+Q^2)[1+(a^2-Q^2)/\ell^2]$.
The remaining charged zero-mass exterior can still be singular. The limit is a family of mathematical solutions, without an implied physical evaporation process.

One particularly revealing case is $p=0$ with $j>0$. Ordinary observers see no body. Yet the derivative in the missing direction is

$$
\left.\partial_p(2H)\right|_{p=0}=\varpi\frac{\sin2x}{S}.
$$

The chosen body-free world cannot determine that coefficient from its intrinsic metric alone. A comparison with nearby worlds can. This is one concrete sense in which a property can disappear from a rendering and survive in the family.

### Is the coupling just a coordinate choice?

The earlier four-invariant test ruled out a continuous symmetry that shifts the source angles inside one fixed metric. It did not test changing the metric parameter itself. Here is an independent five-variable test at fixed $\ell$.

Use $\mathscr R$ from the source note and the inverse metric contraction
$\langle df,dg\rangle=(V f_xg_x+U f_yg_y)/S+(N f_pg_p-U f_vg_v)/T$ on functions of the four angles. Put $F=\langle d\mathscr R,d\mathscr R\rangle$. Use the five scalars

$$
\mathscr R,\quad F,\quad \langle d\mathscr R,dF\rangle,\quad
\langle dF,dF\rangle,\quad \Box_{\mathbb G}\mathscr R .
$$

All spacetime derivatives are at fixed $\varpi$. Now take the Jacobian with respect to $(x,y,p,v,\varpi)$, including variation of the family in the last column. The five rows have degrees at most $1,3,5,7,2$ in the coupling before differentiation. The last column lowers the total determinant bound by one, giving degree at most 17.

The mass script computes that determinant at the two tangent tuples $(2/3,1/5,3/5,1/3)$ and $(1/2,1/4,3/4,1/2)$ in the order $(\tan x,\tanh y,\tan p,\tanh v)$. Exact interpolation, with two additional checks, gives two degree-17 polynomials with gcd one. Thus for **every fixed finite coupling**, including zero, the five invariants are locally independent at generic points. No smooth change of the four noncyclic coordinates can compensate an infinitesimal change in $\varpi$ there. The cyclic coordinates affect none of these invariants.

This result permits a discrete sign relabeling. For example $p,\tilde\tau,\tilde\varphi\mapsto-p,-\tilde\tau,-\tilde\varphi$ together with $\varpi\mapsto-\varpi$ preserves the metric if both sign branches are admitted. The test establishes local sensitivity, not a complete global classification.

## 4. What is the gravitational base?

The proposed base is the four-dimensional spacetime left after two operations,

$$
\boxed{\mathcal B_{Z_0}=\{p=p_0,\ v=v_0\}/
\langle\partial_{\tilde\tau},\partial_{\tilde\varphi}\rangle.}
$$

1. Choose the source, which fixes two physical parameters and leaves six coordinates.
2. Identify the two complementary translations, which leaves $(\tau,x,y,\varphi)$.

The spatial leaf is the three-dimensional background used in this spacetime. The base is where the four-dimensional Einstein tensor and the stress that sources it are defined. Its geometry includes the body’s gravitational deformation. In a rotating solution the stationary observers’ rest spaces need not assemble into a preferred global space at one time.

This distinction is useful for Law I. A matter configuration can carry more variables than the event at which it is observed. A proposed matter action can retain those variables and couple them to $g_{Z_0}$. Varying it with respect to $g_{Z_0}$ determines what gravitates. Extra labels have no guaranteed gravitational effect until that coupling is specified.

The base is not selected uniquely by the full metric. Its ordinary time would be lost if one removed all four translations. A fixed-source base containing one body is a control case. A shared many-body geometry or space-dependent source selection needs an additional rule.

## 5. Where does time actually come from?

Three notions of time enter at different stages.

**The time in the original complex selection.** Given $J$ and a pole $n$, the coordinate $u$ in §2 gives $t=\ell u$. In particular the displaced source $\ell(\cosh\eta\,n-i\sinh\eta\,Jn)$ lies on the selection at $t_{\mathrm{sel}}=-\ell\eta$. Thus

$$
a=-\ell\sinh(t_{\mathrm{sel}}/\ell).
$$

This identifies a displacement in the selected geometry. It gives no reason to treat $-\ell\eta$ as a body’s age or an elapsed time on an observer’s clock. The choice of $J$ and the pole matters.

**The ordinary time coordinate on a world.** The earlier background clock has a special property when the source is allowed to move,

$$
\Theta=d\tau-dx+j\,d\varphi,\qquad
d\Theta=j'(v)\,dv\wedge d\varphi .
$$

On the full space $\Theta\wedge d\Theta$ is generically nonzero. Even a local integrating factor cannot turn this particular one-form into the differential of a common simultaneity coordinate. On a selected world $dv=0$, so it becomes exactly $dt_O/\ell$. For a rectangle traversed first from $v_1$ to $v_2$ and then through $\Delta\varphi$,

$$
\ell\oint\Theta=\ell(\sinh^2 v_2-\sinh^2 v_1)\Delta\varphi .
$$

This is a comparison of the clock conventions around a loop of configurations. It is not automatically a travel-time experiment. It vanishes if only the charge angle varies. **Fixing the spin displacement is sufficient for this clock to integrate**, even before choosing the charge. Exchanging the two sectors gives $d\tilde\Theta=h'(y)\,dy\wedge d\tilde\varphi$.

There is always a coordinate called $\tau$. The calculation concerns the specific one-form recovering the Einstein-static clock and its associated simultaneity surfaces. The full signature $(4,4)$ also precludes a seven-dimensional definite spatial hyperplane perpendicular to one preferred time direction. Selecting the ordinary Lorentzian block changes that situation.

**The time on a physical clock.** A timelike path in the selected world measures $d\tau_{\mathrm{proper}}=\sqrt{-g_{\mathrm{phys}}(dX,dX)}$ in units $c=1$. This can differ from $dt_O$. Indeed for the dimensionless block $g=\bar g+2Hk^2$, put $f=1-2H=N/S$. The exact inverse gives

$$
g(\partial_\tau,\partial_\tau)=-f,\qquad
g^{-1}(\Theta,\Theta)=-1-2H=f-2.
$$

In the ergoregion $f<0$. The fixed-azimuth time vector is spacelike, yet the gradient of the selected time coordinate is timelike. A clock can advance while being forced to rotate. This illustrates why losing stationary observers does not entail losing time.

## 6. What I would claim today

The original real sphere survives as the ordinary frozen background. Its complexification accommodates both that sphere and a second, Lorentzian real section. The doubled geometry lets the parameters defining one section vary as coordinates of the other. Its ordinary mass is one function of those coordinates, and changing the common coupling has observable geometric content in the full family.

The step toward a theory of time is specific. We can now exhibit a clock one-form whose failure to integrate is controlled by variation of the opposite spin displacement, and whose integral becomes the familiar background time when that displacement is fixed. This gives a geometric role to conditioning. It still presupposes the doubled metric and the time selection. It does not derive the arrow of time, explain the microscopic choice of a world, or establish that time is produced by dissipation.

*Companions.* The full tensor calculation gives the source and spectral tests. The proposed provenance addition is a shorter account of Law I and the observable parameters. The scripts for the two real sections, the clock and the mass-sensitivity test are included in the package.

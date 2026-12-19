# Projective Gravity · Foundations of the projective branch

**Foundational research hypothesis · v0.9**

> Spatial localization and quantum-state localization are two distinct constraint reductions of a common underlying geometry, with interference recording information retained through the reduction.

**How to read it.** The round construction supplies a common mathematical model. A physical identification between spatial and quantum localization remains a hypothesis. It is distinct from the adopted gravitational equivalence of Law I(a). The preparation and the records available at a node must be specified in addition to its position.

[Two levels of localization](Common-Geometry.html) · [What varies in the gravity source](Spin-at-a-Node.html#gravity)

**Entry 841.** For the two-frame formulation and the limits of the antipodal argument see [Law I and the two lifts](Lane-Descent.html#law).

*P1.0 · 18 December 2026 · Canonical branch statement*

**Can the same gravitational event have two representations, keep the near-source Kerr–Newman limit and recover the old orbital plateau?** Yes, as a construction on a paired exterior. The conserved stress must change somewhere if we keep the rotating metric form used here. A smooth example below leaves the previous finite-leaf geometry exactly intact near each source image. The derivation locates the missing stress and gives a test for any proposed microscopic explanation.

**Canonical local object.** For each P1 spotlight take the symmetric cubic $C_\lambda$ with $C_\lambda(v,v,v)=\det L_\lambda(v)$. Its matrix coframe $L_\lambda$ is the working representation. The normalized cubic recovers the metric, and its extra orientation data allow comparisons beyond the interval. Law I and the conditional gravity action remain unchanged. The frame chosen by the centrades, global transport and the physical interpretation of the comparison channels are open. [The canonical cubic and the two modes](Inside-the-Cubic.html#weight).

**Law I(a–c) is adopted for this branch. The [joint formulation](#law) gives the general rule and its one-spotlight realization.** The two new mass profiles and the matter models below are test constructions. No particular interpolation, observer selection rule or microscopic origin of the source is adopted as a law.

For a conditional extension to several bodies see [Law I with several centrades](Many-Centrades.html). It treats this idealized one-body space as a recovery target and leaves Law I(a–c) unchanged.

**Related derivation** · [Constructing the involution from a chosen reference](Inside-the-Cubic.html#antipodes).

**Localization test** · [How the fixed P1 fibers constrain the ordinary plane](Selecting-Pi.html#quotient)

## 1. What changed

Projective Gravity starts from a conjecture about what a measurement retains. Associations between quantum directions can carry more information than a particular geometrical description resolves. This branch asks a concrete question about gravity. If two readings represent one gravitational event, what has to agree between them?

The earlier construction passed from a six-dimensional canonical space through a Hopf quotient to a five-dimensional middle space, then identified entire meridians. P1 keeps the requirement that the two associated readings have the same gravitational image. A continuous meridian remains an option for matter models. Its modes, measure and averaging rule have to earn their place separately.

| Status | Commitment |
|---|---|
| Adopted | Gravitational identity of a complex line, metric and source descent, and exchange covariance. One gravitational action on the selected base. |
| Adopted locally | The normalized split cubic in each P1 spotlight, represented by the matrix coframe. Its descent to the gravity quotient is open. |
| Inherited as a model | The doubled geometry, the one-body source dictionary, the round frozen background and the weak spherical benchmark. |
| Derived here | A source obstruction in a specified rotating family, its integral form, and smooth exterior completions with calculable stress. |
| Open | Selection by the canonical dynamics, ordinary stable matter realizing that stress, the many-body problem and the relation to actual observations. |

In the earlier vocabulary, **centrade** describes the associations, **rotrade** their response and **partrade** how readings are paired or held fixed. P1 specifies a pairing and asks for its response. A common action deriving both from the underlying counting remains a goal.

## 2. Which space carries gravity?

Let the two coordinate rows be $(\tau,\sigma,y,\varphi)$ and $(\tilde\tau,\alpha,\eta,\tilde\varphi)$. The full geometry has eight real dimensions and signature $(4,4)$. Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. In the ordinary reading the second row specifies a source. At fixed $Y_0$, the ordinary block is independent of both complementary translations and contains neither of their differentials.

First restrict the angles, then remove the translations. In P1 the result is the **representation spacetime** for the next operation:

$$
\mathcal R_{Y_0}=
\{\alpha=\alpha_0,\ \eta=\eta_0\}/
\langle\partial_{\tilde\tau},\partial_{\tilde\varphi}\rangle .
$$

The dimensions go from eight to six to four. A further discrete quotient identifies partners while retaining four local dimensions. In older notes the conditional four-dimensional space itself was called the gravity base. In P1 the final base is $\mathcal B=\mathcal R/\langle A\rangle$.

Use geometrized units and leaf radius $\ell$. Write $\chi=\sigma$, $m=M/\ell$, $q=Q/\ell$, $a_*=a/\ell$. On the primary charged branch, with $0<\alpha<\pi/2$,

$$
r=\ell\chi,\quad |q|=\sin\alpha,\quad
a_*=\sinh\eta,\quad m=\tfrac12(2\lambda-1)\sin(2\alpha).
$$

Here $\lambda=\cosh^2(\xi/2)$ is the signed weight of the positive reference. The electric orientation sets the sign of $q$. The neutral limit with positive mass holds $M$ fixed as $\alpha\to0$ and $\lambda\to\infty$. On the rotating leaf, $\sinh y=-a_*\cos\theta$. The ratio $[\sinh y:\sinh\eta]=[-\cos\theta:1]$ labels an approach to zero spin. Use physical angular coordinates before that limit.

The two frozen backgrounds admit one complex construction. On $Z\cdot Z=\ell^2$, select $Z=\ell(\cosh u\,n+i\sinh u\,Jn)$ with $J$ a quarter turn within each of two perpendicular planes. On the ordinary unit sphere $n$, changing $n$ to $-n$ at fixed $u$ sends $Z$ to $-Z$. Exchanging rows changes the sign of the transverse squared radius. An imaginary transverse pair then realizes the complementary quadric, locally anti-de Sitter in three dimensions with the complementary sign convention. These are frozen embeddings. The coupled space contains additional dependence on the opposite row.

### How P1 changes the eight-dimensional metric

The original two-block structure admits a common radial update. Write $S=\sin^2\sigma+\sinh^2y$, $T=\sin^2\alpha+\sinh^2\eta$, $k=d\tau+\sinh^2 y\,d\varphi$ and $\tilde k=d\tilde\tau+\sinh^2\eta\,d\tilde\varphi$. In the ordinary chamber, $D_{\mathrm{local}}$ is the old coefficient and $D_+$ replaces it:

$$
D_+=\sin^2\sigma+\sin^2\alpha\cos2\sigma+w(\sigma),\qquad
D_{\mathrm{local}}=D_+\big|_{w=-m\sin2\sigma}.
$$

Here $m=(2\lambda-1)\sin2\alpha/2$ varies with the opposite row before conditioning. Section 6 gives the profile options. In the opposite chamber exchange the rows. For $\delta D=D-D_{\mathrm{local}}$ the dimensionless metric changes by

$$
\delta\mathbb G=-\delta D\left(\frac{k^2}{S}+\frac{\tilde k^2}{T}\right).
$$

Both blocks change together. The determinant and split signature are preserved. In particular, the forcing in §7 also enters the full scalar curvature. The [eight-dimensional metric](Doubled-Leaf-Metric.md) gives the line element, what happens to the complementary row, and the curvature check. Law I permits this extension without requiring it uniquely.

### Two weighted references

**Step 2 supplies both modes.** $\mathbb G_+$ and $\mathbb G_-$ are two signed readings available within one opening, much as two lanes can describe a single celestial object. Each is a full tensor on the same spotlight. The signs label neither separate spacetimes nor the ordinary and ortho rows. **Step 3 selects the combination** through [joint inward conditioning](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes) across the participating centrades. The precise stationary rule is under investigation.

At fixed coordinates and settings the mass profile is $w=-(2\lambda-1)\sin(2\alpha)P(\sigma)$. For either profile

$$
\boxed{\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0},
\qquad ds^2=A\ell_\star^2\mathbb G_\lambda .
$$

Here $\ell=\ell_\star\sqrt A$. The midpoint $\lambda=1/2$ removes the mass contribution, and $\lambda=0$ reverses the unit coefficient. Only $\lambda\ge1$ lies on the primary branch. The [identity](Doubled-Leaf-Metric.html#references) still needs a material response. [Entry 782](Spindles-782.html#weights) distinguishes the scale, the weight and the comparison phase.

When the comparison is about sign, use $\mathbb G_+\equiv\mathbb G_1$ and $\mathbb G_-\equiv\mathbb G_0$. Reference exchange acts by $\lambda\mapsto1-\lambda$. It fixes the midpoint and sends the contrast $\varpi=2\lambda-1$ to $-\varpi$. This [reflection of the family](Spindles-782.html#does-the-minus-sign-correspond-to-an-actual-reflection) also has a realization on the extended source chart. It is distinct from the antipodal identification of Law I.

## 3. Law I

### Law I · From the opening to a shared gravitational base

**Scope.** Begin with the wider opening of complex centrade relations and admissible constraints. One P1 spotlight describes a localized centrade together with its blown-up inertial background. Its normalized cubic $C_i$ and coframe $L_i$ give local comparisons. No single eight-dimensional arena, real involution or fixed ordinary–ortho exchange is postulated for the whole opening. Impose joint admissibility before assigning a shared physical space.

**I(a) · Gravitational identity.** In each jointly selected representation, gravitational identity belongs to the underlying complex event line. The representation supplies its two normalized signs. Carriers of the same event must agree on that line under the admissible comparisons between localizations. Distinct source lines remain distinct. The contrast of two P1 modes can mark a line in a local matrix space. The gravitational event identification requires its own map.

**I(b) · Gravitational descent and material response.** Where these constraints admit a regular shared spacetime, the conditioned metric must descend and agree across its representations. Use one Einstein–Hilbert action on the resulting base. Matter may depend on the wider comparisons, including the local cubic orientations. The complete on-shell response to variations of the common metric supplies the conserved gravitational source. Vary the metric before imposing any restricted solution ansatz.

**I(c) · Exchange covariance.** Apply the same prescription when an admissible exchange transports the realization, observer, sources, comparisons, couplings, partner map and boundary data together. Equivalent descriptions must induce the same gravitational and material predictions under that identification. Moving to a physically different localization can change the ordinary–ortho pairing and the exchange operation itself. Exchange covariance does not require all localizations to be equivalent.

**Selection remains a hypothesis.** Step 2 offers both dual modes within each spotlight. Step 3 may let the shared Boltzmannian conditioning of participating centrades alter the frame and the signed contrast $\varpi_i=2\lambda_i-1$. The law does not specify a unique cost, require identical weights for all centrades or demand a shared base for every opening. See [the operator and its domain](Matter-and-Gravity.html#base), [the material variation](Matter-and-Gravity.html#variation) and [a joint stationary experiment](Matter-and-Gravity.html#joint).

**Scope of the collective selector.** In the current interpretation an isolated unmarked spotlight has no rule selecting the conventional plane. A [relational cost](Shared-Plane.html#selection) requires several transported products. A [fit of the event real form](Common-Reality.html) can coexist with nonzero imaginary offsets of individual records. Identification of these two readings needs a calibrated transport. The one-centrade formulas below describe a local geometry once the background is supplied.

**When the choice changes the base.** For each admissible closing check the interval, kernel, partner and overlap maps anew. [Variation of the extracted metric](Projective-Sources.html#variation) includes the response of the selection and constraints. A change of ordinary coordinates alone supplies no new source. The [stationary line map](Ernst-Bridge.html#trace) and [round several-source trial](Projective-Sources.html#poles) test additional structure. Neither is a condition on every Law I spacetime.

### (a) Gravitational identity of a complex line

> **Law I(a).** Gravitational identity belongs to the underlying complex line. The representation leaf selects normalized representatives of that line. On the connected determinant-normalized two-by-two group leaf, gravitational equivalence is equivalently the orbit under transformations preserving both calibrated lane coframes individually.

This equivalence is foundational on that leaf. Its group proof and the distinction from the full phase quotient appear in [the quantum spin chapter](Spin-Paths.html#quotients).

For a chosen rendering, let $Z(p)$ be the normalized representative of an event reading $p$. Write $[Z]=\mathbb C Z$ for the line it spans. The gravitational projection is

$$
\boxed{\pi(p)=[Z(p)],\qquad
\pi(p)=\pi(q)\ \Longleftrightarrow\ Z(q)=cZ(p),\quad c\in\mathbb C^\times.}
$$

**Why there are two representatives.** Use the complex bilinear form $Z\cdot W=\sum_i Z_i W_i$ and fix $\ell>0$. On the quadric $\mathcal Q_\ell=\{Z:Z\cdot Z=\ell^2\}$, a second normalized vector on the same line obeys

$$
(cZ)\cdot(cZ)=c^2\ell^2=\ell^2
\quad\Longrightarrow\quad c=\pm1.
$$

The bilinear normalization is essential. A Hermitian normalization would leave a full circle of phases. Each non-null line admits both signs by rescaling any nonzero vector on it. A null line admits neither. Thus

$$
\mathcal Q_\ell/\{\pm1\}\simeq
\mathbb{CP}^3\setminus\{[Z]:Z\cdot Z=0\}.
$$

This ambient space has six real dimensions. The gravitational base is the image of the **selected** four-real-dimensional representation. On a regular paired leaf each sign occurs once, with $Z(Ap)=-Z(p)$. Consequently

$$
A^2=1,\qquad \pi(p)=\pi(Ap),\qquad
\mathcal B=\pi(\mathcal R)\simeq\mathcal R/\langle A\rangle .
$$

In the round model, $A(t,n)=(t,-n)$ and $\mathcal B=\mathbb R_t\times\mathbb{RP}^3$. In polar coordinates the background map sends $(\chi,\hat e)$ to $(\pi-\chi,-\hat e)$. The gnomonic vector $\ell\tan\chi\,\hat e$ already labels the pair. The equatorial projective plane is at infinity in this chart and at finite round distance.

**Scope.** The source translations preserve the ordinary event. Law I(a) supplies the line identification independently of that quotient. On the round selection the explicit map $Z(u,n)=\ell(\cosh u\,n+i\sinh u\,Jn)$ realizes both signs at fixed $u$. On interacting exteriors we implement the sign pair by the [partner map in circular coordinates](Mass-Descent.html#rotating). Deriving a global normalized line map from the interacting eight-dimensional geometry remains open. See [the two quotient fibers](Leaf-Dynamics.html#scope).

### (b) Gravitational descent and complete source

There is one metric $g$ on $\mathcal B$. Its lift $\tilde g=\pi^*g$ must obey $A^*\tilde g=\tilde g$. Put the gravitational action on $\mathcal B$ and vary all metric dependence of the retained matter action:

$$
I=\frac{1}{16\pi}\int_{\mathcal B}(R-2\Lambda)\,dV_g+I_{\mathrm m},
\qquad
T_{ab}=-\frac{2}{\sqrt{-g}}\frac{\delta I_{\mathrm m}}{\delta g^{ab}}.
$$

Use appropriate boundary terms or compactly supported variations. Vary before imposing the stationary metric. Matter may distinguish representatives, but its complete effective stress must descend and be conserved on shell. A duplicated integrand on the two-sheeted cover has a factor of one half in the integral. Distinct matter contributions require a specified coupling. A choice of measure, projection or conditioning that depends on the metric contributes to its variation.

The Einstein tensor here is intrinsic to the selected four-dimensional metric. A free isometric partner identification preserves that tensor locally. Freezing the opposite row generally changes the curvature calculation, so the mixed terms of the full scalar impose no additional four-dimensional trace equation. See [the two maps](Doubled-Leaf-Metric.html#einstein).

### (c) Exchange covariance

Let $E$ exchange both rows, $\mathcal C$ denote the configuration and $s$ the selected reading. Transport the partner map, fields, observer, domains and boundary data together. The same prescription applies:

$$
A_{Es}=E A_s E^{-1},\qquad
I_{\mathrm{grav}}[\mathcal C,s]
=I_{\mathrm{grav}}[E\mathcal C,Es].
$$

The first identity uses the induced identification of the two representation spaces. $A$ pairs events *within* a rendering. $E$ changes which row supplies that rendering. Exchange covariance does not imply physical gauge equivalence. A second independently varied metric would add field equations. This branch uses one conditional action.

On the regular doubled chart $U=\sinh^2\eta-\sinh^2y$ changes sign under $E$. Selecting the row with a round frozen section is an exchange-covariant working rule. A Boltzmannian explanation would need to derive the conditioning of persistent records. The sign rule by itself supplies no such derivation or smooth crossing of $U=0$.

## 4. Why the old mass term fails

On the neutral, nonrotating leaf let $f=-g(\partial_t,\partial_t)$ in a static chart. Previously

$$
f_{\mathrm{old}}=1-2m\cot\chi .
$$

The north and south readings disagree by $4m\cot\chi$ in their squared clock factors. The mass term is odd. Its even projection is zero. Taking an absolute value installs a kink where the equatorial derivative should vanish. The problem is already present in an observable of a static clock.

There is a direct connection to the rotation curve. For a smooth spherical potential the antipode enforces $\Phi'(\pi/2)=0$, so the weak circular speed $v^2=\tan\chi\,\Phi'$ tends to $-\Phi''(\pi/2)$. The identification removes the slope. It leaves the curvature to the matter response. A cusp in the potential loses the first property.

The original spherical benchmark provides a way forward. Assume the rigid weak response $(\Delta_{S^3}+3)F=0$ away from the source on the unit sphere. Writing $F=w/\sin\chi$ gives $w''+4w=0$. The odd radial mode is excluded by Law I(a). The local $1/\chi$ normalization fixes

$$
F=\frac{\cos2\chi}{\sin\chi}=\csc\chi-2\sin\chi .
$$

This step uses a field equation in addition to the identification. The same symmetry also permits other responses. The [derivation](Mass-Descent.md) obtains this one from a constant-density static matter action and explains why that fluid cannot extend to an ordinary horizon.

## 5. A smooth radial solution

Write $x=\sin\chi$. In the static, neutral case the simplest continuation in the reciprocal metric form is

$$
ds^2=-f\,dt^2+\frac{\ell^2}{f}\,d\chi^2+\ell^2 x^2d\Omega_2^2,
\qquad f=1-2m(1/x-2x).
$$

The mass term is smooth at the equator, identical at partners, and has the required local Newtonian pole. In this ansatz the speed of a circular geodesic measured by a static observer satisfies

$$
v^2=\frac{x f_x}{2f}
=\frac{m(1/x+2x)}{f},
\qquad
\lim_{\chi\to\pi/2} v^2=\frac{3m}{1+2m}.
$$

The limit refers to nearby timelike circular orbits where they exist. The equatorial radial condition alone fixes no speed. To first order the limit is $3m$. With $R=\ell\tan\chi$ the first-order curve is $M(1+3R^2/\ell^2)/(R\sqrt{1+R^2/\ell^2})$. This is a theoretical speed on the leaf plotted against a chart radius. Comparison with data requires a light and velocity readout.

**The cost is measurable.** This exact metric has anisotropic pressure. Its required source violates the tangential null energy condition near its static horizon. Matching the old first-order speed does not match the entire first-order stress. The second construction below avoids extending this particular stress into a specified region around the body.

## 6. How to keep the rotating near field

In the rotating metric only one radial function needs to change for this test. Write the dimensionless radial coefficient as

$$
\Delta=x^2+a_*^2+q^2\cos2\chi+w(\chi).
$$

| Model | Mass contribution $w$ |
|---|---|
| Earlier finite-leaf solution | $-2m\sin\chi\cos\chi$ |
| Analytic projective example | $-2m\sin\chi\cos2\chi$ |
| Exact agreement on two caps | Earlier profile on the north cap, its reflection on the south cap, smooth transition to the analytic profile in the middle |

The analytic choice is the unique combination of $\sin\chi$ and $\sin3\chi$ that gives both the normalized pole and the neutral first-order plateau in this metric form. Higher harmonics remain possible.

For the third row choose $0<x_0<x_1<1$ and a smooth step $H(x)$ rising from zero to one between them. Use

$$
w=-2mx\left[(1-H)\sqrt{1-x^2}+H(1-2x^2)\right].
$$

The square-root term is identically absent in a neighborhood of the equator. Both caps have the exact earlier finite-$\ell$ geometry in their outward radial coordinates. The transition changes the intermediate rotation curve. The construction keeps the plateau, and the transition scales are free inputs. The usual Kerr–Newman metric follows locally as $\ell\to\infty$ at fixed physical $M,a,Q,r$. At finite $\ell$ the cap retains the earlier curvature corrections to Kerr–Newman.

The partner map uses the circular chart and sends $(t,\chi,\theta,\phi)$ to $(t,\pi-\chi,\pi-\theta,\phi+\pi)$. The metric descends. The electromagnetic potential reverses sign, so its stress descends and the field requires charge conjugation across the identification if retained on the quotient. This conclusion concerns the paired exterior. It supplies neither a maximal black-hole extension nor a regular source interior.

## 7. A quantitative test for any source

The decisive result is a mass sum rule. Keep the radial metric form of §6, the original angular sector and the aligned source-free Maxwell field. Define the dimensionless forcing $\mathcal J=w''+4w$, with derivatives in $\chi$. The full [Einstein calculation](Mass-Descent.md) expresses $\mathcal J$ as a trace of the extra material stress beyond the old frozen medium evaluated on the new metric.

A smooth even exterior profile with $w(0)=0$ and $w'(0)=-2m$ must satisfy

$$
\boxed{\int_0^{\pi/2}\mathcal J(\chi)\cos2\chi\,d\chi=2m.}
$$

This identity uses the one-sided pole data of the profile, even when a physical interior would excise that region. On a truncated domain the inner boundary term replaces $2m$. The previous medium alone has $\mathcal J=0$. Keeping it unchanged throughout this family forces $m=0$ under the projective conditions. Merely renaming a radial coordinate cannot repair that.

The sum rule identifies what a microscopic theory must produce. The smooth step shows that the extra response can be confined away from the near-source caps. A formal local reference-field action realizes the required stress. It encodes the chosen response and does not predict its shape or stability.

## 8. What would settle the physics?

1. **Source.** Derive both stress coefficients from matter specified before choosing a gravitational profile. Test the mass integral, the remaining tensor components and the weak-field observables.
2. **Selection.** Derive the conditional rendering and its partner map from the underlying organization. Check how the response transforms when the observer and source exchange roles.
3. **Global and observational tests.** Supply source interiors, charge transitions, horizon extensions when needed, and a common many-body base. Compute the light readout, lensing and orbital signals of the same solution.

The [walkthrough](Walkthrough.md) develops the geometry. The [derivation](Mass-Descent.md) gives the equations and reproducible checks. The [research log](Projective-Gravity-Observations.md) preserves the sequence of decisions. The earlier field guide, especially §§XXV.2–5, XXIX.13 and XXXVIII.9(c), supplies the spherical benchmark. The earlier [leaf reduction](Leaf-Reductions.md) supplies the unmodified local rotating metric. Earlier statements using the continuous meridian as a requirement of Law I are superseded for P1.

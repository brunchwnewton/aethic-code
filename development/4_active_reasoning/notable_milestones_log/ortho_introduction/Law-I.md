# Law I on the doubled leaf

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the canonical Law I(a–c). In P1 the complex line carries gravitational identity and the leaf selects its two normalized representatives. See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**A proposed gravitational base, an explicit local action and a test of feedback**  
Projective Gravity · 16 December 2026

## The proposal in one page

Use the full eight-dimensional geometry to describe possible position–source relations. For a particular four-dimensional world, select the source angles $Z_0=\alpha_0+i\eta_0$ and divide out the complementary time and azimuth translations. Put the Einstein–Hilbert term on that base. Retain whatever complementary matter degrees of freedom the model posits in the matter action and vary them against the same base metric.

$$
\boxed{\mathcal B_{Z_0}=
\{\,\alpha=\alpha_0,\ \eta=\eta_0\,\}/
\langle\partial_{\tilde\tau},\partial_{\tilde\varphi}\rangle .}
$$

This is the most direct local counterpart of the Law I requirement in the supplied notes that eliminated directions keep contributing stress. It is a **conditional quotient**. The angle values set the field. The two translations have no effect on it. The result is the exact four-dimensional metric on the chosen leaf. Selection of $Z_0$ remains a job for Stage 3.

The corresponding variational rule is

$$
\begin{aligned}
I&=\frac{1}{16\pi G_N}\int_{\mathcal B_{Z_0}}(R[g]-2\Lambda)\,dV_g+
 I_{\mathrm{m}}[g,\Psi,\text{retained matter data}],\\
T^{\mathrm{eff}}_{\mu\nu}&=-\frac{2}{\sqrt{-g}}\frac{\delta I_{\mathrm{m}}}{\delta g^{\mu\nu}}.\end{aligned}
$$

A matter variable can contribute to this stress without becoming another direction of gravitational motion. It has to couple to the base metric. The choice of coupling is part of the theory. The geometry alone cannot specify it.

Three tests motivate this choice.

1. **Representatives.** Moving within a discarded orbit must leave every ordinary measurement unchanged.
2. **Field equations.** A candidate action must reproduce the Einstein, matter and conservation equations on the base after unrestricted variation.
3. **Feedback.** Any prescription that averages different source readings must say which stress survives and how the new horizon threshold is paid for. A variance identity in §5 quantifies the deficit.

The supplied excerpts give the intended separation of gravitational and matter variables. This is a construction implementing that principle. A unique derivation from a complete PG matter theory would require its action and selection law.

## 1. What actually descends?

Use the dimensionless chart of the doubled leaf, $X=(\tau,x,y,\varphi)$ and $Y=(\tilde\tau,p,v,\tilde\varphi)$ with $p=\alpha,v=\eta,x=\sigma$. Set

$$
\begin{gathered}
s=\sin^2x,\quad t=\sin^2p,\quad h=\sinh^2y,\quad j=\sinh^2v,\quad
S=s+h,\quad T=t+j,\quad U=j-h,\\
D=s+t-2st-\tfrac12\varpi\sin2x\sin2p,\qquad
N=D+h,\quad V=D+j,\qquad k=d\tau+h\,d\varphi .
\end{gathered}
$$

For fixed $\varpi$ the ordinary block is

$$
g=2k(dx-Ud\varphi)-\frac NS k^2+
 S\left(\frac{dy^2}{U}+U\,d\varphi^2\right).
$$

The full metric $\mathbb G=g\oplus b$ adds the exchanged block $b$, under $X\leftrightarrow Y$ and $U\mapsto-U$. Use $U>0$ and $S,T>0$. The omitted constant scale is $\ell^2$.

A metric tensor on the ordinary base must pull back to a horizontal tensor independent of the representative. The ordinary block annihilates the four complementary directions, but

$$
\partial_p g=-\frac{D_p}{S}k^2,\qquad
\partial_v g_{yy}=-\frac{S j_v}{U^2}.
$$

These derivatives generically survive. Even a static clock or a transverse ruler can tell that two representatives differ. A projection that simply forgets $Y$ exists as a map of sets. This particular ordinary metric does not descend through it.

On $Z=Z_0$ the horizontal tensor $g$ **is** invariant and kills the two surviving vertical vectors. Its pullback relation there is $\pi^*g_{Z_0}=\mathbb G|_{\mathrm{ordinary\ block}}$. Restriction to any section of constant complementary time and azimuth gives the same answer. The full six-dimensional induced metric also contains the vertical metric. Its determinant on the two translation directions is $NU$. Where $NU\ne0$, orthogonal projection gives exactly this same quotient metric. At $N=0$ the vertical metric degenerates. The ordinary block and its product projection extend smoothly in a regular chart wherever $U,S,T$ remain regular. Calling that continuation a nondegenerate orthogonal submersion at $N=0$ would be too strong.

This is local. Azimuthal periods, axes, projective identifications and the global orbit structure need separate specification. A global quotient group cannot be inferred from the Killing algebra alone.

### Other reductions have different degrees of freedom

| Construction | Dimension | Result on regular patches |
|---|---:|---|
| Freeze all of $Y$ | 4 | An embedded copy of $g_{Z_0}$ |
| Select $Z_0$ and remove complementary translations | 4 | The same metric, independent of translation representatives |
| Fix $v$, remove complementary translations | 5 | $g+(T/N)\,dp^2$, retaining a real charge-angle direction |
| Remove complementary translations only | 6 | $g+(T/N)\,dp^2-(T/U)\,dv^2$ |
| Remove all four time and azimuth translations | 4 | $(S/V)\,dx^2+(S/U)\,dy^2+(T/N)\,dp^2-(T/U)\,dv^2$ |
| Identify points related by the discrete exchange | 8 locally | The two open chambers are identified in pairs. There is no local halving of dimension. |

The continuous quotient entries use horizontal metrics, obtained by inverting the corresponding noncyclic block of $\mathbb G^{-1}$. In particular the five-dimensional quotient changes causal character as $N$ changes sign and is singular as an orthogonal reduction at $N=0$. The four-translation quotient removes ordinary time itself. Its four coordinates cannot play the role of the desired stationary spacetime without a further reconstruction.

## 2. Could an unrecognized isometry remove the source angles?

For this specific direct sum, **no continuous local isometry moves the noncyclic coordinates generically**, for every fixed finite real $\varpi$. The proof uses four scalar invariants of the full metric, without assuming in advance which coordinates are distinguishable. The following details make the computer algebra reproducible.

Let $\mathscr R=R[\mathbb G]$. For any two scalars depending only on $x,y,p,v$ write

$$
\langle df,dg\rangle=
\frac VS f_xg_x+\frac US f_yg_y+
\frac NT f_pg_p-\frac UT f_vg_v.
$$

The scalar evaluated directly from the metric is
$\mathscr R=6(N/S+V/T)+(j_v^2/T-h_y^2/S)/(2U)$.
Define four curvature invariants by

$$
I_1=\mathscr R,\quad I_2=\langle dI_1,dI_1\rangle,\quad
I_3=\langle dI_1,dI_2\rangle,\quad I_4=\langle dI_2,dI_2\rangle .
$$

Every Killing field annihilates these. Their degrees in $\varpi$ are bounded by $1,3,5,7$ since $\mathscr R$ and the inverse coefficients are affine. The determinant of their Jacobian with respect to **the angles** $x,y,p,v$ is therefore a polynomial of degree at most 16 for each fixed point.

Evaluate it using third-order Taylor expansions at two regular points, specified by $(\tan x,\tanh y,\tan p,\tanh v)$,

$$
P_1=(2/3,1/5,3/5,1/3),\qquad P_2=(1/2,1/4,3/4,1/2).
$$

All arithmetic is rational. Values at $0,\ldots,16$ determine the polynomials. An additional check uses $\varpi=-2$. Both polynomials have degree 16. After clearing denominators and removing integer content, their descending coefficient lists modulo 11 are

$$
\begin{aligned}
\mathbf c_1&=(3,2,5,5,4,7,1,5,10,3,9,5,4,10,7,6,2),\\
\mathbf c_2&=(10,3,5,3,7,8,5,4,5,3,10,7,3,8,1,2,5).
\end{aligned}
$$

The two reductions preserve degree and have constant greatest common divisor. The exact rational polynomial calculation also gives gcd one. Therefore no fixed coupling makes both determinants vanish. For each $\varpi$ the determinant is a nonzero rational function of the tangent data, hence nonzero on an open dense set. Its kernel there forces the four noncyclic components of every Killing field to vanish. Continuity covers the regular exceptional loci.

One can take the argument further. Off $NV=0$, the orthogonal lifts of the noncyclic directions include

$$
H_x=\partial_x+\frac{s\partial_\tau+\partial_\varphi}{V},\qquad
H_p=\partial_p+\frac{t\partial_{\tilde\tau}+\partial_{\tilde\varphi}}{N},\qquad
H_y=\partial_y,\quad H_v=\partial_v.
$$

A Killing field tangent to the cyclic orbits preserves their orthogonal complement and projects to zero. Its bracket with each $H_i$ is both horizontal and vertical, hence zero. It also commutes with $[H_v,H_x]=-j_v(s\partial_\tau+\partial_\varphi)/V^2$ and with $[H_x,[H_v,H_x]]$. Where $j_v s_x\ne0$ these span both ordinary translations. Their coefficients are constant along the cyclic orbits. Exchanging the sectors gives the other two. Commuting with all four translations and all four lifts forces constant coefficients. Thus generically the only continuous generators are the four translations already used above.

This rules out a hidden isometric quotient of the proposed kind for this metric. It leaves open a different metric, a matter-defined projection, an explicitly weighted average, or a non-isometric reduction that changes the field.

## 3. Put gravity on the base and vary the matter there

The above quotient is a geometric construction. To make it into an equation, vary a general four-dimensional metric **before** imposing the stationary ansatz. Use compactly supported variations or the boundary terms appropriate for fixed induced data. The result of the proposed action is

$$
G_{\mu\nu}[g]+\Lambda g_{\mu\nu}=8\pi G_N T^{\mathrm{eff}}_{\mu\nu}.
$$

For example, fields carrying extra labels $z$ could live over the same base with

$$
I_{\mathrm{m}}=\int_{\mathcal B} dV_g
\left[\int_{\mathcal F}d\nu(z)\,\mathcal L_z(g,\Psi_z,\nabla\Psi_z)
+\mathcal L_{\mathrm{int}}(g,\Psi)\right].
$$

If the label measure is fixed and metric independent, the source is the weighted stress plus the interaction stress. If the measure, selection or projection depends on the metric, include its variation. Fields held at externally prescribed spacetime-dependent values can exchange momentum with the visible system. The Bianchi identity requires $\nabla^\mu T^{\mathrm{eff}}_{\mu\nu}=0$ for the complete source. For example differentiating a weighted sum adds $(\partial^\mu w_i)T^{(i)}_{\mu\nu}$ even if each individual tensor is conserved. A physical model must supply that exchange or solve for the weights.

**Three variational choices give different theories.**

- **One base metric.** All retained channels couple to one $g$. Their stresses enter one Einstein equation. This implements the specific Law I reading above.
- **One metric per source.** In $\int d\nu(Z)\,I_{\mathrm{EH}}[g_Z]$, independent metric variations give a family of Einstein equations where the weights are positive. One extra relation between the metrics or a common variable is needed for a single effective world. A mean of the metric coefficients need not obey the mean field equation.
- **An eight-dimensional Einstein–Hilbert term.** The volume is $ST$ in leaf units. The curvature contains the mixed term in §2, and the full Einstein equations include the mixed stress condition in the review. Reducing an eight-dimensional action would also retain orbit-volume and connection contributions. Simply omitting them has no justification from that action.

For a fixed domain away from the singular locus the restricted eight-dimensional gravitational density has derivative
$\partial_\varpi(\sqrt{|\det\mathbb G|}\,\mathscr R)=-3\sin2x\sin2p\,(S+T)$.
It is affine in the coupling. The volume term is independent of $\varpi$. This restricted bulk action alone cannot select an isolated interior minimum of $\varpi$. Domain changes, boundaries and matter can alter that result.

## 4. An explicit four-dimensional action that passes the source test

Here is a local existence example. It shows exactly what the leaf source costs. Adopt geometric units $G_N=c=4\pi\epsilon_0=1$, restore $\ell$ and put $\Lambda=\ell^{-2}$. Let $\xi$ be the physical stationary Killing vector, normalized so the background has $-\xi^2=1$, and put $f=-\xi^2=N/S$. For the potential of the reduction guide, the frozen equations are

$$
\begin{aligned}
R_{ab}-2\left(F_{ac}F_b{}^c-\tfrac14g_{ab}F_{cd}F^{cd}\right)
&=\frac{2}{\ell^2}(\xi_a\xi_b+f g_{ab}),\\
R&=6f/\ell^2,\qquad dF=d\star F=0 .
\end{aligned}
$$

The included polynomial calculation checks every component. Moving the cosmological term to the left fixes the required material stress,

$$
8\pi T^{\mathrm{medium}}_{ab}
=\ell^{-2}\left[2\xi_a\xi_b+(1-f)g_{ab}\right].
$$

Where $f>0$, this has velocity $u=\xi/\sqrt f$ and

$$
\boxed{\rho=\frac{3f-1}{8\pi\ell^2},\qquad
p_{\mathrm{fluid}}=\frac{1-f}{8\pi\ell^2},\qquad
\rho+3p_{\mathrm{fluid}}=\frac1{4\pi\ell^2}.}
$$

The background at $f=1$ is dust. For $f=1-2H$ these are exactly the density and pressure attributed to the hidden response in the provenance note. The electromagnetic stress is additional.

### A concrete matter realization

Take three comoving scalar labels $\Phi^I$ and $n=\sqrt{\det(g^{ab}\partial_a\Phi^I\partial_b\Phi^J)}$, in units with background $n=1$. An ordinary [comoving fluid action](https://arxiv.org/abs/1210.1561) gives pressure $n\rho'(n)-\rho(n)$. Choose

$$
I=\int dV_g\left[
\frac{R-2/\ell^2}{16\pi}-\frac{F_{ab}F^{ab}}{16\pi}
-\frac{3n^{2/3}-1}{8\pi\ell^2}\right].
$$

Vary $g,A,\Phi^I$ independently. On the desired solution choose the three-form of the labels to be
$d\Phi^1\wedge d\Phi^2\wedge d\Phi^3=\iota_{f\xi}dV_g$.
This local choice exists because the vector $f\xi$ is nonzero and divergence-free on $f>0$. In coordinates along the flow, the closed transverse volume density can be integrated into one of three transverse labels. It gives current $n u=f\xi$, hence $n=f^{3/2}$. This is evaluated **after** variation.

Pressure and energy density now have exactly the values above. Conservation holds because $\xi(f)=0$ and the stationary acceleration $a_b=\nabla_b\log\sqrt f$ obeys
$(\rho+p_{\mathrm{fluid}})a_b+\nabla_b p_{\mathrm{fluid}}=0$.
Together with current conservation this solves the local fluid equations. The construction supplies a covariant action for the required stress on the stationary patch.

**The cost is substantial.** The sound speed squared is $dp_{\mathrm{fluid}}/d\rho=-1/3$, the density is negative for $0<f<1/3$, and the stationary velocity ceases to exist at $f=0$. The tensor equation extends farther than this material interpretation, as also discussed by [Mars, §5](https://arxiv.org/pdf/gr-qc/0101021). This is a formal local realization. Stable dynamical PG matter, confinement and behavior through the ergoregion remain open. The action has no built-in preference for one $Z_0$.

## 5. What averaging different worlds does to the horizons

This calculation addresses an alternative in which the charge angle is allowed to vary. It compares tensor coefficients after identifying the same ordinary chart, axis, $\ell$ and signed spin parameter $a$ in every member. There is no canonical average of metrics at unrelated points. These identifications are part of the prescription.

Return to dimensionless variables. Hold $j=a^2/\ell^2$ fixed. Write $u_i=q_i^2=Q_i^2/\ell^2$, $m_i=M_i/\ell$ with nonnegative weights $w_i$ summing to one. The same null direction and background occur in every metric. The coefficient of $k^2$ is affine in $m_i,u_i$, so

$$
\bar g=g(\bar m,\bar u),\qquad
\bar m=\sum_i w_i m_i,\qquad \bar u=\sum_i w_i u_i .
$$

This average is taken in the regular, shared Kerr–Schild chart. Transforming each member to its own Boyer–Lindquist chart first would change the identification. At fixed $a$ the individual couplings $\varpi_i$ may have to differ to keep the inputs extremal. The test concerns a family of readings and need not be an orbit inside a single fixed-$\varpi$ geometry.

For $z=\tan\sigma$ the radial polynomial and extremality threshold are

$$
P_i(z)=(1+j-u_i)z^2-2m_i z+j+u_i,\qquad
m_*^2(u)=(j+u)(1+j-u)
=(j+\tfrac12)^2-(u-\tfrac12)^2.
$$

Take $0\le u_i<1$, positive masses and a regular rotating or charged threshold. The extremal states form the upper semicircle in the $(u-1/2,m)$ plane. An average of distinct points on a circle lies inside it. Algebraically,

$$
\boxed{
m_*^2(\bar u)-\bar m^2=
\sum_i w_i[m_*^2(u_i)-m_i^2]
+\operatorname{Var}_w(m_i)+\operatorname{Var}_w(u_i).}
$$

Expand the two squares to prove the identity. For individually extremal inputs the sum vanishes. The remaining deficit $\mathcal D$ is the sum of the variance of mass and the variance of **squared** charge. Each extremal polynomial is a positive multiple of a square. Unless all positive-weight readings have the same double root, their average is strictly positive. The mean metric has no radial Killing horizon. Opposite signs of the same charge with the same mass give identical metric coefficients and zero deficit.

### The cost of restoring and splitting a root

Let $\bar m_*=m_*(\bar u)$ and suppose extra matter shifts only the mass parameter at fixed $a,\bar u$. In units of length the two increments are

$$
\boxed{
\begin{aligned}
\delta M_{\mathrm{restore}}
&=\ell(\bar m_*-\bar m)=\frac{\ell\mathcal D}{\bar m_*+\bar m},\\
\delta M_{\mathrm{split}}
&=\ell\,\bar m_*(\cosh\chi-1).
\end{aligned}}
$$

Here $\mathcal D=\bar m_*^2-\bar m^2>0$ refers to the averaged extremal case. The first increment gives one double root. An additional positive second increment gives two distinct positive roots with $R_+/R_-=e^{2\chi}$. The candidate feedback law $\cosh\chi=A_0/R_0$ would have to supply **both** increments if applied after direct metric averaging. The comparison model by itself has no separate averaging stage, so this cost should only be included when that stage is actually posited.

These are mass-parameter budgets. Without a definition of energy on the compact world and a transport equation one cannot identify them with a conserved energy delivered from infinity. Holding $a$ fixed also differs from holding angular momentum fixed. In the flat interpretation a change $\delta M$ at fixed $a$ entails $\delta J=a\,\delta M$.

**A worked example.** Give equal weight to two extremal readings with $j=1/4$ and $u_1=1/4,\ u_2=3/4$. Both have $m=1/\sqrt2$. The average has $\bar u=1/2$ and $\bar m_*=3/4$.

| Step | Dimensionless mass | Roots in $z=R/\ell$ |
|---|---:|---|
| First input | $1/\sqrt2$ | Double at $1/\sqrt2$ |
| Second input | $1/\sqrt2$ | Double at $\sqrt2$ |
| Mean | $1/\sqrt2$ | None |
| Restore | $3/4$ | Double at $1$ |
| Split with $\chi=\log2$ | $15/16$ | $1/2$ and $2$ |

The first step costs $(3/4-1/\sqrt2)\ell\simeq0.04289\ell$. The second costs $3\ell/16$. The simple input illustrates why the energetic role of the surroundings needs its own equation.

## 6. The difference between charge measured by matter and charge inferred from gravity

For the same fixed-spin comparison, the frozen potential is linear in the signed charge. A detector coupled to the mean potential measures $Q_{\mathrm{vis}}=\sum_i w_i Q_i$. The metric retains $Q_{\mathrm{geom}}^2=\sum_i w_i Q_i^2$. Thus

$$
\boxed{Q_{\mathrm{geom}}^2-Q_{\mathrm{vis}}^2=\operatorname{Var}_w(Q_i).}
$$

This variance is different from the variance of $q_i^2$ in the horizon calculation. Equal positive and negative charges give the cleanest example. Their mean electric field vanishes, their gravitational charge term survives, and averaging those two identical metrics alone costs nothing in the horizon test.

**One explicit realization on a shared base.** Take fixed nonnegative weights, omit zero-weight channels and replace the electromagnetic term of §4 by

$$
I_{\mathrm{EM}}=-\frac{1}{16\pi}\int_{\mathcal B}
 \sum_i w_i F_{i\,ab}F_i^{ab}\, dV_g,\qquad F_i=dA_i .
$$

All fields see the same base metric. In the stationary solution take $F_i=Q_i F_1^{\mathrm{unit}}$, with $F_1^{\mathrm{unit}}$ the unit-charge field on this common geometry. The source-free equations are linear in the charge, and the stress is quadratic. Their sum supplies exactly the charge coefficient in the mean metric. The medium of §4 supplies the remaining stress on the stationary patch.

In the canonically normalized field basis $\widehat F_i=\sqrt{w_i}F_i$, the vector $(\sqrt{w_i})_i$ is unit length. Projecting onto it gives $F_{\mathrm{vis}}=\sum w_i F_i$. The orthogonal modes have total squared amplitude $\operatorname{Var}_w(Q_i)$ for the aligned solutions. Matter that couples only to the visible combination measures a single flux while gravity responds to all channels. The assumed detector coupling and the additional Maxwell species are physical hypotheses. No new charge species follow just from doubling the coordinates.

If the model allows **only one purely electric Maxwell field** with the prescribed potential and no additional stress, the observed flux must account for the entire squared charge coefficient. Then this averaging proposal requires zero variance in signed charge. A magnetic monopole is a different option testable by $\int F$. Changing the material stress is another option. A vanishing mixed loop alone cannot distinguish them.

## 7. What would decide the next step?

| PG question | Quantity to specify independently | Check on the result |
|---|---|---|
| Which world is selected? | A constraint or stationary law for $Z_0$ or a distribution over $Z$ | It must distinguish the stationary slices, all of which already have zero mean curvature. |
| Which stress is retained? | The fields seen by each detector and their action on the base | Compare electric and magnetic flux with the squared charge coefficient in the metric. Check covariant conservation. |
| Does feedback set sub-extremality? | Transported demands, weights, energy and angular momentum exchange before observing the horizons | Predict the mass increment and $R_+/R_-$. Aligned demands must give zero disagreement. |
| Does the full metric itself gravitate? | An eight-dimensional action and a stress with the mixed angular component | The Einstein choice requires $\operatorname{Ric}_{yv}=h_yj_v/(2U^2)$ and the remaining tensor equations. |

My recommended order is to keep the conditional four-dimensional base as the control case. Add one explicit retained matter sector and a selection mechanism. Require these to predict flux and horizon separation from independently supplied inputs. The full doublet can carry useful relations even if the gravitational action lives on the quotient. Neither the Einstein–Hilbert term alone nor the Pauli algebra chooses those inputs.

*Companions.* The detailed r494 review derives the causal, curvature, pairing and flux statements. The reduction sheet gives the parameter map and limits. The reproducibility archive contains the polynomial and tensor checks used here.

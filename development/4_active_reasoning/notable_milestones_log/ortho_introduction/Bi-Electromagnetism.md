# One connection, two electromagnetic readings

*Projective Gravity · 17 December 2026 · Research proposal and checks*

**Which part of the old bi-electromagnetism can we now build?** Start with a gauge potential on ordered pairs of events and sources. Evaluate it in both orders. The two values provide the diagonal entries of the old lepton connection. On an ordinary leaf only one entry has a field strength. On the complementary leaf the roles reverse.

There are three distinct tests. The P1 background passes the first. The second has an explicit conditional solution using the field guide's neutral gauge model. The third fails under the symmetries stated below.

| Question | Result |
|---|---|
| Can one formula and one rule for transport produce both readings? | Yes. Sections 1–3 construct them and identify the extra assumptions. |
| Can one rendering contain exactly one massless photon coupled to the correct lepton? | Yes, given the guide's charge assignments, kinetic terms and one of its two selections. Sections 4–5 count the modes. |
| Can the two exact frozen fields be restrictions of a single source-free Maxwell field of the full P1 metric? | No near the double quarter turn for the analytic profile if the four cyclic symmetries are kept. Sections 6–7 give the calculation. |

This note uses [Law I](Foundations-P1.html#law) unchanged. The neutral model, the internal interpretation of the rows and the proposed field action are research tests. They do not add a law.

For the minimal local electroweak alternative and its comparison with the older left–right model, see [the weak sector](Paired-Electroweak.html#electroweak).

The [metric weight](Doubled-Leaf-Metric.html#references) is $\lambda=\cosh^2(\xi/2)$ on the primary branch. Its mass coefficient is $2\lambda-1$.

## 1. What the older proposal asked for

In the field guide, §§XXII.9–11, the charged lepton and neutrino form a two-mode space. In the order $(\nu,e)$ put

$$
P_\nu=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
P_e=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
B=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

The ordinary charge is $Q_+=-P_e$ and the ortho charge is $Q_-=-P_\nu$, in units of the positive elementary charge. Then

$$
Q_++Q_-=-I,\qquad Q_+Q_-=0,\qquad B Q_+ B^{-1}=Q_-.
$$

**Neutrality is about what couples.** An ordinary electromagnetic field can be present right where the neutrino passes. Its minimal electric coupling vanishes because $Q_+\nu=0$. This leaves the weak interaction and possible higher moments as separate questions. The two readings may carry different fields even though their charge operators are complementary.

The guide treats the labels as internal. P1 supplies two geometric arguments for a field. Matching those arguments to the internal labels is the proposed bridge. Two four-dimensional metric blocks by themselves do not specify how a lepton transforms.

The question is therefore more specific than asking whether the geometry has two electric-looking terms. Can transport give the electron a phase on ordinary loops and the neutrino a phase on complementary loops, with just one Coulomb field available to an observer?

### Three operations worth keeping separate

| Operation | What it does |
|---|---|
| Antipode on one leaf | Exchanges the two normalized representatives $Z,-Z$ of one gravitational line. The aligned Maxwell field reverses sign. |
| Swap the ordered rows $E$ | Interchanges the two geometric arguments. The internal exchange $B$ is the proposed accompanying operation. |
| Change the selection while holding state labels fixed | Changes which generator is long-range in the neutral model. This can change a detector's response. |

Changing the names of both the apparatus and the system together gives the same prediction. To compare physical readings we must say which labels and couplings are held fixed.

## 2. A common scalar for the stationary fields

Use $\ell=1$ in the [advanced P1 chart](Doubled-Leaf-Metric.html#line). Let $z=(z_1,z_2)$ denote an ordered pair and $Ez=(z_2,z_1)$. Put

$$
\begin{aligned}
r&=\sin\sigma,& b&=\sin\alpha,\\
S&=r^2+\sinh^2y,&T&=b^2+\sinh^2\eta,\\
k&=d\tau+\sinh^2 y\,d\varphi,&
\tilde k&=d\tilde\tau+\sinh^2\eta\,d\tilde\varphi .
\end{aligned}
$$

Here $r,b$ are dimensionless radial scales. With rotation, $r$ alone does not give the area of an enclosing sphere. The two positive-orientation solutions in their aligned gauges are

$$
A_1=-b\,\frac{\sin\sigma\cos\sigma}{S}\,k,\qquad
A_2=-r\,\frac{\sin\alpha\cos\alpha}{T}\,\tilde k=E^*A_1.
$$

The amplitude of each solution is the opposite radial scale. They have a symmetric generating function,

$$
\boxed{\Psi(r,b)=rb,\qquad q_1=\partial_r\Psi=b,\qquad q_2=\partial_b\Psi=r.}
$$

Consequently

$$
A_1=-\frac{r}{S}\,\partial_\sigma\Psi\,k,\qquad
A_2=-\frac{b}{T}\,\partial_\alpha\Psi\,\tilde k.
$$

The same result has a simpler multiplicative form,

$$
\boxed{
A_1=-\Psi\frac{\cos\sigma}{S}\,k,\qquad
A_2=-\Psi\frac{\cos\alpha}{T}\,\tilde k .
}
$$

Changing the order preserves the common factor and changes the one-form it multiplies. In this gauge the trigonometric difference between the two voltage coefficients comes entirely from their respective rows.

This is a stationary identity in the displayed gauge. $\Psi$ is neither the electrostatic potential nor a replacement for the propagating photon. On a regular ordinary enclosing sphere $|Q_1|=\ell b$ is a Maxwell flux measurement. The second row has amplitude $\ell r$. Interpreting it as a total charge requires a suitable enclosing surface, particularly on the continued hyperbolic section.

### What assumption would force this product?

Suppose $q_1=f(b)$ and $q_2=g(r)$ on an open product domain. Ask that the one-form on the space of scales

$$
\omega=f(b)\,dr+g(r)\,db
$$

be the differential of one function. This is a reciprocity condition. A small rectangle traversed along the two changes in opposite orders must give the same integrated response. It requires

$$
g'(r)=f'(b)=c,\qquad
\Psi=crb+c_1r+c_2b+c_0 .
$$

Independence of $r$ and $b$ makes $c$ constant. Requiring zero amplitude at zero opposite scale removes $c_1,c_2$. The measured normalization sets $c=1$. Thus within this class, the product is forced up to an irrelevant constant. **Exchange symmetry alone** would allow, for example, $q_1=b^3$ and $q_2=r^3$. The reciprocity condition would reject that pair. It is a new testable assumption about how to relate the family of solutions. It does not follow from the two leaf Maxwell equations alone.

Use the two scales on monotone patches and extend the trigonometric formulas through the equatorial turn. At $(\sigma,\alpha)=(45^\circ,30^\circ)$ the amplitudes are $(1/2,1/\sqrt2)$. The complementary signed mass coefficient is zero at this event, yet its electric amplitude remains nonzero.

<!--PAIR_DEMO-->

## 3. Build one connection on ordered pairs

Let $L$ be an electromagnetic complex line bundle over the regular ordered configurations. In a local frame choose its connection to be $d+i e A_1$, with $e>0$. The plus sign corresponds to a negative unit charge in the convention $D=d-i e\,\mathcal A$. The electromagnetic bundle and the gravitational line $[Z]$ in Law I(a) have different roles.

To each unordered pair attach two fibers,

$$
\mathcal W_{\{z,Ez\}}=L_{Ez}\oplus L_z .
$$

For the calculation this simply means keeping two slots, one for each order. It is a direct image along a two-sheeted covering on patches where row exchange acts freely. The unordered pair is bookkeeping for this construction. No further quotient of physical spacetime is postulated. Choosing the order of the slots identifies them locally with the guide's $(\nu,e)$ basis.

Transport along a path of pairs transports one component along $z$ and the other along $Ez$ using the **same connection**. In the ordered frame the Hermitian potential is

$$
\boxed{
\mathcal A_{\mathrm{bi}}
=Q_+ A_1+Q_- A_2
=-\begin{pmatrix}A_2&0\\0&A_1\end{pmatrix}
=-\frac{A_1+A_2}{2}I+\frac{A_1-A_2}{2}\Gamma,\quad
\Gamma=P_\nu-P_e .
}
$$

The trace contains the sum of the two potentials. The traceless part records which ordering sees which field. Exchange gives $E^*\mathcal A_{\mathrm{bi}}=B\mathcal A_{\mathrm{bi}}B^{-1}$. A change of gauge $A_1\mapsto A_1+d\lambda$ changes the other entry by $d(\lambda\circ E)$, as required. Taking the sum alone would discard the relative coupling.

Write $i_1$ for inclusion with the second row held fixed and $i_2$ for the reverse. On the first inclusion all second-row differentials vanish. On the second inclusion all first-row differentials vanish. With $a_i=i_i^*A_i$,

$$
i_1^*\mathcal A_{\mathrm{bi}}=Q_+a_1,\qquad
i_2^*\mathcal A_{\mathrm{bi}}=Q_-a_2 .
$$

These potential equalities use the chosen frames. For loops in a trivializing patch the transport matrices are

$$
\begin{aligned}
\mathcal U_1(C_1)&=\operatorname{diag}\left(1,\exp[-i e\oint_{C_1} a_1]\right),\\
\mathcal U_2(C_2)&=\operatorname{diag}\left(\exp[-i e\oint_{C_2} a_2],1\right).
\end{aligned}
$$

**The same rule that keeps a phase on one slot leaves the other slot untouched.** This realizes the loop criterion of Entry 690 for minimal electric coupling. It requires the identification of the slots with matter and a connection preserving those slots in the electromagnetic sector. Holding $\alpha$ fixed alone could never distinguish an electron from a neutrino.

**A quotient requires a coupling rule.** The calculation used fixed translation labels as well as fixed source angles. The entire matrix connection does not automatically descend through the two complementary translations. On the ordinary fixed-source surface $A_2$ has vertical components, and its coefficient varies along the ordinary row. If a representative winds through those translations, the second slot can pick up a phase. One precise prescription is to keep $P_e\mathcal A_{\mathrm{bi}}P_e$ as the ordinary electromagnetic coupling, extending by zero on $P_\nu$, and reverse the choice for the other reading. The retained potential is horizontal and translation independent in these gauges. This is a reduction of the coupling. Both matter states remain. Deriving that reduction from the observer dynamics is a separate task.

### What is still independent?

There is one recipe for transport. A general connection can still have independent data on the two orderings, especially because $U>0$ and $U<0$ are disconnected in the regular chart. The stationary formula in §2 relates these data for the background. Counting freely propagating fields requires equations of motion.

There is a local obstruction to interpreting the simultaneous diagonal matrix as one fixed internal $U(1)$. At a pair where both intrinsic field strengths are nonzero, curvature on a tangent plane of the first row spans $Q_+$ and on a plane of the second spans $Q_-$. The two matrices are linearly independent. A change of frame conjugates both at once and preserves that dimension. A connection taking values in a single fixed generator would span at most one. A single scalar-valued one-form $A_1+A_2$ can reproduce the geometric pullbacks but cannot by itself change which matter states carry charge.

### Where could weak transitions enter?

The two diagonal projectors together with a discrete exchange admit an Abelian connected group with a discrete swap. Allowing continuous Hermitian generators that mix the slots enlarges the available algebra to $\mathfrak u(2)$. The size of this algebra does not fix the gauge group of the complete particle model.

The full rank-two connection can include an off-diagonal complex one-form $\omega$,

$$
\mathcal A_{\mathrm{parent}}=
\begin{pmatrix}-A_2&\omega\\\bar\omega&-A_1\end{pmatrix},\qquad
\mathcal F=d\mathcal A_{\mathrm{parent}}-i e\,\mathcal A_{\mathrm{parent}}\wedge\mathcal A_{\mathrm{parent}}.
$$

For $T_+=|\nu\rangle\langle e|$, $[Q_+,T_+]=T_+$ and $[Q_-,T_+]=-T_+$. A transition between the two slots carries a unit of charge with the opposite sign under the other reading. This is the guide's reason to investigate the charged weak interaction here. A discrete swap and two diagonal fields do not force the transition field to exist. A local frame rotation of the diagonal connection cannot generate genuinely new noncommuting transport. An independent interaction, the correct chiral representation and dynamics are still required.

On the projective spacetime, a sign change of $F$ around the partner identification requires compatible charge conjugation or another global prescription. It is distinct from $B$, which permutes charge slots. The local construction does not settle that global matter problem.

## 4. Which photon propagates?

A simple way to count photons is to ask which gauge directions leave the condensates fixed. The guide's early two-mode matrix classifies couplings. Its later neutral model supplies a mass operator. These answer different questions. For example, preserving a complex ray in $U(2)$ permits a phase along it and a phase on its complement. Fixing a nonzero vector including its phase leaves only the complementary phase.

Use the guide's three neutral gauge potentials in a canonically normalized basis $\mathbf V=(W^3,B_R,B_X)^T$. The neutral generators are $T_{3\Pi}$ in the weak doublet, $R$ in the complementary sector and $X$ in the center. The minimal model of §XXIII.9 needs only $U(1)_R$ for that second neutral generator. A full $SU(2)_R$ with additional charged bosons is a distinct extension.

### Count the null directions

Write the three possible constraints on the neutral fields as the rows of $H$. This is the neutral mass benchmark of §§XLII.143, 153–154, allowing both alternative selectors as a stress test. Couplings and $\kappa$ are positive. The nonnegative amplitudes $v_+,v_-$ are order parameters, independent of the radial source angles.

$$
H=
\begin{pmatrix}
\kappa g&-\kappa g_R&0\\
0&v_+g_R&-v_+g_X\\
0&v_-g_R& v_-g_X
\end{pmatrix},
\qquad M^2=\tfrac12 H^T H .
$$

With a single selector of sign $\epsilon=\pm1$, the only massless direction is

$$
n_\epsilon=e\left(\frac{\epsilon}{g},\frac{\epsilon}{g_R},\frac{1}{g_X}\right)^T,\qquad
e^{-2}=g^{-2}+g_R^{-2}+g_X^{-2}.
$$

Multiplication by the couplings gives $Q_\epsilon=X+\epsilon(T_{3\Pi}+R)$. On the lepton doublet $X=-I/2$, $T_{3\Pi}+R=\Gamma/2$ in the corresponding chiral blocks. Thus the photon couples to the exact charge matrices of §1. In ordinary language the first selection leaves $Y/2=X+R$, then $Q_+=T_{3\Pi}+Y/2$. The central charge and the representation assignments are inputs from the guide.

An experiment with *both* fixed independent selectors in one vacuum gives

$$
\boxed{\det M^2=\frac12\kappa^2v_+^2v_-^2g^2g_R^2g_X^2 .}
$$

| Nonzero selectors in this model | Rank of $M^2$ | Massless neutral modes |
|---|---:|---:|
| Neither | 1 | 2 |
| Ordinary only | 2 | 1 |
| Ortho only | 2 | 1 |
| Both independent constraints | 3 | 0 |

Thus interpreting the two generally nonzero P1 amplitudes as $v_+,v_-$ would destroy the photon in this benchmark. A pair of field values can coexist with a single selection. Two independent symmetry-breaking constraints give a different physical situation. The determinant test does not apply to a correlated rotation of one selector or two aligned condensates with the same stabilizer.

<!--MODE_DEMO-->

### Couple the P1 fields directly

There is an explicit neutral background that connects the old mass calculation to both P1 fields. In the chosen gauges set

$$
\boxed{\mathbf V=n_+ A_1+n_- A_2.}
$$

On a lepton the combination $gT_{3\Pi}V_1+g_R R V_2+g_X X V_3$ is precisely $e\mathcal A_{\mathrm{bi}}$. The ordered exchange on the neutral triplet acts by $\operatorname{diag}(-1,-1,1)$. It swaps $n_+$ and $n_-$ and leaves the central direction unchanged.

After conditioning, $i_1^*\mathbf V=n_+a_1$ while $i_2^*\mathbf V=n_-a_2$. Use the matching mass operator for each selection. In the linear neutral sector each exterior field satisfies

$$
\nabla_\mu\mathbf F^{\mu\nu}-M_\epsilon^2\mathbf V^\nu
=n_\epsilon\nabla_\mu f_\epsilon^{\mu\nu}-(M_\epsilon^2n_\epsilon)a_\epsilon^\nu=0,
$$

where $f_\epsilon=da_\epsilon$ is the selected Maxwell field. Here $\mathbf F=d\mathbf V$ in the commuting sector. The first term vanishes by the P1 Maxwell identity, the second by the kernel. Since $n_\epsilon$ has unit norm, the summed kinetic stress on the leaf is exactly **one** Maxwell stress at the same normalization. There is no additional factor of two. Additional matter, scalar background energy and any massive modes would have to be accounted for separately.

There is a useful consistency check on the order of operations. Acting with the ordinary mass operator before restriction would give $M_+^2\mathbf V=(M_+^2 n_-)A_2$, generically nonzero. The construction uses the two different restrictions and their corresponding kernels. It does not put two freely propagating photons into one vacuum.

This is a local background solution for the conditional neutral equations with constant selectors, vanishing charged gauge components and no exterior currents. It does not solve for the condensates or establish a common eight-dimensional gauge action.

### What happens to the unused photon direction?

Two orthogonal **lepton projectors** need not give two orthogonal **gauge vectors**. Their kinetic overlap is

$$
n_+^T n_-=e^2(g_X^{-2}-g^{-2}-g_R^{-2}).
$$

The guide imposes zero overlap in its numerical example. With $\sin^2\theta_W=0.23129$, $\alpha_{\mathrm{em}}^{-1}=127.930$, $v_+/\kappa=20$, $v_-=0$, the squared projections of $n_-$ in the ordinary basis are

| Ordinary mode | Squared projection of the ortho direction |
|---|---:|
| Photon | 0 |
| $Z$ | 0.302363 |
| $Z'$ | 0.697637 |

These are overlaps of normalized field directions, not decay probabilities or measured particle fractions. The guide's alternative in §XXIII.10 omits the extra neutral direction from the local description. The displayed spectrum instead retains it as a heavy local field. A theory must choose between those prescriptions. Kinetic mixing would require redoing the normalization and overlap calculation.

## 5. What a detector could distinguish

With canonical kinetic terms, probe two conserved currents with coupling vectors $j_a,j_b$ in the neutral sector. In a local flat comparison using spacelike momentum magnitude $k$, the long-range residue is

$$
\lim_{k^2\to0} k^2\,j_a^T(k^2 I+M^2)^{-1}j_b
=(j_a^T n_\epsilon)(n_\epsilon^Tj_b).
$$

One massless mode gives a rank-one response if some probe couples to it. With the stated lepton charges, in the order $(\nu,e)$ the two residue matrices are

$$
\mathcal R_+=e^2\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
\mathcal R_-=e^2\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

This gives Entry 676 a practical meaning. A neutrino can have a short-range neutral interaction and a mass without acquiring an ordinary Coulomb pole. A truly simultaneous second unscreened photon coupling to the complementary charge would add a second independent residue. In the guide's quark assignment $X=1/6$, the ortho charges of $(u,d)$ are $(-1/3,2/3)$. This would give protons zero and neutrons one unit of ortho charge, hence a long-range force on ordinary neutral matter with neutrons if the field and coupling were present. That is a different proposal from a single active photon per selection.

The labels of the two slots are exchanged along with a complete physical relabeling. In that case the residue matrices are conjugate descriptions of the same measurement. Distinguishing two preparations requires a rule for how states and apparatus are carried between them. P1 does not establish such a physical passage through $U=0$.

### Weak parity and the complex line

The charge projectors can participate in the guide's parity-conjugate spin construction, as checked in [the previous note](Exchange-and-Charge.html#matter). A charged weak vertex also needs the guide's chiral gate. The neutral background does not choose that gate. The complex gravitational line explains the postulated gravitational pairing. Its continuous phase can parameterize a fiber, but merely writing $d\psi$ yields zero local curvature. Producing a physical electromagnetic connection still requires a law for comparing nearby fibers.

## 6. What equations should hold upstairs?

The ordinary eight-dimensional Maxwell action weighs every component of $F$ using $\mathbb G$. For $A=A_1+A_2$ the mixed components of $dA$ give the [nonzero current](Exchange-and-Charge.html#current). Writing a matrix instead leaves each diagonal channel subject to its own divergence in an ordinary commuting vacuum theory. The next section tests whether any other stationary mixed terms can repair the Abelian lift.

**A different, explicitly conditional action.** Let $F_{11},F_{22}$ be the components with both legs in the first or both in the second row. A local test action for a single one-form $A$ on the ordered space is

$$
I_{\mathrm{rows}}=-\tfrac14\int d^8z\,ST
\left(F_{11\,ij}F_{11}^{ij}+F_{22\,ab}F_{22}^{ab}\right),
\qquad F=dA .
$$

Use the two inverse blocks to raise the respective indices. Vary with compact support at fixed geometry. Since $T$ is independent of the first row and $S$ of the second, the equations are exactly

$$
\partial_i(S F_{11}^{ij})=0,\qquad
\partial_a(T F_{22}^{ab})=0.
$$

The P1 sum solves these two equations. This is a gauge-invariant realization of the conditional rule for the field strengths. It leaves mixed transport undetermined. In particular $A\to A+d_1\lambda_1+d_2\lambda_2$ leaves both pure blocks unchanged even for independent functions of both rows. Here $d_i$ differentiates in one row. This action alone cannot tie radiation in both rows together. It is a test functional, not an additional Law I gravity or matter term.

There is a useful sharp boundary. With a constant nonzero coefficient multiplying the usual mixed Maxwell kinetic term, the pure divergences already vanish on the prescribed data. The remaining equations require precisely the vanishing mixed divergence tested below. A small constant coefficient faces the same exact obstruction. A different constitutive law, additional degrees of freedom, currents, or modified symmetry assumptions would change the test.

**A coupled model.** The [paired matter action](Bi-EM-Action.html#action) adds two scalar vectors to a single $U(2)$ connection and gives one combination of mixed curvatures its own weight. In its stationary aligned sector the equations select complementary charge directions and force a common slope for the two charge amplitudes. The derivation uses radial conformal flow as an input. A [mixed loop](Bi-EM-Action.html#controls) exhibits the residual freedom. This construction and the neutral mass calculation in §4 address separate questions.

## 7. The double quarter turn tests a vacuum lift

**Local result.** Use analytic P1 with fixed $\lambda\ge1$ in the regular chamber $U>0$. In a neighborhood of

$$
\sigma=\alpha=\pi/4,\qquad y=0,\qquad \eta\ne0
$$

there is no smooth Abelian two-form that simultaneously

1. preserves the four cyclic translations $(\tau,\varphi,\tilde\tau,\tilde\varphi)$,
2. gives the specified Maxwell curvatures on **every** local first-row and second-row slice, and
3. satisfies $dF=0$ and $\nabla_A F^{AB}=0$ for the full paired metric.

This strengthens the test of the particular sum in the preceding note. It allows arbitrary mixed components consistent with the first two requirements and closure. At this point $S=1/2$, $T=1/2+\sinh^2\eta$ and $U=\sinh^2\eta>0$. The obstruction occurs away from the chamber boundary. Requiring only the physically selected field in each chamber would be a weaker problem.

### Proof, part 1. What closure permits

Use $x=\sigma$, $p=\alpha$, $v=\eta$, $s=\sin^2x$, $t=\sin^2p$, $h=\sinh^2 y$, $j=\sinh^2 v$. In addition to $U=j-h$, $S=s+h$, $T=t+j$, define

$$
D=s+t\cos2x-(2\lambda-1)\sin2p\,P(x),\quad P(x)=\sin x\cos2x,\quad
V=D+j,\quad N=D+h.
$$

Use constants $a_1,a_2$ to multiply the prescribed fields, both one in the stated example. Write

$$
A=a_1\cos p\sin x\cos x,\qquad C=a_2\cos x\sin p\cos p .
$$

Here $A,C$ are scalars. The mixed part of $d(a_1 A_1+a_2 A_2)$ is $-(A/S)\,dp\wedge k-(C/T)\,dx\wedge\tilde k$. Any alternative closed lift differs from this known full field by a closed, purely mixed form $K$.

Let $u^I=(\tau,\varphi)$, $w^J=(\tilde\tau,\tilde\varphi)$. Closure and translation symmetry imply, locally,

$$
\begin{aligned}
K={}&m\,dx\wedge dp+r_0\,dx\wedge dv
+b_0\,dy\wedge dp+w_0\,dy\wedge dv\\
&+\sum_I du^I\wedge df_I(p,v)
+\sum_J dg_J(x,y)\wedge dw^J
+\sum_{I,J}c_{IJ}\,du^I\wedge dw^J .
\end{aligned}
$$

Indeed contraction with one cyclic vector gives a closed one-form on the opposite row, independent of the first. Contraction with two gives a constant. The first four functions may depend on all four noncyclic variables. We will not even need their remaining closure constraints.

### Proof, part 2. Remove cyclic freedom

Let $J^B=\partial_A(ST F^{AB})$, the **densitized** divergence. The pure rows already solve their equations. Define $l=(-h,1)$, $m_1=(s,1)$, $\tilde l=(-j,1)$, $m_2=(t,1)$ in the respective cyclic planes and use $c(a,b)=a^T c b$. Set $f_h=f_\varphi-h f_\tau$ and $g_j=g_{\tilde\varphi}-j g_{\tilde\tau}$.

From $J^\tau-sJ^\varphi=0$ and $J^{\tilde\tau}-tJ^{\tilde\varphi}=0$, multiplying by $U/S$ and $U/T$ respectively, the inverse blocks give

$$
\begin{aligned}
0&=\partial_p[N\,\partial_p f_h+c(l,m_2)]-U\,\partial_v^2 f_h,\\
0&=\partial_x[V\,\partial_x g_j+c(m_1,\tilde l)]+U\,\partial_y^2 g_j .
\end{aligned}
$$

In the first equation compare the independent functions $1,s,P(x)$ of $x$. The last two coefficients force both $\partial_p(\cos2p\,\partial_p f_h)$ and $\partial_p(\sin2p\,\partial_p f_h)$ to vanish. Thus $\partial_p f_h=0$. In the other equation compare $1,t,\sin2p$ as functions of $p$. The corresponding pair of functions of $x$ is $\cos2x,P(x)$. Their Wronskian is $\cos x\cos^2 2x$, nonzero on a dense set. Thus $\partial_x g_j=0$ by continuity.

Varying $h,j$ then separates the two components of each vector. The remaining equations force the first column and first row of $c$ to vanish and give $f_I=a_I v+\mathrm{const}$, $g_J=d_J y+\mathrm{const}$. The remaining entry $c_{\varphi\tilde\varphi}$ contributes only terms whose relevant derivatives vanish.

### Proof, part 3. The forced residual

Put $L=s a_\tau+a_\varphi$, $R=t d_{\tilde\tau}+d_{\tilde\varphi}$. Four necessary equations reduce to

$$
\begin{aligned}
J^\varphi&=\partial_p(C-Nm)+\partial_v(Ur_0),\\
J^{\tilde\varphi}&=\partial_x(A+Vm)+\partial_y(Ub_0),\\
J^x-VJ^\varphi&=V_p(C-Nm)-\partial_p(NA)+V_v Ur_0+U_v L,\\
J^p-NJ^{\tilde\varphi}&=N_x(A+Vm)-\partial_x(VC)+N_y Ub_0+U_y R.
\end{aligned}
$$

Set $x=\pi/4$, $y=0$ while **keeping $p,v$ variable**. Then $N=1/2$, $V=1/2+j$, $V_p=N_y=U_y=0$ and $d=N_x=\cos2p+\sqrt2(2\lambda-1)\sin2p$ is nonzero near $p=\pi/4$. The last two equations must vanish. They prescribe

$$
Ur_0=-\frac{a_1\sin p}{4\sinh2v}-L,\qquad
m=\frac{C-A}{V}-\frac{C}{d}.
$$

Their tangential derivatives are now fixed. Insert them in the first equation, differentiate along $p,v$, then set $p=\pi/4$. This gives

$$
\boxed{J^\varphi=\frac1{2\sqrt2}
\left(\frac{a_1}{\sinh^2(2v)\cosh(2v)}
+\frac{a_2}{2(2\lambda-1)^2}\right).}
$$

For the prescribed positive orientations this is strictly positive. Reversing one sign can cancel it at most at isolated values of $|v|$, never throughout an open interval. This is a **forced residual after imposing other vacuum equations**. It is not the value of $J^\varphi$ for the unmodified sum, whose angular terms vanish at the double quarter turn and whose radial current does not.

The calculation relies on an analytic neighborhood, not just the value of $D$ at a point. It also applies to a two-cap construction if that neighborhood is inside its analytic belt. It excludes neither time-dependent lifts nor nonlinear or non-Abelian dynamics, and makes no claim that P1 requires a vacuum Maxwell law in eight dimensions.

## 8. What survives and what to test

**The proposed unification** is one rule for transport on ordered configurations, two internal readings, and one massless electromagnetic mode per selected spacetime. The common scalar relates the two stationary profiles. The connection describes phases and the internal charges. The mass operator counts massless modes. Each does a different job.

The [paired action](Bi-EM-Action.html) supplies the stationary connection and constrains one mixed response. A decisive next test is to perturb the stationary family. Give a compactly supported perturbation on one ordering and calculate the gauge-invariant response in the other. The conditional row action alone leaves that response independent. An actual common dynamics must specify it, with the correct current conservation, a consistent partner sign rule and no unwanted long-range force. A proposed completion can also relax the demand that both passive and active frozen fields be fixed in every chamber. The double-quarter-turn test identifies precisely why that change matters.

### Sources and checks

- *Projective Gravity* v45.6 field guide, §§XXII.9–11, XXIII.6–10 and XXVI.10–11 for the two-mode connection, chiral gate, stabilizers and the difference between rotating a frame and generating curvature. §§XXXVII.10, XLII.12, XLII.143–144 and XLII.153–154 give the charge assignments, neutral mass benchmark and detector interpretation. The numerical inputs reproduce the guide's example.
- [P1 metric](Doubled-Leaf-Metric.html#line), [rotating Maxwell calculation](Mass-Descent.html#moments), [earlier mixed current and transverse model](Exchange-and-Charge.html#current) and [Law I(a)](Foundations-P1.html#law).
- For conventional comparisons see the [Particle Data Group electroweak review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf), [Brahmachari and Raychaudhuri on kinetic mixing and symmetry breaking](https://arxiv.org/abs/1409.2082) and [Pan et al. on basis independence](https://arxiv.org/abs/1807.11363). The P1 construction and the local obstruction are calculations for this project.
- Run [bi_em.py](checks/bi_em.py) with Python, SymPy and NumPy. It checks the scalar identities, charge matrices, neutral determinant, eigenvectors, both intrinsic Maxwell divergences, the raised mixed components and the residual. The local argument about the form of a closed correction and the independence of the radial functions is given in §7.

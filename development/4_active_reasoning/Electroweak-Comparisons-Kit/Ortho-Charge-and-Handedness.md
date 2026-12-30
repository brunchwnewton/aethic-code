# The missing hand and the second charge

**Research note for Paper II, R1514 · 30 December 2026**

The question in Entry 482 is unusually precise. Can each neutrino carry a unit of ortho-charge, each charged lepton carry none, and each quark carry just enough to complete one unit? Entry 483 asks if this also explains the missing hand of the neutrino. These are different tests. One can pass the first for both hands and identify exactly which extra operation the second would require.

**Verdict.** Within the paper's chosen representation one can construct all four electroweak gauge directions, their different actions on the two hands, a neutral mass link, and a complementary charge satisfying the old unit rule. A simple selection rule excludes a direct right-handed charged current. The theory still needs an explanation of why that selection rule applies to physical gauge connections, why internal parity tracks spacetime chirality, and which states actually propagate. A right-chiral neutrino field remains possible.

This note separates deductions within the representation from proposed physics. It also gives a counterexample to identifying the complementary charge with the spare photon direction of Paper II.

## 1. Which radius is involved?

Read Paper II's “Equal footing”, Proposition 30, “Neither, radius, charge, both”, “What holds the lift”, “Charges in thirds” and “Three names” together. See also Entries 482–484, 620, 675–678, 762–763 and 1179–1182 for the motivation. The relevant distinctions are these.

1. In a nonrotating charged metric the expression $r^2-2Mr+Q_g^2$ becomes $r^2-2\lambda rQ_g+Q_g^2$ if $M=\lambda Q_g$. That numerator is symmetric under exchange of $r$ and $Q_g$ in geometrized units. An exchange can move through a family of solutions. A metric also has denominators, angular factors, boundary conditions and a choice of independent coordinates. Symmetry of this polynomial alone does not interchange the full field equations. The mass convention here is local to that argument.
2. The active-space lift has a complex two-dimensional component space $E$. After a choice of reference and of electromagnetic direction, call an orthonormal basis $r,c$. The photon fixes the first line and acts on the second. Reading the two lines as radius and charge is motivated by the charged-body construction. In the formulas below $r$ names a **basis vector**. The number $n_r$ says whether the exterior product contains that vector. It has no units of length.
3. The affine scale of a null lift, the radius of the four-dimensional cone, a physical distance from a star and the radius $\ell$ of a leaf have distinct definitions. Nothing in the occupation algebra measures any of these quantities.
4. Earlier bi-electromagnetism allowed two field readings on different reductions. A second generator on matter is a necessary ingredient for a second charge interpretation. Identifying its connection with a particular swapped field would also require a field action, a transport rule across references and a matching of source currents and fluxes. None follows merely from the two-component labeling. Ordinary electric–magnetic duality of a Maxwell field is another operation again.

In particular a neutrino can be electrically neutral while crossing every possible radial position. The assertion “the left neutrino is radius” has the precise operational meaning that the weak transition can exchange its internal basis vector for the electrically charged one.

## 2. Reconstruct the family once

Use the paper's space $\Lambda^\bullet(E\oplus pC)$, where $p$ is the reference line and $C$ has complex dimension three. The subspace of level $k$ is $\Lambda^\bullet E\otimes p^k\otimes\Lambda^k C$. Write $n_r,n_c\in\{0,1\}$ for the two occupations and $N=n_r+n_c$. The convention is $Q=T^3_L+Y$, in units of positive elementary charge. The determinant-one choice and the photon fixing $r$ give

$$
Q=\frac{k}{3}-n_c,\qquad T^3_L=\frac{n_r-n_c}{2},\qquad
Y=\frac{k}{3}-\frac{N}{2},\qquad B-L=\frac{2k}{3}-1.
$$

The factor $p^2$ shifts a lepton's electric charge by $2/3$ and $\Lambda^2 C$ has three states. Thus $k=0$ gives leptons and $k=2$ quarks. The other levels $k=3,1$ are their conjugates. Both the exterior-algebra prescription and the assignment of odd total degree to left chirality are inputs. In the following table the neutral singlet $N_R$ is a permitted slot. The theory need not populate every slot.

| Occupied components | Lepton | $Q$ | $Y$ | Quark, each color | $Q$ | $Y$ | $T^3_L$ |
|---|---|---:|---:|---|---:|---:|---:|
| neither | $N_R$ | 0 | 0 | $u_R$ | $2/3$ | $2/3$ | 0 |
| radius | $\nu_L$ | 0 | $-1/2$ | $u_L$ | $2/3$ | $1/6$ | $1/2$ |
| charge | $e_L$ | $-1$ | $-1/2$ | $d_L$ | $-1/3$ | $1/6$ | $-1/2$ |
| both | $e_R$ | $-1$ | $-1$ | $d_R$ | $-1/3$ | $-1/3$ | 0 |

**Why the quark is related to a lepton.** The same internal four-state pattern occurs twice, once without a color label, once shifted and tripled. In the proposed construction a full-rank mean record $M=WW^\dagger$ admits a change of factors $W\mapsto WV^\dagger$. General unitary mixing preserves the mean and can spoil the null condition on the individual columns. This makes the hidden labels properties of a factorization. Identifying their transformations with physical color is a further step. A quark has fractional electric charge and color. A coherent mixture of the listed leptons cannot have those quantum numbers.

## 3. All four gauge directions, with their actual selection rules

Write $a_r^\dagger,a_c^\dagger$ for exterior multiplication, with adjoints the contractions. These are operators on internal labels. They do not add particles to the apparatus. A complex-linear frame generator $A$ on $E$ acts by

$$
d\Lambda(A)=\sum_{ij}a_i^\dagger A_{ij}a_j,\qquad
[N,d\Lambda(A)]=0 .
$$

It preserves exterior degree. The raising and lowering operations are

$$
L_+=a_r^\dagger a_c,\qquad L_-=a_c^\dagger a_r .
$$

On $c$ the first contraction removes $c$ and the exterior multiplication supplies $r$. On $1$ there is no $c$ to remove. On $r\wedge c$ a second $r$ would be repeated and the wedge vanishes. So the charged current joins $e_L$ to $\nu_L$ and $d_L$ to $u_L$. The two right states remain singlets. The central phase of the frame can still act on the occupied pair, so $e_R$ couples to the photon and to the $Z$.

Let $s=\sin\theta_W$, $c_W=\cos\theta_W$ and $g_Z=g/c_W$. With the usual kinetic normalization and electromagnetic coupling $e=gs$, the Hermitian connection may be written

$$
\mathcal A=e A_\gamma Q+g_Z Z(T^3_L-s^2Q)
  +\frac{g}{\sqrt2}(W^+L_++W^-L_-).
$$

Here $W^\pm=(W^1\mp iW^2)/\sqrt2$, $A_\gamma=sW^3+c_W B_Y$, $Z=c_W W^3-s B_Y$. With $D=d+i\mathcal A$ the curvature is $\mathcal F=d\mathcal A+i\mathcal A\wedge\mathcal A$. The commutator term matters even in the neutral projections when $W^\pm$ are present. Four real potentials correspond to one photon, one $Z$ and a complex charged pair.

| Lepton | Photon coefficient divided by $e$ | $Z$ coefficient divided by $g_Z$ | Direct $W$ partner |
|---|---:|---:|---|
| $\nu_L$ | 0 | $1/2$ | $e_L$ |
| $e_L$ | $-1$ | $-1/2+s^2$ | $\nu_L$ |
| $e_R$ | $-1$ | $s^2$ | none |
| $N_R$ | 0 | 0 | none |

**What is settled.** This supplies the representation and possible gauge couplings. The archive has constructions of local connections from multiple references. A representation of any chosen field leaves the actual field undetermined. One can import a Yang–Mills kinetic term, a Higgs doublet and Yukawa couplings to get the standard dynamics. The active construction has candidate doublets and selection rules, including the date-dependent departure with the specified tilt. It has yet to select the physical kinetic terms, vacuum, couplings, masses and quantum corrections, or to transport the explicit charged solution into all four physical potentials. A massive exchange also depends on the wave operator, background and boundary conditions. A $Z$ generator by itself supplies no Yukawa Green function.

## 4. Where the other hand would live

There is an explicit second triple on the *same* exterior algebra,

$$
R_+=a_c a_r,\qquad R_-=a_r^\dagger a_c^\dagger,\qquad
T_R^3=\frac{1-N}{2}.
$$

The triples commute and obey $[L_+,L_-]=2T_L^3$, $[R_+,R_-]=2T_R^3$. The second exchanges the two even states. It would connect $e_R$ with $N_R$ and $d_R$ with $u_R$. Its obstruction is exact,

$$
[N,R_\pm]=\mp2R_\pm.
$$

**Conditional selection theorem.** If ordinary gauge changes are induced by complex-linear changes of the two lifts, every such change preserves $N$. It cannot contain $R_\pm$. Preserving parity alone would allow them. Conversely allowing transformations that mix multiplication and contraction supplies the second algebra. The neutral combination reads

$$
Q=T_L^3+T_R^3+\tfrac12(B-L).
$$

This is the familiar left–right charge identity. The useful question specific to this program is whether the selection of an ordinary complex structure restricts the actual transported connection to the degree-preserving subgroup. A local choice of complex structure without a compatible transport law would be insufficient.

**An exact test for a proposed connection.** Track the two projectors onto the empty and doubly occupied slots along an ordinary path. The charged right-handed matrix element is $\langle1|\mathcal A|r\wedge c\rangle$. It vanishes for $d\Lambda(A)$. For moving bases the invariant test of full degree preservation uses $D N=dN+i[\mathcal A,N]$, including the basis change. A model predicting a nonzero off-diagonal component must either suppress it dynamically or confront right-handed current searches. The neutral mass link below is a separate scalar coupling.

**What experiments say.** The usual charged weak current couples to left-chiral neutrino fields. A right-chiral gauge singlet, if present, can participate via mass mixing. A right-helicity antineutrino observed in a weak process is not evidence for that extra singlet. For a massive neutrino the left-chiral fraction of a positive-helicity particle is $(1-v)/2\simeq m^2/(4E^2)$ in natural units, so chirality and helicity must be kept distinct. Oscillations require nonzero mass splittings. They leave the Dirac/Majorana question open. The representation explains direct electroweak invisibility *conditional on the assignment*. It cannot establish the nonexistence of the right state or confinement of that state to ortho space.


## 5. Two different candidates for the other photon

**A. Exchange of axes.** Exchanging $r,c$ sends $Q$ to $\widetilde Q=k/3-n_r$. The exact relation for all four states at every color level is

$$
Q-\widetilde Q=2T^3_L,\qquad
T^3_L-s^2 Q=(\tfrac12-s^2)Q-\tfrac12\widetilde Q .
$$

This makes the alternative photon language of Paper II precise. On the single-occupation states, the exchanged direction supplies the charge missing from the ordinary one, with opposite orientation to Entry 482. On the two even states the exchange does nothing to the charge. In particular $N_R$ is neutral under both. The simple exchange fails the entry's unit test on the even states.

**B. Extension across a Dirac mass link.** Exterior multiplication by the neutral component and its adjoint give $J_r=a_r+a_r^\dagger$. It squares to one, preserves $k,n_c,Q$, interchanges the two hands and conjugates $L_+$ into $R_+$ in this sign convention. Now impose two requirements on a complementary *diagonal* charge.

1. On the single-occupation subspace it agrees with $-\widetilde Q$, oriented to give $\nu_L$ the value $+1$.
2. It has the same value on the two states linked by $J_r$.

Every other state has exactly one such partner, so these conditions fix the answer uniquely. On $N=1$, $n_r=1-n_c$, giving the extension

$$
\boxed{Q_{\rm o}=1-n_c-\frac{k}{3}=Q-(B-L).}
$$

Equivalently, complement both occupations at fixed $k$ and reverse the sign of the resulting ordinary charge. This differs from conjugating the entire family, which also changes $k$ to $3-k$. The sign is the orientation used for the signed sum in Entry 482.

| Particle of either chirality | $Q$ | $Q_{\rm o}$ | $Q+Q_{\rm o}$ | $Q-Q_{\rm o}$ |
|---|---:|---:|---:|---:|
| $\nu$ including a potential $N_R$ | 0 | 1 | 1 | $-1$ |
| charged lepton | $-1$ | 0 | $-1$ | $-1$ |
| up-type quark | $2/3$ | $1/3$ | 1 | $1/3$ |
| down-type quark | $-1/3$ | $-2/3$ | $-1$ | $1/3$ |

Antiparticles reverse both charges. On all 32 basis states

$$
Q+Q_{\rm o}=1-2n_c,\qquad (Q+Q_{\rm o})^2=I,\qquad
|Q|+|Q_{\rm o}|=I.
$$

The last equation uses operator absolute values. A superposition of opposite signs need not have a unit *mean* signed charge. The exact result concerns the spectrum. It reproduces the rule for this family only, without a claim about bosons, composites or arbitrary particles.

**A sharp distinction.** No linear combination of the ordinary photon and the $Z$ acts on $N_R$. This $Q_{\rm o}$ does. Even without $N_R$, the vanishing of $Q_{\rm o}$ on both electron chiralities forces any putative combination of $Q,T^3_L$ to vanish. There is no way to identify the second option with the first on the whole representation. An independent force coupled to option B would require additional physics.

### Relation to Entry 483 and neutrino mass

A Dirac neutrino mass can preserve both labels because both hands have the same $Q_{\rm o}$. A Majorana bilinear of the neutral singlet changes this charge by two. The ordinary low-energy Majorana mass does too. If this continuous charge is an exact unbroken physical symmetry in addition to electric charge, it is equivalent to conserving $B-L$ and forbids such masses. Symmetry breaking by a compensating field or using the labels only as bookkeeping reopens the Majorana option. Before electroweak breaking $Q$ includes a weak generator. A natural independent commuting generator to discuss gauging is $B-L$.

There is a consistency check with real leverage. With ordinary hypercharges and one $N_R$ in a family, summing $B-L$ and $(B-L)^3$ over left Weyl fields minus right gives zero. Removing just $N_R$ leaves $-1$ for each. The mixed non-Abelian conditions already cancel, e.g. the left doublets give $3(1/3)-1=0$. In the minimal family a new gauged $B-L$ would therefore favor restoring the apparently missing state. Other charged matter can change this conclusion. An unbroken long-range force would face independent empirical constraints. No second observed photon is implied.

The old idea of vertices joined through ortho space requires a propagator on such a sector. Since the complementary label here is common to both hands, that label **alone cannot select a handed route**. A finer test is whether the relevant transport changes exterior degree by two. A direct right charged current and a sterile neutrino propagating through mass mixing are different mechanisms.

## 6. Another 30 degrees, with quarks included

Use a plain trace over the 16 particle states, each color and hand once. Including all conjugates just doubles the matrix. The charge pair has Gram matrix

$$
\begin{pmatrix}
\operatorname{tr}Q^2&\operatorname{tr}Q Q_{\rm o}\\
\operatorname{tr}Q Q_{\rm o}&\operatorname{tr}Q_{\rm o}^2
\end{pmatrix}
=\frac83\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

Thus the two charges are $60^\circ$ apart and each is $30^\circ$ from the bisector $T_L^3+T_R^3$. With $n$ copies of the quarks at the same fractions the cosine is $8n/(18+10n)$, equal to $1/2$ exactly at $n=3$. This tests consistency of the color multiplicity within the trace prescription. The charge fractions and equal weights were supplied.

**Do the two 30-degree arguments coincide?** Compare the perpendicular components under the same trace,

$$
\frac{\|(B-L)/2\|^2}{\|Q\|^2}=\frac14,\qquad
\frac{\|T^3_L\|^2}{\|Q\|^2}=\frac38.
$$

The first number is the sine squared of the complementary-charge half-angle. The second is the complete-family weak trace ratio. Paper II's lepton-only weak trace gives $1/4$. The extra $30^\circ$ here is exact, but the bisector involves the right generator and the normal is $(B-L)/2$. Neither equals the ordinary weak projection. A derivation of the physical Weinberg angle still needs the kinetic form and the gauge directions selected by the rendering. The nonzero off-diagonal trace also cautions against assigning two independent, orthogonal photons to this pair by inspection.

### A separate link to impure renderings

Let $\rho$ be the mean $vv^\dagger$ of normalized two-component lifts in one rendering, and take two independent draws $v,w$ from that same conditional distribution. The squared area they span is

$$
\mathbb E|v\wedge w|^2=1-\operatorname{tr}\rho^2=2\det\rho.
$$

Indeed the squared determinant is $1-|v^\dagger w|^2$. With Paper II's conditional rule $s_{\rm mix}^2=2\operatorname{tr}\rho^2-1$ and $3\tan^2\theta_W=\langle s_{\rm mix}^2\rangle$, averaging over renderings gives

$$
\boxed{\left\langle\mathbb E|v\wedge w|^2\right\rangle
=\frac{1-3\tan^2\theta_W}{2}.}
$$

The pair lives in the same one-dimensional exterior space that a right-handed exchange would have to connect to the empty state. It vanishes for aligned lifts. Using $0.231$ as an illustrative $\sin^2\theta_W$ gives about $0.0494$. This number has the meaning of an area statistic under the paper's assumption. It is **not** a right-current branching ratio. In particular an incoherent distribution can have positive mean square area and zero coherent antisymmetric amplitude. Independent identically distributed draws have $\mathbb E(v\wedge w)=0$ by exchange symmetry. To turn available area into a directed pair term requires order, an antisymmetric correlator or another field. This supplies an immediate check against overinterpreting the angle.

## 7. Three colors, three generations and one failed shortcut

The three colors live inside each quark species. The three generations replicate the representation as $(\nu_e,e,u,d)$, $(\nu_\mu,\mu,c,s)$ and $(\nu_\tau,\tau,t,b)$ in weak bases. Permuting eigenvalues of one matrix can merely relabel a basis. It supplies no independent multiplicity and no relative mixing invariant. The three components of the active cubic are already being used inside the construction.

If the representation is tensored with a generation space, all charges here act as identity on that factor. Neutrality is then protected under arbitrary mixing of the neutrino states. The charged currents in mass bases acquire the relative rotations $U_{uL}^\dagger U_{dL}$ and $U_{eL}^\dagger U_{\nu L}$. Neither is specified by the charges.

A useful negative follows from the most economical mass proposal. A universal mass link $mJ_r$ has square $|m|^2 I$ for real $m$, or use $\mathcal M^\dagger\mathcal M$ for a complex coefficient. Even an arbitrary **common** generation matrix on that link gives identical singular values for the two partners. Both their splitting and physical mixing demand more structure. More generally if both mass matrices are functions of the same normal generation matrix they are simultaneously diagonalizable and cannot give observable mixing between nondegenerate levels. A next calculation should seek two inequivalent actions on one generation space with
$[M_uM_u^\dagger,M_dM_d^\dagger]\ne0$ or its lepton analog. The 120-degree relabeling by itself fails this test. Color symmetry, dynamical gluons, confinement, the number of generations and their masses remain separate questions.

## Suggested insert after “Three names”

> There are two ways of completing the electric label. Exchanging radius and charge gives $\widetilde Q=k/3-n_r$ and $2T_L^3=Q-\widetilde Q$. On the doublets its negative gives the charge missing from a unit. Extend that value unchanged across each neutral mass link. The resulting assignment is uniquely $Q_{\rm o}=Q-(B-L)$, with $(Q+Q_{\rm o})^2=1$ on the family. The two completions differ on the singlets. The ordinary frame action preserves exterior degree, so a charged turn between the empty and doubly occupied states is absent. This conclusion assumes the link between internal degree and chirality. It leaves open whether the singlet exists, whether the second label is conserved and whether it couples to any independent field.

## Checks and external context

The accompanying script constructs the exterior operators on all 32 basis states. It tests both commuting triples, chirality links, complement, neutral kernel, anomaly sums, both traces and the pair-area identity. It tests algebra, not the physical assumptions. The relevant prior structures include standard chiral electroweak theory, left–right symmetry, exterior-algebra models and familiar $B-L$ extensions. No priority claim is intended.

- [Particle Data Group, Neutrino Masses, Mixing, and Oscillations](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-neutrino-mixing.pdf), especially §§14.1–14.2.
- [Baez and Huerta, The Algebra of Grand Unified Theories](https://arxiv.org/abs/0904.1556), for the representation and its relatives.
- [Heeck, Unbroken B−L Symmetry](https://arxiv.org/abs/1408.6845), for one physical extension with singlets and the constraints it faces.


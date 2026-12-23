# Writing brief: where a Feynman vertex is a centrade

For the seventh short paper, `active_vertex.tex`. Prepared by Claude (Opus 5.6) on December 23, 2026, to be written with Claude (Fable 5.2) at the author's wish. The research and the checks are done. The paper was written from this brief in round R1453 (active_vertex.tex).

## 1. What the paper says

The author's principle: a Feynman vertex is one case of centrade structure, a propagator one case of centron structure (Entries 215, 244, 251). A centrade is a line of C^{2,1} that its own ortho tilt leaves unchanged.

The paper takes the principle to the literature on scattering and sorts what it finds into three kinds: exact, opening, not claimed.

**What the exact cases share.** (1) The vertex is a line. (2) It has two hands, the line and its conjugate. (3) An edge joins one hand at one end to the opposite hand at the other, by the Hermitian pairing.

**What "exact" means.** An identity with a stated domain. It does not mean that the space is the same in each case. In section 3 it is the space of the legs, in section 4 that of references, in section 5 twistor space. Whether these are one space is the main open question, and the paper has to say so early.

**Title.** Where a Feynman Vertex Is a Centrade. Subtitle: Exact Cases in the Literature, and What Is Still Missing.

**Size.** About 9 pages, in the form of `active_event`: own `.bib` by filecontents, `xr-hyper` to active_i, active_ii and active_iii, declarations at the end.

## 2. Section "A body and one quantum" (the strongest case)

Units with c = 1. A static field outside its sources has E + iB = -grad Phi with Phi = phi + i psi harmonic. E + iB and E - iB are its two hands. Let a = S/M.

**Proposition (one hand, one point).**

(a) A body at rest at x with charge q, mass M and the moments q(ia)^l and M(ia)^l (Kerr and Newman) has in such a field the energy Re[q Phi(x - ia)]. One hand meets it as a point at x - ia, the other as a point at x + ia. For the wave vector k of a static field (k·k = 0, complex) the vertex is that of a point without spin times exp(±a·k).

(b) A particle of spin s has a = S/M with the spin matrices. The displacement exp(-ia·grad) of a harmonic function ends after 2s steps. For s = 1/2 the energy is Pauli's with g = 2. For s = 1 it has g = 2 and the quadrupole -q (hbar/M)^2 (state with spin +1), the values of the W boson at lowest order (kappa = 1, lambda = 0).

(c) Two such bodies at rest, at the separation r and with charges in Gaussian units, have by exchange of one quantum of light or gravity the energy

U = Re[ (Q1 Q2 - G M1 M2) / sqrt((r - i(a1 + a2))^2) ].

The numerator is the pairing of the two centrade vectors of Paper II. For two electrons, exactly for r > 0,

U = (e^2 - G m^2) [ 1/r + (hbar/2m)^2 (s1·s2 - 3 (s1·n)(s2·n)) / r^3 ],

with s1, s2 the Pauli matrices: Coulomb's law between displaced points contains the energy of their magnetic moments.

(d) The metric function of Kerr and Newman is 1 - M/R - M/R* + Q^2/(R R*) with R = sqrt((x - ia)^2). The vector v(R) of Paper II (Proposition 35) depends on R alone and is one hand. Its conjugate is the other. The function is their pairing.

**Proofs.**

- (a) The energy is the sum over l of Re[conj(m_l)·grad^l Phi]/l! with m_l = q(ia)^l, electric for even l and magnetic for odd l. That is Taylor's series of Phi at x - ia.
- (b) For null k the matrix S·k is nilpotent, (S·k)^(2s+1) = 0, and every harmonic function is a sum of exp(ik·x) with k·k = 0. For s = 1/2, (sigma·grad)^2 = Laplacian = 0.
- (c) The first body's field is that of q1 at x1 + ia1. Apply (a). For gravity use the linear Kerr field of Vines at relative velocity zero. For electrons ((a1 + a2)·grad)^2 = 2 (a1·grad)(a2·grad) and the third power vanishes.
- (d) is evaluation.

**What to say about it.**

- Newman and Janis 1965 found the displacement. Newman 2002 read it as one complex place of mass and charge, with g = 2.
- Arkani-Hamed, Huang and O'Connell 2020 made it a statement on the vertex: the minimally coupled three-particle amplitude carries exp(±a·k) at large spin, and that is Kerr's field.
- Kim 2026 (Physical Review Letters) proved it for the full field: Kerr's metric is the nonlinear superposition of a self-dual and an anti-self-dual Taub-NUT instanton at ±ia. For Kerr-Newman (his equation 20) the function is M/|x-x1| + M/|x-x2| - Q^2/(|x-x1||x-x2|), and he reads the last term as the interaction of the two hands. That is (d).
- **Entry 216** (October 7): each of two Kerr bodies may see the other as one point, "or maybe even two points", one for each of the self-dual and anti-self-dual parts. Entry 244 compares such a body with a vertex.
- **Entry 248** (October 10): the ±ia separation of A is not objective, B attests it. By (c) two bodies know only the sum a1 + a2, so the displacement can be moved from one to the other. Three bodies have three sums, and these fix all three displacements. That is why it looks objective when many bodies attest it. (At rest a sum is read up to its sign. With relative velocity the sign shows, Paper II, Proposition 44(c).)
- **Electron and G.** The displacement hbar/2mc = 1.93e-13 m contains no constant of gravity. The centrade of an electron compares its vertex with light, e, with its vertex with gravity, sqrt(G) m, and only the comparison needs G. The large Q/M belongs to the comparison, not to the place that the two vertices share. Never state Q/M without saying whose G.
- **g - 2.** The first radiative correction multiplies the displacement for light by 1 + alpha/2pi and leaves that for gravity alone, because the anomalous gravitomagnetic moment vanishes (Brodsky et al. 2001, section 5). Beyond lowest order the two vertices of an electron are 2.2e-16 m apart in the imaginary direction.
- **Two quanta.** For quanta of one hand the point picture goes on (Kim 2026; Guevara et al. 2021). For two quanta of opposite hands the exponential form holds up to the fourth power of the spin and needs further terms beyond (Bautista et al. 2023). What a centrade is for both hands at once is open exactly where the literature is open.

## 3. Section "Three massless quanta"

**Proposition (the legs are a null line).** One quantum turns into two, p = lambda lambda^dagger.

(a) p3 = p1 + p2 exactly when lambda_i = Z_i lambda with |Z1|^2 + |Z2|^2 = |Z3|^2. So Z is a null vector of C^{2,1}, and x = |Z1/Z3|^2 is the share of the momentum.

(b) In light-front diagrams, with p_i^+ = |Z_i|^2 and kappa = P/(Z1 Z2 Z3), P = p1^+ p2_perp - p2^+ p1_perp, the vertex with outgoing helicities h_i and H = h1 + h2 + h3 > 0 is g kappa^H times the product of Z_i^(H - 2h_i). |kappa|^2 is the squared mass of the pair. The tilt about the basis line e_i turns the phase of quantum i, and the vertex turns with its helicity. For H < 0 it is the conjugate.

(c) For |H| = 1 the sum over helicities of the squared monomials at |Z3| = 1 gives the splitting functions of Altarelli and Parisi without group factors: (|Z1|^8 + |Z2|^8 + |Z3|^8)/|Z1 Z2 Z3|^2 for gluons, (1 + x^2)/(1 - x), and x^2 + (1 - x)^2.

(d) The uniform measure of the leaf is uniform in x. On it the first correction to the electron's moment is alpha/pi times the mean of |Z_e|^2, which is alpha/2pi. This restates the known integral and derives nothing.

**In words.** The incoming quantum is the reference. The two that come out span the two directions of the leaf. Conservation of momentum is Pythagoras's theorem for the square roots of the momenta.

**Earlier.** Arkani-Hamed et al. 2016, section 2.2: for complex momenta three legs fix a line or a plane of C^3, the building block of all planar amplitudes. Henning and Melia 2019: n massless momenta as a plane of C^n. The null line for one leg in and two out was not found stated.

**Caution to print.** This C^{2,1} is the space of the legs. Nothing shows that it is the one of places.

## 4. Section "A vertex chosen by its legs"

Kernels K_k(T,T') = (-<T,T'>)^(-k) of Paper II, legs Z_i with weights k_i, K = sum of k_i, integral over all references T.

**Proposition (the contact vertex).**

(a) The product of |K_{k_i}(T,Z_i)|^2 is exp(-K F(T)) with the cost F of Paper I for the weights k_i/K. It is greatest at the reference that the legs select (Theorem I.56), where the weighted lifts add up to zero: the momenta of the legs balance. For null legs the integral over T is finite exactly when K > 2 and no leg has half of the weight. As a leg reaches one half the vertex runs to that leg.

(b) If one line leaves with the weight K, the integral gives the product of the kernels evaluated at the outgoing line. The vertex is the outgoing centrade.

(c) Three null legs, g_ij = <Z_i,Z_j>, k12 = (k1 + k2 - k3)/2 and so on. An invariant vertex is the product of |g_ij|^(-2 k_ij) times a function f of Cartan's angle alpha = arg(-g12 g23 g31). The cubic gives this angle: D(X1 + X2 + X3) = -2 |g12 g23 g31| cos(alpha) with X_i = Z_i Z_i^dagger J. The contact vertex has

f(alpha) = (pi/2) Gamma(K-2) / prod Gamma(k_i)^2 · integral over all nu of |Gamma(k12 + i nu) Gamma(k23 + i nu) Gamma(k31 + i nu)|^2 cosh(2 alpha nu).

**Proofs.** (a) Paper II, section 6.1. Near leg i with height rho = |<T,Z_i>|^(-2) the volume is rho^(-3) d rho times a region of measure rho^2 and the integrand goes as rho^(2k_i - K). Elsewhere at the boundary it goes as (1 - |w|^2)^(K-3). (b) Reproducing property, Proposition II.46(c). (c) SU(2,1) is transitive on triples with one alpha. Feynman parameters turn the product of kernels into an average of K_K over sum t_i Z_i, the reproducing property leaves (sum over i ≠ j of t_i u_j (-g_ij))^(-K), and Mellin's representation of the six terms leaves one integral, with the exponents k_ij ± i nu.

**Why it matters.** In real hyperbolic space (anti-de Sitter diagrams) three points at infinity have no invariant, so symmetry fixes the vertex up to a number. Here it fixes it up to a function, and the argument of the function is the cubic. This is a precise form of the author's idea that a metric knows only part of the scaffolding.

**Earlier.** Komatsu, Paulos, van Rees and Zhao 2020, equations 3.11 to 3.13: the saddle of a contact diagram is conservation of momentum at the vertex. D'Hoker et al. 1999: extremal case, the vertex runs to the boundary. Lambert et al. 2021, equation 2.45: with SU(1,3) symmetry the three-point function keeps an arbitrary function of one phase. The closed formula in (c) was not found. A search of the mathematics (invariant trilinear forms) gave the real spheres only.

## 5. Section "Twistor diagrams, views and the amplituhedron"

- **Same grammar, one dimension up.** Penrose's diagrams (from about 1970; Penrose and MacCallum 1973; Hodges 2005, 2013, section 2): a black vertex is a twistor Z, a white one a dual twistor W, an edge is (W·Z)^(-n). A vertex is a line of C^4. Paper II's kernels are the version with one view taken out (Proposition III.22). Credit this clearly.
- **Views.** A place is a null plane of C^{2,2}. The active space of a view meets it in exactly one null line. A place with extent is met in one reference.
- **Vertices of one hand.** In the twistor action the cubic vertex of the self-dual part sits at one point of twistor space, the others on lines, which are events (Adamo et al. 2011, equations 3.6 and 3.16).
- **Amplituhedron: no match yet.** It needs legs in an order, real vectors and all ordered minors positive (Arkani-Hamed and Trnka 2014, equation 2.4 and section 4). Active space has a Hermitian form and no order of the legs. It also has no vertices: where a diagram has propagators, it has the boundaries of a region. What is shared is the attitude that a geometry comes before the diagram. What would be needed is a region of C^{2,1} data whose boundaries are edges and vertices.

## 6. Section "Three theories in which the match is literal"

1. **The coupling is the cubic, the vacuum is a reference.** Günaydin and Zagermann 2003: the five-dimensional theory with eight vector fields has the cubic of su(2,1) as the coupling of three of them. The kinetic energy is positive only for the signature (2,1), and only at points X with one negative eigenline whose eigenvalue has the sign opposite to the other two. The symmetric vacuum is -1 + 3 Pi_T for a reference T, its little group is that of T, and the vector field along it is the partner of the graviton (text after their base point T_0).
2. **The vertex is at one reference.** N = 4 gauge theory, closed sector PSU(1,2|3): Chang and Lin 2023, equations 2.7 to 2.10; Baiguera, Harmark and Lei 2023. The letters gathered at a point z of the ball are coherent states of the reference (z,1), with overlaps K_1, K_2, K_3 for scalars, spin one half and light. The supercharge acts by {Q, Psi(Z)} = Psi(Z)^2: one quantum becomes two at the same reference. The step from letters to references is ours.
3. **A diagram whose value is the norm of a reference.** Duhr et al. 2024 (equation 3.31, figure 6): the three-loop triangle track equals a star of five legs in the plane with the powers 1/3, 1/3, 1/3, 1/3, 2/3. The integral over d^2x of the product of |x - a_i|^(-2 nu_i) is (sqrt(3)/2)(|L|^2 - |a|^2 - |b|^2), minus the norm of (a, b, L) in C^{2,1}. Proof for real points: Schwarz and Christoffel map each half plane to an equilateral triangle of side L with two corners of sides a and b cut off, and the integral is twice its area. In general it is Thurston's theorem on flat cone metrics (1998).

## 7. Table (last section), one row each

| Literature | A vertex there | In active space | Status |
|---|---|---|---|
| Spinning bodies, minimal coupling | a point at ±ia for each hand | centrade of the body, displaced by its spin | exact at first order; the field itself by Kim 2026 |
| On-shell and light-front vertices | three legs, a line of C^3 | null line of C^{2,1} | exact, space of the legs |
| Contact diagrams | place where the legs balance | selected reference | exact, space of references |
| Theories with SU(1,n) symmetry | fixed up to a function of a phase | function of the cubic | exact |
| Twistor diagrams | a line of C^4 | a line of C^{2,1}, one view taken out | same grammar |
| Closed sector of N = 4 | one quantum becomes two at one point | at one reference | exact, one sector |
| Five-dimensional supergravity | the cubic | the cubic, vacuum = reference | exact, inner space |
| Fishnets in two dimensions | star of five legs | norm of a reference | exact, model |
| Amplituhedron | none | none | no match yet |

## 8. Openings, in the order of promise

1. Two quanta of opposite hands: what is one centrade for both hands at once?
2. The electron's own vertex with light on the space of references. The weights 2 and 2 + 3 do not add up, because an electron in its lowest wave has nothing to give. Higher waves are needed.
3. What fixes the function of the cubic in a three-leg vertex.
4. Whether the C^{2,1} of the legs is the C^{2,1} of places.

**Not claimed.** The double copy, celestial amplitudes, the k = 3 potentials of Cachazo et al. 2019 (3x3 determinants like those in the cubic, nothing more), and the fact that a process with two in and two out has a null plane of C^{2,2}, which in twistor theory is an event. Also not claimed: any new number that an experiment could read.

## 9. New, to our knowledge

The reading and the list. The two-electron formula as one displaced Coulomb law. The null line of three legs with helicity as the charge of the tilt. The cubic as the argument of the free function, with the closed contact formula. The star of five legs as the norm of a reference (both halves were known).

## 10. Figure (one, three panels)

(a) Two spinning bodies on a real axis, spin displacement upward: points at ±a1 and ±a2, two lines that join opposite hands. (b) A right triangle: hypotenuse the incoming quantum, legs the two outgoing ones, sides the square roots of the momenta. (c) The ball with four legs on its edge and the vertex at the balance point, with its path to one leg as that leg's weight goes to one half.

## 11. Checks

`r520_vertex.py`, 23 of 23 hold, about 20 seconds. (0a) to (0f) section 2, (1a) to (1e) section 3, (3a) to (3c), (4a), (4b) section 4, (2a) to (2c) section 5, (5a) to (5d) section 6.

## 12. Sources, with what was read

Records compared at Crossref, none retracted, except the Zenodo preprint, which is not at Crossref.

| Source | DOI | Read |
|---|---|---|
| Kim 2026, Phys. Rev. Lett. 136, 231401 | 10.1103/g6nl-1fbn | main text |
| Arkani-Hamed, Huang, O'Connell 2020 | 10.1007/JHEP01(2020)046 | passages |
| Newman, Janis 1965; Newman 2002 | 10.1063/1.1704350; 10.1103/PhysRevD.65.104005 | not opened; abstract |
| Vines 2018 | 10.1088/1361-6382/aaa3a8 | introduction, abstract |
| Guevara et al. 2021 | 10.1007/JHEP03(2021)201 | abstract, passages |
| Bautista et al. 2023 | 10.1007/JHEP05(2023)211 | abstract |
| Chung et al. 2019; Arkani-Hamed, Huang, Huang 2021 | 10.1007/JHEP04(2019)156; 10.1007/JHEP11(2021)070 | abstracts |
| Hagiwara et al. 1987 (moments of the W) | 10.1016/0550-3213(87)90685-7 | not opened |
| Brodsky et al. 2001 | 10.1016/S0550-3213(00)00626-X | abstract, passages |
| Schwinger 1948 | 10.1103/PhysRev.73.416 | not opened |
| Arkani-Hamed et al. 2016, Grassmannian book | 10.1017/CBO9781316091548 | section 2.2 of 1212.5605 |
| Ponomarev, Skvortsov 2017 (light-front vertices) | 10.1088/1751-8121/aa56e7 | passages |
| Altarelli, Parisi 1977 | 10.1016/0550-3213(77)90384-4 | not opened |
| Henning, Melia 2019 | 10.1103/PhysRevD.100.016015 | abstract |
| Komatsu et al. 2020 | 10.1007/JHEP11(2020)046 | section 3.2 |
| D'Hoker et al. 1999 | 10.1142/9789812793850_0020 | passages |
| Lambert et al. 2021 | 10.1007/JHEP03(2021)053 | section 2.4 |
| Penrose, MacCallum 1973 | 10.1016/0370-1573(73)90008-2 | not opened |
| Hodges 2005 (hep-th/0503060); Hodges 2013 | arXiv; 10.1007/JHEP07(2013)075 | the rules |
| Adamo et al. 2011 | 10.1088/1751-8113/44/45/454008 | sections 3 and 4, in part |
| Arkani-Hamed, Trnka 2014 | 10.1007/JHEP10(2014)030 | sections 2 to 4, in part |
| Günaydin, Zagermann 2003 | 10.1088/1126-6708/2003/07/023 | about two thirds |
| Chang, Lin 2023 | 10.1007/JHEP02(2023)109 | section 2 |
| Baiguera, Harmark, Lei 2023 | 10.1007/JHEP04(2023)075 | abstract |
| Duhr et al. 2024 | 10.1007/JHEP07(2024)008 | sections 1 to 3, in part |
| Thurston 1998 | 10.2140/gtm.1998.1.511 | abstract |
| Goldman 1999, Complex Hyperbolic Geometry | (book) | not opened |
| Kreder 2026 | 10.5281/zenodo.20822342 | summary on its record |

**Nearest neighbor by ingredients.** Kreder's preprints of June 2026 take the same complex hyperbolic plane as the basic space of physics. The summary has no null lines as events, no references that share an event and no vertices as lines. Name them in "Earlier work". Newman and Kim (Asymptotic spinspacetime, Phys. Rev. D 111, 105011, 2025, doi 10.1103/PhysRevD.111.105011, introduction read) unify place and spin as the real and the imaginary part of one coordinate. Paper I, section 1.5 now says how the author's two reductions differ from that. The new paper uses their displacement directly and has to credit it at the start of section 2.

## 13. House rules

- American spelling (run `american.py`), short sentences, additions stay tight.
- Credit the author's entries by number: 84, 215, 216, 244, 245, 248, 251, 252.
- Every statement labeled exact, opening or not claimed. No test with a negative outcome.
- No Q/M of an electron without saying whose constant of gravity it is read with.
- The privacy check of the earlier rounds applies to every file.

## 14. When the paper is in

- Paper II: a pointer in §6.1 after the sentence on twistor diagrams, and one in §5.2 after Kerr's two centers (two electrons at rest, the W boson).
- Guide: one row on vertices, six pages kept.
- Package: add `active_vertex` to `build.sh`, README, checksums and the figure folder.
- Tell the author that the site then has seven papers.

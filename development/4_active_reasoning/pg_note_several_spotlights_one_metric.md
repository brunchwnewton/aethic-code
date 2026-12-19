# Several spotlights, one metric

*Projective Gravity, Ajax Benander's program. A working note on Entries 803–804 and the discussion that followed (18–19 December 2026), with calculation rounds r499, r500 and r501. It records the newest results without rewriting the archive.*

Every number below is printed by one of the three scripts. Each script uses NumPy and SciPy only and prints byte-identical output under five BLAS kernels. Status tags follow the archive: **[exact]** (an identity, checked to rounding), **[numerical]** (a reproduced numerical control), **[literature]**, **[proposal]**, **[open]**.

---

## 0. The short version

**One spotlight cannot select the ordinary plane; several can.**
- Symmetry alone makes every functional built from one centrade's own $B$ and $D$ stationary at P1. Each such functional is also flat there along ten of the sixteen rendering directions.
- Four agreeing centrades admit a strict, isolated compromise minimum. The plane they select is the real structure they share.
- The response of that shared plane is collective and nonlinear. A lone centrade has no response of its own, and the effects of two centrades do not add.

**General relativity's multi-body nonlinearity sits in the same algebraic place.**
- The hidden symmetry group of stationary Einstein–Maxwell theory is SU(2,1), which is PG's group.
- Its target space is an orbit in PG's matrix space $L$, and its metric is PG's own $B$.
- Several extremal Kerr–Newman-type bodies make up one harmonic map into that orbit.
- Their potentials add. The field is quadratic in the summed potential, through the square of the P1 element $U$, which has $U^2\neq0$ and $U^3=0$.

That gives the quotient to the gravity base a definite target. It also turns out to be consistent with the archive's hopscotch constraints.

---

## 1. Where r499 and r500 left things

- **Selection as stationarity (Entry 803) [exact].**
  - The reviewer's angle potential is the balanced-record cost, with $K=104$.
  - A rotradic variation $\delta\Pi=[K,\Pi]$ moves the rendering, with residue $\varepsilon(I-\Pi)K\Pi X+O(\varepsilon^2)$.
  - The sixteen rendering directions split as $8+8$: the SU(2,1) orbit plus eight relative moduli. The twenty orientations split as $6+6+8$. (r499 §§1–3)
- **Symmetric criticality [exact].**
  - All 28 contraction invariants of $B$ and $D$ are stationary at P1, and every one of their transverse Hessians is indefinite.
  - The Hessians share one hidden boost.
  - Of the 13 invariant forms that P1's isotropy allows, they span only 8. (r499 §4)
- **One centrade [exact].** All of a centrade's own Hessians vanish on two ten-dimensional subspaces $S_\pm$ (the orbit plus half of the hidden boost). This is the reviewer's $K_1=0$. (r500 §1)
- **Two centrades [exact/numerical].**
  - The common continuous symmetry drops from 8 to 0.
  - P1 becomes an isolated shared stationary plane.
  - A four-dimensional common flat remains, so no strict minimum is possible. (r500 §§2–3)
- **Three generic centrades** share no plane, by the count $3\cdot8-2\cdot16=-8$, so they can only compromise. (r500 §2)
- **Four or more agreeing centrades** (related by Lorentz pairs) **[numerical].**
  - Definite compromises exist. The smallest eigenvalue is $6.0\times10^{-3}$ when each centrade weights its own invariants. With one shared action it is $2.1\times10^{-4}$, $2.1\times10^{-3}$ and $6.8\times10^{-3}$ for $N=4,6,8$.
  - The centrades' real slices meet in exactly P1. (r500 §§4–5)
- **Entry 804 [exact].**
  - The Law I source is $\partial S_{\rm up}/\partial g$ at upstream stationarity (envelope theorem).
  - An extracted metric imposes Einstein's equations only in the image of the extraction.
  - With the lapse supplied, the minisuperspace gives $3H^2=\rho+C/a^3$. Compare mimetic dark matter (Chamseddine–Mukhanov 2013) and unimodular gravity (Henneaux–Teitelboim 1989). (r499 §§5–6)

---

## 2. How general relativity puts several bodies into one metric (r501 §1)

The rule is that **the sources add and the metric does not.**

| configuration | what adds | what does not |
|---|---|---|
| Majumdar–Papapetrou: $ds^2=-H^{-2}dt^2+H^2d\mathbf x^2$, $A=(1-1/H)\,dt$ | $H=1+\sum_k m_k/r_k$ | $g_{tt}=-H^{-2}$, with cross term $-6\phi_1\phi_2$ |
| extremal charged dust, same metric | $\nabla^2H=-4\pi\rho^*$, where $\rho^*=\sqrt{-g}\,\rho u^t=\rho H^3$ | the proper density $\rho=-\nabla^2H/(4\pi H^3)$, with $\lvert\rho_e\rvert=\rho$ |
| two uncharged static bodies (Weyl–Curzon) | $\psi=\psi_1+\psi_2$ | the base factor $\gamma$ gains $\gamma_{12}$, equal to $-4m_1m_2/d^2$ on the axis between them |
| $N$ bodies at first post-Newtonian order | the Newtonian potential $U$ | $g_{00}=-1+2U-2U^2$, and the Lagrangian has genuine three-body terms $G^2m_am_bm_c/(r_{ab}r_{ac})$ |

All rows except the last were verified here: the Einstein and Maxwell residuals are below $10^{-8}$, from fourth-order finite differences. The last row is textbook (Einstein–Infeld–Hoffmann).

Exact superposition of separate bodies happens only when the forces balance, as for extremal charge in Majumdar–Papapetrou (MP). Otherwise a static configuration needs a strut, the conical singularity that the axis value of $\gamma$ betrays. The general problem is dynamical.

Rotating extremal superpositions, the Israel–Wilson–Perjés (IWP) family, exist but are generically nakedly singular. Hartle and Hawking showed that among them only the static MP configurations are regular black holes.

---

## 3. The same algebra (r501 §2)

**[literature]** Kinnersley found the internal symmetry group of the stationary Einstein–Maxwell equations; it is isomorphic to SU(2,1). The reduced field equations are 3D gravity coupled to a sigma model whose target is the 4-dimensional symmetric space $SU(2,1)/S[U(1,1)\times U(1)]$, of signature $(2,2)$.

**[exact] In PG's variables:**
- The infinitesimal linear maps preserving $D$ form exactly the 8-dimensional su(2,1) acting on $L$.
- Take the A-axis point $-A/3$, which is the J-orthogonal projector onto the J-positive line $e_2$, minus $I/3$. Its orbit is 4-dimensional and lies on the discriminant locus $4Q^3=27D^2$ ($Q=1/3$, $D=2/27$).
- $B$ restricted to this orbit has signature $(2,2)$.
- The orbit of a J-negative line, on the same level set, is $B$-definite. Those lines have $F<0$: inside an ergoregion, where the Killing vector is spacelike.

**[exact] The dictionary.** For a J-positive line with representative $v=(1,\Phi,\mathcal E/2)$, where $\mathcal E$ and $\Phi$ are Ernst's potentials:

$$
v^\dagger Jv=\mathrm{Re}\,\mathcal E+|\Phi|^2=F\quad(\text{the Killing norm, }-g_{tt}),\qquad X=\frac{vv^\dagger J}{v^\dagger Jv}-\frac I3\in L,
$$

$$
B(dX,dX)=-\tfrac12\Big[\frac{|d\mathcal E+2\bar\Phi\,d\Phi|^2}{2F^2}-\frac{2|d\Phi|^2}{F}\Big]=-\tfrac12\,G_{\rm Ernst},\qquad F=\frac1{2B(X,E_{31})}.
$$

What this means:
- The lapse is a pairing with a fixed null element, $E_{31}$. Its value is unchanged by the gauge shifts of $\Phi$ and of the twist (the lower-triangular Heisenberg group).
- Complex conjugation of the line conjugates $(\mathcal E,\Phi)$, which reverses the twist and the magnetic potential. Its fixed set, PG's real slice ($b=y=t=0$), is the static electric sector. At $-A/3$ that sector is tangent to span$\{U,V\}$, inside P1.
- The twist sits in the imaginary directions. For stationary vacuum, $b=-\chi/(2F)$.
- J-null lines are $F=0$: the ergosurfaces, which for static holes are the horizons. J-negative lines are $F<0$, the ergoregions.

**So stationary Einstein–Maxwell, written in PG's own variables, reads**

$$
R_{ij}(h)=-2B(\partial_iX,\partial_jX),\qquad \nabla\cdot(M\nabla M)=0,\quad M=\tfrac I3-2X,
$$

where $h$ is the quotient 3-metric and the second equation is conservation of the su(2,1) current, the harmonic-map equation.

---

## 4. Several bodies in L (r501 §3)

- **Majumdar–Papapetrou [exact].**
  - The line $(H,1,0)$ gives
    $$X=-\tfrac A3+H\,U+(H\,U)^2.$$
  - Here $U$ is the P1 element $z=1$, with $U^2=E_{13}=(M+N)/2$ and $U^3=0$.
  - The lapse is $F=1/d_X=H^{-2}$.
  - Two bodies' cross term is $2H_1H_2\,U^2$. The superposition lives in the nilpotent, and the nonlinearity lives in its square.
- **Israel–Wilson–Perjés (rotating, extremal) [numerical].** For a complex harmonic $V$ with complex-shifted poles:
  - $X=-A/3+[z=V]+[d=\lvert V\rvert^2]$.
  - It is a harmonic map with conserved current, and it satisfies Ernst's equations with $\mathcal E=0$, $\Phi=1/V$.
  - $B(\partial_iX,\partial_jX)=0$ identically, so the base carries no stress and stays flat. That is why the $V$ of several bodies add.
  - The response $d=1/F=\lvert V\rvert^2$ has the cross term $2\,\mathrm{Re}\,V_1\bar V_2$: the interference of the bodies' amplitudes.
- **Matter [numerical].** For the charged dust, $\nabla\cdot(M\nabla M)=-2\nabla^2H\,Y=8\pi\rho^*Y$, along the fixed nilpotent $Y=E_{12}-E_{23}\in\mathfrak{su}(2,1)$, which has $Y^3=0$. The source is linear in $\rho^*$; the field is quadratic in $H$.
- **Non-null directions [exact].** The static vacuum line $(1,0,F/2)$ has $B(dX,dX)=-(dF/F)^2/4\neq0$. Its stress curves the base, which gives the Weyl bodies their cross term and their strut.

**Where the nonlinearity sits.** It is linear in the line's representative and quadratic in the projector. Superposition is exact only when the sources all point along one B-null nilpotent direction.

**[observation]** The archive's pair identity (r497 §9) is built from the same kind of object: an $X$ with $X^3=0$, together with $n=L^{-1}(X^2)$. In MP the square is the inverse lapse. Nothing beyond this structural coincidence is claimed.

---

## 5. Several centrades (r501 §4)

Four agreeing centrades with their own weights, at the canonical definite compromise (smallest eigenvalue $6.0\times10^{-3}$):

- **Hops keep the plane [exact/numerical].**
  - The Lorentz pairs $\mathfrak{so}(3,1)\oplus\mathfrak{so}(1,3)$ fix P1 and close under brackets (12 dimensions), so the holonomy of a loop of hops still fixes the plane.
  - A hop applied to one centrade keeps P1 stationary at every size, but it changes the stiffness. In the direction tested, P1 is still a strict minimum at hop sizes 0.1 and 0.3 and is no longer one at 1.0.
  - The same hop applied to all four is only a change of description: the Hessian is congruent and P1 stays a strict minimum.
- **Renderings move it, nonlinearly [numerical].**
  - Perturbing two centrades' cubics by $\varepsilon$ moves the plane linearly, with $|\phi|/\varepsilon=2.18$.
  - The mixed difference $\phi(\varepsilon,\varepsilon)-\phi(\varepsilon,0)-\phi(0,\varepsilon)=\varepsilon^2c$, with $|c|=18.0$, confirmed at two values of $\varepsilon$.
- **The response is collective [numerical].**
  - One centrade's own part of the compromise has rank 8 of 16 and is indefinite, so it has no response of its own to invert.
  - Weighting the fourth centrade by 1.5 changes the plane's first-order response to the first centrade by a relative 2.78.

So at the level of selection, PG is *more* nonlinear than GR's field: GR's bodies each have a linear field of their own, while here even the first-order response belongs to the ensemble.

---

## 6. What the quotient to the gravity base must become

**(a) One spotlight (P1.0).** $\mathcal B=\mathcal R/\langle A\rangle$, a quotient by a $\mathbb Z_2$ exchange. The chain runs $8\to6\to4\to4$.

**(b) Many centrades: from a group to a foliation [definition; literature].**
- There is no common group to quotient by.
- The identifications come from each centrade's exchange $A_i$ and the overlap maps $f_{ij}$. Law I demands $f_{ij}A_i=A_jf_{ij}$ with consistency on triple overlaps, which makes them a cocycle.
- Law I also demands metric descent, $f^*_{ij}h_j=h_i$. That is exactly the condition for a **Riemannian foliation**: the transverse metric is invariant under the holonomy pseudogroup, which is Reinhart's bundle-like metric, and a foliation is defined by such a cocycle (Haefliger).
- The gravity base is then the foliation's leaf space. It is an orbifold where the holonomy is finite. Where descent fails there is no single Einstein sector, as Law I already says.

**(c) The twist enters squared [exact].**
- The obstruction to a clean submersion is O'Neill's $A$ tensor (the bracket of horizontal fields), together with $T$ (the shape of the fibers).
- On a twisted product, $K_{\rm base}=K+3|A|^2$.
- With two sources of twist, $F=F_1+F_2$, the curvature gains the cross term $-\tfrac32F_{1,ab}F_{2,ab}$. Twists add; their stresses do not.
- In stationary GR this is literally the case: the Killing quotient's twist $d\omega$ is dualized to $\chi$, which sits in $B$'s imaginary directions on the orbit.

**(d) The target [proposal].** The output of the quotient should be a pair $(h,X)$:
- $h$ is the base metric;
- $X$ is a harmonic map into an SU(2,1) orbit in $L$, with $R_{ij}(h)=-2B(\partial_iX,\partial_jX)$.

That is the stationary sector of one Einstein–Hilbert action. If PG's quotient lands there, the multi-body nonlinearity comes for free, and several spotlights become poles of one map.

**(e) A candidate dictionary [exact as a map; proposal as physics; open as dynamics].**
- The SU(2,1) orbit of P1 is 8-dimensional and is the group itself up to a finite isotropy. That isotropy (Jc and $g_0$) fixes the A-axis point.
- So a field of renderings $g(x)\,P1$ carries a field $X(x)=g(x)(-A/3)g(x)^{-1}$ on the Ernst orbit. The other four directions are the coset's gauge, as in the sigma model's vielbein.
- Whether the multi-centrade compromise, spread over a base, actually produces a harmonic $X$ is open.

---

## 7. Consistency with the hopscotch constraints

This section checks the proposal against §XLIII.31 (Law I from the wider opening) and the archive's hopscotch sections.

- **Law I(b): one Einstein–Hilbert action, no sum of one-body actions.**
  - Consistent: the per-centrade terms that add are the selection terms and the sources, and gravity is one action.
  - Several bodies are poles of one harmonic map, not superposed one-body metrics. This is the archive's own caution that putting two centrades in the opening should not mean superposing two copies of the idealized metric.
- **Law I(a): identity belongs to the line.**
  - The Ernst field is also a line, a projective object whose representative may change while the line does not.
  - It is a *different* line, though: in $\mathbb C^{2,1}$ with the Hermitian $J$, not the event line in $\mathbb C^4$ with the bilinear product. The two must not be conflated. Relating them is part of the open global line map (piece 199).
- **Law I(c) and hopscotch holonomy.**
  - The hops (Lorentz pairs) form a closed 12-dimensional algebra fixing the plane. The archive's $R\mapsto U_LRU_R^{-1}$, with $U_L$ on the ordinary row and $U_R$ on the other, never moves the selected plane, but it changes its stiffness.
  - A large hop of one centrade can unselect P1. That is the archive's "different closings", each with its own consistent descent.
  - Global SU(2,1) moves (Kinnersley's) map between physically different solutions: covariance, not gauge equivalence, as Law I(c) has it.
- **Hopscotch versus simultaneous constraints.**
  - The archive's numbers are reproduced by quadrature:
    - two transmissions give $1+\xi\zeta\,a\cdot m/3$;
    - $r$ simultaneous witnesses give alignment $r/(r+2)$ and quadrupole $r(r-1)/((r+2)(r+3))$;
    - two preparations give the joint tensor.
  - The compromise is the simultaneous kind, and the joint tensor is what enters the action.
  - "A second agreeing record spoils the symmetry the first preserved" has a centrade analogue: the common symmetry goes from 8 to 0.
- **How far hopscotch can reach.** Two agreeing centrades share no symmetry, yet hopping along one's symmetries and then the other's generates all of $\mathfrak{so}(4,4)$ (28 dimensions). The join is the Lie closure, not the sum. That is consistent with the archive's loops generating the full $SO(3)\times SO(3)$, and with its point that releasing a constraint is essential.

---

## 8. Dimensionality: the agreeing structure, which-path, and the bracket

The Aethus agreeing structure of §XIII.4 is

$$\mathcal A=T/(K_1+K_2),\qquad \dim\mathcal A=\dim\mathfrak X-\dim K_1-\dim K_2+\dim(K_1\cap K_2).$$

Apply it to the centrades, taking $K_i$ to be centrade $i$'s flat directions (ten of the sixteen) [numerical]:

| | one | two | three |
|---|---|---|---|
| what every centrade retains, $\dim T/\sum K_i$ | 6 | $16-10-10+4=0$ | 0 |
| what none sees, $\dim\bigcap K_i$ | 10 | 4 | 0 |

A strict selection needs the second row to vanish. That is necessary but not sufficient: r500 found definiteness first at four centrades.

**Which-path.** Two appearances that quotient differently share less: the apparent dimension lost is $\dim(K_1+K_2)$.

**Hopscotch adds brackets [proposal, with the exact pieces above].**
- When appearances are linked by moves (hops) rather than imposed at once, the effective common quotient is by the Lie closure of the kernels (Frobenius, Chow). The apparent-dimension loss can therefore exceed the simultaneous count; in so(3), two kernels already reach the third direction.
- That bracket is the same object as O'Neill's $A$, which carries the non-additive gravitational stress.
- So which-path dimensionality loss, hopscotch reach and the gravitational twist are three readings of one bracket.

---

## 9. Status

| statement | status |
|---|---|
| a single centrade's intrinsic functionals cannot select P1; four agreeing ones can | exact (one centrade), numerical (four) |
| PG's derivation algebra is Kinnersley's su(2,1); the Ernst target is the orbit of $-A/3$ in $L$ with $B$ | exact |
| MP and IWP in $L$: $X=-A/3+HU+(HU)^2$, and the complex version; cross terms in the nilpotent's square | exact / numerical |
| the compromise response is collective and has inter-centrade cross terms | numerical |
| Law I's overlap and descent conditions = a Riemannian foliation (bundle-like) | definition and literature |
| the quotient should output a harmonic map into an SU(2,1) orbit with $R_{ij}(h)=-2B$ | proposal |
| renderings $\to$ Ernst orbit by $X=g(-A/3)g^{-1}$ | exact as a map; physical role a proposal |
| why the compromise would produce a harmonic map; what plays $H$; the line map to Law I(a) | open |

---

## 10. Next steps

1. Place agreeing centrades at points of a 3-space with distance-dependent weights. Solve the compromise pointwise, and test whether $X(x)=g(x)(-A/3)g(x)^{-1}$ is harmonic and whether $R_{ij}(h)=-2B$ holds with a natural $h$.
2. Find PG's reason for the null (balanced) direction: is the extremal, superposing sector the one the multi-centrade conditioning prefers?
3. Write Law I's envelope source for the compromise with the quotient of §6, and check that it descends.
4. Relate the Ernst line in $\mathbb C^{2,1}$ to Law I(a)'s event line in $\mathbb C^4$, as part of piece 199.

---

## References

- W. Kinnersley, "Symmetries of the stationary Einstein–Maxwell field equations. I", *J. Math. Phys.* **18** (1977) 1529; "Generation of stationary Einstein–Maxwell fields", *J. Math. Phys.* **14** (1973) 651.
- F. J. Ernst, *Phys. Rev.* **168** (1968) 1415; G. Neugebauer and D. Kramer, *Ann. Physik* **24** (1969) 62.
- S. D. Majumdar, *Phys. Rev.* **72** (1947) 390; A. Papapetrou, *Proc. R. Irish Acad. A* **51** (1947) 191; A. Das, *Proc. R. Soc. Lond. A* **267** (1962); W. B. Bonnor, *Gen. Relat. Gravit.* **12** (1980) 453.
- W. Israel and G. A. Wilson, *J. Math. Phys.* **13** (1972) 865; Z. Perjés, *Phys. Rev. Lett.* **27** (1971) 1668; J. B. Hartle and S. W. Hawking, *Commun. Math. Phys.* **26** (1972) 87.
- R. Bach and H. Weyl (1922); W. Israel and K. A. Khan, *Nuovo Cimento* **33** (1964) 331.
- A. Einstein, L. Infeld and B. Hoffmann, *Ann. Math.* **39** (1938) 65; F. Loebbert, J. Plefka, C. Shi and T. Wang, arXiv:2012.14224.
- B. O'Neill, "The fundamental equations of a submersion", *Michigan Math. J.* **13** (1966) 459–469; B. Reinhart, "Foliated manifolds with bundle-like metrics", *Ann. of Math.* **69** (1959) 119–132; A. Haefliger, "Variétés feuilletées", *Ann. Scuola Norm. Sup. Pisa* **16** (1962) 367–397.
- A. H. Chamseddine and V. Mukhanov, *JHEP* **11** (2013) 135; M. Henneaux and C. Teitelboim, *Phys. Lett. B* **222** (1989) 195.
- The table of Ernst-potential classes (conformastationary: $\mathcal E=0$, $\Phi$ complex): arXiv:gr-qc/0408049, Table 1.

*Calculations: `calcs_r499/`, `calcs_r500/`, `calcs_r501/` (r501: 24 of 24 checks, identical under the SkylakeX, Haswell, Zen and Prescott kernels and the default).*

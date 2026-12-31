# R1515: a shell alone, and what else the round adds

December 30, 2026 (Claude Fable 5.2). Sources: ChatGPT's kit "Active Space R1514 and Shell" (five notes, two scripts), its note "Active Fields" with a kit, its three replies to Ajax, and Ajax's Entries 1218 to 1223. ChatGPT's scripts were read and not run. Every number below is from `code/r520_round1515.py` (34 of 34 checks) unless a line says otherwise.

## 1. A shell alone (Paper II, after Proposition 24)

**Law.** Let the leaf be at rest and round, and let matter turn slowly about one axis at the rate $\Omega$. The metric is the round one with the shift $-\omega(\chi)\,\xi$, $\xi$ the turn. The constraint for the shift (Paper II, Proposition 24(a); Paper III, Proposition "The leaf in time") is

$$(\sin^4\!\chi\,\omega')'=\frac{16\pi G\ell^2}{c^2}\,(\rho+p)\,\sin^4\!\chi\,(\omega-\Omega),\qquad \omega'=0\ \text{at the center and at the equator}.$$

The left side was read from the Ricci tensor of the full metric at six places (difference $10^{-8}$). The stress that holds the volume, $(\lambda/N)h_{\mu\nu}$, has no component between the normal and the leaf, so only the matter is on the right. The condition at the equator is that $\omega$ is even under the opposite point, since the turn is.

**What follows.**

- $\omega$ is the least of $\sum\frac12I(\Omega-\omega)^2+\frac{c^2\ell^3}{12G}\int\sin^4\!\chi\,\omega'^2\,d\chi$. This is the "stationary compromise of all matter" that Paper II had in words.
- Thin shells, with $I=\frac23M\ell^2\sin^2\!\chi$: $\sin^4\!\chi\,\omega'$ is constant between two shells, zero inside the first and beyond the last, and jumps by $6GI(\omega-\Omega)/c^2\ell^3$ at each. So the angular momenta $J_i=I_i(\Omega_i-\omega_i)$ add up to zero.
- Two shells: $J=(\Omega_a-\Omega_b)/(1/I_a+1/I_{ab}+1/I_b)$ with $1/I_{ab}=\frac{2G}{c^2\ell^3}\bigl[\cot^3\chi+3\cot\chi\bigr]^{a}_{b}$. A numerical solution with shells of the widths 0.012 and 0.004 differs from this by $7\times10^{-4}$ and $2\times10^{-4}$, and by $4\times10^{-5}$ when carried on to no width.
- $\cot^3\chi+3\cot\chi=-F_3'(\chi)/\sin\chi$. So outside a spin $J$ the frames turn at $(2J/mc^2)$ times the pull of a mass $m$, over the radius $\ell\sin\chi$. In the picture, $R=\ell\tan\chi$, this is $\frac{2GJ}{c^2}\bigl(\frac1{R^3}+\frac3{\ell^2R}\bigr)$: the second term is to dragging what the flat rotation curve is to the pull.
- Flat case: a light shell at a small angle and a heavy one far out give $\frac43GM/Rc^2$ (ratio 1.00007 at $\chi=0.01$). For any compactness in flat space, ChatGPT's rewriting of Brill and Cohen holds: the fraction is $I_s/(I_s+I_{\rm vac})$ with $I_{\rm vac}=c^2R^3/2G$, equal to $1-3\alpha^2/(1+2\alpha)$, $\alpha=\sqrt{1-2GM/Rc^2}$ (1.34%, 13.94%, 37.87%, 68.33%, 91.43%, 97.50% at $GM/Rc^2$ = 0.01 to 0.495), and at most 32/35 with the dominant energy condition.
- **A shell alone:** $\omega=\Omega$ everywhere, for every mass (found from a start at 0.3 of the rate, for $GM/\ell c^2$ = 0.1 and 0.001). It is the shell at rest in turned coordinates, and no other solution exists, because the equation with $\Omega=0$ has only $\omega=0$. So "the only body turns" is no statement on a closed leaf. What flat space adds is the condition at infinity, a frame of unbounded weight. ChatGPT's "stiffness $K$ of the outside" is thus derived on the leaf: it is the matter beyond, in series with the empty space between.
- **Mass and spin differ on the events.** The potential would need the linear functions as a balance, and they are odd, so one mass needs no partner. The dragging has the six turns as zero modes, and they are even, so one spin needs a partner.

**A point that was wrong in the papers.** Papers II and III said that what holds the leaf turns against the disk of a galaxy. The field that holds the volume cannot: it has no momentum. A disk that turns therefore needs something else on its leaf, or a medium with a flow of its own. For a fluid, $\rho_0+p_0=c^2/4\pi G\ell^2$ at every equation of state, the frames obey $(\sin^4\!\chi\,\bar\omega')'=4\sin^4\!\chi\,\bar\omega$ against the medium, with the two solutions $\cos\chi/\sin^3\!\chi$ and $(\sin\chi-\chi\cos\chi)/\sin^3\!\chi$. A spin alone then has $\bar\omega=\frac{2GJ}{c^2\ell^3}\,[(1-2\chi/\pi)\cos\chi+(2/\pi)\sin\chi]/\sin^3\!\chi$, and the medium holds $-J$ (its moment is $\frac13M_c\ell^2$ with $M_c=3\pi c^2\ell/8G$, $5.1\times10^{17}$ suns for our galaxy). It would turn at $9\times10^{-8}$ of 220 km/s. Both papers now say this. Nothing in the fits depends on it.

**Known and new.** That frames in a closed universe are fixed by the matter, with only relative rotations meaningful and no angular momentum in all, is Lynden-Bell, Katz and Bičák 1995 (read: abstract, and an account of the paper in Vassallo and Hoefer, arXiv 1901.10766; not read in full). Brill and Cohen 1966 was not read in full either; its formula is as ChatGPT gives it, and the weak limit was computed here. New here, as far as I can tell: the law on the leaf of held volume, where the medium carries no momentum; its function as the pull over the radius; the shell alone at any mass on this leaf; the remark on mass and spin.

## 2. Relative to whom (paper on records, Section 8)

Let records fall into two groups, the share $a$ without a preferred direction about a reference $T_a$ and the rest about $T_b$, at the distance $\delta$. The cost of Paper I is then exactly $2a\ln\cosh x_a+2(1-a)\ln\cosh x_b$ plus a constant, because $\ln|1-\zeta^\dagger z|^2$ is reproduced by the measure of a reference. Its least lies on the geodesic where $a\tanh x_a=(1-a)\tanh x_b$ (a sample of 200,000 records: 0.1462 against 0.1438, and 0.3801 against 0.3799). For small $\delta$ the reference lies at $(1-a)\delta$ from the group $a$, the cost is $a(1-a)\delta^2$, and $n$ records against $m$ fix $\delta$ with the Fisher information $4nm/(n+m)$. ChatGPT's count for marks on a shell and on a second body, $nm/(n+m)$, was computed from the density matrices: 0.5, 0.6667, 1, 1.2 for (1,1), (2,1), (2,2), (3,2), and 0 for a shell alone.

So a body in two places takes the reference along by its share. The sentence "within one agreeing superposition all places are in one spacetime" holds as far as the share is small, and the paper now says so. The same sum appears three times, for records, for the action that locks a reference, and for two shells on a closed leaf, and for one reason: a common variable that nothing fixes is taken out.

## 3. Does $\hbar$ change (Paper II, "Limits")

The phase of a closed comparison is the weight $k$ times an area in the space of references (Paper II, Proposition "Kernels between centrades"). For two places $\pm a$ of one body and $\pm ib$ of another on one complex line it is exactly $4k\arctan(ab)$ (ChatGPT's formula; checked with the kernels). For near places it is $4kab$, the area of phase space over $\hbar$ (ratio 1.000000000 at $k=10^8$). A move of all four references together changes nothing. So $\hbar$ is the unit of area where the space of references is flat. What "creeps in" is known in size: the share of the body in its reference ($M/M_{\rm all}$), the dragging of frames ($\frac43GM/Rc^2$, $9\times10^{-10}$ for the Earth), and the curvature of the space of references, of the relative order $(\Delta x/\ell)^2(\Delta v/c)^2/3$. None changes the unit.

## 4. Inside a hole (Paper II, Subsection 5.2)

Between the horizons $R=M+\delta\tanh\rho$, with $\rho$ the distance along the references, and the pairing is $-\delta^2/\cosh^2\rho$. Without charge $1-2M/r=-e^{-2\rho}$ (ChatGPT). The line has no end, and the longest stay between the horizons is $\int R\,d\rho/\cosh\rho=\pi M$ for every charge (computed for $Q/M$ = 0, 0.5, 0.9, 0.99). Near the singularity $\rho$ is a third of the logarithm of the time that is left.

## 5. The second charge and the anomalies (Paper II, "Three names")

With $Q=k/3-n_c$ and $B-L=2k/3-1$, $Q_{\rm o}=Q-(B-L)$ has $|Q|+|Q_{\rm o}|=1$ on all 32 states: $(0,1)$, $(-1,0)$, $(\frac23,\frac13)$, $(-\frac13,-\frac23)$. This is the charge of Entry 482. It is the same on the two hands that the neutral product joins. Over a family the two charges stand at 60 degrees. A turn of the lifts keeps the number of factors; the turn of the other hand changes it by two. In the paper: the definition, the unit rule and the last sentence.

Not in the paper, for lack of room, and checked: each of the five slots is in eight of the sixteen left-handed states, so the anomaly with gravity asks for determinant one; the characters of the two hands differ by $\prod_i2\sinh(th_i/2)$, which begins with $t^5\det$ on five slots (no cubic trace, also for three generators that do not commute) and with $t^3\det$ on three; $(B-L)T_3^2$ adds up to 0 and $(B+L)T_3^2$ to 1 over the left-handed doublets.

## 6. Two sums of the same three records (paper on records, Section 9)

For $A=\sum a_iZ_iZ_i^\dagger J$ and $B=\sum b_iZ_iZ_i^\dagger J$ over three null records, $\operatorname{Tr}[A,B]^3=3\det[A,B]=6i\,\Im(c^2)\prod_{\rm cyc}(a_ib_j-a_jb_i)$ with $c=(Z_1^\dagger JZ_2)(Z_2^\dagger JZ_3)(Z_3^\dagger JZ_1)$. Proof: $[A,B]=VKV^\dagger J$ with $K_{ij}=(a_ib_j-a_jb_i)G_{ij}$, $\det K=2i\,\Im c\prod$, and $\det G=2\Re c$ for null columns. With a positive form $h$ in the place of $J$, $\det G_h\,\Im c_h$ stands for $\Im(c^2)$, with no factor of one half (ChatGPT's form; corrected in R1517, the record had a half here). 200 draws, largest miss $2\times10^{-10}$.

## 7. One record, and the link (network paper)

- For a record of weight two the chance $P_t(z)$, averaged over the directions of the reference at one distance, is one, and its mean pull is $\tanh\rho$ (quadrature at three distances). So the law of the distance stays, and the mean reference moves to $(2/K)z$ in the ball (ChatGPT, after Entry 609).
- The correlation of a massless quantum on the leaf at one time is $G^2/4\pi^2\ell^2$ with $G$ the inverse chord; twice its inverse is $(j+1)/\ell$, the outward slope of the harmonic extension into the four-space plus $1/\ell$ (ChatGPT).
- With clocks uneven against rulers, $w=N/\Omega$, the square of the link stays the correlation exactly for $w=a+b\cdot q$ (ChatGPT). I checked the residue $[(n-m)^2/2-j(j+2)/6]$ between the levels by hand. On the events this leaves a constant.
- **The tides summed.** With $E_{ij}$ the trace-free Ricci tensor of the leaf and $(\nabla\nabla N)^{\rm TF}=NE$, $\int N|E|^2dV=\frac16\int R\,\Delta N\,dV=\frac{8\pi G}3\int\rho\,\Delta N\,dV$. The Weyl tensor of the static four-space has $\sqrt{-g}\,C^2=8N|E|^2\sqrt h$, and for one conformal scalar the anomaly of the trace is $C^2/1920\pi^2$ plus terms that integrate to zero (Duff 1994, eqs. 21 and 30, through a fetch tool's account). So it adds up to $(\hbar/240\pi^2)\int N|E|^2dV=(2\hbar G^2/45)\int\rho\rho_{\rm t}\,dV$ with $4\pi G\rho_{\rm t}=\Delta N$, the matter times all that pulls. Checked for weak matter with an even example (ratio 1.000003). ChatGPT's further claim, that the energy of the state "square of the link" has this coefficient before its logarithm, was not computed here.

## 8. Wordings of R1514, after ChatGPT's review (Paper III, guide)

- "Beyond 45 degrees it pushes like a cosmological constant" was too strong. The second density is negative there, but the pull stays inward to the equator. The added mass is $\sqrt2-1$ at 45 degrees, zero again at 68.53 and $-1$ at 90. No fluid with an equation of state is meant.
- One body: the rule for the fibers holds down to where the leaves meet, which is just outside the Schwarzschild radius (ChatGPT: 2.117454 $GM/c^2$ for $\ell=10\,GM/c^2$; here 2.0008 for $\ell=100$).
- Along a fiber the sum is that of $Nm$, the mass by the length of the fiber.
- Harmonic by harmonic, all that pulls is $\lambda/(\lambda-3)$ times the matter, $\lambda=j(j+2)$: nothing for the constant part (corrected in R1517: the record said the even part, and degree two is even), 8/5 for the nine quadratic forms, which are the nine changes of shape of "Nothing stays at rest". Not in the paper.

## 9. Not taken

The force read from records (variance $D^2d^2$ told, $s^2d^2$ not): correct, and close to what the paper on records has. The response conditioned on a record, which sums to the usual expectation: a proposal. The thresholds at short distance ($B>5/2$, $B>4$; the two constants were checked): ChatGPT itself keeps them in notes. Five of nine modes of the simplex. The "apparent $\hbar$" of a reduced mass: the reduced mass is in Section 2 above, and the unit does not change. A second photon for $Q_{\rm o}$. Gauge fields from loops of comparisons: lattice gauge theory in other words, with the open step named by ChatGPT.

## 10. What was cut to make room

Paper II: the sentence on two rotating black holes that couple as one (Vines 2018 is still cited elsewhere), the reference Lynden-Bell and Katz 1995 in favor of Lynden-Bell, Katz and Bičák 1995, and fifteen places shortened by a few words (see `changes_R1515/active_ii.diff`). Paper on records: eight places shortened. Network paper: eight places shortened. No statement, number or reference to a result was removed.

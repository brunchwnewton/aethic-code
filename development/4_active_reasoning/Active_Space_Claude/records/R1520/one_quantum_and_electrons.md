# R1520: what localizing on one quantum adds to the action, and how electrons blend

**Corrected in R1521** (records/R1521/corrections_signs_and_a_film.md): the order at which the reference moves (Section 2), the weights for spins along the phase circles, bodies of equal strength, the squared norm and the second column (Section 3), and the limit for one helicity, which is now exact (Section 4). Each place is marked.

Claude Fable 5.2, January 1, 2027. The turn began as Claude Opus 5.6, which gathered the passages of the papers and of the journal and ran the first checks; Ajax then changed the model. ChatGPT had no part in this round.

## What Ajax asked

December 31, 2026: "what we have figured out so far for what 'gravity' or at least the Einstein Hilbert action or something becomes when we do localization on a single quantum determinate node??? Like do we get anything like my earlier idea that conditioning on the inertial background so as to 'blend out' the quanta to their 'classical form' gives us standard Law 1 gravity action stuff, BUT we get like an extra transformation adjustment as we localize on one quantum or something???" And: "I'd love to try to start getting the transition of things like Dirac fermion quantum fields like the electron field or something to such 'classical form' reductions".

January 1, 2027: whether this is his idea that one quantum "falls under the radar" of gravity, whether the localization block is tied in, and whether his journals of early 2026 already have the charge and the radius as one thing (Section 6).

His own entries on this: 635 (the constant of gravity breaks down for one particle, and Law 1 proper needs the inertial background and many particles), 642 (many photons give Law 1, and localizing about one of them tilts the space about it), 644 (spin as the bookkeeping between the localized and the delocalized regime, with Dirac's Lagrangian as the structure of the translation), 652 (one form for a single quantum and for the classical case), 1045 (a localization that isolates a node lets the whole background go to a point), 1048 and 1049 (no one localization isolates both ends of a propagator; a wave as one object and the inertial background).

## 1. The first question: what the papers had

- Blended: at the reference that all quanta select together the action is the ordinary one, Einstein and Hilbert's for the leaf plus the matter (Paper III, Proposition 11; Paper II after Proposition 3; in time Paper III, Proposition 12).
- From any other reference the same function splits exactly into the action of the leaf at a moment of rest and a price for events that no longer stand at one time (Paper I, Proposition 47, equation for the split). At a balanced reference the second part has no first order.
- A record that prunes to one state leaves one line $T$, and on the leaf of another reference $S$ the matter term is larger by $\frac43m\ln\cosh\rho$ for each quantum (records paper, Proposition 17). So to localize on a quantum is to move the reference to its line.
- A quantum with the share $w$ of the weight draws the reference to the distance $\rho$ with $e^{-2\rho}=1-2w$. The lead $1-2w$ of the rest is the localization block, and for a neutral body it is $-g_{tt}=1-2M/r$ (network paper, Proposition 3 and "The block"). Past one half the rest gathers at one point (Paper II, "A localization that isolates one node").
- One body alone has no mass, no scale and no curvature, and $n$ quanta in one state have $1-1/n$ of the curvature of smooth matter (network paper, Proposition 2; records paper, Proposition 16).

## 2. New: the action at the selected reference, in closed form

Let the rest be spread evenly over the leaf of $T_0$. Its mean of $\ln|\langle T,Z\rangle|^2$ at the distance $\rho$ is $2\ln\cosh\rho$, because $\ln|\cosh\rho-\zeta\sinh\rho|^2$ is harmonic in $\zeta$. The quantum's own line gives $-2\rho$ on the geodesic toward it. So the cost along that geodesic is

$$F(\rho)=-2w\rho+2(1-w)\ln\cosh\rho .$$

$F'=0$ at $\tanh\rho=w/(1-w)$, that is $e^{-2\rho}=1-2w$, where $\cosh^2\rho=(1-w)^2/(1-2w)$. Hence

$$F_{\min}=2(1-w)\ln(1-w)-(1-2w)\ln(1-2w)=-w^2-w^3-\dots,\qquad F''=\frac{2(1-w)}{\cosh^2\rho}=\frac{2(1-2w)}{1-w}.$$

At one half $F_{\min}=-\ln2$ and the stiffness is zero. By Paper III, Proposition 11(d), the action of the leaf is $\frac23M$ times the cost up to a constant, so at the selected reference it lies lower by $\frac23M\,[(1-2w)\ln(1-2w)-2(1-w)\ln(1-w)]$, for a small share by $\frac23m^2/M$. The reference moves at first order in the share, by $\rho=w+\dots$, and the old leaf is out of balance at first order. Only the least action changes at second order. (Corrected in R1521. This had said that to first order a quantum is a test body on the leaf of the background and that the move of the reference is of second order.)

The two parts. The component $\zeta$ of a lift along the move is spread evenly over the unit disk, so its real part $x$ has the density $\frac2\pi\sqrt{1-x^2}$, for which the mean of $\ln(1-ax)$ is $\ln\frac{1+s}2+\frac{1-s}{2(1+s)}$ with $s=\sqrt{1-a^2}$. With $a=\tanh\rho$ and $r=\tanh\frac\rho2$ the part at rest, the mean of $2\ln|\mathrm{Re}\langle T,Z\rangle|$, is $r^2+4\ln\cosh\frac\rho2$, and the price of time is the rest of $2\ln\cosh\rho$, which is $2\ln(1+r^2)-r^2$. For a small move they are $\frac34\rho^2$ and $\frac14\rho^2$, and the second stays below $2\ln2-1=0.386$. The quantum's own line lies on the geodesic and has no price of time.

## 3. New: electrons

**The ladder.** Count the quanta of a massless field by four oscillators: $n_1,n_2$ for the two components of the lift, $n_r$ for the component of the reference and $n_v$ for that of the view (Paper II, Proposition 34; Paper IV, Proposition 12). The helicity is $\frac12(n_r+n_v-n_1-n_2)$, the energy $\frac12(n_1+n_2+n_r+n_v)+1$ in units of $\hbar c/\ell$, and the spin about the phase circles $\frac12(n_r-n_v)$. A move of the reference along the first component of the lift is $e^{\rho(K_+-K_-)}$ with $K_+=a_1^\dagger b_r^\dagger$, $K_-=a_1b_r$ and $K_0=\frac12(n_1+n_r+1)$, summed over the quanta. These obey $[K_-,K_+]=2K_0$, and $e^{\rho(K_+-K_-)}=e^{\tanh\rho\,K_+}(\cosh\rho)^{-2K_0}e^{-\tanh\rho\,K_-}$. So a state with $K_-\Omega=0$ has

$$\langle\Omega|e^{\rho(K_+-K_-)}|\Omega\rangle=(\cosh\rho)^{-N},\qquad N=\sum_{\text{quanta}}(n_1+n_r+1).$$

**Closed shells.** The waves of spin one half with the energy $d+\frac32$ number $(d+1)(d+2)$. Filled up to $d=D$ they hold $n=\frac13(D+1)(D+2)(D+3)$ electrons: 2, 8, 20, 40, 70. $K_-$ takes each wave to one of the shell below, which is taken, so $K_-\Omega=0$ for every direction of the move. A closed shell has as many quanta in either component of the lift and as many in the view as in the reference, so $N$ is the sum of the energies, $W=\frac34n(D+2)$: 3, 18, 60, 150, 315, for many $\frac34 3^{1/3}n^{4/3}$. The turns about the reference only change the phase of the state, so between any two references its amplitude is the kernel $K_W$. In general a state that no step lowers and that the turns leave as it is has $N=E+J$, its energy plus its spin about the phase circles: $2s+1$ for one quantum in its lowest wave with its spin along the phase circles, $3n$ for $n$ such photons in one state (energy $2n$, spin $n$; the alignment was added in R1521), and 1 for an electron with its spin against the phase circles.

**What closed shells lack.** For a determinant of waves the density of pairs is $\rho(x)\rho(y)-|\gamma(x,y)|^2$ with $\gamma(x,y)=\sum_k\varphi_k(x)\varphi_k(y)^\dagger$. On the unit sphere of lifts, in the frame of a lane, $\gamma=(A+iB\,\mathbf n\cdot\boldsymbol\sigma)/4\pi^2$ with $A=\sum_{d\le D}(d+2)U_d$, $B=\sum_{d\le D}U_d'$ and $U_d=\sin((d+1)\chi)/\sin\chi$. Checks: the trace at $\chi=0$ gives the density $n/2\pi^2$, and the integral of $|\gamma|^2=2(A^2+B^2)/16\pi^4$ gives $n$. The masses of bodies at rest are sums over pairs of the inverse chord $G=1/(2\sin\frac\chi2)$, so for bodies of equal strength (added in R1521) the mean mass is that of smooth matter times $1-x_n$ with

$$x_n=\frac{\langle(A^2+B^2)\,G\rangle}{2n^2\langle G\rangle},\qquad\langle G\rangle=\frac8{3\pi}.$$

Exactly $x_2=\frac12$, $x_8=\frac5{28}$, $x_{20}=\frac{5381}{57750}$, and $x_nn^{2/3}\to0.6453$ (numerically, from $D=200$ and 400). With a mass and both spins the waves of the other sign of Weyl's operator are filled as well, which adds $\sum_{d\le D+1}dU_d$ to $A$ and takes $\sum_{d\le D+1}U_d'$ from $B$: $n=4,16,40$, $x_4=\frac3{10}$, $x_{16}=\frac{23}{210}$, and $x_nn^{2/3}\to\frac9{16}(\frac32)^{1/3}=0.6439$. The last is Dirac's exchange energy $\frac34(\frac3\pi)^{1/3}\rho^{4/3}$ per volume with $\rho=n/2\pi^2$, over the direct energy $\frac4{3\pi}n^2$. For $n$ quanta in one state $x_n=1/n$. Two electrons lack as much as two quanta in one state, and more from there on, since each leaves a hole around itself where the inverse chord is largest.

**Closing a leaf.** The closed shells are even and isotropic, with the density $\rho=W\hbar c/2\pi^2\ell^4$ on the lifts and the pressure $\rho/3$. The static universe asks for $4\pi G_N(\rho+p)=1/\ell^2$ and $\Lambda=1/\ell^2+8\pi G_Np$, so $G_N\hbar/c^3\ell^2=3\pi/8W$ and $\Lambda\ell^2=\frac32$. For $W=3$ this is the world closed on two quanta of Paper II, Proposition 35. The charges have to cancel, and the energy of the empty leaf is left out, as there.

**Separate electrons.** For electrons about separate lines the squared norm of the determinant (corrected in R1521) is the determinant of their kernels, for two $1-(1-t^2)^2$ with $t=\tanh$ of their distance. So they are separate bodies up to their overlaps.

**One electron.** In Paper I, Proposition 61, the stationary points obey $\bar Pl=mr$ and $Pr=ml$. For $\det P=m^2$ and $P$ positive write $P=mA^2$ with $A=e^{\eta\,\mathbf n\cdot\boldsymbol\sigma/2}$ positive. Then $\bar P=mA^{-2}$, and the solutions are $l=A\xi$, $r=A^{-1}\xi$ with one spinor $\xi$. They have $\bar\Psi\Psi=2|\xi|^2$ and $\Psi^\dagger\Psi=2|\xi|^2\cosh\eta$. Since $l$ transforms by $A$ and $r$ by $A^{-1}$ under a boost, these are the two readings of $l=r=\xi$ at $P=m$. The second column is fixed by the first and the momentum, $r=mP^{-1}l$. (Corrected in R1521. This had said that it holds the momentum and nothing besides, but both columns depend on $\xi$.) With Paper II, Proposition 1, the source is $\bar\Psi\Psi\,p^\mu p^\nu/m$, dust for every spin. This is Ajax's proposal of Entry 644 in the form that this completion allows.

## 4. What is put in, and what is open

- That the same action holds after a change of reference is clause (c) of Law I, which is assumed. Sections 1 and 2 hold at a moment of rest, and the statements on curvature hold in the mean.
- Which half of the change of an amplitude gravity reads between two held ends is open, as before.
- The closed shells are those of a massless field on a round leaf at rest. Open shells, a mass in the shells, the field in time and electrons that act on each other are not done.
- The boosts of Proposition I.61, the second column and the mass are put in by hand, as Paper I says. Nothing here derives the size of a mass.
- The limit 0.6453 for one helicity is numerical. (R1521: it is $3^{4/3}(1+2\ln2)/16=0.645306$, exactly.)

## 5. Earlier work

The exchange term is Dirac's (Math. Proc. Cambridge Philos. Soc. 26, 376, 1930; not read in full). That the lowest state of free fermions of a given number on a sphere has filled shells, with an energy that grows as the power $d/(d-1)$ of the number, is in Komargodski, Mezei, Pal and Raviv-Moshe, JHEP 09 (2021) 064 (not read in full: the abstract, the introduction and part of Section 6.1, through a fetch tool's account). The formula for $e^{\rho(K_+-K_-)}$ is the standard one for coherent states of this group. That Dirac's equation ties the two columns by the boost from the rest frame is in the textbooks. New here, to our knowledge: the cost at the selected reference and its two parts in closed form, the kernel $K_W$ of closed shells between two references with the energy as weight, the shortfall of closed shells on a closed leaf with its exact values, and the closed leaf of $n$ electrons.

## 6. The journals of early 2026 on charge and radius

Ajax asked whether his journals on the site already have the charge and the radius as one thing in early 2026. Read: the two files "Generally Crappy Intermediate Active Reasoning Attempts" #1 and #2 in `development/journals` of the repository `brunchwnewton/aethic-code` (commit of December 29, 2026), 902 dated entries from May 5, 2025 to May 25, 2026.

- Entries with the charge and the radius (or the radial angle) in one sentence: 1 in June 2025, 2 in October, 1 in November, 11 in December 2025, 31 in January 2026, 42 in February, 28 in March, 13 in April, 1 in May.
- December 31, 2025, 4:13 PM: the charge as closely connected to the radial angle.
- January 7, 2026, 8:16 PM: a table of transformations, with a cycle between "the radial-charge mode and the mass-mu mode".
- January 23, 2026, 4:03 PM: whether a quarter turn takes the radial angle to the charge angle and the charge angle to minus the radial angle.
- January 24, 2026, 11:43 AM: the two angles as coordinates of one basis that work jointly.
- February 5, 2026, 7:28 PM: the direction of the radial angle and that of the charge angle "are the same direction" on the four-sphere.
- February 15, 2026, 2:47 PM: a turn by 90 degrees makes the two swap places, and by 180 degrees negates them. This is the entry that the site's list cites for "Radius and charge trading places".
- Neutrinos with the charge: May 12, 2026, 6:07 PM (the neutrino as the back side itself, without charge because its charge lies only there) and May 14, 2026, 4:51 PM.
- The words "unification principle" occur in none of the four journal files, and "charge-radial" in none; "radial-charge" occurs once, on January 7, 2026.

So the concept has a dated record from December 2025 on, under the names radial angle and charge angle, and the swap is on record three weeks before the date that the site's list gives.

## 7. Files

Changed: active_network (37 pages, one more), active_ii (53) and active_held (27). The other eight papers are as in R1519. New code: `code/r520_round1520.py`, 16 of 16 checks. No statement has a new number; Proposition 2 of the network paper has the new parts (d) and (e).

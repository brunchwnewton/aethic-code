# What Makes a Direction Spacious?
## Second review and proposed additions for Claude Fable

**Ajax Benander · R1402 · 19 December 2026**  
The line numbers refer to the 1,083-line TeX source, including its revision comments. Proposition numbers refer to the active text. The proposed results below are my extensions of this draft. They carry no claim of priority.

### Editorial judgment

Keep the paper. The revision now makes it possible to disagree with the physical hypothesis while following exactly what the mathematics proves. The most productive next edit is to connect Propositions 17 and 38. The first identifies a direction that the spin ray forgets. The second provides a family of joint states. Together they tell us **which measurement statistics can recover precisely that direction**. This would bring the title, the Aethic motivation and the strongest example into one argument.

I would put the short correlation identity and its interpretation in the main text. The proof about orientation fits in Remark 16. The results on changing references and finite cells could go in an appendix. Resist lengthening the abstract or the list of results.

### What the revision settles

- **Both determinate nodes constrain every route.** Proposition 27 now starts from an agreeing cluster inside the common endpoint conditions. Grouping outcomes in a detector cell does not automatically license coherent addition. Corollary 35 makes the additional transport hypothesis explicit, and Example 37 explains why phases alone can give negative weights.
- **The route formula has the right sign.** With $H(x,y)=Q(x,y)+iQ(Ix,y)$ the first slot is antilinear. For a unit $u$, the contributions $u$ and $Iu$ cancel when the second receives a further quarter turn.
- **Reference selection is more precise.** Theorem 43 now handles escape along a geodesic, tangential approach and both half-weight cases. Theorem 50 makes a sufficiency claim. Proposition 53 tells us which part of the transport its determinant measures.
- **The gravity argument is substantially better.** At fixed momentum and normalization, the stress of a single massive plane wave cannot distinguish its polarizations. Example 63 shows a transverse momentum density carried by a coherent pair. Example 65 changes a phase gradient while leaving every local spinor ray, norm and current unchanged. The ray of the whole field retains information that a collection of pointwise rays discards. All three claims are conditional on the chosen dynamics and stress tensor. The table in §10 deserves to stay.
- **The chronology now matches the author's correction.** The broad motivation concerning interference belongs to 2024. The more specific Bloch-arena formulation belongs to early 2026. The supplied “Opening Move of Active Reasoning” footnote dates the journal formulation by 9 April 2024 and the development involving determinate nodes and the Bloch sphere to around 9 February 2026. Those are the author's reported dates. The footnote does not independently date the present cubic model.

## 1. A conditional answer to the title

**Proposed insertion after Proposition 38.** Distinguish the outcome of one measurement from the distribution of outcomes over repeated trials and from the underlying geometric identification. Use the equivalence under a stated set of interventions from Example 1. Ask which lifts give the same outcome distributions for every permitted setting. This is a question the present model can answer.

Write $z_\perp=\varepsilon\bar z$, $t=(1+s)/2$, and $\mathcal D=\sqrt{1-s^2}$. The state already in §7 is

$$
|\Psi_s(z)\rangle=\sqrt t\,z\otimes|+\rangle+
\sqrt{1-t}\,z_\perp\otimes|-\rangle .
$$

Let $X_m,Y_m,Z_m$ be the usual Pauli matrices in the ordered marker basis $(|+\rangle,|-\rangle)$. In the notation of Proposition 17, $z^\dagger\boldsymbol\sigma z=\mathbf n$ and $z^\dagger\boldsymbol\sigma z_\perp=\mathbf e+i\mathbf e'$. A direct calculation gives

$$
\boxed{
\begin{aligned}
\langle\boldsymbol\sigma\otimes Z_m\rangle &= \mathbf n,\\
\langle\boldsymbol\sigma\otimes X_m\rangle &= \mathcal D\,\mathbf e,\\
\langle\boldsymbol\sigma\otimes Y_m\rangle &= \mathcal D\,\mathbf e'.
\end{aligned}}
$$

Indeed $z_\perp$ has Bloch vector $-\mathbf n$, so the diagonal terms of the first expression add. The two cross terms of the other expressions take the real and imaginary parts of the mixed spin matrix element with coefficient $2\sqrt{t(1-t)}$. The two marginal Bloch vectors are $s\mathbf n$ and $(0,0,s)$. Neither marginal changes around the phase circle.

**Consequences.** The first comparison recovers precisely the spin ray. For $|s|<1$, the first two comparisons recover precisely the event of Assumption 13, since $(\mathbf n,\mathbf e)$ fixes $z$ up to sign. At $s=0$ both subsystems separately are maximally mixed. The event can still be reconstructed entirely from correlations. This is a distinction worth drawing for readers. Reading the marker by itself gives no direction.

Take $z=(1,0)$ and $w=iz$. At $s=0$ the two joint states, up to overall phase, are $(|0,+\rangle+|1,-\rangle)/\sqrt2$ and $(|0,+\rangle-|1,-\rangle)/\sqrt2$. The spin and marker separately give identical statistics. The product of their two $X$ outcomes is always $+1$ in the first preparation and $-1$ in the second. This particular pair can be separated in one trial.

For general $w=e^{i\theta}z$ the difference in the two vectors of $X_m$ correlations has length

$$
2\mathcal D|\sin\theta|=2\mathcal D\sin\delta(z,w).
$$

This separates an exact identification from finite experimental resolution. For every nonzero $\mathcal D$ the ideal table distinguishes the events. As $\mathcal D$ approaches zero the signal vanishes continuously. A finite record can lose the distinction earlier.

### A general test for a chosen family of settings

Assume a fixed marker calibration, known $s$, access to spin marginals and spin measurements along any unit axis $\mathbf u$. Permit joint product measurements with marker axes $\mathbf v$ from a specified set $M$. Put

$$
R_z=(\mathbf e,-\mathbf e',\mathbf n)\in SO(3),\qquad
L_s=\operatorname{diag}(\mathcal D,-\mathcal D,1).
$$

For outcomes $a,b\in\{-1,+1\}$ expansion of the two projectors gives

$$
p_z(a,b\mid\mathbf u,\mathbf v)
=\tfrac14\left[1+a s\,\mathbf u\cdot\mathbf n+
 b s\,v_3+ab\,\mathbf u\cdot R_zL_s\mathbf v\right].
$$

Define the real subspace $W$ spanned by $s(0,0,1)$ and the vectors $L_s\mathbf v$ for all $\mathbf v\in M$. The formula implies that two lifts have identical permitted statistics exactly when $R_z$ and $R_w$ agree on $W$. The converse uses the freedom to measure all three spin components and recover each coefficient from the outcome probabilities.

| Dimension of $W$ | Data fixed by the statistics | Quotient of the lifts |
|---|---|---|
| 0 | No direction | A point |
| 1 | One oriented axis | A sphere, specifically the ordinary Bloch ray when the axis is the third axis |
| 2 or 3 | The whole oriented frame | $SO(3)\simeq S^3/\{\pm1\}$ |

Two independent vectors suffice because a rotation also carries their cross product. This proves the table.

**Scope.** This derives the event equivalence for a specified family of ideal comparisons. To derive spatial recordability one must still justify which comparisons the Aethic histories make available, which outcomes persist together as records and why those records describe position. The table concerns probabilities across repeatable preparations. It confers no simultaneous sharp outcomes for incompatible settings. For generic $z,w$ the joint states overlap, ruling out perfect one-trial discrimination.

There is a second important limitation. Feeding an isolated spin ray into a device cannot implement this entire family. The input density matrices of $z$ and $iz$ coincide, while the squared overlap of the two proposed outputs is $s^2$. For $|s|<1$ the preparation must carry additional relative information. The paper should locate that input in the lift or a preparation reference. In Remark 19's extension $z=q\xi$, observations of $z$ alone cannot separate $q$ and $\xi$, since $(qh,h^{-1}\xi)$ gives the same $z$ for every $h\in SU(2)$. This is exactly where a spatial frame and an independently prepared spin still need to be distinguished.

## 2. Can the electrons and the plate all be there at once?

**Yes, in a consistent extension.** This check uses ordinary many-electron quantum mechanics as input. R1402 gives the opening in Remark 19. It does not yet derive many-electron dynamics. The distinction matters because there is a reading of the simplest ansatz that really would fail.

At one reference $[T]$, an event $[q]$ specifies the ray $[q e_1]$ of its first column. This is the ray of a frame axis. If every electron present were required to have that very polarization, arbitrary spin preparation at a given place would be impossible. Instead take the event frame to be common, with a separately variable spin component $\xi$ expressed in it. In a calibrated patch the physical spin column is $q(x)\xi$. In particular $q(x)e_1$ and $q(x)e_2$ are orthogonal in the very same frame. The change of local frame representative $q\mapsto-q$ can be accompanied by $\xi\mapsto-\xi$, keeping the physical column fixed. A coherent experiment must retain consistent relative phases across paths.

**What the metric measures.** In Proposition 38,

$$
g_{\rm comparison}=g_{\rm Bloch}+\mathcal D^2\eta^2
$$

is the metric induced by a specified family of joint states. The coefficient measures sensitivity to a phase turn in that comparison. In the pure, balanced example it also equals the squared distinguishability of the alternatives marked by $m_L,m_R$. They are the two alternatives defined in §7. Identifying them with actual apertures requires a preparation rule. A single electron's distinguishability cannot determine the number of spatial directions available to the plate. In fact, assigning the same physical metric at the same event to two experiments with different $\mathcal D$ would give different lengths to the same normalized vertical generator. The paper needs a separate selection or coupling rule before identifying either metric with a shared spatial metric.

**Direct composition check.** Take one occupied electron mode per mutually orthogonal, fixed orbital label $j$, with a normalized internal state $\Psi_{s_j}(e^{i\theta_j}z_j)$ of §7. Antisymmetrize the occupied states. The overlap of normalized Slater determinants is the determinant of the one-body overlap matrix, as follows by expanding both antisymmetrizations. With these orthogonal labels it is diagonal. Hence

$$
|\langle\Phi(\theta)|\Phi(\theta+d\theta)\rangle|^2
=\prod_j\left(1-\mathcal D_j^2\sin^2d\theta_j\right),
\qquad
ds_{\rm phase}^2=\sum_j\mathcal D_j^2\,d\theta_j^2 .
$$

The second equation is the quadratic term of one minus the first. Fixed spectators contribute a factor of one. A common turn gives the sum of the coefficients. These are directions of comparison of the whole state. No new coordinate of ordinary space is assigned to any electron. This simple sum depends on the independence and orthogonality hypotheses. Correlated states can give mixed terms, and an individual electron need not have a pure Bloch ray at all.

### Two electrons through the same slits with one shared apparatus

Take orthonormal orbital modes $f_L,f_R$ propagated to the screen. They may overlap locally. Let $f_\phi=(f_L+e^{i\phi}f_R)/\sqrt2$. In a common spin frame occupy the two spin orbitals $f_\phi\uparrow$ and $f_\phi\downarrow$ in an antisymmetric state. Their spatial density is $2|f_\phi(x)|^2$. The two spins use the same spatial orbital. Double occupation of the identical spin orbital would instead give a zero determinant. This is the standard [two-electron exclusion example](https://www1.udel.edu/pchem/C444/spLectures/04242008.pdf#page=13).

To include a shared plate, let $A_k$ be its normalized state conditional on $k$ electrons using the right arm. Include any other correlated spectators in these states. With the creation order fixed as up then down, write $|ij\rangle=c^\dagger_{i\uparrow}c^\dagger_{j\downarrow}|0\rangle$. The indices denote occupied modes, never permanent electron identities. One idealization of a spin-insensitive interaction is

$$
|\Phi\rangle=\tfrac12\left[
 |LL\rangle|A_0\rangle
 +e^{i\phi}(|LR\rangle+|RL\rangle)|A_1\rangle
 +e^{2i\phi}|RR\rangle|A_2\rangle
\right].
$$

In a spin-summed one-body density the cross terms change one occupied arm at a time. When the other mode is left they bring in $\langle A_0|A_1\rangle$, and when it is right they bring in $\langle A_1|A_2\rangle$. Adding both spin contributions gives

$$
\begin{aligned}
n(x)&=|f_L(x)|^2+|f_R(x)|^2+
2\operatorname{Re}\left[e^{i\phi}f_L(x)^* f_R(x)\,s_{\rm eff}\right],\\
s_{\rm eff}&=\tfrac12(\langle A_0|A_1\rangle+\langle A_1|A_2\rangle).
\end{aligned}
$$

With all three apparatus states identical this is the full pattern above. With mutually orthogonal records the one-body fringe vanishes. The density integrates to two in both cases. If $A_0=A_2$ is orthogonal to $A_1$, the one-body fringe is again absent, yet the $LL,RR$ coherence survives in the two-body state. This is a reason to ask which **joint histories** a record separates. It also shows why a single visibility cannot characterize the entire experiment. The plate here is an effective record system. A microscopic treatment of exchange with its electrons, interactions and gravitational feedback is still open.

## 3. What several calibrated references can recover

**Suggested corollary to Corollary 49.** Fix a common null line as the probe, and suppose the readings at different references can be registered in their own known frames. Event readings at a family of references separate all null lines exactly when the references do not lie on a single real geodesic. Ray readings separate all null lines exactly when the references do not all lie on a single complex geodesic.

For events, two distinct boundary points coincide at a reference precisely when they are opposite ends of one real geodesic through it. The same pair can remain identified at every reference only if all the references lie on that geodesic. Conversely its two endpoints then give an indistinguishable pair.

For rays, two distinct null lines $[Z],[W]$ have the same spin ray at $[T]$ precisely when their normalized representatives $T+\hat z,T+\hat w$ have proportional orthogonal parts. This is equivalent to $T\in\operatorname{span}_{\mathbb C}\{Z,W\}$. The plane has signature $(1,1)$, since two distinct null lines in signature $(2,1)$ cannot be mutually orthogonal. Its negative lines form the unique complex geodesic through those two boundary points. All boundary points of that geodesic share a ray at every reference in it. This proves both directions.

Thus two different references leave one ambiguous event pair and a whole ambiguous boundary circle for ray readings. Three references spanning $\mathbb C^3$ suffice for both. Three references on one complex geodesic but off any one real geodesic suffice for events alone. This is a precise sense in which scrubbing can recover information across localizations. It assumes a common probe and calibrated access to each rendering. It gives no operation on an already reduced spin state that recreates lost information.

## 4. Two short mathematical additions

### Why the only ambiguity is a sign

Remark 16 shows that conjugation exchanges $I$ and $-I$. Add the other half of the argument. In Proposition 6 take the three-dimensional $+4$ eigenspace of $K_T$ with its metric $B$, and put $h=-B$ on the odd part. For $Y$ in that eigenspace define a real operator on the odd part by

$$
h(A_Yu,v)=-\tfrac12\,d^3D(Y,u,v).
$$

In the displayed Pauli basis $Y_j=X(\sigma_j,0)$ the mixed term of the determinant gives $A_{Y_j}O_z=O_{\sigma_j z}$. Thus the $A_{Y_j}$ anticommute in orthogonal directions and square to one for unit directions. Their product in an ordered orthonormal basis is

$$
A_{Y_1}A_{Y_2}A_{Y_3}O_z=O_{iz}.
$$

The product changes by the determinant of an orthogonal change of basis, since the Clifford product of mutually orthogonal vectors equals its alternating part. Hence $D$ and the marked $C_T$ specify the pair $\{I,-I\}$. Orienting this particular three-plane selects one. This also connects the clock to the same mixed term that yields the Weyl symbol in §9. It does not fix the rate.

### Finite cells at both ends

In Corollary 35 let the two horizontal paths have initial lifts $a_1,a_2$ and terminal lifts $b_1,b_2$. Close the two pairs of endpoint rays by the short arcs of Remark 36. Assume neither pair is orthogonal. Set $A=a_1^\dagger a_2$, $B_*=b_1^\dagger b_2$ and $\rho(c)=\operatorname{dist}(\arg c,\pi\mathbb Z)$. Following path one, the closing arc, the reverse of path two and the initial closing arc gives holonomy $A\overline{B_*}/|A B_*|$. Indeed a short horizontal arc to a given lift removes the phase of its overlap with the starting lift.

Since $\cos\delta=|c|\cos\rho(c)$, one has $\rho(c)\le\delta$. If the initial and final **event** cells have diameters $\epsilon_A,\epsilon_B$, then

$$
\operatorname{dist}(\Omega,2\pi\mathbb Z)
\le 2\big[\rho(A)+\rho(B_*)\big]\le 2(\epsilon_A+\epsilon_B).
$$

The left side is also at most $\pi$, so the restriction is useful for sufficiently small cells. This includes the earlier common-start case. It remains conditional on horizontal event transport, the chosen closures and event-sensitive endpoints. Ray-only detectors need not obey it. The bound is a necessary condition, with no implication that allowed paths all interfere.

## 5. Specific changes before circulating the draft

| R1402 location | Recommendation |
|---|---|
| Abstract, line 96 | Cut the roughly 390-word abstract to one argument. State the event assumption, identify the missing direction, give a comparison that recovers it, and end with the open physical selection question. Keep the full inventory in §1.3. |
| Lines 119, 138, 141 | Distinguish the bare cubic, a marked reference, its orientation and the physical interpretation of the quotient. For a nonzero common frequency it is $A/\kappa$ that is a complex structure. A transported frame **can** return turned. |
| Remark 4, line 196 | There are 64 unknown entries of $L$. Matching the coefficients of the cubic $dD_X(LX)$ gives a system of rank 56. In the basis checked here 119 coefficient rows are nonzero. The dimension count $64-56=8$ and hence $28-8=20$ stands. |
| Lines 408, 417, 439 | The clock turns the **lift** and fixes the ray. Replace “none is necessary” in Example 26. A nonconstant single cosine necessarily satisfies the two-shift identity and its stationary kernel necessarily has maximal finite-table rank two. Reference isotropy is a sufficient mechanism. One rank-two sample or one successful test at one pair of shifts is insufficient. |
| Lines 680–691, 741 | The cost is proportional to a negative log-likelihood under the stated sampling model. Require distinct positive-weight lines in Theorem 50, or merge repetitions before applying the half-weight test. For example, weights $0.3,0.3,0.4$ with the first two lines coincident have a heavy atom. |
| Lines 824–829, 883–897 | Take $\mu\ge0$ or write $\lvert c\rvert=\lvert\mu\rvert$. Sign invariance of bilinears permits descent under simultaneous sign reversal of the relevant fields. Keep their amplitudes and independent preparation data. If the single endpoint vector in the source is unnormalized, retain its squared norm in the denominator. |
| Lines 1036, 1057 | Uniqueness uses existence and strict convexity under the weight threshold. The conclusion lists five successor criteria while announcing four. |
| Lines 1064–1078 | Keep the dated distinction about the author's ideas. Move the per-result credit list, model-to-model review history and bibliography search diary to a provenance supplement. In the paper retain the author's conceptual role, the models' substantial roles in derivation, writing and checking, and an accurate statement of what the author has personally verified. Update the pending-review sentence only after that review. |

### Possible replacement abstract

Why can a direction be lost from a spin ray yet remain available to another kind of record? We examine this question in a real eight-dimensional model with a determinant cubic. A marked reference identifies its projective singular locus with a sphere of lifts. Quotienting by phase gives the Bloch sphere. Quotienting by sign gives a space of frames, interpreted provisionally as events. Each event consists of a Bloch ray and a tangent direction. A phase turn fixes the ray and rotates the tangent direction through twice the angle. In a family of spin–marker preparations, one set of correlations recovers the ray and a second recovers the missing direction, even when each subsystem separately is maximally mixed. We also give conditions for a single interference frequency and show how a change of reference can separate lifts identified at the original reference. The construction exhibits two distinguishability relations within one geometry. Which comparisons become stable spatial records, and which can enter a gravitational source, remain open.

### Verification

I compared the active R1402 text with R1400 and its review. The source contains 76 unique labels and 31 distinct cited bibliography keys, with no missing internal targets. I built a 29-page diagnostic copy with Latin Modern and BibTeX in place of the unavailable biblatex and Biber setup. This checks the body and numbering. It does not certify the original bibliography rendering. I did not have Claude's supplementary script or the separate provenance log. I did not perform a new literature or priority survey.

The accompanying Python script contains independent symbolic and numerical checks, including the two-electron partial trace, a five-mode overlap, the marker statistics, the sign construction, the two-endpoint bound and examples of the two reference criteria. The arguments above establish the general statements under their hypotheses. The numerical examples check implementations and signs.

# Part H — One galaxy, many realizations

**Projective Gravity · cubic foundations v0.11 · §§28–36 · 20 December 2026**

*Alternate galaxies, the galaxy normal, the baryonic Tully–Fisher relation, Hubble redshift and the role of surrounding structure*

**The author's hypothesis.** Every galaxy on our sky is **us again**, at the level of the underlying galactic object. The realization that includes us is one stationary choice of reference, ordinary and ortho structure, inertial background and matter records. A different pair of lanes can shift the reference and select a different realization of that same content. The structure along the comparison helps determine both which lanes are admissible and which galaxy becomes visible. On this hypothesis the sky samples a space of possible realizations. Its apparent depth need not be a pre-existing Euclidean distance between copies of matter.

This is a proposed interpretation of the project. The mathematics below shows ways to formulate and test it. Observations have not established the interpretation. In particular, a shared mathematical space of alternatives does not imply that two galaxies share their material identity. That last assertion is the physical hypothesis to be tested.

**What this part adds.** There is an explicit map from a lane pair into a stationary reference, a calculation in which almost imperceptible shifts of that reference turn the selected disk axis, and a critical input where a finite lane change sends a candidate distance to infinity. The same construction distinguishes the average spectral shift from a rotation signal. It admits an exact fourth-power transformation law on a restricted family of images. A statistical model shows how surrounding structure can change the fraction of apparently disordered galaxies even at fixed lane separation. Several simple identifications fail. Those failures constrain the proposed map.

**Reading route.** §§28–30 give the ontology and the selection construction. §31 derives the normal and a test involving disk thickness. §§32–33 treat Tully–Fisher as a measurement question. §34 gives the Hubble construction. §35 treats clusters and morphology. §36 gives the source trail, tests and decisions. The notation is local to this part. “Exact” refers to the stated mathematical model. “Trial” marks an added physical rule. “Diagnostic” denotes a comparison with data or a numerical example, with its limits stated.

## 28. From one opening space to a sky of galaxies

### 28.1. The distinction that changes the program

Think about what would have to change to see a different galaxy. In a conventional lens calculation the source already has its stars, its disk and an inertial frame. The light is then transported. Here the proposed change of reference reaches further back. It can change which comparisons count as nearby, how the ordinary and ortho roles are assigned, what the stars are collectively doing relative to the selected inertial frame, and which distributions can be recorded as matter. The formation of an image is the last operation in that sequence.

Let $\mathcal U$ stand for the single opening space with its Aethic constraints, centrade relations and possible records. A point $q$ in the space of realizations is an admissible joint choice. Schematically write

$$
q=[\,T,\Pi,\{L_i,E_i\},\Omega,\mathcal C,\mathcal R\,]\ \in\ \mathcal M(\mathcal U).
$$

Here $T$ is a reference, $\Pi$ an extraction of an ordinary geometry where one exists, $L_i$ a local cubic description, $E_i$ its ordinary–ortho comparison, $\Omega$ the selected inertial background, $\mathcal C$ the retained material and boundary comparisons, and $\mathcal R$ a rule for records. Brackets divide out simultaneous relabelings that leave every specified comparison unchanged. The list is illustrative. Some choices can fail to yield a spacetime at all.

The fully realized double-leaf idea refers here to the continuous family of these choices and the admissible transitions among them. The existing eight-real-dimensional metric describes a single idealized spotlight with its paired backgrounds. A construction of all of $\mathcal U$ by gluing copies of that metric is **not** assumed. A local chart may encode more information than it can reconstruct using its own allowed changes of reference. This is the distinction between the “scrubbing” and return-with-holonomy possibilities in Entries 728, 773 and 823–825.

Let $q_O$ be our own stationary realization. For a sky direction $\hat s$ there can be several admissible comparisons $\gamma$ with that reading. Each carries paired lanes, a route among centrades, intermediate comparisons and a closing record. The operation of interest is

$$
(\mathcal U,q_O;\ \hat s,\gamma)\longmapsto
q_\gamma\longmapsto
\bigl(\text{image, spectral cube, clocks, correlations}\bigr)_{O,\gamma}.
$$

All terms use the same $\mathcal U$. Our view is the locally tied branch. A galaxy is a coherent **family** of nearby admissible histories. A different history can land in the same sky pixel with another depth or phase record. The count of directions is a count of readings at $O$. It need not index an equal number of separate galactic bodies in $q_O$. A change of charts on a fixed solution is a useful limiting control. It leaves invariant observables unchanged.

Three distinctions prevent this proposal from becoming empty.

1. Identical photographs, different photographs of an unchanged disk, and different conditioned realizations of one underlying object have increasingly strong freedom. Only the third expresses the full proposal.
2. A sky direction is not a full mode index. A bare two-sphere cannot smoothly parameterize every higher-dimensional degree of freedom. Depth, lane separation, the route and the surviving records matter.
3. If an unrelated set of records, action, brightness law and clock can be supplied for each image, a common parent explains nothing. Shared inputs must restrict several images at once.

### 28.2. Where the three steps enter

**Step 1.** The opening constraints carry many centrades on equal footing. Do not assume one common real involution, one disk or even a common notion of distance for their possible localizations.

**Step 2.** Localizing a centrade against a blown-up background gives a spotlight. An ortho tilt there explores part of the available family. A move to a second centrade changes the allowed tilt itself. Composing such moves can leave a return transformation even when the reference line returns. The two signed metric contributions in a P1 spotlight are internal alternatives in this construction. They are not two galaxies.

**Step 3.** Joint compatibility of the retained records and the action selects a stationary rendering. Neighboring directions can be constrained by some of the same intermediate records. A galactic image on the sky can therefore have an internally consistent dynamics and a normal that differs from ours. The same logic permits a change of context to affect many apparent galaxies together.

A useful way to state the proposal is that $q_O$ determines which comparisons look local. As the reference changes, even the identification of the two lanes that count as aligned can change. Before any comparison of separated lanes, the two legs must be carried into a common frame. An endpoint change of calibration acts on both the records and this identification. A nonzero separation between arbitrarily chosen frames has no physical content.

In the concrete calculation below the full mode is replaced by a negative reference line and a small collection of record observables. This is a test of the indexing mechanism. No step identifies a change of that line alone with the whole change of $\Pi$.

### 28.3. The Machian issue and Law I

On the proposed ontology asking how our galaxy could choose the inertial background while billions of other galaxies also pull on it counts the same underlying material repeatedly. A count of received galactic images is not a count of independent matter sources in our field equation.

There is a simple version of this statement that can be proved. Let $i$ label the underlying records participating in the selection at $q_O$. Suppose images merely split their readings with nonnegative association weights $p_{\gamma|i}$, including a no-record outcome, and $\sum_\gamma p_{\gamma|i}=1$. Then

$$
\sum_{i,\gamma} w_i p_{\gamma|i}
 \left|\dot n_i-\Omega n_i\right|^2
=\sum_i w_i\left|\dot n_i-\Omega n_i\right|^2 .
$$

The stationary equation $\Omega C+C\Omega=J$ of §14 is unchanged. Adding one copy of the same source per visible island would instead weight it by its image multiplicity. If different histories actually change the conditioned velocities or their correlations, the conditional response must be computed. The identity just proved only concerns splitting records.

A possible wider action, with $g$ and a multiplier treated as independent during variation, is

$$
\begin{aligned}
S_O={}&S_{\rm material}[\mathcal U,q]+S_{\rm selection}[\mathcal U,q;\mathcal C_O]\\
&+\frac{c^3}{16\pi G_N}\int_{\mathcal B(q)}(R[g]-2\Lambda)\,dV_g
+\frac12\int_{\mathcal B(q)}\tau^{ab}\bigl(g_{ab}-\Pi_q[\mathcal U]_{ab}\bigr)\,dV_g .
\end{aligned}
$$

This schematic form assumes a regular local family of bases identified for variation, consistent units for $\tau$, and the usual boundary terms where needed. A statistical selection cost needs an action coefficient or a separately specified constrained extremum. The finite minimizations below are trials for such a term. In particular, free variation of a metric subject to extraction can leave constraint stress as in §12.

- **Law I(a)** identifies the normalized sign pair on a calibrated complex event line. Two images of the same underlying galaxy need not identify each of their apparent stars in pairs.
- **Law I(b)** counts one gravitational action on the selected regular base, with the complete descended response. Vary the underlying material and selection terms before discarding information. Duplicated integrands on a two-sheeted cover carry the half factor. There is no sum of one Einstein–Hilbert action per sky pixel.
- **Law I(c)** transports observer, sources, comparisons and boundaries together under a legitimate equivalence. A change in retained comparisons can lead to a different conditional problem. A proposed change that is entirely gauge cannot generate physical diversity among images.

If $q$ is eliminated by stationarity, then for the on-shell functional $S_*(g)=S(g,q_*(g))$ the first derivative is $S_g$ evaluated at $q_*$. On a regular branch the second derivative contains $-S_{gq}S_{qq}^{-1}S_{qg}$ after gauge modes are removed. This is a concrete way contextual compatibility can affect susceptibility without adding fictitious galaxies. It does not give a rule for summing incompatible stationary branches.

**What remains of the Machian problem.** The multiplicity objection dissolves within the one-object postulate. The corotation, frame-dragging, scale and staticity tests of §§14–15 survive. A rendered rotating disk still needs a reason why the entire inertial background does not corotate with it. The material anchoring the frame, material in a Doppler estimate and weights entering a compatibility functional can differ. Their relation has to follow from the common object.

## 29. How the separation of the lanes moves the reference

### 29.1. A sky direction, a separation and a route

After comparing the two chiral frames in one calibration, write the unit lane directions as

$$
a=\cos d\,\hat s+\sin d\,u,\qquad b=\cos d\,\hat s-\sin d\,u,\qquad
m=\frac{a-b}{2}=\sin d\,u,\quad u\perp\hat s .
$$

Here $0\le d<\pi/2$. The antidiagonal needs a separate chart. The pair is equivalently a point with a tangent vector in the open unit disk bundle of $S^2$. The choice of a relative calibration is essential. The complete pair transforms under the two chiral rotations. Their sum and difference need not be invariant under independent rotations.

In the single-ray reading of §§8h and 26 a ray through the observer has tied labels. A pair with nonzero separation in that reading describes a ray missing the observer. Here a nonzero $m$ is an **index of a comparison before the last reduction to the observer's sky**. Its physical reception requires a map on histories. Two freely launched round geodesics do not supply that map.

For a concrete local model let $Y$ be a real four-vector. Fix a direction $b_0$ from the common scaffolding and a common response scale $g$. One permissible input is

$$
Y=g\bigl(m,\ b_0\cdot(\hat s\times m)\bigr)+B_\gamma(\hat s)m.
$$

The first three components use the same calibrated three-frame. $B_\gamma$ is a four-by-three contextual response. This expression is a model for coupling a comparison to the records. It vanishes for the nearby tied class. The frame and $b_0$ must move with the data. A different reference convention changes what counts as tied.

**A dimension check with content.** Set $B_\gamma=0$. For fixed nonzero $m$, rotating $\hat s$ about $m$ changes the last coordinate with derivative proportional to $b_0\cdot\hat s$. The map has rank four when $g\ne0$ and $b_0\cdot\hat s\ne0$. At $\hat s=e_3,\ m=r e_1,\ b_0=e_3$ the absolute Jacobian in tangent coordinates is $g^4r^2$. On the tied set it collapses. This explicitly exhibits how a local four-real-dimensional family of references could be indexed by paired lanes while the observer retains an ordinary two-dimensional sky. More general modes need more route information.

The rule for $B_\gamma$ cannot be a new independent matrix for each source. For instance take $B_\gamma=\sum_j f_j(\gamma,\hat s)B_j$ with a finite set of shared intermediate records $B_j$ and continuous weights given by overlap of paths with their domains. For independent mean-zero entries of variance $\sigma^2$ the covariance of the last term for two histories is

$$
\sigma^2 (m\cdot m')\,\sum_j f_j(\gamma,\hat s)f_j(\gamma',\hat s')\, I_4
$$

in a common frame and at fixed inputs. Neighboring directions can have correlated changes while two routes toward the same direction can differ. §35 allows this same context to influence the distribution of $m$ itself. Then the displayed covariance is a control with exogenous inputs.

### 29.2. An explicitly stationary construction

Use $J=\operatorname{diag}(1,1,-1)$, the diagonal basis for the Hermitian form of the cubic. Normalize $T^\dagger JT=-1$ and use the local ball chart

$$
T(v)=\frac{(v,1)}{\sqrt{1-|v|^2}},\qquad v\in\mathbb C^2,\quad |v|<1 .
$$

Let $k_i=(\xi_i,1)$, $|\xi_i|=1$, be fixed null lifts in the chart at our reference. They stand for record directions on the common parent. With $x_i$ their real four-component spinors, set

$$
w_i(Y)=\frac{w_i^0\exp(x_i\cdot Y)}{\sum_j w_j^0\exp(x_j\cdot Y)},\qquad
F(v;Y)=\sum_i w_i(Y)\log|T(v)^\dagger J k_i|.
$$

Hold the weights fixed while minimizing over $v$. They are themselves the unique minimizer of $\sum w_i\log(w_i/w_i^0)-Y\cdot\sum w_i x_i$ on the simplex. This is a two-stage conditional prescription. Jointly minimizing the sum of these two functionals would feed back into the weights and change the answer. Rescaling a lift adds a constant to the second minimization, provided the record directions and weights are fixed.

The second cost is the negative log likelihood of isotropic **lifted** probes up to a factor of four and an additive constant. It is not a Born weight for a history. At a stationary reference the transformed directions have zero weighted mean. This is the negative-line selection discussed in the Active Space manuscript §8. A line by itself supplies neither the full real slice nor a distinguished Lorentzian four-plane for the trace pairing.

Here is the local response. Suppose $\sum w_i^0 x_i=0$. Let $I_c$ denote multiplication by $i$ in real coordinates. At the original reference the Hessian and the derivative of the new reference are

$$
H=I_4-\sum_i w_i^0\bigl[x_ix_i^T-(I_c x_i)(I_c x_i)^T\bigr],\qquad
\boxed{D_Yv_* =H^{-1}\sum_i w_i^0x_ix_i^T .}
$$

The result follows by expanding $-\tfrac12\log(1-|v|^2)+\sum w_i\log|1-v^\dagger\xi_i|$ to second order and differentiating its stationary equation. Use a nonsingular stable minimum. Soft directions of $H$ amplify small changes. Any response depending solely on sign-folded counts must be reconsidered because moving weight between opposite lifts can leave those counts unchanged.

There is a principled limit on the use of the odd input $m$. If swapping the lanes is an unobservable gauge operation, the response to $m$ must be even or must exchange the two descriptions of the same outcome. A signed first-order shift needs ordered lanes or another quantity that reverses with them. The magnitude of the displacement in the symmetric example below is even.

## 30. What one set of eight records can do

### 30.1. A finite change with an infinite limit

Use the eight lifts $\xi_i=\pm e_1,\pm i e_1,\pm e_2,\pm i e_2$. Give the first four weight $p/4$ each and the second four $(1-p)/4$ each, $0<p<1$. Here $p$ describes record anisotropy. It has no connection to the P1 mass weight. Then $H=I$ and $D_Yv_*=\tfrac12\operatorname{diag}(p,p,1-p,1-p)$. In particular the rank-four lane model of §29 really does move the selected reference through an open set. This is a local result.

Put $Y=t(1,0,0,0)$ with $t\ge0$ and $v_*=\tanh\rho\,e_1$. Reflection symmetries reduce the minimization to the real axis. With $Z=1+(p/2)(\cosh t-1)$,

$$
ZF=-\frac p2\sinh t\,\rho+\frac p4\log\cosh(2\rho)+(1-p)\log\cosh\rho ,
$$
$$
\boxed{\frac p2\sinh t=\frac p2\tanh(2\rho)+(1-p)\tanh\rho.}
$$

For clarity, the two axial records have overlaps $e^{\mp\rho}$, the imaginary pair has modulus $\sqrt{\cosh 2\rho}$, and the four transverse records have modulus $\cosh\rho$. The derivative on the right is positive. The minimum is global. Along any complex-hyperbolic radial geodesic each summand is a constant plus $\tfrac12\log(Ae^{2r}+Be^{-2r}+C)$ with nonnegative coefficients, by expanding $|\cosh r-\alpha\sinh r|^2$ for $|\alpha|\le1$. It is convex, strictly so for records away from the two endpoints. The eight distinct records give strict convexity along every geodesic.

At small input $\rho=pt/2+O(t^3)$. The maximum normalized record weight reaches one half at

$$
t_c=\operatorname{arsinh}(2/p-1).
$$

The reference escapes to the boundary as $t\uparrow t_c$. More precisely,

$$
e^{-2\rho}\sim\frac{p\cosh t_c}{4(1-p)}(t_c-t).
$$

At threshold there is no minimizing interior reference here. Above it the cost is unbounded below along this axis. A finite separation of lanes can reach the threshold when the response gain permits it. For example $t=2\sin d$ and $p=0.60$ give $t_c=1.583489$. The common parent and its eight records have remained fixed.

| $t$ | Largest weight | $\rho$ | $e^\rho$ | $\sinh\rho$ |
|---:|---:|---:|---:|---:|
| 0 | .1500 | 0 | 1 | 0 |
| .1 | .1655 | .0301 | 1.031 | .0301 |
| .8 | .3031 | .2860 | 1.331 | .2899 |
| 1.4 | .4522 | .9028 | 2.467 | 1.031 |
| $t_c-10^{-3}$ | .499739 | 3.479 | 32.4 | 16.2 |
| $t_c-10^{-6}$ | .49999974 | 6.932 | 1,025 | 512 |

This gives a precise version of the finite-input, infinite-apparent-depth idea in Entries 239 and 270–274. The limiting object is a loss of an interior reference. Nothing here identifies that boundary with a physical pole of a three-sphere. The clock and distance interpretations of the last two columns are tested in §34.

A cost of high sensitivity is a demand for consistency over each image. If $\log(1+z)=w\rho$, fluctuations near the boundary give $\delta\log(1+z)\simeq w\,\delta t/[2(t_c-t)]$. For a single galaxy to have a well-defined systemic shift, the context must become correspondingly **more** correlated over its face. Independent random shifts at each sky pixel would wash it out.

### 30.2. An actual change of the galaxy, even after matching the center

Let $\xi_i'$ be the unit lifts at the selected reference. The matrix

$$
C=\sum_i w_i\,\xi_i'\xi_i'{}^\dagger=\frac12(I+\mathbf n\cdot\boldsymbol\sigma)
$$

has trace one. Its spectral gap is $|\mathbf n|$. The first moment is zero by stationarity. This second moment can still distinguish a direction. For the axial example

$$
C_{22}=\frac{(1-p)\operatorname{sech}^2\rho}{Z},\qquad C_{12}=0 .
$$

The eigenvalues change even though no parent record was added. A simultaneous rotation of every record and its reference would preserve them. Thus the shift has an invariant effect.

**Trial identification.** Use the eigenaxis to choose the local normal $N=\mathbf n/|\mathbf n|$, interpreted up to sign for an unoriented disk. A physical identification between this Bloch axis and the spatial frame is required. At degeneracy the chart supplies no unique axis. The example does not supply a criterion for calling a galaxy elliptical.

The susceptibility of the axis is explicit,

$$
\delta N=\frac{(I-NN^T)\delta\mathbf n}{|\mathbf n|}.
$$

For $p=0.50005$, perturb the real four-vector by $0.02(1,0,\pm1,0)/\sqrt2$. The selected ball coordinate moves only $0.00500$. The axes turn by $20.56^\circ$ to either side of the original direction in the specified transvection frames. The final gap is about $0.000107$. This is a mechanism for subtle reference changes to have large effects on an almost unresolved axis, with a price. Noise can make that same axis poorly determined. A well-resolved, persistent disk requires an adequate gap compared with the noise.

For an explicit shape change, assign one normalized exponential template of scale 1 to the first group of records and another of scale 4 to the second. The viewed surface density in intrinsic plane coordinates is

$$
I_Y(r)=\sum_i w_i(Y)\frac{e^{-r/h_i}}{2\pi h_i^2}.
$$

Its integrated weight is one. Its mean radius divided by two is $1+3(1-p)/Z$, falling from 2.200 to 1.892 as $t$ goes from 0 to 1.4 for $p=0.60$. Even the dimensionless concentration changes because the second moment is $6\sum w_i h_i^2$. The templates are fixed once for the whole parent. This is a demonstration of a conditioned radial profile, not an astrophysical disk fit.

There are also directions in the space of weights that leave the selected reference unchanged. Transfer equal amounts from one opposite pair to another, keeping their internal balance at $T_0$. The mean stays zero, while $C$ and the profile can change. Thus **one reference line or one inferred distance need not determine a galaxy**. The rest of the comparison and the arrangement of its surroundings can still be visible.

## 31. The normal, the visibility of a disk and the radius inferred from its thickness

### 31.1. How a normal can arise from the paired geometry

The selected spin axis gives a candidate for the choice left open in §8h. At the center of a round local spotlight write $o\in S^3$ and let $n$ be the corresponding unit tangent obtained by the calibrated spin frame. The disk tangent plane is $\{o,n\}^{\perp}$ in $\mathbb R^4$. The great waist is $S^3\cap n^\perp$. The two-plane spanned by $o,n$ specifies the complementary rotation. In the real section of §8h this is the choice where the spatial normal uses the Wick-rotated block time. A different selected plane remains possible.

For a unit-speed angular geodesic $x$ put

$$
p_2=(o\cdot x)(n\cdot\dot x)-(n\cdot x)(o\cdot\dot x).
$$

This component of the angular momentum is conserved. The relative connection of the two calibrated lanes in this convention is

$$
\alpha=2[(o\cdot x)d(n\cdot x)-(n\cdot x)d(o\cdot x)].
$$

Thus on a ray of angular length $\chi$ the relative phase is $2p_2\chi$. From the center $p_2=n\cdot\dot x(0)$. It is zero in the disk and extremal on the normal. This criterion concerns carried comparisons. Ordinary geodesics on the round leaf rejoin in every direction at the antipode. The deformed-geodesic experiment in §§XLII.15 and XLII.62 actually favored off-plane near-closure. That negative result stands.

An open-path comparison needs end records. A trial mismatch is $F_\gamma=\int_\gamma\alpha+\theta_O-\theta_B$ modulo $2\pi$, with endpoint phases transforming to compensate changes of trivialization. An admissible island in the sky is a connected family where this and any other compatibility constraints remain within tolerance. A regular zero of one scalar mismatch cuts out one transverse direction, with local normal proportional to $dF$ in the chosen comparison metric. Extra independent constraints can cut out more. Near a zero the trial visibility $\exp(-|F|/\varepsilon)$ has local thickness $\varepsilon/|\nabla F|$. This is a visibility law. A gas density or a stress tensor would need separate dynamics.

**One-direction closure and coherent patches are distinct.** Section 19.5 gives $F_{\rm rel}|_{p_2=0}=\tfrac12d(\phi_v-\phi_u)\wedge d\mu$ in its coordinates. A patch can match the axial components on every ray and still have relative holonomy. The simplest exact test of a shared closing correction is to minimize $\sum_j w_j|e^{iF_j}-e^{i\theta}|^2$, $\sum w_j=1$. The minimum is $2(1-|\sum_jw_je^{iF_j}|)$. One common phase can correct the mean. It cannot correct arbitrary variations. This gives a quantitative version of the “kink” or re-admissibility island of Entries 506, 561 and 616. The endpoint data must come from common surrounding records.

### 31.2. A connection between the radial push and the vertical falloff

Start with the two flare laws of §XL.16. In gnomonic coordinates $X$ with vertical coordinate $z$ and radius $r$ on the midplane, $\alpha=2\,dz/[\ell(1+|X|^2/\ell^2)]$. Use widths defined by the inverse initial logarithmic slope of **the same** visibility law. With $\chi=\arctan(r/\ell)$ and $H_0^{\rm disk}=\varepsilon\ell/2$,

$$
H_{\rm local}=H_0^{\rm disk}\sec^2\chi,\qquad
H_{\rm center}=H_0^{\rm disk}\frac{\tan\chi}{\chi}.
$$

The first samples a vertical launched on the ring. The second changes the endpoint of a ray launched from the center. They are distinct comparison experiments. They are equal to first order in the limit of a small patch at the center.

**New elimination.** Let one image apply an arbitrary monotone $R=R(r)$ in the plane and an unknown normal magnification $Z=b(r)z+O(z^2)$ at the midplane. Both widths pick up $|b|$. Their ratio is

$$
\boxed{\frac{H_{\rm local}^{\rm img}}{H_{\rm center}^{\rm img}}
=\frac{2\chi}{\sin2\chi}
=\frac{d\log(\tan\chi)}{d\log\chi}.}
$$

It is strictly increasing on $0<\chi<\pi/2$ since $\sin x-x\cos x$ has derivative $x\sin x>0$ there for $x=2\chi$. Two independently specified probes of the two responses would recover the underlying angular radius even with unknown vertical gain. There is no claim that the current catalogs supply those probes.

If the same radial scaling acts in three dimensions, $b=R/r$, then

$$
\boxed{\frac{H_{\rm local}^{\rm img}}{R}=\frac{\varepsilon}{\sin2\chi},
\qquad
\frac{H_{\rm center}^{\rm img}}{R}=\frac{\varepsilon}{2\chi}.}
$$

The **minimum aspect ratio** of the first quantity is at $\chi=\pi/4$, independently of the outward radial push. The two widths there are in the ratio $\pi/2$. A single central response would give

$$
\frac{d\ln r}{d\ln R}=\frac{2\chi}{\sin2\chi}
   \left(1-\frac{d\ln H_{\rm center}^{\rm img}}{d\ln R}\right).
$$

This is precisely the factor in the potential-push law of §XXXVIII.42(d). It is one route to determining a rotation-curve correction from an independently specified normal response. Fix the tolerance, observer convention and tracer in advance. Different tolerances or independent normal distortions remove parts of the prediction.

At the same angle, the neutral static P1 example has $f=1$ and vanishing excess enclosed mass. If one also assumes that the round comparison angle is the radial angle of that conditional solution, $x=\sin\chi$ and $\mu=G_NM_{\rm src}/(c^2\ell)$ give

$$
\frac{V^2}{c^2}=\frac{\mu(x^{-1}+2x)}{1-2\mu(x^{-1}-2x)},\qquad
\left.\frac{V^2}{c^2}\right|_{\pi/4}=2\sqrt2\,\mu,\qquad
\left.\ell^2\mathring R\right|_{\pi/4}=6-4V^2/c^2.
$$

These are local static-observer speeds on the timelike branch. The relation to the widths is a **hybrid trial**, since the deformed lane connection need not equal the round one. The archive's older Milky Way comparison gave approximately 6.91 kpc from one flare fit versus 23.77 kpc from one rotation fit. The ratio above suggests a new check. It does not repair the old disagreement. Nor does a central-body lapse describe a resolved extended disk by itself.

### 31.3. What cycling and a change of viewpoint can accomplish by themselves

These are controls for the wider moduli proposal. On one round leaf a point source gives only the two sky directions $\pm w$ to an observer, however many times the path winds (§XL.17). Extra cycles may change the comparison, but producing an entire sky of galaxies requires the comparison to move the selected realization.

For a round rotation through $\beta$ in the $(o,n)$ plane, the change between gnomonic charts has differential at the old origin, in disk and normal coordinates,

$$
\operatorname{diag}(s,s,s^2),\qquad s=\sec\beta .
$$

Indeed, in units of $\ell$, $X_\parallel'=X_\parallel/(\cos\beta-z\sin\beta)$ and $z'=(\sin\beta+z\cos\beta)/(\cos\beta-z\sin\beta)$. On the midplane the areal gain equals the normal derivative. A change of coordinates does not change a spectrograph reading.

Along the uncompensated normal the phase mismatch is $2\beta$. A tolerance of $0.0375$ rad from §XL.7 permits only $s\le1.000176$ on the first branch. Even compensating at the center leaves a radial residual. For $O=o\cos\beta+n\sin\beta$, $X=o\cos\chi+v\sin\chi$, $v\perp o,n$, let $T=\arccos(\cos\beta\cos\chi)$. The short great circle has $|p_2|=\sin\beta\cos\chi/\sin T$, so the difference from the central phase is

$$
2\left[\beta-\frac{T\sin\beta\cos\chi}{\sin T}\right]
\ \longrightarrow\ \pi(1-\cos\chi)\quad(\beta\to\pi/2).
$$

With that tolerance the limiting compensated patch reaches only $\chi\simeq0.155$ rad. The choice to compensate on an extended patch needs a collective rule. The bare shift has not created a new galaxy.

## 32. The perspectival Tully–Fisher question

### 32.1. Recovering the author's original question

Entries 5 and 14 start with the fact that a disk is read through two dimensions. A change in inferred linear scale can enter a luminosity-based mass estimate twice. Entries 277–287 keep the actual orbits separate from the apparent radial map. Entry 317 separates several masses. The two entries numbered 526 and Entries 528–535 allow the whole apparent profile to change. Entries 554 and 568–569 put that operation inside the comparison of modes.

Use $M_{\rm src}$ for a gravitational response on a specified base, $M_*$ for the mass that a specified reference calibration would report, and $M_b$ for the baryonic estimate reported for this image. $V_*$ is a reference rotation amplitude and $V_f$ the inferred flat speed. A gnomonic plot coordinate is not a measured speed. Write $S$ for an isotropic linear gain in the disk plane with the distance and inclination conventions declared, $P$ for the residual photometric and gas calibration, and $K$ for the velocity gain. Then

$$
M_b=P S^2 M_*,\quad V_f=K V_*,\quad
\boxed{\frac{V_f^4}{G_N M_b}=\frac{K^4}{P S^2}\frac{V_*^4}{G_N M_*}.}
$$

The mass rule is conditional. It applies to a fixed surface-brightness calibration or appropriate joint scaling of inferred luminosity and gas. A flux-conserving redistribution of light within a known aperture need not have $M_b\propto S^2$. A distance error alone can change both inferred area and mass while leaving a properly deprojected Doppler speed alone.

For a common parent with the same $V_*^4/M_*$ the proposed relation requires $K^2=S\sqrt P$ in a normalization where the tied case has unit gains. Ordinary isotropic lensing with unchanged spectral speeds gives no such equality. A common systemic redshift also divides out of the ratio of opposite spectral lines. This was the missing step in the simple magnifying-glass model.

Part XII's arena law $GM_{\rm src}=A\ell^2$ is a **different** possible source of the square root. With $V_*^2=C G_NM_{\rm src}/\ell$ it implies $V_*^4=C^2 A G_N M_{\rm src}$. My previous suggestion $\ell\propto\sqrt{M_b}$ assumed that identification. It is not imposed in this part. The finite-leaf plateau of §31 addresses a curve inside one realization. The relation across a population of apparent masses is another question. Even the leading $3\mu$ plateau was a matching input in the P1 two-harmonic completion.

### 32.2. A candidate with the right powers from the lanes

Take one paired comparison of §29 with half-opening $d$. Define

$$
k=\cos d=\left|\frac{a+b}{2}\right|
       =|\langle\psi_a,\psi_b\rangle|,\qquad
k^2=\operatorname{tr}(P_aP_b),\qquad P_a=(I+a\cdot\sigma)/2 .
$$

The spinors are normalized and the projectors refer to the two directions. The result is independent of the arbitrary spinor phases. In this notation $k$ is also the visibility of a single spinor comparison in §20.

**First power, a spectral trial.** At small material speed, the mean of two equally weighted line-of-sight velocities is

$$
\frac12(a\cdot v+b\cdot v)=k\,\hat s\cdot v .
$$

If the delivered Doppler record is that first moment, the inferred speed after the correct inclination correction carries one factor $k$. This is a specific law of reading two directions. A photon following a single ordinary geodesic does not automatically make this measurement.

**Second power, an oriented image comparison.** Let $E_a=a^\perp$ and $E_b=b^\perp$ be the oriented screens, with quarter turns $J_a x=a\times x$ and $J_b x=b\times x$. Let $P:E_a\to E_b$ be the restriction of ordinary orthogonal projection. Retain its complex-linear part,

$$
\boxed{C_{ba}=\tfrac12(P-J_b P J_a).}
$$

This operation has two equivalent motivations. It is the least-squares closest map to $P$ intertwining the two quarter turns. It is also the uniform average of $e^{-\theta J_b}P e^{\theta J_a}$ over a common angle $\theta$. Thus it describes a choice to lose the unrecorded orientation of the shear while retaining the oriented conformal comparison. It averages maps before squaring. Averaging intensities instead gives a different result.

Use oriented bases parallel along the great circle from $a$ to $b$. In those bases $P=\operatorname{diag}(\cos2d,1)$. Hence

$$
C_{ba}=\cos^2d\,I,\qquad C_{ba}^{T}C_{ba}=k^4 I,\qquad
\boxed{\det_{\mathbb R} C_{ba}=k^4.}
$$

The same map in the spinor tangent description acts on $A\in\operatorname{Hom}(L_a,L_a^\perp)$ by $A\mapsto(I-P_b)A P_b$. The two overlaps in its norm both have magnitude $k$. This is a natural link between the ray-plus-direction construction and an apparent two-dimensional size. The operation is calibrated at the level of image comparisons. Here $P$ denotes the projection only, distinct from the photometric factor of §32.1. The real disk, the wave screens and the Bloch tangent planes require a physical map between them.

**Fourth power, inferred mass.** If this comparison acts on an image's linear size, $S=k^2$. With the first-moment rule and $P_{\rm phot}=1$, the two-dimensional estimate gives

$$
\boxed{\frac{V_f}{V_*}=k,\quad
\frac{R_{\rm img}}{R_*}=k^2,\quad
\frac{M_b}{M_*}=k^4,\quad
\frac{V_f^4}{M_b}=\frac{V_*^4}{M_*}.}
$$

The planar argument in Entry 5 has a candidate for the missing velocity factor. This is an **exact covariance of a specified comparison**. It explains how an entire orbit of renderings of one seed could exhibit slope four without a new force law for material orbits. It does not fix the normalization, prove that this comparison is selected, or imply that arbitrary changes of centrade content preserve $V_*^4/M_*$. The raw projection has determinant $\cos2d$. Retaining the discarded shear would change the answer.

With §21's binary comparison, identifying its marker overlap with $k$ gives $\mathcal D^2=1-k^2$. Under that additional calibration the retained linear scale is $1-\mathcal D^2$. The correspondence concerns records. A derivation of a galaxy from a quantum measurement would require further dynamics.

### 32.3. The stronger result when the reference shifts only subtly

A finished image can retain information about the comparisons on the way to it. Let $k_j=\cos d_j$ at each **physically retained** comparison. Composition of the oriented linear maps gives a rotation times $\prod k_j^2$. If the scalar velocity readout is reduced at each of the same comparisons, then

$$
K=\prod_j k_j,\quad S=K^2,\quad
\log K=-\tfrac12\sum_j d_j^2+O\!\left(\sum_j d_j^4\right).
$$

The endpoint reference can be very close while the sum of squared departures is large. In an illustrative sequence of 100 opposite pairs of commuting reference steps, each with half-opening 0.1 rad, the signed endpoint shift is zero. The retained gains are $K=0.3673$, $S=0.1349$, $K^4=0.01819$. Each reference move can be inverted. A comparison in which information was discarded cannot generally be inverted by returning.

This example uses actual intermediate comparisons, as in the user's contextual interpretation. It would be inconsistent to change an observed mass by inserting extra coordinate changes. For smooth motion cut into ever-finer pieces the sum of squared infinitesimal angles tends to zero. A nonzero continuum effect needs a physical record spacing, a defined quadratic variation of stochastic transport, or another finite loss functional. This is a concrete place for the irreducible closing scale of Entry 839. A single endpoint transformation cannot stand in for it.

Two opposite checks are useful.

- A coherent superposition of different outcomes need not produce the same powers. At fixed $k$ the two-direction centroid has the stipulated gain. With fluctuating gains and incoherent measurements, $\langle k^4\rangle\ge\langle k\rangle^4$ with equality only for a constant gain. A nearly uniform transfer across one island is a substantive restriction.
- A genuinely changing mode need not keep the seed normalization. On the admissible tangent directions the empirical target is
  $$
  d(\ln M_*-4\ln V_*)+d\ln P_{\rm phot}+2d\ln S-4d\ln K\simeq0.
  $$
  The comparison cancels the last two terms. The first two still test the dynamics and the emissivity of the common parent. For fluctuations of the mode index with covariance $\mathcal S$, the leading variance of this residual is the quadratic form of its gradient against $\mathcal S$. A broad distribution of images can still be tight in this one observable if its large variations are tangent to the relation.

### 32.4. The radial profile and the original zoom labels

In the dictionary of §XXXIII.9, $R_{\rm vis}=\lambda_g R$, $M_b=\lambda_g^2 M_{\rm inst}$ and $M_{\rm grav}=\zeta_g M_{\rm inst}$. The dynamical amplitude on the rescaled leaf is $\zeta_g/\lambda_g$. An additional velocity gain gives the fitted amplitude $\mathcal B_{\rm fit}=K^2\zeta_g/\lambda_g$. For $\lambda_g=K^2$ this is simply $\zeta_g$. This is why a comparison can masquerade as a gravitational normalization. $\lambda_g$ here is an image label, unrelated to the P1 weight. An extended disk still has a profile-dependent coefficient. The archive's fitted $\mathcal B C_{\rm eff}/(3f)$ already measures a Tully–Fisher offset, so it cannot be used as independent confirmation.

If $k=k(r)$ varies around the galaxy, an axisymmetric image map $R(r)$ has area factor $RR'/r$. The central solution enforcing the area rule alone is

$$
R^2(r)=2\int_0^r u\,k^4(u)\,du .
$$

A locally isotropic radial stretch requires $R'=R/r$, so $R/r$ must be constant. Thus the variable $s(R)$ of Entries 532 and 568 needs shear, several patches or another source of intensity variation. A variable stretch cannot everywhere be the single conformal comparison. Moreover the integrated estimator is a luminosity-weighted integral of gains, whereas $V_f$ is read from the outer curve. Matching one annulus does not match the whole galaxy. This is why fitting light and speed with the same map, as the correction in §XXXVIII.46 insists, matters.

## 33. What the data and the spectra already constrain

### 33.1. A check of the strongest restricted version

**Diagnostic.** I used all 175 rows of a public tabular mirror of the SPARC galaxy summary. The eight pilot records in v46.2 match the eight corresponding eight-field tuples. This is a cross-check, not an independent audit of every field of the mirror. Quality 1 or 2 and inclination at least $30^\circ$ leave 153 rows. Requiring a positive catalog flat velocity gives 123. I used the fixed calibration $M_b/M_\odot=10^9(0.5L_{3.6}+1.33M_{\rm HI})$ for the table in billions of solar units. The scale $h$ is the catalog stellar disk length. The sample and estimator follow the published velocity-definition study linked in §36.

For one fixed disk changed solely by the comparison of §32, $M_b/V_f^4$, $h/V_f^2$, $M_b/h^2$ and $L_{3.6}/h^2$ would all be invariant. Here are unweighted sample standard deviations of their base-ten logarithms. Using the reciprocal of a ratio gives the same standard deviation.

| Sample | Number | Mass / speed⁴ | Length / speed² | Baryonic mass / length² | Light / length² |
|---|---:|---:|---:|---:|---:|
| Selected | 123 | .257 | .308 | .492 | .689 |
| Quality 1 only | 83 | .248 | .298 | .487 | .679 |
| Inclination above 60° | 77 | .243 | .305 | .502 | .699 |
| Distance-method code other than 1 | 57 | .185 | .308 | .557 | .756 |

These are raw vertical log spreads in different ratios. They are not estimates of intrinsic scatter, a full rotation-curve fit, or the orthogonal scatter of a fitted relation. Distance errors cancel in the two surface-density proxies when luminosity and gas scale as distance squared and length scales as distance. Gas and stellar scale lengths need not agree. Both proxies matter.

Among quality-1 pairs within 0.06 dex in mass and 0.025 dex in speed, the largest stellar-length ratio gives this illustrative pair, selected **after** inspection.

| Galaxy | $M_b$ in $10^9 M_\odot$ | $V_f$ in km/s | $h$ in kpc |
|---|---:|---:|---:|
| UGC 01281 | 0.568 | 55.2 | 1.63 |
| UGC 08550 | 0.528 | 56.9 | 0.45 |

Their lengths differ by a factor of 3.62 and $M_b/h^2$ by 12.2. Across the selected catalog the 95th to 5th percentile ratio of $M_b/h^2$ is about 30. A single uniform change of scale of a single brightness profile cannot account for this. This is exactly the distinction between changing the **realization** and enlarging a finished photograph. The comparison is a constraint on a restricted version. It does not furnish evidence by itself that a wider common parent exists.

The archive's earlier freedom to push radii also improved flexible controls without the leaf. The pilot did not settle the all-galaxy comparison. The archival tests of inclination and distance did not give a simple trend in the fitted push. No new full rotation-curve fit is claimed here.

### 33.2. The cost of taking the split literally

For two equally weighted unresolved spectral components with directions $a,b$ and the same material velocity $v$,

$$
\operatorname{Var}(v_{\rm los})=(1-k^2)(u\cdot v)^2.
$$

In the simple common-endpoint trial, the two central phases have difference $4t_{\rm ray}\sin d\,(u\cdot N)$. Requiring the same unwrapped correction on both favors $u\cdot N=0$. Away from face-on views this puts $u$ along the line of nodes, perpendicular to both the sightline and the normal. For a circular orbit of speed $V_*$ the two lines then coincide on the apparent major axis but have a **full separation** $2 V_*\sin d$ on the minor axis. This is a spectroscopic test that the first moment alone would miss.

If all 123 speeds were reductions of one fixed $V_*$, that speed must be at least 332 km/s on these central values. Setting it to the smallest possible value gives median required $d=67.7^\circ$ and median predicted full splitting on the minor axis of about 614 km/s in the two-component trial. Those are predictions of a deliberately restrictive model. The catalog of flat speeds contains no resolved line profiles with which to measure those splittings. This makes a literal two-beam account an exceptionally demanding one. Realizations with different intrinsic ordered motion do not obey that fixed-speed bound.

A collective phase is another possibility, with a limitation. Where two equal coherent terms do not cancel, the local phase of $e^{i\phi_1}+e^{i\phi_2}$ has derivative $(\dot\phi_1+\dot\phi_2)/2$. There is no everywhere-defined, exchange-symmetric unit phase with ordinary common-phase covariance. At $(1,-1)$, exchange is multiplication by $-1$, demanding opposite answers at the same input. A coherent prescription must handle its zero, beating and the detector integration time. One cannot remove the line-width prediction simply by naming coherence.

## 34. Hubble's law on the space of realizations

### 34.1. A shared comparison for clock, direction and apparent scale

Entries 239, 270–274, 439–444, 569, 571 and 606 ask for a finite underlying construction with unbounded apparent depth, suppression of a Hubble effect for locally tied histories, and a reversal of viewpoint in which each galaxy can see the other as redder. The archived §§XIV.4–8, XVI.6 and XXXVI.28 make three essential demands. Produce one count of wave crests on each signal. Assign the systemic shift to the galaxy family with small internal variations. Define distance by an additional observable, not by converting the same measured redshift into distance.

Take two stationary negative lines $T_A,T_B$ of the *same* parent in a common comparison frame. Fix phases so that $-\langle T_A,T_B\rangle>0$ for $\langle x,y\rangle=x^\dagger J y$. Define

$$
\cosh\rho=|\langle T_A,T_B\rangle|,\quad
T_B=\cosh\rho\,T_A+\sinh\rho\,\xi,\quad
\langle T_A,\xi\rangle=0,\quad\langle\xi,\xi\rangle=1.
$$

In the axial example this is precisely the $\rho$ **selected by the lane input**. More generally it is the separation of the two chosen reference lines. The boost in this plane has two null eigenlines $k_\pm=T_A\pm\xi$. Its inverse exchanges the contracting and expanding roles. This is a concrete version of the $CS,C^{-1}S$ thought in Entry 444.

**Clock trial.** Supply a normalized wave record $k$ with common amplitude scale and let its measured frequency be proportional to $|\langle T,k\rangle|^w$, $w>0$. A bare null line lacks a frequency scale. Using one representative all along a signal defines ratios independent of its overall normalization. A full spectral theory must also identify the normalization of a physical signal and show how wave crests and modulation envelopes are counted. $w=1$ uses the amplitude, and $w=2$ uses a quadratic weight of the kind appearing in the positive lift form in §25.5. Neither choice has been derived as a photon energy law. Choose the forward signal on $k_+$ and an independently emitted reverse signal on $k_-$. Direct substitution gives

$$
\frac{\nu_B(k_+)}{\nu_A(k_+)}=e^{-w\rho},\qquad
\frac{\nu_A(k_-)}{\nu_B(k_-)}=e^{-w\rho},\qquad
\boxed{1+z_{AB}=1+z_{BA}=e^{w\rho}.}
$$

These factors are unitless. Both observers assign the **same** ratio to any one specified signal. A new signal in the opposite direction has a different null label. In particular the lift directions $\pm\xi$ are one sign event at $A$ and remain a sign pair at $B$ on this axial comparison. They give different clock ratios if read in the same direction. The frequency record needs the propagation orientation that the sign quotient alone discards.

The boost algebra is familiar. The proposed use is to let a change of selected reference inside one galactic object supply this boost. A common static lapse with two stationary observers would give reciprocal factors for the two emissions. The present prescription adds an oriented record and a comparison law. The fact that it admits this interpretation does not observationally distinguish it from motion or an expanding optical description.

**The mirror test remains decisive.** Returning along the same retained comparison by its inverse undoes the gain. An ideal mirror which instead switches to $k_-$ while preserving frequency at $B$ gives a round-trip frequency ratio $e^{-2w\rho}$ in this fixed-pair trial. Thus the unshifted echo of Entry 271 and mutual redshift of independently emitted signals cannot both follow from a memoryless direction-only prescription applied on each leg. They require a record distinguishing a continued history from a new emission, with an interaction law for the mirror. This is an open requirement, not a choice that can be changed after seeing the outcome.

### 34.2. Why the likelihood, the screen and the normal reappear together

In a frame with $T_A=e_3$ and $\xi=e_1$ the same change of reference acts on the lift sphere by

$$
(z_1,z_2)\longmapsto
\left(\frac{z_1-r}{1-rz_1},\frac{\sqrt{1-r^2}\,z_2}{1-rz_1}\right),\qquad r=\tanh\rho .
$$

At the fixed lift $(1,0)$ the two real directions of $z_2$ acquire gain $e^\rho$. The phase tangent $i e_1$ acquires gain $e^{2\rho}$. The total Jacobian is $e^{4\rho}$. More generally, writing $D=|\cosh\rho-z_1\sinh\rho|$, the pullback of the standard contact form $\eta=\operatorname{Im}(z^\dagger dz)$ is $D^{-2}\eta$. The contact volume $\eta\wedge d\eta$ therefore changes by $D^{-4}$. This follows by differentiating the displayed fractional map. Its normalized Jacobian is the lifted isotropy likelihood in §29.

Consequently on the forward axial signal,

$$
\boxed{\text{horizontal length gain}=e^\rho,\qquad
\text{phase length gain}=e^{2\rho},\qquad
\text{lift density ratio}=e^{4\rho}=(1+z)^{4/w}.}
$$

Only the last equality to a measured redshift uses the clock trial. The density ratio is a likelihood on the three-dimensional sphere of lifts. It is neither visible photon flux nor the probability of finding an entire galaxy. Counting it as magnification again in the mass estimate would double-count an assumed transfer.

Here is a second route to a normal. In the complex-hyperbolic metric on negative lines use a free length $L$ and the normalization

$$
\frac{ds_{\rm ref}^2}{L^2}
=\frac{dv^\dagger dv}{1-v^\dagger v}
 +\frac{|v^\dagger dv|^2}{(1-v^\dagger v)^2}.
$$

With $v=\tanh\rho\,\xi$ and $\xi^\dagger\xi=1$, direct substitution yields

$$
\frac{ds_{\rm ref}^2}{L^2}=d\rho^2+
\sinh^2\rho\,g_{\rm FS}+
\sinh^2\rho\cosh^2\rho\,\eta^2 .
$$

Here $\eta=\operatorname{Im}(\xi^\dagger d\xi)$ and $g_{\rm FS}=d\xi^\dagger d\xi-\eta^2$. The angular orbit has two horizontal directions and the distinguished phase direction $i\xi$. Relative to the Euclidean ball coordinates, lengths scale by $\cosh\rho,\cosh\rho,\cosh^2\rho$ on that orbit. The round normal chart in §31 has precisely these three gains when $\sin\beta=\tanh\rho$. The relation is between differentials at calibrated points. The finite boundary boost of the preceding paragraph has $e^\rho$ in place of $\cosh\rho$.

The normalized angular metric after removing its horizontal scale is $g_{\rm FS}+\cosh^2\rho\,\eta^2$. In the comparison family of §21 it was $g_{\rm FS}+\mathcal D^2\eta^2$. The two distinguished directions have the same Hopf origin, yet the first coefficient grows above one while the record coefficient lies at or below one. Identifying the metrics directly fails. One can study a normalized inverse response, but that needs a physical reason to convert a metric to its inverse.

A source's intrinsic eigenaxis in §30 and a comparison's Hopf axis here must be compared in one transported frame. If the two axes agree, the same local direction serves as the disk normal and the exceptional direction of the reference comparison. The measurable misalignment candidate is $1-(N\cdot N_{\rm ref})^2$. Requiring alignment in every sky direction would be an additional selection law. The horizontal contact planes of a Hopf field are not globally tangent to a disk. The great waist in §31 agrees at the designated point only. This is one reason the observed normal cannot be identified with every line of sight.

### 34.3. Distance from a transverse comparison, rather than from the measured color

The horizontal Jacobi scale of the above reference geometry is $D_0=L\sinh\rho$. It is the physical length assigned per unit horizontal angular separation **if** the reference metric calibrates a transverse ruler. This assumption is substantial. One trial uses the lift differential to transform the angle at the receiver by $e^\rho$, keeping the ruler fixed. In that trial

$$
D_A=D_0 e^{-\rho},\qquad
D_L=(1+z)^2D_A,\qquad
H_{\rm app}=\frac{wc}{L}.
$$

The first equation gives a candidate angular-diameter distance. The second imposes standard distance duality, appropriate for reciprocal metric light propagation with photon conservation. It has not been derived from the two-lane rule. Eliminating the selected reference gives

$$
\boxed{\frac{H_{\rm app}D_L}{c}
=\frac w2(1+z)^2\left[1-(1+z)^{-2/w}\right]
=z+\left(\frac32-\frac1w\right)z^2+O(z^3).}
$$

At $w=1$ this is $z+z^2/2$, the familiar empty Milne luminosity-distance curve. At $w=2$ it is $z+z^2$. At first order **both** give a Hubble law. The local linearity is to be expected from two smooth quantities vanishing linearly in a common radial separation. The substantive prediction comes at second order, and from the way the same comparison controls other records. In the threshold example $D_0$ and $D_L$ diverge while $D_A$ tends to $L/2$. “Infinite distance” must specify which distance.

The choice of transverse normalization is testable. Without the $e^\rho$ conversion of angle, $D_A=D_0$ gives a different quadratic coefficient. A reciprocal propagation law would also have to generate the source-to-observer area distance $D_G=(1+z)D_A$, giving $D_G/D_0=e^{(w-1)\rho}$ here. A selected observer line alone cannot fix both beam maps. A change of units on the Bloch sphere rescales the angular convention and belongs in the stated calibration of $L$.

**Numerical benchmark.** With the same small-redshift normalization compare these two curves against the flat matter-plus-cosmological-constant distance with $\Omega_m=0.334$, the central value from the Pantheon+ supernova-only flat-model analysis. The reference integral is $(1+z)\int_0^z[0.334(1+y)^3+0.666]^{-1/2}dy$. The differences are $5\log_{10}(D_L^{\rm trial}/D_L^{\rm ref})$ in magnitudes. This is a comparison of curves, not a fit to supernova data.

| $z$ | Reference $H_0D_L/c$ | $w=1$ difference | $w=2$ difference |
|---:|---:|---:|---:|
| .1 | .1072 | −.045 | +.056 |
| .5 | .6539 | −.098 | +.298 |
| 1 | 1.5129 | −.019 | +.606 |
| 1.5 | 2.4852 | +.119 | +.893 |
| 2 | 3.5281 | +.273 | +1.153 |

The quadratic clock gives a particularly large mismatch in this distance calibration. A near crossing of the first curve at redshift one is no evidence for a fit. An adequate cosmology must reproduce time stretching of transients as well as line frequencies, surface brightness, angular and radial rulers, the microwave background, structure statistics and any measured redshift drift. A stationary pair with fixed $\rho$ predicts zero drift. A charged or frequency-dependent response must respect the observed near-achromaticity. If the comparison changes the number of received photons, derive the modified flux law and test it against distance duality.

**One more exact restriction.** For direct comparisons with $\rho$ the metric distance in units $L$, $\log(1+z)$ satisfies a triangle inequality, with equality for ordered collinear comparisons. A relay choosing a fresh forward label at each step generally accumulates a different shift from a direct signal. This gives a consistency test once the rule for relays is fixed. A field of individually chosen redshifts on every pair would have no such restriction.

### 34.4. Why Tully–Fisher and Hubble can share a cause without sharing a single dial

The line shifts from a selected image can be separated operationally. If $\ell_+$ and $\ell_-$ are the logarithms of the wavelength ratios on opposite limbs, then their mean is the common redshift to first order in internal speed, and half their difference is the signed rotation signal in units of $c$ times the inclination factor. A constant redshift cancels from the difference. A large gradient across an image would contaminate this separation and is itself observable.

The simplest one-number trial is too restrictive. For $p=.60$, $t=2\sin d$, the stationary equation at $z=.1$ gives $K=\cos d=.9879$ for $w=1$ and $.9969$ for $w=2$ if a single comparison does everything. The corresponding mass gains are .953 and .988. Near a tie, the redshift is first order in separation and the image contraction is second order. This single comparison cannot generate the observed diversity of nearby systems from one fixed disk.

A more faithful version of the author's proposal uses two functionals of the same route,

$$
\boxed{
\log(1+z_\gamma)=w\,\rho(T_O,T_\gamma),\qquad
-\log K_\gamma=-\sum_j\log\cos d_j .
}
$$

The first compares the final selected references. The second measures what was lost through the intermediate comparisons. The same endpoint can be reached by routes with different $K_\gamma$ and different surviving orientations. A round trip that is pure gauge changes neither. The distinction is between endpoint data and genuine discarded records. A generic noncommuting route can also return with changed material comparisons (§18). A complete theory must say which operations count as physical record stages.

**The scale question.** The galactic leaf radius $\ell$ and reference-space scale $L$ play different roles. The construction produces $H_{\rm app}=wc/L$ under the trial ruler law. It does not predict $L$. If the seed plateau is $V_*^2=C G_N M_*/\ell$ and the comparison preserves its normalization $a_*=V_*^4/(G_N M_*)$, then

$$
\frac{a_*}{cH_{\rm app}}=\frac{C^2}{w}
    \frac{G_N M_*}{c^2\ell}\frac{L}{\ell}.
$$

The original scale coincidence in Entries 6 and 110 is a question for the common selection action. Setting $G_NM_*=cH_{\rm app}\ell^2$ would force $a_*=C^2 cH_{\rm app}$, precisely the normalization difficulty already encountered in §XIV.6. No value of $G_N$, $\ell$, $H_0$ or $a_0$ is obtained independently by rewriting this identity.

## 35. The role of surrounding structure in a cluster of appearances

### 35.1. What needs explaining

**The author’s extension.** Intermediate structure does two jobs. It biases which directions and separations are available. Even after fixing them, it can change the way that the common content is assembled and therefore the apparent galaxy class. In a cluster it could also affect how many distinct families can close in a small part of the sky. In this picture a dense cluster is a property of the map from the parent to a catalog. One must still explain why the catalog exhibits the independent dynamical, gas and gravitational observations associated with clusters.

The empirical motivation is real and more specific than “more ellipticals in clusters.” In the nearby ATLAS3D study spiral fractions fell as local projected density rose. Slow rotators were uncommon over most of its range and became much more common in the densest Virgo core. In OmegaWINGS the fraction of ellipticals depended especially on local density, while the S0/spiral balance inside the virial radius depended more on clustercentric distance. Visual class, stellar kinematics, gas content and star formation are distinct measurements. The published interpretations consider multiple mechanisms, including environmental processes and formation history. No one “gravity ripple” alternative exhausts them.

A viable indexical account should distinguish a flattened, rotating but arm-poor image from one with little ordered motion. A mechanism that merely erases spiral arms could create an apparent lenticular system. Calling every such object an elliptical would fail that distinction.

### 35.2. One conditional sky model with both effects

The following is a tractable example, not a fit. Use equal solid-angle and independently specified depth cells, with selection and survey completeness held fixed. Let $A>0$ measure the amount of intermediate shared comparison structure encountered by routes in a cell. A future calculation might obtain it from retained loop disagreements of §18.6, with a domain specified before counting sources. In this trial give $A$ a Gamma distribution of shape $\alpha$ and rate $\beta$ across cells. Nearby cells can have correlated $A$ because they have overlapping routes.

1. Let the number of admitted galaxy families in a cell be Poisson with mean $c_0 A$. This assumes more opportunities for successful closure in a richer context. The direction of that dependence has to be tested. A richer context could instead obstruct closure.
2. For each family let its separation index $J$ given $A$ be Poisson with mean $g_0 A$. For example, $J$ similar weak comparison stages give $K=e^{-\delta J}$ with $\delta=-\log\cos d_0$. Here $\delta$ is fixed across the population.
3. At fixed $J$ let the residual variation in the axes of the **different parts** of one image have rotational diffusion time $\tau=\tau_0+\lambda A$. A rigid rotation of the entire image would not change its morphology. This step changes internal agreement. It is a second dependence on the same contextual variable.

With the unit-sphere heat equation for orientations, the harmonics of degree $l$ are attenuated by $R_l=e^{-l(l+1)\tau}$. The ordered vector retains $R_1=e^{-2\tau}$. The traceless second moment retains $R_2=e^{-6\tau}$. For a single initial axis $N$ these are the coefficients in

$$
\langle u\rangle=R_1N,\qquad
\langle uu^T\rangle=\tfrac13 I+R_2(NN^T-\tfrac13 I).
$$

This supplies a simple, testable relation $R_2=R_1^3$ **within a homogeneous patch**. Mixing different diffusion times changes it to $\langle R_2\rangle\ge\langle R_1\rangle^3$. A line with no chosen sign has only even harmonics. An observed rotation sense requires a signed record. These moments characterize the distribution of contributing axes. Image ellipticity and the measured stellar angular-momentum proxy require a further projection, velocity distribution and instrument model.

Now select a typical galaxy, count $n$ **other** apparent galaxies around it and condition on its own $J=j$. Such a point sees the area distribution of $A$ biased by the intensity $c_0 A$. Multiplying by the two Poisson likelihoods gives

$$
A\mid n,j,\text{typical galaxy}\sim
\operatorname{Gamma}(a,b),\qquad a=\alpha+1+n+j,\qquad b=\beta+c_0+g_0 .
$$

The extra one is the sampling bias of the chosen galaxy. For a prechosen cell with no selected galaxy the counting convention would differ. The Gamma integral now gives

$$
\boxed{\mathbb E[R_l\mid n,j]=e^{-l(l+1)\tau_0}
\left(\frac{b}{b+l(l+1)\lambda}\right)^{\alpha+1+n+j}.}
$$

This is the key point. **Even when the separation index is held fixed**, the surrounding count predicts a change in the ordered components. Conditioning on the separation alone loses part of the explanation. If $\lambda=0$ the residual effect vanishes. If the sign of the opportunity law is reversed, the trend need not have the observed sign.

For $\alpha=2,\ \beta=1,\ c_0=2,\ g_0=1,\ j=1,\ \tau_0=.035,\ \lambda=.065$ the conditional means are as follows. These constants illustrate the mathematical effect. No observations were used to choose them.

| Other families $n$ | Mean $A$ | Retained vector $R_1$ | Retained quadrupole $R_2$ |
|---:|---:|---:|---:|
| 0 | 1.00 | .820 | .559 |
| 3 | 1.75 | .745 | .423 |
| 8 | 3.00 | .635 | .265 |
| 16 | 5.00 | .492 | .126 |

A threshold on ordered rotation would yield a nonlinear fraction of low-order systems even though the latent dependence on $A$ is smooth. This shows how a class fraction might change sharply in a very dense region. It does not identify any threshold with an observed population of ellipticals.

**A stricter prediction than a trend.** At fixed $j$ define the decay rate $b_l^{\rm obs}=-\partial_n\log\mathbb E R_l$ by the difference for one extra neighbor. Then

$$
\boxed{e^{b_2^{\rm obs}}-1=3(e^{b_1^{\rm obs}}-1).}
$$

All four parameters of the count and prior distributions have dropped out. This is a restriction of the trial, not a general theorem about context. It is worth testing only if independent tracers of the two moments can be calibrated. The model also makes the same dependence on $n$ and $j$ in this minimal common-rate case. These are places where the model can fail.

### 35.3. What a stronger unification would require

The first version separates a common image gain from residual rotations of internal axes. If the same random rotations also reduce the measured rotation amplitude by $R_1$ at fixed mass, the Tully–Fisher ratio $V_f^4/M_b$ picks up $R_1^4$. Such a population has an environmental residual even at fixed $K$. One cannot invoke arbitrary scrambling to explain morphology and keep the same tight disk relation for free. Test normal rotationally supported disks separately from pressure-supported objects, and try to predict the transition. A loss of ordered streaming can appear in the second velocity moment. The energy budget and the resolved line profiles are essential.

A single homogeneous $A$ does not distinguish the effect of local crowding from a radial trend inside a cluster. A minimal extension splits the context into a shared component from the route and a terminal component near the selected family. Specify kernels for these using held-out lensing, gas or velocity records. Compare them with shuffled routes. A kernel made out of the morphology it is supposed to predict would be circular.

A useful observable is residual correlation between objects in well-separated apparent depth ranges with overlapping foreground comparisons. A local-environment-only trial predicts no extra shared component after its covariates are held fixed. A route with a common early segment predicts covariance given by its overlap in §29.1. An adequate control must include ordinary foreground lensing, physical large-scale correlations, dust, resolution, masks, redshift errors and catalog selection. This distinguishes the shared-context proposal more sharply than fitting a fraction in one cluster.

### 35.4. A synthetic sky with a single parent

**Constructibility check.** This experiment lets the reference, separation and context calculations run together. Every candidate uses exactly the same eight null lifts, the same baseline weights and the same rule for recording an axis. It has no observed positions or galaxy classes as inputs. The positions are candidate directions for comparisons, not a spatial simulation of 4,286 separate material disks.

On a periodic chart of $40\times24$ cells take four independent, smoothly correlated Gaussian fields of unit pointwise variance. Their sum of squares divided by two is $A$, with the Gamma$(2,1)$ marginal of §35.2. A second field supplies the entries of a common $4\times2$ matrix $B$ in the local sky frame. The Gaussian smoothing scales are 1.7 and 3 cells. For each cell draw a Poisson count of mean $2A$. For each candidate draw $J$ with mean $A$ as in §35.2. Define

$$
K=e^{-0.055(J+1)},\qquad
m=\sqrt{1-K^2}(\cos\varphi,\sin\varphi),\qquad
Y=.03\,B m
$$

with uniform $\varphi$. There is one comparison step common to all candidates before the counted steps. The effective half-opening has $\cos d=K$. The stationary minimization uses $p=0.50005$ as in the sensitive example of §30.2. The reference shift and the chosen normal are calculated from the records. The retained internal order uses the same $A$ and the trial diffusion constants above. The random seed is 340519.

| Quantity over the 4,286 comparisons | 5th percentile | Median | 95th percentile |
|---|---:|---:|---:|
| Reference distance $\rho$ | .00321 | .00781 | .01379 |
| Angle between the selected and home unoriented axes | 4.63° | 28.72° | 82.21° |
| Nominal comparison gain $K$ | .644 | .803 | .946 |
| Retained internal vector fraction | .450 | .641 | .824 |

In the subset with $J=1$ all 773 candidates share the same $K$. The rank correlation between neighboring counts and retained order is $-0.680$. For $J=2$ the 830 candidates give $-0.656$. Those numbers are outcomes of imposed shared dependence and are not observed correlations. In particular, correlations between nearby cells mean the candidates are not independent draws for significance testing.

The four-panel figure **one-galaxy-sky.png** shows why the comparison needs several variables. The map of axis tilts differs visibly from the map of retained internal order even though the same surrounding field influences both. Tilting an intact disk and producing a less ordered realization are different operations. The large tilts use an intentionally small eigenvalue gap. They are not a generic consequence of tiny shifts. The example generates candidates for comparison. It does not solve the end-record matching, synthesize resolved spectral images or establish that all these families could coexist in one self-consistent radiation field.

## 36. Which parts should enter the foundations?

### 36.1. Adopted question, demonstrated results and open commitments

**Adopt as the working hypothesis of this branch.** The underlying galactic content is common. The galaxy seen in a given direction is a relationally selected realization. A lane pair and the intermediate structures through which it can be compared jointly index that realization. Locally tied comparisons define our ordinary case. Our own galactic realization supplies the Machian reference problem. The apparent population is not inserted again as a population of independent source terms.

**Demonstrated in specified constructions.** A common record set can have a rank-four stationary response to a lane pair. A critical lane input can send the selected reference to a boundary. Normal susceptibility can be large. Two normal widths eliminate a common vertical gain. A conformal tangent comparison and a first-moment readout have exactly the powers needed for a fourth-power orbit of image estimates. There is a reciprocal choice of directed null labels giving equal redshifts to independent opposite emissions. A shared contextual variable can affect both galaxy counts and morphology at fixed separation.

**Still missing.** An action deriving the admissible routes and their stochastic law, a common realization of the calibration and $\Pi$, a physical wave and detector transfer with the needed powers, a normalization for the mass–speed relation and the redshift slope, and a theory of observed light, gravitational fields, clustering and structure consistent with multiple observers. A negative reference line carries four real parameters, insufficient by itself to encode every allowed material comparison. This part proves neither that all galaxies are one nor that ordinary cosmological distances are fictitious.

### 36.2. The next calculation should hold the parent fixed

1. **Choose one underlying record configuration.** Supply the same centrades, mass tags, complex comparisons and local templates to every reconstruction. Require the local stationary branch to satisfy its own inertial and vertical-motion constraints.
2. **Generate a sky of routes before assigning galaxy properties.** Use a finite correlated field of intermediate records. Solve for the lane response, compare $T$ and the transported axes, impose a patch coherence test, and count surviving families. Do not assign separate random maps to galaxies after identifying them.
3. **Test conditional consistency.** Re-root the same construction at a different selected reference. Require one measured frequency ratio per specified signal, agreement of common records after return up to the allowed holonomy, and equality of any truly descended sources. A re-rooting that changes an unambiguous observed outcome is a failure.
4. **Render light and motion together.** Predict surface brightness, gas mass estimates, inclination, line centroids, profiles and the radial push using one map. Estimate the index from one set of records and predict a different set. Compare with a same-flexibility control on held-out galaxies. Retain the original 175-galaxy challenge of Part XII, with the actual selection rules and missing data documented.
5. **Test the environmental and gravitational records jointly.** Sky counts and morphology alone are inadequate. Predict which direction and magnitude of gravitational lensing, hot gas emission, stellar dynamics and gravitational time delays accompany a cluster if its galaxies are alternative realizations of one parent. In particular an actual deflection or deposited energy cannot be explained by deleting an apparent source from a sum. Account for the interaction in the observer's selected solution.
6. **Keep the Hubble test independent.** Estimate apparent distance using calibrated rulers or candles independently of the line redshift. Test time dilation, the two-way comparison, the distance curve, residual sky correlations and the stability of redshift across each source. A catalog with distances already assigned from recession velocity cannot establish this law.

A route probability for a given received event must be normalized over mutually exclusive alternatives. Interfering histories require amplitudes where appropriate. Neither rule licenses multiplying one emitted energy budget by the number of apparent images. A common physical model needs an explicit emission, transport and absorption ledger. Likewise the same underlying source re-indexed at different apparent epochs must predict consistent transient, chemical and population records. This is the sharpest physical demand of “us again.”

### 36.3. Entry and archive map

The author's *Claude Brief on Radical Cosmology Idea (4)* runs through Entry 841. Entry numbers below refer to that copy. The clarifications of 20 December accompanying this edition are unnumbered. The older archive sometimes assigns adjacent numbers to paraphrased messages. In particular its discussion of “Entry 288” on uniform scale corresponds to the idea expressed in the supplied journal's Entry 287. The supplied journal's 288 concerns the lepton angle. It has two entries numbered 526.

| Origin | What this edition carries forward |
|---|---|
| Entries 1, 5–6, 14–18, 91, 96–100, 109–112, 119–126 | A galaxy-sized leaf, an optical population of alternate galaxies, surface area as the source of a square root, twin and winding proposals, the missing normal and the original Hubble-scale observation |
| 230–245, 267, 270–278, 285–287, 307–309, 317, 323 | Calibrated observer and source, a mirror test, opposite-pole limit, apparent distances, actual orbits versus visual radii, several mass estimates |
| 330–341, 347, 357, 362, 371, 435, 439–445, 489 | Alignment, changing the receiver to change the galaxy, handedness, reversal of perspective and a possible antisymmetric transformation |
| 498–509, 519, 524–535, 539–548 | A distorted visible profile, the gnomonic reading, total rescaling, common calibration of light and motion, conditional modes |
| 551–556, 558–571, 606, 615–618, 666, 668 | A common deeper object, its other realizations, local inertial alignment, turning the normal, contextual lane comparisons and the shared-content claim |
| 728, 767, 771–773, 815, 819, 821–825, 838–839 and the clarifications of 20 December | One spotlight and the wider family, scrubbing by several centrades, same-galaxy Machian selection, the normal, the indexical interpretation and cluster morphology |
| v46.2 §§XII, XIV.4–8, XVI.6, XXIX.42, XXXI.27–28, XXXIII.9–11, 16, 40–41 | Arena law and its two readings, the static obstruction, multiple images as a family of comparisons, zoom labels, correction for an extended source |
| v46.2 §§XXXVI.28, XXXVIII.30–34, 38–46, XXXIX.3 | Clock and loop tests, full-sample checks, flexible controls, corrected common map and the cases in which the leaf scale becomes inactive |
| v46.2 §§XL.7, 16–18, XLII.15, 62 | Holonomy closure, two flares and the Milky Way discrepancy, winding ghosts, mutual reddening, ordinary-geodesic failure |
| Cubic foundations v0.10 §§5–8i, 9, 11–15, 18–21, 25–27 and Active Space R1407 §8 | The local algebra, selection by several records, the sign quotient, transport, the second closure test and the available spinor and reference structures |

### 36.4. External sources and verification

- [John R. Parker, Notes on Complex Hyperbolic Geometry](https://www.maths.dur.ac.uk/users/j.r.parker/img/NCHG.pdf) gives background on the negative-line ball and its isometries. The normalization of $\rho$ is specified here.
- [Lelli, McGaugh and Schombert, SPARC](https://arxiv.org/abs/1606.09251) and [Lelli et al., the baryonic Tully–Fisher relation for different velocity definitions](https://arxiv.org/abs/1901.05966) give the data definitions, selection, masses and published relation. The latter finds a slope $3.85\pm0.09$ for flat speeds under its preferred fit, with systematic dependence on assumptions. Four is a target benchmark. The independent raw diagnostics here are not a reproduction of that fit.
- Numerical inputs came from a [tabular mirror, first 100 rows](https://huggingface.co/datasets/scidata-hub/sparc-galaxies/viewer) and [remaining 75 rows](https://huggingface.co/datasets/scidata-hub/sparc-galaxies/viewer/default/train?p=1). The [original SPARC project](https://astroweb.case.edu/SPARC/) is the data authority.
- [Kinematic lensing using imaging and velocities](https://arxiv.org/abs/2109.14044) gives a conventional comparison for the roles of shear and inclination. The comparison in §32 is a new hypothesis in this project.
- [Distance duality](https://arxiv.org/abs/2101.05574), [Pantheon+](https://arxiv.org/abs/2202.04077), and [DES supernova time dilation](https://arxiv.org/abs/2406.05050) supply the checks introduced in §34. DES measures a time-stretch exponent consistent with one. An achromatic color shift alone is insufficient.
- [Cappellari et al., ATLAS3D VII](https://arxiv.org/abs/1104.3545) and [Vulcani et al., OmegaWINGS](https://arxiv.org/abs/2302.02376) give observational context for §35. They do not advocate the ontology examined here.

The accompanying verification package contains the catalog reduction, derived coordinates, symbolic and numerical checks where specified, and reproducible figures. The fresh checks are confined to Part H. In particular, the sky sampler checks the local minima and generates comparison candidates, while omitting a wave equation and a physical radiative-transfer calculation. No external result is being cited as evidence that the alternate-galaxy interpretation is true. The new constructions and diagnostics are research proposals for independent checking.

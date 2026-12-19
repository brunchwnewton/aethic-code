# What spin means at a node

*Projective Gravity · Cubic foundation v0.9 · Matter, gravity and light*

**Working interpretation.** Spin is the way the retained matter alternatives transform when a calibrated local frame is rotated. Its direction is a relation between a preparation and a frame. A determinate outcome concerns a specified analyzer at a specified information state. The gravitational event, the matter carried there, and the source obtained by varying that matter are three different readings.

The round construction supplies a representation of this interpretation. It does not establish a unique microscopic ontology. The key test is whether a proposed model lets the same event host two independently prepared spins.

## 1. Where the arrow lives

The map $[q]\mapsto R_q e_3$ in §21 is perfectly well defined on projective positions. It answers “where does this chosen reference axis point?” If that were the only state allowed at the point, two opposite preparations in an otherwise identical frame at that location would be impossible. A single-valued position texture is too restrictive for general spin.

The minimal enlargement is to keep a matter ray in the local spin frame. At a spatially localized event $x$, choose a lift $Q(x)$ of the local triad relative to an observer. Write the normalized two-component preparation as $\xi$. In a local rest frame of a massive particle,

$$
z=Q(x)\xi,\qquad
u=\xi^\dagger\boldsymbol\sigma\xi,\qquad
n=R_Q u.
$$

The round comparison supplies a possible calibration $Q(x)=q$ on a local patch. The rule extends to a chosen spin frame on a curved spacetime with the requisite spin structure. A passive change of spin basis $Q\mapsto Qh,\ \xi\mapsto h^{-1}\xi$ leaves $z$ unchanged. This is a change of component convention at fixed $x$. Actively moving the spatial point to $[qh]$ is generally a different operation.

* Changing the lift $Q\to-Q$ preserves $zz^\dagger$ and $n$. The spinor coefficient can have a sign transition around a loop.
* Holding $Q$ fixed and choosing orthogonal preparations gives $n$ and $-n$. They are **distinct states at the same event**.
* Holding $u$ fixed and changing the reference gives the Bloch readout of §21. Only in that restricted experiment is the spin direction a function of position alone.

For a chosen rest frame these possibilities form a sphere of pure internal states over each event, assembled using changes of spin frame. A spatial three-sphere has a convenient global triad. A general gravity base need not come with a preferred triad. Comparing separated spins requires a transport path or a stated calibration.

## 2. What is determinate?

Take the spin-half representation $\hat S_i=\hbar\sigma_i/2$. Its generators obey $[\hat S_i,\hat S_j]=i\hbar\epsilon_{ijk}\hat S_k$. Consequently

$$
\hat{\mathbf S}^{\,2}=\tfrac34\hbar^2 I,\qquad
\langle\hat{\mathbf S}\rangle=\tfrac{\hbar}{2}n,\qquad
\Pr(\pm|a)=\tfrac12(1\pm a\cdot n).
$$

The squared spin is fixed by the representation. The pure-state expectation vector has length $\hbar/2$. An analyzer measures a component with outcomes $\pm\hbar/2$. These statements are compatible because the three generators do not commute. The variance of the component along $a$ is $\hbar^2[1-(a\cdot n)^2]/4$. For a mixed preparation replace $n$ by a vector of length at most one. A zero mean can thus coexist with spin-half. See the [spinor and angular-momentum notes](https://galileo.phys.virginia.edu/classes/751.mf1i.fall02/Spin.pdf).

In the language of the supplied Aethic papers, the location record, the preparation, a particular retained analyzer result and an assertion about unresolved alternatives must be indexed separately. Recording a location does not fill all the spin blanks. One analyzer result does not determine a previously unknown pure preparation. In an ideal axis measurement it can provide a new determinate node for the transmitted routes. The net sphere of possible calibrations is not a list of simultaneously stated component values.

For a continuously followed pure ray, the Berry phase is a comparison along a history, with an endpoint transition if needed. There is no absolute Berry phase at one node. For an ideal pure spinor following a closed path of directions the geometric contribution is $-\Omega/2$. A path implementing a rotation also has its evolution phase. A record of the final direction alone can miss their difference.

### An operational definition from the action

Let the material path have proper time $\tau$. Use a metric-compatible spin transport in the chosen nonrotating rest-frame convention and define a relative angular velocity by $Q^\dagger D_\tau Q=-i\Omega_i\sigma_i/2$. For a normalized spinor, the geometric term decomposes exactly as

$$
i\hbar z^\dagger D_\tau z
=i\hbar\xi^\dagger\dot\xi+
\boldsymbol\Omega\cdot\frac{\hbar}{2}u .
$$

Thus the coefficient of an infinitesimal rotation of the comparison frame at fixed local components is the spin expectation. This supplies a mechanical meaning for the spin variable in the proposed action. The two terms change together under a time-dependent passive frame change. This formula is the rotational part in a specified rest frame. A relativistic particle action also needs the momentum, boosts, transport of the rest frame and the rest of the material couplings. Nothing here requires a tiny extended body spinning about an axis.

## 3. Does gravity see it?

There are three levels to this question.

| Question | What is available |
|---|---|
| Can the base carry the information? | Yes. The spatial deck sign cancels from bilinears in a transported frame. Matter fields and spin transport can live on the quotient. |
| Does the event or metric determine the information? | Generally no. The event alone does not fix $\xi$. Distinct states can have the same stress. |
| Can the information affect the metric? | Yes if it affects the descended metric variation, for example through angular momentum currents or spin-dependent interactions. |

In [Law I(b)](Foundations-P1.html#law) the source is the complete retained response

$$
T^{\mathrm{eff}}_{\mu\nu}=-\frac{2}{\sqrt{-g}}\frac{\delta S_{\mathrm{ret}}}{\delta g^{\mu\nu}}.
$$

Include the metric dependence of the frame, spin connection, comparison weights and constraints. In a metric formulation the connection variation is incorporated into the metric stress. Postulating an independent torsion field coupled to microscopic spin would be a different action. The fact that the geometric phase uses a lane coframe does not by itself assert that extra interaction. For stationary auxiliary variables, one may use the on-shell first derivative only after including the constraint terms, as in the [matter variation](Matter-and-Gravity.html#variation).

### A calculation in a local weak field

Work in units $c=1$ with signature $(-,+,+,+)$, in a patch small compared with the leaf radius. A spin-independent rest energy $m$ gives the same mass monopole for either spin sign. To see a possible next term, choose the sign of the stationary shift perturbation $\mathbf h_0=(h_{01},h_{02},h_{03})$ so the trial rotational coupling reads

$$
\delta S_{\mathrm{rot}}=\tfrac12\int dt\,d^3x\,
\mathbf S(x)\cdot(\nabla\times\mathbf h_0).
$$

Here $\mathbf S$ is a smooth localized angular momentum density. For the frame field $\mathbf h_0=\boldsymbol\Omega\times\mathbf x$ this returns $\boldsymbol\Omega\cdot\int\mathbf S$ per unit time, fixing the factor. With compact support, integration by parts and $\delta S=\frac12\int T^{\mu\nu}\delta g_{\mu\nu}\,d^4x$ yield

$$
\boxed{\mathbf T^{0}=\tfrac12\nabla\times\mathbf S,\quad
\nabla\cdot\mathbf T^{0}=0,\quad
\int\mathbf x\times\mathbf T^{0}\,d^3x=\int\mathbf S\,d^3x .}
$$

Here $\mathbf T^{0}$ has entries $T^{0i}$. The last identity follows by moving both derivatives off the compact profile. There is no net linear momentum from this curl. There is a spin dipole. In the stationary asymptotically flat linearized Einstein comparison with Lorenz gauge the resulting field is

$$
\mathbf h_0(\mathbf x)=-4G_N\int\frac{\mathbf T^0(\mathbf y)}{|\mathbf x-\mathbf y|}\,d^3y
=-2G_N\frac{\mathbf J\times\mathbf x}{|\mathbf x|^3}+O(|\mathbf x|^{-3}),
\qquad \mathbf J=\int\mathbf S\,d^3x .
$$

The leading term changes sign when the oriented source is reversed. A far observer measures total angular momentum, including any orbital contributions. The field cannot generally tell how much came from which constituent. The example is a stationary first-order source test. It neither completes a conserved relativistic material theory nor replaces the Green function on a compact projective leaf. See [Mathews, Pound and Wardell, §II.C](https://arxiv.org/abs/2112.13069) for the physical distinction between mass and spin contributions in a gravitational multipole treatment.

### The semiclassical issue is a separate choice

The familiar semiclassical prescription uses a renormalized expectation $\langle\hat T_{\mu\nu}\rangle$ in the gravitational equation. A fifty-fifty mixture of opposite localized spin profiles has no mean spin current in the above model, despite nonzero spin in each polarized preparation. A conditional branch with an actual retained result can have a nonzero current. Higher stress correlations may differ even where the mean agrees. See [Martín and Verdaguer](https://arxiv.org/abs/gr-qc/9811070) for the role of such fluctuations.

The present quotient construction does not choose a mean source versus a record-conditioned source. To make the latter dynamical one must specify the admissible index, the record interaction, how different conditioned metrics compare and the conserved stress of the whole system including the apparatus. An agent learning a result cannot be taken by itself to switch a metric. A simple diagnostic at fixed prepared profile is to reverse the spin with the rest of the angular momentum budget tracked. The monopole stays fixed in the idealization. The signed current changes unless another subsystem cancels it.

## 4. Photon polarization from the same spinor algebra

Use a local observer and a unit propagation direction $n$. Choose a spinor $z$ with $z^\dagger\sigma z=n$. This spinor labels the **ray direction** in this construction. Define complex transverse basis vectors

$$
\boxed{\epsilon_+^i=\frac{z^T i\sigma_2\sigma_i z}{\sqrt2},\qquad
\epsilon_-=\overline{\epsilon_+}.}
$$

At the north pole $z=(1,0)^T$ this gives $\epsilon_+=(1,i,0)/\sqrt2$. Covariance under $SU(2)$, using $q^T i\sigma_2 q=i\sigma_2$, then proves everywhere

$$
n\cdot\epsilon_\pm=0,\quad
i n\times\epsilon_\pm=\pm\epsilon_\pm,\quad
\epsilon_\pm^\dagger\epsilon_\pm=1,\quad
\epsilon_+^\dagger\epsilon_-=0 .
$$

This is the transverse spin-one construction. The spinor sign disappears because the expression is quadratic,

$$
z\mapsto e^{i\alpha}z\quad\Longrightarrow\quad
\epsilon_\pm\mapsto e^{\pm2i\alpha}\epsilon_\pm .
$$

The map from $[q]$ to $(n,\sqrt2\operatorname{Re}\epsilon_+,\sqrt2\operatorname{Im}\epsilon_+)$ supplies an oriented transverse frame plus its normal. Conversely that frame fixes a rotation and hence $[q]$. The spatial quotient has exactly the geometry of the bundle of oriented screen frames over a direction sphere. A photon at a point still requires its own direction, frequency and a polarization state. A spatial point is not thereby a photon.

### Two different spheres, two phase laws

At fixed $n$ any normalized pure polarization has a Jones pair $c=(a,b)^T$ with $\mathbf E=a\epsilon_++b\epsilon_-$ and $|a|^2+|b|^2=1$. Its overall phase drops out of the polarization ray. The Stokes sphere in this convention is

$$
S_1+iS_2=2\bar a b,\qquad S_3=|a|^2-|b|^2.
$$

A photon has helicity eigenvalues $\pm\hbar$. Its mean helicity is $\hbar S_3$. A linearly polarized photon has zero mean helicity and equal weights for the two helicities. It is not a massive spin-half object. A linear axis at angle $\beta$ has Jones pair $(e^{-i\beta},e^{i\beta})/\sqrt2$. Its Stokes azimuth is $2\beta$, so changing the analyzer to $\beta'$ gives $\cos^2(\beta'-\beta)$. This recovers the doubled axis angle in the supplied polarized-slit paper from the transverse basis.

| What varies? | Sphere enclosed | Geometric phase with the conventions here |
|---|---|---|
| Polarization at fixed propagation | Jones ray or Poincaré sphere | $-\Omega_{\mathrm{pol}}/2$ |
| Propagation of a definite helicity $h=\pm1$ | Unit momentum directions | $-h\Omega_{\mathrm{dir}}$ |

For the second row, $\epsilon_+^\dagger d\epsilon_+=2z^\dagger dz$ follows from the normalized symmetric square. Thus the two helicity bundles have flux numbers $\mp2$. In the first row the coefficients themselves form a two-component normalized ray. The two sphere areas need not be related. For example a positively oriented octant has solid angle $\pi/2$. It gives a phase of $-\pi/4$ on the polarization sphere and $-\pi/2$ for positive helicity on the direction sphere. See [Palmerduca and Qin](https://arxiv.org/abs/2308.11147) and [the polarization phase discussion](https://arxiv.org/abs/physics/0602030).

For a moving direction and changing polarization, in a chosen local screen convention,

$$
i\mathbf E^\dagger d\mathbf E=i c^\dagger dc+2S_3\, i z^\dagger dz.
$$

The off-diagonal connection vanishes since $\epsilon_+\cdot\epsilon_+=0$ identically. On rephasing $z$, the coefficients must transform oppositely to their respective basis vectors. The two extra derivative terms then cancel. Include the endpoint transition for a closed ray and replace the derivative by the relevant spacetime transport when comparing different observer frames. This calculation assumes transverse free propagation locally. It does not identify the two helicities with the proposed two electromagnetic sectors.

<!--SCREEN09-->

## 5. A gravity test for polarization and a loop on the actual leaf

For a monochromatic plane wave in a local inertial frame take $\mathbf B=n\times\mathbf E$ in units with $c=1$. The transverse dyad identity

$$
\operatorname{Re}(E_i\bar E_j+B_i\bar B_j)
=|\mathbf E|^2(\delta_{ij}-n_i n_j)
$$

gives the cycle-averaged Maxwell stress $\langle T^{\mu\nu}\rangle=\mathcal I\, l^\mu l^\nu$ with $l=(1,n)$ and $\mathcal I$ the mean energy density. Same intensity and direction give the same source in this approximation. Opposite circular polarizations are an especially clean pair. A linear analyzer can distinguish horizontal and vertical polarization when that gravitational source cannot. For a beam of finite extent, angular momentum flow, structure, interference and the material detector can change the source. This calculation is a classical field or leading optical comparison. It does not provide the gravitational field of an individually measured photon. See the [electromagnetic stress tensor](https://phys.libretexts.org/Bookshelves/Relativity/Special_Relativity_%28Crowell%29/10%3A_Electromagnetism/10.06%3A__Stress-energy_tensor_of_the_electromagnetic_field).

### A projective return with a calculable screen rotation

On the round spatial cover take the great circle $q(\tau)=e_0\cos\tau+e_1\sin\tau$ using an orthonormal real four-frame. The tangent and the two constant transverse vectors $e_2,e_3$ are Levi-Civita parallel along it. The tangent has purely radial ambient derivative and the transverse derivatives vanish. At $\tau=\pi$ the point and tangent have reversed in the ambient space. To compare in the quotient apply the derivative of the deck map, $-I$. The tangent returns to itself. Both transverse vectors return to their negatives.

Therefore the spatial holonomy around this length-$\pi\ell$ projective geodesic is a rotation by $\pi$ about its tangent. In a spin frame the two possible lifts have the form $\pm(-i\,n\cdot\sigma)$, squaring to $-I$. On the transverse vector screen the return is $-I_2$. The entire Jones vector changes sign, while every Stokes coordinate is unchanged. A co-propagating polarization analyzer alone cannot see the common sign. A phase comparison with a separate reference could in principle detect the transport contribution.

In the Einstein static cylinder the corresponding light ray returns to the same spatial position at a later time. Comparison requires a clock and a frame at the later event. Optical propagation phases, focusing at a conjugate point, wave boundary conditions and the reference path are additional inputs. This is a geometric screen transport result. It is distinct from a loop in momentum-direction space and from any assertion of a universal observed half-fringe shift.

**What the model can now distinguish.** A spinor can keep a sign that its spatial position forgets. A polarization vector can keep a sign that its polarization ray forgets. A stress tensor can forget a polarization that a material analyzer records. The records available at each stage decide which question the reduced description can answer.

[From Aethic records to the sphere](Aethic-Spin.html) · [How a doublet could be selected](Spin-Selection.html)

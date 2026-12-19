# One leaf, two notions of location

*Projective Gravity · Cubic foundation v0.9 · 19 December 2026*

**Foundational research hypothesis**

> Spatial localization and quantum-state localization are two distinct constraint reductions of a common underlying geometry, with interference recording information retained through the reduction.

This is the program's proposed physical interpretation. A precise example exists on a round spotlight. Its gravitational distance, pure-state distance and interference phase can all be computed from one matrix. Whether experiments identify the spin space with the same geometric object is a further question.

**Start with a simple motion.** Move along one Hopf circle. A spatial observer can distinguish the positions until the half-turn identification. Someone reading just that circle's Bloch label sees no motion. A coherent comparison against another path can still see a phase if the evolution fixes one. The issue is which data the comparison retains.

## 1. A distance that can disappear

Use the unit round three-sphere of normalized columns $z\in\mathbb C^2$, or equivalently the group matrices

$$
q(z)=\begin{pmatrix}z_1&-\bar z_2\\z_2&\bar z_1\end{pmatrix}\in SU(2).
$$

Let $a=z^\dagger w$. For radius $\ell$, the shortest great-circle distance between the two representatives is $\ell\arccos\operatorname{Re}a$. The two reductions minimize over different sets.

| Reading | Representatives allowed for the second point | Distance in units of $\ell$ |
|---|---|---|
| Marked leaf | $w$ | $\arccos\operatorname{Re}a$ |
| Round spatial gravity base | $w,-w$ | $\delta=\arccos\lvert\operatorname{Re}a\rvert$ |
| Hopf fibers | $e^{i\alpha}w$ | $d=\arccos\lvert a\rvert$ |

The last line follows by rotating $a$ until it is real and nonnegative. Every point of the first fiber has the same minimum to the second. If $a=0$, every pair of representatives is equally far apart. This distance is the Fubini–Study angle in the convention where orthogonal states are $\pi/2$ apart. In quantum formulas use the dimensionless angle. A physical length requires the separate factor $\ell$.

With $P_z=zz^\dagger=(I+n_z\cdot\sigma)/2$, where $\sigma$ denotes the Pauli matrices,

$$
\cos^2 d=\operatorname{tr}(P_zP_w)=\tfrac12(1+n_z\cdot n_w).
$$

Thus $d$ is half the angle between the Bloch directions, and the base sphere in the quotient metric has radius $\ell/2$. The Born rule reads the left side as a transition probability. Computing the overlap geometrically does not establish the probability postulate.

For $a=\lvert a\rvert e^{i\phi}$,

$$
\boxed{\cos\delta=\cos d\,|\cos\phi|,\qquad 0\le d\le\delta\le\pi/2.}
$$

A quarter fiber turn takes $z$ to $iz$. Then $\delta=\pi/2$ and $d=0$. The projective points are maximally far apart while this spin test gives unit fidelity. The phase $\phi$ depends on the actual representatives. A change of phase beyond a sign generally moves the spatial point. A closed overlap product, derived in the collective chapter, cancels arbitrary choices of state phases.

**Scope.** This is the spatial quotient in the round reference geometry. Time, the interacting P1 metric and a generic deformed quotient are absent from this distance calculation. For instance rescaling the two horizontal directions unequally changes the induced metric. The simple round formula then needs a new proof or a new metric.

## 2. How several readings recover the lost position

A reference axis $u$ is a unit three-vector. Pick a normalized spinor $s_u$ with that Bloch direction. Read the Bloch label of $q s_u$. It is $R_q u$ where $R_q$ is the rotation defined by conjugation with $q$. A single reference loses rotation about its own axis. Two calibrated, nonparallel references determine $R_q$ completely. Form an orthonormal triad by removing the parallel component of the second vector and adjoining the cross product, once before and once after. The matrix taking the first triad to the second recovers $q$ up to exactly the sign of Law I(a).

What if a detector retains only transition probabilities? For a second point $p$, choose the sign of $p^\dagger q$ so that

$$
p^\dagger q=\cos\delta\,I+i\sin\delta\, k\cdot\sigma,\qquad |k|=1 .
$$

Then

$$
\boxed{P_u=|s_u^\dagger p^\dagger q s_u|^2
=\cos^2\delta+\sin^2\delta\,(u\cdot k)^2.}
$$

At $\delta=0$ the axis is immaterial. The least fidelity over references is $\cos^2\delta$. For any orthonormal triad the axis cancels,

$$
\boxed{\cos^2\delta=\frac{P_1+P_2+P_3-1}{2}.}
$$

So three scalar tests recover a distance even when no single one does. They do not recover the sense of rotation. In a proposed joint calibration, a sum below one or a reconstructed $\cos^2\delta$ exceeding any $P_i$ rules out a shared rotation for exact data. Conversely these bounds with $0\le P_i\le1$ suffice for one triad. Set $k_i^2=(P_i-\cos^2\delta)/\sin^2\delta$ when the denominator is positive.

### The same tensor in a best fit of rotations

With normalized positive weights $w_i$ and $C=\sum_i w_i u_i u_i^T$,

$$
\sum_i w_i(1-P_i)=\sin^2\delta\; k^T(I-C)k .
$$

The matrix $I-C$ is also the normal matrix for fitting the motion $\omega\times u_i$ to measured vector velocities by weighted squares. Indeed $|\omega\times u_i|^2=\omega^T(I-u_i u_i^T)\omega$. Thus the angular direction easiest to hide in these quantum comparisons is exactly the least constrained by fitting those same reference axes. Two nonparallel axes make the matrix positive definite. An isotropic set gives $2I/3$. This is the three-dimensional rotational comparison in the spirit of §14. It does not supply mass weights, the full spacetime inertia or a force law.

For independent record spinors the visibility is the product $\mathcal V=\prod_i\sqrt{P_i}$. For $N$ equally weighted records near coincidence,

$$
-\log\mathcal V=\tfrac N2\delta^2\,k^T(I-C)k+O(N\delta^4).
$$

Thus the angular sensitivity of an interference experiment and the stiffness of the rotational fit can be compared in the same model. Correlated records need their joint state.

## 3. One state containing both quotients

Instead of assigning separate spaces by decree, introduce a two-dimensional reference channel with orthonormal labels $|+\rangle,|-\rangle$. Let $\xi_+=e_1$, $\xi_-=e_2$ in the spin space. Use a signed imbalance $s\in[-1,1]$ and $t=(1+s)/2$. Consider the normalized pure state

$$
\boxed{|\Psi_s(q)\rangle
=\sqrt t\, q\xi_+\otimes|+\rangle
+\sqrt{1-t}\, q\xi_-\otimes|-\rangle.}
$$

This is a proposed comparison state. It uses one ordinary $SU(2)$ frame and two coherent reference amplitudes. The second slot need not be a second particle. Identifying it with the ortho sector or with the metric's two modes would be an extra step.

* **At balance**, the matrix of coefficients is $q/\sqrt2$. Two such states give the same ray exactly when $q'=\pm q$. Their overlap is $\operatorname{tr}(p^\dagger q)/2$, so their pure-state distance is exactly $\delta$. All maximally entangled pure two-qubit rays arise this way, since a coefficient matrix with marginal $I/2$ is a unitary matrix divided by $\sqrt2$, and its overall phase can set determinant one.
* **At any interior imbalance**, both coefficients survive. Since the diagonal weight matrix is invertible, coincident rays still require $q'=\pm q$. Distance changes continuously even while the identity relation stays fixed.
* **At either endpoint**, one column vanishes. The remaining column is defined up to a whole phase. A Bloch sphere remains. The two choices give opposite Bloch labels.

For fixed $s$, with $u=e_3$ in the chosen frame,

$$
|\langle\Psi_s(p)|\Psi_s(q)\rangle|^2
=\cos^2\delta+s^2\sin^2\delta\,(u\cdot k)^2 .
$$

The sign ambiguity of $p^\dagger q$ drops out. This formula interpolates the **squared overlap**. At intermediate imbalance it gives an ambient projective distance. The shortest path constrained to a fixed-imbalance orbit can be longer.

### Where does position reside at balance?

Tracing out the reference gives the spin density matrix $(I+sR_q e_3\cdot\sigma)/2$. At balance this is $I/2$ at every position, and the other marginal is also fixed. All the positional information lives in correlations. A measurement against the conjugate reference spinor $\bar s_u$ gives the unnormalized conditional state $q s_u/\sqrt2$, with probability $1/2$. No reference outcome is favored. Ignoring the outcome leaves the same mixed state.

This directly implements the reference hopping above. It also separates **conditioning on an outcome** from **discarding the reference**. The latter loses the spin direction at balance. Changing $s$ is yet a third operation. A local unitary on either slot leaves the Schmidt weights unchanged. Changing them requires a physical filter, an interaction or a change of the chosen state family.

## 4. How a spatial direction becomes a phase

Write $q^\dagger dq=i\sum_a\sigma_a\vartheta_a$. The unit round metric is $\sum_a\vartheta_a^2$. Our sign convention gives $A_+=i(qe_1)^\dagger d(qe_1)=-\vartheta_3$, equal to the coframe called $\theta^3$ in §8g. The second column has the opposite Berry connection. Use $ds_{\mathrm{FS}}^2=\langle d\Psi|d\Psi\rangle-|\langle\Psi|d\Psi\rangle|^2$. The reference labels are orthogonal, so the real cross terms from changing the amplitudes vanish. The group derivative has squared norm $\sum_a\vartheta_a^2$. The amplitude derivative contributes $dt^2/[4t(1-t)]$. Subtracting the phase direction gives

$$
\boxed{\begin{aligned}
g_{\mathrm{FS}}&=\frac{ds^2}{4(1-s^2)}
+\vartheta_1^2+\vartheta_2^2+(1-s^2)\vartheta_3^2,\\
A&=-s\vartheta_3,\qquad
F=-ds\wedge\vartheta_3-s\,d\vartheta_3 .
\end{aligned}}
$$

Here $ds$ is the differential of the scalar $s$. The radial term is regular in $s=\cos\chi$, giving $d\chi^2/4$. At fixed $s$, the metric is a round metric with a single circle direction rescaled, often called a Berger metric. On the projective orbit the fiber has length $\pi\sqrt{1-s^2}$, since the sign closes it after half a turn. At the endpoints the fiber collapses smoothly in the full family. In particular the axial reading loses a spatial dimension only at exact selection.

Let $X_3$ generate $q\mapsto q e^{i\alpha\sigma_3}$. In this specified lift

$$
g_{\mathrm{FS}}(X_3,X_3)+A(X_3)^2=1.
$$

The connection value depends on gauge. A gauge-independent version uses the generator variance $1-\langle\sigma_3\rangle^2$ in the input marginal. It is also $4\det\rho_{\mathrm{spin}}$, the squared pure-state concurrence. Thus the axial length scale is fixed by the surviving correlation in this construction.

### A phase experiment at every setting

Traverse the gravitationally closed fiber from $\alpha=0$ to $\pi$. The state ends at its negative. Including the endpoint transition as in §20 gives

$$
\boxed{\gamma=\pi-\pi s\pmod{2\pi},\qquad
P_{\mathrm{bright}}=\tfrac12(1+\cos\gamma).}
$$

The intensity assumes two equal coherent arms with the dynamical phase compensated, one traversing this loop and the other providing the reference. At balance the local Berry one-form vanishes on the orbit, yet the sign gives $\pi$. At either endpoint the motion leaves the ray fixed and the geometric phase vanishes. At fixed interior $s$ this path is a closed loop of joint rays. Its phase does not have to equal the phase of the spin marginal.

<!--GEOMETRY09-->

## 5. What can be read from the old cubic?

For this paragraph alone identify $t$ with the convex part of the old mode weight $\lambda$, so $s=\varpi=2\lambda-1$. Use a fixed aligned P1 coframe and tangent. The [older shear identity](Inside-the-Cubic.html#weight) gives, with $K=C_P^2|w|^2 f$ and $f$ the fixed closing entry of the baseline matrix,

$$
D_{3,\lambda}=\lambda D_{3,+}+(1-\lambda)D_{3,-}-\lambda(1-\lambda)K.
$$

Consequently,

$$
\boxed{\lambda D_{3,+}+(1-\lambda)D_{3,-}-D_{3,\lambda}
=\tfrac14 K\,g_{\mathrm{FS}}(X_3,X_3).}
$$

The quadratic metric is affine. In this matching the nonlinear cubic difference tracks the squared remaining length of the fiber, including its complete disappearance at the two pure endpoints. The sign comes from $K$. If $K=0$, this particular probe sees no difference.

This is an exact conditional identity and a stringent range test. The P1 family permits $\varpi>1$ and other extrapolations. A normalized two-channel probability cannot realize them. No replacement of the signed P1 parameter is made. The physical model must supply either a bounded subfamily, different reference endpoints or another relation. Matching the algebra alone does not do that.

**Further reading.** The pure-state metric and the topology of maximally entangled states are established background. See [Brody and Hughston](https://arxiv.org/abs/quant-ph/9906086), [Milman and Mosseri](https://arxiv.org/abs/quant-ph/0302202) and [Mosseri](https://arxiv.org/abs/quant-ph/0310053). The proposed use of these facts for the P1 gravitational line is a model choice.

[Continue to the mode calculation](Spin-Selection.html) · [Collective interference](Collective-Interference.html)

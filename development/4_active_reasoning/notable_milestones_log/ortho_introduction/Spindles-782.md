# Three flavor spindles and a weighted metric

*Entry 782 · 18 December 2026 · Projective Gravity P1*

Imagine carrying one unoriented axis out through a family of localizations, changing which side supplies the comparison, then carrying the axis back. The projected axis comes home. Can a lepton comparison arrive on another of its three lines?

**Yes, in a particular transport model.** A $45^\circ$ outward leg and a reversed comparison at a particular strength produce an exact cycle of the three lines. A second solution changes which of the original lines is real without cycling the states. Holding the comparison sign fixed for the return erases the effect. [Try all three](#spindle-lab).

The connection to gravity comes from a two-by-two matrix already present in the project. Its diagonal entries in a particular basis can supply **both signed metric coefficients**. A component invisible to those coefficients can supply the orientation of a flavor shift. The proposed use of that component in a transport equation is the main new physical assumption. The cycle is a mathematical comparison between renderings. It predicts no measured lepton conversion rate.

[The continuation](Cubic-785-787.html) compares both signed double-root thresholds and relates a rotating screen to the three amplitudes.

**Related derivation** · [Which directions actually cycle under a common phase](Inside-the-Cubic.html#spindle).

## 1. Weight and signed displacement

For signed shifts write $\varpi=2\lambda-1$ and use the mass form

$$
z=z_{\mathrm{mid}}+\varpi z_{\mathrm{odd}}
=z_{\mathrm{mid}}+(M/\ell)P(\sigma)\bar w,\qquad
z_{\mathrm{odd}}=\tfrac12\sin(2\alpha)P(\sigma)\bar w .
$$

The endpoints have $\varpi=\pm1$. The primary branch allows $\varpi>1$. The weight $\lambda$ remains useful for endpoint combinations. [Two pairs with the same ordinary projection](Matter-and-Gravity.html#joint) can isolate an infinitesimal contrast shift under the specified common-strain experiment.

**Step 2 supplies both modes.** $\mathbb G_+$ and $\mathbb G_-$ are two signed readings available within one opening, much as two lanes can describe a single celestial object. Each is a full tensor on the same spotlight. The signs label neither separate spacetimes nor the ordinary and ortho rows. **Step 3 selects the combination** through [joint inward conditioning](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes) across the participating centrades. The precise stationary rule is under investigation.

At fixed coordinates and fixed profile prescription in the common advanced chart, write the dimensionless metric as

$$
\boxed{\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0},
\qquad ds^2=\ell_\star^2 A\,\mathbb G_\lambda,\qquad A>0.
$$

Use $\ell=\ell_\star\sqrt A$ for the resulting leaf radius. Write $\mathbb G_+\equiv\mathbb G_1$ and $\mathbb G_-\equiv\mathbb G_0$ to emphasize their signs. The contrast $\varpi=2\lambda-1$ abbreviates the difference of the two weights. The primary branch uses

$$
\lambda=\cosh^2(\xi/2),\quad 1-\lambda=-\sinh^2(\xi/2),\quad
\varpi=\cosh\xi.
$$

At $\lambda=3/2$ the coefficients are $3/2,-1/2$. At its reflection $\lambda=-1/2$ they exchange. The midpoint of these tensors is still $\mathbb G_{1/2}$. This is the reason to keep the signs as names for the two references while using the weight as the numerical index. In the new indexing $\mathbb G_{-1}$ would mean $-\mathbb G_+ + 2\mathbb G_-$.

<details>
<summary>Metric and coordinates used in the reflection test</summary>

In the eight-real-dimensional advanced chart put $s=\sin^2\sigma$, $t=\sin^2\alpha$, $h=\sinh^2 y$, $j=\sinh^2\eta$, $S=s+h$, $T=t+j$, $U=j-h$. Use $S,T>0$ and $U\ne0$. The one-forms are $k=d\tau+h\,d\varphi$ and $\tilde k=d\tilde\tau+j\,d\tilde\varphi$. In $U>0$ define

$$
D=s+t-2st-(2\lambda-1)\sin(2\alpha)P(\sigma),
\qquad V=D+j,\quad N=D+h .
$$

The analytic profile is $P(\sigma)=\sin\sigma\cos2\sigma$. The same weight identity works with a fixed smooth two-cap profile. Exchange the roles of $\sigma,\alpha$ in the radial expression in $U<0$. In either chamber the [metric](Doubled-Leaf-Metric.html#line) is the sum of

$$
2k\,d\sigma-\frac VS k^2+S\left[\frac{dy^2}{U}
+U\left(d\varphi-\frac kS\right)^2\right]
$$

and

$$
2\tilde k\,d\alpha-\frac NT\tilde k^2-T\left[\frac{d\eta^2}{U}
+U\left(d\tilde\varphi-\frac{\tilde k}T\right)^2\right].
$$

Here $\kappa=k/\sqrt S$ and $\tilde\kappa=\tilde k/\sqrt T$. On the ordinary leaf $|Q|=\ell\sin\alpha$, $a=\ell\sinh\eta$, $\ell\sinh y=-a\cos\theta$ and $M=\ell(2\lambda-1)\sin(2\alpha)/2$ in geometrized units. Thus the reflection at fixed angles acts on the signed mass contribution. It leaves $Q^2$ and the spin parameter unchanged.

</details>

### Reading earlier copies

| Earlier metric label | Current label | Meaning |
|---|---|---|
| $\mathbb G_{+1}$ | $\mathbb G_1$ | Positive reference |
| $\mathbb G_{-1}$ | $\mathbb G_0$ | Negative reference |
| $\mathbb G_0$ | $\mathbb G_{1/2}$ | The mass term cancels |
| $\mathbb G_{\lambda_{\mathrm{old}}}$ | $\mathbb G_{(1+\lambda_{\mathrm{old}})/2}$ | Same tensor with the new index |

For example the earlier coefficient $5/4$ is now the weight $9/8$. The primary family extrapolates past the positive reference. Ordinary probability averaging covers only $0\le\lambda\le1$. In particular a positive mass term needs $\lambda>1/2$ on the positive charged branch. A background stripped of both gravitational profiles is a different object from the midpoint.

Given arbitrary coefficients $c_1,c_0$ with positive sum, $A=c_1+c_0$ and $\lambda=c_1/A$. The zero-sum combination is proportional to the rank-at-most-two difference tensor and is degenerate. Negative total scale reverses the convention for the overall sign. A fixed pair $\ell_\star,A$ removes any double counting of the physical length.

<!--WEIGHT_LAB-->

### Does the minus sign correspond to an actual reflection?

The weight gives the coefficient in the sum. The contrast multiplies precisely the part that changes sign under exchange.

$$
\mathbb G_\lambda=\lambda\mathbb G_++(1-\lambda)\mathbb G_-
=\underbrace{\frac{\mathbb G_++\mathbb G_-}{2}}_{\mathrm{even}}
+(2\lambda-1)\underbrace{\frac{\mathbb G_+-\mathbb G_-}{2}}_{\mathrm{odd}} .
$$

Here “odd” means odd under exchange of the references. The perturbation is still a symmetric two-tensor. The reflection fixes $\lambda=1/2$. It takes a primary weight above one to a negative weight in the continuation.

There is an exact realization on extended source charts. In the ordinary chamber $U>0$, leave the ordinary row unchanged and define

$$
\mathscr R:(\tilde\tau,\alpha,\eta,\tilde\varphi)
\longmapsto(-\tilde\tau,\pi-\alpha,\eta,-\tilde\varphi).
$$

Keep all profile settings fixed. Since $\sin^2\alpha$ is unchanged and $\sin2\alpha$ reverses sign, the whole $D$ is restored if $\lambda\mapsto1-\lambda$. Both $\tilde k$ and $d\alpha$ change sign. The second angular square also stays unchanged. Thus for either P1 profile,

$$
\boxed{\mathscr R^*\mathbb G_{1-\lambda}=\mathbb G_\lambda,\qquad
\mathscr R^*\mathcal A_\star=\mathcal A_\star .}
$$

For the [paired potential](Bi-EM-Action.html#result), $\sin\alpha$ is unchanged and $\cos\alpha\,\tilde k$ is unchanged. In the [mixed action](Bi-EM-Action.html#action) both selected curvature components reverse, so the comparison square is invariant under this pullback of the fields. The intrinsic contractions and absolute measure transform covariantly on matching domains. In the other chamber reflect the corresponding inactive row. No extension through the chamber wall is needed.

This is a family symmetry on extended charts. It need not preserve the original range $0<\alpha<\pi/2$ or chosen boundary data. At fixed angles, exchanging references alone reverses the mass term. With the source also reflected, the product $(2\lambda-1)\sin2\alpha$ is unchanged. Law I's antipode acts within the selected space at fixed weight and reverses the aligned Maxwell field. Row exchange moves between chambers. These are three different operations.



### What is nonlinear here?

The [P1 metric](Doubled-Leaf-Metric.html#references) has two orthogonal null covectors $\kappa,\tilde\kappa$ in separate blocks. Write $g_m=\mathbb G_{1/2}$ and $B=C_P(\kappa^2+\tilde\kappa^2)$, where $C_P=\sin(2\alpha)P(\sigma)$ in the ordinary chamber. Then

$$
N=g_m^{-1}B,\quad N^2=0,\qquad
\mathbb G_\lambda=g_m(I+\varpi N)=g_m\exp(\varpi N).
$$

Nilpotence follows by contracting either null covector with either raised one. This gives the inverse $(I-\varpi N)g_m^{-1}$ and leaves the determinant unchanged. Even the congruence by $I+\varpi N/2$ produces the same metric, since $N$ is self-adjoint for $g_m$. This is a pointwise change of frames. It supplies no integrable coordinate transformation by itself.

The scale changes lengths and preserves null directions. Changing the weight is a shear relative to the midpoint. It generically changes the null cone at the same tangent point, since a rank-two change cannot be a nonzero multiple of a nondegenerate eight-dimensional form. When $P(\sigma)=0$ the change vanishes at that point. Curvature can still detect nearby variations.

The tensor, inverse and fixed-setting P1 scalar curvature are affine in the weight. The nonlinear part of Entry 707 can reside in the **selection of that weight from records**, the scale response and the extraction of horizons and observables. There is no superposition theorem for arbitrary solutions of the Einstein equations here.

## 2. What could fix Newton’s constant?

For a constant $A$, the eight-dimensional volume scales by $A^4$, the selected four-dimensional volume by $A^2$ and the scalar curvature by $A^{-1}$. The gravitational action uses the selected four-dimensional volume. Therefore its curvature term scales by $A$ before changing its coupling. A cosmological term instead scales by $A^2$ at fixed cosmological constant.

The foundational companion §5 and field guide §XLII.48 use the four-dimensional action in leaf units. Write its curvature coefficient as $\mathcal B$, with units of action. Then

$$
\mathcal B=\frac{c^3\ell^2}{16\pi G_N},
\qquad
\boxed{\frac{G_N(A)}{G_N(1)}=A\frac{\mathcal B(1)}{\mathcal B(A)}} .
$$

This equation becomes a prediction only once the action normalization has a law of its own.

| Quantity held fixed between reference leaves | $G_N(A)/G_N(1)$ | $\mathcal B(A)/\mathcal B(1)$ |
|---|---:|---:|
| Action coefficient $\mathcal B$ | $A$ | $1$ |
| Core mass $M_c$ in the static closure | $\sqrt A$ | $\sqrt A$ |
| Newton coupling $G_N$ | $1$ | $A$ |

The second row uses the earlier conditional closure $G_N=\pi c^2\ell/(2M_c)$. On that branch two useful checks follow by eliminating $\ell$. Use $M_{\mathrm{body}}$ for physical mass and $M=G_N M_{\mathrm{body}}/c^2$ for geometrized mass. In the charged dictionary, for $0<\alpha<\pi/2$,

$$
2\lambda-1=\frac{\pi}{\sin2\alpha}\frac{M_{\mathrm{body}}}{M_c}.
$$

In the separate spherical weak response benchmark,

$$
\frac{v_\infty^2}{c^2}=\frac{3G_N M_{\mathrm{body}}}{c^2\ell}
=\frac{3\pi}{2}\frac{M_{\mathrm{body}}}{M_c}.
$$

**Both lose the common scale.** They cannot determine $A$ separately at fixed mass share. A useful test would compare a second, independently normalized quantity such as $G_N m_{\mathrm{ref}}^2/(\hbar c)$ with a specified mass standard. If all lengths and standards rescale together the change can be a change of units.

The natural first interpretation lets the common inertial background set one $A$ per shared realization. Bodies may then have different $\lambda$ values. Assigning one $G_N$ per body inside the same action would require another theory. If $A$ varies over spacetime the curvature acquires derivatives of $A$. The constant-scale results do not apply pointwise to arbitrary such fields.

## 3. The two-channel object in the archive

In [Doubled-Leaf §9](Doubled-Leaf.md) the transported comparisons have cylinder coordinates $u_i+i v_i$ and normalized positive weights $w_i$. Their two-component records are

$$
z_i=(e^{-u_i/2},e^{u_i/2+i v_i})^T,\qquad
C=\sum_i w_i z_i z_i^\dagger.
$$

Let $L_\pm=\sum_iw_i e^{\pm u_i}$, $a=\sqrt{L_+L_-}$ and $b+i d=\sum_i w_i e^{iv_i}$. Use $b>0$. These letters here describe the record matrix. Balance its diagonals by the determinant-one matrix $D=\operatorname{diag}(e^{u_0/2},e^{-u_0/2})$ with $u_0=\tfrac12\log(L_+/L_-)$. Apply the real sum and difference basis $H=2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$. The result is

$$
W=\tfrac12 H D C D H^T
=\frac12\begin{pmatrix}a+b&i d\\-i d&a-b\end{pmatrix}.
$$

This is the same sum and difference transform used for the two null channels. Identifying the two copies of that transform requires a calibration. The matrix $W$ is positive semidefinite. The relative minus sign in the next line comes from testing against the **signed** reference pair.

$$
W_{11}\mathbb G_1-W_{22}\mathbb G_0
=b\,\mathbb G_\lambda,\qquad
\boxed{\lambda=\frac{a+b}{2b},\qquad \gamma=\frac{d}{b}.}
$$

The earlier least-compatible rule was to let the minimum of $a\cosh(u-u_0)-\varpi b$ just reach zero. It gives exactly $\varpi=a/b$. This independently explains why that ratio is worth testing. Transmitting the threshold to the local metric is a modeling prescription. Renormalizing the comparison before transmission has a different effect, as the archive emphasizes.

**Three pieces can now be read separately.** The trace $a$ counts the balanced radial contribution, the difference $b$ measures the shared in-phase part, and $d$ measures the oriented part a diagonal metric reading misses. Under $v_i\mapsto-v_i$ both diagonal entries stay fixed and $\gamma$ reverses sign. The reference defining the real and imaginary parts has to be retained. An arbitrary common rephasing without such a reference changes the reading.

### How much of the third piece is available?

$$
\boxed{4\lambda(\lambda-1)-\gamma^2
=\frac{\det C}{b^2}
=\frac{2}{b^2}\sum_{i<j}w_i w_j
[\cosh(u_i-u_j)-\cos(v_i-v_j)]\ge0 .}
$$

Expand $L_+L_- - |\sum_i w_i e^{iv_i}|^2$. The diagonal terms cancel. At the positive endpoint $\lambda=1$ no oriented channel is available in this model. Away from it the weight provides a bound, with equality for rank one. At $b=0$ this normalization fails. It would be a mistake to infer infinite physical mass.

If the weights have an unnormalized positive abundance $N_{\mathrm r}$, using the entire matrix for the metric sets $A=N_{\mathrm r}b$. A normalized comparison alone has discarded that abundance. One can instead transmit just the ratio and select $A$ by a global matching condition. For example a common scale for several bodies requires $N_{\mathrm r,i}b_i=A$ under the first prescription. This tests compatibility. A physical length still needs a calibrated abundance.

### A source-centered interpretation

At a charged body $Z=\alpha+i\eta$, let the mean phase be $v_Z=\arg\tan Z$ with $\cos v_Z>0$, and put $R_0=|b+i d|$. Then

$$
\gamma=\tan v_Z=\frac{\sinh2\eta}{\sin2\alpha},\qquad
2\lambda-1=\sqrt{1+\gamma^2}\frac{a}{R_0}.
$$

This follows directly from the real and imaginary parts of $\tan Z$. In this interpretation reversing $\gamma$ reverses the spin orientation relative to a reference, or requires a changed phase calibration. It cannot be invoked as a freely available second state of one fixed oriented source. The separate comparison model below allows the sign to belong to the surroundings. A microscopic theory must say which interpretation is intended.

## 4. Can inward conditioning pick either sign?

Take two equally admissible records at phase offsets $\pm v$ with radial coordinates $\pm u$, and allow the positive share to be $w=(1+z)/2$. Here the mean phase can move. The records refer to an internal comparison at fixed external geometry. There is no imposed recentering at a fixed source phase. Direct substitution gives

$$
a=\sqrt{1+(1-z^2)\sinh^2 u},\qquad b=\cos v,\qquad
\gamma=z\tan v,\qquad
\det C=(1-z^2)(\sinh^2 u+\sin^2 v).
$$

Thus the metric weight is even in $z$, while the oriented response is odd. At $u\ne0$ changing the strength of localization shifts the metric weight nonlinearly. At $u=0$ its value is wholly insensitive to $z$. This is a useful control.

The archived determinant cost plus mixing entropy, at equal external bias, becomes

$$
f(z)=E_b(1-z^2)(\sinh^2u+\sin^2v)
+\Theta[w\log w+(1-w)\log(1-w)].
$$

At a stationary point,

$$
z=\tanh(\Theta_c z/\Theta),\qquad
\Theta_c=2E_b(\sinh^2u+\sin^2v).
$$

The second derivative is $\Theta/(1-z^2)-\Theta_c$. Above the transition the symmetric solution is stable. Below it the two stable solutions $\pm z_*$ have identical scale and weight at equal abundance. An optional extension minimizes $N_{\mathrm r} f+\Theta N_{\mathrm r}[\log(N_{\mathrm r}/N_*)-1]-\mu N_{\mathrm r}$ over abundance as well. Then $N_{\mathrm r}=N_* e^{(\mu-f)/\Theta}$. This explicitly supplies a scale response, but the external normalization $N_*$ and chemical potential $\mu$ are new inputs. Normalized local statistics alone have no access to them.

**Example.** Set $u=0$, $\tan v=2\sqrt3$ and $\Theta/\Theta_c=(1/2)/\operatorname{atanh}(1/2)\simeq0.91024$. The two minima have $z_*=\pm1/2$, $\lambda=(1+\sqrt{13})/2$ and $\gamma=\pm\sqrt3$. We chose these offsets to test the cycle in §6. The stationary equations admit the two signs. They do not cause a localized system to jump between minima. A switching path or a fluctuation law is still required.


## 5. How three spatial directions could supply three flavor lines

Entries 351–353 ask that one direction of either kind give no preference among the three of the other. Entries 369, 685–687, 706 and 709 add a moving reality condition and a choice of the one spindle that shows through. The starting point in field guide §§XXXIV.2 and XXXV.4 already solves the discrete part.

### Which space carries both readings?

One local possibility starts with the two calibrated three-planes after the two scalar axes have been selected from the $(4,4)$ spotlight. Let $V$ be the first real comparison triad and $R$ identify the other triad with it. The pair can be read as

$$
(x,y)\longmapsto x+iR y\in V_{\mathbb C},\qquad
|x|^2-|y|^2=\operatorname{Re}[(x+iR y)^T(x+iR y)] .
$$

The positive comparison norm is $|x|^2+|y|^2$. Both norms are useful and their symmetry groups differ. This makes the ortho triple the imaginary directions of a particular calibrated **comparison space**. The full metric gives no unique choice of that calibration. Nor is there a global conjugation imposed on the deeper opening.

A second route in §XLII.179 uses the traceless two-by-two closing matrices. Their three Pauli coefficients form a complex triple. With the rotation action induced by conjugating the matrices, this is the spin-one carrier, also realized as the symmetric square of a doublet. Matching the two triples would require an intertwining map and its transport between centrades. No new generation multiplicity follows from the number of Pauli matrices alone.

Choose a relational orthonormal frame $e_0,e_1,e_2$. With $\omega=e^{2\pi i/3}$ put

$$
F_k=\frac1{\sqrt3}\sum_{j=0}^2\omega^{-jk}e_j,\qquad
|\langle e_j,F_k\rangle|^2=\tfrac13 .
$$

Retain the guide's ordering $(F_0,F_1,F_2)=(\tau,e,\mu)$ as labels. The body diagonal $F_0$ is real. $F_1,F_2$ are complex conjugates. Every individual direction is equally legible to all three of the other basis. Deleting a Cartesian component keeps $2/3$ of every flavor norm squared, with distinguishability reduced. No pair of real orthonormal triples works. Two rows of a real candidate would have dot product equal to a sum of three signed thirds, which cannot vanish.

In three complex dimensions, dephasing the first row and column of a mutually unbiased change of basis makes every other row a permutation of $(1,\omega,\omega^2)/\sqrt3$, since three unit phasors summing to zero form an equilateral triangle. This explains the Fourier matrix up to phases and ordering. It leaves the physical orientation, phases and the reconstruction of the spatial frame underdetermined. The abstract proof requires complex phases. Using the ortho triad to supply them is a candidate realization.

### Which transformations can move a spindle?

Let $K_0$ be componentwise conjugation. Write $C=\operatorname{diag}(1,\omega,\omega^{-1})$. The guide's conveyor sends $F_k$ to $F_{k-1}$ and $K_0 C K_0=C^{-1}$. They give the six permutations with the reflections represented antilinearly. Relative to the fixed complex bilinear form, $F_0^T F_0=1$ and $F_1^T F_1=F_2^T F_2=0$. A linear map obeying $U^T U=cI$ with $c\ne0$ preserves those null lines as a set of null directions. It cannot cycle all three.

This puts a boundary on a purely conformal explanation. A phase shift mixing the two copies of a triad can preserve the positive comparison norm while changing the real structure and the split bilinear form. It does not implement a conformal automorphism of the original fixed spotlight. A transported form $b_U(z,w)=b(U^{-1}z,U^{-1}w)$ goes along with the new reading.

### What should supply the moving axis?

A candidate is the projective line of the local ordinary–ortho comparison. The [spotlight construction](Spotlight-Holonomy.html#pair) assigns a plane to two real projective records. In the calibrated quaternion frame this gives an unoriented spatial axis $[n]$. Write $P=nn^T$ for its projector. Its sign ambiguity disappears. A change of centrade can carry this axis across a family of such comparisons. We assume a smooth common trivialization for the experiment. The initial choice of transverse frame and the availability of the path are inputs.

This distinction protects the internal meaning of flavor. The axis belongs to a comparison of records. Rotating every standard in the laboratory transforms $P$, the frame and the readout together and changes none of the overlaps. A literal identification of physical rotations with flavor transformations would force a rotation-invariant mass matrix on the vector triple to be a scalar and would lose the charged-lepton splitting.

## 6. A transport law and an exact return

Here is the new trial law. Differentiate in a common transported frame, with $s$ a parameter along the localization history.

$$
\boxed{\frac{d\psi}{ds}=i\gamma(s)\frac{dP}{ds}\psi .}
$$

It preserves norm and determinant of the transport because $\dot P$ is symmetric traceless. On real and imaginary components it reads $\dot x=-\gamma\dot P\,y$, $\dot y=\gamma\dot P\,x$ in calibrated coordinates. This is where the ortho comparison intervenes. Dropping that part removes the proposed motion. In moving frames both derivatives are covariant with respect to the transported frame. A passive coordinate change alone cannot cause a shift.

There is a limited uniqueness argument. Require locality along the path, linearity in $\dot P$, covariance under real orthogonal changes of the comparison frame, independence of the sign of $n$ and unitarity. At $P=e_1e_1^T$ an allowed tangent has only the off-diagonal blocks linking the axis and its two-dimensional complement. The stabilizer acts by all orthogonal transformations of the complement. An equivariant linear generator therefore has the same two blocks, with coefficients tied by anti-Hermiticity. Its two real possibilities are $[\dot P,P]$ and $i\dot P$. The first transports by a real rotation. We take out that real transport in the calibration and test the second alone. We further choose its coefficient to be the normalized odd part $d/b$ of the matrix in §3. Symmetry allows an arbitrary odd function and a conversion factor. None has been measured.

One variational implementation minimizes $\int\|\dot\psi-i\gamma\dot P\psi\|^2 ds$ at fixed initial data and free endpoint. The unique zero-cost solution is the displayed law. This states a transport principle. It does not derive the coefficient from the gravitational or gauge action.

### Carry the axis out and back

In the $(e_1,e_2)$ plane take $n(\theta)=\cos\theta\,e_1+\sin\theta\,e_2$. The spectator is $e_0$. Carry $[n]$ from zero to $L$ with coefficient $g$, then from $L$ to zero with coefficient $-g$. Restore the first sign while the axis is held. Only motion of $P$ contributes. Keeping the sign unchanged on the reverse leg gives exactly the identity.

Write $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $Z=\operatorname{diag}(1,-1)$ on the moving plane. The outward propagator is $e^{LJ}e^{L(-J+i g X)}$ since the derivative of the projector in the rotating frame is $X$. The combined return is

$$
U_{\mathrm{pair}}=e^{L(J+i g X)}e^{L(-J+i g X)}
=aI+i bX-i d Z ,
$$

where, temporarily using $a,b,d$ for matrix coefficients and writing $r=\sqrt{1+g^2}$,

$$
a=1-\frac{2g^2}{r^2}\sin^2(rL),\qquad
b=\frac{g}{r}\sin(2rL),\qquad
d=\frac{2g}{r^2}\sin^2(rL).
$$

The derivation uses $JX=-Z=-XJ$ and $(\pm J+i g X)^2=-r^2 I$. The complex terms survive even though the axis retraces the same real arc.

### Demand that all three Cartesian lines return

For nonzero $g$ this needs $\sin(2rL)=0$. Even multiples of $\pi$ in $2rL$ give the identity. The shortest nontrivial solution for this path family gives

$$
L=\frac{\pi}{2\sqrt{1+g^2}},\qquad
U_\Phi=\operatorname{diag}(1,e^{-i\Phi},e^{i\Phi}),
\qquad \Phi=2\arctan g .
$$

It preserves all three Cartesian lines and keeps the two bases mutually unbiased at the endpoint. The intermediate states need not keep this property relative to the original fixed reference. We can now compute the full table of comparisons,

$$
\boxed{|\langle F_j,U_\Phi F_k\rangle|^2
=\frac{[1+2\cos(2\pi(j-k)/3-\Phi)]^2}{9}.}
$$

To remove the input component altogether one needs $1+2\cos\Phi=0$. The two orientations then give the two exact cycles. For $g>0$,

$$
\boxed{g=\sqrt3,\qquad L=\pi/4,\qquad U_\Phi=C^{-1},\qquad F_k\mapsto F_{k+1}.}
$$

A $45^\circ$ excursion in the relative axis thus generates the archive's $120^\circ$ operation with the opposite sign convention for the direction of travel. The equality to the P1 radial quarter turn is numerical. $L$ is a length on the space of comparison axes. The radial coordinate $\sigma$ is independently specified.

### Moving the real spindle is a weaker condition

Define the returned conjugation $K_\Phi=U_\Phi K_0 U_\Phi^{-1}=U_{2\Phi}K_0$. When $2\Phi=2\pi j/3$ it sends $F_k$ to $F_{j-k}$. Exactly one of the three lines is fixed and the other two are exchanged. Already $\Phi=\pi/3$ changes which line is real. The transported state need not land on a single old line.

| Oriented phase | Shortest leg | Fixed old line under the new conjugation | Weights of transported $F_0$ in $(F_0,F_1,F_2)$ |
|---|---:|---|---|
| $0^\circ$ with no motion | $0^\circ$ | $F_0$ | $(1,0,0)$ |
| $60^\circ$ | $45\sqrt{3}\,{}^\circ$ | $F_2$ | $(4/9,4/9,1/9)$ |
| $120^\circ$ | $45^\circ$ | $F_1$ | $(0,1,0)$ |
| $-120^\circ$ | $45^\circ$ | $F_2$ | $(0,0,1)$ |

The angle control uses $\phi=\arctan g$. With a matched leg and a sign change, the return phase is $\Phi=2\phi$. The chart follows a state that starts on $F_0$. The labels on the other vertices refer to the original detector basis.

<!--SPINDLE_DEMO-->

### How much metric weight is necessary?

In the chosen calibration $|g|\le 2\sqrt{\lambda(\lambda-1)}$. A single exact cycle in this family therefore requires $\lambda\ge3/2$. Equality requires a rank-one record matrix. At the same $\lambda$ a matrix with $d=0$ gives no shift at all. Repeating $N$ matched returns with $g=\tan(\pi/(3N))$ also produces the cycle. The one-return bound is not universal.

If we additionally impose the source-centered identification, the positive cycle requires $\sinh(2\eta)=\sqrt3\sin(2\alpha)$. This restricts the proposed matching. No lepton spin or electric charge has been assigned.


## 7. How much can the transport reach?

### Holding one sign leaves a real geometry

Set $\phi=\arctan\gamma$ and $S_\gamma(P)=\exp(i\phi P)$. For constant $\gamma$, along any path from $P_i$ to $P_f$,

$$
S_\gamma(P_f)^\dagger U S_\gamma(P_i)\in SO(3).
$$

In a real moving frame with the axis in the first slot, let $\Omega$ be its antisymmetric angular velocity. The generator becomes $-\Omega+i\gamma[\Omega,P_i]$. Conjugating by the diagonal phase $S_\gamma(P_i)$ makes it real antisymmetric. Each velocity coupling the axis to the transverse plane is multiplied by $\sqrt{1+\gamma^2}$, and the transverse rotation is unchanged. Thus closed paths at a fixed nonzero strength preserve a single conjugated real structure.

In fact the connected group of returns with unrestricted axis paths at this strength is that whole conjugate of $SO(3)$. Infinitesimal loops give a nonzero multiple of $[dP_1,dP_2]$ for two independent tangent directions. In the real gauge this is a rotation about the starting axis. Carry an infinitesimal loop back from a nearby point a distance $\epsilon$ along a great circle. Its rotation axis in that gauge is displaced by $\sqrt{1+\gamma^2}\epsilon$, as follows from the rotating-frame calculation. The two independent axes and their commutator span the three rotations. At $\gamma=0$ the connection is flat.

### Allowing the other sign changes the group

Suppose both orientations can be used while a reference is kept between them. At one base projector, the two rotation algebras are conjugated by opposite diagonal phases. For a finite nonzero $g$ their sums and differences yield the three real rotation generators and two imaginary symmetric off-diagonal generators involving the preferred axis. Commutators give the remaining imaginary symmetric off-diagonal direction and both traceless imaginary diagonal directions. The total is

$$
\mathfrak{so}(3)\ \oplus\ i\,\mathrm{Sym}_0(3,\mathbb R)=\mathfrak{su}(3)
$$

as real vector spaces. The connected group generated by those loops is therefore $SU(3)$ under the stated controls. This is a family of allowed internal comparisons. It is distinct from a dynamical color gauge field. The discrete three-cycle sits inside a much larger continuous set. An unrestricted set of reachable comparisons explains why a cycle is possible and leaves its selection open.

### A control that cancels the entire effect

Suppose the sign reversal is purely a change of description, with **everything** conjugated at both switches. If the outward transport is $V$, the reverse leg with the other sign gives $\bar V^{-1}$. The whole operation is then $K_0\bar V^{-1}K_0 V=I$. The cycle of §6 specifically requires a retained internal comparison across the switch. It cannot follow from the metric reflection alone.

This matters for the gravity link. Under the source reflection, $\tan Z\mapsto-\overline{\tan Z}$. Reflecting the record phases as $v_i\mapsto\pi-v_i$ gives $(a,b,d)\mapsto(a,-b,d)$. Thus $\lambda\mapsto1-\lambda$ and $\gamma\mapsto-\gamma$. The normalized weight formula extends to $b<0$ on that second chart, with the orientation of the signed contraction reversed to keep positive scale, $A=N_{\mathrm r}|b|$. By contrast, the two stable comparison branches of §4 use $d\mapsto-d$ and leave $b$ positive. They reverse $\gamma$ at the **same** weight. Which datum the physical reference retains distinguishes the two experiments.

## 8. Are the two endpoints extremal bodies?

Entry 707 suggested two ideal extremal modes. The affine endpoints are useful references, but the horizon test rules out this literal assignment in general.

For the earlier near-cap profile $P=\sin\sigma\cos\sigma$ the ordinary radial function at $\lambda=1$ is $\sinh^2\eta+\sin^2(\sigma-\alpha)$. Rotation immediately lifts its zero. For the analytic P1 profile put $x=\sin\sigma$, $t=\sin^2\alpha$, $j=\sinh^2\eta$. Then

$$
V=j+t+(1-2t)x^2-2(2\lambda-1)\sqrt{t(1-t)}\,x(1-2x^2).
$$

For $0<t<1$ at $\lambda=1$, the first three terms are $j+x^2(1-t)+t(1-x^2)$. The two terms after $j$ sum to at least $2\sqrt{t(1-t)}\,x\sqrt{1-x^2}$. For $0<x<1/\sqrt2$, $\sqrt{1-x^2}>1-2x^2$. Beyond that the last term in $V$ adds a nonnegative contribution. The result is strictly positive everywhere on the charged interval. This also holds for convex combinations between $\lambda=1/2$ and $1$.

### The actual analytic threshold

For $a_0=j+t$, $b_0=1-2t$, the least positive contrast giving a double root is

$$
\varpi_*=\min_{0<x<1/\sqrt2}
\frac{a_0+b_0x^2}{2\sqrt{t(1-t)}x(1-2x^2)},
\qquad\lambda_*=\frac{1+\varpi_*}{2}.
$$

The derivative has the sign of $2b_0 u^2+(6a_0+b_0)u-a_0$ for $u=x^2$. It goes from negative to positive once in $(0,1/2)$. The minimizing value is

$$
u_*=\frac{2a_0}{6a_0+b_0+\sqrt{(6a_0+b_0)^2+8a_0 b_0}}.
$$

For $t=1/4$ and $j=0.05$ the threshold weight is about $1.28926$. A second example tests the proposed link to flavor. Impose $t=1/4$ and the source-centered $g=\sqrt3$. Then $j=(\sqrt{13}/2-1)/2$ and the analytic double root requires $\lambda_*\simeq2.04577$. The least allowed comparison weight of $1.5$ would be insufficient. In the two-record example with common center phase and radial offsets $\pm u$, the threshold is reached at $u\simeq1.00228$ because $\varpi=2\cosh u$. This tests the existence of a repeated radial zero, with no additional claim about global horizon regularity.

The threshold in the earlier cylinder comparison belongs to a different radial profile. Using its weight in P1 requires the separate root calculation above. A model that really starts from two extremal objects must specify which source parameters change along with the profiles and how they are transported into a common chart.

## 9. What this says about the leptons

The [earlier mass construction](Flavor-768.html#operators) uses the shift $T e_j=e_{j+1}$ and $X=I+hT+\bar hT^\dagger$. Its eigenvectors are the $F_k$. The leading operator is $M=m_* X^\dagger X$. With the present conventions,

$$
U_{2\pi/3} T U_{2\pi/3}^\dagger=\omega^{-1}T .
$$

Thus a spindle change shifts the phase of $h$ by $-2\pi/3$ in the operator and cycles its eigenspaces. All three eigenvalues as an unordered set and every spectral invariant stay fixed. If the mass operator and detector travel together, the apparent reassignment disappears from the measured probabilities. With an independently retained detector the overlap table becomes meaningful. Unequal masses do not make a physical electron freely convertible to a muon. Energy, interactions and a spacetime evolution law would have to be supplied.

The comparison also quantifies small perturbations. On the matched family write $\Phi=2\pi/3+\epsilon$. The target channel keeps $1-2\epsilon^2/3+O(\epsilon^4)$, and each other channel receives $\epsilon^2/3+O(\epsilon^3)$. These numbers describe geometric overlaps. The calculation supplies neither the small phase $2/9$ nor the Koide magnitude nor an observed neutrino mixing matrix.

### What the opening still has to decide

| Question | Current answer |
|---|---|
| Why do both triples have three components? | A paired triad supplies one three-complex-dimensional carrier, if the internal identification is admitted. The dimension of the underlying spatial realization is an input. |
| Why does one direction fail to choose the other? | Its squared overlaps are exactly $1/3$ at every matched endpoint. The full frame and phase data are needed for reconstruction. |
| Can an ordinary rotation do the job? | The fixed bilinear null test forbids the three-cycle. The proposed paired transport changes the real structure. |
| What part might be nonlocal? | The axis and its comparison sign can depend on records from other centrades. The path calculation specifies no superluminal transport or literal radial fall in spacetime. |
| What can be discarded? | A common scale drops out of the normalized weight and phase. An orientation sign can be invisible to the metric and decisive in a retained comparison. |
| What could disprove this implementation? | If all allowed hops co-conjugate the retained standards, the proposed return is trivial. If the only permitted closing is one fixed real gauge, the eight-generator result is inaccessible. |

My preferred next calculation is to find which comparisons remain fixed under an actual change of the body–background calibration. Starting from a specified record ensemble, derive the odd transport coefficient and allowed axis path independently. Then test whether the vanishing of the initial channel, the full return of the Cartesian lines and the mass spectrum follow together. Exact cycling at a hand-chosen angle is an existence check.

### Archive trail and reproducibility

* Entries 351–353, 369, 621, 685–687, 691, 706–709, 728, 767–768 and 782. Entry 707 contains the nonlinear superposition proposal. Entry 709 explicitly asks how resolving a real background might select a spindle.
* Field guide §§XXXIV.2, .8, .17, XXXV.4, XXXVII.12, XLII.48, .178–179. Foundational companion §5. The guide already contains the Fourier complement, the three conjugations, the fixed-space obstruction and the warning about laboratory rotations. [Doubled-Leaf §9](Doubled-Leaf.md) contains the balanced record matrix and two-branch free energy.
* Mathematical background includes [Brierley, Weigert and Bengtsson on mutually unbiased bases](https://arxiv.org/abs/0907.4097) and [Clarke and Santoro on holonomy, §3.4](https://arxiv.org/abs/1206.3170). The localization model is a proposed application.
* Run [spindles_782.py](checks/spindles_782.py) with Python, NumPy and SciPy. It checks both metric chambers, reference reflections, record matrices, threshold minima, direct transport integration, real gauges, mirror operations and Lie algebra ranks. [coupling.py](checks/coupling.py) verifies the normalized tensor weights symbolically.


# Matter in L, gravity on the quotient

**Cubic foundation v0.9.** For a worked local example of an even spin bilinear producing a signed dipole response see [spin and the gravitational source](Spin-at-a-Node.html#gravity).

*Projective Gravity · 18 December 2026 · A conditional construction and a local response test*

A material record can compare three directions in the full spotlight. Gravity can respond to the part of the comparison that changes when you strain the selected four-dimensional metric. The two measurements can be made in the same variational theory.

**The most direct result** is a pair of cubic readings. Each reads zero in the reference state. Under a perturbation, subtract their first responses and every fixed-metric change of cubic orientation cancels. A metric variation survives. Ten such differences recover all ten components of a local base metric perturbation under a specified lift. [Try one pair](#record-lab).

[Read Law I(a–c)](#law) · [Try joint conditioning](#joint-lab) · [Extract the base](#base) · [Write the matter action](#matter) · [Vary both sides](#variation) · [See the cancellation](#pair) · [Use the signed parameter](#sign)

| Status | What is being used |
|---|---|
| Canonical P1 input | The local normalized cubic, its matrix coframe, and Law I on a selected projective base. |
| Additional data | A localization, admissible source constraints, a rule for matching representatives and a class of allowed variations. |
| Derived here | A four-plane projector, a quotient test, a source variation and an explicit response matrix of rank 30. |
| Trial matter dynamics | A material action comparing measured cubic values to preferred readings. The record choices and couplings are model inputs. |

**Localization test** · [Which frame do the thirty records favor after the twenty orientations adjust?](Selecting-Pi.html#action)

**Collective extension** · [Collective selection stress](Projective-Sources.html#variation) · [A varying quotient](Ernst-Bridge.html#descent) · [A charged-clock example](Projective-Sources.html#action).

## 1. The two maps we need

Let $\mathcal X$ be an eight-real-dimensional spotlight. A point can describe a joint comparison between a body and its background. We need no interpretation of all eight coordinates as positions in a common physical spacetime. The worked example still assumes a smooth space of such comparisons. It is one local model of the opening, with no claim about the dimension of the full Aethus.

In leaf units use the [P1 coframe](Inside-the-Cubic.html#start) $L:T\mathcal X\to\mathcal J_0$ where $\mathcal J_0$ consists of traceless $3\times3$ matrices self-adjoint for the anti-diagonal Hermitian form $J$ of signature $(2,1)$. It is a real vector space. Define

$$
B(X,Y)=\tfrac12\operatorname{tr}(XY),\qquad
G=L^*B,\qquad D(v)=\det L(v)=C(v,v,v).
$$

The normalized cubic recovers $G$ by the [Hessian construction](Inside-the-Cubic.html#recovery). Its frame orbit has 56 local parameters, comprising 36 for $G$ and 20 more at fixed $G$. In an orthonormal frame the latter are locally described by the 28 infinitesimal split rotations modulo the eight conjugations preserving the cubic. This count precedes any equations, gauge fixing of spacetime coordinates or restrictions from the chosen localization.

Call the conditioning data $\mathcal S$. The geometric operation we seek is

$$
\mathcal E_{\mathcal S}(L)=(\mathcal B_{\mathcal S},g).
$$

This map produces a space of events and a metric on it. A second operation tells us how to vary the upstream variables when that metric varies. Its adjoint tells us how a matter response contributes to gravity. These operations have different domains.

For compactly supported variations, or with the appropriate boundary action, the proposal is

$$
\boxed{
I=I_{\mathrm{m}}[L,\Psi,\mathcal S]+I_{\mathrm{sel}}[L,\Psi,\mathcal S]
+\frac{1}{16\pi G_N}\int_{\mathcal B_{\mathcal S}}
(R[g]-2\Lambda)\,dV_g,\quad
(\mathcal B_{\mathcal S},g)=\mathcal E_{\mathcal S}(L).
}
$$

The optional selection term can contain constraints or an independently supplied stationary comparison. Set it to zero for a fixed conditioning and the material example below. This uses one Einstein–Hilbert term. One could choose a different gravity functional. The cubic identity alone does not select the Einstein–Hilbert law.

### Why a local cubic cannot choose its own spacetime uniquely

A pointwise rule that uses only the normalized cubic and no marked directions must be invariant under its stabilizer. In particular a selected tangent four-plane would have to be invariant under all $SU(2,1)$ conjugations. Multiplication by $i$ identifies $\mathcal J_0$ with $\mathfrak{su}(2,1)$ in its adjoint action. Such an invariant plane would give an ideal. Complexifying would give a proper nonzero ideal of the simple algebra $\mathfrak{sl}_3(\mathbb C)$. Thus no such pointwise four-plane exists. Compatible local tensors can also be placed on different global quotients. A field with derivatives, matter records or boundary conditions may break the local symmetry. This is a precise role for localization.

## 2. Getting four directions out of the matrix

Start in the ordinary P1 chamber. Use the baseline coframe, with $J$ interchanging the first and third indices. Write

$$
X=L(v)=\begin{pmatrix}
 a+ib&z&d\\ w&-2a&\bar z\\ f&\bar w&a-ib
\end{pmatrix},
\quad
\begin{aligned}
a&=p/\sqrt3,& b&=q,\\
d&=m+n,& f&=m-n,\\
w&=\kappa+i\tilde\kappa,&z&=\rho-i\tilde\rho .
\end{aligned}
$$

The chosen matrix conjugation has a five-dimensional real fixed space of signature $(3,2)$. In fact, $B(X,X)=3a^2+df+2zw$ there. To select the ordinary row, remove one negative direction,

$$
N=E_{13}-E_{31},\qquad B(N,N)=-1,\qquad
X_R=\tfrac12(X+\bar X).
$$

Here $E_{ij}$ has a single unit entry. Orthogonal projection gives

$$
\boxed{
\Pi X=X_R+B(N,X_R)N
=\begin{pmatrix} a&\rho&m\\\kappa&-2a&\rho\\m&\kappa&a\end{pmatrix}.}
$$

It is idempotent and self-adjoint for $B$. The removed part has the complementary signature. In particular

$$
B(\Pi X,\Pi X)=2\kappa\rho+p^2+m^2,\qquad
B((1-\Pi)X,(1-\Pi)X)=2\tilde\kappa\tilde\rho-q^2-n^2 .
$$

A sign choice for $N$ makes no difference. The operation on tangent directions is $P=L^{-1}\Pi L$. This derives a projector in a marked frame. Applying componentwise conjugation again after an arbitrary complex change of frame would silently change the physical choice. Transport the conjugation and $N$ together with the matrices.

### Can material records supply those marks?

The [difference of the dual modes](Inside-the-Cubic.html#weight) singles out the null line $[Z]=[e_1]$ wherever the contrast is active. It leaves a phase freedom. For instance $\operatorname{diag}(1,e^{i\theta},1)$ preserves $J$, the marked line and the form of the shear, while changing which entries are real. The line by itself is insufficient.

Here is one possible remedy. Supply **one further matrix reading** $Y=L(u)$ with three distinct real eigenvalues and require that $Z,YZ,Y^2 Z$ be a complex basis. Take these as the real axes of a conjugation $K$ on the three-channel space. Their Hermitian Gram entries are $Z^\dagger JY^{i+j} Z$, which are real by self-adjointness. Hence $K$ is antiunitary for $J$. It induces $X\mapsto KXK^{-1}$ on matrices. Rescaling $Z$ by a complex scalar leaves this induced operation unchanged.

Exactly one eigenline of $Y$ is negative. Let $P_-$ be its $J$-orthogonal projector and let $W=(I-2P_-)Z$. This reflection reverses the negative component. Then $W$ is null and $c=Z^\dagger JW>0$. In fact $c$ is twice the absolute squared negative component in an orthonormal eigenbasis. The two real null lifts give the required unit negative matrix,

$$
N=\frac{ZZ^\dagger J-WW^\dagger J}{c}.
$$

Both rank-one terms square to zero and their cross trace is $c^2$, so $B(N,N)=-1$. Their difference is real for $K$. This produces the projector without assigning four coordinate names in advance.

For a concrete check use $Z=e_1$ and

$$
Y=\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}.
$$

The three vectors are $e_1,e_2,e_1+e_3$. The negative eigenline is spanned by $e_1-e_3$, so $W=e_3$. The exact P1 projector follows. This example is an additional record whose stationary selection is open. An arrow confined to the old diagonalizable mass screen fails the cyclic basis test here because its iterates on $e_1$ miss $e_2$. At a vanishing contrast one needs a continued or independently chosen reference. Transport or exchange of the whole apparatus must carry these choices along.

## 3. Getting the gravity base itself

A plane at a point does not decide which two events are identical. Here is an extraction defined on the regular configurations satisfying the following tests.

1. Use the source map $s:\mathcal X\to\mathbb R^2$ and a regular value $s_0$. Include the six-dimensional level set by $i:\Sigma=s^{-1}(s_0)\hookrightarrow\mathcal X$.
2. On $\Sigma$ form the tensor $H=i^*L^*\Pi^*B$. Equivalently $H(u,v)=G(Pu,Pv)$ on tangent vectors of the level set. Require rank four and Lorentzian transverse signature.
3. Identify the connected leaves of $\ker H$. Require a smooth quotient $q:\Sigma\to\mathcal R$, with those leaves as fibers, and $\mathcal L_VH=0$ for each vertical field $V$. This last condition says that moving within a copy cannot change the ruler. A smooth kernel distribution with this invariance is involutive, since contraction of $H$ with $[V,W]$ vanishes for vertical $V,W$. Global regularity of the quotient still needs checking.
4. Define $q^*h=H$. The previous conditions make $h$ well-defined. Apply [Law I(a)](Foundations-P1.html#law). Use its free partner involution $A$ on the selected representation, checking $A^*h=h$. Write $\pi:\mathcal R\to\mathcal B=\mathcal R/\langle A\rangle$. Then $\pi^*g=h$.

In short, with $p=\pi\circ q$,

$$
\boxed{\mathcal B=(\Sigma/\ker H)/\langle A\rangle,\qquad
p^*g=H.}
$$

The expression $\Sigma/\ker H$ means the leaf quotient just described. To evaluate $g$ on two base vectors, choose any lifts at any representative and insert them in $H$. Kernel, invariance and partner symmetry remove the three choices. This also proves uniqueness by surjectivity. The algebra of smooth scalar readings downstairs is exactly the basic functions on $\Sigma$ whose descended functions on $\mathcal R$ are $A$-even.

Under the complex-line realization of Law I the last point map is $x\mapsto[Z_{\mathrm{leaf}}(q(x))]$, with $Z_{\mathrm{leaf}}\cdot Z_{\mathrm{leaf}}=\ell^2$. Its two representatives differ by sign. The line in the auxiliary $\mathbb C^{2,1}$ of §2 and this normalized event line in $\mathbb C^4$ have different roles and dimensions. On the interacting paired exterior the partner map implements the last step. A global normalized event embedding derived from $L$ remains open.

### Recovering the rotating P1 metric explicitly

Take $s=(\alpha,\eta)$, $s_0=(\alpha_0,\eta_0)$ and the ordinary chamber $U>0$. Let $S=\sin^2\sigma+\sinh^2y$, $U=\sinh^2\eta_0-\sinh^2y$ and $k=d\tau+\sinh^2 y\,d\varphi$. Use

$$
\kappa=k/\sqrt S,\quad \rho=\sqrt S\,d\sigma-V\kappa/2,\quad
p_{\mathrm{pol}}=\sqrt{S/U}\,dy,\quad m=\sqrt{SU}(d\varphi-k/S).
$$

Here $p_{\mathrm{pol}}$ is the polar coframe entry called $p$ in §2. Restoring the length, the projected interval is

$$
\boxed{
\ell^2\left[2k\,d\sigma-\frac VS k^2+
 S\left(\frac{dy^2}{U}+U(d\varphi-k/S)^2\right)\right],
}
$$

$$
V=\sin^2\sigma+\sinh^2\eta_0+
\sin^2\alpha_0\cos2\sigma-2(M/\ell)P(\sigma).
$$

The kernel on the level set is exactly the two complementary translations $\partial_{\tilde\tau},\partial_{\tilde\varphi}$ on regular charts. All coefficients are independent of their parameters. The projected tensor is used here because the raw six-dimensional restriction still has a vertical block. The ordinary metric has nonzero determinant in regular advanced coordinates, including a regular radial root. No inverse of the vertical block is needed.

After conditioning, in the [circular exterior charts](Doubled-Leaf-Metric.html#leaf) the partnered coordinates are $(t_c,\pi-\sigma,\pi-\theta,\varphi_c+\pi)$ for $(t_c,\sigma,\theta,\varphi_c)$. The even radial profile ensures metric descent on paired regular patches. Exchange the complete prescription in the other chamber. This calculation makes no assertion at the chamber boundary $U=0$. The curvature entering the action is computed from the four-dimensional descended metric.

### What changes off the reference solution?

For a fixed localization one may retain a horizontal lifting rule in $T\mathcal X$, use its pullback of $G$, and hold that rule fixed when testing changes of cubic orientation. In matrix language the internal projector is then transported as $\Pi=LPL^{-1}$. This is the convention in the worked matter model. If the marks are recalculated from varying records instead, the selected plane, the kernel and possibly the domain can move. Their variations must then be included. No rank count at a fixed localization automatically applies to that second problem.

## 4. Matter can live on comparisons

The matter functional can be defined before extracting the gravity base. For example, let $\Omega$ denote a set of admissible records with a measure $d\mu$ and a specified comparison rule. In a continuous spotlight a record can supply a point and several material directions. In a discrete model it can specify related readings in different frames with a transport map between them. A general template is

$$
I_{\mathrm{m}}=\int_\Omega d\mu(\omega)\,
\mathcal L\big(\Psi_\omega,\mathcal D\Psi_\omega,
 B(X_i,X_j),\,C(v_i,v_j,v_k),\,\ldots\big),
\qquad X_i=L(v_i).
$$

Here $\mathcal D$ is whatever transport or differentiation the chosen matter dynamics specifies. On a graph the integral can be a weighted sum. A factor connecting different points must say how their variables are compared. A discrete action alone gives no smooth quotient or Einstein equation. Those require the regularity in §3. The [earlier paired gauge action](Bi-EM-Action.html#action) can be retained with its row, gauge and scalar data. The following minimal model isolates the orientation dependence that the interval alone misses.

### An explicit covariant material action

Choose eight scalar material labels $\Phi^I$ with locally invertible differential and constant material vectors $b_A$ for the records. Define

$$
v_A=(d\Phi)^{-1}b_A,\qquad
d_A=D(v_A),\qquad e_A=d_A-r_A,\qquad
U_{\mathrm{m}}=\tfrac12\sum_A k_A e_A^2 .
$$

The $r_A$ are preferred cubic readings and $k_A>0$ are weights. Use dimensionless readings and absorb units in $k_A$. A compact domain, finite conditional measure or finite density per cell is necessary for extensive actions. With fields on the full spotlight one particularly small action is

$$
\boxed{ I_{\mathrm{m}}[L,\Phi]=-\int_{\mathcal X} U_{\mathrm{m}}\,dV_{G(L)}. }
$$

Each $v_A$ is a comparison direction relative to the labels, so the Lagrangian already contains their first derivatives. It does not require the four-dimensional spacetime as an input. It does require material standards. If every probe is transported along with the coframe so all readings stay fixed, the orientation becomes unobservable. A term built solely from fully contracted copies of a single calibrated $G,C$ with no derivatives or external standards is constant along the frame orbit.

Under a variation of the material labels at fixed $L$, $\delta v_A=-(d\Phi)^{-1}d(\delta\Phi)v_A$. For constant targets and weights the label equations are

$$
\partial_i\left[
\sqrt{|\det G|}\sum_A k_Ae_A\,
(d_vD)_{v_A,j}\,((d\Phi)^{-1})^j{}_I\,v_A^i
\right]=0 .
$$

This is an example of a material constitutive law. The number eight here labels a local material chart. No additional propagation or stability claim follows from this action on a space of split signature. In particular the action does not supply a conventional one-time initial-value prescription or the observed particle spectrum.

### An even smaller test on a single history

A path of comparisons $\gamma(s)$ with positive lapse $e(s)$ and velocity $v=\dot\gamma/e$ admits the reparametrization-invariant probe

$$
I_{\mathrm{path}}=\int ds\,e\left[\tfrac12 Q(v)-\tfrac12 m_0^2+\beta D(v)\right],
\qquad Q(v)=G(v,v).
$$

Its momentum and lapse equation are

$$
p_i=G_{ij}v^j+3\beta C_{ijk}v^j v^k,\qquad
Q+m_0^2+4\beta D=0 .
$$

The path equation is $\dot p_i=e\,\partial_i(Q/2+\beta D)$ at fixed velocity on the right. A direction with $Q=D=0$ can therefore satisfy the massless constraint and still have a cubic contribution to momentum. The two zeroes alone are not a path solution. This signed cubic interaction also distinguishes reversing the path. Its use would be a physical choice.

## 5. How the matter variation reaches gravity

The value of a metric on a single conditioned slice does not specify how matter elsewhere responds to varying it. For instance if a smooth bulk coframe were freely variable at every source label, the variation of an Einstein action on just one level set would be supported on that set. A smooth bulk stress cannot generically balance a delta distribution. Integrating the stress over every label by fiat would change the equations.

### A precise variational rule

Use a fixed regular quotient sector with a fixed identification of nearby bases. Let $F$ stand for the admissible upstream fields, including all changing selection data, and let $E(F)=g$ be the metric part of the extraction. Let $J_E=dE_F$ be its linearization. To obtain the full Einstein equation require that arbitrary compactly supported symmetric metric variations have allowed lifts. Choose a right inverse $K$ with $J_E K=1$. The equations split into

$$
\begin{aligned}
\delta I_{\mathrm{up}}[\delta F]&=0\qquad (\delta F\in\ker J_E),\\
\tfrac12\int_{\mathcal B}dV_g\,T_{\mathrm{eff}}^{\mu\nu}\delta g_{\mu\nu}
&=\delta I_{\mathrm{up}}[K\,\delta g],\qquad
I_{\mathrm{up}}=I_{\mathrm{m}}+I_{\mathrm{sel}}.
\end{aligned}
$$

Any two right inverses for the **same allowed variations** differ by a kernel variation. Once the first equation holds, the source is independent of that choice. Changing the allowed class of upstream configurations is a change of model.

Using the [Einstein–Hilbert variation](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html) with the covariant metric varied gives

$$
\boxed{ \operatorname{Ein}(g)_{\mu\nu}+\Lambda g_{\mu\nu}
=8\pi G_N T^{\mathrm{eff}}_{\mu\nu}. }
$$

Equivalently the upstream equation is $\delta I_{\mathrm{up}}+J_E^*(\delta I_{\mathrm{EH}})=0$ as an equality of variational covectors. The inverse above is only needed to display its base and kernel parts separately. If one varies just $\lambda$ in a stationary ansatz, the permitted changes span at most one pointwise direction. One gets a contraction of the equation. Ten independent metric components have to be varied before specializing to the P1 solution.

### One explicit smooth lift, retaining all source labels

Here is a local realization in which the gravity term sees the selected source and the matter term can see the entire paired chart. Work over a small paired patch of the base. Identify the horizontal coordinates of nearby source labels $z$ using specified material maps. Include the two complementary translations in $z$. Use a block metric with fixed complementary block $b_z$. On each sheet $s$ choose

$$
h_{s,z}=\pi_s^*g+\Delta_{s,z},\qquad
\Delta_{s,z_0}=0 .
$$

Here $\pi_s$ is the local map from that representation patch to the base. The vanishing applies along all translation copies of the selected angles. The tensors $\Delta$ specify relative responses. For example choose the differences of the explicit P1 horizontal blocks at the two source settings, using the same advanced coordinates and a fixed reference configuration. This reproduces the full reference solution and defines how nearby common strains are shared. Both sheets have to match on the selected source. Changes in other labels need no common antipodal symmetry. For a concrete variational model keep these offsets fixed in material coordinates. One may instead give them a finite set of independently varied coefficients and impose those extra equations. Arbitrarily many unrestricted functions vanishing only at a single source reintroduce the support problem.

At fixed offsets, every nearby four-metric has a lift. For $G=h_{s,z}\oplus b_z$, use the infinitesimal coframe change

$$
\delta L=\tfrac12 L\circ (G^{-1}\delta G),\qquad
\delta G=(\pi_s^*\delta g)\oplus0 .
$$

Indeed $B(\delta L\,u,Lv)+B(Lu,\delta L\,v)=\delta G(u,v)$. All fixed-metric orientations are also allowed at each label. This uses no independent eight-dimensional Einstein equation. A metric variation can be lifted in many ways. In particular one can use a different infinitesimal frame rotation when varying $g$. The kernel equations account for it.

For the action in §4 let $u_A$ be the horizontal part of $v_A$, and $\xi_A^\mu=h^{\mu\nu}\partial d_A/\partial v_A^\nu$ use the horizontal covector components at fixed coframe. Then

$$
\delta d_A=\tfrac12\xi_A^{(\mu}u_A^{\nu)}\,\delta h_{\mu\nu},\qquad
t_{s,z}^{\mu\nu}=-U_{\mathrm{m}} h^{\mu\nu}
-\sum_A k_Ae_A\,\xi_A^{(\mu}u_A^{\nu)} .
$$

The first term is the measure response. The second differentiates the determinant itself. In common base coordinates the effective stress has the explicit form

$$
\boxed{
 T_{\mathrm{eff}}^{\mu\nu}(x)=
\sum_s\int d^4z\,w_s
\frac{\sqrt{|\det b_{s,z}|}\sqrt{|\det h_{s,z}|}}{\sqrt{|\det g|}}
\,t^{\mu\nu}_{s,z}(x)
}
$$

for fixed weights and this action alone. Components and densities are brought to the base by the specified identifications. In the unit convention, duplicate copies use $w_s=1/2$ per sheet. Truly different material contributions require specified relative weights. Normalize redundant translation volumes or use a finite domain. When all $h_{s,z}$ agree with $g$ this reduces to a fiber integral. Agreement at every label is unnecessary.

This explicit formula assumes fixed material directions during metric variation, fixed comparisons, and no variation of the offsets, weights or auxiliary blocks with $g$. Any such dependence must be differentiated. External backgrounds can exchange momentum. A covariant completion must vary the relevant fields or enforce the missing balance so that $\nabla_\mu T_{\mathrm{eff}}^{\mu\nu}=0$ as required by the Bianchi identity. The formula by itself cannot guarantee that an arbitrarily prescribed source satisfies this check.

## 6. A pair of cubic readings isolates the metric

This calculation separates a physical comparison at a fixed point from coordinate changes. Fix a reference coframe $L_0$. Choose a material arrow $v$ such that $X=L_0(v)$ has $X^3=0$ and $X^2\ne0$. Define a second arrow $n=L_0^{-1}(X^2)$. Because $X^2$ is self-adjoint and traceless, it is an allowed matrix. Its square vanishes, so $n$ is one of the [singular directions](Inside-the-Cubic.html#sphere).

Prepare **two fixed probes**, $v$ and $v+n$. The identity $(X+X^2)^2=X^2$ gives the same derivative of the determinant at both matrices. Both initial intervals and determinants vanish. For an arbitrary infinitesimal coframe variation $\dot L$,

$$
\begin{aligned}
\dot D(v+n)-\dot D(v)
&=\operatorname{tr}\left[X^2(\dot L(v+n)-\dot L(v))\right]\\
&=\operatorname{tr}(L_0(n)\dot L(n))=\dot G(n,n).
\end{aligned}
$$

Thus

$$
\boxed{\dot D(v+n)-\dot D(v)=\dot G(n,n).}
$$

This is an exact identity of first variations. Recomputing the second probe from the perturbed coframe would erase the experiment. The prepared pair must be retained by some material comparison.

Pure orientation changes vanish on the right, and there is no assumption about the particular basis of the twenty changes. Under the common lift of §5 the result is $\dot g(n_H,n_H)$ in identified coordinates. If the complementary metric or the mixed blocks also change, it measures the full $\dot G(n,n)$ instead. A lone singular probe has zero first derivative. Its partner is what makes its metric response accessible.

### One example by hand

Take $X$ with $z=-i$ and all other independent entries zero. This is record 1 of the attached table. Then

$$
X=\begin{pmatrix}0&-i&0\\0&0&i\\0&0&0\end{pmatrix},
\quad X^2=E_{13},\quad \Pi E_{13}=\tfrac12(E_{13}+E_{31}).
$$

In the ordinary coframe ordered as $(a,m,\operatorname{Re}w,\operatorname{Re}z)$ this last direction has components $(0,1/2,0,0)$. Record 21 is the prepared partner. Subtracting the two responses gives

$$
\dot D_{21}-\dot D_1=\tfrac14\dot g_{mm}.
$$

The effect is detectable even when the common orientation contribution to both individual readings is large.

### A limitation on the physical interpretation

For any square-zero matrix $S=ZZ^\dagger J$ in the baseline frame,

$$
 B(\Pi S,\Pi S)=\tfrac14|Z^T JZ|^2+B(N,S)^2\ge0.
$$

Expand $S_R=(S+\bar S)/2$ and use $S^2=\bar S^2=0$ to obtain the first term. Removing the timelike $N$ direction adds the second. Scaling $S$ multiplies the expression by a square. These projected arrows are spacelike, null or zero. They are useful as probes of the metric. One should not interpret each as a massive particle velocity. Signed combinations of measurements are essential for some stresses.

## 7. All twenty orientations and ten metric responses

At one material point let $\theta$ be local parameters for twenty independent rotations of the cubic at fixed $G$. Use $k$ for the ten independent entries of the varied four-metric, each off-diagonal entry counted once. Fix all other metric blocks. For the response of $m$ cubic readings write

$$
\dot{\mathbf d}=A\,\dot\theta+B_g\,\dot k .
$$

The letter $A$ here denotes a Jacobian, distinct from the partner involution. The probe directions are held fixed. For an infinitesimal $G$-skew endomorphism $R$, the response of one row is $dD_v(Rv)$. There are 28 such generators and the eight conjugations act trivially. This is the same [orientation count](Inside-the-Cubic.html#capacity) as before. The new question is whether a finite set of physical comparisons can read all twenty.

### An exact certificate

Use coordinates $(a,b,d,f,x,y,r,t)$ with $w=x+iy$, $z=r-it$. The ordinary coordinates are $(a,m,x,r)$, with $m=(d+f)/2$. At the reference point

$$
Q=3a^2-b^2+df+2xr+2yt,\qquad
h=\begin{pmatrix}3&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}.
$$

The [record table](checks/thirty_records.csv) gives all arrows, an example residual and every entry of the Jacobian. For each integer candidate with $Q=D=0$, the calculation uses $g_v=G^{-1}\partial_v D$ and the columns $g_v^iv^j-g_v^jv^i$. It selects twenty independent columns. The metric columns use the lift in §5. All ranks and determinants use rational arithmetic.

| Records | What was verified |
|---|---|
| 1–20 | The orientation derivative has rank 20. Every matrix cubes to zero and has nonzero square. |
| 21–30 | These are the partners of 1–10. Each has precisely the same orientation row as its first member. |
| Ten differences | The response to metric entries in order $00,01,02,03,11,12,13,22,23,33$ has determinant $-36864$. |
| All 30 | The resulting $30\times30$ Jacobian has determinant $164156206417654579200$ in the supplied coordinates. Only its nonvanishing is intrinsic. |

Let $J_{\mathrm{pair}}$ take the last ten entries minus the first ten from a thirty-vector. Then $J_{\mathrm{pair}} A=0$ and $W=J_{\mathrm{pair}} B_g$ is invertible. A second extraction operator, this time on **measured perturbations**, is

$$
\boxed{ \dot k=W^{-1}J_{\mathrm{pair}}\dot{\mathbf d}. }
$$

This supplies a local inverse independently of the first-order orientation errors. The full nonsingular Jacobian also gives a smooth local inverse for nearby data in this restricted thirty-parameter family. The displayed constant matrix is the derivative of that inverse. It does not reconstruct a global manifold or all 56 parameters. The nonzero determinant alone gives no useful bound on experimental errors.

### A useful warning about the other 26 metric entries

The restriction to ten metric variations matters. Even the collection of all arrows satisfying $Q=D=0$ misses some possible perturbations. For example the change $X\mapsto X+\epsilon X$ has $\dot D=3D$. The change $X\mapsto X+\epsilon[X Y+Y X]_0/2$ with arbitrary fixed traceless self-adjoint $Y$ gives $\dot D=Q\operatorname{tr}(XY)/3$ by Cayley–Hamilton. Both vanish on those arrows. The nine polynomial responses are independent since $D$ is not divisible by $Q$. The complete cubic frame orbit has dimension 56. The test script reaches the resulting upper bound of 47 derivative directions with a finite set of such probes. This is why the missing source variations cannot simply be ignored in a different model.

## 8. What matter can still transmit after adjustment

Take equal positive stiffnesses in the material action and consider a reference with all mismatches zero. Let $b$ denote a small change of the desired readings, including any prescribed change in the material preparation. The local quadratic cost is

$$
\tfrac12\|A\dot\theta+B_g\dot k-b\|^2 .
$$

If the twenty orientations are independent auxiliary variables with no transport cost, their stationary equation is $A^T(A\dot\theta+B_g\dot k-b)=0$. Eliminating them gives

$$
P_\perp=I-A(A^TA)^{-1}A^T,\qquad
U_{\mathrm{red}}^{(2)}=\tfrac12\|P_\perp(B_g\dot k-b)\|^2 .
$$

The transpose uses the chosen Euclidean sum of squared record errors. Positive unequal weights can be included by rescaling rows. For exactly twenty independent comparisons, $P_\perp=0$. Every sufficiently small change can be fitted by adjusting orientation locally. This is also an exact nearby statement by the implicit function theorem for that square map.

For the thirty records above $P_\perp=J_{\mathrm{pair}}^TJ_{\mathrm{pair}}/2$. The unpaired records can be fully matched and each paired mean can be matched. This leaves

$$
\boxed{U_{\mathrm{red}}^{(2)}=\tfrac14\|W\dot k-J_{\mathrm{pair}} b\|^2 .}
$$

Its Hessian with respect to metric entries is $W^TW/2$, which has rank ten. The linearized variation of the potential contributes to the source. Varying the volume must also be included away from zero mismatch. The material fields can respond too. This experiment holds their local preparation fixed while eliminating only orientation. If one adds propagation or constraints to the orientations, elimination generally involves a differential operator and boundary data.

<!--RECORD_LAB-->

### An exact stationary test including the volume

Work locally in a flat base patch with two identical representative copies, fixed constant complementary block and normalized label volume. Use the same constant coframe on the two patches after identifying their coordinates. Take the material labels to be linear with constant derivative and prepare the thirty listed arrows. All reference $d_A$ vanish. Let $c$ solve

$$
A^Tc=0,\qquad (B_g^Tc)\cdot\delta k=\operatorname{tr}(h^{-1}\delta h).
$$

In the certificate $c$ has the last ten entries

$$
(7/3,25/6,25/6,-11/72,-11/72,-31/72,-31/72,-5/2,10/3,10/3).
$$

The first ten entries are their negatives and the next ten are zero. Thus $c^Tc=89497/648$. Set constant targets $r_A=-\epsilon c_A$ with unit stiffness. The residual is $\epsilon c$ and it solves every orientation equation. All label currents are constant, hence their divergences vanish. The variation of the material potential is $\epsilon\operatorname{tr}(h^{-1}\delta h)$. Including the volume gives

$$
T^{\mu\nu}_{\mathrm{eff}}=
-\left(\tfrac12\epsilon^2 c^Tc+2\epsilon\right)h^{\mu\nu}.
$$

This is conserved. With $\Lambda=-8\pi G_N(\epsilon^2c^Tc/2+2\epsilon)$ the full equations of this restricted model admit the flat patch. At $\epsilon=-4/(c^Tc)$ the stress cancels even though the mismatch cost is nonzero. This last cancellation is tuned. It does not solve the cosmological constant problem or imply stability. The purpose of this example is to check that the proposed source, the label equations, orientation stationarity and Einstein variation can hold together. It supplies no microscopic derivation of the stress required by the rotating P1 profile.

## 9. Signed displacement or endpoint weight?

Use the coordinate fitted to the question. For combining modes use $\lambda$. For reflecting the family or shifting the coframe use the older signed contrast $\varpi=2\lambda-1$. Write $L_{\mathrm{mid}}=(L_++L_-)/2$ and $L_{\mathrm{odd}}=(L_+-L_-)/2$. Then

$$
L_\lambda=\lambda L_++(1-\lambda)L_-
=L_{\mathrm{mid}}+\varpi L_{\mathrm{odd}}.
$$

| Reading | Weight $\lambda$ | Signed contrast $\varpi$ |
|---|---:|---:|
| Minus reference | 0 | $-1$ |
| Midpoint | $1/2$ | 0 |
| Plus reference | 1 | $+1$ |
| Example with signed weights | $3/2$ | 2 |

Only the segment between the endpoints has $-1\le\varpi\le1$. The primary hyperbolic branch $\lambda=\cosh^2(\xi/2)$ has $\varpi=\cosh\xi\ge1$. Reflection reverses $\varpi$ and sends $\lambda$ to $1-\lambda$. The mass term is particularly transparent in the signed coordinate. With $c=\sin2\alpha$, $P=P(\sigma)$ and $\mu=M/\ell=\varpi c/2$,

$$
\boxed{
z=z_{\mathrm{mid}}+\varpi z_{\mathrm{odd}}
=z_{\mathrm{mid}}+\mu P\bar w,\qquad
z_{\mathrm{odd}}=\tfrac12 cP\bar w .
}
$$

The half belongs to the difference between the midpoint and one endpoint. The mass form uses exactly the existing geometrized mass. It also has a controlled finite-mass neutral limit even if $\varpi$ diverges. For analytic P1, $P=\sin\sigma\cos2\sigma$.

### Does the shear itself consume one of the twenty orientations?

In the calibrated chart set $s=\mu P$. Adding $s\bar w$ to $z$ sends $r\mapsto r+sx$, $t\mapsto t+sy$ in the coordinates of §7. Its generator $K$ sends $(x,y)$ into the $(r,t)$ slots and kills every other input. One has

$$
K^2=0,\qquad K^TG=GK.
$$

Here $K$ is an endomorphism of the eight-component coordinate space. The previous contrast matrix acted on three complex channels and its **cube** vanished. They are different operators. The new result is that the infinitesimal shear is self-adjoint for the trace metric. A pure orientation rotation would be skew-adjoint. In this identification the weight shift is a genuine metric strain with no independent skew part. It changes both rows. Recovering just ten base entries while holding the other block fixed is a different experiment from varying this one parameter.

At a fixed arrow the two readings are

$$
\begin{aligned}
Q(s)&=Q(0)+2s|w|^2,\\
D(s)&=D(0)+2s\big[f\operatorname{Re}(z_{\mathrm{mid}}w)-a|w|^2\big]+s^2f|w|^2 .
\end{aligned}
$$

The symmetric average of the two opposite cubic readings retains the $s^2$ term. Both signed and weighted conventions give exactly these formulas. At the analytic quarter turn $s=0$. Nearby derivatives can still distinguish the mass. In the ordinary transverse mass screen $w=0$ independently of the profile.

## 10. Can a change of weight be distinguished from a change of background?

The ten differences can fit any ten numbers by a change of the ordinary metric. A change in $\varpi$ could therefore be misread as a strain of the base in that experiment. Add one more pair.

In the ordinary P1 frame use

$$
X_u=\begin{pmatrix}
2i&2/u&0\\u&0&2/u\\0&u&-2i
\end{pmatrix},\qquad u=1,2.
$$

These matrices cube to zero. Set $L_0(v_u)=X_u$ and $L_0(n_u)=X_u^2$. At $u=1$ this is the pair of records 8 and 28. Both squared matrices have exactly the same ordinary projection,

$$
(n_u)_H=(-2,5/2,0,0)_{(a,m,x,r)}.
$$

But their $w$ entries are $2iu$. Thus $\kappa(n_u)=0$ and $\tilde\kappa(n_u)=2u$. Their ordinary radial direction carries no mass response, while the complementary response differs by a factor of four.

Write $R_u=D(v_u+n_u)-D(v_u)$. Perturb the baseline by any orientation, an arbitrary common horizontal strain $k$ and a signed-weight change $d\varpi$. Keep the source settings, scale, alignment and other complementary components fixed. Since $\partial_\varpi Q=C_P|w|^2$ for $C_P=\sin(2\alpha)P(\sigma)$, §6 gives

$$
dR_u=k((n_u)_H,(n_u)_H)+4u^2 C_P\,d\varpi .
$$

Consequently

$$
\boxed{dR_2-dR_1=12 C_P\, d\varpi=24 C_P\,d\lambda.}
$$

The table with these two extra readings has 32 rows and rank 31 for 20 orientation directions, ten additional horizontal variations and one active shear. The last column vanishes when $C_P=0$. Other independently variable complementary strains can imitate the signal. This separates the weight under the assumed perturbations.

There is even a finite test when the shear is the **only** change. Apply $z\mapsto z+s\bar w$ to both fixed probes with $s=C_P\Delta\lambda$. Direct evaluation of the determinant gives

$$
R_1=8s+5s^2,\qquad R_2=32s+80s^2,\qquad
\boxed{s=(16R_1-R_2)/96.}
$$

The linear difference cancels a shared background to first order. The last formula cancels a quadratic term for a pure finite shear. These experiments answer different questions.

### A contribution to inward conditioning

For a proposed shared signed response, suppose a set of transported material comparisons supplies preferred changes $b_i$ of the difference above, weights $w_i>0$ and sensitivities $\gamma_i=12 C_{P,i}$, all in a common convention. Around a reference $\varpi_0$, minimizing the mismatch at fixed other data gives

$$
F_{\mathrm{rec}}=\tfrac12\sum_i w_i[\gamma_i(\varpi-\varpi_0)-b_i]^2,\qquad
\varpi_{\mathrm{rec}}=\varpi_0+
\frac{\sum_i w_i\gamma_i b_i}{\sum_i w_i\gamma_i^2}.
$$

A record at the analytic quarter turn has zero sensitivity. If all sensitivities vanish this term leaves the weight undetermined. If the observations are correlated, use the appropriate positive precision matrix. A different contrast for each centrade needs a transport or coupling law before they can constrain one another. The $b_i$ are matter data or preferences, not values explained by the trace identities.

This can be compared directly with the [earlier stationary rule](Modes-and-Centrades.html#one-stationary-comparison-for-the-dual-modes). There the inverse contrast was varied. On the positive branch put $A_0=1+2F_*$ for the minimized frame mismatch factor and let $b_0$ be the positive transported phase agreement. Holding those quantities fixed in the contrast variation yields

$$
F_{\mathrm{joint}}=\frac{A_0}{\varpi}+b_0\log\varpi+
\tfrac12 K(\varpi-\varpi_{\mathrm{rec}})^2,\qquad
K=\sum_i w_i\gamma_i^2 .
$$

After choosing common cost units the interior stationarity test is

$$
\boxed{b_0\varpi-A_0+K\varpi^2(\varpi-\varpi_{\mathrm{rec}})=0.}
$$

This is a proposed dimensionless conditioning cost. A prior already including these records must not count their contribution twice. At $K=0$ the old optimum is $\varpi_*=A_0/b_0$. The curvature there is $b_0^3/A_0^2>0$. For small positive $K$ its displacement to first order is $K A_0^2(\varpi_{\mathrm{rec}}-\varpi_*)/b_0^3$. Agreement increases stiffness even when it leaves the central value unchanged. Opposing demands can shift it in either direction. For strong coupling compare competing minima and the boundary $\varpi=1$ of the primary branch.

For instance take $A_0=2$, $b_0=1$ and $\varpi_{\mathrm{rec}}=3$. With $K=0.16$ the solution is $\varpi=2.5$, so $\lambda$ moves from $1.5$ to $1.75$. The derivative of the stationarity polynomial is positive for this example. We chose the preferred contrast to illustrate the mechanism. A Boltzmann distribution would additionally require a measure and a scale in the exponential.

<!--JOINT_LAB-->

If the background, associations or measure also vary, solve the coupled equations and include their response. When $g$ is already varied freely, one must distinguish the compensating horizontal strain from the part of a weight change that affects the base. Use §5 to lift a weight change at fixed $g$ by compensating its horizontal part. The new difference is insensitive to that compensation. If the actual motion changes $g$, the Einstein variation also contributes. This cost tests a conditional comparison separately from the full gravitational field equation.

## 11. Law I from the wider opening

The [canonical law](Foundations-P1.html#law) is most naturally read as a requirement on a jointly admissible realization. Step 1 supplies the relations and alternatives. Step 2 makes local comparisons available. Step 3 conditions them together. A P1 spotlight gives $L_i$ in one such realization. No common real manifold, shared conjugation, universal matrix frame or common value of $\lambda_i$ is presumed in the opening.

**(a) Event identity.** For each selected representation, gravitational identity belongs to the underlying complex event line. Normalization gives the sign pair. Overlaps must identify the same lines consistently. In a chart description, if $f_{ij}$ carries representations from $i$ to $j$, require $f_{ij}A_i=A_j f_{ij}$ and consistency of the induced maps on event lines on triple overlaps. A return may change the representative sign. A physical return that changes the event line needs a different identification. The local null line selected by the mass contrast helps choose the spotlight. It does not by itself impose this global equivalence.

**(b) Gravity and matter.** Impose the constraints of all participating centrades together. Where a regular shared base exists, the outputs of §3 in a joint realization must agree on overlaps, $f_{ij}^*h_j=h_i$. There is one intrinsic Einstein–Hilbert functional on that base. Matter and conditioning may live on the wider comparison data. Vary their complete dependence on the shared metric as in §5. The total stress must descend and be conserved on shell. Isolated one-body metrics need not agree before the joint constraints are solved. No sum of their Einstein actions is prescribed.

**(c) Exchange and changes of localization.** Carry the entire selection, marks, sources, overlap rules, fields, weights and boundary data through any admitted exchange. If it is a redescription of the same realization, the induced base map intertwines the metrics and preserves the complete action with transported inputs. In one spotlight this includes ordinary–ortho row exchange. A hop to a different centrade can change the available exchange itself. Conjugacy of swaps is required only for equivalent descriptions. A physically different conditioning can give a different solution. Exchanging the signs of the reference mass modes is a separate operation.

This formulation permits physical transport around a loop to preserve the event while changing matter comparisons. A one-spotlight cubic must not be required to exhaust every many-centrade closing. If the tests for a regular common spacetime fail, this prescription has no single four-dimensional Einstein sector there. It does not define the ontology of the remaining opening by that failure alone.


## 12. What the construction establishes

The model gives a way for comparison data to act as matter before one chooses the spacetime carrying the Einstein action. A retained record can select a real structure locally, and an admissible field of projectors and source constraints yields the gravity base by a tested quotient. The ten paired differences explain one possible mechanism by which an orientation-sensitive upstream action can retain a purely metric response after some orientations have adjusted.

The next stringent test is to derive the material records, relative lifts and source constraints from the same conditioning law. It would have to pass the quotient tests in §3, the stress balance in §5, and the rotating [profile stress test](Mass-Descent.html#action). The choice of thirty probes demonstrates local sufficiency for this experiment. It supplies no species count and no reason nature must use this number. The existing electroweak and bi-electromagnetic proposals would require their own complete variations in the enlarged theory.

### Checks and source trail

The [symbolic audit](checks/matter_extraction.py) reproduces the projector, P1 interval, signed and mass parametrizations, all Jacobians, derivative identities, rank tests, example residual and the data for the interactive experiment. Run it with Python and SymPy in the extracted folder. The [CSV](checks/thirty_records.csv) uses exact fractions. Entries in the final ten columns are derivatives with respect to independent symmetric components. The adjacent labels 0, 1, 2 and 3 mean $a,m,x,r$ in this frame.

The [foundations](Foundations-P1.html#law), [earlier variational question](Law-I.md), [many-centrade constraints](Many-Centrades.html) and [cubic derivation](Inside-the-Cubic.html) specify the program's inputs. The four-dimensional variation uses standard general relativity. The particular projectors, probes and material couplings here are internal derivations and test assumptions.

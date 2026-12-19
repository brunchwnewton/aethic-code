# From the selected plane to stationary gravity

**Entry 841.** The [half-current](Cubic-Transport.html#connection) transports the line. Its closed loops supply a new obstruction for a parallel P1 plane.

*Entry 811 · Second of three derivations · Units with $G=c=1$*

Can the common plane of several spotlights carry the field of one gravitating system? There is a direct algebraic map, a local obstruction in the old quotient, and a class of solutions once that obstruction is relaxed. They answer different parts of the question.

[Plane trace](#trace) · [Old fibers](#vertical) · [Moving quotient](#descent) · [Stationary equations](#ernst) · [Several poles](#null) · [Variation](#variation) · [Distance weights](#weights)

## 1. The field is a contraction of the cubic

Use the [matrix basis and product](Shared-Plane.html#algebra). In a plane $P$ take any basis $p_a$ and invert the restricted Gram matrix $G_{ab}=B(p_a,p_b)$. The product $\star$ multiplies two directions, symmetrizes and removes the trace. Form the signed sum of squares

$$
\boxed{W_D(P)=\sum_{a,b}(G^{-1})^{ab}p_a\star p_b.}
$$

This is the trace, over the plane, of a vector-valued quadratic form. The inverse Gram matrix cancels every basis change. In a Lorentz orthonormal frame it adds three spacelike squares and subtracts the timelike one. It uses the actual plane, even if no transformation bringing the plane there has been recorded.

At the original plane the $U,V$ directions form a null pair. The calculation is short,

$$
W_D(P_0)=\left(\frac{A^2}{3}+M^2+UV+VU\right)_0
=-\frac{A}{3}=E_{22}-\frac I3,
$$

where the subscript zero removes the scalar trace. On the eight-dimensional orbit $P=\operatorname{Ad}_gP_0$ with $g^\dagger Jg=J$, equivariance now gives

$$
X=W_D(P)=g(E_{22}-I/3)g^{-1},\qquad
P_X=X+I/3=\frac{vv^\dagger J}{v^\dagger Jv},\qquad v=ge_2 .
$$

Thus the proposed Ernst line is computed from the cubic and the plane together. $P_X$ is a rank-one projector on **three complex channels**. The projector $\Pi_P$ selects **four real directions in eight**. Confusing these operators would lose one of the two reductions.

The full signed trace of the product is zero, either by summing the eight basis terms or by conjugation invariance and tracelessness. Therefore $W_D(P^\perp)=-W_D(P)$. A row exchange needs the corresponding sign convention before the positive-line formula is used again.

### How much of the plane does the line see?

The projection of the orbit has differential of rank four. The stabilizer of a positive complex line has four continuous dimensions, whereas the model plane has no continuous stabilizer in this group. Four ways of changing the plane are consequently invisible to this field. Calling them gauge requires **all** retained comparisons and boundary conditions to be insensitive to them.

On the full 16-dimensional plane chart the derivative of $W$ has rank six at $P_0$. Hence a generic compromise need not be an Ernst point. Test $P_X^2=P_X$, trace one, self-adjointness and positive image. The equalities $Q=1/3,D=2/27$ alone also admit the wrong line sign and may admit a Jordan block. In a neighborhood one can instead take the spectral projector of the simple eigenvalue near one. Its derivative at a projector is

$$
\delta P_X=P_X\delta W(I-P_X)+(I-P_X)\delta W P_X .
$$

This amounts to a new rule. It requires an isolated positive line and discards some of the deviation. The rule becomes ambiguous at a collision.

For the [rational pair](Shared-Plane.html#pair) the two traces agree because $R$ fixes $P_0$ pointwise and its trace vector lies in $P_0$. For a general pair, equality of planes does not imply equality of the two products. Carry their trace vectors to the same comparison space and test that additional equality, or state which product is being used. The [event real-form fit](Common-Reality.html#fit) is yet another condition.

## 2. The old fibers prevent the proposed field from changing locally

The [two-parameter family](Selecting-Pi.html#plane) $g_{\theta,h}=(I+ih E_{13})\operatorname{diag}(1,e^{i\theta},1)$ preserves the line of $e_2$. Its entire field $W$ is constant. The records in that experiment measure directions the Ernst readout forgets. A nonzero response of such records is compatible with a vanishing change of $X$.

There is a stronger obstruction. Keep the original coframe, source level $(\alpha,\eta)$ and translation fibers, and allow the *whole* eight-parameter orbit. On a regular patch the two vertical vectors in internal coordinates span

$$
N,\quad w_r=\widetilde V-r\widetilde U,\qquad
r=(B_\lambda+\sinh^2 y_{\mathrm{leaf}})/2 .
$$

This follows from $d\alpha=0$ and $\tilde\rho=-r\tilde\kappa$ in the [coframe](Inside-the-Cubic.html#start). Here $r$ is a coefficient, unrelated to an areal radius. Both vectors must be orthogonal to the selected plane. At $P_0$ differentiate the projections of $g^{-1}Ng,g^{-1}w_rg$ into $P_0$ in the eight generator directions $iE_j$. A minor deleting the $A(N)$ equation and the $N$ generator has determinant

$$
6(r^2-1)^2 .
$$

The remaining kernel for $r^2\ne1$ is spanned by

$$
K=i\left(-2r A/3-(1+r^2)M+(1-r^2)N\right).
$$

It commutes with $A$ and $w_r$. The rank drops from seven to six at $r=\pm1$.

**Why this persists beyond first order.** Set $g(s)=e^{sK}\operatorname{diag}(e^{d},1,e^{-d})$. Conjugating $w_r$ by $g(s)^{-1}$ leaves it within the two tilded directions. The 13 and 31 entries $D,F$ of $e^{-sK}Ne^{sK}$ have opposite signs near zero, and its diagonal lies along $B_0$. Choosing $d=\tfrac14\log(-D/F)$ makes $De^{-2d}+Fe^{2d}=0$. This kills precisely the unwanted $M$ component. At zero $d'=0$, so the curve has nonzero tangent $K$. It fixes the $e_2$ line throughout.

Seven independent equations cut out a local curve and this curve solves all eight. By the implicit function theorem it exhausts the nearby possibilities on that orbit at regular $r$. Thus even before imposing full descent, **keeping these old vertical labels forces the line field to stay fixed locally**. This says nothing about distant components, exceptional rank, varying $L$ or changing the fibers. It explains why simply inserting a position-dependent selector in the old chart cannot give the proposed multipole field by this map.

## 3. What must descend when a rendering changes?

For each proposed closing use a source level $\Sigma$, a coframe $L$, a plane $P$ and its interval

$$
H_\Sigma(v,w)=B(\Pi_P L v,\Pi_P L w),\qquad v,w\in T\Sigma .
$$

Require constant rank four and Lorentzian transverse signature. On the six-dimensional source level the kernel is then two-dimensional. Require $\mathcal L_V H_\Sigma=0$ for every kernel field $V$. This makes the kernel involutive by differentiating $H_\Sigma(W,\cdot)=0$ along $V$. It also ensures that a transverse ruler does not vary along a connected fiber. On a smooth quotient $q$ this is precisely the local condition for $H_\Sigma=q^*g$.

Globally require the intended quotient to exist. A free proper action is a useful sufficient model. For a regular foliation require a good leaf space or specify a proper étale transverse groupoid if orbifolds are allowed. Finite isotropy by itself is insufficient. An irrational linear flow on a torus has no nontrivial return fixing a point along a leaf, yet its dense leaves give a bad quotient. The transverse metric here is Lorentzian. Standard Riemannian foliation results need their hypotheses checked. See [Moerdijk on groupoids and orbifolds, §3](https://arxiv.org/abs/math/0203100).

On overlaps, transported metrics, sources and event maps must agree under transition maps $f_{ij}$ with $f_{ij}f_{jk}=f_{ik}$. For a double-cover presentation require $f_{ij}\mathcal A_j=\mathcal A_i f_{ij}$ for the partner involutions. A change in which representatives express the same event can move the apparent antipode. It cannot assign different intervals to one event line. The vertical part of a bracket of **horizontal** lifts can remain nonzero in a perfectly good quotient. Its relation to a bracket of internal hops needs a specified connection.

If neighboring closings can be identified smoothly, write $q_s=q\circ\varphi_s$ in a local trivialization, with generating field $\xi$. Then

$$
\dot H_\Sigma=q^*\dot g+\mathcal L_\xi H_\Sigma .
$$

The Lie term accounts for a changing identification. On the parent side differentiate $L$, the inclusion of the source level and $\Pi_P$ as well. For horizontal $L v,Lw$ already in $P$ the pure plane variation contributes zero to first order, since $\dot\Pi$ is off diagonal. Neither rank ten for metric variations nor any equality of global quotient topologies follows from rank four of the interval. If there is no smooth identification of the alternatives, compare separate stationary problems with a stated statistical measure.

The result so far is a **four-dimensional gravity base**. Reducing by an additional timelike symmetry to a three-dimensional orbit space is optional and requires a solution with that symmetry. Neither operation is the projection onto a line in the Ernst target.

## 4. The stationary Einstein–Maxwell test

Assume a source-free stationary region, vanishing cosmological constant, locally defined electric, magnetic and twist potentials, and a timelike Killing vector. Fix its normalization and the integration constants. Use the convention

$$
ds^2=-F(dt+\omega)^2+F^{-1}h,\qquad
v=(1,\Phi,\mathcal E/2)^T,\qquad F=\operatorname{Re}\mathcal E+|\Phi|^2>0 .
$$

Here $h$ is a three-metric. Only in this section and the following electrovac examples is it governed solely by the reduced vacuum and electromagnetic fields. The matrix line chart requires $v_1\ne0$. Although $e_2$ is positive, it is outside that chart. A reference choice is needed to place the asymptotic line at $(1,1,0)^T$ in the electric gauge below.

Differentiate $P_X=vv^\dagger J/(v^\dagger Jv)$. The quotient subtracts the component along $v$. Consequently

$$
\begin{aligned}
F^{-1}&=(P_X)_{13}=2B(X,E_{31}),\\
B(dX,dX)&=\frac{dv^\dagger Jdv}{F}
-\frac{|v^\dagger Jdv|^2}{F^2}
=\frac{|d\Phi|^2}{F}-\frac{|d\mathcal E+2\bar\Phi\,d\Phi|^2}{4F^2}.
\end{aligned}
$$

This restriction has signature $(2,2)$. It is the stationary Einstein–Maxwell target with the normalization of our trace. In the convention of these formulas, the dualized three-dimensional action and equations, up to an overall factor and boundary terms, are

$$
\begin{aligned}
I_3&=\int\sqrt h\,(R_h+2h^{ij}B(\partial_iX,\partial_jX))\,d^3x,\\
R_{ij}(h)&=-2B(\partial_iX,\partial_jX),\\
0&=\nabla^i(\mathcal M\partial_i\mathcal M),\qquad \mathcal M=I-2P_X .
\end{aligned}
$$

Vary $h$ and trace reverse to obtain the first equation. Vary the line by $\delta P_X=[K,P_X]$ and integrate by parts to obtain $[P_X,\Delta_h P_X]=0$, equivalent to the second. The commutator variation is essential because the line lies on a constrained orbit. For the standard reduction and its conventions see [Chruściel, Costa and Heusler, §§6–7](https://arxiv.org/abs/1205.6112). One must still integrate the twist and magnetic equations and verify periods, axes, boundaries and regularity. The chart fails at a null Killing norm. A cosmological term or a material current generally changes the equations.

A candidate reading of the selected plane has to satisfy **both** the gravitational extraction of §3 and the line and norm identities here. Matching the target group or the number of potentials cannot substitute for this check.


## 5. A moving plane that carries several poles

Use a complex scalar $\zeta$ distinct from the entry $z$ of the P1 coframe. Define

$$
Y(\zeta)=\zeta E_{12}-\bar\zeta E_{23},\quad
g(\zeta)=I+Y+Y^2/2,\quad
P(\zeta)=\operatorname{Ad}_{g(\zeta)}P_0 .
$$

$Y^3=0$, $g^\dagger Jg=J$ and $ge_2=(\zeta,1,0)^T$. Therefore

$$
\boxed{
W(P(\zeta))=-A/3+\zeta E_{12}+\bar\zeta E_{23}+|\zeta|^2 E_{13},
\qquad F=|\zeta|^{-2},\quad\mathcal E=0,\quad\Phi=1/\zeta .}
$$

The last entry contains every mixed term $2\operatorname{Re}(\zeta_i\bar\zeta_j)$ in a sum. For real $\zeta=H$, the linear part is $HU$ and its square is $H^2 E_{13}$. The generator $Y$ and the field direction $U$ are different matrices. The former moves the plane, the latter is what its cubic trace reads.

Keep the first cubic fixed and transport the second as $D_{2,\zeta}=D_2\circ\operatorname{Ad}_{g(\zeta)}^{-1}$. The first cubic is invariant under the same transformation. The strict pair minimum moves exactly to $P(\zeta)$, with the two trace vectors equal. This builds *any prescribed* smooth $\zeta$, including many that fail the field equations. Transporting all references and the comparison connection together would only change coordinates. The map acquires physical meaning relative to a fixed marking such as $E_{31}$, a clock normalization and a comparison connection over the base.

For real $H$, $\operatorname{Ad}_{g(H)^{-1}}N$ has $V$ component $-H$. The old fiber of §2 fails immediately. Here is a control with adapted inputs. On a local product $\mathcal B_4\times\mathbb R^2\times\mathbb R^2$ take the last two labels as source settings and the middle two as vertical. Choose a tetrad $e^a$ on the base with Gram matrix $B|_{P_0}$, and four independent forms $\epsilon^\alpha$ on the remaining labels. With the corresponding ordered basis of §1 set

$$
L=\operatorname{Ad}_{g(\zeta)}
 \left(\sum_{a=1}^4 e^a E_a+\sum_{\alpha=1}^4 \epsilon^\alpha E_{4+\alpha}\right).
$$

The selected plane kills the middle two directions on the level set, and its metric is precisely the base metric realized by $e^a$. On the spatial double cover take pulled-back data, with frame transitions where needed. This constructs a local simultaneous realization. The tetrad and field were supplied. Deriving them both from a more restrictive spotlight law remains a separate problem.

### The harmonic equation and the twist

The surface parametrized by complex $\zeta$ is totally null for $B(dX,dX)$ because all differentials are strictly upper triangular. It has **two real directions**. Compute the current directly,

$$
\mathcal M d\mathcal M=2[P_X,dP_X]
=-2Y(d\zeta)+2(\zeta\,d\bar\zeta-\bar\zeta\,d\zeta)E_{13}.
$$

The 12 entry of the current equation requires $\Delta_h\zeta=0$. This kills the remaining entries as well. The three-metric is Ricci flat and hence locally flat in three dimensions. For real positive $H=1+\sum M_i/r_i$, $\omega$ can be taken zero locally. With $\mathcal A=(1-1/H)dt$ this is the static Majumdar–Papapetrou solution, in a fixed electric gauge. The complex case is the local Israel–Wilson–Perjés construction. The signed curl of $\omega$ is $2\operatorname{Im}(\bar\zeta\nabla\zeta)$ up to the choice of orientation.

A simple global test goes further. Suppose $\zeta=1+\sum_i(a_i+i b_i)/r_i$ with distinct real centers, $a_i>0$, and one globally smooth twist one-form outside them. The flux of its curl on every surrounding sphere must vanish. At center $i$ only the constant regular part times the singular derivative contributes. Writing $s_i=b_i/a_i$ gives

$$
s_i+\sum_{j\ne i}\frac{a_j}{r_{ij}}(s_i-s_j)=0 .
$$

A positive maximum and a negative minimum are both impossible. Thus every $b_i=0$. This excludes a simple attempt to create spinning regular bodies just by giving real point residues different phases. Complex shifts of the centers or singular strings evade the hypotheses. For much stronger results with black-hole regularity assumptions see [Chruściel, Reall and Tod](https://arxiv.org/abs/gr-qc/0512116).

## 6. Why varying one more direction gives the entire scalar equation

Substituting the real null family in the action too soon gives zero kinetic term for *every* $H$. To see what the restricted variation loses, take the neighboring real line

$$
v=(H,1,b)^T,\qquad n=1+2Hb>0,\qquad
F=n/H^2,\quad \Phi=1/H .
$$

Then

$$
B(dX,dX)=\frac{2\,dH\,db}{n}-\frac{(H\,db+b\,dH)^2}{n^2}.
$$

Products in the action are contracted with $h^{-1}$. The kinetic term at $b=0$ vanishes identically, but its first variation with respect to the transverse direction gives

$$
\left.\delta_b I_3\right|_{b=0}=
4\int\sqrt h\,\nabla H\cdot\nabla\delta b
=-4\int\sqrt h\,\delta b\,\Delta_h H .
$$

That is the missing equation. The neighboring curves are accessible in the full positive-line orbit. The fixed-fiber family does not supply these variations. The [round projective example](Projective-Sources.html#action) shows how a genuine matter term changes this very derivative. This also illustrates why one must vary an extracted metric before imposing a highly restricted family of solutions.

## 7. Does a stationary compromise produce harmonic fields?

First put the compatible pair at a fixed orientation and give its witnesses arbitrary smooth positive distance weights in the local least-squares model. The same plane still satisfies every constraint. Only the Hessian changes. The local minimum cannot encode a nonconstant $H$ that way.

For a second test, release a scalar reading and minimize $\sum_i w_i(x)|H-H_i|^2/2$ at each location for fixed preferred $H_i$. Take $w_i=M_i/r_i$ with $M_i>0$. Both $W=\sum w_i$ and $WH_*=\sum w_i H_i$ are harmonic away from the poles. It follows that

$$
\boxed{\Delta H_*=-2\nabla\log W\cdot\nabla H_*,\qquad
\nabla\cdot(W^2\nabla H_*)=0.}
$$

Thus the field is naturally harmonic in a different conductivity. At $(2,0,0)$ for unit poles at 0 and 1 on the first axis, with target readings 0 and 1, $W=3/2$, $H_*=2/3$, $\partial_x H_*=-1/9$ and the full three-dimensional Laplacian is $-5/27$. Even choosing the conformal three-metric $W^4\delta$ to implement this conductivity has a second hurdle. It must also be Ricci flat. A nonconstant bounded mean with finite limits at all punctures and at infinity cannot be a flat harmonic function on that domain, by removability and Liouville's theorem.

### An explicit alternative involving neighboring comparisons

On an overlap graph let $c_{ij}>0$ measure the cost of disagreement between neighboring scalar readings. As a conditional selection model use

$$
F_{\mathrm{grad}}=\tfrac12\sum_{\{i,j\}}c_{ij}(H_i-H_j)^2-4\pi\sum_i q_i H_i .
$$

The edge sum counts each pair once. Only an active patch network with boundary or source data is assumed to have this term. Variation gives $\sum_j c_{ij}(H_i-H_j)=4\pi q_i$. With appropriate finite-volume weights this discretizes $-\Delta H=4\pi q$ and gives additive potentials with a boundary normalization. A closed graph requires $\sum q_i=0$ and has a free constant. An isolated unmarked spotlight has neither comparisons nor a prescribed forcing term. This gradient model is a sufficient mechanism for that scalar equation. It is an extra statistical hypothesis, separate from varying the gravitational action in §6. Adding both as actions would change the stress and generally spoil the null balance.

### What favors the balanced direction?

At infinity in the gauge $\mathcal E\to1,\Phi\to0$, try first-order real tails $\delta\mathcal E=-2\sum M_i f_i$, $\delta\Phi=\sum Q_i f_i$. To second order the mixed contribution to $R_{ab}(h)$ for centers 1 and 2 is

$$
2(M_1M_2-Q_1Q_2)
 (\partial_a f_1\partial_b f_2+\partial_a f_2\partial_b f_1).
$$

The rank-one real balanced family cancels this term for charges of one sign with $Q_i=\pm M_i$ in a common convention. In fact, if a *flat* $h$ is imposed in the static electric target, $dF^2=4F\,d\Phi^2$ as quadratic forms. Wherever $dF\ne0$ this integrates to $\Phi=\mathrm{const}\pm\sqrt F$. With $H=1/\sqrt F$ the Maxwell equation then gives $\Delta H=0$. A common flat three-base is a stringent sufficient route to the balance. We have no statistical derivation that the ensemble should impose it. Spatially flat here refers to $h$, whereas the physical spatial metric is $F^{-1}h$.

Generic spinning or unbalanced systems require solving for $h$, twist and fields together. At radii larger than an individual body and smaller than the separation, a local Kerr–Newman description would need its mass, spin and charge matched to exterior data and tidal terms. No stationary regular solution for arbitrary such bodies is claimed.



### A countercheck with neutral sources

The simplest unbalanced static control has a second metric function. In Weyl coordinates write

$$
ds^2=-e^{2\psi}dt^2+e^{-2\psi}\big[e^{2\gamma}(d\rho^2+dz^2)+\rho^2d\phi^2\big].
$$

The [Weyl equations](https://arxiv.org/abs/1812.08663) off the axis and sources require $\psi$ axisymmetric harmonic in flat three-space and

$$
\gamma_\rho=\rho(\psi_\rho^2-\psi_z^2),\qquad
\gamma_z=2\rho\psi_\rho\psi_z .
$$

For $\psi=-M_1/r_1-M_2/r_2$, $r_1^2=\rho^2+z^2$ and $r_2^2=\rho^2+(z-d)^2$, the mixed term, normalized to vanish on the outer axes, is

$$
\gamma_{12}=\frac{2M_1M_2}{d^2}\left(\frac{\rho^2+z(z-d)}{r_1r_2}-1\right).
$$

Differentiating gives exactly the two mixed derivatives required by these equations. The self terms $-M_i^2\rho^2/(2r_i^4)$ vanish on the regular axis. Between the centers $\gamma_{12}=-4M_1M_2/d^2$, so the ratio of circumference to proper radius is $2\pi e^{-\gamma_{12}}$ there. Positive masses give a conical excess. These are singular Curzon sources with an axis defect. They show how a linear scalar superposition can still demand extra stress to stay static.

### What a bracket contributes

For comparison take the local fibration $dx^2+dy^2+\epsilon(ds+A)^2$, $\epsilon=\pm1$, $dA=f\,dx\wedge dy$ constant. The horizontal lifts have bracket $-f\partial_s$ and their covariant derivative has vertical part $-f\partial_s/2$ in the ordered $x,y$ directions. The Koszul formula gives horizontal sectional curvature $-3\epsilon f^2/4$ in the total metric even though the base is flat. With $f=f_1+f_2$ the mixed term is $-3\epsilon f_1 f_2/2$. This explains the sign and normalization in a simple example and why a Lorentzian extension requires specifying the fiber sign. The construction already has a valid projection. This horizontal bracket does not obstruct vertical descent. Identifying it with the internal algebra of releasing centrades would require a map from those moves into this bundle.

[Continue to the projective solution](Projective-Sources.html#mass) · [Algebra checks](checks/collective_811.py) · [Field checks](checks/gravity_811.py)


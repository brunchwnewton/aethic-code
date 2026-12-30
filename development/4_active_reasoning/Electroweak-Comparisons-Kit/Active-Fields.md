# From active-space comparisons to a quantum field

**A derivation and an obstruction for the R1514 papers · 30 December 2026**

*Research supplement for the author and the next reviewer. Natural units $c=\hbar=1$. The original manuscripts are unchanged. The derivations below are proposals for checking, with no priority claim.*

## The guiding question

Could a field be the economical way to describe what happens when we compose and count comparisons? In that case a field action could be an output of the rules for those comparisons. The decisive test is whether the rules determine something one might otherwise have chosen freely.

The strongest example I can give is a real, free, massless scalar on a closed static spacetime. There are two independent ways into the example. Start with the amplitude for an unreported stop in Paper I, or start with the inverse chord in the network paper. At equal times the former is the pointwise square of the latter, times a known constant. With a local clock and a rule for counting pairs, this determines a field action. When matter bends the leaf the simple square generally fails. Its error has a computable logarithmic divergence. **The coefficient equals the integrated four-dimensional trace anomaly of one real conformal scalar in the static class studied below.**

There is also a route from closed comparisons to the Yang–Mills kinetic term. It takes an extra assumption about independent transport. A real count of the resulting loops is exactly blind to an exchange of the two candidate chiral families. That is a useful obstruction to getting the weak interaction from counting alone.

### What is inherited and what is being tried

| Source in the working set | Input used here | Further step to test |
|---|---|---|
| Paper I, §6.4, “The amplitude of a step” | Analytic endpoint pairing, deletion of an unrecorded stop, mean over axes | Locality fixes the missing modes and clock shift. The resulting covariance determines a quadratic action. |
| Network paper and *Feynman Vertices as Fixed Axes*, “Counted networks are diagrams” | Static inverse chord, factorial weights, opposite ends | Compare a matched pair of links with two independent links. The four-point functions distinguish them. |
| Paper III, “The radial fibers” and the R1514 density calculation | The static curvature constraint, lapse, and trace-free spatial equation | Relate the coefficient of the quantum logarithm to the overlap of the two gravitational densities. |
| Paper II, “Three names”, and *Anomalies-and-Three-Records.md* | An exterior family on two plus three slots | Compare the even and odd characters at finite holonomy, then test their quadratic and cubic responses. |

The older ambition to extract fields from relations between centrades is the question being tested. Choosing a static clock, postulating causality in its rendered metric, and specifying how independent comparisons combine are substantial inputs. This does not derive a universal rule for selecting that clock or that metric.

## 1. Begin with one missing stop

Work initially on the sphere of lifts $S^3_\ell$, with unit direction $q\in S^3\subset\mathbb R^4$, radius $\ell$, separation $\chi$, date difference $\beta=(t-t')/\ell$, and $\Delta$ negative on nonconstant modes. Write the analytic amplitude as $\sum_{d\ge0} c_d\zeta^d$, with $\zeta=e^{-i\beta}z'^\dagger z$ in the chosen axis. Orthogonality of the holomorphic powers under normalized spherical measure gives

$$
\frac{c_d^2}{d+1}=c_d,\qquad c_d=(d+1)\epsilon_{d+1},\qquad \epsilon_n\in\{0,1\}.
$$

This is the exact content of stop deletion in this ansatz. Paper I also uses endpoint covariance to exclude missing levels. Here is a second way of doing that, which also fixes the common phase put in when passing to the field.

### Conditional locality result

Allow a common real shift $a$ of every frequency. After uniform averaging over the axes the candidate two-point distribution is

$$
W_a=C_*\sum_{n\ge1}\epsilon_n
\frac{\sin n\chi}{\sin\chi}\,e^{-i(n-1+a)\beta}.
$$

The sum uses a positive-frequency boundary prescription, equivalently Abel damping followed by a distributional limit. Assume a nonzero equal-time commutator response and that the antisymmetric part vanishes at spacelike separation. The derivative with respect to the second time of that antisymmetric part, at equal times, must then be supported on the spatial diagonal. The harmonics of degree $n-1$ have projection kernel

$$
\Pi_n(x,y)=\frac{n}{2\pi^2\ell^3}\frac{\sin n\chi}{\sin\chi}.
$$

Up to an overall nonzero factor the derivative acts on those harmonics by

$$
b_n=\epsilon_n\frac{n-1+a}{n}.
$$

This is a bounded sequence. A bounded operator on $L^2$ supported on the diagonal is multiplication by a function. Indeed it preserves the subspaces supported in every region and their complements, hence commutes with multiplication by their indicators. Rotational invariance makes that function constant. Because the constant is nonzero, every level is present. Taking $n$ large sets the constant to one, and $n=1$ sets $a=1$.

**Consequently the inverse square and the clock shift are forced within the analytic ansatz by deletion, locality and nonzero response.** Frequencies unrelated to the endpoint pairing would lie outside the argument. This is a result on the cover. Locality on the quotient alone permits projection to a parity sector.

With the canonical commutator normalization,

$$
\begin{aligned}
W(t,x;t',y)
&=\sum_{n\ge1}\Pi_n(x,y)\frac{e^{-in(\beta-i0)}}{2n/\ell}\\
&=\frac{1}{8\pi^2\ell^2[\cos(\beta-i0)-\cos\chi]} .
\end{aligned}
$$

The positive coefficients give a positive two-point function. The closed form has vanishing antisymmetric part at spacelike separation. This is the standard positive-frequency Wightman function on the Einstein cylinder. Time ordering is a further operation. The density in the canonical commutator uses physical volume, whereas stop deletion used normalized volume.

### What if the axes did not count equally?

There is a useful strengthening provided the axes are drawn from a **single position-independent probability measure** $\mu$ on the sphere of axes. First average the proposed local kernel over rotations of the axes induced by isometries. Locality survives averaging, giving the preceding level and shift result, assuming the averaged equal-time response is nonzero.

For a short separation in direction $e$ the axis-dependent pairing is $\cos\chi+i t_e\sin\chi$ with $t_e=\hat n\cdot e$. Set $\beta=v\chi$. After multiplying by $\chi^2$, the scaled Wightman distribution is proportional in the limit to

$$
-\int_{-1}^1 (v-s-i0)^{-2}\,d\mu_e(s)
$$

where $\mu_e$ is the distribution of $t_e$. To justify the limit, test the series against a smooth compactly supported function of $v$. Its Fourier transform decays rapidly. The summand carries $\chi^2 n$, the pairing has modulus at most one, and for $n\chi\to k$ its $(n-1)$st power tends to $e^{iks}$. The sum becomes the distributional integral of $k e^{-ik(v-s)}$ over $k>0$.

The imaginary part is proportional to the derivative of $\mu_e$. Locality for $|v|<1$ requires a constant density on the open interval. The only possible extra masses are at the two ends. They are absent for almost every $e$, since a probability has only countably many atoms on the sphere. Thus almost every one-dimensional projection is uniform. Continuity of characteristic functions gives the result for every direction and determines $\mu$ as uniform. This argument does not cover endpoint-dependent measures, correlations among axes, or a different notion of spatial locality.

## 2. The network produces exactly the same spatial kernel

Set $d(x,y)=2\ell\sin(\chi/2)$ and strip the network's counting unit and normalization from its gravitational link $G_0=1/d$. At distinct points,

$$
\boxed{C_0(x,y)=W(0,x;0,y)=\frac{G_0(x,y)^2}{4\pi^2}.}
$$

This is a pointwise square, with the locally integrable interpretation on the diagonal. An operator square would integrate over a third point and give the wrong answer. The link here is the inverse chord on lifts. It is distinct from the spin-two projected galaxy potential $\cos(2\chi)/\sin\chi$.

**An ordering issue for Law I.** The projective spatial base forgets the sign. For an even scalar the quotient kernel with quotient volume is $C_0(x,y)+C_0(x,-y)$. The odd bundle takes the difference. Squaring an already summed gravitational link would add a cross term. At $\chi=\pi/2$ that would double the even answer. Which histories have first been identified matters even at the free two-point level.

**Another entry through the original four-space.** The positive operator $P=(2C_0)^{-1}$ has eigenvalues $n/\ell$. If $\mathcal D$ takes a boundary value on the sphere to the outward normal derivative of its regular harmonic extension into the Euclidean four-ball, degree $j=n-1$ extends as $(r/\ell)^j$. Hence

$$
\boxed{P=\mathcal D+\ell^{-1}=\sqrt{-\Delta_0+\ell^{-2}}.}
$$

The radial problem, the network and the amplitude all supply this operator. The Euclidean ball is auxiliary. Its radius has not been identified with physical time.

### Which part actually produces the field action?

For a canonical real field with a positive, time-reversal-invariant quadratic Hamiltonian and unit coefficient of $\pi^2$, a ground-state covariance $C_0$ gives frequencies $(2C_0)^{-1}$. Equivalently the time dependence in §1 already supplies the positive frequencies. Therefore $P^2$ is the spatial restoring operator and the local action is

$$
\boxed{S_0=\frac12\int dt\,dV_0
\left[(\partial_t\phi)^2-|\nabla_0\phi|^2-\ell^{-2}\phi^2\right].}
$$

So a nonlocal quantity at one time gives a local differential law. The term $\ell^{-2}$ is $R_4/6$ on the cylinder. One radius alone cannot tell a constant mass from curvature coupling. Section 3 gives a way to tell.

The time and momentum normalization are physical assumptions. Given only an equal-time covariance one can rescale oscillator clocks and their kinetic terms together. There would then be many Hamiltonians.

### The four-point test for “one particle, two routes”

An unordered ensemble of **matched pairs** with one weight $C_{ij}=G_{ij}^2/(4\pi^2)$ per directed-end comparison, with independent repetitions weighted by $1/k!$, gives for a real symmetric source convention

$$
Z[J]/Z[0]=\exp\left(\tfrac12\sum_{ij}J_i C_{ij}J_j\right).
$$

Use smeared variables or a finite regulator. For no self-links take only distinct-point derivatives, equivalently normal order individual insertions. Differentiating gives exactly the three Wick pairings at four distinct points. With the positive-frequency evolution above this is the free Gaussian completion.

There is a counterexample worth preserving. Take two independent centered real Gaussian fields with covariance $G$ and form their local product divided by $2\pi$. It has the same two-point function at separated points. At four points each factor has three possible matchings. The product has nine terms. Three match between the factors and **six cross**. A normalized sum of $N$ independent copies suppresses the six connected terms by $1/N$. Neither the matching rule nor a large number of copies follows from the two-point identity.

This is a sharp question for agreeing structure. Does a pair remain one object when it passes through a further comparison, or may its two members find different partners? A definite answer fixes more than an interference fringe. It fixes a four-point observable. No interacting relativistic theory follows from just counting the six crossed terms at one date.


## 3. Bending the leaf gives a uniqueness test

Take a smooth closed static metric without a horizon,

$$
ds^2=-N^2dt^2+h,\qquad h=\Omega^2h_0,\qquad w=N/\Omega>0.
$$

Here $h_0$ is the round metric. Treating the radial lapse of Paper III as the clock in this auxiliary Lorentzian problem is a **separate hypothesis**. The observational flat ruler and the static leaf need not supply the same causal cone. Nothing here resolves that issue.

The three-dimensional conformal Laplacian $-8\Delta_h+R(h)$ has Green function, up to the same fixed normalization,

$$
G_h(x,y)=\Omega(x)^{-1/2}G_0(x,y)\Omega(y)^{-1/2}.
$$

Its square proposes $C_{\rm try}(x,y)=\Omega(x)^{-1} C_0(x,y)\Omega(y)^{-1}$. This pointwise covariance rule is for the conformal Green kernel, or equivalently the symmetric product of the two opposite end weights. A directional charged network link can carry unequal end factors.

### A criterion that fixes the curvature term

Allow the usual local covariant two-derivative real scalar action with constants $m^2,\xi$, so the potential is $m^2+\xi R_4$. Impose that a change of common scale $N=\Omega$, even just a constant rescaling of arbitrary size, preserves the squared-link rule. In the variable $\psi=\Omega\phi$ the constant rescaling requires

$$
\Omega^2 m^2 +6\xi/\ell^2=\ell^{-2}.
$$

Consequently $m^2=0$ and $\xi=1/6$. An alternative on the cover keeps $\Omega=1$ and asks for the link to survive a small lapse change of degree one. The constant-to-degree-one matrix element below requires $1+6\xi=2$, with the same result. These are compatibility principles. A mode whose mass co-varies with $\ell$, higher-derivative actions, or extra curvature fields evade the inference.

This selects the conformal scalar in the stated class. Conformal covariance permits stripping the overall $\Omega^2$ from the spacetime metric with $\psi=\Omega\phi$. In these variables the proposed equal-time covariance is $C_0$ and the metric is $-w^2dt^2+h_0$.

### Exact static compatibility theorem

Use the round volume for operators. The four-curvature of the stripped metric is $6/\ell^2-2\Delta_0 w/w$. Therefore

$$
H=\tfrac12\left(\langle\pi,w\pi\rangle+\langle\psi,K_w\psi\rangle\right),
\qquad
K_w=-\nabla_0\cdot(w\nabla_0)+w/\ell^2-\tfrac13(\Delta_0w).
$$

The last term multiplies the field. For a real pure Gaussian ground state with wave functional proportional to $\exp[-\langle\psi,B\psi\rangle/2]$, the Schrödinger equation requires

$$
B w B=K_w,\qquad C=(2B)^{-1}.
$$

Assume $K_w$ strictly positive when discussing the regular ground state. Its unique positive solution is

$$
B=w^{-1/2}(w^{1/2}K_w w^{1/2})^{1/2}w^{-1/2}.
$$

The proposed square of the link corresponds to $B=P$. Its exact residual is

$$
T=K_w-PwP
=\tfrac12[P,[P,w]]+\tfrac16(\Delta_0w).
$$

For a lapse component $u_j$ of degree $j$ set $\lambda=j(j+2)$. Between levels $n,m$ of $P$ the residual is

$$
T_{nm}=\ell^{-2}\left[\frac{(n-m)^2}{2}-\frac{\lambda}{6}\right](u_j)_{nm}.
$$

This follows by writing $K_w=\{P^2,w\}/2+(\Delta_0w)/6$. Act on the constant mode. The coefficient for $m=1,\ n=j+1$ is $j(j-1)/(3\ell^2)$. Only levels $j=0,1$ survive the zero-residual condition. Conversely a constant couples equal levels and multiplication by a first harmonic only couples adjacent levels. Both give exactly zero residual. Thus on the cover

$$
\boxed{C=C_0 \text{ in the stripped variables}\iff
 w(q)=a+\mathbf b\cdot q,\quad a>|\mathbf b|.}
$$

On the ordinary even projective quotient only constant $w$ remains. In particular a very uneven common conformal factor $\Omega$ can coexist with the exact relation. A distinct pattern in the clock relative to the spatial ruler matters.

When $w=1+\varepsilon u_j$, the correction is explicit,

$$
(\delta B)_{nm}=\frac{(n-m)^2/2-\lambda/6}{\ell(n+m)}(u_j)_{nm},
\qquad
\delta C=-\tfrac12P^{-1}\delta B P^{-1}.
$$

For the first even deformation $j=2$, $(\delta B)_{31}=(u_2)_{31}/(6\ell)$. This is the derivative with respect to $\varepsilon$. It changes a real correlation before any choice of an interacting vertex.

## 4. The trace anomaly from the energy cost of keeping the wrong correlations

Here is the most useful test in this note. Compute a number using only the mismatch between two Gaussian states and then compute it again by the standard curved-spacetime anomaly.

Define the trace-free spatial Hessian

$$
S_{ij}=\nabla_i^0\nabla_j^0 w-\tfrac13 h^0_{ij}\Delta_0w.
$$

On each harmonic the integrated Bochner identity gives
$\int |S_j|^2 dV_0 = 2\lambda(\lambda-3)\|w_j\|_2^2/(3\ell^4)$.
Its kernel is precisely the constant and first harmonics. The same tensor measures tidal curvature. For the static spacetime, or its Euclidean continuation, substitution of the static warped-product curvature into the four-dimensional Weyl tensor gives

$$
\mathcal W_{\mu\nu\rho\sigma}\mathcal W^{\mu\nu\rho\sigma}
=2\Omega^{-4} w^{-2}|S|_0^2.
$$

For example, in the stripped Lorentzian metric the electric Weyl tensor is $S/(2w)$ up to curvature sign convention, and the magnetic part is zero. The spatial metric $h_0$ has constant curvature. This proves that the square is exact precisely for the conformally flat static spacetimes of this class.

### Route A · Short wavelengths of the link state

At finite dimension the energy of a trial Gaussian with precision $P$ is $\frac14\operatorname{Tr}(wP+K_w P^{-1})$. Subtract the exact ground energy and use $K_w=BwB$. Completing the square under the trace gives the positive excess

$$
\frac14\operatorname{Tr}\left[w^{1/2}(B-P)P^{-1}(B-P)w^{1/2}\right].
$$

In the continuum define $E_{\rm ex}(\Lambda)$ by inserting the spectral projector of $P$ onto frequencies $\le\Lambda$ on the **outside of this positive expression**. This fixes the regulator before taking any limit. There is no separate subtraction of two undefined vacuum energies. The claimed equality below concerns a logarithmic coefficient, with no claim about a universal finite part.

For clarity, at high spatial momentum $k$ the principal symbol of $P$ is $|k|_0$. The double commutator in $T$ differentiates $w$ twice along the unit-speed geodesic with initial direction $\hat k$ and contributes the negative of that second derivative. Consequently

$$
\sigma_0(T)=-\tfrac12 S_{ij}\hat k^i\hat k^j,\qquad
\sigma_{-1}(B-P)=-\frac{S_{ij}\hat k^i\hat k^j}{4w|k|_0}.
$$

For the second equality, $B$ and $P$ are positive elliptic operators of order one with identical leading symbol. Subtract their equations. The order-one term in $T$ is absent, forcing the order-zero difference to vanish. At order zero the multiplier of $B-P$ is $2w|k|_0$. The positive operator including $1/4$ now has degree $-3$ symbol

$$
\frac{(S_{ij}\hat k^i\hat k^j)^2}{64 w |k|_0^3}.
$$

The angular average of the numerator in three dimensions is $2|S|^2/15$. Integrating with $d^3k/(2\pi)^3$ gives the radial integral $dk/k$. Equivalently this is the order minus three residue of the operator. The result for a cutoff on **frequency**, rather than on the number of states, is

$$
\boxed{E_{\rm ex}(\Lambda)=\mathcal A\log(\Lambda\ell)+O(1),\qquad
\mathcal A=\frac{1}{960\pi^2}\int_{S^3}\frac{|S|^2}{w}\,dV_0.}
$$

This argument uses the standard symbol calculus on a smooth closed manifold. Boundaries, horizons, actual point sources and nonsmooth metrics require independent analysis.

### Route B · The usual one-loop anomaly

For one real conformal scalar use the convention

$$
\langle T^\mu{}_\mu\rangle=
\frac{1}{(4\pi)^2}\left(\frac{\mathcal W^2}{120}
-\frac{E_4}{360}+b\,\Box R_4\right),
\quad
E_4=\mathrm{Riem}^2-4\mathrm{Ric}^2+R_4^2 .
$$

The coefficient $b$ depends on local counterterms. One check of the fixed coefficients uses the scalar heat kernel of $D=-(\nabla^2+E)$ with $E=-R_4/6$. In the fourth heat coefficient the $R_4^2$ terms sum to $5-60/6+180/36=0$ in units of $1/360$. The remaining quadratic terms are $(2\mathrm{Riem}^2-2\mathrm{Ric}^2)/360$, equal to the Weyl and Euler combination displayed above.

To integrate the local geometric terms identify Euclidean time periodically on the static product and divide by the coordinate period. Its Euler characteristic is zero. The integrated Laplacian also vanishes. This device concerns the local anomaly only and does not replace the ground-state covariance by a thermal one. Since $N\,dV_h=\Omega^4w\,dV_0$,

$$
\boxed{\int N\,dV_h\,\langle T^\mu{}_\mu\rangle
=\frac1{960\pi^2}\int \frac{|S|^2}{w}\,dV_0=\mathcal A.}
$$

Both sides have dimensions of energy in these units. On the smooth even quotient the local formula integrates over one fundamental domain. The zero condition concerns this integrated geometric trace. It does not imply pointwise vanishing of every trace term or of any gauge anomaly.

**Meaning.** The penalty from using the unchanged network square in a tidal geometry contains exactly the usual integrated trace coefficient. We obtained its number on Route A without inserting the anomaly formula. This also exposes an ultraviolet problem with that trial state. Its energy relative to the static ground state diverges when $S\ne0$. Using the corrected $B$ removes this state mismatch. The quantum field still has its ordinary trace anomaly. This calculation does not provide a finite quantum gravity theory.

### An independent harmonic check with no symbol calculus

Let $w=1+\varepsilon u_j$ and write $\overline{u_j^2}$ for the spatial mean. At order $\varepsilon^2$ use the explicit $\delta B$. From the addition theorem and the product of two $SU(2)$ characters,

$$
\sum_{\alpha,\gamma}|\langle n,\alpha|u_j|m,\gamma\rangle|^2
=\frac{nm}{j+1}\overline{u_j^2}
$$

when $|n-m|\le j\le n+m-2$ and $n+m+j$ is even, and zero otherwise. Indeed $\Pi_n(x,y)\Pi_m(x,y)$ is $nm/\operatorname{Vol}^2$ times the sum of the allowed characters, and projection selects $u_j$. For large $n$ the shifts $p=m-n$ run from $-j$ to $j$ by twos. The coefficient of $1/n$ in the energy sum is

$$
\frac{\varepsilon^2\overline{u_j^2}}{16\ell(j+1)}
\sum_{p=-j,-j+2,\ldots,j}\left(\frac{p^2}{2}-\frac{\lambda}{6}\right)^2
=\frac{\varepsilon^2\lambda(\lambda-3)}{720\ell}\overline{u_j^2}.
$$

The Bochner formula gives exactly the same answer. The first even mode $j=2$ has coefficient $\varepsilon^2\overline{u_2^2}/(18\ell)$. See the kit for exact rational checks and a separate nonlinear test.


### A variational way to select the coupling

There is an alternative to the postulate of exact common rescaling in §3. Work at $\Omega=1$ and leave $m^2+6\xi/\ell^2=\ell^{-2}$ fixed at the reference radius. On changing the lapse the residual acquires the multiplication operator $(1/3-2\xi)\Delta_0 w$. Its leading symbol is independent of the direction of $k$. The trace-free part has zero angular mean, so the cross term drops out. Repeating Route A gives

$$
\boxed{\mathcal A_\xi=\mathcal A_{1/6}+
\frac{(\xi-1/6)^2}{8\pi^2}\int\frac{(\Delta_0w)^2}{w}\,dV_0 .}
$$

For any nonconstant smooth positive lapse, among the stable members of this class containing the conformal member, the unique least logarithmic energy mismatch is at $\xi=1/6$. The round spectrum then fixes $m=0$. This criterion works on the even quotient too, where the first harmonics are unavailable. An angle-independent adjustment of the curvature coupling can remove the trace part of the error, but the remaining tidal cost is irreducible within this family. **The minimization criterion itself is a new hypothesis.** There is no inference that the physical selection action already minimizes this quantity.

## 5. What Law I adds

Now use the static reading of the equations in Paper III. Let $G_N$ denote Newton's constant. Write $E_{ij}=\mathrm{Ric}_{ij}(h)-R(h)h_{ij}/3$. The mathematical inputs needed for the next identity are

$$
R(h)=6/\ell^2+16\pi G_N\rho,\qquad
(\nabla_i^h\nabla_j^hN)^{\rm TF}=N E_{ij},\qquad
4\pi G_N\rho_{\rm eff}=\Delta_hN.
$$

Paper III also gives $\rho_{\rm eff}=N\rho+3(1-N)/(4\pi G_N\ell^2)$. The middle equation would change under anisotropic stress. The coefficient just computed is conditional on the same smooth, static metric being used by the scalar. These are substantial restrictions even before solving for matter.

Taking the trace-free part of the conformal change of spatial Ricci and Hessian gives $S_{ij}=2wE_{ij}$ as covariant tensors in these coordinates. Equivalently $\mathcal W^2=8|E|_h^2$. The contracted spatial Bianchi identity gives $\nabla^i E_{ij}=\partial_j R(h)/6$. On a closed leaf,

$$
\int N|E|^2\,dV_h=\int E^{ij}\nabla_i\nabla_jN\,dV_h
=\tfrac16\int R(h)\Delta_h N\,dV_h.
$$

It follows that

$$
\boxed{\mathcal A=\frac{1}{240\pi^2}\int N|E|^2dV_h
=\frac{2G_N^2}{45}\int \rho\,\rho_{\rm eff}\,dV_h .}
$$

This is a relation between the short-distance cost and the two densities already in the gravity work. The effective density integrates to zero. Its overlap with the matter density has to be nonnegative under these equations. If $\mathcal A=0$, $E$ vanishes, hence $R(h)$ and $\rho$ are constant on a connected leaf. Conversely constant density forces zero via the integral. There is no general existence claim here for smooth inhomogeneous solutions with a specified equation of state.

**Weak-field corollary.** Expand about the empty round solution. With $N=1+\Phi$, $(\Delta_0+3/\ell^2)\Phi=4\pi G_N\rho$ at first order. On the even quotient, $\lambda_j=j(j+2)$ and the constant component of $\rho_{\rm eff}$ vanishes. To quadratic order in source amplitude,

$$
\mathcal A^{(2)}=
\frac{2G_N^2}{45}
\sum_{j=2,4,\ldots}\frac{\lambda_j}{\lambda_j-3}\|\rho_j\|_{L^2(h_0)}^2 .
$$

The first even mode gets the same $8/5$ gain as in the R1514 Poisson response. Smooth sources or controlled smearing are essential. Plugging delta functions into the squared density would be undefined. This result constrains the trace only. The full conserved quantum source for Law I requires variation of a renormalized effective action, with boundary conditions, state, and a decision about which rendering variables are held fixed. No cancellation of the gravitational ultraviolet problem has occurred.

## 6. A construction that actually recovers the correction from local comparisons

The positive square-root expression for $B$ answers what the ground state must look like. Here is a second question. Can one get that answer from a local network where nobody has inserted the desired two-point function on the bent geometry?

**Selecting the local operator.** The round link fixes $P$. Suppose we change the clock to $w$ and keep the trial correlations exactly. The required spatial operator would be $PwP$, generally nonlocal. Ask for a real symmetric local second-order replacement with the same principal symbol $w|k|^2$, no additional first-order current, and smallest logarithmic mismatch. It must be $\{P^2,w\}/2+V(x)$. Its residual relative to $PwP$ has high-frequency symbol

$$
V(x)-\tfrac12\,\nabla^2w(\hat k,\hat k).
$$

The derivation of Route A applies to any such smooth real $V$ with positive spatial operator. The coefficient is proportional to the integral of the directional mean square of this symbol divided by $w$. The unique minimizer at each point is the directional mean of the second term, $V=\Delta_0w/6$. This gives exactly $K_w$ when the resulting operator is positive. **No covariant curvature interaction had to be specified in this argument.** The choice of locality, the spatial principal symbol and the least-error criterion do the work. A preferred clock and a prescription for the leading short-distance error are still inputs.

**Eliminating the intermediate records.** Use a finite spatial graph, positive diagonal clock $w$, and the local discretization of $K_w$. For Euclidean time step $\delta$, give adjacent layers of values $x,y$ the weight

$$
\exp\left[-\frac{(y-x)^T w^{-1}(y-x)}{2\delta}
-\frac{\delta}{4}(x^T K_w x+y^T K_w y)\right].
$$

This choice is a real Gaussian comparison law. It uses a new Euclidean time direction. It is not the real-time amplitude rule of §1 by itself. Write its diagonal and negative off-diagonal precision blocks as $A=w^{-1}/\delta+\delta K_w/2$ and $-D=-w^{-1}/\delta$. Summing over the unreported middle of two identical layers simply completes a square,

$$
Q=D(2A)^{-1}D,\qquad A_{\rm next}=A-Q,\qquad D_{\rm next}=Q.
$$

At each step the time thickness doubles. Each elimination also contributes the factor proportional to $\det(2A)^{-1/2}$. Discarding every such factor would lose the information needed for an effective action.

With $K'=w^{1/2}K_w w^{1/2}$ the large-thickness limit is

$$
D_\infty=0,\qquad
A_\infty=w^{-1/2}\sqrt{K'+\delta^2 K'^2/4}\,w^{-1/2}.
$$

Indeed conjugate the blocks by $w^{1/2}$ and diagonalize $K'$. In each scalar channel $A^2-D^2$ is invariant under doubling, $A>D>0$, and $D$ decreases to zero. Sending $\delta$ to zero now gives $B$. A layer between two such halves has covariance $(2B)^{-1}$. Thus the nonlocal answer for the bent leaf can be generated by eliminating local layers with the new selection criterion.

**A numerical check independent of inserting $B$.** Set $\ell=1$ and $w=1+\varepsilon(4\cos^2\chi-1)$. In the rotationally symmetric sector use $\sin\chi\,\psi$ as the variable. Then $P^2$ becomes the ordinary negative second derivative with Dirichlet endpoints. The code builds a tridiagonal graph, estimates the lapse Laplacian from that same graph, and doubles the slab until the two boundary values cease to correlate. For normalized radial states the continuum derivative $(dB/d\varepsilon)_{31}$ must be $1/6$.

| Interior graph points | Result from eliminating layers |
|---:|---:|
| 15 | 0.15993566 |
| 63 | 0.16624410 |
| 255 | 0.16664027 |
| 511 | 0.16666008 |
| Continuum | 0.16666667 |

This is a finite test of the local construction. The remaining question is whether the active records and their counting probabilities require that Gaussian comparison and that least-error prescription. A mathematical mechanism for implementing the prescription is weaker than a derivation of the prescription's physical authority.


## 7. One rule for open and closed comparisons

There is a second way to go beyond specifying a field. It can be tested exactly at finite size. On a finite undirected graph assign a unitary comparison $U_{xy}$ to a step, with $U_{yx}=U_{xy}^\dagger$. Let $A_U$ be the corresponding Hermitian adjacency operator in a representation of dimension $d$. Choose $0<t<1/d_{\max}$, where $d_{\max}$ is the largest graph degree.

A path with two exposed ends contributes the ordered product of its comparisons, with a factor $t$ per step. The sum is

$$
\mathcal G_U=\sum_{r\ge0}t^r A_U^r=(I-t A_U)^{-1}.
$$

Close the ends, sum the internal components, and give a length-$r$ loop $1/r$ for its marked starting position, retaining the usual symmetry weight for repetitions. Allow unordered collections of independent loops. The factorial count gives

$$
\mathcal Z_U
=\exp\left(\sum_{r\ge1}\frac{t^r}{r}\operatorname{Tr} A_U^r\right)
=\det(I-tA_U)^{-1}.
$$

This is an exact generating function. Individual oriented traces can be complex. Their sum is not a classical probability law for paths. The same inverse and determinant follow by introducing one complex Gaussian variable per graph component, with quadratic operator $I-tA_U$. The variable is a way of doing the sum. Deleting a marked edge by differentiating the logarithm recovers the open kernel, $\delta\log\mathcal Z=\operatorname{Tr}[\mathcal G_U\,t\,\delta A_U]$.

This is the sense in which a field can arise from the comparisons. It takes a rule for concatenation and a rule for closed repetitions. It is an additional model for path counting, not an implication of the holomorphic stop rule in §1. The latter is a projector composition at a fixed intermediate date, whereas the walk inverse sums arbitrary lengths.

### The force term appears when a loop has a choice of routes

On a hypercubic lattice with no short winding cycles, the first field-dependent term is the elementary four-step square. Four initial corners and two orientations give

$$
-\log(\mathcal Z_U/\mathcal Z_I)
=2t^4\sum_\square(d-\operatorname{Re}\operatorname{tr}U_\square)+O(t^6).
$$

If one compares the two routes across that square, $U_\square=U_1^\dagger U_2$ and the probability at the destructive output, averaged over a complete input basis and summing final components, is

$$
p_{\rm dark}=\frac{1}{4d}\operatorname{tr}[(U_1-U_2)^\dagger(U_1-U_2)]
=\tfrac12(1-\operatorname{Re}\operatorname{tr}U_\square/d).
$$

Thus the first contribution to the effective action is $4dt^4\sum p_{\rm dark}$. For smooth transport on a lattice of spacing $a$, $U_\square=\exp(i a^2 F_{\mu\nu}+O(a^3))$. The cost of a square starts as $t^4a^4\operatorname{tr}F_{\mu\nu}^2$. In four Euclidean dimensions the sum has the Yang–Mills form. A small loop converts a comparison between two paths into a local cost for curvature.

The inverse determinant is bosonic. An actual chiral fermion determinant has a different sign structure, spin transport, and a potentially nontrivial phase. Small $t$ controls this expansion. It does not prove a continuum limit with light particles. The gauge variables still require their own measure and enough independent dynamics. The lattice calculation is related to established induced gauge theory and Wilson loops.

**A failed construction worth knowing.** If every link is $U_{xy}=g_x^{-1}g_y$ from just one complete frame at each site, each loop telescopes to the identity. A projected comparison can have curvature, but if its curvature starts at second order in variations of just one mean record about a uniform background, the proposed squared curvature starts at fourth order. That does not give a free gauge wave there. Demonstrating arbitrary realizable connections somewhere in the larger model is weaker than showing the right propagating perturbations about the selected background.

## 8. What the anomalies decide in this construction

### Which inconsistencies matter?

- **Gauge symmetry.** If a direction is a pure change of description, the total regulated quantum weight must descend to equivalence classes. A residual gauge anomaly obstructs that. A regulator need not break anomaly-free gauge symmetries. The question is whether a genuine obstruction remains after accounting for all fields and allowed counterterms.
- **Global symmetry.** An axial current can have an anomalous divergence. An 't Hooft anomaly can instead obstruct gauging a global symmetry that is still exact in the absence of backgrounds. A global *gauge* anomaly involves large gauge transformations and can invalidate a proposed gauging.
- **Weyl rescaling.** The trace anomaly is a response to changing the local ruler. In a theory on a physical metric it need not indicate any failure of gauge consistency. If an active-space construction declares the same rescaling to be a gauge redundancy, it owes a demonstration that the full quantum prescription respects it. A $\beta(g) F^2/(2g)$ term is only part of the general trace, with masses and curvature also relevant.

### A compact finite-loop calculation

Use the Paper II choice of a two-dimensional weak space and a three-dimensional factor space. Allow endpoint changes in $S(U(2)\times U(3))$, with the ordinary family realized as the odd exterior algebra of their sum, all in a left-handed convention. The opposite exterior parity supplies the conjugate. These are established representation-theoretic facts once the slots and exterior construction have been chosen.

For a traceless Hermitian generator $H$ on the five slots with eigenvalues $h_i$, let $U=e^{iH}$. The characters obey

$$
\chi_{\rm odd/even}(U)=\tfrac12[\det(I+U)\mp\det(I-U)].
$$

In particular

$$
\boxed{\chi_{\rm odd}/16=\prod_i\cos(h_i/2)+i\prod_i\sin(h_i/2),\qquad
\chi_{\rm even}=\overline{\chi_{\rm odd}}.}
$$

There are several consequences.

1. The real part is $1-\sum_i h_i^2/8+O(H^4)$ after normalization. The weak, color and Abelian fields can acquire a kinetic term from the loop comparison.
2. The imaginary part starts at order five. The linear and cubic moments vanish for every traceless $H$. Polarizing the cubic gives all symmetrized traces $\operatorname{tr}T_a\{T_b,T_c\}=0$ for this chiral family. The linear trace is the local mixed gravitational test. The ordinary large-$SU(2)$ sign test on spin spacetime also passes, because there are four weak doublets counting color. This last test is separate from the character expansion.
3. **At every loop size**, the real comparison cost is identical for the two exterior parities. Even infinitely precise real counts of these loops by themselves cannot say which hand participates. A complex phase can distinguish the representations. That observation alone supplies neither a chiral determinant nor the physical choice of hand.
4. With the equal whole-family trace, $Y=\operatorname{diag}(-1/2,-1/2,1/3,1/3,1/3)$ and $T_3=\operatorname{diag}(1/2,-1/2,0,0,0)$, the relative quadratic weights give $\sin^2\theta_W=3/8$ if the kinetic normalization is set only by this trace at a matching scale. The lepton-only prescription gives $1/4$. Endpoint gauge invariance cannot discard color from the full trace. Neither number is a low-energy prediction without a rule for weighting and running.

Local cancellation already holds within a family. Any number of independent copies passes the same test. The sterile singlet may be removed for the usual Standard Model charges, since it is neutral. An additional gauged $B-L$ changes that question. The third-degree invariant in the active cubic and the chiral trace in a gauge anomaly live on different representations. A surviving geometric cubic does not contradict a vanishing gauge anomaly.

### A positive test as well as a cancellation

A quantum reconstruction should give some nonzero anomalies. Let $j$ be the number of occupied weak slots and $k$ the number of occupied color slots. On the odd sector the ordinary assignment is $Y=-j/2+k/3$. The mixed gravitational trace for an arbitrary unshifted one-slot action is $\operatorname{Tr}_{\rm odd}d\Lambda(H)=8\operatorname{tr}_5 H$, since a given slot appears in eight odd subsets. Thus if the weak slots have weight $-1/2$, the three equal color weights must be $+1/3$ in this representation with no further canceling matter. A common offset in the action on the exterior states changes that conclusion.

Only weak doublets contribute to an insertion of $T_3^2$. There is one lepton doublet at $(j,k)=(1,0)$ and three quark doublets at $(1,2)$. Write $\mathsf B,\mathsf L$ for the usual baryon and lepton numbers. Each doublet contributes $1/2$ times its assigned number. In this normalization

$$
\begin{aligned}
\operatorname{Tr}(YT_3^2)&=\tfrac12(-\tfrac12+3\cdot\tfrac16)=0,\\
\operatorname{Tr}((\mathsf B-\mathsf L)T_3^2)&=\tfrac12(-1+3\cdot\tfrac13)=0,\\
\operatorname{Tr}((\mathsf B+\mathsf L)T_3^2)&=\tfrac12(1+3\cdot\tfrac13)=1 .
\end{aligned}
$$

This last coefficient is the familiar weak contribution to the anomalous global sum. It is a target for a future microscopic measure. An ordinary real loop count cannot by itself establish this chiral Ward identity. The calculation uses the baryon and lepton assignments. It does not derive the physical processes or their rates.


### What would make this into a chiral quantum theory?

An obstruction should be tested on the actual measure constructed from records. Here is a sequence of tests each of which can fail independently.

1. Derive an **oriented** comparison with a positive state space, locality, and the correct relative sign on exchanging two identical excitations. Show which endpoint operations are mere relabelings and which change a physical record.
2. Supply a regulated chiral operator from those comparisons. In a weak background recover the correct chiral spectrum without an unwanted mirror sector. Test infinitesimal Ward identities and the sign under a large $SU(2)$ transformation separately.
3. In the same construction keep the physical axial or global anomaly that should survive. Simply taking an absolute value of a determinant would conceal the phase one set out to examine.
4. Vary the regulated, renormalized functional with respect to the gravity base. Check stress conservation and the trace, then examine how the stationarity equations change if the selected reference is allowed to relax.

The radial graph of §6 settles the free scalar part under the new assumptions. A sharper next test would put actual factor-space comparisons on those same edges, retain all the elimination determinants, and check the spectrum of gauge perturbations while varying the selected reference. A pure change of basis on every site has exactly zero curvature. The network must support more than that to describe a physical gauge field.

## 9. How to check this note

Run `OPENBLAS_NUM_THREADS=1 python Active-Fields-Checks.py` (or set the thread count separately) with NumPy and SciPy. The kit includes the recorded output. The test of the nonlinear coefficient uses $\ell=1$, $x=\cos\chi$, $w=1+e(4x^2-1)$. Fixed angular momentum blocks on the two-spheres reduce multiplication by $x$ to the Gegenbauer recurrence. The code computes the exact positive matrix square root in each truncated block, checks $BwB=K_w$, and compares the high-mode energy shells with numerical angular integration of $|S|^2/w$. An extra buffer tests sensitivity to truncation.

| $e$ | Integrated curvature coefficient | Mode 80 times its energy increment |
|---:|---:|---:|
| $0.14$ | 0.00117907124 | 0.00117922 |
| $-0.11$ | 0.00063992234 | 0.00064003 |

The separate density check solves the trace-free spatial equation with $\Omega^{-1}=1+cx^2$, $w''=2w(\Omega^{-1})''/\Omega^{-1}$. It defines the two densities from $R(h)$ and $\Delta_hN$ and verifies the integrated identity. It does not impose a material equation of state or all remaining field equations. The finite checks cover selected identities. They cannot establish uniqueness of a physical completion or the existence of a chiral continuum theory.

### Sources and context

The archive supplies the starting formulas listed at the beginning. The checks and conditional connections in this note are independent calculations. These references provide the standard ingredients, not independent verification of the proposed links between them.

- Cho and Hu, [Noise kernels of stochastic gravity in conformally-flat spacetimes](https://arxiv.org/abs/1407.3907), for Einstein-universe two-point functions.
- Vassilevich, [Heat kernel expansion: user's manual](https://arxiv.org/abs/hep-th/0306138), especially the fourth coefficient and conformal anomaly. Duff, [Weyl, Pontryagin, Euler, Eguchi and Freund](https://arxiv.org/abs/2003.02688), for four-dimensional conventions.
- Ponge, [Pseudodifferential Operators](https://raphaelponge.org/wp-content/uploads/2025/05/psidos.pdf), for symbols and complex powers. Várilly, [Dirac Operators and Spectral Geometry](https://www.impan.pl/swiat-matematyki/notatki-z-wyklado~/varilly_dosg.pdf), for the residue and logarithmic trace.
- Bilal, [Lectures on Anomalies](https://arxiv.org/abs/0802.0634). Witten, [An SU(2) anomaly](https://doi.org/10.1016/0370-2693(82)90728-6), for the independent large-transformation test. See also [electroweak baryon and lepton number violation, §2.2](https://arxiv.org/abs/hep-ph/0502169).
- Baez and Huerta, [The Algebra of Grand Unified Theories](https://arxiv.org/abs/0904.1556), for the exterior construction. Kazakov and Migdal, [Induced QCD at Large N](https://arxiv.org/abs/hep-th/9206015), for related induced gauge theory.


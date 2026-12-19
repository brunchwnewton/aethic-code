# Spin, scrubbing and the selected reference

**A derivation for Ajax Benander and Claude Fable · 19 December 2026**  
Companion to R1402, especially Propositions 6, 15, 30, 38, 44 and 53. The signs below use the paper's convention that the Hermitian product is linear in its second slot. Reversing the complex orientation conjugates the phases.

## The result in plain language

Take one fixed underlying probe. Move the reference from which it is rendered. Ask two questions about that same small move.

1. Does the probe make the new reference more or less likely under the paper's isotropic sampling model?
2. How much does the probe's lift turn relative to parallel comparison?

The answers are the two quadratures of **one complex number**. To turn the first question into the second, rotate the direction of the proposed reference change by the model's complex structure and include a normalization factor. Consequently the selected reference is exactly where the weighted phase drifts cancel for **every** possible infinitesimal change of reference.

There is a second result. The drift depends on the individual probe, but the accumulated phase around a closed reference loop is the same for all fixed probes under the projected transport defined here. Three changing weights provide an exact example where all the instantaneous spin rays coincide and the common phase is $-\pi/4$. The mere act of consulting the rendering again at the starting reference gives the original reading. A transported comparison is needed to detect any difference.

The mathematical inputs are R1402's cubic, marked reference and complex orientation, the stated reference metric and the prescribed weighted null lines. The physical choice of records, the path of the weights and the transport implemented by matter remain separate questions.

## 1. The two circles belong in a single comparison

Write $\langle v,w\rangle=v^\dagger Jw$ with $J=\operatorname{diag}(1,1,-1)$. A reference is the negative line of a unit vector $T$. A spin direction at this reference is a positive line in $T^\perp$ represented by a unit $z$. Thus

$$
\langle T,T\rangle=-1,\qquad \langle z,z\rangle=1,\qquad \langle T,z\rangle=0 .
$$

For this note $z$ denotes the draft's ambient $\hat z$, unless two-component coordinates are explicitly used. The base of all such pairs of lines is the six-real-dimensional space of a reference and a spin ray in its tangent space. The reference varies in the complex hyperbolic plane $B=\mathbb{CH}^2$. At each reference the possible spin rays form a $\mathbb{CP}^1$.

What has a phase? A unit tangent vector mapping the negative line into the positive line. Equivalently it is the map $T\mapsto z$ in $\operatorname{Hom}(\mathbb CT,\mathbb Cz)$. Under changes of representatives $T\to e^{i\alpha}T$, $z\to e^{i\beta}z$ its phase changes by $\beta-\alpha$. A common turn cancels.

The normalized connection forms of the two lines are $a_-=-\Im\langle T,dT\rangle$ and $a_+=\Im\langle z,dz\rangle$. The minus sign on the first is required by its negative norm. The induced relative connection is

$$
\boxed{\mathcal A=a_+-a_-=\Im\big(\langle z,dz\rangle+\langle T,dT\rangle\big).}
$$

It transforms by $\mathcal A\mapsto\mathcal A+d(\beta-\alpha)$. In a periodic choice of lift, parallel comparison around a loop of lines gives $\exp(-i\oint\mathcal A)$. At fixed $T$ this is exactly R1402's spin connection $\eta$ and its phase $-\Omega/2$. A varying reference contributes twice to the problem, through the negative line and through the changing positive line.

The distinction between the two original circles still matters. The reference ball admits a global unit section. The Hopf circle over the sphere of spin rays has curvature integral $2\pi$ and cannot have a global section. The construction above compares the two line bundles on a common space.

### Why this choice has force

Take the relative circle bundle just defined and demand invariance under the connected $SU(2,1)$ action. Two invariant connections on it would differ by an invariant real one-form on the base of pairs of lines. At a chosen pair the diagonal determinant-one phase rotations fix both lines. They rotate each of the three off-diagonal complex tangent directions by a nontrivial character. No nonzero covector is fixed by all these rotations. Hence the relative connection above is unique **on this bundle under this symmetry**. Choosing a different representation of the two phase circles would change the question.

### Directly in the cubic

Use $B_{\!D}(X,Y)=\tfrac12\operatorname{tr}XY$, the pairing reconstructed from the cubic. In R1402 notation

$$
C_T=\mathbf1+3TT^\dagger J,\qquad O=zT^\dagger J+Tz^\dagger J.
$$

A reference change represented by $u\in T^\perp$ has $dC_T(u)=3O_u$. Thus the reference metric is $-B_{\!D}(dC_T,dC_T)/9$. The odd complex structure $I$ sends $O_z$ to $O_{iz}$. Projecting $dO$ onto the odd part removes its even terms and gives

$$
\boxed{\mathcal A=-B_{\!D}(IO,dO).}
$$

Indeed the component of the odd derivative in the direction of $iz$ has coefficient $\Im\langle z,dz\rangle+\Im\langle T,dT\rangle$. This yields the relative connection from the same marked cubic data that give the real metric and the clock, once a sign of $I$ is chosen.

## 2. Curvature and the clock

Complete $T,z$ to an orthonormal triple $T,z,w$ with $w$ positive. Introduce complex one-forms $p=\langle z,dT\rangle$, $q=\langle w,dT\rangle$, $r=\langle w,dz\rangle$. Then

$$
dT=i a_-T+zp+wq,\qquad dz=T\bar p+i a_+z+wr .
$$

Differentiate the boxed connection, using the negative norm of $T$ in the second expression. The result is

$$
\boxed{d\mathcal A=\Im\left(2\bar p\wedge p+\bar q\wedge q+\bar r\wedge r\right).}
$$

Here $\Im(\bar p\wedge p)=2\,d x\wedge d y$ when $p=dx+i\,dy$. At a point, the three planes of independent infinitesimal changes have a simple interpretation.

| Change | Nonzero component | Curvature per unit oriented area |
|---|---|---|
| Move the reference along the chosen complex direction, keeping the ray parallel | $p$ | 4 |
| Move it along the perpendicular complex direction, keeping the ray parallel | $q$ | 2 |
| Turn the spin ray at a fixed reference | $r$ | 2 |

These are the normalizations of the paper. The ratio $2:1:1$ comes from the shared pair of lines. The direction that moves them against one another contributes to both terms.

The curvature is nondegenerate on the six-dimensional base. On its seven-dimensional unit circle bundle, $\mathcal A\wedge(d\mathcal A)^3$ never vanishes, so $\mathcal A$ is a contact form. Its distinguished direction, the Reeb vector, is exactly the unit phase turn $z\mapsto e^{i\tau}z$. It satisfies $\mathcal A(\partial_\tau)=1$ and $\iota_{\partial_\tau}d\mathcal A=0$. This gives another characterization of the isotropic clock in §5. The choice of a real time parameter, its rate and an energy function are still external. Varying the geometric term $-\hbar\int\mathcal A$ alone with endpoints fixed gives only motion in this kernel. Extra dynamics is needed for a nontrivial projected path.

## 3. The selection cost is the other quadrature of the phase

Fix a nonzero null vector $N$ up to constant complex rescaling. Write

$$
f_N=-\langle T,N\rangle,\qquad Z_N=N/f_N=T+z_N,\qquad b_N=\log|f_N|^2 .
$$

The fixed data are the null line and the current reference. The normalization ties the phases of $T$ and $z_N$ together. It specifies a section of the relative circle bundle. Let $\mathcal A_N$ denote the pullback of $\mathcal A$ to this section. For a reference displacement $u\in T^\perp$ choose the phase of $T$ instantaneously so that $dT=u$. Put $p_N=\langle z_N,u\rangle$. Directly,

$$
\frac{df_N}{f_N}=-\bar p_N,\qquad
dz_N=\bar p_N(T+z_N)-u .
$$

It follows that

$$
\boxed{
 db_N(u)=-2\Re p_N,\qquad
 \mathcal A_N(u)=-2\Im p_N,\qquad
 db_N+i\mathcal A_N=-2\langle z_N,dT\rangle .}
$$

In the cubic these are $\tfrac23B_{\!D}(O_{z_N},dC_T)$ and $\tfrac23B_{\!D}(I O_{z_N},dC_T)$ respectively. Let $Iu=iu$ on the reference tangent space and define $d^c b(u)=-db(Iu)$. Then

$$
\boxed{\mathcal A_N=d^c b_N=\tfrac12\,d\log P_T(N)\circ I.}
$$

The last equality uses the density $P_T(N)=|f_N|^{-4}$ for the representatives normalized at the origin as in Proposition 44. A different constant representative changes $b_N$ by a constant and leaves all derivatives intact. The score is the differential of the log of that density. The phase drift equals half the score evaluated on the quarter-turned displacement.

For fixed weights $w_i>0$ of sum one and the cost $\mathcal F=\sum_i w_i b_{N_i}$ this gives

$$
\boxed{
d\mathcal F=0
\quad\Longleftrightarrow\quad
\sum_i w_i\mathcal A_{N_i}=0\ \text{as a one-form}
\quad\Longleftrightarrow\quad
\sum_i w_i z_{N_i}=0 .
}
$$

This is an exact restatement of selection as balance of phase drifts along **every** possible infinitesimal scrub. Cancellation only along the actual path would be weaker. Conversely, if one requires a potential whose quarter-turned differential is this particular fixed-probe connection, it is $b_N$ up to a constant. Curvature alone would leave much more freedom.

One qualification to Claude's summary matters. Combine repeated null lines first. Every resulting weight below one half gives a **unique** finite minimizer. Two equal half-weights give a geodesic of minimizers. One half and at least two other positive atoms give an unattained infimum. An atom above one half makes the cost unbounded below.

### Two consequences for stiffness and information

At fixed weights the Hessian formula in R1402 gives, for every $u$,

$$
\operatorname{Hess}\mathcal F(u,u)+\operatorname{Hess}\mathcal F(Iu,Iu)=4\|u\|^2 .
$$

A soft direction has a correspondingly stiff quarter-turned partner. This is the same identity as $dd^c\mathcal F=4\omega_B$ evaluated on $(u,Iu)$, with $\omega_B(u,v)=\Im\langle u,v\rangle$.

Under the proposed isotropic distribution at $T$, $z_N$ is uniform on a real unit three-sphere. Its real second moment is the identity divided by four. The score is $4\Re\langle z_N,u\rangle$, so the Fisher metric is $4g_B$, whereas $\mathbb E[\mathcal A_N(u)\mathcal A_N(v)]=g_B(u,v)$. These are population identities. A finite weighted sample at a stationary reference has zero first moment and can still have anisotropic second moments.

For context, proportionality of the Fisher metric from Poisson kernels on rank-one symmetric spaces is known. See [Itoh and Shishido, 2008](https://doi.org/10.1016/j.difgeo.2007.11.027) and the work on the relation of barycenters and information geometry by [Itoh and Satoh, 2015](https://doi.org/10.3390/e17041814). The constants and the relation to the particular lifted comparison above are derived here in R1402 conventions. This note makes no claim of historical priority.

## 4. The same curvature for every fixed probe

Along a fixed null line, $d(T+z_N)$ is proportional to $T+z_N$, so $r=-q$ in §2. The curvature becomes

$$
\boxed{d\mathcal A_N=4\omega_B\quad\text{for every fixed }[N].}
$$

One can check the sign independently in the ball chart $T=(\zeta,1)/\sqrt{1-|\zeta|^2}$. Put

$$
\lambda=\Im\langle T,dT\rangle
=\frac{\Im(\zeta^\dagger d\zeta)}{1-|\zeta|^2},\qquad
\mathcal A_N=2\lambda-2d\arg f_N .
$$

The phase of $f_N$ admits a continuous branch on the ball because it never vanishes. The two terms on the right change by opposite amounts if the representative of $T$ is rephased. For any closed reference loop let $\psi=\oint\lambda$ as in Proposition 53. Then

$$
\boxed{H_N=\exp(-i\oint\mathcal A_N)=e^{-2i\psi}.}
$$

This compares three operations.

| What is carried around the loop? | Result |
|---|---|
| Recompute the lift from the same null line at the final reference | The original rendering |
| Parallel transport within the moving complex line of that rendered probe, projecting the covariant derivative onto the line | $e^{-2i\psi}$ |
| Transport the full tangent frame freely by the Levi-Civita connection | $h\in U(2)$ with $\det h=e^{-3i\psi}$ |

Two fixed probes following the same closed path have **zero differential phase** from the second operation. Comparing one with another on the same path cannot reveal the common turn. A different reference path, a separately transported standard, or a different transport prescription is needed. A free frame can rotate its axes even when its determinant is one. The numbers two and three here come from different representations of transport. No statement about particle generations follows.

### Recovering the loop from the tied comparison table

Let $a_{ij}=\langle z_i,z_j\rangle$ and $\theta_{ij}=\arg(1-a_{ij})$ for distinct fixed probes. The real part of $1-a_{ij}$ is positive, so there is a single smooth choice of angle. The recentering formula of R1402 gives

$$
1-a_{ij}=\frac{-\langle N_i,N_j\rangle}{\bar f_i f_j},
\qquad
\mathcal A_i-\mathcal A_j=-2d\theta_{ij}.
$$

Now vary the weights around a closed path, always using the instantaneous stationary reference, and keep the underlying null lines fixed. At each point the balance equation of §3 uses a variation of the reference **holding the current weights fixed**. It follows for any one probe $j$, even a probe of zero weight, that

$$
\boxed{
\mathcal A_j=2\sum_{i\ne j}w_i d\theta_{ij},\qquad
\psi=\sum_{i\ne j}\oint w_i\,d\theta_{ij}
=-\sum_{i\ne j}\oint\theta_{ij}\,dw_i .}
$$

The first equality is on the path, the latter two are for the closed loop using the ball section. The different choices of $j$ must agree. This is a consistency check from the **time-ordered complex overlaps and the weights alone**. Each instantaneous weighted mean drift vanishes. Integrating an individual drift can still give a nonzero result because the coefficients of the mean change. Holding the weights fixed at a unique minimum would leave the reference stationary.

## 5. An exact loop with identical spin rays

Take three null vectors $N_k=(a_k,0,1)$ with $a_k=e^{2\pi i k/3}$, $k=0,1,2$. Move the reference on the disk $\zeta=(\rho e^{i\theta},0)$, $0\le\theta\le2\pi$, with $\rho=1/\sqrt{17}$. Write $v=\rho e^{i\theta}$, $x_k=\Re(\bar a_k v)$, $U=1+\rho^2$. Prescribe the weights

$$
w_k(\theta)=\frac{(U-2x_k)(U+4x_k)}{3(1-\rho^2)^2}.
$$

In a natural frame of the disk the three lifts have coordinates $(u_k,0)$ where $u_k=(a_k-v)/(1-\bar v a_k)$. In particular **all three spin transition probabilities are one at every instant**.

To verify selection, note that $\sum x_k=0$, $\sum x_k^2=3\rho^2/2$ and $U-2x_k=|a_k-v|^2$. These imply $\sum w_k=1$. Both factors are positive since $U>4\rho$. Using

$$
|a_k-v|^2 u_k=a_k-2v+v^2\bar a_k,\qquad
\sum x_k a_k=3v/2,
$$

gives $\sum w_k u_k=0$. For a zero sum of three distinct unit directions with positive weights no one weight can reach one half, by the equality condition in the triangle inequality. Theorem 43 therefore makes this the unique selected reference at each step. The weights have generated the loop without an assumed dynamical law for them.

Integration is elementary. The two phases and the free frame in the disk-adapted basis are

$$
\psi=\frac{2\pi\rho^2}{1-\rho^2}=\frac{\pi}{8},\qquad
H_N=e^{-i\pi/4},\qquad h=\operatorname{diag}(e^{-i\pi/4},e^{-i\pi/8}).
$$

For example, the positive unit vectors $(1,0,\bar v)/\sqrt{1-\rho^2}$ and $(0,1,0)$ are a periodic orthonormal frame. Their connection matrix on the tangent bundle is diagonal with entries $2i\lambda,i\lambda$. This proves the free transport formula. The first vector is tangent to the complex disk, the second transverse. The first phase coincides numerically with the spin octant in R1402 because of the chosen radius. Varying the radius changes it continuously.

Thus even a constant table of spin transition probabilities can accompany nontrivial reference transport. The tied overlaps retain the phase data needed in §4. Complex conjugation reverses the signed phase while preserving every transition probability and all weights.

## 6. What the marker must carry

A two-component spin frame can change by any $h\in U(2)$ under scrubbing. For the complement $z_\perp=\varepsilon\bar z$ in R1402,

$$
(hz)_\perp=(\det h)^{-1}h z_\perp .
$$

This follows by expanding the two-by-two identity $h\varepsilon h^{\mathsf T}=(\det h)\varepsilon$. Consequently the family in Proposition 38 transforms by

$$
\boxed{\Psi_s(hz)=
\left[h\otimes\operatorname{diag}(1,(\det h)^{-1})\right]\Psi_s(z).}
$$

For a marker transported so that the family retains its form for every $z$, the two marker labels must acquire the relative phase $+3\psi$ around the loop, up to the stated conventions and a common phase. In bundle terms the second label takes values in the dual of the determinant line of the tangent bundle. This follows if both components occur and the marker is required to transform covariantly with the family. A separately held laboratory marker is a different physical prescription.

With this induced transport the internal comparison has covariant line element

$$
g_{\rm internal}=|r|^2+(1-s^2)\mathcal A^2 .
$$

Indeed the two covariantly differentiated spin columns have equal norm squared $|r|^2+\mathcal A^2$ and opposite imaginary overlaps with themselves. The joint imaginary overlap is $s\mathcal A$. Subtracting its square gives the result. At fixed $T$ this is exactly the metric highlighted in R1402. Along a fixed probe, it becomes $|q|^2+4(1-s^2)(\Im p)^2$. It measures the change of the internal state relative to the transported frame. It assigns no universal spatial metric to the apparatus or to the other particles.

### A way to tell the prescriptions apart

Use the disk loop above, start with $z=e_1$ in the adapted frame, and compare the transported joint ray with the starting joint ray. The table gives squared overlaps, with $\mathcal D^2=1-s^2$.

| Prescription | Return probability | At $s=0$, $\psi=\pi/8$ |
|---|---|---|
| Recompute the original state at the returned reference | $1$ | $1$ |
| Freely carry the spin frame, hold the marker fixed | $1-\mathcal D^2\sin^2(\psi/2)$ | $0.96193977$ |
| Freely carry the spin frame and transform the marker to preserve the family | $1-\mathcal D^2\sin^2(2\psi)$ | $0.5$ |

For the second row the two amplitudes acquire phases $-2\psi,-\psi$. For the third they acquire $-2\psi,+2\psi$. Taking the squared modulus of the weighted sum with weights $t=(1+s)/2$ and $1-t$ gives the table. An independent rephasing of the two marker states would change the comparison, so a stable marker calibration is essential.

These are alternative model calculations. They become an experimental prediction only after specifying a physical way of changing the reference, preparing the joint system, transporting the marker and comparing it on return. A passive change of coordinates by itself cannot change a measured probability.

**Recommendation for the paper.** Put the identities $\mathcal A_N=d^c b_N$ and $\sum w_i\mathcal A_i=0$ in the main text after the likelihood. Use the loop as a short example. Reserve the marker prescriptions for the discussion. The next physical question is which comparison a material record can retain through a change of localization.

## Reproducible checks

The self-contained Python block below requires NumPy. In a 4,096-point discretization the three weights stay between approximately $0.05152$ and $0.47461$. The reference phase from each of four choices of comparison is $0.392699081698724$ radians. Independent normalized overlap products give projected phases within $4\times10^{-7}$ radians of $-\pi/4$. The code also checks the cubic identity, the quarter-turned differential and marker covariance in 250 random configurations. The checks verify conventions and examples, while the arguments above give the identities.

~~~python
"""Reproduce the loop and table in Spin, scrubbing and the selected reference."""
import numpy as np

steps = 4096
theta = np.arange(steps) * (2*np.pi/steps)
radius = 1/np.sqrt(17)
v = radius*np.exp(1j*theta)
a = np.exp(2j*np.pi*np.arange(3)/3)
x = (v[:,None]*a.conj()).real
U = 1 + radius**2
weights = (U-2*x)*(U+4*x)/(3*(1-radius**2)**2)
lifts = (a-v[:,None])/(1-v[:,None].conj()*a)
check = np.testing.assert_allclose
check(weights.sum(axis=1), 1, atol=1e-14)
check(np.sum(weights*lifts, axis=1), 0, atol=1e-14)
assert weights.min() > 0 and weights.max() < 0.5

# Differentiate smooth periodic fields with a spectral derivative.
def derivative(field):
    k = np.fft.fftfreq(steps, 1/steps)
    shape = (steps,) + (1,)*(field.ndim-1)
    return np.fft.ifft(np.fft.fft(field, axis=0)*(1j*k).reshape(shape), axis=0)

def integral(field):
    return 2*np.pi*field.mean(axis=0)

J = np.array([1., 1., -1.])
def inner(u, w):
    return np.sum(u.conj()*J*w, axis=-1)

# Three selecting probes in the disk and a fourth outside, of weight zero.
probes = np.vstack([np.column_stack([a, 0*a, np.ones(3)]), [0,1,1]])
scale = 1/np.sqrt(1-radius**2)
T = scale*np.column_stack([v, 0*v, np.ones(steps)])
f = -T.conj()@(J*probes).T
z = probes/f[:,:,None] - T[:,None,:]
lam = inner(T, derivative(T)).imag
A = inner(z, derivative(z)).imag + lam[:,None]
check(np.sum(weights*A[:,:3], axis=1), 0, atol=1e-10)
phase = integral(lam)
check(phase, np.pi/8, atol=1e-12)
check(integral(A), np.full(4, np.pi/4), atol=1e-11)

# Reconstruct the same loop phase from all four choices of comparison.
gram = (z.conj()*J)@z.transpose(0,2,1)
check(abs(gram[:,:3,:3]), 1, atol=1e-12)
angles = np.angle(1-gram+np.eye(4))
dangles = derivative(angles).real
check(A[:,:,None]-A[:,None,:], -2*dangles, atol=1e-10)
recovered = integral(np.einsum('nij,ni->nj', dangles[:,:3,:], weights))
check(recovered, np.full(4, phase), atol=1e-11)

# Independently take products of normalized receiving overlaps.
def discrete_holonomy(V):
    num = inner(np.roll(V,-1,axis=0), V)
    den = -inner(np.roll(T,-1,axis=0), T)
    u = num/den[:,None]
    return np.prod(u/abs(u), axis=0)

E1 = scale*np.column_stack([np.ones(steps), 0*v, v.conj()])
E2 = np.tile([0,1,0], (steps,1))
check(discrete_holonomy(z), np.full(4,np.exp(-2j*phase)), rtol=0, atol=5e-7)
frame = discrete_holonomy(np.stack([E1,E2],axis=1))
check(frame, np.exp(-1j*phase*np.array([2,1])), rtol=0, atol=5e-7)

# Direct spin and marker calculation for the three prescriptions.
h = np.diag(np.exp(-1j*phase*np.array([2,1])))
marker = np.diag([1,1/np.linalg.det(h)])
def state(z, s):
    perp = np.array([-z[1].conjugate(),z[0].conjugate()])
    return np.column_stack([z,perp]).dot(np.diag(np.sqrt([(1+s)/2,(1-s)/2]))).ravel()

for s in np.linspace(-1,1,21):
    start = state(np.array([1.,0.]),s)
    lab = np.kron(h,np.eye(2))@start
    carried = np.kron(h,marker)@start
    check(carried, state(h[:,0],s), atol=1e-14)
    check(abs(np.vdot(start,lab))**2, 1-(1-s*s)*np.sin(phase/2)**2)
    check(abs(np.vdot(start,carried))**2, 1-(1-s*s)*np.sin(2*phase)**2)
    if s == 0:
        print("Return probabilities", 1, abs(np.vdot(start,lab))**2,
              abs(np.vdot(start,carried))**2)
print("Reference loop phase", phase, "from comparisons", recovered)
print("Projected phases from discrete overlaps", np.angle(discrete_holonomy(z)))
print("Weight range", weights.min(), weights.max())

# Check the quarter turn directly, away from the special disk.
rng = np.random.default_rng(1402)
def unit():
    v = rng.normal(size=2)+1j*rng.normal(size=2)
    return v/np.linalg.norm(v)

def odd(T, y):
    return (np.outer(y,T.conj())+np.outer(T,y.conj()))*J

def pairing(X, Y):
    return np.trace(X@Y).real/2

def log_cost(t, n):
    return np.log(abs(inner(t,n))**2)

for trial in range(250):
    b = unit()*rng.uniform(0,0.7)
    t = np.r_[b,1]/np.sqrt(1-np.vdot(b,b).real)
    n = np.r_[unit(),1]
    y = n/(-inner(t,n))-t
    u = np.r_[unit(),0]
    u += t*inner(t,u)
    u /= np.sqrt(inner(u,u).real)
    dy = np.conj(inner(y,u))*(t+y)-u
    direct = inner(y,dy).imag
    check(direct, -2*inner(y,u).imag, atol=1e-12)
    check(direct, -pairing(odd(t,1j*y), odd(u,y)+odd(t,dy)), atol=1e-12)
    eps = 1e-5
    hi = np.cosh(eps)*t + 1j*np.sinh(eps)*u
    lo = np.cosh(eps)*t - 1j*np.sinh(eps)*u
    check(direct, -(log_cost(hi,n)-log_cost(lo,n))/(2*eps), atol=1e-8)
    h_rand = np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    k_rand = np.diag([1,1/np.linalg.det(h_rand)])
    z0, s0 = unit(), rng.uniform(-1,1)
    check(np.kron(h_rand,k_rand)@state(z0,s0), state(h_rand@z0,s0), atol=1e-12)
print("Quarter-turn, cubic and marker checks passed on 250 random cases")
~~~

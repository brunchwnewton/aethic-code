# The eight-dimensional metric in P1

*Projective Gravity · P1.0 · Paired geometry and the selected gravitational base*

**The doubled geometry survives.** It describes a position and a source that can both vary. Fixing the source gives one four-dimensional representation. Law I then identifies the two partner readings within that representation. This is where the eight-dimensional model and the four-dimensional gravitational action meet.

**What changed?** In the extension introduced in [Mass descent §4](Mass-Descent.html#profiles), one radial coefficient changes in both blocks. The full tensor, its inverse and its curvature can be compared directly with the [earlier metric](Doubled-Leaf-Metric-Original.html). This is one choice of eight-dimensional extension. Law I(a–c) does not select it uniquely.

## 1. Coordinates and roles

| Row | Coordinates | Ordinary interpretation |
|---|---|---|
| First | $(\tau,\sigma,y,\varphi)$ | Event, with $r=\ell\sigma$ and $\ell\sinh y=-a\cos\theta$ on the rotating leaf |
| Second | $(\tilde\tau,\alpha,\eta,\tilde\varphi)$ | Source, with $|Q|=\ell\sin\alpha$, $a=\ell\sinh\eta$, $M=\ell\lambda\sin(2\alpha)/2$ on the primary branch |

Write $X=\sigma+iy$ and $Y=\alpha+i\eta$. The chart has eight real dimensions. Before conditioning, $y$ and $\eta$ vary independently. With $\eta$ fixed, $y$ encodes the ordinary polar angle. Use physical angular coordinates to take the zero-spin limit on the leaf.

$$
\begin{gathered}
s=\sin^2\sigma,\quad t=\sin^2\alpha,\quad
h=\sinh^2y,\quad j=\sinh^2\eta,\\
S=s+h,\qquad T=t+j,\qquad U=j-h .
\end{gathered}
$$

Work on $S,T>0$ and $U\ne0$. The ordinary chamber is $U>0$. Under row exchange $E$, $S$ and $T$ swap, and $U$ reverses sign. In the chamber $U<0$ read the second row as the selected row.

## 2. Two blocks, one interval

Define $k=d\tau+h\,d\varphi$, $\tilde k=d\tilde\tau+j\,d\tilde\varphi$. The next section specifies $D$. Set $N=D+h$ and $V=D+j$.

$$
\boxed{\frac{ds^2}{\ell^2}=\mathbb G[D]=g+b}
$$

$$
g=2k\,d\sigma-\frac{V}{S}k^2+
 S\left[\frac{dy^2}{U}
 +U\left(d\varphi-\frac{k}{S}\right)^2\right],
$$

$$
b=2\tilde k\,d\alpha-\frac{N}{T}\tilde k^2-
 T\left[\frac{d\eta^2}{U}
 +U\left(d\tilde\varphi-\frac{\tilde k}{T}\right)^2\right].
$$

The opposite sign is already included in $b$. Products of differentials are symmetric. This is the original advanced chart on the doubled space. Transform to circular coordinates **after fixing the source** to use the antipodal map of §4.

## 3. Which radial coefficient?

The older comparison function was called $K_\lambda$ on the metric page and $D$ in the calculation notes. Below, $D_0$ denotes its old value at the same coupling $\lambda=\cosh\xi$.

$$
D_0=s+t-2st-\tfrac{\lambda}{2}\sin2\sigma\sin2\alpha.
$$

In $U>0$, choose a normalized profile $P$ and set

$$
\boxed{D_+=s+t-2st-\lambda\sin2\alpha\,P(\sigma).}
$$

In $U<0$ use $D_-(\sigma,\alpha)=D_+(\alpha,\sigma)$, carrying the profile settings along with the exchange. The common value in the chosen chamber supplies **both** $N$ and $V$.

| Profile | $P(\sigma)$ for $U>0$ | Meaning |
|---|---|---|
| Earlier local solution | $\sin\sigma\cos\sigma$ | Reproduces $D_0$. The mass term reverses at the antipode. |
| Analytic P1 example | $\sin\sigma\cos2\sigma$ | Even under $\sigma\mapsto\pi-\sigma$. Requires extra material stress. |
| Two-cap P1 example | $\sin\sigma\,[(1-H)\lvert\cos\sigma\rvert+H\cos2\sigma]$ | Exact old north cap, its reflection at the south cap, analytic equatorial belt. |

For the two-cap example $H=H(\sin\sigma)$ rises smoothly from zero to one between fixed radii $x_0,x_1$. It is identically one near the equator. Thus the absolute value produces no cusp. See the [step function and radial bounds](Mass-Descent.html#profiles). The old tangent comparison and half-angle formulas alone generate $D_0$. The P1 response needs the specified change of profile.

### What moves in the tensor?

Put $\delta D=D-D_0$. Subtracting the two line elements in the same coordinates gives

$$
\boxed{\mathbb G[D]-\mathbb G[D_0]=
-\delta D\left(\frac{k^2}{S}+\frac{\tilde k^2}{T}\right).}
$$

For example, $g_{\tau\tau}$ changes by $-\delta D/S$ and $b_{\tilde\tau\tilde\tau}$ by $-\delta D/T$. Neither polar coefficient changes. The metric still has no components with one index in each row. The change is a rank-two tensor wherever $\delta D\ne0$, built from two mutually orthogonal null one-forms. For the two-cap profile, in the unmodified north cap the whole eight-dimensional metric agrees locally with the earlier one.

## 4. The four-dimensional check

On $U>0$ freeze $\alpha,\eta$ and quotient the two complementary translations. Let $q^2=t$, $a_*^2=j$, $m=\lambda\sin2\alpha/2$. The radial coefficient of the selected metric is exactly

$$
V=\sin^2\sigma+a_*^2+q^2\cos2\sigma-2mP(\sigma).
$$

This is the dimensionless $\Delta$ of [the rotating derivation](Mass-Descent.html#rotating), with $w=-2mP$. For either P1 example $V(\pi-\sigma)=V(\sigma)$. In physical circular coordinates the partner map fixes the circular time, sends $(\sigma,\theta)$ to $(\pi-\sigma,\pi-\theta)$ and adds $\pi$ to the azimuth. The metric descends. The aligned electromagnetic field reverses sign and its stress descends.

**What does the other row see?** Keep $U>0$ and instead hold the first row fixed. Rewriting the same $D_+$ gives

$$
D_+=t+s\cos2\alpha-\tilde m_{\mathrm{eff}}\sin2\alpha,\qquad
\tilde m_{\mathrm{eff}}=\lambda P(\sigma).
$$

For these profiles, with fixed transition settings, the complementary radial dependence still has the older sine form, with a changed **signed coefficient**. In the analytic example the coefficient vanishes at $\sigma=\pi/4$ and is negative at the equator. This is a coefficient in a continued metric. It does not establish a negative physical mass. Exchanging the **whole configuration** also changes chamber and gives the P1 profile on the newly selected row.

**What is canonical?** [Law I](Foundations-P1.html#law) constrains the selected metric and the exchange of complete descriptions. It imposes the partner identification on that representation. It does not demand a partner isometry of the full eight-dimensional tensor, a second gravitational action, or an Einstein equation on the full space. The rigid static solution of [Mass descent §1](Mass-Descent.html#rigid) is a separate model outside the radial ansatz used here.

## 5. What survives the update?

For the dimensionless tensor, the determinant is $S^2T^2$ and the signature is $(4,4)$. The time norms and inverse radial entries are

$$
g_{\tau\tau}=-N/S,\quad b_{\tilde\tau\tilde\tau}=-V/T,\qquad
g^{\sigma\sigma}=V/S,\quad b^{\alpha\alpha}=N/T .
$$

The ordinary radial root still coincides algebraically with the opposite stationary limit. Its location can move. A frozen Killing horizon need not be a null hypersurface in eight dimensions. The [earlier threshold formulas](Doubled-Leaf-Thresholds.html) use $D_0$ and apply without change only where that local model holds, allowing outward coordinates on reflected caps.

### A direct sign that the two rows remain coupled

The fixed-coordinate radial vectors span a totally null plane for the metric. On this plane the Ricci tensor has matrix $2I_2$ in the $(\partial_\sigma,\partial_\alpha)$ basis. There is also a generically nonzero mixed curvature component,

$$
\operatorname{Ric}_{y\eta}=\frac{\sinh2y\,\sinh2\eta}{2U^2}.
$$

The profile change has no polar derivatives within either open chamber. In the radial calculation the opposite block varies through a null square whose raised matrix has square zero. Its trace and trace of its square vanish. The polar variations have the same opposite screen expansions as in the [original derivation](Doubled-Leaf.md). This explains why the displayed components survive even though other curvature components change.

## 6. The revised scalar curvature

Hold $\lambda$ and any transition settings fixed. Write

$$
J_\sigma=\partial_\sigma^2 D+4D-2,\qquad
J_\alpha=\partial_\alpha^2 D+4D-2.
$$

The dimensionless scalar is

$$
\boxed{
\mathcal R_8=
\frac{6N-J_\sigma}{S}+\frac{6V-J_\alpha}{T}
+\frac{1}{2U}\left(\frac{\sinh^2 2\eta}{T}
-\frac{\sinh^2 2y}{S}\right).
}
$$

For the physical metric multiply by $\ell^{-2}$. The earlier formula took both $J$ terms to zero. In $U>0$, $J_\alpha=0$ for the stated profiles, whereas $J_\sigma=w''+4w$ is precisely the forcing from the four-dimensional mass integral. The roles exchange for $U<0$.

**Derivation.** The frozen Ricci trace of [Mass descent §3](Mass-Descent.html#moments) gives $6N/S-(W''+4W)/S$ with $W=D-s$. Since $s''+4s=2$, this gives the first fraction. The same calculation with the rows exchanged gives the second, keeping the block sign as written. The remaining term comes from varying the angular screen of each block across the other. The determinant derivatives and screen eigenvalues in §3 of [Doubled-Leaf.md](Doubled-Leaf.md) are unchanged. Equivalently, at fixed coordinates,

$$
\mathcal R_8[D]-\mathcal R_8[D_0]=
\frac{2\delta D-\partial_\sigma^2\delta D}{S}+
\frac{2\delta D-\partial_\alpha^2\delta D}{T}.
$$

### Why the boundary still matters

At $U\to0$ with $h,j\to h_0>0$ the last term still generally diverges. The one-sided radial coefficients can disagree as well. At $\sigma=\pi/4$, $\alpha=\pi/6$, the analytic profile gives $D_+=1/2$ and $D_-=1/2-\lambda/4$. Exchange relates distinct points in opposite chambers. It gives no smooth joining at the same point.

At $y,\eta\to0$ inside $U>0$ with $h/j=\cos^2\theta<1$ and $s,t>0$, the new radial terms have a common limit for every such direction. Subtracting the equatorial path therefore still gives $2\cot^2\theta\,(1/t-1/s)$, as in [observation 001](Projective-Gravity-Observations.html#obs1). The smooth spherical limit is a property of the selected four-dimensional metric.

**Checks.** [doubled_p1.py](checks/doubled_p1.py) differentiates the eight-coordinate metric directly at exact sample points. It checks the shift, inverse entries, determinant, Ricci restriction, mixed component, curvature scalar and row exchange in both chambers. These are checks of the formulas on regular patches. General source, spectral and rank results for the old metric are not carried over by assumption.

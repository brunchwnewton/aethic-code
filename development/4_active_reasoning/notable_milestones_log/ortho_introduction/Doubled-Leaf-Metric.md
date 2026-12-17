# The eight-dimensional metric in P1

*Projective Gravity · P1.0 · Paired geometry and the selected gravitational base*

The P1 metric pairs an event with a source. Both can vary. Each row contributes four real coordinates, and both metric blocks share one radial coefficient $D$. Law I acts on the four-dimensional representation obtained by fixing the source.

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

The opposite sign is already included in $b$. Products of differentials are symmetric. Transform to circular coordinates **after fixing the source** to use the antipodal map of §4.

## 3. The radial coefficient

With $\lambda=\cosh\xi$, choose a profile $P$ and use the following coefficient in $U>0$.

$$
\boxed{D_+=s+t-2st-\lambda\sin2\alpha\,P(\sigma).}
$$

In $U<0$ use $D_-(\sigma,\alpha)=D_+(\alpha,\sigma)$, carrying the profile settings along with the exchange. The common value in the chosen chamber supplies **both** $N$ and $V$.

| Profile | $P(\sigma)$ for $U>0$ | Meaning |
|---|---|---|
| Analytic | $\sin\sigma\cos2\sigma$ | A smooth, even profile with the spherical weak-field plateau. |
| Two caps | $\sin\sigma\,[(1-H)\lvert\cos\sigma\rvert+H\cos2\sigma]$ | Two reflected source regions joined smoothly to the analytic equatorial belt. |

In the two-cap solution $H(\sin\sigma)$ rises smoothly from zero to one between fixed radii $x_0,x_1$. The absolute-value term vanishes throughout a neighborhood of the equator. Both profiles satisfy $P(\pi-\sigma)=P(\sigma)$.

[Law I](Foundations-P1.html#law) permits both choices. Their stress requirements differ. The analytic example violates the tangential null energy condition near its neutral horizon. See [the two exterior solutions](Mass-Descent.html#profiles) for the conditions and limits of each.

## 4. The selected spacetime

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

At fixed profile settings the complementary row has a **signed mass coefficient**. In the analytic example the coefficient vanishes at $\sigma=\pi/4$ and is negative at the equator. This is a coefficient in a continued metric. It does not establish a negative physical mass. Exchanging the **whole configuration** also changes chamber and gives the P1 profile on the newly selected row.

The partner map acts on the selected representation. Exchanging rows acts on the entire configuration. P1 uses one gravitational action on the quotient and leaves the eight-dimensional extension open to further constraints.

## 5. Coupling between the rows

For the dimensionless tensor, the determinant is $S^2T^2$ and the signature is $(4,4)$. The time norms and inverse radial entries are

$$
g_{\tau\tau}=-N/S,\quad b_{\tilde\tau\tilde\tau}=-V/T,\qquad
g^{\sigma\sigma}=V/S,\quad b^{\alpha\alpha}=N/T .
$$

At $V=0$ the ordinary radial root coincides with the complementary stationary limit. A frozen Killing horizon need not be a null hypersurface in eight dimensions.

### Mixed curvature

The fixed-coordinate radial vectors span a totally null plane for the metric. On this plane the Ricci tensor has matrix $2I_2$ in the $(\partial_\sigma,\partial_\alpha)$ basis. There is also a generically nonzero mixed curvature component,

$$
\operatorname{Ric}_{y\eta}=\frac{\sinh2y\,\sinh2\eta}{2U^2}.
$$

Thus the two rows are coupled even though the metric has no mixed entries.

## 6. Scalar curvature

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

For the physical metric multiply by $\ell^{-2}$. In $U>0$, $J_\alpha=0$ for the stated profiles, whereas $J_\sigma=w''+4w$ is precisely the forcing from the four-dimensional mass integral. The roles exchange for $U<0$.

The first two terms are the scalar curvatures of the two frozen blocks. The last term measures how each block’s angular geometry varies across the other.

### Limits of the chart

At $U\to0$ with $h,j\to h_0>0$ the last term still generally diverges. The one-sided radial coefficients can disagree as well. At $\sigma=\pi/4$, $\alpha=\pi/6$, the analytic profile gives $D_+=1/2$ and $D_-=1/2-\lambda/4$. Exchange relates distinct points in opposite chambers. It gives no smooth joining at the same point.

At $y,\eta\to0$ inside $U>0$ with $h/j=\cos^2\theta<1$ and $s,t>0$, the new radial terms have a common limit for every such direction. Subtracting the equatorial path therefore still gives $2\cot^2\theta\,(1/t-1/s)$, as in [observation 001](Projective-Gravity-Observations.html#obs1). The smooth spherical limit is a property of the selected four-dimensional metric.

[Verification script](checks/doubled_p1.py) · Direct differentiation at sample points in both chambers checks the determinant, inverse entries, mixed Ricci component, scalar curvature and row exchange.

# From the doubled leaf to Kerr–Newman

**Notation in this reading edition · Entry 782.** $\mathbb G_\lambda=\lambda\mathbb G_1+(1-\lambda)\mathbb G_0$. The derived contrast $\varpi=2\lambda-1$ is used in earlier radial formulas, comparisons, thresholds and differentiation tests. A zero contrast means $\mathbb G_{1/2}$. All metric labels follow the new convention. This is a notation edit of an earlier model, including any quoted equations. [Index key](Spindles-782.html#weights).


> **P1.0 scope.** This earlier calculation uses the original local model. The conditional quotient now supplies the representation space. [Foundations §3](Foundations-P1.html#law) states the adopted Law I(a–c). See the [current eight-dimensional metric](Doubled-Leaf-Metric.md) and [mass descent](Mass-Descent.md) for the revised formulas and exterior profiles.

**Quick reference · Projective Gravity · Entries 709–717**  
Use $G=c=4\pi\epsilon_0=1$ and signature $(-+++)$. The leaf radius $\ell$ belongs to the Einstein static universe. The ordinary black-hole metrics appear when its background curvature and matter density go to zero.

## 1. Choose the body

Hold $Z=\alpha+i\eta$ fixed and drop the complementary translations. On that four-dimensional world $\zeta=\sigma+iy$ varies, with $\sinh y=-\sinh\eta\cos\theta$. On the positive charged branch,

$$
\boxed{Q=\ell\sin\alpha,\qquad a=\ell\sinh\eta,\qquad
M=\frac{\ell(2\lambda-1)}{2}\sin2\alpha
=(2\lambda-1) Q\sqrt{1-Q^2/\ell^2}.}
$$

For the inverse map take $\alpha=\arcsin(|Q|/\ell)$, $\eta=\operatorname{arsinh}(a/\ell)$ and $\lambda=(1+M/(|Q|\cos\alpha))/2$. Choose the sign of the electric field separately. Use $M,a,Q$ directly at $Q=0$.

In SI terms $M=G M_{\mathrm{SI}}/c^2$, $Q=\sqrt{G/(4\pi\epsilon_0)}\,Q_{\mathrm{SI}}/c^2$ and, in the asymptotically flat limit, $a=J_{\mathrm{SI}}/(M_{\mathrm{SI}}c)$. The dimensionless spin is $a/M$.

**Three radii** play different roles. Write $r=\ell\sigma$, $R=\ell\tan\sigma$ and $s=\ell\sin\sigma$. Use $r$ in the line element, $R$ for the horizon quadratic and $s$ for the areal radius when $a=0$.

## 2. Keep one metric and change the parameters

Set $C=\cosh\eta$, $b=a/C=\ell\tanh\eta$, $P=\sin^2\theta$, $D=1+a^2\cos^2\theta/\ell^2$ and

$$
\Sigma=s^2+a^2\cos^2\theta,\qquad B=s^2+a^2,\qquad
W=s\cos\sigma,\qquad \Delta=B-2MW+Q^2\cos2\sigma .
$$

In a Boyer–Lindquist chart away from $\Delta=0$, put $K=dt-bP\,d\phi$. Then

$$
\begin{aligned}ds^2&=-\frac{\Delta}{\Sigma}K^2
 +\frac{\Sigma}{\Delta}dr^2+\frac{\Sigma}{D}d\theta^2
 +\frac{P}{\Sigma}\left(a\,dt-\frac B C d\phi\right)^2,\\
 A&=-\frac{QW}{\Sigma}K.\end{aligned}
$$

To get here from the notes’ regular chart, use $\tau=v/\ell-\tanh\eta\,\psi$, $\varphi=\psi/(\sinh\eta\,C)$, then $dv=dt+B\,dr/\Delta$ and $d\psi=d\phi+aC\,dr/\Delta$. Use $\theta,\phi$ before taking $a\to0$. The regular chart stays useful at a horizon.

| What you keep | Finite $\ell$ | $\ell\to\infty$ at fixed $r,M,a,Q$ |
|---|---|---|
| Mass, spin and charge | Rotating charged leaf, a Wahlquist–Newman subfamily | Kerr–Newman |
| $Q=0$, $M,a$ fixed | Rotating neutral leaf | Kerr |
| $a=0$, $M,Q$ fixed | Static charged leaf | Reissner–Nordström |
| $a=Q=0$, $M$ fixed | Schwarzschild on the Einstein-static leaf | Schwarzschild |
| $M=Q=0$ | Einstein static universe, even in oblate coordinates | Minkowski |

**Large leaf.** Send $s,W,R\to r$, $C,D,\cos2\sigma\to1$. Then $\Delta\to r^2-2Mr+a^2+Q^2$ and $R_\pm\to M\pm\sqrt{M^2-a^2-Q^2}$. At finite $\ell$ the static lapse is $1-2M/R+Q^2/R^2-Q^2/\ell^2$. Holding the angles fixed would scale the body with the universe. Taking $\alpha\to0$ at fixed $\varpi$ also kills the mass. To keep Kerr, hold $\varpi\sin\alpha\cos\alpha=M/\ell$.

## 3. Find the horizons

For $d=1+(a^2-Q^2)/\ell^2>0$ the positive regular roots are

$$
R_\pm=\frac{M\pm\sqrt{M^2-M_*^2}}{d},\qquad
M_*^2=d(a^2+Q^2).
$$

For a nonzero body $M=M_*$ gives extremality and $M<M_*$ gives no real horizons. In Schwarzschild discard the singular zero root. For the stationary limit replace $a^2$ by $a^2\cos^2\theta$ throughout the quadratic. For $0<\alpha<\pi/2$, $\varpi_*=\sqrt{1+\sinh^2(2\eta)/\sin^2(2\alpha)}$. Thus $\varpi=1$ is extremal only without spin.

## 4. What the parameters measure

- **Axis and spin.** The imaginary displacement points along the axis. Its direction and length set the signed $a$ and the twist of the principal rays. The background ring radius is $|b|$, tending to $|a|$. In asymptotically flat Kerr–Newman, $J=Ma$ and the magnetic dipole is $Qa$. A finite sphere need not enclose $Ma$.
- **Charge.** For $F=dA$, a sphere linking the source gives $\int\star F/(4\pi)=Q$ and $\int F=0$. The northern hemisphere alone gives $\int F=2\pi Qb/R$. Rotation redistributes magnetic flux. The metric sees $Q^2$, while Maxwell flux detects the sign. On a smooth compact leaf without boundary the total electric charge must vanish.

*Derivations and limits of the interpretation appear in the companion review. Standard references include [Mars](https://arxiv.org/abs/gr-qc/0101021) and [Adamo & Newman](https://arxiv.org/abs/1410.6626).*

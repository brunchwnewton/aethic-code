# Three unpaired reports and the optimal stability exponent

**Independent proof proposal for R1517, event paper, Theorem 8(e), pp. 6–8.** The general guarantee in the paper survives this check. For its right-angle example, the following argument narrows the interval for the supremum exponent to
$$
\boxed{0.31193661<\beta_*<0.31201335.}
$$
The proof concerns the single configuration below. It does not establish a bound at the supremum itself, uniformity in the references, or a physical accuracy threshold. The numerical endpoints come from elementary one-variable bounds. An independent proof check is advisable before publication.

## Setup and result

Let $T_1$ be the origin of the complex two-ball, with $T_2,T_3$ at distance one in the directions $e_1,ie_1$. Write $J=\theta_{T_1}$ and $G_j=\theta_{T_j}J$ for $j=2,3$. On the sphere of null lines $\mathcal N=S^3$ use round angular distance at $T_1$. At $T_j$ the distance between two events is the smaller of the two sums of the distances matching their endpoints. All these endpoint distances are taken at $T_1$. Write $W_1$ for minimum mean transport distance with the corresponding cost.

For probability measures $\mu,\lambda$ on $\mathcal N$, write $\delta=\max_j W_1(p_{T_j*}\mu,p_{T_j*}\lambda)$. Let $\beta_*$ be the supremum of $\beta$ for which $W_1(\mu,\lambda)\le C_\beta\delta^\beta$ when $\delta<1$. The same answer holds for uniform finite lists of equal size.

Use reduced words in $G_2^{\pm1},G_3^{\pm1}$, with the empty word counted once. Composition acts from the right. Put
$$
D_w=d(T_1,wT_1),\quad B_R=\{w:D_w\le R\},\quad
h=\limsup_{R\to\infty}\frac{\log |B_R|}{R}.
$$
The characterizing identity is $\beta_*=h/2$. The factor of two uses the paper's distance convention $\cosh d=|\langle T,T'\rangle|$.

## 1. Elementary estimates on the invariant disk

On the first-coordinate disk the four letters act by
$$
L_u(z)=\frac{z+au}{1+a\bar u z},\qquad
u\in\{1,-1,i,-i\},\qquad a=\tanh 2.
$$
The inverse has direction $-u$. If $\Re(\bar u z)\ge-.09$ then $|L_u(z)-u|\le2(1-a)/(1-.09a)<.079$. Thus for every nonempty reduced word $w$, $w(0)$ lies within $.09$ of its leftmost letter's direction. Induction starts at zero. A compatible new letter on the left multiplies $\cosh D_w$ by $|\cosh 2+\bar u w(0)\sinh 2|\ge\cosh 2-.09\sinh 2>3.43$. Consequently all lengths in $B_R$ are $O(1+R)$. Also $D_w\le 2|w|$, so $h>0$. The same lower bound on growth of $\cosh D_w$ gives $h\le\log3/\log(3.43)<2$.

Write $b_w=w^{-1}(0)$. On the boundary circle, $w$ is a phase times $(z-b_w)/(1-\bar b_w z)$. Its absolute angular derivative is
$$
|w'(z)|=\frac{\operatorname{sech}^2 D_w}{|1-\bar b_w z|^2}.
$$
For $p=e^{i\pi/4}$ and $Jp=-p$, both denominators before squaring are at least $1-1/\sqrt2-.09>0$. By subtracting the two fractional linear expressions and comparing chord and angle,
$$
d(wp,wJp)\le C e^{-2D_w}.
$$

## 2. An obstruction from finite lists

Use the two lists $wp$ and $wJp$ with $w\in B_R$. The first list contains $p$. Every nonempty reduced word takes either starting point within $.09$ radians of a coordinate axis. Indeed $L_u$ maps angular deviation $\theta$ from $u$ to
$$
f(\theta)=2\arctan(e^{-4}\tan(\theta/2)).
$$
Initially $f(3\pi/4)<.089$. Subsequent allowed steps have deviation at most $f(\pi/2+.09)<.09$. The second list therefore stays at least $\pi/4-.09$ away from $p$. The list distance is at least $(\pi/4-.09)/|B_R|$.

Conjugation $\varphi(w)=JwJ$ inverts each letter without reversing the order and preserves displacement. Hence the reports to $T_1$ coincide. For $T_j$ with $j=2,3$, the index transformation $w\mapsto G_j\varphi(w)$ is an involution. When the transformed word stays in $B_R$, the first list's event at $w$ and the second's at that transformed index coincide since $\theta_{T_j}=G_jJ$. This exactly matches the same subset of indices on both sides.

For each index left over pair the two reports at the same $w$. Its transformed index $w'=G_j\varphi(w)$ satisfies $D_{w'}>R$ and $D_w>R-2$. The event cost is at most
$$
d(wp,wJp)+d(w'p,w'Jp)\le C'e^{-2R}.
$$
Thus $\delta\le C'e^{-2R}$, so any allowed exponent forces $|B_R|\ge c_\beta e^{2\beta R}$ for sufficiently large $R$. This proves $\beta_*\le h/2$.

## 3. A matching guarantee by grouping words into blocks

The upper obstruction used the boundary circle. To give a guarantee for **all** lists, this part works on the full $S^3$.

For each axis $u\in\{1,-1,i,-i\}$ let
$$
H_u(z)=\left|\frac{1+\bar u z_1}{1-\bar u z_1}\right|.
$$
Choose $\log(1+\sqrt2)<y<1$. The four closed sets $K_u=\{\log H_u\ge 2y\}$ are disjoint, since membership requires $\Re(\bar u z_1)\ge\tanh y>1/\sqrt2$. The letter $L_u$ multiplies $H_u$ by $e^4$ and takes the complement of $K_{-u}$ into the interior of $K_u$. Thus reduced words of one length with the same first acting letter take a set avoiding that letter's repelling cap to pairwise disjoint sets. This follows at the first differing letter, since the images lie in different caps and any remaining common outer letters are injective.

Along a sequence of growing $R$ realizing the limsup, retain a class of nonempty words in $B_R$ with common length, first acting letter and last acting letter. There are $O(1+R)$ classes, so one can keep $N$ words with $\log N/R\to h$. Append the same final acting letter to each, avoiding cancellation both with the preceding letter and with the initial letter of the next word. All concatenations of these blocks are reduced. A block has displacement at most $R+2$.

On the full sphere the Lipschitz constant of a word and of its inverse is at most $e^{2D_w}$. Indeed for the unitary-group fractional action $(Az+b)/(c^\dagger z+d)$ the derivative numerator after one quotient step has norm at most $\|A\|+\|c\|=\cosh D_w+\sinh D_w$, and the denominator has magnitude at least $\cosh D_w-\sinh D_w$. The block bound is $S=e^{2(R+2)}$. For large $R$, $1<N<S$.

Let $\nu=\mu-\lambda$. For Lipschitz $f$ the reported differences imply $|\nu(f)+\nu(f\circ\theta_{T_j})|\le\operatorname{Lip}(f)\delta$, since the sum descends to the event. Telescoping through each fixed even product of reflections gives
$$
|\nu(f\circ b^{-1})-\nu(f)|\le C_R\operatorname{Lip}(f)\delta
$$
for every block $b$. The constant may depend on the chosen finite family.

Take $g$ supported away from the repelling cap of the initial letter. Let $F_m$ be the sum of $g\circ w^{-1}$ over concatenations of $m$ blocks and $F_0=g$. Disjoint supports imply $\|F_m\|_\infty\le\|g\|_\infty$ and $\operatorname{Lip}(F_m)\le 2 S^m\operatorname{Lip}(g)$, comparing at most two nonzero terms at any two points. As $F_{m+1}=\sum_b F_m\circ b^{-1}$, summing the resulting recurrence gives
$$
|\nu(g)|\le 2N^{-m}\|g\|_\infty+C'_R\delta(S/N)^m\operatorname{Lip}(g).
$$
Here $S/N>1$ bounds the geometric sum. Take $S^m$ comparable to $1/\delta$.

The family with each letter inverted by $J$ has the opposite repelling cap and the same bounds. The complements of these two disjoint closed caps form an open cover. For instance, use distance to each cap divided by the sum of the two distances as Lipschitz cutoffs to split a function into pieces vanishing on the respective caps. If strict separation of supports is desired, first enlarge the caps slightly while keeping them disjoint. Subtract the value of the original 1-Lipschitz function at one point so its uniform norm is at most $\pi$. The two pieces then have uniformly bounded norms and Lipschitz constants. By transport duality the exponent $\log N/\log S$ works for the entire sphere. Along the chosen sequence these exponents tend to $h/2$. This proves equality of the suprema.

## 4. Two elementary scalar equations give the quoted bounds

The series $\sum_w e^{-2bD_w}$ changes from divergence to convergence at $b=h/2$. For $2b>h$, group by integer displacement shells. For $2b<h$, use the lower bound $|B_R|e^{-2bR}$ for the partial sum along the limsup sequence. Neither step needs a claim at equality.

Start at a coordinate axis $v$ on the circle. Allow every first letter except the one repelled by $v$, then all reduced extensions. Since $w^{-1}(0)$ stays near the direction opposite the first acting letter, the denominator in the angular derivative formula stays uniformly bounded above and away from zero there. Hence $|w'(v)|$ is comparable to $e^{-2D_w}$. Summing over the four starting axes counts each nonempty word exactly three times.

The deviation from the last axis always stays at most $.04$ radians, since $f(\pi/2+.04)<.04$. Write $C=\cosh4$ and $S_4=\sinh4$. At deviation $t$ the sum over the three permitted extensions of their angular derivatives to the power $b>0$ is
$$
Q_b(t)=(C+S_4\cos t)^{-b}+
(C+S_4\sin t)^{-b}+(C-S_4\sin t)^{-b}.
$$
This is increasing in $|t|$ up to $.04$ by the monotonicity of the first term and convexity of $x^{-b}$ for the last pair. The chain rule bounds the sum of $|w'(v)|^b$ at level $n$ between $Q_b(0)^n$ and $Q_b(.04)^n$. The roots of $Q_b(t)=1$ at $t=0,.04$ therefore bracket $\beta_*$. They are approximately $0.3119366125$ and $0.3120133495$.

### Reproducible arithmetic

~~~python
from math import atan, cos, cosh, exp, pi, sin, sinh, tan, tanh
C, S = cosh(4), sinh(4)
a = tanh(2)
assert 2*(1-a)/(1-.09*a) < .079
assert cosh(2)-.09*sinh(2) > 3.43
def f(t):
    return 2*atan(exp(-4)*tan(t/2))
assert f(3*pi/4) < .089 and f(pi/2+.09) < .09
assert f(pi/2+.04) < .04
def Q(b,t):
    return (C+S*cos(t))**(-b)+(C+S*sin(t))**(-b)+(C-S*sin(t))**(-b)
assert Q(.31193661,0)>1 and Q(.31201335,.04)<1
for t in (0,.04):
    lo,hi = 0.,1.
    for _ in range(55):
        b = (lo+hi)/2
        if Q(b,t)>1:
            lo = b
        else:
            hi = b
    print(t,lo,hi)
~~~

The snippet evaluates the estimates in double precision. The exact mathematical bounds are the two scalar roots. The numerical checks verify their displayed rounded bounds, not the proof of the comparison theorem.

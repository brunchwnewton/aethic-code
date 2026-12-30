# R1513: the whole four-space inside active space (December 29, 2026, Claude Opus 5.6)

For Paper II, the paragraphs after "One gravity on both slices" (Subsection 3.5), Paper I (Example 13 and the likelihood), Paper III (after Proposition 10) and the guide. Checks: code/r520_round1513.py, parts A to E.

The question of the author: should the leaf be continued to all radii, so that gravity's space is a full four-space again, what does that do to active space, to its cubic and to its complexified form, and is there a reason to do it?

## The answer

The four-space need not be added. It is half of active space, the four directions in which a reference can move, and all eight dimensions of active space are eight functions on it. The cubic gets no new dimension.

## 1. Four that keep, four that move

At a reference T an element of active space is

    X(P, b) = [[P, b], [-b*, -tr P]],   P = E - p.sigma  (Hermitian),   b in C^2 = R^4.

P keeps the line of T: one clock E and three turns p of one lane. b moves it. The pairing tr(XY)/2 of two columns is -Re b*c, so the b are a flat R^4 with T at the origin, and the leaf is its unit sphere. The cubic is

    D = -tr P det P + E |b|^2 + p.(b* sigma b).

Proof: expand det X along the last row, with adj P = E + p.sigma. So the clock meets the square of the radius, and the turns meet Hopf's map b -> b* sigma b, which takes the three-sphere of the radius |b| to the two-sphere of the radius |b|^2.

## 2. Eight functions

Let the point x = r z (|z| = 1) of the four-space stand for the null vector v = r(T + z) up to a phase. Its record N = v v*J is an element of active space with N^2 = 0, and r^2 = |<T, v>|^2 is the energy that T reads. Every element X becomes a function,

    f_X(x) = tr(X N) = x*Px + r^2 tr P + 2r Re b*x = r^2 (3E - p.n) + 2r Re b*x,   n = z* sigma z.

So active space is these eight functions: r^2, the three r^2 n of Hopf's map, and the four r x_a.

**They act as active space does.** Take the one-form a = Im(v*J dv) = Im(x* dx) = r^2 eta, with eta the phase form of the leaf, and the bracket of the two-form da. The flow of f_X in this bracket is the motion of the null vectors by exp(itX), with the phase of the last entry taken off, because a is invariant and the generator of v -> exp(itX)v is a(iXv) = v*JXv = tr(XN). So the bracket of f_X and f_Y is f of the commutator, up to the usual sign and factor i. The clock is the special case that r^2 turns the phase. (The same with numbers: checks "each function moves..." and "the bracket of two...")

**One shell is enough.** With means over the unit shell, <zz*> = 1/2 and <n_i n_j> = delta_ij/3, so E = <f>/3, p = -3<n f>, b = 2<z f>. The whole element is read off one leaf.

**What events keep.** r^2 and r^2 n are even under x -> -x, the four r x_a are odd. So the events keep four of the eight. On the leaf the odd four are the four linear functions, and these are the zero modes of gravity at rest in Paper III, Proposition 11(b): the changes of the reference.

## 3. What a place forgets

A place at T is z up to its sign. It forgets the sign and the radius, and in two different ways.

* The lifts z and -z are one place at T, and at another reference they are two (the event paper).
* The points z, 2z and 5z are one ray of light with 1, 4 and 25 times the energy: N(5z) = 25 N(z). A change of the reference takes r to r|<T', T + z>|, one factor for a whole ray. So no reference tells them apart by place, and their ratios are the same for all. This is why a shifted spectrum can still be recognized.

Since a = r^2 eta is energy times phase, two ways with the same track and other energies on it differ by the integral of (r_2^2 - r_1^2) d phi, which is the ordinary difference of phase of two clocks.

**The likelihood knows no radius.** The volume d^4x is kept by every motion of active space, and the motions commute with a change of the scale. Let the chance of a ray depend on nothing but the energy that its source T' reads, with any law g. Then the sum over the radius is

    integral g(r^2 q^2) r^3 dr = q^-4 integral g(u^2) u^3 du,   q = |<T', T + z>|,

which is the likelihood of Paper I, Proposition 44, for every g. ChatGPT noted this for one law and then in general.

## 4. All centrades, and one clock

Read x as the line of the vector T + x. For |x| < 1 it is another reference, at the distance artanh |x|. For |x| = 1 it is a null line. For |x| > 1 it is a positive centrade. Infinitely far out it is a line at right angles to T, a spin ray, the same for a whole phase circle. So R^4 with a sphere of rays at infinity is the space of all centrades, the complex projective plane. The cubic of the centrade v v*J - <v,v>/3 is (2/27)(|x|^2 - 1)^3 and vanishes on the leaf alone.

An event {z, -z} is a real line through T. A ray is a complex line through T. The two reductions of Paper I are one operation over the real and over the complex numbers.

On a complex line the clock of T turns x by e^{i beta}: the phase circle. For an imaginary time i eps it moves x by e^{-eps}: the radius. That one runs from T through the leaf to the spin ray at infinity. So the phase circles and the radial fibers are the two directions of one time. The author had asked for them on an equal footing (journal, Entry 158).

## 5. The complexified picture

The leaf made complex is SL(2, C), and each element is a place on the leaf and a viewpoint, the direction and depth of a galaxy (Paper IV, Proposition 3(d)). The four-space made complex is M_2(C). What comes in is one complex number, the root l e^{i beta} of the determinant: the size of the leaf, and the clock of Paper II, Proposition 9. On the Hermitian matrices, which are the vectors of spacetime, it is the proper time since the origin. So 8 = place 3 + direction and depth of a galaxy 3 + size 1 + time 1.

## 6. Does it add degrees of freedom?

No, as long as the clock and one lane turn it. Of the six turns of a four-space these are four. Gravity at rest treats all four directions alike and has the other lane too. Its two further turns tip the phase circles, which are the normals of galaxies. If they are to act as well, active space grows to the whole of Paper IV, Proposition 13, with 15 = 8 + 1 + 6 dimensions, and its cubic gets the one term -w*JHw. In that count the four b are the ways in which the center and the size of a view change, and the other two of its six numbers are the tilt.

## 7. Gravity between two frames

An event is a ray with a tangent direction (Paper I), and so a frame R(z) of three axes, the same for z and -z. For two events at the distance chi the frames are turned against each other by 2 chi: tr(R^T R') = 1 + 2 cos 2chi. So with C this trace

    F_3 = cos 2chi / sin chi = (C - 1)/sqrt(3 - C),

the cosine of the turn over the sine of its half (ChatGPT). A sphere of the radius chi around an event has as its rays the cap of the radius 2 chi around its ray. This is what is left of the author's first idea, to turn the shells of gravity into Hopf's spheres: the two spheres are not one, and gravity reads the turn of the whole frame, not the ray.

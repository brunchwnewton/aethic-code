# Part J · What can one active space actually predict?

*Version 0.13 · 20 December 2026 · Research supplement to the cubic foundation. Proposed revisions for Ajax Benander and the two-paper draft. Mathematical identities, assumptions about observations and empirical checks are separated below. Section numbers through 49 refer to the foundation. The new calculations are in the accompanying research directory.*

## 50. The decisive test

The question I would put first is **what can two appearances of the same underlying galaxy have in common when even their inertial references differ?** Repeated light paths on one fixed sphere answer a much smaller question. Here a direction, the separation of the lanes and the intervening references may together select a different rendering of the same structure. In the author's picture the stars that help determine the local inertial background need only be counted once. A list of apparent galaxies need not be a list of additional independent masses in our leaf.

There are now three useful answers at different levels.

1. **Existence.** A single mathematical construction can carry a finite outer circular speed, a fourth-power relation for inferred baryonic mass and an observational distance curve that is linear nearby and bends plausibly farther out. Sections 51–55 specify such a construction. It needs rules for how an image, a spectrum and a distance are delivered. The cubic alone supplies none of those instruments.
2. **Prediction within a galaxy.** With the baryonic mass held fixed, an imprecise fourth-power constraint improved predictions for radii withheld from the fit. The reduction in pooled squared speed error was 19.6%. Requiring an exact fourth power performed considerably worse. The improvements survive changing which other galaxies calibrate the relation. Several nearby exponents work about as well.
3. **Identity of the galaxy.** The simplest interpretation in which every disk is a scaled copy of one template is already in difficulty. Surface density and dimensionless shape would be invariant. The data give us a way to find the extra information a change of reference would have to carry. Allowing an independent mass profile for every image is useful for diagnosis, but spends precisely the freedom that a theory of one underlying galaxy must eventually explain.

### Reading the sources

The starting points are the author's early planar argument (Entry 5 as recovered in §32), the alternative-galaxy and galaxy-normal passages collected in §§31–36, the archive v46.2 §§XXXIII.4 and XXXVIII.32, its Milky Way calculation and its v40.4–40.5 catalogue tests. Entries 920–931 set the further questions answered in §§56–62. The calculation below keeps the original direction of inference. First obtain the orbit on the selected geometry. Then infer what a distant observer labels as its size, mass and speed. No empirical acceleration interpolation is inserted.

The split into two papers works. Paper I can end with two reductions of the sphere of lifts and the limits of reference selection. Paper II can ask what happens if that construction is placed on a spacetime. I would keep the galaxy experiment in an explicitly labelled final section of II for now. Its strongest ingredient is a check on the proposal, and a reader should be able to see the unsuccessful comparisons alongside the successful ones. A separate observational paper becomes worthwhile once the image and distance laws have independent calibrations.

## 51. Start from the reference, before specifying the leaf

Let $a,b$ be two unit directions with angular separation $2d$, $0\le d\le\pi/2$. Write $k=\cos d$. For normalized spinor representatives $z,w$ the projector identity gives

$$
k^2=\operatorname{tr}(zz^\dagger ww^\dagger)=\tfrac12(1+a\cdot b).
$$

There are two different observations one might make with the same pair.

* The centroid of two equally weighted line velocities is $(a+b)\cdot v/2=k\,\hat s\cdot v$ with $\hat s$ the bisector. Reading this as a rotation speed requires the right inclination and a physical reason for combining the two records. Separated spectral components or unequal weights change it.
* On the oriented image screens take the complex-linear part $C=(P-J_bPJ_a)/2$ of orthogonal projection. In short-arc parallel bases $P=\operatorname{diag}(\cos2d,1)$, so $C=k^2I$. Linear size scales as $k^2$ and area as $k^4$. Converting area to catalogue mass assumes a surface-density calibration. The discarded shear has magnitude $1-k^2$ and could be looked for in image shapes.

These operations become ambiguous at a collapsed image. Restrict to $k>0$. Along a sequence of **retained** comparisons write $K_*=\prod_j k_j$. Then a route can accumulate a small image without a large net boost. A trip out and back can have net reference displacement zero while leaving $K_*<1$ if the intermediate projections were recorded. If all steps are reversible changes of coordinates this effect disappears. There is a sharper limit. For a smooth path of bounded speed sampled in $n$ equal steps, $\sum d_j^2=O(1/n)$, so $-\log K_*=\tfrac12\sum d_j^2+O(\sum d_j^4)\to0$. A nontrivial continuous attenuation requires finite records, nonzero quadratic variation, or another physical rule. An arbitrary choice of sampling cannot be allowed to set a galaxy's mass.

**A statistical version of the blizzard idea.** For a path with fine increments and $\sum d_j^2\to Q$, the mass gain is $e^{-2Q}$ and the speed gain $e^{-Q/2}$. In an isotropic two-coordinate random walk with variance $D\,\Delta s$ in each full-angle coordinate, $d_j$ is half the increment length. Independence and a bounded scaled fourth moment give $Q\to Ds/2$ in mean square. Thus the attenuation can survive a zero mean increment. This is a proposed record process. Its correlation length, reversal rule and relation to observing a spectrum are open. In the smooth limit the orientation holonomy can survive even as this shrinkage goes to zero.

**Where the galaxy normal lives.** A ray and an oriented disk normal are different data. Transport a normal $n$ and the image frame along the route. The inclination comes from $|\hat s\cdot n|$ and a line-of-nodes direction comes from $\hat s\times n$ when it is defined. For a reported inclination $i_{\rm cat}$ the speed multiplier becomes $K_*\sin i_{\rm true}/\sin i_{\rm cat}$. Let the mass conversion differ by a factor $p$ and the intrinsic velocity scale by $q$. The residual in the inferred relation is then

$$
\Delta\log_{10}(V_f^4/M_b)=4\log_{10}q+
4\log_{10}\!\left(\frac{\sin i_{\rm true}}{\sin i_{\rm cat}}\right)-\log_{10}p .
$$

The common scalar contraction cancels. This makes orientation errors and the correlations of neighboring frames measurable. For a small inclination error the size is $4|\cot i|\,|\delta i|/\ln 10$ dex with radians understood. At $30^\circ$ a $5^\circ$ error gives about 0.26 dex, comparable with the entire raw scatter in §54. This estimate alone assigns no cause to that scatter. A clean test uses independent kinematic and photometric normals, excludes face-on disks, then checks for residual dependence on sky neighborhood and environment at fixed mass and inclination. A morphology–density correlation alone cannot identify the proposed shared intermediate reference.

## 52. The transfer from the leaf to the entire curve

The weak-field calculation assumes the projective source law of the archive, in addition to the choice of a regular ordinary rendering. For a thin axisymmetric disk use a single hemisphere, $0\le\chi<\pi/2$. The circumferential radius is $\ell\sin\chi$, while the radial label in the gnomonic chart is $R=\ell\tan\chi$. The plotted velocity is the speed measured by the local static observer. Substituting $R\,d\phi/dt$ would change the observation. Put $t=R/\ell$, $F(\theta)=\cos(2\theta)/\sin\theta$, and

$$
\cos\theta=\cos\chi\cos\chi'+\sin\chi\sin\chi'\cos\phi,\qquad
\Psi(\chi)=\frac{1}{M_s}\int F(\theta)\,\Sigma(\chi')\ell^2\sin\chi'\,d\chi'\,d\phi .
$$

The mass of this source is $M_s$. Using $f=1-2GM_s\Psi/(c^2\ell)$ in the radial circular geodesic equation yields

$$
\frac{V^2}{c^2}=\frac{\tan\chi}{2}\frac{f_\chi}{f}
\quad\Longrightarrow\quad
V^2=\frac{GM_s}{\ell}U(t),\qquad U=-\tan\chi\,\Psi'(\chi)
$$

to first order. The disk calculation uses a linear superposition of that response. A fully relativistic flattened disk would require solving for its other metric components and stress. At the equator itself both derivatives in the circular equation vanish. The limiting relation describes the branch approaching it.

For a point source $U_p=(1+3t^2)/(t\sqrt{1+t^2})$. Its derivative is $(t^2-1)/(t^2(1+t^2)^{3/2})$, so $\chi=\pi/4$ is a shallow minimum. A compact disk approaches the Kepler regime **outside most of the mass but well inside the leaf radius**, $h\ll R\ll\ell$. The inner disk need not be Keplerian. For an even projected potential twice differentiable at the equator, $\Psi'(\pi/2)=0$, hence

$$
\lim_{t\to\infty}U(t)=C=\Psi''(\pi/2).
$$

The point value is 3. The disk coefficient depends on the shape and can be small. An even potential alone does not guarantee a positive stable orbit. In the Newtonian limit of motion on the round leaf, the specific angular momentum squared is proportional to $\sin^2\chi\,U$ and radial stability off the equator requires a positive derivative of this quantity. The sampled best two-component tangent fits passed the sign test in the numerical check. This is not a proof of disk stability against collective perturbations.

### A new whole-curve covariance

Consider any fixed dimensionless profile, keeping $G$ fixed and identifying the rendered source and catalogue masses up to a common ratio. Make the replacements

$$
(M_s,M_b,R,\ell,h_i)\longmapsto
(K_*^4 M_s,K_*^4 M_b,K_*^2 R,K_*^2\ell,K_*^2h_i).
$$

Every argument of $U$ stays fixed and the prefactor $GM_s/\ell$ picks up $K_*^2$. Thus **the entire weak-field curve** transforms as $V'(K_*^2R)=K_* V(R)$. The two screen readings of §51 agree with a rescaled solution. Apply the velocity factor once. Applying it a second time to that rescaled solution would spoil the fourth power. A fixed physical leaf can also be described with different *inferred* length units. That distinction matters for §61.

The scaling is kinematic enough to work also for the flat Newtonian disk. The plateau distinguishes the two dynamics. Beyond the weak approximation the factor $1/f$ gives the squared-speed ratio $K_*^2(1-2u)/(1-2K_*^2 u)$ with $u=GM_s\Psi/(c^2\ell)$. So even the simple covariance has a specified limit of validity.

If $a_T=V_\infty^4/(GM_b)$, the actual necessary relation is

$$
a_T=C^2\frac{G M_s^2}{\ell^2 M_b}.
$$

With $M_s=M_b$ it requires $\ell=C\sqrt{GM_b/a_T}$. A universal $G$, one fixed *inferred* $\ell$, a fixed $C$ and widely varying $M_b=M_s$ cannot all hold. At large $R$, $a_{\rm plot}=V^2/R$ gives $a_{\rm plot}^2\sim a_T GM_b/R^2$. This is the requested asymptotic MOND-type consequence. It uses a plotted radius and the projected mass law. It supplies no acceleration formula at intermediate radii.

### The sharp failure of perfect similarity

A single scaled disk would have fixed $M_b/h^2$ and $h/V_f^2$. For the 123 catalogue labels used below the standard deviations of their decimal logarithms are 0.498 and 0.308 dex. UGC 01281 and UGC 08550, selected as an extreme illustrative pair among quality-one objects close in mass and speed, differ by a factor 3.62 in catalogued disk length. This is a challenge to strict homology. A change in shape, normal, calibration or conditioning is needed. The two-component fits quantify the freedom a successful reference law would have to predict.


## 53. The disk experiment, including the archive check

All results in this section are model comparisons under stated assumptions. The data consist of 3,391 radii in 175 SPARC galaxies. I matched the catalogued distances at all rows and checked the 280 rows of the old pilot against the eight numeric columns embedded in the archive. The separate Milky Way benchmark uses the 38 bins in the archive from Eilers et al. The new atlas includes every SPARC curve in catalogue order. The companion shows the original eight, the Milky Way and an analytic comparison with a point mass.

**Mass model.** At fixed catalogue distance, in consistent mass and luminosity units, use $M_b=1.33M_{\rm HI}+0.5(L-L_b)+0.7L_b$, with $L_b$ estimated from $\max_R R V_{\rm bul}^2/G$ for the unit mass-to-light bulge template. This archive approximation neglects e.g. a distinct molecular correction. The conventional catalogue speed uses the signed products $V_i|V_i|$ of gas, disk and bulge contributions with factors $1,0.5,0.7$. The direct fits use only that total mass proxy and fit the radial distribution. They do not enforce the observed component profiles.

Each normalized leaf density is proportional to $\exp(-\kappa q(\chi))$ with $\kappa=\ell/h$ and $q=\sin\chi$ or $\tan\chi$. Normalize separately with $Z(\kappa)=\int_0^{\pi/2}\sin\chi\,e^{-\kappa q}\,d\chi$. The two-component fit uses $\ell,\kappa_1,\kappa_2$ and a mass fraction $w\in[0,1]$. Its response is $wU_1+(1-w)U_2$. The projected surface density includes the Jacobian $\cos^3\chi$ because $R\,dR=\ell^2\sin\chi\,d\chi/\cos^3\chi$. For the Newtonian control put exactly these masses at their image radii and replace the angular kernel by the ring average $2\mathcal K(4tt'/(t+t')^2)/[\pi(t+t')]$, where $\mathcal K$ uses the parameter convention. Apply $-t\,\partial_t$ to its mean. Both a matched image and a separately refitted Newtonian image were tested.

**Numerics.** The kernel code separates the two reciprocal chord singularities and integrates each in azimuth using the complete elliptic integral. With $s=\sin\theta$ the regular remainder is $-2s-1/(1+\sqrt{1+s})$. It uses 256 midpoint azimuths by symmetry, dyadic panels with 12 Gauss nodes and a cubic change of variable adjoining the cusp. The direct derivative uses $\min(0.02\chi,10^{-4})$ as its angular step. A 367 by 201 logarithmic shape-radius grid is interpolated by cubic splines. Five off-grid checks with 20 nodes, 768 azimuths and a smaller step differed by less than $4\times10^{-6}$ in dimensionless squared speed. These sample checks do not bound the entire grid. The two-scale search starts with a grid and the single-component solution and performs bounded least squares. It uses $0.45\le\kappa_i\le60$ and $\max(R_{\max}/150,h_d/4)\le\ell\le\min(500h_d,4500R_{\min})$. Known radial coverage and photometric properties are available to all fits. Optimizers can find local minima.

**Archive transfer.** Using $\chi^2=\sum[(V_{\rm mod}-V_{\rm obs})/\sigma]^2$, the eight original galaxies give 534,865 for catalogue Newtonian baryons and 1,670 for the archive hybrid with free amplitude and $\ell\ge2.7h_d$. For all 175 the old fixed recipe yields 311,145, matching v40.4 to displayed precision. That recipe adds a leaf-minus-image correction to the measured baryonic templates, with $\ell=3\sqrt{GM_b/a_0}$ and an outer coefficient correction $3/C_{\rm eff}$. The earlier v40.5 experiment with radial adjustments and nuisance freedoms has a different objective. Comparing its reported score of about 5,683 to the new fixed-mass score as if they were the same test would be misleading.

The Milky Way sine-profile reproduction gives $\ell=23.77$ kpc, $h=2.79$ kpc and a factor 1.388 on $6\times10^{10}M_\odot$. Its $\chi^2=130.65$ and RMS error 9.10 km/s leave a visible outer residual. The restricted flat Freeman disk, fitting only $h$ at the original mass, gives 68.48 km/s. That comparison has unequal freedom. The matched-image control below is cleaner.

### What predicts the part of the disk that was hidden?

For each of 132 galaxies with at least nine measurements, train on the inner $\lfloor 2N/3\rfloor$ speeds, then predict the remaining radii. There are 1,079 withheld speeds. Pooled RMS weights each point equally. In contrast, fits use the quoted errors. The full-fit column uses *all* 175 galaxies. Catalogue label calibration for a target omits its own flat-speed label.

| Prescription | Full-fit $\chi^2$ | Outer RMS, km/s |
|---|---:|---:|
| Catalogue Newtonian baryons | 1,960,467 | 78.40 |
| Refit two tangent components on the Euclidean image | 1,507,071 | 77.13 |
| Archive fixed hybrid | 311,145 | 27.88 |
| One leaf component, sine | 48,620 | 20.61 |
| One leaf component, tangent | 43,733 | 22.87 |
| Two sine components | 25,640 | 19.34 |
| Two tangent components, fixed mass | 8,172 | 13.99 |
| Same with both $h_i\le\ell$ | 8,583 | 13.21 |
| Two tangent components, free mass | 5,968 | 20.42 |
| Catalogue components plus a fitted pseudo-isothermal halo | 14,608 | 26.90 |
| Catalogue components plus a fitted NFW halo | 20,326 | 28.26 |

Using the *exact same* best-fitting leaf image with a flat Newtonian kernel costs 1,562,595 on the full data. Refitting that image still loses the outer comparison to the leaf in 130 of 132 galaxies. The halo controls have two adjustable parameters and inherit the supplied baryon profiles. The leaf fits have four and redistribute all the mass. These are specific baselines with fixed distances and inclinations. This is not a general ranking of dark matter theories.

**The most consequential test still missing is independent matter recovery.** In 154 galaxies with at least five usable disk-brightness samples within four stellar scale lengths, the kinetic two-tangent fit had a median natural-log profile mismatch of about 0.35 after removing a constant. An ordinary exponential fitted to the light gives 0.15, and a two-tangent projected profile fitted to light alone reaches 0.088. Total matter and starlight differ. A simultaneous fit needs gas and bulge maps, their conversion uncertainties and preferably resolved velocity fields. The difference also explains why free mass can buy a good full fit and still extrapolate poorly.

## 54. What active space buys in the forecast

The useful constraint acts on the asymptote. It leaves the interior force untouched. At each trial shape put $C=wC_1+(1-w)C_2$. Fit the inner speeds by minimizing

$$
\chi^2_{\rm inner}+
\left[\frac{\log_{10}(C^2GM_b/\ell^2)-\log_{10}a_T}{s_T}\right]^2
$$

with both accelerations expressed in the same units. There are 123 objects with positive reported flat speed, quality 1 or 2 and inclination at least $30^\circ$. The mean and sample deviation of $\log_{10}[V_f^4/(GM_b)]$ in the remaining calibrators supply the centre and width. Across the full calibration set $a_T=1.2693(1.2\times10^{-10})$ m/s² and $s_T=0.2518$ dex. This width includes measurement, selection and model errors. The observed finite-radius $V_f$ is a proxy for $V_\infty$. Their logarithmic ratio in the unrestricted full fit has scatter 0.038 dex, a diagnostic using the same observations. A fitted population constraint is an empirical implementation of the proposed scaling. It is equally usable by other models.

| Constraint on the same two-tangent family | Pooled outer RMS, km/s |
|---|---:|
| Reoptimized without a population label | 13.99 |
| Common geometric mean speed | 13.95 |
| $M\propto V^3$ | 13.16 |
| $M\propto V^{3.5}$ | 12.75 |
| $M\propto V^4$ | 12.55 |
| Fourth power, excluding a fifth of the labels at once | 12.55 |
| $M\propto V^{4.5}$ | 12.51 |
| Fourth power with $a_T=cH/(2\pi)$, $H=70$ km/s/Mpc | 12.47 |
| Fourth power, empirical width divided by four | 11.91 |
| Exact fourth power, empirical centre | 21.43 |
| Exact fourth power, $cH/(2\pi)$ | 27.99 |

For each alternative exponent the geometric intercept is trained on peers and the penalty retains the same width in log speed. The relation with scatter improves squared outer error in 81 of 132 galaxies. Resampling whole galaxies in pairs 10,000 times gives a descriptive 95% interval of 7.9% to 33.3% improvement in pooled squared error. The median galaxy RMS changes from 6.20 to 5.72 km/s. The improvement over a cubic exponent is 9.1% with interval 1.9% to 18.3%. The comparisons with 3.5, 4.5 and the Hubble trial all include zero. A simple vertical least-squares fit to $\log M$ against $\log V_f$ gives 3.52, sensitive to errors and selection. It is a different statistic from the radial forecast.

**Verdict.** Mass information helps. The exponent is weakly resolved here. The 11.91 result is a sensitivity found during exploration. The tests have been used to choose variants, and the bootstrap holds fitted forecasts fixed. A fresh catalogue or a completely nested evaluation is needed for a claim about the selected method. These are forecasts of additional radii in known galaxies, not blind predictions for unseen galaxies. Trying $cH/(2\pi)$ does not measure $H$. It gives about $1.08\times10^{-10}$ m/s², offset from the empirical centre by 0.148 dex. Forcing equality across the sample is particularly poor.

### A more literal active-space source

There is a second experiment that starts even earlier. Let $f_i$ be the two individually normalized exponential densities. Form a local column $\sqrt{w f_1}\,z+\sqrt{(1-w)f_2}\,w'$ with unit lifts. The squared norm contains a third component at $\kappa_m=(\kappa_1+\kappa_2)/2$. With $\gamma=\operatorname{Re}(z^\dagger w')$ its weights after normalization are

$$
\frac{(w,1-w,q)}{1+q},\qquad
q=2\gamma\sqrt{w(1-w)}\,\frac{Z(\kappa_m)}{\sqrt{Z(\kappa_1)Z(\kappa_2)}} .
$$

The source is nonnegative even for a negative cross coefficient unless the normalized construction degenerates. A centrally depleted profile may nevertheless give an outward force. The code floors negative squared speeds for scoring and flags the resulting issue. The negative branch is therefore especially tentative. Trying $\gamma=\pm(M_b/M_{\max})^{1/4}$ gives 15.36 for the positive and 18.17 km/s for the negative branch, worse than incoherent addition. A shift of a transverse pair sends $\gamma$ to $\tanh^2\rho+\operatorname{sech}^2\rho\,\gamma$. Here both original lifts are transverse to the same boost, hence on the same complex ray. Equating this phase cosine to a *different* pair's lane gain is an extra hypothesis. A distance proxy with $\rho\le0.03054$ barely changed the result. This test does not use observed SPARC redshifts. The useful effect so far comes from constraining the population of images.

## 55. A distance rule that clears the initial hurdle

On the boost two-sphere of Paper I, an equatorial starting direction acquires axial component of magnitude $\tanh\rho$. Its deflection is $\delta=\arctan(\sinh\rho)$ and $\cos\delta=\operatorname{sech}\rho$. These are identities. Suppose the clock reads $1+z=e^\rho$ and a ruler combines swept angle with lost axial projection,

$$
r_b=\delta+b(1-\cos\delta),\qquad
D_A=\frac{c}{H}\frac{r_b}{1+z},\qquad D_L=\frac{c}{H}(1+z)r_b .
$$

This imports reciprocity, a length scale and a reception law. The linear and quadratic terms are $HD_L/c=z+(1+b)z^2/2+O(z^3)$. The angle alone gives $b=0$. Choosing $b=1/2$ gives the curvature expected near a flat reference with $\Omega_m\simeq1/3$. That benchmark was known during model construction. The fit over the full sample gives $b=0.512$.

The actual comparison uses 1,580 noncalibrator Pantheon+ rows with $z_{\rm HD}>0.01$ and 1,466 distinct object IDs. Fit a single magnitude intercept in $m_B^{\rm corr}-5\log_{10}[(1+z_{\rm HEL})r_b(z_{\rm HD})]$ with the released diagonal errors. For a split check, estimate the intercept only on the 1,086 rows at $z_{\rm HD}\le0.3$ and score the other 494. Duplicate-object sensitivity checks are in the log.

| Dimensionless ruler | Full diagonal score | RMS magnitude | High-redshift score |
|---|---:|---:|---:|
| $r=\sinh\rho$ | 729.66 | 0.15773 | 218.31 |
| $r=z$ | 1,340.89 | 0.21841 | 890.95 |
| $\delta$ alone | 919.44 | 0.17598 | 445.16 |
| $\delta+(1-\cos\delta)/2$ | 695.49 | 0.15327 | 191.41 |
| Flat reference with $\Omega_m=0.334$ | 694.72 | 0.15324 | 189.77 |

The successful shape is close on these data. The full systematic covariance, peculiar-velocity model and survey corrections are essential to cosmological inference. The free intercept absorbs the absolute scale. The comparison cannot select a value of $H$ to feed back independently into §54. A single shared parameter estimated in one survey and forecast in another has yet to be demonstrated.

**A distinctive failure test.** Since $d\delta/d\rho=\cos\delta$, the effective radial derivative is $dr_b/dz=(1+b\sin\delta)\cos\delta/(1+z)$. If interpreted as a flat optical distance, this fixes $H_{\rm eff}/H=(1+z)\cosh\rho/(1+b\tanh\rho)$. It grows quadratically at high redshift for finite $b>-1$. The distance tends to $\pi/2+b$ in dimensionless comoving units. Check radial and transverse standard rulers together before extrapolating a supernova fit. One may reject the flat optical identification only by providing a different transport calculation.

The observed angular size of a small projected ruler is approximately $K_*^2 R_*/D_A$. It can be arbitrarily small at fixed nonzero distance through retained comparisons. Under the same model an extremely small object is fainter and has a smaller spectral velocity scale. The bare aberration has the wrong redshift–size tendency. A ruler and a selection function are indispensable. At high redshift $D_A$ eventually decreases. The model does not predict monotonically shrinking angles.

The two independent functionals are visible observationally. The mean log wavelength shift on opposite limbs isolates a common clock to first order. Their difference cancels a spatially constant clock and retains internal motion. A transverse gradient of that clock can mimic rotation. A serious joint test would demand a common route model predicting those gradients, the normal, image shear, stellar mass conversion, size and flux. The experiments above establish simultaneous mathematical room for the effects. They do not establish that the arguments of the two functions really come from one stationary process.


## 56. The two hands of the galaxy and the missing choice at the return

I went back to the back-apsis and Hopf-switch entries, Entries 542–544 and 552, the §XXXVIII.48 Hamiltonian and the §XXXIX.7 crossing test in v46.2. The archive already has an unusually useful result here. It distinguishes the *two halves of one pass* from *two successive passes of the same kind*. That distinction makes the active-space proposal much sharper.

### The Hamiltonian already gives the mirror

In the archive's units of $\ell$ and $GM/\ell$, put $s=\sin\chi$ and take

$$
H=\tfrac12p_\chi^2+\frac{L^2}{2s^2}-\frac1s+2s,\qquad
\dot\chi=p_\chi,\quad \dot\phi=L/s^2 .
$$

The image is $\ell\tan\chi\,e^{i\phi}$. As the orbit crosses the equator the image goes through infinity and picks up $\pi$ in azimuth. The positive visible radius is $R=\ell|\tan\chi|$. Away from the crossing and from turning points,

$$
\frac{d\ln R}{d\phi}=\frac{\tan\chi\,p_\chi}{L}.
$$

For an equator crossing $p_\chi$ can keep its sign. It is the sign of $\tan\chi$ that changes. At an ordinary radial turning point on one hemisphere it is $p_\chi$ that changes sign. Neither requires reversing $L$. A rotation by $\pi$ adds a constant to the image azimuth and changes no derivative. The sign quotient alone gives no selective reflection. The orbit at exactly $E_c=1+L^2/2$ for $L^2<3$ approaches the equator asymptotically, with limiting absolute pitch tangent $\sqrt{3/L^2-1}$. A crossing needs energy above this threshold.

Let $\Phi$ be the angle swept from pericentre to equator. At equal visible radius the two image azimuths, measured with the original pericentre at zero, obey $\phi_{\rm in}=2\Phi+\pi-\phi_{\rm out}$. The mirror line is at $\Phi+\pi/2$ modulo $\pi$. The next pericentre advances by $2\Phi+\pi$. If $2\Phi=2\pi$, **the next outward pass is the opposite arm of the first outward pass**, with identical handedness. The returning passes provide another pair of opposite hand. The archive's two-arm resonance therefore solves the spacing problem, leaving a visibility problem.

I reintegrated the system from rest in the radial coordinate at the inner turning point and solved $2\Phi=2\pi$. The numerical energy checks were better than $10^{-9}$ in the dimensionless Hamiltonian.

| $L^2$ | Resonant $E-E_c$ | Interval for spacing within $10^\circ$ of opposite |
|---:|---:|---:|
| 1 | 0.11329 | 0.09063–0.14143 |
| 2 | 0.15567 | 0.13596–0.17895 |
| 2.8 | 0.12800 | 0.11285–0.14601 |

For $L^2=2$ and $E-E_c=0.05$ the turn to the equator is $225.1944^\circ$. The mirror line is $135.1944^\circ$. These reproduce the archive. The result concerns a point-source orbit. Neither the two-component disk fit nor a population of stars has yet been shown to select these energies.

### New candidate from active space for an oriented plane

Section 31 already had an unoriented normal and a relative lane phase vanishing in its plane. Here is a way an ordered set of comparisons can supply the missing orientation. Write three Bloch projectors $P_a=(I+a\cdot\sigma)/2$ and cyclically. Then

$$
-i[P_a,P_b]=\tfrac12(a\times b)\cdot\sigma,\qquad
4\,\mathrm{Im}\operatorname{tr}(P_cP_aP_b)=c\cdot(a\times b).
$$

For an ordered triangle the sum of its three commutators gives the oriented area vector

$$
A=a\times b+b\times c+c\times a=(b-a)\times(c-a).
$$

It uses only rays, is insensitive to choices of lift signs or phases, rotates covariantly, and reverses with the order. It is exactly normal to the triangle. If records lie on one small circle in Bloch space, all nondegenerate triangles have the same normal line. Given a calibrated identification of the Bloch and spatial frames, minimize $\sum_j w_j|n\times A_j|^2$ over unit $n$. The principal eigenline of $\sum_jw_j A_jA_j^T$ selects the best common plane if its top eigenvalue is simple. A nonzero $n\cdot\sum_jw_j A_j$ can then select its sign. Equal weighting of loops and their reverses destroys that sign while preserving the plane. The algebraic identities were checked on 400 independent triangles. No astronomical plane has been fitted this way yet.

The full link to the lanes is particularly restrictive. For central rays of angular length $\chi$ the §31 mismatch is $2\chi\,n\cdot u$ after endpoint calibration. Its mean square has Hessian proportional to $\sum w\chi^2 uu^T$. A plane of admitted rays gives a small eigenvalue in the normal direction. Therefore the *largest* area eigenaxis and the *smallest* mismatch eigenaxis must agree in a common planar solution. This is an independent consistency test once the two types of records have been specified. Neither enforces a distribution of matter by itself.

### A testable selection instead of changing the orbit

Set $B=\operatorname{sgn}(dR/dt)$ on the regular image branches. Let $\eta$ be a signed oriented comparison, for example the above loop area projected on a normal fixed independently by an angular momentum record. A trial relative visibility is $W_B\propto1+B\tanh(\beta\eta)$. A symmetric record population gives no preference. A static scalar depending only on radius also gives no preference. The calibrated relative lane phase **vanishes on the exact disk**, so it cannot alone be this sign. The order of comparisons, a second reference or an endpoint record is essential. If the normal is itself oriented using the same sum, simply dotting the sum into it makes a nonnegative number and loses the independent sign.

At fixed radius let the branches carry radial speeds $\pm u$. With equal underlying residence times, the predicted brightness contrast and mean radial streaming obey

$$
\frac{I_+-I_-}{I_++I_-}=\tanh(\beta\eta),\qquad
\langle v_R\rangle_{\rm vis}=u\tanh(\beta\eta).
$$

Thus a very faint returning branch has a cost in the velocity map if the same tracer carries both signals. The gravitational sum may remain unchanged if the effect is entirely in reception. The visible time density in an annulus is proportional to $\sum_B W_B/|\dot R_B|$. Its surface density requires division by $2\pi R$ and an integral over the distribution of orbits. For the symmetric pair with the above weights the **sum is unchanged**. This is a way to change the handedness contrast while preserving the radial test in Entry 543. A consequence often overlooked is that selection alone cannot repair an incorrect radial residence law. It also does not prevent differential precession from erasing a pattern.

There is a second option. Reflect the return azimuth about the mirror line and then rotate by $\pi$. This gives two matching shapes from just one crossing, but it reverses the azimuthal derivative on that branch. A single smooth invertible screen cannot switch its determinant sign through an ordinary point. Such a rule needs a different chart or a degenerate reception surface and a consistent Doppler law. My preferred first experiment is to retain the Hamiltonian, use successive passes, and test the brightness–streaming relation. Reversing the viewing normal of a whole disk can also reverse its apparent hand on the sky. That global effect does not by itself remove the mirror pair inside an image.

### Sources for the observational tests

- Lelli, McGaugh and Schombert, [SPARC, AJ 152, 157 (2016)](https://doi.org/10.3847/0004-6256/152/6/157), [data release](https://doi.org/10.5281/zenodo.16284118). Numerical tables via the [rotation curve](https://huggingface.co/datasets/scidata-hub/sparc-rotation-curves/viewer) and [catalogue](https://huggingface.co/datasets/scidata-hub/sparc-galaxies/viewer) mirrors.
- Eilers et al., [the Milky Way circular velocity curve](https://arxiv.org/abs/1810.09466). The numerical bins used here are the ones in the archive.
- Brout et al., [Pantheon+ cosmological constraints](https://arxiv.org/abs/2202.04077) and the [released distances and covariance](https://github.com/PantheonPlusSH0ES/DataRelease/tree/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR). This study uses the diagonal columns only.
- The attached computational package includes the tables, per-object residuals, test masks, quadrature, fitting code and the orbit integrations. The atlas plots a fixed-mass two-exponential fit with no Tully–Fisher term, so the extrapolation can be judged before borrowing a label from other objects.


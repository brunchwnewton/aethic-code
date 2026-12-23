# Does the leaf curve earn its shape?

## Addendum on the R1427 reviewer’s control for the R1425 companion

The answer is mixed. The outer forecasts respond to the transition shape. Several simple functions match the leaf closely enough that these data do not identify its exact function. This control applies to the shared-centre law. It does not assess the new density projection of individual components.

I kept the recovered baryonic templates, each galaxy’s total mass, the leave-one-galaxy-out fourth-power calibration, the radius, and the same 1,079 outer radii of 132 galaxies. No shape parameter was optimized. As in §6.5, the scaled columns fit one regularized velocity factor to the inner radii in every model. These are exploratory controls performed after the original data were seen.

Put $C=4/\pi$, $\ell=C\sqrt{GM_b/A}$, $S=\sqrt{R^2+h^2}$ and $t=S/\ell$. Plain means $h=0$. Core means $h$ is the catalogue stellar disk scale. The tested prediction is

$$
V^2=b(R)+\frac{GM_b}{\ell}\frac{R^2}{S^2}D(t).
$$

All seven functions start with $D(t)\sim t$ and approach $C$. Thus the experiment deliberately gives every competitor three ingredients of the leaf prescription, namely the population scaling, the normalization of the inner rise, and the asymptotic speed. Define $x=t/C$.

| Shape $D(t)$ | Plain fixed | Plain scaled | Core fixed | Core scaled |
|---|---:|---:|---:|---:|
| Leaf $D_0$ |21.468|14.227|21.764|13.410|
| $(t+Ct^2)/(1+2t/C+t^2)$ |21.474|14.260|21.785|13.381|
| $(2C/\pi)\arctan(\pi x/2)$ |21.438|14.309|21.249|13.379|
| $Cx/(1+x)$ |22.590|14.495|23.302|13.456|
| $Cx/\sqrt{1+x^2}$ |22.984|14.783|22.160|14.544|
| $C(1-e^{-x})$ |22.731|15.106|22.270|15.639|
| $C\tanh x$ |24.701|15.518|23.446|15.538|

All entries are pooled RMS speed errors in km/s. Extra decimals distinguish numerical results and convey no precision in population performance.

The rational control also matches the first outer correction $C-1/t$. It is intentionally demanding. Its fixed plain error differs by 0.006 km/s. The simpler arctangent control matches the plain score within 0.030 without imposing that outer correction. The scaled core arctangent changes summed squared error by −0.46% compared with the leaf, with a paired 95% percentile interval of −5.36% to +4.81%. The exponential worsens the same score by 36.0% (14.5% to 58.9%). Each interval resamples 132 galaxies 10,000 times with all forecasts fixed. They are pointwise, exploratory intervals without a correction for searching across shapes.

## Interpretation for the paper

> Replacing the common field by several simple saturating functions at matched inner slope and outer normalization gives comparable forecasts for some shapes and substantially poorer forecasts for others. These data constrain a class of transitions. They do not isolate the exact geometrical kernel.

This test cannot apportion the improvement to the Tully–Fisher normalization alone because the inner slope, the radial scale and the catalogue baryons are also shared. A stronger test of geometry would predict a second observable or a response to redistribution of mass that a total-mass plateau alone cannot determine.

I would freeze the primary no-speed-fit shared-centre law and its normalization, using the arctangent as one prespecified shape control. Separately, to test the projection mechanism, compare observed gas-ring features with predictions from the normalized density projection versus the collective field at fixed total mass and centre. The latter preserves the Newtonian squared-speed difference between profiles at fixed common parameters. The projected convolution changes the response to the ring itself. Predefine how the scale is fixed, how the galaxies are selected, the outcome metric, and a tolerance before inspecting external speeds. A new sample can test prediction. Distinguishing the mechanism may still require measuring something other than the plateau.

Run plateau_test.py in this directory with NumPy and pandas. It reads catalog.csv and rotation.csv, independently constructs all seven shapes and writes the per-galaxy residual summary and paired intervals. The companion's original scripts are unnecessary for this control.

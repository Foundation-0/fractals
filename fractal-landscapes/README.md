# Fractal landscapes: midpoint displacement

Status: **exploration, not peer reviewed, no new result claimed.** Started 27 October 2026
([PR #42](https://github.com/Foundation-0/fractals/pull/42)), corrected 26 November 2026 after review.

A 1D landscape generator by midpoint displacement (Fournier, Fussell and Carpenter 1982), in the variant of
Husain et al. 2022, Part II, sec. 3.2, eq. (3) with K = 1, plus a variogram estimator of the Hurst parameter H.
`fractal-landscapes/model.js` is the whole model. It loads in Node (`require`) and in a browser (`window.FL`).

## Run it

- `node tests/fractal-landscapes.mjs`: the checks below, in about 10 seconds (also part of `npm test`).
- `node fractal-landscapes/table.mjs`: every number quoted in this README, 40,000 runs per H, about a minute.
  `node fractal-landscapes/table.mjs quick` runs the same seeds with 2,000 runs, in a few seconds; CI runs that.

## The construction

- Each midpoint is the mean of its two neighbours plus a uniform displacement on [−amp, amp]. The amplitude starts
  at 1 and shrinks by 2^−H per level. Smaller H gives a rougher profile.
- The left end is y[0] = 0. By default the right end is free: y[N] is drawn once, before the recursion, with
  variance (1/3)/(2^−2H − 1/4), so the end-to-end increment matches the first midpoint's fBm scaling.
  `generate(n, H, seed, { pinned: true })` keeps y[N] = 0, the classic bridge.
- The generator is seeded through mulberry32, as in the other studies, with seed 1 by default. Runs are exactly
  repeatable.
- Midpoint displacement is not fractional Brownian motion for H ≠ 1/2. Its increments are not stationary: pairs
  offset by half a lag have a different variance from dyadic-aligned pairs.

## What the estimator measures

`estimateH` fits log V(l) against log l over dyadic lags 1 to N/16, where V is the mean squared increment, and returns
half the slope. On 2^11 + 1 points, free end, with independent seeds, its mean is 0.293, 0.498 and 0.735 for
H = 0.25, 0.5 and 0.75 (40,000 runs each, standard errors 0.0002 or less). So it does not simply recover H.

The total bias splits exactly into two parts, all at the same 2^11 + 1 points. `exactVariogram` gives the generator's
expected V(l) over all pairs, with no sampling noise, and fitting it gives what the estimator would return from a
perfect average: 0.2946, 0.5000 and 0.7397. That separates:

| H | total bias | generator's departure from fBm | estimator's averaging bias on this generator | same, on exact fBm |
|---|---|---|---|---|
| 0.25 | +0.043 | +0.045 | −0.0014 | −0.0018 |
| 0.5 | −0.002 | 0.000 | −0.0020 | −0.0038 |
| 0.75 | −0.015 | −0.010 | −0.0048 | −0.0087 |

- The generator's departure is the noise-free fit minus H. It is largest at small H, zero at H = 0.5, and at
  H = 0.75 it is about two thirds of the total.
- The averaging bias is the mean minus the noise-free fit. It comes from averaging log V rather than V. The last
  column is the same estimator on exact fBm (Davies–Harte, 40,000 runs), where the noise-free fit is H itself. It
  has the same sign and size but is not the same number, because the two processes' variograms fluctuate
  differently.
- Pinned ends, if used, add a third part: the bridge pulls the H = 0.75 estimate down to about 0.71.

## Where the repetition stops

The local H, half the slope of the exact variogram between lags l and 2l, shows over which scales the profile
repeats itself. For H = 0.5 it is 0.500 at every octave from 1 to 1024 points: the generator is self-similar there.
For H = 0.25 it falls steadily from 0.359 at the smallest octave to 0.245 at the largest, crossing 0.25 near lag 512.
For H = 0.75 it rises from 0.701 to 0.761, crossing 0.75 near lag 32. So for H ≠ 1/2 the profile never repeats
itself exactly: its roughness drifts with scale, by 0.11 over ten octaves at H = 0.25 and by 0.06 at H = 0.75, and
at the smallest lags it is closer to 1/2 than H is. A fit over a range of lags returns an average of this drift,
which is the generator's departure in the table above. `table.mjs` prints the local H at every octave.

D = 2 − H is the known graph dimension of fractional Brownian motion (Orey 1970, Adler 1981; see Gneiting, Ševčíková
and Percival 2012). This study assumes it and does not test it. The test prints 2 − H_est with that label. Deriving D
from H in this way is the approach Gneiting and Schlather (2004) warn against, because it fails when the process is
not self-similar. Measuring D separately is left open.

## Checks

`tests/fractal-landscapes.mjs`:

- input validation and exact repeatability;
- the regression step alone: on V(l) = c l^2H it returns H to 1e-12;
- `variogram` on the profile 0, 1, 3, 6, 10 against its hand-computed mean squares, and `estimateH` against an
  independent fit written out in the test over lags 1 to N/16. These need no random numbers, so a variogram that
  sums instead of averaging, or an estimator that fits a different lag range, fails them whatever the seeds;
- exact second moments: y is linear in the displacements, so `exactAlignedVariance` computes the expected squared
  increment over dyadic-aligned pairs exactly. For the pinned generator it equals the closed form
  (4/3)/(2^(2−2H) − 1) · [(l/N)^2H − (l/N)²] to 1e-9 at the dyadic lags 1 to N/2. For the free end it is an
  exact power law c · l^2H at every dyadic lag and every H, which checks the free end's amplitude;
- the noise-free fits 0.2946, 0.5000 and 0.7397 quoted above, from `exactVariogram` at 2^11 + 1 points;
- the generator against the exact aligned moments, over 400 independent seeds, within 4 standard errors at lags
  1, 4 and 16 for each H;
- the estimator's mean over 200 independent seeds against its calibrated expectation (the 40,000-run means above,
  from a separate seed stream, printed by `table.mjs`), within 4 times the combined standard error of the two.
  This detects a change in the code's output, not an error in it; the deterministic checks above do that;
- a small exact-fBm control (Cholesky, 257 points) and the pinned-bridge case, printed for comparison. The
  control at the quoted size is in `table.mjs`.

## What the model leaves out

Uniform rather than Gaussian displacements (a change of under 0.01 in the estimate). Two-dimensional surfaces and
their contour lines. Real topography, which Gagnon, Lovejoy and Schertzer (2006) find to be multifractal rather than
a single fBm.

## Sources

- A. Fournier, D. Fussell and L. Carpenter, *Computer rendering of stochastic models*, Commun. ACM 25, 371 (1982). https://doi.org/10.1145/358523.358553
- A. Husain, M. N. Nanda, M. S. Chowdary and M. Sajid, *Fractals: an eclectic survey, Part II*, Fractal Fract. 6, 379 (2022). https://doi.org/10.3390/fractalfract6070379
- S. Orey, *Gaussian sample functions and the Hausdorff dimension of level crossings*, Z. Wahrscheinlichkeitstheorie verw. Geb. 15, 249 (1970). https://doi.org/10.1007/BF00534922
- R. J. Adler, *The Geometry of Random Fields*, Wiley (1981).
- T. Gneiting, H. Ševčíková and D. B. Percival, *Estimators of fractal dimension: assessing the roughness of time series and spatial data*, Stat. Sci. 27, 247 (2012). https://doi.org/10.1214/11-STS370
- T. Gneiting and M. Schlather, *Stochastic models that separate fractal dimension and the Hurst effect*, SIAM Rev. 46, 269 (2004). https://doi.org/10.1137/S0036144501394387
- J.-S. Gagnon, S. Lovejoy and D. Schertzer, *Multifractal earth topography*, Nonlin. Processes Geophys. 13, 541 (2006). https://doi.org/10.5194/npg-13-541-2006

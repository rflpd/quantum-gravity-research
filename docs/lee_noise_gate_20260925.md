# Lee Torque-Noise Convention Gate

## Decision

The reported noise scale is usable for a clearly conditional feasibility
calculation, not a confidence-level constraint or evidence for excess noise.
No numerical spectrum with estimator uncertainty/averaging metadata has been
acquired. The 95 corrected harmonic amplitudes are not a noise PSD table.
Do not convert their standard errors to a PSD without the window, integration
time, filtering and cut-selection information.

## Primary Evidence

Pinned Lee2020v1 PDF p2 Fig2 was rendered and visually inspected. The vertical
axis is torque power/Hz in (fN m)^2 s, not amplitude spectral density. The
horizontal axis is turntable harmonic n, not frequency in Hz. Caption: a run
at separation72um, assumed Q1000, 18th harmonic at half the free frequency,
120th at10/3 times it. The free oscillation is the36th harmonic. The text gives
I=91.7 g cm^2 and omega0=.0184 s^-1. Its equations use omega0 as angular
frequency. Thus f0=.00292845Hz and T0=341.48s.

Thesis pp80-82 gives the internal-loss response and explains differing
turntable settings between runs. Its p96 states viscous damping was neglected;
pp97-101 describes readout and separation-dependent noise. It does not support
calling the entire spectrum a constant thermal floor. The p96 extracted
thermal-torque equation lacks the necessary spring/loss factors; the formula
below is derived from the stated response, not copied from that line.

For positive frequencies the internal-loss mechanical inverse response is
chi^-1=kappa-I omega^2+i kappa/Q. The usual classical one-sided fluctuation-
dissipation convention gives

    S_tau,one(f) = 4 kB T kappa/(Q * 2pi f), kappa=I omega0^2.

This convention is consistent with the plotted thermal-curve scale. It is
not independent verification of the original PSD estimator implementation.
Viscous damping instead gives a constant4 kB T I gamma; the two forms coincide
only at resonance if gamma=omega0/Q. TD white torque must not be conflated
with internal-loss thermal noise.

## Conditional Numerical Check

Assume T300K (not a recovered run temperature), Q1000 as in the caption,
I9.17e-6kg m^2, omega0=.0184rad/s and this run's36th-harmonic resonance:

| n | Frequency Hz | One-sided thermal PSD N^2 m^2/Hz |
| --- | --- | --- |
| 18 | .00146423 | 5.59090e-30 |
| 36 | .00292845 | 2.79545e-30 |
| 54 | .00439268 | 1.86363e-30 |
| 120 | .00976150 | 8.38635e-31 |

These are model evaluations, NOT digitized observed bins. The scale near
n120 is consistent in order with the1e-30 budget in the rotational-CSL paper.
Its PDF p5 labels the resonance1.8e-2Hz, unlike the original angular-frequency
convention. Do not propagate that label into a factor2pi error or infer the
authors' computed bound is wrong from the label alone.

The CSL paper defines a two-sided correlation Fourier transform while its
thermal expression has the familiar one-sided4kBT factor. Our TD calculation
explicitly uses Q_tau for two-sided and2Q_tau for one-sided. A copied number
cannot settle this normalization. No rescaled CSL exclusion is claimed.

Sources: [Lee2020](https://arxiv.org/pdf/2002.11761v1),
[rotational CSL v2](https://arxiv.org/pdf/2402.13057v2), and the pinned
Lee thesis in `data/raw/short-range-author-sources-v1/`.

## Reproduction And Next Action

`scripts/lee_noise_conventions.py` and three tests fix frequency conversion,
loss scaling and resonance normalization. Outputs and source/code hashes are
in `data/derived/lee-noise-conventions-v1/report.json`. Seven focused tests
(noise plus TD torque) pass. No fit, spectrum digitization, background
subtraction, confidence interval, external review or discovery.

Next derive the TD angular Fourier response for the actual two-annulus density
and check whether a fixed sigma=100um diagnostic predicts noise remotely near
this scale. Sigma is a declared feasibility point, not allowed, preferred or
excluded. Require a converged geometry integral before quoting a scale ratio.
If uncompetitive, stop this apparatus route; if potentially competitive, seek
the PSD metadata rather than relabel this budget as a measured limit. Do not
optimize geometry, scan sigma, reopen the force fit or claim new physics.

All processes completed; original broad goal remains unresolved.

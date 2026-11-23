# Kerr Asymptotic Probe And Constrained Fits

## Full Kerr Probe

The symbolic angular equations were derived in the diagonal Schwarzschild
sector, with spin effects excluded by power counting. Test that assumption with
the full Kerr metric and local linear Ricci operator, converted to Einstein form.
Three explicit polynomial probes cover nonconstant leading c(u), nonconstant
next-order t(u)/e(u), and the regular branch c=C, d=t=e=-C. H2=-c/2 in each probe.

Evaluate spins 0, 0.85, 0.99 at u=0.23,0.71 and radii 256,512,1024,2048,4096.
Scale the six diagonal/ru/ur components by their expected inverse-radius powers.
Compare to the saved symbolic coefficients, including first-order Richardson
extrapolation from the last two radii.

All 18 cases pass preset gates: final scaled discrepancy below 0.01,
extrapolated discrepancy below 1e-5, and final error contraction below 0.6
unless below a 1e-9 roundoff floor. Largest final discrepancy is 2.654e-4;
largest extrapolated discrepancy is 2.176e-7. The regular branch still has
finite-radius residuals: only its leading asymptotic coefficients vanish.

This corroborates the asymptotic rows for sampled polynomial probes. It does
not establish full Kerr symbolic completeness, test tphi equations, or qualify
a physical metric. Numerical replay passed.

## Controlled Boundary Variant

Keep the clustered cache, training/test points, two weights and kappa constraints
fixed. Add only the three derived asymptotic relations:

    H3(0,u) constant, value free
    rp*H1_x(0,u)+H3(0,u)=0
    rp*H4_x(0,u)+H3(0,u)=0.

Run degrees14/14,14/18,18/18. All reduced systems retain full column rank
(387,487,643 unknowns respectively). Results:

| Degree | Weight | Free asymptotic scale | Test / edge residual |
| --- | --- | ---: | ---: |
| 14/14 | Row norm | -1.118685 | 0.001702 / 0.013954 |
| 14/14 | Component RMS | 808.187896 | 0.004551 / 0.003385 |
| 14/18 | Row norm | -1.118730 | 3.676e-5 / 3.296e-4 |
| 14/18 | Component RMS | -0.745015 | 3.989e-5 / 3.468e-4 |
| 18/18 | Row norm | -1.118735 | 3.755e-5 / 3.275e-4 |
| 18/18 | Component RMS | 3.128349 | 4.256e-5 / 3.461e-4 |

Maximum field disagreements between weights are 801.417, 0.37006, 4.20591,
respectively. The previous unconstrained14/14 difference was807.719. Thus
asymptotic rows do NOT resolve the instability. Component-RMS condition numbers
still reach2.35e10, versus3.15e5 for row normalization.

Row-norm14/18->18/18 field change is4.833e-6, but second-derivative changes
reach0.02944. No global derivative convergence follows from the smaller field
change. Boundary residuals below1.28e-13 reflect enforced constraints, not
independent validation.

## Decision

Retain both old and new variants as DIAGNOSTIC_ONLY. The hypothesis that missing
asymptotic rows alone explain the weight instability is not supported by this
controlled test. Their derivation remains useful, but an apparent charge defect
was not the whole problem. Do not promote the nicer-looking row-normalized fit
to a physical solution or arbitrarily fix the free scale.

Next investigate radial scaling of the equations and singular conditioning:
compare decay-aware row/component weighting with column equilibration controls,
monitor weak-mode amplitude and field stability, and separate truncation-error
amplification from floating-point sensitivity. Use fresh radial tests before
claiming any convergence. No new physics, metric qualification or QNM inference.

## Reproduction

- `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_kerr_asymptotic_probe.py --verify`
- `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_asymptotic_fit.py --verify`

Reports with hashes and retained coefficients:
`data/derived/sgb-kerr-asymptotic-probe-v1/report.json` and
`data/derived/sgb-rotating-asymptotic-fit-v1/report.json`.
Fit replay uses the frozen cache and shared numerical tolerance comparator.

# Spatial Wall Removed by Continuous Fourier Integration

The previous turn identified substantial lateral sensitivity. This turn
implements the independently reviewed continuous-x formulation with
radial decay, retaining finite y boundaries at T=8. No extrapolated fit
or subtraction of earlier wall dependence was used.

Base response: 3.5779670194039714e-5.
Higher y-mode response: 3.578021240805323e-5.
The old L=6,T=8 result differs from the base by2.60375% relative to
the Fourier result. That comparison is diagnostic, not a passing gate.

All six planned empirical numerical gates pass at relative0.001:

| Change | Relative response change |
| --- | ---: |
| k quadrature96 to128 | 1.86036e-10 |
| k cutoff48 to64 | 7.90147e-9 |
| y modes256 to320 | 1.51542e-5 |
| radial quadrature192 to256 | 3.40450e-12 |
| source order64 to80 | 7.11875e-13 |
| projection768 to1024 | 1.82032e-12 |

The exact-source analytic Fourier-tail bounds are7.05911e-24 atK=48
and6.33906e-44 atK=64. Radial tail bound atR=10 remains4.82487e-40.
These are NOT total numerical error bars: the cutoff comparison changes
the quadrature nodes and has numerical error far above the analytic tail.
Do not attribute that observed difference to the physical Fourier tail.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_fourier.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Production exits0. Fourteen focused tests pass, including equality of
the cached matrix implementation to the original, Gaussian Fourier
measure normalization, and independent tail-integral normalization.
No full-suite claim. Report has19 provenance entries.
Full replay exits0 and matches all values/provenance. All owned jobs
are terminal. Independent Anscombe review found no blocking defect in
normalization, source/reflection covariance, state restoration or caching.
The reviewer identified a persisted-test coverage gap for covariance
assembly and restoration; additional reviewer in-memory checks passed,
but those are not substitutes for permanent regression coverage.
Reviewer closed. The cutoff/quadrature interpretation caveat is retained
above rather than presenting the analytic tail as a total accuracy claim.

Report: data/derived/holographic-bulk-cap-join-dn-fourier-v1/report.json
SHA256: 70321f699cf2681b82c89de630ddc612fc95e6719f42241a889f8b524d3688a8

## Remaining Requirements

The y wall remains. Increase T with independent resolution/source
checks or remove it with a continuous y transform. The cap filter and
metric bump depend on y, so the y Fourier kernel is not diagonal:
retain off-diagonal source and perturbation couplings. Translation
invariance in x cannot be transferred to y.

For the next formulation define h_b(q)=integral dy exp(-iqy)
chi_minus(y)*Gaussian_ell(y-by). Retain sum_b sw_b h_b(q) h_b(q')*
and its reflected-cap contribution under(q,q')->(-q,-q'). The probe
couples q and q' through its Fourier transform; y gradients contribute
q*q'. Both momentum measures are dq/(2*pi). The cap prevents replacing
h_b by an uncapped Gaussian transform. Anscombe independently confirmed
this structure. New y-momentum tail and low-energy controls are needed;
the current x-tail bound alone does not supply them.

This is the fixed-source relative covariance derivative for the declared
probe and prescription, before the source-action prefactor. It is not
an entropy coefficient, full gravitational join momentum, state match,
selected modular surface term or QES result. Full goal remains ACTIVE.

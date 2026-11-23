# Two-Stellar-Component Control

## Outcome

Adaptive disk/bulge integration passes an analytic correlated-Gaussian test and
the saved synthetic two-component galaxy control. The synthetic log integral
is-21.27743789052234 versus fixed stellar quadrature-21.27743789057739, a
difference5.50e-11. Doubling the amplitude/angle inner orders changes it by
7.11e-15. These agreements are not a proof of accuracy on real bulge galaxies.
UGC02953, UGC05253 and UGC09133 remain unresolved and were NOT fitted in this batch.

## Method

Integrate both standardized log stellar M/L coordinates over[-32,32]^2. Their
independent standard-normal priors are included in the integrand. Use the same
normalized physical-angle amplitude prior and exact Gaussian-amplitude reduction.
Three bounded optimizer starts locate a scaling point; its value only prevents
underflow and does not replace integration. Breakpoints at the scaling point
and offsets seed adaptive subdivision without changing the prior or integrand.

SciPy1.18.1 cubature uses product Gauss-Kronrod15, rtol1e-5, atol0, maximum128
subdivisions and250000 integrand-point evaluations. Exceeding a budget is a failure,
not convergence. Both control runs converged at39 subdivisions and82834 points,
estimated relative error8.78e-6. Inner orders(amplitude,angle)32/128 and64/256.
Reference fixed stellar order128 in each component, amplitude64, angle256.

The source control is seed9301 from the saved synthetic-validation dataset.
Positive gas/disk/bulge components make the valid prior-domain mass exactly1
here. The Gaussian likelihood maximum times the union-bound prior mass
4*Phi(-32) bounds the contribution outside the stellar square. Relative log tail
bound-513.05 is below the frozen1e-6 tolerance. This is an outside-domain bound,
not an error bound on the adaptive interior or physical measurement model.

Source API inspected locally and checked against official documentation:
https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.cubature.html.
Convergence is not guaranteed by the library; returned status is checked.

## Reproducibility

Scripts/tests: scripts/sparc_two_stellar_control.py and
tests/test_sparc_two_stellar_control.py. Output:
data/derived/sparc-two-stellar-control-v1/results.json, with original synthetic
source SHA256, library version, both runs, reference and stopping diagnostics.
All29 SPARC tests pass. The new analytic test uses a narrow correlated2D Gaussian
with log normalization-700. All jobs finished; numerical threads were limited1.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_two_stellar_control`.

## Next Real-Data Gate

All three unresolved bulge galaxies have negative gas contributions somewhere
in the full release. Check the retained radii, not just the complete curve.
For fixed positive bulge M/L, with disk-force coefficient d_j>0 and signed
gas term g_j, the positive-force domain is

M/Ldisk > max(0, max_j[-(g_j + M/Lbulge*b_j)/d_j]).

Integrate the corresponding disk lognormal survival probability over the bulge
prior to obtain the valid-domain normalization. Handle any zero disk coefficients
as separate constraints and do not assume signed components are all nonnegative.
The synthetic domain-mass-one shortcut cannot simply be reused on real data.

Then attempt one real bulge pilot with explicit domain normalization, finite
budget, inner refinement and tail bound, before expanding to the other two.
Preserve exceptions and nonconvergence; do not raise caps indefinitely to claim
success. Earlier apparent passes still require the physical-angle cross-audit
before predictive interpretation. This establishes numerical machinery, not
new physics, posterior calibration or independent external scientific review.

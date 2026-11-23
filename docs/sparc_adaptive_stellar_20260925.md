# Adaptive Stellar Integration Pilot

## Result

An adaptive one-stellar-component integral passes the separately defined repair
checks for NGC2403 and control UGC07089. Physical data, priors, RAR and selection
are unchanged. Original failed Gaussian-quadrature outcomes remain preserved.

| Galaxy | Adaptive log integral | Refinement change | Estimated relative quadrature error | Log relative omitted-tail bound |
| --- | ---: | ---: | ---: | ---: |
| NGC2403 | -586.30854253 | 2.27e-13 | 3.00e-11 | -39.2253 |
| UGC07089 | -28.31383173 | 5.33e-14 | 1.15e-10 | -510.1740 |

NGC2403's old finest log integral was-585.77576051 and failed order refinement.
Its revised value is lower by0.53278202. The control agrees with the preceding
physical-angle result. These are numerical integrals of a conditional model;
absolute log evidence is not an astronomical exclusion significance.

## Fixed Method

Let z=(log10(M/Ldisk)-log10(.5))/.1, with standard normal prior. Require zero
bulge contribution and nonnegative disk-force contribution for this pilot.
Analytically determine any lower stellar-mass threshold from positive radial
baryonic force at every selected radius. Both tested cases have full prior-domain
mass1. The implementation's finite-boundary epsilon is inactive in these cases;
it would need an additional omitted-strip check before use on a finite threshold.

At each z, integrate the physical amplitude using the existing exact likelihood
reduction and physical-angle prior quadrature. Multiply by the standard normal
stellar prior. Evaluate513 pilot grid points, refine detected interior local
maxima and use their locations as adaptive quadrature breakpoints. Subtract the
largest log integrand to avoid underflow. Refinements:

- z bounds[-24,24], amplitude order64, physical-angle order256.
- z bounds[-32,32], amplitude order128, physical-angle order512.

Acceptance requires log-integral change<.01, quadrature relative-error
estimate<1e-6 and relative omitted-tail bound<1e-6 at the larger domain. These
checks were implemented before inspecting outcomes. Adaptive quadrature error
estimates are numerical diagnostics, not rigorous total error bounds. A finite
pilot grid is not a proof that every possible internal mode was found.

## Tail Bound

For the normalized independent Gaussian velocity likelihood,
L(theta)<=product_j[1/(sqrt(2*pi)*sigma_j)]. The unconditioned standard-normal
mass outside[-b,b] is2*Phi(-b). Multiplying them and dividing by the retained
domain mass bounds the omitted contribution before comparing with the computed
integral. This is independent of the assumed stellar likelihood shape.

At b=24 the NGC2403 log relative upper bound is+185.06, which is uninformative:
a stable integral alone did not justify that truncation. At b=32 it is-39.2253
(about9.2e-18), satisfying the fixed tolerance while leaving the numerical
integral unchanged. This bounds outside-domain contribution, not quadrature
error inside the domain or systematic errors in the physical likelihood.

## Reproducibility

Script: scripts/sparc_adaptive_stellar.py.
Output: data/derived/sparc-adaptive-stellar-v1/results.json, including both
resolutions, prior-domain masses, peaks and tail/error diagnostics. Raw receipt
hashes verified; sample hash retained. Old results were not overwritten.
Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_adaptive_stellar`.

New analytic tests exercise a narrow peak with log normalization-700 and two
separated peaks; all28 SPARC tests pass. No sessions remain running.

## Next Decision

NGC2403 is repaired under this documented pilot policy, not retroactively marked
passed in the original full batch. Four stellar failures remain: NGC5055,
UGC02953, UGC05253, UGC09133. Check component structure before extending this
one-dimensional method; bulge cases require a second stellar integration.
Do not force them into an absent-bulge approximation.

An independent high-order stellar rule on NGC2403/control is the next useful
cross-check, followed by bounded expansion to the other cases with explicit tail
and domain treatment. Earlier apparently qualified galaxies still need the
physical-angle cross-formulation audit before predictive interpretation.
The frozen shape discrepancy has not been evaluated on real residuals. No new
physical effect, quantum-gravity theory or independent scientific confirmation.

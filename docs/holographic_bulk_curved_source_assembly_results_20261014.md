# Curved Source Assembly and Compact-Surrogate Control

## Status

Completed a bounded curved-probe calculation, not the gravitational inverse,
state identification, full entropy correction, or a novelty claim.
Report: `data/derived/holographic-bulk-curved-source-assembly-v1/report.json`.
SHA256: `0adb804511e3b6fa0c5b47907c8e472819ed705d77dd21425e1a7d5c154812f5`.
Frozen inputs remain unchanged. Full numerical replay and all seven input
hashes passed. Two assembly tests and two new bound tests passed.

## Calculation

Actual positive two-cap source, ell=.16, with boundary Weyl probe
sigma(y)=exp(-y^2/(2*.5^2)); both metric components vary. Unlike the prior
lapse family this has delta R=-2 sigma''. Formal exponential radial
weights approximate the normalized compact collar weights.
The half-density heat variation is delta L=-{sigma,Delta}; its fixed
x-momentum decomposition is U0+2k^2 U1. The explicit scalar endpoint term
cancels covariance coordinate transport, not the remaining heat response.
The covariance variation retains radial and tangential-gradient terms.

Base configuration results (dimensionless W1):

| radial width | identity subtraction | plus curvature reference |
| --- | --- | --- |
| .01 | .329395301873734 | .327135483260222 |
| .005 | .345019377617281 | .343889468310525 |
| primary-limit integrand | .362146587861857 | .362146587861857 |

Largest relative refinement change is 1.13403191e-5 across five source,
grid, domain, heat-time and transverse-quadrature configurations.
Both declared gates pass. These are convergence observations, not a
certified quadrature error. The epsilon=0 row evaluates a limiting
integrand; it does not certify convergence of the physical renormalized state.

The alternative reference coefficient c_R=7*pi*epsilon/8 multiplies
Tr(S R). Its variation is already present in the full covariance response
and is SUBTRACTED for the alternative, never added again. Neither
alternative is selected as the physical finite renormalization scheme.
No local UV heat subtraction has been applied here.

## Analytic Surrogate Bound

Supplement: `scripts/holographic_bulk_curved_assembly_bounds.py` using
the previous collar L2 bounds dw, beta0, beta2 and source moments.
Keep positive heat scale, fixed mask, same transport convention, positive
source weights, and total BOTH-cap mass M<=.06366747292040159.
Let W=1/sqrt(2*epsilon), a=ell^2/2, s=a/2. Then

    E_C = 4*pi*dw*(2*W+dw)
    B_H = a*[S0/(2*sqrt(pi)*s^(3/2))
             +S1/(2*sqrt(pi)*s)+S2/sqrt(8*pi*s)]
    B_heat = 2*M/sqrt(8*pi*a)*B_H*E_C
    B_ref = beta2*S2*M0
    |Delta W1_id| <= (B_heat+B_cov)/sqrt(2)
    |Delta W1_curv| <= (B_heat+B_cov+B_ref)/sqrt(2)

Here S0=1, S1=exp(-.5)/L, S2=1/L^2, L=.5. E_C includes both full
covariance and identity-subtraction differences. Split Duhamel at a/2:
early times use integration by parts on the long heat kernel, Minkowski
and the short kernel's unit L1 norm; late times use heat contraction on
delta L H_t. This is not commutation of delta L with heat evolution.
The curvature coefficient difference is <=beta2/2. At flat background
only S delta R contributes. The inherited isotropic Gaussian Fourier
moment bounds conservatively exceed the present y-only moments
(1, sqrt(2/pi)/L, 1/L^2); the x Fourier delta is a measure.

At collar R=.4:

| epsilon | heat bound | covariance bound | reference bound | W1 combined curvature bound |
| --- | --- | --- | --- | --- |
| .01 | 9.14619e-6 | 8.25460e-6 | 1.90138e-8 | 1.23177e-5 |
| .005 | 3.77034e-14 | 5.35753e-14 | 6.52334e-17 | 6.45899e-14 |

These bound ONLY compact-versus-exponential assembly differences at fixed
positive ell under each declared reference alternative. They do not bound
primary-limit error, quadrature, renormalization, or missing gravity.
Numbers evaluate analytic bounds in ordinary floating point, not intervals.

## Review and Reproduction

Internal reviewer Godel confirmed heat factors, covariance gradient sign,
reference sign and no extra cap factor; independently compared Fourier
and position forms to 1.8e-15 and the contact term to 1.1e-17. Subsequently
reviewed the Duhamel and full-surrogate bounds, with the qualifications
above. This is agent review, not independent external physics validation.
Reviewer closed after completion.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_curved_source_assembly.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_curved_source_assembly.py tests/test_holographic_bulk_curved_assembly_bounds.py
    python3 scripts/holographic_bulk_curved_assembly_bounds.py

Historical failures: an unbatched test input was corrected to the helper's
batched interface; a NumPy boolean serialization failure occurred before
report creation and was corrected with native boolean conversion. No
scientific thresholds changed. Original production handle 36541 was absent
on recovery; the saved report was inspected and replayed via session12595,
which exited zero. No production restart or report overwrite occurred.

## Next Gate

This is a contracted Weyl probe, not the full metric boundary forcing.
Derive the remaining tensor/embedding/reference data for the SAME finite
heat preparation, establish its admissible regular Euclidean domain,
and combine the accepted trace reduction and TT inverse without double
counting. Compute induced join curvature from that metric before comparing
the constraint. Do not define curvature using the constraint itself.
State mapping, selected modular surface term and missing matter entropy
remain requirements of the unchanged full objective.

Previous status-only turn: no progress. This continuation: progress through
full replay, reviewed analytic bound implementation, tests and documentation.
Full objective remains active; no completion or blocked claim.

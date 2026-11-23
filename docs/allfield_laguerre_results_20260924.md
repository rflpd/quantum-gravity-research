# Three coupled integrals: weight-matched cross-check

## Result

All three original coupled-field probes pass the preset Gauss-Laguerre
order and finite-tail diagnostics. The first probe also agrees with the
previous panel quadrature. This strengthens numerical integration evidence;
it is not a new physical prediction or a discovery.

The benchmark remains r2,eta.5,mu1000,chi_h1,e.3,zero real Euclidean
perturbation. Integrands are the angularly integrated directional Hessian
of the retained curvature kernel divided by t^3; the Laguerre weights
already include exp(-t). No physical common prefactor is applied.

| Probe | Fine normalized integral | Relative order12/20 difference |
| --- | ---: | ---: |
| k0 | -1.424377916123148e-6 | 2.93084e-12 |
| k1 | -2.563334983235196e-6 | 1.12861e-12 |
| k2 | -1.628098203513962e-6 | 1.59998e-12 |

These printed digits are computed values, not certified significant digits.
All imaginary parts evaluate to zero. Each order difference is below the
preset1e-6 tolerance. The k0 fine result differs from the previous fine/u20
panel integral on [0,40] by1.05818e-15 relative, below its1e-6 gate.
Only k0 has this second-quadrature-family check: do not attribute it to k1,2.
Both methods share kernel and differentiation code, so common errors remain
possible. Their comparison is not an independent physical implementation.

## Tail diagnostic

Separate order8 Legendre quadrature samples [40,60]. It sums absolute
weighted contributions before any angular cancellation. Ratios to the
corresponding fine integral magnitudes are:

| Probe | Absolute finite-tail ratio | Signed finite-tail integral |
| --- | ---: | ---: |
| k0 | 3.40159e-18 | +4.845149230226e-24 |
| k1 | 6.24126e-18 | -1.599842292721e-23 |
| k2 | 9.26611e-18 | +1.508613307877e-23 |

All are below the preset1e-12 ratio. For these samples, absolute and
absolute-signed tail sums coincide; the implementation does not assume this.
There is no certified quadrature error for the absolute integrand, no bound
beyond60, and no derived numerical majorant constant. The Gauss-Laguerre
rule approximates the whole infinite domain, but an infinite-domain rule
does not by itself certify its accuracy. The signs do not diagnose a
physical instability or an observational anomaly.

## Reproduction and tests

Contract: `docs/allfield_laguerre_contract_20260924.md`.
Runner: `scripts/allfield_laguerre.py`.
Receipt/checkpoint: `data/derived/allfield-laguerre-v1/`.
240 tasks,32 single-native-thread workers,60-digit arithmetic,u20;
338.999 seconds. Session53200 exited normally. Receipt113,354 bytes and
checkpoint78,135 bytes, total191,489 bytes. No jobs remain.

The local mpmath implementation documents Laguerre weight exp(-x) on
(0,infinity) in `mpmath/matrices/eigen_symmetric.py`; weighted-moment tests
verify the rule directly. No external source data was fetched. The previous
scientific download ledger remains4,375,978,153 bytes. The100GiB disk reserve
and4MiB output cap passed. Prior frozen source hashes were verified before
execution; new runner/contract and inherited sources are hashed in the receipt.

Sixteen focused tests passed:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_laguerre tests.test_allfield_propertime_pilot tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange
```

The three new tests cover positive weights, task coverage, factorial weighted
moments through degree2n-1, tail-rule polynomial moments, a known exponential
integral, a large cancelling tail that must fail the absolute diagnostic,
corrupted coarse values, wrong prior reference, unresolved normalization,
all source hashes, checkpoint equality and decision replay. The known
constant-integrand check detects accidental double application of exp(-t).
Receipt replay is not a rerun of all240 kernels. No full project suite ran.

## Next gate and remaining scope

The next numerical deliverable is the full integrated33x33 curvature matrix,
with convergence measured on the matrix rather than inferred from three
contractions. The established structural mask permits175 upper pairs per
angular node. A complete order12/20 comparison at two angular nodes would
require (12+20)*2*175=11,200 independent entry evaluations. This is a larger
job and needs an explicit runtime/output budget and verified checkpoint
resume before launch. Previously observed numerical zeros must not replace
the derived mask. Existing direct probe integrals are independent contraction
controls for matrix reconstruction, not additional data to fit away failures.

Accuracy assessment must include matrix-norm differences and appropriately
scaled entry differences, not unstable relative errors of near-zero entries.
The present evidence does not establish matrix-wide internal-u convergence.
The physical program still requires radial dependence, derivative-free loop
accounting, induced background, gravitational constraints/order reduction,
continuation, normalization and conserved flux, EFT remainder and a novel
testable discriminator. Production remains NO-GO; no new physics established.
The prior turn made progress with the panel pilot; this turn adds a different
quadrature family, two more probes and an absolute finite-tail diagnostic.
The broad research goal remains active.

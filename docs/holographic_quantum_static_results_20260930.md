# Static quantum correction benchmark results

September 30, 2026. First executed batch of the new
[quantum extension goal](holographic_quantum_extension_goal_20260930.md).
The known leading scalar mutual-information coefficient is reproduced by
distinct arithmetic routes. All 14 frozen checks pass, the complete report
replays exactly, and 36 holographic unit tests pass (7 new, 29 previous).
This is quantum-field benchmark reproduction, not new physics.

## What was calculated

In the explicitly specified vacuum AdS3 scalar model, Delta=3/2 and
m^2=-3/4 with standard reflecting boundary conditions, the leading scalar
contribution between distant boundary intervals is

```text
I_scalar = x^3/280 + higher powers of x,
x = 4 R_A R_B/[r^2-(R_A-R_B)^2].
```

The classical disconnected surface contribution is zero. The positive
scalar term is a known order-G_N^0 effect. The coefficient is not inferred
from data. This statement concerns a matter sector; no full string spectrum
or microscopic dual CFT has been built. Mutual information counts total
correlations and is not by itself a witness that two regions are entangled.

The [frozen protocol](holographic_quantum_static_protocol_20260930.md)
specifies the field action, vacuum, boundary behavior, expansion and limits.
The underlying result is Agon and Faulkner's
[1511.07462v2](https://arxiv.org/abs/1511.07462v2), printed Eqs3.15-3.17.

## Independent checks

1. Numerical contour integration at four dimensions, compared with the
   analytic gamma coefficient. Worst relative difference 1.481e-29; for
   the primary dimension, 1.263e-33. These are arithmetic errors and a
   controlled integral tail, NOT uncertainties on a physical theory.
2. Exact residue construction of replica polynomials for powers3,4,5,
   challenged by 33 direct trigonometric sums. Maximum relative discrepancy
   5.881e-50. The n->1 coefficients agree symbolically, including1/280.
3. The independently normalized AdS3 radial propagator solves its homogeneous
   wave equation exactly away from coincidence and has unit delta-source
   flux. Its boundary-limit kernel approaches the same coefficient.
4. Four radial cutoffs show bias-reduction ratios3.99868,3.99967,3.99992.
   The pre-run regulator-bias prediction agrees within0.04393% even at the
   coarsest cutoff. Finest kernel coefficient relative bias is8.3333e-6.
   This is a kernel regulator test, not a finite-cutoff entropy calculation.
5. Three interval configurations select the disconnected classical branch
   by direct comparison with connected vacuum lengths. Scale invariance,
   positive leading estimates and deliberately wrong sign/pair-count controls
   pass. A complete finite-x remainder has NOT been computed.

For equal radii1 and center separation8, x=.0625 and the leading term is
8.719308e-7 nats. This is a model estimate, not telescope data; omitted
higher powers mean these displayed digits are not physical accuracy.

The routes share the published replica and holographic assumptions. We have
not independently derived those assumptions, computed a complete bulk
density matrix, or numerically continued arbitrary replica data.

## Sources and reproducibility

Four version-pinned PDFs were archived with URL, timestamp, byte size,
SHA256 and extracted-text hash, totaling8,663,183bytes. No large dataset
or new software installation was needed.

`data/raw/holographic-quantum-static-v1/` holds originals and receipts.
`data/derived/holographic-quantum-static-v1/` holds text, inspected source
page images and the13481-byte report. Report SHA256:

```text
db7a5dcece07509c1100551516036f59f04635c2e31d52cb8abfe9049377d728
```

Pinned dependencies:

```text
scripts/holographic_quantum_static.py
c92ea5b98bf93da2fc957ce65c77b27d2609c3551bd84286313d0a3389208ee7
scripts/holographic_quantum_sources.py
439ebc12edef48c298c361b1a7d5fc8dc5a98473af2d955e3fe56f845fe333c0
docs/holographic_quantum_static_protocol_20260930.md
0dc03f56fb00a4bd04694c6da7c021a01e6ba401b841316e7172bf9016d673a3
```

Reproduce from the workspace root:

```bash
python3 scripts/holographic_quantum_sources.py
python3 scripts/holographic_quantum_static.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
python3 scripts/audit_holographic_information_goal.py --verify
```

All four commands succeeded. The old completion audit remains EXACT,
including preserved failed collocation reports. New report writes are
exclusive-create; do not overwrite code/protocol dependencies of this report.
Environment: Python3.12.3, mpmath1.2.1, SymPy1.12. All jobs terminal.

## Source qualification notes

The QES PDF1408.3203v3 emits a Poppler xref reconstruction warning, with
exit0. Original bytes and text are retained; introductory definitions on
PDFpages3-4 were read, but the whole document is not certified structurally
clean. No coefficient in this benchmark depends on parsing that PDF.

Agon PDFpages8-9 (printed7-8) were rendered and visually inspected. Its
intermediate Eq3.9 has1/(1-n), while Eq3.15 and final positive Eq3.17 use
the opposite sign consistently with physical MI. We use the defining
entropy combination and positive replica derivative, and preserve the
source unchanged. No author-confirmed erratum or discovery is claimed.
Images and hashes:

```text
agon-source-08.png
84eef929aada3599d9dda6b4d4b7bf7f90fc51b205dc4a33efc6ebe229ee4ecd
agon-source-09.png
1392c38ffa9db91aeedf91b5dc6428a5aa5bf213512085755ffc59b0f33f1b3c
```

## Next decision

The static benchmark is complete. The larger goal remains active.
The [prior-art audit](holographic_quantum_prior_art_20260930.md) and
[feasibility decision](holographic_quantum_feasibility_20260930.md)
define the next bounded work. Do not repeat this coefficient at ever higher
precision or treat a passing benchmark as a novel quantum-gravity result.

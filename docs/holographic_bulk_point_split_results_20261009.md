# Actual Source Regulator: Results

October9,2026. Progress on the physical source prescription; the full
bulk reconstruction goal stays ACTIVE and incomplete.

The [derivation](holographic_bulk_point_split_argument_20261009.md)
establishes the complete INTERIOR distributional leading source for a
specified scalar point-split prescription and exhibits an exact nonuniform
boundary layer. Coincidence at fixed positive bulk cutoff is justified;
a joint split/boundary limit cannot replace it without accounting for
the extra trace contribution. The metric boundary functional and
convergence of metric solutions are not yet established.

## Saved Evidence

[Report](../data/derived/holographic-bulk-point-split-v1/report.json)
SHA256: `e87c3ebc64ab6d6d305acbf87a1becb4d09136bba6f9dbd8a3b4f22c569ba104`.
The [protocol](holographic_bulk_point_split_protocol_20261009.md) predates
production. All seven gates and a full fresh replay pass.

| Quantity | Result |
| --- | --- |
| Independent parameter vs polar chi integrals | max relative7.754e-15 |
| Original joint polar-rule refinement | max relative4.499e-14 |
| Actual source limit at z=.005 | max relative2.78532e-5 |
| Actual source finest quadrature refinement | max relative8.710e-15 |
| Finite-split numerical stress divergence | max normalized4.360e-9 |
| Exterior Ward angle projection | all declared zero controls pass |

The actual source center, from s=1,phi=pi/3, is
w=-.30361186526521566-.7464844613185884i,
J_plane=.0027779523636628743. Both reflected supports are implemented.
Source discrepancies decrease by about four as z halves, consistent
with the derived O(z^2) correction. These are finite-cutoff differences,
not certified global error bounds.

The exact coefficient
chi(lambda)=3lambda^2(lambda^2+24)/[sqrt(2)(lambda^2+4)^(7/2)] was
derived AFTER the report; the report remains unchanged. Three separate
postproduction tests check its hypergeometric reduction, integral match
and chi(2)=21/128. Their file
tests/test_holographic_bulk_point_split_closed.py has SHA256
`0dfbbebc92f8f5848c294542d46bc904a7334486c3c3f3cadbb9868087c2d475`;
it is outside frozen report provenance.

Eleven new tests pass. Full bulk suite not rerun; earlier scientific
failures, including the coarse Ward unit assertion, remain preserved.
An initial attempt failed because a NumPy boolean was not JSON
serializable, before any report was created. Explicit boolean conversion
and a serialization regression test fixed that implementation issue
without changing thresholds or calculations.

Review caught that the original report varies radial and angular orders
together, despite the protocol's independent-control wording. A separate
postproduction Cartesian-control report now varies each axis alone for
all five chi samples and the three finest actual-source samples:
[axis report](../data/derived/holographic-bulk-point-split-refinement-v1/report.json),
SHA256 `90fdc013535433cad35c05b5db578424214b4ebe162b2b480382bdac87c43bee`.
All3gates and its full fresh replay pass. Maximum radial change is
4.51654e-14, angular1.82856e-16; all original finest values are reproduced
exactly. No old report, tolerance or scientific failure was rewritten.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_point_split.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_point_split_refinement.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_point_split*.py'
```

## Decision

Use the angular-projected leading scalar prescription and explicitly
ordered coincidence limit for the interior source. Do not feed the
finite-split traceful stress through a TT-only inverse. Source and
observation cutoffs are distinct: this batch uses already-extrapolated
boundary kernels, not a finite source-cutoff action. Proceed to the
boundary variation and full regulated metric problem in the
[source boundary match](holographic_bulk_euclidean_source_next_20261009.md).
No entropy, physical mixed-kernel identification or novelty is claimed.

## Internal Review

Reviewer01a11ffe-0aa7-7532-a786-1b53174804fe independently derived the
trace coefficient, Feynman-parameter normalization, exact chi function,
Ward projection and interior distributional statement. It inspected
implementation/tests, ran the original nine tests, reconstructed saved
arithmetic and all seven original gates, and checked all six original
provenance hashes. It confirmed fixed-epsilon bulk derivatives and the
source chart. Its coordinate-norm conservation diagnostic is not an
invariant norm bound; its finite-z source rows have one orientation.
The source-cutoff/extrapolation limit is a stated leading prescription,
not a numerically tested finite-cutoff boundary action. This is internal
AI review, not external expert validation or novelty certification.
Final supplemental review independently checked all eight one-axis
comparisons and all five supplemental hashes, and ran all11tests locally.
It accepted the sampled axis coverage, not a rigorous error bound. The
reviewer is closed; both full replays and all parent compute are terminal.

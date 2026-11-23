# Selected proper-time response integration results

Date: 2026-09-24. Previous batch: progress, raw curvature extraction and
combined P/Q/Z checks. This batch performs the weighted t integration for
selected Q:H and Z:R responses, not the whole tensor-valued action/current.

## Frozen contract and receipt

Contract: `docs/allfield_propertime_contract_20260924.md`.
Runner: `scripts/allfield_propertime.py`.
Receipt: `data/derived/allfield-propertime-v1/responses.json`.

Six actual process workers, one native thread each,50-digit arithmetic.
Orders16 and24 on panels[0,.01,.1,1,5,20,60], separate order24 tail60..90.
Each task uses the same selected directions and fixed electromagnetic field;
only proper time varies. Receipt retains individual panel contributions,
source/contract SHA256 hashes, thresholds through the hashed runner, check
results and timings. The runner refuses overwrite. Available disk was120GiB
rounded before execution; no large data acquired or deleted.

Weight exp(-t)/t^3 is included. Common physical loop prefactor, spacetime
measure and dimensionful conversions are not. These are Euclidean response
integrals for diagnostic tensors, not measurable black-hole quantities.

## Results

| Field scale | Integral Q:H | Integral Z:R |
| --- | --- | --- |
| 1e-6 | 0.0000227999999999742888 | 7.55029761904332834e-14 |
| 1 | 17.0970831206314062 | 0.0647379610328790762 |

All five encoded checks pass. Largest relative quadrature change is
1.0971338200324529e-15; largest60..90 tail fraction is1.1251634767445994e-26.
The weak Q integral differs from F:H_trace/36 by1.1276842105170685e-12 relative.
Recorded imaginary components are zero at working precision. Run wall time
4.903seconds across6 tasks. These comparisons validate only the selected
contractions; no norm bound on all coefficient components is established.

The60..90 integral is a finite tail diagnostic, not a mathematical bound on
90..infinity. Neither it nor the order comparison bounds higher curvature,
higher derivative, higher loop, UV or other omitted physical contributions.
The strong-field response difference is expected within the retained known
action and is not a new-physics finding.

## Verification

Production command (refuses overwrite):
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m scripts.allfield_propertime`.
Offline receipt verification:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_propertime -v`.
Offline verification passed in0.003seconds. It verifies hashes and replays the decisions
from panel data, not independent recomputation of quadrature or geometry.

## Next gate

The first-gradient P integral has an extra u quadrature and remains undone;
it has NOT been dropped from a claimed full calculation. Next handle that
nested integral efficiently, preserving separate u and t convergence checks.
Then obtain field derivatives/C_F and the covariant derivatives needed for
the full current. No integrated tensor components should be inferred from
the two scalar contractions above. Background, complete mode projection,
constraints, order reduction, EFT remainder and a qualified observable remain
open. Production stays NO-GO; no physical flux or discovery established.
No downloads or ongoing jobs; source ledger4,375,978,153bytes unchanged.

# First bulk reconstruction state dictionary results

October 1, 2026. Progress under the NEW active
[bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
The previous goal remains complete; this new goal is not complete.

## Result

A finite-regulator construction gives two different reduced-state paths
with the same tangent and therefore the same quadratic relative entropy.
Their entropy curvatures differ by the explicitly computed modular-energy
acceleration. This supports a possible restricted comparison strategy;
it does not establish the required continuum Euclidean-source dictionary.

Three fixed oscillator cases pass the frozen tangent, trace, Hessian and
entropy-curvature tests. The largest finest-step scaled error is
1.66e-7, below the predeclared 1e-4 tolerance. The independent analytic
review agrees with the finite-dimensional identities and identifies the
normalizability/source/gravitational-order limitations below.

| Dimension | Quadratic relative entropy Q | Half the modular-energy acceleration |
| --- | ---: | ---: |
| 6 | 1.1661562002577497 | 1.8605898942421346 |
| 8 | 0.9970278185778214 | 1.5362433013724677 |
| 10 | 0.6182844764341666 | 0.8426487360149126 |

The affine entropy coefficient is -Q. The tilted-path entropy coefficient
is the last column minus Q. Thus transferring entropy coefficients without
the acceleration correction is demonstrably wrong, even though the
relative-entropy coefficients agree. These are illustrative finite matrices,
not measured or predicted AdS entropy coefficients.

## Additional controls

The finite Schmidt-purification calculation proves the single-X reduction
for a specified linear excitation on the two factors. Explicit partial
trace agrees with X rho X^dagger/Z to matrix norm
1.1485913163110961e-16. Replacing the required transpose with an adjoint
produces error 0.40538583217925994. Complex coefficients are important for
this negative control. The physical continuum mode expansion still needs
its own justification and bounds.

The next-order reference-variation identity was checked using arbitrary
fixed 2x2 matrices, without input from the old replica answer. The tangent
term is 0.008333333333333335 and the reference term is
-0.0010836855578067245, giving 0.0072496477755266105. Direct differentiation
of the full matrix Hessian agrees to 1.48e-13 at the finest step. The
quadrature routine's error estimate is 4.55e-11, not a certified bound;
the closer agreement is a numerical diagnostic. This checks an identity,
not the actual gravitational reference correction.

The stationary-surface bookkeeping identity also passes exactly for the
fixed 2x2 Hessian. On shell its contribution is -6 G epsilon^2 in that
example. No actual QES Jacobi operator or gravitational diagram has been
computed. In particular, this negative example does not establish a
universal Lorentzian sign.

## Review and feasibility

The [independent review](holographic_bulk_state_independent_review_20261001.md)
was returned before the later Schmidt and reference-variation controls.
Its agent could not inspect local code or sources due to its still-failing
sandbox; the parent saved its completed analytic findings verbatim in
substance, with the provenance boundary explicit. Do not count it as a
numerical or full-code review. Subsequent access to the completed agent
handle returned not-found; no live reviewer job is being presumed.

GO for the finite-regulator construction and further derivation of an
admissible source map. NO-GO for substituting our affine mixture into the
published diagram coefficients without that map. This does not prove
mapping impossible. First-order equivalence at G=0 is insufficient at
O(G epsilon^2): both reference and tangent corrections, and any surrogate
acceleration correction, must be accounted for.

The [argument and provisional ledger](holographic_bulk_state_argument_20261001.md)
include the area expansion, surface stationarity and reference-variation
terms. The full requested renormalized ledger is still incomplete: common
UV regulator, gauge, dressing, counterterms, interacting stress/state and
gravitational entropy must be specified and justified. Graviton entropy
vacuum cancellation is not assumed.

## Reproduction and integrity

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_state_dictionary.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_state_dictionary.py' -v
```

Report: `data/derived/holographic-bulk-state-v1/report.json`, SHA256
`42a6963e80a8f2a25bcd1c431621512b5d6ec47c62d827ad6ceaa8f9010a085f`.
It pins script, initial protocol and subsequent argument hashes, versions,
fixed numerical rows and all ten passing checks. The review is a separate
record, SHA256
`83980ebc182d0f2a8d8644529033d365b7f843068ae8ac606fee8e1b2cf0bc14`;
it is not represented as a dependency hash inside that report.

All four scientific-upgrade flags remain false: continuum source matched,
gravitational order matched, selected diagram reproduced, and new physics.
The report is exclusive-create. Replay passed; old reports and baselines
were not changed. The existing pinned primary-source archive also verified
without downloading any new files.

Retained failures: initial sandbox initialization failed before execution,
the agent's sandbox remained unavailable, and its later handle was absent.
Parent execution recovered after the user changed permissions. Initial
focused tests passed 12/12, subsequent added controls passed 15/15; these
are overlapping runs, not 27 distinct tests. A later widely separated
probability test guards stable logarithmic divided differences.

Final verification: 16 focused tests pass, and the full regression runs
pass 254 holographic, 67 entropy and 10 citation tests: **331 distinct
tests**. The focused 16 are included in 254. Full holographic runtime was
120.570 seconds. Report replay and existing primary-source receipt checks
pass. All parent command sessions are terminal; the completed review's
handle is absent, not a presumed ongoing job.
The final documentation check used a Markdown parser after a simple pattern
mistook mathematical notation for links. One inline formula was code-formatted
to avoid rendering a false link; the review hash above reflects that formatting
change. All six actual local links in the five new documents resolve.

## Goal coverage

| Required deliverable | Current evidence |
| --- | --- |
| Physical state dictionary | PARTIAL: finite-regulator reduction and tangent identities tested; admissible boundary source and continuum map missing. |
| Complete regulated same-order ledger | PARTIAL: kinematic expansion and missing entries identified; physical regulator, gauge, counterterms and gravitational entropy unresolved. |
| Selected published graviton diagram including surface term | NOT YET REPRODUCED. The finite shape identity is not this diagram. |
| Independently challenged feasibility before adaptation | PRELIMINARY: analytic challenge obtained; transplantation withheld. No full physical feasibility approval. |
| Missing matter contribution and independent bulk sum when justified | NOT COMPUTED; prerequisites not yet satisfied. |

These explicit gaps keep the full goal active. Passing the current tests
does not substitute a finite-matrix objective for the approved reconstruction.

## Next action

Derive the map from a smooth Euclidean double-trace source, supported away
from the preparation slice, to the reduced tangent. Check its actual range;
an arbitrary quadratic modular generator need not be preparable by the
allowed local boundary source. Compare with the required affine tangent
and keep normalization, time-reflection and support conditions explicit.
If this remains unproved, reproduce the selected graviton contribution in
the paper's own source family before any transplantation. Freeze the
renormalization and same-order term ledger before attempting a missing
matter term. The ultimate unification ambition remains unsolved.

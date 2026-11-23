# Quantum geometry synthesis results

October1,2026 London. Previous goal turn: PROGRESS, closing the continuum
Hessian identification. This turn combines that result with geometry,
audits the approximation hierarchy, and updates the prior-art assessment.
The original goal remains ACTIVE and unchanged, not complete or blocked.

## Physical outcome

The [synthesis argument](holographic_synthesis_argument_20261001.md) gives
a full-matter-entropy constraint at leading G^0:

```text
|DeltaS_gen^(0)(epsilon)-[epsilon K_boundary-epsilon^2 D2]|
 <= (epsilon^3/2) K4^(3/4),             0<=epsilon<=1.
```

The area response and quantum entropy use the same state, wedge and
subtraction at this order. The approximate R^6 and R^8 prediction remains
unfitted. Combining the two sides numerically is a consistency check,
not a new independent calculation of nonlinear entropy.

An important scope limit is now explicit: the known omitted stress sector
has leading size G R^4, while the scalar contribution begins at R^6.
Thus reducing R at fixed finite G eventually makes the omitted stress
contribution MORE important relative to the scalar term. The scalar bound
does not control finite-G effects. A working hierarchy for scalar dominance
is G much smaller than R^2, with a calculable geometry factor; suppressing
this stress term below the R^9 scalar envelope is more restrictive, roughly
G much smaller than R^5 at epsilon1. Neither is a bound on all omitted terms.

For example, at(t,center,R)=(.5,.7,.02), the leading stress term equals
the leading scalar term at G approximately2.53457e-4 in AdS-radius units.
It equals the evaluated scalar remainder envelope already at approximately
1.22122e-6. These are illustrative crossover estimates, not measured G,
certified thresholds or a full finite-G calculation. The distinction matters
when turning small-radius numerical accuracy into a physical claim.

## Verification

All9new report checks pass. The nine old physical parameter rows were reused,
with no new spectral quadrature. The separate64-node boundary, area and
bulk integrals agree to8.89e-16 relative, and the boundary closed primitive
to3.34e-16. The27mixture assemblies agree within5.21e-18 absolute.
The deliberately wrong linear-in-epsilon D2 rule is rejected.

Exact symbolic algebra checks mixture powers, surface-displacement orders,
stress normalization and the crossover formula. A separate60-digit thermal
entropy expansion reproduces the stress normalization; its quartic-truncation
remainder has radius-halving ratios63.9432 and63.9858, consistent with the
known sixth power. This is a normalization check, not new thermal physics.

67entropy tests (8new) and65holographic tests pass:132total. The new report
and previous Hessian report pass canonical numerical replay. The original
quench's separate audit reproduces its serialized report and receipt exactly;
its original tuple/list CLI failure remains preserved. All batch jobs exited.
All earlier pinned arguments, scripts, reports and failures are unchanged.

Machine report `data/derived/holographic-quantum-synthesis-v1/report.json`:
SHA256:`fed5c9b54b6bc2b6be0bec63d74abb3322f00cdf4e3b7c8a48777f5f3b620d8d`.
It pins the pre-run protocol, audit-driven order addendum, argument, code,
tests and dependencies. Every numerical interval retains false flags for
rigorous floating enclosure, higher-G enclosure and independent full entropy.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 scripts/holographic_quantum_synthesis.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_hessian_identification.py --verify
OPENBLAS_NUM_THREADS=1 python3 scripts/audit_holographic_quench_replay.py --verify
```

Two new primary PDFs total963868bytes, clean extraction stderr:
1611.02959v1 SHA256
`122fdaa9f16400e66e14072d79ceaf7c3ef6149869ad319fcefb2bc8c9901e38`;
2412.10735v2 SHA256
`dea320c49032a1c60f6526875e95bce52200cba740fd73c6e478b43b84cae06e`.
Receipts include URLs, version, download time, byte count and text hashes.

## Requirement update

| Original requirement | Current evidence and assessment |
| --- | --- |
|Precise open question and prior art|PARTIAL. Two outstanding papers now audited,2026 bounds compared; historical unresolved convergence concern is not proof of current novelty. See the separate prior-art note.|
|Specified quantum model and approximation|Satisfied within the free scalar AdS3 model; the new synthesis explicitly separates G,epsilon,R and fixed vacuum subtraction.|
|Known static correction reproduced independently|Retained static1/280benchmark and source/route evidence in the previous requirement audit; no new static claim here.|
|Feasibility decision before dynamics|Retained feasibility and quench protocols establish the order of decisions; no retroactive model substitution.|
|Matched geometric and quantum order|Explicit synthesized G^0 constraint now includes the full matter-entropy remainder; finite-G use restricted as above.|
|Unfitted prediction and independent challenge|Retained moving R^8 prediction and bulk/replica routes, now backed by the working continuum remainder; synthesis is not counted twice.|
|Novelty and review assessment|Updated: technical review appropriate, novelty unestablished; no external submission or review claimed.|
|Bounded reproducible batches and failures|New checks/replay pass, prior failures intact, local source receipts and proof assumptions retained.|
|No final theory or empirical overclaim|All scope flags retained; no many-worlds, unique string-theory or telescope confirmation.|

The first requirement remains unverified, so the completion audit fails.
This is not permission to redefine the goal as merely passing tests.
The [prior-art note](holographic_synthesis_prior_art_20261001.md) records
the precise candidate, overlap, search limits, and next citation-level action.
Do not launch another precision or coefficient batch to bypass that gate.

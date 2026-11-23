# CP Population Leakage Benchmark

## Result And Scope

The exact-population restriction can be relaxed mathematically. For a CP/TP
four-dimensional channel, independently bounded basis-input leakage delta,
and simultaneous matched complex edge errors epsilon, a sufficient condition is

    -N_ideal + B(epsilon) + 4 sqrt(2 delta) < 0.

The full derivation is in gme_channel_leakage_protocol_20260925.md. It completes
the diagonal part of each Kraus representation into a Schur channel, bounds
the difference of Stinespring isometries, then uses trace/Frobenius and partial
transpose eigenvalue inequalities. It does not assume the actual channel is
diagonal. This is an elementary conservative bound, not an optimality, novelty,
experimental or quantum-gravity discovery claim.

For the fixed baseline, N_ideal=.07812678571987175. The formal zero-edge-error
leakage budget is .00019074358271621114. This is only an algebraic intercept:
epsilon and delta need not be physically independent; exact ideal edge
coefficients themselves impose restrictions on leakage by positivity. Do not
interpret that intercept as an independently realizable experimental tolerance.

## Completed Checks

Sixteen frozen channels: one-qubit amplitude damping, bit-flip mixture and
coherent rotation, each after the ideal unitary at five specified parameters,
plus complete depolarization. All transfer-coefficient identities, Schur bounds,
trace-norm leakage bounds and PPT upper bounds pass at 1e-12 tolerance.

At p=1e-4, all three families have epsilon and delta approximately 1e-4,
with PPT upper bound -.02134611 and hence conditional certification. At p=.01
the bound is inconclusive although these outputs remain entangled. Complete
damping has PPT minimum zero; complete depolarization has minimum .25. Neither
is falsely certified. Coherent rotations preserve the ideal PPT spectrum,
as expected for local output unitaries; observed changes remain below 1e-15.

All ten focused channel tests pass, including 12 additional seeded complex
isometries, invalid-input rejection and exact-channel checks. These finite
controls validate implementation, not the universal mathematical proof.
No unrelated test suite was rerun. No author code, solver or new data acquisition.

Artifacts: data/derived/gme-channel-leakage-v1/{design.json,checks.json,kraus.npz}.
Design contains input, implementation, test and protocol SHA256 hashes verified
after execution. Kraus archive SHA256:
484d74b24236d6114b1488ba901fade0b3aea001e3a84cb58a6ac7eca2cc543f.

## Next Decisive Gate

Stop expanding toy-channel controls by default. Audit what the cited physical
experiments actually measure against the certificate's required observables:
basis-conditioned leakage, complex matched edge transfer, input preparation,
readout calibration and simultaneous coverage. Separate directly measured
quantities from mass-transfer, mediator and CP assumptions. If those inputs
are not available, record the empirical application as unqualified; do not
substitute visibility alone, presumed zero errors or fabricated likelihoods.
No external review or empirical entanglement detection has occurred.

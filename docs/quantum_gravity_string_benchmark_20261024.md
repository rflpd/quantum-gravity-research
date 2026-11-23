# A concrete string benchmark and a model mismatch

2026-10-24. The [primary paper](https://arxiv.org/html/2602.11254v2),
sections 2, 4.2 and equations 1.8, 4.14, studies six-dimensional (2,0)
supergravity on AdS3 x S3. Its strong bootstrap ansatz selects n=21 tensor
multiplets, associated with type IIB on K3. The paper also allows an
n-dependent remainder when that restriction is relaxed. This is not an
unconditional deduction of a unique quantum-gravity theory. Its listed
scalar superprimaries have Delta=p with integer p. The T4 theory has
additional field content; setting n=5 in the K3-type calculation does not
reproduce it.

Our [exact algebra check](../scripts/quantum_gravity_string_benchmark.py)
reduces the two published matching residuals to n(n-21)/72 and n(n-21)/40.
Both vanish at 21; zero is also an algebraic root but is outside the
nonempty tensor-external-field problem. This verifies the reduced algebra,
not the derivation of its OPE inputs or functional ansatz. Dropping the
displayed one-half normalization fails at n=21.

Our model-matching inference is separate: imposing m^2=Delta(Delta-2)=-3/4
on those integer-p scalar superprimaries requires p=1/2 or 3/2, so neither
matches. This rejects that direct identification only. It does not exclude
other string states, backgrounds or constructions. Even a matching mass
would still require matching interactions and retained quantum fields.

The full [HTML archive](../data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html)
and retrieval manifest are local. The
[report](../data/derived/quantum-gravity-string-benchmark-20261024/report.json)
records exact checks and input hashes. This existing published result is
a possible method benchmark for a separate model; it supplies no missing
coefficient for the frozen single-real-scalar entropy ledger.

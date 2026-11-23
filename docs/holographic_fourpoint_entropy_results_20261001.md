# Four-point entropy interface: results and next gate

Date: 2026-10-01. Goal ACTIVE. Previous turn classified as progress:
covariant binding and a published Mellin comparison changed the matching
input. This batch advances the missing entropy calculation itself.

## What changed

For the static affine primary/vacuum mixture, the quadratic relative
entropy coefficient is now an implemented one-dimensional functional:

```text
D_rel = epsilon^2 Q + o(epsilon^2),
Q(a) = (1/2) integral_0^1 [F(z,z)-1] dx,
z=sin^2(a)(1-x^2), a=theta/2 < pi/2.
```

F is the normalized full four-point function. This is a specialization
of known modular-response machinery, not a new entropy law. The
[derivation](holographic_fourpoint_entropy_argument_20261001.md) fixes the
bilocal state mapping, modular contour, subtraction and factor of two.
An [independent source challenge](holographic_replica_interaction_source_audit_20261001.md)
confirms applicability to our mixture and records a displayed factor-two
inconsistency in the inspected seed paper's Fisher formula.

The generalized-free integral agrees with the old bulk spectral
calculation in 12 cases to a maximum relative difference of 2.84e-13.
A closed hypergeometric form and direct modular integral also agree.
This gives a checked, inexpensive interface for the interaction rather
than requiring an explicit interacting reduced density matrix.

At fixed physical dimension and unit two-point normalization, the
order-G coefficient is the same integral applied to the full tree F1.
The known stress block is evaluated and gives
Q1_stress=theta^4/40+theta^6/840+O(theta^8). Its theta^6 contribution is
not the full scalar-plus-gravity constant. A crossing negative control
rejects treating this isolated block as the complete four-point function.

The earlier binding-derived scalar logarithm remains a conditional
consistency check. It has NOT been independently computed by the new
interface: the report explicitly marks that result unavailable.

## Feasibility change

GO for the static combined correlator route: compute every graviton
exchange pairing, normalization and required regular/boundary term in
F1, then integrate. The mixed-state preparation is no longer an
unspecified input. This route computes the combined boundary observable
through the bulk correlator dictionary; separate QES/area terms must not
be appended to that complete answer and counted twice.

NO-GO remains for claiming full interacting entropy, a direct termwise
bulk generalized-entropy reconstruction, an interacting epsilon remainder,
a finite-G bound, or a time-dependent order-G extension. Complete F1 and
its endpoint control are still missing. A diagonal ground-state binding
coefficient does not determine F1 or solve this remaining task.

## Reproducibility

- [Implementation](../scripts/holographic_fourpoint_entropy.py).
- [10 focused tests](../tests/test_holographic_fourpoint_entropy.py).
- [Frozen report](../data/derived/holographic-fourpoint-entropy-v1/report.json),
  SHA256 `64565f512211274227a3a6d163d849090c9daaf5eb944b41cf5fd2daf127ce16`.
- Reused existing 1705.01486v3 archive; no duplicate PDF download.
  PDF SHA256 `1f265cad579831da61e5b42958ec68182680ea7c3e6793731ff7b98473f7b866`
  and text SHA256 `1708e500b5aa245885bc3139c28e65b203fb7ab87c183e5e6e69e85a82e4848b`
  agree with its existing receipt. New source inspection scopes are in
  the challenge note; not every linked source has a new local PDF copy.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_fourpoint_entropy.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

144 holographic + 67 entropy + 10 citation tests pass: 221 total.
New report replay is numerical, not bitwise or a quadrature enclosure.
Tests cover the BKM factor, complexified cross-ratio, direct modular
integral, beta/log moments, free hypergeometric form, stress expansion,
identity/crossing negative controls, input rejection and scope flags.
The numerical tests do not prove an interacting continuum theorem.

The independent reviewer is closed; all command sessions are terminal at
this checkpoint. No external review or submission occurred. Prior proofs,
conditional reports and failed approaches remain preserved.

## Next bounded batch

1. Construct the complete identical-scalar, fixed-physical-mass tree F1
   from the archived graviton exchange, including annihilation and all
   crossed pairings. Do not replace it with the vacuum block or infer it
   from the ground-state shift alone.
2. Check crossing, normalization, Ward stress residue, regular exchange
   terms and the independently derived ground-composite logarithm before
   entropy integration. Keep zero finite scalar contact coupling explicit.
3. Control the z->0 endpoint sufficiently for the perturbative integral,
   compute Q1, and compare its logarithm without fitting the boundary target.
4. Independently challenge the combined observable and assess overlap
   with current work. Novelty and the original precise community-open
   qualification remain unestablished; the overarching goal stays active.

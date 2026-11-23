# Fixed-theory entropy matching results

Date: 2026-10-01. Goal ACTIVE, unchanged. This batch implements the
approved matched-order direction after the ADM and mixture checks.
It supplies a conditional boundary matching target, not a full bulk
entropy calculation, a new theory, or a novelty claim.

## What was obtained

The [protocol](holographic_fixed_theory_entropy_protocol_20261001.md)
defines the vacuum and primary endpoint at each fixed theory before
forming their affine mixture. It does not identify Hilbert spaces or
differentiate density operators across different central charges.
The exact identity is DeltaS = epsilon K1 - D. The prior free-field
remainder certificate does not justify a finite-G remainder derivative.

For h=3/4, circumference 2pi and angular interval width theta, the
independently reproduced semiclassical endpoint mass gives the following
necessary beginning of the order-G entropy coefficient:

```text
S1(epsilon,theta) = -3 epsilon theta^2/8
                   - (epsilon/160 + epsilon^2/40) theta^4
                   + terms starting at theta^6, possibly logarithmic.
```

The linear terms come from the exact vacuum modular integral; the
quadratic term comes from the known stress relative entropy. No fit
was used. The numerical mass correction inherits the specified endpoint
approximation. The exclusion of other contributions through this order
requires the stated operator-gap assumption, not merely Z2 symmetry.
These are asymptotic coefficients, not an error-bounded finite-G
prediction or an independently evaluated bulk generalized entropy.

## Independent scrutiny

One separate agent checked the modular normalization, powers of theta,
epsilon dependence and stress coefficient against the archived primary
source and thermal expansion. It found no substantive error under the
stated assumptions. Its clarification to show the modular Hamiltonian's
2pi prefactor explicitly was incorporated. This is agent scrutiny, not
external review or formal verification.

A second agent produced the [source normalization review](holographic_scalar_source_normalization_review_20261001.md).
It distinguishes a confirmed internal mismatch from an inferred amplitude
normalization issue requiring further review. Neither is evidence of new
physics. The affected scalar coefficient is not used in this batch.
The source's OPE extraction has not been independently reproduced.

## Reproducibility

- [Implementation](../scripts/holographic_fixed_theory_entropy.py): rational
  coefficients and nine modular-integral comparison rows.
- [Six focused tests](../tests/test_holographic_fixed_theory_entropy.py):
  exact coefficients, direct integration, symbolic series, mixture powers,
  known-modular truncation scaling, scope flags and replay.
- [Frozen report](../data/derived/holographic-fixed-theory-entropy-v1/report.json):
  SHA256 `07a449b1708a754d49239295324b92c9ebd57338bb2cd06d5acfe3f27d554d57`.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_fixed_theory_entropy.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

98 holographic, 67 entropy and 10 citation tests pass: 175 total.
Report replay is numerical, not bitwise. Its modular truncation error
is explicitly not a bound on the uncomputed entropy terms. The report
marks full entropy, independent bulk order-G reproduction, uniform
finite-G error control, scalar theta^6 and novelty as unestablished.
Historical reports and failures are preserved. Both agents closed;
all command sessions completed. No background computation remains.

## Next bounded batch

1. Resolve the scalar dimension and OPE conventions from their primary
   derivation, including the cited 1811.05710, with archived receipts.
   Keep the confirmed mismatch separate from the inferred amplitude issue.
2. Determine whether a logarithmic theta^6 coefficient can be isolated
   without assuming an unresolved nonlogarithmic amplitude. Derive the
   mixture dependence explicitly; do not transfer a pure-state result.
3. Map any justified boundary coefficient onto the missing bulk terms
   in the [order-G ledger](holographic_next_order_ledger_20261001.md).
   A boundary target is not its independent bulk reproduction.
4. Continue the original targeted prior-art qualification. No claim of
   a currently open community problem follows from the checks so far.

Full order-G entropy and a time-dependent extension remain gated on
the interacting-state, geometric, domain and counterterm inputs. Do
not replace this work with more isolated mass coefficients or download
unrelated astronomy data as evidence for this theoretical calculation.

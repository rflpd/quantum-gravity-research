# Nonlinear entropy coefficient and independent bulk challenge

September 30, 2026. Executed under the unchanged
[quantum extension goal](holographic_quantum_extension_goal_20260930.md).
The previous turn was progress: it completed the dynamical first-law
benchmark. This batch adds a genuine nonlinear entropy contribution and
a finite-size prediction, not another linear-modular grid.

## Result and interpretation

All 15 gates in the [frozen protocol](holographic_relative_protocol_20260930.md)
pass. The complete report replays exactly and all 56 selected holographic
tests pass. The previous quench serialization-aware audit and old classical
completion audit still replay exactly. All processes are terminal.

For a centered local-quench interval at t=xc=0, Delta=3/2, and r=R/alpha,
we predict and independently challenge

```text
D2 = (1024/35) r^6 [1-(2/3)r^2+O(r^4)].
```

D2 is the quadratic part of relative entropy, which measures how the
reduced quantum state differs from the vacuum. The leading coefficient is
published. The r^8 coefficient was derived before evaluation from exact
replica residue polynomials and challenged against a bulk spectral integral
constructed from exact global/Rindler mode coefficients. Neither coefficient
was fitted. The computation uses the non-Gaussian one-particle state.

In the source's small-interval, leading-in-G expansion, three-replica cycles
start at r^9, so they do not change this r^8 coefficient. They DO mean that
the full relative entropy has a generally earlier r^9 remainder; the
measured r^10 remainder below is only a property of D2. Full entropy at
finite radius has not been calculated. Novelty is NOT established.

| Radius r | Bulk D2 | Improvement over leading only |
| --- | --- | --- |
| .08 | 7.642214126683e-6 | 5.113 |
| .04 | 1.197146768390e-7 | 23.366 |
| .02 | 1.871962948775e-9 | 96.375 |

The corrected relative remainder falls by15.944 and15.985 when the radius
halves, consistent with the frozen fourth-power prediction. Leading-only
errors are .3569%, .1023%, .02639%; corrected errors are .06980%, .004378%,
.0002739%. These are errors within the quadratic sector, not total errors
of an approximation to all nonlinear entropy.

## Independent checks

The known leading spectral integral was evaluated at Delta1.25,1.5,2.
Maximum target error is1.037e-9 on the base quadrature, inside the frozen
1e-8 gate. Frequency/momentum refinement and a larger integration domain
agree. At Delta1.5, the primary refined value is .4571428571428553 versus
the known16/35. The independent Barnes reduction also yields16/35.

The Barnes route analytically integrates both momenta, then the frequency
convolution, and finally the remaining gamma-function integral. It does
not obtain the result by inserting the desired coefficient into an integral.
Direct momentum quadrature and a40-digit one-dimensional integral check the
reductions. The explicit derivation is in the protocol.

An independently constructed two-mode thermal density matrix checks the
finite-size contraction formula against the exact matrix divided-difference
definition of D2. At12 occupancy levels the relative differences are
1.11e-15 and2.22e-16;8-to12 cutoff changes are at most2.13e-11. These are
finite oscillator algebra checks, not a full AdS discretization.

Exact integer-n replica sums, for n2..5, check the pre-derived small-angle
expansion. Their remainder ratios are16.0031..16.0148. Enumeration includes
all3,15,105 real-scalar pairings
at n2,3,4, respectively; the first nontrivial and three-cycle orders agree
with the stated counting. No continuation of fitted integer-n data is used.

Omitting a contraction channel misses the leading coefficient by26.44-31.13%;
halving normalization misses by50%. Both wrong-model controls are rejected.

## Geometry and claim boundaries

We also combine D2 with the previously independent area and modular
integrals: Sbulk_truncated=Kbulk-D2, Sboundary_truncated=Kboundary-D2.
Their agreement reuses the established modular identity. It is explicitly
NOT an additional independent test of full FLM, nor a computation of all
nonlinear terms. The independent new challenge is boundary r^8 prediction
versus the bulk D2 integral and the oscillator-algebra check.

This is a controlled semiclassical model calculation. It is not telescope
evidence, a solution of full quantum gravity, a string completion, a new
black-hole observation or many-worlds evidence. The moving/off-center
nonlinear extension is not yet implemented. The persistent goal is ACTIVE.

## Evidence and reproduction

The new source [1805.08782v3](https://arxiv.org/abs/1805.08782v3) is archived
with download and extraction receipts:794,037bytes, no extraction warnings.
Printed p18/PDFpage19, Eqs3.31-3.32, was rendered and inspected. The mode
normalization and exponential factors agree with the protocol. Source and
extracted-text hashes are in the report. The leading local-quench integral
is cross-referenced to the previously archived2004.15010v3 Eqs4.76-4.79.

- Report `data/derived/holographic-relative-entropy-v1/report.json`:
  SHA256 `f18e14054a3fe4c51969eeeb84921dac5e72bff74530c266c7e5f8229956195f`.
- Code `scripts/holographic_relative_entropy.py`:
  SHA256 `38de6c62155ed2a8e5ecec31e06d87c0d353f3c64475b61ac69d88ae209ea172`.
- Protocol SHA256 `d92dc360e9dfdcd9fa0eb847b3dac9887cedc87035985ce243562d6341f49593`.
- Source-page render `data/derived/holographic-relative-entropy-v1/source-modes.png`:
  SHA256 `49530377bc2ea834b4d057da924d0d2eebdaa881a76730a27178eef79d1c9074`.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_relative_entropy.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_holographic_quench_replay.py --verify
python3 scripts/audit_holographic_information_goal.py --verify
```

The older quench script's original tuple/list replay failure is still
preserved; only its separate serialized audit passes. This new report's
own exact serialized replay passes directly.

Next: [moving interval and novelty decision](holographic_relative_next_20260930.md).

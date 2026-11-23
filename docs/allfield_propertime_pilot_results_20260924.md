# Coupled proper-time pilot: results

## Outcome and scope

One original 52-slot coupled-field probe now has a checked numerical
proper-time integral of the retained heavy-field curvature Hessian over
[0,40]. All preset pilot gates pass. This is a numerical intermediate,
not a completed physical correction, new physics or evidence for quantum
gravity. It does not establish accuracy for all matrix entries.

At r=2, eta=.5, mu=1000, chi_h=1, e=.3, for probe k=0 and zero real
Euclidean perturbation, the normalized quantity is

```
I = integral_0^40 exp(-t)/t^3 * angular_integral(K''[probe0]) dt
I_fine,u20 = -1.4243779161231464643463056465206952142270854210083e-6
```

Digits above are retained computation output, NOT certified significant
digits. No physical common prefactor, background correction, Lorentzian
continuation or measured signal normalization is included. The kernel is
the R,H-linear/D-quadratic retained curvature sector, not the complete
derivative-free plus curvature action. Profile amplitudes use the existing
normalized units, not canonical electromagnetic amplitudes without conversion.

## Preset controls

Frozen contract: `docs/allfield_propertime_pilot_contract_20260924.md`.
Runner: `scripts/allfield_propertime_pilot.py`.
Receipt/checkpoint: `data/derived/allfield-propertime-pilot-v1/`.

Both angular nodes x=0,sqrt(3/5) are evaluated, with weights
2*pi*(8/9,10/9). Proper-time panels are [0,1],[1,4],[4,12],[12,24],[24,40].
Legendre orders 6 and 10 are compared at internal u order12; the order10
grid is repeated at u20. Differentiation is along the unreduced original
52-slot probe, so this pilot does not depend on the new sparse mask.

| Control | Relative difference | Preset limit |
| --- | ---: | ---: |
| Proper-time order6 vs10 | 3.99027e-8 | 1e-6 |
| Internal u12 vs20 | 4.21298e-24 | 1e-6 |
| Absolute last-panel integral / total magnitude | 1.21677e-11 | 1e-8 |
| Imaginary part / total magnitude | 0 | 1e-30 |
| Maximum small-time weak-coefficient error | 1.16752e-10 | 1e-7 |

Small-time K''/t^3 was compared against the independently expressed local
weak-invariant Hessian at t=.0001 and .00005 at both angular nodes.
The respective errors are (1.09534e-10,2.73835e-11) and
(1.16752e-10,2.91880e-11). Their approximately fourfold decrease is
consistent with the next even-power correction; this is not an extra
fitted error bound. Every error uses a resolved nonzero reference rather
than a unit denominator.

The signed fine/u20 panel contributions are approximately:

| Interval | Contribution |
| --- | ---: |
| [0,1] | -9.19217070786710e-7 |
| [1,4] | -4.85467429421585e-7 |
| [4,12] | -1.96919718568649e-8 |
| [12,24] | -1.44407531742813e-12 |
| [24,40] | +1.73313296160730e-17 |

The last-panel test is the absolute value of its signed integral, not an
integral of the absolute integrand. It can conceal cancellations and does
NOT bound t>40. The sign change in panel contributions is not an anomaly
or instability diagnosis. Quadrature-order agreement is empirical evidence,
not a rigorous bound on quadrature bias or common implementation error.

## Verification and provenance

266 tasks,32 single-native-thread workers,60-digit working arithmetic;
362.445 seconds. The process table confirmed all32 workers using CPU.
Checkpoint writes were flushed after each task. Receipt 133,523 bytes,
checkpoint 91,330 bytes, total224,853 bytes. All inherited frozen source
hashes were checked before execution; runner and contract hashes retained.
No frozen predecessor was edited and no new scientific data was downloaded.
Prior download ledger remains4,375,978,153 bytes. No task is still running.

Thirteen focused tests pass:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_propertime_pilot tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange
```

Four new tests check canonical unit-conversion agreement against the existing
jet preparation, all quadrature moments through degree2n-1 on every panel,
the known constant-density exponential integral, deliberate corrupted-node
and small-time failures, rejection of a zero weak reference, complete task
coverage, hashes, checkpoint/receipt equality and decision replay. Receipt
verification is not an independent rerun of all266 kernels. The full project
suite was not run. Tests retain the distinction between a valid receipt
containing a scientific failure and a corrupted/incomplete receipt.

## Next actions

1. Compare a weight-matched independent proper-time quadrature against this
   panel result, and separately extend the tail interval with an absolute-
   contribution diagnostic. Do not turn an existence majorant into a claimed
   numerical tail constant.
2. Extend the directional controls to the other two existing mixed probes;
   one contraction cannot certify a 33x33 matrix or near-cancelling entries.
3. Choose and cost a full 175-pair-per-node integration only after those
   checks. Reuse validated evaluations where possible; do not multiply the
   old 561-entry workload across a large unbudgeted time grid.
4. Continue the full physical reduction: radial dependence, derivative-free
   sector, induced background, constraints/order reduction, continuation,
   common normalization, conserved flux and controlled EFT remainder.
   Novelty and a testable discriminator remain unestablished.

The previous goal turn made progress by completing the structural-mask
checks and documentation; this turn adds a genuine numerical integral and
its controls. The broad research goal remains active and production NO-GO.

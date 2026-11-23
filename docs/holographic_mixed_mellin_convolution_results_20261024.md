# Finite-lattice convolution qualification and assembly correction

2026-10-24. The balanced convolution reproduces the existing finite
Mellin sum and removes its square-matrix memory requirement. All 36
prospective cases pass the original7gates. On two large-grid comparisons,
the warm three-channel FFT took .101--.104 seconds versus 8.76--9.81 seconds
for the tiled direct sum, an 84.2--96.8 ratio on those implementations.
This is computational progress toward a boundary benchmark, not a new
physics result or an independent bulk entropy reconstruction.

An independent model review accepted the algebra and found two coverage
issues. Separate retained work addresses both: a shared binary64 residue/
prefactor error is corrected by higher-precision outer assembly, and
the originally channel-weighted large comparison is supplemented with
raw/fixed/unweighted-seed/channel/total checks. A complete uniform absolute
floating-error bound remains absent. The original reports are preserved.

## Evidence and scope

- [Prospective pilot](holographic_mixed_mellin_convolution_protocol_20261024.md),
  [algebra](holographic_mixed_mellin_convolution_next_20261024.md) and
  [frozen implementation](../scripts/holographic_mixed_mellin_convolution.py).
- [Independent model review and correction addendum](holographic_mixed_mellin_convolution_review_20261024.md).
  It independently derives amplitude, indexing, Gamma factors, per-channel
  tilt, normalization and residue conventions. It inspects retained
  evidence and hashes without rerunning F1. It is not human peer review.
- [Residue audit protocol](holographic_mixed_convolution_residue_protocol_20261024.md)
  and [script](../scripts/holographic_mixed_convolution_residue_audit.py).
- [Precision correction protocol](holographic_mixed_precise_assembly_protocol_20261024.md)
  and [adapter](../scripts/holographic_mixed_precise_assembly.py).
- [Component-validation protocol](holographic_mixed_convolution_validation_protocol_20261024.md)
  and [script](../scripts/holographic_mixed_convolution_validation.py).
  This last supplement is parent-executed; the review addendum did not
  inspect its completed outputs. It must not be represented as separately
  model-reviewed evidence.

All use the same fixed-physical-D=3/2,H=1 reduced amplitude, unit boundary
two-point normalization and zero independent finite quartic. The spectral
sum, regular constant, all three channels and explicit leading poles are
retained. No entropy target, bulk remainder or physical state was fitted.

## Original pilot

The run completed in 12.24 seconds, with 10, 18 and 8 workers in its dependent
stages, each scientific library restricted to one thread. Reported gains
are comparisons on this run, not a universal speedup against the older
dense implementation. The grid cache already uses the distinct4n+1
frequency sums for its spectral work; that is not a new optimization.

| Check | Evidence |
| --- | --- |
| Independent80digit small direct double sums | 10cases; maximum normalized discrepancy1.020e-14 |
| Original complex-adapter replay | 18cases; maximum channel absolute discrepancy1.288e-14 |
| Source-budget large lattice | 8cases at N4096,h.03,cutoff160,c.25 |
| Normal/doubled FFT padding and two direct tiled comparisons | Maximum normalized difference2.749e-16 |
| Wrong circular/omitted-third-tilt controls | Seed changes1.72731and.771507; both detected |
| Prior source and artifact integrity | Frozen hashes match |

The large grid has n=5334, 10669 frequencies per axis and 21337 convolution
outputs. No full10669-square matrix was allocated. Traced grid-plus-FFT
peak was3,338,822bytes; process peak RSS after FFT was about58MB. These
are different measurements: RSS includes interpreter/inherited state;
tracing may omit native allocations and is not aggregate worker memory.
One hypothetical complex128square alone would occupy1,821,240,976bytes.
The actual cached NumPy grid is linear in n. Timings separately report
traced grid construction and untraced warm evaluation.

The six physical cases still agree with their old pointwise F1 values;
the two synthetic cases test the log tube and spatial-envelope inputs
and are not asserted to be realizable source configurations. No actual
source integral was evaluated. In particular, a synthetic total near
4.75e7 makes a normalized test weaker than an absolute1e-8 requirement.

## Shared-component limitation found and corrected

The original FFT and tiled calculations share explicit binary64 residues
and crossing factors. A separate60/90digit audit at the exact represented
input logs measured a maximum6.6123735376e-8discrepancy in those components
for synthetic-lu-phase. Its second residue contribution differed by
6.35476e-8. Synthetic-lv-phase reached2.832e-9; the six physical probes
were at most5.831e-15. Small FFT/tiled differences cannot see this shared
error. The audit does not prove the complete F1 error equals or exceeds
that component discrepancy; other component errors may have either sign.

The separate mixed-precision adapter retains the raw compensated FFT sum
and evaluates the seed external power/step factor, explicit residues,
crossing factors and final addition at50/80digits. It preserves those
values as decimal complex numbers. Its10small and8large cases pass3gates
in1.66seconds. The maximum small-reference normalized difference is
9.730e-15, and50/80digit normalized assembly change1.386e-50. The residue
channels agree within2.838e-63with the independently stored90digit audit
reference, whose serialization is70significant digits. The largest
old/new channel change is6.9506050555e-8. These are measured comparisons,
not outward enclosures or the accuracy of the full FFT.

Gamma values, frequency nodes, spectral weights/sums, phase arrays and
the convolution remain binary64. Moreover, rounded channel-log differences
inside the FFT need not equal the newly high-precision transformed logs
outside it. The adapter explicitly leaves those errors uncontrolled.
It is a hybrid approximation to the same analytic target, not an80digit
finite-lattice evaluation. The model review's addendum accepts the formula
and this scope; it does not certify uniform absolute accuracy.

## Closing the finite-case seed coverage gap

The review correctly noted that prospective step6 asked for every seed
while the original implementation gated weighted channels. The separate
validation repeats direct contraction only for the same two selected
large cases. It retains raw sums, unweighted fixed inverses, unweighted
poles, unweighted seeds, weighted channels and totals. Every level now
passes the stated normalized5e-11threshold; maximum9.624e-15. Absolute
differences are stored. The two jobs took11.91and11.11seconds in parallel.

Three complex impulse checks verify exact linear-convolution locations,
and a circular control verifies wraparound. All3supplemental gates pass.
The pole pieces in this particular comparison are shared; independent
pole evidence is the separate audit, not their trivial equality here.
The direct reference still shares binary64 Gamma/phase/spectral arrays,
so this closes a finite-case protocol gap, not the common-error problem
for the whole numerical kernel.

## Resource decision and next work

The implementation is useful for bounded pointwise investigation with
the mixed-precision adapter. Do not attach a complete1e-8error bar to
its results: the prior6.046e-9source-uniform budget covers only analytic
pole/mesh/window/modular-tail terms, not floating arithmetic or remaining
integration. The next decision is a tractable, controlled
[source-smearing method](holographic_mixed_source_integration_next_20261024.md).
At the representative free source grid, naive four-leg expansion would
require over21billioncorrelator evaluations per modular node. The measured
FFT improvement alone does not make that practical. No such run was started.

Independent full bulk state/operator construction, complete same-order
ledger, actual pure-source selected volume AND surface, challenged matter
extension and unfitted bulk comparison remain unfinished. The previous
turn was scientific progress: it established the source-uniform analytic
budget. This turn establishes a practical pointwise implementation,
detects and corrects a shared numerical component problem, and records
what remains. Neither turn completes the full active objective.

## Retained artifacts

`data/derived/holographic-mixed-mellin-convolution-v1`:7files/131096bytes.

```
report.json
  7afe67f979a70c99427c82a4a378bdcc57a4fed93aa7642c43e5f17b2425cb15
residue-audit.json
  988997f93a3c410e31acfdcdd75f07510d4c8833a37f6e73bdaab92d57242dc8
```

`data/derived/holographic-mixed-precise-assembly-v1`:5files/59624bytes.

```
report.json
  0a4a3014f4a8d29f67c182eb44d352f35f7e7b14f4a9c267d0659cbdd2db6a0f
validation.json
  97068cf157bc181ab63259b77785b20e15830930649fabbdd2c3f5b462af47cf
```

The complete review SHA256 is
`1d762a029faf309caf61c74494eda0a3d9d10f41fbde88e734c3b769b8e4d892`.
Every numerical output refuses overwrite; the reports carry exact input
and artifact hashes. All owned processes are terminal and the reviewer
is closed. Existing dense progress-0672 and manifest hashes were rechecked
unchanged (0400b305... and e87baf0e...); no rehash of every old dense field
or new dense production occurred. All new work is local.

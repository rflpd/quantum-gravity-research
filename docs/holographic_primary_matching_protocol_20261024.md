# Same-angle primary boundary benchmark: prospective protocol

2026-10-24. The full primary-mixture tree correlator was already completed
on October1. This run reuses it at the interval alpha=pi/4 used by the
new bulk controls. It does not derive a new correlator, infer a missing
bulk term from a residual, or substitute a boundary calculation for the
independent reconstruction.

Existing evidence, inspected before execution:
`holographic_mellin_inverse_results_20261001.md` and its frozen report;
`holographic_entropy_accuracy_results_20261001.md`;
`holographic_entropy_finite_results_20261001.md`;
`holographic_moving_interaction_results_20261001.md` and v2 report.
The reported original hashes match. The moving-v2 and finite-entropy
reports' implementation hashes all still match current files. Their
three-channel F1 is complete at the specified tree order, with physical
D=3/2, unit external normalization, zero independent finite scalar quartic.
The termwise bulk reconstruction remains explicitly false in those records.

The older direct Mellin integral is valid for every fixed alpha<pi/2,
with reviewed endpoint domination; pi/4 is in that domain. Its old
analytic-series API deliberately restricts alpha<pi/6 and its explicit
pole-series certificate needs A<R0<1/2. Do not bypass those restrictions
at A=1/2. Use direct compact-x integration and an independent modular
integration, with numerical refinement of the last integral.

Freeze this protocol and the new implementation before evaluation.
Output data/derived/holographic-primary-matching-v1 must not exist.
No historical files, report values, controls or hashes are overwritten.
Use system python3, up to32workers, one numerical-library thread each.

New alpha=pi/4 configurations:

| Label | x nodes | Mellin poles | frequency step | nominal extent | contour |
| --- | ---: | ---: | ---: | ---: | ---: |
| x32 | 32 | 512 | .04 | 10 | .25 |
| x64 | 64 | 512 | .04 | 10 | .25 |
| x96 | 96 | 512 | .04 | 10 | .25 |
| refined | 96 | 1024 | .03 | 12 | .25 |
| contour | 64 | 512 | .04 | 10 | .30 |
| poles256 | 64 | 256 | .04 | 10 | .25 |
| window12 | 64 | 512 | .04 | 12 | .25 |

Also reproduce the old alpha=.3 result with64xnodes and512/.04/10/.25.
For a different final variable use tau=pi times modular time:

```
Q1=(1/2) integral_0^infinity sech(tau)^2
                         F1(A sech(tau)^2,same) d tau.
```

Use96Gauss nodes on tau in[0,8], with512/.04/10/.25. The reviewed
small-z behavior is F1=O(z^2)+O(z^3 log z), giving an O(exp(-6L))
tail for this integral; no finite-L certified coefficient is claimed.

Save every node, its weight including the entropy factor, cross-ratio
and all three exchange-channel values. Gates are absolute differences,
fixed before observing the new coefficient:

- All finite values and positive total Q1 for the specified examples.
- Old alpha=.3 regression differs by less than2e-10.
- x32/64 and x64/96 differences below1e-8.
- Base/refined Mellin, shifted contour, pole count and window changes
  each below1e-8.
- Compact-x and modular-tau result differ by less than1e-8.
- Nodewise three-channel sum agrees with reported total to1e-13.
- All frozen inputs unchanged.

Use the already reviewed error-budget code for the three Mellin errors:
pole truncation, infinite frequency lattice spacing and finite window.
Evaluate at60and90digits and require agreement1e-12relative. These bounds
cover the continuous final entropy integral in exact arithmetic, not
the final Gauss quadrature, explicit pole rounding, input angle or all
floating arithmetic. Do not treat them as total numerical intervals.

Afterward replay each saved sum with scalar math.fsum, verify every
input/case hash, and require replay difference below1e-12absolute.
Compare only the shared primary state and interval with the preceding
conditional shape result; do not assign this Q1 to finite-T wavepackets
or to the pure double-trace source. No area/shape term is appended to
the complete boundary coefficient. The finite-T contour review is a
separate task; this real-positive-cross-ratio run cannot validate it.

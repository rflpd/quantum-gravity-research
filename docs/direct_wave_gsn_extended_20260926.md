# Independent radial comparison: extended runtime

## Purpose

Validate a component of the existing GR plunge calculation, not a new gravity
model. The independent Julia implementation and the local C++/Python path must
agree without fitting an amplitude, phase or coordinate offset. This is not
yet an independently validated source integral or observable waveform.

## Evidence leading to this batch

- The explicit Vern9 probe in `direct-wave-gsn-vern9-probe-v1` reached
  `module_loaded` but not the first solve marker before its 180-second limit.
- The same script with cached modules and `--compile=min`, stored in
  `direct-wave-gsn-lowcompile-v1`, completed level 1 in 81.052 seconds and
  saved it before starting level 2. The process then reached the overall
  180-second limit and was killed and reaped. The saved TOML explicitly says
  `batch_terminal = false`. This is a partial result, not a passed comparison.
- An exploratory comparison of that coarse row against `PiecewiseIn` gives
  maximum pointwise relative difference 8.19676e-11 over values and radial
  derivatives at six radii. It does not establish resolution convergence.
- This controlled compiler change permits a solve to complete. It supports
  compilation overhead as a contributor to the earlier delay, but does not
  measure the earlier process's precise internal bottleneck.

## Unchanged numerical contract

Spin a=0.7, M=1, s=-2, l=m=2, omega=0.5, IN boundary condition. Radii:
1.8, 2.0, 2.2, 2.5, 3.0, 3.5. Unit Teukolsky transmission normalization.
Vern9, linear method, horizon and infinity expansion orders both 12.

Level 1: rstar boundaries [-30,200], tolerance 1e-10.
Level 2: rstar boundaries [-40,400], tolerance 1e-12.

Fixed gates: maximum pointwise relative comparison and refinement each <1e-6;
angular eigenvalue absolute difference <1e-10; transmission and tortoise
coordinate absolute differences each <1e-12. These are numerical checks,
not rigorous true-error bounds, and the radii do not cover the full source taper.

## Execution and provenance

`scripts/direct_wave_gsn_extended.py` verifies the earlier batch hashes and
reruns its exact Julia command with a new output directory and 480-second
limit. The existing Julia probe and physical settings are unchanged.

Output: `data/derived/direct-wave-gsn-extended-v1/`.
Comparison: `scripts/direct_wave_gsn_vern9_compare.py`, requiring terminal
success and both completed levels. It verifies all 31 pinned source files
against SHA256 and Git blob hashes, the module path, normalization, levels,
and process receipt before comparing. Source commit:
`c21fd88704aec780543a7af3b98c9d6b5b0b4f2e`.

The local radial derivative/tortoise tests and the piecewise domain/join
tests both passed, four tests total, in `.tools/pybhpt` with BLAS/OMP threads 1.

## Result

The extended run exited successfully. Level 1 took 81.355 seconds and level 2
took 217.058 seconds. Both rows are complete and `batch_terminal` is true.
The earlier 180-second allowance was insufficient for these settings.

The executed comparator wrote:
`data/derived/direct-wave-gsn-vern9-comparison-v1/report.json`.
All fixed gates passed:

- Maximum relative value/derivative difference: 1.8525073912504186e-12.
- Maximum relative fine/coarse change: 8.011754736534222e-11.
- Angular eigenvalue, transmission and tortoise-coordinate differences:
  zero at the stored floating-point precision.
- All 31 pinned source files verified against both recorded hash schemes.

The comparator also rejected the earlier timed-out partial batch with an
assertion at its terminal-status check, before writing a comparison artifact.
No tolerance was loosened and no amplitude or phase was fitted.

Reproduction uses `.venv/bin/python scripts/direct_wave_gsn_extended.py`
and then `.tools/pybhpt/bin/python scripts/direct_wave_gsn_vern9_compare.py`
with BLAS/OMP threads set to 1. These scripts intentionally refuse to overwrite
their completed output folders; use new versioned paths for another experiment.
The source and process receipts hash the executed inputs and outputs.

All processes in this batch are terminal. This establishes one independently
implemented radial control, not new physics and not an independent waveform.

## Next decision

If these gates pass, extend independent checks to UP and negative frequency,
including the Wronskian normalization used by the source integral. A radial
check alone cannot certify the full waveform. Do not restart the completed
frequency-resolution sequence or claim a discovery from agreement with GR.

The preceding user-facing status turn was informational, not research
progress. This batch takes the available next action rather than treating
runtime limits as a physical result or an external blocker. Goal remains active.

# Explicit-Gap Tail Radial and Source Pilot

## Result and scope

All four cases (omega +/-0.5, N32/N48) pass the original relative 1e-6
radial/source/normalization checks at eleven gaps from 1e-5 to the finite late
window boundary near 2.491e-14 M. This is a known-GR pilot, not a new finding in
physics or a validated tail integral. The previous support/trajectory batch was
progress; this batch extends it to radial and source evaluations.

## Implementation

Pinned ISEM `_teukolsky_solution_real` ordinarily forms x from r minus the
horizon. Source inspection shows the same result can instead be assembled at
x=-gap/(2*kappa), directly querying `sol.P_solution(x)` and pinned `Tx`:

```text
R = T(x)*P(x)
dR/dr = -(T'(x)*P(x)+T(x)*P'(x))/(2*kappa)
```

`scripts/direct_wave_tail_isem.jl` uses this representation, without evaluating
the package's radius-based second derivative. Negative omega evaluates the
positive-absolute-frequency, reversed-m solution and then conjugates the radial
values and amplitudes. This is the package symmetry convention, not a fitted
normalization. Selector remains unloaded, direct P is present, GSN missing;
warnings are captured and none were emitted. Explicit controls remain those of
the successful dense ISEM control. No pinned source or environment was edited.

Four bounded single-thread Julia jobs ran concurrently, with a 180-second
per-job timeout and process-group cleanup. All finished normally. Script,
manifest, pinned-source receipts, logs, gap list and outputs are hashed.

The comparator independently forms the unreduced source A0*R-A1*R'+A2*R'',
using the radial ODE and literal coefficient transcription at 60 and 90 decimal
digits. Its radius is high-precision horizon plus explicit gap, avoiding the
binary64 subtraction diagnosed previously. Local comparison uses the existing
order12 ingoing horizon series and regularized source. Inputs, GR equations and
angular data are shared; implementations and source assembly differ.

## Measurements

Largest relative differences across all cases:

| Quantity | Difference |
| --- | ---: |
| R | 1.052e-14 |
| dR/dr | 1.076e-14 |
| Unreduced versus regularized source | 1.052e-14 |
| Wronskian normalization versus local reference | 2.525e-10 |

N32/N48 radial/derivative/source arrays are identical at saved precision. The
60/90-digit source calculations also round to identical binary64 complex
outputs. This is not a claim of exact equality or a 60-digit error bound.
N controls matching; it need not change the near-horizon series at these gaps.
Matching split mismatch and normalization were separately checked. Earlier
failed conversion and trajectory-inversion experiments remain unchanged.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_tail_isem_run.py
.venv/bin/python scripts/direct_wave_tail_isem_compare.py
```

Output directories `direct-wave-tail-isem-v1` and
`direct-wave-tail-isem-comparison-v1` refuse overwrite. No process remains live.

Next: build a resolved log-gap quadrature covering the omitted finite support,
use the independently anchored log-gap trajectory and explicit-gap ISEM radial
data on the same nodes, and compare phase-weighted source integrals at two
quadrature orders. The window evaluation near its endpoint should use a stable
complement rather than subtracting two nearly equal numbers. Retain every
failed gate. Only then combine with the checked plunge prefix and assess the
negative-frequency cancellation-aware total error budget. Do not infer a full
waveform, general frequency coverage, or quantum-gravity result from this pilot.

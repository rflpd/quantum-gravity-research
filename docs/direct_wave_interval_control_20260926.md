# Independently assembled exterior source interval

## Purpose and scope

The preceding distribution/window audit made progress but did not assemble a
physical trajectory integral. This batch compares two assembly paths for the
same resolved radial interval r in [1.8,3.5], M=1, a=.7, s=-2,l=m=2,
omega=+/- .5, particle mass set to one. It omits both the initial region above
3.5 and the near-horizon region below 1.8. It is NOT a full plunge waveform,
an intrinsic black-hole signature, or a quantum-gravity test.

No production code, previous completed result or numerical threshold changed.

## Two paths

Local path: PiecewiseIn and pybhpt UP Wronskian, reduced source Q0 R + Q1 R',
QuadratureTrack coordinates, dt/dy divided by |dr/dy|, existing beta-function
smoothstep. Radial inputs are sorted for evaluation and restored to the common
quadrature ordering.

Comparison path: pinned KerrGeoPy trajectory, fresh pinned Julia GSN IN values
and derivatives, directly transcribed unreduced A0 R - A1 R' + A2 R'', and
the explicit radial Jacobian Jt=T/sqrt(Rpotential). R'' is obtained from the
homogeneous radial equation. The source/Jacobian expressions use 60-digit
arithmetic before conversion to the final summation. The window is evaluated
as the explicit degree-seven smoothstep polynomial. The denominator is the
Julia incidence amplitude through W=2 i omega Binc; it is compared directly
with the local Wronskian. No phase, time-origin or amplitude fitting.

Shared ingredients include physical parameters, angular inputs, the published
GR equations and quadrature nodes. This is a separately assembled source using
independent radial/trajectory implementations, not a fully unrelated external
source solver. No claim of complete implementation independence is made.

## Execution

Input script: `scripts/direct_wave_interval_prepare.py`.
Input artifact: `data/derived/direct-wave-interval-input-v1/`.
34 equal radial panels, Gauss8 and Gauss16, 816 total nodes. KerrGeoPy and local
coordinate agreement passes existing fixed gates: max t difference1.89544e-10,
phi2.83649e-11, radius3.21965e-14, theta0. No warnings emitted in this run.

`scripts/direct_wave_interval_radial_run.py` launched two concurrent
single-thread jobs using `direct_wave_interval_radial.jl`, each bounded to600s.
Both completed. Fine settings unchanged from the radial matrix: explicitVern9,
linear method, rstar[-40,400], tolerance1e-12, asymptotic orders12.
Each saved816 values and derivatives to
`data/derived/direct-wave-interval-radial-v1/`.

`scripts/direct_wave_interval_local.py` saved the local integrands.
`scripts/direct_wave_interval_compare.py` verified receipts and assembled the
comparison, retaining arrays, normalization and diagnostic differences.
Output: `data/derived/direct-wave-interval-comparison-v1/`.
Fixed gate1e-6 for relative integral disagreement, pointwise disagreement,
Wronskian disagreement and each path's coarse/fine quadrature change.

## Agreement is not convergence

| omega | Fine integral path difference | Max pointwise difference | Quadrature change |
| --- | --- | --- | --- |
| +.5 | 6.04037e-11 | 3.95127e-11 | 1.00298e-5 |
| -.5 | 5.38695e-11 | 1.51033e-10 | .13130155 |

Wronskian differences are <=1.79839e-12; Jacobian differences<=2.95542e-12;
window absolute difference<=5.71210e-13. The implementations agree on their
shared nodes, but BOTH frequency cases FAIL the declared overall gate because
quadrature convergence fails. `gate_pass=false` is retained. This is not a
physical discrepancy or a pass rescued by close cross-implementation agreement.

Panel inspection localizes the largest changes to r>=3.2, particularly
[3.45,3.5], where the startup window also changes. The interval spans coordinate
times about48.23 to257.92M at the sampled nodes. The negative-frequency phase
is poorly resolved by the initial grid. The truncated coefficients need not
match the much smaller full-source coefficients, whose other regions can cancel
them; do not interpret their magnitudes as novel physical activity.

## Local resolution pilot

Before requesting another independent solve, ran
`scripts/direct_wave_interval_quadrature_pilot.py`. It splits the same interval
at the actual local t=60 startup-ramp endpoint and compares Gauss32/64 on the
resulting35 panels. Output:
`data/derived/direct-wave-interval-quadrature-pilot-v1/`.

Both local changes pass1e-6:

- omega+.5:5.86155e-14, fine coefficient -0.23812740108004626-0.5544828892562906i.
- omega-.5:6.31371e-13, fine coefficient 0.03495479803210085+0.027100640398436706i.

This pilot is LOCAL ONLY and does not retroactively validate the failed
independent comparison. It selects the next sampling grid. Two local trajectory
quadrature regression tests pass. All processes are terminal; no retries or
surviving background jobs. No new-physics discovery.

## Next bounded action

Generate independent KerrGeoPy coordinates and Julia radial samples on the
pilot's exact split35-panel Gauss32/64 grid, reusing the established physical
settings and source definitions. Repeat the combined comparison at the same
1e-6 gates. Do not use interpolation of the coarse samples as if it were fresh
independent data. If the interval passes, extend toward the excluded source
regions with explicit domain checks. Do not restart frequency-band refinement
or the closed heavy-field tests. Broad goal remains active and incomplete.

## Reproduction

```sh
.venv/bin/python scripts/direct_wave_interval_prepare.py
.venv/bin/python scripts/direct_wave_interval_radial_run.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_interval_local.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_interval_compare.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_interval_quadrature_pilot.py
```

Output folders are immutable and scripts refuse overwrite. Use new versioned
paths for repetitions. Reports hash their scripts, data and parent receipts;
pinned sources and the Julia manifest are checked by the acquisition/runtime
chain. The local report includes the loaded compiled pybhpt library hash.

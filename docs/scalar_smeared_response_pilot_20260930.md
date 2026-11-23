# Finite Window Matter Stress Response

## Result

The four-window calculation launched on September 27 completed and left
its report before the interruption. On September 30 the process handle was
missing, no matching process was running, and the retained report was
inspected and replayed. This note closes the missing handover, not a claim
that work continued unattended between those dates.

All 64 refinement settings pass for the frozen restricted occupation change.
The finest susceptibility difference is

```
delta chi = +3.849135017176978e-9
```

This is the specified M=1 matter-stress response to H_int=-integral dx JQ.
It is not a gravitational frequency shift, full Unruh-state result, measured
signal, or new physics. The calculation advances a controlled finite-mass
response tool; it does not solve the quantum-gravity objective.

## Frozen Observable

Minimal scalar mass mM=.4. Occupation increment
delta n=1/expm1(8*pi*omega) applies only to horizon modes in omegaM=.12-.32
and angular sectors ell1/2. Causal partner sectors are ell1/2/3 with no
partner-frequency cutoff. External projection is axial L=2,M=0 of T_tA.

Source center: t'=0, r'=4. Readout center: t=3, r=3. Each temporal bump
has half-width .1 and each tortoise-radius bump half-width .02. Each window
has unit continuum integral. The measure is dt dt' dx dx', not a metric
four-volume measure, and quadrature weights are not renormalized discretely.
The radial light-cone margin remains .3737056 throughout the supports.

## Execution And Checks

The saved causal Chebyshev tables separate the four-dimensional integral
into temporal and radial factors. A seeded small-grid direct summation
agrees with the separated contraction within 2.221e-16. Local continuation
of the saved radial modes recovers their independently retained r=4 values
within 4.504e-14. Both checks use shared underlying conventions, so they
are implementation checks rather than independent physical verification.

The 64 variants span all combinations of frequency nodes 8/12, radial
boundary settings 0/1, time nodes 64/96, spatial nodes 48/64, interpolation
nodes 6/8 and causal grids 256/512. The finest imaginary-commutator
contributions and their maximum variation from the finest setting are:

| Partner ell | Imaginary commutator | Maximum variation |
| --- | --- | --- |
| 1 | -1.192717272100e-10 | 3.512e-16 |
| 2 | -3.280264766239e-9 | 2.300e-14 |
| 3 | -4.495985237278e-10 | 9.780e-15 |
| Total | -3.849135017177e-9 | 3.313e-14 |

Acceptance remains the predeclared absolute 1e-14 plus relative 2e-4 for
each component and total. Correlated numerical variations are not statistical
errors or certified continuum bounds. The result is close to the previous
point value because the selected windows are narrow, not because smearing
can generally be ignored.

The September 30 replay exactly matches all nine checked field groups,
including every response row, inputs, dependencies, settings and code hash.
The added audit independently enumerates the required 64 combinations,
recomputes each acceptance threshold/spread, and checks contribution sums
and the susceptibility sign. It does not simply trust all_checks_pass.

Three focused response tests pass. The broader selected runs total 42
passing tests: 24 scalar-control tests, eight scalar-pilot tests and ten
massive-control tests. This is not a full-repository test claim.

## Decision And Next Work

Close numerical refinement of this particular finite-window diagnostic.
Do not enlarge an arbitrary occupation change merely to maximize its size.
The next missing physical relation is the coupling between the prescribed
projected source and an actual axial metric perturbation.

Derive that coupling from the scalar matter action with explicit index
placement, harmonic normalization, tortoise Jacobian and interaction-
Hamiltonian sign. Include the radial/tensor source components needed for
a gauge-consistent perturbation. Distinguish a response to a prescribed
background perturbation from self-consistent gravitational dynamics.
Only after this map is checked can we assess what part of the computed
susceptibility enters a metric response. Local variations, state transport,
renormalization and background backreaction remain unresolved; no global
gravitational pole or detector forecast follows from this single number.

## Reproduction And Provenance

```
OPENBLAS_NUM_THREADS=1 python3 scripts/scalar_smeared_response_pilot.py
OPENBLAS_NUM_THREADS=1 python3 scripts/audit_scalar_smeared_response.py --replay
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_scalar_*control.py' -v
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_scalar_*pilot.py' -v
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_massive_*control.py' -v
```

Report: `data/derived/scalar-smeared-response-v1/report.json`, SHA256
`3ee49a06cbffc1bff057fbae0b42e359612af75cab09b8bedfc37767361fcc49`.
Machine-readable replay receipt:
`data/derived/scalar-smeared-response-v1/replay_audit_20260930.json`.
The original report is not overwritten by the audit. Its input hashes pin
the radial and causal-table reports. No new sources, package installation,
observation or gravitational QNM calculation was performed in this batch.

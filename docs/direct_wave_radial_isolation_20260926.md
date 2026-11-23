# Near-horizon boundary isolation

Date: 2026-09-26. Previous partial integration batch was progress: it exposed
a failed near-horizon gate. This batch isolates solver components and adds
per-case subprocess timeouts. No new physics or completed waveform.

## Reproducible run

`scripts/direct_wave_radial_isolation.py` separately calls In and Up boundary
solvers for MST,TEUK,GSN at a=.7,omega=.5,s=-2,l=m=2. Seven radial points
cover rstar=-40,-30,-20,-10 and r=2.2,3,3.5. Every native solve runs in a child
process with a15-second timeout. `subprocess.run` kills and reaps timed-out
children. The script continues and records failures; no timeout is counted as
a numerical result.

Executed in `.tools/pybhpt` with one BLAS/OMP thread. Immutable output:
`data/derived/direct-wave-radial-isolation-v1/`. Report and status include
elapsed times, exit status, output and SHA256 hashes of completed arrays.

## Evidence

Five cases completed. GSN In exceeded15seconds and was killed/reaped; GSN Up
completed in6.94seconds. Thus the previous combined GSN stall is reproducible
in its In branch even on seven points, not just a dense integration workload.

MST In approaches the expected unit horizon asymptote: relative leading-order
errors at rstar=-20,-30,-40 are2.70e-4,4.19e-6,6.50e-8. This is supportive
asymptotic evidence, not a proof of exact normalization everywhere.

TEUK In on this deep grid differs from MST In by about3.448e-4 at the exterior
comparison points (similar derivative difference), and4.603e-4 at the deepest
point. Contrast the excellent agreement on the previous shallower radial
grid: solver behavior depends on the chosen domain. Matching normalization
at an overlap point alone would not establish accurate shape near the horizon.

Outgoing solutions agree at r>=2.2 but differ strongly nearer the horizon.
MST Up becomes tiny where GSN Up remains finite. Do NOT use MST Up as truth
merely because MST In has favorable asymptotics.

Using retained arrays, form the mixed-method conserved quantity
`(Rin_MST*Rup' - Rup*Rin_MST')/Delta`, with
`Delta=(r-r_plus)*(r-r_minus)`, and normalize to its value at r=3:

| Up method | Relative W error at -10 | at -20 | at -30 | at -40 |
| --- | --- | --- | --- | --- |
| MST | .776 | about1 | about1 | about1 |
| TEUK | 1.2e-11 | 9.4e-6 | 85.4 | 2.43e9 |
| GSN | 5.9e-15 | 2.8e-12 | 3.0e-8 | 4.7e-5 |

At r=2.2 and3, mixed MST-In/GSN-Up W agrees to about5.5e-15 relative;
at3.5 deviation is1.14e-10. This supports a reliable overlap normalization
region. All methods still belong to the same library, so this is not an
independent-code replication. No new automated unit tests were added; the
six numerical cases and timeout mechanism were executed directly.

## Decision

The continuous-source calculation needs In along the trajectory, but Up is
needed only to determine W in a reliable overlap region. Next evaluate MST
In along the trajectory with separately normalized overlap W, and compare
against the already validated shallow-grid integral. Extend the endpoint only
with independent In asymptotic, derivative, sampling and tail checks. Do not
propagate an outgoing solution inward just to recompute W where it is unstable.
Retain a discrepancy threshold rather than normalizing away shape errors.

This is a revised numerical route, not a passed full-integral gate. The
near-horizon source coefficients and final tail remain unvalidated. No broad
frequency grid yet. All parent and child processes terminal; goal incomplete.

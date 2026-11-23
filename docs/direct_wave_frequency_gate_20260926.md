# Small real-frequency extension

Date: 2026-09-26. Previous Fourier batch was progress. This batch tests whether
the successful single-frequency route transfers. It does not transfer uniformly.
No new physics or inverse-transformed waveform.

## Execution

`scripts/direct_wave_frequency_gate.py` tests omega=-.5,.2,.35,.7 at spin .7,
l=m=2. Each of four frequency setups has endpoints-40,-50 and2049,4097 samples.
Native solver cases run in30second-capped subprocesses. Angular inputs come
from the independent qnm/Jacobi implementation at cutoffs18 and24; then the
pybhpt angular implementation and radial eigenvalue are compared explicitly.
Normalization uses MST In and GSN Up at r=2.2,2.5,3. W consistency threshold
is1e-8, checked BEFORE trajectory integration.

Immutable output: `data/derived/direct-wave-frequency-gate-v1/`.
All16 cases terminated:8 succeeded,8 failed the W gate; no timeouts.
All eight successful array hashes were verified. Failed tracebacks are retained.
The four repeated failures per bad frequency are the SAME preflight failure,
not four independent observations; future batches should preflight once per
frequency before launching resolution cases.

## Outcomes

| omega | W relative variation | Outcome |
| --- | --- | --- |
| -.5 | .05352 | Reject before integration |
| .2 | 5.73e-15 | Four integrations completed |
| .35 | 2.01e-15 | Four integrations completed |
| .7 | 2.07186 | Reject before integration |

At omega .2, angular crosscheck error is1.20e-14; at .35 it is4.44e-15.
Sampling changes at the successful frequencies are below4.67e-9 relative;
endpoint-40 to-50 changes are8.97e-10 and3.39e-10, respectively. These are
selected finite-grid comparisons, not continuum tail/error bounds.

Finest endpoint-50 raw coefficients:

- omega .2: `-0.008579139164487012 + 0.019155875283941942i`.
- omega .35: `0.5752166774625252 - 0.8737549096445714i`.

The negative frequency was computed directly, not inferred from conjugation
of the same m=2 mode. Its failure is numerical, not a physical asymmetry claim.
No source coefficient is accepted for either rejected frequency. The successful
omega .5 work remains valid in its tested scope, not a general solver guarantee.

## Decision

Do not build a broad spectrum with this fixed method pairing. Next compare
MST/GSN/TEUK In solutions over a modest near-horizon/exterior overlap at the two
failed frequencies, while keeping GSN away from its previously failing deep
endpoint. Test whether a near-horizon series joined to outward integration
removes the domain limitation. Any matching must agree in both value and
derivative and preserve W; an arbitrary amplitude fit alone is insufficient.
Use preflight once per frequency and retain all rejected cases.

Executed in `.tools/pybhpt` with one BLAS/OMP thread; angular subprocess uses
`.tools/direct-wave`. No package changes, new unit tests, or external data
downloads. Script assertions plus16 numerical cases and artifact verification
provide the stated evidence. All sessions terminal; broad goal incomplete.

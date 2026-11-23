# Corrected Radial Sequence

## Controlled Batch

Previous turn made progress through the same-input driver comparison. This
batch returns to convergence: radial degrees22/26/30 at fixed angular30, same
dense36 cache (1728 training points), frozen numeric component weights,
Chebyshev primary boundary nodes, coefficient kappa and coefficient infinity
rows. Three process workers fit concurrently. The old radial sequence used
different infinity constraints and is not a substitute for this test.

Scripts: `sgb_coefficient_radial_sequence.py` and
`sgb_coefficient_radial_exterior.py` in `scripts/`.
Outputs: `data/derived/sgb-coefficient-radial-sequence-v1/` and
`data/derived/sgb-coefficient-radial-exterior-v1/`.

## Results

| Radial degree | Free/rank | Condition | Cached interior max | Cached corner max | Fresh corrected exterior max |
|---|---:|---:|---:|---:|---:|
| 22 | 1291/1291 | 3.024e6 | 3.311028e-8 | 1.471180e-7 | 3.983131e-8 |
| 26 | 1543/1543 | 4.590e6 | 6.381047e-8 | 7.145428e-7 | 1.420413e-7 |
| 30 | 1795/1795 | 6.753e6 | 1.677866e-7 | 6.354731e-7 | 7.753018e-7 |

Cached metrics are uncorrected frame_r4-scaled component residual maxima.
Fresh metrics use the same12 exterior probes as previous controls, with
90-digit source/operator evaluation and analytic nullness, kappa and omega
corrections applied. Correction identities, jet derivatives and linearity checks
pass. Frame scaling is not an invariant norm or exact horizon tetrad.

Both cached interior and fresh corrected exterior errors worsen with radial
resolution. The fresh maximum increases by roughly19.5x from22 to30. This
sequence does not demonstrate convergence. The smaller degree22 error is not
a reason to select it as a qualified solution. These observations concern this
numerical formulation, not a falsification of the underlying gravity theory.

## Replay Outcomes

- Degree26 reproduces the previous angular30 coefficient-fit reference.
- Radial22 replay FAILS unchanged tolerance: interior maximum changes from
  3.3110277224253735e-8 to3.2991273716160075e-8, difference1.190035e-10.
- Radial26 and30 fit replays pass; aggregate fit replay exits1.
- Unlike the historical verifier, this runner retains every recomputed report
  in replay-degree-{n}.json and the aggregate in replay-audit.json, even when
  comparison fails. Exclusive replay-file creation prevents accidental retry
  overwrite. Original fits remain unchanged; no tolerance relaxation.
- All three fresh exterior calculations and their numerical replays exit0.

The near-machine-precision variability diagnosed in prior batches remains a
separate issue. Its measured spread at a different degree is not a universal
bound on this sequence. Passing exterior replays does not clear failed fits.

## Next Batch

Complete the common corrected field/derivative comparison and near-horizon
checks for these retained fits, including a precision-step control. Do not
escalate radial degree again merely hoping for improvement. Use those probes
to locate which derivatives and regions worsen, then test a specific source,
constraint or conditioning explanation with a matched control. No metric
qualification, ringdown prediction, or new physics has been established.

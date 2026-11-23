# Full Source Transfer Tests Pass

## Result and scope

Both predeclared transfer frequencies omega0.2 and0.7 pass all16 component,
all4 aggregate and both cross-N1e-6 checks under the frozen settings. No
frequency-specific retuning, normalization fit or relaxed gate was used.
The previous smoke batch and this full-source batch made concrete progress.

Together with the earlier+/-0.5 benchmark, four frequencies now have a checked
finite-window source calculation. This is NOT validation of a full frequency
band, inverse waveform, observable anomaly or quantum-gravity model. These
frequencies had prior local work and are transfer controls, not blind data.

## Fresh calculations

Four independent ISEM jobs each evaluate5424 nodes with tol1e-14,N64/80 and
unchanged explicit controls. One solve covers startup/exterior in radius and
inner regions in explicit gap, with one consistent normalization per job.
All completed without warnings, selector loading or GSN fallback.

Fresh local references use the frequency-specific angular data, PiecewiseIn
radial values and GSN UP Wronskian at2.2,2.5,3. Wronskian constancy errors are
<=3.557e-15. Local inner sources use order16 horizon series, checked against
order12 with changes<=1.261e-14. No+/-0.5 source arrays were reused. The source
comparison independently assembles the unreduced operator at60digits against
the local reduced/regularized form. The cross-checked consistent trajectory
and Jacobian are shared and explicitly disclosed.

## Aggregate measurements

| Case | Total relative difference | Conservative envelope / total |
| --- | ---: | ---: |
| 0.2,N64 | 2.847e-11 | 7.547e-11 |
| 0.2,N80 | 2.849e-11 | 7.550e-11 |
| 0.7,N64 | 1.460e-9 | 2.613e-9 |
| 0.7,N80 | 6.888e-9 | 1.793e-8 |

All pass1e-6. Cross-N total changes are2.463e-14 at0.2 and5.456e-9 at0.7.
Largest relative sum of independent quadrature changes is6.532e-13;
local1.875e-13. These are observed disagreements/refinements, not rigorous bounds.

Sum of component magnitudes divided by total magnitude is2.650 at0.2 and1.891
at0.7. Neither is the extreme weak/cancelling case represented by-0.5. The
nonmonotonic N behavior at0.7 remains in the report despite passing; selecting
the closer resolution would overstate confidence.

## Reproduction and next work

```bash
.venv/bin/python scripts/direct_wave_transfer_full_run.py
.tools/pybhpt/bin/python scripts/direct_wave_transfer_full_local.py
.venv/bin/python scripts/direct_wave_transfer_full_compare.py
```

The runner calls `direct_wave_transfer_full_radial.jl`. Versioned radial, local
and comparison directories refuse overwrite and hash dependencies. All jobs
are terminal. Old failures, diagnostics and protocols remain unchanged.

Freeze these four-frequency controls rather than repeating numerical tuning
without contrary evidence. Next consolidate the scientific hypothesis inventory:
identify which archived candidate corrections survived prior tests, specify
their predicted observable effect, and compare that effect with source/window
uncertainty and the demonstrated numerical discrepancies. Retain the closed
heavy-field falsifications and completed local frequency-resolution work.
Do not fit a new theory to four computed coefficients or mistake a better GR
calculation for a test of quantum gravity. If no candidate is identifiable in
this observable, record that limitation before expanding expensive searches.
The broad research goal remains active and incomplete.

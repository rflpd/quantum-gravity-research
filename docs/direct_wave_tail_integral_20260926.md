# Tail Integral and Complete-Domain Audit

## Result

The finite-window tail below gap1e-5 has now been integrated independently at
omega +/-0.5. All four tail cases pass the unchanged1e-6 component gates.
The complete-domain aggregate passes for +0.5 but FAILS for -0.5 at1e-6.
This is a numerical validation result, not a physical discrepancy or discovery.
The preceding pilot batch and this integration batch both made concrete progress.

## Domain and methods

20 equal log-gap panels, Gauss16/32,960 combined nodes span the window-support
boundary near2.491e-14 through1e-5. The log-gap trajectory uses independently
transcribed unfactored Kerr rates and the checked KerrGeoPy anchor. DOP853 with
max steps .1/.05 and tolerances1e-11/1e-12 agrees on time to3.980e-13 and phi
to6.395e-14. Comparison to the previous high-precision pilot is within3.411e-13
and4.264e-14. Local trajectory differences remain dominated by inherited anchor
errors (3.798e-9 time,7.649e-10 phi), passing the fixed coordinate gates.

Four fresh explicit-gap ISEM jobs completed, omega+/-0.5,N32/48; no warnings,
selector or GSN fallback. Direct unreduced source is assembled at60/90digits.
The stable late-window complement is evaluated as a polynomial independently
and with betainc locally. All node times exceed60M, so the startup window is1.
Jacobian implementations agree to5.600e-16. Physical inputs and angular values
are shared; these are independent implementations of the same GR model.

## Tail results

N48 fine-order independent integrals per unit particle mass:

```text
omega +0.5: -4.435332211120232e-7 + 9.091014500525737e-7 i
omega -0.5: -2.446780565866441e-7 - 2.131332116259161e-8 i
```

Largest tail relative integral/pointwise discrepancies across four cases are
3.432e-9. Independent quadrature changes are<=7.997e-15; local changes<=2.738e-14.
Cross-N integrand changes<=1.882e-10. The earlier11-point source pilot is now
extended to960nodes and actual quadrature, but only at these two frequencies.

## Full finite-window source domain

Startup, exterior, near-horizon prefix and tail were summed without fitted
offsets or changes to the existing component results. Endpoint rounding and
anchor uncertainty remain. Fixed aggregate1e-6 checks cover relative total
disagreement, sum of absolute segment disagreements divided by total magnitude,
and summed quadrature changes divided by total magnitude.

| Quantity | omega +0.5 | omega -0.5 |
| --- | ---: | ---: |
| Total relative disagreement | 4.839e-11 | 1.539151e-6 |
| Segment-difference envelope / total | 5.126e-11 | 1.982137e-6 |
| Quadrature changes / total | 1.425e-13 | 6.758e-8 |
| Aggregate gate | PASS | FAIL |

For -0.5, sum of segment magnitudes / total magnitude is about66378. This is
not the same statistic as the earlier millions-scale integral absolute-norm
ratio. Local complete sum agrees with the earlier rebuilt256 reference to
2.217e-8 relative. Independent sum differs from that reference by1.524e-6.
These are observed disagreements/refinements, NOT rigorous bounds.

Negative-frequency absolute segment disagreements, retaining directions in
the reports:

```text
startup:        9.907e-14
exterior:       2.276e-12
near-horizon:   3.649e-13
tail:           8.429e-16
```

The exterior difference dominates; extending or refining the already tiny tail
discrepancy cannot by itself solve this aggregate failure. Do not loosen the
gate or call the complete source validated at1e-6 for both frequencies.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_tail_grid_prepare.py
.venv/bin/python scripts/direct_wave_tail_grid_run.py
.venv/bin/python scripts/direct_wave_tail_grid_compare.py
.venv/bin/python scripts/direct_wave_complete_source_audit.py
```

Outputs are versioned and refuse overwrite; reports hash scripts, data and
dependencies. All jobs are terminal. Next is a component-swap diagnostic on the
saved negative-frequency exterior arrays: separate radial/source, trajectory
phase, Jacobian, window and normalization effects before selecting a targeted
refinement. A mixed-component diagnostic is not a new independent result.
Preserve the aggregate failure, closed earlier investigations and provenance.
This does not validate a full waveform or yield a quantum-gravity test yet.

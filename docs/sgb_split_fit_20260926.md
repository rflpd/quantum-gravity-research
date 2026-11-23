# Split-Design Fit and Recovery

## Batch protocol

Run full matrix reconstruction and a provisional solve in parallel to
avoid idle time. The provisional solve is not accepted as validated until
reconstruction finishes. This changes scheduling, not the validation gate.
Fresh probes and fit replay remain separate requirements.
The full reconstruction has now passed: every design, rhs, column-scale,
selected-product and point array is exactly equal, with matching hashes.
The provisional label is removed for the numerical fit, not its physical
qualification. No independent scientific review has occurred.

## Recovery failure and corrected precision

The initial script failed80/100-digit agreement at70saved significant
digits and did not save its intermediate solve vector. That failure is
documented separately in `sgb_split_fit_recovery_failure_20260926.md`;
the first script remains unchanged. Its lost intermediate solution is
not claimed to have been reproduced exactly.

The v2 script saves solve vectors first, then recovers at80/100/120digits.
All1592parameters agree at100/120digits when serialized to70digits;
413disagree at80digits. For example, parameter14 differs only in the last
saved digit, near-9.06836e-11. The precision increase retains the same
output agreement requirement and does not change the physical equations.

## Fit

The new normalized design is solved in binary64 at rcond1e-11. Rank/free
is1543/1543, column-scaled condition2.489763744543157e7, maximum normalized
training residual3.031618668718894e-13. That normalized residual uses the
solver objective and is not a physical or invariant accuracy claim.
The v2 fit replay passes the unchanged comparison, including all70-digit
native parameter strings and the413recorded80-digit disagreements.

Native parameters use arbitrary-precision unscaling from the exact stored
extended column norms and the binary64 map. The70-digit parameter strings
remain authoritative; no conversion back through binary64 is permitted
for fresh evaluation. This is not a high-precision least-squares solve.

## Fresh residuals

The same12raw exterior probes and six corrected true-horizon probes are
evaluated at90/110digits. All saved40-significant-digit residual vectors
and rr strings agree. Same-implementation precision agreement is not an
independent scientific check.
Both full90-digit exterior and horizon diagnostic replays pass. Separate
110-digit diagnostic replays were not run; the initial110-digit results
were precision-compared against90digits as stated above.

Signed corrected ingoing rr at true-root offset1e-10:

| u | Unconditioned factored fit | Prior recovery-only control | New split-design fit |
| --- | --- | --- | --- |
| .137 | 2.29044e-7 | -1.97843e-6 | 1.93311e-7 |
| .731 | -6.74424e-7 | -2.78216e-6 | -5.68679e-7 |
| .9999 | 7.60176e-7 | -1.38894e-6 | 7.46233e-7 |

All three corrected magnitudes improve against both listed controls,
though the near-axis gain over the unconditioned fit is small. These
are chart components at finite offsets, not invariant errors or limits.

Raw exterior outcomes remain mixed. At x=.0003,u=.934635, the new
residual7.02841e-8 improves on recovery-only2.12697e-7 and unconditioned
1.09410e-7. At x=.9993,u=.997, the new6.52620e-7 is worse than
recovery-only6.08047e-7 and unconditioned1.61390e-7. No global improvement
or convergence may be inferred from the three horizon checks.

## Next scientific gate

Full matrix reconstruction, fit replay and both90-digit diagnostic replays
have passed. Next freeze this arithmetic policy and test resolution convergence. Keep the
same physical weights/coverage and apply split products plus sufficiently
precise unscaling/recovery consistently at every resolution. Do not treat
more precise evaluation as evidence of convergence. Preserve all prior
negative controls, including the failed initial recovery.

## Artifacts

`data/derived/sgb-split-design-fit-v2/` retains solve vectors, recovery
disagreements, fit reports and subsequent diagnostics. New scripts:
`sgb_split_design_fit_v2.py`, `sgb_split_fit_probes.py`,
`sgb_split_fit_check.py`, under `scripts/`.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_fit_probes.py --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_fit_probes.py --mode horizon --digits 90 --verify
python3 scripts/sgb_split_fit_check.py
```

Fit/replay creation is exclusive: do not overwrite retained outputs.
No new physics or qualified black-hole metric is claimed.

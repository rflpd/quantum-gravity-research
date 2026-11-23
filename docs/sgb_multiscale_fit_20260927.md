# Coverage fit: exact replay failure retained

## Result

Solved the enlarged (18504,1543) fixed n26,L30 design at rcond1e-11.
Rank1543, condition36902244.25204647. All1592 recovered parameters agree
between100/120working digits at70serialized digits within each run.
The initial run has24380digit recovery discrepancies, the replay245;
these comparisons are retained, not discarded.

The full fit replay FAILED exact comparison. Both solves and recoveries
remain on disk. No preferred retry was chosen and no acceptance threshold
was relaxed. Neither fit is qualified for physical interpretation.

Initial normalized training maximum:8.198827798318667e-11.
Original-coordinate subset maximum:2.1758021843650346e-11.
Added-coordinate subset maximum:8.198827798318667e-11.
Replay training maximum:8.199011195859527e-11.
The prior original-only fit maximum was approximately3.032e-13, so training
residuals have increased, including on the original subset. Adding equations
changes the objective; these numbers do not establish the physical effect
of broader coverage.

## Retained mismatch audit

- 1535solver coefficients differ; maximum absolute difference1.6264767310758543e-14.
- 61singular values differ; maximum absolute difference6.938893903907228e-18.
- Column arrays are identical.
- All1592 serialized physical parameters differ.
- Maximum absolute parameter difference1.6916901739292478546e-11.
- Both individual high-precision recovery checks pass.
- The audit of the retained mismatch itself replays exactly.

The mechanism is undetermined. These small discrepancies cannot automatically
be called harmless: cancellation can amplify their physical effect. Conversely,
bitwise mismatch alone does not prove that the model is physically invalid.
No continuum residual comparison has yet quantified this sensitivity.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_fit.py --verify
python3 scripts/sgb_multiscale_replay_audit.py
python3 scripts/sgb_multiscale_replay_audit.py --verify
```

Exit statuses respectively0,1,0,0. Recovery uses32workers. Environment
variables do not establish the actual BLAS thread count. NumPy build metadata
reports system BLAS without a precise backend identity; runtime library and
thread inspection is still needed for causal investigation.

Artifacts: `data/derived/sgb-multiscale-fit-v1/` contains `solve.npz`,
`replay-solve.npz`, `recovery.json`, `replay-recovery.json`, `report.json`,
`replay.json`, and `replay-audit.json`. Output creation is exclusive. Do not
rerun the fit into these paths or erase the failed replay.

`scripts/sgb_multiscale_action_check.py` was prepared but NOT executed: its
successful-replay prerequisite fails. It must not be bypassed to claim a
qualified fit. A separate diagnostic comparing both retained runs is allowed,
provided it is clearly labeled diagnostic rather than accepted validation.

## Next

Inspect actual solver/runtime configuration and test reproducibility in a
separate, prespecified diagnostic with all outcomes retained. Quantify how
both saved solutions differ in fitted actions and physical residuals before
claiming that the mismatch is negligible. Keep the24reserved validation
residuals uninspected until that diagnostic policy is fixed. Do not select
a best retry or silently redefine the exact-replay gate.

No new physics, demonstrated convergence, ringdown prediction, or qualified
metric. The research goal remains active.

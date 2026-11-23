# Input-Stage Audit Failure

Attempted a fixed-field decomposition at the13 captured training points
with the unrefined degree26 split fit. Proposed stages: stored expanded
operator action, native basis with cached local operator, fresh tensor
action, cached versus fresh source, and rounded-radius coordinate mismatch.

Command:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_input_stage_audit.py
```

The run exited1 at `audit`, line75: `assert stages==previous` failed between
90 and110 digits. No completed report or per-point intermediate values
were saved. The output directory exists but is not a completed artifact.
Therefore no stage maxima, dominant cause, precision sufficiency or
physical conclusion can be claimed from this attempt. The failed script
is retained unchanged. Do not bypass the agreement check.

## Representation Issue Found In Review

The initial script uses75-digit added-cache targets as the starting
source, whereas the actual fitted added targets are rounded binary64
values in `sgb-factored-fit-v1/added.npz`. Thus its proposed starting
stage would not exactly match the fitted expanded equations for added
rows, even if the precision check had passed. This is an audit-definition
issue, not evidence that the fit itself changed or a new physical effect.

## Required Next Version

1. Retain per-point stages at both precisions before checking agreement;
   collect all failing point/component/stage identifiers without discarding
   other completed results. Use a new script/output version.
2. Start from actual rounded fitted targets. Retain separately the75-digit
   cached source so target rounding and fresh-source differences are
   explicitly distinguished, with a telescoping identity checked.
3. Inspect the failed stage values before deciding whether more working
   precision is justified. Tiny cancellation differences and significant
   precision failures cannot be distinguished from the current traceback.
4. Reproduce the capture and validate the revised decomposition against
   the fitted input conventions before assigning a dominant cause.

No new physics or qualified metric. Earlier verified residual results
remain unchanged; this failure only limits the attempted input diagnosis.

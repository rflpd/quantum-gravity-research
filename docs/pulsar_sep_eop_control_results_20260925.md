# Inactive correction and partial EOP sensitivity

Previous turn: progress (fixed Einstein integral independently checked).
Source plus actual parameter/log inspection closes the proposed truefreq
linear-removal check without another instrumentation run: model.par and both
printed states have truefreq1. Delay_brut.cpp:605-609 sets moydeindt0 and
only removes a linear term for0or2; Fittriple-init.cpp:334 changes frequency
only for2. Thus that subtraction does not operate in this baseline. Do not
alter the flag or invent a correction experiment for an inactive branch.

One bounded calibration control then substituted only the old table's xp,yp,
UT1-UTC values on overlapping daily nodes. All later nodes and coverage
remain from the qualified current14C04 snapshot. This is a deliberately
synthetic hybrid sensitivity input, NOT authenticated original-author EOP
or an alternative scientific data release. No missing-tail extrapolation.
The change affects10nodes MJD59124..59133;60selected observations lie in
the surrounding59123..59134interval. Same executable/physical parameters,
clock files and other runtime files. Separate workspace; originals preserved.
Only one staged file differs; all12474rows remain bracketed.

Run completed in16.0085s,2749terminal0. Output residual TSV is byte-identical
to baseline; emitted BAT coordinates also identical. This particular known
revision, under this implementation and precision, does not explain the
19ns mismatch. It does not prove zero physical sensitivity, exact internal
coordinate equality, or immunity to all possible EOP/calibration errors.
The native absolute-time representation can mask changes smaller than its
spacing. No clock, position or ephemeris uncertainty has been closed here.

Files:data/derived/pulsar-sep-eop-control-v1/{scope.json,comparison.json,
execution/checks.json}. Script:pulsar_sep_eop_control.py. Fully reconstructible
hybrid construction and exact changed-node list retained. Execution receipt
pins reused baseline runner; scope receipt pins control script. No downloads
or scientific fitting. Original chi2drift-0.093415/norm0.234627 still fails.

Next bounded control: recompile the unchanged Nutimo core at one alternate
optimization setting against the identical serial Tempo2 libraries, preserve
all sources/objects and compare fixed-baseline residuals/turns. Limit to one
new build and evaluation; no compiler-flag search for best chi2. This tests
toolchain arithmetic sensitivity, not an independent physical model. If
negligible, cost an independent orbit component before more repeat builds.
No ongoing jobs, new gravity constraint or discovery. Full goal active.

Verification:45pulsar tests pass in14.977s (71794terminal0), including exact
hybrid regeneration, changed-file scope, coverage and output comparison.

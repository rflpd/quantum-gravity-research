# Numerical provenance gate and bounded next experiment

Date: 2026-09-26. Previous turn: progress (independent template comparison).
This batch statically inspected solver settings and the remaining notebook.

## Verified notebook evidence

ZIP member fig_3_10_11/generate_DW_waveforms.nb SHA256:
1e46ef0b4cbdc4955c24b0b775b0a05fe025a03203ff077f15a6249e75b97e3f.
Line references below are decoded UTF-8 member lines, not cell numbers.

- Lines570-578 invoke NDSolve over proper time0..Infinity with no explicit
  WorkingPrecision,AccuracyGoal or PrecisionGoal in the displayed call.
- Lines593-596 retain an NDSolve::ndsz message at proper time9529.92720849023:
  the solver reports an effectively zero step and suspects stiffness or a
  singularity. This alone is not evidence of inaccurate earlier evolution.
- Lines618-625 retain interpolants rint,tint,phi_int from that solver.
- Lines634-641 take tau_final from the radial interpolant's domain endpoint.
- Lines732-738 calculate omegaG by differentiating interpolated phase and u.
- Lines780-790 and817-830 sample screening and waveform in proper time from
  tau_final-10 toward tau_final-1e-8 with step0.01.

No explicit Export call for phase.mat,omegaG.mat or time.dat was found in
this visible notebook. It is not a demonstrated end-to-end generator for
the547771-sample cached arrays. We must not assume its saved execution state,
solver warning, or displayed sampling settings describe those arrays exactly.
The second notebook (a Jupyter checkpoint) was parsed as JSON and its code
cells inspected without execution. It reads the principal arrays and also
references checking_phase.mat,checking_time.dat,regen_phase.mat,regen_time.dat;
this inspection does not supply the missing export history.

## Decision

The late0.2965% screened-template difference remains unexplained. Numerical
conditioning near the horizon and differentiated interpolants are plausible
contributors, NOT established causes. Two local integrators agreeing does
not establish the precision of the author's cached geodesics. No conclusion
about event likelihood or GR is justified. Exact published-cache reproduction
is not passed; stop speculative parameter-tuning to force it to pass.

This need not block a separate known-GR model-validity experiment with our
checked solver, explicitly NOT an exact paper reproduction. Preserve cached
templates and discrepancy for future clarification; no external contact now.

## Frozen next experiment

Use only existing0305 higher/lower resolution pair initially, near the spin
regime of the paper, not the0.95 extrapolation. Apply only220/221/222 primary
poles, using each level's mass/spin. Retain the existing full-norm peak as a
declared convention and explicitly include the author's filter-time shift.
Use corrected observer-time calibration[-7,5]Mf and prediction(5,15]Mf,
with no window search. Fit a time origin and complex normalization only;
hold both fixed for prediction. Report unweighted waveform residuals, not
detector likelihoods or confidence intervals. Compare screened and unscreened
models on identical intervals and sampling, keeping their normalizations
explicit. Verify numerical boundary/resolution effects before interpretation.

This asks whether the specified source model describes a known-GR waveform
in a comparable regime, not whether GR is violated. The earlier ten-pole27%
diagnostic is not evidence for a new theory. A poor fit can reject this
particular approximation in this setup, not establish quantum gravity.
All jobs terminal; no discovery; broad goal incomplete.

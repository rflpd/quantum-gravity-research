# Quantum-WEP calibration gate

## Primary-source check

The [22-page manuscript](https://arxiv.org/pdf/2603.22981) was accessible
despite the unavailable HTML endpoint. Equation1 (page3) gives
eta=DeltaPhi/(k_eff_bar*g_z*T^2). Pages5-8 describe two switching operations.
Table1 and MethodsIV(6), page16, identify an imaging-angle contribution
that survives switching. The reported total uncertainty is4.6e-7 in eta,
not the2.8e-8 resolution statistic. These are author results, not our fit.
The manuscript and separate supplement are not interchangeable; no complete
supplement/calibration-data reproduction was performed. PDF inspected via
browser, not downloaded or locally hash-pinned.

## Our conditional algebraic check

Let q=S*eta, with known constant S. For switches s,t in {-1,+1}, consider

    phase(s,t) = q + b0 + a*s + b*t + c*s*t.

This is an explicitly idealized additive design, not a transcription of the
complete instrument likelihood. The four switching contrasts isolate q+b0,
a,b,c. The five-parameter design has rank4 and exact null direction
(1,-1,0,0,0). Increasing q by any amount and decreasing b0 by the same amount
leaves every predicted datum unchanged. Repetition does not break this
degeneracy. An independent measurement of b0 adds the missing rank.

This result is elementary identifiability algebra, not a new discovery or
criticism of the authors, who include a systematic-error budget. It shows
why OUR proposed reanalysis cannot set a constant-eta constraint without a
defensible common-offset calibration. If the signal has a known modulation
different from instrumental effects, the design must be rederived; no such
qualified modulation data were supplied in this calculation.

Two tests passed, including exact integer null-vector invariance, switching
contrasts, repeated-block rank and independent-calibration rank restoration.
Artifact: data/derived/quantum-wep-identifiability-v1/checks.json.
Code: scripts/quantum_wep_identifiability.py. No real measurement rows,
synthetic significance, posterior interval or new physical limit computed.

## Decision and next input

Do not start a constant-WEP discovery fit from figure averages. The prior
403 receipts remain; no experimental data were acquired in this batch.
No further blind retry of the same links is justified by this algebra.

The named next prerequisite is the dominant imaging-angle/centroid calibration
and its correlation with the four configurations, not more averaged phases.
Inspect the supplement and publicly documented calibration products once.
Distinguish out-of-plane misalignment from image-plane rotation calibration;
one cannot silently stand in for the other. Establish whether independent
offset information exists at the precision required by a specified physical
alternative. If it does not, close this constant-eta inference route without
running a fit; do not invent independent errors or nuisance priors.

All earlier branch closures stand. No jobs remain; the full research goal is
active and no independently verified new physics has been found.

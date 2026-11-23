# Frozen distinct-probe prediction test

2026-09-22. Step3 of approved follow-up1-5, after independent SN implementation
passed. Frozen BEFORE downloading/reading CC measurement rows or residuals.
The covariance notebook's code cells, README and2020 paper were inspected;
author-code outputs were not used to select this hypothesis. Public-data test,
not blind discovery. v1 result remains unchanged and its SN calibration-only
gate remains unresolved.

## Single question and fixed models

Do galaxy-age expansion-rate measurements prefer the constant-w expansion
shape already trained on DESI BAO over its BAO-trained LambdaCDM baseline?
Use `data/derived/cross-probe-v1-final/observed.json` model parameters EXACTLY.
No new optimization of Omega_m,w, no new physical model, no SN refit. This is
a second observable, not a way to rescue the earlier failed significance gate.

Chronometers measure H(z)=-(1+z)^(-1) dz/dt from galaxy aging, rather than SN
luminosity distances. The predicted shape is H(z)=H0 E(z;Omega_m,w), with E and
the scalar interpretation from v1. Marginalize only H0, with one common proper
uniform prior20<H0<120 km/s/Mpc for all models. This broad nuisance prior is
not an external Hubble measurement. BAO r_d remains uncalibrated. Do not claim
the fitted H0 is a new distance-ladder-independent precision result.

## Data and covariance

Use the single BC03 data table in the author-maintained Moresco CC covariance
repository, commit881413330a7f1e1e5203607d6964db49b4c6c461:
`data/HzTable_MM_BC03.dat`, plus `data/data_MM20.dat` templates and the
`examples/CC_covariance.ipynb` recipe. Do not add M11 reanalyses of the same
galaxies, BAO-derived H(z), or other compilations. Use every measurement within
the template redshift support; exclude outside it rather than silently clamp
the systematic curve. This eligibility rule precedes reading data values.
Retain excluded rows and reasons. Require >=3 eligible distinct redshifts.

Recipe: D=diag(published error_H^2), u_IMF=H_observed*f_IMF(z),
u_SPSooo=H_observed*f_SPSooo(z), u_SPS=H_observed*f_SPS(z).
Published percent templates interpolated linearly. Nominal C=D+u_IMF u_IMF'
+u_SPSooo u_SPSooo', exactly the author's example. Here 'ooo' is the scenario
excluding the discordant SPS model, not a data outlier removal. The quoted
errors already include other uncertainties described by the release/paper;
do not add the stellar-library contribution again on top of SPS.

Calibration-only competitor: fixed LambdaCDM shape, C_alt=D+u_IMF u_IMF'
+u_SPS u_SPS'. This uses the source's full SPS-model spread rather than the
outlier-excluded spread. It REPLACES that covariance term, not double counts
it. These are explicit Gaussian unit-prior calibration-response modes. No
calibration width fitted to the observed residuals. Verify both C are SPD;
no covariance clipping. A literal-loop reconstruction must match the vectorized
formula. Templates outside their domain are not extrapolated.

The covariance depends on reported H values per the released approximation.
Hold that released covariance fixed in simulations; do not recompute from noisy
mock realizations. Conditional Gaussian calibration, not a full hierarchical
stellar-population reanalysis. Possible shared survey galaxies/cosmic variance
with DESI are not excluded by distinct observables: no joint cross-covariance
or object-level crossmatch is available in this compact release. Report sample
references and overlap limits. Do not multiply v1 and CC p-values or certify
full independence. Older observations are newly used HERE, not new to physics.

## Scoring and sensitivity

For each fixed E vector, evaluate the Gaussian likelihood integrated analytically
over the SAME H0 prior. Include logdet(C), amplitude Fisher normalization and
finite-prior truncation; report profiled chi-square separately. T=score_L-score_Q
and T_cal=score_calibration_L-score_Q, where score=-2 log marginal likelihood
up to a common data-independent constant. Positive values favor Q.

Before reporting observed scores, calculate the noiseless shape separation after
profiling H0 at truth H0=70. This is a sensitivity forecast, not a detection.
Estimate primary/full-rule sensitivity for the ACTUAL frozen candidate, not a
stronger arbitrarily selected w=-0.8 injection.

Fixed4096 cases, SeedSequence(2026092202):512 LambdaCDM nulls at each H0=60,70,80
under each of the two published covariance scenarios (3072 total);1024 Q
injections at H0=70 with nominal C. Fixed BAO-trained curves in every case:
this calibrates a conditional prediction test, NOT training uncertainty or a
full cosmology posterior predictive distribution. No BAO or SN data refitting.
Save all cases. Up to32 process workers, native threads1, no discarded trials.

Compute p=(1+count(T_null>=T_observed))/513 for each null group, then largest
of six. Report binomial intervals and that a finite nuisance grid is not global
composite-null calibration. Candidate can proceed only if T>0, worst p<0.01,
T_cal>0, implementation/provenance gates pass, AND previously unresolved SN
calibration confounding is resolved. Otherwise do not promote it. No threshold
relaxation, additional seeds, redshift-cut search, alternate SN dataset or model
replacement after reading outcomes. Failure retires THIS discovery candidate,
not all quintessence and not a proof that w=-1.

Batch acquisition/safety limits remain in `cross_probe_followup_scope_20260922.md`.
This test may be numerically complete while the SN provenance step remains
incomplete. Document both honestly. No further independent probe if this one
lacks distinguishing power; identify what precision would be needed instead.

## Primary sources

- https://gitlab.com/mmoresco/CCcovariance (author-maintained recipe)
- https://arxiv.org/html/2003.07362v2 (SPS uncertainty and covariance assumptions)
- Original measurement references in the BC03 table; retain and report them.

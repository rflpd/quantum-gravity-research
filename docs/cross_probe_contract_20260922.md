# Cross-probe expansion test v1

2026-09-22. Execution of the approved discovery strategy reset. Frozen before
any numerical fit or inspection of supernova residuals. Known literature and
DESI mean vector have been inspected. This is public-data held-out prediction,
not blind discovery. No new theory is being claimed.

## Question and scope

DESI DR2 II (2503.14738v3, sections VI-VII) reports a modest BAO/Pantheon+
flat-LambdaCDM mismatch. Does ONE stable constant-w scalar extension, trained
on BAO only, improve prediction of Pantheon+ relative distances? This is a
restricted robustness experiment, not reproduction of DESI's CPL+CMB claim.
Use the paper-linked Cobaya DR2 BAO release and original Pantheon+ release.
Do not call these 2026 joint Ly-alpha AP measurements or combine correlated AP.

## Frozen likelihood and physics

- Baseline: flat LambdaCDM. Extension: flat matter plus canonical scalar with
  constant -1 <= w <= -1/3, Omega_m in [0.1,0.5]. w=-1 recovers baseline.
  rho_phi = rho_phi0 a^[-3(1+w)], kinetic=(1+w)rho_phi/2,
  V=(1-w)rho_phi/2, dphi/dln(a)=Mpl sqrt(3(1+w)Omega_phi(a)).
  These specify a reconstructed potential along the background trajectory;
  positive kinetic energy, positive density and scalar sound speed squared=1.
  This is established quintessence, not a new fundamental action or evidence
  about perturbations. Phantom crossing, curvature and extra fields are excluded.
- E^2=Omega_m(1+z)^3+(1-Omega_m)(1+z)^[3(1+w)]. Distances from quadrature.
  Radiation neglected only at these low redshifts; independently quantify
  correction at Omega_r=0.00009, and quadrature convergence. No CMB inference.
- BAO: all 13 DR2 combined galaxy/quasar/Ly-alpha entries, original ordering
  and full covariance. A=c/(H0*r_d)>0 profiled analytically. No r_d calibration,
  H0 measurement or headline Hubble CSV. Multi-start bounded minimization,
  retain failures. Optimization bounds are not claimed Bayesian priors.
- SN: all rows with zHD>0.01, preserving repeated light curves and their
  covariances. Use m_b_corr, integral at zHD, prefactor (1+zHEL). Do not use
  MU_SH0ES, Cepheid distances or SH0ES calibrator anchors. One free global
  magnitude offset profiled (equivalently marginalized with common flat prior).
  Full STAT+SYS covariance. No theory parameters fitted to held-out residuals.
- Calibration-only competitor: BAO baseline prediction, plus an independent
  zero-mean Gaussian calibration shift with covariance K equal to the released
  CALIB systematic contribution. Thus C_alt=C_full+K, doubling calibration
  variance, NOT forgetting the calibration already in C_full. This deliberately
  conservative stress model is not a claim that calibration was underestimated.
  Its fixed prior scale is one additional published calibration-error budget;
  it is not estimated from SN residuals. Determine whether CALIB includes STAT
  from release structure/PSD and documentation; if ambiguous, do not invent K
  and mark this gate incomplete. Record diagnostics. Scores across different C
  include logdet(C)+log(1' C^-1 1), not just chi-square. No free variance tuning.
- Treat BAO and SN likelihood errors as independent conditional on cosmology.
  No released joint cross-probe covariance is included: this approximation is
  a limitation, not proof of independence of every underlying systematic.

## Validation before unblinding

Source files pinned to immutable Git identifiers and publisher Git blob SHA1;
record raw SHA256, lengths, compressed SHA256 and URLs. Test covariance order,
symmetry and positive definiteness, analytic nuisance projection, known analytic
distances, nested recovery, quadrature convergence and deterministic seeds.
BAO baseline must agree with published Omega_m=0.2975 within 0.002 and hr_d=
101.54 Mpc within 0.2 (paper Eq17 posterior, not bitwise MAP target). SN-only
baseline is a preregistered implementation check, not extension training:
Omega_m=0.334 within 0.003. Report profile uncertainty as such, not posterior.
Failing validation blocks interpretation; do not tune cuts to recover a number.

## Decision and simulations

Primary statistic T = chi2_SN(Lambda best BAO) - chi2_SN(scalar best BAO).
This is a plug-in predictive score, NOT a cosmology-marginalized predictive
likelihood or Bayes factor. Refit BAO in every simulation to propagate training
noise through the repeated-experiment statistic. Only fit SN's common offset.
Calibration score uses the normalized offset-marginalized likelihood above.

Fixed 256 null simulations at each of Omega_m=0.28,0.30,0.32; w=-1 and A=29.5;
256 injections at Omega_m=0.30,w=-0.8,A=29.5. Total 1024 simulations, seeds from
SeedSequence(20260922), independent per case. Gaussian errors from original
covariances, no data-dependent noise shrinkage. Save all results and boundaries.
Empirical one-sided p=(1+count(T_null>=T_obs))/(257). Use largest p across the
three null points, not an assertion of a globally calibrated composite null.
Report binomial uncertainty and limited resolution. Null samples are calibration
samples, not an independent proof of false-positive control; report their
thresholds and injection power. No Wilks assumption at the w boundary.

Candidate can proceed only if T>0, worst-grid p<0.01, scalar normalized SN score
beats calibration-only competitor, validation passes, and numerical changes do
not reverse conclusions. Otherwise close THIS candidate, not all dark energy.
Even a survivor is only a follow-up lead, requiring fresh data and review.
One extension, one stress competitor, no post-result replacements. No search
over other SNe, redshift cuts or equations in this batch.

## Resources and delivery

At most128 MiB decoded new source payload,50 MiB retained compressed source
files,100 GiB free disk floor; parent10 GiB acquisition cap continues. Count
uncompressed source bytes conservatively in cumulative acquisition (starting
2,217,602,848). Three SN covariance files, table, two BAO files and small
provenance documents only. Serial bounded downloads with length/hash checks;
no catalog bulk download, installs, author code execution, contact or spending.
Up to32 process workers, each BLAS/OpenMP thread=1; single-worker matrix setup.
One observed analysis +1024 simulations, maximum one hour wall time, abort and
retain partial records on numerical/data problems. Tests/replay are not new
scientific trials. Generated artifacts <=200 MiB.

Deliver executable local analysis, tests, verified input receipts, all trial
results, concise results and restart notes. Stop the batch after that report.

## Sources

- https://arxiv.org/html/2503.14738v3 (Eq17, sections VI-VII, data availability)
- https://arxiv.org/abs/2202.04077 (Pantheon+ SN-only baseline)
- https://github.com/CobayaSampler/bao_data
- https://github.com/PantheonPlusSH0ES/DataRelease
- https://github.com/CobayaSampler/cobaya/blob/master/cobaya/likelihoods/sn/pantheonplus.py
  (inspected for zHD cut, magnitude column and nuisance projection; not executed)

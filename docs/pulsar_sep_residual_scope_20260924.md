# Saved-residual reproduction contract

Previous batch progressed by acquiring verified run products. No new network
acquisition here. Read only PL2GR-mean, PL3GR-max-bestfit and
planetGR-max-bestfit residual NPZ members from the pinned Analysis archive.
No author code execution, pickle, parameter fit or model integration.
60 CPU-seconds,<=10MiB derived output. Preserve original receipts.

Before numeric load inspect ZIP and NPY headers: reject object/non-numeric
dtypes, duplicates, unexpected paths, oversized members/array shapes. Use
allow_pickle=False. Save selected exact NPZ bytes under controlled names and
member/hash map. Require res,errs vectors and a positive integer npar with
N>npar; finite values and positive uncertainties. Record remaining schema.

Compute chi2=sum((res/errs)^2) by numpy and independent math.fsum; relative
agreement1e-12. Also record weighted residual mean and centered chi2 without
silently changing the target. Report table-convention AIC=chi2+2*k and
BIC=chi2+k*log(N), not an independently inferred Bayesian evidence. EFAC
profiling would define a different likelihood; do not apply it implicitly.

Predeclared published rounded checks from2411.10066v2 Tables2/3:
PL2 mean chi2=15531.9 (+/-0.05), reduced1.24814 (+/-0.00001);
PL3 best chi2=15511.9 (+/-0.05), reduced1.2466 (+/-0.00005),
AIC15573.9 (+/-0.05), BIC15804.3 (+/-0.05);
Planet minus PL3 chi2=2.4 (+/-0.05), AIC4.4 (+/-0.05), BIC12 (+/-0.5).
If checks fail, retain discrepancy instead of widening limits after seeing
results. Compare uncertainties against original timing-file column where
row identity/order permits; shape alone is not identity proof. The physical
gravity/quantum-gravity claim remains untested by this reproduction.

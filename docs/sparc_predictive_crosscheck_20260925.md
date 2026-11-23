# Adaptive Predictive Crosscheck

UGC07089's preselected real-control numerator and denominator were reintegrated
using adaptive one-dimensional stellar quadrature rather than the fixed Hermite
stellar rule. The scalar forward model is used to compute each shape. Amplitude
reduction and physical-angle prior are shared, so this is an outer-rule
crosscheck, not an entirely independent implementation or external review.

Artifacts: `data/derived/sparc-predictive-crosscheck-v1/`, including input and
implementation hashes, settings and gates recorded before inference. Run:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_predictive_crosscheck`.

Two settings: stellar bounds +/-24 with amplitude64/angle256, and +/-32 with
amplitude128/angle512. All gates pass. At the second setting:

- log denominator -28.313831728060503;
- log numerator -28.369145892462530;
- probability .9461878427167557;
- each log integral differs from fixed-rule result by 3.553e-15;
- estimated relative errors 1.15e-10 and 2.34e-10 respectively.

The integrands have full positive-force prior support for this control. Because
the likelihood is bounded above by the product of Gaussian density peaks and
the survival function lies in [0,1], the same absolute bound covers both omitted
stellar tails: product_of_peaks * 2*Phi(-limit). The log relative bounds at32 are
-510.174 (denominator) and -510.119 (numerator). They bound truncation, not all
floating-point or inner-quadrature errors. No near-boundary strip is discarded.
The implementation rejects bulges or components outside this proof's scope.

This confirms the numerical result, not the independent-error measurement
model. The next batch is the predeclared correlated-noise stress test in
`sparc_correlated_noise_protocol_20260925.md`. No new physics established.

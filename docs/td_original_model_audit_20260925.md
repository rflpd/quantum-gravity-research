# Original Model And Gaussian Kernel Audit

## Source Separation

Pinned primary sources:

- https://arxiv.org/pdf/1509.08705v2, Tilloy and Diosi2016, especially equations
  14,34-42. Uses a smeared mass density in measurement-feedback dynamics;
  the DP specialization minimizes its decoherence coefficient at kappa=2.
- https://arxiv.org/pdf/1706.01856v1, Tilloy and Diosi2017, equations10-16.
  Minimization selects the decoherence kernel proportional to the negative
  Newton potential kernel, but still requires short-distance regularization.
  This version discusses different regularizations, so Gaussian smearing is
  a declared choice here, not an experimentally fixed universal prediction.

Both are nonrelativistic model sources, not a completed relativistic theory.
Historical experimental bounds mentioned there were NOT adopted as current
constraints. These original constructions are distinct from the added mu
extension in2502.03489v2. The earlier positivity finding does not refute them.

## Explicit Convention And Derived Prediction

Choose Gaussian mass-density smoothing with coordinate standard deviation
sigma. Double convolution yields F_sigma(r)=erf(r/(2sigma))/r, with value
1/(sqrt(pi)sigma) at zero. In the least-decoherence model, restoring SI units:

    D[rho] = -G/(2hbar) integral dxdy
             [mu_sigma(x),[mu_sigma(y),rho]] / |x-y|.

For a pointlike probe, narrow branches separated by L, and an external source
unchanged between those branches, density differences give

    lambda(L,sigma) = G m^2/(hbar sigma) *
                     [1/sqrt(pi)-erf(L/(2sigma))/(L/sigma)].

The unchanged source density cancels from that difference. Source mass does
not multiply this particular probe-decoherence term. Units are1/s. This does
not describe backreacting/differently localized source branches or atomic
granularity at an unresolved smoothing scale. All-state CP follows for this
restricted pure-dephasing channel from nonnegative lambda; no mu extension used.

Our derived dimensionless function was independently checked by its radial
Fourier integral at four frozen L/sigma ratios. Maximum relative mismatch is
1.39e-11. Three focused tests pass: spectral comparison, small-separation limit,
mass/length scaling and invalid parameter rejection. No physical sigma value,
prior, measured visibility or discovery threshold was selected.

## Why This Is Not Yet A Bound

The same smoothing alters the point-pair potential to-GmM F_sigma(r). For the
proposal's extended tungsten masses it must instead be integrated over their
density. Replacing the sphere by its center is not generally justified for a
modified kernel, even though the Newtonian shell theorem gives that result
for the unsmoothed inverse-distance kernel. A useful linked prediction requires
one consistent convention and actual geometry for phase and decoherence.

Contrast decay alone also has an attribution ambiguity: under independent
Markov dephasing, the observed rate is lambda_gravity+lambda_environment. An
unmeasured environmental contribution cannot be subtracted by assumption.
Independent noise calibration or a distinctive shared-parameter dependence
would be required. This elementary observation is not a fit to real data.

## Provenance And Next Gate

Two PDFs total742862bytes in data/raw/td-original-sources-v1/, with source URLs,
UTC, HTTP status, SHA256 and extracted text hashes. PDF hashes:

    td2016: 864e72af875aac26a54e93a8f6cfe28107dbb15ae9134bf1d9adf7956c669f09
    least2017: 7e3ec636430be45de8936853df9754d843df4c20f1029640f0485d7a7fd04839

data/derived/td-gaussian-kernel-v1/ retains design and all comparisons. All
input/code/protocol/test hashes checked after execution. No unrelated suite,
empirical fit, external review, solver or active jobs. Overall goal unresolved.

Next bounded calculation: Gaussian-smoothed potential of a uniform sphere,
checked against Newtonian exterior limit and independent volume quadrature.
Use the existing fixed geometry, not a search over sigma or apparatus designs.
Only after the extended-source forward model is sound consider whether its
shape can differ from ordinary nuisance parameters at observable scales.
No claim of new physics or exclusion of the original model.

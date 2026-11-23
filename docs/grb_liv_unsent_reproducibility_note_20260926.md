# Unsent reproducibility note: spline timing degeneracy

Status: local technical note, NOT sent, not independently externally reviewed.

Follow-up linkage: `grb_liv_posterior_linkage_20260926.md` checks the
alphabetically first burst GRB080916C, linear LIV. Deterministic integration
of the diagnosed likelihood closely matches15000deposited posterior samples
(CDF sup distance0.00497, no independence-based p-value). This extends the
finding beyond a demo-code diagnostic, but not to the full hierarchical result.
Subject: Du et al., ApJ99862, DOI10.3847/1538-4357/ae3374.
Source: author commit c011b56c18c40fac5a5931e877b9ab59c064db1c;
`Demos/single_burst_inference.py`, functions fit_int_spline and loglike.

Question: what measurement-level generative assumption justifies propagating
energy uncertainty through only the LIV component after profiling an intrinsic
spline that can absorb the same polynomial shift?

Verified locally:

1.32released burst tables,628lag points; input hashes validated.
2.For fixed redshift, linear/quadratic LIV contributions are polynomials in E.
  Refit of the released cubic spline absorbs these contributions on the tested
  parameter grid. Timing residuals remain unchanged to numerical precision.
3.256evaluations independently reproduce the author's reviewed likelihood
  functions within4.27e-13. Holding the no-LIV residual fixed and changing only
  the author's variance reproduces the likelihood within7.93e-13.
4.Disabling the energy-error term, or using the derivative of the total fitted
  lag as a conditional first-order error-propagation control, removes the
  parameter dependence to9.24e-13 on that grid.
5.Published p3 explicitly states the same LIV-only spline error prescription.

The elementary invariance is

    tau(E)=s(E)+A q(E)
    A -> A+dA, s(E) -> s(E)-dA q(E), q(E)=E^n-E0^n.

It leaves total lag unchanged, and also its derivative if energy uncertainty
is attached to the same latent E. This does not imply an arbitrary informative
prior or independently restricted intrinsic source model would be invariant.

Potential consequence: the spline result may constrain a stipulated variance
model rather than an independently distinguishable propagation delay. We have
NOT reproduced the population posterior, proved that all possible calibrated
likelihoods are flat, or established novelty. A hierarchical model cannot be
interpreted without examining which restrictions supply identifiability.

Data question: the energy/error columns reconstruct contiguous bands for all
596adjacent pairs, and Liu2022 defines plotted energy by band boundaries.
How are these widths related to the Gaussian sigma_E used in the likelihood?
What joint lag covariance and energy-response information supports that use?

Reproduction artifacts:
`scripts/grb_liv_likelihood_gate.py`,
`tests/test_grb_liv_likelihood_gate.py`,
`data/derived/grb-liv-likelihood-gate-v1/report.json`.
Threefocusedtests pass. No raw photon reanalysis or substitute bound supplied.
This note is a bounded methodological finding, not evidence of new physics.

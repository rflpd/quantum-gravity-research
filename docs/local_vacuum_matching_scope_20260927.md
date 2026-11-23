# Local Vacuum Matching Scope And Second Quartic Response

## Corrected Requirement

The previous gate was too broad when it treated a full off-shell a4 metric
Hessian as a prerequisite for every gravitational QNM prediction. That is
not necessary for a local, vacuum, perturbative EFT calculation with a
complete matched on-shell basis. This does not mean a static stress tensor
or isolated plane-wave phase alone determines a spectrum.

[Cano et al. 2409.04517v2](https://arxiv.org/html/2409.04517v2), Section II
around Eq. (3), explicitly states QNM invariance under metric redefinitions
and gives the general vacuum action through eight derivatives: two cubic
and three quartic operators, including parity-odd terms. The statements were
checked in the primary HTML and retained PDF. Section III also requires
well-behaved radial redefinitions at the horizon and infinity.

[Bern et al. 2103.12728v2](https://arxiv.org/html/2103.12728v2) supplies the
massive-loop matching used in the existing quartic coefficient calculation.
Together these provide a route to the local vacuum response without deriving
the entire off-shell heat-kernel functional afresh. This is an application
of published EFT results, not a new proof of a general equivalence theorem.

## Scope Conditions

The restricted calculation assumes one minimally coupled real massive scalar,
four-dimensional asymptotically flat vacuum, perturbative corrections and
linear order in its loop-induced Wilson coefficients. Field redefinitions
must be local, perturbatively invertible and regular in physical horizon
coordinates, preserve the ingoing/outgoing conditions, and retain asymptotic
time and mass normalization. We do not extend this argument to matter-frame
photon observables or to an arbitrary nonlocal response.

At this loop order, scalar-loop derivative operators represented in the
complete matched vacuum basis are not additional independent parameters.
Squared cubic corrections are higher order in loop-induced couplings even
though their inverse-mass power can also be m^-4. They must not be mixed
with the linear one-loop quartic term without consistent loop counting.
Additional bare UV coefficients remain separate model assumptions.

An explicit heat-kernel reduction is still a valuable independent check and
is necessary for other off-shell questions, but should not be manufactured
into an absolute blocker for this restricted pole calculation. The complete
causal finite-mass stress response remains a different, unfinished task.

## Second Quartic Control

Implemented the source dual-squared axial potential
`U1=f*4608*J*(J-2)/r^10` in M_BH=1 units, with unchanged background and
radial speed. The source dual is twice the canonical dual, giving
`alpha2=-4*b2`; the factor four is explicitly tested, not fitted.

Two coupling steps (3e-5, 1e-5) and two contour/boundary settings give
canonical response approximately `K2=-0.199007-0.352320i`. Their spread is
below 1e-5, and they match Table 2 of
[2307.07431v2](https://arxiv.org/html/2307.07431v2) at printed precision.
This is a known canonical EFT response, not a new finite-mass prediction.

```
python3 scripts/quartic_dual_response_control.py
python3 -m unittest discover -s tests -p 'test_quartic_dual_response_control.py' -v
```

Three focused tests pass: source potential, zero-coupling recovery and dual
normalization. The full suite was not rerun. All eight roots and comparisons
are in `data/derived/quartic-dual-response-control-v1/report.json`.

Next: combine the independently checked K3, K1, K2 with the retained scalar
Wilson coefficients under an explicit local/one-loop validity contract and
compare the finite-ell orders. Do not claim to have computed a state-dependent
nonlocal kernel, ruled out unknown UV terms, or established observability.

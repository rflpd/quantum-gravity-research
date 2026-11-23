# GPS Signal Versus Shared Reference

Previous strict one-day replay was progress. This batch tests the physical
signal's identifiability, not another spectral peak or noise-tuning procedure.

## Source Contract

[Filzinger et al., arXiv2312.13723v2](https://arxiv.org/html/2312.13723v2),
Eq13 and the GPS discussion, models the leading response as proportional to
omega*D/c times a common sinusoid. It treats propagation delays as approximately
equal across satellites and averages their comparisons. The authors explicitly
do not define a GPS detection threshold without a full noise model. Their
published upper-envelope analysis is prior art, not a new detection opportunity
established by simply reproducing its peaks. Exact unequal-delay/position
responses are outside the equal-response approximation checked here.

## Numerical And Algebraic Check

Write the satellite vectors at a fixed time as

    y(t) = ones*s(t) + ones*r(t) + noise(t).

Here r is an unrestricted shared-reference contribution and s is the common
physical waveform in the approximation. The two response columns have rank1,
so only s+r is identifiable. This remains true at any noise covariance with
full rank: whitening cannot create a second independent response.

`scripts/gps_reference_rank.py` rechecks the retained replay array hash and
uses its31x31sample covariance as a numerical weighting metric only. Condition
number437.8; Cholesky succeeds. Projecting out the whitened common reference
leaves common-signal energy fraction7.35e-33 (roundoff). A set of30satellite
contrasts has rank30 and annihilates the common signal exactly. A deliberately
noncommon synthetic control survives, confirming that the projection is not
simply zeroing every channel. The normalized average retains unit response to
both shared physics and shared reference. Checks pass; receipt in
`data/derived/gps-reference-rank-v1/checks.json`.

The sample covariance is not a temporal or spectral noise likelihood. This is
not a refutation of the published limits or a universal GPS no-go theorem:
it concerns attribution with an unrestricted reference and an equal response.
Known reference-noise bounds, genuinely unequal calibrated responses or an
independent reference/control channel can change the inference problem.

## New Source Leads And Next Bound

The official [USN700USA station page](https://network.igs.org/USN700USA) lists
DOMES40451S009 and an external H-maser, consistent with the product's station
identity. The current page does not establish the full clock configuration or
noise history on2024-02-04. Its dated historical station log must be checked.
The paper's old technical-report link failed, but an official copy is at
[IGS Technical Report2015](https://files.igs.org/pub/resource/pubs/2015_techreport.pdf).
That report is historical methodology, not the exact2024processing configuration.

Next inspect ground AR series identifiers already present in this product and
match a small number to dated station logs for possible reference controls.
Do not assume the declared120station header means120complete independent
clocks. A ground comparison must have a sourced response distinct from the
satellite propagation signal and a qualified correlated-noise model before it
can break the degeneracy. Merely switching the named reference or subtracting
satellites does not suffice. Keep the one-day scope; no extra measurement
downloads or peak search until the control-channel question is answered.

This changes the next action to ground-control feasibility rather than expanding
the common satellite average. No new physics or completed ultimate goal.

# Localized lapse: exact reference identity, unconverged number

## What is retained

[Argument](holographic_bulk_lapse_source_argument_20261013.md) derives the
actual lapse operator and both heat legs. For this gap-supported probe,
fixed scalar bilocal reference transport cancels the explicit heat term
exactly while preserving the covariance response. A frozen total reference
or the prior local UV identity subtraction does not produce that
cancellation. The covariant radial identity contact cancels separately
at fixed smear norm. No gravitational scheme is changed to force a result.

## Both numerical failures are preserved

Original strong-form report:
data/derived/holographic-bulk-lapse-source-v1/report.json.
SHA256: 611be822312f8f6667bdd25b065f4e7942522291a6624a0259be39a0043d8137.
It failed the unchanged 2% refinement gate: spacing change50.217%.
Values of order1e-6 are NOT accepted estimates. Thirteen/19 probe rows
poorly resolve its sharply varying second derivatives. Source change
0.426%, box0.865%, time0.0358% did not cure the spacing failure.

The [weak-form protocol](holographic_bulk_lapse_weak_protocol_20261013.md)
integrates by parts only in y:

    integral g delta L G
      = integral F[gy*Gy-.5*(gyy*G+g*Gyy)]-.5*Fxx*g*G.

Its endpoint term is zero because F=Fy=0 at the smooth support edges.
The source, heat length, probe, configurations and 2% threshold did not
change. Adaptive strong/weak integration independently checks the identity.
The new script/report is separate; the original files remain unchanged.

Weak report: data/derived/holographic-bulk-lapse-weak-v1/report.json.
SHA256: 30a4228cf22259bb942c99b42ce26179d7e7081da21758c97b8940b9fc98447b.
It ALSO failed: time quadrature12 to24 changes the response60.636%.
Other changes are source0.743%, spacing0.123%, box0.0718%. The apparent
response moves from1.60954e-9 to2.58551e-9; neither is accepted as a
converged physical number or proof of a nonzero continuum response.
This sharply smaller scale also invalidates confidence in the original
strong-form values. Algebraic reference/contact gates pass in both reports.

No threshold was relaxed. Next numerical work, if needed for the
localized response, must resolve the heat-time endpoint structure and
its interaction with spatial derivatives before quoting a value. Do not
fit an extrapolated answer from these two orders. Full replay was not
run for either expensive failed production; their frozen hashes and
stored failure statuses are retained.

## Independent checks and review

Ten lapse-pattern tests pass, including five older lapse-action tests,
three new operator/reference tests, one finite-matrix two-leg/metric
finite-difference control and one adaptive strong/weak test. This is
NOT a passing numerical-production or full-project test claim.
Supplementary adjoint-test SHA256:
fe721f3970dabe99c153b25b7368eebe6ebda2b653286080e822abe76a15a19b.

Gauss (01a1363d-7cb5-7a22-8f7a-43745cd7e51b) checked the strong-form
operator, factors and reference interpretation, and ran its three tests.
It warned about hybrid Gaussian/periodic approximation and insufficient
production verification. Copernicus (01a13641-d209-74a0-bf5b-1e0f95d56253)
checked the weak integration by parts, cap ordering and unchanged scope,
ran all10 lapse tests and verified original failure hashes. Neither
reviewer accepted production convergence or reran the expensive batches.
Both reviewers are closed; both production sessions exited1.

The [uniform lapse result](holographic_bulk_uniform_lapse_covariance_20261014.md)
provides a different, exact physical covariance direction. It does not
repair these numerical failures. The next substantive gravitational step
is its coupled-action BY/insertion identity, retaining reference/contact
and temporal-end terms. Full state selection, modular/QES and entropy
remain open; the original goal stays active.

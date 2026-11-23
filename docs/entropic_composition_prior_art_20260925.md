# Entropic Composition Prior-Art Audit

## Decision

Previous turn made progress by deriving a conditional generator mismatch.
Keep that calculation as a model-extension control, not a discovery candidate.
Independent constituents are an additional assumption, not a consequence of
the entropic one-body equations. No many-body inconsistency of the published
theory has been proved. No experimental bound follows.

## Inspected Primary Sources

[Vuglar et al., arXiv:1611.02736v2](https://arxiv.org/html/1611.02736v2),
formal analysis Eqs. 1-5, constructs baths for a one-dimensional particle with
specified mean dynamics. Its multiple baths are not automatically multiple
constituents. The force condition leaves free functions in the bath operators,
so the first moments do not fix the noise or composition rule.

[Sung et al., arXiv:2307.00170](https://arxiv.org/pdf/2307.00170),
Sec. IV Eqs. 4.14-4.21, supplies a single-Dirac-fermion jump operator involving
the beta matrix. The inspected equations do not add an independent-constituent
prescription. This is a targeted reading, not proof that every many-body
extension is absent from the literature. The retained PDF is dated November
16, 2023; its unversioned acquisition URL is identified by SHA256.

[Nimmrichter and Hornberger, arXiv:1205.3447v2](https://arxiv.org/html/1205.3447v2),
main Eqs. 3-6 and many-particle discussion, explicitly treats exchange symmetry,
subsystem consistency and rigid-body COM reduction. Its collective operator
is a mass-weighted sum of constituent displacement operators; effective COM
rates depend on the mass-density form factor. This is established precedent
for the exact kind of composition question we posed. It is not the entropic
force model: the isotropic classicalizing modification cannot simply replace
the directed-force dissipator while preserving its drift. No equivalence or
universal noise exponent is inferred.

## Consequences For Our Calculation

Our sigma proportional to mass^(2/3) prescription gives additive COM kicks in
the restricted independent-channel family. It is not a unique consequence of
quantum theory, equivalence principles or complete positivity. Exchange-sector
preservation for identical constituents was not established by the prior
partial-trace argument; permutation covariance alone would not establish it.
Do not promote the construction to a fundamental many-body law.

The two previous extensions remain internally different choices. A microscopic
reservoir correlation function or a specified collective coupling is needed
before comparing their noise predictions to experiment. More values of N,
more numerical precision, or a plot of the same scaling cannot resolve that.
Close the composition-scaling calculation as a standalone discovery route.

## Provenance

`scripts/entropic_prior_sources.py` retained two versioned HTML sources and the
Dirac PDF in `data/raw/entropic-prior-sources-v1/`, with URLs, timestamps,
byte counts and SHA256 receipts. All three fetches completed. Total 1,444,939
bytes. Dirac PDF SHA256:
72176d543ddbb18bf55ada680709baa923499a7532d36b9c39a82308e56d979a.
Earlier three composition tests remain algebra controls; no new physics
simulation or observational test was performed in this audit.

## Next Specific Consistency Test

The Dirac source explicitly motivates Eq. 4.20 with translation covariance.
Test that actual finite-sigma matrix-valued generator under an origin shift,
including density matrices with off-diagonal beta blocks. Distinguish full
spinor states from any assumed projected sector, and distinguish translation
covariance from the full equivalence principle. Compare any residual with an
analytic operator calculation before discussing it as an issue. This is a
falsifiable equation-level check, not a proposal to fit another dataset or a
claim that the source is wrong. Goal remains unachieved.

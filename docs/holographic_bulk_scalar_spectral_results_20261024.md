# Actual-source scalar continuation and gravitational sewing checkpoint

2026-10-24. The previous goal turn completed the tail/L-L evidence closeout
and its fresh integrity audit. This turn adds a free scalar continuation for
the existing preparation, its mathematical challenge and numerical checks,
and a concrete gravitational contact that the full reconstruction must
retain. The complete active objective is unchanged and incomplete.

## The same free scalar in Euclidean and real time

The [derivation](holographic_bulk_scalar_spectral_argument_20261024.md) starts
from the existing full radially smeared covariance, including its contact.
It represents that covariance as a positive superposition of ordinary
free scalar spectra. With the original Dirichlet boundary quantization,
this supplies Wightman and commutator boundary values in the Poincare patch.
The original masked Gaussian cap preparation remains inside the spectral
integral. It is not replaced by an unregulated point source or by a different
state. The radial profile is still epsilon=.04, support R=.4; heat width .16.

The [independent mathematical review](holographic_bulk_scalar_spectral_review_20261024.md),
with its [vacuum-wording clarification](holographic_bulk_scalar_spectral_review_addendum_20261024.md),
accepts all displayed normalization, signs, spectral measures, polar factors,
initial Wick rotation and the composite stress Wick factor. It proves
reflection positivity on the appropriate reflection-supported scalar tests.
It did not independently rerun the numerical pilots. This is an internal
model challenge, not external peer review or an assessed novelty result.

The review adds domain qualifications that are part of the accepted result:

- Point fields and their Wick squares are distributions. This radial profile
  leaves logarithmic point variance; even after spatial smearing, its sharp
  equal-time velocity has a logarithmically divergent vacuum norm. Use
  appropriate temporal tests when defining such observables. The gapped
  cap-prepared matrix elements below have exponential spectral damping and
  are not invalidated by that separate obstruction.
- Unrestricted Euclidean temporal Gaussian heat does not automatically
  preserve reflection positivity. The actual capped profiles have the
  required one-sided support and use the unmodified scalar covariance.
- A composite discontinuity is the difference of two commonly regulated
  Wick boundary values. Products of independently limited distributions
  are not automatically defined. Physical stress kernels have a different
  sign from the negative action-source coefficient in old stress routines.
- These calculations use Poincare time, not Rindler modular flow. They do
  not compare global vacuum extensions, insert a thermal ensemble, or
  establish the interacting gravitational covariance.

## Numerical evidence

The [initial protocol](holographic_bulk_scalar_spectral_protocol_20261024.md)
was frozen before running the [script](../scripts/holographic_bulk_scalar_spectral.py).
Its [report](../data/derived/holographic-bulk-scalar-spectral-v1/report.json)
passes all ten gates, in 14.51696 seconds with one process and BLAS1.

| Comparison | Observed maximum difference | Meaning |
| --- | --- | --- |
| Analytic radial cosine transform versus direct integration, six frequencies | 2.665e-15 absolute | Normalization and transform implementation |
| Spectral K0 covariance versus double radial Dirichlet covariance, three positive separations | 9.680e-15 relative | Two representations at those separations |
| Spectral rule refinement of initial field and first jets | 6.027e-10 on the declared location scale | Finite quadrature diagnostic |
| Initial jets versus original Euclidean Fourier method | 3.273e-8 on the same scale | All 128 source8 ket centers at three locations |

The [separate positive-time protocol](holographic_bulk_scalar_realtime_protocol_20261024.md)
addresses an uncertainty that t=0 checks alone leave open. Its
[script](../scripts/holographic_bulk_scalar_realtime.py) compares against a
direct position-space Dirichlet kernel continued in complex time, with no
Fourier cap transform in that reference. The
[report](../data/derived/holographic-bulk-scalar-realtime-v1/report.json)
passes all six gates in 7.05977 seconds, again one process with BLAS1.

Four declared original centers are sampled at (z,x)=(.25,.1). At times
0,.3,.7, method differences are respectively 5.133e-8, 1.711e-8 and
1.101e-8 on each time's maximum reference-jet scale. These are not relative
errors for each small tensor component. The maximum position-rule refinement
is 9.772e-7, larger than the method differences. The latter must not be
promoted to certified continuum accuracy. All low/high/reference arrays,
case reports and exact script snapshots are preserved; no gate failed.

The new cap Laplace evaluator uses a logarithmic Gaussian CDF to avoid the
overflow/underflow product in direct large-energy reuse of the old helper.
It represents the same cap function; the old helper is not modified.

## A specific gravitational term remains necessary

The [AdS3 sewing review](holographic_bulk_ads3_sewing_review_20261024.md)
reuses the completed action, initial-constraint and Euclidean domain work.
It supplies a compact test that distinguishes the full sourced inverse
from bare homogeneous mode sewing. With kappa=8piG, E the linearized
Einstein operator and D_E=2R the canonical ordered inverse, it derives

```
<E[a]/kappa, R[T]>=<a,T>,
E_X E_Y D_E=2kappa E_X delta_sym,
```

on compact interior tests. The right side can be nonzero for the actual
regulated source. A homogeneous mode expansion without its ordering/contact
completion misses it. Brown-Henneaux boundary modes remain relevant; the
absence of local bulk graviton polarizations is not used to claim zero
exchange. The review identifies the contact and boundary/constraint terms
that must be tracked through the original contour's regular/excess split.

This does not show that the selected cap/fold diagram fails. Its contraction
with that diagram's actual legs, joins and surface current is still required.
The review's explicit remainder separates a kernel sewing defect from the
two physical-leg corrections. It makes the missing equality more precise
without setting its uncomputed terms to zero.

## Exterior review and the next operator test

The [completed monopole review](holographic_bulk_mean_monopole_review_20261024.md)
accepts the five leg inequalities, stress bounds and exact model-tail
functional factors. For an exact leading coefficient its masked remainder
decays as Z^-5. Coefficient error adds a Z^-3 contribution and must be
budgeted separately. The review also gives a counterexample showing that
a small reflected boundary pairing does not imply a small monopole overlap.
No integrated exterior correction was applied in this batch.

The new [modular-transport proposal](holographic_bulk_scalar_modular_transport_next_20261024.md)
is explicitly unreviewed and untested. It derives a candidate finite-collar
correction to treating the regulated observable as a point boundary primary.
Its finite-flow test must use suitable test functions and distinguish mode
identities from finite-norm sharp-time observables. The full heat/cap source
and operator embedding must be transported before using Rindler formulas.

The [adopted resource decision](quantum_gravity_resource_decision_20261024.md)
incorporates the completed programme-level internal challenge. It chooses
one bounded physical metric/source construction, with the necessary
relational operator/charge work, and keeps the
[string benchmark](quantum_gravity_string_benchmark_20261024.md) separate.
Its six exact algebra checks pass, but they do not reproduce the full
published bootstrap or embed our scalar. The broader allocation decision
is now recorded; exhaustive literature comparison and novelty assessment
remain open. No dense/exterior production is licensed by this decision.
The existing full primary boundary result is a comparison target, not a
source of fitted missing bulk coefficients.

Still open: the physical gravity/source/operator dictionary, actual selected
modular volume AND surface, the complete matter/reference/contact/counterterm
ledger, independent full-matter feasibility and unfitted full entropy sum.
No new physics, completed string embedding, or unification is claimed.

## Preservation and closeout

The [fresh audit](../data/derived/holographic-bulk-scalar-spectral-audit-20261024/report-v1.json)
matches all 39 recorded hashes, verifies the three reports' declared
10/6/6 passing checks, and records the completed reviews and decision hashes.
It hashes 43 unique files. The three new numerical/algebra directories have
19 artifacts totalling 126997 bytes; the separately archived primary HTML,
documents, source scripts and audit output are not included in that size.
The [audit script](../scripts/holographic_bulk_scalar_spectral_audit.py)
uses exclusive report creation. The review's vacuum-wording addendum keeps
its frozen original unchanged.

Both numerical sessions and the algebra command terminated successfully.
All three assigned agents have completed and are closed. No old dense work
or exterior integration was restarted. The next bounded analytic cycle has
not started during this closeout; follow the adopted decision without
repeating this batch's completed controls.

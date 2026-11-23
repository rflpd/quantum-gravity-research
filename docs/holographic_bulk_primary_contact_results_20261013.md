# Conditional primary contact classification

## Result and assumptions

Define K_ij(x,y)=delta<T_ij(x)>/delta J(y) at flat metric and J=0,
including operator, measure and subtraction variations. For the leading
dimension-three scalar primary in d=2 the separated correlator vanishes.
Assume translation and rotation covariance, local coincidence-supported
contacts, exact homogeneous scaling, and no dimensionful finite term or
mixed anomaly at linear source order. Then K=0 as a distribution:
scaling requires a contact with three derivatives, while rotation by pi
makes a rank-two tensor even and a cubic momentum polynomial odd.
The epsilon tensor does not evade this obstruction.

This is a necessary condition on the primary background-geometry
prescription, not a demonstration that our regulated composite matches it.
The separated-point input is standard conformal two-point structure; see
[Simmons-Duffin, section 5.2](https://arxiv.org/html/1602.07982v1).
The contact classification above is our explicit conditional derivation,
not a novelty claim attributed to that source.

## Counterexample and computational evidence

With delta W=(1/2) integral T^ij delta g_ij, the local term
W_ct=mu integral sqrt(g) J R yields

```
K_ij(P)=2 mu (P^2 delta_ij-P_i P_j).
P_i K_ij=0; tr K=2 mu P^2.
delta_sigma W_ct=-2 mu integral J Delta sigma.
```

It preserves the flat zero-source one-point and separated correlator but
not the proposed homogeneous/Weyl contact prescription. Thus those two
weaker checks do not settle the boundary reference. This is an allowed
negative control with dimensionful mu, not a fitted physical correction.

Symbolic cubic classification: 12 coefficients, rank12, nullity0.
Quadratic rotational space has dimension3 including parity-odd tensors;
conservation leaves dimension1 and tracelessness removes it. For the
actual reflected source, mu=1 and Weyl probe cos(x), trace pairing is
0.10419382058154716. Source64x128 to96x192 relative change is
4.2166270475263445e-13. The noncompact cosine is a diagnostic paired
against compact source support, not the full arbitrary-probe proof.

Report: `data/derived/holographic-bulk-primary-contact-v1/report.json`.
SHA256: `f08a0755860e5123f309ccabee32afe68017559d4b1ec731de191ade3284f631`.
Eight gates, fresh full replay including four provenance hashes, and
three focused unit tests pass. Production inputs were not changed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_primary_contact.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_primary_contact.py -v
```

## Independent internal challenge

Sartre (01a13596-7edc-7602-869d-b4a5d07cb2f4) completed a read-only
analytic review; it performed no numerical verification. Review recovered
from the agent handle October13 and agent then closed. Main conclusions:

- The distributional classification is sound under the stated assumptions.
- Flat primarity alone does not specify background-geometry contacts.
- Leading Q0 primarity is established separately; heat/wall matching and
  the interacting primary lift remain unproved.
- Zero complete on-shell boundary response is compatible with nonzero
  off-shell interior canonical stress. Do not subtract the latter away.
- Higher-source/metric terms can be invisible to this mixed derivative;
  passing it cannot uniquely determine a curved or replica functional.
- Nonlocal momentum kernels, contour contacts and finite-regulator
  smearing are not covered by the local polynomial classification.

The reviewer flagged quadratic-source anomalies and metric beta functions.
The abstract of [Schwimmer and Theisen](https://arxiv.org/abs/1902.04473)
was checked and supports that general warning; no complete curved anomaly
calculation is claimed here. A term quadratic in J vanishes after one
source derivative at J=0, but must not be dropped from the entropy ledger.
The review is internal, not external peer review.

## Decision and next physical calculation

Keep the full goal active. Do not fit a subtraction to force K=0 and do
not impose K=0 as a new Neumann boundary condition. Derive the regulated
boundary metric derivative from the same action/reference and source
family, retaining both heat legs, measures, source transport, radial
contacts and gravitational momentum. Freeze what is held fixed before
taking derivatives. Then test the distribution on arbitrary smooth probes
including overlapping source support, with the declared regulator order.

A nonlocal residual rejects matching by local counterterms. A local
residual requires an independently justified reference conversion; the
mu JR example is not permission to tune one. A zero residual is necessary
but still leaves global regularity, causal continuation and QES surface
admissibility to prove. The full selected diagram, missing matter term,
complete entropy, novelty and empirical evidence remain unestablished.

# Smooth replica geometry, original scalar source, and retained boundary response

2026-10-28. Two related results are now established in different scopes:
a strong derivative for the fixed-coordinate-density scalar family,
and a continuum first-variation insertion for the actual geodesic source.
They do not yet prove the complete finite-n geodesic-source family,
the graviton replica coefficient or entropy. The full goal remains active.

## Exact source transport and its domain

The [parent argument](holographic_bulk_smooth_replica_transport_argument_20261028.md)
has SHA256
`f8b22a54ef8b38a576d56aaf03db5245837a609def2e6bfae51e0b7a47740f67`.
The [independent domain review](holographic_bulk_smooth_replica_transport_domain_review_20261028.md)
accepts ST3--ST10 at that hash. This supersedes the earlier unreviewed
candidate in precisely the fixed-physical-coordinate-density scope.

The exact smooth-replica map transports the scalar source by
T_nQ(F_n X)=E_n^(5/2)Q(X), E_n^2=n^2cosh(v)^2-sinh(v)^2.
Its exponent includes the E_n^-3 optical volume Jacobian and the
E_n^-1/2 physical-field factor. It is not a point-primary prescription.
The map is controlled on the actual compact optical source support
for n sufficiently close to1, with its original angle gap retained.

A new exact angular Gaussian estimate, together with the prior spatial
estimate, puts the ORIGINAL source in ordinary optical H1. It retains
its nonzero boundary trace. The source map has the strong L2 derivative

```text
A Q=-V(Q)+(5/2)cosh(v)^2Q,
V=-sinh(v)cosh(v)partial_v-theta partial_theta-u partial_u.
```

The original scalar covariance is a bounded bilinear form B on this
common-support angular L2 class. Therefore the fixed-density covariance
derivative is B(AQ_c,Q_d)+B(Q_c,AQ_d). Only first differentiability is
proved; the source's available regularity does not grant a quadratic
Taylor remainder. Geometry and period are already varied together.

## Actual geodesic source: the boundary response survives

The separate [geodesic review](holographic_bulk_replica_geodesic_transport_review_20261028.md)
has SHA256
`3a428b60f365776018bd125d03f53c49f80bd2e7b74339dfa1558002b57f2660`.
The parent read GT1--6 against the original G1 row and RS5--8, checked
the signs, finite norm, branches and stated limit order, and accepts
its continuum first-variation scope. This is internal review, not
external peer review or a new finite-family existence theorem.

For h=Lie_V g, the original radial integrals give xi=V-V_res, where
V_res^z=z sigma and V_res^i=v^i-z^2 partial_i sigma/2. The lower radial
integration constant supplies this residual vector. Combining the
kernel's Lie_V term with the geodesic row leaves V_res acting on the
scalar source. This vector carries boundary data and need not be Killing.

With zeta=x+iy and the ORIGINAL unwrapped w_cyl=u+i theta,
v^zeta=-(a^2-zeta^2)w_cyl/(2a), sigma=-1+(xu-y theta)/a.
The reflected bank has w_cyl(conjugate zeta)=conjugate w_cyl(zeta)+2pi i.
The resulting extra boundary vector is retained; neither bank is
individually wrapped or re-paired on a different replica circle.

The combined coordinate source insertion is explicit:

```text
s_eff=-sqrt(2pi) z^(-1/2) {
 f sigma(z tau'+tau/2)+tau div(f v)
                     -(z^2 tau/2)div(f grad sigma)}, tau=-w_radial'.
```

Its optical source Q_eff has a finite L2 norm controlled by the original
radial norm int(|tau|^2+z^2|tau'|^2)dz and Gaussian moments through weight
(1+|X|)^8. The original fixed C0 then gives the continuous insertion
delta C_cc=2B(Q_eff,c,Q_c) and delta<Q_c>=sqrt(2)B(Q_eff,c,Q_c).
No additional preparation term or replica recentering is added.

This first variation is derived with the original smooth regulators
and then extended by the bounded source form. It does NOT yet exchange
an n difference quotient with an unproved global finite-n geodesic
embedding limit. That distinction is the next specific obligation.

## Checks and next physical obligation

[Twelve exact transport checks](../data/derived/holographic-smooth-replica-transport-20261028/checks-v1.json)
and [ten geodesic/branch controls](../data/derived/holographic-replica-geodesic-transport-20261028/checks-v1.json)
pass. They cover the finite coordinate/volume/field factors, angular
norm coefficient, both geodesic integrals, generic source-density
identity and reflected-branch sign. An adverse example rejects an
unrestricted old-domain map; another retains a non-Killing residual.
These algebra controls do not prove the domain or physical-cut claims.

NEXT: construct the actual boundary-normal geodesic embedding at finite
n and establish uniform source bounds, including its defining function,
chart poles, possible caustics and Gaussian tails. A concrete route to
investigate is the boundary conformal map
f_n(zeta)=a tanh[w_cyl(zeta)/(2n)] and its bulk boundary-normal extension.
Derive and verify that extension before using it. Its moving coordinate
pole makes a blanket assertion of uniform Poincare coordinates unsafe;
it is not by itself proof of a physical singularity. Work on the original
gapped banks and retain their unwrapped branches and source labels.

If the full finite-family derivative is obtained, use this controlled
source response when differentiating the original ordered metric
attachments and normalized state. Their metric-mixed/geodesic second
variations, gravity/constraint/interface kernel, original E/L selector,
surface/current, renormalization and state dictionary still remain.
The missing-matter feasibility gate and unfitted comparison are unchanged.
Do not add a fixed-background thermal term to the already transported
smooth geometry/period derivative. No new physics is claimed.

## Provenance and resource record

The previous goal turn made progress on the P-slot replica derivative.
This turn advances the combined smooth scalar geometry/period map and
the actual source's first-variation functional, without equating their
different finite-family scopes. All evidence is local.

The live meter was77% at18:38:20 and75% at18:50:54UTC. The30% weekly
work reserve remains binding, with stop at35% or unknown and a fresh
guard before every resumed batch. Parent direct-guard gaps18:38:20--18:40:26,
18:40:26--18:42:37 and18:48:35--18:50:54 exceeded two minutes (about126s,
131s and139s). The two reviewers record146s and132s gaps respectively.
Live watcher readings do not excuse those failures. Both reviewers
finished before their assigned stops and their agents/monitors are closed.
The continuation heads record parent shutdown and the final live reading.

The [integrity receipt](../data/derived/holographic-bulk-smooth-replica-transport-audit-20261028/report-v1.json)
extends the373-file prior lineage. Hash checks preserve evidence;
they do not establish novelty, physical correctness or goal completion.

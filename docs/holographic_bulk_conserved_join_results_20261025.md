# Conserved harmonic join: result and next physical calculation

25 October 2026. The new result is a controlled limit for the actual
fixed Euclidean source, including the entire region near the AdS
boundary. It determines the order of the explicit gauge contribution
and reduces the full auxiliary first coefficient to one surface
pairing. The physical quantum-entropy correction remains uncomputed.

Read the [argument CC1--13](holographic_bulk_conserved_join_argument_20261025.md),
the [action challenge](holographic_bulk_conserved_join_action_review_20261025.md)
and the [source/domain challenge](holographic_bulk_conserved_join_domain_review_20261025.md).
Both completed reviews accept the parent within its stated scope.
The reviewed parent has SHA256
`0bcc39019e39d49746ab4f3c10f53244eac0dc403bf66f63111e4956e4d5a403`.
These are internal agent reviews, not external peer review.

## Actual advance

Let delta be the excess angular width after the smooth-cover map,
J_X=chi_X K the original completed source restricted to that window,
R=D_H/2 the full harmonic response, and B=-Box_vector+2 on H3.
The previous harmonic projection already implies

```text
C_gauge,RX=-2kappa <B^-1 div J_X,b, B^-1 div J_X,c>.
```

That decomposition is reused, not counted as a new result. The new
source-dependent estimate proves

```text
J_X/delta -> S=v_+ K(0)delta(y) strongly in H^-1,
||J_X/delta-S||_H^-1=O(sqrt(delta)),
C_gauge,RX=O(delta^2).
```

For the identical real reflected source, its quadratic coefficient
is strictly negative and finite. Its linear coefficient is zero.
This is consistent with the previously proved nonzero linear Ward
row: the gauge exchange pairs two smoothed rows. No square of a
delta distribution is used. The negative sign is for this auxiliary
gauge summand; it is not a sign theorem for entropy or the full graph.

For the full ordered harmonic exchange, including both half vertices,

```text
lim C_H(J_R,b,J_X,c)/delta
 =(1/2)int dSigma N v_+ K_c(0):[R K_b](0).
```

CC12 gives a quantitative error bound using the actual source norms
and `||R||_(H^-1->H1)<=8|kappa|`. Those finite constants and the
surface integral have not been numerically evaluated. The complete
cap preparation remains inside R K_b. CC13 displays its minus sign;
the separate P_c contribution retains its own original label.

The full inverse already includes its constraint and gauge blocks.
Neither CJ7 nor the gauge summand is appended to this expression.
The isolated York charged/face contribution has not been computed
by subtracting or fitting it to the full answer.

The action review also gives CA15, the explicit adjoint face terms
when this harmonic decomposition is restricted to a subdomain. Their
signs were checked against integration by parts. They apply first
with a common smooth regulator; their sharp physical RT limit remains
unproved. They must accompany a cut implementation of the same full
response, rather than being discarded using complete-space adjoints.

## Why this is not the physical entropy limit

The archived [primary, section 4.3](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt)
places its second external source in the shrinking excess region,
continues that angle, and deforms the internal contours before
taking alpha to one. Its surviving branch discontinuity is not the
fixed-source Euclidean derivative above. The present estimates
cannot establish zero or nonzero for its physical T2 contribution.

The original finite normal-geodesic operator also retains two
endpoint angles and independently ordered metric rows. It has not
been identified with the paper's local boundary double trace merely
by conserving its complete stress attachment.

## Next calculation and feasibility boundary

Continue the UNSIMPLIFIED full harmonic paired graph with the actual
ordered source family, common regulator, preparation rows and
regular/excess contour prescription. A complete inverse can be used
without separately adding a York Schur block. Its physical validity
still requires the same contour/domain and the existing EH/GHY/RT
current conversion; the Euclidean identity does not prove that match.

The next concrete evidence must be a source-contracted continuation
or an explicit failed term of that continuation, with a justified
limit. Another fixed-gap Euclidean expansion is not a substitute.
If an alpha transport estimate is used, prove it for the original
transported source rather than resetting the Gaussian or radial
profile. Retain the original local-source dictionary obligation.

No missing matter calculation is admitted by this partial result.
The selected physical volume plus surface comparison and full Res_EL
remain open. The full goal is ACTIVE and incomplete.

No source data, numerical production, or old numerical benchmark was
run. The [integrity receipt](../data/derived/holographic-bulk-conserved-join-audit-20261025/report-v1.json)
preserves the argument, reviews and previous evidence lineage. Hashes
are documentary checks, not evidence of new physics.

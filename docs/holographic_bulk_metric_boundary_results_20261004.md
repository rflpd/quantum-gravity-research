# Full Metric Initial Data and Physical Action

October 4, 2026. Bounded technical progress toward the active bulk entropy
reconstruction. Classification: local derivation and reproducible method;
literature originality unestablished. Not new physics or a completed entropy
calculation. The [strategy amendment](holographic_discovery_strategy_20261004.md)
and every original completion requirement remain in force.

## Result and Domain

For the specified complete covariant transverse-traceless (TT) inverse,
the actual combined source is J=Theta(T) alpha H[q_A], where
alpha=3/(16pi sqrt(2)) and H_ab[q]=nabla_a nabla_b q-g_ab q.
On compact interior observation collars of the initial slice Sigma,

```text
R = -16piG U_C J
(R, nabla_n R)|Sigma
  = (3G/sqrt(2)) (H[q_A], nabla_n H[q_A])|Sigma.
```

This is the full metric value and first Cauchy derivative, stronger than
the previously established normal Einstein constraint. It assumes the
same reflecting normalizable Poincare causal domain throughout. Analytic
causal boundary values are taken first, then radial exhaustion in smooth
test norms. It does not establish arbitrary joint regulator limits.

The initial Stokes face has zero value and first observation derivative,
by the temporal-source columns of the causal Cauchy projector. The radial
face of the FULL tensor instead survives and supplies -H[q_A]. Its
vanishing in the earlier projector calculation must not be transferred
to this different kernel. The initial join generally has a nonzero second
derivative, so there is no off-slice field equality.

The [completed analytic challenge](holographic_bulk_physical_action_review_20261004.md),
section Final Analytic Eligibility, accepts this local map. Earlier
conditional passages in that review are a chronological audit trail.
This is internal agent review, not independent external validation.

## Why the Boundary Limit Is Controlled

The [boundary protocol](holographic_bulk_metric_boundary_protocol_20261004.md)
retains all ten radial tensor coefficient families of the frozen kernel.
The [domain supplement](holographic_bulk_metric_domain_protocol_20261004.md)
establishes uniform complex-circle expansions, complete causal moments,
reflected-tail bounds, and Taylor-subtracted distribution estimates.
Canonical analytic boundary values retain endpoint terms automatically.
Pointwise branch discontinuities alone are not used as the distribution.

The two leading families have moments (0,0,2) and (0,0,0,0,-6).
All 26 lower moments required across all ten families vanish. Tail bounds
control the radial Euler derivative and first observation derivative.
For the actual smooth compact source, q_A=A/epsilon+O(epsilon), with
A=-pi*j/2 uniformly in fixed tangential test norms. The source radial
equation supplies the differentiated remainder. Consequently,

```text
U_C,ab,zz/epsilon -> (2/pi) H_X,ab C_K3
B_epsilon = (1-epsilon partial_epsilon) integral q_A U_C,ab,zz
          -> -H_ab[q_A].
```

These estimates are local in observation position. Full prepared-leg
integration, observation-boundary/horizon uniformity, corners and modular
limits are not consequences of this theorem.

## Action and Operator Dictionary

The action review fixes the convention h=delta g, not a canonically
rescaled field:

```text
S_EH^(2) = -<h,E^(1)h>/(32piG)
E^(1)|TT = L/2, L=-Box-2
S_TT^(2) = -<h,Lh>/(64piG)
S_int = +<h,T>/2
E^(1)h = 8piG T
G_E,TT = 32piG U_E
```

With independent free sectors and the stated Dyson convention, the mixed
commutator has coefficient -1/2 times the gravitational and matter
commutators. This becomes -16piG U_C K_C ONLY if the physical identification
C_h=32piG U_C is established. That operator identification remains open.
The Euclidean mixed insertion has +1/2; a state variation prepared by a
positive Euclidean source has an additional minus sign. The selected
cross placement has -1/4. The canonical unit-composite coefficient remains
-9G/(64pi), matching the earlier convention without fitting or rescaling
frozen values. The review records the translation needed for schematic
paper formulae; this is not a refutation of the published physical result.

Fixed and moving observation folds share their initial value and first
derivative when the equal-time causal kernel vanishes. Their second
derivatives need not agree. No endpoint Theta(0) choice repairs a missing
contact or proves the homogeneous-mode cut.

## Reproducible Checks

| Check | Outcome |
| --- | --- |
| Boundary report | 7/7 gates; full replay passes |
| Complete leading moments | 16 entries at radii 3 and 5; maximum absolute error 6.75486822924668e-61 |
| Shifted synthetic contours | Relative difference 4.278323003529535e-60 |
| Domain report | 5/5 gates; full replay passes |
| All-family lower moments | 26 entries; maximum absolute error 7.100510628557136e-61 |
| Focused new tests | 6/6 pass |
| Complete bulk regression | 425 tests in 155.736s: 424 pass, one preserved prior failure |

The full tensor's synthetic Gaussian test approaches -1.2847240343099888.
Relative errors at epsilon=.04,.02,.01,.005 are 7.21%,4.28%,2.47%,1.40%.
This is a convergence control, NOT a high-precision finite physical value.
The analytic limit and exact moments carry the local claim.

The preserved failure is
`UnprojectedWardTests.test_finite_actual_pairing` in
[the older Ward test](../tests/test_holographic_bulk_unprojected_ward.py):
its 64-point relative error 2.111996489884138e-05 exceeds 1e-7. The refined
Ward report passes separately; the original failure is not silently
changed. Earlier failed actual scalar-face quadratures also remain failed.
No new regression failure appeared. The broader regression was pending
when the immutable review was frozen; the terminal result above supersedes
that pending status, not the review's mathematical content.

Reproduction commands from the workspace root:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_metric_boundary.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_metric_domain.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

All batch computations are terminal and the reviewing agent is closed.
Thirty-six provenance entries were checked across the two reports and
review receipts. Frozen SHA256 values:

```text
data/derived/holographic-bulk-metric-boundary-v1/report.json
e5369fd9576a5b5ce12a934ab8444393fc8691ef1740a7f5aca8166f8f494ad6
data/derived/holographic-bulk-metric-domain-v1/report.json
20b5035e0ba56268f7d9db0be0f6d6eaeaff7ff0368ff44fb6f86a373111216a
docs/holographic_bulk_physical_action_review_20261004.md
cd5994afec17fd4bbffc9494ba2bed3fa39b9c3adaa304855d4c008cc511c9b2
```

## Next Decision

Follow the [prepared pairing and physical cut plan](holographic_bulk_prepared_pairing_next_20261004.md).
Establish the finite original two-leg identity, including its projector
defect, actual prepared state, nonzero prepared RT data, both surface
charges and both source-stress contractions. A matching local Cauchy pair
does not identify U with a physical homogeneous graviton commutator.
Require integration estimates before the complete modular pairing.

Selected entropy plus surface term, missing single-real-scalar matter,
the full same-order ledger, novelty/feasibility challenge and the state map
for unfitted replica comparison remain open. Goal ACTIVE. Do not restart
settled scalar moment grids as a substitute for this physical decision.

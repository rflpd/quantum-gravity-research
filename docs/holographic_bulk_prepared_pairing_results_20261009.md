# Distinct Source Pairing and the Remaining Physical Cut

October 9, 2026. Closeout of the October 4 batch after an interruption.
The active full bulk-reconstruction objective is unchanged. Classification:
technical derivation, numerical implementation and a qualified diagnostic,
not a novelty certification, new physics or an entropy result.

## What Changed

For the actual reflection-even preparation F and the fixed compact causal
probe q_A, the limiting initial Einstein pairing is an exact boundary
term. Its complete-slice limit is zero under the ordered limit prescription
below. A proper interior subregion has a nonzero pairing, now verified
with independent volume and boundary integrations on the unchanged domain.
The [internal analytic review](holographic_bulk_prepared_pairing_review_20261004.md)
also derives a finite original-contour identity identifying the missing
projector/source terms. Their evaluation, not another local moment or
initial-pairing grid, is the next scientific decision.

This probe is a fixed compact diagnostic, not the final modular probe
constructed from the preparation. The zero does not establish a zero
selected exchange, a zero physical surface contribution, or a zero entropy.

## State and Initial Data

Use Q=:OO:/sqrt(2), alpha=3/(16pi sqrt(2)), k=3G/sqrt(2), and
H_ab[f]=nabla_a nabla_b f-g_ab f. The prepared F already includes ket
and bra. The selected mixed INSERTION has local Cauchy data kH[F].
The state variation from a positive Euclidean source instead has -kH[F].
The compact i-commutator probe has local Cauchy data kH[q_A]. No fitted
normalization or extra reflected-source factor is introduced.

The prepared cap join has zero value and first normal derivative at the
initial slice because the temporal-source columns of the complete causal
kernel have zero first Cauchy jets. Reflection symmetry alone would not
prove this for mixed time-space components. The nonzero second jet and
off-slice cap join remain; the full Wightman cap cannot be deleted.

## Analytic Initial Limit

For two scalar descendants, TT and Codazzi give

```text
S^{da}(A,B)=A^{df} B^a_f-B^{df} A^a_f,
omega_P^a(A,B)=nabla_d S^{da}/(32piG),
chi_desc,c=-epsilon_ab c S^{ab}/(64piG), omega_P=d chi_desc.
```

On the initial Poincare slice the probe and all its jets vanish outside
.4<=x<=3.6, 0<z<=1.3. In particular they vanish near the original RT
surface x=0; the PREPARED field generally does not vanish there.
The preparation gap and probe time gap imply uniform differentiated
expansions F=z^3 f3+O(z^5), q_A=z^3 q3+O(z^5) in an initial collar.
For the unscaled descendants,

```text
S^{tz}=48 z^9(f3 q3_t-q3 f3_t)+O(z^11), f3_t|0=0,
chi_x=O(z^6), chi_z=O(z^7), omega|Sigma=O(z^5) dz dx.
```

The latter is absolutely integrable at z=0. Every other face vanishes
outside the exact probe support. Thus the complete initial pairing of
the limiting fields is zero. The limit order is: establish the prescribed
causal/cap Cauchy limits on each compact interior rectangle, pair those
limiting fields there, then exhaust the rectangle. Uniform exhaustion of
the ORIGINAL finite-regulator inverse pair, or a noncompact modular
smearing, remains unproved. The limiting probe's compact support is not
compact support of its finite-regulator approximants.

Changing both representatives to conformal fields does not preserve the
bare pairing without correction. Both gauge source-stress contractions
must be retained; a zero RT charge does not set their volume integrals
to zero. The review gives the full sourced transformation identity.

## Numerical Evidence and Failures

The [original protocol](holographic_bulk_prepared_pairing_protocol_20261004.md)
uses z in [.65,1.05], x in [1.8,2.2]. Full P current and four S-face
integrals are evaluated separately. Analytic scalar third derivatives
are independently checked against 40-digit differentiation, with maximum
relative discrepancy 8.44e-15. Local TT/Codazzi/current controls pass.

The original [v1 report](../data/derived/holographic-bulk-prepared-pairing-v1/report.json)
FAILS three of seven gates. Its finest volume/boundary mismatch is 93.8%,
despite a small source-quadrature change. The original result is retained,
not overwritten. A development JSON roundtrip also initially rejected a
tuple-valued box; using explicit JSON lists fixed serialization before
the first report was frozen. That was a software issue, not physics.

The [bounded refinement](holographic_bulk_prepared_pairing_refinement_protocol_20261004.md)
resolves the known radial onset using composite quadrature on the SAME
box, with the SAME sources, normalization and thresholds. The
[v2 report](../data/derived/holographic-bulk-prepared-pairing-v2/report.json)
has four of five gates passing:

| Quantity | Value |
| --- | ---: |
| Finite volume Omega/G | 0.0021569619550857702 |
| Sum of four boundary faces/G | 0.0021569619550843634 |
| Relative volume/boundary mismatch | 6.522417957813483e-13 |
| Composite spatial refinement | 6.510106793387623e-9 |
| Independent source refinement | 8.056794665682096e-11 |

These are numerical refinement diagnostics, not interval-certified digits.
The exhausted-face spatial refinement STILL FAILS at epsilon=.2 and .1:
relative changes .00223403494 and 1.22581485e-5 against the frozen 1e-5
threshold. Source refinement passes. The epsilon=.05,.025 face controls
pass individually; the aggregate boundary-quadrature gate remains failed.
No further grid enlargement is justified merely to make that gate green.
The analytic zero above does not upgrade a failed numerical gate.

An October 9 negative control used the older `ward.ordered_currents` on
the actual new descendant jets at (z,x)=(.8,1.9),(1.,2.1). The unnormalized
temporal full currents are -6.528759600191504 and -.05455686405404201.
Dropping the TT improvement gives +6.528759600191507 and
+.054556864054042045, a relative discrepancy of 2 in both cases. This
control was run separately; it is not silently inserted into either
frozen report. Reproduce it by feeding `descendant(z, prepared_jets(...))`
and `descendant(z, probe_jets(...))` into `ward.ordered_currents`, retaining
all derivative matrices and inverse metric; compare full[0] to -raw[0]/2.

## Explicit Remaining Defect

For the original insertion A=16piG U_W K_E and the ADVANCED response
B=16piG U_adv J, with P_W=L U_W and P_adv=L U_adv, the finite identity is

```text
D_EL = Omega0(A,B)-Omega1(A,B)-Flux_side(A,B)
       +1/2 integral_D A:((P_adv-I)J)
       -1/2 integral_D B:(P_W K_E).
```

Here U_adv=-Theta(Y^0-Z^0)U_C, with its actual distributional derivative
contacts. P_adv is not just the separated branch -Theta P_C. At the
initial slice the advanced and fixed causal folds have matching first
jets in the prescribed boundary-value limit. They differ off slice.
At finite imaginary regulator retain the initial endpoint mismatch.

For these source descendants a simpler ORIGINAL-region implementation is
available. Define A0=integral_cap U_W:H[F], Q0=L A0, B0=kH[q_A], M=kA0.
Then, with lambda0=9G/(64pi),

```text
D_EL=-lambda0 integral_D A0:H[q_A]
    =-lambda0 integral_boundary(D) A0^{ab} partial_b q_A dSigma_a
    =Omega0(M,B0)-Omega1(M,B0)-Flux_side(M,B0)
       -1/2 integral_D B0:tau_M,
tau_M=Q0*k/(16piG).
```

The last term is equivalently a Q0 grad q_A boundary flux. Both the
ordinary U-contracted flux and the current PLUS projector flux must be
evaluated on common finite cap/fold domains before removal of cutoffs.
Q0=0 is not justified. This identity is derived, not numerically closed
by the descendant-only pairing modules. See the
[next computation](holographic_bulk_projector_pairing_next_20261009.md).

## Verification and Provenance

The October 4 v1 full replay reproduced its failures. After resumption,
both earlier process handles were absent and no research Python processes
were live; a fresh v2 replay and full regression were launched.
The fresh bulk suite is terminal: 432 tests in 195.675s, 431 pass and
the one preserved coarse Ward failure remains. All seven new focused
tests pass within that suite. The failure is
`UnprojectedWardTests.test_finite_actual_pairing`, error
2.111996489884138e-05 against 1e-7; no new failure appeared. The fresh v2
full replay is terminal and matches the frozen report, including its
failed boundary-quadrature gate; it exits 1 intentionally for that failure.
Sixteen provenance entries across v1 and v2 match the local files.
The completed reviewer was read and closed. Its pending-suite receipt
is historical; this terminal suite result supersedes that execution
status, not its mathematical assessment. The review's pending-v2-replay
receipt is likewise superseded by this terminal replay result. All batch
computation is terminal; no research Python processes remained at closeout.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_prepared_pairing.py --verify --workers 16
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_prepared_pairing_refined.py --verify --workers 16
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

Both report commands intentionally exit nonzero after successful replay
because scientific gates remain failed. Do not call the reports all-pass.

```text
data/derived/holographic-bulk-prepared-pairing-v1/report.json
68dbc703368f964a161723a3f6061f88d474d4ecbfe5a12d36a53bba9d2c42dd
data/derived/holographic-bulk-prepared-pairing-v2/report.json
d0b8bd00c264f812441dc4e5314e2e1c1526058eeb097bdf70b3c695ba707278
docs/holographic_bulk_prepared_pairing_review_20261004.md
c0a005e4fd770e8db88ec910561e84eb654f2397ec689fe31113c57c95509277
```

The full selected contribution plus physical surface term, missing matter,
common renormalized ledger, demonstrated state map, independently
challenged extension/novelty decision and justified unfitted replica
comparison remain open. Internal review is not external peer review.
The goal remains ACTIVE with all original requirements intact.

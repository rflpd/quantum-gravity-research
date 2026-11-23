# Unprojected Initial Constraint Result

October4,2026. Classification: physical-state constraint audit and
implementation, not certified novelty or new physics. The full independent
bulk reconstruction goal remains ACTIVE and incomplete.

## What Changed

The [completed internal analytic review](holographic_bulk_unprojected_cut_review_20261004.md)
derives the actual all-angular-mode source before any projection. For
the canonical minimally coupled scalar and Q=:O^2:/sqrt2,

```text
sum_ordered ca cb S_ab(ua,ub)=3 H_ab[R_PQ exp(-iEt+iell phi)]/(32pi),
i<[T_ab,Q_j]>=3 H_ab[q_A]/(16pi sqrt2),
H_ab[q]=nabla_a nabla_b q-g_ab q, (Box-3)q=0.
```

The first identity follows from coefficient extraction in a two-variable
generating function, not an extrapolation from total spin zero. Six
finite physical-pair shells independently check all tensor components.
The original compact plane probe and causal sign are unchanged.

For the actual positive probe, Im B00>0. Orthogonality makes its initial
scalar function nonzero. On the initial hyperbolic plane,
H_nn=(Delta_Sigma-2)q. A regular, normalizable nonzero q cannot solve
(Delta_Sigma-2)q=0, by integration by parts. Consequently the actual
Hamiltonian constraint source is nonzero, with support in the original
right wedge. This analytic argument does not depend on a numerical mode
cutoff, and using one coefficient to prove nonvanishing is not replacing
the field by its angular average.

Every distributionally convergent sum of genuinely homogeneous vacuum
Einstein modes instead has zero initial constraints. Probe-dependent
coefficients cannot change that. Thus such a fold by itself cannot also
be the full mixed metric response satisfying the sourced Einstein Ward
identity. The argument uses initial spatial data and extrinsic curvature,
not an arbitrarily chosen second-time-derivative extension.

## Necessary Completion

An explicit particular response and proper asymptotic gauge map are

```text
R_part/G=kappa H[q], kappa=3/sqrt2,
V/G=-kappa grad(q)/2,
R_conf=R_part+Lie_V g=-G kappa q g.
```

With global A=1+r^2 and N=sqrt(A), this supplies
s_ij=-G kappa q gamma_ij and k_ij=-G kappa q_t gamma_ij/(2N).
Their initial constraints are exactly8piG tau_nn and8piG tau_ni.
The direct ADM expressions use q and its first time derivative only;
independent scalar-shell checks verify their agreement with H_tmu/2.

These are particular matrix-element data, not a unique all-angle metric
operator or the paper's full gauge-fixed kernel. No new propagating
graviton is introduced. Adding this representative to an already complete
covariant inverse would risk double counting. Proper asymptotic gauge
behavior does not discard internal-surface charges.

## Numerical Evidence and Failures

The full unprojected spectral comparison is **NOT qualified**. Both
frozen reports preserve failures at unchanged thresholds:

| Report | Result |
| --- | --- |
| [Spectral v1](../data/derived/holographic-bulk-unprojected-cut-v1/report.json) |7/10gates; field, mode and FFT refinement fail at1024shells |
| [Spectral v2](../data/derived/holographic-bulk-unprojected-cut-v2/report.json) |8/11gates; same three gates fail at4096shells |
| [Compact Ward v1](../data/derived/holographic-bulk-unprojected-ward-v1/report.json) |4/6gates;64-point current and64to96 refinement fail |
| [Compact Ward v2](../data/derived/holographic-bulk-unprojected-ward-v2/report.json) |6/6gates;192to256 and source512to768 separately converge |

V2 uses a support-restricted long-double chiral Bluestein transform,
independently tested against direct discrete sums and plane moments.
There is no source modification, angular average or fitted factor.
At the first two original-fold points the tensor errors are8.90e-11
and3.52e-8, with accepted separate refinements. At the third the tensor
error remains7.56e-4; at global(5,2) it is1.2165e-2. The exact prearrival
zero has a1.05e-8 numerical residual against the required1e-8.
Low moments agree, but that does not qualify all differentiated fields.
No further large spectral precision run is the next scientific priority.

The compact Ward test takes zeta=f n on rho in[1.91,1.99],Y in[.46,.54],
with the fixed smooth unit-peak product bump f. It compares a directly
derived EH current for R_conf with integral f tau_nn dSigma. The current
uses q and first spatial derivatives; the stress side uses the independent
exact plane Hessian and tensor coordinate map. All patch edge charges
vanish by compact support, not by a claim about physical QES endpoints.
The96-point first report gives0.008464326921237242 versus
0.008464327123467723, relative2.3893e-8, but its coarser refinement fails.
The [separate refined protocol](holographic_bulk_unprojected_ward_refined_protocol_20261004.md)
retains every threshold and source. The final256/source768 calculation
gives direct0.008464327123465364 and stress0.008464327123467738,
relative2.806e-13. Separate quadrature refinement is at most6.415e-13;
source refinement is at most3.564e-14. Six gates pass. The homogeneous-only
zero prediction differs from this nonzero pairing, as required by the
independent analytic constraint argument. The vacuum-only negative control
records that analytic zero prediction; it is not a separately evaluated
graviton-kernel sum. This is not an entropy value.

The full bulk regression run has389tests in153.973s:388pass and exactly
one retained coarse Ward64-point failure. The preceding384-test run
before the Ward files passed completely in129.761s. The resolved Ward
tests and the explicit coarse-failure reproduction pass separately.
All four reports have completed full deterministic replays, with the
three failed reports' gates preserved. The refined Ward replay passes.
27 unique provenance inputs and the new/current restart links were checked.
The completed analytic review was read and its agent closed. All parent
compute sessions are terminal. The full goal remains ACTIVE.

## Claim Ceiling

The conditional homogeneous-only identification is excluded under the
review's weak sourced-Einstein and mode-domain assumptions. Appendix E
does include an interaction contribution; the claim is not that it forgot
interactions altogether. A constraint/contact sector, changed gauge-fixed
mode domain or explicit endpoint term may complete the expression.
That specific sector has not yet been located in the physical kernel.

No selected-diagram value or zero, complete original contour, full
order-G entropy, affine state map, publication priority or unification
claim follows. The review is an independent AI challenge, not external
peer review. Continue with the [kernel constraint task](holographic_bulk_kernel_constraint_next_20261004.md).

## Reproduction

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_unprojected_cut.py --verify --workers 28
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_unprojected_cut_refined.py --verify --workers 28
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_unprojected_ward.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_unprojected_ward_refined.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

The first three report commands intentionally exit1 AFTER successful
full replay because their preserved numerical gates fail. The original
Ward64-point unit-test assertion also still fails; its file remains frozen
to preserve exact provenance. The refined tests explicitly reproduce that
coarse failure and test the resolved calculation separately. Do not report
the undifferentiated full suite as all passing.

SHA-256:

```text
spectral v1 3c97831e502fa161e85cd908ce2c0c0ce3435dbcb86560956f022b006bb5e451
spectral v2 15c91c927ced7d049d881ac7fe8c79c8dade01ca327103dfecae657e28963e62
Ward v1 02bc42de421da9f5cfe2e1615f8b882bcaca65c61498b881eb862bee8290e520
Ward v2 4eb16a686530170c6d94cb0b879f8366c1b8f574ba9cf3e43f80164c0e790f9c
review cfefeda2739fde5b0df482befadfa96f2c807c3f291155a9974e053294bd5fe0
```

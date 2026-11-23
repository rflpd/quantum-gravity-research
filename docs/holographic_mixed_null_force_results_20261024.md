# Mixed-source null-force results and decision

2026-10-24. The actual affine vacuum/one-particle wavepacket now has a
calculated canonical leading matter surface force. Two different bulk
routes agree: the boundary-source null flux and the global-mode spatial
modular-energy derivative. This is a new verified INPUT to our unfinished
reconstruction, not evidence for new physics or a complete order-G entropy.

The prospective [argument](holographic_mixed_null_force_argument_20261024.md),
[protocol](holographic_mixed_null_force_protocol_20261024.md), and
[script](../scripts/holographic_mixed_null_force.py) are frozen by the run's
input hashes. The literature/domain review is
[here](holographic_mixed_null_shape_literature_review_20261024.md).
The completed [independent analytical model review](holographic_mixed_null_force_review_20261024.md)
confirms the normalization, signs, direct global-stress radius identity,
and mixed surface-ledger factors. It requires the physical free-wedge
identification explicitly and limits spatial formula(4) to alpha<pi/2,
which covers every case here. It did not rerun the numerics or establish
external peer review, originality, or the abstract entropy-domain gate.
The reviewer is now closed; no worker or review remains live in this batch.

## Run and numerical evidence

The main run used 32 worker processes, with all six numerical-library
thread settings equal to one. It completed in 4.1686 seconds, terminal
exit0 (session79556). There were 84 local cases, 8 transverse integrals,
8 spatial integrals, six local primary controls, and primary spatial
controls. All 19 prescribed report gates passed. A separate scalar
replay completed exit0 with all five replay gates passing. No additional
refinements were run for more digits.

Environment: Python3.12.3, NumPy1.26.4, SciPy1.11.4,
Linux6.8.0-147-generic x86_64/glibc2.39. Reproduce in a NEW output directory:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_null_force.py --workers 32 --out data/derived/holographic-mixed-null-force-independent
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_null_force.py --out data/derived/holographic-mixed-null-force-independent --replay
```

The values below use alpha=pi/4, Delta=3/2, unit AdS radius and probability
derivative at p=0. The force is the coefficient per unit proper length
and per coordinate normal displacement in the fixed null frame.

| Source gap T | Canonical force at Y=0 | Improved force alone | Required cut term | d_alpha K_bulk, spatial |
| --- | ---: | ---: | ---: | ---: |
| 1 | -0.255552968917 | -0.168600066518 | -0.086952902399 | 1.199528461285 |
| 2 | -0.247691672245 | -0.154768399173 | -0.092923273072 | 1.108312620346 |
| 3 | -0.246508127177 | -0.152868160204 | -0.093639966973 | 1.096253860504 |
| 4 | -0.246345797378 | -0.152610654466 | -0.093735142912 | 1.094626977969 |
| Primary control | -0.246320343560 | -0.152570343560 | -0.093750000000 | 1.094372451722 |

The independent null-flux radius derivative agrees with the spatial
derivative within relative2.4647e-11 across the four finite-T preparations.
The finest boundary-source wavefunction agrees with the independent
global-mode wavefunction within2.3393e-11, and its null derivative within
4.3468e-11. These compare the actual source, not a rescaled primary.

The largest joint local-source grid change was1.0254e-7; the extra T1
source refinement changed the answer by at most9.9229e-10. The T1 horizon
refinement changed it by8.055e-16. Spatial and transverse quadrature
changes were respectively at most5.554e-16 and4.254e-15. The independent
central finite difference at delta alpha=5e-4 agreed with the analytic
spatial derivative within1.4296e-7. Mode16/24 and reflection differences
rounded to zero; this is numerical evidence, not an exact truncation proof.
The positive Euclidean gap supplies the separate analytic mode decay.

The primary spatial modular energy is0.2858543250434721, matching
3pi(1-cos(alpha))^2/[4sin(alpha)]. Its derivative matches the independent
closed expression to2.029e-16. Bulk matter modular energy must not be
confused with boundary modular energy, which is a different observable.

## The scalar contact is quantitatively necessary

Improved stress was integrated directly using the second derivative of
F=2|v|^2. Adding the independently evaluated cut contribution restores
canonical flux to relative1.088e-15 on the finest grids. Omitting it
changes the central force by34.03% at T1 and38.05% at T4. The primary
omission is38.06%, not the older PURE-pair source's two-thirds omission.
This prevents transferring the old one-third ratio into the mixed ledger.

Canonical vacuum-subtracted null stress is2|v'|^2>=0. Its half-line flux
is nonzero. A pure-state vacuum-annihilation argument cannot be transferred
to this raw mixed-state flux. This statement does not rule out identities
for optimized cocycle quantities with their separate domain assumptions.

## What is and is not proved about entropy shape

The canonical vacuum modular-shape formula and the smooth one-particle
Wick tangent provide the sequential shape derivative of the first-law
coefficient. Its extension to the reversed shape/state order is stated
precisely in argument(8): constant-wedge relative-entropy convexity plus a
common larger-wedge BKM bound yields an O(p^2|h|) bound for the relative
entropy shape difference, including signed compact profiles by nesting.
It bounds directional limsup/liminf and does not assert ordinary shape
differentiability at every nonzero p.

The enclosing interval alpha_big=.82, cut range|c|<=.01 satisfies the
geometric containment margin0.01204969147 and the preparation-gap margin
0.02748595266. The conservative BKM majorant is B_big=7.4191347977e12.
This finite but very loose bound is for a limit argument, not a practical
finite-p entropy error estimate. It inherits the earlier physical
common-GFF/free-wedge identification; it does not establish a new
gravitational subregion algebra or apply to arbitrary unrelated regulators.

To make the identification premise operational: either identify the
enclosing bulk wedge's vacuum, prepared functional and modular representation
with the thermal GFF diamond used in the bound; establish a state-preserving
channel giving D_bulk<=D_GFF; or construct the same half-circle L2 vector
and its physical L1 functional directly in the bulk wedge. Matching the
global stress or mode two-point function alone does not prove this premise.
The separate review also supplies uniform bounds
|partial_lambda^j v_T|<=C_j(cosh(Y)+lambda)^(-D-j), proving convergence
of the force and its radius moment to the primary under the positive-gap
limit. This is stronger than relying on small trace distance alone.

The prior model review establishes the geometric half-sided modular
inclusion but leaves the abstract mixed-state representative/domain gate
open. The separate regular free-field QNEC route is available under its
canonical continuum null-quantization assumptions, using reflection
doubling of constant Dirichlet wedges. Numerical agreement does not prove
either theorem's hypotheses. Moving metric, arbitrary entropy cut terms,
and simultaneous order-G limits remain outside this free calculation.

## Replay and preservation

The saved output is
[report.json](../data/derived/holographic-mixed-null-force-v1/report.json)
and [replay.json](../data/derived/holographic-mixed-null-force-v1/replay.json).
There are103 files totaling2,313,612 bytes. Source coordinates and weights,
normalizations, complex horizon jets, local stresses, flux weights and
spatial/transverse summands are retained. The scalar replay's maximum
source-sum discrepancy is2.2196e-16; its local flux discrepancy is9.514e-16
and integrated-sum discrepancy2.029e-16. Every saved array hash and all
frozen inputs pass verification. Agreement is not a certified numerical
error enclosure or an independent experimental observation.

SHA256:

```
report: 2d4b801a57dd84d60727629501f4ac6bbd7e50fe9de83034dca4aa102c0625c8
replay: f046d28812eac1c97a343fcfaba3ebe55057e49d3e6a56f6fe683ae978b0b1f8
```

The existing dense672 progress and manifest were rehashed, unchanged:

```
progress-0672: 0400b305de307babdd10a6bcfe31285aadf28f34671f638a45e0d53643ce4e0c
manifest: e87baf0e8d9110bfdeed39b7b52541683746ecc0c1c6bd6ad84000e5528c140b
```

This checked those two metadata artifacts; the present turn did not replay
all672 old fields. No dense production or source80/96 job was launched.

## Next physical calculation

The [mixed order-G surface ledger](holographic_mixed_surface_orderG_20261024.md)
identifies the next missing input: the SAME state's leading metric force.
The previously reviewed geometric Jacobi operator J=1-partial_Y^2 can be
reused, but the pure-source metric cannot. The mixed QES equation contains
both fhat_a and4s_a; the matter force alone cannot yield the physical
displacement or stationary shape correction. The finite-T mode state has
time-dependent radial cross terms, even though its t0 slice is symmetric.

Derive that metric from the constraints and verify it before evaluating
the combined surface functional. The interacting four-endpoint exchange,
missing fixed-X matter/reference and counterterms, and selected published
PURE-source volume/surface reproduction remain separate open requirements.
Neither this successful input calculation nor the broader strategy
milestone completes the persistent bulk-reconstruction objective.

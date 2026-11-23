# Structural Hessian zeros: results

## Outcome

The retained heavy-field curvature kernel admits a structural mask with
175 allowed and 386 forbidden upper-triangle pairs in its 33-coordinate
local quotient Hessian. This reduces scheduled entries by 68.81 percent,
or a count factor of 3.21. It is not a measured wall-clock speedup: entry
costs differ, and the previously computed zero entries may be cheaper.
All 175 allowed entries must remain, including those numerically zero at
the old benchmark. No physical discovery or observable correction follows.

## Why the exclusions apply

Write the primitive jet dependence schematically as

```
low = (g, a1), medium = (g1, a2), high = (g2, a3)
R = C(g) g2 + C(g) g1 g1
D = a2 + C(g) g1 a1
H = a3 + C(g) g1 a2 + C(g) g2 a1 + C(g) g1 g1 a1
K = C(low) high + C(low) medium medium
```

Here each C denotes a tensor coefficient, not necessarily the same one.
The frame and all-field matrix functions depend only on low variables.
The retained action is linear in R and H and quadratic in D. The primitive
ansatz and quotient lift are linear in profile jets. A high-only variation
paired with one lacking low dependence therefore has zero second derivative.
The 33 slots consist of nine low, twelve medium and twelve high directions;
lower classes may affect higher primitive jets as well. Degree alone excludes
222 pairs.

On the static purely magnetic background, time reflection is also a symmetry.
The slot sign is (-1)^(nt+1) for h0,p0 and (-1)^nt for h1,p1,G.
Scalar contractions in this kernel contain no parity-odd epsilon insertion.
Opposite signs cannot pair at the invariant zero-perturbation point. The
quotient map respects these signs. Combining the rules excludes 386 pairs.

This is an analytic structural argument with numerical checks, not a formal
machine proof. It does not justify the mask on generic finite perturbations,
electric or time-dependent backgrounds, or extensions such as R^2 or H^2.
Nor does the local quotient remove global differential compatibility or
gravitational constraints.

## Evidence

Frozen contract: `docs/allfield_structural_sparsity_contract_20260924.md`.
Runner: `scripts/allfield_structural_sparsity.py`.
Receipt: `data/derived/allfield-structural-sparsity-v1/checks.json`.

- All 386 forbidden pairs vanish exactly in the saved decimal values in
  each of the three independently located node matrices (theta=1 and the
  two angular quadrature nodes), at proper time 0.7.
- Four representative exclusion categories were checked afresh at proper
  times 0.02 and 12, at theta=1: medium-high, high-high, reflection-only,
  and both rules. All evaluated to numerical zero. Nonzero electric diagonal
  controls at both times resolve the normalization.
- Two finite six-field fixture reflections preserve the kernel to relative
  errors 2.24e-44 and 4.71e-48 or better, compared with saved baseline values.
- Twelve jobs, twelve single-native-thread workers, 60-digit arithmetic,
  internal u quadrature order 12; elapsed 11.351 seconds. This is not a
  quadrature-convergence or proper-time-tail certificate.

Nine focused tests passed using:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_structural_sparsity tests.test_allfield_angular_hessian tests.test_allfield_rank_changing_interchange
```

The three new tests check slot counts and quotient parity, every component
of g,g1,g2,a1,a2,a3 under tensor-index time reflection on both finite fixtures,
receipt hashes and complete task coverage, decision replay, a deliberately
corrupted forbidden entry, and failure when a normalization control is zero.
Tensor checks use 60 digits and absolute tolerance 1e-40. Receipt replay is
not an independent rerun of all matrix entries. No complete project test suite
was run. Existing frozen files were not changed.

## Next gate

Before a full proper-time matrix grid, run a bounded directional integration
pilot. Use the same two angular nodes and original 52-slot probes, compare
proper-time quadrature refinements, small-time weak-invariant limits, internal
u-order refinement, and large-time truncation sensitivity. Keep numerical
tail evidence distinct from a rigorous error bound. Only then select a matrix
grid and use this derived mask to reconstruct the full symmetric matrix.

Still missing: completed proper-time integration, radial dependence,
derivative-free loop accounting, induced background correction, constraint
and order reduction, continuation, physical normalization and conserved flux,
EFT remainder, observational discriminator and novelty checks. Production
remains NO-GO. No source data downloaded; derived results only. The prior
scientific download ledger remains 4,375,978,153 bytes. Disk check: 120 GiB
available, above the 100 GiB reserve. No running job remains from this batch.

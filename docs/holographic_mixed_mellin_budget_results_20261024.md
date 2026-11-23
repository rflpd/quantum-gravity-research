# Reviewed source-uniform Mellin and modular-tail budget

2026-10-24. The finite-source formal tree benchmark now has evaluated,
source-uniform bounds for exchange-pole truncation, frequency mesh,
frequency window and omitted modular time. A candidate in the prospective
grid has a combined covered bound of6.04510e-9. This is NOT a complete
numerical entropy error bar: the exact remaining source/compact-modular
integrations have not been evaluated or bounded numerically, and roundoff
and special-function/input errors remain excluded. No new F1 or Q1 was
computed. The independent full bulk reconstruction remains unfinished.

## Derivation and independent scrutiny

- [Argument](holographic_mixed_mellin_budget_argument_20261024.md) and
  [prospective protocol](holographic_mixed_mellin_budget_protocol_20261024.md)
  fix the tilted Gamma moments, reduced amplitude, crossed powers,
  shifted-contour Poisson estimate and discrete lattice-tail estimate.
- [Domain review](holographic_mixed_domain_budget_review_20261024.md)
  independently verifies the exact source disk and improves the guaranteed
  phase gap from.2629731286 to1.193385758140043. It supplies explicit source,
  intrapair, compact-domain and complete modular-tail constants, retaining
  the leading poles and exact normalization. Its24interval inequalities
  concern elementary constants only.
- [Mellin review](holographic_mixed_mellin_budget_review_20261024.md)
  accepts the pole/mesh/window proof and the normalized-source consequence.
  It gives exact controls K=(24/g^5+36/g^3)/pi and the quarter-contour
  pole prefactor27/[64(N-1)^4 g^5], g=sin(eta/4). It also identifies two
  invalid alternatives: raw-residue truncation with an unfixed linear term,
  and multiplying a stripped mesh coefficient by only the central spatial
  factor. The actual implementation does neither.
- [Combined protocol](holographic_mixed_combined_budget_protocol_20261024.md)
  applies the source extrema separately on every shifted contour and uses
  the exact positive bilocal normalization. It was written before this
  combined budget was evaluated. Both reviewers are model agents, not
  independent human peer reviewers; both have been closed.

The reviewed object is the reduced coefficient of physical G in the fixed
physical-D=3/2 minimal real-scalar model, with exact regular constant and
zero independent finite quartic. Only the reduced spectral S is truncated;
the three explicit pinch corrections remain part of the exact target.

## Evaluated constants and decisions

At alpha=pi/4,T>=1, using the worst support at T=1,

```
eta_* = 1.19338575814004324672471115695560892248...
K(1/4,1/4,eta_*) = 3932.71377268228701809288055410179087...
```

The reviewed complete modular-tail bound evaluates to:

| Modular cutoff L | Absolute omitted formal-tree coefficient bound |
| --- | ---: |
| 1 | .049467263324 |
| 2 | 1.7219962864e-7 |
| 3 | 6.0051896227e-13 |
| 4 | 2.0942152127e-18 |

These include the three residues. They bound the ideal normalized source
integral uniformly for T>=1, not merely the six pilot configurations.
Their final mpmath evaluations are60/90digit calculations, not outward
interval enclosures of K or of the complete bound.

The108predeclared frequency grids were evaluated by formula only, then
combined with four modular cutoffs to give432resource candidates. Selection
uses the protocol's smallest lattice, then smallest L, then pole count.

| Partial target | Selected N,h,frequency cutoff,L | Covered bound | One complex128 square matrix |
| --- | --- | ---: | ---: |
| 1e-6 | 2048,.04,160,2 | 5.8324976051e-7 | 1,024,256,016bytes |
| 1e-8 | 4096,.03,160,3 | 6.0450993670e-9 | 1,821,240,976bytes |
| 1e-10 | No candidate in the predeclared set | — | — |

No candidate matrix was allocated. For the1e-8choice, the components are
pole6.0035169664e-9, mesh1.0980342882e-12, window3.9883847381e-11 and
modular tail6.0051896227e-13. It retains113,827,561frequency pairs. The
existing implementation already uses only87,396,352spectral terms on
distinct frequency sums; do not describe it as evaluating every pole
independently at every matrix entry. Several square temporaries/cached
kernels would coexist. Available host memory at the resource check was
about60.7million KiB, but multiplying this allocation across32workers
without a memory plan is unjustified.

The parent report's `bounds_per_unit_spatial_factor` table strips ALL
shifted spatial envelopes. It is a coefficient table, not an entropy
bound or the pointwise bound divided by its central spatial factor.
Only the subsequently weighted combined.json choices above are used
for the source-integrated resource decision. Failure at1e-10 says only
that this finite grid set and these conservative bounds do not qualify;
it is not a physical obstruction or measured numerical error.

**Decision:** the geometry and explicit error constants do not prevent a
bounded finite-source tree benchmark. Do not launch the naive square-matrix
four-leg production calculation. Next qualify the
[phase-balanced convolution](holographic_mixed_mellin_convolution_next_20261024.md)
against the existing direct finite sums, then establish a deterministic
source/compact-modular quadrature or compression criterion. The convolution
is an algebraic proposal with O(n) workspace and O(n log n) contractions;
it has not been implemented, timed, independently reviewed or qualified.
It does not itself compress four source labels or control cancellation.

## Execution and reproducibility

New scripts, leaving all previous scientific code/outputs unchanged:

- `scripts/holographic_mixed_mellin_budget.py`:20direct Gamma moment
  checks with20workers,2.22s;5gates pass. Maximum relative discrepancy
  2.842e-61. Euler envelope, phase split, real limit and invalid domains
  checked. Even moment tests alone cannot check the sign of a tilt;
  that sign is derived explicitly and independently audited in the review.
- Its formula budget build:108grids plus18retained pilot-array cases,
  .881s;5gates pass. Maximum60/90digit relative change1.492e-59. All
  original pilot inputs/array hashes match; saved base/refined differences
  are consistent with the covered bounds. No F1 recomputation occurred.
- `scripts/holographic_mixed_combined_budget.py`:432combinations,1.303s;
 5gates pass; maximum60/90digit change1.658e-59.
- `scripts/holographic_mixed_budget_replay.py`:independent quarter-contour
  closed forms, direct source monomials, modular weight integration,
  all432component sums and input hashes;5gates pass. Maximum algebraic
  comparison7.021e-55 reflects55digit saved decimal strings. This does
  not duplicate the unreviewed combined script's log-envelope calculation.

The first-run commands are:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_mellin_budget.py --checks-only --workers 20
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_mellin_budget.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 python3 scripts/holographic_mixed_combined_budget.py
python3 scripts/holographic_mixed_budget_replay.py
```

Outputs refuse overwrite. To repeat checks without replacing retained
artifacts, import the build/check functions and compare their returned
values in memory, or reproduce in a separately copied workspace. Do not
delete successful or failed receipts to make a rerun pass. All owned
numerical sessions are terminal; no dense production was started.
The existing dense progress-0672 and manifest SHA256 were rechecked and
match0400b305de307babdd10a6bcfe31285aadf28f34671f638a45e0d53643ce4e0c
and e87baf0e8d9110bfdeed39b7b52541683746ecc0c1c6bd6ad84000e5528c140b.
This verifies those two receipts, not a new rehash of every retained field.

Four retained JSON artifacts total682111bytes in
`data/derived/holographic-mixed-mellin-budget-v1`:

```
checks.json
  5e459c58bd5eb959b6f6800ff36969f9f26027d3fb32e270e3b696235ff7f257
report.json
  9bfce7a0f79a987e9f3f3c0af416ef2000f64d6a736a36089a2b56719feaec11
combined.json
  8f8a520fb5b0bd2b789027364737b8b6d3271f9bbae4c27f0cf473856293563b
replay.json
  b171ff49a16ac4dec273f2117d3dffcb6977b62b7e7a64dcd997697673408d65
```

## Scientific scope and full-goal audit

The combined inequality compares the exact formal tree source integral
with the EXACT source and compact-modular integration of the finite-Mellin
expression. The latter integral has not been computed. Errors from those
remaining integrations, norm approximation, source-coordinate/log/branch
evaluation, Gamma evaluation, spectral/FFT/floating sums and explicit
residue evaluation are not bounded. Source-domain constants alone do not
turn finite-G difference quotients into a dominated family.

This turn establishes a previously missing numerical-budget prerequisite.
The preceding goal-control assistance did not advance the scientific
calculation; it was not a research blocker. No novelty or empirical claim
follows from this turn. The goal remains active and incomplete: the
physical common interacting bulk state/algebra/operator, full same-order
regulator/gauge/counterterm/gravitational ledger, actual published pure-source
selected volume AND surface term, challenged matter extension and independent
unfitted bulk sum are still absent. This boundary prerequisite must not
replace those explicit completion requirements.

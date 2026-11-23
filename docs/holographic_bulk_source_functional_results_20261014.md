# Source Derivatives and a Resolved Weak Consistency Check

## Fixed-flat derivatives

Implemented W_J=-diag(H chi C_fp chi H)/sqrt(2), and
W_chi=-sqrt(2)diag(C_fp chi H J H), for the same finite heat and radial
comparator as the trace field. Reduced W_J uses the discrete transverse
sum L^-1 sum_k exp(-ell^2 k^2) C(k,q_y), with no extra cap factor.
The ket Wchi field is built from actual source quadrature; the candidate
vector force is (W_J grad J+W_chi grad chi)/2 per cap, then reflected with
the y component reversed. Do not double both-cap data again.

Saved fields/report: `data/derived/holographic-bulk-source-functional-v1/`.
Report SHA256 `6950a69d64c21060bec8993c9924e753349e2d946f7890cc6b940408abcdddfa`.
Configuration source12,size257,length10,ell=.16,epsilon=.005.
Ket W=2.314231421986862; source Euler contraction2.3142314219868623.
Euler discrepancy2.22e-16, integrated force/L1=1.43e-17. The latter is
symmetry-controlled and NOT an independent local Ward check.
Three derivative tests pass: analytic mask gradient, reduced W_J versus
direct point contraction, and Wchi versus finite mask-action variation.

## Failed mixed-representation check

Use v_y=y exp[-y^2/(2*.5^2)], v_x=0, which crosses the mask transition.
Compare 2 int v.force to direct fixed-metric source/mask pullback:
J_e(x,y)=J(x,y+e v_y), chi_e(y)=chi(y+e v_y), using original source
quadrature and both caps. At source12/grid257:

    force pairing = .3462289819656196
    finite difference(step1e-5) = .3485977638550963
    finite difference(step2e-5) = .3485977637440740
    relative discrepancy = .0068416626

This FAILS the1e-3 target. Report kept unchanged at
`data/derived/holographic-bulk-source-ward-pairing-v1/report.json`, SHA256
`6debeb503f99ca4c7cdd11124273077a197b837d92466f8a1990a6bcb0f77da8`.
No tensor was promoted. The Gaussian vector is rapidly decaying, not
compactly supported; an exact boundary-domain claim still needs compact
probes or a boundary remainder estimate.

Diagnosis separated the source term and mask term. Atgrid257, original
source12 gives source term .3503875798 versus Cartesian .3480187980;
source32 gives .3479898682. Increasing grid257->513 moves the mask term
from -.0018020466 to -.0026515414. Thus both differentiated-source
quadrature and mask-gradient sampling needed refinement. Prior smooth
Weyl pairings did not establish accuracy for this derivative-sensitive force.

## Underflow and stable refinement

Source48 exposed J'/J=0/0 near the bump endpoints, where J underflows.
The first refinement report contains NaNs and failed gates; preserve it
as failed historical evidence, not portable strict JSON or usable numerical
data for those entries. Path:
`data/derived/holographic-bulk-source-ward-refinement-v1/report.json`.

A separate supplement evaluates grad log J analytically INSIDE support,
then multiplies original quadrature weights. It retains the frozen
Cartesian/mask calculations, replaces only the unstable quotient, and
records `old_ratio_finite`. A test checks finite scores where J underflows
and agreement with J'/J where the quotient is numerically safe. New report
serialization rejects NaNs. No failed report or input was overwritten.

Final source48/grid1537 weak-probe values:

    source quadrature = .3479834635826531
    Cartesian source = .34798346304400585
    mask = -.0026151188029189146
    quadrature total = .34536834477973416
    Cartesian total = .3453683442410869

Total mismatch1.55963e-9 relative. Grid1025->1537 changes source by
1.035e-7 and mask by3.17927e-4; source32->48 at1537 changes source by
1.293e-6 and mask by7.917e-8. All component and mixed-representation1e-3
gates pass. This is agreement and refinement for ONE weak probe, not
a certified continuum error or local Ward identity.

Stable report: `data/derived/holographic-bulk-source-ward-stable-v1/report.json`,
SHA256 `b6c369ed4e33695bf1209b70873d35360a076ddbccab11277286266a7d97d06e`.
Intermediate separated terms are preserved in the diagnostic-v1 report.
The old source12/grid257 force field remains inadequate for promotion;
the high-resolution reduced check does not replace that stored field.

## Physical and numerical qualifications

Internal reviewer Ampere confirmed factors, Parseval measure, reflection,
source-gradient derivation and the need for a mixed-representation test.
They independently identified the coarse-mask and mismatched source-grid
risks before diagnosis, and endorsed analytic log-derivative stabilization.
This is internal agent review, not external validation.

Tangential boundary diffeomorphisms extended z-independently preserve the
FG collar and commute with scalar radial weights. Conditional Ward use
still requires transporting state, operator domain, boundary conditions
and subtractions consistently. Compact radial support is covered locally;
uncut exponential support needs an admissible extension or controlled tail.

For the candidate curvature reference, with constant c_R and no boundary
terms, B_ref=c_R/sqrt(2)(partial_i partial_j-delta_ij Delta)F,
F=sum_bothcaps w f_b^2. Its divergence vanishes and its trace matches
the stored curvature alternative. This does not select a physical scheme.

The FFT mask has unequal endpoint values, so analytic mask_gradient omits
the periodic-boundary delta contribution. Restrict probes to interior
support or bound its contribution before claiming exact torus covariance.
Even grid sizes also have an off-grid Nyquist problem with real profiles.
Production is odd-grid only. Frozen original API still accepts even sizes;
new diagnostic rejects them. No even-grid result is approved.

## Reproduction and next gate

Four tests pass (three source functional, one log-score); all owned
sessions61339,88483,38315,30405 terminal. Session38315 intentionally exits
failure and is retained. Reviewer closed. No full numerical replay claimed.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_source_functional_derivatives.py tests/test_holographic_bulk_source_score.py

Production drivers are exclusive-write; use fresh destinations for replay,
not overwrites. Next use several compact interior vector probes, including
x-dependent probes, check weak-force convergence at matching trace/force
resolution, and handle source/cap/reference/embedding transformations
consistently. Only then promote a resolved nonzero-mode tensor; solving
algebraic trace/divergence equations is not an independent Ward test.
Zero/infrared domain, full bulk solve and entropy/state/modular/matter gates
remain open. Previous/current turns progress; full objective ACTIVE.

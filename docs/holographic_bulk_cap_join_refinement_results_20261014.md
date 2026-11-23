# Cutoff refinement rejects the coarse join-response coefficient

## Decision

The exact reduced solver reproduces the earlier3D finite-cutoff result,
but the radial, x and y refinement gates FAIL. No coefficient from this
sweep is accepted as a continuum response. Source quadrature convergence
does not repair the discretization failure. The earlier finite Schur
identity and action checks remain valid for their stated finite grid.

Previous goal turn made progress on a nonuniform induced-metric response.
This turn changes the next action by showing where that response is not
resolved. The full research objective remains ACTIVE, not completed or
replaced by this finite-box calculation.

## Exact acceleration

The metric probe v(z,y) is independent of x. The Dirichlet finite-difference
x Laplacian is diagonalized by the orthonormal discrete sine basis, with
eigenvalues lambda_j=4*sin(pi*j/(2*(nx+1)))^2/hx^2. For each mode,

    H_j=H_zy+lambda_j*I,
    delta H_j=delta H_zy-lambda_j*v/2.

The implementation reuses operator_grid(nz,1,ny), removes its old x
eigenvalue from H and its -lambda_old*v/2 contribution from delta H,
then inserts the desired eigenvalue. The source cell-integral x profiles
are transformed by the same orthogonal sine matrix. Since G and G*deltaH*G
are exactly block diagonal, only the diagonal x blocks of the source enter
these traces. This would not be valid for a general x-dependent probe.
The observation factor remains2*pi/(hz^3*hx*hy) in the source quadratic
matrix; no real-mode or ket/bra normalization is changed.

At the original grid(3,5,79), this reduction agrees with the full3D
derivative within4.0e-15 relative error, and independently reproduces its
raw covariance trace. The dedicated test checks both quantities.

## Failed convergence evidence

The physical box and probe remain fixed throughout. Configurations below
use source order24 unless stated otherwise:

    nz  nx   ny       raw Tr(SG)       metric derivative of Tr(SG)
     3   5   79        .29820863       -.0001984993549564
     7   5   79       1.03716076       -.0001650427643738
    15   5   79       2.94942599       -.0001206539670300
    31   5   79       7.23667415       -.0000861375379898
    31  11   79      10.64049502       -.0000679348634422
    31  23   79      13.18744377       -.0000575743532618
    31  23  159      13.29907112       -.0000619558071654
    63  23  159      30.81922755       -.0000247828239349

At(31,23,159), source order48 instead gives -.0000619557750785.
The predeclared relative changes, measured against the finer value in
each comparison, are radial149.995%, x17.995%, y7.072%, source.0000518%.
Anchor and source gates pass; all three1% discretization gates fail.
The raw values are not normalized energies or entropy coefficients.
No Richardson extrapolation, fitted subtraction or revised threshold was
used to convert this failure into a success.

## What the raw growth does and does not establish

For the Dirichlet scalar Green function near its conformal boundary,
at fixed tangential cutoff the first-plane expansion has the form

    G(h,h)/h^2=I/h-DN+O(h).

After the sqrt(2*pi) normal-operator normalization, this accounts for a
raw2*pi*Tr(S_boundary)/h contact. The expansion, not the numerical sweep
alone, identifies that contact. It does not establish divergence of the
metric derivative. In this probe v=O(z^2), the boundary metric, radial
normal and declared source are fixed. The leading contact coefficient
therefore has zero variation. It must not be subtracted from the derivative
as if its unvaried raw magnitude were a new response.

An O(h) error in the first-plane derivative is possible, but its rate has
not been established by this sweep. The large last radial change could
reflect a small limiting response approached through substantial boundary
errors. Its sign, limiting value and renormalized interpretation remain
unsettled. Fixed tangential and box errors also remain separate.

## Evidence and next calculation

Report: data/derived/holographic-bulk-cap-join-refinement-v1/report.json.
SHA256: 72655eec244f17a901114a2f2b5f3d57a833eabe07cf015a124be92b1f86d357.
Script/protocol/test have cap_join_refinement stems. The source parameters,
metric profile and original finite-cutoff report are unchanged.
Full replay with seven immediate input hashes reproduces the report;
it then intentionally exits1 because the scientific gates remain failed.
The anchor test passes. Production, replay and test jobs are terminal;
reviewer closed. No full-project suite pass is claimed.

Hooke (01a13a41-7e19-7d10-9066-91ffd1dd65a5) independently checked
the mode reduction, source factor, zero contact variation and interpretation
of the failure. The reviewer reran the anchor test and checked provenance,
not the nine-case sweep. Internal review only, not external validation.

The next proposed route is a continuum finite-box Dirichlet-to-Neumann
variation using harmonic extensions of the actual smoothed boundary
profiles, rather than first-plane normal differentiation. The metric
variation then pairs those extensions with the independently derived
scalar action. This requires checking its contact and endpoint convention;
it is not yet a computed result. Retain the failed grid sweep as a future
cross-check. Do not quote a physical gravitational response before that
boundary/operator limit and independent tangential refinements are resolved.
Full state selection, modular/QES surface term and entropy remain open.

Hooke's follow-up accepts the proposed relative variation with outward
bottom DN Lambda=-partial_z P: delta C_fp=-2*pi*delta Lambda, and

    <f,delta Lambda f>=integral [v/2*(psi_z^2+psi_y^2-psi_x^2)
                               -v_z*psi^2/(4*z)], psi=P f.

Use the fixed Dirichlet-Green finite-part convention, not an arbitrary
strong-operator product or new finite local counterterm. The physical f
has no extra sqrt(2*pi); that normalization is already in delta C_fp.
Finite-box Gaussian tails need special care: nonzero bottom data at a
side edge can have divergent UNWEIGHTED energy, no matter how small the
tail. The v=O(z^2) weighted variation can still be integrable. Its spectral
or compatible-source limit must be justified; do not claim the absolute
DN trace finite. Retain off-diagonal y-mode couplings from the metric bump.
The stable radial factor is exp(-E*z)*[1-exp(-2E*(Z-z))]/[1-exp(-2E*Z)],
with both differences evaluated by expm1. This defines the next test, not
a completed continuum result or an entropy subtraction.

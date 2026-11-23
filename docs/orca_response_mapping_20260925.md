# ORCA Response Mapping Qualification

Previous turn made progress: channel diagnostic and cited thesis acquired.
This batch derives the response/weight relation, tests an overlap operator,
and identifies the additional information required for a faithful energy shift.
No newphysics, model exclusion, or full replay claim.

## Source-Based Relation

Pinned Chau thesis Eqs5.4-5.6 (printed80-83) defines a dimensionless response
R=N_selected/N_generated, folded against an interaction rate including
cross-section, true-bin widths, exposure and reference mass. After grouping
reconstructed bins into index a, true energy/direction into i, and unresolved
inelasticity into y, the released flux-weighted representation has the form

    N_a = sum_i W_ai * F_i,
    W_ai = sum_y C_iy * R_aiy,
    C_iy = T*M_ref*2*pi*DeltaE_i*DeltaCos_i*DeltaY_y*(d_sigma/d_y)_iy.

Here F includes initial atmospheric fluxes and oscillation probabilities for
the specified final channel. This is a schematic relation following the
thesis conventions, NOT a byte-level derivation of the release-building code.
Its meaning matters: W carries interaction and exposure factors absent in R.
The release has no inelasticity coordinate or unweighted R/N_generated fields.

If R shifts via overlap S_ji, the corresponding shifted weights are

    W'_aj = sum_i,y C_jy * S_ji * R_aiy.

In general this is NOT sum_i S_ji W_ai. With only one known unresolved factor,
one could use W'_aj=sum_i S_ji*(C_j/C_i)*W_ai. With unresolved y-dependent
ratios, that simplification requires further factorization information.
This does not prove the released ORCA data are unusable: the collaboration
may define a suitable effective response, provide templates, or justify an
approximation. It does invalidate assuming that a generic W shift is an exact
replay of the thesis R shift without checking their relation.

## Executable Controls

`scripts/orca_response_shift_control.py` and
`tests/test_orca_response_shift.py` implement an explicit linear-energy
overlap convention (columns are source bins, rows destination bins).
Tests: identity, partial-bin overlap/edge leakage, covariance splitting,
invalid arguments. Together with existing flux tests,8tests passed.
`-W error` diagnostic exit0; artifact:
`data/derived/orca-response-shift-control-v1/report.json`.

A two-energy/two-subchannel constructed example has two underlying responses
that both give W=[1,0], but shifting their energy by2 gives W'=[0,2] and
[0,4/3]. Naively shifting W gives[0,1]. Coefficients are an algebraic example,
NOT measured cross-sections, ORCA response values, or a physical anomaly.

Variance control: splitting a source bin with variance9 into fractions1/3
and2/3 gives covariance[[1,2],[2,4]], not merely independent variances1and4.
For a linear transformation S of an independent weight estimator, covariance
is S*diag(v)*S^T. The effect on a full likelihood depends on the actual release
statistical construction. No new covariance was invented for the real data.

## Flux Convention Caution

Thesis Eqs7.16-7.21 say preserve each flavor/polarity flux integral over the
analysis range, but text uses E/theta while later polynomial integrals use
X=lnE,Y=cos(theta), without enough implementation detail here to settle all
Jacobians. Its spectral-index sign/series and skew parameter conventions
also differ from the later measurement. Later paper Eqs4.3-4.6 remain the
authoritative target; do not transplant older formulas wholesale.

## Next Evidence Needed

Inspect release-building code or official release documentation/slides for
W/WE construction and any prescription for energy-scale variation. Seek
cross-section/response templates or an explicitly validated marginal shift.
Resolve the flux integral from implementation or an independent published
benchmark, not by choosing whichever convention best matches the data.
No more overlap-counterexample grids: this bounded mathematical check is done.
No new-physics fit until the remaining baseline assumptions are qualified.
All jobs terminal; research goal remains active, not globally blocked.

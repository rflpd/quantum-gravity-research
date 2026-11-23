# Trace Refinement and Accepted Continuous Inverse Domain

## Amplitude evidence

Completed104 checkpointed radial slices using16 single-threaded workers.
All original reports and thresholds are unchanged. New relative changes
are componentwise over scalar, preparation and total trace contributions
at each of the three frozen exterior observations:

| Comparison | Maximum relative change | 1e-3 gate |
|---|---:|---|
| Source16 to24, grid257 | 1.89853e-5 | PASS |
| Spatial257 to385, box10 | 5.68505e-4 | PASS |
| Radial8 to12 per segment | 5.84980e-6 | PASS |
| Box10 to20.0389, aligned spacing | 1.80020e-3 | FAIL |
| Box20.0389 to30, aligned spacing | 1.79589e-4 | PASS |

Source8 to16 at grid257 changes by4.85311e-3, confirming the initial
source sampling was inadequate. Enlarged boxes share spacing10/257 and
identical interior nodes, so the box sequence does not change the cap
sampling. The smallest box remains rejected. The driver deliberately
returns exit1 because that failed comparison is retained; it does not
erase the failure after a later box pair passes.

At box30/source16/grid771/radial8, the lambda-stripped psi_extra/G values
are approximately:

| Observation(z,x,y) | Extra physical trace response |
|---|---:|
| (.6,0,0) | -2.15102385701e-4 |
| (.6,.3,.4) | -4.15288461495e-4 |
| (1,0,0) | -2.32131790242e-4 |

These are finite-regulator partial metric contributions, NOT entropy
coefficients. Refinements were varied separately, not jointly at the
finest source/grid/box. Consecutive box changes do not give a rigorous
infinite-volume error bound. Do not promote them to complete metric or
regulator-removal control.

## Independent mathematical challenge

Two independent agent reviews are saved locally; these are NOT external
physicist review or publication novelty assessment.

- holographic_bulk_trace_domain_independent_review_20261015.md accepts
  signs/normalization, scalar L2 inverse, and the explicit metric variation
  within the declared geodesic prescription and endpoint domain. It gives
  uniform multiplier estimates missing from a fixed-bandlimit argument.
- holographic_bulk_finite_regulator_tt_domain_review_20261015.md accepts
  the continuous fixed-regulator total source in L2, S in H2, the physical
  trace subtraction, and the complete-H3 TT inverse. Its independent curl
  identity proves L=-Box-2 >=1 on the Hilbert TT domain, not merely local
  uniqueness inferred from the tensor equation.

Both retain dependence on the chosen source prescription and reject
claims about unique finite counterterms, regulator removal, the primary
non-L2 limit, full entropy, or unperformed numerical tensor convolution.
Parent additionally checked the stated divergence/rough-Laplacian
commutator on a simple tracefree radial tensor with an in-memory symbolic
calculation; residual was exactly zero. This is a sanity check, not a
replacement for the review's general proof.

The TT review accepts a useful operator corollary in these same domains:

    P2 E[2 psi_metric g]=0,
    h=2(-pi G S+psi_extra)g +16pi G G2 Ttotal.

The complete TT kernel may project the total conserved stress directly;
there is no need to compute a nested Hessian convolution at every source
point merely to construct the TT remainder. The physical psi_extra is
STILL required at the observation point. This simplification cannot be
applied to the old non-L2 primary source or periodic numerical source.
Keep the complete kernel and its distributional contacts.

## Numerical domain issue and additional progress

The periodic scalar zero mode has P(z,0)=sqrt(2pi) above the collar.
The actual scalar stress then has a non-L2 radial tail per periodic cell.
The independent review points out its leading term cancels under trace
subtraction, but that does not make the periodic source a complete-H3
source. See holographic_bulk_periodic_scalar_ir_results_20261015.md.
The present compact extra-trace convolution does not sample that tail.

The next full tensor evaluation therefore needs nonperiodic scalar legs
outside the collar, not another unqualified extension of the FFT grid.
A derived position-space route is saved in
holographic_bulk_continuum_tail_next_20261015.md. Implement it while
preserving the actual compact normal weight, heat and cap prescription.
Then evaluate the complete TT kernel on the total source and add the
physical trace once. This is the next substantive metric task, not an
indefinite continuation of Ward/source probes.

Additional completed ingredients:

- Trace-only separable implementation agrees with the full tensor traces
  to8.371e-16 atsource8/grid129. One under-load timing was about2.3x faster;
  it was NOT silently substituted into the main refinement batch.
- Exterior E[2 psi_extra g]/G computed at baseline source16/grid257/box10.
  Scalar output agrees1.305e-16; tensor trace7.211e-15. These are provisional
  amplitudes without tensor-specific box refinement, not the full response.
- Seventeen focused tests pass. Original historical test failures and
  small-box failures remain recorded. No whole-suite pass is asserted.

## Provenance and restart

Main report: data/derived/holographic-bulk-trace-green-refinement-v1/report.json
SHA256 bd549dceb96ea4d05d8eead0d4341f8117ed6e2e151170b667118ad60a776ddb.
Trace review SHA256
ec9a1655b64b1143f4e21ce15bfe7e5a580a40f335d66b0a00fba84820f13056.
TT review including projection corollary SHA256
a53c088996f9ac9604b0d1267505286feb4cc71ab43cde48319679c3c12393b7.

Input integrity checked for refinement/fast/Einstein/IR reports:
10/4/21/3 hashes respectively, all matching. This is NOT a full replay.
Other result notes preserve individual commands, hashes and assumptions.
Exclusive output directories protect existing evidence; replay requires
a separate workspace. Both independent agents are closed. All owned
production/test sessions are terminal, including refinement exit1 after
the complete report was saved. No active computation remains from this turn.

Previous/current goal turns: progress. Full objective ACTIVE. State mapping,
regulator/renormalization limits, selected modular surface contribution,
matter correction, feasibility of the complete entropy assembly and the
unfitted replica comparison remain required. Nothing here proves novelty,
empirical evidence or a bridge unifying all physics.

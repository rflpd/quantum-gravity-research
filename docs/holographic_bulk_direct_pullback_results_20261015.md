# Direct Metric Pullback Consistency

## Calculation

This is an actual-source coordinate-kernel metric response, distinct from
the earlier source-side integration-by-parts checks. It assumes the
declared covariance/state/domain are transported covariantly; it does not
derive that prescription from a gravitational solution.

For F_e(x)=x+e v(x), half-density kernel pullback has Jacobian factors
sqrt(det DF_e(x)det DF_e(b)). At the flat base, G_b=H_a delta_b gives

    delta H delta_b = [v(x)-v(b)].grad G_b
                      +(div v(x)+div v(b))G_b/2.

For D_v=v.grad+(div v)/2, delta Cbar=[D_v,Cbar]. With f_b=chi G_b,
the direct heat and covariance responses for the two reflected caps are

    heat=4 sum_b w_b int chi (delta H delta_b) Cfp f_b
    covariance=4 sum_b w_b int f_b [v.grad(Cfp f_b)+(div v)Cfp f_b/2]
    delta W_metric=-(heat+covariance)/sqrt(2).

The covariance term is differentiated on its output leg and symmetrized;
it is NOT evaluated by substituting the desired source Ward force.
Source-side response is computed independently as

    delta W_source=-2 sum_b w_b [div v(b) W_J(b)+v_y(b) W_J'(b)]
                   -2sqrt(2) sum_b w_b int v_y chi' G_b Cfp f_b.

Metric and source responses must sum to zero under the stated pullback
and boundary assumptions. The four compact-y vector probes are those of
the preceding weak-probe report. Reflected parity permits the factor2
between ket and both-cap responses, not an arbitrary source doubling.

## Results and limits

Source order12, nx129, length10, ell=.16, epsilon=.005. Max relative
balance across the four probes:

| ny | Max residual |
| --- | --- |
| 257 | 8.81477e-4 |
| 769 | 4.65289e-6 |
| 1537 | 2.94401e-9 |

Both predefined gates pass: finest residual<1e-3 and improves over coarse.
The x-vector balances are already at roundoff; y-vector convergence is
sensitive to the mask derivative, consistent with the earlier failures.
Heat and covariance terms are individually nonzero. Omitting covariance
fails the negative-control threshold by more than1% in all focused tests.

Report: `data/derived/holographic-bulk-direct-pullback-v1/report.json`,
SHA256 `d3eba1793a6373b30783f4c107008aa800cd229b0b74e2b7e49b1464f416dd13`.
Six inputs hashed. No full replay claimed. Report inputs frozen.

Do NOT interpret small balance as source-quadrature convergence: both
sides use source12. Earlier compact-vector source-amplitude convergence
needed source64/96. The direct test validates cancellation at fixed
quadrature, not a source-converged amplitude or a full boundary tensor.
Periodic-kx versus continuous-kx and y-domain comparisons are separate
audits, not silently included in this residual.

Two supplement tests pass: a continuum heat-kernel finite coordinate
variation checks the endpoint Jacobian factors; a source2 resolved
actual-source calculation checks balance and covariance omission.
These test discretization/transport, not new physics. No independent
agent review of this new direct calculation was available after the prior
reviewer hit its usage limit. Analytic assumptions are explicit above.

All owned jobs70740,59443 terminal, no live reviewer. No new production
failure occurred. The historical length10 crossdomain mask test remains
failed; this report does not override it.

## Next physical step

Close this Ward-probe validation sequence. Compute a matched set of low
nonzero Fourier modes of the trace and force using the tested mixed
representation, with separate source/resolution/domain checks. The
existing coarse full fields are not promoted. Reconstruct the tensor
only for resolved modes, identify zero/infrared/domain data independently,
and apply the accepted regular trace+TT gravity inverse to the SAME
preparation and reference prescription. Counterterm/embedding, full
state mapping, modular surface and matter entropy gates remain open.
Previous/current turns progress; full goal ACTIVE, not complete/blocked.

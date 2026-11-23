# X-Dependent Weak Probes and Domain Separation

## Scope and derivation

Continues the unchanged full entropy reconstruction objective. This step
supplies checks of source-side Ward partners, not a direct metric Ward
identity, full tensor, physical reference prescription or bulk inverse.

Use b(y)=exp[1-1/(1-(y/2)^2)] for |y|<2, zero otherwise, and four
vectors: v_x=sin(Qx)b(y), or v_y=cos(Qx)y b(y), Q=2pi/10,4pi/10.
These have compact y support away from the periodic mask boundary.
They are bounded, not compact, in x; compact source and heat-decaying
mask pairings control the integration-by-parts boundary terms there.
Actual x-center phases are retained, so these are genuinely x-dependent.

For a=.16^2/2, the off-diagonal transverse mask multiplier is

    Ceff_Q(q)=integral dk/(2pi) exp[-a(k^2+(k+Q)^2)] Cfp(sqrt(k^2+q^2)).

The both-cap mask variation is

    -2sqrt(2) sum_b w_b cos(Q x_b)
       integral dy G_b(y)[Ceff_Q chi G_b](y) y b(y) chi'(y).

The source score and IBP comparisons use

    x_score=2 sum w W_J sin(Qx)b(y) partial_x log J
    x_IBP=-2 sum w W_J Q cos(Qx)b(y)
    y_score=2 sum w W_J cos(Qx)y b(y) partial_y log J
    y_IBP=-2 sum w cos(Qx)[(b+y b')W_J+y b W_J'].

W_J' is the source-center derivative obtained from -iq times the heat
phase, not a finite difference of the sharp source. Analytic log gradients
avoid the previously documented underflow. Neither side is fitted.

## Source and spatial refinements

Initial source32->48 change6.699e-3 FAILS1e-3. Report retained at
`data/derived/holographic-bulk-weak-vector-probes-v1/report.json`, SHA256
`dc675ec68adfd815616ab7d7c703734996144861000ee876861d9b5526caea89`.
Same report spatial1025->1537 component max3.47645e-4 passes; transverse
quadrature96->144 changes at1.57e-14. These are separate comparisons.

Source64->96 atgrid769 then passes: max component change2.99707e-4;
source score versus IBP at96 max1.67340e-5. Report:
`data/derived/holographic-bulk-weak-vector-source-refinement-v1/report.json`,
SHA256 `d6b442c44deed9d9d65e87fc005bb8af35b566603f548d81d119ce4735250efd`.
This higher-source run does not replace the separate finer mask grid.
No single production tensor at all the finest settings has been computed.

Both source totals share the same mask term, so their agreement cannot
validate its sign or normalization. This motivated the independent test below.

## Mask algebra and failed domain assumption

Two focused tests pass: compact bump derivative and the off-diagonal
transverse heat factor. A new full 2D finite-mask-action test at source3,
grid257,length10 FAILS the1e-3 comparison against continuous kx:
direct approximately -7.44390505e-5, mixed -7.37741311e-5, relative.0089324.
`tests/test_holographic_bulk_weak_mask_variation.py` remains a failing
scientific domain comparison; do NOT claim the complete test suite is green.
Its tolerance was not loosened and the failure was not hidden.

The subsequent audit compares the direct action first with MATCHED periodic
kx, then with continuous kx. Fixed Q=.62831853, box10/20/30, grids257/513/769:

| Box | Matched periodic relative error | Continuous-versus-periodic error |
| --- | --- | --- |
| 10 | 4.65e-9 | .00893243 |
| 20 | 8.29e-9 | .000896391 |
| 30 | 2.28e-9 | .000245201 |

This supports the normalization and identifies a finite-domain discrepancy;
it does not erase the length10 failure. The boxes changed both directions
and slightly changed mask sampling, so absolute amplitudes in this audit
do not establish infinite-y convergence.
Report: `data/derived/holographic-bulk-weak-mask-domain-v1/report.json`,
SHA256 `1ee7e8f8bbb8df5bd3266efe03c5f00e4aebdd257eb6651c2362183f7925ad4c`.

## Isolated y-domain audit

Held continuous kx, source48, dy=10/1537 EXACTLY fixed. Odd grids1537,
3075,4611 imply lengths10,20.00650618,30; interior half-grid coordinates
are identical. Process sources in batches128 to bound memory.

| Length | Q=.62831853 mask | Q=1.25663706 mask |
| --- | --- | --- |
| 10 | -.00265953276769425 | -.00246840666658780 |
| 20.0065 | -.00265928871380161 | -.00246817945901242 |
| 30 | -.00265926433158047 | -.00246815675836332 |

Successive max relative changes9.20547e-5 and9.19741e-6; final1e-3 gate
passes. This isolates image effects for TWO mask pairings; it is not a
total error certificate or a whole-field/domain proof.
Report: `data/derived/holographic-bulk-weak-mask-y-domain-v1/report.json`.

## Review and records

Internal reviewer Beauvoir confirmed source-center derivative signs,
IBP factors, shifted Gaussian kernel, reflected-cap normalization and
support. They identified both the shared-mask validation gap and fixed-y
domain gap, addressed by the separate audits. They reviewed the approach
to the matched-domain test but did not independently audit the completed
isolated y-domain run: a later review request hit the agent usage limit.
Reviewer closed. No external review, novelty or full physical validation.

All owned sessions80288,83267,25553,67935,76920 are terminal. The initial
source-convergence report and length10 mask test are failed evidence;
follow-up refinements/audits pass their declared gates. No inputs of
completed reports were modified, no full replay claimed. Production
drivers exclusive-write and preserve provenance hashes.

## Next required step

Do not keep adding weak source probes as a substitute for gravity.
Use the now-tested mixed-momentum representation to obtain resolved low
nonzero modes of BOTH trace and Ward force at matched settings. Check
those modes against direct metric pullback where admissible, handle
zero/infrared/domain conditions independently, then apply the qualified
trace+TT bulk inverse to the SAME declared preparation. Source-side
IBP alone is not that metric test. Physical reference/embedding and full
state/modular surface/matter/entropy requirements remain open.
Previous/current goal turns are progress. Goal remains ACTIVE.

# Physical-prescription cycle: source vertex, contacts and boundary modes

2026-10-24. This is the first active work interval under the
[bounded resource decision](quantum_gravity_resource_decision_20261024.md).
The preceding turn was a status report and added no research result.
The full reconstruction goal remains active and incomplete.

## What changed in the actual candidate

The [source-vertex review](holographic_bulk_source_vertex_review_20261024.md)
derives the original geodesic operator's metric derivative and the mixed
insertion sign. If P_bb is the preparation part of the negative
action-source tensor, then

```
<delta Q_b[h]>=-<P_bb,h>/2,
Keff_b=Kbulk_b-P_bb=-T_bb,
<h Q_b>_connected,leading=-R_E[T_bb].
```

Thus adding another direct source/dressing term to the response using
the full T_bb would double count it. A bare cap vertex instead acquires
the explicitly fixed selected component `+(1/4) P_bb D_W K_C` when that
placement is admitted on the common contour. This is a source-specific
dictionary, not an already evaluated physical E/L contribution.

The parent [radial-contact candidate](holographic_bulk_radial_contact_candidate_20261024.md)
rewrites the accepted full Euclidean source-pairing form as a radially
nonlocal, boundary-plane-local constraint term plus a boundary massless
pole. It fixes both the radial contact kernel and the polynomial
derivative-ordering contact. The source-dependent initial mixed terms
are explicit radial integrals and derivatives of moments of the original
prepared b,b stress. They are not fitted entropy coefficients.

The [contact-placement review](holographic_bulk_contact_placement_review_20261024.md)
accepts a new geometric consequence: an initial right-wedge observation
receives a radial contribution from modular angle pi, in the ordinary
Euclidean cap, as well as from angle zero. Its original-source component is

```
C_pi,b(x)=-kappa integral_sqrt(a^2-x^2)^infinity
                    dr P(A_b(r,x,0))/r.
```

Truncating that integral to the wedge deletes this contribution. This is
an exact Euclidean placement statement, not a computed real-time diagram.
The bulk-diagonal double-Einstein contact is a different distribution:
it has no open E/L support, and its coefficient alone does not fix the
closed-region joins. The review supplies oriented delta/delta-prime face
formulas and explains why sharp windows cannot assign a half-contact.

## A failed mode identification and a concrete repair

The exact [radial algebra report](../data/derived/holographic-bulk-radial-contact-algebra-v1/report.json)
passes eleven checks but explicitly rejects a physical identification:
raw FG same-chirality metric modes have zero Einstein symplectic current,
whereas the boundary pole has a nonzero canonical norm. Its nonzero
P-tensor prefactor was literal and is subsequently translated below.
The report's algebra success is not a physical eligibility pass.

The [regular representative](holographic_bulk_boundary_mode_completion_20261024.md)
uses the FULL Lie derivative of a radially weighted boundary conformal
vector. It retains normal metric components. Direct variation of the
canonical Einstein-Hilbert potential derives its symplectic density and
fixes the normalization without using an entropy target.

The first [current report](../data/derived/holographic-bulk-boundary-mode-current-v1/report.json)
remains FAILED on three processing/normalization comparisons. Its exact
current was not merely a multiple of (chi^2)': it also contained a total
derivative of (chi')^2. Its expected boundary/scalar signs used the opposite
field-variation orientation. The [separate correction](holographic_bulk_boundary_mode_current_correction_20261024.md)
retains those terms and the declared orientation; the
[postprocess](../data/derived/holographic-bulk-boundary-mode-current-postprocess-v1/report.json)
passes all eight exact checks without changing any frozen report or the
boundary pole amplitude. The canonical current is half the earlier
literal P-tensor expression. This is an explicit convention translation,
not a claimed error in the primary paper.

For a pair f1=exp(ik(t+x)), f2=exp(-ik(t+x)), the integrated canonical
current density is `-i k^3/(2 kappa)`. It agrees with the Brown-York charge
and the same-orientation scalar variable sigma=-f'/(2sqrt(kappa)).
The momentum-dependent profile chi_k=exp(-|k|z)(1+|k|z+(|k|z)^2/2)
avoids the infrared metric problem of a fixed radial cutoff. All metric
mode amplitudes scale as |k|^(3/2) times an exponentially damped polynomial
at fixed positive z. An explicit positive-frequency free kernel follows.
The [mode-kernel report](../data/derived/holographic-bulk-boundary-mode-kernel-v1/report.json)
passes six exact component, infrared and boundary-covariance checks.

These are a free Poincare boundary-sector construction and normalization.
They are not yet the full constrained interacting metric or the modular
kernel selected by the original inverse. On the wedge the same modes have
an additional explicit RT-face contribution; full-slice normalization
cannot substitute for the requested volume AND surface calculation.

## Independent challenge and remaining work

The source-vertex, contact-placement and
[radial/free-mode review](holographic_bulk_radial_contact_review_20261024.md)
are completed internal model challenges, all read in full by the parent.
Both agents are closed. These are not external peer review. The last
review accepts the Euclidean identities, the corrected canonical current,
the stated free Poincare mode construction, and its explicit wedge current.
It adds an essential qualification: the initial components are in the
declared local FG representation. Equality of conserved-source pairings
does not identify their pointwise values or Cauchy jets with those of the
selected Hilbert-gauge inverse. Its gauge conversion remains in the
physical mixed leg and surface ledger. The gauge vector itself also need
not be a point operator even where its metric-mode kernel converges.

The [modular transport derivation](holographic_bulk_boundary_mode_modular_transport_20261024.md)
is explicitly unreviewed supporting work. For a boundary vector f,
delta f=k f'-k'f gives the metric's weight-two law, but sigma's transformation
contains an additional inverse-derivative term. The bulk compensating
vector is explicitly `[K,V_chi[f]]-V_chi[k f'-k'f]`. It is not permissible
to transport sigma as an ordinary scalar, reconstruct a new constant-width
source, or discard the compensator's RT charge. Two displayed differential
identities were checked symbolically; no actual-source modular contraction
was run.

Next, construct the original branch-resolved metric/source pairing using
the specified boundary representative and its compensating gauge, and
the radial/ordering constraint contacts. Its continuation must retain
the source-window face terms and the actual regulator support, including
the finite collar's overlap with the complement of the wedge. The target
remains the actual selected mean cap/fold residual, followed by the
selected modular volume and surface with its sourced stress term. The
full matter/reference/counterterm ledger and independent unfitted entropy
sum remain open. No new physics, novelty, or unification is claimed.

No dense/exterior production or numerical source-integration campaign was
started. The new executable work was exact symbolic calculation, with one
process per command. Failed reports, scripts and inputs are preserved.
The [integrity audit](../data/derived/holographic-bulk-physical-candidate-audit-20261024/report-v1.json)
matches all 21 recorded input/artifact hashes, hashes 26 unique files,
and verifies all four report dispositions, including the three preserved
current-v1 failures. This is file/check integrity, not an independent
physics proof. The [cycle log](holographic_bulk_physical_cycle_log_20261024.md)
records active-session time; the full eight-hour analytic cycle remains
open for the next source-level step. All executable sessions are terminal.

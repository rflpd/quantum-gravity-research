# Boundary ambiguity: conditional simplification, not corrected flux

Date: 2026-09-24. Prior turn: progress, direct SSB prior transfer rejected.
Reviewed the unresolved charged-hole correction contract and classical flux
derivation. No closed production lane is reopened by this note.

## Established identity

Primary source: [Iyer and Wald, gr-qc/9403028v1](https://arxiv.org/pdf/gr-qc/9403028),
Sec. 3, Eqs. 40-47. The paper distinguishes a Lagrangian divergence from
an exact-form ambiguity in the variational potential. The former cancels out
of the symplectic current; the latter can contribute at boundaries.
This is known mathematics, not an original physics result.

Use commuting variations and the sign convention of their Eq. 44:

    delta L = E delta phi + d Theta
    omega(1,2) = delta_2 Theta(delta_1 phi) - delta_1 Theta(delta_2 phi)
    L' = L + d mu
    Theta' = Theta + delta mu + dY
    omega' - omega = dZ
    Z = delta_2 Y(delta_1 phi) - delta_1 Y(delta_2 phi).

The two variations of mu cancel by commutativity. For noncommuting field-space
vectors the exterior derivative includes the bracket term; dropping it would
invalidate that argument. This note does not use field-dependent gauge vectors.

For a fixed-radius world tube W=[t0,t0+T] x S^2, Stokes' theorem gives

    integral_W (omega' - omega)
      = integral_S2 Z(t0+T) - integral_S2 Z(t0).

If Z is globally defined, regular and periodic with period T, the integrated
ambiguity vanishes. A stationary background with smooth periodic variations
and a local time-independent choice of Y is a sufficient setting. Angular
patch boundaries must cancel; a magnetic potential requiring patches is not
an excuse to assume global regularity without checking it. Nonperiodic
wave packets can carry endpoint terms. Moving boundaries, horizon limits,
and singular gauges require their own analysis.

## Application to the ledger

The classical six-field bulk calculation currently records its action as
determined modulo a divergence. If its relation to the covariant quadratic
action is indeed a divergence under an off-shell, consistent field map, the
identity above provides an alternative to explicitly evaluating every raw
Einstein-Hilbert boundary density for a fixed-radius periodic flux.

This is a conditional simplification of a verification requirement, NOT its
completion. The existing agreement of equations at finitely many jets does
not by itself prove the needed off-shell action identity. Nor does the identity
identify the compact action's canonical energy current with the relevant
covariant symplectic flux with all factors fixed. Those remain hypotheses to
establish before using this route as a certificate.

Crucially, an actual curvature/gradient operator is not generally a total
derivative. Its contribution to Theta and omega must be derived. The corrected
background, gauge constraints, order reduction, EFT remainder and physical
channel normalization remain missing. Nothing here permits substituting the
classical current into the corrected scattering calculation.

## Decision

Retain this as a precise alternative boundary-verification route. Full-field
absorption production remains NO-GO under the September 24 assessment: no new
novelty/control argument sufficient to reopen it has been established.
No new numerical grid, action evaluator, source acquisition or code change.
This batch is analytical scope clarification, not a verified corrected
observable or a new theory. Source accounting unchanged: 4,375,978,153 bytes.

The next research decision must address a substantive missing operator or
observable with a bounded execution contract; do not repeat this identity as
another test or count a passing classical calculation as a loop correction.
The ultimate objective remains active and unresolved.

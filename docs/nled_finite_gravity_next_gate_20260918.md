# Next gate: finite gravitational quadrupole

Previous goal turn: PROGRESS. The complete ell2 quartic-NLED logarithm
is checked by recurrence, Green residue and the published restricted limit.
The Dirac mixed/electric log changes are real within this defined model;
novelty, observability and full EFT validity are NOT established.

The gravitational gg log is zero. The next directly gravitational target
is therefore the finite gg response to a pure gravitational source with
zero leading electric source. The full mixed model and eventual complete
EFT remain the goal; this target is not a redefinition of success.

## Proposed nonextremal calculation

1. Derive the horizon endpoint contribution in first-order variation at
   fixed ADM mass/charge. The corrected horizon moves; do not simply
   discard the background kinetic term or pretend the old horizon is fixed.
   Show explicitly that the regular perturbation and its cross-Wronskian
   have the required finite limit for eta<1.
2. Compute the convergent gg Green integral exactly from the now verified
   polynomial density. Include its horizon surface term. Check against
   an inhomogeneous master solve initialized by the independently derived
   regular series, varying offsets and endpoint radii. No fitting of a
   small r^-2 remainder to a much larger r^3 solution.
3. Match the asymptotic metric harmonic to a specified gravitational tidal
   moment. In the static map H=f(r u)', the pure gravitational leading
   source has H~4r^3 and the response is H~-Kgg/r^2. Establish which
   background/source tails must be subtracted, and which radial/gauge
   conventions make the coefficient meaningful. Scale independence of a
   zero-log entry does not alone remove all finite matching ambiguities.
4. Use the resulting weak-field solution as the independent calibration
   for a small full-field matching pilot with an explicitly frozen far-zone
   basis. Do not extend the quartic action through a strong-field horizon.
   Bound/expose higher-loop, derivative and mixed-curvature contributions
   to THIS quantity before treating it as a physical prediction.

## Unchecked endpoint/integral lead

The following is a scratch derivation, not an accepted result or a completed
numeric batch. With Psi0 normalized to r^3 I, define

```
G=Psi0^T dV Psi0+df Psi0'^T Psi0'
Bsurface=Psi0^T df Psi0'
Kgg_candidate=-[integral_1^infinity G_gg dr+Bsurface_gg(1)]/5.
```

The formal first-order cross-Wronskian gives this candidate if its horizon
limit vanishes. It would imply, in the same dimensionless a,b,eta convention,

```
Kgg_candidate=-eta/25 * [a(60-50eta+18eta^2)
                        -b(120-80eta+24eta^2)]
Kgg_Dirac_candidate=a eta(150-90eta+24eta^2)/25.
```

This algebra has NOT been implemented or independently verified. At eta1
the restricted formal expression becomes -28a/25, which appears consistent
with the gg entry of source AppE EqE.9 after a=16e^4c2/(kappa^2 rh^2).
Do not use that observation to certify an extremal physical prediction:
fixed-M,Q horizon perturbation is nonuniform near eta1. Use bounded
nonextremal settings first. The potential surface term is
`-a eta(3+2eta-4eta^2-eta^4)/5` for this gg source; test the sign rather
than assuming it.

For a possible independent finite-radius check, an inhomogeneous solve
would yield W(R)=Psi0^T f0 Psi1'-Psi0'^T f0 Psi1. Then the candidate
combination is `-5Kgg=W_gg(R)+Bsurface_gg(R)+integral_R^infinity G_gg dr`.
Freeze that test only after the horizon derivation is checked. A successful
result would still be conditional matter-loop physics, not a new theory.

No new source acquisition is needed initially. Retain the100GiB reserve,
exact provenance and failed checks. No paid work, author-code execution,
installation, outreach or deletion. Standing goal ACTIVE.

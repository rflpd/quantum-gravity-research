# Next gate: the gravitational action and constraint closure

Read `nled_mode_projection_results_20260919.md` first. Physical jets and
Maxwell reduction are checked. Full Einstein-Hilbert/NLED/curvature mode
action is not. Continue the approved plan, without routine approval prompts.
No novelty or new observation has been established.

## Resolve the gauge issue before more Hessian grids

The retained Nomura/Yoshida/Soda2004.07560v2 Appendix B, PDF pages21-23,
Eqs.B3,B9,B20,B22,B25,B29-B34 was reread on2026-09-19. Its four-function
type-I ansatz is already gauge-fixed. The angular odd metric function G^-
and the even angular potential s=delta A^+ were removed by gauge choice.
The Maxwell calibration does not prove diffeomorphism constraint closure.

In the source conventions, denote the odd diffeomorphism parameter by xi
and the compensating electromagnetic scalar by Theta. Then

```
G -> G+xi,
h0 -> h0-partial_t xi,
h1 -> h1-partial_r xi+2*xi/r,
p0 -> p0-partial_t Theta,
p1 -> p1-partial_r Theta,
s -> s+Theta+chi*xi/r^2.
```

The replacement q_source by chi here uses charge-absorbed electromagnetic
variables; restore all canonical coupling factors before comparing actions.
The source defines h0,h1 with a minus sign relative to its odd vector
coefficients (B29-B30); do not lose that sign.

Direct substitution yields the following gauge-invariant combinations:

```
k0 = h0 + partial_t G,
k1 = h1 + partial_r G - 2*G/r,
u0 = p0 + partial_t (s-chi*G/r^2),
u1 = p1 + partial_r (s-chi*G/r^2).
```

They reduce to h0,h1,p0,p1 in the source gauge G=s=0. This observation
is derived from the published transformations, not a newly verified
quadratic action or new physics. The omitted metric component for real m0
is delta g_theta,phi=-G*sin(theta)*(Y''-cot(theta)*Y'); the restored angular
potential is delta A_theta=s*Y'. A prospective primitive extension needs
their actual coordinate derivatives and the same sign conventions.

For ell>=2 the gauge fixing is algebraic in G and s. Either restore these
fields temporarily and verify the Noether identity, or prove directly that
the full on-shell-background action expressed in k0,k1,u0,u1 recovers the
discarded equations. Do not assume an isolated Maxwell or loop Hessian is
stationary under a linearized diffeomorphism when its own background
tadpole is nonzero. Include the full Einstein-matter stationary background
and, at the correction order, its induced background variation.

## Bounded next calculation to design

1. Derive the Einstein-Hilbert plus Maxwell angular quadratic density in the
   same convention. Retain the second-derivative/total-derivative terms
   until boundary choices are explicit. Enforce the appropriate RN relation
   between eta, physical charge and gravitational coupling for this test.
2. Check the unreduced Euler equations and the restored gauge/Noether
   relation against the retained source, not only a reconstructed symmetric
   master potential. Then check the nonlinear two-invariant baseline.
3. Only after that, substitute the full leading-curvature/two-gradient
   action and choose strict one-loop versus resummed-NLED bookkeeping.
4. Use the proved identity in `nled_variational_identity_20260919.md` if
   order reduction, normalization and boundary analysis put the corrected
   system into its hypotheses. Otherwise derive the appropriate symplectic
   current from the actual higher-derivative action. Do not force the fit.

Freeze cases, resources and tolerances before the next scientific batch.
Keep24-32 genuinely independent worker tasks where useful; native threads1,
100GiB reserve. No new acquisition, installs, paid work, observations,
external code execution, deletion or public claims. Earlier frozen files
and the known-physics calibration remain unchanged.

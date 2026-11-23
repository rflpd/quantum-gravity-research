# Reference dictionary: interior forcing versus boundary response

## Primary evidence

Audited pinned [2512.11754v2](https://arxiv.org/pdf/2512.11754v2), with local
[text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt) and
[receipt](../data/raw/holographic-model-audit-v1/2512.11754v2.receipt.json).
PDF SHA256 `169b4d656963817f26473702be368d96e807872d1c7a313aad1fd69f0d1d7d8a`;
text SHA256 `31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7`.

| Location | What it fixes for this audit |
| --- | --- |
| Eq.2.1, text line268 onward | Linearized metric is sourced by the vacuum-subtracted state stress on the fixed background. |
| Eqs3.17-3.23, line749 onward | Source variations act along a family of semiclassical state/geometry solutions. |
| Eq.3.36, line935 onward | Leading state deformation and its backreaction are distinguished from later metric-induced state changes. |
| Eq.4.2, line1103 onward | Preparation uses Euclidean double-trace sources vanishing near the preparation slice. |
| Eqs4.24-4.25, line1371 onward | Minimal graviton coupling and the stress/composite correlator specify the relevant bulk insertion. |
| Eqs4.47-4.51, line1825 onward | The selected diagram still requires modular integration and its vertical-contour surface terms. |

These statements do not specify every finite boundary counterterm or our
finite-wall heat regulator. No attribution of a unique full off-shell
reference prescription to the paper is made. Our unit-Q and positive-action
source conventions remain those separately derived in the frozen work.

## Normalization is not a new gravitational interaction

For an unnormalized matter vector at a fixed external geometry, multiplying
by a nonzero c-number does not change its normalized projector. If
v(lambda)=Omega+lambda u+..., ||Omega||=1, its projector tangent is

```
rho' = |u><Omega| + |Omega><u| - 2 Re<Omega|u> |Omega><Omega|.
```

Changing u to u+c Omega leaves rho' unchanged; even a complex phase is
irrelevant to the projector. This is exact for the full normalized projector,
not only first order. Hence a c-number subtraction at fixed geometry cannot
turn the prepared source state into a primary state or an affine mixture.
The October1 three-state and order-G reference/tangent distinctions persist.

But multiplying a joint matter/metric path-integral weight by exp(lambda
r[g]/sqrt(2)) is not a constant across metric configurations. It changes
their relative weights and the complete gravitational effective-action
derivative unless compensated. Equality of normalized conditional matter
states at each g does not imply equality of the joint state or saddle.
The Gaussian cancellation found last turn is correct; its interpretation
as an innocuous normalization of a fixed gravitational action would not be.

## An interior probe resolves the relevant ambiguity

Consider a metric variation with compact support strictly away from a wall
collar. Fix induced geometry, source, regulator scale, normal/embedding and
the definition of the boundary insertion. A boundary-local source kernel
A and a fixed preparation reference then have delta A=delta r=0.
A boundary-local counterterm, including finitely many metric jets in that
collar, also has zero variation under this probe.

For C=K^-1, delta C=-C delta K C, so

```
delta_g partial_lambda log Z|0
 = Tr(C A C delta K)/sqrt(2)
 = -.5 Tr(delta K partial_lambda C_lambda|0),
partial_lambda C_lambda|0 = -sqrt(2) C A C.
```

This is the canonical Gaussian insertion. A subtraction through the full
bulk covariance r[g]=Tr[A C[g]] instead has nonzero interior variation,
even if A has boundary support. It cancels this insertion in the complete
functional derivative precisely by adding a nonlocal geometry-dependent
term. It is not generally a boundary-local counterterm or state-normalizing
constant in the joint gravity theory.

Our three-variable control makes the supports disjoint: A acts on variable1,
delta K on variable3, coupled through variable2. The canonical response is
nonzero while A delta K=0. A separate two-configuration test shows that the
conditional covariance can agree while normalized configuration weights
respond differently. These finite models test the algebra and support
distinction, not continuum AdS dynamics.

## Working variation dictionary

| Operation | Held fixed or required | Current status |
| --- | --- | --- |
| Source derivative at fixed background | Prepared operator, reference value, region and regulator; normalize the matter state | Canonical connected insertion justified; c-number normalization cancels. |
| Leading Einstein forcing, Eq.2.1 | Renormalized stress in deformed and vacuum states on the same background | Use the canonical state difference; do not replace it by a universally zero subtracted free-energy derivative. |
| Compact interior off-shell metric probe | Entire boundary collar, source, operator definition, fixed preparation reference | Canonical insertion matches the action derivative for this prescription. |
| Boundary metric variation | Specify composite, both heat legs, reference, source measures, local counterterms and allowed source transport | Not completed; the interior argument does not fix finite contact terms. |
| Wall displacement or normal variation | Momentum definition, embedding, radial contact prescription | Not completed. |
| Replica or entropy comparison | Same state/region/algebra and declared reference/normalization on each geometry | Not completed; no transfer of affine or pure-primary coefficients. |
| Gravitational-order state change | Interaction, normalization, dressing and reference correction | Keep the full October1 ledger; not supplied by these finite controls. |

At fixed background, state-independent local renormalization ambiguities
cancel in the difference of two states using the same stress prescription.
This does not remove geometry-dependent terms when the comparison itself
varies geometry or when entropy/reference terms at order G are assembled.

## Dirichlet is not a zero boundary-stress condition

Fixing the induced wall metric sets its variation to zero in the Dirichlet
variational principle. It does not impose B_grav+B_matter=0. The total
boundary functional derivative is a conjugate response to be compared
against the boundary theory; setting it to zero would add a different,
Neumann-like condition. Ward identities constrain its divergence but do
not by themselves identify every physical normal-momentum datum.

Thus earlier instructions to "match" the wall tensor mean consistency with
the correctly defined boundary response, not cancellation by fiat. Global
regularity and the physical state/boundary conditions still matter. Do not
assume separated-point CFT identities fix finite-cutoff contact terms.

## Decision

GO for canonical bulk forcing and its support-separated checks in the
paper's prepared-state family. NO-GO for replacing it by a vanishing
full-geometry-subtracted derivative without an explicit compensating
gravitational action/dictionary. This removes a misleading route, not every
renormalization ambiguity. The local radial metric and heat initial data
remain valid PDE constructions, not identified physical mixed propagators.

The next task is the finite-wall boundary response with a declared local
reference/renormalization prescription, its global regularity and regulator
removal. Keep source-state fidelity, actual modular/QES contours and the
complete unfitted entropy ledger as the original unfinished requirements.

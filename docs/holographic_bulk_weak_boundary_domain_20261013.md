# Boundary domain before the weak-action comparison

Status: a radial-gauge Green identity and domain diagnostic, not the full
renormalized Einstein/matter action or identification of the physical metric.
Use the already independently derived radial Einstein operator from
`holographic_bulk_radial_metric_argument_20261012.md`. This calculation
does not repeat the local sourced PDE grid.

For h_ij=z^-2 q_ij and a tangential variation v, define

    Lq = [I*(tr q''-tr q'/z)-(q''-q'/z)]/2,
    C(v,q) = tr(v)*tr(q)-v_ij*q_ij.

The volume-weighted contraction with the tangential Einstein equation is
v:Lq/z, not v:Lq. On any radial interval [zeta,Z], direct differentiation
and integration by parts give

    integral v:Lq/z dz
      = -integral C(v',q')/(2z) dz + [C(v,q')/(2z)]_zeta^Z,

    integral (v:Lq-q:Lv)/z dz
      = [(C(v,q')-C(q,v'))/(2z)]_zeta^Z.

These identities hold pointwise in the tangential coordinates. They can
be integrated against a common tangential domain provided its treatment is
consistent; they do not supply lapse/shift constraints or missing boundary
actions. Three symbolic tests independently check the identities and the
wall algebra for arbitrary symmetric matrices, including shear.

## Why the boundary domain matters

For fixed induced metric, v(zeta)=0 but v'(zeta) need not vanish. The lower
endpoint value of the antisymmetric Green concomitant is then

    -C(q(zeta),v'(zeta))/(2*zeta).

The lower endpoint enters the integrated identity with the opposite sign.
The single pairing's endpoint C(v,q') vanishes for v(zeta)=0 regardless
of q(zeta); the domain mismatch is detected when exchanging the operator
arguments, not by that single endpoint alone. Tests must allow arbitrary
off-shell wall derivatives for the full conclusion below; restricting them
would detect only the corresponding projection.
For arbitrary symmetric v', this value vanishes exactly when q(zeta)=0.
The bilinear C is nondegenerate on symmetric two-dimensional tensors; its
trace and trace-free signs differ. Fixed induced metric therefore does not
license ignoring every normal-jet term. In particular the local scalar
finite-contact terms already found can have a nonzero variation under
v(zeta)=0.

The local finite-wall metric construction satisfies q(zeta)=0. The earlier
asymptotic particular metric fixes leading conformal boundary data, not in
general the finite-wall induced metric, and is not automatically in this
same operator domain. One cannot interchange these candidates inside the
weak identity while dropping its endpoint. Converting the asymptotic
candidate to radial gauge must also track the wall embedding and charges.

This is NOT a no-go result for the asymptotic candidate or for Dirichlet
gravity. It is not a claim that the Brown-York response must vanish. A
change of boundary data or justified matching limit can relate domains.
The symmetric reduced bilinear alone is not an independently derived
Einstein-Hilbert plus Gibbons-Hawking plus renormalized source Hessian.

## Required next physical calculation

Choose the finite-wall heat source and fixed preparation reference already
declared in `holographic_bulk_heat_wall_argument_20261012.md`, or explicitly
derive its limit to the asymptotic preparation. Do not mix their stresses.
Use the globally regulated initial data from that document, rather than
extending the singular source-separated I4 expression across support.
Establish admissible bulk regularity and boundary/gauge conditions.

Derive the gravitational action Hessian with its boundary terms and the
source-weighted scalar finite conversion exactly once in that same scheme.
Compare the direct action variation with its bulk-plus-boundary decomposition
using boundary-sensitive normal-jet probes and compact interior controls.
Do not define the action result from the pointwise Einstein equation.
A residual must be classified as source, boundary-domain, reference, or
renormalization mismatch before treating it as a failure of stationarity.

Physical homogeneous-mode selection, interacting state matching, the
published modular integral and actual QES surface contribution, and the
complete same-order entropy sum all remain required by the original goal.

Internal reviewer Aquinas independently confirmed both identities and the
domain distinction, including the single-pairing caveat. This is an AI
analytic review, not external expert validation. The first test run had an
algebraically equivalent but structurally unequal SymPy assertion; it was
changed to a zero-difference assertion. Generic wall tensors also use generic
symbols, so the zero solution is not excluded by nonzero assumptions.

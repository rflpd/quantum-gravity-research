# Next-order ledger and static benchmark gate

Date: 2026-10-01. This is a feasibility decision and accounting framework,
not an implementation of full order-G generalized entropy. It extends,
without replacing, the [existing G^0 synthesis](holographic_synthesis_argument_20261001.md).

## Model and scope

Keep AdS3 radius L=1, minimally coupled real scalar, standard reflecting
boundary conditions, bare m^2=-3/4 and h=Delta/2=3/4 at G=0. The original
quench and vacuum-mixture path remain the main entropy target. Epsilon
controls state mixing; G controls backreaction; region size R is a third
independent parameter. No inference about string vacua or many worlds is
part of this model.

For a STATIC diagnostic only, use the global AdS lowest one-particle
primary mode. This is a declared benchmark state, not a silent replacement
of the quench mixture. Hold the bare mass fixed in the paper's convention;
do not simultaneously impose an unchanged physical CFT dimension at order
G. A later fixed-physical-dimension calculation needs a different mass
counterterm condition and must be labeled separately.

## Ledger derived from a formal expansion

The following is our Taylor accounting, conditional on differentiability,
a common regulator/renormalization prescription, and a chosen fixed-algebra
identification of matter states on nearby backgrounds. It is not yet a
proof that those analytic requirements hold in the full gravitational QFT.

Write g=g0+G g1+G^2 g2 and X=X0+G x1, with X0 extremal for the
background area. Coefficients have no hidden factorial. Let S0 be the
matter entropy functional in the leading state at g0. All expressions
are regulated until the combined vacuum subtraction and renormalization
are justified. At order G, the generalized-entropy coefficient includes:

```text
C = (1/4) A_g[g2] + (1/8) A_gg[g1,g1]
    + (1/4) A_gX[g1,x1] + (1/8) A_XX[x1,x1]
    + (S0)_g[g1] + (S0)_X[x1]
    + S_state^(1) + C_local^(1) + C_quantum-gravity^(1).
```

The separate entries are gauge/scheme dependent; only a consistently
combined observable can be compared with boundary entropy. The labels
are bookkeeping bins, not a demonstration that every finite-G effect can
be represented by a semiclassical metric expectation value.

| Entry | Required input | Present status |
| --- | --- | --- |
| g1 | Leading stress tensor and boundary conditions | Known G^0 machinery; static source metric available |
| g2 and A_gg | Next stress response, Einstein equations, boundary energy | Not implemented for target mixture |
| Surface x1 | Area Jacobi operator and matter entropy shape derivative | Formal structure below; target source not evaluated |
| (S0)_g | Entropy response to changing metric | Not evaluated with common UV prescription |
| S_state^(1) | Normalized interacting-state correction at fixed identified algebra | Not supplied by free Wick moments |
| C_local^(1) | Coupling/mass/entropy counterterms in one scheme | Conditions not fully fixed |
| C_quantum-gravity^(1) | Gauge constraints, dressing and gravitational fluctuations, where present at this order | No justified omission for a full finite-G claim |

The last two bins must be made disjoint from the renormalized matter and
metric terms before a computation. Local terms moved into renormalized
couplings must not be counted twice. Three-dimensional absence of local
propagating gravitons does not by itself remove boundary modes or dressing.

## Surface response and its limitation

On a time-reflection-symmetric spatial slice, define H=A_XX and
F=(1/4)A_Xg[g1]+(S0)_X, with the area pairing including its measure.
With fixed endpoint conditions and an invertible positive H on admissible
normal variations, the shape-dependent coefficient is

```text
C_shape[x1] = (1/8) <x1,H x1> + <F,x1>.
H x1 = -4 F,
x1 = -4 H^(-1) F,
C_shape[stationary] = -2 <F,H^(-1) F>.
```

This is completion of a quadratic form, not a new physical prediction.
If F is nonzero the entropy-induced force cannot be omitted merely
because the classical surface is stationary. In Lorentzian covariant
problems the positive-minimum interpretation is unavailable in general;
zero modes, timelike variations and gauge fixing require separate work.
Apply vacuum subtraction after including both reference and excited terms.

For epsilon=1, the non-Gaussian excited-state modular Hamiltonian entering
entropy response is not generally the local vacuum modular Hamiltonian.
The vacuum first law only fixes the first derivative at epsilon=0. The
current quadratic coefficient and cubic error bound do not determine
arbitrary metric or shape derivatives of the full entropy. Replacing them
by vacuum modular energy would silently remove part of the target problem.

## Published checks and interpretation

[Belin and Colin-Ellerin, 2107.07516v3](https://arxiv.org/abs/2107.07516v3),
sections 3.1-3.3 and 5.1, separates next-order matter, metric and shape
effects and discusses mass renormalization. Its equations (3.32),(3.36)
give different scalar-frequency and ADM-energy shifts. For fixed bare
mass and c=3/(2G), the respective coefficients of G are
`-32 h^2 (2h-1)/(4h-1)` and `-16 h^2 (2h-1)/(4h-1)`.
These are published benchmark targets, not new predictions.

The recent modular-diagram source is discussed in the
[screening results](holographic_screening_results_20261001.md). Its distinct
source-prepared state is not a license to substitute the same tangent for
our mixture; a mapping would have to be constructed and checked.

## Go/no-go decision

GO: independently reproduce the static scalar-frequency correction from
the radial Klein-Gordon variational equation on the known first-order
metric. This tests a necessary matter/backreaction component, boundary
normalization and G-versus-1/c conventions. No entropy result is inferred
from success. The ADM shift remains a separate cited target, not an
independent output of the first-order radial calculation.

NO-GO yet: a full order-G entropy calculation, time-dependent order-G
extension, or claimed finite-G improvement of the G^0 certificate. The
missing ledger entries and renormalization conditions must first be
resolved. This does not pause the goal: bounded derivation and benchmark
work can continue now.
